"""ML-DSA-65 (FIPS 204): lattice signatures.

Module-LWE/Module-SIS over R_q = Z_8380417[x]/(x^256+1),
k=6, l=5. Fiat-Shamir with aborts: sign retries until
the response z and hint weight pass the norm bounds.
Structured per FIPS 204; verified by sign/verify and
tamper tests here, not by official test vectors.
"""
import hashlib
import secrets

Q = 8380417
N = 256
K = 6
L = 5
ETA = 4
TAU = 49
BETA = 196
GAMMA1 = 1 << 19
GAMMA2 = (Q - 1) // 32
OMEGA = 55
CTILDE_BYTES = 48
D_BITS = 13

ZETAS = [pow(1753, int(format(i, "08b")[::-1], 2), Q)
         for i in range(256)]


def ntt(poly):
    f = list(poly)
    m = 0
    length = 128
    while length >= 1:
        start = 0
        while start < 256:
            m += 1
            zeta = ZETAS[m]
            for j in range(start, start + length):
                t = zeta * f[j + length] % Q
                f[j + length] = (f[j] - t) % Q
                f[j] = (f[j] + t) % Q
            start += 2 * length
        length //= 2
    return f


def intt(poly):
    f = list(poly)
    m = 256
    length = 1
    while length <= 128:
        start = 0
        while start < 256:
            m -= 1
            zeta = -ZETAS[m] % Q
            for j in range(start, start + length):
                t = f[j]
                f[j] = (t + f[j + length]) % Q
                f[j + length] = zeta * (t - f[j + length]) % Q
            start += 2 * length
        length *= 2
    scale = pow(256, Q - 2, Q)
    return [c * scale % Q for c in f]


def poly_add(a, b):
    return [(x + y) % Q for x, y in zip(a, b)]


def poly_sub(a, b):
    return [(x - y) % Q for x, y in zip(a, b)]


def poly_mul_ntt(a_ntt, b_ntt):
    return [x * y % Q for x, y in zip(a_ntt, b_ntt)]


def center(coeff):
    coeff %= Q
    return coeff - Q if coeff > Q // 2 else coeff


def norm_inf(poly):
    return max(abs(center(c)) for c in poly)


# --- sampling ----------------------------------------------

def rej_ntt_poly(seed: bytes):
    xof = hashlib.shake_128(seed)
    stream = xof.digest(8192)
    coeffs = []
    pos = 0
    while len(coeffs) < 256:
        if pos + 3 > len(stream):
            stream += xof.digest(8192)
        value = int.from_bytes(stream[pos:pos + 3],
                               "little") & 0x7FFFFF
        pos += 3
        if value < Q:
            coeffs.append(value)
    return coeffs


def expand_a(rho: bytes):
    return [[rej_ntt_poly(rho + bytes([j, i]))
             for j in range(L)] for i in range(K)]


def rej_bounded_poly(seed: bytes):
    xof = hashlib.shake_256(seed)
    stream = xof.digest(4096)
    coeffs = []
    pos = 0
    while len(coeffs) < 256:
        if pos >= len(stream):
            stream += xof.digest(4096)
        byte = stream[pos]
        pos += 1
        for nibble in (byte & 0xF, byte >> 4):
            if nibble < 2 * ETA + 1 and len(coeffs) < 256:
                coeffs.append((ETA - nibble) % Q)
    return coeffs


def expand_s(rho_prime: bytes):
    s1 = [rej_bounded_poly(
        rho_prime + i.to_bytes(2, "little"))
        for i in range(L)]
    s2 = [rej_bounded_poly(
        rho_prime + (L + i).to_bytes(2, "little"))
        for i in range(K)]
    return s1, s2


def expand_mask(rho_prime: bytes, kappa: int):
    polys = []
    for i in range(L):
        seed = rho_prime + (kappa + i).to_bytes(2, "little")
        data = hashlib.shake_256(seed).digest(640)
        bits = int.from_bytes(data, "little")
        coeffs = []
        for j in range(256):
            value = (bits >> (20 * j)) & ((1 << 20) - 1)
            coeffs.append((GAMMA1 - value) % Q)
        polys.append(coeffs)
    return polys


def sample_in_ball(seed: bytes):
    xof = hashlib.shake_256(seed)
    stream = xof.digest(4096)
    signs = int.from_bytes(stream[:8], "little")
    pos = 8
    coeffs = [0] * 256
    for i in range(256 - TAU, 256):
        while True:
            if pos >= len(stream):
                stream += xof.digest(4096)
            j = stream[pos]
            pos += 1
            if j <= i:
                break
        coeffs[i] = coeffs[j]
        coeffs[j] = 1 if signs & 1 else Q - 1
        signs >>= 1
    return coeffs


# --- rounding and hints ------------------------------------

def power2round(coeff):
    r = coeff % Q
    r0 = r % (1 << D_BITS)
    if r0 > (1 << (D_BITS - 1)):
        r0 -= 1 << D_BITS
    return (r - r0) >> D_BITS, r0 % Q


def decompose(coeff):
    r = coeff % Q
    r0 = r % (2 * GAMMA2)
    if r0 > GAMMA2:
        r0 -= 2 * GAMMA2
    if r - r0 == Q - 1:
        return 0, (r0 - 1) % Q
    return (r - r0) // (2 * GAMMA2), r0 % Q


def high_bits(poly):
    return [decompose(c)[0] for c in poly]


def low_bits(poly):
    return [center(decompose(c)[1]) for c in poly]


def make_hint(z_poly, r_poly):
    hints = []
    for zc, rc in zip(z_poly, r_poly):
        r1 = decompose(rc)[0]
        v1 = decompose((rc + zc) % Q)[0]
        hints.append(1 if r1 != v1 else 0)
    return hints


def use_hint(hints, r_poly):
    result = []
    for hint, rc in zip(hints, r_poly):
        r1, r0 = decompose(rc)
        r0 = center(r0)
        if hint == 1 and r0 > 0:
            result.append((r1 + 1) % 16)
        elif hint == 1 and r0 <= 0:
            result.append((r1 - 1) % 16)
        else:
            result.append(r1)
    return result


# --- packing ------------------------------------------------

def pack_bits(values, bits: int) -> bytes:
    total = 0
    for i, value in enumerate(values):
        total |= (value & ((1 << bits) - 1)) << (i * bits)
    return total.to_bytes(256 * bits // 8, "little")


def unpack_bits(data: bytes, bits: int):
    total = int.from_bytes(data, "little")
    mask = (1 << bits) - 1
    return [(total >> (i * bits)) & mask
            for i in range(256)]


def pack_t1(poly):
    return pack_bits(poly, 10)


def pack_t0(poly):
    return pack_bits([(1 << 12) - center(c) for c in poly],
                     13)


def pack_s(poly):
    return pack_bits([ETA - center(c) for c in poly], 4)


def pack_z(poly):
    return pack_bits([GAMMA1 - center(c) for c in poly],
                     20)


def pack_w1(poly):
    return pack_bits(poly, 4)


def pack_hints(hints):
    out = bytearray(OMEGA + K)
    index = 0
    for i, poly in enumerate(hints):
        for j, hint in enumerate(poly):
            if hint:
                out[index] = j
                index += 1
        out[OMEGA + i] = index
    return bytes(out)


def unpack_hints(data: bytes):
    hints = []
    start = 0
    for i in range(K):
        end = data[OMEGA + i]
        poly = [0] * 256
        for pos in range(start, end):
            poly[data[pos]] = 1
        hints.append(poly)
        start = end
    return hints


# --- keygen / sign / verify ---------------------------------

def keygen():
    seed = secrets.token_bytes(32)
    expanded = hashlib.shake_256(
        seed + bytes([K, L])).digest(128)
    rho, rho_prime, key_k = (expanded[:32],
                             expanded[32:96],
                             expanded[96:128])
    matrix = expand_a(rho)
    s1, s2 = expand_s(rho_prime)
    s1_ntt = [ntt(p) for p in s1]
    t = []
    for i in range(K):
        acc = [0] * 256
        for j in range(L):
            acc = poly_add(acc, poly_mul_ntt(
                matrix[i][j], s1_ntt[j]))
        t.append(poly_add(intt(acc), s2[i]))
    t1, t0 = [], []
    for poly in t:
        pairs = [power2round(c) for c in poly]
        t1.append([p[0] for p in pairs])
        t0.append([p[1] for p in pairs])
    pk = rho + b"".join(pack_t1(p) for p in t1)
    tr = hashlib.shake_256(pk).digest(64)
    sk = (rho + key_k + tr +
          b"".join(pack_s(p) for p in s1) +
          b"".join(pack_s(p) for p in s2) +
          b"".join(pack_t0(p) for p in t0))
    return pk, sk


def sign(sk: bytes, message: bytes) -> bytes:
    rho = sk[:32]
    key_k = sk[32:64]
    tr = sk[64:128]
    offset = 128
    s1 = [[(ETA - v) % Q for v in unpack_bits(
        sk[offset + 128 * i:offset + 128 * (i + 1)], 4)]
        for i in range(L)]
    offset += 128 * L
    s2 = [[(ETA - v) % Q for v in unpack_bits(
        sk[offset + 128 * i:offset + 128 * (i + 1)], 4)]
        for i in range(K)]
    offset += 128 * K
    t0 = [[((1 << 12) - v) % Q for v in unpack_bits(
        sk[offset + 416 * i:offset + 416 * (i + 1)], 13)]
        for i in range(K)]
    matrix = expand_a(rho)
    s1_ntt = [ntt(p) for p in s1]
    s2_ntt = [ntt(p) for p in s2]
    t0_ntt = [ntt(p) for p in t0]
    mu = hashlib.shake_256(
        tr + bytes([0, 0]) + message).digest(64)
    rho_prime = hashlib.shake_256(
        key_k + secrets.token_bytes(32) + mu).digest(64)
    kappa = 0
    while True:
        y = expand_mask(rho_prime, kappa)
        kappa += L
        y_ntt = [ntt(p) for p in y]
        w = []
        for i in range(K):
            acc = [0] * 256
            for j in range(L):
                acc = poly_add(acc, poly_mul_ntt(
                    matrix[i][j], y_ntt[j]))
            w.append(intt(acc))
        w1 = [high_bits(p) for p in w]
        c_tilde = hashlib.shake_256(
            mu + b"".join(pack_w1(p) for p in w1)
        ).digest(CTILDE_BYTES)
        c = sample_in_ball(c_tilde)
        c_ntt = ntt(c)
        cs1 = [intt(poly_mul_ntt(c_ntt, s1_ntt[i]))
               for i in range(L)]
        cs2 = [intt(poly_mul_ntt(c_ntt, s2_ntt[i]))
               for i in range(K)]
        ct0 = [intt(poly_mul_ntt(c_ntt, t0_ntt[i]))
               for i in range(K)]
        z = [poly_add(y[i], cs1[i]) for i in range(L)]
        if max(norm_inf(p) for p in z) >= GAMMA1 - BETA:
            continue
        r = [poly_sub(w[i], cs2[i]) for i in range(K)]
        if max(max(abs(v) for v in low_bits(p))
               for p in r) >= GAMMA2 - BETA:
            continue
        if max(norm_inf(p) for p in ct0) >= GAMMA2:
            continue
        hints = [make_hint(
            [(-c) % Q for c in ct0[i]],
            poly_add(r[i], ct0[i])) for i in range(K)]
        if sum(sum(p) for p in hints) > OMEGA:
            continue
        return (c_tilde +
                b"".join(pack_z(p) for p in z) +
                pack_hints(hints))


def verify(pk: bytes, message: bytes,
           signature: bytes) -> bool:
    rho = pk[:32]
    t1 = [unpack_bits(pk[32 + 320 * i:32 + 320 * (i + 1)],
                      10) for i in range(K)]
    c_tilde = signature[:CTILDE_BYTES]
    offset = CTILDE_BYTES
    z = [[(GAMMA1 - v) % Q for v in unpack_bits(
        signature[offset + 640 * i:
                  offset + 640 * (i + 1)], 20)]
        for i in range(L)]
    offset += 640 * L
    hints = unpack_hints(signature[offset:])
    if max(norm_inf(p) for p in z) >= GAMMA1 - BETA:
        return False
    matrix = expand_a(rho)
    tr = hashlib.shake_256(pk).digest(64)
    mu = hashlib.shake_256(
        tr + bytes([0, 0]) + message).digest(64)
    c = sample_in_ball(c_tilde)
    c_ntt = ntt(c)
    z_ntt = [ntt(p) for p in z]
    w_approx = []
    for i in range(K):
        acc = [0] * 256
        for j in range(L):
            acc = poly_add(acc, poly_mul_ntt(
                matrix[i][j], z_ntt[j]))
        t1_scaled = [(v << D_BITS) % Q for v in t1[i]]
        ct1 = intt(poly_mul_ntt(c_ntt, ntt(t1_scaled)))
        w_approx.append(poly_sub(intt(acc), ct1))
    w1 = [use_hint(hints[i], w_approx[i])
          for i in range(K)]
    c_tilde_check = hashlib.shake_256(
        mu + b"".join(pack_w1(p) for p in w1)
    ).digest(CTILDE_BYTES)
    return c_tilde_check == c_tilde


def ml_dsa_demo() -> dict:
    import time
    start = time.time()
    pk, sk = keygen()
    message = b"round 103 test message"
    signature = sign(sk, message)
    valid = verify(pk, message, signature)
    wrong = verify(pk, b"different message", signature)
    return {
        "parameter_set": "ML-DSA-65",
        "public_key_bytes": len(pk),
        "secret_key_bytes": len(sk),
        "signature_bytes": len(signature),
        "signature_valid": valid,
        "wrong_message_rejected": not wrong,
        "seconds": round(time.time() - start, 2),
    }
