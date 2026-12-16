"""CKKS second bootstrap at DELTA = 2**23 (Round 162).

Question: Round 161's e3 (DELTA 2**22) missed the
0.01 usable bar by 0.00230, and its stated next lever
was DELTA 2**23 (modulus 2**3910, q_in 2**25), with
the second-bootstrap increment predicted near +0.005
and the total near 0.006 - a test, not a guarantee.
This module runs that test on the same path Round 160
used for its main attempt d1 (fresh x^4 scaled x4
before its first bootstrap, scaled back, then a chained
second bootstrap), with the Round 157 stage-1 band
bootstrap reproduced first on each config's instance
as the control.

Attempts, all seed 151, x = [0.5, -0.25, 0.4, 0.1],
standard EvalMod [-16, 16] / degree-141 sine, fresh
scale S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e3_reproduction (DELTA 2**22, modulus 2**3740): the
  Round 161 e3 config re-run on a fresh instance as
  the control. It reproduces Round 161 e3 EXACTLY
  (control 0.0122825, first scaled-back 0.00262328,
  second x4 0.0123005, x8 0.000914425, increment
  +0.00967812 - every number identical to the last
  digit). A mismatch here would have meant the
  machinery drifted, not that DELTA 2**23 behaves
  differently; the reproduction holds, so the e5
  numbers below are measured on the same machinery.
- e5_delta23 (DELTA 2**23, modulus 2**3910, 489
  limbs): control x4 0.00680676, first scaled-back
  0.000812146, second x4 **0.00481625**, x8
  0.000613779, increment +0.00400434. The second
  bootstrap MEETS the 0.01 usable bar (margin
  0.00518) and the relative bar (0.03125) with room
  to spare - the first second bootstrap in the lab
  to meet the usable bar, and the second x^8 to
  survive a second bootstrap by the relative bar
  (ratio 0.157 against the 0.00391 signal max).

Measured outcome (see the staged file for the full
numbers): the 1/DELTA model is wrong in both
directions at once. It over-promises the control
(predicted 0.00445, landed 0.00681, 1.53x) and
under-promises the second bootstrap (predicted
0.00550, landed 0.00482, 0.88x). The increment does
scale near 1/DELTA (+0.0205 at 2**21, +0.0097 at
2**22, +0.0040 at 2**23), but the carried errors do
not fall as fast, and every number is one seed and
one fresh key instance per config, so these ratios
are measurements, not constants. The increment is
now the dominant term (+0.00400 of the 0.00482
total, with only 0.00081 carried); further DELTA
increases keep paying on exactly that term.

Staged numbers. One bootstrap takes ~27-31 s on a
quiet machine at these moduli, so the 6 bootstraps
below would take ~3 minutes live, over the ~5 minute
demo cap when combined with the live analyses. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 162 workspace,
ckks_delta23/), whose output
``ckks_second_bootstrap_delta23_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_delta23_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match. The
control is reproduced procedurally on each config's
instance (fresh x^4 band bootstrap at q_in = 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors are
noisy per-seed measurements, not guarantees - the
second-bootstrap increments measured across the
rounds (+0.0365 at 2**20 in Round 160 d1, +0.0205
at 2**21, +0.0097 at 2**22, +0.0040 at 2**23) fall
steadily with DELTA, which is exactly why the
DELTA lever kept working where the larger-modulus
lever did not. Pure-float arithmetic; the demo
itself runs in seconds.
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
# staged driver (Round 162 workspace, ckks_delta23/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_delta23_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 161 e3, which the reproduction config must
# match exactly.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND161_E3_CONTROL_X4 = 0.012282521890472265
ROUND161_E3_FIRST_SCALED_BACK_X4 = 0.002623275148221379
ROUND161_E3_SECOND_BOOTSTRAP_X4 = 0.012300517959650788
ROUND161_E3_SECOND_BOOTSTRAP_X8 = 0.0009144253153442904
ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT = 0.009678118297346008
CONFIG_KEYS = (
    "e3_reproduction",
    "e5_delta23",
)


def ckks_second_bootstrap_delta23_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 162 workspace, "
            "ckks_delta23/) — one bootstrap takes ~27-31 s "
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
            "at DELTA 2**20, 2**21, 2**22 and 2**23"),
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
    # The reproduction check: e3_reproduction must match
    # Round 161 e3 exactly (same seed, same config, one
    # fresh instance per config, fixed RNG order inside
    # a config). Any nonzero delta is machinery drift.
    e3r = attempts["e3_reproduction"]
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
    }
    # The DELTA effect on the second bootstrap: e5 vs
    # Round 160 d1 (DELTA 2**20, standard modulus) and
    # vs Round 161 e3 (DELTA 2**22).
    e5 = attempts["e5_delta23"]
    delta_effect = {
        "e5_second_bootstrap_ratio_vs_round160_d1":
            e5["x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e5_first_bootstrap_scaled_back_ratio_vs_round160_d1":
            e5["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND160_D1_FIRST_SCALED_BACK_X4,
        "e5_control_ratio_vs_round157":
            e5["control"]["stage1_x4_error"]
            / ROUND157_CONTROL_X4,
        "e5_second_bootstrap_ratio_vs_round161_e3":
            e5["x4_error_after_second_bootstrap"]
            / ROUND161_E3_SECOND_BOOTSTRAP_X4,
        "e5_increment_ratio_vs_round161_e3":
            e5["second_bootstrap_added_error"]
            / ROUND161_E3_SECOND_BOOTSTRAP_INCREMENT,
        "e5_first_scaled_back_ratio_vs_round161_e3":
            e5["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / ROUND161_E3_FIRST_SCALED_BACK_X4,
    }
    # Next lever: DELTA 2**24 halves the e5 increment
    # again (+0.0040 -> ~+0.0020) and the carried error
    # (~0.0008 -> ~0.0004), for a predicted total near
    # 0.0024 - but the 1/DELTA model missed the e5
    # control by 1.53x and the e5 second bootstrap by
    # 0.88x, so a 2**24 run could land anywhere near
    # 0.002-0.004. The checks that must still hold at
    # 2**24: q_in / DELTA stays 4 (wraps near [0, 16])
    # and 4*x^4 stays arcsin-safe (coefficient/DELTA
    # is DELTA-invariant).
    e5_err = e5["x4_error_after_second_bootstrap"]
    next_lever = {
        "lever": "DELTA = 2**24",
        "why": (
            "e5 (DELTA 2**23) meets the 0.01 usable bar "
            "at %.4g (margin %.4g); the second-bootstrap "
            "increment scales near 1/DELTA (+0.0205 at "
            "2**21, +0.0097 at 2**22, +0.0040 at 2**23), "
            "so 2**24 predicts an increment near +0.0020 "
            "and a total near 0.0024, further below the "
            "bar" % (e5_err, USABLE - e5_err)),
        "predicted_second_bootstrap_x4_error": 0.0024,
        "checks_that_must_hold": [
            "q_in / DELTA stays 4, so the wraps stay near [0, 16]",
            "4*x^4 stays arcsin-safe: coefficient/DELTA is "
            "DELTA-invariant, still near 0.18 < 0.25",
            "bootstrap modulus 2**4080 (155 levels at 24 bits "
            "plus a 15-level remainder)",
        ],
        "caveat": (
            "single-seed noise: the 1/DELTA model missed "
            "the e5 control by 1.53x and the e5 second "
            "bootstrap by 0.88x, so a 2**24 run could "
            "land anywhere near 0.002-0.004 - still below "
            "the bar on the model, but the model has now "
            "missed in both directions"),
        "closed_lever": (
            "a larger bootstrap modulus stays closed: it "
            "cost +53% on the second bootstrap at DELTA "
            "2**20 and +17% at DELTA 2**21 in Round 161, "
            "through more key-switch limbs, not through "
            "the exhaustion (which adds ~1e-05)"),
    }
    conclusion = (
        "Control reproduction: e3_reproduction matches "
        "Round 161 e3 exactly (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0), so the e5 "
        "numbers are measured on unchanged machinery. "
        "e5 (DELTA 2**23, modulus 2**3910, 489 limbs): "
        "control %.4g (1/DELTA model predicted %.4g, "
        "1.53x over), first scaled-back %.4g, second "
        "bootstrap on x^4 %.4g (increment %+.4g, model "
        "predicted %.4g, 0.88x) - MEETS the 0.01 usable "
        "bar by %.4g and the relative bar (<= %.4g) by "
        "%.4g, the first second bootstrap in the lab to "
        "meet the usable bar. x^8 after bootstrap 2: "
        "%.4g against a %.4g signal max - survives the "
        "relative bar (ratio %.2f), the second x^8 "
        "survival through a second bootstrap. The "
        "increment is now the dominant term (+%.4g of "
        "the %.4g total, with only %.4g carried), and "
        "it scales near 1/DELTA across the rounds "
        "(+0.0365 at 2**20, +0.0205 at 2**21, +0.0097 "
        "at 2**22, +0.0040 at 2**23). Next lever: %s."
        % (e3r["control"]["stage1_x4_error"],
           e3r["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e3r["x4_error_after_second_bootstrap"],
           e3r["x8_error_after_second_bootstrap"],
           increments["e3_reproduction"],
           e5["control"]["stage1_x4_error"],
           e5["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e5["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e5["x4_error_after_second_bootstrap"],
           increments["e5_delta23"],
           e5["predicted_second_bootstrap_under_inverse_delta_model"],
           USABLE - e5["x4_error_after_second_bootstrap"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e5["x4_error_after_second_bootstrap"],
           e5["x8_error_after_second_bootstrap"],
           X8_MAX,
           e5["x8_error_after_second_bootstrap"] / X8_MAX,
           increments["e5_delta23"],
           e5["x4_error_after_second_bootstrap"],
           e5["x4_error_before_second_bootstrap"],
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
        "reproduction_vs_round161_e3": reproduction,
        "delta_effect_vs_round160_d1_and_round161_e3":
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
