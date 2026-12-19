"""Wesolowski verifiable delay function in an RSA group.

Eval: y = g^(2^T) mod N by T sequential squarings -
inherently serial, no shortcut without factoring N.
Proof: pi = g^q where q = floor(2^T / l) and l is a
prime derived by hashing (g, y, T). Verify checks
pi^l * g^(2^T mod l) = y in milliseconds, however
large T was.

Demo modulus is 1024-bit with known factorization
(trapdoor disclosed); production uses 2048-bit RSA
moduli from ceremonies whose factors nobody knows.
"""
import hashlib
import secrets


def is_probable_prime(n: int, rounds: int = 16) -> bool:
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


def generate_prime(bits: int) -> int:
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate


def setup(bits: int = 1024):
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    return p * q


def hash_to_prime(g: int, y: int, t: int) -> int:
    counter = 0
    while True:
        digest = hashlib.sha256(
            g.to_bytes(128, "big") +
            y.to_bytes(128, "big") +
            t.to_bytes(8, "big") +
            counter.to_bytes(4, "big")).digest()
        candidate = int.from_bytes(digest, "big") | 1
        if is_probable_prime(candidate):
            return candidate
        counter += 1


def evaluate(modulus: int, g: int, t: int):
    """Returns (y, pi): T sequential squarings, then the
    Wesolowski proof element."""
    y = g % modulus
    for _ in range(t):
        y = y * y % modulus
    ell = hash_to_prime(g, y, t)
    q = (1 << t) // ell
    pi = pow(g, q, modulus)
    return y, pi


def verify(modulus: int, g: int, t: int, y: int,
           pi: int) -> bool:
    ell = hash_to_prime(g, y, t)
    r = pow(2, t, ell)
    return pow(pi, ell, modulus) * pow(g, r, modulus) \
        % modulus == y


def wesolowski_demo() -> dict:
    import time
    modulus = setup(1024)
    g = 2
    t = 50_000
    start = time.time()
    y, pi = evaluate(modulus, g, t)
    eval_seconds = time.time() - start
    start = time.time()
    valid = verify(modulus, g, t, y, pi)
    verify_seconds = time.time() - start
    tampered = verify(modulus, g, t, y, pi + 1)
    return {
        "modulus_bits": modulus.bit_length(),
        "sequential_squarings": t,
        "proof_valid": valid,
        "tampered_proof_rejected": not tampered,
        "eval_seconds": round(eval_seconds, 3),
        "verify_seconds": round(verify_seconds, 4),
    }
