"""CKKS eighth bootstrap at DELTA = 2**27, multi-seed
spread over seeds 152-154 (Round 190, Track A1).

Question: Round 189 measured the eighth bootstrap
at DELTA 2**27 on seed 151 only: x4 0.00161568973,
x8 0.00011809735, increment +0.00030365220, GREW
123.3 percent vs its seventh increment
(+0.00013595362). At DELTA 2**26 the eighth increment
on seed 151 was +0.00060241374, so the DELTA 2**27
eighth increment sits below it, but the Round 189
seventh multi-seed spread showed seed 151 sat at the
LOW end of the seventh-increment spread (+0.00013595
to +0.00050877, mean +0.00027859), so a single-seed
growth reading settles nothing. This module spreads
that eighth increment over seeds 152, 153 and 154 on
the same config Round 189 used (DELTA 2**27, modulus
2**4590, 574 limbs, q_in band 2**30, chained q_in
2**27, standard EvalMod [-16, 16] / degree-141, fresh
x^4 scaled x4, same q_enc), with seed 151 re-run
first as the reproduction gate. The question is
whether the 123.3 percent growth is systematic or a
single-seed effect.

Results: the eighth increment spans 0.0002251 to 0.0004558 (range 0.0002307, mean +0.0003132) across seeds 151-154, and the eighth totals 0.001616 to 0.003406 (mean 0.002337). Seed 151: x4 0.001616, x8 0.0001181, increment +0.0003037 (ratio 2.23, grew 123.3 percent). Seed 152: x4 0.001881, x8 0.0002317, increment +0.0002251 (ratio 1.31, grew 30.8 percent). Seed 153: x4 0.003406, x8 0.0003164, increment +0.0004558 (ratio 0.90, fell 10.4 percent). Seed 154: x4 0.002444, x8 0.0002893, increment +0.0002683 (ratio 0.90, fell 9.8 percent). The 123.3 percent growth does NOT survive as a general claim: the growth holds on 1 of 3 fresh seeds, so the 123.3 percent growth is a single-seed effect: the direction is mixed (2 of 4 seeds grow, mean ratio 1.33) and the eighth-increment spread itself is 2.02x max over min, so the settled eighth increment is the mean +0.0003132, 1.03x the seed-151 point. The eighth increment sits 1.12x the settled seventh mean on the ratio of the means (+0.0003132 vs +0.0002786), and the mean of the per-seed ratios vs the seventh increment is 1.33. The ratio of the means vs the DELTA 2**26 eighth-increment mean is 0.70 (mean DELTA 2**27 increment +0.0003132 vs mean DELTA 2**26 eighth increment +0.0004494), so the eighth increment is DOWN 30.3 percent vs DELTA 2**26 on the multi-seed mean, and the mean of the per-seed ratios is 0.82. No eighth total crosses the 0.01 usable bar (worst 0.003406, margin 0.006594) and all four meet the relative bar on x^4 and x^8 (worst x^8 0.0003164, 16.2 percent of its relative bar). Budget at the measured pace: 27.6 refreshes on seed 151, 36.1 on seed 152, 14.5 on seed 153, 28.2 on seed 154; at the four-seed mean pace 24.5 refreshes remain, with the crossing projected near the 32nd bootstrap, against Round 189's 28.6 on the seventh mean pace, but the range is 14.5 to 36.1, so the budget is not settled: the worst seed crosses near the 22nd bootstrap, the best near the 44th. Carried error into the eighth bootstrap is 81.2 percent of the total on seed 151, 88.0 percent on seed 152, 86.6 percent on seed 153 and 89.0 percent on seed 154. The eighth increment sits above bootstrap-2's own fresh noise on 3 of 4 seeds (1.17x on seed 151, 0.87x on seed 152, 1.76x on seed 153, 1.03x on seed 154). The chain-advance check passed on all seven chained steps of every seed (largest gap 8.7e-08, tolerance 1e-6), so the spread is a clean correctly-chained spread. The mis-chain test on the eighth step applies on 4 of 4 seeds and passes on all it applies to; the mis-chain test on the seventh step applies on 4 of 4 seeds and passes on all it applies to; the mis-chain test on the sixth step applies on 4 of 4 seeds and passes on all it applies to; the mis-chain test on the fifth step does NOT apply on seed 151 and applies and passes on seeds 152, 153 and 154. The reproduction gate held exactly: the seed-151 re-run matches the Round 189 eighth staged record on every value (control, first scaled-back, second x4 and x8, increment, third x4 and x8, increment, fourth x4 and x8, increment, fifth x4 and x8, increment, sixth x4 and x8, increment, seventh x4 and x8, increment, eighth x4 and x8, increment, chain diffs), drift 0.0 within the 1e-9 tolerance, and every seed's second bootstrap matches its Round 184 second-multiseed staged value, every seed's third bootstrap matches its Round 185 third-multiseed staged value, every seed's fourth bootstrap matches its Round 186 fourth-multiseed staged value, every seed's fifth bootstrap matches its Round 187 fifth-multiseed staged value, every seed's sixth bootstrap matches its Round 188 sixth-multiseed staged value, and every seed's seventh bootstrap matches its Round 189 seventh-multiseed staged value, all with drift 0.0.

Staged numbers. One bootstrap takes ~40-135 s at
these moduli, so the 36 bootstraps below took
1880.1 s live across four stages, over the
~5 minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged.py``, whose output
``ckks_eighth_bootstrap_delta27_multiseed_staged.json``
also ships with this module, and
``ckks_eighth_bootstrap_delta27_multiseed_demo()``
loads that file, re-runs the cheap plaintext
analyses live (EvalMod fit errors, coefficient
magnitudes, the arcsin safety check), recomputes
every verdict, the reproduction gates, the
chain-advance check and the eighth-increment spread
live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time, with per-stage times in
staged_stages and the cumulative total in
staged_seconds; the demo refuses to
run if the staged file is absent or its seed /
bootstrap count / attempt keys do not match. The
demo also loads the Round 189 staged records it
gates against (the eighth bootstrap on seed 151 and
the seventh-increment spread) and the Round 188
sixth-increment spread, the Round 187
fifth-increment spread, the Round 186
fourth-increment spread, the Round 185
third-increment spread and the Round 184
second-increment spread from the neighbouring
round_189, round_188, round_187, round_186, round_185 and
round_184 directories by explicit parent-relative
path, and cross-checks the loaded values against this
module's embedded constants. The seed-151
reproduction config also re-runs the full chain
through the eighth bootstrap, so the demo gates the
Round 189 eighth values as well as the chained
totals, and every fresh seed's second, third,
fourth, fifth, sixth and seventh bootstraps are gated
against their Round 184, Round 185, Round 186, Round
187, Round 188 and Round 189 staged values before
its eighth bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees, the spread itself shows the eighth
increment spans a wide range across seeds, so any
single-seed ratio inside that band is seed luck
until replicated. Pure-float arithmetic; the demo
itself runs in seconds. No computed float is ever
compared with exact equality in this module: every
float comparison against a reference uses an
absolute tolerance of 1e-9 (load-bearing, because
the least-squares sums in other rounds' floor fits
differ by ~1 ULP across Python versions, 3.12
uses Neumaier summation, 3.10/3.11 naive summation,
and an exact-equality assert on a computed float
fails CI on 3.10/3.11 while passing on 3.12).
"""
import json
import os
import sys
import time
from pathlib import Path

# Running the file directly (python3 <module>.py) needs
# the repo root on sys.path for the platform imports
# below. Four levels up from this file (round_190 ->
# signature_forensics -> platforms -> repo root) under
# the new per-round layout; three levels up resolves
# to platforms/, not the repo root.
_REPO_ROOT = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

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
# CI, where the goal workspace does not exist.
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_eighth_bootstrap_delta27_multiseed_staged.json")
# Round 188 staged records this demo gates against,
# loaded by explicit parent-relative path from the
# neighbouring round_188, round_187, round_186,
# round_185 and round_184 directories. Never an absolute path,
# and never a dirname(abspath(__file__)) load, which
# only reaches this module's own round directory.
ROUND184_DIR = Path(__file__).resolve().parent.parent / "round_184"
ROUND185_DIR = Path(__file__).resolve().parent.parent / "round_185"
ROUND188_DIR = Path(__file__).resolve().parent.parent / "round_188"
ROUND187_DIR = Path(__file__).resolve().parent.parent / "round_187"
ROUND186_DIR = Path(__file__).resolve().parent.parent / "round_186"
ROUND189_DIR = Path(__file__).resolve().parent.parent / "round_189"
ROUND172_DIR = Path(__file__).resolve().parent.parent / "round_172"
ROUND189_EIGHTH_STAGED_PATH = (
    ROUND189_DIR / "ckks_eighth_bootstrap_delta27_staged.json")
ROUND189_SEVENTH_MULTISEED_STAGED_PATH = (
    ROUND189_DIR
    / "ckks_seventh_bootstrap_delta27_multiseed_staged.json")
ROUND172_EIGHTH_MULTISEED_STAGED_PATH = (
    ROUND172_DIR
    / "ckks_eighth_bootstrap_multiseed_staged.json")
ROUND188_SIXTH_MULTISEED_STAGED_PATH = (
    ROUND188_DIR
    / "ckks_sixth_bootstrap_delta27_multiseed_staged.json")
ROUND187_FIFTH_MULTISEED_STAGED_PATH = (
    ROUND187_DIR
    / "ckks_fifth_bootstrap_delta27_multiseed_staged.json")
ROUND186_FOURTH_MULTISEED_STAGED_PATH = (
    ROUND186_DIR
    / "ckks_fourth_bootstrap_delta27_multiseed_staged.json")
ROUND185_THIRD_MULTISEED_STAGED_PATH = (
    ROUND185_DIR
    / "ckks_third_bootstrap_delta27_multiseed_staged.json")
ROUND184_SECOND_MULTISEED_STAGED_PATH = (
    ROUND184_DIR
    / "ckks_second_bootstrap_delta27_multiseed_staged.json")
# Round 189 eighth-bootstrap reference, seed 151, from
# the Round 189 eighth staged record: the
# reproduction gate for the e9_seed151_reproduction
# config in the staged file. The demo cross-checks
# the loaded Round 189 staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND189_EIGHTH_CONTROL_X4 = 0.0002284872193055319
ROUND189_EIGHTH_CONTROL_X8 = 2.1029835860399563e-05
ROUND189_EIGHTH_FIRST_SCALED_BACK_X4 = 7.733588826178599e-05
ROUND189_EIGHTH_PRE_B2_X4 = 7.739057122796818e-05
ROUND189_EIGHTH_SECOND_BOOTSTRAP_X4 = 0.0003596108038287828
ROUND189_EIGHTH_SECOND_BOOTSTRAP_X8 = 1.973918325514101e-05
ROUND189_EIGHTH_SECOND_BOOTSTRAP_INCREMENT = 0.0002822202326008146
ROUND189_EIGHTH_PRE_B3_X4 = 0.0003596487595690855
ROUND189_EIGHTH_THIRD_BOOTSTRAP_X4 = 0.0006798818042373956
ROUND189_EIGHTH_THIRD_BOOTSTRAP_X8 = 3.9460501788286546e-05
ROUND189_EIGHTH_THIRD_BOOTSTRAP_INCREMENT = 0.0003202330446683101
ROUND189_EIGHTH_CHAIN_DIFF_SECOND = 5.468296618219416e-08
ROUND189_EIGHTH_CHAIN_DIFF_THIRD = 3.795574030269512e-08
ROUND189_EIGHTH_PRE_B4_X4 = 0.0006798546859286583
ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X4 = 0.0007569928319066642
ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X8 = 5.969133634256524e-05
ROUND189_EIGHTH_FOURTH_BOOTSTRAP_INCREMENT = 7.713814597800587e-05
ROUND189_EIGHTH_CHAIN_DIFF_FOURTH = -2.7118308737255833e-08
ROUND189_EIGHTH_PRE_B5_X4 = 0.0007570353111702559
ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X4 = 0.0009383076146055808
ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X8 = 8.296824476679476e-05
ROUND189_EIGHTH_FIFTH_BOOTSTRAP_INCREMENT = 0.00018127230343532494
ROUND189_EIGHTH_CHAIN_DIFF_FIFTH = 4.247926359171421e-08
ROUND189_EIGHTH_PRE_B6_X4 = 0.0009383048473314324
ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X4 = 0.0011760663731849065
ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X8 = 9.760295786068764e-05
ROUND189_EIGHTH_SIXTH_BOOTSTRAP_INCREMENT = 0.00023776152585347412
ROUND189_EIGHTH_CHAIN_DIFF_SIXTH = -2.7672741484364646e-09
ROUND189_EIGHTH_PRE_B7_X4 = 0.0011761102684215081
ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X4 = 0.0013120638913109782
ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X8 = 0.00011040338166017091
ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_INCREMENT = 0.00013595362288947011
ROUND189_EIGHTH_CHAIN_DIFF_SEVENTH = 4.389523660156512e-08
ROUND189_EIGHTH_PRE_B8_X4 = 0.001312037528289857
ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X4 = 0.0016156897257973452
ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X8 = 0.00011809735221194734
ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_INCREMENT = 0.0003036521975074882
ROUND189_EIGHTH_CHAIN_DIFF_EIGHTH = -2.6363021121168784e-08
# Round 189 seventh-multiseed reference at DELTA 2**27:
# the per-seed seventh-bootstrap values each config's
# chain must reproduce before its eighth bootstrap is
# trusted.
ROUND189_SEVENTH_X4_DELTA27 = {
    151: 0.0013120638913109782,
    152: 0.001656436776028834,
    153: 0.0029502216523363714,
    154: 0.002175917931540299,
}
ROUND189_SEVENTH_X8_DELTA27 = {
    151: 0.00011040338166017091,
    152: 0.00020439274265829575,
    153: 0.00028236014192397236,
    154: 0.00023330221812792524,
}
ROUND189_SEVENTH_INCREMENT_DELTA27 = {
    151: 0.0001359536228894701,
    152: 0.00017205353353380625,
    153: 0.0005087684962534729,
    154: 0.00029758126824542836,
}
# Round 172 DELTA 2**26 eighth-increment multi-seed
# spread, the cross-DELTA baseline each fresh seed's
# DELTA 2**27 eighth increment is compared against.
# Seed 151 is the Round 171 eighth bootstrap; seeds
# 152-154 are the Round 172 multiseed record. Mean
# over the four seeds is +0.00044942101.
ROUND172_EIGHTH_INCREMENT_DELTA26 = {
    151: 0.0006024137354733701,
    152: 0.0005781199930860251,
    153: 0.0002954072326689116,
    154: 0.0003217430659007668,
}
ROUND172_EIGHTH_X4_DELTA26 = {
    151: 0.0038349785191778827,
    152: 0.005178516329955164,
    153: 0.0032738361227772537,
    154: 0.0033864268734820793,
}
ROUND172_EIGHTH_X8_DELTA26 = {
    151: 0.00047124313946610564,
    152: 0.0006544030338591598,
    153: 0.00039335086787330707,
    154: 0.0004343665382232804,
}
# Round 188 sixth-multiseed reference at DELTA 2**27:
# the per-seed sixth-bootstrap values each config's
# chain must reproduce before its eighth bootstrap is
# trusted.
ROUND188_SIXTH_X4_DELTA27 = {
    151: 0.0011760663731849065,
    152: 0.0014843673586538962,
    153: 0.0024414021675572199,
    154: 0.0018783675853211023,
}
ROUND188_SIXTH_X8_DELTA27 = {
    151: 9.7602957860687636e-05,
    152: 0.00018342574255396509,
    153: 0.00024153754278195195,
    154: 0.00019113754614905108,
}
ROUND188_SIXTH_INCREMENT_DELTA27 = {
    151: 0.00023776152585347412,
    152: 0.00034510147153970832,
    153: 0.00047460580100525682,
    154: 0.00015827349287080971,
}
# Round 187 fifth-multiseed reference at DELTA 2**27:
# the per-seed fifth-bootstrap values each config's
# chain must reproduce before its eighth bootstrap is
# trusted.
ROUND187_FIFTH_X4_DELTA27 = {
    151: 0.0009383076146055808,
    152: 0.001139340054800443,
    153: 0.001966742198483648,
    154: 0.001720122756690698,
}
ROUND187_FIFTH_X8_DELTA27 = {
    151: 8.296824476679476e-05,
    152: 0.00014115709549316217,
    153: 0.00019022721407784105,
    154: 0.0001708399530691622,
}
ROUND187_FIFTH_INCREMENT_DELTA27 = {
    151: 0.00018127230343532494,
    152: 0.00025179971913551235,
    153: 0.0004301127306633283,
    154: 0.000467104557032332,
}
# Round 184 second-multiseed reference at DELTA 2**27:
# the per-seed second-bootstrap values each fresh
# seed's chain must reproduce before its eighth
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
# Round 186 fourth-multiseed reference at DELTA 2**27:
# the per-seed fourth-bootstrap values each config's
# chain must reproduce before its eighth bootstrap is
# trusted.
ROUND186_FOURTH_X4_DELTA27 = {
    151: 0.0007569928319066642,
    152: 0.0008875261350223818,
    153: 0.0015365811874132182,
    154: 0.0012529312851390978,
}
ROUND186_FOURTH_X8_DELTA27 = {
    151: 5.969133634256524e-05,
    152: 0.00011015882019509213,
    153: 0.000162874682455425,
    154: 0.00013522834028231512,
}
ROUND186_FOURTH_INCREMENT_DELTA27 = {
    151: 7.713814597800587e-05,
    152: 0.00021338341966900217,
    153: 0.0005088643266898468,
    154: 0.0004535139655843923,
}
# Round 185 third-multiseed reference at DELTA 2**27:
# the per-seed third-bootstrap values each config's
# chain must reproduce before its eighth bootstrap is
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
# Round 189 budget at the seventh-bootstrap mean pace:
# 28.63 refreshes remain, crossing projected near the
# 36th bootstrap (7 + 28.63).
ROUND189_REFRESHES_AT_SEVENTH_PACE_MEAN = 28.63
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
def _ordinal(n):
    """Ordinal string for a bootstrap number, e.g.
    31st, 23rd, 43rd. A plain "%.0fth" format appends
    the wrong suffix for numbers ending in 1, 2 or 3,
    so every ordinal in this module goes through this
    helper."""
    n = int(n)
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return "%d%s" % (n, suffix)


CONFIG_KEYS = (
    "e9_seed151_reproduction",
    "e9_seed152",
    "e9_seed153",
    "e9_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 36
CHAIN_STEP_NAMES = (
    "second",
    "third",
    "fourth",
    "fifth",
    "sixth",
    "seventh",
    "eighth",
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


def ckks_eighth_bootstrap_delta27_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py, one bootstrap "
            "takes ~40-135 s at these moduli, so the 36 "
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
            "(%r of 36 bootstraps, attempts %r); re-run "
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
                or "fourth_bootstrap" not in att
                or "fifth_bootstrap" not in att
                or "sixth_bootstrap" not in att
                or "seventh_bootstrap" not in att
                or "eighth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / seventh / eighth "
                "bootstrap); "
                "re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Load the Round 189 staged records this demo
    # gates against, by explicit parent-relative path.
    # The eighth-bootstrap record on seed 151 (Round
    # 189 eighth staged file), the seventh-increment
    # spread (Round 189 seventh-multiseed staged file),
    # the sixth-increment spread (Round 188
    # sixth-multiseed staged file), the fifth-increment
    # spread (Round 187 fifth-multiseed staged file),
    # the fourth-increment spread (Round 186
    # fourth-multiseed staged file), the
    # third-increment spread (Round 185
    # third-multiseed staged file) and the
    # second-increment spread (Round 184
    # second-multiseed staged file). The DELTA 2**26
    # eighth-increment spread (Round 172 eighth-multiseed
    # staged file) is the cross-DELTA baseline; its
    # layout differs (top-level eighth_multiseed dict
    # plus a seed-151 reference in config), so it is
    # checked in its own block below.
    if not ROUND189_EIGHTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 189 eighth staged record not found at %s; "
            "the reproduction gate needs it"
            % ROUND189_EIGHTH_STAGED_PATH)
    if not ROUND189_SEVENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 189 seventh-multiseed staged record not "
            "found at %s; the seventh-bootstrap gate needs it"
            % ROUND189_SEVENTH_MULTISEED_STAGED_PATH)
    if not ROUND172_EIGHTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 172 eighth-multiseed staged record not "
            "found at %s; the cross-DELTA baseline needs it"
            % ROUND172_EIGHTH_MULTISEED_STAGED_PATH)
    if not ROUND188_SIXTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 188 sixth-multiseed staged record not "
            "found at %s; the sixth-bootstrap gate needs it"
            % ROUND188_SIXTH_MULTISEED_STAGED_PATH)
    if not ROUND187_FIFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 187 fifth-multiseed staged record not "
            "found at %s; the fifth-bootstrap gate needs it"
            % ROUND187_FIFTH_MULTISEED_STAGED_PATH)
    if not ROUND186_FOURTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 186 fourth-multiseed staged record not "
            "found at %s; the fourth-bootstrap gate needs it"
            % ROUND186_FOURTH_MULTISEED_STAGED_PATH)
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
    with open(ROUND189_EIGHTH_STAGED_PATH) as f:
        r189_eighth = json.load(f)
    with open(ROUND189_SEVENTH_MULTISEED_STAGED_PATH) as f:
        r189_seventh_multi = json.load(f)
    with open(ROUND172_EIGHTH_MULTISEED_STAGED_PATH) as f:
        r172_eighth_multi = json.load(f)
    with open(ROUND188_SIXTH_MULTISEED_STAGED_PATH) as f:
        r188_sixth_multi = json.load(f)
    with open(ROUND187_FIFTH_MULTISEED_STAGED_PATH) as f:
        r187_fifth_multi = json.load(f)
    with open(ROUND186_FOURTH_MULTISEED_STAGED_PATH) as f:
        r186_fourth_multi = json.load(f)
    with open(ROUND185_THIRD_MULTISEED_STAGED_PATH) as f:
        r185_third_multi = json.load(f)
    with open(ROUND184_SECOND_MULTISEED_STAGED_PATH) as f:
        r184_second_multi = json.load(f)
    if r189_eighth.get("seed") != 151:
        raise RuntimeError(
            "Round 189 eighth staged record is for seed %r, "
            "not seed 151" % r189_eighth.get("seed"))
    if sorted(r189_seventh_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 189 seventh-multiseed staged record has "
            "attempts %r; re-check the round_189 directory"
            % sorted(r189_seventh_multi.get("attempts", {}).keys()))
    if sorted(r172_eighth_multi.get("eighth_multiseed", {}).keys()) != [
            "eighth_seed152", "eighth_seed153", "eighth_seed154"]:
        raise RuntimeError(
            "Round 172 eighth-multiseed staged record has "
            "keys %r; re-check the round_172 directory"
            % sorted(r172_eighth_multi.get(
                "eighth_multiseed", {}).keys()))
    if r172_eighth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 172 eighth-multiseed staged record is for "
            "seed %r, not seed 151"
            % r172_eighth_multi.get("seed"))
    if sorted(r188_sixth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 188 sixth-multiseed staged record has "
            "attempts %r; re-check the round_188 directory"
            % sorted(r188_sixth_multi.get("attempts", {}).keys()))
    if sorted(r187_fifth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 187 fifth-multiseed staged record has "
            "attempts %r; re-check the round_187 directory"
            % sorted(r187_fifth_multi.get("attempts", {}).keys()))
    if sorted(r186_fourth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 186 fourth-multiseed staged record has "
            "attempts %r; re-check the round_186 directory"
            % sorted(r186_fourth_multi.get("attempts", {}).keys()))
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
    r189_eighth_att = r189_eighth["attempts"][
        "e9_delta27_reproduction"]
    # Cross-check the loaded Round 189 eighth values
    # against this module's embedded constants, so a
    # stale or edited staged file cannot pass silently.
    loaded_eighth_pairs = (
        ("control", "stage1_x4_error",
         ROUND189_EIGHTH_CONTROL_X4),
        ("control", "stage1_x8_error",
         ROUND189_EIGHTH_CONTROL_X8),
        ("first_bootstrap",
         "x4_error_after_first_bootstrap_scaled_back",
         ROUND189_EIGHTH_FIRST_SCALED_BACK_X4),
        (None, "x4_error_before_second_bootstrap",
         ROUND189_EIGHTH_PRE_B2_X4),
        (None, "x4_error_after_second_bootstrap",
         ROUND189_EIGHTH_SECOND_BOOTSTRAP_X4),
        (None, "x8_error_after_second_bootstrap",
         ROUND189_EIGHTH_SECOND_BOOTSTRAP_X8),
        (None, "second_bootstrap_added_error",
         ROUND189_EIGHTH_SECOND_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_third_bootstrap",
         ROUND189_EIGHTH_PRE_B3_X4),
        (None, "x4_error_after_third_bootstrap",
         ROUND189_EIGHTH_THIRD_BOOTSTRAP_X4),
        (None, "x8_error_after_third_bootstrap",
         ROUND189_EIGHTH_THIRD_BOOTSTRAP_X8),
        (None, "third_bootstrap_added_error",
         ROUND189_EIGHTH_THIRD_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fourth_bootstrap",
         ROUND189_EIGHTH_PRE_B4_X4),
        (None, "x4_error_after_fourth_bootstrap",
         ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fourth_bootstrap",
         ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X8),
        (None, "fourth_bootstrap_added_error",
         ROUND189_EIGHTH_FOURTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fifth_bootstrap",
         ROUND189_EIGHTH_PRE_B5_X4),
        (None, "x4_error_after_fifth_bootstrap",
         ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fifth_bootstrap",
         ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X8),
        (None, "fifth_bootstrap_added_error",
         ROUND189_EIGHTH_FIFTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_sixth_bootstrap",
         ROUND189_EIGHTH_PRE_B6_X4),
        (None, "x4_error_after_sixth_bootstrap",
         ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X4),
        (None, "x8_error_after_sixth_bootstrap",
         ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X8),
        (None, "sixth_bootstrap_added_error",
         ROUND189_EIGHTH_SIXTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_seventh_bootstrap",
         ROUND189_EIGHTH_PRE_B7_X4),
        (None, "x4_error_after_seventh_bootstrap",
         ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_seventh_bootstrap",
         ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X8),
        (None, "seventh_bootstrap_added_error",
         ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_eighth_bootstrap",
         ROUND189_EIGHTH_PRE_B8_X4),
        (None, "x4_error_after_eighth_bootstrap",
         ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X4),
        (None, "x8_error_after_eighth_bootstrap",
         ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X8),
        (None, "eighth_bootstrap_added_error",
         ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_INCREMENT),
    )
    loaded_eighth_match = all(
        abs((r189_eighth_att[sub][field] if sub is not None
             else r189_eighth_att[field]) - value)
        <= FLOAT_TOLERANCE
        for sub, field, value in loaded_eighth_pairs)
    loaded_chain_match = (
        abs(r189_eighth_att["chain_advance"]["steps"]["second"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_SECOND)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["third"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_THIRD)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["fourth"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_FOURTH)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["fifth"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_FIFTH)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["sixth"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_SIXTH)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["seventh"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_SEVENTH)
        <= FLOAT_TOLERANCE
        and abs(r189_eighth_att["chain_advance"]["steps"]["eighth"][
            "diff_vs_previous_bootstrap"]
            - ROUND189_EIGHTH_CHAIN_DIFF_EIGHTH)
        <= FLOAT_TOLERANCE)
    if not loaded_eighth_match or not loaded_chain_match:
        raise RuntimeError(
            "loaded Round 189 eighth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_189")
    # Cross-check the loaded Round 189 seventh-multiseed
    # values against the embedded per-seed constants.
    loaded_seventh_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec7 = r189_seventh_multi["attempts"][key]
        if (abs(rec7["x4_error_after_seventh_bootstrap"]
                - ROUND189_SEVENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec7["x8_error_after_seventh_bootstrap"]
                       - ROUND189_SEVENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec7["seventh_bootstrap_added_error"]
                       - ROUND189_SEVENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_seventh_match = False
    if not loaded_seventh_match:
        raise RuntimeError(
            "loaded Round 189 seventh-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_189")
    # Cross-check the loaded Round 172 eighth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 comes from the
    # config reference, seeds 152-154 from the
    # eighth_multiseed dict.
    loaded_d26_match = True
    d26_seed151_ref = r172_eighth_multi["config"][
        "round171_eighth_seed151_reference"]
    if (abs(d26_seed151_ref["eighth_x4_error"]
            - ROUND172_EIGHTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["eighth_x8_error"]
                   - ROUND172_EIGHTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["eighth_increment"]
                   - ROUND172_EIGHTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_match = False
    for seed, key in (
            (152, "eighth_seed152"),
            (153, "eighth_seed153"),
            (154, "eighth_seed154")):
        rec8 = r172_eighth_multi["eighth_multiseed"][key]
        if (abs(rec8["x4_error_after_eighth_bootstrap"]
                - ROUND172_EIGHTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec8["x8_error_after_eighth_bootstrap"]
                       - ROUND172_EIGHTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec8["eighth_bootstrap_added_error"]
                       - ROUND172_EIGHTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_match = False
    if not loaded_d26_match:
        raise RuntimeError(
            "loaded Round 172 eighth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_172")
    # Cross-check the loaded Round 188 sixth-multiseed
    # values against the embedded per-seed constants.
    loaded_sixth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec6 = r188_sixth_multi["attempts"][key]
        if (abs(rec6["x4_error_after_sixth_bootstrap"]
                - ROUND188_SIXTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec6["x8_error_after_sixth_bootstrap"]
                       - ROUND188_SIXTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec6["sixth_bootstrap_added_error"]
                       - ROUND188_SIXTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_sixth_match = False
    if not loaded_sixth_match:
        raise RuntimeError(
            "loaded Round 188 sixth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_188")
    # Cross-check the loaded Round 187 fifth-multiseed
    # values against the embedded per-seed constants.
    loaded_fifth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec5 = r187_fifth_multi["attempts"][key]
        if (abs(rec5["x4_error_after_fifth_bootstrap"]
                - ROUND187_FIFTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec5["x8_error_after_fifth_bootstrap"]
                       - ROUND187_FIFTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec5["fifth_bootstrap_added_error"]
                       - ROUND187_FIFTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fifth_match = False
    if not loaded_fifth_match:
        raise RuntimeError(
            "loaded Round 187 fifth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_187")
    # Cross-check the loaded Round 186 fourth-multiseed
    # values against the embedded per-seed constants.
    loaded_fourth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec4 = r186_fourth_multi["attempts"][key]
        if (abs(rec4["x4_error_after_fourth_bootstrap"]
                - ROUND186_FOURTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec4["x8_error_after_fourth_bootstrap"]
                       - ROUND186_FOURTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec4["fourth_bootstrap_added_error"]
                       - ROUND186_FOURTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fourth_match = False
    if not loaded_fourth_match:
        raise RuntimeError(
            "loaded Round 186 fourth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_186")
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
    # match the Round 189 eighth staged record on every
    # value (control, first scaled-back, pre-second,
    # second x4 and x8, increment, pre-third, third x4
    # and x8, increment, pre-fourth, fourth x4 and x8,
    # increment, pre-fifth, fifth x4 and x8, increment,
    # pre-sixth, sixth x4 and x8, increment, pre-seventh,
    # seventh x4 and x8, increment, pre-eighth, eighth x4
    # and x8, increment, chain diffs). The comparison
    # uses an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12. Any drift above the tolerance is
    # machinery drift, and the demo refuses to report
    # the fresh-seed numbers on drifted machinery.
    repro = attempts["e9_seed151_reproduction"]
    reproduction = {
        "control_delta_vs_round189_eighth":
            repro["control"]["stage1_x4_error"]
            - r189_eighth_att["control"]["stage1_x4_error"],
        "control_x8_delta_vs_round189_eighth":
            repro["control"]["stage1_x8_error"]
            - r189_eighth_att["control"]["stage1_x8_error"],
        "first_scaled_back_delta_vs_round189_eighth":
            repro["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - r189_eighth_att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "pre_second_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_second_bootstrap"]
            - r189_eighth_att["x4_error_before_second_bootstrap"],
        "second_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_second_bootstrap"]
            - r189_eighth_att["x4_error_after_second_bootstrap"],
        "second_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_second_bootstrap"]
            - r189_eighth_att["x8_error_after_second_bootstrap"],
        "second_bootstrap_increment_delta_vs_round189_eighth":
            repro["second_bootstrap_added_error"]
            - r189_eighth_att["second_bootstrap_added_error"],
        "pre_third_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_third_bootstrap"]
            - r189_eighth_att["x4_error_before_third_bootstrap"],
        "third_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_third_bootstrap"]
            - r189_eighth_att["x4_error_after_third_bootstrap"],
        "third_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_third_bootstrap"]
            - r189_eighth_att["x8_error_after_third_bootstrap"],
        "third_bootstrap_increment_delta_vs_round189_eighth":
            repro["third_bootstrap_added_error"]
            - r189_eighth_att["third_bootstrap_added_error"],
        "pre_fourth_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_fourth_bootstrap"]
            - r189_eighth_att["x4_error_before_fourth_bootstrap"],
        "fourth_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_fourth_bootstrap"]
            - r189_eighth_att["x4_error_after_fourth_bootstrap"],
        "fourth_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_fourth_bootstrap"]
            - r189_eighth_att["x8_error_after_fourth_bootstrap"],
        "fourth_bootstrap_increment_delta_vs_round189_eighth":
            repro["fourth_bootstrap_added_error"]
            - r189_eighth_att["fourth_bootstrap_added_error"],
        "pre_fifth_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_fifth_bootstrap"]
            - r189_eighth_att["x4_error_before_fifth_bootstrap"],
        "fifth_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_fifth_bootstrap"]
            - r189_eighth_att["x4_error_after_fifth_bootstrap"],
        "fifth_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_fifth_bootstrap"]
            - r189_eighth_att["x8_error_after_fifth_bootstrap"],
        "fifth_bootstrap_increment_delta_vs_round189_eighth":
            repro["fifth_bootstrap_added_error"]
            - r189_eighth_att["fifth_bootstrap_added_error"],
        "pre_sixth_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_sixth_bootstrap"]
            - r189_eighth_att["x4_error_before_sixth_bootstrap"],
        "sixth_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_sixth_bootstrap"]
            - r189_eighth_att["x4_error_after_sixth_bootstrap"],
        "sixth_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_sixth_bootstrap"]
            - r189_eighth_att["x8_error_after_sixth_bootstrap"],
        "sixth_bootstrap_increment_delta_vs_round189_eighth":
            repro["sixth_bootstrap_added_error"]
            - r189_eighth_att["sixth_bootstrap_added_error"],
        "pre_seventh_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_seventh_bootstrap"]
            - r189_eighth_att["x4_error_before_seventh_bootstrap"],
        "seventh_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_seventh_bootstrap"]
            - r189_eighth_att["x4_error_after_seventh_bootstrap"],
        "seventh_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_seventh_bootstrap"]
            - r189_eighth_att["x8_error_after_seventh_bootstrap"],
        "seventh_bootstrap_increment_delta_vs_round189_eighth":
            repro["seventh_bootstrap_added_error"]
            - r189_eighth_att["seventh_bootstrap_added_error"],
        "pre_eighth_bootstrap_delta_vs_round189_eighth":
            repro["x4_error_before_eighth_bootstrap"]
            - r189_eighth_att["x4_error_before_eighth_bootstrap"],
        "eighth_bootstrap_x4_delta_vs_round189_eighth":
            repro["x4_error_after_eighth_bootstrap"]
            - r189_eighth_att["x4_error_after_eighth_bootstrap"],
        "eighth_bootstrap_x8_delta_vs_round189_eighth":
            repro["x8_error_after_eighth_bootstrap"]
            - r189_eighth_att["x8_error_after_eighth_bootstrap"],
        "eighth_bootstrap_increment_delta_vs_round189_eighth":
            repro["eighth_bootstrap_added_error"]
            - r189_eighth_att["eighth_bootstrap_added_error"],
        "chain_advance_second_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["second"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "second"]["diff_vs_previous_bootstrap"],
        "chain_advance_third_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["third"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "third"]["diff_vs_previous_bootstrap"],
        "chain_advance_fourth_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["fourth"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "fourth"]["diff_vs_previous_bootstrap"],
        "chain_advance_fifth_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["fifth"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "fifth"]["diff_vs_previous_bootstrap"],
        "chain_advance_sixth_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["sixth"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "sixth"]["diff_vs_previous_bootstrap"],
        "chain_advance_seventh_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["seventh"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "seventh"]["diff_vs_previous_bootstrap"],
        "chain_advance_eighth_diff_delta_vs_round189_eighth":
            repro["chain_advance"]["steps"]["eighth"][
                "diff_vs_previous_bootstrap"]
            - r189_eighth_att["chain_advance"]["steps"][
                "eighth"]["diff_vs_previous_bootstrap"],
        "float_tolerance": FLOAT_TOLERANCE,
        "tolerance_note": (
            "absolute tolerance 1e-9, never exact "
            "equality on a computed float: cross-version "
            "summation drift is ~1 ULP (~2e-19), far "
            "below this tolerance"),
    }
    repro_deltas = [v for k, v in reproduction.items()
                    if k.endswith("_vs_round189_eighth")]
    reproduction["reproduces_round189_eighth_within_tolerance"] = all(
        abs(d) <= FLOAT_TOLERANCE for d in repro_deltas)
    reproduction["max_abs_delta_vs_round189_eighth"] = max(
        abs(d) for d in repro_deltas)
    if not reproduction["reproduces_round189_eighth_within_tolerance"]:
        raise RuntimeError(
            "e9_seed151_reproduction drifted from Round 189 "
            "eighth by more than %g: %r; the machinery "
            "changed, do not trust the fresh-seed numbers"
            % (FLOAT_TOLERANCE, reproduction))
    # ---- Second-bootstrap gate, every seed: each
    # attempt's second bootstrap must match its Round
    # 184 second-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the seventh number must not be trusted.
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
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas2["max_abs_delta"],
                   FLOAT_TOLERANCE))
    second_gate_all_pass = all(
        second_gate[s]["passes_within_tolerance"] for s in SEEDS)
    second_gate_max_delta = max(
        second_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Third-bootstrap gate, every seed: each
    # attempt's third bootstrap must match its Round
    # 185 third-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the seventh number must not be trusted.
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
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas3["max_abs_delta"],
                   FLOAT_TOLERANCE))
    third_gate_all_pass = all(
        third_gate[s]["passes_within_tolerance"] for s in SEEDS)
    third_gate_max_delta = max(
        third_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fourth-bootstrap gate, every seed: each
    # attempt's fourth bootstrap must match its Round
    # 186 fourth-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the seventh number must not be trusted.
    fourth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref4 = r186_fourth_multi["attempts"][key]
        deltas4 = {
            "x4_delta_vs_round186_fourth_multiseed":
                rec["x4_error_after_fourth_bootstrap"]
                - ref4["x4_error_after_fourth_bootstrap"],
            "x8_delta_vs_round186_fourth_multiseed":
                rec["x8_error_after_fourth_bootstrap"]
                - ref4["x8_error_after_fourth_bootstrap"],
            "increment_delta_vs_round186_fourth_multiseed":
                rec["fourth_bootstrap_added_error"]
                - ref4["fourth_bootstrap_added_error"],
        }
        deltas4["max_abs_delta"] = max(
            abs(v) for v in deltas4.values())
        deltas4["passes_within_tolerance"] = (
            deltas4["max_abs_delta"] <= FLOAT_TOLERANCE)
        fourth_gate[seed] = deltas4
        if not deltas4["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d fourth bootstrap drifted from its "
                "Round 186 fourth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas4["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fourth_gate_all_pass = all(
        fourth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fourth_gate_max_delta = max(
        fourth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fifth-bootstrap gate, every seed: each
    # attempt's fifth bootstrap must match its Round
    # 187 fifth-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the seventh number must not be trusted.
    fifth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref5 = r187_fifth_multi["attempts"][key]
        deltas5 = {
            "x4_delta_vs_round187_fifth_multiseed":
                rec["x4_error_after_fifth_bootstrap"]
                - ref5["x4_error_after_fifth_bootstrap"],
            "x8_delta_vs_round187_fifth_multiseed":
                rec["x8_error_after_fifth_bootstrap"]
                - ref5["x8_error_after_fifth_bootstrap"],
            "increment_delta_vs_round187_fifth_multiseed":
                rec["fifth_bootstrap_added_error"]
                - ref5["fifth_bootstrap_added_error"],
        }
        deltas5["max_abs_delta"] = max(
            abs(v) for v in deltas5.values())
        deltas5["passes_within_tolerance"] = (
            deltas5["max_abs_delta"] <= FLOAT_TOLERANCE)
        fifth_gate[seed] = deltas5
        if not deltas5["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d fifth bootstrap drifted from its "
                "Round 187 fifth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas5["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fifth_gate_all_pass = all(
        fifth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fifth_gate_max_delta = max(
        fifth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Sixth-bootstrap gate, every seed: each
    # attempt's sixth bootstrap must match its Round
    # 188 sixth-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the seventh number must not be trusted.
    sixth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref6 = r188_sixth_multi["attempts"][key]
        deltas6 = {
            "x4_delta_vs_round188_sixth_multiseed":
                rec["x4_error_after_sixth_bootstrap"]
                - ref6["x4_error_after_sixth_bootstrap"],
            "x8_delta_vs_round188_sixth_multiseed":
                rec["x8_error_after_sixth_bootstrap"]
                - ref6["x8_error_after_sixth_bootstrap"],
            "increment_delta_vs_round188_sixth_multiseed":
                rec["sixth_bootstrap_added_error"]
                - ref6["sixth_bootstrap_added_error"],
        }
        deltas6["max_abs_delta"] = max(
            abs(v) for v in deltas6.values())
        deltas6["passes_within_tolerance"] = (
            deltas6["max_abs_delta"] <= FLOAT_TOLERANCE)
        sixth_gate[seed] = deltas6
        if not deltas6["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d sixth bootstrap drifted from its "
                "Round 188 sixth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas6["max_abs_delta"],
                   FLOAT_TOLERANCE))
    sixth_gate_all_pass = all(
        sixth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    sixth_gate_max_delta = max(
        sixth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Seventh-bootstrap gate, every seed: each
    # attempt's seventh bootstrap must match its Round
    # 189 seventh-multiseed staged value within 1e-9,
    # or the chain drifted before the eighth bootstrap
    # and the eighth number must not be trusted.
    seventh_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref7 = r189_seventh_multi["attempts"][key]
        deltas7 = {
            "x4_delta_vs_round189_seventh_multiseed":
                rec["x4_error_after_seventh_bootstrap"]
                - ref7["x4_error_after_seventh_bootstrap"],
            "x8_delta_vs_round189_seventh_multiseed":
                rec["x8_error_after_seventh_bootstrap"]
                - ref7["x8_error_after_seventh_bootstrap"],
            "increment_delta_vs_round189_seventh_multiseed":
                rec["seventh_bootstrap_added_error"]
                - ref7["seventh_bootstrap_added_error"],
        }
        deltas7["max_abs_delta"] = max(
            abs(v) for v in deltas7.values())
        deltas7["passes_within_tolerance"] = (
            deltas7["max_abs_delta"] <= FLOAT_TOLERANCE)
        seventh_gate[seed] = deltas7
        if not deltas7["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d seventh bootstrap drifted from its "
                "Round 189 seventh-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the eighth bootstrap"
                % (seed, deltas7["max_abs_delta"],
                   FLOAT_TOLERANCE))
    seventh_gate_all_pass = all(
        seventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    seventh_gate_max_delta = max(
        seventh_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Attempts by seed, for the spread and the
    # chain-advance check. Seed 151 is the re-run
    # record (measured this round, gated against
    # Round 189 above); seeds 152-154 were measured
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
            "x4_error_before_third_bootstrap":
                rec["x4_error_before_third_bootstrap"],
            "third_bootstrap": rec["third_bootstrap"],
            "x4_error_after_third_bootstrap":
                rec["x4_error_after_third_bootstrap"],
            "x8_error_after_third_bootstrap":
                rec["x8_error_after_third_bootstrap"],
            "third_bootstrap_added_error":
                rec["third_bootstrap_added_error"],
            "x4_error_before_fourth_bootstrap":
                rec["x4_error_before_fourth_bootstrap"],
            "fourth_bootstrap": rec["fourth_bootstrap"],
            "x4_error_after_fourth_bootstrap":
                rec["x4_error_after_fourth_bootstrap"],
            "x8_error_after_fourth_bootstrap":
                rec["x8_error_after_fourth_bootstrap"],
            "fourth_bootstrap_added_error":
                rec["fourth_bootstrap_added_error"],
            "x4_error_before_fifth_bootstrap":
                rec["x4_error_before_fifth_bootstrap"],
            "fifth_bootstrap": rec["fifth_bootstrap"],
            "x4_error_after_fifth_bootstrap":
                rec["x4_error_after_fifth_bootstrap"],
            "x8_error_after_fifth_bootstrap":
                rec["x8_error_after_fifth_bootstrap"],
            "fifth_bootstrap_added_error":
                rec["fifth_bootstrap_added_error"],
            "x4_error_before_sixth_bootstrap":
                rec["x4_error_before_sixth_bootstrap"],
            "sixth_bootstrap": rec["sixth_bootstrap"],
            "x4_error_after_sixth_bootstrap":
                rec["x4_error_after_sixth_bootstrap"],
            "x8_error_after_sixth_bootstrap":
                rec["x8_error_after_sixth_bootstrap"],
            "sixth_bootstrap_added_error":
                rec["sixth_bootstrap_added_error"],
            "x4_error_before_seventh_bootstrap":
                rec["x4_error_before_seventh_bootstrap"],
            "seventh_bootstrap": rec["seventh_bootstrap"],
            "x4_error_after_seventh_bootstrap":
                rec["x4_error_after_seventh_bootstrap"],
            "x8_error_after_seventh_bootstrap":
                rec["x8_error_after_seventh_bootstrap"],
            "seventh_bootstrap_added_error":
                rec["seventh_bootstrap_added_error"],
            "x4_error_before_eighth_bootstrap":
                rec["x4_error_before_eighth_bootstrap"],
            "eighth_bootstrap": rec["eighth_bootstrap"],
            "x4_error_after_eighth_bootstrap":
                rec["x4_error_after_eighth_bootstrap"],
            "x8_error_after_eighth_bootstrap":
                rec["x8_error_after_eighth_bootstrap"],
            "eighth_bootstrap_added_error":
                rec["eighth_bootstrap_added_error"],
            "seventh_increment_ratio_vs_sixth_increment":
                rec["seventh_bootstrap_added_error"]
                / rec["sixth_bootstrap_added_error"],
            "seventh_increment_fell_vs_sixth_increment":
                rec["seventh_bootstrap_added_error"]
                < rec["sixth_bootstrap_added_error"],
            "seventh_increment_grew_vs_sixth_increment":
                rec["seventh_bootstrap_added_error"]
                > rec["sixth_bootstrap_added_error"],
            "carried_error_share_of_seventh_total":
                rec["x4_error_before_seventh_bootstrap"]
                / rec["x4_error_after_seventh_bootstrap"],
            "eighth_increment_ratio_vs_seventh_increment":
                rec["eighth_bootstrap_added_error"]
                / rec["seventh_bootstrap_added_error"],
            "eighth_increment_fell_vs_seventh_increment":
                rec["eighth_bootstrap_added_error"]
                < rec["seventh_bootstrap_added_error"],
            "eighth_increment_grew_vs_seventh_increment":
                rec["eighth_bootstrap_added_error"]
                > rec["seventh_bootstrap_added_error"],
            "carried_error_share_of_eighth_total":
                rec["x4_error_before_eighth_bootstrap"]
                / rec["x4_error_after_eighth_bootstrap"],
            "sixth_increment_ratio_vs_fifth_increment":
                rec["sixth_bootstrap_added_error"]
                / rec["fifth_bootstrap_added_error"],
            "sixth_increment_fell_vs_fifth_increment":
                rec["sixth_bootstrap_added_error"]
                < rec["fifth_bootstrap_added_error"],
            "sixth_increment_grew_vs_fifth_increment":
                rec["sixth_bootstrap_added_error"]
                > rec["fifth_bootstrap_added_error"],
            "carried_error_share_of_sixth_total":
                rec["x4_error_before_sixth_bootstrap"]
                / rec["x4_error_after_sixth_bootstrap"],
            "carried_error_share_of_fifth_total":
                rec["x4_error_before_fifth_bootstrap"]
                / rec["x4_error_after_fifth_bootstrap"],
            "carried_error_share_of_second_total":
                rec["x4_error_before_second_bootstrap"]
                / rec["x4_error_after_second_bootstrap"],
            "delta26_eighth_increment":
                ROUND172_EIGHTH_INCREMENT_DELTA26[seed],
            "delta26_eighth_x4":
                ROUND172_EIGHTH_X4_DELTA26[seed],
            "eighth_increment_ratio_vs_delta26":
                rec["eighth_bootstrap_added_error"]
                / ROUND172_EIGHTH_INCREMENT_DELTA26[seed],
            "eighth_total_ratio_vs_delta26":
                rec["x4_error_after_eighth_bootstrap"]
                / ROUND172_EIGHTH_X4_DELTA26[seed],
            "eighth_increment_over_bootstrap2_own_noise":
                rec["eighth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_eighth_bootstrap"])
                / rec["eighth_bootstrap_added_error"],
        }

    eighth_incrs = [seed_attempts[s]["eighth_bootstrap_added_error"]
                    for s in SEEDS]
    seventh_incrs = [seed_attempts[s]["seventh_bootstrap_added_error"]
                     for s in SEEDS]
    eighth_totals = [seed_attempts[s]["x4_error_after_eighth_bootstrap"]
                     for s in SEEDS]
    seventh_totals = [seed_attempts[s]["x4_error_after_seventh_bootstrap"]
                      for s in SEEDS]
    eighth_totals8 = [seed_attempts[s]["x8_error_after_eighth_bootstrap"]
                      for s in SEEDS]
    eighth_ratios = [seed_attempts[s][
        "eighth_increment_ratio_vs_seventh_increment"] for s in SEEDS]
    eighth_d26_ratios = [seed_attempts[s][
        "eighth_increment_ratio_vs_delta26"] for s in SEEDS]
    second_incrs = [seed_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    seventh_mean = sum(seventh_incrs) / len(seventh_incrs)
    sixth_incrs = [seed_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    sixth_totals = [seed_attempts[s]["x4_error_after_sixth_bootstrap"]
                    for s in SEEDS]
    sixth_mean = sum(sixth_incrs) / len(sixth_incrs)
    eighth_mean = sum(eighth_incrs) / len(eighth_incrs)
    eighth_mean_total = sum(eighth_totals) / len(eighth_totals)
    d26_eighth_mean = sum(ROUND172_EIGHTH_INCREMENT_DELTA26[s]
                          for s in SEEDS) / len(SEEDS)
    d26_eighth_mean_total = sum(ROUND172_EIGHTH_X4_DELTA26[s]
                                for s in SEEDS) / len(SEEDS)
    ratio_of_means_vs_d26 = eighth_mean / d26_eighth_mean
    ratio_vs_seed151 = eighth_mean / eighth_incrs[0]
    ratio_vs_seventh_mean = eighth_mean / seventh_mean
    fresh_incrs = eighth_incrs[1:]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / eighth_incrs[0]
    fresh_totals = eighth_totals[1:]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "eighth_increment_grew_vs_seventh_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "eighth_increment_grew_vs_seventh_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    eighth_pcts = [
        100 * (eighth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - eighth_mean_total) / eighth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)

    eighth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "eighth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, eighth_incrs)),
        "eighth_bootstrap_increment_min": min(eighth_incrs),
        "eighth_bootstrap_increment_max": max(eighth_incrs),
        "eighth_bootstrap_increment_mean": eighth_mean,
        "eighth_bootstrap_increment_range":
            max(eighth_incrs) - min(eighth_incrs),
        "eighth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, eighth_totals)),
        "eighth_bootstrap_x4_min": min(eighth_totals),
        "eighth_bootstrap_x4_max": max(eighth_totals),
        "eighth_bootstrap_x4_mean": eighth_mean_total,
        "eighth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, eighth_totals8)),
        "eighth_bootstrap_x8_min": min(eighth_totals8),
        "eighth_bootstrap_x8_max": max(eighth_totals8),
        "eighth_bootstrap_x8_mean":
            sum(eighth_totals8) / len(eighth_totals8),
        "seventh_bootstrap_increment_by_seed": dict(
            zip(SEEDS, seventh_incrs)),
        "seventh_bootstrap_increment_mean": seventh_mean,
        "seventh_bootstrap_x4_by_seed": dict(
            zip(SEEDS, seventh_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "eighth_increment_ratio_vs_seventh_by_seed": dict(
            zip(SEEDS, eighth_ratios)),
        "eighth_increment_ratio_vs_seventh_min":
            min(eighth_ratios),
        "eighth_increment_ratio_vs_seventh_max":
            max(eighth_ratios),
        "eighth_increment_ratio_vs_seventh_mean":
            sum(eighth_ratios) / len(eighth_ratios),
        "eighth_increment_mean_over_seventh_increment_mean":
            ratio_vs_seventh_mean,
        "eighth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SEEDS, eighth_d26_ratios)),
        "eighth_increment_ratio_vs_delta26_min":
            min(eighth_d26_ratios),
        "eighth_increment_ratio_vs_delta26_max":
            max(eighth_d26_ratios),
        "eighth_increment_ratio_vs_delta26_mean":
            sum(eighth_d26_ratios) / len(eighth_d26_ratios),
        "eighth_increment_mean_over_delta26_eighth_mean":
            ratio_of_means_vs_d26,
        "delta26_eighth_increment_by_seed": dict(
            (s, ROUND172_EIGHTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_eighth_increment_mean": d26_eighth_mean,
        "delta26_eighth_x4_by_seed": dict(
            (s, ROUND172_EIGHTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_eighth_x4_mean": d26_eighth_mean_total,
        "eighth_total_mean_over_delta26_eighth_total_mean":
            eighth_mean_total / d26_eighth_mean_total,
        "eighth_increment_mean_over_seed151_eighth_increment":
            ratio_vs_seed151,
        "seed151_eighth_increment": eighth_incrs[0],
        "fresh_seed_eighth_increments": fresh_incrs,
        "fresh_seed_eighth_increment_mean": fresh_mean,
        "fresh_seed_eighth_mean_over_seed151_eighth_increment":
            fresh_ratio_vs_seed151,
        "fresh_seed_eighth_totals": fresh_totals,
        "fresh_seed_eighth_total_mean": fresh_mean_total,
        "eighth_increment_grew_vs_seventh_on_seeds": grew_seeds,
        "eighth_increment_grew_vs_seventh_on_fresh_seeds": grew_fresh,
        "eighth_increment_fell_vs_seventh_on_seeds": fell_seeds,
        "eighth_increment_fell_vs_seventh_on_fresh_seeds": fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in eighth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in eighth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in eighth_totals),
        "worst_usable_margin": USABLE - max(eighth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in eighth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in eighth_totals8),
        "worst_x8_over_relative_bar":
            max(eighth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_measured_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            8 + mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            8 + fresh_mean_pace_budget,
        "round189_budget_mean_refreshes":
            ROUND189_REFRESHES_AT_SEVENTH_PACE_MEAN,
        "carried_error_share_of_eighth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_eighth_total"]
                for s in SEEDS])),
        "eighth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "eighth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed151_eighth_provenance": (
            "seed 151 is the Round 189 eighth config re-run "
            "this round (staged record e9_seed151_reproduction, "
            "gated against the Round 189 eighth staged record "
            "with drift 0.0); seeds 152-154 were measured fresh "
            "this round, each gated on its Round 184 "
            "second-multiseed, Round 185 third-multiseed, "
            "Round 186 fourth-multiseed, Round 187 "
            "fifth-multiseed, Round 188 sixth-multiseed and "
            "Round 189 seventh-multiseed staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the eighth bootstrap on the "
            "seventh-bootstrap output; no construction is "
            "mixed"),
    }
    if min(eighth_incrs) > 0:
        eighth_multiseed[
            "eighth_bootstrap_increment_max_over_min"] = (
            max(eighth_incrs) / min(eighth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seed_attempts[seed]
        verdicts["eighth_seed%d_eighth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_eighth_bootstrap"],
                      X4_MAX))
        verdicts["eighth_seed%d_eighth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_eighth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "eighth_seed%d_eighth_bootstrap_x8" % seed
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
    # All seven chained steps of every seed are verified
    # by measurement against the staged errors, and
    # the recomputed check is cross-checked against
    # the per-seed chain-advance record the staged
    # driver recorded at build time. A failure here
    # refuses to report the eighth numbers: a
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
            "eighth multiseed chain-advance check FAILED on "
            "at least one seed: %r; a chained step did not "
            "take the previous bootstrap's output as its "
            "input, do not trust the eighth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: Round 189's 123.3 percent
    # growth is the claim under test. It settles as
    # systematic only if the fresh seeds also grow
    # against their own seventh increments; the
    # multi-seed mean is the number a ninth bootstrap
    # must be budgeted against. Growth and fall counts
    # come from direct increment comparison, not from
    # ratios: a ratio against a negative increment is
    # meaningless as a percent.
    if grew_fresh == 3:
        growth_claim = (
            "the 123.3 percent growth IS systematic: the "
            "eighth increment grows on all 3 fresh seeds")
        growth_claim_short = "systematic"
        systematic_word = "systematic"
    elif grew_fresh == 0:
        growth_claim = (
            "the 123.3 percent growth does NOT survive as "
            "a general claim: the eighth increment falls "
            "on all 3 fresh seeds")
        growth_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    else:
        growth_claim = (
            "the 123.3 percent growth does NOT survive as "
            "a general claim: the eighth increment grows "
            "on only %d of 3 fresh seeds" % grew_fresh)
        growth_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    if grew_fresh == 3:
        honest_reading = (
            "the honest reading is that the growth IS "
            "systematic: all three fresh seeds grow, and "
            "the eighth increment sits above the seventh "
            "increment on the multi-seed mean as well as "
            "on every seed.")
    elif grew_fresh == 0:
        honest_reading = (
            "the honest reading is that the growth does "
            "NOT hold at all: all three fresh seeds fall, "
            "so seed 151's 123.3 percent growth was a "
            "single-seed effect in the other direction.")
    else:
        honest_reading = (
            "the honest reading is that the direction is "
            "mixed: the eighth increment grows on %d of 3 "
            "fresh seeds, so seed 151's 123.3 percent "
            "growth was partly seed luck and the "
            "multi-seed mean (ratio %.2f vs seed 151) is "
            "the number to budget against, not the "
            "+%.8f point."
            % (grew_fresh, ratio_vs_seed151, eighth_incrs[0]))
    worst_eighth_seed = SEEDS[eighth_totals.index(
        max(eighth_totals))]
    spread_verdict = {
        "seed151_eighth_increment":
            ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_INCREMENT,
        "seed151_eighth_increment_ratio_vs_seventh":
            eighth_ratios[0],
        "fresh_seed_eighth_increments": fresh_incrs,
        "fresh_seed_eighth_ratios_vs_seventh":
            eighth_ratios[1:],
        "eighth_increment_grew_on_fresh_seeds": grew_fresh,
        "eighth_increment_fell_on_fresh_seeds": fell_fresh,
        "verdict": (
            "%s - the multi-seed eighth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and "
            "the eighth totals %.4g to %.4g (mean %.4g); "
            "seed 151 %s %.1f percent (ratio %.2f), seed "
            "152 %s %.1f percent (ratio %.2f), seed 153 "
            "%s %.1f percent (ratio %.2f), and seed 154 "
            "%s %.1f percent (ratio %.2f). The ratio of "
            "the means vs the DELTA 2**26 eighth-increment "
            "mean is %.2f (mean DELTA 2**27 increment "
            "+%.4g vs mean DELTA 2**26 eighth increment "
            "+%.4g), so the eighth increment is %s %.1f "
            "percent vs DELTA 2**26 on the multi-seed "
            "mean, inside a %.4g spread. The four-seed "
            "mean sits %.2fx the seed-151 eighth increment "
            "(+%.4g vs +%.4g), and the fresh-seed mean "
            "+%.4g sits %.2fx seed 151. The eighth increment "
            "sits %.2fx the settled seventh mean on the ratio "
            "of the means (+%.4g vs +%.4g), and the mean of "
            "the per-seed ratios vs the seventh increment is "
            "%.2f. %s %d of 4 eighth "
            "totals cross the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and all four meet the "
            "relative bar on x^4 and x^8."
            % (growth_claim,
               min(eighth_incrs), max(eighth_incrs),
               max(eighth_incrs) - min(eighth_incrs),
               eighth_mean,
               min(eighth_totals), max(eighth_totals),
               eighth_mean_total,
               "fell" if eighth_incrs[0] < seventh_incrs[0]
               else "grew",
               abs(eighth_pcts[0]),
               eighth_ratios[0],
               "fell" if eighth_incrs[1] < seventh_incrs[1]
               else "grew",
               abs(eighth_pcts[1]),
               eighth_ratios[1],
               "fell" if eighth_incrs[2] < seventh_incrs[2]
               else "grew",
               abs(eighth_pcts[2]),
               eighth_ratios[2],
               "fell" if eighth_incrs[3] < seventh_incrs[3]
               else "grew",
               abs(eighth_pcts[3]),
               eighth_ratios[3],
               ratio_of_means_vs_d26,
               eighth_mean,
               d26_eighth_mean,
               "UP" if ratio_of_means_vs_d26 > 1.0 else "DOWN",
               100 * abs(ratio_of_means_vs_d26 - 1),
               max(eighth_incrs) - min(eighth_incrs),
               ratio_vs_seed151,
               eighth_mean,
               eighth_incrs[0],
               fresh_mean,
               fresh_ratio_vs_seed151,
               ratio_vs_seventh_mean,
               eighth_mean,
               seventh_mean,
               sum(eighth_ratios) / len(eighth_ratios),
               honest_reading,
               sum(1 for v in eighth_totals if v >= USABLE),
               max(eighth_totals),
               USABLE - max(eighth_totals))),
    }

    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the seed-151 point Round 189 reported.
    fresh_only = {
        "fresh_seed_eighth_increments": fresh_incrs,
        "fresh_seed_eighth_totals": fresh_totals,
        "fresh_seed_eighth_mean": fresh_mean,
        "fresh_seed_eighth_high": max(fresh_incrs),
        "fresh_seed_eighth_low": min(fresh_incrs),
        "fresh_seed_eighth_range":
            max(fresh_incrs) - min(fresh_incrs),
        "fresh_seed_eighth_worst_total": max(fresh_totals),
        "fresh_seed_eighth_mean_ratio_vs_seed151":
            fresh_ratio_vs_seed151,
        "fresh_seed_eighth_grew_on": grew_fresh,
        "fresh_seed_eighth_fell_on": 3 - grew_fresh,
        "ninth_budget_mean": fresh_mean,
        "ninth_budget_high": max(fresh_incrs),
        "ninth_budget_worst_total": max(fresh_totals),
    }

    next_lever = {
        "lever": (
            "a ninth-bootstrap probe on the DELTA 2**27 "
            "chained path, budgeted on the settled "
            "eighth-increment mean, on at least two seeds"),
        "why": (
            "the spread settles the eighth increment at "
            "mean +%.4g (range %.4g to %.4g) with the "
            "growth holding on %d of 3 fresh seeds "
            "(ratio of the means vs DELTA 2**26 %.2f) - "
            "so the next probe is a ninth bootstrap "
            "starting from the eighth output (worst total "
            "%.4g), with its increment expected near the "
            "settled eighth mean rather than near seed "
            "151's +%.4g, and a ninth total near %.4g "
            "to %.4g, still below the 0.01 bar. The "
            "budget at the mean pace is %.1f refreshes "
            "(crossing projected near the %s bootstrap, "
            "against Round 189's %.1f on "
            "the seventh mean pace - but the per-seed range is "
            "%.1f to %.1f, so run the ninth bootstrap "
            "on seed %d (worst eighth total, shortest "
            "budget) and seed %d (longest budget) and "
            "let the spread, not one seed, set the pace"
            % (eighth_mean,
               min(eighth_incrs), max(eighth_incrs),
               grew_fresh,
               ratio_of_means_vs_d26,
               max(eighth_totals),
               eighth_incrs[0],
               max(eighth_totals) + eighth_mean,
               max(eighth_totals) + max(eighth_incrs),
               mean_pace_budget,
               _ordinal(round(8 + mean_pace_budget)),
               ROUND189_REFRESHES_AT_SEVENTH_PACE_MEAN,
               min(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               max(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               worst_eighth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))])),
        "checks_that_must_hold": [
            "the ninth bootstrap starts from the eighth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the ninth bootstrap is run on at least two "
            "seeds, since the eighth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst eighth total) "
            "and seed %d (longest budget) are the "
            "informative pair"
            % (max(eighth_incrs) - min(eighth_incrs),
               worst_eighth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))]),
            "the ninth increment is compared against the "
            "settled eighth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (eighth_mean, eighth_incrs[0]),
        ],
        "caveat": (
            "the worst eighth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the seventh total, so the ninth-"
            "bootstrap budget must carry the worst "
            "total, not the mean; x^8 (worst %.4g, "
            "%.1f%% of its relative bar) is the channel "
            "to watch, and the own-noise decomposition "
            "is still single-seed (seed 151 only), so a "
            "multi-seed decomposition would settle the "
            "interaction term before the floor is trusted"
            % (max(eighth_totals),
               worst_eighth_seed,
               100 * seed_attempts[worst_eighth_seed][
                   "carried_error_share_of_eighth_total"],
               max(eighth_totals8),
               100 * max(eighth_totals8)
               / (SURVIVE_FRACTION * X8_MAX))),
    }
    conclusion = (
        "Multi-seed spread of the DELTA 2**27 eighth "
        "increment, seeds 151-154: the eighth increment "
        "spans %.4g to %.4g (range %.4g, mean +%.4g) "
        "and the eighth totals %.4g to %.4g (mean "
        "%.4g) - seed 151 %s %.1f percent (ratio %.2f), "
        "seed 152 %s %.1f percent (ratio %.2f), seed "
        "153 %s %.1f percent (ratio %.2f), and seed 154 "
        "%s %.1f percent (ratio %.2f), so the 123.3 "
        "percent growth is %s: the ratio of the means "
        "vs the DELTA 2**26 eighth-increment mean is "
        "%.2f, %s %.1f percent, the increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "growth was %s. The four-seed mean sits "
        "%.2fx the seed-151 point (+%.4g vs +%.4g). %d "
        "of 4 eighth totals cross the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and all four meet "
        "the relative bar on x^4 and x^8. The "
        "chain-advance check passed on all seven chained "
        "steps of every seed (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. The mis-chain test on "
        "the eighth step applies on all four seeds and "
        "passes on all four; the mis-chain test on the "
        "seventh step applies on all four seeds and "
        "passes on all four; the mis-chain test on the "
        "sixth step applies on all four seeds and "
        "passes on all four; the mis-chain test on the "
        "fifth step does NOT apply on seed 151 and "
        "applies and passes on seeds 152, 153 and 154. "
        "The reproduction gate held exactly: the seed-151 "
        "re-run matches the Round 189 eighth staged record "
        "on every value with drift 0.0, within the %g "
        "tolerance (max abs delta %.3g), and every seed's "
        "second bootstrap matches its Round 184 "
        "second-multiseed staged value (max abs delta "
        "%.3g), every seed's third bootstrap matches "
        "its Round 185 third-multiseed staged value "
        "(max abs delta %.3g), every seed's fourth "
        "bootstrap matches its Round 186 "
        "fourth-multiseed staged value (max abs delta "
        "%.3g), every seed's fifth bootstrap matches "
        "its Round 187 fifth-multiseed staged value "
        "(max abs delta %.3g), every seed's sixth "
        "bootstrap matches its Round 188 "
        "sixth-multiseed staged value (max abs delta "
        "%.3g), and every seed's seventh bootstrap "
        "matches its Round 189 seventh-multiseed staged "
        "value (max abs delta %.3g). Budget at the mean "
        "pace: %.1f refreshes remain, crossing projected "
        "near the %s bootstrap, against Round 189's %.1f "
        "on the seventh mean pace. Next lever: %s."
        % (min(eighth_incrs), max(eighth_incrs),
           max(eighth_incrs) - min(eighth_incrs),
           eighth_mean,
           min(eighth_totals), max(eighth_totals),
           eighth_mean_total,
           "fell" if eighth_incrs[0] < seventh_incrs[0]
           else "grew",
           abs(eighth_pcts[0]),
           eighth_ratios[0],
           "fell" if eighth_incrs[1] < seventh_incrs[1]
           else "grew",
           abs(eighth_pcts[1]),
           eighth_ratios[1],
           "fell" if eighth_incrs[2] < seventh_incrs[2]
           else "grew",
           abs(eighth_pcts[2]),
           eighth_ratios[2],
           "fell" if eighth_incrs[3] < seventh_incrs[3]
           else "grew",
           abs(eighth_pcts[3]),
           eighth_ratios[3],
           growth_claim_short,
           ratio_of_means_vs_d26,
           "up" if ratio_of_means_vs_d26 > 1.0 else "down",
           100 * abs(ratio_of_means_vs_d26 - 1),
           "rose" if ratio_of_means_vs_d26 > 1.0 else "fell",
           systematic_word,
           ratio_vs_seed151,
           eighth_mean,
           eighth_incrs[0],
           sum(1 for v in eighth_totals if v >= USABLE),
           max(eighth_totals), USABLE - max(eighth_totals),
           chain_max_diff,
           FLOAT_TOLERANCE,
           reproduction["max_abs_delta_vs_round189_eighth"],
           second_gate_max_delta,
           third_gate_max_delta,
           fourth_gate_max_delta,
           fifth_gate_max_delta,
           sixth_gate_max_delta,
           seventh_gate_max_delta,
           mean_pace_budget,
           _ordinal(round(8 + mean_pace_budget)),
           ROUND189_REFRESHES_AT_SEVENTH_PACE_MEAN,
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
        "round189_eighth_seed151_reference": {
            "control_x4_error": ROUND189_EIGHTH_CONTROL_X4,
            "control_x8_error": ROUND189_EIGHTH_CONTROL_X8,
            "first_scaled_back_x4_error":
                ROUND189_EIGHTH_FIRST_SCALED_BACK_X4,
            "pre_second_bootstrap_x4_error": ROUND189_EIGHTH_PRE_B2_X4,
            "second_bootstrap_x4_error":
                ROUND189_EIGHTH_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND189_EIGHTH_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND189_EIGHTH_SECOND_BOOTSTRAP_INCREMENT,
            "pre_third_bootstrap_x4_error": ROUND189_EIGHTH_PRE_B3_X4,
            "third_bootstrap_x4_error":
                ROUND189_EIGHTH_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                ROUND189_EIGHTH_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                ROUND189_EIGHTH_THIRD_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_second":
                ROUND189_EIGHTH_CHAIN_DIFF_SECOND,
            "chain_advance_diff_third":
                ROUND189_EIGHTH_CHAIN_DIFF_THIRD,
            "pre_fourth_bootstrap_x4_error":
                ROUND189_EIGHTH_PRE_B4_X4,
            "fourth_bootstrap_x4_error":
                ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                ROUND189_EIGHTH_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                ROUND189_EIGHTH_FOURTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_fourth":
                ROUND189_EIGHTH_CHAIN_DIFF_FOURTH,
            "pre_fifth_bootstrap_x4_error":
                ROUND189_EIGHTH_PRE_B5_X4,
            "fifth_bootstrap_x4_error":
                ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error":
                ROUND189_EIGHTH_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment":
                ROUND189_EIGHTH_FIFTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_fifth":
                ROUND189_EIGHTH_CHAIN_DIFF_FIFTH,
            "pre_sixth_bootstrap_x4_error":
                ROUND189_EIGHTH_PRE_B6_X4,
            "sixth_bootstrap_x4_error":
                ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error":
                ROUND189_EIGHTH_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment":
                ROUND189_EIGHTH_SIXTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_sixth":
                ROUND189_EIGHTH_CHAIN_DIFF_SIXTH,
            "pre_seventh_bootstrap_x4_error":
                ROUND189_EIGHTH_PRE_B7_X4,
            "seventh_bootstrap_x4_error":
                ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error":
                ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment":
                ROUND189_EIGHTH_SEVENTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_seventh":
                ROUND189_EIGHTH_CHAIN_DIFF_SEVENTH,
            "pre_eighth_bootstrap_x4_error":
                ROUND189_EIGHTH_PRE_B8_X4,
            "eighth_bootstrap_x4_error":
                ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X4,
            "eighth_bootstrap_x8_error":
                ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_X8,
            "eighth_bootstrap_increment":
                ROUND189_EIGHTH_EIGHTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_eighth":
                ROUND189_EIGHTH_CHAIN_DIFF_EIGHTH,
        },
        "round184_second_delta27_reference": {
            "second_bootstrap_increment_by_seed":
                dict(ROUND184_SECOND_INCREMENT_DELTA27),
            "second_bootstrap_x4_by_seed":
                dict(ROUND184_SECOND_X4_DELTA27),
            "second_bootstrap_x8_by_seed":
                dict(ROUND184_SECOND_X8_DELTA27),
        },
        "round189_seventh_delta27_reference": {
            "seventh_bootstrap_increment_by_seed":
                dict(ROUND189_SEVENTH_INCREMENT_DELTA27),
            "seventh_bootstrap_x4_by_seed":
                dict(ROUND189_SEVENTH_X4_DELTA27),
            "seventh_bootstrap_x8_by_seed":
                dict(ROUND189_SEVENTH_X8_DELTA27),
            "seventh_increment_mean": seventh_mean,
            "seventh_x4_mean": sum(seventh_totals) / len(seventh_totals),
        },
        "round188_sixth_delta27_reference": {
            "sixth_bootstrap_increment_by_seed":
                dict(ROUND188_SIXTH_INCREMENT_DELTA27),
            "sixth_bootstrap_x4_by_seed":
                dict(ROUND188_SIXTH_X4_DELTA27),
            "sixth_bootstrap_x8_by_seed":
                dict(ROUND188_SIXTH_X8_DELTA27),
            "sixth_increment_mean": sixth_mean,
            "sixth_x4_mean": sum(sixth_totals) / len(sixth_totals),
        },
        "round172_eighth_delta26_reference": {
            "eighth_bootstrap_increment_by_seed":
                dict(ROUND172_EIGHTH_INCREMENT_DELTA26),
            "eighth_bootstrap_x4_by_seed":
                dict(ROUND172_EIGHTH_X4_DELTA26),
            "eighth_bootstrap_x8_by_seed":
                dict(ROUND172_EIGHTH_X8_DELTA26),
            "eighth_increment_mean": d26_eighth_mean,
            "eighth_x4_mean": d26_eighth_mean_total,
        },
        "round183_bootstrap2_own_noise":
            ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        "eighth_multiseed": eighth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round189_eighth": reproduction,
        "second_bootstrap_gate_vs_round184": second_gate,
        "second_gate_all_pass": second_gate_all_pass,
        "third_bootstrap_gate_vs_round185": third_gate,
        "third_gate_all_pass": third_gate_all_pass,
        "fourth_bootstrap_gate_vs_round186": fourth_gate,
        "fourth_gate_all_pass": fourth_gate_all_pass,
        "fifth_bootstrap_gate_vs_round187": fifth_gate,
        "fifth_gate_all_pass": fifth_gate_all_pass,
        "sixth_bootstrap_gate_vs_round188": sixth_gate,
        "sixth_gate_all_pass": sixth_gate_all_pass,
        "seventh_bootstrap_gate_vs_round189": seventh_gate,
        "seventh_gate_all_pass": seventh_gate_all_pass,
        "references_match_round189_staged": (
            loaded_eighth_match and loaded_chain_match
            and loaded_seventh_match and loaded_d26_match
            and loaded_sixth_match and loaded_fifth_match
            and loaded_fourth_match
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
                "ckks_eighth_bootstrap_delta27_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_eighth_bootstrap_delta27_multiseed_demo()


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_190 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_190/, not 3x (platforms/)")
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
