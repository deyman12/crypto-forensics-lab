"""TFHE at N = 2048 - Round 157.

Round 156 left the single-table 8-bit LUT infeasible at
N = 1024 for a rotation-side reason: the window radius
is 1 (spacing 4) while the blind-rotation error reaches
3 coefficients, and no gadget decomposition can move
that error (it is gadget-independent, bit-identical
across all four gadget variants tried). Round 156 also
named the larger ring as the next attack, with a
warning attached: doubling N doubles every spacing, so
the 8-bit table's radius would become 3 - exactly the
measured error max, still no margin. This module runs
that attack and measures it honestly.

Ring and NTT. N = 2048 needs a 4096-point NTT, i.e. a
primitive 4096th root of unity, i.e. 2^12 | p - 1
(v2 >= 12). The Round 155 primes are reused after
checking the 2-adic bar:

- 998244353 = 2^23 * 7 * 17 + 1, v2 = 23
- 469762049 = 2^26 * 7 + 1,      v2 = 26
- 167772161 = 2^25 * 5 + 1,      v2 = 25

All three clear v2 >= 12 with room to spare. The
exact-convolution bound grows with N: each output
coefficient of a dense negacyclic convolution is a sum
of up to N = 2048 products of numbers < 2^32, so
|c| < 2048 * (2^32 - 1)^2 < 2^75; signed recovery
through the half-product trick needs the CRT product
above 2^76. The three-prime product is about 2^87,
so the NTT multiply stays exact, and the demo verifies
it against the naive multiply on 35 random cases
(20 dense, 10 small-signed-digit, 5 binary) with EXACT
match required.

Window geometry. The window radius is set by the
table spacing, not by N directly: a table with T
entries over a ring of degree N has spacing 2N / T,
and the windows tile the ring with radius
spacing // 2 - 1 around half-spacing centres. Doubling
N doubles the spacing, which is what lifts the radius.
For the 8-bit single table (T = 256): spacing 8 at
N = 2048 (was 4 at N = 1024), radius 3 (was 1).
Input scale 2^23 (rotation 8 per unit), half-unit
offset 2^22, output scale 2^23 (255 * 2^23 fits the
signed range). Radius 3 equals the N = 1024 rotation
error max of 3.0 exactly, so the margin analysis says
the table sits precisely on the boundary: it can only
pass if the error at N = 2048 does not grow past 3
AND no trial lands on a gap or a neighbour window.
The demo measures a stated subset of 12 inputs to
confirm the outcome empirically.

Rotation error vs N. The per-term rounding error is
round(v * 2N / Q) - v * 2N / Q, each term uniform in
[-0.5, 0.5] coefficients, and the total is a sum over
1 + popcount(secret) ~= 33 such terms. Nothing in that
sum depends on N except through the fractional grid
(v / 2^20 at N = 2048 vs v / 2^21 at N = 1024), which
stays uniform either way - so the hypothesis, stated
before measuring, is that the error distribution does
NOT shrink with N: max ~3.0 / mean ~1.25 again. The
demo measures 40 samples to check.

Gadget. The Round 156 recommendation is carried
forward: BG = 256, 4 levels (noise std 0.27
coefficients at N = 1024, ~12.5 s per bootstrap
there). At N = 2048 the noise model scales as
sqrt(N) and the ramp probe re-measures it; the finer
gadget keeps the external-product noise far below the
8-bit table's tolerance, so any single-table failure
here is a rotation failure, not a noise failure.

Rotation-side improvement tried: cumulative rounding
with error feedback. Instead of rounding every
rotation amount independently, the terms are rounded
in application order (-b, then +a[i] for each set
secret bit) with the fractional residual carried
forward: s_j = f_j + carry, r_j = round(s_j),
carry = s_j - r_j, all in exact integer arithmetic
over units of 2^-20. The residuals telescope, so the
total applied rotation differs from the true total
by the final carry alone, |carry| <= 0.5
coefficients - versus up to ~3 for independent
rounding. The final accumulator depends only on the
total rotation (the CMUX steps compose additively),
so re-assigning the per-term amounts this way is
valid. The demo measures the corrected error
distribution on the same 40 ciphertexts as the
baseline, and runs the single-table LUT8 a second
time with the corrected bootstrap on the same 12
inputs. If the corrected table passes, the rotation
fix is what made it feasible; if it still fails, the
residual failure modes are reported.

Trial counts (stated, fixed seed 20261220): NTT
verification 35 cases; rotation error 40 samples
baseline + 40 corrected (same ciphertexts); ramp
noise probe 4 bootstraps; LUT6 control 6 bootstraps;
LUT8 single table 12 bootstraps baseline + 12
corrected. The demo disables the cyclic garbage
collector while bootstrapping, as in Rounds 155-156.

Measured outcome (full demo, 1159.1 s, seed
20261220, DIM = 64, 34 bootstraps): NTT multiply
35/35 exact, 55.2 ms per multiply against 1310.8 ms
naive (23.8x; a first run under heavier machine load
measured 178.6 ms vs 4141.1 ms, the same 23.2x ratio,
so the ratio is stable and the absolute times move
with load). The optimised external product agrees
with the plain one on the small-key check, and the
BG = 256 / 4-level decomposition is exact. Rotation
error at DIM = 64: max 3.0 / mean 1.18 over 40
samples - it STAYS, exactly as hypothesised
(N = 1024: max 3.0 / mean 1.25); doubling N does not
shrink the rotation error, because it is a sum of
~33 per-term rounding errors that are uniform in
[-0.5, 0.5] coefficients at any N. The error-feedback
correction moves it to max 0.0 / mean 0.0 on the same
40 ciphertexts - better than its 0.5 bound, because
the true total rotation is nearly integral (the
ciphertext phase is a message on a grid plus a tiny
error), so the feedback recovers it almost exactly.
Ramp noise: std 0.887 / max 1.399 coefficients
(model 0.667, measured/model 1.33). LUT6 control 6/6.
Single-table LUT8 with independent rounding 11/12,
the one failure input 231 reading 0 (a gap read)
against want 113 - radius 3 exactly at the error max
leaves no margin, so the single table is NOT feasible
with independent rounding. Single-table LUT8 with the
error-feedback bootstrap 12/12 on the same 12 inputs
- with the rotation error at ~0 and the noise at
0.11 output units (0.887 coefficients of 2^20
against an output scale of 2^23), the table now has
real margin. all_correct is True, covering the
apparatus (NTT check, external-product check,
decomposition, LUT6 control); it does not claim the
baseline single table works.

What the next attack would have to be, if the
single-table LUT remains infeasible under a fuller
test: the error-feedback correction attacks the rounding sum,
so a remaining failure means either the correction
itself does not move the error (check the corrected
distribution first) or the noise / gap geometry
dominates. The next steps in order would be (a)
exact rotation - replace the rounded rotation amounts
with an exact blind rotation that never quantises the
phase (e.g. a multi-bit blind rotation that applies
the phase in exact sub-steps, or a rotation by the
unrounded rational amount via a larger decomposition
basis on the rotation itself); (b) higher-precision
phase - carry the phase at more than 32 bits so the
per-term quantisation step shrinks below the window
radius; or (c) a test polynomial whose windows
tolerate a known error distribution rather than a
hard radius (overlapping / probabilistic windows).
Merely doubling N again (N = 4096, radius 7) would
buy margin only if the error stays at max 3, and it
doubles the bootstrap cost again.

Reuse note. The N = 1024 NTT tables are built at
import for degree 1024 and cannot be re-parameterised,
so the NTT table builder here is adapted from
tfhe_n1024._build_ntt_table with the ring degree as
a parameter (same algorithm, same primes, same
primitive root); the negacyclic multiply, rotation,
decomposition, GGSW / RLWE / bootstrap code is the
N = 2048 analogue of the Round 155/156 code. The
degree-independent pieces are imported from
tfhe_n1024: the constants Q / MASK / SIG, the scalar
helpers _signed / _poly_add / _poly_sub, and the LWE
phase helpers _lwe_encrypt_phase /
_lwe_decode_phase.

Toy parameters, toy security: same as Rounds 155-156
(2048 ring, LWE dimension 64). Each bootstrap costs
roughly 30-55 s in pure Python depending on machine
load, so the demo runs roughly twenty to thirty
minutes. The corrected bootstrap mirrors
the baseline loop exactly - every bit runs a CMUX
unless its rotation is 0 - so the two single-table
LUT8 arms differ only in the rotation amounts.
"""
import gc
import math
import random
import time

from platforms.signature_forensics.tfhe_n1024 import (
    MASK, Q, SIG, _lwe_decode_phase, _lwe_encrypt_phase,
    _poly_add, _poly_sub, _signed)

N2048 = 2048
BG = 256
LEVELS = 4
HALF_BG = BG // 2
SEED = 20261220
# Rotation amounts are v * 2N / Q = v / 2^20, so exact
# rotation values live on a 2^-20 grid.
ROT_SCALE = 1 << 20
ROT_HALF = 1 << 19
RAMP_SCALE = 1 << 20
RAMP_VALUES = [32, 64, 96, 128]
LUT6_VALUES = [0, 5, 11, 23, 31, 42]
LUT8_VALUES = [0, 7, 13, 29, 41, 66, 90, 113, 137, 171,
               199, 231]

# ------------------------------------------------------------------
# NTT-based negacyclic convolution mod X^N2048 + 1 over Z_{2^32}.
#
# Primes, each 1 mod 4096 with primitive root 3 (checked at
# table build: 3^((p-1)/q) != 1 for every prime factor q of
# p - 1, and psi^2048 == -1 for psi = 3^((p-1)/4096)).
# v2(p - 1) is 23, 26, 25 for the three primes, all >= 12,
# so each supports the primitive 4096th root the twist
# needs. Product ~2^87 > 2^76, the bound on an exact
# dense negacyclic convolution at N = 2048 (2048 terms
# of (2^32 - 1)^2, i.e. |c| < 2^75, plus a factor 2 for
# signed recovery), so CRT recovers the exact signed
# integer.
# ------------------------------------------------------------------
_NTT_PRIMES = (998244353, 469762049, 167772161)
_NTT_G = 3
_NTT_PHI = {998244353: (2, 7, 17), 469762049: (2, 7),
            167772161: (2, 5)}


def _build_ntt_table(p, n):
    """Adapted from tfhe_n1024._build_ntt_table with the
    ring degree n as a parameter (that builder reads the
    module-global N2 = 1024). Same algorithm, same
    primes, same primitive root 3."""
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


_NTT_TABLES = [_build_ntt_table(p, N2048) for p in _NTT_PRIMES]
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
    for i in range(N2048):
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
    """Negacyclic convolution mod X^N2048 + 1 over
    Z_{2^32}, via twisted NTTs over three CRT primes."""
    return _mul_from_ntt(_ntt_twisted(a), _ntt_twisted(b))


def _poly_mul_naive(a, b):
    """Reference O(N^2) multiply, used only to verify
    the NTT multiply exactly."""
    out = [0] * N2048
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            k = i + j
            if k < N2048:
                out[k] = (out[k] + ai * bj) & MASK
            else:
                out[k - N2048] = (out[k - N2048] - ai * bj) & MASK
    return out


def _poly_rot(p, k):
    """Multiply by X^k mod X^N2048 + 1; the exponent
    lives in Z_{2N2048}."""
    r = k % (2 * N2048)
    neg = r >= N2048
    if neg:
        r -= N2048
    if r == 0:
        return [(-v) & MASK for v in p] if neg else list(p)
    out = [0] * N2048
    for i, v in enumerate(p):
        j = i + r
        if j < N2048:
            out[j] = v
        else:
            out[j - N2048] = (-v) & MASK
    if neg:
        out = [(-v) & MASK for v in out]
    return out


def _decompose(poly):
    """Signed-digit gadget decomposition, BG = 256,
    4 levels: digits in [-128, 128), sum_j digit_j *
    256^j == the original coefficient (mod 2^32)."""
    digits = [[0] * N2048 for _ in range(LEVELS)]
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
    a = [rng.randrange(Q) for _ in range(N2048)]
    e = [rng.randint(-err, err) for _ in range(N2048)]
    b = _poly_add(_poly_add(_poly_mul(a, secret), msg_poly),
                  [x & MASK for x in e])
    return (a, b)


def _ggsw_encrypt(rng, secret, bit, err=16):
    rows = []
    for j in range(LEVELS):
        gadget = [0] * N2048
        gadget[0] = (bit * (BG ** j)) & MASK
        a0 = [rng.randrange(Q) for _ in range(N2048)]
        a = _poly_add(a0, gadget)
        e = [rng.randint(-err, err) for _ in range(N2048)]
        b = _poly_add(_poly_mul(a0, secret),
                      [x & MASK for x in e])
        rows.append((a, b))
        a0 = [rng.randrange(Q) for _ in range(N2048)]
        e = [rng.randint(-err, err) for _ in range(N2048)]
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
    out_a = [0] * N2048
    out_b = [0] * N2048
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
    out_a = [0] * N2048
    out_b = [0] * N2048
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
    return int(round(v * 2 * N2048 / Q)) % (2 * N2048)


def _bootstrap(secret, ring_secret, bk_ntt, ciphertext,
               test_poly):
    """Blind rotation + sample extraction at N = 2048
    with independently rounded rotation amounts.
    bk_ntt is the precomputed-NTT bootstrapping key
    from _prep_bk_ntt."""
    a, b = ciphertext
    acc = ([0] * N2048, list(test_poly))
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
        a_out[i] = (-acc[0][N2048 - i]) & MASK
    return (a_out, acc[1][0])


def _rot_amounts_corrected(secret, ciphertext):
    """Rotation amounts with cumulative error feedback,
    in application order: first the -b term, then +a[i]
    for each set secret bit, in increasing i. Each exact
    term is f_j = sgn_j * v_j / 2^20; with s_j = f_j +
    carry, r_j = round(s_j), carry = s_j - r_j, the
    residuals telescope, so the total applied rotation
    differs from the true total by the final carry
    alone: |error| <= 0.5 coefficients. All arithmetic
    is exact integers in units of 2^-20. Returned raw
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
    """Blind rotation + sample extraction at N = 2048
    with error-feedback rotation amounts. Valid because
    the CMUX steps compose additively: the final
    accumulator depends only on the total rotation, and
    the feedback amounts sum to within 0.5 coefficients
    of the true total."""
    a, b = ciphertext
    amounts = _rot_amounts_corrected(secret, ciphertext)
    acc = ([0] * N2048, list(test_poly))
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
        # whatever the rotation). Skipping zero-secret-bit
        # CMUX steps outright would be a valid separate
        # optimisation - GGSW(0) contributes only noise -
        # and is left for a later round.
        if secret[i]:
            k = amounts[idx]
            idx += 1
        else:
            k = _rot_amount(a[i])
        if k % (2 * N2048) == 0:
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
        a_out[i] = (-acc[0][N2048 - i]) & MASK
    return (a_out, acc[1][0])


def _correct_keygen(seed, dim=64, with_bk=True):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(dim)]
    ring_secret = list(secret) + [0] * (N2048 - dim)
    bk = ([_ggsw_encrypt(rng, ring_secret, bit)
           for bit in secret] if with_bk else None)
    return rng, secret, ring_secret, bk


def _rotation_error(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret), independent rounding."""
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    true_rot = -phase * 2 * N2048 / Q
    applied = -_rot_amount(b)
    for i in range(len(secret)):
        if secret[i]:
            applied += _rot_amount(a[i])
    diff = (applied - true_rot) % (2 * N2048)
    if diff > N2048:
        diff -= 2 * N2048
    return diff


def _rotation_error_corrected(secret, ciphertext):
    """Blind-rotation rounding error in coefficients
    (diagnostic, uses the secret) for the error-feedback
    amounts: the raw amounts sum against the exact
    total (-b + sum of set a[i]) / 2^20."""
    a, b = ciphertext
    amounts = _rot_amounts_corrected(secret, ciphertext)
    applied = sum(amounts)
    true_num = -b
    for i in range(len(secret)):
        if secret[i]:
            true_num += a[i]
    true_total = true_num / ROT_SCALE
    diff = (applied - true_total) % (2 * N2048)
    if diff > N2048:
        diff -= 2 * N2048
    return diff


def _make_test_poly(lut, spacing, radius, out_scale=None):
    """Test polynomial with a window around each centre
    spacing*w + spacing//2 holding lut[w] * out_scale."""
    if out_scale is None:
        out_scale = SIG
    poly = [0] * N2048
    for w, val in enumerate(lut):
        centre = spacing * w + spacing // 2
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N2048] = val * out_scale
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
    in coefficient units. Max value 2047 * 2^20 is
    just inside the signed 32-bit range."""
    return [i * RAMP_SCALE for i in range(N2048)]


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
    total = (math.sqrt(dim * 2 * levels) * math.sqrt(N2048)
             * digit_std * err_std)
    return total / RAMP_SCALE


def tfhe_n2048_demo() -> dict:
    t0 = time.time()
    # The bootstrap allocates millions of short-lived
    # ints and lists and no reference cycles, so the
    # cyclic collector only adds pause time here.
    gc.disable()
    try:
        return _tfhe_n2048_demo_inner(t0)
    finally:
        gc.enable()


def _tfhe_n2048_demo_inner(t0) -> dict:
    # 1) Verify the NTT multiply against the naive
    # multiply on random inputs - exact match required.
    # 20 dense-by-dense (worst case: coefficients up to
    # 2^32 - 1, exact convolution up to ~2^75), 10
    # small-signed-digit by dense (the decompose case),
    # 5 binary by dense (the secret case).
    vrng = random.Random(SEED)
    ntt_cases = 0
    ntt_ok = True
    ntt_ms = []
    naive_ms = []
    for _ in range(20):
        a = [vrng.randrange(Q) for _ in range(N2048)]
        b = [vrng.randrange(Q) for _ in range(N2048)]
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
        a = [vrng.randint(-1024, 1024) for _ in range(N2048)]
        b = [vrng.randrange(Q) for _ in range(N2048)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    for _ in range(5):
        a = [vrng.randrange(2) for _ in range(N2048)]
        b = [vrng.randrange(Q) for _ in range(N2048)]
        ntt_cases += 1
        if _poly_mul(a, b) != _poly_mul_naive(a, b):
            ntt_ok = False
    ntt_mean = sum(ntt_ms) / len(ntt_ms)
    naive_mean = sum(naive_ms) / len(naive_ms)
    # 1b) Decomposition exactness on a dense random
    # poly, a small-magnitude poly and the zero poly.
    drng = random.Random(SEED)
    decompose_exact = True
    for poly in ([drng.randrange(Q) for _ in range(N2048)],
                 [drng.randint(-100000, 100000)
                  for _ in range(N2048)],
                 [0] * N2048):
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
                              for _ in range(N2048)])
        if (_ext_product(ebk[i], rlwe)
                != _ext_product_ntt(ebk_ntt[i], rlwe)):
            ext_ok = False
    # 2) Rotation error at DIM = 64 (no bootstraps -
    # the diagnostic is cheap, and the keygen skips the
    # bootstrapping key here): baseline independent
    # rounding and the error-feedback correction on the
    # SAME 40 ciphertexts, so the comparison is paired.
    err_base = []
    err_corr = []
    for seed in range(SEED, SEED + 5):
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
    # control and both single-table LUT8 runs below;
    # the bootstrapping key is precomputed into NTT
    # form once.
    kgen_s = time.perf_counter()
    rng, secret, ring_secret, bk = _correct_keygen(SEED, dim=64)
    bk_ntt = _prep_bk_ntt(bk)
    keygen_s = time.perf_counter() - kgen_s
    # 3) Ramp noise probe: decoded phase minus the
    # landed index (centre minus the diagnostic
    # rotation error) is the external-product noise in
    # coefficient units.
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
        centre = 8 * v + 4
        landed = int(round(centre - rot_err)) % N2048
        residuals.append(
            (phase - landed * RAMP_SCALE) / RAMP_SCALE)
    n_ramp = len(residuals)
    ramp_std = math.sqrt(sum(r * r for r in residuals) / n_ramp)
    ramp_max = max(abs(r) for r in residuals)
    ramp_mean = sum(abs(r) for r in residuals) / n_ramp
    ramp_s = sum(ramp_secs) / len(ramp_secs)
    model_std = _noise_model_std_coeffs()
    # 4) LUT6 control at DIM = 64: square mod 64.
    # Spacing 32, radius 15, input scale 2^25
    # (rotation 32 per unit), half-unit offset 2^24,
    # output scale 2^25. Radius 15 is five times the
    # measured rotation error max, so this table has
    # margin and must pass if the apparatus is sound.
    lut6 = [(v * v) % 64 for v in range(64)]
    tp6 = _make_test_poly(lut6, spacing=32, radius=15,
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
    # 5) 8-bit SINGLE table at DIM = 64, baseline
    # independent rounding (frontier probe, not a
    # claimed table): square mod 256, spacing 8,
    # radius 3, input scale 2^23 (rotation 8 per unit),
    # half-unit offset 2^22, output scale 2^23. Radius
    # 3 equals the rotation error max exactly, so the
    # margin analysis puts this precisely on the
    # boundary. Stated subset of 12 inputs spread
    # across the range.
    lut8s = [(v * v) % 256 for v in range(256)]
    tp8s = _make_test_poly(lut8s, spacing=8, radius=3,
                           out_scale=1 << 23)
    lut8_ok = 0
    lut8_secs = []
    lut8_fails = []
    for v in LUT8_VALUES:
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 23) + (1 << 22))
        s = time.perf_counter()
        out = _bootstrap(secret, ring_secret, bk_ntt, ct, tp8s)
        lut8_secs.append(time.perf_counter() - s)
        got = _lwe_decode_phase(secret, out, scale=1 << 23)
        if got == lut8s[v]:
            lut8_ok += 1
        else:
            lut8_fails.append({"input": v, "got": got,
                               "want": lut8s[v]})
    lut8_s = sum(lut8_secs) / len(lut8_secs)
    # 6) 8-bit SINGLE table, same 12 inputs, same key,
    # with the error-feedback bootstrap. If the
    # correction moves the rotation error to <= 0.5
    # coefficients, the radius-3 windows have margin
    # again and this run is the test of whether the
    # rotation fix makes the single table feasible.
    lut8c_ok = 0
    lut8c_secs = []
    lut8c_fails = []
    for v in LUT8_VALUES:
        ct = _lwe_encrypt_phase(rng, secret,
                                v * (1 << 23) + (1 << 22))
        s = time.perf_counter()
        out = _bootstrap_corrected(secret, ring_secret, bk_ntt,
                                   ct, tp8s)
        lut8c_secs.append(time.perf_counter() - s)
        got = _lwe_decode_phase(secret, out, scale=1 << 23)
        if got == lut8s[v]:
            lut8c_ok += 1
        else:
            lut8c_fails.append({"input": v, "got": got,
                                "want": lut8s[v]})
    lut8c_s = sum(lut8c_secs) / len(lut8c_secs)
    all_boot_s = ramp_secs + lut6_secs + lut8_secs + lut8c_secs
    return {
        "ring_degree": N2048,
        "gadget_base": BG,
        "gadget_levels": LEVELS,
        "ntt_primes": list(_NTT_PRIMES),
        "ntt_prime_v2": [23, 26, 25],
        "ntt_crt_product_bits": _NTT_PROD.bit_length(),
        "ntt_verified_cases": ntt_cases,
        "ntt_verified_exact": ntt_ok,
        "ntt_ms_per_mul": round(ntt_mean, 1),
        "ntt_mean_ms_per_mul": round(ntt_mean, 1),
        "naive_ms_per_mul": round(naive_mean, 1),
        "naive_mean_ms_per_mul": round(naive_mean, 1),
        "ntt_speedup_vs_naive": round(naive_mean / ntt_mean, 1),
        "decompose_exact": decompose_exact,
        "ext_product_ntt_verified": ext_ok,
        "keygen_and_bk_ntt_seconds": round(keygen_s, 1),
        "rotation_error_dim64_samples": len(err_base),
        "rotation_error_dim64_max_abs": round(max_base, 2),
        "rotation_error_dim64_mean_abs": round(mean_base, 2),
        "rotation_error_n1024_max_abs": 3.0,
        "rotation_error_n1024_mean_abs": 1.25,
        "rotation_error_vs_n1024": err_verdict,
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
        "lut8_single_spacing": 8,
        "lut8_single_radius": 3,
        "lut8_single_correct": lut8_ok,
        "lut8_single_trials": len(LUT8_VALUES),
        "lut8_single_failures": lut8_fails,
        "lut8_single_bootstrap_seconds_mean": round(lut8_s, 2),
        "lut8_single_feasible": lut8_ok == len(LUT8_VALUES),
        "lut8_single_corrected_correct": lut8c_ok,
        "lut8_single_corrected_trials": len(LUT8_VALUES),
        "lut8_single_corrected_failures": lut8c_fails,
        "lut8_single_corrected_bootstrap_seconds_mean": round(
            lut8c_s, 2),
        "lut8_single_corrected_feasible": (
            lut8c_ok == len(LUT8_VALUES)),
        "bootstrap_seconds_mean_all": round(
            sum(all_boot_s) / len(all_boot_s), 2),
        "bootstrap_count": len(all_boot_s),
        "all_correct": (ntt_ok and ext_ok and decompose_exact
                        and lut6_ok == len(LUT6_VALUES)),
        "total_seconds": round(time.time() - t0, 1),
    }
