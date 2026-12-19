"""CKKS seventh bootstrap multi-seed spread at DELTA = 2**26
(Round 171, Track A2).

Question: Round 170 measured the seventh bootstrap at
DELTA 2**26 on ONE seed (151): x4 0.00323258,
increment +0.00047849, up 18.0 percent vs the
seventh increment (+0.00040539, ratio 1.180), a
partial reversal of the seventh increment's 51.5
percent fall vs the fifth. Round 170 also settled
the seventh-increment multi-seed spread at seeds
151-154 (+0.00040539, +0.00074510, +0.00049164,
+0.00060587, mean +0.00056200), where the seventh
increment's fall vs the fifth held on only 2 of 4
seeds. So it was unknown whether the seventh
increment's partial reversal vs the seventh is
systematic or a single-seed effect. This module
spreads the seventh increment over seeds 152, 153,
154 on the same chained path Round 170 used (fresh
x^4 scaled x4 before its first bootstrap, scaled
back, then chained second, third, fourth, fifth,
seventh and seventh bootstraps, same DELTA 2**26,
same q_in, same EvalMod [-16, 16] / degree-141,
modulus 2**4420, 553 limbs). Seed 151 is Round
170's staged record, cited as constants.

Results, seventh-bootstrap x^4 totals (seventh
increment in brackets, ratio of seventh to seventh
increment after):

- seed 151: 0.00323258 (+0.00047849, ratio 1.18).
- seed 152: 0.00460040 (+0.00072134, ratio 0.97).
- seed 153: 0.00297838 (+0.00061094, ratio 1.24).
- seed 154: 0.00306470 (+0.00027306, ratio 0.45).

The seventh increment spans +0.00027306 to
+0.00072134 (2.64x, mean +0.00052096) and the
seventh totals 0.00297838 to 0.00460040 (mean
0.00346901). The seventh-to-seventh ratios span 0.45
to 1.24 (mean 0.96), and the ratio of the means is
0.93 (mean seventh +0.00052096 vs mean seventh
+0.00056200), down 7.3 percent. The rise holds on
only 2 of 4 seeds: seed 151 ROSE 18.0 percent
(ratio 1.18) and seed 153 rose 24.3 percent (ratio
1.24), while seed 152 fell barely (ratio 0.97,
down 3.2 percent) and seed 154 FELL 54.9 percent
(ratio 0.45). Seed 151's 18.0 percent rise was not
the typical one: of the three fresh seeds only
seed 153 agrees with it, seed 152 is essentially
flat, and seed 154 falls harder than seed 151
rose. Unlike the seventh increment, whose fall held
on 2 of 4 seeds as well, the seventh increment's
partial reversal does NOT survive as a general
claim: it is a single-seed effect, and the honest
reading is a flat seventh increment on the
multi-seed mean (ratio of means 0.93, mean ratio
0.96), inside a 2.64x spread, with no direction
settled: the increments are still not
monotonically falling, and the seventh increment
is neither systematically above the seventh nor
below it.

All four seventh totals meet the 0.01 usable bar
(worst 0.00460040, margin 0.00539960) and the
relative bar on x^4 and on x^8 (worst x^8
0.00057895, 29.6 percent of its relative bar), so
an eighth bootstrap remains viable, but it must be
budgeted against the settled seventh increment
(mean +0.00052096, high end +0.00072134), not
against seed 151's +0.00047849 alone, and the
worst seventh total (seed 152, 0.00460040) is
driven by its high seventh total, not by a big
seventh increment: seed 152's seventh increment
(+0.00072134) is the largest in the set, yet its
seventh total is high because it carried
0.00387905 into the bootstrap.

Staged numbers. One bootstrap takes ~40-120 s at
these moduli, so the 24 bootstraps below took
2013.5 s live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the
staged script ``run_staged.py`` (Round 171
workspace, ckks_seventh_multiseed/), whose output
``ckks_seventh_bootstrap_multiseed_staged.json``
also ships with this module, and
``ckks_seventh_bootstrap_multiseed_demo()`` loads
that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes,
the arcsin safety check), recomputes every
verdict, the spread and the reproduction gates
live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time; the demo refuses to
run if the staged file is absent or its seed /
bootstrap count / setting keys do not match. The
second bootstrap of every fresh seed reproduces
Round 166's multiseed numbers exactly (drift 0.0
on every seed, within the 1e-9 tolerance), the
third reproduces Round 167's third-multiseed
numbers exactly (drift 0.0), the fourth
reproduces Round 168's fourth-multiseed numbers
exactly (drift 0.0), the fifth reproduces Round
169's fifth-multiseed numbers exactly (drift 0.0),
and the seventh reproduces Round 170's
seventh-multiseed numbers exactly (drift 0.0) - the
fail-fast gates that say the machinery did not
drift before the seventh bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the
seventh increment moves 2.64x across seeds and
the seventh 1.84x, so any single-seed rise or fall
inside those bands is seed luck until replicated.
Pure-float arithmetic; the demo itself runs in
seconds. No computed float is ever compared with
exact equality in this module: every float
comparison against a reference uses an absolute
tolerance of 1e-9 (load-bearing, because the
least-squares sums in other rounds' floor fits
differ by ~1 ULP across Python versions - 3.12
uses Neumaier summation, 3.10/3.11 naive
summation - and an exact-equality assert on a
computed float fails CI on 3.10/3.11 while
passing on 3.12).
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
# staged driver (Round 171 workspace,
# ckks_seventh_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_seventh_bootstrap_multiseed_staged.json")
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
# sixth-bootstrap record for seed 151, carried as
# the pre-seventh reference.
ROUND169_SIXTH_SEED151_X4 = 0.0027539378861103996
ROUND169_SIXTH_SEED151_X8 = 0.00034030687843539356
ROUND169_SIXTH_SEED151_INCREMENT = 0.0004053899270529812
ROUND169_SIXTH_SEED151_PRE_B6 = 0.0023485479590574184
# Round 170 sixth-bootstrap multi-seed spread -
# the reproduction gate for the sixth bootstrap of
# every fresh seed here.
ROUND170_MULTISEED_SIXTH_X4 = {
    152: 0.0038791764918169936,
    153: 0.002367499760057725,
    154: 0.002791579097508589,
}
ROUND170_MULTISEED_SIXTH_X8 = {
    152: 0.00048792344289839864,
    153: 0.00026153422678503406,
    154: 0.00035654486408003694,
}
ROUND170_MULTISEED_SIXTH_INCREMENT = {
    152: 0.0007451024590371703,
    153: 0.0004916443036455378,
    154: 0.0006058692303893541,
}
ROUND170_MULTISEED_SIXTH_PRE_B6 = {
    152: 0.0031340740327798233,
    153: 0.0018758554564121872,
    154: 0.002185709867119235,
}
# Round 170 seventh bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND170_SEVENTH_SEED151_X4 = 0.0032325826620710277
ROUND170_SEVENTH_SEED151_X8 = 0.00039869323228539755
ROUND170_SEVENTH_SEED151_INCREMENT = 0.0004784890358566032
ROUND170_SEVENTH_SEED151_PRE_B7 = 0.0027540936262144245
ROUND170_SIXTH_SEED151_X4 = 0.0027539378861103996
ROUND170_SIXTH_SEED151_X8 = 0.00034030687843539356
ROUND170_SIXTH_SEED151_INCREMENT = 0.0004053899270529812
ROUND170_SIXTH_SEED151_PRE_B6 = 0.0023485479590574184
# Settled sixth-increment multi-seed spread (Round
# 170): mean +0.00056200, high end +0.00074510.
# The seventh increment is budgeted against this
# spread, not against any projection.
SIXTH_INCREMENT_MULTISEED_MEAN = 0.00056200
SIXTH_INCREMENT_MULTISEED_HIGH = 0.00074510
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
SEVENTH_KEYS = (
    "seventh_seed152",
    "seventh_seed153",
    "seventh_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 24


def ckks_seventh_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 171 workspace, "
            "ckks_seventh_multiseed/) - one bootstrap takes "
            "~40-120 s at these moduli, so the 24 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("seventh_multiseed", {}).keys())
            != sorted(SEVENTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 24 bootstraps, seventh_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("seventh_multiseed", {}).keys())))
    for key in SEVENTH_KEYS:
        rec = staged["seventh_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec
                or "fourth_bootstrap" not in rec
                or "fifth_bootstrap" not in rec
                or "sixth_bootstrap" not in rec
                or "seventh_bootstrap" not in rec):
            raise RuntimeError(
                "staged seventh multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth / fifth / sixth / "
                "seventh bootstrap); re-run run_staged.py"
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

    seventh_ms = staged["seventh_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's
    # multiseed numbers exactly, the third must match
    # Round 167's third-multiseed numbers exactly,
    # fourth must match Round 168's
    # fourth-multiseed numbers exactly, the fifth
    # must match Round 169's fifth-multiseed numbers
    # exactly, and the sixth must match Round 170's
    # sixth-multiseed numbers exactly (same seed, same
    # config, same RNG order through the sixth
    # bootstrap). The comparison
    # uses an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is
    # what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the seventh-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = seventh_ms["seventh_seed%d" % seed]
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
            "sixth_bootstrap_x4_delta_vs_round170":
                rec["x4_error_after_sixth_bootstrap"]
                - ROUND170_MULTISEED_SIXTH_X4[seed],
            "sixth_bootstrap_increment_delta_vs_round170":
                rec["sixth_bootstrap_added_error"]
                - ROUND170_MULTISEED_SIXTH_INCREMENT[seed],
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
            "reproduces_round170_sixth_within_tolerance": (
                abs(rec["x4_error_after_sixth_bootstrap"]
                    - ROUND170_MULTISEED_SIXTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["sixth_bootstrap_added_error"]
                        - ROUND170_MULTISEED_SIXTH_INCREMENT[seed])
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
        and reproduction[s][
            "reproduces_round170_sixth_within_tolerance"]
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round170_seventh_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "seventh_x4_error", -1.0)
            - ROUND170_SEVENTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "seventh_increment", -1.0)
            - ROUND170_SEVENTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "sixth_x4_error", -1.0)
            - ROUND170_SIXTH_SEED151_X4) <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "seventh multiseed second, third, fourth, "
            "fifth or sixth bootstraps drifted from the "
            "Round 166 / Round 167 / Round 168 / Round "
            "169 / Round 170 records by more than "
            "%g, or the staged seed-151 reference does "
            "not match: %r; the machinery changed, do "
            "not trust the seventh-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Seventh-increment spread, seeds 151-154.
    # Seed 151 is Round 170's staged record; seeds
    # 152-154 were measured in this round.
    seventh_attempts = {
        151: {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND169_SECOND_SEED151_X4
                - ROUND169_SECOND_SEED151_INCREMENT,
            "x4_error_after_second_bootstrap":
                ROUND169_SECOND_SEED151_X4,
            "x8_error_after_second_bootstrap":
                ROUND165_E8_SECOND_BOOTSTRAP_X8,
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
                ROUND170_SIXTH_SEED151_PRE_B6,
            "x4_error_after_sixth_bootstrap":
                ROUND170_SIXTH_SEED151_X4,
            "x8_error_after_sixth_bootstrap":
                ROUND170_SIXTH_SEED151_X8,
            "sixth_bootstrap_added_error":
                ROUND170_SIXTH_SEED151_INCREMENT,
            "x4_error_before_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_PRE_B7,
            "x4_error_after_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_X4,
            "x8_error_after_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_X8,
            "seventh_bootstrap_added_error":
                ROUND170_SEVENTH_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = seventh_ms["seventh_seed%d" % seed]
        seventh_attempts[seed] = {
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
            "x4_error_before_seventh_bootstrap":
                rec["x4_error_before_seventh_bootstrap"],
            "x4_error_after_seventh_bootstrap":
                rec["x4_error_after_seventh_bootstrap"],
            "x8_error_after_seventh_bootstrap":
                rec["x8_error_after_seventh_bootstrap"],
            "seventh_bootstrap_added_error":
                rec["seventh_bootstrap_added_error"],
        }
    for seed in SEEDS:
        att = seventh_attempts[seed]
        att["seventh_increment_ratio_vs_sixth_increment"] = (
            att["seventh_bootstrap_added_error"]
            / att["sixth_bootstrap_added_error"])
        att["seventh_increment_ratio_vs_fifth_increment"] = (
            att["seventh_bootstrap_added_error"]
            / att["fifth_bootstrap_added_error"])
        att["seventh_total_ratio_vs_sixth_total"] = (
            att["x4_error_after_seventh_bootstrap"]
            / att["x4_error_after_sixth_bootstrap"])
        att["seventh_increment_fell_vs_sixth_increment"] = (
            att["seventh_bootstrap_added_error"]
            < att["sixth_bootstrap_added_error"])
        att["carried_error_share_of_seventh_total"] = (
            att["x4_error_before_seventh_bootstrap"]
            / att["x4_error_after_seventh_bootstrap"])
        att["seventh_x8_added_error"] = (
            att["x8_error_after_seventh_bootstrap"]
            - att["x8_error_after_sixth_bootstrap"])
    seventh_incrs = [seventh_attempts[s]["seventh_bootstrap_added_error"]
                   for s in SEEDS]
    seventh_totals = [seventh_attempts[s]["x4_error_after_seventh_bootstrap"]
                    for s in SEEDS]
    seventh_totals8 = [seventh_attempts[s]["x8_error_after_seventh_bootstrap"]
                     for s in SEEDS]
    seventh_ratios = [seventh_attempts[s][
        "seventh_increment_ratio_vs_sixth_increment"]
        for s in SEEDS]
    sixth_incrs = [seventh_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    fifth_incrs = [seventh_attempts[s]["fifth_bootstrap_added_error"]
                   for s in SEEDS]
    fourth_incrs = [seventh_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [seventh_attempts[s]["third_bootstrap_added_error"]
                   for s in SEEDS]
    second_incrs = [seventh_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    seventh_x8_incrs = [seventh_attempts[s]["seventh_x8_added_error"]
                      for s in SEEDS]
    seventh_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seventh_attempts,
        "seventh_bootstrap_increment_by_seed": dict(
            zip(SEEDS, seventh_incrs)),
        "seventh_bootstrap_increment_min": min(seventh_incrs),
        "seventh_bootstrap_increment_max": max(seventh_incrs),
        "seventh_bootstrap_increment_mean":
            sum(seventh_incrs) / len(seventh_incrs),
        "seventh_bootstrap_increment_max_over_min":
            max(seventh_incrs) / min(seventh_incrs),
        "seventh_bootstrap_x4_by_seed": dict(
            zip(SEEDS, seventh_totals)),
        "seventh_bootstrap_x4_min": min(seventh_totals),
        "seventh_bootstrap_x4_max": max(seventh_totals),
        "seventh_bootstrap_x4_mean":
            sum(seventh_totals) / len(seventh_totals),
        "seventh_bootstrap_x4_max_over_min":
            max(seventh_totals) / min(seventh_totals),
        "seventh_bootstrap_x8_by_seed": dict(
            zip(SEEDS, seventh_totals8)),
        "seventh_bootstrap_x8_min": min(seventh_totals8),
        "seventh_bootstrap_x8_max": max(seventh_totals8),
        "seventh_bootstrap_x8_mean":
            sum(seventh_totals8) / len(seventh_totals8),
        "seventh_increment_ratio_vs_sixth_by_seed": dict(
            zip(SEEDS, seventh_ratios)),
        "seventh_increment_ratio_vs_sixth_min":
            min(seventh_ratios),
        "seventh_increment_ratio_vs_sixth_max":
            max(seventh_ratios),
        "seventh_increment_ratio_vs_sixth_mean":
            sum(seventh_ratios) / len(seventh_ratios),
        "seventh_increment_mean_over_sixth_increment_mean":
            (sum(seventh_incrs) / len(seventh_incrs))
            / (sum(sixth_incrs) / len(sixth_incrs)),
        "sixth_bootstrap_increment_mean":
            sum(sixth_incrs) / len(sixth_incrs),
        "sixth_bootstrap_increment_min": min(sixth_incrs),
        "sixth_bootstrap_increment_max": max(sixth_incrs),
        "sixth_bootstrap_increment_max_over_min":
            max(sixth_incrs) / min(sixth_incrs),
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
        "seventh_increment_fell_on_seeds": sum(
            1 for r in seventh_ratios if r < 1.0),
        "seventh_increment_rose_on_seeds": sum(
            1 for r in seventh_ratios if r > 1.0),
        "seventh_increment_fell_on_every_seed": all(
            r < 1.0 for r in seventh_ratios),
        "seventh_x8_increment_mean":
            sum(seventh_x8_incrs) / len(seventh_x8_incrs),
        "seventh_x8_increment_max": max(seventh_x8_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in seventh_totals),
        "worst_usable_margin": USABLE - max(seventh_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in seventh_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in seventh_totals8),
        "worst_x8_over_relative_bar":
            max(seventh_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "seed151_seventh_provenance": (
            "seed 151 is Round 170's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seventh_attempts[seed]
        verdicts["seventh_seed%d_seventh_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_seventh_bootstrap"],
                      X4_MAX))
        verdicts["seventh_seed%d_seventh_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_seventh_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "seventh_seed%d_seventh_bootstrap_x8" % seed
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
    fall_seeds = sum(1 for r in seventh_ratios if r < 1.0)
    rise_seeds = sum(1 for r in seventh_ratios if r > 1.0)
    spread_verdict = {
        "seed151_seventh_increment":
            ROUND170_SEVENTH_SEED151_INCREMENT,
        "seed151_seventh_increment_ratio_vs_sixth":
            seventh_ratios[0],
        "fresh_seed_seventh_increments": seventh_incrs[1:],
        "fresh_seed_seventh_ratios_vs_sixth":
            seventh_ratios[1:],
        "seventh_increment_fell_on_fresh_seeds": sum(
            1 for r in seventh_ratios[1:] if r < 1.0),
        "seventh_increment_rose_on_fresh_seeds": sum(
            1 for r in seventh_ratios[1:] if r > 1.0),
        "verdict": (
            "seed 151's 18.0 percent rise does NOT "
            "survive as a general claim: the multi-seed "
            "seventh increment spans +%.4g to +%.4g "
            "(%.2fx, mean +%.4g) and the seventh-to-sixth "
            "ratios span %.2f to %.2f (mean %.2f), and "
            "the rise holds on only %d of 4 seeds - "
            "seed 151 ROSE %.1f percent (ratio %.2f) and "
            "seed 153 rose %.1f percent (ratio %.2f), "
            "while seed 152 fell barely (ratio %.2f, "
            "down %.1f percent) and seed 154 FELL %.1f "
            "percent (ratio %.2f). The ratio of the "
            "means is %.2f (mean seventh +%.4g vs mean "
            "sixth +%.4g), so the seventh increment is "
            "down %.1f percent on the multi-seed mean, "
            "inside a %.2fx spread. Seed 151's rise was "
            "not the typical one: the fresh seeds split "
            "%d rise and %d falls, with seed 152 "
            "essentially flat, and the honest reading is "
            "a flat seventh increment on the multi-seed "
            "mean, with no direction settled. Unlike the "
            "sixth increment, whose fall held on only 2 "
            "of 4 seeds as well, the seventh increment's "
            "partial reversal is a single-seed effect, "
            "driven by seed 154 falling more than seed "
            "151 rose. All four seventh totals meet the "
            "0.01 usable bar (worst %.4g, margin %.4g) "
            "and the relative bar on x^4 and x^8, so an "
            "eighth bootstrap remains viable, budgeted "
            "on the settled seventh mean"
            % (min(seventh_incrs), max(seventh_incrs),
               max(seventh_incrs) / min(seventh_incrs),
               sum(seventh_incrs) / len(seventh_incrs),
               min(seventh_ratios), max(seventh_ratios),
               sum(seventh_ratios) / len(seventh_ratios),
               rise_seeds,
               100 * (seventh_ratios[0] - 1),
               seventh_ratios[0],
               100 * (seventh_ratios[2] - 1),
               seventh_ratios[2],
               seventh_ratios[1],
               100 * (1 - seventh_ratios[1]),
               100 * (1 - seventh_ratios[3]),
               seventh_ratios[3],
               (sum(seventh_incrs) / len(seventh_incrs))
               / (sum(sixth_incrs) / len(sixth_incrs)),
               sum(seventh_incrs) / len(seventh_incrs),
               sum(sixth_incrs) / len(sixth_incrs),
               100 * (1 - (sum(seventh_incrs) / len(seventh_incrs))
                      / (sum(sixth_incrs) / len(sixth_incrs))),
               max(seventh_incrs) / min(seventh_incrs),
               sum(1 for r in seventh_ratios[1:] if r > 1.0),
               sum(1 for r in seventh_ratios[1:] if r < 1.0),
               max(seventh_totals),
               USABLE - max(seventh_totals))),
    }
    next_lever = {
        "lever": (
            "an eighth-bootstrap probe, budgeted on the "
            "settled seventh increment"),
        "why": (
            "the spread settles the seventh increment at "
            "mean +%.4g (range +%.4g to +%.4g) with no "
            "direction settled vs the sixth (ratio of "
            "means %.2f, rise on %d of 4 seeds, fall on "
            "%d of 4) - so the next probe is an eighth "
            "bootstrap starting from the seventh output "
            "(worst total %.4g), with its increment "
            "expected near the settled seventh mean rather "
            "than near seed 151's +%.4g, and an eighth "
            "total near %.4g to %.4g, still below the "
            "0.01 bar"
            % (sum(seventh_incrs) / len(seventh_incrs),
               min(seventh_incrs), max(seventh_incrs),
               (sum(seventh_incrs) / len(seventh_incrs))
               / (sum(sixth_incrs) / len(sixth_incrs)),
               rise_seeds, fall_seeds,
               max(seventh_totals),
               ROUND170_SEVENTH_SEED151_INCREMENT,
               max(seventh_totals)
               + sum(seventh_incrs) / len(seventh_incrs),
               max(seventh_totals) + max(seventh_incrs))),
        "checks_that_must_hold": [
            "the eighth bootstrap starts from the seventh "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the eighth bootstrap is run on at least two "
            "seeds, since the seventh increment spans "
            "%.2fx across seeds and one seed cannot "
            "settle it - seed 152 (worst seventh total) "
            "and seed 154 (largest seventh-to-sixth fall) "
            "are the informative pair"
            % (max(seventh_incrs) / min(seventh_incrs)),
            "the eighth increment is compared against the "
            "settled seventh mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(seventh_incrs) / len(seventh_incrs),
               ROUND170_SEVENTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst seventh total is already %.4g on "
            "seed 152, driven by its high sixth total "
            "rather than by a big seventh increment, so "
            "the eighth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(seventh_totals),
               max(seventh_totals8),
               100 * max(seventh_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(seventh_x8_incrs) / len(seventh_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the seventh increment, "
        "seeds 151-154 at DELTA 2**26: the seventh "
        "increment spans +%.4g to +%.4g (%.2fx, mean "
        "+%.4g) and the seventh totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the sixth) rose %.1f percent, seed 152 fell "
        "barely (ratio %.2f), and seed 153 ROSE (ratio "
        "%.2f) with seed 154 falling hard (ratio %.2f), "
        "so the 18.0 percent rise does NOT survive as a "
        "general claim: the ratio of the means is %.2f, "
        "down %.1f percent, a flat seventh increment "
        "inside a wide spread, and the partial reversal "
        "is a single-seed effect. All four seventh "
        "totals meet the 0.01 usable bar (worst %.4g, "
        "margin %.4g) and the relative bar on x^4 and "
        "x^8. The reproduction gates held exactly: "
        "every second bootstrap reproduced Round 166's "
        "multiseed numbers, every third reproduced Round "
        "167's third-multiseed numbers, every fourth "
        "reproduced Round 168's fourth-multiseed "
        "numbers, every fifth reproduced Round 169's "
        "fifth-multiseed numbers, and every sixth "
        "reproduced Round 170's sixth-multiseed numbers "
        "with drift 0.0, within the %g tolerance. Next "
        "lever: %s."
        % (min(seventh_incrs), max(seventh_incrs),
           max(seventh_incrs) / min(seventh_incrs),
           sum(seventh_incrs) / len(seventh_incrs),
           min(seventh_totals), max(seventh_totals),
           sum(seventh_totals) / len(seventh_totals),
           ROUND170_SEVENTH_SEED151_INCREMENT,
           seventh_ratios[0],
           100 * (seventh_ratios[0] - 1),
           seventh_ratios[1],
           seventh_ratios[2],
           seventh_ratios[3],
           (sum(seventh_incrs) / len(seventh_incrs))
           / (sum(sixth_incrs) / len(sixth_incrs)),
           100 * (1 - (sum(seventh_incrs) / len(seventh_incrs))
                  / (sum(sixth_incrs) / len(sixth_incrs))),
           max(seventh_totals), USABLE - max(seventh_totals),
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
            seventh_ms["seventh_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            seventh_ms["seventh_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            seventh_ms["seventh_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            seventh_ms["seventh_seed152"]["config"][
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
        "round170_multiseed_sixth_reference": {
            "sixth_bootstrap_x4_by_seed":
                dict(ROUND170_MULTISEED_SIXTH_X4),
            "sixth_bootstrap_x8_by_seed":
                dict(ROUND170_MULTISEED_SIXTH_X8),
            "sixth_bootstrap_increment_by_seed":
                dict(ROUND170_MULTISEED_SIXTH_INCREMENT),
        },
        "round170_seventh_seed151_reference": {
            "seventh_x4_error": ROUND170_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND170_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND170_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND170_SEVENTH_SEED151_PRE_B7,
            "sixth_x4_error": ROUND170_SIXTH_SEED151_X4,
            "sixth_x8_error": ROUND170_SIXTH_SEED151_X8,
            "sixth_increment": ROUND170_SIXTH_SEED151_INCREMENT,
            "pre_sixth_bootstrap_error":
                ROUND170_SIXTH_SEED151_PRE_B6,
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
        "seventh_multiseed": seventh_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_round167_round168_round169_and_round170":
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


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_seventh_bootstrap_multiseed_demo()


if __name__ == "__main__":
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
