"""CKKS second bootstrap after fresh scaling (Round 160).

Question: Round 159's c1 lever showed that scaling a
FRESH x^4 up by 4 before its FIRST bootstrap gives a
scaled-back error of 0.00726, below the 0.01 usable
bar - the first realistic path to a surviving second
bootstrap on x^4. This module runs the actual second
bootstrap on that scaled-back output and measures
whether it survives, with the exact error. Predicted
~0.022 (0.007 carried + ~0.015 of new bootstrap
noise).

Attempts, all seed 151, x = [0.5, -0.25, 0.4, 0.1],
DELTA = 2**20, standard EvalMod [-16, 16] / degree-141
sine unless noted, one shared CKKS instance in the
fixed order control, d1, d2, d3:

- control: Round 157 stage-1 band bootstrap at
  q_in = 2**22 on fresh x^4 (sanity: reproduces
  x^4 error 0.0356, x^8 0.00329, wraps [-4, 12]).
- d1 (main): fresh x^4 scaled x4 before bootstrap 1,
  scaled back, then a chained second bootstrap
  (exhaust to DELTA, standard EvalMod). Also squares
  the second-bootstrap output to measure x^8.
- d2 (variant): same path with fresh scale x8
  (max coefficient ~0.18 < 0.25, still arcsin-safe).
- d3 (variant, conditional): narrow EvalMod
  [-8, 8] / degree-71 second bootstrap on the S=8
  scaled-back output. Ran because neither d1 nor d2
  met the 0.01 usable bar after bootstrap 2.

Measured outcome (see the staged file for the full
numbers): the prediction missed. d1 lands at x^4
error 0.0440 after bootstrap 2 - it does NOT survive
either bar, because the second bootstrap adds
+0.0365 of new error, not the ~0.015 Round 159's
a1/a2/b2 increments suggested. d2 lands at 0.0310 -
it survives the relative bar (error <= half the
0.0625 signal) by 0.00028, a 0.9% margin, but still
misses the 0.01 usable bar. d3 (narrow EvalMod) is
worse than d2 at 0.0346 and does not survive. x^8
after bootstrap 2 is destroyed on all three attempts
(errors 0.00290 / 0.00388 / 0.00398 against a 0.00391
signal max). The fresh-scale lever also shows
diminishing returns at bootstrap 1: S=8 scales back
to only 0.00600 vs S=4's 0.00752, because the
absolute bootstrap-1 noise on the scaled value
grows with S (0.0301 at S=4, 0.0480 at S=8).

Staged numbers. One bootstrap takes ~28-67 s on a
quiet machine and ~80-120 s under Round contention,
so the 6 bootstraps below would take ~5-10 minutes
live, over the ~5 minute demo cap. The numbers are
therefore precomputed once by the staged script
``run_staged.py`` (Round 160 goal workspace,
ckks_second/), whose output
``ckks_second_bootstrap_scaled_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_scaled_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/scale do not match. The control
reproduces Round 157 exactly: x^4 error 0.03557,
x^8 after one square 0.00329, wraps [-4, 12].

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors are
noisy per-seed measurements, not guarantees - the
second-bootstrap increments measured here (+0.0365,
+0.0250, +0.0286) are all larger than Round 159's
typical +0.013-0.016, which is exactly why the
~0.022 prediction missed. Pure-float arithmetic;
the demo itself runs in seconds.
"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, SEED, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_NARROW, EVALMOD_STANDARD,
    SURVIVE_FRACTION, USABLE, _coeff_max, _evalmod_fit_error,
    _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 160 goal workspace,
# ckks_second/run_staged.py).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_scaled_staged.json")
# Round 159 c1 scaled-back first-bootstrap error, for
# the cross-round comparison (same seed/config; the
# RNG order differs, so a small shift is expected).
ROUND159_C1_SCALED_BACK = 0.007264694916533439
# The Round 159 prediction for d1's second bootstrap.
PREDICTED_D1_SECOND_BOOTSTRAP = 0.022


def ckks_second_bootstrap_scaled_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 160 goal "
            "workspace, ckks_second/) — one bootstrap "
            "takes ~28-67 s quiet and ~80-120 s under "
            "Round contention, so the 6 bootstraps are "
            "precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED or staged["scale_bits"] != 20:
        raise RuntimeError(
            "staged results are for seed %r / %r-bit "
            "levels, not seed 151 / 20-bit levels"
            % (staged.get("seed"), staged.get("scale_bits")))
    if (staged.get("bootstraps_precomputed") != 6
            or "d1_fresh_scale_s4_second_bootstrap"
            not in staged.get("attempts", {})
            or "d2_fresh_scale_s8_second_bootstrap"
            not in staged.get("attempts", {})
            or "d3_narrow_evalmod_second_bootstrap_s8"
            not in staged.get("attempts", {})):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 6 bootstraps); re-run run_staged.py "
            "in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed")))

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    fit_narrow = _evalmod_fit_error(
        EVALMOD_NARROW["range"], EVALMOD_NARROW["sine_degree"])
    coeff_table = {
        "x4": _coeff_max(X4),
        "4*x4": _coeff_max([4 * v for v in X4]),
        "8*x4": _coeff_max([8 * v for v in X4]),
    }
    # Arcsin safety: the EvalMod arcsin step recovers
    # the true value only while the coefficient is
    # <= 0.25; S=8 stays below it, S=16 does not
    # (Round 159 measured 16*x^4 above 0.25).
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_8x_x4": coeff_table["8*x4"],
        "coeff_max_8x_x4_below_arcsin_limit":
            coeff_table["8*x4"] <= ARCSIN_LIMIT,
        "prediction": (
            "S=8 is arcsin-safe (max coefficient %.4g "
            "<= 0.25), so its second bootstrap should "
            "behave like the S=4 one with a smaller "
            "carried error."
            % coeff_table["8*x4"]),
    }

    attempts = staged["attempts"]
    control = staged["control"]
    d1 = attempts["d1_fresh_scale_s4_second_bootstrap"]
    d2 = attempts["d2_fresh_scale_s8_second_bootstrap"]
    d3 = attempts["d3_narrow_evalmod_second_bootstrap_s8"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {
        "d1_s4_second_bootstrap_x4": _survival(
            d1["x4_error_after_second_bootstrap"], X4_MAX),
        "d1_s4_second_bootstrap_x8": _survival(
            d1["x8_error_after_second_bootstrap"], X8_MAX),
        "d2_s8_second_bootstrap_x4": _survival(
            d2["x4_error_after_second_bootstrap"], X4_MAX),
        "d2_s8_second_bootstrap_x8": _survival(
            d2["x8_error_after_second_bootstrap"], X8_MAX),
        "d3_narrow_s8_second_bootstrap_x4": _survival(
            d3["x4_error_after_second_bootstrap"], X4_MAX),
        "d3_narrow_s8_second_bootstrap_x8": _survival(
            d3["x8_error_after_second_bootstrap"], X8_MAX),
        "d1_s4_first_bootstrap_scaled_back": _survival(
            d1["x4_error_after_first_bootstrap_scaled_back"],
            X4_MAX),
        "d2_s8_first_bootstrap_scaled_back": _survival(
            d2["x4_error_after_first_bootstrap_scaled_back"],
            X4_MAX),
    }
    # The second bootstrap's own added error on each
    # attempt: after minus before.
    increments = {
        "d1_s4": (d1["x4_error_after_second_bootstrap"]
                  - d1["x4_error_before_second_bootstrap"]),
        "d2_s8": (d2["x4_error_after_second_bootstrap"]
                  - d2["x4_error_before_second_bootstrap"]),
        "d3_narrow_s8": (d3["x4_error_after_second_bootstrap"]
                         - d3["x4_error_before_second_bootstrap"]),
    }
    # First-bootstrap diminishing returns: S=8 scales
    # back to only slightly less than S=4, because the
    # absolute bootstrap-1 noise on the scaled value
    # grows with S.
    scaling_returns = {
        "first_bootstrap_scaled_error_s4":
            d1["scaled_x4_error_after_first_bootstrap"],
        "first_bootstrap_scaled_error_s8":
            d2["scaled_x4_error_after_first_bootstrap"],
        "first_bootstrap_scaled_back_error_s4":
            d1["x4_error_after_first_bootstrap_scaled_back"],
        "first_bootstrap_scaled_back_error_s8":
            d2["x4_error_after_first_bootstrap_scaled_back"],
        "scaled_back_improvement_s8_over_s4":
            (d1["x4_error_after_first_bootstrap_scaled_back"]
             - d2["x4_error_after_first_bootstrap_scaled_back"]),
        "scaled_back_improvement_fraction":
            (1 - d2["x4_error_after_first_bootstrap_scaled_back"]
             / d1["x4_error_after_first_bootstrap_scaled_back"]),
        "round159_c1_scaled_back_error":
            ROUND159_C1_SCALED_BACK,
        "d1_scaled_back_vs_round159_c1":
            (d1["x4_error_after_first_bootstrap_scaled_back"]
             - ROUND159_C1_SCALED_BACK),
    }
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for key in ("d1_s4_second_bootstrap_x8",
                "d2_s8_second_bootstrap_x8",
                "d3_narrow_s8_second_bootstrap_x8"):
        verdicts[key]["usable_absolute_bar_applies"] = False
        verdicts[key]["usable_absolute_bar_note"] = (
            "the 0.01 bar is an x^4-scale bar; the x^8 "
            "signal max 0.00391 is itself below 0.01, "
            "so judge x^8 by the relative bar")
    survivors = [k for k, v in verdicts.items()
                 if v["survives_error_clearly_below_signal"]]
    usable = [k for k, v in verdicts.items()
              if v["usable_error_below_0.01"]
              and v.get("usable_absolute_bar_applies", True)]
    conclusion = (
        "Control reproduces Round 157 (x^4 error %.4g, "
        "x^8 after one square %.4g, wraps [%g, %g]). "
        "First bootstrap after fresh scaling: S=4 scales "
        "back to %.4g (Round 159 c1 measured %.4g, "
        "difference %+.4g - same seed/config, different "
        "RNG order), S=8 to %.4g - only %.1f%% better "
        "for twice the scale, because the absolute "
        "bootstrap-1 noise on the scaled value grows "
        "with S (%.4g at S=4, %.4g at S=8). Second "
        "bootstrap on x^4: d1 (S=4) %.4g vs the %.4g "
        "prediction - the prediction missed, because "
        "bootstrap 2 adds %+.4g of new error, not "
        "~0.015; d1 survives neither bar (signal "
        "%.4g). d2 (S=8) %.4g - survives the relative "
        "bar (<= %.4g) by %.4g, a %.1f%% margin, but "
        "misses the 0.01 usable bar. d3 (narrow "
        "EvalMod on S=8) %.4g - worse than d2, "
        "survives neither bar; the EvalMod fit is not "
        "the lever (plaintext fit errors %.4g standard, "
        "%.4g narrow, both far below the floor). x^8 "
        "after bootstrap 2 is destroyed on all three "
        "attempts (%.4g / %.4g / %.4g against a %.4g "
        "signal max). Next lever: the second-bootstrap "
        "increment itself is the blocker (+%.4g to "
        "+%.4g here vs +0.013-0.016 in Round 159), so "
        "a surviving second bootstrap needs the "
        "increment down, not the carried error - a "
        "larger bootstrap modulus or a different DELTA "
        "are the alternates; fresh scaling alone "
        "cannot close the gap at S<=8, and S=16 is "
        "arcsin-unsafe."
        % (control["stage1_x4_error"],
           control["stage1_x8_error"],
           control["stage1_wrap_range"][0],
           control["stage1_wrap_range"][1],
           d1["x4_error_after_first_bootstrap_scaled_back"],
           ROUND159_C1_SCALED_BACK,
           scaling_returns["d1_scaled_back_vs_round159_c1"],
           d2["x4_error_after_first_bootstrap_scaled_back"],
           100 * scaling_returns["scaled_back_improvement_fraction"],
           d1["scaled_x4_error_after_first_bootstrap"],
           d2["scaled_x4_error_after_first_bootstrap"],
           d1["x4_error_after_second_bootstrap"],
           PREDICTED_D1_SECOND_BOOTSTRAP,
           increments["d1_s4"],
           X4_MAX,
           d2["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - d2["x4_error_after_second_bootstrap"],
           100 * (SURVIVE_FRACTION * X4_MAX
                  - d2["x4_error_after_second_bootstrap"])
           / (SURVIVE_FRACTION * X4_MAX),
           d3["x4_error_after_second_bootstrap"],
           fit_standard,
           fit_narrow,
           d1["x8_error_after_second_bootstrap"],
           d2["x8_error_after_second_bootstrap"],
           d3["x8_error_after_second_bootstrap"],
           X8_MAX,
           min(increments.values()),
           max(increments.values())))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "scale_bits": 20,
        "delta": 1 << 20,
        "bootstrap_modulus_bits": Q_BIG[20].bit_length(),
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_narrow": EVALMOD_NARROW,
        "evalmod_fit_error_standard_live": fit_standard,
        "evalmod_fit_error_narrow_live": fit_narrow,
        "coeff_max_over_delta_live": coeff_table,
        "arcsin_threshold_analysis_live": arcsin_analysis,
        "x4_signal_max": X4_MAX,
        "x8_signal_max": X8_MAX,
        "usable_absolute_bar": USABLE,
        "survival_definition":
            "error <= 0.5 * signal_max (clearly below the signal)",
        "predicted_d1_second_bootstrap_x4_error":
            PREDICTED_D1_SECOND_BOOTSTRAP,
        "control_stage1_round157_reproduction": control,
        "attempts": attempts,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "second_bootstrap_added_error": increments,
        "fresh_scaling_diminishing_returns": scaling_returns,
        "staged": {
            "path": STAGED_PATH,
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "bootstraps_precomputed": staged.get("bootstraps_precomputed"),
            "why_staged": staged.get("why_staged"),
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
