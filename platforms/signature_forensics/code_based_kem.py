"""Code-based KEM: QC-MDPC (BIKE family).

Quasi-cyclic moderate-density parity-check codes give
compact keys: secret sparse polynomials h0, h1, public
h = h1 * h0^{-1} in the ring F2[x]/(x^r - 1).
Encapsulation picks sparse error (e0, e1), sends
syndrome s = e0 + e1*h; decapsulation recovers the
error by bit-flipping decoding against the secret
parity checks. Security rests on syndrome decoding.
Toy parameters; BIKE-L1 uses r=12323, weight 71.
"""
import hashlib
import secrets

R = 1279
SECRET_WEIGHT = 15
ERROR_WEIGHT = 20


def _sparse(weight):
    positions = set()
    while len(positions) < weight:
        positions.add(secrets.randbelow(R))
    value = 0
    for position in positions:
        value |= 1 << position
    return value


def _mul(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1
    # reduce modulo x^R - 1
    mask = (1 << R) - 1
    while result >> R:
        result = (result & mask) ^ (result >> R)
    return result


def _rotate(value, shift):
    shift %= R
    mask = (1 << R) - 1
    return ((value << shift) | (value >> (R - shift))) \
        & mask if shift else value & mask


def _inverse(value):
    # extended Eucldiean over GF(2)[x] modulo x^R-1
    modulus = (1 << R) | 1
    a, b = value, modulus
    u, v = 1, 0
    while a != 1:
        if a.bit_length() < b.bit_length():
            a, b = b, a
            u, v = v, u
        shift = a.bit_length() - b.bit_length()
        a ^= b << shift
        u ^= v << shift
        if a == 0:
            return None
    # u may exceed degree; reduce modulo x^R-1
    mask = (1 << R) - 1
    while u >> R:
        u = (u & mask) ^ (u >> R)
    return u


def keygen():
    while True:
        h0 = _sparse(SECRET_WEIGHT)
        h1 = _sparse(SECRET_WEIGHT)
        h0_inv = _inverse(h0)
        if h0_inv is not None:
            public = _mul(h1, h0_inv)
            return (h0, h1), public


def encapsulate(public):
    e0 = _sparse(ERROR_WEIGHT // 2)
    e1 = _sparse(ERROR_WEIGHT // 2)
    syndrome = e0 ^ _mul(e1, public)
    shared = hashlib.sha256(
        e0.to_bytes(160, "big") +
        e1.to_bytes(160, "big")).digest()
    return syndrome, shared


def _weight(value):
    return bin(value).count("1")


def decapsulate(secret, syndrome):
    h0, h1 = secret
    # syndrome against secret checks: s*h0 = e0*h0+e1*h1
    check = _mul(syndrome, h0)
    e0 = 0
    e1 = 0
    # bit-flipping: each iteration flips bits whose
    # unsatisfied-check count exceeds threshold
    for _iteration in range(100):
        if check == 0:
            break
        # counts for e0 positions: rotate check by -i
        # and count overlap with h0; similarly h1
        best = []
        max_count = 0
        counts = []
        rotated = check
        for i in range(R):
            count0 = _weight(rotated & h0)
            count1 = _weight(rotated & h1)
            counts.append((count0, count1))
            max_count = max(max_count, count0, count1)
            rotated = _rotate(rotated, R - 1)
        threshold = max_count - 1
        flipped = False
        for i, (count0, count1) in enumerate(counts):
            if count0 > threshold:
                e0 ^= 1 << i
                check ^= _rotate(h0, i)
                flipped = True
            if count1 > threshold:
                e1 ^= 1 << i
                check ^= _rotate(h1, i)
                flipped = True
        if not flipped:
            break
    if check != 0:
        return None
    return hashlib.sha256(
        e0.to_bytes(160, "big") +
        e1.to_bytes(160, "big")).digest()


def code_based_kem_demo() -> dict:
    secret, public = keygen()
    syndrome, shared = encapsulate(public)
    recovered = decapsulate(secret, syndrome)
    return {
        "ring_degree": R,
        "secret_weight": SECRET_WEIGHT,
        "error_weight": ERROR_WEIGHT,
        "shared_secret_matches": recovered == shared,
        "public_key_bytes": (R + 7) // 8,
    }
