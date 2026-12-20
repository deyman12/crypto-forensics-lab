"""CKKS fourth bootstrap at DELTA = 2**27, multi-seed
spread over seeds 152-154 (Round 186, Track A2).

Question: Round 185 measured the fourth bootstrap
at DELTA 2**27 on seed 151 only: x4 0.00075699283,
x8 0.00005969134, increment +0.00007713815, FELL
75.9 percent vs its third increment
(+0.00032023304). At DELTA 2**26 the fourth
increment on seed 151 was +0.00055458781, so the
DELTA 2**27 fourth increment sits far below it, but
the Round 185 third multi-seed spread showed seed
151 sat at the LOW end of the third-increment spread
(+0.00032023 to +0.00038600, mean +0.00035880), so
a single-seed fall reading settles nothing. This
module spreads that fourth increment over seeds
152, 153 and 154 on the same config Round 185 used
(DELTA 2**27, modulus 2**4591, 574 limbs, q_in band
2**30, chained q_in 2**27, standard EvalMod [-16, 16]
/ degree-141, fresh x^4 scaled x4, same q_enc), with
seed 151 re-run first as the reproduction gate. The
question is whether the 75.9 percent fall is
systematic or a single-seed effect.

Results: the fourth increment spans +0.00007714 to
+0.00050886 (range 0.00043173, mean +0.00031322)
across seeds 151-154, and the fourth totals
0.00075699 to 0.00153658 (mean 0.00110851). Seed
151: x4 0.00075699283, x8 0.00005969134, increment
+0.00007713815 (ratio 0.24, fell 75.9 percent).
Seed 152: x4 0.00088752614, x8 0.00011015882,
increment +0.00021338342 (ratio 0.55, fell 44.7
percent). Seed 153: x4 0.00153658119, x8
0.00016287468, increment +0.00050886433 (ratio 1.48,
grew 47.8 percent). Seed 154: x4 0.00125293129, x8
0.00013522834, increment +0.00045351397 (ratio 1.18,
grew 17.9 percent). The fall holds on 1 of 3 fresh
seeds, so the 75.9 percent fall does NOT survive as
a general claim: it is a single-seed effect in the
strict sense, but the direction is mixed (2 of 4
seeds fall, mean ratio 0.86) and the fourth-increment
spread itself is wide (6.60x max over min, against
1.21x for the third increment), so the settled fourth
increment is the mean +0.00031322, 4.06x the
seed-151 point. The ratio of the means vs the DELTA
2**26 fourth-increment mean is 0.62 (mean DELTA
2**27 increment +0.00031322 vs mean DELTA 2**26
fourth increment +0.00050831), so the fourth
increment is DOWN 38.4 percent vs DELTA 2**26 on
the multi-seed mean, and the mean of the per-seed
ratios is 0.78. No fourth total crosses the 0.01
usable bar (worst 0.00153658, margin 0.00846342)
and all four meet the relative bar on x^4 and x^8
(worst x^8 0.00016287, 8.3 percent of its relative
bar). Budget at the measured pace: 119.8 refreshes
on seed 151, 42.7 on seed 152, 16.6 on seed 153,
19.3 on seed 154; at the four-seed mean pace 28.4
refreshes remain, with the crossing projected near
the 32nd bootstrap, against Round 185's 25.7 on
the third mean pace - but the range is 16.6 to
119.8, so the budget is not settled: the worst seed
crosses near the 21st bootstrap, the best near the
124th. Carried error into the fourth bootstrap is
89.8 percent of the total on seed 151, 76.0 percent
on seed 152, 66.9 percent on seed 153 and 63.8
percent on seed 154. The fourth increment sits
above bootstrap-2's own fresh noise on 2 of 4 seeds
(1.96x on seed 153, 1.75x on seed 154; 0.30x on
seed 151, 0.82x on seed 152). The chain-advance
check passed on all three chained steps of every
seed (largest gap 5.51e-08, tolerance 1e-6), so the
spread is a clean correctly-chained spread. The
reproduction gate held exactly: the seed-151 re-run
matches the Round 185 fourth staged record on every
value (control, first scaled-back, second x4 and x8,
increment, third x4 and x8, increment, fourth x4
and x8, increment, chain diffs), drift 0.0 within
the 1e-9 tolerance, and every seed's second
bootstrap matches its Round 184 second-multiseed
staged value and every seed's third bootstrap
matches its Round 185 third-multiseed staged value,
both with drift 0.0.

Staged numbers. One bootstrap takes ~40-135 s at
these moduli, so the 20 bootstraps below took
1093.9 s live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 186 workspace,
ckks_delta27_fourth_multiseed/), whose output
``ckks_fourth_bootstrap_delta27_multiseed_staged.json``
also ships with this module, and
``ckks_fourth_bootstrap_delta27_multiseed_demo()``
loads that file, re-runs the cheap plaintext
analyses live (EvalMod fit errors, coefficient
magnitudes, the arcsin safety check), recomputes
every verdict, the reproduction gates, the
chain-advance check and the fourth-increment spread
live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time; the demo refuses to
run if the staged file is absent or its seed /
bootstrap count / attempt keys do not match. The
demo also loads the Round 185 staged records it
gates against (the fourth bootstrap on seed 151 and
the third-increment spread) and the Round 184
second-increment spread from the neighbouring
round_185 and round_184 directories by explicit
parent-relative path, and cross-checks the loaded
values against this module's embedded constants.
The seed-151 reproduction config also re-runs the
full chain through the fourth bootstrap, so the
demo gates the Round 185 fourth values as well as
the chained totals, and every fresh seed's second
and third bootstraps are gated against their
Round 184 and Round 185 staged values before its
fourth bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spread itself shows the fourth
increment spans a wide range across seeds, so any
single-seed ratio inside that band is seed luck
until replicated. Pure-float arithmetic; the demo
itself runs in seconds. No computed float is ever
compared with exact equality in this module: every
float comparison against a reference uses an
absolute tolerance of 1e-9 (load-bearing, because
the least-squares sums in other rounds' floor fits
differ by ~1 ULP across Python versions - 3.12
uses Neumaier summation, 3.10/3.11 naive summation
- and an exact-equality assert on a computed float
fails CI on 3.10/3.11 while passing on 3.12).
"""
import json
import os
import time
from pathlib import Path

from platforms.signature_forensics.ckks_fine_levels import (
    X, X4, X8)
# SEED is set explicitly here: 152 is the first
# measured seed of this spread (config seeds are
# [152, 153, 154], plus 151 as the reproduction).
# It is never imported from the shared module, whose
# SEED is 151, a seed this module re-runs as a gate
# and cites but does not count among its fresh seeds.
SEED = 152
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
# staged driver (Round 186 workspace,
# ckks_delta27_fourth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_fourth_bootstrap_delta27_multiseed_staged.json")
# Round 185 staged records this demo gates against,
# loaded by explicit parent-relative path from the
# neighbouring round_185 and round_184 directories. Never an
# absolute workspace path, and never a
# dirname(abspath(__file__)) load, which only
# reaches this module's own round directory.
ROUND184_DIR = Path(__file__).resolve().parent.parent / "round_184"
ROUND185_DIR = Path(__file__).resolve().parent.parent / "round_185"
ROUND185_FOURTH_STAGED_PATH = (
    ROUND185_DIR / "ckks_fourth_bootstrap_delta27_staged.json")
ROUND185_THIRD_MULTISEED_STAGED_PATH = (
    ROUND185_DIR
    / "ckks_third_bootstrap_delta27_multiseed_staged.json")
ROUND184_SECOND_MULTISEED_STAGED_PATH = (
    ROUND184_DIR
    / "ckks_second_bootstrap_delta27_multiseed_staged.json")
# Round 185 fourth-bootstrap reference, seed 151, from
# the Round 185 fourth staged record: the
# reproduction gate for the e9_seed151_reproduction
# config in the staged file. The demo cross-checks
# the loaded Round 185 staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND185_FOURTH_CONTROL_X4 = 0.0002284872193055319
ROUND185_FOURTH_CONTROL_X8 = 2.1029835860399563e-05
ROUND185_FOURTH_FIRST_SCALED_BACK_X4 = 7.733588826178599e-05
ROUND185_FOURTH_PRE_B2_X4 = 7.739057122796818e-05
ROUND185_FOURTH_SECOND_BOOTSTRAP_X4 = 0.0003596108038287828
ROUND185_FOURTH_SECOND_BOOTSTRAP_X8 = 1.973918325514101e-05
ROUND185_FOURTH_SECOND_BOOTSTRAP_INCREMENT = 0.0002822202326008146
ROUND185_FOURTH_PRE_B3_X4 = 0.0003596487595690855
ROUND185_FOURTH_THIRD_BOOTSTRAP_X4 = 0.0006798818042373956
ROUND185_FOURTH_THIRD_BOOTSTRAP_X8 = 3.9460501788286546e-05
ROUND185_FOURTH_THIRD_BOOTSTRAP_INCREMENT = 0.0003202330446683101
ROUND185_FOURTH_CHAIN_DIFF_SECOND = 5.468296618219416e-08
ROUND185_FOURTH_CHAIN_DIFF_THIRD = 3.795574030269512e-08
ROUND185_FOURTH_PRE_B4_X4 = 0.0006798546859286583
ROUND185_FOURTH_FOURTH_BOOTSTRAP_X4 = 0.0007569928319066642
ROUND185_FOURTH_FOURTH_BOOTSTRAP_X8 = 5.969133634256524e-05
ROUND185_FOURTH_FOURTH_BOOTSTRAP_INCREMENT = 7.713814597800587e-05
ROUND185_FOURTH_CHAIN_DIFF_FOURTH = -2.7118308737255833e-08
# Round 184 second-multiseed reference at DELTA 2**27:
# the per-seed second-bootstrap values each fresh
# seed's chain must reproduce before its fourth
# bootstrap is trusted.
ROUND184_SECOND_X4_DELTA27 = {
    151: 0.0003596108038287828,
    152: 0.00028808803029327227,
    153: 0.0006833353604130135,
    154: 0.00041475806691238285,
}
ROUND184_SECOND_X8_DELTA27 = {
    151: 1.973918325514101e-05,
    152: 3.593879172842853e-05,
    153: 6.22362238435778e-05,
    154: 4.9557642684899385e-05,
}
ROUND184_SECOND_INCREMENT_DELTA27 = {
    151: 0.0002822202326008146,
    152: 0.0002157067762278545,
    153: 0.0005645261752956531,
    154: 0.0003247853116071295,
}
# Round 167 DELTA 2**26 fourth-increment multi-seed
# spread, the cross-DELTA baseline each fresh seed's
# DELTA 2**27 fourth increment is compared against.
# Seed 151 is the Round 166 fourth bootstrap; seeds
# 152-154 are the Round 167 multiseed record.
ROUND168_FOURTH_INCREMENT_DELTA26 = {
    151: 0.0005545878052543162,
    152: 0.0006498410491887151,
    153: 0.0005750126567634052,
    154: 0.00025378097966497447,
}
ROUND168_FOURTH_X4_DELTA26 = {
    151: 0.0015134628519931582,
    152: 0.002364777054903477,
    153: 0.0015424438290487317,
    154: 0.0015961217875007643,
}
# Round 185 third-multiseed reference at DELTA 2**27:
# the per-seed third-bootstrap values each config's
# chain must reproduce before its fourth bootstrap is
# trusted.
ROUND185_THIRD_X4_DELTA27 = {
    151: 0.0006798818042373956,
    152: 0.0006741097440836795,
    153: 0.0010276780465197036,
    154: 0.0007994168560339614,
}
ROUND185_THIRD_X8_DELTA27 = {
    151: 3.9460501788286546e-05,
    152: 8.384027814027226e-05,
    153: 0.0001209035432876195,
    154: 9.08027710907891e-05,
}
ROUND185_THIRD_INCREMENT_DELTA27 = {
    151: 0.0003202330446683101,
    152: 0.0003860036590406627,
    153: 0.00034434297196299043,
    154: 0.00038460365918296376,
}
# Round 183 e9 decomposition reference, kept for the
# series: bootstrap-2's own added noise at 2**27.
ROUND183_E9_BOOTSTRAP2_OWN_NOISE = 0.00025921722189511503
# Round 185 budget at the third-bootstrap mean pace:
# 25.7 refreshes remain, crossing projected near the
# 29th bootstrap.
ROUND185_REFRESHES_AT_THIRD_PACE_MEAN = 25.7
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
# Tolerance for the chain-advance check: every
# chained step's pre-bootstrap error must sit within
# this of the previous bootstrap's total. Measured
# exhaustion drift across all four seeds here peaks
# at 5.51e-08, so 1e-6 carries about 18x headroom
# while staying far below the ~2e-4 gap between
# neighbouring totals.
CHAIN_ADVANCE_TOLERANCE = 1e-6
# Mis-chain discriminator: where the previous two
# totals are more than this apart, a step's input
# must sit more than this far from the bootstrap
# before last, or it took the wrong output.
CHAIN_MISCHAIN_DISCRIMINATOR = 1e-4
CONFIG_KEYS = (
    "e9_seed151_reproduction",
    "e9_seed152",
    "e9_seed153",
    "e9_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 20
CHAIN_STEP_NAMES = (
    "second",
    "third",
    "fourth",
)


def _chain_advance_check_attempt(attempt):
    """Verify by measurement that every chained step in
    one attempt's entry took the previous bootstrap's
    output as its input, not an earlier one. Returns the
    per-step check record; the caller raises unless
    every step passes. A step passes only if its
    pre-bootstrap error sits within
    CHAIN_ADVANCE_TOLERANCE of the previous
    bootstrap's total AND, where the previous two
    totals are more than CHAIN_MISCHAIN_DISCRIMINATOR
    apart, more than that far away from the
    bootstrap before that (the mis-chain signature:
    the withdrawn record sat within 1.3e-7 of its
    fourteenth total while its fifteenth total was
    6.2e-4 away)."""
    first_after = attempt["first_bootstrap"][
        "x4_error_after_first_bootstrap_scaled_back"]
    result = {"tolerance": CHAIN_ADVANCE_TOLERANCE,
              "mis_chain_discriminator":
                  CHAIN_MISCHAIN_DISCRIMINATOR,
              "steps": {}, "all_pass": True}
    prev_total = first_after
    prev2_total = None
    for name in CHAIN_STEP_NAMES:
        pre = attempt["x4_error_before_%s_bootstrap" % name]
        after = attempt["x4_error_after_%s_bootstrap" % name]
        diff_prev = pre - prev_total
        entry = {
            "pre_bootstrap_error": pre,
            "previous_bootstrap_total": prev_total,
            "diff_vs_previous_bootstrap": diff_prev,
            "input_is_previous_output":
                abs(diff_prev) <= CHAIN_ADVANCE_TOLERANCE,
        }
        if prev2_total is not None and abs(
                prev_total - prev2_total) > CHAIN_MISCHAIN_DISCRIMINATOR:
            diff_prev2 = pre - prev2_total
            entry["bootstrap_before_last_total"] = prev2_total
            entry["diff_vs_bootstrap_before_last"] = diff_prev2
            entry["input_is_not_bootstrap_before_last"] = (
                abs(diff_prev2) > CHAIN_MISCHAIN_DISCRIMINATOR)
            entry["mis_chain_test_applicable"] = True
        else:
            entry["bootstrap_before_last_total"] = prev2_total
            entry["diff_vs_bootstrap_before_last"] = (
                None if prev2_total is None else pre - prev2_total)
            entry["input_is_not_bootstrap_before_last"] = None
            entry["mis_chain_test_applicable"] = (
                None if prev2_total is None else False)
        passed = entry["input_is_previous_output"] and (
            entry["input_is_not_bootstrap_before_last"]
            is not False)
        entry["pass"] = passed
        result["steps"][name] = entry
        if not passed:
            result["all_pass"] = False
        prev2_total = prev_total
        prev_total = after
    result["max_abs_diff_vs_previous"] = max(
        abs(s["diff_vs_previous_bootstrap"])
        for s in result["steps"].values())
    return result


def ckks_fourth_bootstrap_delta27_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 186 workspace, "
            "ckks_delta27_fourth_multiseed/), one bootstrap "
            "takes ~40-135 s at these moduli, so the 16 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 152"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 20 bootstraps, attempts %r); re-run "
            "run_staged.py in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("attempts", {}).keys())))
    for key in CONFIG_KEYS:
        att = staged["attempts"][key]
        if ("control" not in att
                or "first_bootstrap" not in att
                or "second_bootstrap" not in att
                or "third_bootstrap" not in att
                or "fourth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth bootstrap); re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Load the Round 185 staged records this demo
    # gates against, by explicit parent-relative path.
    # The fourth-bootstrap record on seed 151 (Round
    # 185 fourth staged file), the third-increment
    # spread (Round 185 third-multiseed staged file)
    # and the second-increment spread (Round 184
    # second-multiseed staged file).
    if not ROUND185_FOURTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 185 fourth staged record not found at %s; "
            "the reproduction gate needs it"
            % ROUND185_FOURTH_STAGED_PATH)
    if not ROUND185_THIRD_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 185 third-multiseed staged record not "
            "found at %s; the third-bootstrap gate needs it"
            % ROUND185_THIRD_MULTISEED_STAGED_PATH)
    if not ROUND184_SECOND_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 184 second-multiseed staged record not "
            "found at %s; the second-bootstrap gate needs it"
            % ROUND184_SECOND_MULTISEED_STAGED_PATH)
    with open(ROUND185_FOURTH_STAGED_PATH) as f:
        r185_fourth = json.load(f)
    with open(ROUND185_THIRD_MULTISEED_STAGED_PATH) as f:
        r185_third_multi = json.load(f)
    with open(ROUND184_SECOND_MULTISEED_STAGED_PATH) as f:
        r184_second_multi = json.load(f)
    if r185_fourth.get("seed") != 151:
        raise RuntimeError(
            "Round 185 fourth staged record is for seed %r, "
            "not seed 151" % r185_fourth.get("seed"))
    if sorted(r185_third_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 185 third-multiseed staged record has "
            "attempts %r; re-check the round_185 directory"
            % sorted(r185_third_multi.get("attempts", {}).keys()))
    if sorted(r184_second_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 184 second-multiseed staged record has "
            "attempts %r; re-check the round_184 directory"
            % sorted(r184_second_multi.get("attempts", {}).keys()))
    r185_fourth_att = r185_fourth["attempts"][
        "e9_delta27_reproduction"]
    # Cross-check the loaded Round 185 fourth values
    # against this module's embedded constants, so a
    # stale or edited staged file cannot pass silently.
    loaded_fourth_pairs = (
        ("control", "stage1_x4_error",
         ROUND185_FOURTH_CONTROL_X4),
        ("control", "stage1_x8_error",
         ROUND185_FOURTH_CONTROL_X8),
        ("first_bootstrap",
         "x4_error_after_first_bootstrap_scaled_back",
         ROUND185_FOURTH_FIRST_SCALED_BACK_X4),
        (None, "x4_error_before_second_bootstrap",
         ROUND185_FOURTH_PRE_B2_X4),
        (None, "x4_error_after_second_bootstrap",
         ROUND185_FOURTH_SECOND_BOOTSTRAP_X4),
        (None, "x8_error_after_second_bootstrap",
         ROUND185_FOURTH_SECOND_BOOTSTRAP_X8),
        (None, "second_bootstrap_added_error",
         ROUND185_FOURTH_SECOND_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_third_bootstrap",
         ROUND185_FOURTH_PRE_B3_X4),
        (None, "x4_error_after_third_bootstrap",
         ROUND185_FOURTH_THIRD_BOOTSTRAP_X4),
        (None, "x8_error_after_third_bootstrap",
         ROUND185_FOURTH_THIRD_BOOTSTRAP_X8),
        (None, "third_bootstrap_added_error",
         ROUND185_FOURTH_THIRD_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fourth_bootstrap",
         ROUND185_FOURTH_PRE_B4_X4),
        (None, "x4_error_after_fourth_bootstrap",
         ROUND185_FOURTH_FOURTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fourth_bootstrap",
         ROUND185_FOURTH_FOURTH_BOOTSTRAP_X8),
        (None, "fourth_bootstrap_added_error",
         ROUND185_FOURTH_FOURTH_BOOTSTRAP_INCREMENT),
    )
    loaded_fourth_match = all(
        abs((r185_fourth_att[sub][field] if sub is not None
             else r185_fourth_att[field]) - value)
        <= FLOAT_TOLERANCE
        for sub, field, value in loaded_fourth_pairs)
    loaded_chain_match = (
        abs(r185_fourth_att["chain_advance"]["steps"]["second"][
            "diff_vs_previous_bootstrap"]
            - ROUND185_FOURTH_CHAIN_DIFF_SECOND)
        <= FLOAT_TOLERANCE
        and abs(r185_fourth_att["chain_advance"]["steps"]["third"][
            "diff_vs_previous_bootstrap"]
            - ROUND185_FOURTH_CHAIN_DIFF_THIRD)
        <= FLOAT_TOLERANCE
        and abs(r185_fourth_att["chain_advance"]["steps"]["fourth"][
            "diff_vs_previous_bootstrap"]
            - ROUND185_FOURTH_CHAIN_DIFF_FOURTH)
        <= FLOAT_TOLERANCE)
    if not loaded_fourth_match or not loaded_chain_match:
        raise RuntimeError(
            "loaded Round 185 fourth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_185")
    # Cross-check the loaded Round 185 third-multiseed
    # values against the embedded per-seed constants.
    loaded_third_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec3 = r185_third_multi["attempts"][key]
        if (abs(rec3["x4_error_after_third_bootstrap"]
                - ROUND185_THIRD_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec3["x8_error_after_third_bootstrap"]
                       - ROUND185_THIRD_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec3["third_bootstrap_added_error"]
                       - ROUND185_THIRD_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_third_match = False
    if not loaded_third_match:
        raise RuntimeError(
            "loaded Round 185 third-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_185")
    # Cross-check the loaded Round 184 second-multiseed
    # values against the embedded per-seed constants.
    loaded_second_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec2 = r184_second_multi["attempts"][key]
        if (abs(rec2["x4_error_after_second_bootstrap"]
                - ROUND184_SECOND_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec2["x8_error_after_second_bootstrap"]
                       - ROUND184_SECOND_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec2["second_bootstrap_added_error"]
                       - ROUND184_SECOND_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_second_match = False
    if not loaded_second_match:
        raise RuntimeError(
            "loaded Round 184 second-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_184")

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

    attempts = staged["attempts"]
    # ---- Reproduction gate: the seed-151 re-run must
    # match the Round 185 fourth staged record on every
    # value (control, first scaled-back, pre-second,
    # second x4 and x8, increment, pre-third, third x4
    # and x8, increment, pre-fourth, fourth x4 and x8,
    # increment, chain diffs). The comparison uses an
    # absolute tolerance of 1e-9, never exact equality:
    # computed floats can differ by ~1 ULP across Python
    # versions (3.12 Neumaier summation vs 3.10/3.11
    # naive summation in sum()), and an exact-equality
    # assert on a computed float is what failed Round
    # 164's CI on 3.10/3.11 while passing on 3.12. Any
    # drift above the tolerance is machinery drift, and
    # the demo refuses to report the fresh-seed numbers
    # on drifted machinery.
    repro = attempts["e9_seed151_reproduction"]
    reproduction = {
        "control_delta_vs_round185_fourth":
            repro["control"]["stage1_x4_error"]
            - r185_fourth_att["control"]["stage1_x4_error"],
        "control_x8_delta_vs_round185_fourth":
            repro["control"]["stage1_x8_error"]
            - r185_fourth_att["control"]["stage1_x8_error"],
        "first_scaled_back_delta_vs_round185_fourth":
            repro["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - r185_fourth_att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "pre_second_bootstrap_delta_vs_round185_fourth":
            repro["x4_error_before_second_bootstrap"]
            - r185_fourth_att["x4_error_before_second_bootstrap"],
        "second_bootstrap_x4_delta_vs_round185_fourth":
            repro["x4_error_after_second_bootstrap"]
            - r185_fourth_att["x4_error_after_second_bootstrap"],
        "second_bootstrap_x8_delta_vs_round185_fourth":
            repro["x8_error_after_second_bootstrap"]
            - r185_fourth_att["x8_error_after_second_bootstrap"],
        "second_bootstrap_increment_delta_vs_round185_fourth":
            repro["second_bootstrap_added_error"]
            - r185_fourth_att["second_bootstrap_added_error"],
        "pre_third_bootstrap_delta_vs_round185_fourth":
            repro["x4_error_before_third_bootstrap"]
            - r185_fourth_att["x4_error_before_third_bootstrap"],
        "third_bootstrap_x4_delta_vs_round185_fourth":
            repro["x4_error_after_third_bootstrap"]
            - r185_fourth_att["x4_error_after_third_bootstrap"],
        "third_bootstrap_x8_delta_vs_round185_fourth":
            repro["x8_error_after_third_bootstrap"]
            - r185_fourth_att["x8_error_after_third_bootstrap"],
        "third_bootstrap_increment_delta_vs_round185_fourth":
            repro["third_bootstrap_added_error"]
            - r185_fourth_att["third_bootstrap_added_error"],
        "pre_fourth_bootstrap_delta_vs_round185_fourth":
            repro["x4_error_before_fourth_bootstrap"]
            - r185_fourth_att["x4_error_before_fourth_bootstrap"],
        "fourth_bootstrap_x4_delta_vs_round185_fourth":
            repro["x4_error_after_fourth_bootstrap"]
            - r185_fourth_att["x4_error_after_fourth_bootstrap"],
        "fourth_bootstrap_x8_delta_vs_round185_fourth":
            repro["x8_error_after_fourth_bootstrap"]
            - r185_fourth_att["x8_error_after_fourth_bootstrap"],
        "fourth_bootstrap_increment_delta_vs_round185_fourth":
            repro["fourth_bootstrap_added_error"]
            - r185_fourth_att["fourth_bootstrap_added_error"],
        "chain_advance_second_diff_delta_vs_round185_fourth":
            repro["chain_advance"]["steps"]["second"][
                "diff_vs_previous_bootstrap"]
            - r185_fourth_att["chain_advance"]["steps"][
                "second"]["diff_vs_previous_bootstrap"],
        "chain_advance_third_diff_delta_vs_round185_fourth":
            repro["chain_advance"]["steps"]["third"][
                "diff_vs_previous_bootstrap"]
            - r185_fourth_att["chain_advance"]["steps"][
                "third"]["diff_vs_previous_bootstrap"],
        "chain_advance_fourth_diff_delta_vs_round185_fourth":
            repro["chain_advance"]["steps"]["fourth"][
                "diff_vs_previous_bootstrap"]
            - r185_fourth_att["chain_advance"]["steps"][
                "fourth"]["diff_vs_previous_bootstrap"],
        "float_tolerance": FLOAT_TOLERANCE,
        "tolerance_note": (
            "absolute tolerance 1e-9, never exact "
            "equality on a computed float: cross-version "
            "summation drift is ~1 ULP (~2e-19), far "
            "below this tolerance"),
    }
    repro_deltas = [v for k, v in reproduction.items()
                    if k.endswith("_vs_round185_fourth")]
    reproduction["reproduces_round185_fourth_within_tolerance"] = all(
        abs(d) <= FLOAT_TOLERANCE for d in repro_deltas)
    reproduction["max_abs_delta_vs_round185_fourth"] = max(
        abs(d) for d in repro_deltas)
    if not reproduction["reproduces_round185_fourth_within_tolerance"]:
        raise RuntimeError(
            "e9_seed151_reproduction drifted from Round 185 "
            "fourth by more than %g: %r; the machinery "
            "changed, do not trust the fresh-seed numbers"
            % (FLOAT_TOLERANCE, reproduction))
    # ---- Second-bootstrap gate, every seed: each
    # attempt's second bootstrap must match its Round
    # 184 second-multiseed staged value within 1e-9,
    # or the chain drifted before the fourth bootstrap
    # and the fourth number must not be trusted.
    second_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref2 = r184_second_multi["attempts"][key]
        deltas2 = {
            "x4_delta_vs_round184_second_multiseed":
                rec["x4_error_after_second_bootstrap"]
                - ref2["x4_error_after_second_bootstrap"],
            "x8_delta_vs_round184_second_multiseed":
                rec["x8_error_after_second_bootstrap"]
                - ref2["x8_error_after_second_bootstrap"],
            "increment_delta_vs_round184_second_multiseed":
                rec["second_bootstrap_added_error"]
                - ref2["second_bootstrap_added_error"],
        }
        deltas2["max_abs_delta"] = max(
            abs(v) for v in deltas2.values())
        deltas2["passes_within_tolerance"] = (
            deltas2["max_abs_delta"] <= FLOAT_TOLERANCE)
        second_gate[seed] = deltas2
        if not deltas2["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d second bootstrap drifted from its "
                "Round 184 second-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the fourth bootstrap"
                % (seed, deltas2["max_abs_delta"],
                   FLOAT_TOLERANCE))
    second_gate_all_pass = all(
        second_gate[s]["passes_within_tolerance"] for s in SEEDS)
    second_gate_max_delta = max(
        second_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Third-bootstrap gate, every seed: each
    # attempt's third bootstrap must match its Round
    # 185 third-multiseed staged value within 1e-9,
    # or the chain drifted before the fourth bootstrap
    # and the fourth number must not be trusted.
    third_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref3 = r185_third_multi["attempts"][key]
        deltas3 = {
            "x4_delta_vs_round185_third_multiseed":
                rec["x4_error_after_third_bootstrap"]
                - ref3["x4_error_after_third_bootstrap"],
            "x8_delta_vs_round185_third_multiseed":
                rec["x8_error_after_third_bootstrap"]
                - ref3["x8_error_after_third_bootstrap"],
            "increment_delta_vs_round185_third_multiseed":
                rec["third_bootstrap_added_error"]
                - ref3["third_bootstrap_added_error"],
        }
        deltas3["max_abs_delta"] = max(
            abs(v) for v in deltas3.values())
        deltas3["passes_within_tolerance"] = (
            deltas3["max_abs_delta"] <= FLOAT_TOLERANCE)
        third_gate[seed] = deltas3
        if not deltas3["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d third bootstrap drifted from its "
                "Round 185 third-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the fourth bootstrap"
                % (seed, deltas3["max_abs_delta"],
                   FLOAT_TOLERANCE))
    third_gate_all_pass = all(
        third_gate[s]["passes_within_tolerance"] for s in SEEDS)
    third_gate_max_delta = max(
        third_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Attempts by seed, for the spread and the
    # chain-advance check. Seed 151 is the re-run
    # record (measured this round, gated against
    # Round 185 above); seeds 152-154 were measured
    # fresh this round.
    seed_attempts = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed] = {
            "attempt_key": key,
            "config": rec["config"],
            "control": rec["control"],
            "first_bootstrap": rec["first_bootstrap"],
            "x4_error_before_second_bootstrap":
                rec["x4_error_before_second_bootstrap"],
            "second_bootstrap": rec["second_bootstrap"],
            "x4_error_after_second_bootstrap":
                rec["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                rec["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                rec["second_bootstrap_added_error"],
            "first_scaled_back_x4_error":
                rec["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"],
            "x4_error_before_fourth_bootstrap":
                rec["x4_error_before_fourth_bootstrap"],
            "fourth_bootstrap": rec["fourth_bootstrap"],
            "x4_error_after_fourth_bootstrap":
                rec["x4_error_after_fourth_bootstrap"],
            "x8_error_after_fourth_bootstrap":
                rec["x8_error_after_fourth_bootstrap"],
            "fourth_bootstrap_added_error":
                rec["fourth_bootstrap_added_error"],
            "x4_error_before_fourth_bootstrap":
                rec["x4_error_before_fourth_bootstrap"],
            "x4_error_before_third_bootstrap":
                rec["x4_error_before_third_bootstrap"],
            "third_bootstrap": rec["third_bootstrap"],
            "x4_error_after_third_bootstrap":
                rec["x4_error_after_third_bootstrap"],
            "x8_error_after_third_bootstrap":
                rec["x8_error_after_third_bootstrap"],
            "third_bootstrap_added_error":
                rec["third_bootstrap_added_error"],
            "fourth_increment_ratio_vs_third_increment":
                rec["fourth_bootstrap_added_error"]
                / rec["third_bootstrap_added_error"],
            "fourth_increment_fell_vs_third_increment":
                rec["fourth_bootstrap_added_error"]
                < rec["third_bootstrap_added_error"],
            "fourth_increment_grew_vs_third_increment":
                rec["fourth_bootstrap_added_error"]
                > rec["third_bootstrap_added_error"],
            "carried_error_share_of_fourth_total":
                rec["x4_error_before_fourth_bootstrap"]
                / rec["x4_error_after_fourth_bootstrap"],
            "carried_error_share_of_second_total":
                rec["x4_error_before_second_bootstrap"]
                / rec["x4_error_after_second_bootstrap"],
            "delta26_fourth_increment":
                ROUND168_FOURTH_INCREMENT_DELTA26[seed],
            "delta26_fourth_x4":
                ROUND168_FOURTH_X4_DELTA26[seed],
            "fourth_increment_ratio_vs_delta26":
                rec["fourth_bootstrap_added_error"]
                / ROUND168_FOURTH_INCREMENT_DELTA26[seed],
            "fourth_total_ratio_vs_delta26":
                rec["x4_error_after_fourth_bootstrap"]
                / ROUND168_FOURTH_X4_DELTA26[seed],
            "fourth_increment_over_bootstrap2_own_noise":
                rec["fourth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_fourth_bootstrap"])
                / rec["fourth_bootstrap_added_error"],
        }

    fourth_incrs = [seed_attempts[s]["fourth_bootstrap_added_error"]
                   for s in SEEDS]
    fourth_totals = [seed_attempts[s]["x4_error_after_fourth_bootstrap"]
                    for s in SEEDS]
    fourth_totals8 = [seed_attempts[s]["x8_error_after_fourth_bootstrap"]
                     for s in SEEDS]
    fourth_ratios = [seed_attempts[s][
        "fourth_increment_ratio_vs_third_increment"] for s in SEEDS]
    fourth_d26_ratios = [seed_attempts[s][
        "fourth_increment_ratio_vs_delta26"] for s in SEEDS]
    second_incrs = [seed_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [seed_attempts[s]["third_bootstrap_added_error"]
                   for s in SEEDS]
    third_totals = [seed_attempts[s]["x4_error_after_third_bootstrap"]
                    for s in SEEDS]
    third_mean = sum(third_incrs) / len(third_incrs)
    fourth_mean = sum(fourth_incrs) / len(fourth_incrs)
    fourth_mean_total = sum(fourth_totals) / len(fourth_totals)
    d26_fourth_mean = sum(ROUND168_FOURTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_fourth_mean_total = sum(ROUND168_FOURTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    ratio_of_means_vs_d26 = fourth_mean / d26_fourth_mean
    ratio_vs_seed151 = fourth_mean / fourth_incrs[0]
    fresh_incrs = fourth_incrs[1:]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / fourth_incrs[0]
    fresh_totals = fourth_totals[1:]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "fourth_increment_grew_vs_third_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "fourth_increment_grew_vs_third_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    fourth_pcts = [
        100 * (fourth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - fourth_mean_total) / fourth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)

    fourth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "fourth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fourth_incrs)),
        "fourth_bootstrap_increment_min": min(fourth_incrs),
        "fourth_bootstrap_increment_max": max(fourth_incrs),
        "fourth_bootstrap_increment_mean": fourth_mean,
        "fourth_bootstrap_increment_range":
            max(fourth_incrs) - min(fourth_incrs),
        "fourth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fourth_totals)),
        "fourth_bootstrap_x4_min": min(fourth_totals),
        "fourth_bootstrap_x4_max": max(fourth_totals),
        "fourth_bootstrap_x4_mean": fourth_mean_total,
        "fourth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, fourth_totals8)),
        "fourth_bootstrap_x8_min": min(fourth_totals8),
        "fourth_bootstrap_x8_max": max(fourth_totals8),
        "fourth_bootstrap_x8_mean":
            sum(fourth_totals8) / len(fourth_totals8),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "fourth_increment_ratio_vs_third_by_seed": dict(
            zip(SEEDS, fourth_ratios)),
        "fourth_increment_ratio_vs_third_min":
            min(fourth_ratios),
        "fourth_increment_ratio_vs_third_max":
            max(fourth_ratios),
        "fourth_increment_ratio_vs_third_mean":
            sum(fourth_ratios) / len(fourth_ratios),
        "fourth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SEEDS, fourth_d26_ratios)),
        "fourth_increment_ratio_vs_delta26_min":
            min(fourth_d26_ratios),
        "fourth_increment_ratio_vs_delta26_max":
            max(fourth_d26_ratios),
        "fourth_increment_ratio_vs_delta26_mean":
            sum(fourth_d26_ratios) / len(fourth_d26_ratios),
        "fourth_increment_mean_over_delta26_fourth_mean":
            ratio_of_means_vs_d26,
        "delta26_fourth_increment_by_seed": dict(
            (s, ROUND168_FOURTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_fourth_increment_mean": d26_fourth_mean,
        "delta26_fourth_x4_by_seed": dict(
            (s, ROUND168_FOURTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_fourth_x4_mean": d26_fourth_mean_total,
        "fourth_total_mean_over_delta26_fourth_total_mean":
            fourth_mean_total / d26_fourth_mean_total,
        "fourth_increment_mean_over_seed151_fourth_increment":
            ratio_vs_seed151,
        "seed151_fourth_increment": fourth_incrs[0],
        "fresh_seed_fourth_increments": fresh_incrs,
        "fresh_seed_fourth_increment_mean": fresh_mean,
        "fresh_seed_fourth_mean_over_seed151_fourth_increment":
            fresh_ratio_vs_seed151,
        "fresh_seed_fourth_totals": fresh_totals,
        "fresh_seed_fourth_total_mean": fresh_mean_total,
        "fourth_increment_grew_vs_third_on_seeds": grew_seeds,
        "fourth_increment_grew_vs_third_on_fresh_seeds": grew_fresh,
        "fourth_increment_fell_vs_third_on_seeds": fell_seeds,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in fourth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in fourth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in fourth_totals),
        "worst_usable_margin": USABLE - max(fourth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in fourth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in fourth_totals8),
        "worst_x8_over_relative_bar":
            max(fourth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_measured_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            4 + mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            4 + fresh_mean_pace_budget,
        "round185_budget_mean_refreshes": 25.7,
        "carried_error_share_of_fourth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_fourth_total"]
                for s in SEEDS])),
        "fourth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "fourth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed151_fourth_provenance": (
            "seed 151 is the Round 185 fourth config re-run "
            "this round (staged record e9_seed151_reproduction, "
            "gated against the Round 185 fourth staged record "
            "with drift 0.0); seeds 152-154 were measured fresh "
            "this round, each gated on its Round 184 "
            "second-multiseed and Round 185 third-multiseed "
            "staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the fourth bootstrap on the "
            "third-bootstrap output; no construction is "
            "mixed"),
    }
    if min(fourth_incrs) > 0:
        fourth_multiseed[
            "fourth_bootstrap_increment_max_over_min"] = (
            max(fourth_incrs) / min(fourth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seed_attempts[seed]
        verdicts["fourth_seed%d_fourth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_fourth_bootstrap"],
                      X4_MAX))
        verdicts["fourth_seed%d_fourth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_fourth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "fourth_seed%d_fourth_bootstrap_x8" % seed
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

    # ---- Chain-advance check, run live in the demo.
    # All three chained steps of every seed are verified
    # by measurement against the staged errors, and
    # the recomputed check is cross-checked against
    # the per-seed chain-advance record the staged
    # driver recorded at build time. A failure here
    # refuses to report the fourth numbers: a
    # mis-chained step must never ship silently.
    chain_advance = {}
    for seed in SEEDS:
        recomputed = _chain_advance_check_attempt(
            seed_attempts[seed])
        staged_rec = attempts[
            seed_attempts[seed]["attempt_key"]]["chain_advance"]
        staged_matches = (
            staged_rec.get("all_pass") is True
            and all(
                abs(staged_rec["steps"][name][
                    "diff_vs_previous_bootstrap"]
                    - recomputed["steps"][name][
                        "diff_vs_previous_bootstrap"])
                <= FLOAT_TOLERANCE
                for name in CHAIN_STEP_NAMES))
        chain_advance[seed] = {
            "recomputed": recomputed,
            "staged_record_all_pass": staged_rec.get("all_pass"),
            "staged_record_matches_recomputed": staged_matches,
            "staged_max_abs_diff_vs_previous":
                staged_rec["max_abs_diff_vs_previous"],
            "all_pass": recomputed["all_pass"] and staged_matches,
        }
    chain_advance_all_pass = all(
        chain_advance[s]["all_pass"] for s in SEEDS)
    chain_max_diff = max(
        chain_advance[s]["recomputed"]["max_abs_diff_vs_previous"]
        for s in SEEDS)
    if not chain_advance_all_pass:
        raise RuntimeError(
            "fourth multiseed chain-advance check FAILED on "
            "at least one seed: %r; a chained step did not "
            "take the previous bootstrap's output as its "
            "input, do not trust the fourth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: Round 185's 75.9 percent
    # fall is the claim under test. It settles as
    # systematic only if the fresh seeds also fall
    # against their own third increments; the
    # multi-seed mean is the number a fifth bootstrap
    # must be budgeted against. Growth and fall counts
    # come from direct increment comparison, not from
    # ratios: a ratio against a negative increment is
    # meaningless as a percent.
    if fell_fresh == 3:
        fall_claim = (
            "the 75.9 percent fall IS systematic: the "
            "fourth increment falls on all 3 fresh seeds")
        fall_claim_short = "systematic"
        systematic_word = "systematic"
    elif fell_fresh == 0:
        fall_claim = (
            "the 75.9 percent fall does NOT survive as "
            "a general claim: the fourth increment grows "
            "on all 3 fresh seeds")
        fall_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    else:
        fall_claim = (
            "the 75.9 percent fall does NOT survive as "
            "a general claim: the fourth increment falls "
            "on only %d of 3 fresh seeds" % fell_fresh)
        fall_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    if fell_fresh == 3:
        honest_reading = (
            "the honest reading is that the fall IS "
            "systematic: all three fresh seeds fall, and "
            "the fourth increment sits below the third "
            "increment on the multi-seed mean as well as "
            "on every seed.")
    elif fell_fresh == 0:
        honest_reading = (
            "the honest reading is that the fall does "
            "NOT hold at all: all three fresh seeds grow, "
            "so seed 151's 75.9 percent fall was a "
            "single-seed effect in the other direction.")
    else:
        honest_reading = (
            "the honest reading is that the direction is "
            "mixed: the fourth increment falls on %d of 3 "
            "fresh seeds, so seed 151's 75.9 percent "
            "fall was partly seed luck and the "
            "multi-seed mean (ratio %.2f vs seed 151) is "
            "the number to budget against, not the "
            "+0.00007713815 point."
            % (fell_fresh, ratio_vs_seed151))
    worst_fourth_seed = SEEDS[fourth_totals.index(
        max(fourth_totals))]
    spread_verdict = {
        "seed151_fourth_increment":
            ROUND185_FOURTH_FOURTH_BOOTSTRAP_INCREMENT,
        "seed151_fourth_increment_ratio_vs_third":
            fourth_ratios[0],
        "fresh_seed_fourth_increments": fresh_incrs,
        "fresh_seed_fourth_ratios_vs_third":
            fourth_ratios[1:],
        "fourth_increment_fell_on_fresh_seeds": fell_fresh,
        "fourth_increment_grew_on_fresh_seeds": 3 - fell_fresh,
        "verdict": (
            "%s - the multi-seed fourth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and "
            "the fourth totals %.4g to %.4g (mean %.4g); "
            "seed 151 %s %.1f percent (ratio %.2f), seed "
            "152 %s %.1f percent (ratio %.2f), seed 153 "
            "%s %.1f percent (ratio %.2f), and seed 154 "
            "%s %.1f percent (ratio %.2f). The ratio of "
            "the means vs the DELTA 2**26 fourth-increment "
            "mean is %.2f (mean DELTA 2**27 increment "
            "+%.4g vs mean DELTA 2**26 fourth increment "
            "+%.4g), so the fourth increment is %s %.1f "
            "percent vs DELTA 2**26 on the multi-seed "
            "mean, inside a %.4g spread. The four-seed "
            "mean sits %.2fx the seed-151 fourth increment "
            "(+%.4g vs +%.4g), and the fresh-seed mean "
            "+%.4g sits %.2fx seed 151. %s %d of 4 fourth "
            "totals cross the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and all four meet the "
            "relative bar on x^4 and x^8."
            % (fall_claim,
               min(fourth_incrs), max(fourth_incrs),
               max(fourth_incrs) - min(fourth_incrs),
               fourth_mean,
               min(fourth_totals), max(fourth_totals),
               fourth_mean_total,
               "fell" if fourth_incrs[0] < third_incrs[0]
               else "grew",
               abs(fourth_pcts[0]),
               fourth_ratios[0],
               "fell" if fourth_incrs[1] < third_incrs[1]
               else "grew",
               abs(fourth_pcts[1]),
               fourth_ratios[1],
               "fell" if fourth_incrs[2] < third_incrs[2]
               else "grew",
               abs(fourth_pcts[2]),
               fourth_ratios[2],
               "fell" if fourth_incrs[3] < third_incrs[3]
               else "grew",
               abs(fourth_pcts[3]),
               fourth_ratios[3],
               ratio_of_means_vs_d26,
               fourth_mean,
               d26_fourth_mean,
               "UP" if ratio_of_means_vs_d26 > 1.0 else "DOWN",
               100 * abs(ratio_of_means_vs_d26 - 1),
               max(fourth_incrs) - min(fourth_incrs),
               ratio_vs_seed151,
               fourth_mean,
               fourth_incrs[0],
               fresh_mean,
               fresh_ratio_vs_seed151,
               honest_reading,
               sum(1 for v in fourth_totals if v >= USABLE),
               max(fourth_totals),
               USABLE - max(fourth_totals))),
    }

    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the seed-151 point Round 185 reported.
    fresh_only = {
        "fresh_seed_fourth_increments": fresh_incrs,
        "fresh_seed_fourth_totals": fresh_totals,
        "fresh_seed_fourth_mean": fresh_mean,
        "fresh_seed_fourth_high": max(fresh_incrs),
        "fresh_seed_fourth_low": min(fresh_incrs),
        "fresh_seed_fourth_range":
            max(fresh_incrs) - min(fresh_incrs),
        "fresh_seed_fourth_worst_total": max(fresh_totals),
        "fresh_seed_fourth_mean_ratio_vs_seed151":
            fresh_ratio_vs_seed151,
        "fresh_seed_fourth_fell_on": fell_fresh,
        "fresh_seed_fourth_grew_on": 3 - fell_fresh,
        "fifth_budget_mean": fresh_mean,
        "fifth_budget_high": max(fresh_incrs),
        "fifth_budget_worst_total": max(fresh_totals),
    }

    next_lever = {
        "lever": (
            "a fifth-bootstrap probe on the DELTA 2**27 "
            "chained path, budgeted on the settled "
            "fourth-increment mean, on at least two seeds"),
        "why": (
            "the spread settles the fourth increment at "
            "mean +%.4g (range %.4g to %.4g) with the "
            "fall holding on %d of 3 fresh seeds "
            "(ratio of the means vs DELTA 2**26 %.2f) - "
            "so the next probe is a fifth bootstrap "
            "starting from the fourth output (worst total "
            "%.4g), with its increment expected near the "
            "settled fourth mean rather than near seed "
            "151's +%.4g, and a fifth total near %.4g "
            "to %.4g, still below the 0.01 bar. The "
            "budget at the mean pace is %.1f refreshes "
            "(crossing projected near bootstrap %.0f, "
            "against Round 185's %.1f on "
            "the third mean pace - but the per-seed range is "
            "%.1f to %.1f, so run the fifth bootstrap "
            "on seed %d (worst fourth total, shortest "
            "budget) and seed %d (longest budget) and "
            "let the spread, not one seed, set the pace"
            % (fourth_mean,
               min(fourth_incrs), max(fourth_incrs),
               fell_fresh,
               ratio_of_means_vs_d26,
               max(fourth_totals),
               fourth_incrs[0],
               max(fourth_totals) + fourth_mean,
               max(fourth_totals) + max(fourth_incrs),
               mean_pace_budget,
               4 + mean_pace_budget,
               25.7,
               min(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               max(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               worst_fourth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))])),
        "checks_that_must_hold": [
            "the fifth bootstrap starts from the fourth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the fifth bootstrap is run on at least two "
            "seeds, since the fourth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst fourth total) "
            "and seed %d (longest budget) are the "
            "informative pair"
            % (max(fourth_incrs) - min(fourth_incrs),
               worst_fourth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))]),
            "the fifth increment is compared against the "
            "settled fourth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (fourth_mean, fourth_incrs[0]),
        ],
        "caveat": (
            "the worst fourth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the third total, so the fifth-"
            "bootstrap budget must carry the worst "
            "total, not the mean; x^8 (worst %.4g, "
            "%.1f%% of its relative bar) is the channel "
            "to watch, and the own-noise decomposition "
            "is still single-seed (seed 151 only), so a "
            "multi-seed decomposition would settle the "
            "interaction term before the floor is trusted"
            % (max(fourth_totals),
               worst_fourth_seed,
               100 * seed_attempts[worst_fourth_seed][
                   "carried_error_share_of_fourth_total"],
               max(fourth_totals8),
               100 * max(fourth_totals8)
               / (SURVIVE_FRACTION * X8_MAX))),
    }
    conclusion = (
        "Multi-seed spread of the DELTA 2**27 fourth "
        "increment, seeds 151-154: the fourth increment "
        "spans %.4g to %.4g (range %.4g, mean +%.4g) "
        "and the fourth totals %.4g to %.4g (mean "
        "%.4g) - seed 151 %s %.1f percent (ratio %.2f), "
        "seed 152 %s %.1f percent (ratio %.2f), seed "
        "153 %s %.1f percent (ratio %.2f), and seed 154 "
        "%s %.1f percent (ratio %.2f), so the 75.9 "
        "percent fall is %s: the ratio of the means "
        "vs the DELTA 2**26 fourth-increment mean is "
        "%.2f, %s %.1f percent, the increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "fall was %s. The four-seed mean sits "
        "%.2fx the seed-151 point (+%.4g vs +%.4g). %d "
        "of 4 fourth totals cross the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and all four meet "
        "the relative bar on x^4 and x^8. The "
        "chain-advance check passed on all three chained "
        "steps of every seed (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. The reproduction gate "
        "held exactly: the seed-151 re-run matches the "
        "Round 185 fourth staged record on every value "
        "with drift 0.0, within the %g tolerance (max "
        "abs delta %.3g), and every seed's second "
        "bootstrap matches its Round 184 "
        "second-multiseed staged value (max abs delta "
        "%.3g) and every seed's third bootstrap matches "
        "its Round 185 third-multiseed staged value "
        "(max abs delta %.3g). Budget at the mean pace: "
        "%.1f refreshes remain, crossing projected near "
        "bootstrap %.0f, against Round 185's 25.7 "
        "on the third mean pace. Next lever: %s."
        % (min(fourth_incrs), max(fourth_incrs),
           max(fourth_incrs) - min(fourth_incrs),
           fourth_mean,
           min(fourth_totals), max(fourth_totals),
           fourth_mean_total,
           "fell" if fourth_incrs[0] < third_incrs[0]
           else "grew",
           abs(fourth_pcts[0]),
           fourth_ratios[0],
           "fell" if fourth_incrs[1] < third_incrs[1]
           else "grew",
           abs(fourth_pcts[1]),
           fourth_ratios[1],
           "fell" if fourth_incrs[2] < third_incrs[2]
           else "grew",
           abs(fourth_pcts[2]),
           fourth_ratios[2],
           "fell" if fourth_incrs[3] < third_incrs[3]
           else "grew",
           abs(fourth_pcts[3]),
           fourth_ratios[3],
           fall_claim_short,
           ratio_of_means_vs_d26,
           "up" if ratio_of_means_vs_d26 > 1.0 else "down",
           100 * abs(ratio_of_means_vs_d26 - 1),
           "rose" if ratio_of_means_vs_d26 > 1.0 else "fell",
           systematic_word,
           ratio_vs_seed151,
           fourth_mean,
           fourth_incrs[0],
           sum(1 for v in fourth_totals if v >= USABLE),
           max(fourth_totals), USABLE - max(fourth_totals),
           chain_max_diff,
           FLOAT_TOLERANCE,
           reproduction["max_abs_delta_vs_round185_fourth"],
           second_gate_max_delta,
           third_gate_max_delta,
           mean_pace_budget,
           4 + mean_pace_budget,
           next_lever["lever"]))
    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits": 27,
        "delta": 1 << 27,
        "bootstrap_modulus_bits":
            attempts["e9_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            attempts["e9_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            attempts["e9_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            attempts["e9_seed152"]["config"][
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
        "round185_fourth_seed151_reference": {
            "control_x4_error": ROUND185_FOURTH_CONTROL_X4,
            "control_x8_error": ROUND185_FOURTH_CONTROL_X8,
            "first_scaled_back_x4_error":
                ROUND185_FOURTH_FIRST_SCALED_BACK_X4,
            "pre_second_bootstrap_x4_error": ROUND185_FOURTH_PRE_B2_X4,
            "second_bootstrap_x4_error":
                ROUND185_FOURTH_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND185_FOURTH_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND185_FOURTH_SECOND_BOOTSTRAP_INCREMENT,
            "pre_third_bootstrap_x4_error": ROUND185_FOURTH_PRE_B3_X4,
            "third_bootstrap_x4_error":
                ROUND185_FOURTH_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                ROUND185_FOURTH_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                ROUND185_FOURTH_THIRD_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_second":
                ROUND185_FOURTH_CHAIN_DIFF_SECOND,
            "chain_advance_diff_third":
                ROUND185_FOURTH_CHAIN_DIFF_THIRD,
            "pre_fourth_bootstrap_x4_error":
                ROUND185_FOURTH_PRE_B4_X4,
            "fourth_bootstrap_x4_error":
                ROUND185_FOURTH_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                ROUND185_FOURTH_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                ROUND185_FOURTH_FOURTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_fourth":
                ROUND185_FOURTH_CHAIN_DIFF_FOURTH,
        },
        "round184_second_delta27_reference": {
            "second_bootstrap_increment_by_seed":
                dict(ROUND184_SECOND_INCREMENT_DELTA27),
            "second_bootstrap_x4_by_seed":
                dict(ROUND184_SECOND_X4_DELTA27),
            "second_bootstrap_x8_by_seed":
                dict(ROUND184_SECOND_X8_DELTA27),
        },
        "round168_fourth_delta26_reference": {
            "fourth_bootstrap_increment_by_seed":
                dict(ROUND168_FOURTH_INCREMENT_DELTA26),
            "fourth_bootstrap_x4_by_seed":
                dict(ROUND168_FOURTH_X4_DELTA26),
            "fourth_increment_mean": d26_fourth_mean,
            "fourth_x4_mean": d26_fourth_mean_total,
        },
        "round183_bootstrap2_own_noise":
            ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        "fourth_multiseed": fourth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round185_fourth": reproduction,
        "second_bootstrap_gate_vs_round184": second_gate,
        "second_gate_all_pass": second_gate_all_pass,
        "third_bootstrap_gate_vs_round185": third_gate,
        "third_gate_all_pass": third_gate_all_pass,
        "references_match_round185_staged": (
            loaded_fourth_match and loaded_chain_match
            and loaded_third_match and loaded_second_match),
        "spread_verdict": spread_verdict,
        "fresh_seed_only": fresh_only,
        "chain_advance_all_pass": chain_advance_all_pass,
        "chain_advance": chain_advance,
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
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_fourth_bootstrap_delta27_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_fourth_bootstrap_delta27_multiseed_demo()


if __name__ == "__main__":
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
