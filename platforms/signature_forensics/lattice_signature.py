"""Lattice signature: Fiat-Shamir with aborts.

Module-lattice signature in the Dilithium family:
polynomial ring R_q = Z_q[x]/(x^64+1), public
t = A*s + e with small s, e. Signing samples masking
y, computes w = A*y, derives a sparse challenge c
from w and the message, answers z = y + c*s, and
aborts/restarts whenever z is large enough to leak s.
Verification recomputes w' = A*z - c*t (using ring
multiplication, exact) and checks the challenge and
that z is short. Toy dimensions; production Dilithium
uses n=256, k/l up to 8/7.
"""
import hashlib
import secrets

Q = 8380417
N = 32
K = 2
L = 2
ETA = 2
GAMMA = 1 << 16
BETA = 64
GRID = 8192


def poly_add(a, b):
    return [(x + y) % Q for x, y in zip(a, b)]


def poly_sub(a, b):
    return [(x - y) % Q for x, y in zip(a, b)]


def poly_mul(a, b):
    result = [0] * N
    for i, a_i in enumerate(a):
        if a_i:
            for j, b_j in enumerate(b):
                index = i + j
                if index < N:
                    result[index] += a_i * b_j
                else:
                    result[index - N] -= a_i * b_j
    return [v % Q for v in result]


def _matrix():
    raw = hashlib.shake_256(b"lattice-sig/A").digest(
        K * L * N * 3)
    matrix = []
    offset = 0
    for _row in range(K):
        row = []
        for _col in range(L):
            poly = []
            for _coeff in range(N):
                poly.append(int.from_bytes(
                    raw[offset:offset + 3], "big") % Q)
                offset += 3
            row.append(poly)
        matrix.append(row)
    return matrix


A_MATRIX = _matrix()


def _matvec(vector):
    result = []
    for row in A_MATRIX:
        acc = [0] * N
        for poly, vec_poly in zip(row, vector):
            acc = poly_add(acc, poly_mul(poly, vec_poly))
        result.append(acc)
    return result


def _small_poly():
    return [secrets.randbelow(2 * ETA + 1) - ETA
            for _ in range(N)]


def _challenge(w, message):
    digest = hashlib.shake_256(
        b"lattice-sig/c" +
        b"".join(coeff.to_bytes(3, "big")
                 for poly in w for coeff in poly) +
        message).digest(128)
    challenge = [0] * N
    positions = set()
    index = 0
    while len(positions) < 8:
        positions.add(digest[index] % N)
        index += 1
    for position in positions:
        challenge[position] = 1 if digest[
            64 + position % 64] & 1 else -1
    return challenge


def _centered(value):
    value %= Q
    return value - Q if value > Q // 2 else value


def keygen():
    secret = [_small_poly() for _ in range(L)]
    error = [_small_poly() for _ in range(K)]
    public = [poly_add(a_s, e) for a_s, e in
              zip(_matvec(secret), error)]
    return secret, public


def _round_poly(poly):
    return [(v // GRID) * GRID % Q for v in poly]


def _challenge_rounded(w, message):
    return _challenge([_round_poly(poly) for poly in w],
                      message)


def _far_from_boundary(w):
    for poly in w:
        for value in poly:
            offset = value % GRID
            if offset < BETA or offset > GRID - BETA:
                return False
    return True


def sign(secret, message: bytes):
    attempts = 0
    while True:
        attempts += 1
        y = [[secrets.randbelow(2 * GAMMA) - GAMMA
              for _ in range(N)] for _ in range(L)]
        w = _matvec(y)
        if not _far_from_boundary(w):
            continue
        challenge = _challenge_rounded(w, message)
        z = [poly_add(y[i], poly_mul(challenge,
                                     secret[i]))
             for i in range(L)]
        z_centered = [[_centered(v) for v in poly]
                      for poly in z]
        if max(abs(v) for poly in z_centered
               for v in poly) < GAMMA - BETA:
            return {"z": z_centered,
                    "challenge": challenge,
                    "attempts": attempts}


def verify(public, message: bytes, signature) -> bool:
    z = signature["z"]
    challenge = signature["challenge"]
    if max(abs(v) for poly in z for v in poly) >= GAMMA:
        return False
    az = _matvec([[v % Q for v in poly] for poly in z])
    w_prime = [poly_sub(az[i],
                        poly_mul(challenge, public[i]))
               for i in range(K)]
    return _challenge_rounded(w_prime, message) == challenge


def lattice_signature_demo() -> dict:
    secret, public = keygen()
    message = b"lattice signatures resist quantum attacks"
    signature = sign(secret, message)
    valid = verify(public, message, signature)
    forged = dict(signature)
    forged["z"] = [list(poly) for poly in signature["z"]]
    forged["z"][0][0] += 5000
    return {
        "ring_degree": N,
        "signing_attempts_with_aborts":
            signature["attempts"],
        "signature_valid": valid,
        "tampered_signature_rejected":
            not verify(public, message, forged),
        "wrong_message_rejected":
            not verify(public, b"other message",
                       signature),
    }
