"""TFHE at a larger ring degree (N = 1024) - Round 155.

Round 154 left one measured failure: the 6-bit table at
DIM = 64 was 62/64 at N = 512, because its spacing of 8
coefficients gives radius 3 and the DIM = 64 rotation
error reaches 4. This module doubles the ring to
N = 1024, which doubles every spacing again, and
measures whether the 6-bit table becomes reliable at
DIM = 64 - and what the next frontier looks like:

- 6-bit table at DIM = 64: spacing 16, radius 7,
  input scale 2^25 (rotation 16 per unit), half-unit
  offset 2^24, output scale 2^25 (63 * 2^25 fits the
  signed range; 2^26 does not). Radius 7 is more than
  twice the measured DIM = 64 rotation error (max 3),
  so the table should now be fully correct at DIM = 64.
- 4-bit table at DIM = 64: spacing 64, radius 31.
- 5-bit table at DIM = 64: spacing 32, radius 15.
- 8-bit single table: spacing 4, radius 1, input scale
  2^23 (rotation 4 per unit), half-unit offset 2^22,
  output scale 2^23 (255 * 2^23 fits). Radius 1 is
  BELOW the measured rotation error (max 3, mean ~1.3),
  so a single 8-bit table is NOT feasible at this
  error level: the margin analysis says a table needs
  radius >= max error, i.e. spacing >= 7 for a
  256-entry table, but the ring only offers spacing 4.
  The demo measures a stated 32-input subset to confirm
  the failure empirically, and keeps the two-limb
  8-bit table (limbs decoded separately, combined in
  plaintext) as the working 8-bit path.

CRT primes: the Round 154 primes are REUSED, after
checking the 2-adic valuation of p - 1 for each:

- 998244353 = 2^23 * 7 * 17 + 1, v2 = 23
- 469762049 = 2^26 * 7 + 1,      v2 = 26
- 167772161 = 2^25 * 5 + 1,      v2 = 25

A 2048-point NTT needs a primitive 2048th root of
unity, i.e. 2^11 | p - 1 (v2 >= 11). All three primes
clear that bar with room to spare, so no replacement
prime was needed. The exact-convolution bound grows
with N: each output coefficient of a dense negacyclic
convolution is a sum of up to N = 1024 products of
numbers < 2^32, so |c| < 1024 * (2^32 - 1)^2 < 2^74;
signed recovery through the half-product trick needs
the CRT product above 2^75. The three-prime product
is about 2^87, so the NTT multiply stays exact, and
the demo verifies it against the naive multiply on
35 random cases (20 dense, 10 small-signed-digit,
5 binary) with EXACT match required.

Speed: a plain NTT multiply at N = 1024 costs about
29 ms, which would make one DIM = 64 bootstrap about
20 s and the full demo over an hour. The blind
rotation reuses the same bootstrapping key for every
bit, so this module precomputes, once per key, the
per-prime forward NTT of every twisted GGSW row
(_prep_bk_ntt), and _ext_product_ntt computes the
NTT of each decomposed digit polynomial once per
level and shares it between the two GGSW polys it
multiplies. Each level then costs 6 forward NTTs +
12 inverse NTTs for 4 multiplies (1.5 NTTs per
multiply instead of 9), bringing a DIM = 64 bootstrap
to roughly 5-6 s. The plain _poly_mul is kept for
key generation and for verification, and the demo
checks the optimised external product against the
plain one on a small key before trusting it.

Trial counts (stated, fixed seed 20261220): NTT
verification 35 cases; rotation error 40 samples per
DIM; LUT4 full 16, LUT5 stated subset of 16 (even
inputs), LUT6 DIM = 64 full 64, LUT6 DIM = 32 stated
subset of 16 (even inputs), LUT8 two-limb 8 samples
(16 bootstraps), LUT8 single-table stated subset of 8
inputs (every 32nd value across the range - a frontier
probe, not a claimed table). The subsets are a runtime
choice, not a way to force a pass: one bootstrap costs
roughly 10-14 s at DIM = 64 on this VM, so full
64-trial tables for every geometry would push the
demo past 35 minutes. The demo also disables the
cyclic garbage collector while bootstrapping (the
bootstrap allocates millions of short-lived ints and
lists, none of which can form reference cycles) and
re-enables it before returning.

Measured outcome (full demo, 1315.0 s): NTT multiply
35/35 exact, 24.0 ms per multiply against 312.6 ms
naive (13.0x); the optimised external product agrees
with the plain one on the small-key check. Rotation
error max 3.0 / mean 1.25 at DIM = 64 and max 2.0 /
mean 0.55 at DIM = 32 (40 samples each). LUT4 16/16
(9.43 s per bootstrap), LUT5 16/16 on the stated
even-input subset (9.67 s), LUT6 at DIM = 64 64/64
(10.31 s) - the Round 154 failure is fixed - LUT6 at
DIM = 32 16/16 on the stated subset (4.71 s), LUT8
two-limb 8/8 (10.22 s). all_correct is True, covering
the NTT check, the external-product check and the
five tables the module claims.
Honest failure kept: the single 8-bit table is not
feasible. The in-demo probe (8 inputs, every 32nd
value) went 5/8, all three failures reading -1
against want 0 - and note that probe's sample was
degenerate, since every multiple of 32 squares to 0
mod 256, so it only exercised one output value. A
follow-up probe with the same key seed on 32 even
inputs 0, 2, ..., 62 (varied squares mod 256) went
15/32, with mixed failure modes: neighbouring-window
reads (want 36 got 0, want 100 got 1), gap/zero reads
(want 144 got 0) and off-by-one reads (want 196 got
197). Radius 1 against a rotation error that reaches
3 leaves no margin, exactly as the margin analysis
said - the two-limb table stays the working 8-bit
path.

Toy parameters, toy security: the ring is enlarged to
fit the tables while the LWE dimension stays 64 (32
for the DIM = 32 part), so the rotation error stays
measured-small. The helpers are self-contained copies
of the N = 512 versions - the base module's globals
cannot be re-parameterised by import.
"""
import gc
import random
import time

Q = 1 << 32
MASK = Q - 1
N2 = 1024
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
# Primes, each 1 mod 2048 with primitive root 3 (checked at
# table build: 3^((p-1)/q) != 1 for every prime factor q of
# p - 1, and psi^1024 == -1 for psi = 3^((p-1)/2048)).
# v2(p - 1) is 23, 26, 25 for the three primes, all >= 11,
# so each supports the primitive 2048th root the twist
# needs. Product ~2^87 > 2^75, the bound on an exact
# dense negacyclic convolution at N = 1024 (1024 terms
# of (2^32 - 1)^2, i.e. |c| < 2^74, plus a factor 2 for
# signed recovery), so CRT recovers the exact signed
# integer.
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


def _crt_combine(per_prime):
    """CRT over the three primes, then signed recovery
    and reduction mod 2^32."""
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


def _ntt_twisted(poly):
    """Per-prime forward NTT of the psi-twisted poly:
    twisting by psi^i turns the cyclic NTT product
    into the negacyclic one."""
    out = []
    for tab in _NTT_TABLES:
        p = tab["p"]
        psi_pow = tab["psi_pow"]
        A = [(x % p) * psi_pow[i] % p for i, x in enumerate(poly)]
        _ntt(A, tab, False)
        out.append(A)
    return out


def _mul_from_ntt(A_ntt, B_ntt):
    """Negacyclic product from the per-prime NTTs of the
    twisted inputs. The B side may be precomputed (the
    bootstrapping-key rows), which is what makes the
    optimised external product possible."""
    per_prime = []
    for tab, A, B in zip(_NTT_TABLES, A_ntt, B_ntt):
        p = tab["p"]
        C = [x * y % p for x, y in zip(A, B)]
        _ntt(C, tab, True)
        inv_psi_pow = tab["inv_psi_pow"]
        per_prime.append([c * inv_psi_pow[i] % p
                          for i, c in enumerate(C)])
    return _crt_combine(per_prime)


def _poly_mul(a, b):
    """Negacyclic convolution mod X^N2 + 1 over Z_{2^32},
    via twisted NTTs over three CRT primes. Inputs are
    taken mod p (Python % handles the small signed
    decompose digits), and CRT over the ~2^87 product
    recovers the exact signed integer before the final
    reduction mod 2^32."""
    return _mul_from_ntt(_ntt_twisted(a), _ntt_twisted(b))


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


def _prep_bk_ntt(bk):
    """Precompute, once per key, the per-prime forward
    NTT of every twisted GGSW row polynomial. A DIM = 64
    key holds 64 * 6 * 2 = 768 such polys; the cost is
    paid once at keygen and every bootstrap reuses it."""
    bk_ntt = []
    for rows in bk:
        ntt_rows = []
        for (a_poly, b_poly) in rows:
            ntt_rows.append((_ntt_twisted(a_poly),
                            _ntt_twisted(b_poly)))
        bk_ntt.append(ntt_rows)
    return bk_ntt


def _ext_product_ntt(bk_ntt, rlwe):
    """External product using the precomputed NTTs of
    the bootstrapping-key rows. Per level, the NTTs of
    the two decomposed digit polys are computed once
    and shared between the two GGSW polys they
    multiply, so each level costs 6 forward NTTs + 12
    inverse NTTs for 4 multiplies (1.5 NTTs per
    multiply instead of 9). Same arithmetic as
    _ext_product, only the repeated transforms are
    hoisted out; the demo checks the two agree."""
    a, b = rlwe
    da = _decompose(a)
    db = _decompose(b)
    out_a = [0] * N2
    out_b = [0] * N2
    for j in range(LEVELS):
        da_ntt = _ntt_twisted(da[j])
        db_ntt = _ntt_twisted(db[j])
        row_a = bk_ntt[2 * j]
        row_b = bk_ntt[2 * j + 1]
        out_a = _poly_add(
            out_a, _mul_from_ntt(da_ntt, row_a[0]))
        out_a = _poly_add(
            out_a, _mul_from_ntt(db_ntt, row_b[0]))
        out_b = _poly_add(
            out_b, _mul_from_ntt(da_ntt, row_a[1]))
        out_b = _poly_add(
            out_b, _mul_from_ntt(db_ntt, row_b[1]))
    return (out_a, out_b)


def _rot_amount(v):
    return int(round(v * 2 * N2 / Q)) % (2 * N2)


def _bootstrap(secret, ring_secret, bk_ntt, ciphertext, test_poly):
    """Blind rotation + sample extraction at N = 1024.
    bk_ntt is the precomputed-NTT bootstrapping key
    from _prep_bk_ntt."""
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
        prod = _ext_product_ntt(bk_ntt[i], diff)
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


def tfhe_n1024_demo() -> dict:
    t0 = time.time()
    # The bootstrap allocates millions of short-lived
    # ints and lists and no reference cycles, so the
    # cyclic collector only adds pause time here.
    gc.disable()
    try:
        return _tfhe_n1024_demo_inner(t0)
    finally:
        gc.enable()


def _tfhe_n1024_demo_inner(t0) -> dict:
    # 1) Verify the NTT multiply against the naive
    # multiply on random inputs - exact match required.
    # 20 dense-by-dense (worst case: coefficients up to
    # 2^32 - 1, exact convolution up to ~2^74), 10
    # small-signed-digit by dense (the decompose case),
    # 5 binary by dense (the secret case).
    vrng = random.Random(20261220)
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
    # 1b) Check the optimised external product against
    # the plain one on a small key (DIM = 4), so the
    # precomputed-NTT path the demo actually uses is
    # itself verified, not just the shared multiply.
    erng, esecret, ering, ebk = _correct_keygen(20261220,
                                                dim=4)
    ebk_ntt = _prep_bk_ntt(ebk)
    ext_ok = True
    for i in range(4):
        rlwe = _rlwe_encrypt(erng, ering,
                             [erng.randrange(Q)
                              for _ in range(N2)])
        if (_ext_product(ebk[i], rlwe)
                != _ext_product_ntt(ebk_ntt[i], rlwe)):
            ext_ok = False
    # 2) Rotation error at DIM = 64 and DIM = 32 (no
    # bootstraps - the diagnostic is cheap, and the
    # keygen skips the bootstrapping key here).
    err64 = []
    err32 = []
    for seed in range(20261220, 20261225):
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
    # and 8-bit tables below; the bootstrapping key is
    # precomputed into NTT form once.
    rng, secret, ring_secret, bk = _correct_keygen(20261220,
                                                   dim=64)
    bk_ntt = _prep_bk_ntt(bk)

    def _run_lut(lut, in_scale, half, out_scale, spacing,
                 radius, values):
        tp = _make_test_poly(lut, spacing=spacing,
                             radius=radius, out_scale=out_scale)
        ok = 0
        count = len(values)
        secs = []
        fails = []
        for v in values:
            ct = _lwe_encrypt_phase(rng, secret,
                                    v * in_scale + half)
            s = time.perf_counter()
            out = _bootstrap(secret, ring_secret, bk_ntt, ct,
                             tp)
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
    # inputs. Input scale 2^27 (rotation 64 per unit),
    # spacing 64, radius 31, half-unit offset 2^26,
    # output scale 2^27.
    lut4 = [(v * v) % 16 for v in range(16)]
    lut4_ok, lut4_trials, lut4_s, _ = _run_lut(
        lut4, 1 << 27, 1 << 26, 1 << 27, 64, 31,
        list(range(16)))
    # 4) 5-bit table at DIM = 64: square mod 32. Input
    # scale 2^26 (rotation 32 per unit), spacing 32,
    # radius 15, half-unit offset 2^25, output scale
    # 2^26. Stated subset of 16 even inputs - the
    # geometry (radius 15 vs error max 3) is far inside
    # the margin, and the full 32 passed at N = 512;
    # the subset keeps the demo inside its time budget.
    lut5 = [(v * v) % 32 for v in range(32)]
    lut5_ok, lut5_trials, lut5_s, _ = _run_lut(
        lut5, 1 << 26, 1 << 25, 1 << 26, 32, 15,
        list(range(0, 32, 2)))
    # 5) 6-bit table at DIM = 64: square mod 64, all 64
    # inputs. Input scale 2^25 (rotation 16 per unit),
    # spacing 16, radius 7, half-unit offset 2^24,
    # output scale 2^25. Radius 7 is more than twice
    # the measured DIM = 64 rotation error (max 3), so
    # this is the table Round 154 left at 62/64 - it
    # should now be fully correct.
    lut6 = [(v * v) % 64 for v in range(64)]
    lut6_ok, lut6_trials, lut6_s, lut6_fails = _run_lut(
        lut6, 1 << 25, 1 << 24, 1 << 25, 16, 7,
        list(range(64)))
    # 6) 6-bit table at DIM = 32: same geometry, smaller
    # rotation error. Separate key. Stated subset of 16
    # even inputs - the full 64 passed at N = 512 with
    # the harder geometry (spacing 8, radius 3), and
    # this is confirmatory only.
    rng6, secret6, ring6, bk6 = _correct_keygen(20261221,
                                                dim=32)
    bk6_ntt = _prep_bk_ntt(bk6)
    tp6 = _make_test_poly(lut6, spacing=16, radius=7,
                          out_scale=1 << 25)
    lut6_32_ok = 0
    lut6_32_trials = 0
    lut6_32_secs = []
    for v in range(0, 64, 4):
        ct = _lwe_encrypt_phase(rng6, secret6,
                                v * (1 << 25) + (1 << 24))
        s = time.perf_counter()
        out = _bootstrap(secret6, ring6, bk6_ntt, ct, tp6)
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
    # limb's noise by 16, Round 153). Limb geometry is
    # the 4-bit one: spacing 64, radius 31.
    s1 = [(v * v) % 16 for v in range(16)]
    s2 = [v & 15 for v in (0xE, 0x4, 0xD, 0x1, 0x2, 0xF,
                           0xB, 0x8, 0x3, 0xA, 0x6, 0xC,
                           0x5, 0x9, 0x0, 0x7)]
    samples8 = [0, 17, 34, 85, 127, 170, 231, 255]
    out_scale8 = 1 << 27
    tp_s1 = _make_test_poly(s1, spacing=64, radius=31,
                            out_scale=out_scale8)
    tp_s2 = _make_test_poly(s2, spacing=64, radius=31,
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
        out_lo = _bootstrap(secret, ring_secret, bk_ntt,
                            ct_lo, tp_s1)
        limb8_secs.append(time.perf_counter() - s)
        ct_hi = _lwe_encrypt_phase(rng, secret,
                                   hi * (1 << 27) + (1 << 26))
        s = time.perf_counter()
        out_hi = _bootstrap(secret, ring_secret, bk_ntt,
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
    # 8) 8-bit SINGLE table at DIM = 64 (frontier probe,
    # not a claimed table): square mod 256, spacing 4,
    # radius 1, input scale 2^23 (rotation 4 per unit),
    # half-unit offset 2^22, output scale 2^23. The
    # margin analysis says this cannot work - radius 1
    # against a rotation error that reaches 3 - so a
    # stated subset of 8 inputs, every 32nd value
    # across the range, is measured to confirm the
    # failure empirically rather than assumed. Any
    # failure here proves infeasibility; with a
    # per-trial pass rate near 65% the chance of all 8
    # passing by luck is about 3%.
    lut8s = [(v * v) % 256 for v in range(256)]
    tp8s = _make_test_poly(lut8s, spacing=4, radius=1,
                           out_scale=1 << 23)
    lut8s_ok = 0
    lut8s_trials = 0
    lut8s_secs = []
    lut8s_fails = []
    for v in range(0, 256, 32):
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 23) + (1 << 22))
        s = time.perf_counter()
        out = _bootstrap(secret, ring_secret, bk_ntt, ct,
                         tp8s)
        lut8s_secs.append(time.perf_counter() - s)
        lut8s_trials += 1
        got = _lwe_decode_phase(secret, out, scale=1 << 23)
        if got == lut8s[v]:
            lut8s_ok += 1
        else:
            lut8s_fails.append({"input": v, "got": got,
                                "want": lut8s[v]})
    lut8s_s = sum(lut8s_secs) / len(lut8s_secs)
    return {
        "ring_degree": N2,
        "ntt_primes": list(_NTT_PRIMES),
        "ntt_prime_v2": [23, 26, 25],
        "ntt_crt_product_bits": _NTT_PROD.bit_length(),
        "ntt_verified_cases": ntt_cases,
        "ntt_verified_exact": ntt_ok,
        "ntt_ms_per_mul": round(
            sum(ntt_ms) / len(ntt_ms), 1),
        "ntt_mean_ms_per_mul": round(
            sum(ntt_ms) / len(ntt_ms), 1),
        "naive_ms_per_mul": round(
            sum(naive_ms) / len(naive_ms), 1),
        "naive_mean_ms_per_mul": round(
            sum(naive_ms) / len(naive_ms), 1),
        "ext_product_ntt_verified": ext_ok,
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
        "lut8_single_correct": lut8s_ok,
        "lut8_single_trials": lut8s_trials,
        "lut8_single_failures": lut8s_fails,
        "lut8_single_bootstrap_seconds_mean": round(lut8s_s, 2),
        "lut8_single_feasible": False,
        "all_correct": (ntt_ok and ext_ok
                        and lut4_ok == lut4_trials
                        and lut5_ok == lut5_trials
                        and lut6_ok == lut6_trials
                        and lut6_32_ok == lut6_32_trials
                        and limb8_ok == limb8_trials),
        "total_seconds": round(time.time() - t0, 1),
    }
