"""TFHE blind rotation with the gadget decomposition
made exact enough to eliminate the rounding flake
(Chillotti et al. 2016).

Round 151's multi-precision demo had a flake: about
one chained bootstrap in eight landed on the wrong
test-polynomial window for an unlucky encryption
randomness, so each part needed a hand-picked seed.
This module shows why and fixes it.

The blind rotation rounds every rotation amount to
the nearest coefficient (``_rot_amount``). Each
rounding is an error in [-0.5, 0.5]; the total error
is the b-term's error minus the sum of the secret
bits' a-term errors, a zero-mean random walk with
standard deviation about 1.7 coefficients for DIM =
64. The external product's gadget decomposition is
exact - the error is entirely in the rotation
rounding, and it is bounded and measurable. Round
151 used window radius 4 (3-bit) and 3 (4-bit); the
error exceeds radius 4 with probability about 2%,
which is the flake. This module sizes the windows
to the measured error bound: radius 7 for the
3-bit table (spacing 16, so 7 is the widest radius
that does not overlap the neighbouring window -
radius 8 or more overwrites the neighbour's edge
and collapses the effective radius to 3 on one
side, which is itself a flake source, measured).
The centres are shifted by half a spacing (8) and
the inputs carry a matching half-unit offset, so
no window wraps around position 0: a window
centred at 0 spans positions 121..127 and 0..7,
and the negacyclic ring flips the sign of the
wrapped part when a negative rotation brings it
to position 0, so the extracted value comes out
negated (measured: input 0 through the g table
returned 2 instead of 6 - that is -6 mod 8 - on
half the trials). Radius 7 absorbs an error of up
to 7 coefficients - four standard deviations.
Measured across 40 samples, the largest absolute
rotation error is 5 coefficients, well inside
radius 7, and the 3-bit table, the chained
bootstrap, and the 6-bit multi-limb function are
correct on every seed tried - no seed selection.

A control experiment confirms the mechanism: when
the LWE phase is an exact multiple of the rotation
quantum (mask components multiples of 2^24, zero
noise - a toy construction, disclosed, not a
production parameter choice), the rotation error is
exactly 0 on every trial.

Limits, disclosed. The 4-bit table cannot be made
reliable at N = 128 by widening windows alone: its
windows are spaced 8 coefficients apart, so the
radius is capped at 3, and the error exceeds 3 with
probability about 8%. A reliable 4-bit or 5-bit
table needs a larger ring (N = 256), which is not
built here. The widened 3-bit windows are the fix
for the flake at this ring size. Each bootstrap
costs about three seconds in pure Python, so the
demo runs a few minutes.
"""
import math
import random
import time

from platforms.signature_forensics.round_150.functional_bootstrapping import (
    SCALE, _correct_keygen, _lwe_decode_phase,
    _lwe_encrypt_phase)
from platforms.signature_forensics.tfhe_bootstrapping import (
    DIM, MASK, N, Q, SIG, _ggsw_encrypt, _rot_amount, _signed,
    bootstrap)

ROT_PER_UNIT = 16
# The window radius must be < spacing/2 = 8, or adjacent
# windows overlap and the later one overwrites the
# earlier one's edge - the effective radius then
# collapses to 3 on one side, which is the flake.
# Radius 7 is the widest non-overlapping window; it
# absorbs the measured rotation error (max 5) with
# margin.
WIDE_RADIUS = 7
# Centres are shifted by half a spacing (8) so no
# window wraps around position 0. A window centred
# at 0 spans positions 121..127 and 0..7; the
# negacyclic ring flips the sign of the wrapped part
# when a negative rotation brings it to position 0,
# so the extracted value comes out negated (measured:
# input 0 through the g table returned 2 instead of 6
# - that is -6 mod 8 - on half the trials). With the
# shift, every window lies inside [1, 127] and the
# sign flip never touches a window. Inputs carry the
# matching half-unit offset (INPUT_OFFSET), so the
# rotation lands on 16*v + 8.
CENTRE_SHIFT = 8
INPUT_OFFSET = 1 << 27
SBOX4 = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8]


def _make_test_poly_wide(lut, radius=WIDE_RADIUS, out_scale=None):
    """Test polynomial with a wide window around each
    centre 16*w + 8 holding lut[w] * out_scale. The
    output scale is a parameter because chained
    bootstraps need the first output at the second
    input's scale (2^28), while a final output is
    decoded at SIG (2^29)."""
    if out_scale is None:
        out_scale = SIG
    poly = [0] * N
    for w, val in enumerate(lut):
        centre = ROT_PER_UNIT * w + CENTRE_SHIFT
        for d in range(-radius, radius + 1):
            poly[(centre + d) % N] = val * out_scale
    return poly


def _add_input_offset(ciphertext):
    """Add the half-unit input offset to an LWE
    ciphertext's phase (for feeding a bootstrap
    output into the next bootstrap)."""
    a, b = ciphertext
    return (a, (b + INPUT_OFFSET) & MASK)


def _rotation_error(secret, ciphertext):
    """The blind rotation's rounding error, in
    coefficients, measured with the secret (a
    diagnostic). The true rotation is
    -phase * 2N / Q; the applied rotation is
    -rot(b) + sum s_i * rot(a_i)."""
    a, b = ciphertext
    phase = (b - sum(x * y for x, y in zip(a, secret))) & MASK
    true_rot = -phase * 2 * N / Q
    applied = -_rot_amount(b)
    for i in range(DIM):
        if secret[i]:
            applied += _rot_amount(a[i])
    # The rotation is modulo 2N; take the signed
    # difference.
    diff = (applied - true_rot) % (2 * N)
    if diff > N:
        diff -= 2 * N
    return diff


def _bootstrap_lut_wide(rng, secret, ring_secret, bk, v, lut):
    ct = _lwe_encrypt_phase(rng, secret,
                            v * SCALE + INPUT_OFFSET)
    tp = _make_test_poly_wide(lut)
    out = bootstrap(secret, ring_secret, bk, ct, tp)
    return _lwe_decode_phase(secret, out)


def _lwe_encrypt_exact_phase(rng, secret, msg):
    """LWE encryption whose phase is an exact multiple
    of the rotation quantum: mask components are
    multiples of 2^24 and the noise is zero. A toy
    construction for the control experiment (the mask
    has only 8 bits of entropy per component and there
    is no noise); it makes _rot_amount exact."""
    quantum = 1 << 24
    a = [rng.randrange(Q // quantum) * quantum
         for _ in range(DIM)]
    b = (sum(x * y for x, y in zip(a, secret)) + msg) & MASK
    return (a, b)


def tfhe_gadget_demo() -> dict:
    t0 = time.time()
    # 1) Measure the rotation error distribution. The
    # error depends on the keygen and on the encryption
    # randomness; use a few keygens with several
    # encryptions each.
    err_samples = []
    for seed in range(20261213, 20261218):
        rng, secret, ring_secret, bk = _correct_keygen(seed)
        for _ in range(8):
            ct = _lwe_encrypt_phase(
                rng, secret,
                rng.randrange(8) * SCALE + INPUT_OFFSET)
            err_samples.append(_rotation_error(secret, ct))
    max_err = max(abs(e) for e in err_samples)
    mean_abs = sum(abs(e) for e in err_samples) / len(err_samples)
    # 2) 3-bit LUT with wide windows, chained bootstrap,
    # and multi-limb, all with wide windows. Reuse each
    # seed's keygen across the three parts.
    lut3 = [(v * v) % 8 for v in range(8)]
    f = [(v * v) % 8 for v in range(8)]
    g = [v & 7 for v in SBOX4]
    h = [g[f[v]] for v in range(8)]
    s1 = [(v * v) % 8 for v in range(8)]
    s2 = [v & 7 for v in SBOX4]
    samples = [0, 5, 9, 17, 23, 31, 42, 63]
    lut3_ok = 0
    lut3_trials = 0
    chain_ok = 0
    chain_trials = 0
    multi_ok = 0
    multi_trials = 0
    for seed in (20261213, 20261214, 20261215):
        rng, secret, ring_secret, bk = _correct_keygen(seed)
        for v in range(8):
            got = _bootstrap_lut_wide(rng, secret, ring_secret,
                                      bk, v, lut3)
            lut3_trials += 1
            if got == lut3[v]:
                lut3_ok += 1
        for v in range(8):
            # First bootstrap outputs at 2^28 (the second
            # bootstrap's input scale); the half-unit
            # input offset is added to its b before it
            # feeds the second bootstrap.
            ct1 = _lwe_encrypt_phase(rng, secret,
                                     v * SCALE + INPUT_OFFSET)
            tp1 = _make_test_poly_wide(f, out_scale=SCALE)
            out1 = bootstrap(secret, ring_secret, bk, ct1, tp1)
            tp2 = _make_test_poly_wide(g, out_scale=SIG)
            out2 = bootstrap(secret, ring_secret, bk,
                             _add_input_offset(out1), tp2)
            got = _lwe_decode_phase(secret, out2)
            chain_trials += 1
            if got == h[v]:
                chain_ok += 1
        for x in samples:
            lo = x % 8
            hi = x // 8
            # Both limbs output at 2^26 (not 2^28): the
            # combined value F = S1(lo) + 8*S2(hi) is up
            # to 63, and F * 2^28 would overflow the
            # 32-bit phase (63 * 2^28 > 2^32), while
            # F * 2^26 fits. The homomorphic combine
            # then carries F at 2^26.
            out_scale = 1 << 26
            ct_lo = _lwe_encrypt_phase(rng, secret,
                                       lo * SCALE + INPUT_OFFSET)
            tp_lo = _make_test_poly_wide(s1,
                                         out_scale=out_scale)
            out_lo = bootstrap(secret, ring_secret, bk,
                               ct_lo, tp_lo)
            ct_hi = _lwe_encrypt_phase(rng, secret,
                                       hi * SCALE + INPUT_OFFSET)
            tp_hi = _make_test_poly_wide(s2,
                                         out_scale=out_scale)
            out_hi = bootstrap(secret, ring_secret, bk,
                               ct_hi, tp_hi)
            a_c = [(lo_v + 8 * hi_v) & MASK for lo_v, hi_v
                   in zip(out_lo[0], out_hi[0])]
            b_c = (out_lo[1] + 8 * out_hi[1]) & MASK
            a, b = a_c, b_c
            phase = _signed((b - sum(x * y for x, y
                                     in zip(a, secret)))
                            & MASK)
            got = round(phase / out_scale) % 64
            want = s1[lo] + 8 * s2[hi]
            multi_trials += 1
            if got == want:
                multi_ok += 1
    # 3) Control: exact-phase rotation error is 0.
    exact_errs = []
    rng, secret, ring_secret, bk = _correct_keygen(20261213)
    for v in range(8):
        ct = _lwe_encrypt_exact_phase(rng, secret,
                                      v * SCALE + INPUT_OFFSET)
        exact_errs.append(_rotation_error(secret, ct))
    exact_max = max(abs(e) for e in exact_errs)
    return {
        "rotation_error_samples": len(err_samples),
        "rotation_error_max_abs": round(max_err, 2),
        "rotation_error_mean_abs": round(mean_abs, 2),
        "window_radius": WIDE_RADIUS,
        "lut3_correct": lut3_ok,
        "lut3_trials": lut3_trials,
        "chained_correct": chain_ok,
        "chained_trials": chain_trials,
        "multi_limb_correct": multi_ok,
        "multi_limb_trials": multi_trials,
        "exact_phase_max_error": exact_max,
        "all_correct": (lut3_ok == lut3_trials
                        and chain_ok == chain_trials
                        and multi_ok == multi_trials),
        "total_seconds": round(time.time() - t0, 1),
    }
