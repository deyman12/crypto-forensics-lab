"""TFHE gadget-base error budget - Round 156.

Round 155 left one measured failure: the single-table
8-bit LUT is NOT feasible at N = 1024 (32 even inputs
went 15/32). Its window radius is 1 (spacing 4) while
the blind-rotation error reaches 3 coefficients, and
the two-limb table stays the working 8-bit path. This
module attacks the error budget from the gadget side:
the external product's gadget decomposition is exact,
so the rotation error is entirely in the rotation
rounding - but the decoded value also carries the
external product's own noise, and that noise depends
on the gadget base and level count. The question is
whether a different decomposition shrinks the total
decode error enough for the single 8-bit table.

Hypothesis, stated before measuring. The rotation
error is a pure function of the ciphertext and the
secret (``_rotation_error`` never touches the gadget),
so changing the gadget base CANNOT move it: the
baseline distribution must reproduce bit-identically
for every gadget choice. What the gadget does move
is the noise the external product injects into the
accumulator. Each external product adds, per level,
two negacyclic convolutions of a decomposed digit
polynomial (digits uniform in [-BG/2, BG/2)) with a
GGSW error polynomial (uniform in [-16, 16]); the
noise standard deviation therefore scales roughly as
sqrt(DIM * 2 * LEVELS) * sqrt(N) * (BG / sqrt(12)) *
(16 / sqrt(3)) phase units. A finer gadget (smaller
base, more levels) shrinks the digits faster than the
level count grows, so the noise should fall; a coarser
gadget (larger base, fewer levels) should blow it up.
The single-table 8-bit LUT needs BOTH failure modes
gone - rotation error <= 1 AND noise < 2^22 - so even
a perfect gadget cannot make it feasible while the
rotation error stays at max 3. The expected outcome
is therefore a negative result on the headline, with
the measured error-vs-gadget-base curve as the
finding: the noise falls with a finer gadget, the
rotation error does not move, and the single table
stays rotation-limited.

Measured outcome (full demo, 1240.0 s, seed
20261220, DIM = 64, 96 bootstraps):

- Rotation error: 40 samples per variant, max 3.0 /
  mean 1.25 for ALL FOUR gadgets, bit-identical lists
  (``rotation_error_identical_across_gadgets`` True).
  The baseline reproduces Round 155 exactly, and the
  gadget choice provably cannot move the rotation
  error: the diagnostic never touches the gadget.
- External-product noise from the ramp probe
  (coefficient units, 6 samples per variant): BG = 64
  std 0.051 / max 0.103; BG = 256 std 0.271 / max
  0.44; BG = 2048 (baseline) std 1.769 / max 3.209;
  BG = 65536 std 30.961 / max 49.78. A 600x span
  across the four gadgets, tracking the first-order
  model (0.072 / 0.236 / 1.633 / 42.667) within
  0.71-1.15x - the model slightly overestimates at
  the extremes because the accumulator's a-part
  digits at the top levels are smaller than uniform.
  The finer gadgets push the noise far below the
  8-bit table's 2^22 tolerance (2 coefficients); the
  baseline noise (std 1.77 coefficients) is itself a
  second failure mode, and the coarse gadget's noise
  (std 31 coefficients) destroys even the working
  LUT6 (0/6, decoded values off by 1-3 output units).
- LUT6 control: 6/6 for BG = 64, 256 and 2048; 0/6
  for BG = 65536.
- Single-table LUT8 (12 stated inputs): BG = 64
  9/12, BG = 256 10/12, BG = 2048 8/12, BG = 65536
  0/12. The finer gadgets lift the pass rate from
  8/12 toward the rotation-limited ceiling, and their
  residual failures are rotation-error failures (gap
  reads of 0, one neighbour-window read) - but no
  variant reaches 12/12, so the single table is
  NOT feasible for any gadget tried
  (``lut8_single_feasible`` False). The two-limb
  table remains the working 8-bit path.
- Per-bootstrap time: BG = 64 about 19-21 s, BG =
  256 about 12.5 s, BG = 2048 about 9.6 s, BG = 65536
  about 6.4 s - finer means slower, roughly
  proportional to the level count.
- ``all_correct`` True covers only the measurement
  apparatus (decomposition exact, NTT external
  product verified, rotation error identical across
  gadgets, ramp probes completed); it does not claim
  the single table works.

What remains open. The rotation error is the binding
constraint and no gadget decomposition can touch it,
so the next attack must be on the rotation rounding
itself: e.g. rounding the rotation amounts with a
shared correction, a larger ring (N = 2048 would
double every spacing, so the 8-bit table's radius
would become 3 - exactly the measured error max,
still no margin), or a test polynomial whose windows
tolerate a known error distribution rather than a
hard radius. A larger ring also doubles the
bootstrap cost and the noise model should be
re-measured there. The finer gadget (BG = 256,
4 levels) is the best of the four tried - noise
0.27 coefficients at 12.5 s per bootstrap - and is
the one to carry into any such attempt.

What is measured, per gadget variant (BG, LEVELS) =
(64, 6), (256, 4), (2048, 3, the Round 155 baseline),
(65536, 2):

- Decomposition exactness: the parameterised
  decomposition reconstructs the original polynomial
  exactly (mod 2^32) on random polys.
- Optimised external product vs plain: the NTT
  external product agrees with the plain one on a
  small DIM = 4 key, per variant.
- Rotation error: 40 samples per variant, same seeds
  and ciphertexts as Round 155, so the baseline must
  reproduce Round 155's max 3.0 / mean 1.25 exactly,
  and the other variants must be bit-identical.
- External-product noise, measured directly by a
  ramp probe: the test polynomial is P[i] = i * 2^21,
  so the decoded phase of a bootstrap reads the
  landed coefficient index plus noise. Subtracting
  the landed index (centre minus the diagnostic
  rotation error) leaves the noise in coefficient
  units, cleanly separated from the rotation error.
  Six inputs per variant, centres 130..770, safely
  away from the negacyclic wrap at the edges.
- LUT6 control (spacing 16, radius 7) on 6 inputs
  per variant: the working table, to show what the
  noise does to a table that has margin.
- Single-table LUT8 (square mod 256, spacing 4,
  radius 1) on 12 stated inputs per variant.

The parameterised gadget code (_decompose_bg,
_ggsw_encrypt_bg, _ext_product_bg,
_ext_product_ntt_bg, _bootstrap_bg,
_correct_keygen_bg) mirrors the N = 1024 versions
and reuses that module's NTT machinery
(_ntt_twisted, _mul_from_ntt, _poly_mul, _poly_rot,
_poly_add, _poly_sub, _prep_bk_ntt, _rlwe_encrypt)
and its LWE helpers (_lwe_encrypt_phase,
_lwe_decode_phase, _rotation_error, _make_test_poly)
by import; only the gadget parameterisation is new.
The baseline decomposition is already signed-digit
(balanced digits in [-BG/2, BG/2)), so the lever
tried here is the base size and level count, not the
digit sign - an unsigned decomposition has the same
digit standard deviation and therefore the same
noise to first order.

Toy parameters, toy security: same as Round 155
(N = 1024 ring, LWE dimension 64). Each bootstrap
costs about 7 s (BG = 2^16, 2 levels) to about 20 s
(BG = 2^6, 6 levels) in pure Python, so the demo
runs about twenty minutes. The cyclic collector is
disabled while bootstrapping, as in Round 155.
"""
import gc
import math
import random
import time

from platforms.signature_forensics.tfhe_n1024 import (
    MASK, N2, Q, SIG, _lwe_decode_phase, _lwe_encrypt_phase,
    _make_test_poly, _mul_from_ntt, _ntt_twisted, _poly_add,
    _poly_mul, _poly_rot, _poly_sub, _prep_bk_ntt,
    _rlwe_encrypt, _rot_amount, _rotation_error, _signed)

SEED = 20261220
RAMP_SCALE = 1 << 21
# (gadget base, levels). 2048/3 is the Round 155
# baseline; 64/6 and 256/4 are finer, 65536/2 coarser.
VARIANTS = ((64, 6), (256, 4), (2048, 3), (65536, 2))
RAMP_VALUES = [32, 64, 96, 128, 160, 192]
LUT6_VALUES = [0, 5, 11, 23, 31, 42]
LUT8_VALUES = [0, 7, 13, 29, 41, 66, 90, 113, 137, 171,
               199, 231]


def _decompose_bg(poly, bg, levels):
    """Signed-digit gadget decomposition of a
    polynomial with an arbitrary base and level count:
    digits in [-bg/2, bg/2), sum_j digit_j * bg^j ==
    the original coefficient (mod 2^32). Identical
    arithmetic to tfhe_n1024._decompose, with BG and
    LEVELS as parameters."""
    half = bg // 2
    digits = [[0] * N2 for _ in range(levels)]
    for i, v in enumerate(poly):
        x = _signed(v)
        for j in range(levels):
            r = x % bg
            if r >= half:
                r -= bg
            digits[j][i] = r
            x = (x - r) // bg
    return digits


def _decompose_bg_exact(poly, bg, levels):
    """True when the parameterised decomposition
    reconstructs the polynomial exactly (mod 2^32)."""
    digits = _decompose_bg(poly, bg, levels)
    for i, v in enumerate(poly):
        total = 0
        for j in range(levels):
            total += digits[j][i] * (bg ** j)
        if _signed(total & MASK) != _signed(v):
            return False
    return True


def _ggsw_encrypt_bg(rng, secret, bit, bg, levels, err=16):
    """GGSW encryption of one bit with a parameterised
    gadget: level j carries bit * bg^j. Same layout as
    tfhe_n1024._ggsw_encrypt (two rows per level)."""
    rows = []
    for j in range(levels):
        gadget = [0] * N2
        gadget[0] = (bit * (bg ** j)) & MASK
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


def _ext_product_bg(ggsw, rlwe, bg, levels):
    """Plain external product with a parameterised
    gadget (reference for the NTT version)."""
    a, b = rlwe
    da = _decompose_bg(a, bg, levels)
    db = _decompose_bg(b, bg, levels)
    out_a = [0] * N2
    out_b = [0] * N2
    for j in range(levels):
        out_a = _poly_add(out_a,
                          _poly_mul(da[j], ggsw[2 * j][0]))
        out_a = _poly_add(out_a,
                          _poly_mul(db[j], ggsw[2 * j + 1][0]))
        out_b = _poly_add(out_b,
                          _poly_mul(da[j], ggsw[2 * j][1]))
        out_b = _poly_add(out_b,
                          _poly_mul(db[j], ggsw[2 * j + 1][1]))
    return (out_a, out_b)


def _ext_product_ntt_bg(bk_ntt, rlwe, bg, levels):
    """External product with the precomputed-NTT
    bootstrapping-key rows and a parameterised gadget.
    Same transform hoisting as
    tfhe_n1024._ext_product_ntt: per level the NTTs
    of the two decomposed digit polys are computed
    once and shared between the two GGSW polys they
    multiply."""
    a, b = rlwe
    da = _decompose_bg(a, bg, levels)
    db = _decompose_bg(b, bg, levels)
    out_a = [0] * N2
    out_b = [0] * N2
    for j in range(levels):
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


def _bootstrap_bg(secret, ring_secret, bk_ntt, ciphertext,
                  test_poly, bg, levels):
    """Blind rotation + sample extraction at N = 1024
    with a parameterised gadget. bk_ntt is the
    precomputed-NTT bootstrapping key from
    _prep_bk_ntt."""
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
        prod = _ext_product_ntt_bg(bk_ntt[i], diff, bg, levels)
        acc = (_poly_add(acc[0], prod[0]),
               _poly_add(acc[1], prod[1]))
    a_out = [0] * dim
    a_out[0] = acc[0][0]
    for i in range(1, dim):
        a_out[i] = (-acc[0][N2 - i]) & MASK
    return (a_out, acc[1][0])


def _correct_keygen_bg(seed, dim, bg, levels, with_bk=True):
    rng = random.Random(seed)
    secret = [rng.randrange(2) for _ in range(dim)]
    ring_secret = list(secret) + [0] * (N2 - dim)
    bk = ([_ggsw_encrypt_bg(rng, ring_secret, bit, bg, levels)
           for bit in secret] if with_bk else None)
    return rng, secret, ring_secret, bk


def _phase_of(secret, ciphertext):
    """Signed phase of an LWE ciphertext (diagnostic,
    uses the secret)."""
    a, b = ciphertext
    return _signed((b - sum(x * y for x, y in zip(a, secret)))
                   & MASK)


def _ramp_test_poly():
    """Test polynomial P[i] = i * 2^21: the decoded
    phase of a bootstrap reads the landed coefficient
    index plus noise, so the residual against the
    known landed index is the external-product noise
    in coefficient units. Max value 1023 * 2^21 is
    just inside the signed 32-bit range."""
    return [i * RAMP_SCALE for i in range(N2)]


def _noise_model_std_coeffs(bg, levels, dim=64, err=16):
    """First-order model of the external-product noise
    standard deviation, in coefficient units (one
    coefficient = 2^21 phase units): per bit, 2 *
    LEVELS convolutions of a digit polynomial (digit
    std bg / sqrt(12)) with a GGSW error polynomial
    (error std err / sqrt(3)), each convolution a sum
    of N terms; DIM bits accumulate as a random walk.
    The model assumes every level's digits are uniform
    over [-bg/2, bg/2) - the accumulator's a-part
    digits at the top levels are in fact smaller, so
    it overestimates somewhat; the measured/model
    ratio is reported alongside."""
    digit_std = bg / math.sqrt(12)
    err_std = err / math.sqrt(3)
    total = (math.sqrt(dim * 2 * levels) * math.sqrt(N2)
             * digit_std * err_std)
    return total / RAMP_SCALE


def tfhe_gadget_error_demo() -> dict:
    t0 = time.time()
    # The bootstrap allocates millions of short-lived
    # ints and lists and no reference cycles, so the
    # cyclic collector only adds pause time here.
    gc.disable()
    try:
        return _tfhe_gadget_error_demo_inner(t0)
    finally:
        gc.enable()


def _tfhe_gadget_error_demo_inner(t0) -> dict:
    # 1) Decomposition exactness per variant, on a
    # dense random poly, a small-magnitude poly and
    # the zero poly.
    drng = random.Random(SEED)
    decompose_exact = {}
    for bg, levels in VARIANTS:
        ok = True
        test_polys = [
            [drng.randrange(Q) for _ in range(N2)],
            [drng.randint(-100000, 100000) for _ in range(N2)],
            [0] * N2,
        ]
        for poly in test_polys:
            if not _decompose_bg_exact(poly, bg, levels):
                ok = False
        decompose_exact[bg] = ok
    # 2) Optimised external product vs plain, per
    # variant, on a small DIM = 4 key.
    ext_ok = {}
    for bg, levels in VARIANTS:
        erng, esecret, ering, ebk = _correct_keygen_bg(
            SEED, 4, bg, levels)
        ebk_ntt = _prep_bk_ntt(ebk)
        ok = True
        for i in range(2):
            rlwe = _rlwe_encrypt(erng, ering,
                                 [erng.randrange(Q)
                                  for _ in range(N2)])
            if (_ext_product_bg(ebk[i], rlwe, bg, levels)
                    != _ext_product_ntt_bg(ebk_ntt[i], rlwe,
                                           bg, levels)):
                ok = False
        ext_ok[bg] = ok
    # 3) Rotation error per variant: 40 samples each,
    # same seeds and ciphertexts as Round 155, so the
    # baseline must reproduce Round 155's max 3.0 /
    # mean 1.25 exactly. The diagnostic never touches
    # the gadget, so every variant must come out
    # bit-identical - the measurement that shows the
    # rotation error is gadget-independent.
    rot = {}
    for bg, _levels in VARIANTS:
        errs = []
        for seed in range(SEED, SEED + 5):
            rng, secret, _, _ = _correct_keygen_bg(
                seed, 64, bg, 3, with_bk=False)
            for _ in range(8):
                ct = _lwe_encrypt_phase(
                    rng, secret,
                    rng.randrange(16) * (1 << 27))
                errs.append(_rotation_error(secret, ct))
        rot[bg] = errs
    rot_max = {bg: max(abs(e) for e in errs)
               for bg, errs in rot.items()}
    rot_mean = {bg: sum(abs(e) for e in errs) / len(errs)
                for bg, errs in rot.items()}
    rot_identical = all(errs == rot[VARIANTS[0][0]]
                        for errs in rot.values())
    # 4) Per variant, on a shared DIM = 64 key: ramp
    # noise probe, LUT6 control, single-table LUT8.
    lut6 = [(v * v) % 64 for v in range(64)]
    lut8s = [(v * v) % 256 for v in range(256)]
    variant_results = []
    for bg, levels in VARIANTS:
        rng, secret, ring_secret, bk = _correct_keygen_bg(
            SEED, 64, bg, levels)
        bk_ntt = _prep_bk_ntt(bk)
        # 4a) Ramp probe: decoded phase minus the
        # landed index (centre minus the diagnostic
        # rotation error) is the external-product
        # noise in coefficient units.
        tp_ramp = _ramp_test_poly()
        residuals = []
        ramp_secs = []
        for v in RAMP_VALUES:
            ct = _lwe_encrypt_phase(
                rng, secret, v * (1 << 23) + (1 << 22))
            rot_err = _rotation_error(secret, ct)
            s = time.perf_counter()
            out = _bootstrap_bg(secret, ring_secret, bk_ntt,
                                ct, tp_ramp, bg, levels)
            ramp_secs.append(time.perf_counter() - s)
            phase = _phase_of(secret, out)
            centre = 4 * v + 2
            landed = int(round(centre - rot_err)) % N2
            residuals.append(
                (phase - landed * RAMP_SCALE) / RAMP_SCALE)
        n_ramp = len(residuals)
        ramp_std = math.sqrt(
            sum(r * r for r in residuals) / n_ramp)
        ramp_max = max(abs(r) for r in residuals)
        ramp_mean = sum(abs(r) for r in residuals) / n_ramp
        ramp_s = sum(ramp_secs) / len(ramp_secs)
        # 4b) LUT6 control: square mod 64, spacing 16,
        # radius 7, input scale 2^25, half-unit offset
        # 2^24, output scale 2^25.
        tp6 = _make_test_poly(lut6, spacing=16, radius=7,
                              out_scale=1 << 25)
        lut6_ok = 0
        lut6_secs = []
        lut6_fails = []
        for v in LUT6_VALUES:
            ct = _lwe_encrypt_phase(
                rng, secret, v * (1 << 25) + (1 << 24))
            s = time.perf_counter()
            out = _bootstrap_bg(secret, ring_secret, bk_ntt,
                                ct, tp6, bg, levels)
            lut6_secs.append(time.perf_counter() - s)
            got = _lwe_decode_phase(secret, out,
                                    scale=1 << 25)
            if got == lut6[v]:
                lut6_ok += 1
            else:
                lut6_fails.append({"input": v, "got": got,
                                   "want": lut6[v]})
        lut6_s = sum(lut6_secs) / len(lut6_secs)
        # 4c) Single-table LUT8: square mod 256, spacing
        # 4, radius 1, input scale 2^23, half-unit
        # offset 2^22, output scale 2^23. Stated subset
        # of 12 inputs spread across the range.
        tp8 = _make_test_poly(lut8s, spacing=4, radius=1,
                              out_scale=1 << 23)
        lut8_ok = 0
        lut8_secs = []
        lut8_fails = []
        for v in LUT8_VALUES:
            ct = _lwe_encrypt_phase(
                rng, secret, v * (1 << 23) + (1 << 22))
            s = time.perf_counter()
            out = _bootstrap_bg(secret, ring_secret, bk_ntt,
                                ct, tp8, bg, levels)
            lut8_secs.append(time.perf_counter() - s)
            got = _lwe_decode_phase(secret, out,
                                    scale=1 << 23)
            if got == lut8s[v]:
                lut8_ok += 1
            else:
                lut8_fails.append({"input": v, "got": got,
                                   "want": lut8s[v]})
        lut8_s = sum(lut8_secs) / len(lut8_secs)
        model_std = _noise_model_std_coeffs(bg, levels)
        variant_results.append({
            "gadget_base": bg,
            "levels": levels,
            "decompose_exact": decompose_exact[bg],
            "ext_product_ntt_verified": ext_ok[bg],
            "ramp_residuals_coeffs": [
                round(r, 3) for r in residuals],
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
            "lut8_single_correct": lut8_ok,
            "lut8_single_trials": len(LUT8_VALUES),
            "lut8_single_failures": lut8_fails,
            "lut8_single_bootstrap_seconds_mean": round(
                lut8_s, 2),
        })
    lut8_feasible = any(
        vr["lut8_single_correct"] == vr["lut8_single_trials"]
        for vr in variant_results)
    return {
        "ring_degree": N2,
        "gadget_variants": [
            {"gadget_base": bg, "levels": levels}
            for bg, levels in VARIANTS],
        "decompose_exact_all": all(decompose_exact.values()),
        "ext_product_ntt_verified_all": all(ext_ok.values()),
        "rotation_error_samples_per_variant": 40,
        "rotation_error_max_abs_by_base": {
            str(bg): round(rot_max[bg], 2) for bg, _ in VARIANTS},
        "rotation_error_mean_abs_by_base": {
            str(bg): round(rot_mean[bg], 2) for bg, _ in VARIANTS},
        "rotation_error_identical_across_gadgets": rot_identical,
        "rotation_error_baseline_max_abs": round(
            rot_max[2048], 2),
        "rotation_error_baseline_mean_abs": round(
            rot_mean[2048], 2),
        "variants": variant_results,
        "lut8_single_feasible": lut8_feasible,
        "all_correct": (all(decompose_exact.values())
                        and all(ext_ok.values())
                        and rot_identical
                        and all(vr["ramp_noise_std_coeffs"] is not None
                                for vr in variant_results)),
        "total_seconds": round(time.time() - t0, 1),
    }
