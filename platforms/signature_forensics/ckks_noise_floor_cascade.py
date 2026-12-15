"""CKKS cascade that respects the ~0.03 noise floor (Round 159).

Question: after the Round 157 band bootstrap refreshes x^4,
does any post-bootstrap circuit SURVIVE a second bootstrap?
Round 158 answered "no" for the squared circuits: chained
second bootstraps run cleanly but the absolute bootstrap
noise floor of order 0.02-0.06 drowns x^8 (signal max
0.0039) and x^16 (signal max 1.5e-05), and direct second
bootstraps fail catastrophically (errors of order 1e84,
wraps of order 2**260, far outside any EvalMod range).

This module tries, in order:

(a) Low-degree post-bootstrap circuits, fed into a chained
    second bootstrap (exhaust to DELTA = 2**20 first, the
    only reachable modulus at or below 2**22.4):
    - identity on x^4 (degree 1 in the stage-1 output,
      signal max 0.0625) - the baseline Round 158 did not
      measure;
    - x^2 (signal max 0.25) and x^3 (signal max 0.125),
      each with its own genuine first bootstrap at
      q_in = 2**22 and then a chained second bootstrap.
    Survival means the error after bootstrap 2 is clearly
    below the signal (err <= 0.5 * signal max); the
    Round 157 absolute usability bar (err < 0.01) is
    reported separately.
(b) A different EvalMod strategy for the second bootstrap:
    - a narrow EvalMod, [-8, 8] with a degree-71 sine
      (vs [-16, 16] / degree 141), on the same key
      instance and the same chained x^4 input;
    - rescaling the signal up before the second bootstrap
      (x4 -> 4*x4, then 16*x4) and back after it. The
      scale-up is multiply_plain + rescale on the
      stage-1 output at q_out = 2**300, so the rescale
      lands at 2**280 and the exhaustion still reaches
      DELTA.
(c) The measured floor, the best attempt's numbers, and
    the next lever: scaling a FRESH value up before its
    FIRST bootstrap (x^4 at q_in = 2**22 scaled x4,
    bootstrapped once, scaled back) - the staged run
    probes this once, because it distinguishes "the
    floor is absolute" (scaling helps a fresh value)
    from "the floor scales with the signal".

Staged numbers. One bootstrap takes ~36 s on a quiet
machine and ~80-111 s under the contention of a Round
159 run (measured in the timing probes for this module),
so a live demo of the 10 bootstraps below would take
~15 minutes, far over the ~5 minute demo cap. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 159 goal workspace,
ckks_cascade/), whose output
``ckks_noise_floor_cascade_staged.json`` also ships
with this module, and ``ckks_noise_floor_cascade_demo()``
loads that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes, the
arcsin threshold analysis), recomputes every verdict
live from the staged errors, and returns in seconds.
The staged file records its seed, configuration and
wall time; the demo refuses to run if the staged file
is absent or its seed/scale do not match. The control
(stage 1) reproduces Round 157 exactly: x^4 error
0.0356, x^8 after one square 0.00329, wraps [-4, 12].

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors are
noisy per-seed measurements, not guarantees.
Pure-float arithmetic; the demo itself runs in seconds.
"""
import json
import math
import os
import time

from platforms.signature_forensics.ckks_bootstrapping import (
    DELTA, NSLOT, encode_c)
from platforms.signature_forensics.ckks_bootstrapping_sine import (
    _cheb_fit, _eval_poly, _sine_evalmod_coefficients)
from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, SEED, X, X4, X8)
from platforms.signature_forensics.ckks_wide_evalmod import (
    _clenshaw_eval)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

DELTA20 = 1 << 20
Q_IN_BAND = 1 << 22
Q_ENC = 1 << 62
X2 = [v ** 2 for v in X]
X3 = [v ** 3 for v in X]
X16 = [v ** 16 for v in X]
X2_MAX = max(abs(v) for v in X2)
X3_MAX = max(abs(v) for v in X3)
X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
X16_MAX = max(abs(v) for v in X16)
# Round 157 absolute usability bar.
USABLE = 0.01
# "Clearly below the signal": error at most half the
# signal max.
SURVIVE_FRACTION = 0.5
# The EvalMod arcsin step recovers the true value only
# while |true| <= 0.25 (2*pi*true inside [-pi/2, pi/2]);
# above that the sine+arcsin composition returns the
# triangle wave, not the value.
ARCSIN_LIMIT = 0.25
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 159 goal workspace,
# ckks_cascade/run_staged.py).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_noise_floor_cascade_staged.json")
# EvalMod configurations used.
EVALMOD_STANDARD = {"range": 16.0, "sine_degree": 141,
                    "arcsin_degree": 9}
EVALMOD_NARROW = {"range": 8.0, "sine_degree": 71,
                  "arcsin_degree": 9}


def _max_err(dec, want):
    """Max absolute slot error of a decrypted vector."""
    return max(abs(g - w) for g, w in zip(dec, want))


def _coeff_max(vec):
    """Max |coefficient| / DELTA of the encoding of a
    slot vector: the magnitude the EvalMod's arcsin
    step must handle (it needs <= 0.25)."""
    pt = encode_c([complex(v, 0) for v in vec])
    return max(abs(v) / DELTA for v in pt)


def _evalmod_fit_error(R, deg):
    """Plaintext composed-EvalMod fit error at [-R, R]
    for a sine Chebyshev degree ``deg``: Clenshaw sine
    plus the degree-9 arcsin Taylor, on v = K + true
    with |true| <= 0.05, K in [-R, R]."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      R, deg)
    _, mono_arc = _sine_evalmod_coefficients()
    fit_err = 0.0
    for K in range(-int(R), int(R) + 1):
        for i in range(21):
            v = K - 0.05 + 0.1 * i / 20
            f = _eval_poly(mono_arc,
                           _clenshaw_eval(c_sin, v, R))
            fit_err = max(fit_err, abs(f - (v - round(v))))
    return fit_err


def _eval_sine_narrow(ck, ct, q):
    """EvalMod by sine + arcsin with the narrow
    [-8, 8], degree-71 sine, on the given instance.
    Same arcsin (degree-9 Taylor) as the standard
    EvalMod; only the sine range/degree change."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      EVALMOD_NARROW["range"],
                      EVALMOD_NARROW["sine_degree"])
    _, mono_arc = _sine_evalmod_coefficients()
    s, q2 = ck._eval_cheb_clenshaw(
        ct, c_sin, EVALMOD_NARROW["range"], q)
    f, q3 = ck._eval_poly_horner(s, mono_arc, q2)
    return f, q3


def _bootstrap_narrow(ck, ct, q_in):
    """Refresh with the narrow [-8, 8] degree-71
    EvalMod, on the same key instance / bootstrap
    modulus as the standard bootstrap (so the
    ciphertext stays decryptable by this instance).
    Returns (refreshed_ct, modulus, wrap_min,
    wrap_max). Only valid when the CoeffToSlot wraps
    lie inside [-8, 8] - true for a chained input at
    q_in = DELTA, where the wraps are [0, 3]."""
    ct_big = ([v % ck.qbig for v in ct[0]],
              [v % ck.qbig for v in ct[1]])
    c_low, c_high, q1 = ck.coeff_to_slot(ct_big, ck.qbig)
    low_vals = ck.decrypt(c_low, q1, ck.delta)
    high_vals = ck.decrypt(c_high, q1, ck.delta)
    wraps = [round(v.real)
             for v in list(low_vals) + list(high_vals)]
    e_low, q2 = _eval_sine_narrow(ck, c_low, q1)
    e_high, _ = _eval_sine_narrow(ck, c_high, q1)
    out, q3 = ck.slot_to_coeff(e_low, e_high, q2)
    return out, q3, min(wraps), max(wraps)


def _scale_up(ck, ct, q, factor):
    """Multiply the slots by ``factor`` (plaintext
    multiply + rescale: one level). Returns
    (ct, q) with q one level lower."""
    return ck.rescale(
        ck.multiply_plain(ct, [float(factor) + 0j] * NSLOT, q),
        q)


def _scale_down(ck, ct, q, factor):
    """Inverse of _scale_up: divide the slots by
    ``factor`` (plaintext multiply by 1/factor +
    rescale: one level)."""
    return ck.rescale(
        ck.multiply_plain(ct, [1.0 / factor + 0j] * NSLOT, q),
        q)


def _survival(err, signal_max):
    """Survival verdict for one attempt: the error is
    clearly below the signal when it is at most half
    the signal max; usable is the Round 157 absolute
    bar of 0.01."""
    return {
        "error": err,
        "signal_max": signal_max,
        "error_over_signal": (err / signal_max
                              if signal_max else float("inf")),
        "survives_error_clearly_below_signal":
            err <= SURVIVE_FRACTION * signal_max,
        "usable_error_below_0.01": err < USABLE,
    }


def ckks_noise_floor_cascade_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 159 goal "
            "workspace, ckks_cascade/) — one bootstrap "
            "takes ~36 s quiet and ~80-111 s under "
            "Round 159 contention, so the 10 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED or staged["scale_bits"] != 20:
        raise RuntimeError(
            "staged results are for seed %r / %r-bit "
            "levels, not seed 151 / 20-bit levels"
            % (staged.get("seed"), staged.get("scale_bits")))
    if (staged.get("bootstraps_precomputed") != 10
            or "next_lever" not in staged):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 10 bootstraps); re-run run_staged.py "
            "in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed")))

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    fit_narrow = _evalmod_fit_error(
        EVALMOD_NARROW["range"], EVALMOD_NARROW["sine_degree"])
    coeff_table = {
        "x2": _coeff_max(X2),
        "x3": _coeff_max(X3),
        "x4": _coeff_max(X4),
        "2*x4": _coeff_max([2 * v for v in X4]),
        "4*x4": _coeff_max([4 * v for v in X4]),
        "16*x4": _coeff_max([16 * v for v in X4]),
    }
    # The arcsin threshold analysis for the S=16
    # attempt: 16*x^4 already has a coefficient above
    # 0.25, so its EvalMod must triangle-wave at least
    # that coefficient; 4*x^4 stays below it.
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_16x_x4": coeff_table["16*x4"],
        "coeff_max_16x_x4_above_arcsin_limit":
            coeff_table["16*x4"] > ARCSIN_LIMIT,
        "prediction": (
            "S=4 is arcsin-safe (max coefficient %.4g "
            "<= 0.25) so its second bootstrap should "
            "behave like the unscaled one; S=16 is "
            "NOT arcsin-safe (max coefficient %.4g "
            "> 0.25) so its EvalMod must corrupt at "
            "least the largest coefficient."
            % (coeff_table["4*x4"], coeff_table["16*x4"])),
    }

    attempts = staged["attempts"]
    control = staged["control"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {
        "a1_identity_x4": _survival(
            attempts["a1_identity_x4"]["x4_error_after_second_bootstrap"],
            X4_MAX),
        "a2_x2": _survival(
            attempts["a2_x2"]["x2_error_after_second_bootstrap"],
            X2_MAX),
        "a3_x3": _survival(
            attempts["a3_x3"]["x3_error_after_second_bootstrap"],
            X3_MAX),
        "b1_narrow_evalmod_x4": _survival(
            attempts["b1_narrow_evalmod_x4"]["x4_error_after_second_bootstrap"],
            X4_MAX),
        "b2_rescale_s4_x4": _survival(
            attempts["b2_rescale_s4_x4"]["x4_error_after_second_bootstrap_scaled_back"],
            X4_MAX),
        "b3_rescale_s16_x4": _survival(
            attempts["b3_rescale_s16_x4"]["x4_error_after_second_bootstrap_scaled_back"],
            X4_MAX),
        "c1_fresh_scale_s4_before_first_bootstrap": _survival(
            attempts["c1_fresh_scale_s4"]["x4_error_after_first_bootstrap_scaled_back"],
            X4_MAX),
    }
    survivors = [k for k, v in verdicts.items()
                 if v["survives_error_clearly_below_signal"]]
    # The measured floor: the second-bootstrap errors
    # on the small-signal attempts, in absolute units.
    floor_measurements = [
        attempts["a1_identity_x4"]["x4_error_after_second_bootstrap"],
        attempts["b1_narrow_evalmod_x4"]["x4_error_after_second_bootstrap"],
        attempts["a2_x2"]["x2_error_after_second_bootstrap"],
        attempts["a3_x3"]["x3_error_after_second_bootstrap"],
        attempts["b2_rescale_s4_x4"]["x4_error_after_second_bootstrap_scaled_back"],
        attempts["b3_rescale_s16_x4"]["x4_error_after_second_bootstrap_scaled_back"],
    ]
    floor_min = min(floor_measurements)
    floor_max = max(floor_measurements)
    best = min(verdicts.items(),
               key=lambda kv: kv[1]["error_over_signal"])
    conclusion = (
        "Control reproduces Round 157 (x^4 error %.4g, "
        "x^8 after one square %.4g, wraps [%g, %g]). "
        "Second-bootstrap errors stay in the %.4g-%.4g "
        "absolute band on every attempt - the ~0.03 "
        "noise floor. Low-degree circuits: x^4 identity "
        "after bootstrap 2 %.4g (signal %.4g, survives: "
        "%s), x^2 %.4g (signal %.4g, survives: %s), "
        "x^3 %.4g (signal %.4g, survives: %s). Narrow "
        "EvalMod [-8, 8] / degree 71 on x^4: %.4g "
        "(survives: %s) - no floor improvement, and its "
        "plaintext fit error %.4g is already far below "
        "the floor, so the floor is not the EvalMod "
        "fit. Rescale-up S=4: %.4g after scaling back "
        "(survives: %s) - no gain, because the "
        "stage-1 error scales up with the signal "
        "(%.4g on 4*x^4 before bootstrap 2) and the "
        "bootstrap carries it through. Rescale-up "
        "S=16: %.4g after scaling back (survives: %s) "
        "- no catastrophic failure despite the arcsin "
        "prediction (16*x^4 max coefficient %.4g > "
        "0.25): the scaled input error (%.4g on 16*x^4 "
        "before bootstrap 2) already dominates and the "
        "bootstrap adds only ~%.4g, so any extra arcsin "
        "damage is invisible at the slot level. "
        "Best attempt by error/signal is %s (%.4g of "
        "its signal). Next lever: %s"
        % (control["stage1_x4_error"],
           control["stage1_x8_error"],
           control["stage1_wrap_range"][0],
           control["stage1_wrap_range"][1],
           floor_min, floor_max,
           attempts["a1_identity_x4"]["x4_error_after_second_bootstrap"],
           X4_MAX, verdicts["a1_identity_x4"]["survives_error_clearly_below_signal"],
           attempts["a2_x2"]["x2_error_after_second_bootstrap"],
           X2_MAX, verdicts["a2_x2"]["survives_error_clearly_below_signal"],
           attempts["a3_x3"]["x3_error_after_second_bootstrap"],
           X3_MAX, verdicts["a3_x3"]["survives_error_clearly_below_signal"],
           attempts["b1_narrow_evalmod_x4"]["x4_error_after_second_bootstrap"],
           verdicts["b1_narrow_evalmod_x4"]["survives_error_clearly_below_signal"],
           fit_narrow,
           attempts["b2_rescale_s4_x4"]["x4_error_after_second_bootstrap_scaled_back"],
           verdicts["b2_rescale_s4_x4"]["survives_error_clearly_below_signal"],
           attempts["b2_rescale_s4_x4"]["scaled_x4_error_before_second_bootstrap"],
           attempts["b3_rescale_s16_x4"]["x4_error_after_second_bootstrap_scaled_back"],
           verdicts["b3_rescale_s16_x4"]["survives_error_clearly_below_signal"],
           coeff_table["16*x4"],
           attempts["b3_rescale_s16_x4"]["scaled_x4_error_before_second_bootstrap"],
           attempts["b3_rescale_s16_x4"]["scaled_x4_error_after_second_bootstrap"]
           - attempts["b3_rescale_s16_x4"]["scaled_x4_error_before_second_bootstrap"],
           best[0], best[1]["error_over_signal"],
           staged["next_lever"]))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x2": X2,
        "input_x3": X3,
        "input_x4": X4,
        "input_x8": X8,
        "input_x16": X16,
        "scale_bits": 20,
        "delta": DELTA20,
        "bootstrap_modulus_bits": Q_BIG[20].bit_length(),
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_narrow": EVALMOD_NARROW,
        "evalmod_fit_error_standard_live": fit_standard,
        "evalmod_fit_error_narrow_live": fit_narrow,
        "coeff_max_over_delta_live": coeff_table,
        "arcsin_threshold_analysis_live": arcsin_analysis,
        "x2_signal_max": X2_MAX,
        "x3_signal_max": X3_MAX,
        "x4_signal_max": X4_MAX,
        "x8_signal_max": X8_MAX,
        "x16_signal_max": X16_MAX,
        "usable_absolute_bar": USABLE,
        "survival_definition":
            "error <= 0.5 * signal_max (clearly below the signal)",
        "control_stage1_round157_reproduction": control,
        "attempts": attempts,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "measured_second_bootstrap_floor_band": [floor_min, floor_max],
        "staged": {
            "path": STAGED_PATH,
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "bootstraps_precomputed": staged.get("bootstraps_precomputed"),
            "why_staged": staged.get("why_staged"),
            "replication_probe2": staged.get("replication_probe2"),
        },
        "next_lever": staged["next_lever"],
        "c1_fresh_scale_result": attempts["c1_fresh_scale_s4"],
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
