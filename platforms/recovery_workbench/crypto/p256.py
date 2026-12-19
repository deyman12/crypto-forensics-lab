"""P-256 (secp256r1) ECDSA: the curve behind WebAuthn passkeys.

WebAuthn passkeys sign with ECDSA over NIST P-256,
not secp256k1. This module implements P-256 point
arithmetic and ECDSA sign/verify from the standard
parameters, so passkey wallet demos verify real
P-256 signatures.
"""
import hashlib
import secrets

P = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
A = P - 3
B = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
N = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
GX = 0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296
GY = 0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5
G = (GX, GY)


def _inv(a, m):
    return pow(a % m, -1, m)


def point_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1 + A) * _inv(2 * y1, P) % P
    else:
        lam = (y2 - y1) * _inv(x2 - x1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def point_mul(k, point=G):
    result = None
    addend = point
    while k:
        if k & 1:
            result = point_add(result, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return result


def sign(private, message: bytes):
    z = int.from_bytes(
        hashlib.sha256(message).digest(), "big") % N
    while True:
        k = secrets.randbelow(N - 1) + 1
        r = point_mul(k)[0] % N
        if r == 0:
            continue
        s = (pow(k, -1, N) * (z + r * private)) % N
        if s:
            return (r, s)


def verify(public, message: bytes, signature) -> bool:
    r, s = signature
    if not (1 <= r < N and 1 <= s < N):
        return False
    z = int.from_bytes(
        hashlib.sha256(message).digest(), "big") % N
    w = pow(s, -1, N)
    u1 = z * w % N
    u2 = r * w % N
    point = point_add(point_mul(u1), point_mul(u2, public))
    if point is None:
        return False
    return point[0] % N == r
