"""TFHE at a larger ring degree (N = 512) - Round 154.

Round 153 moved the ring to N = 256, which doubled every
test-polynomial spacing and made the 4-bit table robust
and the 5-bit table work at DIM = 32. But the 5-bit table
at DIM = 64 (the dimension the 4-bit table uses) still
needs N = 512: at N = 256 the 5-bit spacing is 8 with
radius 3, while the DIM = 64 rotation error reaches 3
and its tail would cross the window edge. This module
enlarges the ring to N = 512 and measures what becomes
reliable:

- 5-bit table at DIM = 64: spacing 16, radius 7 - the
  same geometry as the robust 4-bit table at N = 256.
  Input scale 2^26 (rotation 16 per unit), half-unit
  offset 2^25, output scale 2^26 (31 * 2^26 fits in the
  signed range).
- 6-bit table: spacing 8, radius 3, input scale 2^25
  (rotation 8 per unit), half-unit offset 2^24, output
  scale 2^25 (63 * 2^25 = 2^31 - 2^25 fits; 2^26 does
  not). The DIM = 64 rotation error is the same
  distribution as at N = 256 (each blind-rotation term
  rounds to the nearest coefficient, so the error does
  not scale with N), and radius 3 sits on its tail - so
  the 6-bit table is measured at DIM = 64 and at
  DIM = 32, and whatever failure rate shows up is
  reported, not tuned away.

The naive O(N^2) polynomial multiply would cost about
115 ms per call at N = 512, roughly 38 s per bootstrap
and 40 minutes for the demo. This module replaces it
with an NTT-based negacyclic convolution: three CRT
primes (998244353, 469762049, 167772161), each with a
primitive 1024nd root of unity, twist the inputs by
powers of that root so a cyclic NTT of length 512 gives
the negacyclic product, then CRT-combine and reduce
mod 2^32. The three-prime product is about 2^87, above
the 2^73 bound on an exact dense-by-dense negacyclic
convolution (512 terms of (2^32 - 1)^2), so the result
is exact, and the demo verifies the NTT multiply
against the naive multiply on random inputs - it must
match exactly, not approximately. Measured in the demo:
35/35 cases exact (20 dense, 10 small-digit, 5 binary),
13.1 ms per multiply against 94.1 ms naive (7.2x faster).

Measured outcome (full demo, 1187.5 s): rotation error
max 3.0 / mean 1.3 at DIM = 64 and max 3.0 / mean 1.03
at DIM = 32 (40 samples each). 4-bit 16/16, 5-bit at
DIM = 64 32/32, 8-bit limbs 8/8 - the N = 512 goal is
met. 6-bit at DIM = 64 is 62/64: inputs 3 and 6 both
read 0 (want 9 and 36), i.e. the rotation landed on a
gap coefficient, an error of 4 against radius 3 - the
predicted tail failure, measured not tuned away. 6-bit
at DIM = 32 is 64/64. Per-bootstrap mean 7.3-8.0 s at
DIM = 64, 3.59 s at DIM = 32.

Toy parameters, toy security: the ring is enlarged to
fit the tables while the LWE dimension stays 64 (32
for the DIM = 32 part), so the rotation error stays
measured-small. The helpers are self-contained copies
of the N = 256 versions - the base module's globals
cannot be re-parameterised by import.
"""
import random
import time

Q = 1 << 32
MASK = Q - 1
N2 = 512
BG = 1 << 11
LEVELS = 3
HALF_BG = BG // 2
SIG = 1 << 29


def _signed(x):
    x &= MASK
    return x - Q if x >= (1 << 31) else x


def _poly_add(a, b):
    return [(x + y) & MASK for x, y in zip(a, b)]


def _poly_sub(a, b):
    return [(x - y) & MASK for x, y in zip(a, b)]


# ------------------------------------------------------------------
# NTT-based negacyclic convolution mod X^N2 + 1 over Z_{2^32}.
#
# Primes, each 1 mod 1024 with primitive root 3 (checked at
# table build: 3^((p-1)/q) != 1 for every prime factor q of
# p - 1, and psi^512 == -1 for psi = 3^((p-1)/1024)).
# Product ~2^87 > 2^73, the bound on an exact dense negacyclic
# convolution, so CRT recovers the exact signed integer.
# ------------------------------------------------------------------
_NTT_PRIMES = (998244353, 469762049, 167772161)
_NTT_G = 3
_NTT_PHI = {998244353: (2, 7, 17), 469762049: (2, 7),
            167772161: (2, 5)}


def _build_ntt_table(p):
    n = N2
    for q in _NTT_PHI[p]:
        assert pow(_NTT_G, (p - 1) // q, p) != 1
    assert (p - 1) % (2 * n) == 0
    psi = pow(_NTT_G, (p - 1) // (2 * n), p)
    assert pow(psi, n, p) == p - 1
    assert pow(psi, 2 * n, p) == 1
    rev = [0] * n
    bits = n.bit_length() - 1
    for i in range(n):
        r = 0
        x = i
        for _ in range(bits):
            r = (r << 1) | (x & 1)
            x >>= 1
        rev[i] = r
    psi_pow = [1] * n
    inv_psi = pow(psi, p - 2, p)
    inv_psi_pow = [1] * n
    for i in range(1, n):
        psi_pow[i] = psi_pow[i - 1] * psi % p
        inv_psi_pow[i] = inv_psi_pow[i - 1] * inv_psi % p
    fwd = {}
    inv = {}
    length = 2
    while length <= n:
        wlen = pow(_NTT_G, (p - 1) // length, p)
        wlen_inv = pow(wlen, p - 2, p)
        pw = [1] * (length // 2)
        pi = [1] * (length // 2)
        for j in range(1, length // 2):
            pw[j] = pw[j - 1] * wlen % p
            pi[j] = pi[j - 1] * wlen_inv % p
        fwd[length] = pw
        inv[length] = pi
        length <<= 1
    return {"p": p, "rev": rev, "fwd": fwd, "inv": inv,
            "n_inv": pow(n, p - 2, p),
            "psi_pow": psi_pow, "inv_psi_pow": inv_psi_pow}


_NTT_TABLES = [_build_ntt_table(p) for p in _NTT_PRIMES]
_NTT_PROD = _NTT_PRIMES[0] * _NTT_PRIMES[1] * _NTT_PRIMES[2]
_NTT_CRT = []
for _p in _NTT_PRIMES:
    _m = _NTT_PROD // _p
    _NTT_CRT.append((_m * pow(_m, -1, _p)) % _NTT_PROD)


def _ntt(a, tab, inverse):
    p = tab["p"]
    rev = tab["rev"]
    n = len(a)
    for i in range(n):
        j = rev[i]
        if i < j:
            a[i], a[j] = a[j], a[i]
    stages = tab["inv"] if inverse else tab["fwd"]
    length = 2
    while length <= n:
        wlen = stages[length]
        half = length >> 1
        for i in range(0, n, length):
            for j in range(half):
                u = a[i + j]
                v = a[i + j + half] * wlen[j] % p
                s = u + v
                if s >= p:
                    s -= p
                a[i + j] = s
                d = u - v
                if d < 0:
                    d += p
                a[i + j + half] = d
        length <<= 1
    if inverse:
        ninv = tab["n_inv"]
        for i in range(n):
            a[i] = a[i] * ninv % p


def _poly_mul(a, b):
    """Negacyclic convolution mod X^N2 + 1 over Z_{2^32},
    via twisted NTTs over three CRT primes. Inputs are
    taken mod p (Python % handles the small signed
    decompose digits), the twist by psi^i turns the
    cyclic NTT product into the negacyclic one, and CRT
    over the ~2^87 product recovers the exact signed
    integer before the final reduction mod 2^32."""
    per_prime = []
    for tab in _NTT_TABLES:
        p = tab["p"]
        psi_pow = tab["psi_pow"]
        inv_psi_pow = tab["inv_psi_pow"]
        A = [(x % p) * psi_pow[i] % p for i, x in enumerate(a)]
        B = [(x % p) * psi_pow[i] % p for i, x in enumerate(b)]
        _ntt(A, tab, False)
        _ntt(B, tab, False)
        C = [x * y % p for x, y in zip(A, B)]
        _ntt(C, tab, True)
        per_prime.append([c * inv_psi_pow[i] % p
                          for i, c in enumerate(C)])
    c0, c1, c2 = per_prime
    t0, t1, t2 = _NTT_CRT
    prod = _NTT_PROD
    half = prod // 2
    out = []
    for i in range(N2):
        x = (c0[i] * t0 + c1[i] * t1 + c2[i] * t2) % prod
        if x > half:
            x -= prod
        out.append(x & MASK)
    return out


def _poly_mul_naive(a, b):
    """Reference O(N^2) multiply, used only to verify
    the NTT multiply exactly."""
    out = [0] * N2
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            k = i + j
            if k < N2:
                out[k] = (out[k] + ai * bj) & MASK
            else:
                out[k - N2] = (out[k - N2] - ai * bj) & MASK
    return out


def _poly_rot(p, k):
    """Multiply by X^k mod X^N2 + 1; the exponent lives
    in Z_{2N2}."""
    r = k % (2 * N2)
    neg = r >= N2
    if neg:
        r -= N2
    if r == 0:
        return [(-v) & MASK for v in p] if neg else list(p)
    out = [0] * N2
    for i, v in enumerate(p):
        j = i + r
        if j < N2:
            out[j] = v
        else:
            out[j - N2] = (-v) & MASK
    if neg:
        out = [(-v) & MASK for v in out]
    return out


def _decompose(poly):
    digits = [[0] * N2 for _ in range(LEVELS)]
    for i, v in enumerate(poly):
        x = _signed(v)
        for j in range(LEVELS):
            r = x % BG
            if r >= HALF_BG:
                r -= BG
            digits[j][i] = r
            x = (x - r) // BG
    return digits


def _rlwe_encrypt(rng, secret, msg_poly, err=16):
    a = [rng.randrange(Q) for _ in range(N2)]
    e = [rng.randint(-err, err) for _ in range(N2)]
    b = _poly_add(_poly_add(_poly_mul(a, secret), msg_poly),
                  [x & MASK for x in e])
    return (a, b)


def _ggsw_encrypt(rng, secret, bit, err=16):
    rows = []
    for j in range(LEVELS):
        gadget = [0] * N2
        gadget[0] = (bit * (BG ** j)) & MASK
        a0 = [rng.randrange(Q) for _ in range(N2)]
        a = _poly_add(a0, gadget)
        e = [rng.randint(-err, err) for _ in range(N2)]
        b = _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e])
        rows.append((a, b))
        a0 = [rng.randrange(Q) for _ in range(N2)]
        e = [rng.randint(-err, err) for _ in range(N2)]
        b = _poly_add(
            _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e]),
            gadget)
        rows.append((a0, b))
    return rows


def _ext_product(ggsw, rlwe):
    a, b = rlwe
    da = _decompose(a)
    db = _decompose(b)
    out_a = [0] * N2
    out_b = [0] * N2
    for j in range(LEVELS):
        out_a = _poly_add(out_a,
                          _poly_mul(da[j], ggsw[2 * j][0]))
        out_a = _poly_add(out_a,
                          _poly_mul(db[j], ggsw[2 * j + 1][0]))
        out_b = _poly_add(out_b,
                          _poly_mul(da[j], ggsw[2 * j][1]))
        out_b = _poly_add(out_b,
                          _poly_mul(db[j], ggsw[2 * j + 1][1]))
    return (out_a, out_b)


def _rot_amount(v):
    return int(round(v * 2 * N2 / Q)) % (2 * N2)


def _bootstrap(secret, ring_secret, bk, ciphertext, test_poly):
    """Blind rotation + sample extraction at N = 512."""
    a, b = ciphertext
    acc = ([0] * N2, list(test_poly))
    acc = (_poly_rot(acc[0], -_rot_amount(b)),
           _poly_rot(acc[1], -_rot_amount(b)))
    dim = len(secret)
    for i in range(dim):
        k = _rot_amount(a[i])
        if k == 0:
            continue
        rot_acc = (_poly_rot(acc[0], k), _poly_rot(acc[1], k))
        diff = (_poly_sub(rot_acc[0], acc[0]),
                _poly_sub(rot_acc[1], acc[1]))
        prod = _ext_product(bk[i], diff)
        acc = (_poly_add(acc[0], prod[0]),
               _poly_add(acc[1], prod[1]))
    a_out = [0] * dim
    a_out[0] = acc[0][0]
    for i in range(1, dim):
        a_out[i] = (-acc[0][N2 - i]) & MASK
    return (a_out, acc[1][0])


def _correct_keygen(seed, dim=64, with_bk=True):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(dim)]
    ring_secret = list(secret) + [0] * (N2 - dim)
    bk = ([_ggsw_encrypt(rng, ring_secret, bit)
           for bit in secret] if with_bk else None)
    return rng, secret, ring_secret, bk


def _lwe_encrypt_phase(rng, secret, msg, err=16):
    a = [rng.randrange(Q) for _ in range(len(secret))]
    e = rng.randint(-err, err)
    b = (sum(x * y for x, y in zip(a, secret)) + msg + e) & MASK
    return (a, b)


def _lwe_decode_phase(secret, ciphertext, scale=None):
    if scale is None:
        scale = SIG
    a, b = ciphertext
    phase = _signed((b - sum(x * y for x, y in zip(a, secret)))
                    & MASK)
    return round(phase / scale)


def _rotation_error(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret)."""
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    true_rot = -phase * 2 * N2 / Q
    applied = -_rot_amount(b)
    for i in range(len(secret)):
        if secret[i]:
            applied += _rot_amount(a[i])
    diff = (applied - true_rot) % (2 * N2)
    if diff > N2:
        diff -= 2 * N2
    return diff


def _make_test_poly(lut, spacing, radius, out_scale=None):
    """Test polynomial with a window around each centre
    spacing*w + spacing//2 holding lut[w] * out_scale.
    The half-spacing shift keeps every window inside
    [1, N2 - 1], so none wraps around position 0 (the
    negacyclic sign flip, Round 152)."""
    if out_scale is None:
        out_scale = SIG
    poly = [0] * N2
    for w, val in enumerate(lut):
        centre = spacing * w + spacing // 2
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N2] = val * out_scale
    return poly


def tfhe_n512_demo() -> dict:
    t0 = time.time()
    # 1) Verify the NTT multiply against the naive
    # multiply on random inputs - exact match required.
    # 20 dense-by-dense (worst case: coefficients up to
    # 2^32 - 1, exact convolution up to ~2^73), 10
    # small-signed-digit by dense (the decompose case),
    # 5 binary by dense (the secret case).
    vrng = random.Random(20261214)
    ntt_cases = 0
    ntt_ok = True
    ntt_ms = []
    naive_ms = []
    for _ in range(20):
        a = [vrng.randrange(Q) for _ in range(N2)]
        b = [vrng.randrange(Q) for _ in range(N2)]
        s = time.perf_counter()
        want = _poly_mul_naive(a, b)
        naive_ms.append((time.perf_counter() - s) * 1000.0)
        s = time.perf_counter()
        got = _poly_mul(a, b)
        ntt_ms.append((time.perf_counter() - s) * 1000.0)
        ntt_cases += 1
        if got != want:
            ntt_ok = False
    for _ in range(10):
        a = [vrng.randint(-1024, 1024) for _ in range(N2)]
        b = [vrng.randrange(Q) for _ in range(N2)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    for _ in range(5):
        a = [vrng.randrange(2) for _ in range(N2)]
        b = [vrng.randrange(Q) for _ in range(N2)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    # 2) Rotation error at DIM = 64 and DIM = 32 (no
    # bootstraps - the diagnostic is cheap, and the
    # keygen skips the bootstrapping key here).
    err64 = []
    err32 = []
    for seed in range(20261214, 20261219):
        rng, secret, _, _ = _correct_keygen(seed, dim=64,
                                            with_bk=False)
        for _ in range(8):
            ct = _lwe_encrypt_phase(rng, secret,
                                    rng.randrange(16) * (1 << 27))
            err64.append(_rotation_error(secret, ct))
        rng32, secret32, _, _ = _correct_keygen(
            seed, dim=32, with_bk=False)
        for _ in range(8):
            ct = _lwe_encrypt_phase(rng32, secret32,
                                    rng.randrange(32) * (1 << 26))
            err32.append(_rotation_error(secret32, ct))
    max64 = max(abs(e) for e in err64)
    mean64 = sum(abs(e) for e in err64) / len(err64)
    max32 = max(abs(e) for e in err32)
    mean32 = sum(abs(e) for e in err32) / len(err32)
    # Shared DIM = 64 key for the 4-bit, 5-bit, 6-bit
    # and 8-bit tables below.
    rng, secret, ring_secret, bk = _correct_keygen(20261214,
                                                   dim=64)

    def _run_lut(lut, in_scale, half, out_scale, spacing,
                 radius, count):
        tp = _make_test_poly(lut, spacing=spacing,
                             radius=radius, out_scale=out_scale)
        ok = 0
        secs = []
        fails = []
        for v in range(count):
            ct = _lwe_encrypt_phase(rng, secret,
                                    v * in_scale + half)
            s = time.perf_counter()
            out = _bootstrap(secret, ring_secret, bk, ct, tp)
            secs.append(time.perf_counter() - s)
            got = _lwe_decode_phase(secret, out,
                                    scale=out_scale)
            if got == lut[v]:
                ok += 1
            else:
                fails.append({"input": v, "got": got,
                              "want": lut[v]})
        return ok, count, sum(secs) / len(secs), fails

    # 3) 4-bit table at DIM = 64: square mod 16, all 16
    # inputs. Input scale 2^27 (rotation 32 per unit),
    # spacing 32, radius 15, half-unit offset 2^26,
    # output scale 2^27.
    lut4 = [(v * v) % 16 for v in range(16)]
    lut4_ok, lut4_trials, lut4_s, _ = _run_lut(
        lut4, 1 << 27, 1 << 26, 1 << 27, 32, 15, 16)
    # 4) 5-bit table at DIM = 64: square mod 32, all 32
    # inputs. Input scale 2^26 (rotation 16 per unit),
    # spacing 16, radius 7, half-unit offset 2^25,
    # output scale 2^26.
    lut5 = [(v * v) % 32 for v in range(32)]
    lut5_ok, lut5_trials, lut5_s, _ = _run_lut(
        lut5, 1 << 26, 1 << 25, 1 << 26, 16, 7, 32)
    # 5) 6-bit table at DIM = 64: square mod 64, all 64
    # inputs. Input scale 2^25 (rotation 8 per unit),
    # spacing 8, radius 3, half-unit offset 2^24,
    # output scale 2^25. Radius 3 sits on the tail of
    # the DIM = 64 rotation error, so failures here are
    # measured and kept, not tuned away.
    lut6 = [(v * v) % 64 for v in range(64)]
    lut6_ok, lut6_trials, lut6_s, lut6_fails = _run_lut(
        lut6, 1 << 25, 1 << 24, 1 << 25, 8, 3, 64)
    # 6) 6-bit table at DIM = 32: same geometry, smaller
    # rotation error. Separate key.
    rng6, secret6, ring6, bk6 = _correct_keygen(20261215,
                                                dim=32)
    tp6 = _make_test_poly(lut6, spacing=8, radius=3,
                          out_scale=1 << 25)
    lut6_32_ok = 0
    lut6_32_trials = 0
    lut6_32_secs = []
    for v in range(64):
        ct = _lwe_encrypt_phase(rng6, secret6,
                                v * (1 << 25) + (1 << 24))
        s = time.perf_counter()
        out = _bootstrap(secret6, ring6, bk6, ct, tp6)
        lut6_32_secs.append(time.perf_counter() - s)
        lut6_32_trials += 1
        if _lwe_decode_phase(secret6, out,
                             scale=1 << 25) == lut6[v]:
            lut6_32_ok += 1
    lut6_32_s = sum(lut6_32_secs) / len(lut6_32_secs)
    # 7) 8-bit LUT from two 4-bit limbs at DIM = 64:
    # F(x) = S1(x mod 16) + 16 * S2(x // 16). Each limb
    # outputs at 2^27 and is decoded separately; the
    # two decoded values are combined in plaintext (a
    # homomorphic combine would multiply the high
    # limb's noise by 16, Round 153).
    s1 = [(v * v) % 16 for v in range(16)]
    s2 = [v & 15 for v in (0xE, 0x4, 0xD, 0x1, 0x2, 0xF,
                           0xB, 0x8, 0x3, 0xA, 0x6, 0xC,
                           0x5, 0x9, 0x0, 0x7)]
    samples8 = [0, 17, 34, 85, 127, 170, 231, 255]
    out_scale8 = 1 << 27
    tp_s1 = _make_test_poly(s1, spacing=32, radius=15,
                            out_scale=out_scale8)
    tp_s2 = _make_test_poly(s2, spacing=32, radius=15,
                            out_scale=out_scale8)
    limb8_ok = 0
    limb8_trials = 0
    limb8_secs = []
    for x in samples8:
        lo = x % 16
        hi = x // 16
        ct_lo = _lwe_encrypt_phase(rng, secret,
                                   lo * (1 << 27) + (1 << 26))
        s = time.perf_counter()
        out_lo = _bootstrap(secret, ring_secret, bk,
                            ct_lo, tp_s1)
        limb8_secs.append(time.perf_counter() - s)
        ct_hi = _lwe_encrypt_phase(rng, secret,
                                   hi * (1 << 27) + (1 << 26))
        s = time.perf_counter()
        out_hi = _bootstrap(secret, ring_secret, bk,
                            ct_hi, tp_s2)
        limb8_secs.append(time.perf_counter() - s)
        got_lo = _lwe_decode_phase(secret, out_lo,
                                   scale=out_scale8)
        got_hi = _lwe_decode_phase(secret, out_hi,
                                   scale=out_scale8)
        got = got_lo + 16 * got_hi
        want = s1[lo] + 16 * s2[hi]
        limb8_trials += 1
        if got == want:
            limb8_ok += 1
    limb8_s = sum(limb8_secs) / len(limb8_secs)
    return {
        "ring_degree": N2,
        "ntt_primes": list(_NTT_PRIMES),
        "ntt_crt_product_bits": _NTT_PROD.bit_length(),
        "ntt_verified_cases": ntt_cases,
        "ntt_verified_exact": ntt_ok,
        "ntt_mean_ms_per_mul": round(
            sum(ntt_ms) / len(ntt_ms), 1),
        "naive_mean_ms_per_mul": round(
            sum(naive_ms) / len(naive_ms), 1),
        "rotation_error_dim64_samples": len(err64),
        "rotation_error_dim64_max_abs": round(max64, 2),
        "rotation_error_dim64_mean_abs": round(mean64, 2),
        "rotation_error_dim32_samples": len(err32),
        "rotation_error_dim32_max_abs": round(max32, 2),
        "rotation_error_dim32_mean_abs": round(mean32, 2),
        "lut4_correct": lut4_ok,
        "lut4_trials": lut4_trials,
        "lut4_bootstrap_seconds_mean": round(lut4_s, 2),
        "lut5_correct": lut5_ok,
        "lut5_trials": lut5_trials,
        "lut5_bootstrap_seconds_mean": round(lut5_s, 2),
        "lut6_dim64_correct": lut6_ok,
        "lut6_dim64_trials": lut6_trials,
        "lut6_dim64_failures": lut6_fails,
        "lut6_dim64_bootstrap_seconds_mean": round(lut6_s, 2),
        "lut6_dim32_correct": lut6_32_ok,
        "lut6_dim32_trials": lut6_32_trials,
        "lut6_dim32_bootstrap_seconds_mean": round(lut6_32_s, 2),
        "lut8_correct": limb8_ok,
        "lut8_trials": limb8_trials,
        "lut8_bootstrap_seconds_mean": round(limb8_s, 2),
        "lut8_combine": "plaintext (limbs decoded separately)",
        "all_correct": (ntt_ok
                        and lut4_ok == lut4_trials
                        and lut5_ok == lut5_trials
                        and lut6_ok == lut6_trials
                        and lut6_32_ok == lut6_32_trials
                        and limb8_ok == limb8_trials),
        "total_seconds": round(time.time() - t0, 1),
    }
