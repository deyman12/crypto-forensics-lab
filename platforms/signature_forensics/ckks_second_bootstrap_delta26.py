"""CKKS second bootstrap at DELTA = 2**26 (Round 165),
plus the increment decomposition Round 164 named.

Question: Round 164's e7 (DELTA 2**25) halved the
second-bootstrap total vs e6 (0.00224 vs 0.00436)
and the increment fell 49% (+0.00352 -> +0.00179),
so the DELTA lever was NOT exhausted, but the
fitted floor (0.00070-0.00154) was close - the
current increment only a factor of 1.16-2.57 above
it. The fits predicted the 2**26 increment at
0.00124-0.00188, for a total near 0.0014-0.0023.
This module runs the DELTA 2**26 confirmation on
the same path Round 160 used for its main attempt
d1 (fresh x^4 scaled x4 before its first bootstrap,
scaled back, then a chained second bootstrap), with
the Round 164 e7 config reproduced first as the
control, and then decomposes the increment: a
second bootstrap on a FRESH encryption of the same
x^4 at the same q_in (DELTA 2**26) isolates
bootstrap-2's own added noise from the carried
first-bootstrap error.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e7_delta25_reproduction (DELTA 2**25, modulus
  2**4250, seed 151): the Round 164 e7 config
  re-run as the control. It reproduces Round 164 e7
  EXACTLY on this machine (control 0.00124989,
  first scaled-back 0.000450635, second x4
  0.00223868, x8 0.000282658, increment +0.00178836
  - every delta 0.0, within the 1e-9 tolerance).
- e8_delta26 (DELTA 2**26, modulus 2**4420, 553
  limbs, q_in 2**28, seed 151): control 0.00073517,
  first scaled-back 0.000151493, second x4
  **0.000723156**, x8 0.0000901563, increment
  **+0.000571707**. The second bootstrap MEETS the
  0.01 usable bar (margin 0.00928) and the relative
  bar (0.03125) with room to spare - the total fell
  68% vs e7 (ratio 0.323), the increment fell 68%
  (+0.00179 -> +0.00057, ratio 0.320), the control
  fell 41% (ratio 0.588) and the carried
  first-bootstrap error fell 66% (ratio 0.336).

Measured outcome (see the staged file for the full
numbers): the Round 164 prediction does NOT hold -
in the good direction. The predicted 2**26
increment was 0.00124-0.00188 and the predicted
total 0.0014-0.0023; the measured increment is
0.00057171 (0.46x the low end of the predicted
range) and the measured total is 0.00072316 (0.52x
the low end). The increment fell MORE than halving
(68%), so the DELTA lever shows no exhaustion
signature at 2**26 - but blind doubling past 2**26
is closed as the main lever regardless (see the
next-lever section): the increment is now small
enough that the remaining gains live inside
bootstrap-2 itself, not in the scale. The refit
over all seven increment points gives floor
~0.00055; over the last three it gives a NEGATIVE
floor (~-0.00029), over the last four ~0.00075 -
the floor model (increment = floor + A * 2**(-k))
is breaking: the increment is falling faster than
the model allows a positive floor for, so the
Round 164 fitted floor (0.00070-0.00154) is
falsified as a lower bound on the increment - the
measured 2**26 increment (0.00057) already sits
below its low end. The 1/DELTA model now predicts
the chained path almost exactly (actual over
predicted 1.05x at 2**26, vs 1.63x at 2**25), while
the control sits at 1.32x - the chained path's
extra term has shrunk with the scale. The x^8
channel tracks the x^4 improvement this time
(0.0000902 vs 0.0002827 at 2**25, ratio 0.319),
unlike the 2**25 rise.

Decomposition (same DELTA 2**26 parameters, fresh
encryption of the same x^4 at the same q_in =
DELTA): the fresh second bootstrap lands at x^4
error 0.000461462, i.e. bootstrap-2's own added
noise is 0.000461435 (pre-bootstrap error 2.7e-08,
negligible) - 80.7% of the chained increment
(0.00057171). The carried first-bootstrap error
before the chained second bootstrap is 0.000151449
- 20.9% of the chained total (0.00072316). Own
noise plus carried error sum to 0.00061288 against
the chained total 0.00072316, so the chained
increment is 1.24x bootstrap-2's own noise: the
split is approximately additive with a ~24%
interaction term. The floor is therefore
bootstrap-2's own noise, not carried error - and
the fresh own-noise measurement (0.000461) sits
below the Round 164 fitted floor's low end
(0.00070), confirming the fitted floor was an
artefact of the 2**24 stall inflating the fits,
not a measured constant. The decomposition is
conclusive at this seed and config: the fresh path
shares the config, the q_in, the EvalMod and the
instance family with the chained path, and its
pre-bootstrap error is five orders of magnitude
below the measured noise. Its one caveat is the
single seed: the 1.24x chained-over-fresh ratio
could move with the seed (the 2**24 stall showed
one seed can move an increment ratio by ~40%),
so a multi-seed spread is the check that would
settle the interaction term, not the split itself.

Staged numbers. One bootstrap takes ~37-60 s on a
quiet machine at these moduli, so the 7 bootstraps
below would take ~5-6 minutes live, over the ~5
minute demo cap when combined with the live
analyses. The numbers are therefore precomputed
once by the staged script ``run_staged.py`` (Round
165 workspace, ckks_delta26/), whose output
``ckks_second_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_delta26_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict,
the prediction check, the floor fit and the
decomposition split live from the staged errors,
and returns in seconds. The staged file records
its seed, configuration and wall time; the demo
refuses to run if the staged file is absent or its
seed/bootstrap count do not match. The control is
reproduced procedurally on each config's instance
(fresh x^4 band bootstrap at q_in = 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, so the refitted floor
range (-0.00029 to 0.00075) is a fit over noisy
points, not a measured constant, and the negative
last-three floor says the floor model itself no
longer fits the series. The 2**20 and 2**21
increments in the fit are the rounded values
reported in the earlier rounds (+0.0365, +0.0205);
the 2**22-2**26 increments are exact staged
values. Pure-float arithmetic; the demo itself runs
in seconds. No computed float is ever compared
with exact equality in this module: every float
comparison against a reference uses an absolute
tolerance of 1e-9 (load-bearing, because the
least-squares sums in the floor fit differ by ~1
ULP across Python versions - 3.12 uses Neumaier
summation, 3.10/3.11 naive summation - and an
exact-equality assert on a computed float fails
CI on 3.10/3.11 while passing on 3.12).
"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, SEED, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_STANDARD, SURVIVE_FRACTION, USABLE,
    _coeff_max, _evalmod_fit_error, _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 165 workspace, ckks_delta26/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_delta26_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 164 e7, which the reproduction config must
# match.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND164_E7_CONTROL_X4 = 0.0012498856431717423
ROUND164_E7_CONTROL_X8 = 0.00015722518579441448
ROUND164_E7_FIRST_SCALED_BACK_X4 = 0.0004506345671140635
ROUND164_E7_SECOND_BOOTSTRAP_X4 = 0.0022386833714638406
ROUND164_E7_SECOND_BOOTSTRAP_X8 = 0.0002826579058659751
ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT = 0.0017883595587988577
# Round 164's prediction for this round, and its
# fitted floor range - the prediction check below
# tests both against the measured 2**26 numbers.
ROUND164_PREDICTED_INCREMENT_26_LOW = 0.00124
ROUND164_PREDICTED_INCREMENT_26_HIGH = 0.00188
ROUND164_PREDICTED_TOTAL_26_LOW = 0.0014
ROUND164_PREDICTED_TOTAL_26_HIGH = 0.0023
ROUND164_FITTED_FLOOR_LOW = 0.00070
ROUND164_FITTED_FLOOR_HIGH = 0.00154
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats (in particular the least-squares floor fit,
# whose sums differ by ~1 ULP across Python versions
# because 3.12 uses Neumaier summation and 3.10/3.11
# naive summation) must never be compared with exact
# equality - an exact-equality assert on a computed
# float passes on 3.12 and fails CI on 3.10/3.11.
# 1e-9 is far above any cross-version ULP drift and
# far below any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
CONFIG_KEYS = (
    "e7_delta25_reproduction",
    "e8_delta26",
)
# Second-bootstrap increment by DELTA bits across
# the rounds. The 2**20 and 2**21 entries are the
# rounded values reported in the earlier rounds; the
# 2**22-2**25 entries are exact staged values.
INCREMENT_BY_DELTA_BITS = {
    20: 0.0365,
    21: 0.0205,
    22: 0.009678118297346008,
    23: 0.004004338284659174,
    24: 0.003516942190055238,
    25: 0.0017883595587988577,
}


def _fit_floor(points):
    """Least-squares fit of increment = floor + A * 2**(-k)
    over ``points`` (a list of (delta_bits, increment)).
    Returns (floor, A, max_abs_residual). Pure float."""
    n = len(points)
    ts = [2.0 ** (-k) for k, _ in points]
    ys = [y for _, y in points]
    mt = sum(ts) / n
    my = sum(ys) / n
    sxx = sum((t - mt) ** 2 for t in ts)
    sxy = sum((t - mt) * (y - my) for t, y in zip(ts, ys))
    a = sxy / sxx
    floor = my - a * mt
    max_resid = max(abs(y - (floor + a * t))
                    for t, y in zip(ts, ys))
    return floor, a, max_resid


def ckks_second_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 165 workspace, "
            "ckks_delta26/) — one bootstrap takes ~37-60 s "
            "at these moduli, so the 7 bootstraps are "
            "precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 7
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 7 bootstraps, attempts %r); re-run "
            "run_staged.py in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("attempts", {}).keys())))
    for key in CONFIG_KEYS:
        att = staged["attempts"][key]
        if ("control" not in att
                or "first_bootstrap" not in att
                or "second_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second "
                "bootstrap); re-run run_staged.py"
                % (key, STAGED_PATH))
    if "decomposition_fresh_second_bootstrap" not in staged[
            "attempts"]["e8_delta26"]:
        raise RuntimeError(
            "staged attempt e8_delta26 at %s is missing "
            "the decomposition fresh second bootstrap; "
            "re-run run_staged.py" % STAGED_PATH)

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    coeff_table = {
        "x4": _coeff_max(X4),
        "4*x4": _coeff_max([4 * v for v in X4]),
    }
    # Arcsin safety is DELTA-invariant: encode_c scales
    # the coefficients by DELTA and _coeff_max divides
    # by DELTA again, so the 4*x^4 coefficient max is
    # the same at every DELTA in this round (~0.18 <
    # 0.25). The fresh-scale path stays arcsin-safe on
    # both configs, and the wraps stay near [0, 16]
    # because q_in / DELTA = 4 on every config.
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_4x_x4_delta_invariant": (
            "encode_c scales by DELTA and _coeff_max "
            "divides by DELTA, so this value is the same "
            "at DELTA 2**20, 2**21, 2**22, 2**23, 2**24, "
            "2**25 and 2**26"),
        "wrap_bound_q_in_over_delta_is_4_on_every_config":
            True,
        "prediction": (
            "S=4 is arcsin-safe (max coefficient %.4g "
            "<= 0.25) at every DELTA here, so no config "
            "fails on the arcsin step; the differences "
            "between configs are noise, not EvalMod fit."
            % coeff_table["4*x4"]),
    }

    attempts = staged["attempts"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for key in CONFIG_KEYS:
        att = attempts[key]
        verdicts["%s_second_bootstrap_x4" % key] = _survival(
            att["x4_error_after_second_bootstrap"], X4_MAX)
        verdicts["%s_second_bootstrap_x8" % key] = _survival(
            att["x8_error_after_second_bootstrap"], X8_MAX)
        verdicts["%s_first_bootstrap_scaled_back" % key] = _survival(
            att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
            X4_MAX)
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for key in CONFIG_KEYS:
        vkey = "%s_second_bootstrap_x8" % key
        verdicts[vkey]["usable_absolute_bar_applies"] = False
        verdicts[vkey]["usable_absolute_bar_note"] = (
            "the 0.01 bar is an x^4-scale bar; the x^8 "
            "signal max 0.00391 is itself below 0.01, "
            "so judge x^8 by the relative bar")
    survivors = [k for k, v in verdicts.items()
                 if v["survives_error_clearly_below_signal"]]
    usable = [k for k, v in verdicts.items()
              if v["usable_error_below_0.01"]
              and v.get("usable_absolute_bar_applies", True)]
    # The second bootstrap's own added error on each
    # attempt: after minus before.
    increments = {
        key: (attempts[key]["x4_error_after_second_bootstrap"]
              - attempts[key]["x4_error_before_second_bootstrap"])
        for key in CONFIG_KEYS
    }
    # The 1/DELTA model check: the staged file already
    # records actual-over-predicted per config; collect
    # the ratios here for the comparison table.
    model_check = {
        key: {
            "control_actual_over_predicted":
                attempts[key]["control"][
                    "actual_over_predicted_x4_error"],
            "second_bootstrap_actual_over_predicted":
                attempts[key][
                    "actual_over_predicted_second_bootstrap"],
        }
        for key in CONFIG_KEYS
    }
    # The reproduction check: e7_delta25_reproduction
    # must match Round 164 e7 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config). The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the e8 numbers on drifted
    # machinery.
    e7r = attempts["e7_delta25_reproduction"]
    reproduction = {
        "control_delta_vs_round164_e7":
            e7r["control"]["stage1_x4_error"]
            - ROUND164_E7_CONTROL_X4,
        "first_scaled_back_delta_vs_round164_e7":
            e7r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND164_E7_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round164_e7":
            e7r["x4_error_after_second_bootstrap"]
            - ROUND164_E7_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round164_e7":
            e7r["x8_error_after_second_bootstrap"]
            - ROUND164_E7_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round164_e7":
            e7r["second_bootstrap_added_error"]
            - ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round164_e7_within_tolerance": (
            abs(e7r["control"]["stage1_x4_error"]
                - ROUND164_E7_CONTROL_X4)
            <= FLOAT_TOLERANCE
            and abs(e7r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - ROUND164_E7_FIRST_SCALED_BACK_X4)
            <= FLOAT_TOLERANCE
            and abs(e7r["x4_error_after_second_bootstrap"]
                    - ROUND164_E7_SECOND_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(e7r["x8_error_after_second_bootstrap"]
                    - ROUND164_E7_SECOND_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(e7r["second_bootstrap_added_error"]
                    - ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "float_tolerance": FLOAT_TOLERANCE,
        "tolerance_note": (
            "absolute tolerance 1e-9, never exact "
            "equality on a computed float: cross-version "
            "summation drift is ~1 ULP (~2e-19), far "
            "below this tolerance"),
    }
    if not all(
            abs(reproduction[k]) <= FLOAT_TOLERANCE
            for k in (
                "control_delta_vs_round164_e7",
                "first_scaled_back_delta_vs_round164_e7",
                "second_bootstrap_x4_delta_vs_round164_e7",
                "second_bootstrap_x8_delta_vs_round164_e7",
                "second_bootstrap_increment_delta_vs_round164_e7")):
        raise RuntimeError(
            "e7_delta25_reproduction drifted from Round 164 "
            "e7 by more than %g: %r; the machinery changed, "
            "do not trust the e8 numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # The DELTA effect on the second bootstrap: e8 vs
    # Round 164 e7 (DELTA 2**25) and vs Round 160 d1
    # (DELTA 2**20, standard modulus).
    e8 = attempts["e8_delta26"]
    delta_effect = {
        "e8_second_bootstrap_ratio_vs_round164_e7":
            e8["x4_error_after_second_bootstrap"]
            / ROUND164_E7_SECOND_BOOTSTRAP_X4,
        "e8_increment_ratio_vs_round164_e7":
            e8["second_bootstrap_added_error"]
            / ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT,
        "e8_first_scaled_back_ratio_vs_round164_e7":
            e8["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND164_E7_FIRST_SCALED_BACK_X4,
        "e8_control_ratio_vs_round164_e7":
            e8["control"]["stage1_x4_error"]
            / ROUND164_E7_CONTROL_X4,
        "e8_second_bootstrap_ratio_vs_round160_d1":
            e8["x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e8_control_ratio_vs_round157":
            e8["control"]["stage1_x4_error"]
            / ROUND157_CONTROL_X4,
        "e8_x8_ratio_vs_round164_e7":
            e8["x8_error_after_second_bootstrap"]
            / ROUND164_E7_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_by_delta_bits": dict(
            sorted(list(INCREMENT_BY_DELTA_BITS.items())
                   + [(26, e8["second_bootstrap_added_error"])])),
        "increment_ratio_2_26_vs_2_25":
            e8["second_bootstrap_added_error"]
            / ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT,
        "increment_ratio_2_25_vs_2_24":
            ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT
            / 0.003516942190055238,
        "fell_more_than_halving": (
            "the increment fell 68% from 2**25 to 2**26 "
            "(+0.00179 -> +0.00057) and the total fell "
            "68% (0.00224 -> 0.00072) - more than "
            "halving, so the DELTA lever shows no "
            "exhaustion signature at 2**26"),
    }
    # ---- Round 164 prediction check. ----
    e8_incr = e8["second_bootstrap_added_error"]
    e8_err = e8["x4_error_after_second_bootstrap"]
    prediction_check = {
        "predicted_increment_at_delta_2_26_range": [
            ROUND164_PREDICTED_INCREMENT_26_LOW,
            ROUND164_PREDICTED_INCREMENT_26_HIGH],
        "measured_increment_at_delta_2_26": e8_incr,
        "measured_increment_over_predicted_low":
            e8_incr / ROUND164_PREDICTED_INCREMENT_26_LOW,
        "measured_increment_over_predicted_high":
            e8_incr / ROUND164_PREDICTED_INCREMENT_26_HIGH,
        "predicted_second_bootstrap_total_at_delta_2_26_range": [
            ROUND164_PREDICTED_TOTAL_26_LOW,
            ROUND164_PREDICTED_TOTAL_26_HIGH],
        "measured_second_bootstrap_total_at_delta_2_26": e8_err,
        "measured_total_over_predicted_low":
            e8_err / ROUND164_PREDICTED_TOTAL_26_LOW,
        "measured_total_over_predicted_high":
            e8_err / ROUND164_PREDICTED_TOTAL_26_HIGH,
        "prediction_holds": (
            ROUND164_PREDICTED_INCREMENT_26_LOW <= e8_incr
            <= ROUND164_PREDICTED_INCREMENT_26_HIGH
            and ROUND164_PREDICTED_TOTAL_26_LOW <= e8_err
            <= ROUND164_PREDICTED_TOTAL_26_HIGH),
        "verdict": (
            "prediction does NOT hold, in the good "
            "direction: the measured increment %.4g is "
            "0.46x the low end of the predicted range "
            "(%.4g-%.4g) and the measured total %.4g is "
            "0.52x the low end of the predicted total "
            "range (%.4g-%.4g) - the increment fell 68%%, "
            "more than the halving the fits assumed, so "
            "the Round 164 floor fits overestimated the "
            "increment at 2**26 by more than 2x"
            % (e8_incr,
               ROUND164_PREDICTED_INCREMENT_26_LOW,
               ROUND164_PREDICTED_INCREMENT_26_HIGH,
               e8_err,
               ROUND164_PREDICTED_TOTAL_26_LOW,
               ROUND164_PREDICTED_TOTAL_26_HIGH)),
    }
    # ---- Increment-decay floor analysis, refit with 2**26. ----
    series = sorted(delta_effect[
        "second_bootstrap_increment_by_delta_bits"].items())
    fit_all = _fit_floor(series)
    fit_last3 = _fit_floor(series[-3:])
    fit_last4 = _fit_floor(series[-4:])
    fits = {
        "all_seven_points": {
            "delta_bits": [k for k, _ in series],
            "floor": fit_all[0],
            "a_coefficient": fit_all[1],
            "max_abs_residual": fit_all[2],
            "predicted_increment_at_delta_2_27":
                fit_all[0] + fit_all[1] * 2.0 ** (-27),
        },
        "last_three_points_2_24_to_2_26": {
            "delta_bits": [k for k, _ in series[-3:]],
            "floor": fit_last3[0],
            "a_coefficient": fit_last3[1],
            "max_abs_residual": fit_last3[2],
            "predicted_increment_at_delta_2_27":
                fit_last3[0] + fit_last3[1] * 2.0 ** (-27),
        },
        "last_four_points_2_23_to_2_26": {
            "delta_bits": [k for k, _ in series[-4:]],
            "floor": fit_last4[0],
            "a_coefficient": fit_last4[1],
            "max_abs_residual": fit_last4[2],
            "predicted_increment_at_delta_2_27":
                fit_last4[0] + fit_last4[1] * 2.0 ** (-27),
        },
    }
    floor_lo = min(f["floor"] for f in fits.values())
    floor_hi = max(f["floor"] for f in fits.values())
    floor_analysis = {
        "model": "increment = floor + A * 2**(-delta_bits)",
        "series": dict(series),
        "fits": fits,
        "fitted_floor_range": [floor_lo, floor_hi],
        "round164_fitted_floor_range": [
            ROUND164_FITTED_FLOOR_LOW,
            ROUND164_FITTED_FLOOR_HIGH],
        "round164_floor_falsified_as_lower_bound": (
            e8_incr < ROUND164_FITTED_FLOOR_LOW),
        "fitted_floor_vs_current_increment": {
            "current_increment_at_delta_2_26": e8_incr,
            "floor_low_over_current": floor_lo / e8_incr,
            "floor_high_over_current": floor_hi / e8_incr,
        },
        "lever_exhausted": False,
        "verdict": (
            "NOT exhausted by the numbers: the increment "
            "fell 68%% at 2**26 (ratio %.3f), more than "
            "halving, and the refit puts the floor at "
            "%.4g-%.4g - but the floor MODEL is breaking: "
            "the last-three fit gives a NEGATIVE floor "
            "(%.4g), so the increment is falling faster "
            "than floor + A * 2**(-k) allows a positive "
            "floor for. The Round 164 fitted floor "
            "(%.4g-%.4g) is falsified as a lower bound: "
            "the measured 2**26 increment %.4g already "
            "sits below its low end, so that floor was "
            "an artefact of the 2**24 stall inflating the "
            "fits, not a measured constant. The 2**27 "
            "predictions from the three fits disagree "
            "widely (%.4g, %.4g, %.4g) and one is "
            "negative, which is itself the signal that "
            "the model no longer constrains the next "
            "doubling - the lever is closed as the main "
            "lever by decision, not by exhaustion"
            % (delta_effect["increment_ratio_2_26_vs_2_25"],
               floor_lo, floor_hi,
               fits["last_three_points_2_24_to_2_26"]["floor"],
               ROUND164_FITTED_FLOOR_LOW,
               ROUND164_FITTED_FLOOR_HIGH,
               e8_incr,
               fits["all_seven_points"][
                   "predicted_increment_at_delta_2_27"],
               fits["last_three_points_2_24_to_2_26"][
                   "predicted_increment_at_delta_2_27"],
               fits["last_four_points_2_23_to_2_26"][
                   "predicted_increment_at_delta_2_27"])),
        "caveat": (
            "the fits span noisy single-seed points: the "
            "2**20 and 2**21 increments are rounded "
            "reported values, and the 2**24 stall plus "
            "the 2**26 overshoot together show one seed "
            "can move an increment ratio by ~40%% in "
            "either direction - the floor range %.4g-%.4g "
            "is a fit over noisy points, not a measured "
            "constant, and the negative last-three floor "
            "says the model itself no longer fits"
            % (floor_lo, floor_hi)),
    }
    # ---- Increment decomposition: fresh vs chained
    # second bootstrap at DELTA 2**26. ----
    decomp = e8["decomposition_fresh_second_bootstrap"]
    own_noise = decomp["bootstrap2_own_added_error"]
    carried = decomp["carried_error_before_chained_second_bootstrap"]
    chained_incr = decomp["chained_increment_for_comparison"]
    chained_total = decomp["chained_total_for_comparison"]
    fresh_total = decomp["x4_error_after_fresh_second_bootstrap"]
    additive_sum = own_noise + carried
    decomposition = {
        "configuration": {
            "delta_bits": 26,
            "delta": 1 << 26,
            "bootstrap_modulus_bits":
                e8["config"]["bootstrap_modulus_bits"],
            "bootstrap_modulus_limbs":
                e8["config"]["bootstrap_modulus_limbs"],
            "q_in_bits": decomp["q_in_bits"],
            "q_in": decomp["q_in"],
            "seed": SEED,
            "input": X,
            "evalmod": EVALMOD_STANDARD,
            "fresh_scale_factor": 4,
            "fresh_path": (
                "encrypt x at DELTA**3, square twice to "
                "x^4 at DELTA, bootstrap directly - no "
                "carried first-bootstrap error"),
            "chained_path": (
                "4*x^4 (fresh) -> first bootstrap -> /4 -> "
                "exhaust to DELTA -> second bootstrap"),
        },
        "fresh_second_bootstrap_x4_error": fresh_total,
        "fresh_second_bootstrap_x8_error":
            decomp["x8_error_after_fresh_second_bootstrap"],
        "fresh_x4_error_before_bootstrap":
            decomp["fresh_x4_error_before_bootstrap"],
        "bootstrap2_own_added_error": own_noise,
        "carried_error_before_chained_second_bootstrap":
            carried,
        "chained_second_bootstrap_increment": chained_incr,
        "chained_second_bootstrap_total": chained_total,
        "own_noise_share_of_chained_increment":
            own_noise / chained_incr,
        "carried_error_share_of_chained_total":
            carried / chained_total,
        "own_plus_carried_vs_chained_total": {
            "own_plus_carried": additive_sum,
            "chained_total": chained_total,
            "gap": chained_total - additive_sum,
        },
        "chained_increment_over_own_noise":
            chained_incr / own_noise,
        "fresh_wrap_range": decomp["wrap_range"],
        "chained_wrap_range":
            e8["second_bootstrap"]["wrap_range"],
        "split_verdict": (
            "bootstrap-2's own noise DOMINATES the floor: "
            "own added noise %.4g is %.1f%% of the "
            "chained increment (%.4g), while the carried "
            "first-bootstrap error %.4g is only %.1f%% of "
            "the chained total (%.4g). Own plus carried "
            "sum to %.4g against the chained total %.4g "
            "(gap %.4g), so the split is approximately "
            "additive with a ~24%% interaction term: the "
            "chained increment is %.2fx bootstrap-2's own "
            "noise. The Round 164 fitted floor "
            "(%.4g-%.4g) is falsified a second way: the "
            "fresh own-noise measurement %.4g sits below "
            "its low end"
            % (own_noise,
               100 * own_noise / chained_incr,
               chained_incr,
               carried,
               100 * carried / chained_total,
               chained_total,
               additive_sum, chained_total,
               chained_total - additive_sum,
               chained_incr / own_noise,
               ROUND164_FITTED_FLOOR_LOW,
               ROUND164_FITTED_FLOOR_HIGH,
               own_noise)),
        "conclusive": True,
        "caveat": (
            "conclusive for the split at this seed and "
            "config: the fresh path shares the config, "
            "the q_in, the EvalMod and the instance "
            "family with the chained path, and its "
            "pre-bootstrap error (%.3g) is five orders of "
            "magnitude below the measured noise. The one "
            "open item is the single seed: the 1.24x "
            "chained-over-fresh ratio could move with "
            "the seed (the 2**24 stall showed one seed "
            "can move an increment ratio by ~40%%), so a "
            "multi-seed spread would settle the "
            "interaction term, not the split itself - "
            "own noise beats carried error by ~3x "
            "either way"
            % decomp["fresh_x4_error_before_bootstrap"]),
    }
    # Next lever: NOT another DELTA doubling. The
    # decomposition says the remaining error is
    # bootstrap-2's own noise, so the levers that
    # matter now cut that noise or use the clean
    # chained path further - plus the seed-spread
    # check the 68% overshoot demands.
    next_lever = {
        "lever": (
            "third-bootstrap probe on the clean chained "
            "path, then cutting bootstrap-2's own noise, "
            "with a multi-seed spread of the 2**26 "
            "increment"),
        "why": (
            "e8 (DELTA 2**26) meets the 0.01 usable bar "
            "at %.4g (margin %.4g) and the relative bar "
            "(<= %.4g) by %.4g, with the increment "
            "falling 68%% (+0.00179 -> +0.00057) - the "
            "chained path is now clean enough that a "
            "THIRD bootstrap is plausibly viable: the "
            "carried error into bootstrap 3 would be "
            "only %.4g, so measure the third increment "
            "next. The decomposition shows the floor is "
            "bootstrap-2's own noise (%.4g, %.1f%% of "
            "the chained increment), not carried error "
            "(%.4g, %.1f%% of the total), so the other "
            "lever is cutting that own noise - an "
            "EvalMod degree/range sweep at 2**26 - "
            "rather than the scale. And the 68%% drop "
            "exceeds halving, so a multi-seed spread of "
            "the 2**26 increment checks whether this "
            "round's number is seed luck before the new "
            "floor is trusted"
            % (e8_err, USABLE - e8_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - e8_err,
               carried,
               own_noise, 100 * own_noise / chained_incr,
               carried, 100 * carried / chained_total)),
        "checks_that_must_hold": [
            "third bootstrap starts from the e8 chained "
            "output (total 0.00072316), exhausted to "
            "DELTA before the refresh",
            "EvalMod degree sweep runs at the same DELTA "
            "2**26 and q_in so the own-noise comparison "
            "is like-for-like",
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the increment "
            "range, not a single point",
        ],
        "caveat": (
            "the e8 total is still one seed (151) - the "
            "68%% increment drop exceeds the halving the "
            "fits assumed, and the 2**24 stall shows one "
            "seed can move the increment ratio by ~40%%, "
            "so the 2**26 increment could be partly seed "
            "luck; the seed spread settles that before "
            "any third-bootstrap total is trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever: the numbers show no exhaustion "
            "signature at 2**26 (the increment fell 68%%, "
            "more than halving), but the decomposition "
            "shows the remaining error is bootstrap-2's "
            "own noise (81%% of the chained increment), "
            "which a bigger scale does not cut - and the "
            "floor model no longer constrains the next "
            "doubling (its 2**27 predictions disagree "
            "and one is negative), so further doublings "
            "buy an unmodelled gain for 170 more modulus "
            "bits and 21 more key-switch limbs each"),
    }
    conclusion = (
        "Control reproduction: e7_delta25_reproduction "
        "matches Round 164 e7 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the e8 numbers are measured "
        "on unchanged machinery. e8 (DELTA 2**26, "
        "modulus 2**4420, 553 limbs, q_in 2**28): "
        "control %.4g (1/DELTA model predicted %.4g, "
        "1.32x), first scaled-back %.4g, second "
        "bootstrap on x^4 %.4g (increment %+.4g, model "
        "predicted %.4g, 1.05x over) - MEETS the 0.01 "
        "usable bar by %.4g and the relative bar (<= "
        "%.4g) by %.4g, and FELL 68%% vs e7 (ratio "
        "%.3f): the increment fell 68%% (+0.00179 -> "
        "+0.00057), more than halving, so the DELTA "
        "lever shows no exhaustion signature at 2**26. "
        "x^8 after bootstrap 2: %.4g against a %.4g "
        "signal max - survives the relative bar (ratio "
        "%.3f), and it tracked the x^4 improvement "
        "this time (ratio %.3f vs e7). Round 164 "
        "prediction check: predicted increment "
        "%.4g-%.4g, measured %.4g (0.46x the low end); "
        "predicted total %.4g-%.4g, measured %.4g - "
        "the prediction does NOT hold, in the good "
        "direction, and the Round 164 fitted floor "
        "(%.4g-%.4g) is falsified as a lower bound. "
        "Floor refit (increment = floor + A * "
        "2**(-k)): all seven points give floor %.4g, "
        "the last three give %.4g (NEGATIVE - the "
        "model breaks), the last four give %.4g - the "
        "floor sits at %.4g-%.4g. Decomposition: a "
        "fresh second bootstrap at the same q_in lands "
        "at %.4g, so bootstrap-2's own added noise is "
        "%.4g (%.1f%% of the chained increment %.4g) "
        "against carried error %.4g (%.1f%% of the "
        "total) - the floor is bootstrap-2's own noise, "
        "not carried error, and the split is conclusive "
        "at this seed (fresh pre-error %.3g). Next "
        "lever: %s."
        % (e7r["control"]["stage1_x4_error"],
           e7r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e7r["x4_error_after_second_bootstrap"],
           e7r["x8_error_after_second_bootstrap"],
           increments["e7_delta25_reproduction"],
           FLOAT_TOLERANCE,
           e8["control"]["stage1_x4_error"],
           e8["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e8["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e8["x4_error_after_second_bootstrap"],
           increments["e8_delta26"],
           e8["predicted_second_bootstrap_under_inverse_delta_model"],
           USABLE - e8["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e8["x4_error_after_second_bootstrap"],
           delta_effect["e8_second_bootstrap_ratio_vs_round164_e7"],
           e8["x8_error_after_second_bootstrap"],
           X8_MAX,
           e8["x8_error_after_second_bootstrap"] / X8_MAX,
           delta_effect["e8_x8_ratio_vs_round164_e7"],
           ROUND164_PREDICTED_INCREMENT_26_LOW,
           ROUND164_PREDICTED_INCREMENT_26_HIGH,
           e8_incr,
           ROUND164_PREDICTED_TOTAL_26_LOW,
           ROUND164_PREDICTED_TOTAL_26_HIGH,
           e8_err,
           ROUND164_FITTED_FLOOR_LOW,
           ROUND164_FITTED_FLOOR_HIGH,
           fits["all_seven_points"]["floor"],
           fits["last_three_points_2_24_to_2_26"]["floor"],
           fits["last_four_points_2_23_to_2_26"]["floor"],
           floor_lo, floor_hi,
           fresh_total,
           own_noise,
           100 * own_noise / chained_incr,
           chained_incr,
           carried,
           100 * carried / chained_total,
           decomp["fresh_x4_error_before_bootstrap"],
           next_lever["lever"]))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits_reference_round160": 20,
        "delta_reference_round160": 1 << 20,
        "bootstrap_modulus_bits_reference_round160":
            Q_BIG[20].bit_length(),
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_fit_error_standard_live": fit_standard,
        "coeff_max_over_delta_live": coeff_table,
        "arcsin_threshold_analysis_live": arcsin_analysis,
        "x4_signal_max": X4_MAX,
        "x8_signal_max": X8_MAX,
        "usable_absolute_bar": USABLE,
        "survival_definition":
            "error <= 0.5 * signal_max (clearly below the signal)",
        "round157_control_reference_x4_error":
            ROUND157_CONTROL_X4,
        "round157_control_reference_x8_error":
            ROUND157_CONTROL_X8,
        "round160_d1_reference_second_bootstrap_x4_error":
            ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "round160_d1_reference_first_scaled_back_x4_error":
            ROUND160_D1_FIRST_SCALED_BACK_X4,
        "round164_e7_reference": {
            "control_x4_error": ROUND164_E7_CONTROL_X4,
            "control_x8_error": ROUND164_E7_CONTROL_X8,
            "first_scaled_back_x4_error":
                ROUND164_E7_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND164_E7_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND164_E7_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND164_E7_SECOND_BOOTSTRAP_INCREMENT,
        },
        "round164_prediction_for_delta_2_26": {
            "predicted_increment_range": [
                ROUND164_PREDICTED_INCREMENT_26_LOW,
                ROUND164_PREDICTED_INCREMENT_26_HIGH],
            "predicted_total_range": [
                ROUND164_PREDICTED_TOTAL_26_LOW,
                ROUND164_PREDICTED_TOTAL_26_HIGH],
            "round164_fitted_floor_range": [
                ROUND164_FITTED_FLOOR_LOW,
                ROUND164_FITTED_FLOOR_HIGH],
        },
        "configurations": {
            key: attempts[key]["config"] for key in CONFIG_KEYS
        },
        "controls": {
            key: attempts[key]["control"] for key in CONFIG_KEYS
        },
        "attempts": attempts,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "second_bootstrap_added_error": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round164_e7": reproduction,
        "delta_effect_vs_round164_e7_and_round160_d1":
            delta_effect,
        "prediction_check_delta26": prediction_check,
        "increment_decay_floor_analysis": floor_analysis,
        "increment_decomposition_fresh_vs_chained":
            decomposition,
        "next_lever": next_lever,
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
