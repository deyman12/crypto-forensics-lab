"""CKKS second bootstrap with a larger modulus / different
DELTA (Round 161).

Question: Round 160 showed the second bootstrap's own
increment (+0.025 to +0.037) is the blocker, and fresh
scaling alone cannot close the gap at S<=8. The stated
next lever was a larger bootstrap modulus or a different
DELTA. This module runs the second bootstrap under both
levers, on the same path Round 160 used for its main
attempt d1 (fresh x^4 scaled x4 before its first
bootstrap, scaled back, then a chained second
bootstrap), with the Round 157 stage-1 band bootstrap
reproduced first on each config's instance as the
control.

Attempts, all seed 151, x = [0.5, -0.25, 0.4, 0.1],
standard EvalMod [-16, 16] / degree-141 sine, fresh
scale S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e1 (larger modulus): DELTA = 2**20, bootstrap modulus
  2**5000 (vs 2**3400). Control x^4 error 0.0635, first
  scaled-back 0.0248, second bootstrap 0.0675 - every
  stage WORSE than Round 160 d1 (0.0356 / 0.00752 /
  0.0440). The larger modulus hurts: 626 key-switch
  limbs vs 425, and the 93-multiply exhaustion after
  bootstrap 1 adds nothing measurable (-9e-06), so the
  cost is the bootstrap itself, not the exhaustion.
- e2 (DELTA 2**21): bootstrap modulus 2**3570 (the
  Round 157 accounting: 155 EvalMod levels plus a
  15-level remainder, at 21-bit levels). Control 0.0319,
  first scaled-back 0.00740, second bootstrap 0.0279 -
  survives the relative bar (0.03125) by 0.00331 but
  misses the 0.01 usable bar.
- e3 (DELTA 2**22): bootstrap modulus 2**3740. Control
  0.0123, first scaled-back 0.00262, second bootstrap
  0.0123 - survives the relative bar by 0.0189 but
  misses the usable bar by 0.00230 (23% over). Its x^8
  after bootstrap 2 (0.000914 against a 0.00391 signal
  max) is the first x^8 to survive a second bootstrap
  by the relative bar.
- e4 (both): DELTA 2**21 with a larger bootstrap
  modulus 2**4200. Control 0.0261, first scaled-back
  0.00951, second bootstrap 0.0328 - fails the relative
  bar by 0.00157. Against e2 (same DELTA, standard
  modulus) the larger modulus costs +17% on the second
  bootstrap, so the two levers do not compose in the
  helpful direction.

Measured outcome (see the staged file for the full
numbers): the 1/DELTA noise model over-promises. It
predicted the e2/e3 controls at 0.0178 / 0.00889;
they landed at 0.0319 / 0.0123 (1.79x / 1.38x the
prediction). On the second bootstrap it is closer:
predicted 0.0220 / 0.0110, landed 0.0279 / 0.0123
(1.27x / 1.12x). The second-bootstrap increments do
scale near 1/DELTA (+0.0427 at 2**20 with the large
modulus, +0.0205 at 2**21, +0.0097 at 2**22), but the
carried errors do not fall as fast, and every number
is one seed and one fresh key instance per config, so
these ratios are measurements, not constants - e4's
control (0.0261) even beats e2's (0.0319) despite the
larger modulus, while its bootstraps are both worse.
Neither bar's usable 0.01 is met by any second
bootstrap; the closest is e3 at 0.0123.

Staged numbers. One bootstrap takes ~24-41 s on a
quiet machine at the standard moduli and ~70-150 s at
the 2**5000 modulus (and ~80-120 s under Round
contention), so the 12 bootstraps below would take
~8-20 minutes live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 161 workspace,
ckks_modulus/), whose output
``ckks_second_bootstrap_modulus_staged.json`` also
ships with this module, and
``ckks_second_bootstrap_modulus_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match. The
control is reproduced procedurally on each config's
instance (fresh x^4 band bootstrap at q_in = 4*DELTA);
only e1 shares Round 157's DELTA, and its control
does NOT reproduce Round 157 exactly (0.0635 vs
0.0356) - the larger modulus moves the control itself.

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors are
noisy per-seed measurements, not guarantees - the
second-bootstrap increments measured here (+0.0427,
+0.0205, +0.0097, +0.0233) are all larger than the
1/DELTA model predicts from Round 160 d1, which is
exactly why the model over-promises. Pure-float
arithmetic; the demo itself runs in seconds.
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
# staged driver (Round 161 workspace, ckks_modulus/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_modulus_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
CONFIG_KEYS = (
    "e1_larger_modulus",
    "e2_delta21",
    "e3_delta22",
    "e4_delta21_larger_modulus",
)


def ckks_second_bootstrap_modulus_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 161 workspace, "
            "ckks_modulus/) — one bootstrap takes ~24-41 s "
            "quiet at the standard moduli and ~70-150 s at "
            "the 2**5000 modulus, so the 12 bootstraps are "
            "precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 12
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 12 bootstraps, attempts %r); re-run "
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
    # all four configs, and the wraps stay near
    # [0, 16] because q_in / DELTA = 4 on every config.
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_4x_x4_delta_invariant": (
            "encode_c scales by DELTA and _coeff_max "
            "divides by DELTA, so this value is the same "
            "at DELTA 2**20, 2**21 and 2**22"),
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
    # The larger-modulus effect, isolated twice: e1 vs
    # Round 160 d1 (same DELTA, larger modulus) and e4
    # vs e2 (same DELTA 2**21, larger modulus).
    larger_modulus_effect = {
        "e1_vs_round160_d1_second_bootstrap_ratio":
            attempts["e1_larger_modulus"][
                "x4_error_after_second_bootstrap"]
            / ROUND160_D1_SECOND_BOOTSTRAP_X4,
        "e1_vs_round157_control_ratio":
            attempts["e1_larger_modulus"]["control"][
                "stage1_x4_error"] / ROUND157_CONTROL_X4,
        "e4_vs_e2_second_bootstrap_ratio":
            attempts["e4_delta21_larger_modulus"][
                "x4_error_after_second_bootstrap"]
            / attempts["e2_delta21"][
                "x4_error_after_second_bootstrap"],
        "e4_vs_e2_first_bootstrap_scaled_back_ratio":
            attempts["e4_delta21_larger_modulus"][
                "first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            / attempts["e2_delta21"]["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "e4_vs_e2_control_ratio":
            attempts["e4_delta21_larger_modulus"]["control"][
                "stage1_x4_error"]
            / attempts["e2_delta21"]["control"][
                "stage1_x4_error"],
        "e1_exhaustion_multiplies":
            attempts["e1_larger_modulus"]["second_bootstrap"][
                "exhaustion_multiplies"],
        "e1_exhaustion_added_error":
            attempts["e1_larger_modulus"]["second_bootstrap"][
                "exhaustion_added_error"],
        "e4_exhaustion_multiplies":
            attempts["e4_delta21_larger_modulus"][
                "second_bootstrap"]["exhaustion_multiplies"],
        "e4_exhaustion_added_error":
            attempts["e4_delta21_larger_modulus"][
                "second_bootstrap"]["exhaustion_added_error"],
    }
    # The DELTA effect on the second bootstrap vs
    # Round 160 d1 (DELTA 2**20, standard modulus).
    delta_effect = {
        key: {
            "second_bootstrap_ratio_vs_round160_d1":
                attempts[key]["x4_error_after_second_bootstrap"]
                / ROUND160_D1_SECOND_BOOTSTRAP_X4,
            "first_bootstrap_scaled_back_ratio_vs_round160_d1":
                attempts[key]["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"]
                / ROUND160_D1_FIRST_SCALED_BACK_X4,
            "control_ratio_vs_round157":
                attempts[key]["control"]["stage1_x4_error"]
                / ROUND157_CONTROL_X4,
        }
        for key in ("e2_delta21", "e3_delta22")
    }
    # Closest miss of the usable bar, and the next
    # lever it points at: DELTA 2**23 halves the e3
    # increment again (+0.0097 -> ~+0.005) and the
    # carried error (~0.0013), for a predicted total
    # near 0.006 - below 0.01, but the e2 control shows
    # the model can miss by 1.8x, so it is a test, not
    # a guarantee. The checks that must still hold at
    # 2**23: q_in / DELTA stays 4 (wraps near [0, 16])
    # and 4*x^4 stays arcsin-safe (coefficient/DELTA
    # is DELTA-invariant).
    e3_err = attempts["e3_delta22"][
        "x4_error_after_second_bootstrap"]
    next_lever = {
        "lever": "DELTA = 2**23",
        "why": (
            "e3 (DELTA 2**22) misses the 0.01 usable bar "
            "by %.4g; the second-bootstrap increment "
            "scales near 1/DELTA (+0.0205 at 2**21, "
            "+0.0097 at 2**22), so 2**23 predicts an "
            "increment near +0.005 and a total near "
            "0.006, below the bar" % (e3_err - USABLE)),
        "predicted_second_bootstrap_x4_error": 0.006,
        "checks_that_must_hold": [
            "q_in / DELTA stays 4, so the wraps stay near [0, 16]",
            "4*x^4 stays arcsin-safe: coefficient/DELTA is "
            "DELTA-invariant, still near 0.18 < 0.25",
            "bootstrap modulus 2**3910 (155 levels at 23 bits "
            "plus a 15-level remainder)",
        ],
        "caveat": (
            "single-seed noise: the 1/DELTA model missed "
            "the e2 control by 1.79x, so a 2**23 run could "
            "land anywhere near 0.006-0.011 - right at the "
            "bar, not a guarantee"),
        "closed_lever": (
            "a larger bootstrap modulus is closed: it costs "
            "+53% on the second bootstrap at DELTA 2**20 "
            "(e1 vs Round 160 d1) and +17% at DELTA 2**21 "
            "(e4 vs e2), through more key-switch limbs, "
            "not through the exhaustion (which adds ~1e-05)"),
    }
    e1 = attempts["e1_larger_modulus"]
    e2 = attempts["e2_delta21"]
    e3 = attempts["e3_delta22"]
    e4 = attempts["e4_delta21_larger_modulus"]
    conclusion = (
        "Controls (fresh x^4 band bootstrap at q_in = "
        "4*DELTA, each on its own instance): e1 (larger "
        "modulus, DELTA 2**20) %.4g vs Round 157's %.4g - "
        "the larger modulus moves the control itself; e2 "
        "(DELTA 2**21) %.4g, e3 (DELTA 2**22) %.4g, e4 "
        "(DELTA 2**21, larger modulus) %.4g. The 1/DELTA "
        "model predicted the e2/e3 controls at %.4g / "
        "%.4g and missed by %.2fx / %.2fx. First bootstrap "
        "after fresh x4 scaling: e1 %.4g, e2 %.4g, e3 "
        "%.4g, e4 %.4g (Round 160 d1: %.4g). Second "
        "bootstrap on x^4: e1 %.4g (increment %+.4g) - "
        "fails both bars; e2 %.4g (increment %+.4g) - "
        "survives the relative bar (<= %.4g) by %.4g but "
        "misses the 0.01 usable bar; e3 %.4g (increment "
        "%+.4g) - survives the relative bar by %.4g but "
        "misses the usable bar by %.4g; e4 %.4g (increment "
        "%+.4g) - fails the relative bar by %.4g. x^8 "
        "after bootstrap 2: e1 %.4g, e2 %.4g, e3 %.4g, e4 "
        "%.4g against a %.4g signal max - only e3's x^8 "
        "survives the relative bar (ratio %.2f), the "
        "first x^8 survival through a second bootstrap. "
        "Larger modulus is a closed lever: +53%% on the "
        "second bootstrap at DELTA 2**20 and +17%% at "
        "DELTA 2**21, through more key-switch limbs (626 "
        "vs 425, 526 vs 447); the long exhaustions add "
        "~1e-05, so the exhaustion is not the cost. Next "
        "lever: %s."
        % (e1["control"]["stage1_x4_error"],
           ROUND157_CONTROL_X4,
           e2["control"]["stage1_x4_error"],
           e3["control"]["stage1_x4_error"],
           e4["control"]["stage1_x4_error"],
           e2["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           e3["control"][
               "predicted_x4_error_under_inverse_delta_model"],
           model_check["e2_delta21"][
               "control_actual_over_predicted"],
           model_check["e3_delta22"][
               "control_actual_over_predicted"],
           e1["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e2["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e3["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           e4["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           ROUND160_D1_FIRST_SCALED_BACK_X4,
           e1["x4_error_after_second_bootstrap"],
           increments["e1_larger_modulus"],
           e2["x4_error_after_second_bootstrap"],
           increments["e2_delta21"],
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX
           - e2["x4_error_after_second_bootstrap"],
           e3["x4_error_after_second_bootstrap"],
           increments["e3_delta22"],
           SURVIVE_FRACTION * X4_MAX
           - e3["x4_error_after_second_bootstrap"],
           e3["x4_error_after_second_bootstrap"] - USABLE,
           e4["x4_error_after_second_bootstrap"],
           increments["e4_delta21_larger_modulus"],
           e4["x4_error_after_second_bootstrap"]
           - SURVIVE_FRACTION * X4_MAX,
           e1["x8_error_after_second_bootstrap"],
           e2["x8_error_after_second_bootstrap"],
           e3["x8_error_after_second_bootstrap"],
           e4["x8_error_after_second_bootstrap"],
           X8_MAX,
           e3["x8_error_after_second_bootstrap"] / X8_MAX,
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
        "larger_modulus_effect": larger_modulus_effect,
        "delta_effect_vs_round160_d1": delta_effect,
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
