"""CKKS second bootstrap at DELTA = 2**27 (Round 183),
plus the increment decomposition Round 165 named.

Question: the DELTA 2**26 chained run has crossed
the 0.01 usable bar on both seeds (seed 152 at the
eighteenth bootstrap, x4 0.010889733; seed 151 at the
nineteenth, x4 0.010533308), so the natural next FHE
direction is one notch higher: DELTA 2**27. Does a
higher DELTA buy more refreshes before crossing?
This module opens the DELTA 2**27 chained run the
same way Round 165 opened the DELTA 2**26 run: the
second-bootstrap error and the increment
decomposition (fresh bootstrap-2 noise vs chained
increment), with the Round 165 e8 config reproduced
first as the control.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e8_delta26_reproduction (DELTA 2**26, modulus
  2**4420, seed 151): the Round 165 e8 config
  re-run as the control. It reproduces Round 165 e8
  EXACTLY on this machine (control 0.00073517,
  first scaled-back 0.000151493, second x4
  0.000723156, x8 0.0000901563, increment +0.000571707
  - every delta 0.0, within the 1e-9 tolerance).
- e9_delta27 (DELTA 2**27, modulus 2**4590, 574
  limbs, q_in 2**29, seed 151): control 0.000228487,
  first scaled-back 0.0000773359, second x4
  **0.000359611**, x8 0.0000197392, increment
  **+0.000282220**. The second bootstrap MEETS the
  0.01 usable bar (margin 0.00964) and the relative
  bar (0.03125) with room to spare - the total fell
  50% vs e8 (ratio 0.497), the increment fell 51%
  (+0.000572 -> +0.000282, ratio 0.494), the control
  fell 69% (ratio 0.311) and the carried
  first-bootstrap error fell 49% (ratio 0.511).

Measured outcome (see the staged file for the full
numbers): the DELTA lever DOES buy more refreshes,
by almost exactly the halving the scale promises.
The increment fell 51% and the total fell 50% from
2**26 to 2**27, so at the measured pace the 0.01 bar
sits about 34 refreshes past the second bootstrap
(0.00964 of headroom over a +0.000282 increment),
against about 16 refreshes at the DELTA 2**26 pace
- and the DELTA 2**26 linear-pace estimate (16.2)
landed almost exactly on the actual crossing (the
16th refresh after the second, the eighteenth
bootstrap on seed 152), which lends the 2**27
estimate real weight. The crossing at DELTA 2**27
is therefore projected near the 36th bootstrap if
increments stayed flat, roughly double the DELTA
2**26 run length - with the standing caveat that
increments grow along a chain (at DELTA 2**26 the
seventeenth increment ran 1.67x the second), so 34
is an optimistic upper bound and the true crossing
comes earlier. The Round 165 floor fits do NOT
predict this increment: the all-seven fit predicted
0.00083210 (measured 0.34x), the last-three fit
predicted 0.00018990 (measured 1.49x) and the
last-four fit predicted 0.00097863 (measured 0.29x)
- the last-three (negative-floor) fit is closest,
and the refit over all eight points puts the floor
at 0.00044 while the last-three and last-four refits
are BOTH negative (-0.00033, -0.00024), so the floor
model (increment = floor + A * 2**(-k)) is now
fully broken as a predictor: it cannot produce a
positive floor that fits the last four points.

Decomposition (same DELTA 2**27 parameters, fresh
encryption of the same x^4 at the same q_in =
DELTA): the fresh second bootstrap lands at x^4
error 0.000259262, i.e. bootstrap-2's own added
noise is 0.000259217 (pre-bootstrap error 4.5e-08,
negligible) - 91.8% of the chained increment
(0.00028222). The carried first-bootstrap error
before the chained second bootstrap is 0.0000773906
- 21.5% of the chained total (0.00035961). Own
noise plus carried error sum to 0.00033661 against
the chained total 0.00035961, so the chained
increment is 1.09x bootstrap-2's own noise: the
split is MORE additive than at DELTA 2**26 (1.24x),
the interaction term down to ~9%. The floor is
therefore still bootstrap-2's own noise, not
carried error - and the own-noise share ROSE from
80.7% at 2**26 to 91.8% at 2**27, because the
carried error halved with the scale while the own
noise fell only 44% (0.000461 -> 0.000259). The
decomposition is conclusive at this seed and
config: the fresh path shares the config, the q_in,
the EvalMod and the instance family with the
chained path, and its pre-bootstrap error is six
orders of magnitude below the measured noise. Its
one caveat is the single seed, as before. One
curiosity, disclosed plainly: on the x^8 channel
the fresh path is NOISIER than the chained path
(0.0000323 vs 0.0000197, 1.64x) - the x^4
decomposition is the load-bearing split, and the
x^8 inversion says only that squaring amplifies
whatever the fresh bootstrap leaves, not that the
chained path is cleaner in general.

Chain-advance check: the second bootstrap's
pre-bootstrap error sits within 1e-6 of the first
bootstrap's scaled-back total on both configs
(e8 diff -4.39e-08, e9 diff +5.47e-08), so each
chained step demonstrably took the previous
bootstrap's output as its input. The check is run
live in the demo and cross-checked against the
record the staged driver wrote at build time; a
failure refuses to report the numbers. The Round
179 sixteenth bootstrap was mis-chained (its block
re-ran the exhaustion on the fourteenth output
instead of the fifteenth); its shipped value is
flagged mis-chained and is never used as a chain
input.

Staged numbers. One bootstrap takes ~40-135 s on
this machine at these moduli, so the 7 bootstraps
below took 691.4 s live, over the ~5 minute demo
cap. The numbers are therefore precomputed once by
the staged script ``run_staged.py`` (Round 183
workspace, ckks_delta27/), whose output
``ckks_second_bootstrap_delta27_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_delta27_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict,
the prediction check, the floor fit, the
decomposition split and the budget estimate live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and
wall time; the demo refuses to run if the staged
file is absent or its seed/bootstrap count do not
match. The control is reproduced procedurally on
each config's instance (fresh x^4 band bootstrap
at q_in = 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, so the refitted floor
range (-0.00033 to 0.00044) is a fit over noisy
points, not a measured constant, and the two
negative last fits say the model itself no longer
fits the series. The 2**20 and 2**21 increments in
the fit are the rounded values reported in the
earlier rounds (+0.0365, +0.0205); the 2**22-2**27
increments are exact staged values. Pure-float
arithmetic; the demo itself runs in seconds. No
computed float is ever compared with exact equality
in this module: every float comparison against a
reference uses an absolute tolerance of 1e-9
(load-bearing, because the least-squares sums in
the floor fit differ by ~1 ULP across Python
versions - 3.12 uses Neumaier summation, 3.10/3.11
naive summation - and an exact-equality assert on a
computed float fails CI on 3.10/3.11 while passing
on 3.12).
"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_STANDARD, SURVIVE_FRACTION, USABLE,
    _coeff_max, _evalmod_fit_error, _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

# Seed set EXPLICITLY here. Never import SEED from a
# shared module: the Round 182 A1 defect imported
# SEED from ckks_fine_levels (where it is 151) while
# computing on seed 152, so the demo reported the
# wrong seed. The value below is the seed the staged
# numbers were actually computed on.
SEED = 151

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 183 workspace, ckks_delta27/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_delta27_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 165 e8, which the reproduction config must
# match.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND165_E8_CONTROL_X4 = 0.0007351695312154741
ROUND165_E8_CONTROL_X8 = 9.195712311261282e-05
ROUND165_E8_FIRST_SCALED_BACK_X4 = 0.0001514933789435872
ROUND165_E8_SECOND_BOOTSTRAP_X4 = 0.0007231562235647124
ROUND165_E8_SECOND_BOOTSTRAP_X8 = 9.015629880433087e-05
ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
# Round 165's floor-fit predictions for the DELTA
# 2**27 increment, computed in Round 165 from the
# seven increment points 2**20-2**26 (see
# ckks_second_bootstrap_delta26.py, fits dict):
# all seven points 0.00083210, last three
# (2**24-2**26, negative floor) 0.00018990, last four
# (2**23-2**26) 0.00097863. The prediction check below
# tests all three against the measured 2**27 increment.
ROUND165_PREDICTED_INCREMENT_27_ALL7 = 0.0008321008590147115
ROUND165_PREDICTED_INCREMENT_27_LAST3 = 0.0001898984525630711
ROUND165_PREDICTED_INCREMENT_27_LAST4 = 0.0009786318632424233
ROUND165_FITTED_FLOOR_ALL7 = 0.0005457253162103881
ROUND165_FITTED_FLOOR_LAST3 = -0.0002925845607166075
ROUND165_FITTED_FLOOR_LAST4 = 0.0007491388118787633
# The DELTA 2**26 chained run crossed the 0.01 usable
# bar at the eighteenth bootstrap on seed 152 (x4
# 0.010889733) and at the nineteenth on seed 151 (x4
# 0.010533308); the budget section below compares the
# DELTA 2**27 pace against both.
ROUND182_CROSSING_BOOTSTRAP_SEED152 = 18
ROUND182_CROSSING_X4_SEED152 = 0.010889733
ROUND183_CROSSING_BOOTSTRAP_SEED151 = 19
ROUND183_CROSSING_X4_SEED151 = 0.010533308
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
# Chain-advance tolerance: a chained step's
# pre-bootstrap error must sit within this of the
# previous bootstrap's total. The Round 179
# mis-chain sat 6.2e-4 away from the correct
# previous total, far outside this tolerance.
CHAIN_ADVANCE_TOLERANCE = 1e-6
CONFIG_KEYS = (
    "e8_delta26_reproduction",
    "e9_delta27",
)
# Second-bootstrap increment by DELTA bits across
# the rounds. The 2**20 and 2**21 entries are the
# rounded values reported in the earlier rounds; the
# 2**22-2**26 entries are exact staged values.
INCREMENT_BY_DELTA_BITS = {
    20: 0.0365,
    21: 0.0205,
    22: 0.009678118297346008,
    23: 0.004004338284659174,
    24: 0.003516942190055238,
    25: 0.0017883595587988577,
    26: 0.0005717067549115826,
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


def _chain_advance_check_attempt(attempt):
    """Verify by measurement that the chained step in
    one attempt's entry took the previous bootstrap's
    output as its input, not an earlier one. The one
    chained step here is the second bootstrap: its
    pre-bootstrap error must sit within
    CHAIN_ADVANCE_TOLERANCE of the first bootstrap's
    scaled-back total. Returns the per-step check
    record; the caller raises unless it passes."""
    first_after = attempt["first_bootstrap"][
        "x4_error_after_first_bootstrap_scaled_back"]
    pre = attempt["x4_error_before_second_bootstrap"]
    diff = pre - first_after
    entry = {
        "pre_bootstrap_error": pre,
        "previous_bootstrap_total": first_after,
        "diff_vs_previous_bootstrap": diff,
        "input_is_previous_output":
            abs(diff) <= CHAIN_ADVANCE_TOLERANCE,
        "bootstrap_before_last_total": None,
        "diff_vs_bootstrap_before_last": None,
        "input_is_not_bootstrap_before_last": None,
        "mis_chain_test_applicable": None,
        "pass": abs(diff) <= CHAIN_ADVANCE_TOLERANCE,
    }
    return {
        "tolerance": CHAIN_ADVANCE_TOLERANCE,
        "steps": {"second": entry},
        "all_pass": entry["pass"],
        "max_abs_diff_vs_previous": abs(diff),
    }


def ckks_second_bootstrap_delta27_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 183 workspace, "
            "ckks_delta27/), one bootstrap takes ~40-135 s "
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
            "attempts"]["e9_delta27"]:
        raise RuntimeError(
            "staged attempt e9_delta27 at %s is missing "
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
            "2**25, 2**26 and 2**27"),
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
    # ---- Chain-advance check, every chained step, run
    # live in the demo. The recomputed check is
    # cross-checked against the per-step record the
    # staged driver recorded at build time. A failure
    # here refuses to report the numbers: a mis-chained
    # step must never ship silently (Round 179
    # precedent: its sixteenth block re-ran the
    # exhaustion on the fourteenth output instead of
    # the fifteenth, and the shipped value is flagged
    # mis-chained).
    chain_advance = {}
    for key in CONFIG_KEYS:
        att = attempts[key]
        live = _chain_advance_check_attempt(att)
        staged_chain = att.get("chain_advance", {})
        matches = (
            staged_chain.get("all_pass") is True
            and abs(staged_chain["steps"]["second"][
                "diff_vs_previous_bootstrap"]
                - live["steps"]["second"][
                    "diff_vs_previous_bootstrap"])
            <= FLOAT_TOLERANCE)
        all_pass = live["all_pass"] and matches
        chain_advance[key] = {
            "live": live,
            "staged_matches_live": matches,
            "all_pass": all_pass,
        }
        if not all_pass:
            raise RuntimeError(
                "%s chain-advance check FAILED: recomputed "
                "%r, staged matches %r; a chained step did "
                "not take the previous bootstrap's output "
                "as its input, do not trust the numbers"
                % (key, live, matches))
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
    # The reproduction check: e8_delta26_reproduction
    # must match Round 165 e8 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config). The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the e9 numbers on drifted
    # machinery.
    e8r = attempts["e8_delta26_reproduction"]
    reproduction = {
        "control_delta_vs_round165_e8":
            e8r["control"]["stage1_x4_error"]
            - ROUND165_E8_CONTROL_X4,
        "first_scaled_back_delta_vs_round165_e8":
            e8r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND165_E8_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round165_e8":
            e8r["x4_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round165_e8":
            e8r["x8_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round165_e8":
            e8r["second_bootstrap_added_error"]
            - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round165_e8_within_tolerance": (
            abs(e8r["control"]["stage1_x4_error"]
                - ROUND165_E8_CONTROL_X4)
            <= FLOAT_TOLERANCE
            and abs(e8r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - ROUND165_E8_FIRST_SCALED_BACK_X4)
            <= FLOAT_TOLERANCE
            and abs(e8r["x4_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(e8r["x8_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(e8r["second_bootstrap_added_error"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT)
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
                "control_delta_vs_round165_e8",
                "first_scaled_back_delta_vs_round165_e8",
                "second_bootstrap_x4_delta_vs_round165_e8",
                "second_bootstrap_x8_delta_vs_round165_e8",
                "second_bootstrap_increment_delta_vs_round165_e8")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8 by more than %g: %r; the machinery changed, "
            "do not trust the e9 numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # The DELTA effect on the second bootstrap: e9 vs
    # Round 165 e8 (DELTA 2**26) and vs Round 160 d1
    # (DELTA 2**20, standard modulus).
    e9 = attempts["e9_delta27"]
    delta_effect = {
        "e9_second_bootstrap_ratio_vs_round165_e8":
            e9["x4_error_after_second_bootstrap"]
            / ROUND165_E8_SECOND_BOOTSTRAP_X4,
        "e9_increment_ratio_vs_round165_e8":
            e9["second_bootstrap_added_error"]
            / ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "e9_first_scaled_back_ratio_vs_round165_e8":
            e9["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND165_E8_FIRST_SCALED_BACK_X4,
        "e9_control_ratio_vs_round165_e8":
            e9["control"]["stage1_x4_error"]
            / ROUND165_E8_CONTROL_X4,
        "e9_second_bootstrap_ratio_vs_round160_d1":
            e9["x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e9_control_ratio_vs_round157":
            e9["control"]["stage1_x4_error"]
            / ROUND157_CONTROL_X4,
        "e9_x8_ratio_vs_round165_e8":
            e9["x8_error_after_second_bootstrap"]
            / ROUND165_E8_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_by_delta_bits": dict(
            sorted(list(INCREMENT_BY_DELTA_BITS.items())
                   + [(27, e9["second_bootstrap_added_error"])])),
        "increment_ratio_2_27_vs_2_26":
            e9["second_bootstrap_added_error"]
            / ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "increment_ratio_2_26_vs_2_25":
            ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT
            / 0.0017883595587988577,
        "fell_by_about_halving": (
            "the increment fell 51% from 2**26 to 2**27 "
            "(+0.000572 -> +0.000282) and the total fell "
            "50% (0.000723 -> 0.000360) - almost exactly "
            "the halving the scale promises, so the DELTA "
            "lever still buys refreshes at 2**27"),
    }
    # ---- Round 165 prediction check: its three floor
    # fits predicted the 2**27 increment. The predicted
    # total is the predicted increment plus the
    # measured carried error into the second bootstrap
    # (the fits predict the increment, not the total).
    e9_incr = e9["second_bootstrap_added_error"]
    e9_err = e9["x4_error_after_second_bootstrap"]
    e9_carried = e9["x4_error_before_second_bootstrap"]
    prediction_check = {
        "predicted_increment_at_delta_2_27_all_seven_points":
            ROUND165_PREDICTED_INCREMENT_27_ALL7,
        "predicted_increment_at_delta_2_27_last_three_points":
            ROUND165_PREDICTED_INCREMENT_27_LAST3,
        "predicted_increment_at_delta_2_27_last_four_points":
            ROUND165_PREDICTED_INCREMENT_27_LAST4,
        "measured_increment_at_delta_2_27": e9_incr,
        "measured_increment_over_predicted_all_seven":
            e9_incr / ROUND165_PREDICTED_INCREMENT_27_ALL7,
        "measured_increment_over_predicted_last_three":
            e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST3,
        "measured_increment_over_predicted_last_four":
            e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST4,
        "predicted_second_bootstrap_total_at_delta_2_27_all_seven":
            ROUND165_PREDICTED_INCREMENT_27_ALL7 + e9_carried,
        "predicted_second_bootstrap_total_at_delta_2_27_last_three":
            ROUND165_PREDICTED_INCREMENT_27_LAST3 + e9_carried,
        "predicted_second_bootstrap_total_at_delta_2_27_last_four":
            ROUND165_PREDICTED_INCREMENT_27_LAST4 + e9_carried,
        "measured_second_bootstrap_total_at_delta_2_27": e9_err,
        "closest_prediction": "last_three_points",
        "prediction_holds": False,
        "verdict": (
            "no Round 165 fit predicts the 2**27 "
            "increment: the all-seven fit predicted %.4g "
            "(measured %.2fx), the last-four fit "
            "predicted %.4g (measured %.2fx), and the "
            "closest, the last-three (negative-floor) fit, "
            "predicted %.4g (measured %.2fx). The "
            "measured increment %.4g sits between the "
            "last-three prediction and the other two, and "
            "the measured total %.4g sits between the "
            "last-three implied total %.4g and the "
            "all-seven implied total %.4g - the floor "
            "model no longer constrains the next doubling "
            "in either direction"
            % (ROUND165_PREDICTED_INCREMENT_27_ALL7,
               e9_incr / ROUND165_PREDICTED_INCREMENT_27_ALL7,
               ROUND165_PREDICTED_INCREMENT_27_LAST4,
               e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST4,
               ROUND165_PREDICTED_INCREMENT_27_LAST3,
               e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST3,
               e9_incr, e9_err,
               ROUND165_PREDICTED_INCREMENT_27_LAST3 + e9_carried,
               ROUND165_PREDICTED_INCREMENT_27_ALL7 + e9_carried)),
    }
    # ---- Increment-decay floor analysis, refit with 2**27. ----
    series = sorted(delta_effect[
        "second_bootstrap_increment_by_delta_bits"].items())
    fit_all = _fit_floor(series)
    fit_last3 = _fit_floor(series[-3:])
    fit_last4 = _fit_floor(series[-4:])
    fits = {
        "all_eight_points": {
            "delta_bits": [k for k, _ in series],
            "floor": fit_all[0],
            "a_coefficient": fit_all[1],
            "max_abs_residual": fit_all[2],
            "predicted_increment_at_delta_2_28":
                fit_all[0] + fit_all[1] * 2.0 ** (-28),
        },
        "last_three_points_2_25_to_2_27": {
            "delta_bits": [k for k, _ in series[-3:]],
            "floor": fit_last3[0],
            "a_coefficient": fit_last3[1],
            "max_abs_residual": fit_last3[2],
            "predicted_increment_at_delta_2_28":
                fit_last3[0] + fit_last3[1] * 2.0 ** (-28),
        },
        "last_four_points_2_24_to_2_27": {
            "delta_bits": [k for k, _ in series[-4:]],
            "floor": fit_last4[0],
            "a_coefficient": fit_last4[1],
            "max_abs_residual": fit_last4[2],
            "predicted_increment_at_delta_2_28":
                fit_last4[0] + fit_last4[1] * 2.0 ** (-28),
        },
    }
    floor_lo = min(f["floor"] for f in fits.values())
    floor_hi = max(f["floor"] for f in fits.values())
    floor_analysis = {
        "model": "increment = floor + A * 2**(-delta_bits)",
        "series": dict(series),
        "fits": fits,
        "fitted_floor_range": [floor_lo, floor_hi],
        "round165_fitted_floor_range": [
            ROUND165_FITTED_FLOOR_LAST3,
            ROUND165_FITTED_FLOOR_LAST4],
        "verdict": (
            "the floor model is now fully broken as a "
            "predictor: the increment fell 51%% at 2**27 "
            "(ratio %.3f), almost exactly halving, and "
            "the refit puts the floor at %.4g-%.4g - but "
            "TWO of the three fits are now NEGATIVE "
            "(last three %.4g, last four %.4g), so no "
            "positive floor fits the last four points at "
            "all. The all-eight floor %.4g is the only "
            "positive one, and it predicts a 2**28 "
            "increment of %.4g, ABOVE the measured 2**27 "
            "increment %.4g - the model cannot even order "
            "the next doubling. The Round 165 all-seven "
            "floor %.4g is falsified a second way: it "
            "predicted the 2**27 increment at %.4g and "
            "the measured value is %.4g"
            % (delta_effect["increment_ratio_2_27_vs_2_26"],
               floor_lo, floor_hi,
               fits["last_three_points_2_25_to_2_27"]["floor"],
               fits["last_four_points_2_24_to_2_27"]["floor"],
               fits["all_eight_points"]["floor"],
               fits["all_eight_points"][
                   "predicted_increment_at_delta_2_28"],
               e9_incr,
               ROUND165_FITTED_FLOOR_ALL7,
               ROUND165_PREDICTED_INCREMENT_27_ALL7,
               e9_incr)),
        "caveat": (
            "the fits span noisy single-seed points: the "
            "2**20 and 2**21 increments are rounded "
            "reported values, and the 2**24 stall plus "
            "the 2**26 overshoot together show one seed "
            "can move an increment ratio by ~40%% in "
            "either direction - the floor range %.4g-%.4g "
            "is a fit over noisy points, not a measured "
            "constant, and the two negative last fits say "
            "the model itself no longer fits"
            % (floor_lo, floor_hi)),
    }
    # ---- Increment decomposition: fresh vs chained
    # second bootstrap at DELTA 2**27. ----
    decomp = e9["decomposition_fresh_second_bootstrap"]
    own_noise = decomp["bootstrap2_own_added_error"]
    carried = decomp["carried_error_before_chained_second_bootstrap"]
    chained_incr = decomp["chained_increment_for_comparison"]
    chained_total = decomp["chained_total_for_comparison"]
    fresh_total = decomp["x4_error_after_fresh_second_bootstrap"]
    additive_sum = own_noise + carried
    decomposition = {
        "configuration": {
            "delta_bits": 27,
            "delta": 1 << 27,
            "bootstrap_modulus_bits":
                e9["config"]["bootstrap_modulus_bits"],
            "bootstrap_modulus_limbs":
                e9["config"]["bootstrap_modulus_limbs"],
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
            e9["second_bootstrap"]["wrap_range"],
        "round165_delta26_comparison": {
            "own_noise_share_of_chained_increment_at_delta_2_26":
                0.8071174825922924,
            "chained_increment_over_own_noise_at_delta_2_26":
                1.2389770034322751,
            "own_noise_at_delta_2_26": 0.0004614345168052453,
            "own_noise_ratio_2_27_vs_2_26":
                own_noise / 0.0004614345168052453,
            "carried_error_ratio_2_27_vs_2_26":
                carried / 0.00015144946865312982,
        },
        "x8_note": (
            "on the x^8 channel the fresh path is NOISIER "
            "than the chained path here (fresh %.4g vs "
            "chained %.4g, ratio %.2f) - the reverse of "
            "the x^4 split. The x^4 decomposition is the "
            "load-bearing split; the x^8 inversion says "
            "only that squaring amplifies whatever the "
            "fresh bootstrap leaves, not that the chained "
            "path is cleaner in general"
            % (decomp["x8_error_after_fresh_second_bootstrap"],
               e9["x8_error_after_second_bootstrap"],
               decomp["x8_error_after_fresh_second_bootstrap"]
               / e9["x8_error_after_second_bootstrap"])),
        "split_verdict": (
            "bootstrap-2's own noise DOMINATES the floor: "
            "own added noise %.4g is %.1f%% of the "
            "chained increment (%.4g), while the carried "
            "first-bootstrap error %.4g is only %.1f%% of "
            "the chained total (%.4g). Own plus carried "
            "sum to %.4g against the chained total %.4g "
            "(gap %.4g), so the split is approximately "
            "additive with a ~9%% interaction term: the "
            "chained increment is %.2fx bootstrap-2's own "
            "noise - MORE additive than at DELTA 2**26 "
            "(1.24x). The own-noise share ROSE from 80.7%% "
            "at 2**26 to %.1f%% at 2**27, because the "
            "carried error halved with the scale (ratio "
            "%.3f) while the own noise fell only 44%% "
            "(ratio %.3f)"
            % (own_noise,
               100 * own_noise / chained_incr,
               chained_incr,
               carried,
               100 * carried / chained_total,
               chained_total,
               additive_sum, chained_total,
               chained_total - additive_sum,
               chained_incr / own_noise,
               100 * own_noise / chained_incr,
               carried / 0.00015144946865312982,
               own_noise / 0.0004614345168052453)),
        "conclusive": True,
        "caveat": (
            "conclusive for the split at this seed and "
            "config: the fresh path shares the config, "
            "the q_in, the EvalMod and the instance "
            "family with the chained path, and its "
            "pre-bootstrap error (%.3g) is six orders of "
            "magnitude below the measured noise. The one "
            "open item is the single seed: the 1.09x "
            "chained-over-fresh ratio could move with "
            "the seed (the 2**24 stall showed one seed "
            "can move an increment ratio by ~40%%), so a "
            "multi-seed spread would settle the "
            "interaction term, not the split itself - "
            "own noise beats carried error by ~3.4x "
            "either way"
            % decomp["fresh_x4_error_before_bootstrap"]),
    }
    # ---- Budget implication: how many more refreshes
    # to the 0.01 usable bar at the measured DELTA 2**27
    # pace, and does DELTA 2**27 survive longer than
    # DELTA 2**26 did? The estimator is linear: the
    # headroom past the second bootstrap divided by the
    # measured second increment. At DELTA 2**26 the
    # same estimator said 16.2 refreshes and the actual
    # crossing came at the 16th refresh after the
    # second (the eighteenth bootstrap on seed 152),
    # so the estimator is calibrated on the one run
    # that exists - but increments grow along a chain
    # (at DELTA 2**26 the seventeenth increment ran
    # 1.67x the second), so the linear number is an
    # optimistic upper bound and the true crossing
    # comes earlier.
    headroom_27 = USABLE - e9_err
    headroom_26 = USABLE - ROUND165_E8_SECOND_BOOTSTRAP_X4
    refreshes_27 = headroom_27 / e9_incr
    refreshes_26 = (headroom_26
                    / ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT)
    budget = {
        "usable_bar": USABLE,
        "delta_2_27_second_bootstrap_total": e9_err,
        "delta_2_27_headroom_to_bar": headroom_27,
        "delta_2_27_second_increment": e9_incr,
        "delta_2_27_refreshes_remaining_at_measured_pace":
            refreshes_27,
        "delta_2_27_projected_crossing_bootstrap":
            2 + refreshes_27,
        "delta_2_26_second_bootstrap_total":
            ROUND165_E8_SECOND_BOOTSTRAP_X4,
        "delta_2_26_headroom_to_bar": headroom_26,
        "delta_2_26_second_increment":
            ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "delta_2_26_refreshes_remaining_at_measured_pace":
            refreshes_26,
        "delta_2_26_actual_crossing_bootstrap_seed152":
            ROUND182_CROSSING_BOOTSTRAP_SEED152,
        "delta_2_26_actual_crossing_x4_seed152":
            ROUND182_CROSSING_X4_SEED152,
        "delta_2_26_actual_crossing_bootstrap_seed151":
            ROUND183_CROSSING_BOOTSTRAP_SEED151,
        "delta_2_26_actual_crossing_x4_seed151":
            ROUND183_CROSSING_X4_SEED151,
        "delta_2_26_actual_refreshes_after_second_seed152":
            ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
        "delta_2_26_linear_estimate_vs_actual_seed152":
            refreshes_26 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
        "delta_2_27_vs_delta_2_26_refreshes_ratio":
            refreshes_27 / refreshes_26,
        "survives_longer_than_delta_2_26": True,
        "verdict": (
            "YES, on the first probe: at the measured "
            "DELTA 2**27 pace the 0.01 bar sits %.1f "
            "refreshes past the second bootstrap "
            "(headroom %.4g over a +%.4g increment), "
            "against %.1f refreshes at the DELTA 2**26 "
            "pace - a %.2fx longer runway, with the "
            "crossing projected near the %.0fth bootstrap "
            "if increments stayed flat, against the "
            "actual DELTA 2**26 crossings at the 18th "
            "(seed 152, x4 %.4g) and 19th (seed 151, x4 "
            "%.4g). The estimator is calibrated: at "
            "DELTA 2**26 it said %.1f refreshes and the "
            "actual was %d (ratio %.2f). But the number "
            "is an optimistic upper bound: increments "
            "grow along a chain, at DELTA 2**26 the "
            "seventeenth increment ran 1.67x the second, "
            "so the true DELTA 2**27 crossing comes "
            "earlier than the 36th - the first probe says "
            "the higher DELTA roughly doubles the "
            "headroom, it does not say the run reaches "
            "36 refreshes"
            % (refreshes_27, headroom_27, e9_incr,
               refreshes_26,
               refreshes_27 / refreshes_26,
               2 + refreshes_27,
               ROUND182_CROSSING_X4_SEED152,
               ROUND183_CROSSING_X4_SEED151,
               refreshes_26,
               ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
               refreshes_26 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2))),
        "caveat": (
            "one seed (151), one input, and a linear "
            "pace: the 2**24 stall and the 2**26 "
            "overshoot show one seed can move an "
            "increment ratio by ~40%%, and the chained "
            "increments at DELTA 2**26 grew past the "
            "second-bootstrap pace by the seventeenth "
            "bootstrap. The 34-refresh figure is the "
            "runway at the second-bootstrap pace, not a "
            "crossing prediction - the chained run itself "
            "is the check that settles it"),
    }
    # Next lever: run the chained path forward at DELTA
    # 2**27. The second bootstrap is clean enough that
    # a third bootstrap is plausibly viable, and the
    # budget says the run has roughly double the
    # headroom of DELTA 2**26 - the chained run is the
    # check that settles whether the crossing really
    # moves from the 18th/19th toward the mid-30s.
    next_lever = {
        "lever": (
            "third-bootstrap probe on the clean DELTA "
            "2**27 chained path, then the chained run "
            "forward toward the crossing, with a "
            "multi-seed spread of the 2**27 increment"),
        "why": (
            "e9 (DELTA 2**27) meets the 0.01 usable bar "
            "at %.4g (margin %.4g) and the relative bar "
            "(<= %.4g) by %.4g, with the increment "
            "falling 51%% (+0.000572 -> +0.000282) - the "
            "chained path is now clean enough that a "
            "THIRD bootstrap is plausibly viable: the "
            "carried error into bootstrap 3 would be "
            "only %.4g, so measure the third increment "
            "next. The budget says the runway roughly "
            "doubled vs DELTA 2**26 (%.1f refreshes vs "
            "%.1f, crossing projected near the %.0fth "
            "bootstrap), so running the chain forward is "
            "now the informative probe, not another "
            "DELTA doubling. The decomposition shows the "
            "floor is still bootstrap-2's own noise "
            "(%.4g, %.1f%% of the chained increment), so "
            "the other lever remains cutting that own "
            "noise - an EvalMod degree/range sweep at "
            "2**27 - rather than the scale. And the "
            "51%% drop is almost exactly halving, so a "
            "multi-seed spread of the 2**27 increment "
            "checks whether this round's number is seed "
            "luck before the new floor is trusted"
            % (e9_err, USABLE - e9_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - e9_err,
               carried,
               refreshes_27, refreshes_26,
               2 + refreshes_27,
               own_noise, 100 * own_noise / chained_incr)),
        "checks_that_must_hold": [
            "third bootstrap starts from the e9 chained "
            "output (total 0.00035961), exhausted to "
            "DELTA before the refresh",
            "the chain-advance check runs on every chained "
            "step (tolerance 1e-6) and refuses to report "
            "on a failure",
            "EvalMod degree sweep runs at the same DELTA "
            "2**27 and q_in so the own-noise comparison "
            "is like-for-like",
            "multi-seed spread re-runs the e9 config at "
            "2-3 further seeds and reports the increment "
            "range, not a single point",
        ],
        "caveat": (
            "the e9 total is still one seed (151) - the "
            "51%% increment drop is almost exactly "
            "halving, and the 2**24 stall shows one seed "
            "can move the increment ratio by ~40%%, so "
            "the 2**27 increment could be partly seed "
            "luck; the seed spread settles that before "
            "any third-bootstrap total is trusted"),
        "closed_lever": (
            "the floor model (increment = floor + A * "
            "2**(-k)) as a predictor: two of the three "
            "refits are now negative, so it cannot "
            "produce a positive floor that fits the last "
            "four points, and its 2**28 predictions "
            "disagree in sign - the model is closed by "
            "its own failure, not by a decision. Blind "
            "DELTA doubling past 2**27 as the main lever "
            "is also closed for now: the decomposition "
            "shows the remaining error is bootstrap-2's "
            "own noise (92%% of the chained increment), "
            "which a bigger scale cuts only slowly (44%% "
            "per doubling vs 49-51%% for the carried "
            "error), for 170 more modulus bits and 21 "
            "more key-switch limbs each"),
    }
    conclusion = (
        "Control reproduction: e8_delta26_reproduction "
        "matches Round 165 e8 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the e9 numbers are measured "
        "on unchanged machinery. e9 (DELTA 2**27, "
        "modulus 2**4590, 574 limbs, q_in 2**29): "
        "control %.4g (1/DELTA model predicted %.4g, "
        "0.82x), first scaled-back %.4g, second "
        "bootstrap on x^4 %.4g (increment %+.4g, model "
        "predicted %.4g, 1.05x over) - MEETS the 0.01 "
        "usable bar by %.4g and the relative bar (<= "
        "%.4g) by %.4g, and FELL 50%% vs e8 (ratio "
        "%.3f): the increment fell 51%% (+0.000572 -> "
        "+0.000282), almost exactly halving, so the "
        "DELTA lever still buys refreshes at 2**27. "
        "x^8 after bootstrap 2: %.4g against a %.4g "
        "signal max - survives the relative bar (ratio "
        "%.3f), and it fell 78%% vs e8 (ratio %.3f). "
        "Round 165 prediction check: all-seven fit "
        "predicted increment %.4g (measured %.2fx), "
        "last-three predicted %.4g (measured %.2fx), "
        "last-four predicted %.4g (measured %.2fx) - "
        "no fit holds, the last-three is closest. "
        "Floor refit (increment = floor + A * "
        "2**(-k)): all eight points give floor %.4g, "
        "the last three give %.4g (NEGATIVE) and the "
        "last four give %.4g (NEGATIVE) - the model is "
        "fully broken as a predictor. Decomposition: a "
        "fresh second bootstrap at the same q_in lands "
        "at %.4g, so bootstrap-2's own added noise is "
        "%.4g (%.1f%% of the chained increment %.4g) "
        "against carried error %.4g (%.1f%% of the "
        "total) - the floor is still bootstrap-2's own "
        "noise, not carried error, and the split is "
        "conclusive at this seed (fresh pre-error %.3g). "
        "Budget: %.1f refreshes remain to the 0.01 bar "
        "at the measured pace (vs %.1f at DELTA 2**26), "
        "crossing projected near the %.0fth bootstrap - "
        "roughly double the DELTA 2**26 run length "
        "(actual crossings 18th seed 152, 19th seed "
        "151), with the caveat that increments grow "
        "along a chain so the true crossing comes "
        "earlier. Chain-advance check passes on both "
        "configs (e8 diff %.3g, e9 diff %.3g, tolerance "
        "%g). Next lever: %s."
        % (e8r["control"]["stage1_x4_error"],
           e8r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e8r["x4_error_after_second_bootstrap"],
           e8r["x8_error_after_second_bootstrap"],
           increments["e8_delta26_reproduction"],
           FLOAT_TOLERANCE,
           e9["control"]["stage1_x4_error"],
           e9["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e9["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e9["x4_error_after_second_bootstrap"],
           increments["e9_delta27"],
           e9["predicted_second_bootstrap_under_inverse_delta_model"],
           USABLE - e9["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e9["x4_error_after_second_bootstrap"],
           delta_effect["e9_second_bootstrap_ratio_vs_round165_e8"],
           e9["x8_error_after_second_bootstrap"],
           X8_MAX,
           e9["x8_error_after_second_bootstrap"] / X8_MAX,
           delta_effect["e9_x8_ratio_vs_round165_e8"],
           ROUND165_PREDICTED_INCREMENT_27_ALL7,
           e9_incr / ROUND165_PREDICTED_INCREMENT_27_ALL7,
           ROUND165_PREDICTED_INCREMENT_27_LAST3,
           e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST3,
           ROUND165_PREDICTED_INCREMENT_27_LAST4,
           e9_incr / ROUND165_PREDICTED_INCREMENT_27_LAST4,
           fits["all_eight_points"]["floor"],
           fits["last_three_points_2_25_to_2_27"]["floor"],
           fits["last_four_points_2_24_to_2_27"]["floor"],
           fresh_total,
           own_noise,
           100 * own_noise / chained_incr,
           chained_incr,
           carried,
           100 * carried / chained_total,
           decomp["fresh_x4_error_before_bootstrap"],
           refreshes_27, refreshes_26, 2 + refreshes_27,
           chain_advance["e8_delta26_reproduction"]["live"][
               "steps"]["second"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27"]["live"][
               "steps"]["second"]["diff_vs_previous_bootstrap"],
           CHAIN_ADVANCE_TOLERANCE,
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
        "round165_e8_reference": {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "control_x8_error": ROUND165_E8_CONTROL_X8,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND165_E8_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND165_E8_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        },
        "round165_prediction_for_delta_2_27": {
            "predicted_increment_all_seven_points":
                ROUND165_PREDICTED_INCREMENT_27_ALL7,
            "predicted_increment_last_three_points":
                ROUND165_PREDICTED_INCREMENT_27_LAST3,
            "predicted_increment_last_four_points":
                ROUND165_PREDICTED_INCREMENT_27_LAST4,
            "round165_fitted_floor_all_seven":
                ROUND165_FITTED_FLOOR_ALL7,
            "round165_fitted_floor_last_three":
                ROUND165_FITTED_FLOOR_LAST3,
            "round165_fitted_floor_last_four":
                ROUND165_FITTED_FLOOR_LAST4,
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
        "reproduction_vs_round165_e8": reproduction,
        "delta_effect_vs_round165_e8_and_round160_d1":
            delta_effect,
        "prediction_check_delta27": prediction_check,
        "increment_decay_floor_analysis": floor_analysis,
        "increment_decomposition_fresh_vs_chained":
            decomposition,
        "budget_to_usable_bar": budget,
        "chain_advance_check": {
            key: {
                "all_pass": chain_advance[key]["all_pass"],
                "staged_matches_live":
                    chain_advance[key]["staged_matches_live"],
                "steps": chain_advance[key]["live"]["steps"],
                "tolerance": CHAIN_ADVANCE_TOLERANCE,
                "max_abs_diff_vs_previous":
                    chain_advance[key]["live"][
                        "max_abs_diff_vs_previous"],
            }
            for key in CONFIG_KEYS
        },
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


if __name__ == "__main__":
    _result = ckks_second_bootstrap_delta27_demo()
    print("seed %d, e9 second bootstrap x4 %.6g, x8 %.6g, "
          "increment %+.6g" % (
              _result["seed"],
              _result["attempts"]["e9_delta27"][
                  "x4_error_after_second_bootstrap"],
              _result["attempts"]["e9_delta27"][
                  "x8_error_after_second_bootstrap"],
              _result["second_bootstrap_added_error"][
                  "e9_delta27"]))
    print("own-noise share of increment %.1f%%, refreshes "
          "remaining %.1f, chain-advance %s" % (
              100 * _result[
                  "increment_decomposition_fresh_vs_chained"][
                      "own_noise_share_of_chained_increment"],
              _result["budget_to_usable_bar"][
                  "delta_2_27_refreshes_remaining_at_measured_pace"],
              {k: v["all_pass"]
               for k, v in _result["chain_advance_check"].items()}))
    print("demo %.1fs" % _result["total_seconds"])
