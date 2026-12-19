"""CKKS fifth bootstrap multi-seed spread at DELTA = 2**26
(Round 169, Track A2).

Question: Round 168 measured the fifth bootstrap at
DELTA 2**26 on ONE seed (151): x4 0.00234844,
increment +0.00083500, up 50.6 percent vs the fourth
increment (+0.00055459, ratio 1.506), after the
fourth had risen 135 percent vs the third. Round 168
also settled the fourth-increment multi-seed spread
at seeds 151-154 (+0.00055459, +0.00064984,
+0.00057501, +0.00025378, mean +0.00050831), where
the fourth increment's rise vs the third held on
only 2 of 4 seeds. So it was unknown whether the
fifth increment's rise vs the fourth is systematic
or a single-seed effect. This module spreads the
fifth increment over seeds 152, 153, 154 on the same
chained path Round 168 used (fresh x^4 scaled x4
before its first bootstrap, scaled back, then chained
second, third, fourth and fifth bootstraps, same
DELTA 2**26, same q_in, same EvalMod [-16, 16] /
degree-141, modulus 2**4420, 553 limbs). Seed 151 is
Round 168's staged record, cited as constants.

Results, fifth-bootstrap x^4 totals (fifth increment
in brackets, ratio of fifth to fourth increment after):

- seed 151: 0.00234844 (+0.00083500, ratio 1.51).
- seed 152: 0.00313427 (+0.00076947, ratio 1.18).
- seed 153: 0.00187586 (+0.00033344, ratio 0.58).
- seed 154: 0.00218570 (+0.00058957, ratio 2.32).

The fifth increment spans +0.00033344 to +0.00083500
(2.50x, mean +0.00063187) and the fifth totals
0.00187586 to 0.00313427 (mean 0.00238607). The
fifth-to-fourth ratios span 0.58 to 2.32 (mean 1.40),
and the ratio of the means is 1.24 (mean fifth
+0.00063187 vs mean fourth +0.00050831). The rise
holds on 3 of 4 seeds: only seed 153 FELL (ratio
0.58), and seed 153's fifth increment (+0.00033344)
is the smallest fifth increment in the set, below
seed 151's fourth increment. Unlike the fourth
increment, whose rise held on only 2 of 4 seeds,
the fifth increment's rise vs the fourth DOES
survive as a general claim on the multi-seed mean:
up 24 percent on the ratio of the means, with the
rise holding on 3 of 4 seeds and the one fall
(seed 153) still leaving a fifth total (0.00187586)
far below both bars. But the spread is wide (2.50x
on the increment, ratios 0.58 to 2.32), so the
honest reading is a modest systematic rise, not a
sharp one: the fifth increment is higher than the
fourth on the multi-seed mean, while the per-seed
noise is as large as the trend. Seed 151's 50.6
percent rise was near the high end of the spread
but not an outlier: seed 154 rose more (ratio 2.32)
and seed 152 rose nearly as much (ratio 1.18).

All four fifth totals meet the 0.01 usable bar
(worst 0.00313427, margin 0.00686573) and the
relative bar on x^4 and on x^8 (worst x^8
0.00039364, 20.2 percent of its relative bar), so a
sixth bootstrap remains viable - but it must be
budgeted against the settled fifth increment (mean
+0.00063187, high end +0.00083500), not against
seed 151's +0.00083500 alone, and the worst fifth
total (seed 152, 0.00313427) is driven by its high
fourth total, not by a big fifth increment.

Staged numbers. One bootstrap takes ~53-113 s at
these moduli, so the 18 bootstraps below took
1369.6 s live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the
staged script ``run_staged.py`` (Round 169
workspace, ckks_fifth_multiseed/), whose output
``ckks_fifth_bootstrap_multiseed_staged.json`` also
ships with this module, and
``ckks_fifth_bootstrap_multiseed_demo()`` loads that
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
numbers exactly (drift 0.0), and the fourth
reproduces Round 168's fourth-multiseed numbers
exactly (drift 0.0) - the fail-fast gates that say
the machinery did not drift before the fifth
bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the fifth
increment moves 2.50x across seeds and the fourth
2.56x, so any single-seed rise or fall inside those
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
# staged driver (Round 169 workspace,
# ckks_fifth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_fifth_bootstrap_multiseed_staged.json")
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
# Round 168 fifth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND168_FIFTH_SEED151_X4 = 0.0023484421496727838
ROUND168_FIFTH_SEED151_X8 = 0.00029098243670035336
ROUND168_FIFTH_SEED151_INCREMENT = 0.0008349992806427778
ROUND168_FIFTH_SEED151_PRE_B5 = 0.001513442869030006
ROUND168_FOURTH_SEED151_X4 = 0.0015134628519931582
ROUND168_FOURTH_SEED151_X8 = 0.00018834233630248722
ROUND168_FOURTH_SEED151_INCREMENT = 0.0005545878052543162
ROUND168_FOURTH_SEED151_PRE_B4 = 0.0009588750467388421
ROUND167_THIRD_SEED151_X4 = 0.0009590419498019656
ROUND167_THIRD_SEED151_X8 = 0.00011948460124220867
ROUND167_THIRD_SEED151_INCREMENT = 0.00023599748701568326
ROUND167_THIRD_SEED151_PRE_B3 = 0.0007230444627862823
ROUND167_SECOND_SEED151_X4 = 0.0007231562235647124
ROUND167_SECOND_SEED151_INCREMENT = 0.0005717067549115826
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
FIFTH_KEYS = (
    "fifth_seed152",
    "fifth_seed153",
    "fifth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 18


def ckks_fifth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 169 workspace, "
            "ckks_fifth_multiseed/) - one bootstrap takes "
            "~53-113 s at these moduli, so the 18 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("fifth_multiseed", {}).keys())
            != sorted(FIFTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 18 bootstraps, fifth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("fifth_multiseed", {}).keys())))
    for key in FIFTH_KEYS:
        rec = staged["fifth_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec
                or "fourth_bootstrap" not in rec
                or "fifth_bootstrap" not in rec):
            raise RuntimeError(
                "staged fifth multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth / fifth "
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

    fifth_ms = staged["fifth_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's
    # multiseed numbers exactly, the third must match
    # Round 167's third-multiseed numbers exactly,
    # and the fourth must match Round 168's
    # fourth-multiseed numbers exactly (same seed,
    # same config, same RNG order through the fourth
    # bootstrap). The comparison uses an absolute
    # tolerance of 1e-9, never exact equality:
    # computed floats can differ by ~1 ULP across
    # Python versions (3.12 Neumaier summation vs
    # 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is
    # what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the fifth-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = fifth_ms["fifth_seed%d" % seed]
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
        }
    reproduction_all = all(
        reproduction[s][
            "reproduces_round166_second_within_tolerance"]
        and reproduction[s][
            "reproduces_round167_third_within_tolerance"]
        and reproduction[s][
            "reproduces_round168_fourth_within_tolerance"]
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round168_fifth_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "fifth_x4_error", -1.0)
            - ROUND168_FIFTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "fifth_increment", -1.0)
            - ROUND168_FIFTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "fourth_x4_error", -1.0)
            - ROUND168_FOURTH_SEED151_X4) <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "fifth multiseed second, third or fourth "
            "bootstraps drifted from the Round 166 / "
            "Round 167 / Round 168 records by more than "
            "%g, or the staged seed-151 reference does "
            "not match: %r; the machinery changed, do "
            "not trust the fifth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Fifth-increment spread, seeds 151-154.
    # Seed 151 is Round 168's staged record; seeds
    # 152-154 were measured in this round.
    fifth_attempts = {
        151: {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND167_SECOND_SEED151_X4
                - ROUND167_SECOND_SEED151_INCREMENT,
            "x4_error_after_second_bootstrap":
                ROUND167_SECOND_SEED151_X4,
            "second_bootstrap_added_error":
                ROUND167_SECOND_SEED151_INCREMENT,
            "x4_error_before_third_bootstrap":
                ROUND167_THIRD_SEED151_PRE_B3,
            "x4_error_after_third_bootstrap":
                ROUND167_THIRD_SEED151_X4,
            "x8_error_after_third_bootstrap":
                ROUND167_THIRD_SEED151_X8,
            "third_bootstrap_added_error":
                ROUND167_THIRD_SEED151_INCREMENT,
            "x4_error_before_fourth_bootstrap":
                ROUND168_FOURTH_SEED151_PRE_B4,
            "x4_error_after_fourth_bootstrap":
                ROUND168_FOURTH_SEED151_X4,
            "x8_error_after_fourth_bootstrap":
                ROUND168_FOURTH_SEED151_X8,
            "fourth_bootstrap_added_error":
                ROUND168_FOURTH_SEED151_INCREMENT,
            "x4_error_before_fifth_bootstrap":
                ROUND168_FIFTH_SEED151_PRE_B5,
            "x4_error_after_fifth_bootstrap":
                ROUND168_FIFTH_SEED151_X4,
            "x8_error_after_fifth_bootstrap":
                ROUND168_FIFTH_SEED151_X8,
            "fifth_bootstrap_added_error":
                ROUND168_FIFTH_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = fifth_ms["fifth_seed%d" % seed]
        fifth_attempts[seed] = {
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
        }
    for seed in SEEDS:
        att = fifth_attempts[seed]
        att["fifth_increment_ratio_vs_fourth_increment"] = (
            att["fifth_bootstrap_added_error"]
            / att["fourth_bootstrap_added_error"])
        att["fifth_increment_ratio_vs_third_increment"] = (
            att["fifth_bootstrap_added_error"]
            / att["third_bootstrap_added_error"])
        att["fifth_total_ratio_vs_fourth_total"] = (
            att["x4_error_after_fifth_bootstrap"]
            / att["x4_error_after_fourth_bootstrap"])
        att["fifth_increment_rose_vs_fourth_increment"] = (
            att["fifth_bootstrap_added_error"]
            > att["fourth_bootstrap_added_error"])
        att["carried_error_share_of_fifth_total"] = (
            att["x4_error_before_fifth_bootstrap"]
            / att["x4_error_after_fifth_bootstrap"])
        att["fifth_x8_added_error"] = (
            att["x8_error_after_fifth_bootstrap"]
            - att["x8_error_after_fourth_bootstrap"])
    fifth_incrs = [fifth_attempts[s]["fifth_bootstrap_added_error"]
                   for s in SEEDS]
    fifth_totals = [fifth_attempts[s]["x4_error_after_fifth_bootstrap"]
                    for s in SEEDS]
    fifth_totals8 = [fifth_attempts[s]["x8_error_after_fifth_bootstrap"]
                     for s in SEEDS]
    fifth_ratios = [fifth_attempts[s][
        "fifth_increment_ratio_vs_fourth_increment"]
        for s in SEEDS]
    fourth_incrs = [fifth_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [fifth_attempts[s]["third_bootstrap_added_error"]
                   for s in SEEDS]
    second_incrs = [fifth_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    fifth_x8_incrs = [fifth_attempts[s]["fifth_x8_added_error"]
                      for s in SEEDS]
    fifth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": fifth_attempts,
        "fifth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fifth_incrs)),
        "fifth_bootstrap_increment_min": min(fifth_incrs),
        "fifth_bootstrap_increment_max": max(fifth_incrs),
        "fifth_bootstrap_increment_mean":
            sum(fifth_incrs) / len(fifth_incrs),
        "fifth_bootstrap_increment_max_over_min":
            max(fifth_incrs) / min(fifth_incrs),
        "fifth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fifth_totals)),
        "fifth_bootstrap_x4_min": min(fifth_totals),
        "fifth_bootstrap_x4_max": max(fifth_totals),
        "fifth_bootstrap_x4_mean":
            sum(fifth_totals) / len(fifth_totals),
        "fifth_bootstrap_x4_max_over_min":
            max(fifth_totals) / min(fifth_totals),
        "fifth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, fifth_totals8)),
        "fifth_bootstrap_x8_min": min(fifth_totals8),
        "fifth_bootstrap_x8_max": max(fifth_totals8),
        "fifth_bootstrap_x8_mean":
            sum(fifth_totals8) / len(fifth_totals8),
        "fifth_increment_ratio_vs_fourth_by_seed": dict(
            zip(SEEDS, fifth_ratios)),
        "fifth_increment_ratio_vs_fourth_min":
            min(fifth_ratios),
        "fifth_increment_ratio_vs_fourth_max":
            max(fifth_ratios),
        "fifth_increment_ratio_vs_fourth_mean":
            sum(fifth_ratios) / len(fifth_ratios),
        "fifth_increment_mean_over_fourth_increment_mean":
            (sum(fifth_incrs) / len(fifth_incrs))
            / (sum(fourth_incrs) / len(fourth_incrs)),
        "fourth_bootstrap_increment_mean":
            sum(fourth_incrs) / len(fourth_incrs),
        "fourth_bootstrap_increment_min": min(fourth_incrs),
        "fourth_bootstrap_increment_max": max(fourth_incrs),
        "fourth_bootstrap_increment_max_over_min":
            max(fourth_incrs) / min(fourth_incrs),
        "third_bootstrap_increment_mean":
            sum(third_incrs) / len(third_incrs),
        "second_bootstrap_increment_mean":
            sum(second_incrs) / len(second_incrs),
        "fifth_increment_rose_on_seeds": sum(
            1 for r in fifth_ratios if r > 1.0),
        "fifth_increment_fell_on_seeds": sum(
            1 for r in fifth_ratios if r < 1.0),
        "fifth_increment_rose_on_every_seed": all(
            r > 1.0 for r in fifth_ratios),
        "fifth_x8_increment_mean":
            sum(fifth_x8_incrs) / len(fifth_x8_incrs),
        "fifth_x8_increment_max": max(fifth_x8_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in fifth_totals),
        "worst_usable_margin": USABLE - max(fifth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in fifth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in fifth_totals8),
        "worst_x8_over_relative_bar":
            max(fifth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "seed151_fifth_provenance": (
            "seed 151 is Round 168's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = fifth_attempts[seed]
        verdicts["fifth_seed%d_fifth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_fifth_bootstrap"],
                      X4_MAX))
        verdicts["fifth_seed%d_fifth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_fifth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "fifth_seed%d_fifth_bootstrap_x8" % seed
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

    # ---- Spread verdict: seed 151's 50.6 percent rise
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also rise; the
    # multi-seed mean is the number a sixth bootstrap
    # must be budgeted against.
    rise_seeds = sum(1 for r in fifth_ratios if r > 1.0)
    spread_verdict = {
        "seed151_fifth_increment":
            ROUND168_FIFTH_SEED151_INCREMENT,
        "seed151_fifth_increment_ratio_vs_fourth":
            fifth_ratios[0],
        "fresh_seed_fifth_increments": fifth_incrs[1:],
        "fresh_seed_fifth_ratios_vs_fourth":
            fifth_ratios[1:],
        "fifth_increment_rose_on_fresh_seeds": sum(
            1 for r in fifth_ratios[1:] if r > 1.0),
        "verdict": (
            "seed 151's 50.6 percent rise DOES survive "
            "as a general claim on the multi-seed mean, "
            "in the modest sense: the multi-seed fifth "
            "increment spans +%.4g to +%.4g (%.2fx, mean "
            "+%.4g) and the fifth-to-fourth ratios span "
            "%.2f to %.2f (mean %.2f), and the rise holds "
            "on %d of 4 seeds - only seed 153 FELL "
            "(ratio %.2f), with the smallest fifth "
            "increment (+%.4g), below seed 151's fourth "
            "increment. The ratio of the means is %.2f "
            "(mean fifth +%.4g vs mean fourth +%.4g), so "
            "the fifth increment is up %.0f percent on "
            "the multi-seed mean, inside a %.2fx spread. "
            "Seed 151's rise was near the high end of "
            "the spread but not an outlier: seed 154 "
            "rose more (ratio %.2f) and seed 152 rose "
            "nearly as much (ratio %.2f). Unlike the "
            "fourth increment, whose rise held on only 2 "
            "of 4 seeds, the fifth increment's rise is "
            "systematic enough to budget on, but the "
            "spread is wide, so the honest reading is a "
            "modest systematic rise, not a sharp one. "
            "All four fifth totals meet the 0.01 usable "
            "bar (worst %.4g, margin %.4g) and the "
            "relative bar on x^4 and x^8, so a sixth "
            "bootstrap remains viable, budgeted on the "
            "settled fifth mean"
            % (min(fifth_incrs), max(fifth_incrs),
               max(fifth_incrs) / min(fifth_incrs),
               sum(fifth_incrs) / len(fifth_incrs),
               min(fifth_ratios), max(fifth_ratios),
               sum(fifth_ratios) / len(fifth_ratios),
               rise_seeds,
               fifth_ratios[2],
               min(fifth_incrs),
               (sum(fifth_incrs) / len(fifth_incrs))
               / (sum(fourth_incrs) / len(fourth_incrs)),
               sum(fifth_incrs) / len(fifth_incrs),
               sum(fourth_incrs) / len(fourth_incrs),
               100 * ((sum(fifth_incrs) / len(fifth_incrs))
                      / (sum(fourth_incrs) / len(fourth_incrs))
                      - 1),
               max(fifth_incrs) / min(fifth_incrs),
               fifth_ratios[3],
               fifth_ratios[1],
               max(fifth_totals),
               USABLE - max(fifth_totals))),
    }
    next_lever = {
        "lever": (
            "a sixth-bootstrap probe, budgeted on the "
            "settled fifth increment"),
        "why": (
            "the spread settles the fifth increment at "
            "mean +%.4g (range +%.4g to +%.4g) with a "
            "modest systematic rise vs the fourth (ratio "
            "of means %.2f, rise on %d of 4 seeds) - so "
            "the next probe is a sixth bootstrap starting "
            "from the fifth output (worst total %.4g), "
            "with its increment expected near the "
            "settled fifth mean rather than near seed "
            "151's +%.4g, and a sixth total near %.4g to "
            "%.4g, still below the 0.01 bar"
            % (sum(fifth_incrs) / len(fifth_incrs),
               min(fifth_incrs), max(fifth_incrs),
               (sum(fifth_incrs) / len(fifth_incrs))
               / (sum(fourth_incrs) / len(fourth_incrs)),
               rise_seeds,
               max(fifth_totals),
               ROUND168_FIFTH_SEED151_INCREMENT,
               max(fifth_totals)
               + sum(fifth_incrs) / len(fifth_incrs),
               max(fifth_totals) + max(fifth_incrs))),
        "checks_that_must_hold": [
            "the sixth bootstrap starts from the fifth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the sixth bootstrap is run on at least two "
            "seeds, since the fifth increment spans "
            "2.50x across seeds and one seed cannot "
            "settle it - seed 152 (worst fifth total) "
            "and seed 153 (smallest fifth increment) "
            "are the informative pair",
            "the sixth increment is compared against the "
            "settled fifth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(fifth_incrs) / len(fifth_incrs),
               ROUND168_FIFTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst fifth total is already %.4g on "
            "seed 152, driven by its high fourth total "
            "rather than by a big fifth increment, so "
            "the sixth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(fifth_totals),
               max(fifth_totals8),
               100 * max(fifth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(fifth_x8_incrs) / len(fifth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the fifth increment, "
        "seeds 151-154 at DELTA 2**26: the fifth "
        "increment spans +%.4g to +%.4g (%.2fx, mean "
        "+%.4g) and the fifth totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the fourth) was near the high end, seed 154 "
        "rose more (ratio %.2f) and seed 152 nearly as "
        "much (ratio %.2f), and only seed 153 FELL "
        "(ratio %.2f), so the 50.6 percent rise DOES "
        "survive as a general claim on the multi-seed "
        "mean: the ratio of the means is %.2f, up %.0f "
        "percent, a modest systematic rise inside a "
        "wide spread. All four fifth totals meet the "
        "0.01 usable bar (worst %.4g, margin %.4g) "
        "and the relative bar on x^4 and x^8. The "
        "reproduction gates held exactly: every second "
        "bootstrap reproduced Round 166's multiseed "
        "numbers, every third reproduced Round 167's "
        "third-multiseed numbers, and every fourth "
        "reproduced Round 168's fourth-multiseed "
        "numbers with drift 0.0, within the %g "
        "tolerance. Next lever: %s."
        % (min(fifth_incrs), max(fifth_incrs),
           max(fifth_incrs) / min(fifth_incrs),
           sum(fifth_incrs) / len(fifth_incrs),
           min(fifth_totals), max(fifth_totals),
           sum(fifth_totals) / len(fifth_totals),
           ROUND168_FIFTH_SEED151_INCREMENT,
           fifth_ratios[0],
           fifth_ratios[3], fifth_ratios[1],
           fifth_ratios[2],
           (sum(fifth_incrs) / len(fifth_incrs))
           / (sum(fourth_incrs) / len(fourth_incrs)),
           100 * ((sum(fifth_incrs) / len(fifth_incrs))
                  / (sum(fourth_incrs) / len(fourth_incrs))
                  - 1),
           max(fifth_totals), USABLE - max(fifth_totals),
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
            fifth_ms["fifth_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            fifth_ms["fifth_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            fifth_ms["fifth_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            fifth_ms["fifth_seed152"]["config"][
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
        "round168_fifth_seed151_reference": {
            "fifth_x4_error": ROUND168_FIFTH_SEED151_X4,
            "fifth_x8_error": ROUND168_FIFTH_SEED151_X8,
            "fifth_increment": ROUND168_FIFTH_SEED151_INCREMENT,
            "pre_fifth_bootstrap_error":
                ROUND168_FIFTH_SEED151_PRE_B5,
            "fourth_x4_error": ROUND168_FOURTH_SEED151_X4,
            "fourth_x8_error": ROUND168_FOURTH_SEED151_X8,
            "fourth_increment": ROUND168_FOURTH_SEED151_INCREMENT,
            "third_x4_error": ROUND167_THIRD_SEED151_X4,
            "third_x8_error": ROUND167_THIRD_SEED151_X8,
            "third_increment": ROUND167_THIRD_SEED151_INCREMENT,
            "second_x4_error": ROUND167_SECOND_SEED151_X4,
            "second_increment":
                ROUND167_SECOND_SEED151_INCREMENT,
        },
        "fifth_multiseed": fifth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_round167_and_round168":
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
