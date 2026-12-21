"""CKKS ninth bootstrap at DELTA = 2**27, multi-seed
spread over seeds 152-154 (Round 191, Track A1).

Question: Round 190 measured the ninth bootstrap
at DELTA 2**27 on seed 151 only: x4 0.00175292615,
x8 0.00012233876, increment +0.00013720202, FELL
54.8 percent vs its eighth increment
(+0.00030365220, ratio 0.452), the same direction as
DELTA 2**26 where the ninth increment fell 1.7 percent
vs its eighth on seed 151. The flat eighth-pace
projection missed high by 8.67 percent, and the
budget grew to 60.11 refreshes remaining at the ninth
pace, crossing projected near the 69th bootstrap, vs
27.61 / near the 36th at the eighth pace, so the
runway HOLDS and grows by 32.50 refreshes (+117.7
percent), still an optimistic single-seed upper bound.
Carried error into the ninth bootstrap is 0.00161572,
92.17 percent of the ninth total, and the ninth
increment is 0.529x bootstrap-2's own fresh noise
(0.00025922), back below a fresh bootstrap's own
noise. But the Round 190 eighth multi-seed spread
showed seed 151 sat at the LOW end of the
eighth-increment spread (+0.00022507 to +0.00045576,
mean +0.00031319), and the 123.3 percent eighth
growth on seed 151 turned out to be a single-seed
effect, so a single-seed fall reading settles nothing.
This module spreads that ninth increment over seeds
152, 153 and 154 on the same config Round 190 used
(DELTA 2**27, modulus 2**4590, 574 limbs, q_in band
2**30, chained q_in 2**27, standard EvalMod [-16, 16]
/ degree-141, fresh x^4 scaled x4, same q_enc), with
seed 151 re-run first as the reproduction gate. The
question is whether the 54.8 percent fall is
systematic or a single-seed effect.

Results. The ninth increment falls on all 3 fresh
seeds, so the 54.8 percent fall IS systematic in
direction, but its size spreads widely: seed 152
+0.00008103 (fell 64.0 percent vs its eighth,
ratio 0.360), seed 153 +0.00034190 (fell 25.0
percent, ratio 0.750), seed 154 +0.00016638 (fell
38.0 percent, ratio 0.620), against seed 151
+0.00013720 (fell 54.8 percent, ratio 0.452,
reproduced exactly from Round 190, drift 0.0).
Fresh-seed spread: min +0.00008103, max
+0.00034190, range +0.00026087, mean +0.00019644,
max/min 4.22x. Settled ninth increment (four-seed
mean) +0.00018163, 1.32x seed 151's point and 0.580x
the settled eighth mean (+0.00031319), so the mean
ninth fell 42.0 percent vs the mean eighth. Against
the DELTA 2**26 ninth-increment mean (+0.00055161)
the DELTA 2**27 ninth mean runs 0.329x (fresh mean
0.356x), about a third as large. Ninth totals x4:
0.00175293, 0.00196246, 0.00374794, 0.00261058
(mean 0.00251848); x8: 0.00012234, 0.00024153,
0.00036599, 0.00032832 (mean 0.00026454). Zero of
4 ninth totals cross 0.01 (worst 0.00374794,
margin 0.00625206). Budgets at the measured pace:
18.29 refreshes remain on seed 153, 99.19 on seed
152, 44.41 on seed 154, 60.11 on seed 151, so the
per-seed range is 18.29 to 99.19; at the settled
mean pace 41.19 refreshes remain, crossing near
bootstrap 50.19, vs 60.11 / near bootstrap 69.11 on
the seed-151 pace, so the settled runway is 18.92
refreshes shorter than the single-seed upper
bound, and at the fresh-mean pace 36.79 remain,
crossing near bootstrap 45.79. Carried error into the
ninth bootstrap is 92.17, 95.87, 90.88 and 93.63
percent of the ninth total on seeds 151-154. The
ninth increment is 0.529x, 0.313x, 1.319x and
0.642x bootstrap-2's own fresh noise (0.00025922):
seed 153's ninth increment sits ABOVE a fresh
bootstrap's own noise, the other three below.
Chain advance passes on all eight chained steps
of all four seeds (largest gap 8.69e-08); the
mis-chain test applies on every step except the
second (no step before last) and the fifth step
on seed 151 (previous two totals 7.72e-05 apart),
where it is NOT applicable, and every applicable
test passes.

Staged numbers. One bootstrap takes ~40-135 s at
these moduli, so the 40 bootstraps below took
1942.8 s live across four stages, over the
~5 minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged.py``, whose output
``ckks_ninth_bootstrap_delta27_multiseed_staged.json``
also ships with this module, and
``ckks_ninth_bootstrap_delta27_multiseed_demo()``
loads that file, re-runs the cheap plaintext
analyses live (EvalMod fit errors, coefficient
magnitudes, the arcsin safety check), recomputes
every verdict, the reproduction gates, the
chain-advance check and the ninth-increment spread
live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time, with per-stage times in
staged_stages and the cumulative total in
staged_seconds; the demo refuses to
run if the staged file is absent or its seed /
bootstrap count / attempt keys do not match. The
demo also loads the Round 190 staged records it
gates against (the ninth bootstrap on seed 151 and
the eighth-increment spread) and the Round 189
seventh-increment spread, the Round 188
sixth-increment spread, the Round 187
fifth-increment spread, the Round 186
fourth-increment spread, the Round 185
third-increment spread and the Round 184
second-increment spread from the neighbouring
round_190, round_189, round_188, round_187, round_186, round_185 and
round_184 directories by explicit parent-relative
path, and cross-checks the loaded values against this
module's embedded constants. The seed-151
reproduction config also re-runs the full chain
through the ninth bootstrap, so the demo gates the
Round 190 ninth values as well as the chained
totals, and every fresh seed's second, third,
fourth, fifth, sixth, seventh and eighth bootstraps
are gated against their Round 184, Round 185,
Round 186, Round 187, Round 188, Round 189 and
Round 190 staged values before its ninth bootstrap
is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees, the spread itself shows the ninth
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
# below. Four levels up from this file (round_191 ->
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
    "ckks_ninth_bootstrap_delta27_multiseed_staged.json")
# Round 190 staged records this demo gates against,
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
ROUND190_DIR = Path(__file__).resolve().parent.parent / "round_190"
ROUND173_DIR = Path(__file__).resolve().parent.parent / "round_173"
ROUND190_NINTH_STAGED_PATH = (
    ROUND190_DIR / "ckks_ninth_bootstrap_delta27_staged.json")
ROUND190_EIGHTH_MULTISEED_STAGED_PATH = (
    ROUND190_DIR
    / "ckks_eighth_bootstrap_delta27_multiseed_staged.json")
ROUND173_NINTH_MULTISEED_STAGED_PATH = (
    ROUND173_DIR
    / "ckks_ninth_bootstrap_multiseed_staged.json")
ROUND189_SEVENTH_MULTISEED_STAGED_PATH = (
    ROUND189_DIR
    / "ckks_seventh_bootstrap_delta27_multiseed_staged.json")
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
# Round 190 ninth-bootstrap reference, seed 151, from
# the Round 190 ninth staged record: the
# reproduction gate for the e9_seed151_reproduction
# config in the staged file. The demo cross-checks
# the loaded Round 190 ninth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND190_NINTH_CONTROL_X4 = 0.0002284872193055319
ROUND190_NINTH_CONTROL_X8 = 2.1029835860399563e-05
ROUND190_NINTH_FIRST_SCALED_BACK_X4 = 7.733588826178599e-05
ROUND190_NINTH_PRE_B2_X4 = 7.739057122796818e-05
ROUND190_NINTH_SECOND_BOOTSTRAP_X4 = 0.0003596108038287828
ROUND190_NINTH_SECOND_BOOTSTRAP_X8 = 1.973918325514101e-05
ROUND190_NINTH_SECOND_BOOTSTRAP_INCREMENT = 0.0002822202326008146
ROUND190_NINTH_PRE_B3_X4 = 0.0003596487595690855
ROUND190_NINTH_THIRD_BOOTSTRAP_X4 = 0.0006798818042373956
ROUND190_NINTH_THIRD_BOOTSTRAP_X8 = 3.9460501788286546e-05
ROUND190_NINTH_THIRD_BOOTSTRAP_INCREMENT = 0.0003202330446683101
ROUND190_NINTH_CHAIN_DIFF_SECOND = 5.468296618219416e-08
ROUND190_NINTH_CHAIN_DIFF_THIRD = 3.795574030269512e-08
ROUND190_NINTH_PRE_B4_X4 = 0.0006798546859286583
ROUND190_NINTH_FOURTH_BOOTSTRAP_X4 = 0.0007569928319066642
ROUND190_NINTH_FOURTH_BOOTSTRAP_X8 = 5.969133634256524e-05
ROUND190_NINTH_FOURTH_BOOTSTRAP_INCREMENT = 7.713814597800587e-05
ROUND190_NINTH_CHAIN_DIFF_FOURTH = -2.7118308737255833e-08
ROUND190_NINTH_PRE_B5_X4 = 0.0007570353111702559
ROUND190_NINTH_FIFTH_BOOTSTRAP_X4 = 0.0009383076146055808
ROUND190_NINTH_FIFTH_BOOTSTRAP_X8 = 8.296824476679476e-05
ROUND190_NINTH_FIFTH_BOOTSTRAP_INCREMENT = 0.00018127230343532494
ROUND190_NINTH_CHAIN_DIFF_FIFTH = 4.247926359171421e-08
ROUND190_NINTH_PRE_B6_X4 = 0.0009383048473314324
ROUND190_NINTH_SIXTH_BOOTSTRAP_X4 = 0.0011760663731849065
ROUND190_NINTH_SIXTH_BOOTSTRAP_X8 = 9.760295786068764e-05
ROUND190_NINTH_SIXTH_BOOTSTRAP_INCREMENT = 0.00023776152585347412
ROUND190_NINTH_CHAIN_DIFF_SIXTH = -2.7672741484364646e-09
ROUND190_NINTH_PRE_B7_X4 = 0.001176110268421508
ROUND190_NINTH_SEVENTH_BOOTSTRAP_X4 = 0.0013120638913109782
ROUND190_NINTH_SEVENTH_BOOTSTRAP_X8 = 0.00011040338166017091
ROUND190_NINTH_SEVENTH_BOOTSTRAP_INCREMENT = 0.0001359536228894701
ROUND190_NINTH_CHAIN_DIFF_SEVENTH = 4.389523660156512e-08
ROUND190_NINTH_PRE_B8_X4 = 0.001312037528289857
ROUND190_NINTH_EIGHTH_BOOTSTRAP_X4 = 0.0016156897257973452
ROUND190_NINTH_EIGHTH_BOOTSTRAP_X8 = 0.00011809735221194734
ROUND190_NINTH_EIGHTH_BOOTSTRAP_INCREMENT = 0.0003036521975074882
ROUND190_NINTH_CHAIN_DIFF_EIGHTH = -2.6363021121168784e-08
ROUND190_NINTH_PRE_B9_X4 = 0.0016157241327155458
ROUND190_NINTH_NINTH_BOOTSTRAP_X4 = 0.0017529261531540822
ROUND190_NINTH_NINTH_BOOTSTRAP_X8 = 0.00012233876248931436
ROUND190_NINTH_NINTH_BOOTSTRAP_INCREMENT = 0.0001372020204385364
ROUND190_NINTH_CHAIN_DIFF_NINTH = 3.440691820062562e-08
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
# Round 173 DELTA 2**26 ninth-increment multi-seed
# spread, the cross-DELTA baseline each fresh seed's
# DELTA 2**27 ninth increment is compared against.
# Seed 151 is the Round 172 ninth bootstrap; seeds
# 152-154 are the Round 173 multiseed record. Mean
# over the four seeds is +0.00055160993.
ROUND173_NINTH_INCREMENT_DELTA26 = {
    151: 0.0005922953976014275,
    152: 0.0003349827548796225,
    153: 0.0005030984404627765,
    154: 0.0007760631227617149,
}
ROUND173_NINTH_X4_DELTA26 = {
    151: 0.004427333496973317,
    152: 0.0055134709089220075,
    153: 0.0037769559307826214,
    154: 0.004162472255542285,
}
ROUND173_NINTH_X8_DELTA26 = {
    151: 0.0005424050547171232,
    152: 0.0006976057009712406,
    153: 0.0004556214335081494,
    154: 0.000537016396639356,
}
# Round 190 eighth-multiseed reference at DELTA 2**27:
# the per-seed eighth-bootstrap values each config's
# chain must reproduce before its ninth bootstrap is
# trusted.
ROUND190_EIGHTH_X4_DELTA27 = {
    151: 0.0016156897257973452,
    152: 0.001881432939509945,
    153: 0.003406022968066753,
    154: 0.0024441372473887613,
}
ROUND190_EIGHTH_X8_DELTA27 = {
    151: 0.00011809735221194734,
    152: 0.00023169791921484625,
    153: 0.000316365131687343,
    154: 0.000289333930389638,
}
ROUND190_EIGHTH_INCREMENT_DELTA27 = {
    151: 0.0003036521975074882,
    152: 0.0002250700157998757,
    153: 0.00045576222252651953,
    154: 0.0002682756335087564,
}
# Round 188 sixth-multiseed reference at DELTA 2**27:
# the per-seed sixth-bootstrap values each config's
# chain must reproduce before its ninth bootstrap is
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
# Round 190 budget at the eighth-bootstrap mean pace:
# 24.47 refreshes remain, crossing projected near the
# 32nd bootstrap (8 + 24.47).
ROUND190_REFRESHES_AT_EIGHTH_PACE_MEAN = 24.47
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
EXPECTED_BOOTSTRAPS = 40
CHAIN_STEP_NAMES = (
    "second",
    "third",
    "fourth",
    "fifth",
    "sixth",
    "seventh",
    "eighth",
    "ninth",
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


def ckks_ninth_bootstrap_delta27_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py, one bootstrap "
            "takes ~40-135 s at these moduli, so the 40 "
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
            "(%r of 40 bootstraps, attempts %r); re-run "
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
                or "eighth_bootstrap" not in att
                or "ninth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / seventh / eighth / "
                "ninth bootstrap); "
                "re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Load the Round 190 staged records this demo
    # gates against, by explicit parent-relative path.
    # The ninth-bootstrap record on seed 151 (Round
    # 190 ninth staged file), the eighth-increment
    # spread (Round 190 eighth-multiseed staged file),
    # the seventh-increment spread (Round 189
    # seventh-multiseed staged file), the
    # sixth-increment spread (Round 188
    # sixth-multiseed staged file), the fifth-increment
    # spread (Round 187 fifth-multiseed staged file),
    # the fourth-increment spread (Round 186
    # fourth-multiseed staged file), the
    # third-increment spread (Round 185
    # third-multiseed staged file) and the
    # second-increment spread (Round 184
    # second-multiseed staged file). The DELTA 2**26
    # ninth-increment spread (Round 173 ninth-multiseed
    # staged file) is the cross-DELTA baseline; its
    # layout differs (top-level ninth_multiseed dict
    # plus a seed-151 reference in config), so it is
    # checked in its own block below.
    if not ROUND190_NINTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 190 ninth staged record not found at %s; "
            "the reproduction gate needs it"
            % ROUND190_NINTH_STAGED_PATH)
    if not ROUND190_EIGHTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 190 eighth-multiseed staged record not "
            "found at %s; the eighth-bootstrap gate needs it"
            % ROUND190_EIGHTH_MULTISEED_STAGED_PATH)
    if not ROUND173_NINTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 173 ninth-multiseed staged record not "
            "found at %s; the cross-DELTA baseline needs it"
            % ROUND173_NINTH_MULTISEED_STAGED_PATH)
    if not ROUND189_SEVENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 189 seventh-multiseed staged record not "
            "found at %s; the seventh-bootstrap gate needs it"
            % ROUND189_SEVENTH_MULTISEED_STAGED_PATH)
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
    with open(ROUND190_NINTH_STAGED_PATH) as f:
        r190_ninth = json.load(f)
    with open(ROUND190_EIGHTH_MULTISEED_STAGED_PATH) as f:
        r190_eighth_multi = json.load(f)
    with open(ROUND173_NINTH_MULTISEED_STAGED_PATH) as f:
        r173_ninth_multi = json.load(f)
    with open(ROUND189_SEVENTH_MULTISEED_STAGED_PATH) as f:
        r189_seventh_multi = json.load(f)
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
    if r190_ninth.get("seed") != 151:
        raise RuntimeError(
            "Round 190 ninth staged record is for seed %r, "
            "not seed 151" % r190_ninth.get("seed"))
    if sorted(r190_eighth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 190 eighth-multiseed staged record has "
            "attempts %r; re-check the round_190 directory"
            % sorted(r190_eighth_multi.get("attempts", {}).keys()))
    if sorted(r173_ninth_multi.get("ninth_multiseed", {}).keys()) != [
            "ninth_seed152", "ninth_seed153", "ninth_seed154"]:
        raise RuntimeError(
            "Round 173 ninth-multiseed staged record has "
            "keys %r; re-check the round_173 directory"
            % sorted(r173_ninth_multi.get(
                "ninth_multiseed", {}).keys()))
    if r173_ninth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 173 ninth-multiseed staged record is for "
            "seed %r, not seed 151"
            % r173_ninth_multi.get("seed"))
    if sorted(r189_seventh_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 189 seventh-multiseed staged record has "
            "attempts %r; re-check the round_189 directory"
            % sorted(r189_seventh_multi.get("attempts", {}).keys()))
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
    r190_ninth_att = r190_ninth["attempts"][
        "e9_delta27_reproduction"]
    # Cross-check the loaded Round 190 ninth values
    # against this module's embedded constants, so a
    # stale or edited staged file cannot pass silently.
    loaded_ninth_pairs = (
        ("control", "stage1_x4_error",
         ROUND190_NINTH_CONTROL_X4),
        ("control", "stage1_x8_error",
         ROUND190_NINTH_CONTROL_X8),
        ("first_bootstrap",
         "x4_error_after_first_bootstrap_scaled_back",
         ROUND190_NINTH_FIRST_SCALED_BACK_X4),
        (None, "x4_error_before_second_bootstrap",
         ROUND190_NINTH_PRE_B2_X4),
        (None, "x4_error_after_second_bootstrap",
         ROUND190_NINTH_SECOND_BOOTSTRAP_X4),
        (None, "x8_error_after_second_bootstrap",
         ROUND190_NINTH_SECOND_BOOTSTRAP_X8),
        (None, "second_bootstrap_added_error",
         ROUND190_NINTH_SECOND_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_third_bootstrap",
         ROUND190_NINTH_PRE_B3_X4),
        (None, "x4_error_after_third_bootstrap",
         ROUND190_NINTH_THIRD_BOOTSTRAP_X4),
        (None, "x8_error_after_third_bootstrap",
         ROUND190_NINTH_THIRD_BOOTSTRAP_X8),
        (None, "third_bootstrap_added_error",
         ROUND190_NINTH_THIRD_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fourth_bootstrap",
         ROUND190_NINTH_PRE_B4_X4),
        (None, "x4_error_after_fourth_bootstrap",
         ROUND190_NINTH_FOURTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fourth_bootstrap",
         ROUND190_NINTH_FOURTH_BOOTSTRAP_X8),
        (None, "fourth_bootstrap_added_error",
         ROUND190_NINTH_FOURTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fifth_bootstrap",
         ROUND190_NINTH_PRE_B5_X4),
        (None, "x4_error_after_fifth_bootstrap",
         ROUND190_NINTH_FIFTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fifth_bootstrap",
         ROUND190_NINTH_FIFTH_BOOTSTRAP_X8),
        (None, "fifth_bootstrap_added_error",
         ROUND190_NINTH_FIFTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_sixth_bootstrap",
         ROUND190_NINTH_PRE_B6_X4),
        (None, "x4_error_after_sixth_bootstrap",
         ROUND190_NINTH_SIXTH_BOOTSTRAP_X4),
        (None, "x8_error_after_sixth_bootstrap",
         ROUND190_NINTH_SIXTH_BOOTSTRAP_X8),
        (None, "sixth_bootstrap_added_error",
         ROUND190_NINTH_SIXTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_seventh_bootstrap",
         ROUND190_NINTH_PRE_B7_X4),
        (None, "x4_error_after_seventh_bootstrap",
         ROUND190_NINTH_SEVENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_seventh_bootstrap",
         ROUND190_NINTH_SEVENTH_BOOTSTRAP_X8),
        (None, "seventh_bootstrap_added_error",
         ROUND190_NINTH_SEVENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_eighth_bootstrap",
         ROUND190_NINTH_PRE_B8_X4),
        (None, "x4_error_after_eighth_bootstrap",
         ROUND190_NINTH_EIGHTH_BOOTSTRAP_X4),
        (None, "x8_error_after_eighth_bootstrap",
         ROUND190_NINTH_EIGHTH_BOOTSTRAP_X8),
        (None, "eighth_bootstrap_added_error",
         ROUND190_NINTH_EIGHTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_ninth_bootstrap",
         ROUND190_NINTH_PRE_B9_X4),
        (None, "x4_error_after_ninth_bootstrap",
         ROUND190_NINTH_NINTH_BOOTSTRAP_X4),
        (None, "x8_error_after_ninth_bootstrap",
         ROUND190_NINTH_NINTH_BOOTSTRAP_X8),
        (None, "ninth_bootstrap_added_error",
         ROUND190_NINTH_NINTH_BOOTSTRAP_INCREMENT),
    )
    loaded_ninth_match = all(
        abs((r190_ninth_att[sub][field] if sub is not None
             else r190_ninth_att[field]) - value)
        <= FLOAT_TOLERANCE
        for sub, field, value in loaded_ninth_pairs)
    loaded_chain_match = (
        abs(r190_ninth_att["chain_advance"]["steps"]["second"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_SECOND)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["third"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_THIRD)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["fourth"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_FOURTH)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["fifth"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_FIFTH)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["sixth"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_SIXTH)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["seventh"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_SEVENTH)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["eighth"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_EIGHTH)
        <= FLOAT_TOLERANCE
        and abs(r190_ninth_att["chain_advance"]["steps"]["ninth"][
            "diff_vs_previous_bootstrap"]
            - ROUND190_NINTH_CHAIN_DIFF_NINTH)
        <= FLOAT_TOLERANCE)
    if not loaded_ninth_match or not loaded_chain_match:
        raise RuntimeError(
            "loaded Round 190 ninth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_190")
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
    # Cross-check the loaded Round 190 eighth-multiseed
    # values against the embedded per-seed constants.
    loaded_eighth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec8 = r190_eighth_multi["attempts"][key]
        if (abs(rec8["x4_error_after_eighth_bootstrap"]
                - ROUND190_EIGHTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec8["x8_error_after_eighth_bootstrap"]
                       - ROUND190_EIGHTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec8["eighth_bootstrap_added_error"]
                       - ROUND190_EIGHTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_eighth_match = False
    if not loaded_eighth_match:
        raise RuntimeError(
            "loaded Round 190 eighth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_190")
    # Cross-check the loaded Round 173 ninth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 comes from the
    # config reference, seeds 152-154 from the
    # ninth_multiseed dict.
    loaded_d26_ninth_match = True
    d26_seed151_ref = r173_ninth_multi["config"][
        "round172_ninth_seed151_reference"]
    if (abs(d26_seed151_ref["ninth_x4_error"]
            - ROUND173_NINTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["ninth_x8_error"]
                   - ROUND173_NINTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["ninth_increment"]
                   - ROUND173_NINTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_ninth_match = False
    for seed, key in (
            (152, "ninth_seed152"),
            (153, "ninth_seed153"),
            (154, "ninth_seed154")):
        rec9 = r173_ninth_multi["ninth_multiseed"][key]
        if (abs(rec9["x4_error_after_ninth_bootstrap"]
                - ROUND173_NINTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec9["x8_error_after_ninth_bootstrap"]
                       - ROUND173_NINTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec9["ninth_bootstrap_added_error"]
                       - ROUND173_NINTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_ninth_match = False
    if not loaded_d26_ninth_match:
        raise RuntimeError(
            "loaded Round 173 ninth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_173")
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
    # match the Round 190 ninth staged record on every
    # value (control, first scaled-back, pre-second,
    # second x4 and x8, increment, pre-third, third x4
    # and x8, increment, pre-fourth, fourth x4 and x8,
    # increment, pre-fifth, fifth x4 and x8, increment,
    # pre-sixth, sixth x4 and x8, increment, pre-seventh,
    # seventh x4 and x8, increment, pre-eighth, eighth x4
    # and x8, increment, pre-ninth, ninth x4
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
        "control_delta_vs_round190_ninth":
            repro["control"]["stage1_x4_error"]
            - r190_ninth_att["control"]["stage1_x4_error"],
        "control_x8_delta_vs_round190_ninth":
            repro["control"]["stage1_x8_error"]
            - r190_ninth_att["control"]["stage1_x8_error"],
        "first_scaled_back_delta_vs_round190_ninth":
            repro["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - r190_ninth_att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "pre_second_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_second_bootstrap"]
            - r190_ninth_att["x4_error_before_second_bootstrap"],
        "second_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_second_bootstrap"]
            - r190_ninth_att["x4_error_after_second_bootstrap"],
        "second_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_second_bootstrap"]
            - r190_ninth_att["x8_error_after_second_bootstrap"],
        "second_bootstrap_increment_delta_vs_round190_ninth":
            repro["second_bootstrap_added_error"]
            - r190_ninth_att["second_bootstrap_added_error"],
        "pre_third_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_third_bootstrap"]
            - r190_ninth_att["x4_error_before_third_bootstrap"],
        "third_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_third_bootstrap"]
            - r190_ninth_att["x4_error_after_third_bootstrap"],
        "third_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_third_bootstrap"]
            - r190_ninth_att["x8_error_after_third_bootstrap"],
        "third_bootstrap_increment_delta_vs_round190_ninth":
            repro["third_bootstrap_added_error"]
            - r190_ninth_att["third_bootstrap_added_error"],
        "pre_fourth_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_fourth_bootstrap"]
            - r190_ninth_att["x4_error_before_fourth_bootstrap"],
        "fourth_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_fourth_bootstrap"]
            - r190_ninth_att["x4_error_after_fourth_bootstrap"],
        "fourth_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_fourth_bootstrap"]
            - r190_ninth_att["x8_error_after_fourth_bootstrap"],
        "fourth_bootstrap_increment_delta_vs_round190_ninth":
            repro["fourth_bootstrap_added_error"]
            - r190_ninth_att["fourth_bootstrap_added_error"],
        "pre_fifth_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_fifth_bootstrap"]
            - r190_ninth_att["x4_error_before_fifth_bootstrap"],
        "fifth_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_fifth_bootstrap"]
            - r190_ninth_att["x4_error_after_fifth_bootstrap"],
        "fifth_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_fifth_bootstrap"]
            - r190_ninth_att["x8_error_after_fifth_bootstrap"],
        "fifth_bootstrap_increment_delta_vs_round190_ninth":
            repro["fifth_bootstrap_added_error"]
            - r190_ninth_att["fifth_bootstrap_added_error"],
        "pre_sixth_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_sixth_bootstrap"]
            - r190_ninth_att["x4_error_before_sixth_bootstrap"],
        "sixth_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_sixth_bootstrap"]
            - r190_ninth_att["x4_error_after_sixth_bootstrap"],
        "sixth_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_sixth_bootstrap"]
            - r190_ninth_att["x8_error_after_sixth_bootstrap"],
        "sixth_bootstrap_increment_delta_vs_round190_ninth":
            repro["sixth_bootstrap_added_error"]
            - r190_ninth_att["sixth_bootstrap_added_error"],
        "pre_seventh_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_seventh_bootstrap"]
            - r190_ninth_att["x4_error_before_seventh_bootstrap"],
        "seventh_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_seventh_bootstrap"]
            - r190_ninth_att["x4_error_after_seventh_bootstrap"],
        "seventh_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_seventh_bootstrap"]
            - r190_ninth_att["x8_error_after_seventh_bootstrap"],
        "seventh_bootstrap_increment_delta_vs_round190_ninth":
            repro["seventh_bootstrap_added_error"]
            - r190_ninth_att["seventh_bootstrap_added_error"],
        "pre_eighth_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_eighth_bootstrap"]
            - r190_ninth_att["x4_error_before_eighth_bootstrap"],
        "eighth_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_eighth_bootstrap"]
            - r190_ninth_att["x4_error_after_eighth_bootstrap"],
        "eighth_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_eighth_bootstrap"]
            - r190_ninth_att["x8_error_after_eighth_bootstrap"],
        "eighth_bootstrap_increment_delta_vs_round190_ninth":
            repro["eighth_bootstrap_added_error"]
            - r190_ninth_att["eighth_bootstrap_added_error"],
        "chain_advance_second_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["second"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "second"]["diff_vs_previous_bootstrap"],
        "chain_advance_third_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["third"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "third"]["diff_vs_previous_bootstrap"],
        "chain_advance_fourth_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["fourth"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "fourth"]["diff_vs_previous_bootstrap"],
        "chain_advance_fifth_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["fifth"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "fifth"]["diff_vs_previous_bootstrap"],
        "chain_advance_sixth_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["sixth"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "sixth"]["diff_vs_previous_bootstrap"],
        "chain_advance_seventh_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["seventh"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "seventh"]["diff_vs_previous_bootstrap"],
        "chain_advance_eighth_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["eighth"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "eighth"]["diff_vs_previous_bootstrap"],
        "pre_ninth_bootstrap_delta_vs_round190_ninth":
            repro["x4_error_before_ninth_bootstrap"]
            - r190_ninth_att["x4_error_before_ninth_bootstrap"],
        "ninth_bootstrap_x4_delta_vs_round190_ninth":
            repro["x4_error_after_ninth_bootstrap"]
            - r190_ninth_att["x4_error_after_ninth_bootstrap"],
        "ninth_bootstrap_x8_delta_vs_round190_ninth":
            repro["x8_error_after_ninth_bootstrap"]
            - r190_ninth_att["x8_error_after_ninth_bootstrap"],
        "ninth_bootstrap_increment_delta_vs_round190_ninth":
            repro["ninth_bootstrap_added_error"]
            - r190_ninth_att["ninth_bootstrap_added_error"],
        "chain_advance_ninth_diff_delta_vs_round190_ninth":
            repro["chain_advance"]["steps"]["ninth"][
                "diff_vs_previous_bootstrap"]
            - r190_ninth_att["chain_advance"]["steps"][
                "ninth"]["diff_vs_previous_bootstrap"],
        "float_tolerance": FLOAT_TOLERANCE,
        "tolerance_note": (
            "absolute tolerance 1e-9, never exact "
            "equality on a computed float: cross-version "
            "summation drift is ~1 ULP (~2e-19), far "
            "below this tolerance"),
    }
    repro_deltas = [v for k, v in reproduction.items()
                    if k.endswith("_vs_round190_ninth")]
    reproduction["reproduces_round190_ninth_within_tolerance"] = all(
        abs(d) <= FLOAT_TOLERANCE for d in repro_deltas)
    reproduction["max_abs_delta_vs_round190_ninth"] = max(
        abs(d) for d in repro_deltas)
    if not reproduction["reproduces_round190_ninth_within_tolerance"]:
        raise RuntimeError(
            "e9_seed151_reproduction drifted from Round 190 "
            "ninth by more than %g: %r; the machinery "
            "changed, do not trust the fresh-seed numbers"
            % (FLOAT_TOLERANCE, reproduction))
    # ---- Second-bootstrap gate, every seed: each
    # attempt's second bootstrap must match its Round
    # 184 second-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the eighth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas2["max_abs_delta"],
                   FLOAT_TOLERANCE))
    second_gate_all_pass = all(
        second_gate[s]["passes_within_tolerance"] for s in SEEDS)
    second_gate_max_delta = max(
        second_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Third-bootstrap gate, every seed: each
    # attempt's third bootstrap must match its Round
    # 185 third-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the eighth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas3["max_abs_delta"],
                   FLOAT_TOLERANCE))
    third_gate_all_pass = all(
        third_gate[s]["passes_within_tolerance"] for s in SEEDS)
    third_gate_max_delta = max(
        third_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fourth-bootstrap gate, every seed: each
    # attempt's fourth bootstrap must match its Round
    # 186 fourth-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the eighth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas4["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fourth_gate_all_pass = all(
        fourth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fourth_gate_max_delta = max(
        fourth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fifth-bootstrap gate, every seed: each
    # attempt's fifth bootstrap must match its Round
    # 187 fifth-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the eighth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas5["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fifth_gate_all_pass = all(
        fifth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fifth_gate_max_delta = max(
        fifth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Sixth-bootstrap gate, every seed: each
    # attempt's sixth bootstrap must match its Round
    # 188 sixth-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the eighth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas6["max_abs_delta"],
                   FLOAT_TOLERANCE))
    sixth_gate_all_pass = all(
        sixth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    sixth_gate_max_delta = max(
        sixth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Seventh-bootstrap gate, every seed: each
    # attempt's seventh bootstrap must match its Round
    # 189 seventh-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the ninth number must not be trusted.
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
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas7["max_abs_delta"],
                   FLOAT_TOLERANCE))
    seventh_gate_all_pass = all(
        seventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    seventh_gate_max_delta = max(
        seventh_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Eighth-bootstrap gate, every seed: each
    # attempt's eighth bootstrap must match its Round
    # 190 eighth-multiseed staged value within 1e-9,
    # or the chain drifted before the ninth bootstrap
    # and the ninth number must not be trusted.
    eighth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref8 = r190_eighth_multi["attempts"][key]
        deltas8 = {
            "x4_delta_vs_round190_eighth_multiseed":
                rec["x4_error_after_eighth_bootstrap"]
                - ref8["x4_error_after_eighth_bootstrap"],
            "x8_delta_vs_round190_eighth_multiseed":
                rec["x8_error_after_eighth_bootstrap"]
                - ref8["x8_error_after_eighth_bootstrap"],
            "increment_delta_vs_round190_eighth_multiseed":
                rec["eighth_bootstrap_added_error"]
                - ref8["eighth_bootstrap_added_error"],
        }
        deltas8["max_abs_delta"] = max(
            abs(v) for v in deltas8.values())
        deltas8["passes_within_tolerance"] = (
            deltas8["max_abs_delta"] <= FLOAT_TOLERANCE)
        eighth_gate[seed] = deltas8
        if not deltas8["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d eighth bootstrap drifted from its "
                "Round 190 eighth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the ninth bootstrap"
                % (seed, deltas8["max_abs_delta"],
                   FLOAT_TOLERANCE))
    eighth_gate_all_pass = all(
        eighth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    eighth_gate_max_delta = max(
        eighth_gate[s]["max_abs_delta"] for s in SEEDS)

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
            "x4_error_before_ninth_bootstrap":
                rec["x4_error_before_ninth_bootstrap"],
            "ninth_bootstrap": rec["ninth_bootstrap"],
            "x4_error_after_ninth_bootstrap":
                rec["x4_error_after_ninth_bootstrap"],
            "x8_error_after_ninth_bootstrap":
                rec["x8_error_after_ninth_bootstrap"],
            "ninth_bootstrap_added_error":
                rec["ninth_bootstrap_added_error"],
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
            "ninth_increment_ratio_vs_eighth_increment":
                rec["ninth_bootstrap_added_error"]
                / rec["eighth_bootstrap_added_error"],
            "ninth_increment_fell_vs_eighth_increment":
                rec["ninth_bootstrap_added_error"]
                < rec["eighth_bootstrap_added_error"],
            "ninth_increment_grew_vs_eighth_increment":
                rec["ninth_bootstrap_added_error"]
                > rec["eighth_bootstrap_added_error"],
            "carried_error_share_of_ninth_total":
                rec["x4_error_before_ninth_bootstrap"]
                / rec["x4_error_after_ninth_bootstrap"],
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
            "delta26_ninth_increment":
                ROUND173_NINTH_INCREMENT_DELTA26[seed],
            "delta26_ninth_x4":
                ROUND173_NINTH_X4_DELTA26[seed],
            "ninth_increment_ratio_vs_delta26":
                rec["ninth_bootstrap_added_error"]
                / ROUND173_NINTH_INCREMENT_DELTA26[seed],
            "ninth_total_ratio_vs_delta26":
                rec["x4_error_after_ninth_bootstrap"]
                / ROUND173_NINTH_X4_DELTA26[seed],
            "ninth_increment_over_bootstrap2_own_noise":
                rec["ninth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_ninth_bootstrap"])
                / rec["ninth_bootstrap_added_error"],
        }

    ninth_incrs = [seed_attempts[s]["ninth_bootstrap_added_error"]
                   for s in SEEDS]
    eighth_incrs = [seed_attempts[s]["eighth_bootstrap_added_error"]
                    for s in SEEDS]
    ninth_totals = [seed_attempts[s]["x4_error_after_ninth_bootstrap"]
                    for s in SEEDS]
    eighth_totals = [seed_attempts[s]["x4_error_after_eighth_bootstrap"]
                     for s in SEEDS]
    ninth_totals8 = [seed_attempts[s]["x8_error_after_ninth_bootstrap"]
                     for s in SEEDS]
    ninth_ratios = [seed_attempts[s][
        "ninth_increment_ratio_vs_eighth_increment"] for s in SEEDS]
    ninth_d26_ratios = [seed_attempts[s][
        "ninth_increment_ratio_vs_delta26"] for s in SEEDS]
    second_incrs = [seed_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    eighth_mean = sum(eighth_incrs) / len(eighth_incrs)
    eighth_mean_total = sum(eighth_totals) / len(eighth_totals)
    seventh_incrs = [seed_attempts[s]["seventh_bootstrap_added_error"]
                     for s in SEEDS]
    seventh_totals = [seed_attempts[s]["x4_error_after_seventh_bootstrap"]
                      for s in SEEDS]
    seventh_mean = sum(seventh_incrs) / len(seventh_incrs)
    sixth_incrs = [seed_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    sixth_totals = [seed_attempts[s]["x4_error_after_sixth_bootstrap"]
                    for s in SEEDS]
    sixth_mean = sum(sixth_incrs) / len(sixth_incrs)
    ninth_mean = sum(ninth_incrs) / len(ninth_incrs)
    ninth_mean_total = sum(ninth_totals) / len(ninth_totals)
    d26_ninth_mean = sum(ROUND173_NINTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_ninth_mean_total = sum(ROUND173_NINTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    ratio_of_means_vs_d26 = ninth_mean / d26_ninth_mean
    ratio_vs_seed151 = ninth_mean / ninth_incrs[0]
    ratio_vs_eighth_mean = ninth_mean / eighth_mean
    fresh_incrs = ninth_incrs[1:]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / ninth_incrs[0]
    fresh_totals = ninth_totals[1:]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "ninth_increment_grew_vs_eighth_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "ninth_increment_grew_vs_eighth_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    ninth_pcts = [
        100 * (ninth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - ninth_mean_total) / ninth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)

    ninth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "ninth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, ninth_incrs)),
        "ninth_bootstrap_increment_min": min(ninth_incrs),
        "ninth_bootstrap_increment_max": max(ninth_incrs),
        "ninth_bootstrap_increment_mean": ninth_mean,
        "ninth_bootstrap_increment_range":
            max(ninth_incrs) - min(ninth_incrs),
        "ninth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, ninth_totals)),
        "ninth_bootstrap_x4_min": min(ninth_totals),
        "ninth_bootstrap_x4_max": max(ninth_totals),
        "ninth_bootstrap_x4_mean": ninth_mean_total,
        "ninth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, ninth_totals8)),
        "ninth_bootstrap_x8_min": min(ninth_totals8),
        "ninth_bootstrap_x8_max": max(ninth_totals8),
        "ninth_bootstrap_x8_mean":
            sum(ninth_totals8) / len(ninth_totals8),
        "eighth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, eighth_incrs)),
        "eighth_bootstrap_increment_mean": eighth_mean,
        "eighth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, eighth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "ninth_increment_ratio_vs_eighth_by_seed": dict(
            zip(SEEDS, ninth_ratios)),
        "ninth_increment_ratio_vs_eighth_min":
            min(ninth_ratios),
        "ninth_increment_ratio_vs_eighth_max":
            max(ninth_ratios),
        "ninth_increment_ratio_vs_eighth_mean":
            sum(ninth_ratios) / len(ninth_ratios),
        "ninth_increment_mean_over_eighth_increment_mean":
            ratio_vs_eighth_mean,
        "ninth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SEEDS, ninth_d26_ratios)),
        "ninth_increment_ratio_vs_delta26_min":
            min(ninth_d26_ratios),
        "ninth_increment_ratio_vs_delta26_max":
            max(ninth_d26_ratios),
        "ninth_increment_ratio_vs_delta26_mean":
            sum(ninth_d26_ratios) / len(ninth_d26_ratios),
        "ninth_increment_mean_over_delta26_ninth_mean":
            ratio_of_means_vs_d26,
        "delta26_ninth_increment_by_seed": dict(
            (s, ROUND173_NINTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_ninth_increment_mean": d26_ninth_mean,
        "delta26_ninth_x4_by_seed": dict(
            (s, ROUND173_NINTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_ninth_x4_mean": d26_ninth_mean_total,
        "ninth_total_mean_over_delta26_ninth_total_mean":
            ninth_mean_total / d26_ninth_mean_total,
        "ninth_increment_mean_over_seed151_ninth_increment":
            ratio_vs_seed151,
        "seed151_ninth_increment": ninth_incrs[0],
        "fresh_seed_ninth_increments": fresh_incrs,
        "fresh_seed_ninth_increment_mean": fresh_mean,
        "fresh_seed_ninth_mean_over_seed151_ninth_increment":
            fresh_ratio_vs_seed151,
        "fresh_seed_ninth_totals": fresh_totals,
        "fresh_seed_ninth_total_mean": fresh_mean_total,
        "ninth_increment_grew_vs_eighth_on_seeds": grew_seeds,
        "ninth_increment_grew_vs_eighth_on_fresh_seeds": grew_fresh,
        "ninth_increment_fell_vs_eighth_on_seeds": fell_seeds,
        "ninth_increment_fell_vs_eighth_on_fresh_seeds": fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in ninth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in ninth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in ninth_totals),
        "worst_usable_margin": USABLE - max(ninth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in ninth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in ninth_totals8),
        "worst_x8_over_relative_bar":
            max(ninth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_measured_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            9 + mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            9 + fresh_mean_pace_budget,
        "round190_budget_mean_refreshes":
            ROUND190_REFRESHES_AT_EIGHTH_PACE_MEAN,
        "carried_error_share_of_ninth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_ninth_total"]
                for s in SEEDS])),
        "ninth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "ninth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed151_ninth_provenance": (
            "seed 151 is the Round 190 ninth config re-run "
            "this round (staged record e9_seed151_reproduction, "
            "gated against the Round 190 ninth staged record "
            "with drift 0.0); seeds 152-154 were measured fresh "
            "this round, each gated on its Round 184 "
            "second-multiseed, Round 185 third-multiseed, "
            "Round 186 fourth-multiseed, Round 187 "
            "fifth-multiseed, Round 188 sixth-multiseed, "
            "Round 189 seventh-multiseed and Round 190 "
            "eighth-multiseed staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the ninth bootstrap on the "
            "eighth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(ninth_incrs) > 0:
        ninth_multiseed[
            "ninth_bootstrap_increment_max_over_min"] = (
            max(ninth_incrs) / min(ninth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seed_attempts[seed]
        verdicts["ninth_seed%d_ninth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_ninth_bootstrap"],
                      X4_MAX))
        verdicts["ninth_seed%d_ninth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_ninth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "ninth_seed%d_ninth_bootstrap_x8" % seed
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
    # All eight chained steps of every seed are verified
    # by measurement against the staged errors, and
    # the recomputed check is cross-checked against
    # the per-seed chain-advance record the staged
    # driver recorded at build time. A failure here
    # refuses to report the ninth numbers: a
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
            "ninth multiseed chain-advance check FAILED on "
            "at least one seed: %r; a chained step did not "
            "take the previous bootstrap's output as its "
            "input, do not trust the ninth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: Round 190's 54.8 percent
    # fall is the claim under test. It settles as
    # systematic only if the fresh seeds also fall
    # against their own eighth increments; the
    # multi-seed mean is the number a tenth bootstrap
    # must be budgeted against. Growth and fall counts
    # come from direct increment comparison, not from
    # ratios: a ratio against a negative increment is
    # meaningless as a percent.
    if fell_fresh == 3:
        fall_claim = (
            "the 54.8 percent fall IS systematic: the "
            "ninth increment falls on all 3 fresh seeds")
        fall_claim_short = "systematic"
        systematic_word = "systematic"
    elif fell_fresh == 0:
        fall_claim = (
            "the 54.8 percent fall does NOT survive as "
            "a general claim: the ninth increment grows "
            "on all 3 fresh seeds")
        fall_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    else:
        fall_claim = (
            "the 54.8 percent fall does NOT survive as "
            "a general claim: the ninth increment falls "
            "on only %d of 3 fresh seeds" % fell_fresh)
        fall_claim_short = "a single-seed effect"
        systematic_word = "a single-seed effect"
    if fell_fresh == 3:
        honest_reading = (
            "the honest reading is that the fall IS "
            "systematic: all three fresh seeds fall, and "
            "the ninth increment sits below the eighth "
            "increment on the multi-seed mean as well as "
            "on every seed.")
    elif fell_fresh == 0:
        honest_reading = (
            "the honest reading is that the fall does "
            "NOT hold at all: all three fresh seeds grow, "
            "so seed 151's 54.8 percent fall was a "
            "single-seed effect in the other direction.")
    else:
        honest_reading = (
            "the honest reading is that the direction is "
            "mixed: the ninth increment falls on %d of 3 "
            "fresh seeds, so seed 151's 54.8 percent "
            "fall was partly seed luck and the "
            "multi-seed mean (ratio %.2f vs seed 151) is "
            "the number to budget against, not the "
            "+%.8f point."
            % (fell_fresh, ratio_vs_seed151, ninth_incrs[0]))
    worst_ninth_seed = SEEDS[ninth_totals.index(
        max(ninth_totals))]
    spread_verdict = {
        "seed151_ninth_increment":
            ROUND190_NINTH_NINTH_BOOTSTRAP_INCREMENT,
        "seed151_ninth_increment_ratio_vs_eighth":
            ninth_ratios[0],
        "fresh_seed_ninth_increments": fresh_incrs,
        "fresh_seed_ninth_ratios_vs_eighth":
            ninth_ratios[1:],
        "ninth_increment_grew_on_fresh_seeds": grew_fresh,
        "ninth_increment_fell_on_fresh_seeds": fell_fresh,
        "verdict": (
            "%s - the multi-seed ninth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and "
            "the ninth totals %.4g to %.4g (mean %.4g); "
            "seed 151 %s %.1f percent (ratio %.2f), seed "
            "152 %s %.1f percent (ratio %.2f), seed 153 "
            "%s %.1f percent (ratio %.2f), and seed 154 "
            "%s %.1f percent (ratio %.2f). The ratio of "
            "the means vs the DELTA 2**26 ninth-increment "
            "mean is %.2f (mean DELTA 2**27 increment "
            "+%.4g vs mean DELTA 2**26 ninth increment "
            "+%.4g), so the ninth increment is %s %.1f "
            "percent vs DELTA 2**26 on the multi-seed "
            "mean, inside a %.4g spread. The four-seed "
            "mean sits %.2fx the seed-151 ninth increment "
            "(+%.4g vs +%.4g), and the fresh-seed mean "
            "+%.4g sits %.2fx seed 151. The ninth increment "
            "sits %.2fx the settled eighth mean on the ratio "
            "of the means (+%.4g vs +%.4g), and the mean of "
            "the per-seed ratios vs the eighth increment is "
            "%.2f. %s %d of 4 ninth "
            "totals cross the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and all four meet the "
            "relative bar on x^4 and x^8."
            % (fall_claim,
               min(ninth_incrs), max(ninth_incrs),
               max(ninth_incrs) - min(ninth_incrs),
               ninth_mean,
               min(ninth_totals), max(ninth_totals),
               ninth_mean_total,
               "fell" if ninth_incrs[0] < eighth_incrs[0]
               else "grew",
               abs(ninth_pcts[0]),
               ninth_ratios[0],
               "fell" if ninth_incrs[1] < eighth_incrs[1]
               else "grew",
               abs(ninth_pcts[1]),
               ninth_ratios[1],
               "fell" if ninth_incrs[2] < eighth_incrs[2]
               else "grew",
               abs(ninth_pcts[2]),
               ninth_ratios[2],
               "fell" if ninth_incrs[3] < eighth_incrs[3]
               else "grew",
               abs(ninth_pcts[3]),
               ninth_ratios[3],
               ratio_of_means_vs_d26,
               ninth_mean,
               d26_ninth_mean,
               "UP" if ratio_of_means_vs_d26 > 1.0 else "DOWN",
               100 * abs(ratio_of_means_vs_d26 - 1),
               max(ninth_incrs) - min(ninth_incrs),
               ratio_vs_seed151,
               ninth_mean,
               ninth_incrs[0],
               fresh_mean,
               fresh_ratio_vs_seed151,
               ratio_vs_eighth_mean,
               ninth_mean,
               eighth_mean,
               sum(ninth_ratios) / len(ninth_ratios),
               honest_reading,
               sum(1 for v in ninth_totals if v >= USABLE),
               max(ninth_totals),
               USABLE - max(ninth_totals))),
    }

    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the seed-151 point Round 189 reported.
    fresh_only = {
        "fresh_seed_ninth_increments": fresh_incrs,
        "fresh_seed_ninth_totals": fresh_totals,
        "fresh_seed_ninth_mean": fresh_mean,
        "fresh_seed_ninth_high": max(fresh_incrs),
        "fresh_seed_ninth_low": min(fresh_incrs),
        "fresh_seed_ninth_range":
            max(fresh_incrs) - min(fresh_incrs),
        "fresh_seed_ninth_worst_total": max(fresh_totals),
        "fresh_seed_ninth_mean_ratio_vs_seed151":
            fresh_ratio_vs_seed151,
        "fresh_seed_ninth_grew_on": grew_fresh,
        "fresh_seed_ninth_fell_on": 3 - grew_fresh,
        "tenth_budget_mean": fresh_mean,
        "tenth_budget_high": max(fresh_incrs),
        "tenth_budget_worst_total": max(fresh_totals),
    }

    next_lever = {
        "lever": (
            "a tenth-bootstrap probe on the DELTA 2**27 "
            "chained path, budgeted on the settled "
            "ninth-increment mean, on at least two seeds"),
        "why": (
            "the spread settles the ninth increment at "
            "mean +%.4g (range %.4g to %.4g) with the "
            "fall holding on %d of 3 fresh seeds "
            "(ratio of the means vs DELTA 2**26 %.2f) - "
            "so the next probe is a tenth bootstrap "
            "starting from the ninth output (worst total "
            "%.4g), with its increment expected near the "
            "settled ninth mean rather than near seed "
            "151's +%.4g, and a tenth total near %.4g "
            "to %.4g, still below the 0.01 bar. The "
            "budget at the mean pace is %.1f refreshes "
            "(crossing projected near the %s bootstrap, "
            "against Round 190's %.1f on "
            "the eighth mean pace - but the per-seed range is "
            "%.1f to %.1f, so run the tenth bootstrap "
            "on seed %d (worst ninth total, shortest "
            "budget) and seed %d (longest budget) and "
            "let the spread, not one seed, set the pace"
            % (ninth_mean,
               min(ninth_incrs), max(ninth_incrs),
               fell_fresh,
               ratio_of_means_vs_d26,
               max(ninth_totals),
               ninth_incrs[0],
               max(ninth_totals) + ninth_mean,
               max(ninth_totals) + max(ninth_incrs),
               mean_pace_budget,
               _ordinal(round(9 + mean_pace_budget)),
               ROUND190_REFRESHES_AT_EIGHTH_PACE_MEAN,
               min(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               max(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               worst_ninth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))])),
        "checks_that_must_hold": [
            "the tenth bootstrap starts from the ninth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the tenth bootstrap is run on at least two "
            "seeds, since the ninth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst ninth total) "
            "and seed %d (longest budget) are the "
            "informative pair"
            % (max(ninth_incrs) - min(ninth_incrs),
               worst_ninth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))]),
            "the tenth increment is compared against the "
            "settled ninth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (ninth_mean, ninth_incrs[0]),
        ],
        "caveat": (
            "the worst ninth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the eighth total, so the tenth-"
            "bootstrap budget must carry the worst "
            "total, not the mean; x^8 (worst %.4g, "
            "%.1f%% of its relative bar) is the channel "
            "to watch, and the own-noise decomposition "
            "is still single-seed (seed 151 only), so a "
            "multi-seed decomposition would settle the "
            "interaction term before the floor is trusted"
            % (max(ninth_totals),
               worst_ninth_seed,
               100 * seed_attempts[worst_ninth_seed][
                   "carried_error_share_of_ninth_total"],
               max(ninth_totals8),
               100 * max(ninth_totals8)
               / (SURVIVE_FRACTION * X8_MAX))),
    }
    # ---- Mis-chain applicability summary, computed live
    # from the chain-advance records, never hardcoded:
    # for each chained step from the third on, which seeds
    # the mis-chain test applies to and passes on. The
    # second step has no bootstrap before last, so the
    # test cannot apply to it and it is not summarised.
    mis_chain_summary = {}
    for _name in ("third", "fourth", "fifth", "sixth",
                  "seventh", "eighth", "ninth"):
        _applies = [s for s in SEEDS
                    if chain_advance[s]["recomputed"]["steps"][
                        _name]["mis_chain_test_applicable"] is True]
        _passes = [s for s in _applies
                   if chain_advance[s]["recomputed"]["steps"][
                       _name]["pass"]]
        _not_applies = [s for s in SEEDS
                        if chain_advance[s]["recomputed"]["steps"][
                            _name]["mis_chain_test_applicable"]
                        is False]
        mis_chain_summary[_name] = {
            "applies_on_seeds": _applies,
            "passes_on_seeds": _passes,
            "not_applicable_on_seeds": _not_applies,
        }
    mis_chain_parts = []
    for _name in ("ninth", "eighth", "seventh", "sixth", "fifth"):
        _sum = mis_chain_summary[_name]
        if (len(_sum["applies_on_seeds"]) == 4
                and len(_sum["passes_on_seeds"]) == 4):
            mis_chain_parts.append(
                "the mis-chain test on the %s step applies on "
                "all four seeds and passes on all four" % _name)
        elif _sum["not_applicable_on_seeds"]:
            mis_chain_parts.append(
                "the mis-chain test on the %s step does NOT "
                "apply on seed %s and applies and passes on "
                "seeds %s"
                % (_name,
                   ", ".join(str(s) for s in
                             _sum["not_applicable_on_seeds"]),
                   ", ".join(str(s) for s in
                             _sum["passes_on_seeds"])))
        else:
            mis_chain_parts.append(
                "the mis-chain test on the %s step applies on "
                "%d of 4 seeds and passes on all it applies to"
                % (_name, len(_sum["applies_on_seeds"])))
    mis_chain_sentence = "; ".join(mis_chain_parts) + "."

    conclusion = (
        "Multi-seed spread of the DELTA 2**27 ninth "
        "increment, seeds 151-154: the ninth increment "
        "spans %.4g to %.4g (range %.4g, mean +%.4g) "
        "and the ninth totals %.4g to %.4g (mean "
        "%.4g) - seed 151 %s %.1f percent (ratio %.2f), "
        "seed 152 %s %.1f percent (ratio %.2f), seed "
        "153 %s %.1f percent (ratio %.2f), and seed 154 "
        "%s %.1f percent (ratio %.2f), so the 54.8 "
        "percent fall is %s: the ratio of the means "
        "vs the DELTA 2**26 ninth-increment mean is "
        "%.2f, %s %.1f percent, the increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "fall was %s. The four-seed mean sits "
        "%.2fx the seed-151 point (+%.4g vs +%.4g). %d "
        "of 4 ninth totals cross the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and all four meet "
        "the relative bar on x^4 and x^8. The "
        "chain-advance check passed on all eight chained "
        "steps of every seed (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. %s "
        "The reproduction gate held exactly: the seed-151 "
        "re-run matches the Round 190 ninth staged record "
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
        "%.3g), every seed's seventh bootstrap "
        "matches its Round 189 seventh-multiseed staged "
        "value (max abs delta %.3g), and every seed's "
        "eighth bootstrap matches its Round 190 "
        "eighth-multiseed staged value (max abs delta "
        "%.3g). Budget at the mean "
        "pace: %.1f refreshes remain, crossing projected "
        "near the %s bootstrap, against Round 190's %.1f "
        "on the eighth mean pace. Next lever: %s."
        % (min(ninth_incrs), max(ninth_incrs),
           max(ninth_incrs) - min(ninth_incrs),
           ninth_mean,
           min(ninth_totals), max(ninth_totals),
           ninth_mean_total,
           "fell" if ninth_incrs[0] < eighth_incrs[0]
           else "grew",
           abs(ninth_pcts[0]),
           ninth_ratios[0],
           "fell" if ninth_incrs[1] < eighth_incrs[1]
           else "grew",
           abs(ninth_pcts[1]),
           ninth_ratios[1],
           "fell" if ninth_incrs[2] < eighth_incrs[2]
           else "grew",
           abs(ninth_pcts[2]),
           ninth_ratios[2],
           "fell" if ninth_incrs[3] < eighth_incrs[3]
           else "grew",
           abs(ninth_pcts[3]),
           ninth_ratios[3],
           fall_claim_short,
           ratio_of_means_vs_d26,
           "up" if ratio_of_means_vs_d26 > 1.0 else "down",
           100 * abs(ratio_of_means_vs_d26 - 1),
           "rose" if ratio_of_means_vs_d26 > 1.0 else "fell",
           systematic_word,
           ratio_vs_seed151,
           ninth_mean,
           ninth_incrs[0],
           sum(1 for v in ninth_totals if v >= USABLE),
           max(ninth_totals), USABLE - max(ninth_totals),
           chain_max_diff,
           mis_chain_sentence,
           FLOAT_TOLERANCE,
           reproduction["max_abs_delta_vs_round190_ninth"],
           second_gate_max_delta,
           third_gate_max_delta,
           fourth_gate_max_delta,
           fifth_gate_max_delta,
           sixth_gate_max_delta,
           seventh_gate_max_delta,
           eighth_gate_max_delta,
           mean_pace_budget,
           _ordinal(round(9 + mean_pace_budget)),
           ROUND190_REFRESHES_AT_EIGHTH_PACE_MEAN,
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
        "round190_ninth_seed151_reference": {
            "control_x4_error": ROUND190_NINTH_CONTROL_X4,
            "control_x8_error": ROUND190_NINTH_CONTROL_X8,
            "first_scaled_back_x4_error": ROUND190_NINTH_FIRST_SCALED_BACK_X4,
            "pre_second_bootstrap_x4_error": ROUND190_NINTH_PRE_B2_X4,
            "second_bootstrap_x4_error": ROUND190_NINTH_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error": ROUND190_NINTH_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment": ROUND190_NINTH_SECOND_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_second": ROUND190_NINTH_CHAIN_DIFF_SECOND,
            "chain_advance_diff_third": ROUND190_NINTH_CHAIN_DIFF_THIRD,
            "pre_third_bootstrap_x4_error": ROUND190_NINTH_PRE_B3_X4,
            "third_bootstrap_x4_error": ROUND190_NINTH_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error": ROUND190_NINTH_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment": ROUND190_NINTH_THIRD_BOOTSTRAP_INCREMENT,
            "pre_fourth_bootstrap_x4_error": ROUND190_NINTH_PRE_B4_X4,
            "fourth_bootstrap_x4_error": ROUND190_NINTH_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error": ROUND190_NINTH_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment": ROUND190_NINTH_FOURTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_fourth": ROUND190_NINTH_CHAIN_DIFF_FOURTH,
            "pre_fifth_bootstrap_x4_error": ROUND190_NINTH_PRE_B5_X4,
            "fifth_bootstrap_x4_error": ROUND190_NINTH_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error": ROUND190_NINTH_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment": ROUND190_NINTH_FIFTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_fifth": ROUND190_NINTH_CHAIN_DIFF_FIFTH,
            "pre_sixth_bootstrap_x4_error": ROUND190_NINTH_PRE_B6_X4,
            "sixth_bootstrap_x4_error": ROUND190_NINTH_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error": ROUND190_NINTH_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment": ROUND190_NINTH_SIXTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_sixth": ROUND190_NINTH_CHAIN_DIFF_SIXTH,
            "pre_seventh_bootstrap_x4_error": ROUND190_NINTH_PRE_B7_X4,
            "seventh_bootstrap_x4_error": ROUND190_NINTH_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error": ROUND190_NINTH_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment": ROUND190_NINTH_SEVENTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_seventh": ROUND190_NINTH_CHAIN_DIFF_SEVENTH,
            "pre_eighth_bootstrap_x4_error": ROUND190_NINTH_PRE_B8_X4,
            "eighth_bootstrap_x4_error": ROUND190_NINTH_EIGHTH_BOOTSTRAP_X4,
            "eighth_bootstrap_x8_error": ROUND190_NINTH_EIGHTH_BOOTSTRAP_X8,
            "eighth_bootstrap_increment": ROUND190_NINTH_EIGHTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_eighth": ROUND190_NINTH_CHAIN_DIFF_EIGHTH,
            "pre_ninth_bootstrap_x4_error": ROUND190_NINTH_PRE_B9_X4,
            "ninth_bootstrap_x4_error": ROUND190_NINTH_NINTH_BOOTSTRAP_X4,
            "ninth_bootstrap_x8_error": ROUND190_NINTH_NINTH_BOOTSTRAP_X8,
            "ninth_bootstrap_increment": ROUND190_NINTH_NINTH_BOOTSTRAP_INCREMENT,
            "chain_advance_diff_ninth": ROUND190_NINTH_CHAIN_DIFF_NINTH,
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
        "round190_eighth_delta27_reference": {
            "eighth_bootstrap_increment_by_seed":
                dict(ROUND190_EIGHTH_INCREMENT_DELTA27),
            "eighth_bootstrap_x4_by_seed":
                dict(ROUND190_EIGHTH_X4_DELTA27),
            "eighth_bootstrap_x8_by_seed":
                dict(ROUND190_EIGHTH_X8_DELTA27),
            "eighth_increment_mean": eighth_mean,
            "eighth_x4_mean": eighth_mean_total,
        },
        "round173_ninth_delta26_reference": {
            "ninth_bootstrap_increment_by_seed":
                dict(ROUND173_NINTH_INCREMENT_DELTA26),
            "ninth_bootstrap_x4_by_seed":
                dict(ROUND173_NINTH_X4_DELTA26),
            "ninth_bootstrap_x8_by_seed":
                dict(ROUND173_NINTH_X8_DELTA26),
            "ninth_increment_mean": d26_ninth_mean,
            "ninth_x4_mean": d26_ninth_mean_total,
        },
        "round183_bootstrap2_own_noise":
            ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        "ninth_multiseed": ninth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round190_ninth": reproduction,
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
        "eighth_bootstrap_gate_vs_round190": eighth_gate,
        "eighth_gate_all_pass": eighth_gate_all_pass,
        "references_match_round190_staged": (
            loaded_ninth_match and loaded_chain_match
            and loaded_eighth_match and loaded_d26_ninth_match
            and loaded_seventh_match and loaded_sixth_match
            and loaded_fifth_match and loaded_fourth_match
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
                "ckks_ninth_bootstrap_delta27_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_ninth_bootstrap_delta27_multiseed_demo()


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_191 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_191/, not 3x (platforms/)")
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
