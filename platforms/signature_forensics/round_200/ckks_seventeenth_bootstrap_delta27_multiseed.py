"""CKKS seventeenth bootstrap at DELTA = 2**27, multi-seed
spread over seeds 151-154 (Round 200, Track A1).

Question: Round 199 A1 settled the sixteenth bootstrap
at DELTA 2**27 as a four-seed mean +0.00030534: x4
0.0036158496, 0.0035340696, 0.0068454242 and
0.0052941965, increments +0.00019755594,
+0.00029138211, +0.00018954918 and +0.00054287182,
spread 2.864x. The budget at the sixteenth mean pace
is 16.96 refreshes remaining, crossing projected
near the 33rd bootstrap, so the runway is LONGER
than the fifteenth pace on the settled mean. Round
199 A2 then measured the seventeenth bootstrap on
seeds 151-153 only: x4 0.0039122883, 0.0038036348 and
0.0072637217, increments +0.00029646066,
+0.00026949241 and +0.00041829642, three-seed mean
+0.00032808316, spread 1.552x. The three-seed mean
sits 1.074x the settled sixteenth-increment mean
(+0.00030533976). Carried error into the
seventeenth bootstrap is 92.42 percent of the
seventeenth total on seed 151, 92.91 percent on
seed 152 and 94.24 percent on seed 153, and the
seventeenth increment is 1.144x bootstrap-2's own
fresh noise (0.00025922) on seed 151, 1.040x on
seed 152 and 1.614x on seed 153. But the Round 199
A1 sixteenth multi-seed spread showed three-seed
means do not settle: the three-seed sixteenth mean
+0.00022616 did NOT survive once seed 154 landed
(the four-seed mean came in 35.01 percent above it)
while its size spread ran 2.86x, so a three-seed
mean settles nothing until the missing fourth seed
is measured. This module measures seed 154's
seventeenth increment on the same config Round 199
A2 used (DELTA 2**27, modulus 2**4590, 574 limbs,
q_in band 2**30, chained q_in 2**27, standard
EvalMod [-16, 16] / degree-141, fresh x^4 scaled x4,
same q_enc), with seeds 151-153 cited from the
Round 199 A2 record, not re-run. The question is
whether the three-seed mean +0.00032808 settles
once seed 154 lands.

Results. The three-seed mean does NOT settle within 5
percent. Seed 154's seventeenth increment is
+0.00025611952, 0.781x the three-seed mean and
0.839x the settled sixteenth mean, so the four-seed
mean falls to +0.00031009225, 0.945x the three-seed
mean (+0.00032808316), 5.48 percent below it.
Per-seed seventeenth increments: seed 151
+0.00029646066, seed 152 +0.00026949241, seed 153
+0.00041829642, seed 154 +0.00025611952. The spread
still runs +0.00025611952 to +0.00041829642 (range
0.00016217690, max/min 1.633x); seed 154 lands
below the existing three-seed range, under its
minimum +0.00026949241 by 0.00001337289, it widens
it downward. The settled mean sits 1.046x the
seed-151 point (+0.00031009225 vs +0.00029646066)
and 1.016x the settled sixteenth mean
(+0.00031009225 vs +0.00030533976), so the
seventeenth increment GREW on the multi-seed mean,
on 2 of 4 seeds (seed 151 grew 50.1 percent, seed
152 fell 7.5 percent, seed 153 grew 120.7 percent,
seed 154 fell 52.8 percent). Against DELTA 2**26,
whose seventeenth-increment point on seed 151 is
+0.00069485120, the ratio of the means is 0.446,
down 55.4 percent, so DELTA 2**27 is behind on the
multi-seed mean; the seed-151 per-seed increment
ratio is 0.427 and the total ratio 0.428. No DELTA
2**26 seventeenth multiseed exists, so this
comparison is against the seed-151 point only, not
a DELTA 2**26 mean. Seventeenth totals (x4): seed
151 0.0039122883, seed 152 0.0038036348, seed 153
0.0072637217, seed 154 0.0055503185, mean
0.0051324908. Seventeenth totals (x8): seed 151
0.00029627702, seed 152 0.00046140694, seed 153
0.00072335550, seed 154 0.00059690874, mean
0.00051948705. 0 of 4 seventeenth totals cross the
0.01 usable bar (worst 0.0072637217 on seed 153,
margin 0.0027362783) and all four meet the relative
bar on x^4 and x^8. Budget at the mean pace: 15.70
refreshes remain, crossing projected near the 33rd
bootstrap, against Round 199 A1's 16.96 on the
sixteenth mean pace, so the settled runway is
SHORTER than the sixteenth pace, not longer.
Per-seed paces: seed 151 20.53, seed 152 22.99,
seed 153 6.54, seed 154 17.37. Carried error is
92.42 percent of the seventeenth total on seed 151,
92.91 percent on seed 152, 94.24 percent on seed
153 and 95.39 percent on seed 154. The seventeenth
increment is 1.144x bootstrap-2's own fresh noise
on seed 151, 1.040x on seed 152, 1.614x on seed
153, 0.988x on seed 154, mean 1.196x. The
chain-advance check passed on all sixteen chained
steps of every seed (largest gap 1.21e-07, tolerance
1e-6); the mis-chain test on the seventeenth step
applies and passes on all four seeds, the mis-chain
test does NOT apply on the fifth step on seed 151
only, nor on the tenth and fifteenth steps on seed
152 only. Reproduction drift is 0.0 everywhere:
seeds 151-153 match the Round 199 A2 seventeenth
record exactly, and every seed's second through
sixteenth bootstraps match their Round 184-199
staged values exactly.

Base defects fixed. The shipped Round 199 A1 module
carried a shared-variable defect: its fifteenth and
sixteenth analysis blocks reused the same variable
names, and both dicts were built after the sixteenth
block, so the fifteenth dict read sixteenth values.
Verified wrong values in the Round 199
fifteenth_multiseed: the increment mean over the
DELTA 2**26 fifteenth mean read 0.535 (the
sixteenth ratio; the true fifteenth ratio is about
0.629), the four-seed mean over the three-seed mean
read 1.350 (the sixteenth settle ratio; the true
fifteenth settle ratio is about 1.078), refreshes
remaining at the mean pace read 16.96 (the
sixteenth pace; the true fifteenth pace is 14.51), the projected crossing read 31.96 (15 plus
the sixteenth pace), and the fresh-seed fifteenth
increments read [0.00054287] (the sixteenth fresh
increment, not the fifteenth 0.00046046). This round
snapshots each ordinal's shared variables
immediately after its analysis block and adds
per-ordinal pace fields, so the fifteenth and
sixteenth dicts now carry their own ordinals'
values; the sixteenth dict is verified equal to the
Round 199 module's sixteenth dict, which was the
last-built dict and therefore correct. The
reference blocks shift one ordinal: the Round 199
A2 seventeenth reference replaces the Round 198 A2
sixteenth reference, a Round 199 A1 sixteenth
reference block is added, and the Round 180
seventeenth DELTA 2**26 seed-151 point replaces the
Round 180 sixteenth-multiseed mean as the
cross-DELTA baseline, because no DELTA 2**26
seventeenth multiseed exists. The superseded Round
198 A2 sixteenth and Round 198 A1 fifteenth loads
are removed; the Round 199 records re-ran the full
chain. A sixteenth-bootstrap gate against the Round
199 A1 sixteenth-multiseed staged values is added
beside the fifteenth gate. The next-lever block now
proposes an eighteenth-bootstrap probe on the
worst-total and longest-budget seeds, budgeted on
the settled seventeenth mean, running as the
sibling Round 200 A2 track; Round 200 is the last
round before the pause, so no further round follows
it. The base module's top-level repo-root bootstrap
comment said "(round_199 ->", a stale label; it now
says "(round_200 ->". The base module's SEED
comment named the Round 198 A2 record where the
code now cites Round 199 A2; it now names Round
199 A2. Stale gate comments and prose throughout
(sixteenth-bootstrap references in
seventeenth-bootstrap positions) were updated to
the seventeenth bootstrap. SEED is now asserted
(assert SEED == 154) beside its explicit
assignment.

Staged numbers. One bootstrap takes ~39-62 s at
these moduli, so the 18 bootstraps below took
977.5 s live across one stage, over the
~5 minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged200.py``, whose output
``ckks_seventeenth_bootstrap_delta27_multiseed_staged.json``
also ships with this module, and
``ckks_seventeenth_bootstrap_delta27_multiseed_demo()``
loads that file, re-runs the cheap plaintext
analyses live (EvalMod fit errors, coefficient
magnitudes, the arcsin safety check), recomputes
every verdict, the seeds 151-153 seventeenth
reference check, the per-step gates, the
chain-advance check and the seventeenth-increment
spread live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time, with per-stage times
in staged_stages and the cumulative total in
staged_seconds; the demo refuses to run if the
staged file is absent or its seed / bootstrap count
/ attempt keys do not match. The demo also loads
the Round 199 A2 seventeenth staged record and the
Round 199 A1 sixteenth-multiseed staged record from
the neighbouring round_199 directory, the Round
198 A1 fifteenth-multiseed staged record from the
neighbouring round_198 directory, the Round 197 A1
fourteenth-multiseed staged record from the
neighbouring round_197 directory, the Round 196 A1
thirteenth-multiseed staged record from the
neighbouring round_196 directory, the Round 195 A1
twelfth-multiseed staged record from the
neighbouring round_195 directory, the Round 180
sixteenth-multiseed staged record (DELTA 2**26) and
the Round 180 seventeenth staged record (DELTA
2**26, seed-151 seventeenth point) from the
neighbouring round_180 directory, the Round 179
fifteenth-multiseed staged record (DELTA 2**26)
from the neighbouring round_179 directory, the
Round 178 fourteenth-multiseed staged record from
the neighbouring round_178 directory, the Round
176 twelfth-multiseed staged record from the
neighbouring round_176 directory, and the Round
184 through Round 193 per-step multiseed staged
records from the neighbouring round_184, round_185,
round_186, round_187, round_188, round_189,
round_190, round_191, round_192 and round_193
directories by explicit parent-relative path, and
cross-checks the loaded values against this
module's embedded constants. Every seed's second,
third, fourth, fifth, sixth, seventh, eighth,
ninth, tenth, eleventh, twelfth, thirteenth,
fourteenth, fifteenth and sixteenth bootstraps are
gated against their Round 184, Round 185, Round
186, Round 187, Round 188, Round 189, Round 190,
Round 191, Round 192, Round 193, Round 195 A1,
Round 196 A1, Round 197 A1, Round 198 A1 and Round
199 A1 staged values before its seventeenth
bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees, the spread itself shows the seventeenth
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
# below. Four levels up from this file (round_200 ->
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
# SEED is set explicitly here: 154 is the only
# measured seed of this spread (config seeds are
# [154]). It is never imported from the
# shared module, whose SEED is 151, a seed this module
# cites from the Round 199 A2 record but does not
# re-run and does not count among its fresh seeds.
SEED = 154
assert SEED == 154, "this module measures seed 154 fresh"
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
    "ckks_seventeenth_bootstrap_delta27_multiseed_staged.json")
# Round 199, Round 198, Round 197, Round 196, Round 195,
# Round 180, Round 179, Round 178 and Round 176 staged
# records this demo gates against,
# loaded by explicit parent-relative path from the
# neighbouring round_199, round_198, round_197, round_196,
# round_195,
# round_193, round_192, round_191, round_190, round_189,
# round_188, round_187, round_186, round_185, round_184,
# round_179, round_178 and round_176 directories. Never
# an absolute path, and never a dirname(abspath(__file__))
# load, which only reaches this module's own round
# directory.
ROUND184_DIR = Path(__file__).resolve().parent.parent / "round_184"
ROUND185_DIR = Path(__file__).resolve().parent.parent / "round_185"
ROUND188_DIR = Path(__file__).resolve().parent.parent / "round_188"
ROUND187_DIR = Path(__file__).resolve().parent.parent / "round_187"
ROUND186_DIR = Path(__file__).resolve().parent.parent / "round_186"
ROUND189_DIR = Path(__file__).resolve().parent.parent / "round_189"
ROUND190_DIR = Path(__file__).resolve().parent.parent / "round_190"
ROUND191_DIR = Path(__file__).resolve().parent.parent / "round_191"
ROUND192_DIR = Path(__file__).resolve().parent.parent / "round_192"
ROUND193_DIR = Path(__file__).resolve().parent.parent / "round_193"
ROUND195_DIR = Path(__file__).resolve().parent.parent / "round_195"
ROUND196_DIR = Path(__file__).resolve().parent.parent / "round_196"
ROUND197_DIR = Path(__file__).resolve().parent.parent / "round_197"
ROUND198_DIR = Path(__file__).resolve().parent.parent / "round_198"
ROUND199_DIR = Path(__file__).resolve().parent.parent / "round_199"
ROUND180_DIR = Path(__file__).resolve().parent.parent / "round_180"
ROUND179_DIR = Path(__file__).resolve().parent.parent / "round_179"
ROUND178_DIR = Path(__file__).resolve().parent.parent / "round_178"
ROUND176_DIR = Path(__file__).resolve().parent.parent / "round_176"
ROUND195_TWELFTH_MULTISEED_STAGED_PATH = (
    ROUND195_DIR
    / "ckks_twelfth_bootstrap_delta27_multiseed_staged.json")
ROUND198_SIXTEENTH_STAGED_PATH = (
    ROUND198_DIR
    / "ckks_sixteenth_bootstrap_delta27_staged.json")
ROUND198_FIFTEENTH_MULTISEED_STAGED_PATH = (
    ROUND198_DIR
    / "ckks_fifteenth_bootstrap_delta27_multiseed_staged.json")
ROUND199_SEVENTEENTH_STAGED_PATH = (
    ROUND199_DIR
    / "ckks_seventeenth_bootstrap_delta27_staged.json")
ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH = (
    ROUND199_DIR
    / "ckks_sixteenth_bootstrap_delta27_multiseed_staged.json")
ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH = (
    ROUND180_DIR
    / "ckks_sixteenth_bootstrap_multiseed_staged.json")
ROUND180_SEVENTEENTH_STAGED_PATH = (
    ROUND180_DIR
    / "ckks_seventeenth_bootstrap_delta26_staged.json")
ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH = (
    ROUND197_DIR
    / "ckks_fourteenth_bootstrap_delta27_multiseed_staged.json")
ROUND196_THIRTEENTH_MULTISEED_STAGED_PATH = (
    ROUND196_DIR
    / "ckks_thirteenth_bootstrap_delta27_multiseed_staged.json")
ROUND193_ELEVENTH_MULTISEED_STAGED_PATH = (
    ROUND193_DIR
    / "ckks_eleventh_bootstrap_delta27_multiseed_staged.json")
ROUND192_TENTH_MULTISEED_STAGED_PATH = (
    ROUND192_DIR
    / "ckks_tenth_bootstrap_delta27_multiseed_staged.json")
ROUND190_EIGHTH_MULTISEED_STAGED_PATH = (
    ROUND190_DIR
    / "ckks_eighth_bootstrap_delta27_multiseed_staged.json")
ROUND191_NINTH_MULTISEED_STAGED_PATH = (
    ROUND191_DIR
    / "ckks_ninth_bootstrap_delta27_multiseed_staged.json")
ROUND178_FOURTEENTH_MULTISEED_STAGED_PATH = (
    ROUND178_DIR
    / "ckks_fourteenth_bootstrap_multiseed_staged.json")
ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH = (
    ROUND179_DIR
    / "ckks_fifteenth_bootstrap_multiseed_staged.json")
ROUND176_TWELFTH_MULTISEED_STAGED_PATH = (
    ROUND176_DIR
    / "ckks_twelfth_bootstrap_multiseed_staged.json")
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
# Round 199 seventeenth-bootstrap reference, seeds
# 151-153, from the Round 199 A2 seventeenth staged
# record: the seventeenth values this spread cites
# (seeds 151-153 are not re-run this round). The demo
# cross-checks the loaded Round 199 A2 seventeenth
# staged values against these constants, so a stale or
# edited staged file cannot pass silently.
ROUND199_SEVENTEENTH_X4_DELTA27 = {
    151: 0.003912288312778813,
    152: 0.003803634759895192,
    153: 0.0072637217351250935,
}
ROUND199_SEVENTEENTH_X8_DELTA27 = {
    151: 0.00029627702414907294,
    152: 0.0004614069411930634,
    153: 0.000723355499019663,
}
ROUND199_SEVENTEENTH_INCREMENT_DELTA27 = {
    151: 0.0002964606603687095,
    152: 0.0002694924052658123,
    153: 0.0004182964169123088,
}
ROUND199_SEVENTEENTH_PRE_B17_X4_DELTA27 = {
    151: 0.0036158276524101036,
    152: 0.0035341423546293798,
    153: 0.006845425318212785,
}
ROUND199_SEVENTEENTH_CHAIN_DIFF_SEVENTEENTH_DELTA27 = {
    151: -2.19931219078498e-08,
    152: 7.279944295914692e-08,
    153: 1.1657345141274922e-09,
}
# Round 199 sixteenth-bootstrap reference, all four
# seeds: seeds 151-153 are the Round 199 A2 seventeenth
# record's sixteenth values (re-run and gated in Round
# 199 A2), seed 154 is the Round 199 A1 sixteenth
# record. The demo cross-checks the loaded Round 199 A2
# and Round 199 A1 sixteenth staged values against
# these constants.
ROUND199_SIXTEENTH_X4_DELTA27 = {
    151: 0.0036158496455320115,
    152: 0.0035340695551864206,
    153: 0.006845424152478271,
    154: 0.005294196497313637,
}
ROUND199_SIXTEENTH_X8_DELTA27 = {
    151: 0.0002825783773101541,
    152: 0.00042968452748463404,
    153: 0.0006839165744141272,
    154: 0.0005532075611767902,
}
ROUND199_SIXTEENTH_INCREMENT_DELTA27 = {
    151: 0.00019755593581186537,
    152: 0.0002913821066354719,
    153: 0.00018954917803029082,
    154: 0.000542871819532751,
}
ROUND199_SIXTEENTH_PRE_B16_X4_DELTA27 = {
    151: 0.003418293709720146,
    152: 0.0032426874485509487,
    153: 0.00665587497444798,
    154: 0.004751324677780886,
}
ROUND199_SIXTEENTH_CHAIN_DIFF_SIXTEENTH_DELTA27 = {
    151: 1.4335776221067326e-08,
    152: 1.1212405271604498e-08,
    153: 3.719982709284725e-08,
    154: -1.2735285459010426e-08,
}
# Round 195 twelfth-multiseed reference at DELTA 2**27:
# the per-seed twelfth-bootstrap values each config's
# chain must reproduce before its thirteenth bootstrap
# is trusted.
ROUND195_TWELFTH_X4_DELTA27 = {
    151: 0.00244729403590401,
    152: 0.002752675864512984,
    153: 0.005273350567861673,
    154: 0.0035340377654084617,
}
ROUND195_TWELFTH_X8_DELTA27 = {
    151: 0.00021785805582296734,
    152: 0.00033663518479067647,
    153: 0.0005065442725691463,
    154: 0.00043104172907025616,
}
ROUND195_TWELFTH_INCREMENT_DELTA27 = {
    151: 0.0003115396640029065,
    152: 0.00017640270103359184,
    153: 0.0005393896545314641,
    154: 0.00031651913147153756,
}
# Round 196 A1 thirteenth-multiseed reference at DELTA 2**27:
# the per-seed thirteenth-bootstrap values each config's
# chain must reproduce before its fourteenth bootstrap
# is trusted.
ROUND196_THIRTEENTH_X4_DELTA27 = {
    151: 0.0027690414534263194,
    152: 0.002953229815171605,
    153: 0.005629212237788523,
    154: 0.0038567397143907073,
}
ROUND196_THIRTEENTH_X8_DELTA27 = {
    151: 0.0002367661435276907,
    152: 0.00036062763404996236,
    153: 0.000546246955202937,
    154: 0.00047122687414535635,
}
ROUND196_THIRTEENTH_INCREMENT_DELTA27 = {
    151: 0.00032175569976233484,
    152: 0.00020050761867714505,
    153: 0.00035586485019708635,
    154: 0.00032264784950520676,
}
# Round 197 fourteenth-multiseed reference at DELTA 2**27:
# the per-seed fourteenth-bootstrap values each config's
# chain must reproduce before its fifteenth bootstrap
# is trusted.
ROUND197_FOURTEENTH_X4_DELTA27 = {
    151: 0.00306858932050659,
    152: 0.0030298762123022664,
    153: 0.006166920205012798,
    154: 0.004290881185743017,
}
ROUND197_FOURTEENTH_X8_DELTA27 = {
    151: 0.00025930408744876874,
    152: 0.00036977207922214337,
    153: 0.000579654730536936,
    154: 0.0004996915607120508,
}
ROUND197_FOURTEENTH_INCREMENT_DELTA27 = {
    151: 0.0002995441229529448,
    152: 7.665647450773349e-05,
    153: 0.0005377196545100918,
    154: 0.00043413825978465704,
}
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
# Round 180 DELTA 2**26 sixteenth-increment multi-seed
# spread, the cross-DELTA baseline each seed's
# DELTA 2**27 sixteenth increment is compared against
# (same ordinal, sixteenth against sixteenth).
# Seed 151 is the corrected sixteenth from the Round
# 180 seventeenth staged record; seeds 152-154 are
# the Round 180 sixteenth-multiseed record. Mean
# over the four seeds is +0.00057054625.
ROUND180_SIXTEENTH_INCREMENT_DELTA26 = {
    151: 0.00047500416762592985,
    152: 0.0005408750567754399,
    153: 0.0007338945977160552,
    154: 0.0005324111975364811,
}
ROUND180_SIXTEENTH_X4_DELTA26 = {
    151: 0.008441616780866905,
    152: 0.009471455878060621,
    153: 0.0069193442807168335,
    154: 0.0066420629002642605,
}
ROUND180_SIXTEENTH_X8_DELTA26 = {
    151: 0.0010180723744388422,
    152: 0.0012103584670409189,
    153: 0.000897988702797544,
    154: 0.0008681912585250465,
}
ROUND180_SIXTEENTH_PRE_B16_X4_DELTA26 = {
    151: 0.007966612613240975,
    152: 0.008930580821285181,
    153: 0.006185449683000778,
    154: 0.006109651702727779,
}
# Round 180 DELTA 2**26 seventeenth-increment reference,
# seed 151 only, the cross-DELTA baseline each seed's
# DELTA 2**27 seventeenth increment is compared against
# (same ordinal, seventeenth against seventeenth).
# No seventeenth multiseed exists at DELTA 2**26: the
# Round 180 seventeenth staged record holds seed 151
# alone, so the per-seed ratio exists on seed 151 only
# and the settled mean is compared against that point.
ROUND180_SEVENTEENTH_INCREMENT_DELTA26 = {
    151: 0.0006948512007075441,
}
ROUND180_SEVENTEENTH_X4_DELTA26 = {
    151: 0.009136525987722658,
}
ROUND180_SEVENTEENTH_X8_DELTA26 = {
    151: 0.001100492381211523,
}
ROUND180_SEVENTEENTH_PRE_B17_X4_DELTA26 = {
    151: 0.008441674787015114,
}
# Round 179 DELTA 2**26 fifteenth-increment multi-seed
# spread, the cross-DELTA baseline each seed's
# DELTA 2**27 fifteenth increment is compared against
# (same ordinal, fifteenth against fifteenth).
# Seed 151 is the Round 178 fifteenth bootstrap; seeds
# 152-154 are the Round 179 multiseed record. Mean
# over the four seeds is +0.00060053.
ROUND179_FIFTEENTH_INCREMENT_DELTA26 = {
    151: 0.0006197325548540902,
    152: 0.0007235443815979872,
    153: 0.0005477843610049117,
    154: 0.0005110563982775101,
}
ROUND179_FIFTEENTH_X4_DELTA26 = {
    151: 0.007966497783432485,
    152: 0.00893052636301922,
    153: 0.006185298898103813,
    154: 0.006109646196266134,
}
ROUND179_FIFTEENTH_X8_DELTA26 = {
    151: 0.0009611675052334307,
    152: 0.0011408433979502362,
    153: 0.0007988702813020973,
    154: 0.0007964454358134644,
}
# Round 178 DELTA 2**26 fourteenth-increment multi-seed
# spread, the prior-step cross-DELTA baseline each
# seed's DELTA 2**27 fourteenth increment is compared
# against (same ordinal, fourteenth against fourteenth).
# Seed 151 is the Round 177 fourteenth bootstrap; seeds
# 152-154 are the Round 178 multiseed record. Mean
# over the four seeds is +0.00056641312.
ROUND178_FOURTEENTH_INCREMENT_DELTA26 = {
    151: 0.0008657260384367605,
    152: 0.0007620933321224235,
    153: 0.00017740291951833225,
    154: 0.0004604301800981165,
}
ROUND178_FOURTEENTH_X4_DELTA26 = {
    151: 0.00734671185450542,
    152: 0.008206911865873292,
    153: 0.005637567253654829,
    154: 0.005598613627858858,
}
ROUND178_FOURTEENTH_X8_DELTA26 = {
    151: 0.0008893491779280534,
    152: 0.0010456260740298086,
    153: 0.000725470404957964,
    154: 0.0007277014136484242,
}
# Round 176 DELTA 2**26 twelfth-increment multi-seed
# spread, the prior-step cross-DELTA baseline each
# seed's DELTA 2**27 twelfth increment is compared
# against (same ordinal, twelfth against twelfth).
# This replaces the base module's defective twelfth
# cross-DELTA entries, which compared the DELTA 2**27
# twelfth increment against the DELTA 2**26 thirteenth
# increment. Seed 151 is the Round 175 twelfth
# bootstrap; seeds 152-154 are the Round 176 multiseed
# record. Mean over the four seeds is +0.0003920406.
ROUND176_TWELFTH_INCREMENT_DELTA26 = {
    151: 0.0002981649653868096,
    152: 0.00045454471496032215,
    153: 0.0004477252946591204,
    154: 0.00036772742481171964,
}
ROUND176_TWELFTH_X4_DELTA26 = {
    151: 0.005827218559982333,
    152: 0.006716776053370912,
    153: 0.0049385380231865466,
    154: 0.005150715783229701,
}
ROUND176_TWELFTH_X8_DELTA26 = {
    151: 0.0007100241149083598,
    152: 0.0008515445952140868,
    153: 0.0006321354132029405,
    154: 0.0006680731644132588,
}
# Round 174 DELTA 2**26 tenth-increment multi-seed
# spread, the cross-DELTA baseline each fresh seed's
# DELTA 2**27 tenth increment is compared against.
# Seed 151 is the Round 173 tenth bootstrap; seeds
# 152-154 are the Round 174 multiseed record. Mean
# over the four seeds is +0.00037236377.
ROUND174_TENTH_INCREMENT_DELTA26 = {
    151: 0.0006393978812591263,
    152: 0.000311264739567484,
    153: 0.00031407319902055546,
    154: 0.00022471926878405227,
}
ROUND174_TENTH_X4_DELTA26 = {
    151: 0.0050668031013616326,
    152: 0.005824771762144393,
    153: 0.004091072580095522,
    154: 0.004387199274312999,
}
ROUND174_TENTH_X8_DELTA26 = {
    151: 0.0006196278327073566,
    152: 0.0007380821771514185,
    153: 0.0005024173920661668,
    154: 0.0005664987863557063,
}
# Round 190 eighth-multiseed reference at DELTA 2**27:
# the per-seed eighth-bootstrap values each config's
# chain must reproduce before its eleventh bootstrap is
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
# Round 191 ninth-multiseed reference at DELTA 2**27:
# the per-seed ninth-bootstrap values each config's
# chain must reproduce before its eleventh bootstrap is
# trusted.
ROUND191_NINTH_X4_DELTA27 = {
    151: 0.0017529261531540822,
    152: 0.0019624579749740758,
    153: 0.003747939596800578,
    154: 0.0026105841110476407,
}
ROUND191_NINTH_X8_DELTA27 = {
    151: 0.00012233876248931436,
    152: 0.00024152878230209446,
    153: 0.0003659867492646529,
    154: 0.00032831614541781575,
}
ROUND191_NINTH_INCREMENT_DELTA27 = {
    151: 0.0001372020204385364,
    152: 8.10304147317812e-05,
    153: 0.00034190432622512945,
    154: 0.00016637956043294216,
}
# Round 192 tenth-multiseed reference at DELTA 2**27:
# the per-seed tenth-bootstrap values each config's
# chain must reproduce before its eleventh bootstrap is
# trusted.
ROUND192_TENTH_X4_DELTA27 = {
    151: 0.00201317046413044,
    152: 0.0023167184960467017,
    153: 0.004326347655959597,
    154: 0.0027987022282224797,
}
ROUND192_TENTH_X8_DELTA27 = {
    151: 0.00013067970809223903,
    152: 0.0002843252655681259,
    153: 0.00041431840630147727,
    154: 0.00035101240426761954,
}
ROUND192_TENTH_INCREMENT_DELTA27 = {
    151: 0.0002603230717991877,
    152: 0.00035421610973555926,
    153: 0.0005783678215540086,
    154: 0.0001881047507882672,
}
# Round 193 eleventh-multiseed reference at DELTA 2**27:
# the per-seed eleventh-bootstrap values each config's
# chain must reproduce before its twelfth bootstrap is
# trusted.
ROUND193_ELEVENTH_X4_DELTA27 = {
    151: 0.002135739423311754,
    152: 0.0025762626299824813,
    153: 0.0047339818442252305,
    154: 0.0032173973412457355,
}
ROUND193_ELEVENTH_X8_DELTA27 = {
    151: 0.00017958982904370485,
    152: 0.0003155611153080649,
    153: 0.0004536782427789044,
    154: 0.000376085631507389,
}
ROUND193_ELEVENTH_INCREMENT_DELTA27 = {
    151: 0.0001225272212744175,
    152: 0.0002595123388945929,
    153: 0.00040765930746616916,
    154: 0.0004187954326571254,
}
# Round 188 sixth-multiseed reference at DELTA 2**27:
# the per-seed sixth-bootstrap values each config's
# chain must reproduce before its eleventh bootstrap is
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
# Round 197 budget at the fourteenth-bootstrap mean pace,
# kept for the prior-step fifteenth-multiseed record:
# 17.39 refreshes remain, crossing projected near
# the 31st bootstrap (14 + 17.39).
ROUND197_REFRESHES_AT_FOURTEENTH_PACE_MEAN = 17.39073851171872
ROUND197_PROJECTED_CROSSING_BOOTSTRAP = 31.39073851171872
# Round 198 budget at the fifteenth-bootstrap mean pace:
# 14.51 refreshes remain, crossing projected near
# the 30th bootstrap (15 + 14.51).
ROUND198_REFRESHES_AT_FIFTEENTH_PACE_MEAN = 14.50742459319981
ROUND198_PROJECTED_CROSSING_BOOTSTRAP = 29.507424593199808
# Round 199 budget at the sixteenth-bootstrap mean pace:
# 16.96 refreshes remain, crossing projected near
# the 33rd bootstrap (16 + 16.96).
ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN = 16.956897579694225
ROUND199_PROJECTED_CROSSING_BOOTSTRAP = 32.95689757969423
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
    "e9_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 18
CHAIN_STEP_NAMES = (
    "second",
    "third",
    "fourth",
    "fifth",
    "sixth",
    "seventh",
    "eighth",
    "ninth",
    "tenth",
    "eleventh",
    "twelfth",
    "thirteenth",
    "fourteenth",
    "fifteenth",
    "sixteenth",
    "seventeenth",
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


def ckks_seventeenth_bootstrap_delta27_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py, one bootstrap "
            "takes ~28-39 s at these moduli, so the 18 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 154"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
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
                or "second_bootstrap" not in att
                or "third_bootstrap" not in att
                or "fourth_bootstrap" not in att
                or "fifth_bootstrap" not in att
                or "sixth_bootstrap" not in att
                or "seventh_bootstrap" not in att
                or "eighth_bootstrap" not in att
                or "ninth_bootstrap" not in att
                or "tenth_bootstrap" not in att
                or "eleventh_bootstrap" not in att
                or "twelfth_bootstrap" not in att
                or "thirteenth_bootstrap" not in att
                or "fourteenth_bootstrap" not in att
                or "fifteenth_bootstrap" not in att
                or "sixteenth_bootstrap" not in att
                or "seventeenth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / seventh / eighth / ninth / "
                "tenth / eleventh / twelfth / thirteenth / fourteenth / "
                "fifteenth / sixteenth / seventeenth bootstrap); "
                "re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Load the staged records this demo gates
    # against, by explicit parent-relative path.
    # The seventeenth-bootstrap record on seeds 151-153
    # (Round 199 A2 seventeenth staged file), the
    # sixteenth-increment spread (Round 199 A1
    # sixteenth-multiseed staged file), the
    # fourteenth-increment spread (Round 197 A1
    # fourteenth-multiseed staged file), the
    # thirteenth-increment spread (Round 196 A1
    # thirteenth-multiseed staged file), the
    # twelfth-increment spread (Round 195 A1
    # twelfth-multiseed staged file), the
    # eleventh-increment spread (Round 193 eleventh-multiseed
    # staged file), the tenth-increment spread (Round 192
    # tenth-multiseed staged file), the ninth-increment
    # spread (Round 191 ninth-multiseed staged file),
    # the eighth-increment spread (Round 190
    # eighth-multiseed staged file), the
    # seventh-increment spread (Round 189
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
    # seventeenth seed-151 point (Round 180
    # seventeenth staged file) is the cross-DELTA
    # baseline and the DELTA 2**26 sixteenth spread
    # (Round 180 sixteenth-multiseed staged file) is
    # the prior-step baseline; both layouts differ
    # (top-level multiseed dict plus a seed-151 reference
    # in config), so they are checked in their own blocks
    # below.
    if not ROUND195_TWELFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 195 A1 twelfth-multiseed staged record not "
            "found at %s; the twelfth-bootstrap gate needs it"
            % ROUND195_TWELFTH_MULTISEED_STAGED_PATH)
    if not ROUND199_SEVENTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record not found "
            "at %s; the seeds 151-153 seventeenth reference needs it"
            % ROUND199_SEVENTEENTH_STAGED_PATH)
    if not ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 199 A1 sixteenth-multiseed staged record not "
            "found at %s; the sixteenth-bootstrap gate needs it"
            % ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 180 sixteenth-multiseed staged record not "
            "found at %s; the cross-DELTA baseline needs it"
            % ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND180_SEVENTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 180 seventeenth staged record not "
            "found at %s; the seed-151 seventeenth "
            "cross-DELTA baseline needs it"
            % ROUND180_SEVENTEENTH_STAGED_PATH)
    if not ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 197 A1 fourteenth-multiseed staged record not "
            "found at %s; the fourteenth-bootstrap gate needs it"
            % ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND196_THIRTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 196 A1 thirteenth-multiseed staged record not "
            "found at %s; the thirteenth-bootstrap gate needs it"
            % ROUND196_THIRTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND193_ELEVENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 193 eleventh-multiseed staged record not "
            "found at %s; the eleventh-bootstrap gate needs it"
            % ROUND193_ELEVENTH_MULTISEED_STAGED_PATH)
    if not ROUND190_EIGHTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 190 eighth-multiseed staged record not "
            "found at %s; the eighth-bootstrap gate needs it"
            % ROUND190_EIGHTH_MULTISEED_STAGED_PATH)
    if not ROUND191_NINTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 191 ninth-multiseed staged record not "
            "found at %s; the ninth-bootstrap gate needs it"
            % ROUND191_NINTH_MULTISEED_STAGED_PATH)
    if not ROUND192_TENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 192 tenth-multiseed staged record not "
            "found at %s; the tenth-bootstrap gate needs it"
            % ROUND192_TENTH_MULTISEED_STAGED_PATH)
    if not ROUND178_FOURTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 178 fourteenth-multiseed staged record not "
            "found at %s; the prior-step cross-DELTA baseline needs it"
            % ROUND178_FOURTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 179 fifteenth-multiseed staged record not "
            "found at %s; the cross-DELTA baseline needs it"
            % ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND176_TWELFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 176 twelfth-multiseed staged record not "
            "found at %s; the prior-step cross-DELTA baseline needs it"
            % ROUND176_TWELFTH_MULTISEED_STAGED_PATH)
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
    with open(ROUND195_TWELFTH_MULTISEED_STAGED_PATH) as f:
        r195_twelfth_multi = json.load(f)
    with open(ROUND199_SEVENTEENTH_STAGED_PATH) as f:
        r199_seventeenth = json.load(f)
    with open(ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH) as f:
        r199_sixteenth_multi = json.load(f)
    with open(ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH) as f:
        r180_sixteenth_multi = json.load(f)
    with open(ROUND180_SEVENTEENTH_STAGED_PATH) as f:
        r180_seventeenth = json.load(f)
    with open(ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH) as f:
        r197_fourteenth_multi = json.load(f)
    with open(ROUND196_THIRTEENTH_MULTISEED_STAGED_PATH) as f:
        r196_thirteenth_multi = json.load(f)
    with open(ROUND190_EIGHTH_MULTISEED_STAGED_PATH) as f:
        r190_eighth_multi = json.load(f)
    with open(ROUND191_NINTH_MULTISEED_STAGED_PATH) as f:
        r191_ninth_multi = json.load(f)
    with open(ROUND192_TENTH_MULTISEED_STAGED_PATH) as f:
        r192_tenth_multi = json.load(f)
    with open(ROUND193_ELEVENTH_MULTISEED_STAGED_PATH) as f:
        r193_eleventh_multi = json.load(f)
    with open(ROUND178_FOURTEENTH_MULTISEED_STAGED_PATH) as f:
        r178_fourteenth_multi = json.load(f)
    with open(ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH) as f:
        r179_fifteenth_multi = json.load(f)
    with open(ROUND176_TWELFTH_MULTISEED_STAGED_PATH) as f:
        r176_twelfth_multi = json.load(f)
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
    if r195_twelfth_multi.get("seed") != 152:
        raise RuntimeError(
            "Round 195 A1 twelfth-multiseed staged record is "
            "for seed %r, not seed 152"
            % r195_twelfth_multi.get("seed"))
    if sorted(r195_twelfth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 195 A1 twelfth-multiseed staged record has "
            "attempts %r; re-check the round_195 directory"
            % sorted(r195_twelfth_multi.get("attempts", {}).keys()))
    if r199_seventeenth.get("seed") != 153:
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record is for seed "
            "%r, not seed 153" % r199_seventeenth.get("seed"))
    if sorted(r199_seventeenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record has "
            "attempts %r; re-check the round_199 directory"
            % sorted(r199_seventeenth.get("attempts", {}).keys()))
    if r199_sixteenth_multi.get("seed") != 154:
        raise RuntimeError(
            "Round 199 A1 sixteenth-multiseed staged record is "
            "for seed %r, not seed 154"
            % r199_sixteenth_multi.get("seed"))
    if sorted(r199_sixteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed154"]:
        raise RuntimeError(
            "Round 199 A1 sixteenth-multiseed staged record has "
            "attempts %r; re-check the round_199 directory"
            % sorted(r199_sixteenth_multi.get("attempts", {}).keys()))
    if sorted(r180_sixteenth_multi.get(
            "sixteenth_multiseed", {}).keys()) != [
            "sixteenth_seed152", "sixteenth_seed153",
            "sixteenth_seed154"]:
        raise RuntimeError(
            "Round 180 sixteenth-multiseed staged record has "
            "keys %r; re-check the round_180 directory"
            % sorted(r180_sixteenth_multi.get(
                "sixteenth_multiseed", {}).keys()))
    if r180_sixteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 180 sixteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r180_sixteenth_multi.get("seed"))
    if r180_seventeenth.get("seed") != 151:
        raise RuntimeError(
            "Round 180 seventeenth staged record is "
            "for seed %r, not seed 151"
            % r180_seventeenth.get("seed"))
    if sorted(r180_seventeenth.get("attempts", {}).keys()) != [
            "e8_delta26_reproduction"]:
        raise RuntimeError(
            "Round 180 seventeenth staged record has "
            "attempts %r; re-check the round_180 directory"
            % sorted(r180_seventeenth.get("attempts", {}).keys()))
    if r197_fourteenth_multi.get("seed") != 154:
        raise RuntimeError(
            "Round 197 A1 fourteenth-multiseed staged record is "
            "for seed %r, not seed 154"
            % r197_fourteenth_multi.get("seed"))
    if sorted(r197_fourteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed154"]:
        raise RuntimeError(
            "Round 197 A1 fourteenth-multiseed staged record has "
            "attempts %r; re-check the round_197 directory"
            % sorted(r197_fourteenth_multi.get("attempts", {}).keys()))
    if r196_thirteenth_multi.get("seed") != 152:
        raise RuntimeError(
            "Round 196 A1 thirteenth-multiseed staged record is "
            "for seed %r, not seed 152"
            % r196_thirteenth_multi.get("seed"))
    if sorted(r196_thirteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 196 A1 thirteenth-multiseed staged record has "
            "attempts %r; re-check the round_196 directory"
            % sorted(r196_thirteenth_multi.get("attempts", {}).keys()))
    if sorted(r190_eighth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 190 eighth-multiseed staged record has "
            "attempts %r; re-check the round_190 directory"
            % sorted(r190_eighth_multi.get("attempts", {}).keys()))
    if sorted(r191_ninth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 191 ninth-multiseed staged record has "
            "attempts %r; re-check the round_191 directory"
            % sorted(r191_ninth_multi.get("attempts", {}).keys()))
    if sorted(r192_tenth_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 192 tenth-multiseed staged record has "
            "attempts %r; re-check the round_192 directory"
            % sorted(r192_tenth_multi.get("attempts", {}).keys()))
    if sorted(r193_eleventh_multi.get("attempts", {}).keys()) != [
            "e9_seed151_reproduction", "e9_seed152",
            "e9_seed153", "e9_seed154"]:
        raise RuntimeError(
            "Round 193 eleventh-multiseed staged record has "
            "attempts %r; re-check the round_193 directory"
            % sorted(r193_eleventh_multi.get("attempts", {}).keys()))
    if sorted(r178_fourteenth_multi.get(
            "fourteenth_multiseed", {}).keys()) != [
            "fourteenth_seed152", "fourteenth_seed153",
            "fourteenth_seed154"]:
        raise RuntimeError(
            "Round 178 fourteenth-multiseed staged record has "
            "keys %r; re-check the round_178 directory"
            % sorted(r178_fourteenth_multi.get(
                "fourteenth_multiseed", {}).keys()))
    if r178_fourteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 178 fourteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r178_fourteenth_multi.get("seed"))
    if sorted(r179_fifteenth_multi.get(
            "fifteenth_multiseed", {}).keys()) != [
            "fifteenth_seed152", "fifteenth_seed153",
            "fifteenth_seed154"]:
        raise RuntimeError(
            "Round 179 fifteenth-multiseed staged record has "
            "keys %r; re-check the round_179 directory"
            % sorted(r179_fifteenth_multi.get(
                "fifteenth_multiseed", {}).keys()))
    if r179_fifteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 179 fifteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r179_fifteenth_multi.get("seed"))
    if sorted(r176_twelfth_multi.get(
            "twelfth_multiseed", {}).keys()) != [
            "twelfth_seed152", "twelfth_seed153",
            "twelfth_seed154"]:
        raise RuntimeError(
            "Round 176 twelfth-multiseed staged record has "
            "keys %r; re-check the round_176 directory"
            % sorted(r176_twelfth_multi.get(
                "twelfth_multiseed", {}).keys()))
    if r176_twelfth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 176 twelfth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r176_twelfth_multi.get("seed"))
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
    # Cross-check the loaded Round 199 A2 seventeenth values
    # against this module's embedded constants, so a
    # stale or edited staged file cannot pass silently.
    loaded_seventeenth_a2_match = True
    loaded_chain_a2_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec17 = r199_seventeenth["attempts"][key]
        if (abs(rec17["x4_error_after_seventeenth_bootstrap"]
                - ROUND199_SEVENTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec17["x8_error_after_seventeenth_bootstrap"]
                       - ROUND199_SEVENTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec17["seventeenth_bootstrap_added_error"]
                       - ROUND199_SEVENTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec17["x4_error_before_seventeenth_bootstrap"]
                       - ROUND199_SEVENTEENTH_PRE_B17_X4_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_seventeenth_a2_match = False
        if (abs(rec17["chain_advance"]["steps"]["seventeenth"][
                "diff_vs_previous_bootstrap"]
                - ROUND199_SEVENTEENTH_CHAIN_DIFF_SEVENTEENTH_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_chain_a2_match = False
    if not loaded_seventeenth_a2_match or not loaded_chain_a2_match:
        raise RuntimeError(
            "loaded Round 199 A2 seventeenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_199")
    # Cross-check the loaded Round 199 sixteenth values
    # against this module's embedded constants, so a
    # stale or edited staged file cannot pass silently.
    # Seeds 151-153 come from the Round 199 A2 seventeenth
    # record, which re-ran the full chain; seed 154
    # comes from the Round 199 A1 sixteenth-multiseed
    # record.
    loaded_sixteenth_match = True
    loaded_sixteenth_chain_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec16 = r199_seventeenth["attempts"][key]
        if (abs(rec16["x4_error_after_sixteenth_bootstrap"]
                - ROUND199_SIXTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["x8_error_after_sixteenth_bootstrap"]
                       - ROUND199_SIXTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["sixteenth_bootstrap_added_error"]
                       - ROUND199_SIXTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["x4_error_before_sixteenth_bootstrap"]
                       - ROUND199_SIXTEENTH_PRE_B16_X4_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_sixteenth_match = False
        if (abs(rec16["chain_advance"]["steps"]["sixteenth"][
                "diff_vs_previous_bootstrap"]
                - ROUND199_SIXTEENTH_CHAIN_DIFF_SIXTEENTH_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_sixteenth_chain_match = False
    rec16_154 = r199_sixteenth_multi["attempts"]["e9_seed154"]
    if (abs(rec16_154["x4_error_after_sixteenth_bootstrap"]
            - ROUND199_SIXTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec16_154["x8_error_after_sixteenth_bootstrap"]
                   - ROUND199_SIXTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec16_154["sixteenth_bootstrap_added_error"]
                   - ROUND199_SIXTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec16_154["x4_error_before_sixteenth_bootstrap"]
                   - ROUND199_SIXTEENTH_PRE_B16_X4_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_sixteenth_match = False
    if (abs(rec16_154["chain_advance"]["steps"]["sixteenth"][
            "diff_vs_previous_bootstrap"]
            - ROUND199_SIXTEENTH_CHAIN_DIFF_SIXTEENTH_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_sixteenth_chain_match = False
    if not loaded_sixteenth_match or not loaded_sixteenth_chain_match:
        raise RuntimeError(
            "loaded Round 199 sixteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_199")
    # Cross-check the loaded Round 180 sixteenth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 is the corrected
    # sixteenth from the Round 180 seventeenth staged
    # record; seeds 152-154 come from the
    # sixteenth_multiseed dict. The shipped Round 179
    # sixteenth values are a mis-chained re-draw and
    # are never checked here.
    loaded_d26_sixteenth_match = True
    d26s_seed151_ref = r180_seventeenth["attempts"][
        "e8_delta26_reproduction"]
    if (abs(d26s_seed151_ref["x4_error_after_sixteenth_bootstrap"]
            - ROUND180_SIXTEENTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s_seed151_ref["x8_error_after_sixteenth_bootstrap"]
                   - ROUND180_SIXTEENTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s_seed151_ref["sixteenth_bootstrap_added_error"]
                   - ROUND180_SIXTEENTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s_seed151_ref["x4_error_before_sixteenth_bootstrap"]
                   - ROUND180_SIXTEENTH_PRE_B16_X4_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_sixteenth_match = False
    for seed, key in (
            (152, "sixteenth_seed152"),
            (153, "sixteenth_seed153"),
            (154, "sixteenth_seed154")):
        rec16 = r180_sixteenth_multi["sixteenth_multiseed"][key]
        if (abs(rec16["x4_error_after_sixteenth_bootstrap"]
                - ROUND180_SIXTEENTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["x8_error_after_sixteenth_bootstrap"]
                       - ROUND180_SIXTEENTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["sixteenth_bootstrap_added_error"]
                       - ROUND180_SIXTEENTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["x4_error_before_sixteenth_bootstrap"]
                       - ROUND180_SIXTEENTH_PRE_B16_X4_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_sixteenth_match = False
    if not loaded_d26_sixteenth_match:
        raise RuntimeError(
            "loaded Round 180 sixteenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_180")
    # Cross-check the loaded Round 180 seventeenth
    # seed-151 values (DELTA 2**26) against the embedded
    # per-seed constants. No seventeenth multiseed exists
    # at DELTA 2**26, so only seed 151 is checked here.
    loaded_d26_seventeenth_match = True
    d26s17_seed151_ref = r180_seventeenth["attempts"][
        "e8_delta26_reproduction"]
    if (abs(d26s17_seed151_ref["x4_error_after_seventeenth_bootstrap"]
            - ROUND180_SEVENTEENTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s17_seed151_ref["x8_error_after_seventeenth_bootstrap"]
                   - ROUND180_SEVENTEENTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s17_seed151_ref["seventeenth_bootstrap_added_error"]
                   - ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26s17_seed151_ref["x4_error_before_seventeenth_bootstrap"]
                   - ROUND180_SEVENTEENTH_PRE_B17_X4_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_seventeenth_match = False
    if not loaded_d26_seventeenth_match:
        raise RuntimeError(
            "loaded Round 180 seventeenth staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_180")
    # Cross-check the loaded Round 195 A1 twelfth-multiseed
    # values against the embedded per-seed constants.
    loaded_twelfth_a1_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec12 = r195_twelfth_multi["attempts"][key]
        if (abs(rec12["x4_error_after_twelfth_bootstrap"]
                - ROUND195_TWELFTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec12["x8_error_after_twelfth_bootstrap"]
                       - ROUND195_TWELFTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec12["twelfth_bootstrap_added_error"]
                       - ROUND195_TWELFTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twelfth_a1_match = False
    if not loaded_twelfth_a1_match:
        raise RuntimeError(
            "loaded Round 195 A1 twelfth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_195")
    # Cross-check the loaded Round 196 A1 thirteenth-multiseed
    # values against the embedded per-seed constants.
    # Seed 151 has no thirteenth record in the Round 196 A1
    # file (it was measured in Round 195 A2 and re-run in
    # Round 198 A2); its thirteenth values are checked from
    # the Round 198 A2 sixteenth record, which re-ran the
    # full chain and gated its thirteenth step against
    # Round 195 A2.
    loaded_thirteenth_a1_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec13 = r196_thirteenth_multi["attempts"][key]
        if (abs(rec13["x4_error_after_thirteenth_bootstrap"]
                - ROUND196_THIRTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec13["x8_error_after_thirteenth_bootstrap"]
                       - ROUND196_THIRTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec13["thirteenth_bootstrap_added_error"]
                       - ROUND196_THIRTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_thirteenth_a1_match = False
    rec13_151 = r199_seventeenth["attempts"]["e9_seed151"]
    if (abs(rec13_151["x4_error_after_thirteenth_bootstrap"]
            - ROUND196_THIRTEENTH_X4_DELTA27[151])
            > FLOAT_TOLERANCE
            or abs(rec13_151["x8_error_after_thirteenth_bootstrap"]
                   - ROUND196_THIRTEENTH_X8_DELTA27[151])
            > FLOAT_TOLERANCE
            or abs(rec13_151["thirteenth_bootstrap_added_error"]
                   - ROUND196_THIRTEENTH_INCREMENT_DELTA27[151])
            > FLOAT_TOLERANCE):
        loaded_thirteenth_a1_match = False
    if not loaded_thirteenth_a1_match:
        raise RuntimeError(
            "loaded Round 196 A1 thirteenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_196")
    # Cross-check the loaded Round 197 fourteenth values
    # against the embedded per-seed constants.
    # Seed 154 has no fourteenth record in the Round 198 A2
    # file; its fourteenth values are checked from the
    # Round 197 A1 fourteenth-multiseed staged record.
    loaded_fourteenth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec14 = r199_seventeenth["attempts"][key]
        if (abs(rec14["x4_error_after_fourteenth_bootstrap"]
                - ROUND197_FOURTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["x8_error_after_fourteenth_bootstrap"]
                       - ROUND197_FOURTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["fourteenth_bootstrap_added_error"]
                       - ROUND197_FOURTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fourteenth_a1_match = False
    rec14_154 = r197_fourteenth_multi["attempts"]["e9_seed154"]
    if (abs(rec14_154["x4_error_after_fourteenth_bootstrap"]
            - ROUND197_FOURTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec14_154["x8_error_after_fourteenth_bootstrap"]
                   - ROUND197_FOURTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec14_154["fourteenth_bootstrap_added_error"]
                   - ROUND197_FOURTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_fourteenth_a1_match = False
    if not loaded_fourteenth_a1_match:
        raise RuntimeError(
            "loaded Round 197 fourteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_197")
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
    # Cross-check the loaded Round 191 ninth-multiseed
    # values against the embedded per-seed constants.
    loaded_ninth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec9 = r191_ninth_multi["attempts"][key]
        if (abs(rec9["x4_error_after_ninth_bootstrap"]
                - ROUND191_NINTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec9["x8_error_after_ninth_bootstrap"]
                       - ROUND191_NINTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec9["ninth_bootstrap_added_error"]
                       - ROUND191_NINTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_ninth_match = False
    if not loaded_ninth_match:
        raise RuntimeError(
            "loaded Round 191 ninth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_191")
    # Cross-check the loaded Round 192 tenth-multiseed
    # values against the embedded per-seed constants.
    loaded_tenth_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec10 = r192_tenth_multi["attempts"][key]
        if (abs(rec10["x4_error_after_tenth_bootstrap"]
                - ROUND192_TENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec10["x8_error_after_tenth_bootstrap"]
                       - ROUND192_TENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec10["tenth_bootstrap_added_error"]
                       - ROUND192_TENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_tenth_match = False
    if not loaded_tenth_match:
        raise RuntimeError(
            "loaded Round 192 tenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_192")
    # Cross-check the loaded Round 193 eleventh-multiseed
    # values against the embedded per-seed constants.
    loaded_eleventh_match = True
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec11 = r193_eleventh_multi["attempts"][key]
        if (abs(rec11["x4_error_after_eleventh_bootstrap"]
                - ROUND193_ELEVENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec11["x8_error_after_eleventh_bootstrap"]
                       - ROUND193_ELEVENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec11["eleventh_bootstrap_added_error"]
                       - ROUND193_ELEVENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_eleventh_match = False
    if not loaded_eleventh_match:
        raise RuntimeError(
            "loaded Round 193 eleventh-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_193")
    loaded_d26_fourteenth_match = True
    d26_seed151_ref = r178_fourteenth_multi["config"][
        "round177_fourteenth_seed151_reference"]
    if (abs(d26_seed151_ref["fourteenth_x4_error"]
            - ROUND178_FOURTEENTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["fourteenth_x8_error"]
                   - ROUND178_FOURTEENTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["fourteenth_increment"]
                   - ROUND178_FOURTEENTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_fourteenth_match = False
    for seed, key in (
            (152, "fourteenth_seed152"),
            (153, "fourteenth_seed153"),
            (154, "fourteenth_seed154")):
        rec14 = r178_fourteenth_multi["fourteenth_multiseed"][key]
        if (abs(rec14["x4_error_after_fourteenth_bootstrap"]
                - ROUND178_FOURTEENTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["x8_error_after_fourteenth_bootstrap"]
                       - ROUND178_FOURTEENTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["fourteenth_bootstrap_added_error"]
                       - ROUND178_FOURTEENTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_fourteenth_match = False
    if not loaded_d26_fourteenth_match:
        raise RuntimeError(
            "loaded Round 178 fourteenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_178")
    # Cross-check the loaded Round 179 fifteenth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 comes from the
    # config reference, seeds 152-154 from the
    # fifteenth_multiseed dict.
    loaded_d26_fifteenth_match = True
    d26f_seed151_ref = r179_fifteenth_multi["config"][
        "round178_fifteenth_seed151_reference"]
    if (abs(d26f_seed151_ref["fifteenth_x4_error"]
            - ROUND179_FIFTEENTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26f_seed151_ref["fifteenth_x8_error"]
                   - ROUND179_FIFTEENTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26f_seed151_ref["fifteenth_increment"]
                   - ROUND179_FIFTEENTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_fifteenth_match = False
    for seed, key in (
            (152, "fifteenth_seed152"),
            (153, "fifteenth_seed153"),
            (154, "fifteenth_seed154")):
        rec15 = r179_fifteenth_multi["fifteenth_multiseed"][key]
        if (abs(rec15["x4_error_after_fifteenth_bootstrap"]
                - ROUND179_FIFTEENTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["x8_error_after_fifteenth_bootstrap"]
                       - ROUND179_FIFTEENTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["fifteenth_bootstrap_added_error"]
                       - ROUND179_FIFTEENTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_fifteenth_match = False
    if not loaded_d26_fifteenth_match:
        raise RuntimeError(
            "loaded Round 179 fifteenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_179")
    # Cross-check the loaded Round 176 twelfth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 comes from the
    # config reference, seeds 152-154 from the
    # twelfth_multiseed dict.
    loaded_d26_twelfth_match = True
    d26t_seed151_ref = r176_twelfth_multi["config"][
        "round175_twelfth_seed151_reference"]
    if (abs(d26t_seed151_ref["twelfth_x4_error"]
            - ROUND176_TWELFTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26t_seed151_ref["twelfth_x8_error"]
                   - ROUND176_TWELFTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26t_seed151_ref["twelfth_increment"]
                   - ROUND176_TWELFTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_twelfth_match = False
    for seed, key in (
            (152, "twelfth_seed152"),
            (153, "twelfth_seed153"),
            (154, "twelfth_seed154")):
        rec12 = r176_twelfth_multi["twelfth_multiseed"][key]
        if (abs(rec12["x4_error_after_twelfth_bootstrap"]
                - ROUND176_TWELFTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec12["x8_error_after_twelfth_bootstrap"]
                       - ROUND176_TWELFTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec12["twelfth_bootstrap_added_error"]
                       - ROUND176_TWELFTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_twelfth_match = False
    if not loaded_d26_twelfth_match:
        raise RuntimeError(
            "loaded Round 176 twelfth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_176")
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
    # Seeds 151-153 were not re-run this round: their
    # seventeenth records are the Round 199 A2 staged
    # record, merged here so the per-step gates, the
    # attempts-by-seed spread and the chain-advance
    # check treat all four seeds uniformly. Seed 151
    # is merged under the reproduction key, the key
    # the Round 184-193 multiseed staged files use
    # for it; seeds 152-153 keep their own keys.
    attempts = dict(attempts)
    attempts["e9_seed151_reproduction"] = r199_seventeenth["attempts"][
        "e9_seed151"]
    attempts["e9_seed152"] = r199_seventeenth["attempts"]["e9_seed152"]
    attempts["e9_seed153"] = r199_seventeenth["attempts"]["e9_seed153"]
    # ---- Seventeenth reference, seeds 151-153: the
    # seventeenth records are the Round 199 A2 staged
    # record, not re-runs this round. The demo
    # cross-checks their seventeenth values against the
    # embedded constants above (x4, x8, increment,
    # pre-seventeenth, chain diff) and records the
    # deltas here, so a stale or edited Round 199 A2
    # file cannot pass silently. The comparison uses
    # an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12.
    seventeenth_reference_vs_round199_a2 = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec = attempts[key]
        deltas = {
            "x4_delta_vs_round199_a2_seventeenth":
                rec["x4_error_after_seventeenth_bootstrap"]
                - ROUND199_SEVENTEENTH_X4_DELTA27[seed],
            "x8_delta_vs_round199_a2_seventeenth":
                rec["x8_error_after_seventeenth_bootstrap"]
                - ROUND199_SEVENTEENTH_X8_DELTA27[seed],
            "increment_delta_vs_round199_a2_seventeenth":
                rec["seventeenth_bootstrap_added_error"]
                - ROUND199_SEVENTEENTH_INCREMENT_DELTA27[seed],
            "pre_seventeenth_delta_vs_round199_a2_seventeenth":
                rec["x4_error_before_seventeenth_bootstrap"]
                - ROUND199_SEVENTEENTH_PRE_B17_X4_DELTA27[seed],
            "chain_advance_seventeenth_diff_delta_vs_round199_a2_seventeenth":
                rec["chain_advance"]["steps"]["seventeenth"][
                    "diff_vs_previous_bootstrap"]
                - ROUND199_SEVENTEENTH_CHAIN_DIFF_SEVENTEENTH_DELTA27[seed],
            "float_tolerance": FLOAT_TOLERANCE,
        }
        deltas["matches_round199_a2_within_tolerance"] = all(
            abs(v) <= FLOAT_TOLERANCE
            for k, v in deltas.items()
            if k.endswith("_vs_round199_a2_seventeenth"))
        deltas["max_abs_delta_vs_round199_a2"] = max(
            abs(v) for k, v in deltas.items()
            if k.endswith("_vs_round199_a2_seventeenth"))
        seventeenth_reference_vs_round199_a2[seed] = deltas
        if not deltas["matches_round199_a2_within_tolerance"]:
            raise RuntimeError(
                "Round 199 A2 seventeenth staged record for seed %d "
                "drifted from this module's embedded constants by "
                "more than %g: %r; the reference file changed, do "
                "not trust the four-seed spread"
                % (seed, FLOAT_TOLERANCE, deltas))
    seventeenth_reference_max_abs_delta = max(
        seventeenth_reference_vs_round199_a2[s][
            "max_abs_delta_vs_round199_a2"] for s in (151, 152, 153))
    # ---- Second-bootstrap gate, every seed: each
    # attempt's second bootstrap must match its Round
    # 184 second-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas2["max_abs_delta"],
                   FLOAT_TOLERANCE))
    second_gate_all_pass = all(
        second_gate[s]["passes_within_tolerance"] for s in SEEDS)
    second_gate_max_delta = max(
        second_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Third-bootstrap gate, every seed: each
    # attempt's third bootstrap must match its Round
    # 185 third-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas3["max_abs_delta"],
                   FLOAT_TOLERANCE))
    third_gate_all_pass = all(
        third_gate[s]["passes_within_tolerance"] for s in SEEDS)
    third_gate_max_delta = max(
        third_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fourth-bootstrap gate, every seed: each
    # attempt's fourth bootstrap must match its Round
    # 186 fourth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas4["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fourth_gate_all_pass = all(
        fourth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fourth_gate_max_delta = max(
        fourth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fifth-bootstrap gate, every seed: each
    # attempt's fifth bootstrap must match its Round
    # 187 fifth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas5["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fifth_gate_all_pass = all(
        fifth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fifth_gate_max_delta = max(
        fifth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Sixth-bootstrap gate, every seed: each
    # attempt's sixth bootstrap must match its Round
    # 188 sixth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas6["max_abs_delta"],
                   FLOAT_TOLERANCE))
    sixth_gate_all_pass = all(
        sixth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    sixth_gate_max_delta = max(
        sixth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Seventh-bootstrap gate, every seed: each
    # attempt's seventh bootstrap must match its Round
    # 189 seventh-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas7["max_abs_delta"],
                   FLOAT_TOLERANCE))
    seventh_gate_all_pass = all(
        seventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    seventh_gate_max_delta = max(
        seventh_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Eighth-bootstrap gate, every seed: each
    # attempt's eighth bootstrap must match its Round
    # 190 eighth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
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
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas8["max_abs_delta"],
                   FLOAT_TOLERANCE))
    eighth_gate_all_pass = all(
        eighth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    eighth_gate_max_delta = max(
        eighth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Ninth-bootstrap gate, every seed: each
    # attempt's ninth bootstrap must match its Round
    # 191 ninth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
    ninth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref9 = r191_ninth_multi["attempts"][key]
        deltas9 = {
            "x4_delta_vs_round191_ninth_multiseed":
                rec["x4_error_after_ninth_bootstrap"]
                - ref9["x4_error_after_ninth_bootstrap"],
            "x8_delta_vs_round191_ninth_multiseed":
                rec["x8_error_after_ninth_bootstrap"]
                - ref9["x8_error_after_ninth_bootstrap"],
            "increment_delta_vs_round191_ninth_multiseed":
                rec["ninth_bootstrap_added_error"]
                - ref9["ninth_bootstrap_added_error"],
        }
        deltas9["max_abs_delta"] = max(
            abs(v) for v in deltas9.values())
        deltas9["passes_within_tolerance"] = (
            deltas9["max_abs_delta"] <= FLOAT_TOLERANCE)
        ninth_gate[seed] = deltas9
        if not deltas9["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d ninth bootstrap drifted from its "
                "Round 191 ninth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas9["max_abs_delta"],
                   FLOAT_TOLERANCE))
    ninth_gate_all_pass = all(
        ninth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    ninth_gate_max_delta = max(
        ninth_gate[s]["max_abs_delta"] for s in SEEDS)


    # ---- Tenth-bootstrap gate, every seed: each
    # attempt's tenth bootstrap must match its Round
    # 192 tenth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
    tenth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref10 = r192_tenth_multi["attempts"][key]
        deltas10 = {
            "x4_delta_vs_round192_tenth_multiseed":
                rec["x4_error_after_tenth_bootstrap"]
                - ref10["x4_error_after_tenth_bootstrap"],
            "x8_delta_vs_round192_tenth_multiseed":
                rec["x8_error_after_tenth_bootstrap"]
                - ref10["x8_error_after_tenth_bootstrap"],
            "increment_delta_vs_round192_tenth_multiseed":
                rec["tenth_bootstrap_added_error"]
                - ref10["tenth_bootstrap_added_error"],
        }
        deltas10["max_abs_delta"] = max(
            abs(v) for v in deltas10.values())
        deltas10["passes_within_tolerance"] = (
            deltas10["max_abs_delta"] <= FLOAT_TOLERANCE)
        tenth_gate[seed] = deltas10
        if not deltas10["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d tenth bootstrap drifted from its "
                "Round 192 tenth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas10["max_abs_delta"],
                   FLOAT_TOLERANCE))
    tenth_gate_all_pass = all(
        tenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    tenth_gate_max_delta = max(
        tenth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Eleventh-bootstrap gate, every seed: each
    # attempt's eleventh bootstrap must match its Round
    # 193 eleventh-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
    eleventh_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref11 = r193_eleventh_multi["attempts"][key]
        deltas11 = {
            "x4_delta_vs_round193_eleventh_multiseed":
                rec["x4_error_after_eleventh_bootstrap"]
                - ref11["x4_error_after_eleventh_bootstrap"],
            "x8_delta_vs_round193_eleventh_multiseed":
                rec["x8_error_after_eleventh_bootstrap"]
                - ref11["x8_error_after_eleventh_bootstrap"],
            "increment_delta_vs_round193_eleventh_multiseed":
                rec["eleventh_bootstrap_added_error"]
                - ref11["eleventh_bootstrap_added_error"],
        }
        deltas11["max_abs_delta"] = max(
            abs(v) for v in deltas11.values())
        deltas11["passes_within_tolerance"] = (
            deltas11["max_abs_delta"] <= FLOAT_TOLERANCE)
        eleventh_gate[seed] = deltas11
        if not deltas11["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d eleventh bootstrap drifted from its "
                "Round 193 eleventh-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas11["max_abs_delta"],
                   FLOAT_TOLERANCE))
    eleventh_gate_all_pass = all(
        eleventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    eleventh_gate_max_delta = max(
        eleventh_gate[s]["max_abs_delta"] for s in SEEDS)


    # ---- Twelfth-bootstrap gate, every seed: each
    # attempt's twelfth bootstrap must match its Round
    # 195 A1 twelfth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
    twelfth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref12 = r195_twelfth_multi["attempts"][key]
        deltas12 = {
            "x4_delta_vs_round195_a1_twelfth_multiseed":
                rec["x4_error_after_twelfth_bootstrap"]
                - ref12["x4_error_after_twelfth_bootstrap"],
            "x8_delta_vs_round195_a1_twelfth_multiseed":
                rec["x8_error_after_twelfth_bootstrap"]
                - ref12["x8_error_after_twelfth_bootstrap"],
            "increment_delta_vs_round195_a1_twelfth_multiseed":
                rec["twelfth_bootstrap_added_error"]
                - ref12["twelfth_bootstrap_added_error"],
        }
        deltas12["max_abs_delta"] = max(
            abs(v) for v in deltas12.values())
        deltas12["passes_within_tolerance"] = (
            deltas12["max_abs_delta"] <= FLOAT_TOLERANCE)
        twelfth_gate[seed] = deltas12
        if not deltas12["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d twelfth bootstrap drifted from its "
                "Round 195 A1 twelfth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas12["max_abs_delta"],
                   FLOAT_TOLERANCE))
    twelfth_gate_all_pass = all(
        twelfth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    twelfth_gate_max_delta = max(
        twelfth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Thirteenth-bootstrap gate, every seed: each
    # attempt's thirteenth bootstrap must match its Round
    # 196 A1 thirteenth-multiseed staged value within 1e-9,
    # or the chain drifted before the seventeenth bootstrap
    # and the seventeenth number must not be trusted.
    # Seed 151 has no thirteenth record in the Round 196 A1
    # file; its reference is the Round 199 A2 seventeenth
    # staged record, which re-ran the full chain and gated
    # its thirteenth step against Round 195 A2.
    thirteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        if seed == 151:
            ref13 = r199_seventeenth["attempts"]["e9_seed151"]
        else:
            ref13 = r196_thirteenth_multi["attempts"][key]
        deltas13 = {
            "x4_delta_vs_round196_a1_thirteenth_multiseed":
                rec["x4_error_after_thirteenth_bootstrap"]
                - ref13["x4_error_after_thirteenth_bootstrap"],
            "x8_delta_vs_round196_a1_thirteenth_multiseed":
                rec["x8_error_after_thirteenth_bootstrap"]
                - ref13["x8_error_after_thirteenth_bootstrap"],
            "increment_delta_vs_round196_a1_thirteenth_multiseed":
                rec["thirteenth_bootstrap_added_error"]
                - ref13["thirteenth_bootstrap_added_error"],
        }
        deltas13["max_abs_delta"] = max(
            abs(v) for v in deltas13.values())
        deltas13["passes_within_tolerance"] = (
            deltas13["max_abs_delta"] <= FLOAT_TOLERANCE)
        thirteenth_gate[seed] = deltas13
        if not deltas13["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d thirteenth bootstrap drifted from its "
                "Round 196 A1 thirteenth-multiseed staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas13["max_abs_delta"],
                   FLOAT_TOLERANCE))
    thirteenth_gate_all_pass = all(
        thirteenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    thirteenth_gate_max_delta = max(
        thirteenth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fourteenth-bootstrap gate, every seed: each
    # attempt's fourteenth bootstrap must match its Round
    # 199 A2 seventeenth staged value (seeds 151-153) or its
    # Round 197 A1 fourteenth-multiseed staged value
    # (seed 154) within 1e-9, or the chain drifted before
    # the seventeenth bootstrap and the seventeenth number
    # must not be trusted. Seed 154 has no fourteenth
    # record in the Round 199 A2 file; its reference is
    # the Round 197 A1 fourteenth-multiseed staged record.
    fourteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        if seed == 154:
            ref14 = r197_fourteenth_multi["attempts"]["e9_seed154"]
        else:
            ref14 = r199_seventeenth["attempts"]["e9_seed%d" % seed]
        deltas14 = {
            "x4_delta_vs_round197_fourteenth":
                rec["x4_error_after_fourteenth_bootstrap"]
                - ref14["x4_error_after_fourteenth_bootstrap"],
            "x8_delta_vs_round197_fourteenth":
                rec["x8_error_after_fourteenth_bootstrap"]
                - ref14["x8_error_after_fourteenth_bootstrap"],
            "increment_delta_vs_round197_fourteenth":
                rec["fourteenth_bootstrap_added_error"]
                - ref14["fourteenth_bootstrap_added_error"],
        }
        deltas14["max_abs_delta"] = max(
            abs(v) for v in deltas14.values())
        deltas14["passes_within_tolerance"] = (
            deltas14["max_abs_delta"] <= FLOAT_TOLERANCE)
        fourteenth_gate[seed] = deltas14
        if not deltas14["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d fourteenth bootstrap drifted from its "
                "Round 197 fourteenth staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas14["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fourteenth_gate_all_pass = all(
        fourteenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fourteenth_gate_max_delta = max(
        fourteenth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fifteenth-bootstrap gate, every seed: each
    # attempt's fifteenth bootstrap must match its Round
    # 199 A2 seventeenth staged value (seeds 151-153) or its
    # Round 199 A1 sixteenth-multiseed staged value
    # (seed 154) within 1e-9, or the chain drifted before
    # the seventeenth bootstrap and the seventeenth number
    # must not be trusted. Seed 154 has no fifteenth
    # record in the Round 199 A2 file; its reference is
    # the Round 199 A1 sixteenth-multiseed staged record.
    fifteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        if seed == 154:
            ref15 = r199_sixteenth_multi["attempts"]["e9_seed154"]
        else:
            ref15 = r199_seventeenth["attempts"]["e9_seed%d" % seed]
        deltas15 = {
            "x4_delta_vs_round198_fifteenth":
                rec["x4_error_after_fifteenth_bootstrap"]
                - ref15["x4_error_after_fifteenth_bootstrap"],
            "x8_delta_vs_round198_fifteenth":
                rec["x8_error_after_fifteenth_bootstrap"]
                - ref15["x8_error_after_fifteenth_bootstrap"],
            "increment_delta_vs_round198_fifteenth":
                rec["fifteenth_bootstrap_added_error"]
                - ref15["fifteenth_bootstrap_added_error"],
        }
        deltas15["max_abs_delta"] = max(
            abs(v) for v in deltas15.values())
        deltas15["passes_within_tolerance"] = (
            deltas15["max_abs_delta"] <= FLOAT_TOLERANCE)
        fifteenth_gate[seed] = deltas15
        if not deltas15["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d fifteenth bootstrap drifted from its "
                "Round 199 sixteenth staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas15["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fifteenth_gate_all_pass = all(
        fifteenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fifteenth_gate_max_delta = max(
        fifteenth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Sixteenth-bootstrap gate, every seed: each
    # attempt's sixteenth bootstrap must match its Round
    # 199 A2 seventeenth staged value (seeds 151-153) or
    # its Round 199 A1 sixteenth-multiseed staged value
    # (seed 154) within 1e-9, or the chain drifted before
    # the seventeenth bootstrap and the seventeenth number
    # must not be trusted. Seed 154 has no sixteenth
    # record in the Round 199 A2 file; its reference is
    # the Round 199 A1 sixteenth-multiseed staged record.
    sixteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151_reproduction"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        if seed == 154:
            ref16 = r199_sixteenth_multi["attempts"]["e9_seed154"]
        else:
            ref16 = r199_seventeenth["attempts"]["e9_seed%d" % seed]
        deltas16 = {
            "x4_delta_vs_round199_sixteenth":
                rec["x4_error_after_sixteenth_bootstrap"]
                - ref16["x4_error_after_sixteenth_bootstrap"],
            "x8_delta_vs_round199_sixteenth":
                rec["x8_error_after_sixteenth_bootstrap"]
                - ref16["x8_error_after_sixteenth_bootstrap"],
            "increment_delta_vs_round199_sixteenth":
                rec["sixteenth_bootstrap_added_error"]
                - ref16["sixteenth_bootstrap_added_error"],
        }
        deltas16["max_abs_delta"] = max(
            abs(v) for v in deltas16.values())
        deltas16["passes_within_tolerance"] = (
            deltas16["max_abs_delta"] <= FLOAT_TOLERANCE)
        sixteenth_gate[seed] = deltas16
        if not deltas16["passes_within_tolerance"]:
            raise RuntimeError(
                "seed %d sixteenth bootstrap drifted from its "
                "Round 199 sixteenth staged value by "
                "%.3g, above the %g tolerance; the machinery "
                "changed, do not trust the seventeenth bootstrap"
                % (seed, deltas16["max_abs_delta"],
                   FLOAT_TOLERANCE))
    sixteenth_gate_all_pass = all(
        sixteenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    sixteenth_gate_max_delta = max(
        sixteenth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Attempts by seed, for the spread and the
    # chain-advance check. Seeds 151-153 are the Round 198
    # A2 record (cited, not re-run, checked against
    # the embedded constants above); seed 154 was
    # measured fresh this round.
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
            "x4_error_before_tenth_bootstrap":
                rec["x4_error_before_tenth_bootstrap"],
            "tenth_bootstrap": rec["tenth_bootstrap"],
            "x4_error_after_tenth_bootstrap":
                rec["x4_error_after_tenth_bootstrap"],
            "x8_error_after_tenth_bootstrap":
                rec["x8_error_after_tenth_bootstrap"],
            "tenth_bootstrap_added_error":
                rec["tenth_bootstrap_added_error"],
            "x4_error_before_eleventh_bootstrap":
                rec["x4_error_before_eleventh_bootstrap"],
            "eleventh_bootstrap": rec["eleventh_bootstrap"],
            "x4_error_after_eleventh_bootstrap":
                rec["x4_error_after_eleventh_bootstrap"],
            "x8_error_after_eleventh_bootstrap":
                rec["x8_error_after_eleventh_bootstrap"],
            "eleventh_bootstrap_added_error":
                rec["eleventh_bootstrap_added_error"],
            "x4_error_before_twelfth_bootstrap":
                rec["x4_error_before_twelfth_bootstrap"],
            "twelfth_bootstrap": rec["twelfth_bootstrap"],
            "x4_error_after_twelfth_bootstrap":
                rec["x4_error_after_twelfth_bootstrap"],
            "x8_error_after_twelfth_bootstrap":
                rec["x8_error_after_twelfth_bootstrap"],
            "twelfth_bootstrap_added_error":
                rec["twelfth_bootstrap_added_error"],
            "x4_error_before_thirteenth_bootstrap":
                rec["x4_error_before_thirteenth_bootstrap"],
            "thirteenth_bootstrap": rec["thirteenth_bootstrap"],
            "x4_error_after_thirteenth_bootstrap":
                rec["x4_error_after_thirteenth_bootstrap"],
            "x8_error_after_thirteenth_bootstrap":
                rec["x8_error_after_thirteenth_bootstrap"],
            "thirteenth_bootstrap_added_error":
                rec["thirteenth_bootstrap_added_error"],
            "x4_error_before_fourteenth_bootstrap":
                rec["x4_error_before_fourteenth_bootstrap"],
            "fourteenth_bootstrap": rec["fourteenth_bootstrap"],
            "x4_error_after_fourteenth_bootstrap":
                rec["x4_error_after_fourteenth_bootstrap"],
            "x8_error_after_fourteenth_bootstrap":
                rec["x8_error_after_fourteenth_bootstrap"],
            "fourteenth_bootstrap_added_error":
                rec["fourteenth_bootstrap_added_error"],
            "x4_error_before_fifteenth_bootstrap":
                rec["x4_error_before_fifteenth_bootstrap"],
            "fifteenth_bootstrap": rec["fifteenth_bootstrap"],
            "x4_error_after_fifteenth_bootstrap":
                rec["x4_error_after_fifteenth_bootstrap"],
            "x8_error_after_fifteenth_bootstrap":
                rec["x8_error_after_fifteenth_bootstrap"],
            "fifteenth_bootstrap_added_error":
                rec["fifteenth_bootstrap_added_error"],
            "x4_error_before_sixteenth_bootstrap":
                rec["x4_error_before_sixteenth_bootstrap"],
            "sixteenth_bootstrap": rec["sixteenth_bootstrap"],
            "x4_error_after_sixteenth_bootstrap":
                rec["x4_error_after_sixteenth_bootstrap"],
            "x8_error_after_sixteenth_bootstrap":
                rec["x8_error_after_sixteenth_bootstrap"],
            "sixteenth_bootstrap_added_error":
                rec["sixteenth_bootstrap_added_error"],
            "x4_error_before_seventeenth_bootstrap":
                rec["x4_error_before_seventeenth_bootstrap"],
            "seventeenth_bootstrap": rec["seventeenth_bootstrap"],
            "x4_error_after_seventeenth_bootstrap":
                rec["x4_error_after_seventeenth_bootstrap"],
            "x8_error_after_seventeenth_bootstrap":
                rec["x8_error_after_seventeenth_bootstrap"],
            "seventeenth_bootstrap_added_error":
                rec["seventeenth_bootstrap_added_error"],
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
            "tenth_increment_ratio_vs_ninth_increment":
                rec["tenth_bootstrap_added_error"]
                / rec["ninth_bootstrap_added_error"],
            "tenth_increment_fell_vs_ninth_increment":
                rec["tenth_bootstrap_added_error"]
                < rec["ninth_bootstrap_added_error"],
            "tenth_increment_grew_vs_ninth_increment":
                rec["tenth_bootstrap_added_error"]
                > rec["ninth_bootstrap_added_error"],
            "carried_error_share_of_tenth_total":
                rec["x4_error_before_tenth_bootstrap"]
                / rec["x4_error_after_tenth_bootstrap"],
            "eleventh_increment_ratio_vs_tenth_increment":
                rec["eleventh_bootstrap_added_error"]
                / rec["tenth_bootstrap_added_error"],
            "eleventh_increment_fell_vs_tenth_increment":
                rec["eleventh_bootstrap_added_error"]
                < rec["tenth_bootstrap_added_error"],
            "eleventh_increment_grew_vs_tenth_increment":
                rec["eleventh_bootstrap_added_error"]
                > rec["tenth_bootstrap_added_error"],
            "carried_error_share_of_eleventh_total":
                rec["x4_error_before_eleventh_bootstrap"]
                / rec["x4_error_after_eleventh_bootstrap"],
            "twelfth_increment_ratio_vs_eleventh_increment":
                rec["twelfth_bootstrap_added_error"]
                / rec["eleventh_bootstrap_added_error"],
            "twelfth_increment_fell_vs_eleventh_increment":
                rec["twelfth_bootstrap_added_error"]
                < rec["eleventh_bootstrap_added_error"],
            "twelfth_increment_grew_vs_eleventh_increment":
                rec["twelfth_bootstrap_added_error"]
                > rec["eleventh_bootstrap_added_error"],
            "carried_error_share_of_twelfth_total":
                rec["x4_error_before_twelfth_bootstrap"]
                / rec["x4_error_after_twelfth_bootstrap"],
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
            "delta26_tenth_increment":
                ROUND174_TENTH_INCREMENT_DELTA26[seed],
            "delta26_tenth_x4":
                ROUND174_TENTH_X4_DELTA26[seed],
            "tenth_increment_ratio_vs_delta26":
                rec["tenth_bootstrap_added_error"]
                / ROUND174_TENTH_INCREMENT_DELTA26[seed],
            "tenth_total_ratio_vs_delta26":
                rec["x4_error_after_tenth_bootstrap"]
                / ROUND174_TENTH_X4_DELTA26[seed],
            "tenth_increment_over_bootstrap2_own_noise":
                rec["tenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "delta26_twelfth_increment":
                ROUND176_TWELFTH_INCREMENT_DELTA26[seed],
            "delta26_twelfth_x4":
                ROUND176_TWELFTH_X4_DELTA26[seed],
            "twelfth_increment_ratio_vs_delta26":
                rec["twelfth_bootstrap_added_error"]
                / ROUND176_TWELFTH_INCREMENT_DELTA26[seed],
            "twelfth_total_ratio_vs_delta26":
                rec["x4_error_after_twelfth_bootstrap"]
                / ROUND176_TWELFTH_X4_DELTA26[seed],
            "delta26_fourteenth_increment":
                ROUND178_FOURTEENTH_INCREMENT_DELTA26[seed],
            "delta26_fourteenth_x4":
                ROUND178_FOURTEENTH_X4_DELTA26[seed],
            "fourteenth_increment_ratio_vs_delta26":
                rec["fourteenth_bootstrap_added_error"]
                / ROUND178_FOURTEENTH_INCREMENT_DELTA26[seed],
            "fourteenth_total_ratio_vs_delta26":
                rec["x4_error_after_fourteenth_bootstrap"]
                / ROUND178_FOURTEENTH_X4_DELTA26[seed],
            "delta26_fifteenth_increment":
                ROUND179_FIFTEENTH_INCREMENT_DELTA26[seed],
            "delta26_fifteenth_x4":
                ROUND179_FIFTEENTH_X4_DELTA26[seed],
            "fifteenth_increment_ratio_vs_delta26":
                rec["fifteenth_bootstrap_added_error"]
                / ROUND179_FIFTEENTH_INCREMENT_DELTA26[seed],
            "fifteenth_total_ratio_vs_delta26":
                rec["x4_error_after_fifteenth_bootstrap"]
                / ROUND179_FIFTEENTH_X4_DELTA26[seed],
            "twelfth_increment_over_bootstrap2_own_noise":
                rec["twelfth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "thirteenth_increment_ratio_vs_twelfth_increment":
                rec["thirteenth_bootstrap_added_error"]
                / rec["twelfth_bootstrap_added_error"],
            "thirteenth_increment_fell_vs_twelfth_increment":
                rec["thirteenth_bootstrap_added_error"]
                < rec["twelfth_bootstrap_added_error"],
            "thirteenth_increment_grew_vs_twelfth_increment":
                rec["thirteenth_bootstrap_added_error"]
                > rec["twelfth_bootstrap_added_error"],
            "carried_error_share_of_thirteenth_total":
                rec["x4_error_before_thirteenth_bootstrap"]
                / rec["x4_error_after_thirteenth_bootstrap"],
            "thirteenth_increment_over_bootstrap2_own_noise":
                rec["thirteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "fourteenth_increment_ratio_vs_thirteenth_increment":
                rec["fourteenth_bootstrap_added_error"]
                / rec["thirteenth_bootstrap_added_error"],
            "fourteenth_increment_fell_vs_thirteenth_increment":
                rec["fourteenth_bootstrap_added_error"]
                < rec["thirteenth_bootstrap_added_error"],
            "fourteenth_increment_grew_vs_thirteenth_increment":
                rec["fourteenth_bootstrap_added_error"]
                > rec["thirteenth_bootstrap_added_error"],
            "carried_error_share_of_fourteenth_total":
                rec["x4_error_before_fourteenth_bootstrap"]
                / rec["x4_error_after_fourteenth_bootstrap"],
            "fourteenth_increment_over_bootstrap2_own_noise":
                rec["fourteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "fifteenth_increment_ratio_vs_fourteenth_increment":
                rec["fifteenth_bootstrap_added_error"]
                / rec["fourteenth_bootstrap_added_error"],
            "fifteenth_increment_fell_vs_fourteenth_increment":
                rec["fifteenth_bootstrap_added_error"]
                < rec["fourteenth_bootstrap_added_error"],
            "fifteenth_increment_grew_vs_fourteenth_increment":
                rec["fifteenth_bootstrap_added_error"]
                > rec["fourteenth_bootstrap_added_error"],
            "carried_error_share_of_fifteenth_total":
                rec["x4_error_before_fifteenth_bootstrap"]
                / rec["x4_error_after_fifteenth_bootstrap"],
            "fifteenth_increment_over_bootstrap2_own_noise":
                rec["fifteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "sixteenth_increment_ratio_vs_fifteenth_increment":
                rec["sixteenth_bootstrap_added_error"]
                / rec["fifteenth_bootstrap_added_error"],
            "sixteenth_increment_fell_vs_fifteenth_increment":
                rec["sixteenth_bootstrap_added_error"]
                < rec["fifteenth_bootstrap_added_error"],
            "sixteenth_increment_grew_vs_fifteenth_increment":
                rec["sixteenth_bootstrap_added_error"]
                > rec["fifteenth_bootstrap_added_error"],
            "carried_error_share_of_sixteenth_total":
                rec["x4_error_before_sixteenth_bootstrap"]
                / rec["x4_error_after_sixteenth_bootstrap"],
            "sixteenth_increment_over_bootstrap2_own_noise":
                rec["sixteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "delta26_sixteenth_increment":
                ROUND180_SIXTEENTH_INCREMENT_DELTA26[seed],
            "delta26_sixteenth_x4":
                ROUND180_SIXTEENTH_X4_DELTA26[seed],
            "sixteenth_increment_ratio_vs_delta26":
                rec["sixteenth_bootstrap_added_error"]
                / ROUND180_SIXTEENTH_INCREMENT_DELTA26[seed],
            "sixteenth_total_ratio_vs_delta26":
                rec["x4_error_after_sixteenth_bootstrap"]
                / ROUND180_SIXTEENTH_X4_DELTA26[seed],
            "seventeenth_increment_ratio_vs_sixteenth_increment":
                rec["seventeenth_bootstrap_added_error"]
                / rec["sixteenth_bootstrap_added_error"],
            "seventeenth_increment_fell_vs_sixteenth_increment":
                rec["seventeenth_bootstrap_added_error"]
                < rec["sixteenth_bootstrap_added_error"],
            "seventeenth_increment_grew_vs_sixteenth_increment":
                rec["seventeenth_bootstrap_added_error"]
                > rec["sixteenth_bootstrap_added_error"],
            "carried_error_share_of_seventeenth_total":
                rec["x4_error_before_seventeenth_bootstrap"]
                / rec["x4_error_after_seventeenth_bootstrap"],
            "seventeenth_increment_over_bootstrap2_own_noise":
                rec["seventeenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "delta26_seventeenth_increment":
                ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151]
                if seed == 151 else None,
            "delta26_seventeenth_x4":
                ROUND180_SEVENTEENTH_X4_DELTA26[151]
                if seed == 151 else None,
            "seventeenth_increment_ratio_vs_delta26":
                (rec["seventeenth_bootstrap_added_error"]
                 / ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151]
                 if seed == 151 else None),
            "seventeenth_total_ratio_vs_delta26":
                (rec["x4_error_after_seventeenth_bootstrap"]
                 / ROUND180_SEVENTEENTH_X4_DELTA26[151]
                 if seed == 151 else None),
            "refreshes_remaining_at_fifteenth_pace":
                (USABLE - rec["x4_error_after_fifteenth_bootstrap"])
                / rec["fifteenth_bootstrap_added_error"],
            "refreshes_remaining_at_sixteenth_pace":
                (USABLE - rec["x4_error_after_sixteenth_bootstrap"])
                / rec["sixteenth_bootstrap_added_error"],
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_seventeenth_bootstrap"])
                / rec["seventeenth_bootstrap_added_error"],
        }

    twelfth_incrs = [seed_attempts[s]["twelfth_bootstrap_added_error"]
                   for s in SEEDS]
    eleventh_incrs = [seed_attempts[s]["eleventh_bootstrap_added_error"]
                    for s in SEEDS]
    twelfth_totals = [seed_attempts[s]["x4_error_after_twelfth_bootstrap"]
                    for s in SEEDS]
    eleventh_totals = [seed_attempts[s]["x4_error_after_eleventh_bootstrap"]
                     for s in SEEDS]
    twelfth_totals8 = [seed_attempts[s]["x8_error_after_twelfth_bootstrap"]
                     for s in SEEDS]
    twelfth_ratios = [seed_attempts[s][
        "twelfth_increment_ratio_vs_eleventh_increment"] for s in SEEDS]
    thirteenth_incrs = [seed_attempts[s]["thirteenth_bootstrap_added_error"]
                   for s in SEEDS]
    thirteenth_totals = [seed_attempts[s]["x4_error_after_thirteenth_bootstrap"]
                    for s in SEEDS]
    thirteenth_totals8 = [seed_attempts[s]["x8_error_after_thirteenth_bootstrap"]
                     for s in SEEDS]
    thirteenth_ratios = [seed_attempts[s][
        "thirteenth_increment_ratio_vs_twelfth_increment"] for s in SEEDS]
    fourteenth_incrs = [seed_attempts[s]["fourteenth_bootstrap_added_error"]
                   for s in SEEDS]
    fourteenth_totals = [seed_attempts[s]["x4_error_after_fourteenth_bootstrap"]
                    for s in SEEDS]
    fourteenth_totals8 = [seed_attempts[s]["x8_error_after_fourteenth_bootstrap"]
                     for s in SEEDS]
    fourteenth_ratios = [seed_attempts[s][
        "fourteenth_increment_ratio_vs_thirteenth_increment"] for s in SEEDS]
    fifteenth_incrs = [seed_attempts[s]["fifteenth_bootstrap_added_error"]
                   for s in SEEDS]
    fifteenth_totals = [seed_attempts[s]["x4_error_after_fifteenth_bootstrap"]
                    for s in SEEDS]
    fifteenth_totals8 = [seed_attempts[s]["x8_error_after_fifteenth_bootstrap"]
                     for s in SEEDS]
    fifteenth_ratios = [seed_attempts[s][
        "fifteenth_increment_ratio_vs_fourteenth_increment"] for s in SEEDS]
    fifteenth_d26_ratios = [seed_attempts[s][
        "fifteenth_increment_ratio_vs_delta26"] for s in SEEDS]
    second_incrs = [seed_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    eleventh_mean = sum(eleventh_incrs) / len(eleventh_incrs)
    eleventh_mean_total = sum(eleventh_totals) / len(eleventh_totals)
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
    twelfth_mean = sum(twelfth_incrs) / len(twelfth_incrs)
    twelfth_mean_total = sum(twelfth_totals) / len(twelfth_totals)
    thirteenth_mean = sum(thirteenth_incrs) / len(thirteenth_incrs)
    thirteenth_mean_total = sum(thirteenth_totals) / len(thirteenth_totals)
    fourteenth_mean = sum(fourteenth_incrs) / len(fourteenth_incrs)
    fourteenth_mean_total = sum(fourteenth_totals) / len(fourteenth_totals)
    fifteenth_mean = sum(fifteenth_incrs) / len(fifteenth_incrs)
    fifteenth_mean_total = sum(fifteenth_totals) / len(fifteenth_totals)
    d26_tenth_mean = sum(ROUND174_TENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_tenth_mean_total = sum(ROUND174_TENTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    d26_fourteenth_mean = sum(ROUND178_FOURTEENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_fourteenth_mean_total = sum(ROUND178_FOURTEENTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    d26_fifteenth_mean = sum(ROUND179_FIFTEENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_fifteenth_mean_total = sum(ROUND179_FIFTEENTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    d26_twelfth_mean = sum(ROUND176_TWELFTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_twelfth_mean_total = sum(ROUND176_TWELFTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    ratio_of_means_vs_d26 = fifteenth_mean / d26_fifteenth_mean
    ratio_vs_seed151 = fifteenth_mean / fifteenth_incrs[0]
    ratio_vs_fourteenth_mean = fifteenth_mean / fourteenth_mean
    three_seed_fifteenth_incrs = fifteenth_incrs[0:3]
    three_seed_fifteenth_mean = (
        sum(three_seed_fifteenth_incrs)
        / len(three_seed_fifteenth_incrs))
    settle_ratio = fifteenth_mean / three_seed_fifteenth_mean
    settle_diff = fifteenth_mean - three_seed_fifteenth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [fifteenth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / fifteenth_incrs[0]
    fresh_totals = [fifteenth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "fifteenth_increment_grew_vs_fourteenth_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "fifteenth_increment_grew_vs_fourteenth_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    fifteenth_pcts = [
        100 * (fifteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - fifteenth_mean_total) / fifteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    # Snapshot the fifteenth shared variables before the
    # sixteenth analysis block reassigns them (base
    # defect, verified by running the Round 199 demo:
    # its fifteenth dict carried sixteenth values in
    # these fields, e.g. four_seed_mean_over_three_seed
    # mean 1.35009 instead of 1.07848 and refreshes
    # remaining 16.96 instead of 13.70).
    f15_ratio_of_means_vs_d26 = ratio_of_means_vs_d26
    f15_ratio_vs_seed151 = ratio_vs_seed151
    f15_settle_ratio = settle_ratio
    f15_settle_diff = settle_diff
    f15_settle_within_5_percent = settle_within_5_percent
    f15_fresh_incrs = fresh_incrs
    f15_fresh_mean = fresh_mean
    f15_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    f15_fresh_totals = fresh_totals
    f15_fresh_mean_total = fresh_mean_total
    f15_grew_seeds = grew_seeds
    f15_grew_fresh = grew_fresh
    f15_fell_seeds = fell_seeds
    f15_fell_fresh = fell_fresh
    f15_mean_pace_budget = mean_pace_budget
    f15_fresh_mean_pace_budget = fresh_mean_pace_budget

    sixteenth_incrs = [seed_attempts[s]["sixteenth_bootstrap_added_error"]
                   for s in SEEDS]
    sixteenth_totals = [seed_attempts[s]["x4_error_after_sixteenth_bootstrap"]
                    for s in SEEDS]
    sixteenth_totals8 = [seed_attempts[s]["x8_error_after_sixteenth_bootstrap"]
                     for s in SEEDS]
    sixteenth_ratios = [seed_attempts[s][
        "sixteenth_increment_ratio_vs_fifteenth_increment"] for s in SEEDS]
    sixteenth_d26_ratios = [seed_attempts[s][
        "sixteenth_increment_ratio_vs_delta26"] for s in SEEDS]
    sixteenth_mean = sum(sixteenth_incrs) / len(sixteenth_incrs)
    sixteenth_mean_total = sum(sixteenth_totals) / len(sixteenth_totals)
    d26_sixteenth_mean = sum(ROUND180_SIXTEENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_sixteenth_mean_total = sum(ROUND180_SIXTEENTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    ratio_of_means_vs_d26 = sixteenth_mean / d26_sixteenth_mean
    ratio_vs_seed151 = sixteenth_mean / sixteenth_incrs[0]
    ratio_vs_fifteenth_mean = sixteenth_mean / fifteenth_mean
    three_seed_sixteenth_incrs = sixteenth_incrs[0:3]
    three_seed_sixteenth_mean = (
        sum(three_seed_sixteenth_incrs)
        / len(three_seed_sixteenth_incrs))
    settle_ratio = sixteenth_mean / three_seed_sixteenth_mean
    settle_diff = sixteenth_mean - three_seed_sixteenth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [sixteenth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / sixteenth_incrs[0]
    fresh_totals = [sixteenth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "sixteenth_increment_grew_vs_fifteenth_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "sixteenth_increment_grew_vs_fifteenth_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    sixteenth_pcts = [
        100 * (sixteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - sixteenth_mean_total) / sixteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    # Snapshot the sixteenth shared variables before the
    # seventeenth analysis block reassigns them (same
    # base defect class as the fifteenth snapshot above).
    s16_ratio_of_means_vs_d26 = ratio_of_means_vs_d26
    s16_ratio_vs_seed151 = ratio_vs_seed151
    s16_settle_ratio = settle_ratio
    s16_settle_diff = settle_diff
    s16_settle_within_5_percent = settle_within_5_percent
    s16_fresh_incrs = fresh_incrs
    s16_fresh_mean = fresh_mean
    s16_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    s16_fresh_totals = fresh_totals
    s16_fresh_mean_total = fresh_mean_total
    s16_grew_seeds = grew_seeds
    s16_grew_fresh = grew_fresh
    s16_fell_seeds = fell_seeds
    s16_fell_fresh = fell_fresh
    s16_mean_pace_budget = mean_pace_budget
    s16_fresh_mean_pace_budget = fresh_mean_pace_budget

    seventeenth_incrs = [seed_attempts[s]["seventeenth_bootstrap_added_error"]
                   for s in SEEDS]
    seventeenth_totals = [seed_attempts[s]["x4_error_after_seventeenth_bootstrap"]
                    for s in SEEDS]
    seventeenth_totals8 = [seed_attempts[s]["x8_error_after_seventeenth_bootstrap"]
                     for s in SEEDS]
    seventeenth_ratios = [seed_attempts[s][
        "seventeenth_increment_ratio_vs_sixteenth_increment"] for s in SEEDS]
    seventeenth_d26_ratios = [seed_attempts[s][
        "seventeenth_increment_ratio_vs_delta26"] for s in SEEDS]
    seventeenth_mean = sum(seventeenth_incrs) / len(seventeenth_incrs)
    seventeenth_mean_total = sum(seventeenth_totals) / len(seventeenth_totals)
    d26_seventeenth_seed151_increment = (
        ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151])
    d26_seventeenth_seed151_x4 = ROUND180_SEVENTEENTH_X4_DELTA26[151]
    ratio_of_means_vs_d26 = (
        seventeenth_mean / d26_seventeenth_seed151_increment)
    ratio_vs_seed151 = seventeenth_mean / seventeenth_incrs[0]
    ratio_vs_sixteenth_mean = seventeenth_mean / sixteenth_mean
    three_seed_seventeenth_incrs = seventeenth_incrs[0:3]
    three_seed_seventeenth_mean = (
        sum(three_seed_seventeenth_incrs)
        / len(three_seed_seventeenth_incrs))
    settle_ratio = seventeenth_mean / three_seed_seventeenth_mean
    settle_diff = seventeenth_mean - three_seed_seventeenth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [seventeenth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / seventeenth_incrs[0]
    fresh_totals = [seventeenth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SEEDS
                     if seed_attempts[s][
                         "seventeenth_increment_grew_vs_sixteenth_increment"])
    grew_fresh = sum(1 for s in (152, 153, 154)
                     if seed_attempts[s][
                         "seventeenth_increment_grew_vs_sixteenth_increment"])
    fell_seeds = len(SEEDS) - grew_seeds
    fell_fresh = 3 - grew_fresh
    seventeenth_pcts = [
        100 * (seventeenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - seventeenth_mean_total) / seventeenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)

    fifteenth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_min": min(fifteenth_incrs),
        "fifteenth_bootstrap_increment_max": max(fifteenth_incrs),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_increment_range":
            max(fifteenth_incrs) - min(fifteenth_incrs),
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fifteenth_totals)),
        "fifteenth_bootstrap_x4_min": min(fifteenth_totals),
        "fifteenth_bootstrap_x4_max": max(fifteenth_totals),
        "fifteenth_bootstrap_x4_mean": fifteenth_mean_total,
        "fifteenth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, fifteenth_totals8)),
        "fifteenth_bootstrap_x8_min": min(fifteenth_totals8),
        "fifteenth_bootstrap_x8_max": max(fifteenth_totals8),
        "fifteenth_bootstrap_x8_mean":
            sum(fifteenth_totals8) / len(fifteenth_totals8),
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fourteenth_totals)),
        "fourteenth_bootstrap_x4_mean": fourteenth_mean_total,
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, twelfth_totals)),
        "eleventh_bootstrap_increment_by_seed": dict(
            zip(SEEDS, eleventh_incrs)),
        "eleventh_bootstrap_increment_mean": eleventh_mean,
        "eleventh_bootstrap_x4_by_seed": dict(
            zip(SEEDS, eleventh_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "fifteenth_increment_ratio_vs_fourteenth_by_seed": dict(
            zip(SEEDS, fifteenth_ratios)),
        "fifteenth_increment_ratio_vs_fourteenth_min":
            min(fifteenth_ratios),
        "fifteenth_increment_ratio_vs_fourteenth_max":
            max(fifteenth_ratios),
        "fifteenth_increment_ratio_vs_fourteenth_mean":
            sum(fifteenth_ratios) / len(fifteenth_ratios),
        "fifteenth_increment_mean_over_fourteenth_increment_mean":
            ratio_vs_fourteenth_mean,
        "fifteenth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SEEDS, fifteenth_d26_ratios)),
        "fifteenth_increment_ratio_vs_delta26_min":
            min(fifteenth_d26_ratios),
        "fifteenth_increment_ratio_vs_delta26_max":
            max(fifteenth_d26_ratios),
        "fifteenth_increment_ratio_vs_delta26_mean":
            sum(fifteenth_d26_ratios) / len(fifteenth_d26_ratios),
        "fifteenth_increment_mean_over_delta26_fifteenth_mean":
            f15_ratio_of_means_vs_d26,
        "delta26_fifteenth_increment_by_seed": dict(
            (s, ROUND179_FIFTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_fifteenth_increment_mean": d26_fifteenth_mean,
        "delta26_fifteenth_x4_by_seed": dict(
            (s, ROUND179_FIFTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_fifteenth_x4_mean": d26_fifteenth_mean_total,
        "fifteenth_total_mean_over_delta26_fifteenth_total_mean":
            fifteenth_mean_total / d26_fifteenth_mean_total,
        "fifteenth_increment_mean_over_seed151_fifteenth_increment":
            f15_ratio_vs_seed151,
        "seed151_fifteenth_increment": fifteenth_incrs[0],
        "three_seed_fifteenth_increments": three_seed_fifteenth_incrs,
        "three_seed_fifteenth_increment_mean": three_seed_fifteenth_mean,
        "four_seed_mean_over_three_seed_mean": f15_settle_ratio,
        "four_seed_mean_minus_three_seed_mean": f15_settle_diff,
        "three_seed_mean_settles_within_5_percent": f15_settle_within_5_percent,
        "fresh_seed_fifteenth_increments": f15_fresh_incrs,
        "fresh_seed_fifteenth_increment_mean": f15_fresh_mean,
        "fresh_seed_fifteenth_mean_over_seed151_fifteenth_increment":
            f15_fresh_ratio_vs_seed151,
        "fresh_seed_fifteenth_totals": f15_fresh_totals,
        "fresh_seed_fifteenth_total_mean": f15_fresh_mean_total,
        "fifteenth_increment_grew_vs_fourteenth_on_seeds": f15_grew_seeds,
        "fifteenth_increment_grew_vs_fourteenth_on_fresh_seeds": f15_grew_fresh,
        "fifteenth_increment_fell_vs_fourteenth_on_seeds": f15_fell_seeds,
        "fifteenth_increment_fell_vs_fourteenth_on_fresh_seeds": f15_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in fifteenth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in fifteenth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in fifteenth_totals),
        "worst_usable_margin": USABLE - max(fifteenth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in fifteenth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in fifteenth_totals8),
        "worst_x8_over_relative_bar":
            max(fifteenth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_fifteenth_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": f15_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            15 + f15_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            f15_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            15 + f15_fresh_mean_pace_budget,
        "round197_budget_mean_refreshes":
            ROUND197_REFRESHES_AT_FOURTEENTH_PACE_MEAN,
        "carried_error_share_of_fifteenth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_fifteenth_total"]
                for s in SEEDS])),
        "fifteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "fifteenth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed154_fifteenth_provenance": (
            "seed 154 is the only seed measured fresh this "
            "round (staged record e9_seed154, full chain "
            "re-run from the control through the fifteenth "
            "bootstrap); seeds 151-153 are the Round 197 A2 "
            "fifteenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 197 A2 "
            "constants with drift 0.0); every seed is gated "
            "on its Round 184 second-multiseed, Round 185 "
            "third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed and Round 197 "
            "fourteenth staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the fifteenth bootstrap on the "
            "fourteenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(fifteenth_incrs) > 0:
        fifteenth_multiseed[
            "fifteenth_bootstrap_increment_max_over_min"] = (
            max(fifteenth_incrs) / min(fifteenth_incrs))

    sixteenth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_min": min(sixteenth_incrs),
        "sixteenth_bootstrap_increment_max": max(sixteenth_incrs),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_increment_range":
            max(sixteenth_incrs) - min(sixteenth_incrs),
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, sixteenth_totals)),
        "sixteenth_bootstrap_x4_min": min(sixteenth_totals),
        "sixteenth_bootstrap_x4_max": max(sixteenth_totals),
        "sixteenth_bootstrap_x4_mean": sixteenth_mean_total,
        "sixteenth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, sixteenth_totals8)),
        "sixteenth_bootstrap_x8_min": min(sixteenth_totals8),
        "sixteenth_bootstrap_x8_max": max(sixteenth_totals8),
        "sixteenth_bootstrap_x8_mean":
            sum(sixteenth_totals8) / len(sixteenth_totals8),
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fifteenth_totals)),
        "fifteenth_bootstrap_x4_mean": fifteenth_mean_total,
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fourteenth_totals)),
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, twelfth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "sixteenth_increment_ratio_vs_fifteenth_by_seed": dict(
            zip(SEEDS, sixteenth_ratios)),
        "sixteenth_increment_ratio_vs_fifteenth_min":
            min(sixteenth_ratios),
        "sixteenth_increment_ratio_vs_fifteenth_max":
            max(sixteenth_ratios),
        "sixteenth_increment_ratio_vs_fifteenth_mean":
            sum(sixteenth_ratios) / len(sixteenth_ratios),
        "sixteenth_increment_mean_over_fifteenth_increment_mean":
            ratio_vs_fifteenth_mean,
        "sixteenth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SEEDS, sixteenth_d26_ratios)),
        "sixteenth_increment_ratio_vs_delta26_min":
            min(sixteenth_d26_ratios),
        "sixteenth_increment_ratio_vs_delta26_max":
            max(sixteenth_d26_ratios),
        "sixteenth_increment_ratio_vs_delta26_mean":
            sum(sixteenth_d26_ratios) / len(sixteenth_d26_ratios),
        "sixteenth_increment_mean_over_delta26_sixteenth_mean":
            s16_ratio_of_means_vs_d26,
        "delta26_sixteenth_increment_by_seed": dict(
            (s, ROUND180_SIXTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_sixteenth_increment_mean": d26_sixteenth_mean,
        "delta26_sixteenth_x4_by_seed": dict(
            (s, ROUND180_SIXTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_sixteenth_x4_mean": d26_sixteenth_mean_total,
        "sixteenth_total_mean_over_delta26_sixteenth_total_mean":
            sixteenth_mean_total / d26_sixteenth_mean_total,
        "sixteenth_increment_mean_over_seed151_sixteenth_increment":
            s16_ratio_vs_seed151,
        "seed151_sixteenth_increment": sixteenth_incrs[0],
        "three_seed_sixteenth_increments": three_seed_sixteenth_incrs,
        "three_seed_sixteenth_increment_mean": three_seed_sixteenth_mean,
        "four_seed_mean_over_three_seed_mean": s16_settle_ratio,
        "four_seed_mean_minus_three_seed_mean": s16_settle_diff,
        "three_seed_mean_settles_within_5_percent": s16_settle_within_5_percent,
        "fresh_seed_sixteenth_increments": s16_fresh_incrs,
        "fresh_seed_sixteenth_increment_mean": s16_fresh_mean,
        "fresh_seed_sixteenth_mean_over_seed151_sixteenth_increment":
            s16_fresh_ratio_vs_seed151,
        "fresh_seed_sixteenth_totals": s16_fresh_totals,
        "fresh_seed_sixteenth_total_mean": s16_fresh_mean_total,
        "sixteenth_increment_grew_vs_fifteenth_on_seeds": s16_grew_seeds,
        "sixteenth_increment_grew_vs_fifteenth_on_fresh_seeds": s16_grew_fresh,
        "sixteenth_increment_fell_vs_fifteenth_on_seeds": s16_fell_seeds,
        "sixteenth_increment_fell_vs_fifteenth_on_fresh_seeds": s16_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in sixteenth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in sixteenth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in sixteenth_totals),
        "worst_usable_margin": USABLE - max(sixteenth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in sixteenth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in sixteenth_totals8),
        "worst_x8_over_relative_bar":
            max(sixteenth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_sixteenth_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": s16_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            16 + s16_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            s16_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            16 + s16_fresh_mean_pace_budget,
        "round198_budget_mean_refreshes":
            ROUND198_REFRESHES_AT_FIFTEENTH_PACE_MEAN,
        "carried_error_share_of_sixteenth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_sixteenth_total"]
                for s in SEEDS])),
        "sixteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "sixteenth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed154_sixteenth_provenance": (
            "seed 154 is the only seed measured fresh this "
            "round (staged record e9_seed154, full chain "
            "re-run from the control through the sixteenth "
            "bootstrap); seeds 151-153 are the Round 198 A2 "
            "sixteenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 198 A2 "
            "constants with drift 0.0); every seed is gated "
            "on its Round 184 second-multiseed, Round 185 "
            "third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 197 "
            "fourteenth and Round 198 A1 fifteenth "
            "staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the sixteenth bootstrap on the "
            "fifteenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(sixteenth_incrs) > 0:
        sixteenth_multiseed[
            "sixteenth_bootstrap_increment_max_over_min"] = (
            max(sixteenth_incrs) / min(sixteenth_incrs))

    seventeenth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seed_attempts,
        "seventeenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, seventeenth_incrs)),
        "seventeenth_bootstrap_increment_min": min(seventeenth_incrs),
        "seventeenth_bootstrap_increment_max": max(seventeenth_incrs),
        "seventeenth_bootstrap_increment_mean": seventeenth_mean,
        "seventeenth_bootstrap_increment_range":
            max(seventeenth_incrs) - min(seventeenth_incrs),
        "seventeenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, seventeenth_totals)),
        "seventeenth_bootstrap_x4_min": min(seventeenth_totals),
        "seventeenth_bootstrap_x4_max": max(seventeenth_totals),
        "seventeenth_bootstrap_x4_mean": seventeenth_mean_total,
        "seventeenth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, seventeenth_totals8)),
        "seventeenth_bootstrap_x8_min": min(seventeenth_totals8),
        "seventeenth_bootstrap_x8_max": max(seventeenth_totals8),
        "seventeenth_bootstrap_x8_mean":
            sum(seventeenth_totals8) / len(seventeenth_totals8),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, sixteenth_totals)),
        "sixteenth_bootstrap_x4_mean": sixteenth_mean_total,
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fifteenth_totals)),
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fourteenth_totals)),
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, twelfth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SEEDS, second_incrs)),
        "seventeenth_increment_ratio_vs_sixteenth_by_seed": dict(
            zip(SEEDS, seventeenth_ratios)),
        "seventeenth_increment_ratio_vs_sixteenth_min":
            min(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_max":
            max(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_mean":
            sum(seventeenth_ratios) / len(seventeenth_ratios),
        "seventeenth_increment_mean_over_sixteenth_increment_mean":
            ratio_vs_sixteenth_mean,
        "seventeenth_increment_ratio_vs_delta26_by_seed": {
            151: seventeenth_d26_ratios[0]},
        "seventeenth_increment_ratio_vs_delta26_seed151":
            seventeenth_d26_ratios[0],
        "seventeenth_increment_mean_over_delta26_seventeenth_point":
            ratio_of_means_vs_d26,
        "delta26_seventeenth_increment_by_seed": {
            151: ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151]},
        "delta26_seventeenth_increment_seed151":
            ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151],
        "delta26_seventeenth_x4_by_seed": {
            151: ROUND180_SEVENTEENTH_X4_DELTA26[151]},
        "delta26_seventeenth_x4_seed151":
            ROUND180_SEVENTEENTH_X4_DELTA26[151],
        "seventeenth_total_mean_over_delta26_seventeenth_total_point":
            seventeenth_mean_total / d26_seventeenth_seed151_x4,
        "seventeenth_increment_mean_over_seed151_seventeenth_increment":
            ratio_vs_seed151,
        "seed151_seventeenth_increment": seventeenth_incrs[0],
        "three_seed_seventeenth_increments": three_seed_seventeenth_incrs,
        "three_seed_seventeenth_increment_mean": three_seed_seventeenth_mean,
        "four_seed_mean_over_three_seed_mean": settle_ratio,
        "four_seed_mean_minus_three_seed_mean": settle_diff,
        "three_seed_mean_settles_within_5_percent": settle_within_5_percent,
        "fresh_seed_seventeenth_increments": fresh_incrs,
        "fresh_seed_seventeenth_increment_mean": fresh_mean,
        "fresh_seed_seventeenth_mean_over_seed151_seventeenth_increment":
            fresh_ratio_vs_seed151,
        "fresh_seed_seventeenth_totals": fresh_totals,
        "fresh_seed_seventeenth_total_mean": fresh_mean_total,
        "seventeenth_increment_grew_vs_sixteenth_on_seeds": grew_seeds,
        "seventeenth_increment_grew_vs_sixteenth_on_fresh_seeds": grew_fresh,
        "seventeenth_increment_fell_vs_sixteenth_on_seeds": fell_seeds,
        "seventeenth_increment_fell_vs_sixteenth_on_fresh_seeds": fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in seventeenth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in seventeenth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in seventeenth_totals),
        "worst_usable_margin": USABLE - max(seventeenth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in seventeenth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in seventeenth_totals8),
        "worst_x8_over_relative_bar":
            max(seventeenth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "refreshes_remaining_at_measured_pace"]
                for s in SEEDS])),
        "refreshes_remaining_at_mean_pace": mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            17 + mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            17 + fresh_mean_pace_budget,
        "round199_budget_mean_refreshes":
            ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN,
        "carried_error_share_of_seventeenth_total_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "carried_error_share_of_seventeenth_total"]
                for s in SEEDS])),
        "seventeenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SEEDS, [seed_attempts[s][
                "seventeenth_increment_over_bootstrap2_own_noise"]
                for s in SEEDS])),
        "seed154_seventeenth_provenance": (
            "seed 154 is the only seed measured fresh this "
            "round (staged record e9_seed154, full chain "
            "re-run from the control through the seventeenth "
            "bootstrap); seeds 151-153 are the Round 199 A2 "
            "seventeenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 199 A2 "
            "constants with drift 0.0); every seed is gated "
            "on its Round 184 second-multiseed, Round 185 "
            "third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 197 "
            "fourteenth, Round 198 A1 fifteenth and Round "
            "199 A1 sixteenth staged values first"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the seventeenth bootstrap on the "
            "sixteenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(seventeenth_incrs) > 0:
        seventeenth_multiseed[
            "seventeenth_bootstrap_increment_max_over_min"] = (
            max(seventeenth_incrs) / min(seventeenth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seed_attempts[seed]
        verdicts["seventeenth_seed%d_seventeenth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_seventeenth_bootstrap"],
                      X4_MAX))
        verdicts["seventeenth_seed%d_seventeenth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_seventeenth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "seventeenth_seed%d_seventeenth_bootstrap_x8" % seed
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
    # All sixteen chained steps of every seed are verified
    # by measurement against the staged errors, and
    # the recomputed check is cross-checked against
    # the per-seed chain-advance record the staged
    # driver recorded at build time. A failure here
    # refuses to report the seventeenth numbers: a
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
            "seventeenth multiseed chain-advance check FAILED on "
            "at least one seed: %r; a chained step did not "
            "take the previous bootstrap's output as its "
            "input, do not trust the seventeenth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: Round 199 A2's three-seed
    # seventeenth mean (+0.00032808) is the claim under
    # test. It settles only if the four-seed mean, with
    # seed 154 measured, stays near it; the multi-seed
    # mean is the number an eighteenth bootstrap must be
    # budgeted against. Growth and fall counts come
    # from direct increment comparison, not from
    # ratios: a ratio against a negative increment is
    # meaningless as a percent.
    if settle_within_5_percent:
        settle_claim = (
            "the three-seed mean +0.00032808 SETTLES: the "
            "four-seed mean sits within 5 percent of it")
        settle_claim_short = "settles"
    else:
        settle_claim = (
            "the three-seed mean +0.00032808 does NOT settle: "
            "the four-seed mean sits outside 5 percent of it")
        settle_claim_short = "does not settle"
    if settle_within_5_percent:
        honest_reading = (
            "the honest reading is that the three-seed mean "
            "settles: seed 154's seventeenth increment lands "
            "close enough to the three-seed mean that the "
            "four-seed mean (ratio %.2f vs the three-seed "
            "mean) is the number to budget against, not any "
            "single seed's point."
            % settle_ratio)
    else:
        honest_reading = (
            "the honest reading is that the three-seed mean "
            "does NOT settle: seed 154's seventeenth increment "
            "moves the four-seed mean to %.2fx the three-seed "
            "mean, so the three-seed mean was partly seed "
            "luck and the four-seed mean is the number to "
            "budget against, not the +0.00032808 point."
            % settle_ratio)
    worst_seventeenth_seed = SEEDS[seventeenth_totals.index(
        max(seventeenth_totals))]
    spread_verdict = {
        "three_seed_seventeenth_increment_mean":
            three_seed_seventeenth_mean,
        "four_seed_seventeenth_increment_mean": seventeenth_mean,
        "four_seed_mean_over_three_seed_mean": settle_ratio,
        "four_seed_mean_minus_three_seed_mean": settle_diff,
        "three_seed_mean_settles_within_5_percent":
            settle_within_5_percent,
        "seed151_seventeenth_increment": seventeenth_incrs[0],
        "seed151_seventeenth_increment_ratio_vs_sixteenth":
            seventeenth_ratios[0],
        "fresh_seed_seventeenth_increments": fresh_incrs,
        "fresh_seed_seventeenth_ratios_vs_sixteenth":
            [seventeenth_ratios[3]],
        "seventeenth_increment_grew_on_seeds": grew_seeds,
        "seventeenth_increment_fell_on_seeds": fell_seeds,
        "seventeenth_increment_grew_on_fresh_seeds": grew_fresh,
        "seventeenth_increment_fell_on_fresh_seeds": fell_fresh,
        "verdict": (
            "%s - the multi-seed seventeenth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and "
            "the seventeenth totals %.4g to %.4g (mean %.4g); "
            "seed 151 %s %.1f percent (ratio %.2f), seed "
            "152 %s %.1f percent (ratio %.2f), seed 153 "
            "%s %.1f percent (ratio %.2f), and seed 154 "
            "%s %.1f percent (ratio %.2f). The ratio of "
            "the means vs the DELTA 2**26 seventeenth-increment "
            "point is %.2f (mean DELTA 2**27 increment "
            "+%.4g vs DELTA 2**26 seventeenth increment "
            "+%.4g), so the seventeenth increment is %s %.1f "
            "percent vs DELTA 2**26 on the multi-seed "
            "mean, inside a %.4g spread. The four-seed "
            "mean sits %.2fx the seed-151 seventeenth increment "
            "(+%.4g vs +%.4g), and the fresh-seed mean "
            "+%.4g sits %.2fx seed 151. The seventeenth increment "
            "sits %.2fx the settled sixteenth mean on the ratio "
            "of the means (+%.4g vs +%.4g), and the mean of "
            "the per-seed ratios vs the sixteenth increment is "
            "%.2f. %s %d of 4 seventeenth "
            "totals cross the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and all four meet the "
            "relative bar on x^4 and x^8."
            % (settle_claim,
               min(seventeenth_incrs), max(seventeenth_incrs),
               max(seventeenth_incrs) - min(seventeenth_incrs),
               seventeenth_mean,
               min(seventeenth_totals), max(seventeenth_totals),
               seventeenth_mean_total,
               "fell" if seventeenth_incrs[0] < sixteenth_incrs[0]
               else "grew",
               abs(seventeenth_pcts[0]),
               seventeenth_ratios[0],
               "fell" if seventeenth_incrs[1] < sixteenth_incrs[1]
               else "grew",
               abs(seventeenth_pcts[1]),
               seventeenth_ratios[1],
               "fell" if seventeenth_incrs[2] < sixteenth_incrs[2]
               else "grew",
               abs(seventeenth_pcts[2]),
               seventeenth_ratios[2],
               "fell" if seventeenth_incrs[3] < sixteenth_incrs[3]
               else "grew",
               abs(seventeenth_pcts[3]),
               seventeenth_ratios[3],
               ratio_of_means_vs_d26,
               seventeenth_mean,
               d26_seventeenth_seed151_increment,
               "UP" if ratio_of_means_vs_d26 > 1.0 else "DOWN",
               100 * abs(ratio_of_means_vs_d26 - 1),
               max(seventeenth_incrs) - min(seventeenth_incrs),
               ratio_vs_seed151,
               seventeenth_mean,
               seventeenth_incrs[0],
               fresh_mean,
               fresh_ratio_vs_seed151,
               ratio_vs_sixteenth_mean,
               seventeenth_mean,
               sixteenth_mean,
               sum(seventeenth_ratios) / len(seventeenth_ratios),
               honest_reading,
               sum(1 for v in seventeenth_totals if v >= USABLE),
               max(seventeenth_totals),
               USABLE - max(seventeenth_totals))),
    }

    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the one fresh seed, 154, for comparison with
    # the seed-151 point Round 198 A2 reported.
    fresh_only = {
        "fresh_seed_seventeenth_increments": fresh_incrs,
        "fresh_seed_seventeenth_totals": fresh_totals,
        "fresh_seed_seventeenth_mean": fresh_mean,
        "fresh_seed_seventeenth_worst_total": max(fresh_totals),
        "fresh_seed_seventeenth_mean_ratio_vs_seed151":
            fresh_ratio_vs_seed151,
        "eighteenth_budget_mean": fresh_mean,
        "eighteenth_budget_high": max(fresh_incrs),
        "eighteenth_budget_worst_total": max(fresh_totals),
    }

    next_lever = {
        "lever": (
            "an eighteenth-bootstrap probe on the DELTA 2**27 "
            "chained path, budgeted on the settled "
            "seventeenth-increment mean, on the worst-total "
            "and longest-budget seeds"),
        "why": (
            "the spread settles the seventeenth increment at "
            "mean +%.4g (range %.4g to %.4g) with the "
            "three-seed mean %s (four-seed mean %.2fx the "
            "three-seed mean, ratio of the means vs the DELTA "
            "2**26 seventeenth point %.2f) - so the next probe is an eighteenth "
            "bootstrap starting from the seventeenth output "
            "(worst total %.4g), with its increment expected "
            "near the settled seventeenth mean rather than "
            "near seed 151's +%.4g, and an eighteenth total near "
            "%.4g to %.4g, still below the 0.01 bar. The "
            "budget at the mean pace is %.1f refreshes "
            "(crossing projected near the %s bootstrap, "
            "against Round 199 A1's %.1f on "
            "the sixteenth mean pace - but the per-seed range is "
            "%.1f to %.1f, so run the eighteenth bootstrap "
            "on seed %d (worst seventeenth total, shortest "
            "budget) and seed %d (longest budget) and "
            "let the spread, not one seed, set the pace. "
            "Round 200 is the last round before the pause, "
            "so this probe runs as the sibling Round 200 A2 "
            "track and no further round follows it"
            % (seventeenth_mean,
               min(seventeenth_incrs), max(seventeenth_incrs),
               "settled" if settle_within_5_percent else "NOT settled",
               settle_ratio,
               ratio_of_means_vs_d26,
               max(seventeenth_totals),
               seventeenth_incrs[0],
               max(seventeenth_totals) + seventeenth_mean,
               max(seventeenth_totals) + max(seventeenth_incrs),
               mean_pace_budget,
               _ordinal(round(17 + mean_pace_budget)),
               ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN,
               min(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               max(seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS),
               worst_seventeenth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))])),
        "checks_that_must_hold": [
            "the eighteenth bootstrap starts from the seventeenth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the eighteenth bootstrap is run on at least two "
            "seeds, since the seventeenth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst seventeenth total) "
            "and seed %d (longest budget) are the "
            "informative pair"
            % (max(seventeenth_incrs) - min(seventeenth_incrs),
               worst_seventeenth_seed,
               SEEDS[[seed_attempts[s][
                   "refreshes_remaining_at_measured_pace"]
                   for s in SEEDS].index(max(
                       seed_attempts[s][
                           "refreshes_remaining_at_measured_pace"]
                       for s in SEEDS))]),
            "the eighteenth increment is compared against the "
            "settled seventeenth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (seventeenth_mean, seventeenth_incrs[0]),
        ],
        "caveat": (
            "the worst seventeenth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the sixteenth total, so the eighteenth-"
            "bootstrap budget must carry the worst "
            "total, not the mean; x^8 (worst %.4g, "
            "%.1f%% of its relative bar) is the channel "
            "to watch, and the own-noise decomposition "
            "is still single-seed (seed 151 only), so a "
            "multi-seed decomposition would settle the "
            "interaction term before the floor is trusted"
            % (max(seventeenth_totals),
               worst_seventeenth_seed,
               100 * seed_attempts[worst_seventeenth_seed][
                   "carried_error_share_of_seventeenth_total"],
               max(seventeenth_totals8),
               100 * max(seventeenth_totals8)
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
                  "seventh", "eighth", "ninth", "tenth",
                  "eleventh", "twelfth", "thirteenth",
                  "fourteenth", "fifteenth", "sixteenth",
                  "seventeenth"):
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
    for _name in ("seventeenth", "sixteenth", "fifteenth", "fourteenth", "thirteenth", "twelfth", "eleventh", "tenth", "ninth", "eighth", "seventh", "sixth"):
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
        "Multi-seed spread of the DELTA 2**27 seventeenth "
        "increment, seeds 151-154: the seventeenth increment "
        "spans %.4g to %.4g (range %.4g, mean +%.4g) "
        "and the seventeenth totals %.4g to %.4g (mean "
        "%.4g) - seed 151 %s %.1f percent (ratio %.2f), "
        "seed 152 %s %.1f percent (ratio %.2f), seed "
        "153 %s %.1f percent (ratio %.2f), and seed 154 "
        "%s %.1f percent (ratio %.2f), so the three-seed "
        "mean +0.00032808 %s: the ratio of the means "
        "vs the DELTA 2**26 seventeenth-increment point is "
        "%.2f, %s %.1f percent, the increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "three-seed mean %s. The four-seed mean sits "
        "%.2fx the seed-151 point (+%.4g vs +%.4g). %d "
        "of 4 seventeenth totals cross the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and all four meet "
        "the relative bar on x^4 and x^8. The "
        "chain-advance check passed on all sixteen chained "
        "steps of every seed (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. %s "
        "The Round 199 A2 seventeenth reference held exactly: the "
        "seeds 151-153 seventeenth records match the Round 199 A2 "
        "seventeenth staged record on every value with drift "
        "0.0, within the %g "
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
        "%.3g), and every seed's ninth bootstrap matches "
        "its Round 191 ninth-multiseed staged value "
        "(max abs delta %.3g), and every seed's tenth "
        "bootstrap matches its Round 192 tenth-multiseed "
        "staged value (max abs delta %.3g), and every "
        "seed's eleventh bootstrap matches its Round 193 "
        "eleventh-multiseed staged value (max abs delta "
        "%.3g), and every seed's twelfth bootstrap matches "
        "its Round 195 A1 twelfth-multiseed staged value "
        "(max abs delta %.3g), and every seed's thirteenth "
        "bootstrap matches its Round 196 A1 "
        "thirteenth-multiseed staged value (max abs delta "
        "%.3g), and every seed's fourteenth "
        "bootstrap matches its Round 197 "
        "fourteenth staged value (max abs delta "
        "%.3g), and every seed's fifteenth "
        "bootstrap matches its Round 198 A1 "
        "fifteenth-multiseed staged value (max abs delta "
        "%.3g), and every seed's sixteenth "
        "bootstrap matches its Round 199 A1 "
        "sixteenth-multiseed staged value (max abs delta "
        "%.3g). Budget at the mean "
        "pace: %.1f refreshes remain, crossing projected "
        "near the %s bootstrap, against Round 199 A1's %.1f "
        "on the sixteenth mean pace. Next lever: %s."
        % (min(seventeenth_incrs), max(seventeenth_incrs),
           max(seventeenth_incrs) - min(seventeenth_incrs),
           seventeenth_mean,
           min(seventeenth_totals), max(seventeenth_totals),
           seventeenth_mean_total,
           "fell" if seventeenth_incrs[0] < sixteenth_incrs[0]
           else "grew",
           abs(seventeenth_pcts[0]),
           seventeenth_ratios[0],
           "fell" if seventeenth_incrs[1] < sixteenth_incrs[1]
           else "grew",
           abs(seventeenth_pcts[1]),
           seventeenth_ratios[1],
           "fell" if seventeenth_incrs[2] < sixteenth_incrs[2]
           else "grew",
           abs(seventeenth_pcts[2]),
           seventeenth_ratios[2],
           "fell" if seventeenth_incrs[3] < sixteenth_incrs[3]
           else "grew",
           abs(seventeenth_pcts[3]),
           seventeenth_ratios[3],
           settle_claim_short,
           ratio_of_means_vs_d26,
           "up" if ratio_of_means_vs_d26 > 1.0 else "down",
           100 * abs(ratio_of_means_vs_d26 - 1),
           "grew" if seventeenth_mean > sixteenth_mean else "fell",
           settle_claim_short,
           ratio_vs_seed151,
           seventeenth_mean,
           seventeenth_incrs[0],
           sum(1 for v in seventeenth_totals if v >= USABLE),
           max(seventeenth_totals), USABLE - max(seventeenth_totals),
           chain_max_diff,
           mis_chain_sentence,
           FLOAT_TOLERANCE,
           seventeenth_reference_max_abs_delta,
           second_gate_max_delta,
           third_gate_max_delta,
           fourth_gate_max_delta,
           fifth_gate_max_delta,
           sixth_gate_max_delta,
           seventh_gate_max_delta,
           eighth_gate_max_delta,
           ninth_gate_max_delta,
           tenth_gate_max_delta,
           eleventh_gate_max_delta,
           twelfth_gate_max_delta,
           thirteenth_gate_max_delta,
           fourteenth_gate_max_delta,
           fifteenth_gate_max_delta,
           sixteenth_gate_max_delta,
           mean_pace_budget,
           _ordinal(round(17 + mean_pace_budget)),
           ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN,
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
        "round199_seventeenth_delta27_reference": {
            "seventeenth_bootstrap_increment_by_seed":
                dict(ROUND199_SEVENTEENTH_INCREMENT_DELTA27),
            "seventeenth_bootstrap_x4_by_seed":
                dict(ROUND199_SEVENTEENTH_X4_DELTA27),
            "seventeenth_bootstrap_x8_by_seed":
                dict(ROUND199_SEVENTEENTH_X8_DELTA27),
            "three_seed_increment_mean": three_seed_seventeenth_mean,
        },
        "round199_sixteenth_delta27_reference": {
            "sixteenth_bootstrap_increment_by_seed":
                dict(ROUND199_SIXTEENTH_INCREMENT_DELTA27),
            "sixteenth_bootstrap_x4_by_seed":
                dict(ROUND199_SIXTEENTH_X4_DELTA27),
            "sixteenth_bootstrap_x8_by_seed":
                dict(ROUND199_SIXTEENTH_X8_DELTA27),
            "sixteenth_increment_mean": sixteenth_mean,
            "sixteenth_x4_mean": sixteenth_mean_total,
        },
        "round197_fourteenth_delta27_reference": {
            "fourteenth_bootstrap_increment_by_seed":
                dict(ROUND197_FOURTEENTH_INCREMENT_DELTA27),
            "fourteenth_bootstrap_x4_by_seed":
                dict(ROUND197_FOURTEENTH_X4_DELTA27),
            "fourteenth_bootstrap_x8_by_seed":
                dict(ROUND197_FOURTEENTH_X8_DELTA27),
            "fourteenth_increment_mean": fourteenth_mean,
            "fourteenth_x4_mean": fourteenth_mean_total,
        },
        "round195_twelfth_delta27_reference": {
            "twelfth_bootstrap_increment_by_seed":
                dict(ROUND195_TWELFTH_INCREMENT_DELTA27),
            "twelfth_bootstrap_x4_by_seed":
                dict(ROUND195_TWELFTH_X4_DELTA27),
            "twelfth_bootstrap_x8_by_seed":
                dict(ROUND195_TWELFTH_X8_DELTA27),
            "twelfth_increment_mean": twelfth_mean,
            "twelfth_x4_mean": twelfth_mean_total,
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
        "round192_tenth_delta27_reference": {
            "tenth_bootstrap_increment_by_seed":
                dict(ROUND192_TENTH_INCREMENT_DELTA27),
            "tenth_bootstrap_x4_by_seed":
                dict(ROUND192_TENTH_X4_DELTA27),
            "tenth_bootstrap_x8_by_seed":
                dict(ROUND192_TENTH_X8_DELTA27),
            "tenth_increment_mean": sum(
                ROUND192_TENTH_INCREMENT_DELTA27[s] for s in SEEDS)
            / len(SEEDS),
            "tenth_x4_mean": sum(
                ROUND192_TENTH_X4_DELTA27[s] for s in SEEDS)
            / len(SEEDS),
        },
        "round180_sixteenth_delta26_reference": {
            "sixteenth_bootstrap_increment_by_seed":
                dict(ROUND180_SIXTEENTH_INCREMENT_DELTA26),
            "sixteenth_bootstrap_x4_by_seed":
                dict(ROUND180_SIXTEENTH_X4_DELTA26),
            "sixteenth_bootstrap_x8_by_seed":
                dict(ROUND180_SIXTEENTH_X8_DELTA26),
            "sixteenth_increment_mean": d26_sixteenth_mean,
            "sixteenth_x4_mean": d26_sixteenth_mean_total,
        },
        "round180_seventeenth_delta26_reference": {
            "seventeenth_bootstrap_increment_by_seed":
                dict(ROUND180_SEVENTEENTH_INCREMENT_DELTA26),
            "seventeenth_bootstrap_x4_by_seed":
                dict(ROUND180_SEVENTEENTH_X4_DELTA26),
            "seventeenth_bootstrap_x8_by_seed":
                dict(ROUND180_SEVENTEENTH_X8_DELTA26),
            "seventeenth_increment_seed151":
                ROUND180_SEVENTEENTH_INCREMENT_DELTA26[151],
            "seventeenth_x4_seed151":
                ROUND180_SEVENTEENTH_X4_DELTA26[151],
        },
        "round179_fifteenth_delta26_reference": {
            "fifteenth_bootstrap_increment_by_seed":
                dict(ROUND179_FIFTEENTH_INCREMENT_DELTA26),
            "fifteenth_bootstrap_x4_by_seed":
                dict(ROUND179_FIFTEENTH_X4_DELTA26),
            "fifteenth_bootstrap_x8_by_seed":
                dict(ROUND179_FIFTEENTH_X8_DELTA26),
            "fifteenth_increment_mean": d26_fifteenth_mean,
            "fifteenth_x4_mean": d26_fifteenth_mean_total,
        },
        "round178_fourteenth_delta26_reference": {
            "fourteenth_bootstrap_increment_by_seed":
                dict(ROUND178_FOURTEENTH_INCREMENT_DELTA26),
            "fourteenth_bootstrap_x4_by_seed":
                dict(ROUND178_FOURTEENTH_X4_DELTA26),
            "fourteenth_bootstrap_x8_by_seed":
                dict(ROUND178_FOURTEENTH_X8_DELTA26),
            "fourteenth_increment_mean": d26_fourteenth_mean,
            "fourteenth_x4_mean": d26_fourteenth_mean_total,
        },
        "round176_twelfth_delta26_reference": {
            "twelfth_bootstrap_increment_by_seed":
                dict(ROUND176_TWELFTH_INCREMENT_DELTA26),
            "twelfth_bootstrap_x4_by_seed":
                dict(ROUND176_TWELFTH_X4_DELTA26),
            "twelfth_bootstrap_x8_by_seed":
                dict(ROUND176_TWELFTH_X8_DELTA26),
            "twelfth_increment_mean": d26_twelfth_mean,
            "twelfth_x4_mean": d26_twelfth_mean_total,
        },
        "round174_tenth_delta26_reference": {
            "tenth_bootstrap_increment_by_seed":
                dict(ROUND174_TENTH_INCREMENT_DELTA26),
            "tenth_bootstrap_x4_by_seed":
                dict(ROUND174_TENTH_X4_DELTA26),
            "tenth_bootstrap_x8_by_seed":
                dict(ROUND174_TENTH_X8_DELTA26),
            "tenth_increment_mean": d26_tenth_mean,
            "tenth_x4_mean": d26_tenth_mean_total,
        },
        "round183_bootstrap2_own_noise":
            ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        "seventeenth_multiseed": seventeenth_multiseed,
        "sixteenth_multiseed": sixteenth_multiseed,
        "fifteenth_multiseed": fifteenth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "seventeenth_reference_vs_round199_a2": seventeenth_reference_vs_round199_a2,
        "seventeenth_reference_max_abs_delta": seventeenth_reference_max_abs_delta,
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
        "ninth_bootstrap_gate_vs_round191": ninth_gate,
        "tenth_bootstrap_gate_vs_round192": tenth_gate,
        "eleventh_bootstrap_gate_vs_round193": eleventh_gate,
        "twelfth_bootstrap_gate_vs_round195_a1": twelfth_gate,
        "thirteenth_bootstrap_gate_vs_round196_a1": thirteenth_gate,
        "fourteenth_bootstrap_gate_vs_round197_a1": fourteenth_gate,
        "fifteenth_bootstrap_gate_vs_round198_a1": fifteenth_gate,
        "sixteenth_bootstrap_gate_vs_round199_a1": sixteenth_gate,
        "eighth_gate_all_pass": eighth_gate_all_pass,
        "ninth_gate_all_pass": ninth_gate_all_pass,
        "tenth_gate_all_pass": tenth_gate_all_pass,
        "eleventh_gate_all_pass": eleventh_gate_all_pass,
        "twelfth_gate_all_pass": twelfth_gate_all_pass,
        "thirteenth_gate_all_pass": thirteenth_gate_all_pass,
        "fourteenth_gate_all_pass": fourteenth_gate_all_pass,
        "fifteenth_gate_all_pass": fifteenth_gate_all_pass,
        "sixteenth_gate_all_pass": sixteenth_gate_all_pass,
        "references_match_round199_a2_and_a1_staged": (
            loaded_seventeenth_a2_match and loaded_chain_a2_match
            and loaded_sixteenth_match and loaded_sixteenth_chain_match
            and loaded_fourteenth_a1_match
            and loaded_twelfth_a1_match and loaded_thirteenth_a1_match
            and loaded_eighth_match and loaded_ninth_match and loaded_tenth_match
            and loaded_eleventh_match and loaded_d26_sixteenth_match
            and loaded_d26_seventeenth_match
            and loaded_d26_fifteenth_match
            and loaded_d26_fourteenth_match
            and loaded_d26_twelfth_match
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
                "ckks_seventeenth_bootstrap_delta27_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_seventeenth_bootstrap_delta27_multiseed_demo()


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_200 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_200/, not 3x (platforms/)")
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
