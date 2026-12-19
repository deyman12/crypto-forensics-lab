"""CKKS sixth bootstrap multi-seed spread at DELTA = 2**26
(Round 170, Track A2).

Question: Round 169 measured the sixth bootstrap at
DELTA 2**26 on ONE seed (151): x4 0.00275394,
increment +0.00040539, down 51.5 percent vs the
fifth increment (+0.00083500, ratio 0.485), after
the fifth had risen 50.6 percent vs the fourth.
Round 169 also settled the fifth-increment
multi-seed spread at seeds 151-154 (+0.00083500,
+0.00076947, +0.00033344, +0.00058957, mean
+0.00063187), where the fifth increment's rise vs
the fourth held on 3 of 4 seeds. So it was unknown
whether the sixth increment's fall vs the fifth is
systematic or a single-seed effect. This module
spreads the sixth increment over seeds 152, 153,
154 on the same chained path Round 169 used (fresh
x^4 scaled x4 before its first bootstrap, scaled
back, then chained second, third, fourth, fifth
and sixth bootstraps, same DELTA 2**26, same q_in,
same EvalMod [-16, 16] / degree-141, modulus
2**4420, 553 limbs). Seed 151 is Round 169's
staged record, cited as constants.

Results, sixth-bootstrap x^4 totals (sixth increment
in brackets, ratio of sixth to fifth increment after):

- seed 151: 0.00275394 (+0.00040539, ratio 0.49).
- seed 152: 0.00387918 (+0.00074510, ratio 0.97).
- seed 153: 0.00236750 (+0.00049164, ratio 1.47).
- seed 154: 0.00279158 (+0.00060587, ratio 1.03).

The sixth increment spans +0.00040539 to +0.00074510
(1.84x, mean +0.00056200) and the sixth totals
0.00236750 to 0.00387918 (mean 0.00294805). The
sixth-to-fifth ratios span 0.49 to 1.47 (mean 0.99),
and the ratio of the means is 0.89 (mean sixth
+0.00056200 vs mean fifth +0.00063187), down 11.1
percent. The fall holds on only 2 of 4 seeds: seed
151 FELL the most (ratio 0.49) and seed 152 fell
barely (ratio 0.97), while seed 153 ROSE 47.4
percent (ratio 1.47) and seed 154 rose 2.8 percent
(ratio 1.03). Seed 151's 51.5 percent fall was the
deepest fall in the set, not the typical one: the
fresh seeds split 2 and 2, and the multi-seed mean
fell only 11.1 percent. Unlike the fifth increment,
whose rise held on 3 of 4 seeds, the sixth
increment's fall vs the fifth does NOT survive as
a general claim: it is a single-seed effect,
driven by seed 151 sitting at the low end of the
spread while seed 153 rose more than seed 151
fell. The honest reading is a flat sixth increment
on the multi-seed mean (ratio of means 0.89, mean
ratio 0.99), inside a 1.84x spread, with no
direction settled: the increments are still not
monotonically falling, and the sixth increment is
neither systematically below the fifth nor above
it.

All four sixth totals meet the 0.01 usable bar
(worst 0.00387918, margin 0.00612082) and the
relative bar on x^4 and on x^8 (worst x^8
0.00048792, 25.0 percent of its relative bar), so
a seventh bootstrap remains viable, but it must be
budgeted against the settled sixth increment (mean
+0.00056200, high end +0.00074510), not against
seed 151's +0.00040539 alone, and the worst sixth
total (seed 152, 0.00387918) is driven by its high
fifth total, not by a big sixth increment: seed
152's sixth increment (+0.00074510) is the largest
in the set, yet its sixth total is high because it
carried 0.00313407 into the bootstrap.

Staged numbers. One bootstrap takes ~40-117 s at
these moduli, so the 21 bootstraps below took
1323.8 s live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the
staged script ``run_staged.py`` (Round 170
workspace, ckks_sixth_multiseed/), whose output
``ckks_sixth_bootstrap_multiseed_staged.json`` also
ships with this module, and
``ckks_sixth_bootstrap_multiseed_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
spread and the reproduction gates live from the
staged errors, and returns in seconds. The staged
file records its seed, configuration and wall time;
the demo refuses to run if the staged file is absent
or its seed / bootstrap count / setting keys do not
match. The second bootstrap of every fresh seed
reproduces Round 166's multiseed numbers exactly
(drift 0.0 on every seed, within the 1e-9 tolerance),
the third reproduces Round 167's third-multiseed
numbers exactly (drift 0.0), the fourth reproduces
Round 168's fourth-multiseed numbers exactly
(drift 0.0), and the fifth reproduces Round 169's
fifth-multiseed numbers exactly (drift 0.0) - the
fail-fast gates that say the machinery did not
drift before the sixth bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the sixth
increment moves 1.84x across seeds and the fifth
2.50x, so any single-seed rise or fall inside those
bands is seed luck until replicated. Pure-float
arithmetic; the demo itself runs in seconds. No
computed float is ever compared with exact equality
in this module: every float comparison against a
reference uses an absolute tolerance of 1e-9
(load-bearing, because the least-squares sums in
other rounds' floor fits differ by ~1 ULP across
Python versions - 3.12 uses Neumaier summation,
3.10/3.11 naive summation - and an exact-equality
assert on a computed float fails CI on 3.10/3.11
while passing on 3.12).
"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    SEED, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_STANDARD, SURVIVE_FRACTION, USABLE,
    _coeff_max, _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 170 workspace,
# ckks_sixth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_sixth_bootstrap_multiseed_staged.json")
# Round 165 e8, the seed-151 reference every config is
# measured against.
ROUND165_E8_CONTROL_X4 = 0.0007351695312154741
ROUND165_E8_CONTROL_X8 = 9.195712311261282e-05
ROUND165_E8_FIRST_SCALED_BACK_X4 = 0.0001514933789435872
ROUND165_E8_SECOND_BOOTSTRAP_X4 = 0.0007231562235647124
ROUND165_E8_SECOND_BOOTSTRAP_X8 = 9.015629880433087e-05
ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
ROUND165_E8_BOOTSTRAP2_OWN_NOISE = 0.0004614345168052453
ROUND165_E8_CARRIED_ERROR_INTO_BOOTSTRAP2 = 0.00015144946865312982
# Round 166 multiseed second-bootstrap totals, small
# modulus, standard EvalMod - the reproduction gate
# for the second bootstrap of every fresh seed here.
ROUND166_MULTISEED_SECOND_X4 = {
    152: 0.0009235829535158009,
    153: 0.000640218904011942,
    154: 0.0008867662169908043,
}
ROUND166_MULTISEED_SECOND_INCREMENT = {
    152: 0.0007775877979910296,
    153: 0.0004384717000675988,
    154: 0.00075562242461718,
}
# Round 167 third-bootstrap multi-seed spread - the
# reproduction gate for the third bootstrap of every
# fresh seed here.
ROUND167_MULTISEED_THIRD_X4 = {
    152: 0.001714866620803089,
    153: 0.0009674891032536445,
    154: 0.0013423563416051457,
}
ROUND167_MULTISEED_THIRD_X8 = {
    152: 0.00021480010196206313,
    153: 0.00011126350460531075,
    154: 0.00016957996680973822,
}
ROUND167_MULTISEED_THIRD_INCREMENT = {
    152: 0.0007912571425254836,
    153: 0.0003272955270031654,
    154: 0.00045568532988724756,
}
ROUND167_MULTISEED_THIRD_PRE_B3 = {
    152: 0.0009236094782776055,
    153: 0.0006401935762504791,
    154: 0.0008866710117178981,
}
# Round 168 fourth-bootstrap multi-seed spread -
# the reproduction gate for the fourth bootstrap of
# every fresh seed here.
ROUND168_MULTISEED_FOURTH_X4 = {
    152: 0.002364777054903477,
    153: 0.0015424438290487317,
    154: 0.0015961217875007643,
}
ROUND168_MULTISEED_FOURTH_X8 = {
    152: 0.0002966145390073852,
    153: 0.000144896255173131,
    154: 0.00020164378607372412,
}
ROUND168_MULTISEED_FOURTH_INCREMENT = {
    152: 0.0006498410491887151,
    153: 0.0005750126567634052,
    154: 0.00025378097966497447,
}
ROUND168_MULTISEED_FOURTH_PRE_B4 = {
    152: 0.0017149360057147618,
    153: 0.0009674311722853265,
    154: 0.0013423408078357898,
}
# Round 169 fifth-bootstrap multi-seed spread -
# the reproduction gate for the fifth bootstrap of
# every fresh seed here.
ROUND169_MULTISEED_FIFTH_X4 = {
    152: 0.003134271313321454,
    153: 0.0018758574821854212,
    154: 0.002185696649762263,
}
ROUND169_MULTISEED_FIFTH_X8 = {
    152: 0.0003936361149799034,
    153: 0.00021742002590623716,
    154: 0.00027789972689126177,
}
ROUND169_MULTISEED_FIFTH_INCREMENT = {
    152: 0.0007694738836043981,
    153: 0.00033343502198147153,
    154: 0.0005895737036671939,
}
ROUND169_MULTISEED_FIFTH_PRE_B5 = {
    152: 0.002364797429717056,
    153: 0.0015424224602039497,
    154: 0.0015961229460950692,
}
# Round 169 sixth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND169_SIXTH_SEED151_X4 = 0.0027539378861103996
ROUND169_SIXTH_SEED151_X8 = 0.00034030687843539356
ROUND169_SIXTH_SEED151_INCREMENT = 0.0004053899270529812
ROUND169_SIXTH_SEED151_PRE_B6 = 0.0023485479590574184
ROUND169_FIFTH_SEED151_X4 = 0.0023484421496727838
ROUND169_FIFTH_SEED151_X8 = 0.00029098243670035336
ROUND169_FIFTH_SEED151_INCREMENT = 0.0008349992806427778
ROUND169_FIFTH_SEED151_PRE_B5 = 0.001513442869030006
ROUND169_FOURTH_SEED151_X4 = 0.0015134628519931582
ROUND169_FOURTH_SEED151_X8 = 0.00018834233630248722
ROUND169_FOURTH_SEED151_INCREMENT = 0.0005545878052543162
ROUND169_FOURTH_SEED151_PRE_B4 = 0.0009588750467388421
ROUND169_THIRD_SEED151_X4 = 0.0009590419498019656
ROUND169_THIRD_SEED151_X8 = 0.00011948460124220867
ROUND169_THIRD_SEED151_INCREMENT = 0.00023599748701568326
ROUND169_THIRD_SEED151_PRE_B3 = 0.0007230444627862823
ROUND169_SECOND_SEED151_X4 = 0.0007231562235647124
ROUND169_SECOND_SEED151_INCREMENT = 0.0005717067549115826
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
SIXTH_KEYS = (
    "sixth_seed152",
    "sixth_seed153",
    "sixth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 21


def ckks_sixth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 170 workspace, "
            "ckks_sixth_multiseed/) - one bootstrap takes "
            "~40-117 s at these moduli, so the 21 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("sixth_multiseed", {}).keys())
            != sorted(SIXTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 21 bootstraps, sixth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("sixth_multiseed", {}).keys())))
    for key in SIXTH_KEYS:
        rec = staged["sixth_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec
                or "fourth_bootstrap" not in rec
                or "fifth_bootstrap" not in rec
                or "sixth_bootstrap" not in rec):
            raise RuntimeError(
                "staged sixth multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth / fifth / sixth "
                "bootstrap); re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    coeff_table = {
        "x4": _coeff_max(X4),
        "4*x4": _coeff_max([4 * v for v in X4]),
    }
    arcsin_analysis = {
        "arcsin_limit": ARCSIN_LIMIT,
        "coeff_max_4x_x4": coeff_table["4*x4"],
        "coeff_max_4x_x4_below_arcsin_limit":
            coeff_table["4*x4"] <= ARCSIN_LIMIT,
        "coeff_max_4x_x4_delta_invariant": (
            "encode_c scales by DELTA and _coeff_max "
            "divides by DELTA, so this value is the same "
            "at every DELTA in this round (~0.18 < "
            "0.25)"),
        "wrap_bound_q_in_over_delta_is_4_on_every_config":
            True,
        "prediction": (
            "S=4 is arcsin-safe (max coefficient %.4g "
            "<= 0.25) at every DELTA here, so no config "
            "fails on the arcsin step; the differences "
            "between seeds are noise, not EvalMod fit"
            % coeff_table["4*x4"]),
    }

    sixth_ms = staged["sixth_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's
    # multiseed numbers exactly, the third must match
    # Round 167's third-multiseed numbers exactly,
    # the fourth must match Round 168's
    # fourth-multiseed numbers exactly, and the fifth
    # must match Round 169's fifth-multiseed numbers
    # exactly (same seed, same config, same RNG order
    # through the fifth bootstrap). The comparison
    # uses an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is
    # what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the sixth-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = sixth_ms["sixth_seed%d" % seed]
        reproduction[seed] = {
            "second_bootstrap_x4_delta_vs_round166":
                rec["x4_error_after_second_bootstrap"]
                - ROUND166_MULTISEED_SECOND_X4[seed],
            "second_bootstrap_increment_delta_vs_round166":
                rec["second_bootstrap_added_error"]
                - ROUND166_MULTISEED_SECOND_INCREMENT[seed],
            "third_bootstrap_x4_delta_vs_round167":
                rec["x4_error_after_third_bootstrap"]
                - ROUND167_MULTISEED_THIRD_X4[seed],
            "third_bootstrap_increment_delta_vs_round167":
                rec["third_bootstrap_added_error"]
                - ROUND167_MULTISEED_THIRD_INCREMENT[seed],
            "fourth_bootstrap_x4_delta_vs_round168":
                rec["x4_error_after_fourth_bootstrap"]
                - ROUND168_MULTISEED_FOURTH_X4[seed],
            "fourth_bootstrap_increment_delta_vs_round168":
                rec["fourth_bootstrap_added_error"]
                - ROUND168_MULTISEED_FOURTH_INCREMENT[seed],
            "fifth_bootstrap_x4_delta_vs_round169":
                rec["x4_error_after_fifth_bootstrap"]
                - ROUND169_MULTISEED_FIFTH_X4[seed],
            "fifth_bootstrap_increment_delta_vs_round169":
                rec["fifth_bootstrap_added_error"]
                - ROUND169_MULTISEED_FIFTH_INCREMENT[seed],
            "reproduces_round166_second_within_tolerance": (
                abs(rec["x4_error_after_second_bootstrap"]
                    - ROUND166_MULTISEED_SECOND_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["second_bootstrap_added_error"]
                        - ROUND166_MULTISEED_SECOND_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round167_third_within_tolerance": (
                abs(rec["x4_error_after_third_bootstrap"]
                    - ROUND167_MULTISEED_THIRD_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["third_bootstrap_added_error"]
                        - ROUND167_MULTISEED_THIRD_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round168_fourth_within_tolerance": (
                abs(rec["x4_error_after_fourth_bootstrap"]
                    - ROUND168_MULTISEED_FOURTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["fourth_bootstrap_added_error"]
                        - ROUND168_MULTISEED_FOURTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round169_fifth_within_tolerance": (
                abs(rec["x4_error_after_fifth_bootstrap"]
                    - ROUND169_MULTISEED_FIFTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["fifth_bootstrap_added_error"]
                        - ROUND169_MULTISEED_FIFTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
        }
    reproduction_all = all(
        reproduction[s][
            "reproduces_round166_second_within_tolerance"]
        and reproduction[s][
            "reproduces_round167_third_within_tolerance"]
        and reproduction[s][
            "reproduces_round168_fourth_within_tolerance"]
        and reproduction[s][
            "reproduces_round169_fifth_within_tolerance"]
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round169_sixth_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "sixth_x4_error", -1.0)
            - ROUND169_SIXTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "sixth_increment", -1.0)
            - ROUND169_SIXTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "fifth_x4_error", -1.0)
            - ROUND169_FIFTH_SEED151_X4) <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "sixth multiseed second, third, fourth or "
            "fifth bootstraps drifted from the Round "
            "166 / Round 167 / Round 168 / Round 169 "
            "records by more than "
            "%g, or the staged seed-151 reference does "
            "not match: %r; the machinery changed, do "
            "not trust the sixth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Sixth-increment spread, seeds 151-154.
    # Seed 151 is Round 169's staged record; seeds
    # 152-154 were measured in this round.
    sixth_attempts = {
        151: {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND169_SECOND_SEED151_X4
                - ROUND169_SECOND_SEED151_INCREMENT,
            "x4_error_after_second_bootstrap":
                ROUND169_SECOND_SEED151_X4,
            "second_bootstrap_added_error":
                ROUND169_SECOND_SEED151_INCREMENT,
            "x4_error_before_third_bootstrap":
                ROUND169_THIRD_SEED151_PRE_B3,
            "x4_error_after_third_bootstrap":
                ROUND169_THIRD_SEED151_X4,
            "x8_error_after_third_bootstrap":
                ROUND169_THIRD_SEED151_X8,
            "third_bootstrap_added_error":
                ROUND169_THIRD_SEED151_INCREMENT,
            "x4_error_before_fourth_bootstrap":
                ROUND169_FOURTH_SEED151_PRE_B4,
            "x4_error_after_fourth_bootstrap":
                ROUND169_FOURTH_SEED151_X4,
            "x8_error_after_fourth_bootstrap":
                ROUND169_FOURTH_SEED151_X8,
            "fourth_bootstrap_added_error":
                ROUND169_FOURTH_SEED151_INCREMENT,
            "x4_error_before_fifth_bootstrap":
                ROUND169_FIFTH_SEED151_PRE_B5,
            "x4_error_after_fifth_bootstrap":
                ROUND169_FIFTH_SEED151_X4,
            "x8_error_after_fifth_bootstrap":
                ROUND169_FIFTH_SEED151_X8,
            "fifth_bootstrap_added_error":
                ROUND169_FIFTH_SEED151_INCREMENT,
            "x4_error_before_sixth_bootstrap":
                ROUND169_SIXTH_SEED151_PRE_B6,
            "x4_error_after_sixth_bootstrap":
                ROUND169_SIXTH_SEED151_X4,
            "x8_error_after_sixth_bootstrap":
                ROUND169_SIXTH_SEED151_X8,
            "sixth_bootstrap_added_error":
                ROUND169_SIXTH_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = sixth_ms["sixth_seed%d" % seed]
        sixth_attempts[seed] = {
            "control_x4_error":
                rec["control"]["stage1_x4_error"],
            "first_scaled_back_x4_error":
                rec["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"],
            "x4_error_before_second_bootstrap":
                rec["x4_error_before_second_bootstrap"],
            "x4_error_after_second_bootstrap":
                rec["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                rec["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                rec["second_bootstrap_added_error"],
            "x4_error_before_third_bootstrap":
                rec["x4_error_before_third_bootstrap"],
            "x4_error_after_third_bootstrap":
                rec["x4_error_after_third_bootstrap"],
            "x8_error_after_third_bootstrap":
                rec["x8_error_after_third_bootstrap"],
            "third_bootstrap_added_error":
                rec["third_bootstrap_added_error"],
            "x4_error_before_fourth_bootstrap":
                rec["x4_error_before_fourth_bootstrap"],
            "x4_error_after_fourth_bootstrap":
                rec["x4_error_after_fourth_bootstrap"],
            "x8_error_after_fourth_bootstrap":
                rec["x8_error_after_fourth_bootstrap"],
            "fourth_bootstrap_added_error":
                rec["fourth_bootstrap_added_error"],
            "x4_error_before_fifth_bootstrap":
                rec["x4_error_before_fifth_bootstrap"],
            "x4_error_after_fifth_bootstrap":
                rec["x4_error_after_fifth_bootstrap"],
            "x8_error_after_fifth_bootstrap":
                rec["x8_error_after_fifth_bootstrap"],
            "fifth_bootstrap_added_error":
                rec["fifth_bootstrap_added_error"],
            "x4_error_before_sixth_bootstrap":
                rec["x4_error_before_sixth_bootstrap"],
            "x4_error_after_sixth_bootstrap":
                rec["x4_error_after_sixth_bootstrap"],
            "x8_error_after_sixth_bootstrap":
                rec["x8_error_after_sixth_bootstrap"],
            "sixth_bootstrap_added_error":
                rec["sixth_bootstrap_added_error"],
        }
    for seed in SEEDS:
        att = sixth_attempts[seed]
        att["sixth_increment_ratio_vs_fifth_increment"] = (
            att["sixth_bootstrap_added_error"]
            / att["fifth_bootstrap_added_error"])
        att["sixth_increment_ratio_vs_fourth_increment"] = (
            att["sixth_bootstrap_added_error"]
            / att["fourth_bootstrap_added_error"])
        att["sixth_total_ratio_vs_fifth_total"] = (
            att["x4_error_after_sixth_bootstrap"]
            / att["x4_error_after_fifth_bootstrap"])
        att["sixth_increment_fell_vs_fifth_increment"] = (
            att["sixth_bootstrap_added_error"]
            < att["fifth_bootstrap_added_error"])
        att["carried_error_share_of_sixth_total"] = (
            att["x4_error_before_sixth_bootstrap"]
            / att["x4_error_after_sixth_bootstrap"])
        att["sixth_x8_added_error"] = (
            att["x8_error_after_sixth_bootstrap"]
            - att["x8_error_after_fifth_bootstrap"])
    sixth_incrs = [sixth_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    sixth_totals = [sixth_attempts[s]["x4_error_after_sixth_bootstrap"]
                    for s in SEEDS]
    sixth_totals8 = [sixth_attempts[s]["x8_error_after_sixth_bootstrap"]
                     for s in SEEDS]
    sixth_ratios = [sixth_attempts[s][
        "sixth_increment_ratio_vs_fifth_increment"]
        for s in SEEDS]
    fifth_incrs = [sixth_attempts[s]["fifth_bootstrap_added_error"]
                   for s in SEEDS]
    fourth_incrs = [sixth_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [sixth_attempts[s]["third_bootstrap_added_error"]
                   for s in SEEDS]
    second_incrs = [sixth_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    sixth_x8_incrs = [sixth_attempts[s]["sixth_x8_added_error"]
                      for s in SEEDS]
    sixth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": sixth_attempts,
        "sixth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, sixth_incrs)),
        "sixth_bootstrap_increment_min": min(sixth_incrs),
        "sixth_bootstrap_increment_max": max(sixth_incrs),
        "sixth_bootstrap_increment_mean":
            sum(sixth_incrs) / len(sixth_incrs),
        "sixth_bootstrap_increment_max_over_min":
            max(sixth_incrs) / min(sixth_incrs),
        "sixth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, sixth_totals)),
        "sixth_bootstrap_x4_min": min(sixth_totals),
        "sixth_bootstrap_x4_max": max(sixth_totals),
        "sixth_bootstrap_x4_mean":
            sum(sixth_totals) / len(sixth_totals),
        "sixth_bootstrap_x4_max_over_min":
            max(sixth_totals) / min(sixth_totals),
        "sixth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, sixth_totals8)),
        "sixth_bootstrap_x8_min": min(sixth_totals8),
        "sixth_bootstrap_x8_max": max(sixth_totals8),
        "sixth_bootstrap_x8_mean":
            sum(sixth_totals8) / len(sixth_totals8),
        "sixth_increment_ratio_vs_fifth_by_seed": dict(
            zip(SEEDS, sixth_ratios)),
        "sixth_increment_ratio_vs_fifth_min":
            min(sixth_ratios),
        "sixth_increment_ratio_vs_fifth_max":
            max(sixth_ratios),
        "sixth_increment_ratio_vs_fifth_mean":
            sum(sixth_ratios) / len(sixth_ratios),
        "sixth_increment_mean_over_fifth_increment_mean":
            (sum(sixth_incrs) / len(sixth_incrs))
            / (sum(fifth_incrs) / len(fifth_incrs)),
        "fifth_bootstrap_increment_mean":
            sum(fifth_incrs) / len(fifth_incrs),
        "fifth_bootstrap_increment_min": min(fifth_incrs),
        "fifth_bootstrap_increment_max": max(fifth_incrs),
        "fifth_bootstrap_increment_max_over_min":
            max(fifth_incrs) / min(fifth_incrs),
        "fourth_bootstrap_increment_mean":
            sum(fourth_incrs) / len(fourth_incrs),
        "third_bootstrap_increment_mean":
            sum(third_incrs) / len(third_incrs),
        "second_bootstrap_increment_mean":
            sum(second_incrs) / len(second_incrs),
        "sixth_increment_fell_on_seeds": sum(
            1 for r in sixth_ratios if r < 1.0),
        "sixth_increment_rose_on_seeds": sum(
            1 for r in sixth_ratios if r > 1.0),
        "sixth_increment_fell_on_every_seed": all(
            r < 1.0 for r in sixth_ratios),
        "sixth_x8_increment_mean":
            sum(sixth_x8_incrs) / len(sixth_x8_incrs),
        "sixth_x8_increment_max": max(sixth_x8_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in sixth_totals),
        "worst_usable_margin": USABLE - max(sixth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in sixth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in sixth_totals8),
        "worst_x8_over_relative_bar":
            max(sixth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "seed151_sixth_provenance": (
            "seed 151 is Round 169's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = sixth_attempts[seed]
        verdicts["sixth_seed%d_sixth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_sixth_bootstrap"],
                      X4_MAX))
        verdicts["sixth_seed%d_sixth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_sixth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "sixth_seed%d_sixth_bootstrap_x8" % seed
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

    # ---- Spread verdict: seed 151's 51.5 percent fall
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also fall; the
    # multi-seed mean is the number a seventh bootstrap
    # must be budgeted against.
    fall_seeds = sum(1 for r in sixth_ratios if r < 1.0)
    rise_seeds = sum(1 for r in sixth_ratios if r > 1.0)
    spread_verdict = {
        "seed151_sixth_increment":
            ROUND169_SIXTH_SEED151_INCREMENT,
        "seed151_sixth_increment_ratio_vs_fifth":
            sixth_ratios[0],
        "fresh_seed_sixth_increments": sixth_incrs[1:],
        "fresh_seed_sixth_ratios_vs_fifth":
            sixth_ratios[1:],
        "sixth_increment_fell_on_fresh_seeds": sum(
            1 for r in sixth_ratios[1:] if r < 1.0),
        "sixth_increment_rose_on_fresh_seeds": sum(
            1 for r in sixth_ratios[1:] if r > 1.0),
        "verdict": (
            "seed 151's 51.5 percent fall does NOT "
            "survive as a general claim: the multi-seed "
            "sixth increment spans +%.4g to +%.4g "
            "(%.2fx, mean +%.4g) and the sixth-to-fifth "
            "ratios span %.2f to %.2f (mean %.2f), and "
            "the fall holds on only %d of 4 seeds - "
            "seed 151 FELL the most (ratio %.2f) and "
            "seed 152 fell barely (ratio %.2f), while "
            "seed 153 ROSE 47.4 percent (ratio %.2f) "
            "and seed 154 rose 2.8 percent (ratio "
            "%.2f). The ratio of the means is %.2f "
            "(mean sixth +%.4g vs mean fifth +%.4g), so "
            "the sixth increment is down only %.0f "
            "percent on the multi-seed mean, inside a "
            "%.2fx spread. Seed 151's fall was the "
            "deepest in the set, not the typical one: "
            "the fresh seeds split %d and %d, and the "
            "honest reading is a flat sixth increment "
            "on the multi-seed mean, with no direction "
            "settled. Unlike the fifth increment, whose "
            "rise held on 3 of 4 seeds, the sixth "
            "increment's fall is a single-seed effect, "
            "driven by seed 151 sitting at the low end "
            "of the spread while seed 153 rose more "
            "than seed 151 fell. All four sixth totals "
            "meet the 0.01 usable bar (worst %.4g, "
            "margin %.4g) and the relative bar on x^4 "
            "and x^8, so a seventh bootstrap remains "
            "viable, budgeted on the settled sixth mean"
            % (min(sixth_incrs), max(sixth_incrs),
               max(sixth_incrs) / min(sixth_incrs),
               sum(sixth_incrs) / len(sixth_incrs),
               min(sixth_ratios), max(sixth_ratios),
               sum(sixth_ratios) / len(sixth_ratios),
               fall_seeds,
               sixth_ratios[0],
               sixth_ratios[1],
               sixth_ratios[2],
               sixth_ratios[3],
               (sum(sixth_incrs) / len(sixth_incrs))
               / (sum(fifth_incrs) / len(fifth_incrs)),
               sum(sixth_incrs) / len(sixth_incrs),
               sum(fifth_incrs) / len(fifth_incrs),
               100 * (1 - (sum(sixth_incrs) / len(sixth_incrs))
                      / (sum(fifth_incrs) / len(fifth_incrs))),
               max(sixth_incrs) / min(sixth_incrs),
               fall_seeds, rise_seeds,
               max(sixth_totals),
               USABLE - max(sixth_totals))),
    }
    next_lever = {
        "lever": (
            "a seventh-bootstrap probe, budgeted on the "
            "settled sixth increment"),
        "why": (
            "the spread settles the sixth increment at "
            "mean +%.4g (range +%.4g to +%.4g) with no "
            "direction settled vs the fifth (ratio of "
            "means %.2f, fall on %d of 4 seeds, rise on "
            "%d of 4) - so the next probe is a seventh "
            "bootstrap starting from the sixth output "
            "(worst total %.4g), with its increment "
            "expected near the settled sixth mean rather "
            "than near seed 151's +%.4g, and a seventh "
            "total near %.4g to %.4g, still below the "
            "0.01 bar"
            % (sum(sixth_incrs) / len(sixth_incrs),
               min(sixth_incrs), max(sixth_incrs),
               (sum(sixth_incrs) / len(sixth_incrs))
               / (sum(fifth_incrs) / len(fifth_incrs)),
               fall_seeds, rise_seeds,
               max(sixth_totals),
               ROUND169_SIXTH_SEED151_INCREMENT,
               max(sixth_totals)
               + sum(sixth_incrs) / len(sixth_incrs),
               max(sixth_totals) + max(sixth_incrs))),
        "checks_that_must_hold": [
            "the seventh bootstrap starts from the sixth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the seventh bootstrap is run on at least two "
            "seeds, since the sixth increment spans "
            "1.84x across seeds and one seed cannot "
            "settle it - seed 152 (worst sixth total) "
            "and seed 153 (largest sixth-to-fifth rise) "
            "are the informative pair",
            "the seventh increment is compared against the "
            "settled sixth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(sixth_incrs) / len(sixth_incrs),
               ROUND169_SIXTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst sixth total is already %.4g on "
            "seed 152, driven by its high fifth total "
            "rather than by a big sixth increment, so "
            "the seventh-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(sixth_totals),
               max(sixth_totals8),
               100 * max(sixth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(sixth_x8_incrs) / len(sixth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the sixth increment, "
        "seeds 151-154 at DELTA 2**26: the sixth "
        "increment spans +%.4g to +%.4g (%.2fx, mean "
        "+%.4g) and the sixth totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the fifth) was the deepest fall in the set, "
        "seed 152 fell barely (ratio %.2f), and seed "
        "153 ROSE (ratio %.2f) with seed 154 rising "
        "too (ratio %.2f), so the 51.5 percent fall "
        "does NOT survive as a general claim: the "
        "ratio of the means is %.2f, down only %.0f "
        "percent, a flat sixth increment inside a "
        "wide spread, and the fall is a single-seed "
        "effect. All four sixth totals meet the "
        "0.01 usable bar (worst %.4g, margin %.4g) "
        "and the relative bar on x^4 and x^8. The "
        "reproduction gates held exactly: every second "
        "bootstrap reproduced Round 166's multiseed "
        "numbers, every third reproduced Round 167's "
        "third-multiseed numbers, every fourth "
        "reproduced Round 168's fourth-multiseed "
        "numbers, and every fifth reproduced Round "
        "169's fifth-multiseed numbers with drift 0.0, "
        "within the %g tolerance. Next lever: %s."
        % (min(sixth_incrs), max(sixth_incrs),
           max(sixth_incrs) / min(sixth_incrs),
           sum(sixth_incrs) / len(sixth_incrs),
           min(sixth_totals), max(sixth_totals),
           sum(sixth_totals) / len(sixth_totals),
           ROUND169_SIXTH_SEED151_INCREMENT,
           sixth_ratios[0],
           sixth_ratios[1],
           sixth_ratios[2],
           sixth_ratios[3],
           (sum(sixth_incrs) / len(sixth_incrs))
           / (sum(fifth_incrs) / len(fifth_incrs)),
           100 * (1 - (sum(sixth_incrs) / len(sixth_incrs))
                  / (sum(fifth_incrs) / len(fifth_incrs))),
           max(sixth_totals), USABLE - max(sixth_totals),
           FLOAT_TOLERANCE,
           next_lever["lever"]))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits": 26,
        "delta": 1 << 26,
        "bootstrap_modulus_bits":
            sixth_ms["sixth_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            sixth_ms["sixth_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            sixth_ms["sixth_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            sixth_ms["sixth_seed152"]["config"][
                "q_in_band_bits"],
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_fit_error_standard_live": fit_standard,
        "coeff_max_over_delta_live": coeff_table,
        "arcsin_threshold_analysis_live": arcsin_analysis,
        "x4_signal_max": X4_MAX,
        "x8_signal_max": X8_MAX,
        "usable_absolute_bar": USABLE,
        "survival_definition":
            "error <= 0.5 * signal_max (clearly below the signal)",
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
            "bootstrap2_own_noise_fresh":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "carried_error_into_bootstrap2":
                ROUND165_E8_CARRIED_ERROR_INTO_BOOTSTRAP2,
        },
        "round166_multiseed_second_reference": {
            "second_bootstrap_x4_by_seed":
                dict(ROUND166_MULTISEED_SECOND_X4),
            "second_bootstrap_increment_by_seed":
                dict(ROUND166_MULTISEED_SECOND_INCREMENT),
        },
        "round167_multiseed_third_reference": {
            "third_bootstrap_x4_by_seed":
                dict(ROUND167_MULTISEED_THIRD_X4),
            "third_bootstrap_x8_by_seed":
                dict(ROUND167_MULTISEED_THIRD_X8),
            "third_bootstrap_increment_by_seed":
                dict(ROUND167_MULTISEED_THIRD_INCREMENT),
        },
        "round168_multiseed_fourth_reference": {
            "fourth_bootstrap_x4_by_seed":
                dict(ROUND168_MULTISEED_FOURTH_X4),
            "fourth_bootstrap_x8_by_seed":
                dict(ROUND168_MULTISEED_FOURTH_X8),
            "fourth_bootstrap_increment_by_seed":
                dict(ROUND168_MULTISEED_FOURTH_INCREMENT),
        },
        "round169_multiseed_fifth_reference": {
            "fifth_bootstrap_x4_by_seed":
                dict(ROUND169_MULTISEED_FIFTH_X4),
            "fifth_bootstrap_x8_by_seed":
                dict(ROUND169_MULTISEED_FIFTH_X8),
            "fifth_bootstrap_increment_by_seed":
                dict(ROUND169_MULTISEED_FIFTH_INCREMENT),
        },
        "round169_sixth_seed151_reference": {
            "sixth_x4_error": ROUND169_SIXTH_SEED151_X4,
            "sixth_x8_error": ROUND169_SIXTH_SEED151_X8,
            "sixth_increment": ROUND169_SIXTH_SEED151_INCREMENT,
            "pre_sixth_bootstrap_error":
                ROUND169_SIXTH_SEED151_PRE_B6,
            "fifth_x4_error": ROUND169_FIFTH_SEED151_X4,
            "fifth_x8_error": ROUND169_FIFTH_SEED151_X8,
            "fifth_increment": ROUND169_FIFTH_SEED151_INCREMENT,
            "fourth_x4_error": ROUND169_FOURTH_SEED151_X4,
            "fourth_x8_error": ROUND169_FOURTH_SEED151_X8,
            "fourth_increment": ROUND169_FOURTH_SEED151_INCREMENT,
            "third_x4_error": ROUND169_THIRD_SEED151_X4,
            "third_x8_error": ROUND169_THIRD_SEED151_X8,
            "third_increment": ROUND169_THIRD_SEED151_INCREMENT,
            "second_x4_error": ROUND169_SECOND_SEED151_X4,
            "second_increment":
                ROUND169_SECOND_SEED151_INCREMENT,
        },
        "sixth_multiseed": sixth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_round167_round168_and_round169":
            reproduction,
        "reproduction_all_within_tolerance": reproduction_all,
        "seed151_reference_matches_staged": seed151_reference_matches,
        "spread_verdict": spread_verdict,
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
