"""Threshold ECDSA (2-of-2, GG18-style MtA over Paillier).

ECDSA resists threshold signing because s = k^-1(z + rx)
multiplies secrets. The multiplicative-to-additive
(MtA) protocol converts shares of a product into
additive shares using Paillier homomorphic encryption:
party 1 sends Enc(a), party 2 returns Enc(a*b + beta'),
party 1 decrypts alpha, party 2 keeps beta = -beta',
and alpha + beta = a*b. Two MtA runs (k*gamma and k*x)
plus public inversion of delta = k*gamma yield s
without either party learning x or k.

Honest-but-curious model: production GG18/CGGMP add
zero-knowledge range proofs on every MtA message,
omitted here and disclosed.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


# --- Paillier -----------------------------------------------

def _is_prime(n, rounds=16):
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % small == 0:
            return n == small
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = 2 + secrets.randbelow(n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime(bits):
    while True:
        candidate = secrets.randbits(bits) | \
            (1 << (bits - 1)) | 1
        if _is_prime(candidate):
            return candidate


class PaillierKey:
    def __init__(self, bits=1024):
        p, q = _prime(bits // 2), _prime(bits // 2)
        self.n = p * q
        self.n2 = self.n * self.n
        self.lam = (p - 1) * (q - 1) // _gcd(p - 1, q - 1)
        self.mu = pow(self.lam, -1, self.n)

    def encrypt(self, message):
        message %= self.n
        r = secrets.randbelow(self.n - 1) + 1
        return (pow(1 + self.n, message, self.n2) *
                pow(r, self.n, self.n2)) % self.n2

    def decrypt(self, ciphertext):
        u = pow(ciphertext, self.lam, self.n2)
        return ((u - 1) // self.n) * self.mu % self.n


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mta(key: PaillierKey, a: int, b: int):
    """Additive shares (alpha, beta) with
    alpha + beta = a*b mod N. Party holding `key`
    owns a; the other owns b."""
    enc_a = key.encrypt(a)
    beta_prime = secrets.randbelow(1 << 256)
    # Enc(a)^b * Enc(beta') = Enc(a*b + beta')
    enc_result = pow(enc_a, b, key.n2) * \
        key.encrypt(beta_prime) % key.n2
    alpha = key.decrypt(enc_result) % N
    beta = (-beta_prime) % N
    return alpha, beta


# --- threshold signing ---------------------------------------

class Party:
    def __init__(self):
        self.x_share = secrets.randbelow(N - 1) + 1
        self.paillier = PaillierKey(1024)
        self.public_share = point_mul(self.x_share, G)


def threshold_sign(party1: Party, party2: Party,
                   message: bytes):
    digest = int.from_bytes(
        hashlib.sha256(message).digest(), "big") % N
    return _sign_multiplicative_nonce(
        party1, party2, digest)


def _sign_multiplicative_nonce(party1, party2, digest):
    """k = k1*k2 (multiplicative shares, R public via
    sequential multiplication); x = x1+x2 additive.
    s = k^-1 (z + r x): shares of k^-1 z and k^-1 r x
    come from MtA on k1^-1, k2^-1 against x shares."""
    k1 = secrets.randbelow(N - 1) + 1
    k2 = secrets.randbelow(N - 1) + 1
    r_point = point_mul(k1, point_mul(k2, G))
    r = r_point[0] % N
    k1_inv = pow(k1, N - 2, N)
    k2_inv = pow(k2, N - 2, N)
    # shares of k^-1 * x = k1^-1 * k2^-1 * (x1+x2)
    # MtA1: a=k1^-1 (party1), b=k2^-1*x2 (party2)
    alpha, beta = mta(party1.paillier, k1_inv,
                      k2_inv * party2.x_share % N)
    # MtA2: a=k2^-1 (party2), b=k1^-1*x1 (party1)
    alpha2, beta2 = mta(party2.paillier, k2_inv,
                        k1_inv * party1.x_share % N)
    kx_share1 = (alpha + beta2) % N
    kx_share2 = (alpha2 + beta) % N
    # shares of k^-1 * z: split z between parties
    z1 = secrets.randbelow(N)
    z2 = (digest - z1) % N
    alpha3, beta3 = mta(party1.paillier, k1_inv,
                        k2_inv * z2 % N)
    alpha4, beta4 = mta(party2.paillier, k2_inv,
                        k1_inv * z1 % N)
    kz_share1 = (alpha3 + beta4) % N
    kz_share2 = (alpha4 + beta3) % N
    s1 = (kz_share1 + r * kx_share1) % N
    s2 = (kz_share2 + r * kx_share2) % N
    s = (s1 + s2) % N
    if s > N // 2:
        s = N - s
    return r, s


def ecdsa_verify(public, message: bytes, r, s) -> bool:
    digest = int.from_bytes(
        hashlib.sha256(message).digest(), "big") % N
    w = pow(s, N - 2, N)
    point = point_add(point_mul(digest * w % N, G),
                      point_mul(r * w % N, public))
    return point is not None and point[0] % N == r


def threshold_ecdsa_demo() -> dict:
    import time
    start = time.time()
    party1, party2 = Party(), Party()
    public = point_add(party1.public_share,
                       party2.public_share)
    message = b"round 106 threshold message"
    r, s = threshold_sign(party1, party2, message)
    valid = ecdsa_verify(public, message, r, s)
    wrong = ecdsa_verify(public, b"other message", r, s)
    return {
        "parties": "2-of-2",
        "signature_valid": valid,
        "wrong_message_rejected": not wrong,
        "seconds": round(time.time() - start, 2),
    }
