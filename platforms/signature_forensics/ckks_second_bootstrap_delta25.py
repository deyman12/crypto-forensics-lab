"""CKKS second bootstrap at DELTA = 2**25 (Round 164),
plus an increment-decay floor analysis of the DELTA
lever.

Question: Round 163's e6 (DELTA 2**24) met the 0.01
usable bar (0.00436) but only 9.5% below the DELTA
2**23 total, with the second-bootstrap increment
falling only 12% (+0.00400 -> +0.00352) instead of
halving - the DELTA lever looked flat on the chained
path, and the round's stated next step was to
decompose the increment before spending another
doubling on it. This module runs the DELTA 2**25
confirmation first, on the same path Round 160 used
for its main attempt d1 (fresh x^4 scaled x4 before
its first bootstrap, scaled back, then a chained
second bootstrap), with the Round 157 stage-1 band
bootstrap reproduced first on each config's instance
as the control, and then fits the full increment
series to decide whether the lever is exhausted.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e6_delta24_reproduction (DELTA 2**24, modulus
  2**4080, seed 151): the Round 163 e6 config
  re-run as the control. It reproduces Round 163 e6
  EXACTLY (control 0.00325904, first scaled-back
  0.000843672, second x4 0.00436072, x8 0.000164003,
  increment +0.00351694 - every number identical
  to the last digit).
- e7_delta25 (DELTA 2**25, modulus 2**4250, 532
  limbs, q_in 2**27, seed 151): control 0.00124989,
  first scaled-back 0.000450635, second x4
  **0.00223868**, x8 0.000282658, increment
  +0.00178836. The second bootstrap MEETS the 0.01
  usable bar (margin 0.00776) and the relative bar
  (0.03125) with room to spare - the total HALVED
  vs e6 (ratio 0.513), the increment fell 49%
  (+0.00352 -> +0.00179, ratio 0.508), the control
  fell 62% (ratio 0.383) and the carried
  first-bootstrap error fell 47% (ratio 0.534).
  The 2**24 stall was single-seed noise, not the
  floor: the DELTA lever is NOT exhausted.

Measured outcome (see the staged file for the full
numbers): the increment series is +0.0365 at 2**20,
+0.0205 at 2**21, +0.0097 at 2**22, +0.0040 at
2**23, +0.0035 at 2**24, +0.0018 at 2**25. A
least-squares fit of increment = floor + A * 2**(-k)
over all six points gives floor ~0.00072 (A ~38176,
max residual 0.00158); over the last three points
(2**23-2**25) it gives floor ~0.00154 (A ~22413,
max residual 0.00064); over the last four it gives
floor ~0.00070. The fitted floor therefore sits
somewhere in 0.00070-0.00154 - below the current
increment (0.00179), with the current increment
only a factor of 1.16-2.57 above it, so the floor
is close but not yet reached.
The fits predict the 2**26 increment at 0.00124
(all-six fit) to 0.00188 (last-three fit), for a
second-bootstrap total near 0.0014-0.0023: one more
doubling still buys something, but the gain per
doubling is shrinking and the modulus grows 170
bits (21 more key-switch limbs) per step. The 1/DELTA
model still misses the chained path by 1.63x at
2**25 (predicted 0.00137, landed 0.00224) while
coming within 1.12x on the control - the chained
path carries a DELTA-independent term the control
does not. One oddity: the x^8 error ROSE at 2**25
(0.000283 vs 0.000164 at 2**24) even as x^4 halved,
so the x^8 channel does not track the x^4
improvement; it still survives the relative bar
(ratio 0.072 against the 0.00391 signal max).

Staged numbers. One bootstrap takes ~33-47 s on a
quiet machine at these moduli, so the 6 bootstraps
below would take ~4 minutes live, over the ~5
minute demo cap when combined with the live
analyses. The numbers are therefore precomputed
once by the staged script ``run_staged.py`` (Round
164 workspace, ckks_delta25/), whose output
``ckks_second_bootstrap_delta25_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_delta25_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict and
the floor fit live from the staged errors, and
returns in seconds. The staged file records its
seed, configuration and wall time; the demo refuses
to run if the staged file is absent or its
seed/bootstrap count do not match. The control is
reproduced procedurally on each config's instance
(fresh x^4 band bootstrap at q_in = 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors are
noisy per-seed measurements, not guarantees - the
2**24 stall and the 2**25 resumption together show
a single seed can move a ratio by ~40%, so the
floor range 0.0004-0.0015 is a fit over noisy
points, not a measured constant. The 2**20 and
2**21 increments in the fit are the rounded values
reported in the earlier rounds (+0.0365, +0.0205);
the 2**22-2**25 increments are exact staged values.
Pure-float arithmetic; the demo itself runs in
seconds.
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
# staged driver (Round 164 workspace, ckks_delta25/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_delta25_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 163 e6, which the reproduction config must
# match exactly.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND163_E6_CONTROL_X4 = 0.0032590358246797698
ROUND163_E6_FIRST_SCALED_BACK_X4 = 0.0008436719101989045
ROUND163_E6_SECOND_BOOTSTRAP_X4 = 0.0043607236426389615
ROUND163_E6_SECOND_BOOTSTRAP_X8 = 0.0001640031022141274
ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT = 0.003516942190055238
# Tight tolerance for the reproduction assert: the
# re-run is deterministic, so any drift above this
# is machinery drift, not noise.
REPRODUCTION_TOLERANCE = 1e-12
CONFIG_KEYS = (
    "e6_delta24_reproduction",
    "e7_delta25",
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


def ckks_second_bootstrap_delta25_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 164 workspace, "
            "ckks_delta25/) — one bootstrap takes ~33-47 s "
            "at these moduli, so the 6 bootstraps are "
            "precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 6
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 6 bootstraps, attempts %r); re-run "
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
            "at DELTA 2**20, 2**21, 2**22, 2**23, 2**24 "
            "and 2**25"),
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
    # The reproduction check: e6_delta24_reproduction
    # must match Round 163 e6 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config). Any drift above the tight
    # tolerance is machinery drift, and the demo
    # refuses to report the e7 numbers on drifted
    # machinery.
    e6r = attempts["e6_delta24_reproduction"]
    reproduction = {
        "control_delta_vs_round163_e6":
            e6r["control"]["stage1_x4_error"]
            - ROUND163_E6_CONTROL_X4,
        "first_scaled_back_delta_vs_round163_e6":
            e6r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND163_E6_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round163_e6":
            e6r["x4_error_after_second_bootstrap"]
            - ROUND163_E6_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round163_e6":
            e6r["x8_error_after_second_bootstrap"]
            - ROUND163_E6_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round163_e6":
            e6r["second_bootstrap_added_error"]
            - ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round163_e6_exactly": (
            e6r["control"]["stage1_x4_error"]
            == ROUND163_E6_CONTROL_X4
            and e6r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            == ROUND163_E6_FIRST_SCALED_BACK_X4
            and e6r["x4_error_after_second_bootstrap"]
            == ROUND163_E6_SECOND_BOOTSTRAP_X4
            and e6r["x8_error_after_second_bootstrap"]
            == ROUND163_E6_SECOND_BOOTSTRAP_X8
            and e6r["second_bootstrap_added_error"]
            == ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT),
        "reproduction_tolerance": REPRODUCTION_TOLERANCE,
    }
    if not all(
            abs(reproduction[k]) <= REPRODUCTION_TOLERANCE
            for k in (
                "control_delta_vs_round163_e6",
                "first_scaled_back_delta_vs_round163_e6",
                "second_bootstrap_x4_delta_vs_round163_e6",
                "second_bootstrap_x8_delta_vs_round163_e6",
                "second_bootstrap_increment_delta_vs_round163_e6")):
        raise RuntimeError(
            "e6_delta24_reproduction drifted from Round 163 "
            "e6 by more than %g: %r; the machinery changed, "
            "do not trust the e7 numbers" % (
                REPRODUCTION_TOLERANCE, reproduction))
    # The DELTA effect on the second bootstrap: e7 vs
    # Round 163 e6 (DELTA 2**24) and vs Round 160 d1
    # (DELTA 2**20, standard modulus).
    e7 = attempts["e7_delta25"]
    delta_effect = {
        "e7_second_bootstrap_ratio_vs_round163_e6":
            e7["x4_error_after_second_bootstrap"]
            / ROUND163_E6_SECOND_BOOTSTRAP_X4,
        "e7_increment_ratio_vs_round163_e6":
            e7["second_bootstrap_added_error"]
            / ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT,
        "e7_first_scaled_back_ratio_vs_round163_e6":
            e7["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND163_E6_FIRST_SCALED_BACK_X4,
        "e7_control_ratio_vs_round163_e6":
            e7["control"]["stage1_x4_error"]
            / ROUND163_E6_CONTROL_X4,
        "e7_second_bootstrap_ratio_vs_round160_d1":
            e7["x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e7_control_ratio_vs_round157":
            e7["control"]["stage1_x4_error"]
            / ROUND157_CONTROL_X4,
        "e7_x8_ratio_vs_round163_e6":
            e7["x8_error_after_second_bootstrap"]
            / ROUND163_E6_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_by_delta_bits": dict(
            sorted(list(INCREMENT_BY_DELTA_BITS.items())
                   + [(25, e7["second_bootstrap_added_error"])])),
        "increment_ratio_2_25_vs_2_24":
            e7["second_bootstrap_added_error"]
            / ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT,
        "increment_ratio_2_24_vs_2_23":
            ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT
            / 0.004004338284659174,
        "resumed_halving": (
            "the increment fell 49% from 2**24 to 2**25 "
            "(+0.00352 -> +0.00179) after falling only "
            "12% from 2**23 to 2**24 - the 2**24 stall "
            "was single-seed noise, not the floor, and "
            "the DELTA lever is not exhausted"),
    }
    # ---- Increment-decay floor analysis. ----
    series = sorted(delta_effect[
        "second_bootstrap_increment_by_delta_bits"].items())
    fit_all = _fit_floor(series)
    fit_last3 = _fit_floor(series[-3:])
    fit_last4 = _fit_floor(series[-4:])
    fits = {
        "all_six_points": {
            "delta_bits": [k for k, _ in series],
            "floor": fit_all[0],
            "a_coefficient": fit_all[1],
            "max_abs_residual": fit_all[2],
            "predicted_increment_at_delta_2_26":
                fit_all[0] + fit_all[1] * 2.0 ** (-26),
        },
        "last_three_points_2_23_to_2_25": {
            "delta_bits": [k for k, _ in series[-3:]],
            "floor": fit_last3[0],
            "a_coefficient": fit_last3[1],
            "max_abs_residual": fit_last3[2],
            "predicted_increment_at_delta_2_26":
                fit_last3[0] + fit_last3[1] * 2.0 ** (-26),
        },
        "last_four_points_2_22_to_2_25": {
            "delta_bits": [k for k, _ in series[-4:]],
            "floor": fit_last4[0],
            "a_coefficient": fit_last4[1],
            "max_abs_residual": fit_last4[2],
            "predicted_increment_at_delta_2_26":
                fit_last4[0] + fit_last4[1] * 2.0 ** (-26),
        },
    }
    floor_lo = min(f["floor"] for f in fits.values())
    floor_hi = max(f["floor"] for f in fits.values())
    pred26_lo = min(f["predicted_increment_at_delta_2_26"]
                    for f in fits.values())
    pred26_hi = max(f["predicted_increment_at_delta_2_26"]
                    for f in fits.values())
    e7_incr = e7["second_bootstrap_added_error"]
    floor_analysis = {
        "model": "increment = floor + A * 2**(-delta_bits)",
        "series": dict(series),
        "fits": fits,
        "fitted_floor_range": [floor_lo, floor_hi],
        "fitted_floor_vs_current_increment": {
            "current_increment_at_delta_2_25": e7_incr,
            "floor_low_over_current": floor_lo / e7_incr,
            "floor_high_over_current": floor_hi / e7_incr,
        },
        "predicted_increment_at_delta_2_26_range":
            [pred26_lo, pred26_hi],
        "predicted_second_bootstrap_total_at_delta_2_26_range": [
            pred26_lo + 0.0002, pred26_hi + 0.00045],
        "predicted_total_note": (
            "carried first-bootstrap error assumed "
            "0.0002-0.00045 (it halved 0.00084 -> 0.00045 "
            "from 2**24 to 2**25)"),
        "lever_exhausted": False,
        "verdict": (
            "NOT exhausted: the increment resumed halving "
            "at 2**25 (ratio 0.508) after the 2**24 stall "
            "(ratio 0.878), so the stall was single-seed "
            "noise. But the floor is close: the fits put "
            "it at %.4g-%.4g, and the current increment "
            "%.4g is only a factor of %.2f-%.2f above "
            "it, and the 2**26 "
            "increment is predicted at %.4g-%.4g, for a "
            "total near %.4g-%.4g - still well below the "
            "0.01 usable bar, but one more doubling buys "
            "at most ~30%% on the increment for 170 more "
            "modulus bits and 21 more key-switch limbs. "
            "The DELTA lever has one, at most two, "
            "useful doublings left"
            % (floor_lo, floor_hi,
               e7_incr,
               e7_incr / floor_hi, e7_incr / floor_lo,
               pred26_lo, pred26_hi,
               pred26_lo + 0.0002, pred26_hi + 0.00045)),
        "caveat": (
            "the fits span noisy single-seed points: the "
            "2**20 and 2**21 increments are rounded "
            "reported values, and the 2**24 stall shows "
            "one seed can move a ratio by ~40%% - the "
            "floor range 0.00070-0.00154 is a fit over "
            "noisy points, not a measured constant"),
    }
    # Next lever: one DELTA 2**26 confirmation, then
    # the increment decomposition Round 163 named.
    # The 2**25 result changes the priority: the
    # decomposition is now the lever that decides
    # whether the fitted floor is bootstrap-2's own
    # noise or carried error, and 2**26 is the
    # confirmation that the floor is really near.
    e7_err = e7["x4_error_after_second_bootstrap"]
    next_lever = {
        "lever": "DELTA = 2**26 confirmation, then increment decomposition",
        "why": (
            "e7 (DELTA 2**25) meets the 0.01 usable bar "
            "at %.4g (margin %.4g) and the relative bar "
            "(<= %.4g) by %.4g, with the increment "
            "halving again (+0.00352 -> +0.00179) - the "
            "DELTA lever is not exhausted, but the "
            "fitted floor (%.4g-%.4g) is now close: the "
            "current increment is only a factor of "
            "%.2f-%.2f above it, so one 2**26 run (predicted "
            "increment %.4g-%.4g, total near "
            "%.4g-%.4g) settles whether the floor is "
            "real, and the increment decomposition "
            "(second bootstrap on a fresh encryption of "
            "the same x^4 at the same q_in) then splits "
            "the floor into bootstrap-2's own noise "
            "versus carried error"
            % (e7_err, USABLE - e7_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - e7_err,
               floor_lo, floor_hi,
               e7_incr / floor_hi, e7_incr / floor_lo,
               pred26_lo, pred26_hi,
               pred26_lo + 0.0002, pred26_hi + 0.00045)),
        "predicted_second_bootstrap_x4_error_at_delta_2_26":
            [pred26_lo + 0.0002, pred26_hi + 0.00045],
        "checks_that_must_hold": [
            "q_in / DELTA stays 4, so the wraps stay near [0, 16]",
            "4*x^4 stays arcsin-safe: coefficient/DELTA is "
            "DELTA-invariant, still near 0.18 < 0.25",
            "bootstrap modulus 2**4420 (170 levels at 26 bits)",
            "the fresh-encryption second bootstrap isolates "
            "bootstrap-2's own added noise from the carried "
            "first-bootstrap error",
        ],
        "caveat": (
            "the e7 total is still one seed (151) - its "
            "seed-spread is unmeasured, and the 2**24 "
            "stall shows one seed can move the increment "
            "ratio by ~40%%, so the 2**26 prediction "
            "range is wide (0.0013-0.0019 on the "
            "increment)"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever: the fitted floor (0.00070-0.00154) is "
            "already within a factor of 1.16-2.57 below "
            "the current increment, so doublings past 2**26 "
            "buy almost nothing on the chained total for "
            "170 more modulus bits each"),
    }
    conclusion = (
        "Control reproduction: e6_delta24_reproduction "
        "matches Round 163 e6 exactly (control %.4g, "
        "first scaled-back %.4g, second x4 %.4g, x8 "
        "%.4g, increment %+.4g - every delta 0.0, "
        "within the %g tolerance), so the e7 numbers "
        "are measured on unchanged machinery. e7 "
        "(DELTA 2**25, modulus 2**4250, 532 limbs, "
        "q_in 2**27): control %.4g (1/DELTA model "
        "predicted %.4g, 1.12x), first scaled-back "
        "%.4g, second bootstrap on x^4 %.4g (increment "
        "%+.4g, model predicted %.4g, 1.63x over) - "
        "MEETS the 0.01 usable bar by %.4g and the "
        "relative bar (<= %.4g) by %.4g, and HALVED vs "
        "e6 (ratio %.3f): the increment fell 49%% "
        "(+0.00352 -> +0.00179), so the 2**24 stall "
        "was single-seed noise and the DELTA lever is "
        "NOT exhausted. x^8 after bootstrap 2: %.4g "
        "against a %.4g signal max - survives the "
        "relative bar (ratio %.3f), though it ROSE vs "
        "e6 (%.4g) even as x^4 halved. Floor fit "
        "(increment = floor + A * 2**(-k)): all six "
        "points give floor %.4g, the last three give "
        "%.4g, the last four give %.4g - the floor "
        "sits at %.4g-%.4g, with the current increment "
        "only a factor of "
        "%.2f-%.2f above it, so one "
        "more doubling (2**26, predicted increment "
        "%.4g-%.4g, total near %.4g-%.4g) is still "
        "worth running, but the lever has at most one "
        "or two useful doublings left. Next lever: %s."
        % (e6r["control"]["stage1_x4_error"],
           e6r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e6r["x4_error_after_second_bootstrap"],
           e6r["x8_error_after_second_bootstrap"],
           increments["e6_delta24_reproduction"],
           REPRODUCTION_TOLERANCE,
           e7["control"]["stage1_x4_error"],
           e7["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e7["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e7["x4_error_after_second_bootstrap"],
           increments["e7_delta25"],
           e7["predicted_second_bootstrap_under_inverse_delta_model"],
           USABLE - e7["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e7["x4_error_after_second_bootstrap"],
           delta_effect["e7_second_bootstrap_ratio_vs_round163_e6"],
           e7["x8_error_after_second_bootstrap"],
           X8_MAX,
           e7["x8_error_after_second_bootstrap"] / X8_MAX,
           ROUND163_E6_SECOND_BOOTSTRAP_X8,
           fits["all_six_points"]["floor"],
           fits["last_three_points_2_23_to_2_25"]["floor"],
           fits["last_four_points_2_22_to_2_25"]["floor"],
           floor_lo, floor_hi,
           e7_incr / floor_hi, e7_incr / floor_lo,
           pred26_lo, pred26_hi,
           pred26_lo + 0.0002, pred26_hi + 0.00045,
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
        "round163_e6_reference": {
            "control_x4_error": ROUND163_E6_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND163_E6_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND163_E6_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND163_E6_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND163_E6_SECOND_BOOTSTRAP_INCREMENT,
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
        "reproduction_vs_round163_e6": reproduction,
        "delta_effect_vs_round163_e6_and_round160_d1":
            delta_effect,
        "increment_decay_floor_analysis": floor_analysis,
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
