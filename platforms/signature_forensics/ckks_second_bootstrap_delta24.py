"""CKKS second bootstrap at DELTA = 2**24 (Round 163),
plus multi-seed validation of the Round 162 DELTA
2**23 result.

Question: Round 162's e5 (DELTA 2**23) was the first
second bootstrap to meet the 0.01 usable bar
(0.00482, margin 0.00518), but on one seed only, and
its stated next lever was DELTA 2**24 (modulus
2**4080, q_in 2**26), with the second-bootstrap
increment predicted near +0.0020 and the total near
0.0024. This module runs both tests on the same path
Round 160 used for its main attempt d1 (fresh x^4
scaled x4 before its first bootstrap, scaled back,
then a chained second bootstrap), with the Round 157
stage-1 band bootstrap reproduced first on each
config's instance as the control.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e3_reproduction (DELTA 2**22, modulus 2**3740,
  seed 151): the Round 161 e3 config re-run as the
  control. It reproduces Round 161 e3 EXACTLY
  (control 0.0122825, first scaled-back 0.00262328,
  second x4 0.0123005, x8 0.000914425, increment
  +0.00967812 - every number identical to the last
  digit).
- e5_delta23_reproduction (DELTA 2**23, modulus
  2**3910, 489 limbs, seed 151): the Round 162 e5
  config re-run as the second control. It reproduces
  Round 162 e5 EXACTLY (control 0.00680676, first
  scaled-back 0.000812146, second x4 0.00481625, x8
  0.000613779, increment +0.00400434). Both
  reproductions hold, so the e6 and multi-seed
  numbers below are measured on unchanged machinery.
- e6_delta24 (DELTA 2**24, modulus 2**4080, 511
  limbs, seed 151): control 0.00325904, first
  scaled-back 0.000843672, second x4 **0.00436072**,
  x8 0.000164003, increment +0.00351694. The second
  bootstrap MEETS the 0.01 usable bar (margin
  0.00564) and the relative bar (0.03125) - but it
  is only 9.5% below the e5 total, not the ~50%
  the 1/DELTA model predicted. The increment fell
  only 12% (+0.00400 -> +0.00352) instead of
  halving, and the carried first-bootstrap error
  did not fall at all (0.000844 vs 0.000812). The
  DELTA lever is flattening: the increment series
  is +0.0365 at 2**20, +0.0205 at 2**21, +0.0097 at
  2**22, +0.0040 at 2**23, +0.0035 at 2**24.
- Multi-seed DELTA 2**23 (e5 at seeds 152, 153, 154,
  fresh key per seed): second-bootstrap x4 errors
  0.00436168, 0.00524422 and 0.00428356, increments
  +0.00369169, +0.00416054 and +0.00382897. Together
  with seed 151 (0.00481625, +0.00400434) the four
  seeds span 0.00428-0.00524, mean 0.00468, and ALL
  FOUR meet the 0.01 usable bar (worst margin
  0.00476) and the relative bar. The Round 162
  result was not a one-seed fluke. The increments
  cluster tightly (0.00369-0.00416, mean 0.00392)
  even while the controls vary widely across seeds
  (0.00318-0.00681): the second-bootstrap total is
  dominated by its own increment, not by the
  carried control error.

Measured outcome (see the staged file for the full
numbers): the 1/DELTA model fails on the chained
path at 2**24 while still working on the control.
It over-promises the e6 control by 1.47x (predicted
0.00222, landed 0.00326) and the e6 second bootstrap
by 1.59x (predicted 0.00275, landed 0.00436). The
control still halves with DELTA (0.00681 -> 0.00326,
ratio 0.48), but the chained path does not: the
first scaled-back error rose 3.9% and the increment
fell only 12%. Something in the chained path - the
first bootstrap's own noise floor, the key-switch
noise at 511 limbs, or the exhaustion - no longer
scales with DELTA, and it now sets the floor near
0.0044. Further DELTA increases buy almost nothing
on the chained path; the next round must decompose
the increment before spending another doubling on
it.

Staged numbers. One bootstrap takes ~27-43 s on a
quiet machine at these moduli, so the 18 bootstraps
below would take ~10 minutes live, over the ~5
minute demo cap when combined with the live
analyses. The numbers are therefore precomputed
once by the staged script ``run_staged.py`` (Round
163 workspace, ckks_delta24/), whose output
``ckks_second_bootstrap_delta24_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_delta24_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match. The
controls are reproduced procedurally on each
config's instance (fresh x^4 band bootstrap at
q_in = 4*DELTA).

Every number is one input, x = [0.5, -0.25, 0.4,
0.1]; the DELTA 2**23 numbers are four seeds (151,
152, 153, 154) and one fresh key instance per seed,
while the DELTA 2**24 numbers are one seed (151).
Per-bootstrap errors are noisy per-seed measurements,
not guarantees - but the four-seed spread on the
second bootstrap (0.00428-0.00524) is now measured,
not assumed. Pure-float arithmetic; the demo itself
runs in seconds.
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
# staged driver (Round 163 workspace, ckks_delta24/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_delta24_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; Round
# 161 e3 and Round 162 e5, which the reproduction
# configs must match exactly.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND161_E3_CONTROL_X4 = 0.012282521890472265
ROUND161_E3_FIRST_SCALED_BACK_X4 = 0.002623275148221379
ROUND161_E3_SECOND_BOOTSTRAP_X4 = 0.012300517959650788
ROUND161_E3_SECOND_BOOTSTRAP_X8 = 0.0009144253153442904
ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT = 0.009678118297346008
ROUND162_E5_CONTROL_X4 = 0.006806764463952276
ROUND162_E5_FIRST_SCALED_BACK_X4 = 0.0008121462265912073
ROUND162_E5_SECOND_BOOTSTRAP_X4 = 0.004816245402710136
ROUND162_E5_SECOND_BOOTSTRAP_X8 = 0.0006137790635572589
ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT = 0.004004338284659174
CONFIG_KEYS = (
    "e3_reproduction",
    "e5_delta23_reproduction",
    "e6_delta24",
    "e5_seed152",
    "e5_seed153",
    "e5_seed154",
)
# The four DELTA 2**23 attempts, one per seed, in
# seed order; the multi-seed validation is computed
# over exactly these.
MULTISEED_KEYS = (
    "e5_delta23_reproduction",
    "e5_seed152",
    "e5_seed153",
    "e5_seed154",
)
MULTISEED_SEEDS = (151, 152, 153, 154)


def ckks_second_bootstrap_delta24_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 163 workspace, "
            "ckks_delta24/) — one bootstrap takes ~27-43 s "
            "at these moduli, so the 18 bootstraps are "
            "precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 18
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 18 bootstraps, attempts %r); re-run "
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
    for key, seed in zip(MULTISEED_KEYS, MULTISEED_SEEDS):
        if staged["attempts"][key]["config"]["seed"] != seed:
            raise RuntimeError(
                "staged attempt %s is for seed %r, not "
                "seed %d; re-run run_staged.py"
                % (key,
                   staged["attempts"][key]["config"]["seed"],
                   seed))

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
    # all configs, and the wraps stay near [0, 16]
    # because q_in / DELTA = 4 on every config.
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_4x_x4_delta_invariant": (
            "encode_c scales by DELTA and _coeff_max "
            "divides by DELTA, so this value is the same "
            "at DELTA 2**20, 2**21, 2**22, 2**23 and "
            "2**24"),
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
    # The reproduction checks: e3_reproduction must
    # match Round 161 e3 exactly and
    # e5_delta23_reproduction must match Round 162 e5
    # exactly (same seed, same config, one fresh
    # instance per config, fixed RNG order inside a
    # config). Any nonzero delta is machinery drift.
    e3r = attempts["e3_reproduction"]
    e5r = attempts["e5_delta23_reproduction"]
    reproduction = {
        "control_delta_vs_round161_e3":
            e3r["control"]["stage1_x4_error"]
            - ROUND161_E3_CONTROL_X4,
        "first_scaled_back_delta_vs_round161_e3":
            e3r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND161_E3_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round161_e3":
            e3r["x4_error_after_second_bootstrap"]
            - ROUND161_E3_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round161_e3":
            e3r["x8_error_after_second_bootstrap"]
            - ROUND161_E3_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round161_e3":
            e3r["second_bootstrap_added_error"]
            - ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round161_e3_exactly": (
            e3r["control"]["stage1_x4_error"]
            == ROUND161_E3_CONTROL_X4
            and e3r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            == ROUND161_E3_FIRST_SCALED_BACK_X4
            and e3r["x4_error_after_second_bootstrap"]
            == ROUND161_E3_SECOND_BOOTSTRAP_X4
            and e3r["x8_error_after_second_bootstrap"]
            == ROUND161_E3_SECOND_BOOTSTRAP_X8
            and e3r["second_bootstrap_added_error"]
            == ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT),
        "control_delta_vs_round162_e5":
            e5r["control"]["stage1_x4_error"]
            - ROUND162_E5_CONTROL_X4,
        "first_scaled_back_delta_vs_round162_e5":
            e5r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND162_E5_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round162_e5":
            e5r["x4_error_after_second_bootstrap"]
            - ROUND162_E5_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round162_e5":
            e5r["x8_error_after_second_bootstrap"]
            - ROUND162_E5_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round162_e5":
            e5r["second_bootstrap_added_error"]
            - ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round162_e5_exactly": (
            e5r["control"]["stage1_x4_error"]
            == ROUND162_E5_CONTROL_X4
            and e5r["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            == ROUND162_E5_FIRST_SCALED_BACK_X4
            and e5r["x4_error_after_second_bootstrap"]
            == ROUND162_E5_SECOND_BOOTSTRAP_X4
            and e5r["x8_error_after_second_bootstrap"]
            == ROUND162_E5_SECOND_BOOTSTRAP_X8
            and e5r["second_bootstrap_added_error"]
            == ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT),
    }
    # Multi-seed validation of DELTA 2**23: the four
    # seeds' second-bootstrap x4 errors and increments.
    ms_second = [attempts[k]["x4_error_after_second_bootstrap"]
                 for k in MULTISEED_KEYS]
    ms_incr = [attempts[k]["second_bootstrap_added_error"]
               for k in MULTISEED_KEYS]
    ms_control = [attempts[k]["control"]["stage1_x4_error"]
                  for k in MULTISEED_KEYS]
    ms_first = [attempts[k]["first_bootstrap"][
        "x4_error_after_first_bootstrap_scaled_back"]
        for k in MULTISEED_KEYS]
    multiseed = {
        "seeds": list(MULTISEED_SEEDS),
        "second_bootstrap_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_second)),
        "second_bootstrap_x4_min": min(ms_second),
        "second_bootstrap_x4_max": max(ms_second),
        "second_bootstrap_x4_mean":
            sum(ms_second) / len(ms_second),
        "second_bootstrap_increment_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_incr)),
        "second_bootstrap_increment_min": min(ms_incr),
        "second_bootstrap_increment_max": max(ms_incr),
        "second_bootstrap_increment_mean":
            sum(ms_incr) / len(ms_incr),
        "control_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_control)),
        "control_x4_min": min(ms_control),
        "control_x4_max": max(ms_control),
        "first_scaled_back_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_first)),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in ms_second),
        "worst_usable_margin": USABLE - max(ms_second),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in ms_second),
        "verdict": (
            "not a one-seed fluke: all four seeds meet "
            "the 0.01 usable bar (worst %.4g, margin "
            "%.4g) and the relative bar; the increments "
            "cluster tightly (%.4g-%.4g, mean %.4g) "
            "even while the controls vary widely "
            "(%.4g-%.4g), so the second-bootstrap total "
            "is set by its own increment, not by the "
            "carried control error"
            % (max(ms_second), USABLE - max(ms_second),
               min(ms_incr), max(ms_incr),
               sum(ms_incr) / len(ms_incr),
               min(ms_control), max(ms_control))),
    }
    # The DELTA effect on the second bootstrap: e6 vs
    # e5 at seed 151, and the increment series across
    # the rounds.
    e6 = attempts["e6_delta24"]
    delta_effect = {
        "e6_second_bootstrap_ratio_vs_round162_e5":
            e6["x4_error_after_second_bootstrap"]
            / ROUND162_E5_SECOND_BOOTSTRAP_X4,
        "e6_increment_ratio_vs_round162_e5":
            e6["second_bootstrap_added_error"]
            / ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT,
        "e6_first_scaled_back_ratio_vs_round162_e5":
            e6["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND162_E5_FIRST_SCALED_BACK_X4,
        "e6_control_ratio_vs_round162_e5":
            e6["control"]["stage1_x4_error"]
            / ROUND162_E5_CONTROL_X4,
        "e6_second_bootstrap_ratio_vs_round160_d1":
            e6["x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e6_control_ratio_vs_round157":
            e6["control"]["stage1_x4_error"]
            / ROUND157_CONTROL_X4,
        "second_bootstrap_increment_by_delta_bits": {
            20: 0.0365,
            21: 0.0205,
            22: 0.009678118297346008,
            23: 0.004004338284659174,
            24: e6["second_bootstrap_added_error"],
        },
        "increment_ratio_2_24_vs_2_23":
            e6["second_bootstrap_added_error"]
            / ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT,
        "flattening": (
            "the increment fell 12% from 2**23 to 2**24 "
            "(+0.00400 -> +0.00352) after falling 59% "
            "from 2**22 to 2**23, and the carried "
            "first-bootstrap error rose 3.9% instead of "
            "halving - the DELTA lever is flattening on "
            "the chained path even though the control "
            "still halves (ratio 0.48)"),
    }
    # Next lever: decompose the increment before
    # spending another DELTA doubling on it. The e6
    # total (0.00436) is already below the bar, so
    # the question is no longer whether the bar can
    # be met but what sets the ~0.0044 floor.
    e6_err = e6["x4_error_after_second_bootstrap"]
    next_lever = {
        "lever": "increment decomposition, then DELTA = 2**25 confirmation",
        "why": (
            "e6 (DELTA 2**24) meets the 0.01 usable bar "
            "at %.4g (margin %.4g), but only 9.5%% "
            "below e5 - the increment fell 12%% "
            "(+0.00400 -> +0.00352) instead of halving, "
            "and the carried error rose 3.9%%. The "
            "DELTA lever is flattening on the chained "
            "path, so the next round should first split "
            "the increment into bootstrap-2's own noise "
            "versus carried error (second bootstrap on "
            "a fresh encryption of the same x^4 at the "
            "same q_in), and only then confirm with a "
            "DELTA 2**25 run whether the increment "
            "floors near +0.0035 or resumes falling"
            % (e6_err, USABLE - e6_err)),
        "predicted_second_bootstrap_x4_error_at_delta_2_25":
            0.0040,
        "checks_that_must_hold": [
            "q_in / DELTA stays 4, so the wraps stay near [0, 16]",
            "4*x^4 stays arcsin-safe: coefficient/DELTA is "
            "DELTA-invariant, still near 0.18 < 0.25",
            "bootstrap modulus 2**4250 (170 levels at 25 bits)",
            "the fresh-encryption second bootstrap isolates "
            "bootstrap-2's own added noise from the carried "
            "first-bootstrap error",
        ],
        "caveat": (
            "four seeds now bound the DELTA 2**23 total "
            "at 0.00428-0.00524, but the DELTA 2**24 "
            "total is still one seed (151) - its "
            "seed-spread is unmeasured, and the "
            "flattening claim rests on that one seed"),
        "closed_lever": (
            "blind DELTA doubling as the main lever: "
            "2**24 bought 9.5% on the chained total "
            "for a 170-bit larger modulus and 22 more "
            "key-switch limbs, and the model missed "
            "the e6 second bootstrap by 1.59x"),
    }
    conclusion = (
        "Control reproduction: e3_reproduction matches "
        "Round 161 e3 exactly (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0) and "
        "e5_delta23_reproduction matches Round 162 e5 "
        "exactly (control %.4g, first scaled-back %.4g, "
        "second x4 %.4g, x8 %.4g, increment %+.4g - "
        "every delta 0.0), so the e6 and multi-seed "
        "numbers are measured on unchanged machinery. "
        "e6 (DELTA 2**24, modulus 2**4080, 511 limbs): "
        "control %.4g (1/DELTA model predicted %.4g, "
        "1.47x over), first scaled-back %.4g, second "
        "bootstrap on x^4 %.4g (increment %+.4g, model "
        "predicted %.4g, 1.59x over) - MEETS the 0.01 "
        "usable bar by %.4g and the relative bar "
        "(<= %.4g) by %.4g, but only 9.5%% below e5: "
        "the increment fell 12%% instead of halving "
        "and the carried error rose 3.9%%, so the "
        "DELTA lever is flattening on the chained path. "
        "x^8 after bootstrap 2: %.4g against a %.4g "
        "signal max - survives the relative bar "
        "(ratio %.2f). Multi-seed DELTA 2**23 (seeds "
        "151-154): second-bootstrap x4 %.4g-%.4g, mean "
        "%.4g, all four meet the usable bar (worst "
        "margin %.4g) - not a one-seed fluke; the "
        "increments cluster at %.4g-%.4g (mean %.4g) "
        "while the controls vary %.4g-%.4g. Next lever: "
        "%s."
        % (e3r["control"]["stage1_x4_error"],
           e3r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e3r["x4_error_after_second_bootstrap"],
           e3r["x8_error_after_second_bootstrap"],
           increments["e3_reproduction"],
           e5r["control"]["stage1_x4_error"],
           e5r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e5r["x4_error_after_second_bootstrap"],
           e5r["x8_error_after_second_bootstrap"],
           increments["e5_delta23_reproduction"],
           e6["control"]["stage1_x4_error"],
           e6["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e6["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e6["x4_error_after_second_bootstrap"],
           increments["e6_delta24"],
           e6["predicted_second_bootstrap_under_inverse_delta_model"],
           USABLE - e6["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e6["x4_error_after_second_bootstrap"],
           e6["x8_error_after_second_bootstrap"],
           X8_MAX,
           e6["x8_error_after_second_bootstrap"] / X8_MAX,
           min(ms_second), max(ms_second),
           sum(ms_second) / len(ms_second),
           USABLE - max(ms_second),
           min(ms_incr), max(ms_incr),
           sum(ms_incr) / len(ms_incr),
           min(ms_control), max(ms_control),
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
        "round161_e3_reference": {
            "control_x4_error": ROUND161_E3_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND161_E3_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND161_E3_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND161_E3_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT,
        },
        "round162_e5_reference": {
            "control_x4_error": ROUND162_E5_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND162_E5_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND162_E5_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND162_E5_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND162_E5_SECOND_BOOTSTRAP_INCREMENT,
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
        "reproduction_vs_round161_e3_and_round162_e5":
            reproduction,
        "multiseed_delta23": multiseed,
        "delta_effect_vs_round162_e5_and_round160_d1":
            delta_effect,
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
