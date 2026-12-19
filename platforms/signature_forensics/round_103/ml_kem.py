"""ML-KEM-768 (FIPS 203): lattice key encapsulation.

Module-LWE over R_q = Z_3329[x]/(x^256+1), k=3.
K-PKE public-key encryption plus the Fujisaki-Okamoto
transform with implicit rejection: a tampered
ciphertext decapsulates to a pseudorandom secret, not
an error. NTT arithmetic, SHAKE-based sampling,
centered binomial noise. Structured per FIPS 203;
verified by roundtrip and tamper tests here, not by
official test vectors.
"""
import hashlib
import secrets

Q = 3329
N = 256
K = 3
ETA1 = 2
ETA2 = 2
DU = 10
DV = 4

ZETAS = [pow(17, int(format(i, "07b")[::-1], 2), Q)
         for i in range(128)]


def ntt(poly):
    f = list(poly)
    i = 1
    length = 128
    while length >= 2:
        start = 0
        while start < 256:
            zeta = ZETAS[i]
            i += 1
            for j in range(start, start + length):
                t = zeta * f[j + length] % Q
                f[j + length] = (f[j] - t) % Q
                f[j] = (f[j] + t) % Q
            start += 2 * length
        length //= 2
    return f


def intt(poly):
    f = list(poly)
    i = 127
    length = 2
    while length <= 128:
        start = 0
        while start < 256:
            zeta = ZETAS[i]
            i -= 1
            for j in range(start, start + length):
                t = f[j]
                f[j] = (t + f[j + length]) % Q
                f[j + length] = zeta * (f[j + length] - t) % Q
            start += 2 * length
        length *= 2
    scale = pow(128, Q - 2, Q)
    return [c * scale % Q for c in f]


def multiply_ntts(f, g):
    h = [0] * 256
    for i in range(128):
        gamma = pow(17, 2 * int(format(i, "07b")[::-1], 2) + 1, Q)
        a0, a1 = f[2 * i], f[2 * i + 1]
        b0, b1 = g[2 * i], g[2 * i + 1]
        h[2 * i] = (a0 * b0 + a1 * b1 % Q * gamma) % Q
        h[2 * i + 1] = (a0 * b1 + a1 * b0) % Q
    return h


def poly_add(a, b):
    return [(x + y) % Q for x, y in zip(a, b)]


def poly_sub(a, b):
    return [(x - y) % Q for x, y in zip(a, b)]


def sample_ntt(seed: bytes):
    xof = hashlib.shake_128(seed)
    stream = xof.digest(4096)
    coeffs = []
    pos = 0
    while len(coeffs) < 256:
        if pos + 3 > len(stream):
            stream += xof.digest(4096)
        b0, b1, b2 = stream[pos:pos + 3]
        pos += 3
        d1 = b0 + 256 * (b1 % 16)
        d2 = b1 // 16 + 16 * b2
        if d1 < Q:
            coeffs.append(d1)
        if d2 < Q and len(coeffs) < 256:
            coeffs.append(d2)
    return coeffs


def sample_cbd(data: bytes, eta: int):
    bits = int.from_bytes(data, "little")
    coeffs = []
    for i in range(256):
        x = sum((bits >> (2 * i * eta + j)) & 1
                for j in range(eta))
        y = sum((bits >> (2 * i * eta + eta + j)) & 1
                for j in range(eta))
        coeffs.append((x - y) % Q)
    return coeffs


def prf(seed: bytes, nonce: int, eta: int) -> bytes:
    return hashlib.shake_256(
        seed + bytes([nonce])).digest(64 * eta)


def byte_encode(poly, d: int) -> bytes:
    bits = 0
    for i, coeff in enumerate(poly):
        value = coeff % (1 << d) if d < 12 else coeff % Q
        bits |= value << (i * d)
    return bits.to_bytes(32 * d, "little")


def byte_decode(data: bytes, d: int):
    bits = int.from_bytes(data, "little")
    mask = (1 << d) - 1
    return [((bits >> (i * d)) & mask) %
            (Q if d == 12 else (1 << d))
            for i in range(256)]


def compress(poly, d: int):
    return [round(c * (1 << d) / Q) % (1 << d)
            for c in poly]


def decompress(poly, d: int):
    return [round(c * Q / (1 << d)) % Q for c in poly]


def generate_matrix(rho: bytes):
    return [[sample_ntt(rho + bytes([j, i]))
             for j in range(K)] for i in range(K)]


def kpke_keygen(d: bytes):
    expanded = hashlib.sha3_512(d + bytes([K])).digest()
    rho, sigma = expanded[:32], expanded[32:]
    matrix = generate_matrix(rho)
    nonce = 0
    s = []
    for _ in range(K):
        s.append(ntt(sample_cbd(prf(sigma, nonce, ETA1),
                                ETA1)))
        nonce += 1
    e = []
    for _ in range(K):
        e.append(ntt(sample_cbd(prf(sigma, nonce, ETA1),
                                ETA1)))
        nonce += 1
    t = []
    for i in range(K):
        acc = e[i]
        for j in range(K):
            acc = poly_add(acc, multiply_ntts(
                matrix[i][j], s[j]))
        t.append(acc)
    ek = b"".join(byte_encode(p, 12) for p in t) + rho
    dk = b"".join(byte_encode(p, 12) for p in s)
    return ek, dk


def kpke_encrypt(ek: bytes, message: bytes,
                 randomness: bytes) -> bytes:
    t = [byte_decode(ek[384 * i:384 * (i + 1)], 12)
         for i in range(K)]
    rho = ek[384 * K:]
    matrix = generate_matrix(rho)
    nonce = 0
    r = []
    for _ in range(K):
        r.append(ntt(sample_cbd(
            prf(randomness, nonce, ETA1), ETA1)))
        nonce += 1
    e1 = []
    for _ in range(K):
        e1.append(sample_cbd(
            prf(randomness, nonce, ETA2), ETA2))
        nonce += 1
    e2 = sample_cbd(prf(randomness, nonce, ETA2), ETA2)
    u = []
    for i in range(K):
        acc = [0] * 256
        for j in range(K):
            acc = poly_add(acc, multiply_ntts(
                matrix[j][i], r[j]))
        u.append(poly_add(intt(acc), e1[i]))
    mu = decompress(byte_decode(message, 1), 1)
    v_acc = [0] * 256
    for i in range(K):
        v_acc = poly_add(v_acc,
                         multiply_ntts(t[i], r[i]))
    v = poly_add(poly_add(intt(v_acc), e2), mu)
    c1 = b"".join(byte_encode(compress(p, DU), DU)
                  for p in u)
    c2 = byte_encode(compress(v, DV), DV)
    return c1 + c2


def kpke_decrypt(dk: bytes, ciphertext: bytes) -> bytes:
    c1 = ciphertext[:32 * DU * K]
    c2 = ciphertext[32 * DU * K:]
    u = [decompress(byte_decode(
        c1[32 * DU * i:32 * DU * (i + 1)], DU), DU)
        for i in range(K)]
    v = decompress(byte_decode(c2, DV), DV)
    s = [byte_decode(dk[384 * i:384 * (i + 1)], 12)
         for i in range(K)]
    acc = [0] * 256
    for i in range(K):
        acc = poly_add(acc, multiply_ntts(s[i], ntt(u[i])))
    w = poly_sub(v, intt(acc))
    return byte_encode(compress(w, 1), 1)


def keygen():
    d = secrets.token_bytes(32)
    z = secrets.token_bytes(32)
    ek, dk_pke = kpke_keygen(d)
    dk = dk_pke + ek + hashlib.sha3_256(ek).digest() + z
    return ek, dk


def encapsulate(ek: bytes):
    m = secrets.token_bytes(32)
    expanded = hashlib.sha3_512(
        m + hashlib.sha3_256(ek).digest()).digest()
    shared, randomness = expanded[:32], expanded[32:]
    ciphertext = kpke_encrypt(ek, m, randomness)
    return shared, ciphertext


def decapsulate(dk: bytes, ciphertext: bytes) -> bytes:
    dk_pke = dk[:384 * K]
    ek = dk[384 * K:384 * K + 384 * K + 32]
    h = dk[384 * K + 384 * K + 32:
           384 * K + 384 * K + 64]
    z = dk[-32:]
    m = kpke_decrypt(dk_pke, ciphertext)
    expanded = hashlib.sha3_512(m + h).digest()
    shared, randomness = expanded[:32], expanded[32:]
    rejection = hashlib.shake_256(
        z + ciphertext).digest(32)
    reencrypted = kpke_encrypt(ek, m, randomness)
    if reencrypted == ciphertext:
        return shared
    return rejection


def ml_kem_demo() -> dict:
    import time
    start = time.time()
    ek, dk = keygen()
    shared_a, ciphertext = encapsulate(ek)
    shared_b = decapsulate(dk, ciphertext)
    tampered = bytes([ciphertext[0] ^ 1]) + ciphertext[1:]
    shared_tampered = decapsulate(dk, tampered)
    return {
        "parameter_set": "ML-KEM-768",
        "encapsulation_key_bytes": len(ek),
        "decapsulation_key_bytes": len(dk),
        "ciphertext_bytes": len(ciphertext),
        "shared_secrets_match": shared_a == shared_b,
        "tampered_implicit_rejection":
            shared_tampered != shared_a,
        "seconds": round(time.time() - start, 2),
    }
