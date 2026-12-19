"""TFHE at N = 4096 - Round 158.

Round 157 ran the larger-ring attack at N = 2048 and
found the single-table 8-bit LUT feasible ONLY with
the error-feedback rotation correction: with
independent rounding the radius-3 windows sit exactly
on the rotation error max (3.0), and one of twelve
inputs read a gap; with the correction the error
drops to max 0.0 and the same twelve inputs pass
12/12. Doubling N again is the margin buy: at
N = 4096 the 8-bit table spacing doubles to 16 and
the window radius to 7, so even the uncorrected
error max of 3.0 would leave margin - IF the error
stays at 3.0. This module measures exactly that.

Ring and NTT. N = 4096 needs an 8192-point NTT, i.e.
a primitive 8192th root of unity, i.e. 2^13 | p - 1
(v2 >= 13). The Round 155 primes are reused after
checking the 2-adic bar:

- 998244353 = 2^23 * 7 * 17 + 1, v2 = 23
- 469762049 = 2^26 * 7 + 1,      v2 = 26
- 167772161 = 2^25 * 5 + 1,      v2 = 25

All three clear v2 >= 13 with room to spare. The
exact-convolution bound grows with N: each output
coefficient of a dense negacyclic convolution is a
sum of up to N = 4096 products of numbers < 2^32, so
|c| < 4096 * (2^32 - 1)^2 < 2^76; signed recovery
through the half-product trick needs the CRT product
above 2^77. The three-prime product is about 2^87,
so the NTT multiply stays exact, and the demo
verifies it against the naive multiply on a MODEST
set of 12 random cases (6 dense, 4
small-signed-digit, 2 binary) with EXACT match
required - the naive multiply at N = 4096 costs
about 5 s per case in pure Python, so the count
stays small.

Window geometry. A table with T entries over a ring
of degree N has spacing 2N / T, and the windows tile
the ring with radius spacing // 2 - 1 around
half-spacing centres. For the 8-bit single table
(T = 256): spacing 16 at N = 4096 (was 8 at
N = 2048), radius 7 (was 3). Input scale 2^23
(rotation 16 per unit), half-unit offset 2^22,
output scale 2^23 (255 * 2^23 fits the signed
range). Radius 7 is more than twice the N = 2048
rotation error max of 3.0, so the margin analysis
says the corrected table should pass with real
margin, and even the uncorrected table would pass
unless the error grows past 7.

Rotation error vs N. The per-term rounding error is
round(v * 2N / Q) - v * 2N / Q, each term uniform in
[-0.5, 0.5] coefficients, and the total is a sum over
1 + popcount(secret) ~= 33 such terms. Nothing in
that sum depends on N except through the fractional
grid (v / 2^19 at N = 4096 vs v / 2^20 at N = 2048),
which stays uniform either way - so the hypothesis,
stated before measuring, is that the error
distribution does NOT shrink with N: max ~3.0 /
mean ~1.2 again. The demo measures 24 samples to
check, baseline and error-feedback-corrected on the
same ciphertexts.

Gadget. BG = 256, 4 levels, carried forward from
Rounds 155-157. At N = 4096 the noise model scales
as sqrt(N) and the ramp probe re-measures it; the
finer gadget keeps the external-product noise far
below the 8-bit table's tolerance, so any
single-table failure here is a rotation failure, not
a noise failure.

Trial counts (stated, fresh fixed seed 20261221):
NTT verification 12 cases; rotation error 24
samples baseline + 24 corrected (same ciphertexts);
ramp noise probe 2 bootstraps; LUT6 control
2 bootstraps; LUT8 single table 2 bootstraps with
the error-feedback bootstrap. The demo disables the
cyclic garbage collector while bootstrapping, as in
Rounds 155-157. Per-bootstrap cost roughly doubles
from N = 2048 (~31 s), so the demo runs roughly
ten to twelve minutes.

Measured outcome (full demo, 1155.0 s, seed
20261221, DIM = 64, 6 bootstraps): NTT multiply
12/12 exact, 232.5 ms per multiply against
10567.7 ms naive (45.5x). Absolute times ran about
2x the isolated measurements (a lone NTT multiply
measured 139.2 ms vs 3394.9 ms naive in a quiet
smoke test), consistent with heavy parallel load
during the run; the speedup ratio is the stable
quantity. Rotation error at DIM = 64: max 3.0 /
mean 1.0 over 24 samples - it STAYS, exactly as
hypothesised (N = 2048: max 3.0 / mean 1.18);
doubling N again does not shrink the rotation
error. The error-feedback correction moves it to
max 0.0 / mean 0.0 on the same 24 ciphertexts.
Ramp noise: std 1.242 / max 1.521 coefficients
(model 0.943, measured/model 1.32) - the sqrt(N)
noise growth from N = 2048 (std 0.887) is as
modelled. LUT6 control 2/2. Single-table LUT8
with the error-feedback bootstrap 2/2 (inputs 113
and 231) - with radius 7 against an error max of
3.0, the table now has real margin even before
the correction. all_correct is True, covering the
apparatus (NTT check, external-product check,
decomposition, LUT6 control).

Caveat on runtime: the demo took 1155.0 s
(19.25 min), over the ~12 min target. The overrun
is time, not scope: every stated count was run in
full (12 NTT cases, 24 rotation samples, 6
bootstraps). Keygen plus bootstrapping-key NTT
precomputation took 341.9 s and the first ramp
bootstrap took 207.69 s against ~85 s for the
other five, both consistent with the parallel load
during the run; a quiet rerun should land closer
to the target. The per-bootstrap mean of 107.91 s
is therefore load-inflated and should not be
quoted as the N = 4096 steady-state cost - the
last five bootstraps average 88.4 s.

Reuse note. The degree-independent pieces are
imported: the constants Q / MASK / SIG, the scalar
helpers _signed / _poly_add / _poly_sub, and the LWE
phase helpers _lwe_encrypt_phase /
_lwe_decode_phase from tfhe_n1024, and the
degree-parameterised NTT table builder
_build_ntt_table plus the generic _ntt from
tfhe_n2048. The remaining pieces (_crt_combine,
_ntt_twisted, _poly_mul, _poly_mul_naive, keygen,
bootstrap, rotation diagnostics) close over the
N = 2048 module globals in tfhe_n2048, so they are
adapted here with the ring degree as the module
constant N = 4096, mirroring the Round 157 reuse
note. The corrected bootstrap mirrors the baseline
loop exactly - every bit runs a CMUX unless its
rotation is 0 - so the two LUT8 arms would differ
only in the rotation amounts.

Toy parameters, toy security: same as Rounds 155-157
(4096 ring, LWE dimension 64).
"""
import gc
import math
import random
import time

from platforms.signature_forensics.tfhe_n1024 import (
    MASK, Q, SIG, _lwe_decode_phase, _lwe_encrypt_phase,
    _poly_add, _poly_sub, _signed)
from platforms.signature_forensics.round_157.tfhe_n2048 import (
    _build_ntt_table, _ntt)

N = 4096
BG = 256
LEVELS = 4
HALF_BG = BG // 2
SEED = 20261221
# Rotation amounts are v * 2N / Q = v / 2^19, so exact
# rotation values live on a 2^-19 grid.
ROT_SCALE = 1 << 19
ROT_HALF = 1 << 18
RAMP_SCALE = 1 << 20
RAMP_VALUES = [32, 64]
LUT6_VALUES = [0, 5]
# 113 was a passing input at N = 2048 (corrected arm);
# 231 was the one baseline failure there (gap read).
LUT8_VALUES = [113, 231]

# ------------------------------------------------------------------
# NTT-based negacyclic convolution mod X^N + 1 over Z_{2^32}.
#
# Primes, each 1 mod 8192 with primitive root 3 (checked
# at table build: 3^((p-1)/q) != 1 for every prime
# factor q of p - 1, and psi^4096 == -1 for
# psi = 3^((p-1)/8192)). v2(p - 1) is 23, 26, 25 for
# the three primes, all >= 13, so each supports the
# primitive 8192th root the twist needs. Product
# ~2^87 > 2^77, the bound on an exact dense
# negacyclic convolution at N = 4096 (4096 terms of
# (2^32 - 1)^2, i.e. |c| < 2^76, plus a factor 2 for
# signed recovery), so CRT recovers the exact signed
# integer.
# ------------------------------------------------------------------
_NTT_PRIMES = (998244353, 469762049, 167772161)


def _v2(p):
    """2-adic valuation of p - 1."""
    return ((p - 1) & -(p - 1)).bit_length() - 1


_NTT_TABLES = [_build_ntt_table(p, N) for p in _NTT_PRIMES]
_NTT_PROD = _NTT_PRIMES[0] * _NTT_PRIMES[1] * _NTT_PRIMES[2]
_NTT_CRT = []
for _p in _NTT_PRIMES:
    _m = _NTT_PROD // _p
    _NTT_CRT.append((_m * pow(_m, -1, _p)) % _NTT_PROD)


def _crt_combine(per_prime):
    """CRT over the three primes, then signed recovery
    and reduction mod 2^32."""
    c0, c1, c2 = per_prime
    t0, t1, t2 = _NTT_CRT
    prod = _NTT_PROD
    half = prod // 2
    out = []
    for i in range(N):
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
    """Negacyclic convolution mod X^N + 1 over Z_{2^32},
    via twisted NTTs over three CRT primes."""
    return _mul_from_ntt(_ntt_twisted(a), _ntt_twisted(b))


def _poly_mul_naive(a, b):
    """Reference O(N^2) multiply, used only to verify
    the NTT multiply exactly."""
    out = [0] * N
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            k = i + j
            if k < N:
                out[k] = (out[k] + ai * bj) & MASK
            else:
                out[k - N] = (out[k - N] - ai * bj) & MASK
    return out


def _poly_rot(p, k):
    """Multiply by X^k mod X^N + 1; the exponent lives
    in Z_{2N}."""
    r = k % (2 * N)
    neg = r >= N
    if neg:
        r -= N
    if r == 0:
        return [(-v) & MASK for v in p] if neg else list(p)
    out = [0] * N
    for i, v in enumerate(p):
        j = i + r
        if j < N:
            out[j] = v
        else:
            out[j - N] = (-v) & MASK
    if neg:
        out = [(-v) & MASK for v in out]
    return out


def _decompose(poly):
    """Signed-digit gadget decomposition, BG = 256,
    4 levels: digits in [-128, 128), sum_j digit_j *
    256^j == the original coefficient (mod 2^32)."""
    digits = [[0] * N for _ in range(LEVELS)]
    for i, v in enumerate(poly):
        x = _signed(v)
        for j in range(LEVELS):
            r = x % BG
            if r >= HALF_BG:
                r -= BG
            digits[j][i] = r
            x = (x - r) // BG
    return digits


def _decompose_exact(poly):
    """True when the decomposition reconstructs the
    polynomial exactly (mod 2^32)."""
    digits = _decompose(poly)
    for i, v in enumerate(poly):
        total = 0
        for j in range(LEVELS):
            total += digits[j][i] * (BG ** j)
        if _signed(total & MASK) != _signed(v):
            return False
    return True


def _rlwe_encrypt(rng, secret, msg_poly, err=16):
    a = [rng.randrange(Q) for _ in range(N)]
    e = [rng.randint(-err, err) for _ in range(N)]
    b = _poly_add(_poly_add(_poly_mul(a, secret), msg_poly),
                  [x & MASK for x in e])
    return (a, b)


def _ggsw_encrypt(rng, secret, bit, err=16):
    rows = []
    for j in range(LEVELS):
        gadget = [0] * N
        gadget[0] = (bit * (BG ** j)) & MASK
        a0 = [rng.randrange(Q) for _ in range(N)]
        a = _poly_add(a0, gadget)
        e = [rng.randint(-err, err) for _ in range(N)]
        b = _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e])
        rows.append((a, b))
        a0 = [rng.randrange(Q) for _ in range(N)]
        e = [rng.randint(-err, err) for _ in range(N)]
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
    out_a = [0] * N
    out_b = [0] * N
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
    NTT of every twisted GGSW row polynomial."""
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
    multiply."""
    a, b = rlwe
    da = _decompose(a)
    db = _decompose(b)
    out_a = [0] * N
    out_b = [0] * N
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
    """Independent rounding: round(v * 2N / Q) mod 2N,
    the Round 155 behaviour."""
    return int(round(v * 2 * N / Q)) % (2 * N)


def _bootstrap(secret, ring_secret, bk_ntt, ciphertext,
               test_poly):
    """Blind rotation + sample extraction at N = 4096
    with independently rounded rotation amounts.
    bk_ntt is the precomputed-NTT bootstrapping key
    from _prep_bk_ntt."""
    a, b = ciphertext
    acc = ([0] * N, list(test_poly))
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
        a_out[i] = (-acc[0][N - i]) & MASK
    return (a_out, acc[1][0])


def _rot_amounts_corrected(secret, ciphertext):
    """Rotation amounts with cumulative error feedback,
    in application order: first the -b term, then +a[i]
    for each set secret bit, in increasing i. Each exact
    term is f_j = sgn_j * v_j / 2^19; with s_j = f_j +
    carry, r_j = round(s_j), carry = s_j - r_j, the
    residuals telescope, so the total applied rotation
    differs from the true total by the final carry
    alone: |error| <= 0.5 coefficients. All arithmetic
    is exact integers in units of 2^-19. Returned raw
    (not reduced mod 2N); _poly_rot reduces mod 2N
    itself, and the diagnostic needs the raw sum."""
    a, b = ciphertext
    terms = [(b, -1)]
    for i in range(len(secret)):
        if secret[i]:
            terms.append((a[i], 1))
    amounts = []
    carry = 0
    for v, sgn in terms:
        x = sgn * v + carry
        r = (x + ROT_HALF) // ROT_SCALE
        amounts.append(r)
        carry = x - r * ROT_SCALE
    return amounts


def _bootstrap_corrected(secret, ring_secret, bk_ntt,
                         ciphertext, test_poly):
    """Blind rotation + sample extraction at N = 4096
    with error-feedback rotation amounts. Valid because
    the CMUX steps compose additively: the final
    accumulator depends only on the total rotation, and
    the feedback amounts sum to within 0.5 coefficients
    of the true total."""
    a, b = ciphertext
    amounts = _rot_amounts_corrected(secret, ciphertext)
    acc = ([0] * N, list(test_poly))
    acc = (_poly_rot(acc[0], amounts[0]),
           _poly_rot(acc[1], amounts[0]))
    idx = 1
    dim = len(secret)
    for i in range(dim):
        # Deliberately mirrors _bootstrap exactly: every
        # bit runs a CMUX unless its rotation is 0, so
        # the two LUT8 arms differ ONLY in the rotation
        # amounts, and any change in the outcome is
        # attributable to the correction. Set bits take
        # their feedback amount; unset bits take the
        # independently rounded amount, exactly as the
        # baseline does (their GGSW(0) product is ~0
        # whatever the rotation).
        if secret[i]:
            k = amounts[idx]
            idx += 1
        else:
            k = _rot_amount(a[i])
        if k % (2 * N) == 0:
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
        a_out[i] = (-acc[0][N - i]) & MASK
    return (a_out, acc[1][0])


def _correct_keygen(seed, dim=64, with_bk=True):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(dim)]
    ring_secret = list(secret) + [0] * (N - dim)
    bk = ([_ggsw_encrypt(rng, ring_secret, bit)
           for bit in secret] if with_bk else None)
    return rng, secret, ring_secret, bk


def _rotation_error(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret), independent rounding."""
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    true_rot = -phase * 2 * N / Q
    applied = -_rot_amount(b)
    for i in range(len(secret)):
        if secret[i]:
            applied += _rot_amount(a[i])
    diff = (applied - true_rot) % (2 * N)
    if diff > N:
        diff -= 2 * N
    return diff


def _rotation_error_corrected(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret) for the error-feedback
    amounts: the raw amounts sum against the exact
    total (-b + sum of set a[i]) / 2^19."""
    a, b = ciphertext
    amounts = _rot_amounts_corrected(secret, ciphertext)
    applied = sum(amounts)
    true_num = -b
    for i in range(len(secret)):
        if secret[i]:
            true_num += a[i]
    true_total = true_num / ROT_SCALE
    diff = (applied - true_total) % (2 * N)
    if diff > N:
        diff -= 2 * N
    return diff


def _make_test_poly(lut, spacing, radius, out_scale=None):
    """Test polynomial with a window around each centre
    spacing*w + spacing//2 holding lut[w] * out_scale."""
    if out_scale is None:
        out_scale = SIG
    poly = [0] * N
    for w, val in enumerate(lut):
        centre = spacing * w + spacing // 2
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N] = val * out_scale
    return poly


def _phase_of(secret, ciphertext):
    """Signed phase of an LWE ciphertext (diagnostic,
    uses the secret)."""
    a, b = ciphertext
    return _signed((b - sum(x * y for x, y in zip(a, secret)))
                   & MASK)


def _ramp_test_poly():
    """Test polynomial P[i] = i * 2^20: the decoded
    phase of a bootstrap reads the landed coefficient
    index plus noise, so the residual against the
    known landed index is the external-product noise
    in coefficient units. Max value 4095 * 2^20 is
    just inside the signed 32-bit range."""
    return [i * RAMP_SCALE for i in range(N)]


def _noise_model_std_coeffs(bg=BG, levels=LEVELS, dim=64,
                            err=16):
    """First-order model of the external-product noise
    standard deviation, in coefficient units (one
    coefficient = 2^20 phase units): per bit, 2 *
    LEVELS convolutions of a digit polynomial (digit
    std bg / sqrt(12)) with a GGSW error polynomial
    (error std err / sqrt(3)), each convolution a sum
    of N terms; DIM bits accumulate as a random walk."""
    digit_std = bg / math.sqrt(12)
    err_std = err / math.sqrt(3)
    total = (math.sqrt(dim * 2 * levels) * math.sqrt(N)
             * digit_std * err_std)
    return total / RAMP_SCALE


def tfhe_n4096_demo() -> dict:
    t0 = time.time()
    # The bootstrap allocates millions of short-lived
    # ints and lists and no reference cycles, so the
    # cyclic collector only adds pause time here.
    gc.disable()
    try:
        return _tfhe_n4096_demo_inner(t0)
    finally:
        gc.enable()


def _tfhe_n4096_demo_inner(t0) -> dict:
    # 0) Prime check: every NTT prime must support the
    # 8192-point NTT, i.e. v2(p - 1) >= 13. The
    # _build_ntt_table calls at import already assert
    # the primitive-root conditions for n = 4096.
    prime_v2 = [_v2(p) for p in _NTT_PRIMES]
    assert all(v >= 13 for v in prime_v2)
    # Exact-convolution bound: |c| < 4096 * (2^32 - 1)^2
    # < 2^76, and signed recovery through the
    # half-product trick needs the CRT product above
    # 2^77.
    exact_bound_bits = 76
    crt_product_bits = _NTT_PROD.bit_length()
    assert crt_product_bits > exact_bound_bits + 1
    # 1) Verify the NTT multiply against the naive
    # multiply on random inputs - exact match required.
    # 6 dense-by-dense (worst case: coefficients up to
    # 2^32 - 1, exact convolution up to ~2^76), 4
    # small-signed-digit by dense (the decompose case),
    # 2 binary by dense (the secret case). The naive
    # multiply costs ~5 s per case at N = 4096, so the
    # count stays at 12.
    vrng = random.Random(SEED)
    ntt_cases = 0
    ntt_ok = True
    ntt_ms = []
    naive_ms = []
    for _ in range(6):
        a = [vrng.randrange(Q) for _ in range(N)]
        b = [vrng.randrange(Q) for _ in range(N)]
        s = time.perf_counter()
        want = _poly_mul_naive(a, b)
        naive_ms.append((time.perf_counter() - s) * 1000.0)
        s = time.perf_counter()
        got = _poly_mul(a, b)
        ntt_ms.append((time.perf_counter() - s) * 1000.0)
        ntt_cases += 1
        if got != want:
            ntt_ok = False
    for _ in range(4):
        a = [vrng.randint(-1024, 1024) for _ in range(N)]
        b = [vrng.randrange(Q) for _ in range(N)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    for _ in range(2):
        a = [vrng.randrange(2) for _ in range(N)]
        b = [vrng.randrange(Q) for _ in range(N)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    ntt_mean = sum(ntt_ms) / len(ntt_ms)
    naive_mean = sum(naive_ms) / len(naive_ms)
    # 1b) Decomposition exactness on a dense random
    # poly, a small-magnitude poly and the zero poly.
    drng = random.Random(SEED)
    decompose_exact = True
    for poly in ([drng.randrange(Q) for _ in range(N)],
                 [drng.randint(-100000, 100000)
                  for _ in range(N)],
                 [0] * N):
        if not _decompose_exact(poly):
            decompose_exact = False
    # 1c) Check the optimised external product against
    # the plain one on a small key (DIM = 4), so the
    # precomputed-NTT path the demo actually uses is
    # itself verified, not just the shared multiply.
    erng, esecret, ering, ebk = _correct_keygen(SEED, dim=4)
    ebk_ntt = _prep_bk_ntt(ebk)
    ext_ok = True
    for i in range(2):
        rlwe = _rlwe_encrypt(erng, ering,
                             [erng.randrange(Q)
                              for _ in range(N)])
        if (_ext_product(ebk[i], rlwe)
                != _ext_product_ntt(ebk_ntt[i], rlwe)):
            ext_ok = False
    # 2) Rotation error at DIM = 64 (no bootstraps -
    # the diagnostic is cheap, and the keygen skips the
    # bootstrapping key here): baseline independent
    # rounding and the error-feedback correction on the
    # SAME 24 ciphertexts, so the comparison is paired.
    err_base = []
    err_corr = []
    for seed in range(SEED, SEED + 3):
        rng, secret, _, _ = _correct_keygen(seed, dim=64,
                                            with_bk=False)
        for _ in range(8):
            ct = _lwe_encrypt_phase(rng, secret,
                                    rng.randrange(16) * (1 << 27))
            err_base.append(_rotation_error(secret, ct))
            err_corr.append(_rotation_error_corrected(secret, ct))
    max_base = max(abs(e) for e in err_base)
    mean_base = sum(abs(e) for e in err_base) / len(err_base)
    max_corr = max(abs(e) for e in err_corr)
    mean_corr = sum(abs(e) for e in err_corr) / len(err_corr)
    if round(max_base, 2) > 3.0:
        err_verdict = "grows"
    elif round(max_base, 2) < 3.0:
        err_verdict = "shrinks"
    else:
        err_verdict = "stays"
    # Shared DIM = 64 key for the ramp probe, the LUT6
    # control and the single-table LUT8 run below; the
    # bootstrapping key is precomputed into NTT form
    # once.
    kgen_s = time.perf_counter()
    rng, secret, ring_secret, bk = _correct_keygen(SEED, dim=64)
    bk_ntt = _prep_bk_ntt(bk)
    keygen_s = time.perf_counter() - kgen_s
    # 3) Ramp noise probe: decoded phase minus the
    # landed index (centre minus the diagnostic
    # rotation error) is the external-product noise in
    # coefficient units. Input phase v * 2^23 + 2^22
    # rotates by 16v + 8 coefficients at N = 4096.
    tp_ramp = _ramp_test_poly()
    residuals = []
    ramp_secs = []
    for v in RAMP_VALUES:
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 23) + (1 << 22))
        rot_err = _rotation_error(secret, ct)
        s = time.perf_counter()
        out = _bootstrap(secret, ring_secret, bk_ntt, ct,
                         tp_ramp)
        ramp_secs.append(time.perf_counter() - s)
        phase = _phase_of(secret, out)
        centre = 16 * v + 8
        landed = int(round(centre - rot_err)) % N
        residuals.append(
            (phase - landed * RAMP_SCALE) / RAMP_SCALE)
    n_ramp = len(residuals)
    ramp_std = math.sqrt(sum(r * r for r in residuals) / n_ramp)
    ramp_max = max(abs(r) for r in residuals)
    ramp_mean = sum(abs(r) for r in residuals) / n_ramp
    ramp_s = sum(ramp_secs) / len(ramp_secs)
    model_std = _noise_model_std_coeffs()
    # 4) LUT6 control at DIM = 64: square mod 64.
    # Spacing 64, radius 31, input scale 2^25
    # (rotation 64 per unit), half-unit offset 2^24,
    # output scale 2^25. Radius 31 is ten times the
    # measured rotation error max, so this table has
    # margin and must pass if the apparatus is sound.
    lut6 = [(v * v) % 64 for v in range(64)]
    tp6 = _make_test_poly(lut6, spacing=64, radius=31,
                          out_scale=1 << 25)
    lut6_ok = 0
    lut6_secs = []
    lut6_fails = []
    for v in LUT6_VALUES:
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 25) + (1 << 24))
        s = time.perf_counter()
        out = _bootstrap(secret, ring_secret, bk_ntt, ct, tp6)
        lut6_secs.append(time.perf_counter() - s)
        got = _lwe_decode_phase(secret, out, scale=1 << 25)
        if got == lut6[v]:
            lut6_ok += 1
        else:
            lut6_fails.append({"input": v, "got": got,
                               "want": lut6[v]})
    lut6_s = sum(lut6_secs) / len(lut6_secs)
    # 5) 8-bit SINGLE table at DIM = 64, with the
    # error-feedback bootstrap: square mod 256,
    # spacing 16, radius 7, input scale 2^23 (rotation
    # 16 per unit), half-unit offset 2^22, output scale
    # 2^23. Radius 7 is more than twice the rotation
    # error max measured at N = 1024 and N = 2048, so
    # the margin analysis says this table should pass
    # with real margin - the probe is whether the error
    # stays at ~3.0 at N = 4096. Two inputs spread
    # across the range.
    lut8s = [(v * v) % 256 for v in range(256)]
    tp8s = _make_test_poly(lut8s, spacing=16, radius=7,
                           out_scale=1 << 23)
    lut8_ok = 0
    lut8_secs = []
    lut8_fails = []
    for v in LUT8_VALUES:
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 23) + (1 << 22))
        s = time.perf_counter()
        out = _bootstrap_corrected(secret, ring_secret, bk_ntt,
                                   ct, tp8s)
        lut8_secs.append(time.perf_counter() - s)
        got = _lwe_decode_phase(secret, out, scale=1 << 23)
        if got == lut8s[v]:
            lut8_ok += 1
        else:
            lut8_fails.append({"input": v, "got": got,
                               "want": lut8s[v]})
    lut8_s = sum(lut8_secs) / len(lut8_secs)
    all_boot_s = ramp_secs + lut6_secs + lut8_secs
    return {
        "ring_degree": N,
        "gadget_base": BG,
        "gadget_levels": LEVELS,
        "ntt_primes": list(_NTT_PRIMES),
        "ntt_prime_v2": prime_v2,
        "ntt_crt_product_bits": crt_product_bits,
        "ntt_exact_bound_bits": exact_bound_bits,
        "ntt_verified_cases": ntt_cases,
        "ntt_verified_exact": ntt_ok,
        "ntt_ms_per_mul": round(ntt_mean, 1),
        "ntt_naive_ms_per_mul": round(naive_mean, 1),
        "ntt_speedup_vs_naive": round(naive_mean / ntt_mean, 1),
        "decompose_exact": decompose_exact,
        "ext_product_ntt_verified": ext_ok,
        "keygen_and_bk_ntt_seconds": round(keygen_s, 1),
        "rotation_error_samples": len(err_base),
        "rotation_error_max_abs": round(max_base, 2),
        "rotation_error_mean_abs": round(mean_base, 2),
        "rotation_error_n2048_max_abs": 3.0,
        "rotation_error_n2048_mean_abs": 1.18,
        "rotation_error_vs_n2048": err_verdict,
        "rotation_error_corrected_samples": len(err_corr),
        "rotation_error_corrected_max_abs": round(max_corr, 3),
        "rotation_error_corrected_mean_abs": round(mean_corr, 3),
        "rotation_error_correction": "cumulative rounding with error feedback",
        "ramp_residuals_coeffs": [round(r, 3) for r in residuals],
        "ramp_noise_std_coeffs": round(ramp_std, 3),
        "ramp_noise_max_abs_coeffs": round(ramp_max, 3),
        "ramp_noise_mean_abs_coeffs": round(ramp_mean, 3),
        "ramp_noise_model_std_coeffs": round(model_std, 3),
        "ramp_noise_measured_over_model": round(
            ramp_std / model_std, 2) if model_std else None,
        "ramp_bootstrap_seconds_mean": round(ramp_s, 2),
        "lut6_correct": lut6_ok,
        "lut6_trials": len(LUT6_VALUES),
        "lut6_failures": lut6_fails,
        "lut6_bootstrap_seconds_mean": round(lut6_s, 2),
        "lut8_spacing": 16,
        "lut8_radius": 7,
        "lut8_probes_correct": lut8_ok,
        "lut8_probes_trials": len(LUT8_VALUES),
        "lut8_probes_failures": lut8_fails,
        "lut8_probes_bootstrap_seconds_mean": round(lut8_s, 2),
        "lut8_probes_feasible": lut8_ok == len(LUT8_VALUES),
        "bootstrap_count": len(all_boot_s),
        "bootstrap_seconds_list": [round(s, 2)
                                   for s in all_boot_s],
        "bootstrap_seconds_mean": round(
            sum(all_boot_s) / len(all_boot_s), 2),
        "all_correct": (ntt_ok and ext_ok and decompose_exact
                        and lut6_ok == len(LUT6_VALUES)),
        "total_seconds": round(time.time() - t0, 1),
    }
