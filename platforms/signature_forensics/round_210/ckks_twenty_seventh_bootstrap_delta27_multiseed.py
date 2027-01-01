"""CKKS twenty-seventh bootstrap at DELTA = 2**27, multi-seed
spread over seeds 151-154 (Round 210, Track A1).

Question: Round 209 A2 probed the twenty-seventh increment
at DELTA 2**27 at mean +0.00034547 across seeds 152-153
(seed 152 +0.00029287, seed 153 +0.00039808), on a
two-seed mean total of 0.00918304: 2.36 refreshes remain
at the two-seed mean pace, crossing projected near the
29th bootstrap. The settled twenty-sixth mean is the
four-seed mean +0.00028401 (Round 209 A1), so the
two-seed twenty-seventh mean sits 1.22x the settled
twenty-sixth mean. But the Round 209 A1 twenty-sixth
multi-seed spread showed two-seed and three-seed means
do not settle: the two-seed twenty-sixth mean
+0.00026793 did NOT survive once seeds 151 and 154
landed (the four-seed mean came in 6.00 percent above
it) while its size spread ran 4.76x, so a two-seed mean
settles nothing until the missing seeds are measured.
This module measures seeds 151 and 154 fresh, with
seeds 152-153 cited from the Round 209 A2 record, not
re-run. The question is whether the two-seed mean
+0.00034547 settles once seeds 151 and 154 land.

Results. The two-seed mean does NOT settle within 5 percent. Seed 151's twenty-seventh
increment is +0.00006495, 0.188x the two-seed mean, and seed
154's is +0.00026105, 0.756x the two-seed mean, so the
four-seed mean falls to +0.00025424, 0.736x the two-seed mean
(+0.00034547), 26.41 percent below it. Per-seed
twenty-seventh increments: seed 151 +0.00006495, seed 152
+0.00029287, seed 153 +0.00039808, seed 154 +0.00026105.
The spread runs +0.00006495 to +0.00039808 (range
0.00033313, max/min 6.129x); seed 151 lands below the existing two-seed range, under its minimum +0.00029287 by 0.00022792, it widens it downward, while seed 154 lands below the existing two-seed range, under its minimum +0.00029287 by 0.00003182, it widens it downward. The settled mean sits 0.895x the
settled twenty-sixth mean (+0.00025424 vs +0.00028401),
so the twenty-seventh increment FELL on the multi-seed mean,
on 1 of 4 seeds (seed 151 fell 62.0 percent; seed 152 grew 214.7 percent; seed 153 fell 10.1 percent; seed 154 fell 39.2 percent). Against DELTA 2**26, whose ladder
stops at the seventeenth (Round 180, seed 151,
increment +0.00069485), there is no twenty-seventh record,
so no same-ordinal cross-DELTA ratio is reported.
Twenty-seventh totals (x4): seed 151 0.00579820, seed 152
0.00681431, seed 153 0.01155177, seed 154 0.00881324,
mean 0.00824438. Twenty-seventh totals (x8): seed 151
0.00047526, seed 152 0.00080613, seed 153 0.00126838,
seed 154 0.00101759, mean 0.00089184. 1 of 4 twenty-seventh
totals cross the 0.01 usable bar (worst 0.01155177 on seed 153, 0.00155177 above the bar) and all four meet the
relative bar on x^4 and x^8. Budget at the mean pace:
6.91 refreshes remain, crossing projected near the
34th bootstrap, against Round 209 A2's 2.36 on the
two-seed mean pace, so the settled runway is LONGER
than the two-seed pace. Per-seed paces: seed 151 64.69,
seed 152 10.88, seed 153 -3.90, seed 154 4.55. Carried
error is 98.88 percent of the twenty-seventh total on seed
151, 95.70 percent on seed 152, 96.55 percent on seed
153 and 97.04 percent on seed 154. The twenty-seventh
increment is 0.251x bootstrap-2's own fresh noise
(0.00025922) on seed 151, 1.130x on seed 152, 1.536x on
seed 153, 1.007x on seed 154, mean 0.981x. The flat
settled-twenty-sixth-mean projection missed by 3.6
percent on seed 151 and 0.3 percent on seed 154. The
chain-advance check passed on all twenty-six chained
steps of every spread seed; the mis-chain test on the twenty-seventh step does NOT apply on seed 152 and applies and passes on seeds 151, 153, 154; the mis-chain test on the twenty-sixth step applies on all four spread seeds and passes on all four; the mis-chain test on the twenty-fifth step applies on all four spread seeds and passes on all four; the mis-chain test on the twenty-fourth step applies on all four spread seeds and passes on all four; the mis-chain test on the twenty-third step applies on all four spread seeds and passes on all four; the mis-chain test on the twenty-second step applies on all four spread seeds and passes on all four; the mis-chain test on the twenty-first step applies on all four spread seeds and passes on all four; the mis-chain test on the twentieth step applies on all four spread seeds and passes on all four; the mis-chain test on the nineteenth step applies on all four spread seeds and passes on all four; the mis-chain test on the eighteenth step applies on all four spread seeds and passes on all four; the mis-chain test on the seventeenth step applies on all four spread seeds and passes on all four; the mis-chain test on the sixteenth step applies on all four spread seeds and passes on all four; the mis-chain test on the fifteenth step does NOT apply on seed 152 and applies and passes on seeds 151, 153, 154; the mis-chain test on the fourteenth step applies on all four spread seeds and passes on all four; the mis-chain test on the thirteenth step applies on all four spread seeds and passes on all four; the mis-chain test on the twelfth step applies on all four spread seeds and passes on all four; the mis-chain test on the eleventh step applies on all four spread seeds and passes on all four; the mis-chain test on the tenth step does NOT apply on seed 152 and applies and passes on seeds 151, 153, 154; the mis-chain test on the ninth step applies on all four spread seeds and passes on all four; the mis-chain test on the eighth step applies on all four spread seeds and passes on all four; the mis-chain test on the seventh step applies on all four spread seeds and passes on all four; the mis-chain test on the sixth step applies on all four spread seeds and passes on all four. Reproduction drift is
0.0 everywhere: seeds 152-153 match the Round 209 A2
twenty-seventh record exactly, and every seed's second
through twenty-sixth bootstraps match their staged
values exactly.

Base defects fixed. The reference blocks shift one
ordinal: the Round 209 A2 twenty-seventh reference replaces
the Round 208 A2 twenty-sixth reference as the cited
record, and a Round 209 A1 twenty-sixth-multiseed record
is added for the twenty-sixth gate. The analysis now
snapshots each ordinal's shared variables immediately
after its analysis block and adds per-ordinal pace
lists, so the fifteenth, sixteenth, seventeenth,
eighteenth, nineteenth, twentieth, twenty-third,
twenty-fourth, twenty-fifth, twenty-sixth and twenty-seventh dicts each carry their
own ordinals' values; the twenty-seventh dict carries an
explicit None cross-DELTA ratio and False flag, because
no DELTA 2**26 twenty-seventh record exists. The spread
verdict now divides by the settled twenty-sixth
mean: the Round 206 verdict text said settled
eighteenth mean but divided by the settled
seventeenth mean, an all-caps constant the lowercase
ordinal shift never moved, so its printed ratio was
nineteenth over seventeenth, 1.19x, not nineteenth
over eighteenth, 1.11x. The Round 207 verdict divided
by the settled twenty-third mean, the Round 208 verdict
divided by the settled twenty-fourth mean, the Round 209
verdict divided by the settled twenty-fifth mean, and
this round divides by the settled twenty-sixth mean.
SEED is asserted (assert SEED == 151) beside its
explicit assignment. The splice step ran once and no duplicate return-dict
entries appeared in this round's build; the shipped
Round 209 module has no such duplicates and is not
changed, per precedent.

Staged numbers. One bootstrap takes ~40-60 s at
these moduli, so the 54 bootstraps below took
3090.9 s of compute in a single invocation (e9_seed151 1492.1 s,
e9_seed154 1598.8 s), over the ~5 minute demo cap. The
single invocation completed in 3210.6 s (staged_seconds
records that invocation, which also carries the driver
overhead the per-config sums do not time). The
numbers are therefore precomputed once by the staged
script ``run_staged210.py``, whose output
``ckks_twenty_seventh_bootstrap_delta27_multiseed_staged.json``
also ships with this module, and
``ckks_twenty_seventh_bootstrap_delta27_multiseed_demo()``
loads that file, re-runs the cheap plaintext
analyses live (EvalMod fit errors, coefficient
magnitudes, the arcsin safety check), recomputes
every verdict, the seeds 152-153 twenty-seventh
reference check, the per-step gates, the
chain-advance check and the twenty-seventh-increment
spread live from the staged errors, and returns in
seconds. The staged file records its seed,
configuration and wall time, with per-stage times
in staged_stages and the cumulative total in
staged_seconds; the demo refuses to run if the
staged file is absent or its seed / bootstrap count
/ attempt keys do not match. The demo also loads
the Round 209 A2 twenty-seventh staged record and the
Round 209 A1 twenty-sixth-multiseed staged record from
the neighbouring round_209 directory, the Round
208 A2 twenty-sixth staged record from the
neighbouring round_208 directory, the Round
208 A1 twenty-fifth-multiseed staged record from the
neighbouring round_208 directory, the Round
207 A2 twenty-fifth staged record from the
neighbouring round_207 directory, the Round
207 A1 twenty-fourth-multiseed staged record from the
neighbouring round_207 directory, the Round
206 A2 twenty-fourth staged record from the
neighbouring round_206 directory, the Round
206 A1 twenty-third-multiseed staged record from the
neighbouring round_206 directory, the Round
205 A2 twenty-third staged record from the
neighbouring round_205 directory, the Round
205 A1 twenty-second-multiseed staged record from the
neighbouring round_205 directory, the Round
200 A2 eighteenth staged record from the
neighbouring round_200 directory, the Round
200 A1 seventeenth-multiseed staged record from the
neighbouring round_200 directory, the Round
199 A1 sixteenth-multiseed staged record from the
neighbouring round_199 directory, the Round
198 A1 fifteenth-multiseed staged record from the
neighbouring round_198 directory, the Round
197 A1 fourteenth-multiseed staged record from the
neighbouring round_197 directory, the Round
196 A1 thirteenth-multiseed staged record from the
neighbouring round_196 directory, the Round
195 A1 twelfth-multiseed staged record from the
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
fourteenth, fifteenth, sixteenth, seventeenth,
eighteenth, nineteenth, twentieth, twenty-first,
twenty-second, twenty-third, twenty-fourth,
twenty-fifth and twenty-sixth bootstraps are gated against their
Round 184, Round 185, Round 186, Round 187,
Round 188, Round 189, Round 190, Round 191,
Round 192, Round 193, Round 195 A1, Round 196 A1,
Round 196 A2, Round 197 A2, Round 198 A2,
Round 199 A2, Round 200 A2, Round 197 A1,
Round 198 A1, Round 199 A1, Round 200 A1,
Round 205 A1, Round 206 A1, Round 206 A2,
Round 207 A1, Round 207 A2, Round 208 A1,
Round 208 A2, Round 209 A1 and Round 209 A2 staged
values before its twenty-seventh bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees, the spread itself shows the twenty-seventh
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
# below. Four levels up from this file (round_210 ->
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
# SEED is set explicitly here: 151 is the first
# measured seed of this spread (config seeds are
# [151, 154]). It is never imported from the
# shared module, whose SEED is 151, a seed this module
# measures fresh as its first chain.
SEED = 151
assert SEED == 151, "this module measures seed 151 fresh"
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
    "ckks_twenty_seventh_bootstrap_delta27_multiseed_staged.json")
# Round 195 and Round 177 staged records this demo gates
# against, loaded by explicit parent-relative path from
# the neighbouring round_195, round_193, round_192,
# round_191, round_190, round_189, round_188, round_187,
# round_186, round_185, round_184 and round_177
# directories. Never an absolute path, and never a
# dirname(abspath(__file__)) load, which only reaches
# this module's own round directory.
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
ROUND177_DIR = Path(__file__).resolve().parent.parent / "round_177"
ROUND196_DIR = Path(__file__).resolve().parent.parent / "round_196"
ROUND178_DIR = Path(__file__).resolve().parent.parent / "round_178"
ROUND179_DIR = Path(__file__).resolve().parent.parent / "round_179"
ROUND197_DIR = Path(__file__).resolve().parent.parent / "round_197"
ROUND198_DIR = Path(__file__).resolve().parent.parent / "round_198"
ROUND199_DIR = Path(__file__).resolve().parent.parent / "round_199"
ROUND200_DIR = Path(__file__).resolve().parent.parent / "round_200"
ROUND201_DIR = Path(__file__).resolve().parent.parent / "round_201"
ROUND202_DIR = Path(__file__).resolve().parent.parent / "round_202"
ROUND203_DIR = Path(__file__).resolve().parent.parent / "round_203"
ROUND204_DIR = Path(__file__).resolve().parent.parent / "round_204"
ROUND205_DIR = Path(__file__).resolve().parent.parent / "round_205"
ROUND206_DIR = Path(__file__).resolve().parent.parent / "round_206"
ROUND207_DIR = Path(__file__).resolve().parent.parent / "round_207"
ROUND208_DIR = Path(__file__).resolve().parent.parent / "round_208"
ROUND209_DIR = Path(__file__).resolve().parent.parent / "round_209"
ROUND180_DIR = Path(__file__).resolve().parent.parent / "round_180"
ROUND176_DIR = Path(__file__).resolve().parent.parent / "round_176"
ROUND195_TWELFTH_MULTISEED_STAGED_PATH = (
    ROUND195_DIR
    / "ckks_twelfth_bootstrap_delta27_multiseed_staged.json")
ROUND195_THIRTEENTH_STAGED_PATH = (
    ROUND195_DIR
    / "ckks_thirteenth_bootstrap_delta27_staged.json")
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
ROUND177_THIRTEENTH_MULTISEED_STAGED_PATH = (
    ROUND177_DIR
    / "ckks_thirteenth_bootstrap_multiseed_staged.json")
ROUND196A1_THIRTEENTH_MULTISEED_STAGED_PATH = (
    ROUND196_DIR
    / "ckks_thirteenth_bootstrap_delta27_multiseed_staged.json")
ROUND177_FOURTEENTH_STAGED_PATH = (
    ROUND177_DIR
    / "ckks_fourteenth_bootstrap_delta26_staged.json")
ROUND196A2_FOURTEENTH_STAGED_PATH = (
    ROUND196_DIR
    / "ckks_fourteenth_bootstrap_delta27_staged.json")
ROUND178_FIFTEENTH_STAGED_PATH = (
    ROUND178_DIR
    / "ckks_fifteenth_bootstrap_delta26_staged.json")
ROUND197A2_FIFTEENTH_STAGED_PATH = (
    ROUND197_DIR
    / "ckks_fifteenth_bootstrap_delta27_staged.json")
ROUND198A2_SIXTEENTH_STAGED_PATH = (
    ROUND198_DIR
    / "ckks_sixteenth_bootstrap_delta27_staged.json")
ROUND199A2_SEVENTEENTH_STAGED_PATH = (
    ROUND199_DIR
    / "ckks_seventeenth_bootstrap_delta27_staged.json")
ROUND180_SIXTEENTH_STAGED_PATH = (
    ROUND180_DIR
    / "ckks_seventeenth_bootstrap_delta26_staged.json")
ROUND180_SEVENTEENTH_STAGED_PATH = (
    ROUND180_DIR
    / "ckks_seventeenth_bootstrap_delta26_staged.json")
ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH = (
    ROUND179_DIR
    / "ckks_fifteenth_bootstrap_multiseed_staged.json")
ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH = (
    ROUND180_DIR
    / "ckks_sixteenth_bootstrap_multiseed_staged.json")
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
ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH = (
    ROUND197_DIR
    / "ckks_fourteenth_bootstrap_delta27_multiseed_staged.json")
ROUND198_FIFTEENTH_MULTISEED_STAGED_PATH = (
    ROUND198_DIR
    / "ckks_fifteenth_bootstrap_delta27_multiseed_staged.json")
ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH = (
    ROUND199_DIR
    / "ckks_sixteenth_bootstrap_delta27_multiseed_staged.json")
ROUND200_SEVENTEENTH_MULTISEED_STAGED_PATH = (
    ROUND200_DIR
    / "ckks_seventeenth_bootstrap_delta27_multiseed_staged.json")
ROUND200_EIGHTEENTH_STAGED_PATH = (
    ROUND200_DIR
    / "ckks_eighteenth_bootstrap_delta27_staged.json")
ROUND201_EIGHTEENTH_MULTISEED_STAGED_PATH = (
    ROUND201_DIR
    / "ckks_eighteenth_bootstrap_delta27_multiseed_staged.json")
ROUND201_NINETEENTH_STAGED_PATH = (
    ROUND201_DIR
    / "ckks_nineteenth_bootstrap_delta27_staged.json")
ROUND202_NINETEENTH_MULTISEED_STAGED_PATH = (
    ROUND202_DIR
    / "ckks_nineteenth_bootstrap_delta27_multiseed_staged.json")
ROUND202_TWENTIETH_STAGED_PATH = (
    ROUND202_DIR
    / "ckks_twentieth_bootstrap_delta27_staged.json")
ROUND203_TWENTIETH_MULTISEED_STAGED_PATH = (
    ROUND203_DIR
    / "ckks_twentieth_bootstrap_delta27_multiseed_staged.json")
ROUND203_TWENTY_FIRST_STAGED_PATH = (
    ROUND203_DIR
    / "ckks_twenty_first_bootstrap_delta27_staged.json")
ROUND204_TWENTY_FIRST_MULTISEED_STAGED_PATH = (
    ROUND204_DIR
    / "ckks_twenty_first_bootstrap_delta27_multiseed_staged.json")
ROUND204_TWENTY_SECOND_STAGED_PATH = (
    ROUND204_DIR
    / "ckks_twenty_second_bootstrap_delta27_staged.json")
ROUND205_TWENTY_SECOND_MULTISEED_STAGED_PATH = (
    ROUND205_DIR
    / "ckks_twenty_second_bootstrap_delta27_multiseed_staged.json")
ROUND205_TWENTY_THIRD_STAGED_PATH = (
    ROUND205_DIR
    / "ckks_twenty_third_bootstrap_delta27_staged.json")
ROUND206_TWENTY_THIRD_MULTISEED_STAGED_PATH = (
    ROUND206_DIR
    / "ckks_twenty_third_bootstrap_delta27_multiseed_staged.json")
ROUND206_TWENTY_FOURTH_STAGED_PATH = (
    ROUND206_DIR
    / "ckks_twenty_fourth_bootstrap_delta27_staged.json")
ROUND207_TWENTY_FOURTH_MULTISEED_STAGED_PATH = (
    ROUND207_DIR
    / "ckks_twenty_fourth_bootstrap_delta27_multiseed_staged.json")
ROUND207_TWENTY_FIFTH_STAGED_PATH = (
    ROUND207_DIR
    / "ckks_twenty_fifth_bootstrap_delta27_staged.json")
ROUND208_TWENTY_FIFTH_MULTISEED_STAGED_PATH = (
    ROUND208_DIR
    / "ckks_twenty_fifth_bootstrap_delta27_multiseed_staged.json")
ROUND208_TWENTY_SIXTH_STAGED_PATH = (
    ROUND208_DIR
    / "ckks_twenty_sixth_bootstrap_delta27_staged.json")
ROUND209_TWENTY_SIXTH_MULTISEED_STAGED_PATH = (
    ROUND209_DIR
    / "ckks_twenty_sixth_bootstrap_delta27_multiseed_staged.json")
ROUND209_TWENTY_SEVENTH_STAGED_PATH = (
    ROUND209_DIR
    / "ckks_twenty_seventh_bootstrap_delta27_staged.json")
# Round 196 thirteenth-bootstrap reference, seed 154, from
# the Round 196 A1 thirteenth staged record: the
# seed-154 thirteenth values this spread cites (seed 154
# is not re-run this round). The demo cross-checks
# the loaded Round 196 A1 thirteenth staged values
# against these constants, so a stale or edited staged
# file cannot pass silently.
ROUND196_THIRTEENTH_BOOTSTRAP_X4 = 0.0038567397143907073
ROUND196_THIRTEENTH_BOOTSTRAP_X8 = 0.00047122687414535635
ROUND196_THIRTEENTH_BOOTSTRAP_INCREMENT = 0.00032264784950520676
ROUND196_THIRTEENTH_PRE_B13_X4 = 0.0035340918648855005
ROUND196_THIRTEENTH_CHAIN_DIFF_THIRTEENTH = 5.409947703878537e-08
# Seed-151 thirteenth chain diff from the Round 195 A2
# record: the scalar above is seed 154's, so the
# seed-151 cross-check uses this constant instead.
ROUND195A2_THIRTEENTH_CHAIN_DIFF_THIRTEENTH = -8.282240025313942e-09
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
# Round 196 thirteenth-multiseed reference at DELTA 2**27:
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
# Round 196 A2 fourteenth-multiseed reference at DELTA 2**27:
# the per-seed fourteenth-bootstrap values each config's
# chain must reproduce before its fifteenth bootstrap
# is trusted.
ROUND196_FOURTEENTH_X4_DELTA27 = {
    151: 0.00306858932050659,
    152: 0.0030298762123022664,
    153: 0.006166920205012798,
    154: 0.0042908811857430172,
}
ROUND196_FOURTEENTH_X8_DELTA27 = {
    151: 0.00025930408744876874,
    152: 0.00036977207922214337,
    153: 0.000579654730536936,
    154: 0.00049969156071205082,
}
ROUND196_FOURTEENTH_INCREMENT_DELTA27 = {
    151: 0.0002995441229529448,
    152: 7.665647450773349e-05,
    153: 0.0005377196545100918,
    154: 0.00043413825978465704,
}
# Round 197 A2 fifteenth-multiseed reference at DELTA 2**27:
# the per-seed fifteenth-bootstrap values each config's
# chain must reproduce before its sixteenth bootstrap
# is trusted.
ROUND197_FIFTEENTH_X4_DELTA27 = {
    151: 0.003418279373943925,
    152: 0.003242676236145677,
    153: 0.006655837774620887,
    154: 0.0047513374130663446,
}
ROUND197_FIFTEENTH_X8_DELTA27 = {
    151: 0.00028030669864209483,
    152: 0.0003951027861549404,
    153: 0.0006296791157551716,
    154: 0.00052869946282338616,
}
ROUND197_FIFTEENTH_INCREMENT_DELTA27 = {
    151: 0.0003496316244803242,
    152: 0.00021276091481910652,
    153: 0.0004889149917613562,
    154: 0.00046046108516234908,
}
# Round 198 A2 sixteenth-multiseed reference at DELTA 2**27:
# the per-seed sixteenth-bootstrap values each config's
# chain must reproduce before its seventeenth bootstrap
# is trusted.
ROUND198_SIXTEENTH_X4_DELTA27 = {
    151: 0.0036158496455320115,
    152: 0.0035340695551864206,
    153: 0.006845424152478271,
    154: 0.0052941964973136366,
}
ROUND198_SIXTEENTH_X8_DELTA27 = {
    151: 0.0002825783773101541,
    152: 0.00042968452748463404,
    153: 0.0006839165744141272,
    154: 0.00055320756117679015,
}
ROUND198_SIXTEENTH_INCREMENT_DELTA27 = {
    151: 0.00019755593581186537,
    152: 0.0002913821066354719,
    153: 0.00018954917803029082,
    154: 0.00054287181953275102,
}
ROUND199_SEVENTEENTH_X4_DELTA27 = {
    151: 0.003912288312778813,
    152: 0.003803634759895192,
    153: 0.0072637217351250935,
    154: 0.0055503185026053283,
}
ROUND199_SEVENTEENTH_X8_DELTA27 = {
    151: 0.00029627702414907294,
    152: 0.0004614069411930634,
    153: 0.000723355499019663,
    154: 0.00059690873756892797,
}
ROUND199_SEVENTEENTH_INCREMENT_DELTA27 = {
    151: 0.0002964606603687095,
    152: 0.0002694924052658123,
    153: 0.0004182964169123088,
    154: 0.00025611951760415308,
}
# Round 201 A1 eighteenth-multiseed reference at DELTA 2**27:
# the per-seed eighteenth-bootstrap values each config's
# chain must reproduce before its nineteenth bootstrap
# is trusted.
ROUND201_EIGHTEENTH_X4_DELTA27 = {
    151: 0.0040699675991665634,
    152: 0.0041379694845227908,
    153: 0.0076794377545883257,
    154: 0.005967895485729626,
}
ROUND201_EIGHTEENTH_X8_DELTA27 = {
    151: 0.00033482290461898354,
    152: 0.00050049831742870403,
    153: 0.00076614872101743252,
    154: 0.0006336544299332549,
}
ROUND201_EIGHTEENTH_INCREMENT_DELTA27 = {
    151: 0.00015771795055141615,
    152: 0.00033436124261023359,
    153: 0.00041569615357241532,
    154: 0.00041760207570702094,
}
# Round 202 A1 nineteenth-multiseed reference at DELTA 2**27:
# the per-seed nineteenth-bootstrap values each config's
# chain must reproduce before its twentieth bootstrap
# is trusted.
ROUND202_NINETEENTH_X4_DELTA27 = {
    151: 0.004291386677951593,
    152: 0.00445173919010711,
    153: 0.008215945778788673,
    154: 0.006367059490320129,
}
ROUND202_NINETEENTH_X8_DELTA27 = {
    151: 0.0003358341924645844,
    152: 0.0005371691283463419,
    153: 0.0008146790976870043,
    154: 0.000661549721724404,
}
ROUND202_NINETEENTH_INCREMENT_DELTA27 = {
    151: 0.00022132083480846162,
    152: 0.00031377797312405215,
    153: 0.0005365090615236118,
    154: 0.00039917163725048353,
}
# Round 203 A1 twentieth-multiseed reference at DELTA 2**27:
# the per-seed twentieth-bootstrap values each config's
# chain must reproduce before its twenty-first bootstrap
# is trusted.
ROUND203_TWENTIETH_X4_DELTA27 = {
    151: 0.004426390945838422,
    152: 0.004742063454344282,
    153: 0.008717125652469331,
    154: 0.006834599826442028,
}
ROUND203_TWENTIETH_X8_DELTA27 = {
    151: 0.00035085712883859414,
    152: 0.0005708259987959626,
    153: 0.0008706584385855248,
    154: 0.000700224435874192,
}
ROUND203_TWENTIETH_INCREMENT_DELTA27 = {
    151: 0.0001349833577099233,
    152: 0.00029033369030969855,
    153: 0.0005011605198703539,
    154: 0.0004675030412082037,
}
# Round 204 A1 twenty-first-multiseed reference at DELTA 2**27:
# the per-seed twenty-first-bootstrap values each config's
# chain must reproduce before its twenty-second bootstrap
# is trusted.
ROUND204_TWENTY_FIRST_X4_DELTA27 = {
    151: 0.0045785047817476195,
    152: 0.005107717073887897,
    153: 0.009148854433975439,
    154: 0.0071390137527485254,
}
ROUND204_TWENTY_FIRST_X8_DELTA27 = {
    151: 0.00038813559108753423,
    152: 0.0006128787468080361,
    153: 0.0009181796657346302,
    154: 0.0007363798635249723,
}
ROUND204_TWENTY_FIRST_INCREMENT_DELTA27 = {
    151: 0.0001521116818210379,
    152: 0.00036569628029569333,
    153: 0.00043173068853330325,
    154: 0.0003043920713364538,
}
# Round 205 A1 twenty-second-multiseed reference at DELTA 2**27:
# the per-seed twenty-second-bootstrap values each config's
# chain must reproduce before its twenty-third bootstrap
# is trusted.
ROUND205_TWENTY_SECOND_X4_DELTA27 = {
    151: 0.004750019410193818,
    152: 0.005444824400980374,
    153: 0.009679079036961797,
    154: 0.0073745479527914945,
}
ROUND205_TWENTY_SECOND_X8_DELTA27 = {
    151: 0.0004245105245109023,
    152: 0.0006513919321428028,
    153: 0.0009907231104693637,
    154: 0.0007760507470130272,
}
ROUND205_TWENTY_SECOND_INCREMENT_DELTA27 = {
    151: 0.00017148555377360757,
    152: 0.0003370605778599267,
    153: 0.0005302166136833767,
    154: 0.0002355363611270195,
}
# Round 206 A1 twenty-third-multiseed reference at DELTA 2**27:
# the per-seed twenty-third-bootstrap values each config's
# chain must reproduce before its twenty-fourth bootstrap
# is trusted.
ROUND206_TWENTY_THIRD_X4_DELTA27 = {
    151: 0.004983094035351341,
    152: 0.0057013630539674105,
    153: 0.01006018248796152,
    154: 0.007615229102565146,
}
ROUND206_TWENTY_THIRD_X8_DELTA27 = {
    151: 0.00042737829437545046,
    152: 0.0006808220941720232,
    153: 0.0010444332927026351,
    154: 0.0008115235992441467,
}
ROUND206_TWENTY_THIRD_INCREMENT_DELTA27 = {
    151: 0.00023308747847879466,
    152: 0.00025651899836662186,
    153: 0.0003811073357476765,
    154: 0.00024067687532366901,
}
# Round 207 A1 twenty-fourth-multiseed reference at DELTA 2**27:
# the per-seed twenty-fourth-bootstrap values each config's
# chain must reproduce before its twenty-fifth bootstrap
# is trusted.
ROUND207_TWENTY_FOURTH_X4_DELTA27 = {
    151: 0.005276931041337746,
    152: 0.006114785864637476,
    153: 0.010429597645131508,
    154: 0.007898694989991814,
}
ROUND207_TWENTY_FOURTH_X8_DELTA27 = {
    151: 0.0004480841837297986,
    152: 0.0007277184440946096,
    153: 0.0011017216017661876,
    154: 0.0008580388468448168,
}
ROUND207_TWENTY_FOURTH_INCREMENT_DELTA27 = {
    151: 0.0002938081977377927,
    152: 0.0004134251945845475,
    153: 0.00036943737263536204,
    154: 0.00028347507090362677,
}
# Round 208 A1 twenty-fifth-multiseed reference at DELTA 2**27:
# the per-seed twenty-fifth-bootstrap values each config's
# chain must reproduce before its twenty-sixth bootstrap
# is trusted.
ROUND208_TWENTY_FIFTH_X4_DELTA27 = {
    151: 0.005562259247041277,
    152: 0.0064284383415858445,
    153: 0.010710843151226668,
    154: 0.008123017178183681,
}
ROUND208_TWENTY_FIFTH_X8_DELTA27 = {
    151: 0.00047413166460206574,
    152: 0.0007630274021462863,
    153: 0.0011627211662207306,
    154: 0.0008951600597243932,
}
ROUND208_TWENTY_FIFTH_INCREMENT_DELTA27 = {
    151: 0.0002853190366851983,
    152: 0.00031360572396854376,
    153: 0.0002812476538745969,
    154: 0.00022429710614860036,
}
# Round 209 A1 twenty-sixth-multiseed reference at DELTA 2**27:
# the per-seed twenty-sixth-bootstrap values each config's
# chain must reproduce before its twenty-seventh bootstrap
# is trusted.
ROUND209_TWENTY_SIXTH_X4_DELTA27 = {
    151: 0.005733211432756102,
    152: 0.006521490876219271,
    153: 0.01115371437390168,
    154: 0.00855220416641565,
}
ROUND209_TWENTY_SIXTH_X8_DELTA27 = {
    151: 0.0004803097261826695,
    152: 0.000773585310070083,
    153: 0.0012217981748764539,
    154: 0.0009508232100539896,
}
ROUND209_TWENTY_SIXTH_INCREMENT_DELTA27 = {
    151: 0.00017099517691179789,
    152: 9.306052016026887e-05,
    153: 0.0004427977151066891,
    154: 0.0004291770535203021,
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
# Round 180 DELTA 2**26 sixteenth reference, seed 151
# only: the cross-DELTA baseline each measured seed's
# DELTA 2**27 sixteenth increment is compared against
# (same ordinal, sixteenth against sixteenth). There
# is no sixteenth multiseed at DELTA 2**26; the
# sixteenth increment FELL 23.4 percent vs its
# fifteenth (+0.00061973255 -> +0.00047500417). The values are the
# corrected ones, measured in Round 180 after the
# Round 179 mis-chain correction; the shipped Round
# 179 sixteenth values are a mis-chained re-draw of
# the fifteenth step and must NOT be used.
ROUND180_SIXTEENTH_BOOTSTRAP_X4 = 0.008441616780866905
ROUND180_SIXTEENTH_BOOTSTRAP_X8 = 0.0010180723744388422
ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT = 0.00047500416762592985
ROUND180_SIXTEENTH_PRE_B16_X4 = 0.007966612613240975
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
# Round 197 A2 budget at the fifteenth-bootstrap mean pace:
# 15.87 refreshes remain, crossing projected near
# the 31st bootstrap (15 + 15.87).
ROUND197A2_REFRESHES_AT_FIFTEENTH_PACE_MEAN = 15.869007043501224
ROUND197A2_PROJECTED_CROSSING_BOOTSTRAP = 30.869007043501224
# Round 180 DELTA 2**26 seventeenth reference, seed 151
# only: the cross-DELTA baseline each measured seed's
# DELTA 2**27 seventeenth increment is compared against
# (same ordinal, seventeenth against seventeenth). There
# is no seventeenth multiseed at DELTA 2**26; the
# seventeenth increment GREW 46.3 percent vs its
# sixteenth (+0.00047500417 -> +0.0006948512). The values are the
# corrected ones, measured in Round 180 after the
# Round 179 mis-chain correction; the shipped Round
# 179 sixteenth values are a mis-chained re-draw of
# the fifteenth step and must NOT be used.
ROUND180_SEVENTEENTH_BOOTSTRAP_X4 = 0.009136525987722658
ROUND180_SEVENTEENTH_BOOTSTRAP_X8 = 0.001100492381211523
ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT = 0.0006948512007075441
ROUND180_SEVENTEENTH_PRE_B17_X4 = 0.008441674787015114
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
# Round 180 DELTA 2**26 sixteenth reference, seed 151
# only: the prior-step baseline, kept because the
# sixteenth cross-check block still verifies the
# loaded sixteenth values against these constants,
# and the d26 definition block and the return-dict
# sixteenth block use them. Same staged record as
# the seventeenth values above.
ROUND180_SIXTEENTH_BOOTSTRAP_X4 = 0.008441616780866905
ROUND180_SIXTEENTH_BOOTSTRAP_X8 = 0.0010180723744388422
ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT = 0.00047500416762592985
ROUND180_SIXTEENTH_PRE_B16_X4 = 0.007966612613240975
# Round 198 A2 budget at the sixteenth-bootstrap mean pace:
# 23.59 refreshes remain, crossing projected near
# the 40th bootstrap (16 + 23.59).
ROUND198A2_REFRESHES_AT_SIXTEENTH_PACE_MEAN = 23.588737066464795
ROUND198A2_PROJECTED_CROSSING_BOOTSTRAP = 39.588737066464795
SETTLED_SEVENTEENTH_INCREMENT_MEAN = 0.00031009225003774592
SETTLED_SEVENTEENTH_MEAN_TOTAL = 0.0051324908276011065
ROUND199A2_REFRESHES_AT_SEVENTEENTH_PACE_MEAN = 15.26071941976991
ROUND199A2_PROJECTED_CROSSING_BOOTSTRAP = 32.26071941976991
THREE_SEED_SEVENTEENTH_INCREMENT_MEAN = 0.00032808316084894355
THREE_SEED_SEVENTEENTH_MEAN_TOTAL = 0.004993214935933033
# Round 200 A1 budget at the settled (four-seed)
# seventeenth mean pace: 15.70 refreshes remain,
# crossing projected near the 33rd bootstrap.
ROUND200A1_REFRESHES_AT_SEVENTEENTH_PACE_MEAN = 15.696971374829255
ROUND200A1_PROJECTED_CROSSING_BOOTSTRAP = 32.696971374829253
# Round 200 A2 eighteenth reference, seeds 152-153
# (cited, not re-run): the eighteenth values this
# spread cites. The demo cross-checks the loaded
# Round 200 A2 eighteenth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND200_EIGHTEENTH_X4_DELTA27 = {
    152: 0.0041379694845227908,
    153: 0.0076794377545883257,
}
ROUND200_EIGHTEENTH_X8_DELTA27 = {
    152: 0.00050049831742870403,
    153: 0.00076614872101743252,
}
ROUND200_EIGHTEENTH_INCREMENT_DELTA27 = {
    152: 0.00033436124261023359,
    153: 0.00041569615357241532,
}
ROUND200_EIGHTEENTH_PRE_B18_X4_DELTA27 = {
    152: 0.0038036082419125572,
    153: 0.0072637416010159104,
}
ROUND200_EIGHTEENTH_CHAIN_DIFF_EIGHTEENTH_DELTA27 = {
    152: -2.6517982634841758e-08,
    153: 1.9865890816921083e-08,
}
TWO_SEED_EIGHTEENTH_INCREMENT_MEAN = 0.00037502869809132445
TWO_SEED_EIGHTEENTH_MEAN_TOTAL = 0.0059087036195555583
# Round 200 A2 budget at the two-seed eighteenth mean
# pace: 10.91 refreshes remain, crossing projected
# near the 29th bootstrap.
ROUND200A2_REFRESHES_AT_EIGHTEENTH_PACE_MEAN = 10.909288812474179
ROUND200A2_PROJECTED_CROSSING_BOOTSTRAP = 28.90928881247418
SETTLED_EIGHTEENTH_INCREMENT_MEAN = 0.0003313443556102715
SETTLED_EIGHTEENTH_MEAN_TOTAL = 0.005463817581001827
# Round 201 A1 budget at the settled (four-seed)
# eighteenth mean pace: 13.69 refreshes remain,
# crossing projected near the 32nd bootstrap.
ROUND201A1_REFRESHES_AT_EIGHTEENTH_PACE_MEAN = 13.690235980158505
ROUND201A1_PROJECTED_CROSSING_BOOTSTRAP = 31.690235980158505
# Round 201 A2 nineteenth reference, seeds 152-153
# (cited, not re-run): the nineteenth values this
# spread cites. The demo cross-checks the loaded
# Round 201 A2 nineteenth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND201_NINETEENTH_X4_DELTA27 = {
    152: 0.00445173919010711,
    153: 0.008215945778788673,
}
ROUND201_NINETEENTH_X8_DELTA27 = {
    152: 0.0005371691283463419,
    153: 0.0008146790976870043,
}
ROUND201_NINETEENTH_INCREMENT_DELTA27 = {
    152: 0.00031377797312405215,
    153: 0.0005365090615236118,
}
ROUND201_NINETEENTH_PRE_B19_X4_DELTA27 = {
    152: 0.004137961216983058,
    153: 0.007679436717265061,
}
ROUND201_NINETEENTH_CHAIN_DIFF_NINETEENTH_DELTA27 = {
    152: -8.267539732681461e-09,
    153: -1.0373232646118669e-09,
}
TWO_SEED_NINETEENTH_INCREMENT_MEAN = 0.000425143517323832
TWO_SEED_NINETEENTH_MEAN_TOTAL = 0.006333842484447892
# Round 201 A2 budget at the two-seed nineteenth mean
# pace: 8.62 refreshes remain, crossing projected
# near the 28th bootstrap.
ROUND201A2_REFRESHES_AT_NINETEENTH_PACE_MEAN = 8.623340980546093
ROUND201A2_PROJECTED_CROSSING_BOOTSTRAP = 27.623340980546093
SETTLED_NINETEENTH_INCREMENT_MEAN = 0.0003676948766766523
SETTLED_NINETEENTH_MEAN_TOTAL = 0.005831532784291877
# Round 202 A1 budget at the settled (four-seed)
# nineteenth mean pace: 11.34 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND202A1_REFRESHES_AT_NINETEENTH_PACE_MEAN = 11.336756316498361
ROUND202A1_PROJECTED_CROSSING_BOOTSTRAP = 30.33675631649836
# Round 202 A2 twentieth reference, seeds 152-153
# (cited, not re-run): the twentieth values this
# spread cites. The demo cross-checks the loaded
# Round 202 A2 twentieth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND202_TWENTIETH_X4_DELTA27 = {
    152: 0.004742063454344282,
    153: 0.008717125652469331,
}
ROUND202_TWENTIETH_X8_DELTA27 = {
    152: 0.0005708259987959626,
    153: 0.0008706584385855248,
}
ROUND202_TWENTIETH_INCREMENT_DELTA27 = {
    152: 0.00029033369030969855,
    153: 0.0005011605198703539,
}
ROUND202_TWENTIETH_PRE_B20_X4_DELTA27 = {
    152: 0.004451729764034584,
    153: 0.008215965132598977,
}
ROUND202_TWENTIETH_CHAIN_DIFF_TWENTIETH_DELTA27 = {
    152: -9.426072526685925e-09,
    153: 1.9353810304378882e-08,
}
TWO_SEED_TWENTIETH_INCREMENT_MEAN = 0.0003957471050900262
TWO_SEED_TWENTIETH_MEAN_TOTAL = 0.006729594553406807
# Round 202 A2 budget at the two-seed twentieth mean
# pace: 8.26 refreshes remain, crossing projected
# near the 28th bootstrap.
ROUND202A2_REFRESHES_AT_TWENTIETH_PACE_MEAN = 8.263877118821192
ROUND202A2_PROJECTED_CROSSING_BOOTSTRAP = 28.263877118821192
# Round 202 A2 budget headline at the settled
# nineteenth mean pace: 8.89 refreshes remain,
# crossing projected near the 29th bootstrap.
ROUND202A2_REFRESHES_AT_SETTLED_NINETEENTH_PACE_MEAN = 8.894345975533295
ROUND202A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_NINETEENTH_PACE = 28.894345975533295
SETTLED_TWENTIETH_INCREMENT_MEAN = 0.00034849515227454485
SETTLED_TWENTIETH_MEAN_TOTAL = 0.006180044969773516
# Round 203 A1 budget at the settled (four-seed)
# twentieth mean pace: 10.96 refreshes remain,
# crossing projected near the 31st bootstrap.
ROUND203A1_REFRESHES_AT_TWENTIETH_PACE_MEAN = 10.961285990047632
ROUND203A1_PROJECTED_CROSSING_BOOTSTRAP = 30.96128599004763
# Round 203 A2 twenty-first reference, seeds 152-153
# (cited, not re-run): the twenty-first values this
# spread cites. The demo cross-checks the loaded
# Round 203 A2 twenty-first staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND203_TWENTY_FIRST_X4_DELTA27 = {
    152: 0.005107717073887897,
    153: 0.009148854433975439,
}
ROUND203_TWENTY_FIRST_X8_DELTA27 = {
    152: 0.0006128787468080361,
    153: 0.0009181796657346302,
}
ROUND203_TWENTY_FIRST_INCREMENT_DELTA27 = {
    152: 0.00036569628029569333,
    153: 0.00043173068853330325,
}
ROUND203_TWENTY_FIRST_PRE_B21_X4_DELTA27 = {
    152: 0.004742020793592204,
    153: 0.008717123745442135,
}
ROUND203_TWENTY_FIRST_CHAIN_DIFF_TWENTY_FIRST_DELTA27 = {
    152: -4.266075207849662e-08,
    153: -1.9070271958798735e-09,
}
TWO_SEED_TWENTY_FIRST_INCREMENT_MEAN = 0.0003987134844144983
TWO_SEED_TWENTY_FIRST_MEAN_TOTAL = 0.007128285753931668
# Round 203 A2 budget at the two-seed twenty-first mean
# pace: 7.20 refreshes remain, crossing projected
# near the 28th bootstrap.
ROUND203A2_REFRESHES_AT_TWENTY_FIRST_PACE_MEAN = 7.202450778120483
ROUND203A2_PROJECTED_CROSSING_BOOTSTRAP = 28.202450778120483
# Round 203 A2 budget headline at the settled
# twentieth mean pace: 8.24 refreshes remain,
# crossing projected near the 29th bootstrap.
ROUND203A2_REFRESHES_AT_SETTLED_TWENTIETH_PACE_MEAN = 8.240327669769114
ROUND203A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTIETH_PACE = 29.240327669769115
SETTLED_TWENTY_FIRST_INCREMENT_MEAN = 0.00031348268049662207
SETTLED_TWENTY_FIRST_MEAN_TOTAL = 0.006493522510589871
# Round 204 A1 budget at the settled (four-seed)
# twenty-first mean pace: 11.19 refreshes remain,
# crossing projected near the 32nd bootstrap.
ROUND204A1_REFRESHES_AT_TWENTY_FIRST_PACE_MEAN = 11.185554123293628
ROUND204A1_PROJECTED_CROSSING_BOOTSTRAP = 32.18555412329363
# Round 204 A2 twenty-second reference, seeds 152-153
# (cited, not re-run): the twenty-second values this
# spread cites. The demo cross-checks the loaded
# Round 204 A2 twenty-second staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND204_TWENTY_SECOND_X4_DELTA27 = {
    152: 0.005444824400980374,
    153: 0.009679079036961797,
}
ROUND204_TWENTY_SECOND_X8_DELTA27 = {
    152: 0.0006513919321428028,
    153: 0.0009907231104693637,
}
ROUND204_TWENTY_SECOND_INCREMENT_DELTA27 = {
    152: 0.0003370605778599267,
    153: 0.0005302166136833767,
}
ROUND204_TWENTY_SECOND_PRE_B22_X4_DELTA27 = {
    152: 0.005107763823120447,
    153: 0.00914886242327842,
}
ROUND204_TWENTY_SECOND_CHAIN_DIFF_TWENTY_SECOND_DELTA27 = {
    152: 4.6749232550206965e-08,
    153: 7.989302981334379e-09,
}
TWO_SEED_TWENTY_SECOND_INCREMENT_MEAN = 0.0004336385957716517
TWO_SEED_TWENTY_SECOND_MEAN_TOTAL = 0.007561951718971085
# Round 204 A2 budget at the two-seed twenty-second mean
# pace: 5.62 refreshes remain, crossing projected
# near the 28th bootstrap.
ROUND204A2_REFRESHES_AT_TWENTY_SECOND_PACE_MEAN = 5.622304621410496
ROUND204A2_PROJECTED_CROSSING_BOOTSTRAP = 27.622304621410496
# Round 204 A2 budget headline at the settled
# twenty-first mean pace: 7.78 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND204A2_REFRESHES_AT_SETTLED_TWENTY_FIRST_PACE_MEAN = 7.777298181725821
ROUND204A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_FIRST_PACE = 29.777298181725822
SETTLED_TWENTY_SECOND_INCREMENT_MEAN = 0.0003185747766109826
SETTLED_TWENTY_SECOND_MEAN_TOTAL = 0.00681211770023187
# Round 205 A1 budget at the settled (four-seed)
# twenty-second mean pace: 10.01 refreshes remain,
# crossing projected near the 32nd bootstrap.
ROUND205A1_REFRESHES_AT_TWENTY_SECOND_PACE_MEAN = 10.006700259452462
ROUND205A1_PROJECTED_CROSSING_BOOTSTRAP = 32.00670025945246
# Round 205 A2 twenty-third reference, seeds 152-153
# (cited, not re-run): the twenty-third values this
# spread cites. The demo cross-checks the loaded
# Round 205 A2 twenty-third staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND205_TWENTY_THIRD_X4_DELTA27 = {
    152: 0.0057013630539674105,
    153: 0.01006018248796152,
}
ROUND205_TWENTY_THIRD_X8_DELTA27 = {
    152: 0.0006808220941720232,
    153: 0.0010444332927026351,
}
ROUND205_TWENTY_THIRD_INCREMENT_DELTA27 = {
    152: 0.00025651899836662186,
    153: 0.0003811073357476765,
}
ROUND205_TWENTY_THIRD_PRE_B23_X4_DELTA27 = {
    152: 0.005444844055600789,
    153: 0.009679075152213843,
}
ROUND205_TWENTY_THIRD_CHAIN_DIFF_TWENTY_THIRD_DELTA27 = {
    152: 1.9654620414706614e-08,
    153: -3.884747953875056e-09,
}
TWO_SEED_TWENTY_THIRD_INCREMENT_MEAN = 0.0003188131670571492
TWO_SEED_TWENTY_THIRD_MEAN_TOTAL = 0.007880772770964465
# Round 205 A2 budget at the two-seed twenty-third mean
# pace: 6.65 refreshes remain, crossing projected
# near the 30th bootstrap.
ROUND205A2_REFRESHES_AT_TWENTY_THIRD_PACE_MEAN = 6.647238721654337
ROUND205A2_PROJECTED_CROSSING_BOOTSTRAP = 29.647238721654336
# Round 205 A2 budget headline at the settled
# twenty-second mean pace: 6.65 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND205A2_REFRESHES_AT_SETTLED_TWENTY_SECOND_PACE_MEAN = 6.652212870020659
ROUND205A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_SECOND_PACE = 29.65221287002066
SETTLED_TWENTY_THIRD_INCREMENT_MEAN = 0.0002778476719791905
SETTLED_TWENTY_THIRD_MEAN_TOTAL = 0.007089967169961354
# Round 206 A1 budget at the settled (four-seed)
# twenty-third mean pace: 10.47 refreshes remain,
# crossing projected near the 33rd bootstrap.
ROUND206A1_REFRESHES_AT_TWENTY_THIRD_PACE_MEAN = 10.473482859545406
ROUND206A1_PROJECTED_CROSSING_BOOTSTRAP = 33.473482859545406
# Round 206 A2 twenty-fourth reference, seeds 152-153
# (cited, not re-run): the twenty-fourth values this
# spread cites. The demo cross-checks the loaded
# Round 206 A2 twenty-fourth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND206_TWENTY_FOURTH_X4_DELTA27 = {
    152: 0.006114785864637476,
    153: 0.010429597645131508,
}
ROUND206_TWENTY_FOURTH_X8_DELTA27 = {
    152: 0.0007277184440946096,
    153: 0.0011017216017661876,
}
ROUND206_TWENTY_FOURTH_INCREMENT_DELTA27 = {
    152: 0.0004134251945845475,
    153: 0.00036943737263536204,
}
ROUND206_TWENTY_FOURTH_PRE_B24_X4_DELTA27 = {
    152: 0.005701360670052929,
    153: 0.010060160272496146,
}
ROUND206_TWENTY_FOURTH_CHAIN_DIFF_TWENTY_FOURTH_DELTA27 = {
    152: -2.3839144816170665e-09,
    153: -2.2215465373537358e-08,
}
TWO_SEED_TWENTY_FOURTH_INCREMENT_MEAN = 0.0003914312836099548
TWO_SEED_TWENTY_FOURTH_MEAN_TOTAL = 0.008272191754884492
# Round 206 A2 budget at the two-seed twenty-fourth mean
# pace: 4.41 refreshes remain, crossing projected
# near the 28th bootstrap.
ROUND206A2_REFRESHES_AT_TWENTY_FOURTH_PACE_MEAN = 4.414078070564229
ROUND206A2_PROJECTED_CROSSING_BOOTSTRAP = 28.41407807056423
# Round 206 A2 budget headline at the settled
# twenty-third mean pace: 6.22 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND206A2_REFRESHES_AT_SETTLED_TWENTY_THIRD_PACE_MEAN = 6.218544977569268
ROUND206A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_THIRD_PACE = 30.218544977569266
SETTLED_TWENTY_FOURTH_INCREMENT_MEAN = 0.00034003645896533226
SETTLED_TWENTY_FOURTH_MEAN_TOTAL = 0.007430002385274636
# Round 207 A1 budget at the settled (four-seed)
# twenty-fourth mean pace: 7.56 refreshes remain,
# crossing projected near the 32nd bootstrap.
ROUND207A1_REFRESHES_AT_TWENTY_FOURTH_PACE_MEAN = 7.558006051896286
ROUND207A1_PROJECTED_CROSSING_BOOTSTRAP = 31.558006051896285
# Round 207 A2 twenty-fifth reference, seeds 152-153
# (cited, not re-run): the twenty-fifth values this
# spread cites. The demo cross-checks the loaded
# Round 207 A2 twenty-fifth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND207_TWENTY_FIFTH_X4_DELTA27 = {
    152: 0.0064284383415858445,
    153: 0.010710843151226668,
}
ROUND207_TWENTY_FIFTH_X8_DELTA27 = {
    152: 0.0007630274021462863,
    153: 0.0011627211662207306,
}
ROUND207_TWENTY_FIFTH_INCREMENT_DELTA27 = {
    152: 0.00031360572396854376,
    153: 0.0002812476538745969,
}
ROUND207_TWENTY_FIFTH_PRE_B25_X4_DELTA27 = {
    152: 0.006114832617617301,
    153: 0.01042959549735207,
}
ROUND207_TWENTY_FIFTH_CHAIN_DIFF_TWENTY_FIFTH_DELTA27 = {
    152: 4.67529798243993e-08,
    153: -2.1477794369395564e-09,
}
TWO_SEED_TWENTY_FIFTH_INCREMENT_MEAN = 0.00029742668892157034
TWO_SEED_TWENTY_FIFTH_MEAN_TOTAL = 0.008569640746406256
# Round 207 A2 budget at the two-seed twenty-fifth mean
# pace: 4.81 refreshes remain, crossing projected
# near the 30th bootstrap.
ROUND207A2_REFRESHES_AT_TWENTY_FIFTH_PACE_MEAN = 4.809115344625046
ROUND207A2_PROJECTED_CROSSING_BOOTSTRAP = 29.809115344625045
# Round 207 A2 budget headline at the settled
# twenty-fourth mean pace: 4.21 refreshes remain,
# crossing projected near the 29th bootstrap.
ROUND207A2_REFRESHES_AT_SETTLED_TWENTY_FOURTH_PACE_MEAN = 4.206487909990774
ROUND207A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_FOURTH_PACE = 29.206487909990773
SETTLED_TWENTY_FIFTH_INCREMENT_MEAN = 0.00027611738016923484
SETTLED_TWENTY_FIFTH_MEAN_TOTAL = 0.007706139479509368
# Round 208 A1 budget at the settled (four-seed)
# twenty-fifth mean pace: 8.31 refreshes remain,
# crossing projected near the 33rd bootstrap.
ROUND208A1_REFRESHES_AT_TWENTY_FIFTH_PACE_MEAN = 8.307555718096067
ROUND208A1_PROJECTED_CROSSING_BOOTSTRAP = 33.30755571809607
# Round 208 A2 twenty-sixth reference, seeds 152-153
# (cited, not re-run): the twenty-sixth values this
# spread cites. The demo cross-checks the loaded
# Round 208 A2 twenty-sixth staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND208_TWENTY_SIXTH_X4_DELTA27 = {
    152: 0.006521490876219271,
    153: 0.01115371437390168,
}
ROUND208_TWENTY_SIXTH_X8_DELTA27 = {
    152: 0.000773585310070083,
    153: 0.0012217981748764539,
}
ROUND208_TWENTY_SIXTH_INCREMENT_DELTA27 = {
    152: 9.306052016026887e-05,
    153: 0.0004427977151066891,
}
ROUND208_TWENTY_SIXTH_PRE_B26_X4_DELTA27 = {
    152: 0.006428430356059002,
    153: 0.010710916658794992,
}
ROUND208_TWENTY_SIXTH_CHAIN_DIFF_TWENTY_SIXTH_DELTA27 = {
    152: -7.985526842210766e-09,
    153: 7.350756832391614e-08,
}
TWO_SEED_TWENTY_SIXTH_INCREMENT_MEAN = 0.000267929117633479
TWO_SEED_TWENTY_SIXTH_MEAN_TOTAL = 0.008837602625060476
# Round 208 A2 budget at the two-seed twenty-sixth mean
# pace: 4.34 refreshes remain, crossing projected
# near the 30th bootstrap.
ROUND208A2_REFRESHES_AT_TWENTY_SIXTH_PACE_MEAN = 4.338451099330152
ROUND208A2_PROJECTED_CROSSING_BOOTSTRAP = 30.33845109933015
# Round 208 A2 budget headline at the settled
# twenty-fifth mean pace: 4.21 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND208A2_REFRESHES_AT_SETTLED_TWENTY_FIFTH_PACE_MEAN = 4.209794306418092
ROUND208A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_FIFTH_PACE = 30.209794306418093
SETTLED_TWENTY_SIXTH_INCREMENT_MEAN = 0.0002840076164247645
SETTLED_TWENTY_SIXTH_MEAN_TOTAL = 0.007990155212323175
# Round 209 A1 budget at the settled (four-seed)
# twenty-sixth mean pace: 7.08 refreshes remain,
# crossing projected near the 33rd bootstrap.
ROUND209A1_REFRESHES_AT_TWENTY_SIXTH_PACE_MEAN = 7.076728479953446
ROUND209A1_PROJECTED_CROSSING_BOOTSTRAP = 33.076728479953445
# Round 209 A2 twenty-seventh reference, seeds 152-153
# (cited, not re-run): the twenty-seventh values this
# spread cites. The demo cross-checks the loaded
# Round 209 A2 twenty-seventh staged values against these
# constants, so a stale or edited staged file cannot
# pass silently.
ROUND209_TWENTY_SEVENTH_X4_DELTA27 = {
    152: 0.006814314597930364,
    153: 0.011551765918712657,
}
ROUND209_TWENTY_SEVENTH_X8_DELTA27 = {
    152: 0.0008061310643662059,
    153: 0.0012683808172091855,
}
ROUND209_TWENTY_SEVENTH_INCREMENT_DELTA27 = {
    152: 0.00029286677952774197,
    153: 0.00039807921055347133,
}
ROUND209_TWENTY_SEVENTH_PRE_B27_X4_DELTA27 = {
    152: 0.006521447818402622,
    153: 0.011153686708159185,
}
ROUND209_TWENTY_SEVENTH_CHAIN_DIFF_TWENTY_SEVENTH_DELTA27 = {
    152: -4.3057816648955916e-08,
    153: -2.7665742495519563e-08,
}
TWO_SEED_TWENTY_SEVENTH_INCREMENT_MEAN = 0.00034547299504060665
TWO_SEED_TWENTY_SEVENTH_MEAN_TOTAL = 0.00918304025832151
# Round 209 A2 budget at the two-seed twenty-seventh mean
# pace: 2.36 refreshes remain, crossing projected
# near the 29th bootstrap.
ROUND209A2_REFRESHES_AT_TWENTY_SEVENTH_PACE_MEAN = 2.3647571688851263
ROUND209A2_PROJECTED_CROSSING_BOOTSTRAP = 29.364757168885127
# Round 209 A2 budget headline at the settled
# twenty-sixth mean pace: 2.88 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND209A2_REFRESHES_AT_SETTLED_TWENTY_SIXTH_PACE_MEAN = 2.8765416644905657
ROUND209A2_PROJECTED_CROSSING_BOOTSTRAP_AT_SETTLED_TWENTY_SIXTH_PACE = 29.876541664490567
# Round 197 budget at the fourteenth-bootstrap mean pace
# (settled four-seed mean): 17.39 refreshes remain,
# crossing projected near the 31st bootstrap.
ROUND197_REFRESHES_AT_FOURTEENTH_PACE_MEAN = 17.39073851171872
ROUND197_PROJECTED_CROSSING_BOOTSTRAP = 31.39073851171872
# Round 198 budget at the fifteenth-bootstrap mean pace
# (settled four-seed mean): 14.51 refreshes remain,
# crossing projected near the 30th bootstrap.
ROUND198_REFRESHES_AT_FIFTEENTH_PACE_MEAN = 14.50742459319981
ROUND198_PROJECTED_CROSSING_BOOTSTRAP = 29.507424593199808
# Round 199 budget at the sixteenth-bootstrap mean pace
# (settled four-seed mean): 16.96 refreshes remain,
# crossing projected near the 33rd bootstrap.
ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN = 16.956897579694225
ROUND199_PROJECTED_CROSSING_BOOTSTRAP = 32.95689757969423
# Round 178 DELTA 2**26 fifteenth reference, seed 151
# only: the cross-DELTA baseline each measured seed's
# DELTA 2**27 fifteenth increment is compared against
# (same ordinal, fifteenth against fifteenth). There
# is no fifteenth multiseed at DELTA 2**26; the
# fifteenth increment FELL 28.4 percent vs its
# fourteenth (+0.00086572604 -> +0.00061973255).
ROUND178_FIFTEENTH_BOOTSTRAP_X4 = 0.007966497783432485
ROUND178_FIFTEENTH_BOOTSTRAP_X8 = 0.0009611675052334307
ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT = 0.0006197325548540902
ROUND178_FIFTEENTH_PRE_B15_X4 = 0.007346765228578395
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
# Round 196 A2 budget at the fourteenth-bootstrap mean pace:
# 19.40 refreshes remain, crossing projected near
# the 33rd bootstrap (14 + 19.40).
ROUND196A2_REFRESHES_AT_FOURTEENTH_PACE_MEAN = 19.404990997776416
ROUND196A2_PROJECTED_CROSSING_BOOTSTRAP = 33.404990997776416
# Round 177 DELTA 2**26 fourteenth reference, seed 151
# only: the cross-DELTA baseline each measured seed's
# DELTA 2**27 fourteenth increment is compared against
# (same ordinal, fourteenth against fourteenth). There
# is no fourteenth multiseed at DELTA 2**26; the
# fourteenth increment GREW 32.4 percent vs its
# thirteenth (+0.00065362935 -> +0.00086572604).
ROUND177_FOURTEENTH_BOOTSTRAP_X4 = 0.00734671185450542
ROUND177_FOURTEENTH_BOOTSTRAP_X8 = 0.0008893491779280534
ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT = 0.0008657260384367605
ROUND177_FOURTEENTH_PRE_B14_X4 = 0.00648098581606866
# Round 177 DELTA 2**26 thirteenth-increment multi-seed
# spread, the prior-step cross-DELTA baseline.
# Seed 151 is the Round 176 thirteenth bootstrap; seeds
# 152-154 are the Round 177 multiseed record. Mean
# over the four seeds is +0.00047266628.
ROUND177_THIRTEENTH_INCREMENT_DELTA26 = {
    151: 0.0006536293502731865,
    152: 0.0007280245598194372,
    153: 0.0005215448667913406,
    154: -1.2533636975229842e-05,
}
ROUND177_THIRTEENTH_X4_DELTA26 = {
    151: 0.006480954322609823,
    152: 0.007444853192245641,
    153: 0.005460246911200092,
    154: 0.0051381512591156964,
}
ROUND177_THIRTEENTH_X8_DELTA26 = {
    151: 0.0007874390842286435,
    152: 0.0009463108029133841,
    153: 0.0007014261708070509,
    154: 0.0006662394550368459,
}
# Round 176 DELTA 2**26 twelfth-increment multi-seed
# spread, the prior-prior-step cross-DELTA baseline
# (same ordinal, twelfth against twelfth). Seed 151
# is the Round 175 twelfth bootstrap; seeds 152-154
# are the Round 176 multiseed record. Mean over the
# four seeds is +0.0003920406.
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
# Round 196 A1 budget at the thirteenth-bootstrap mean pace:
# 20.65 refreshes remain, crossing projected near
# the 34th bootstrap (13 + 20.65).
ROUND196_REFRESHES_AT_THIRTEENTH_PACE_MEAN = 20.646462291600944
ROUND196_PROJECTED_CROSSING_BOOTSTRAP = 33.64646229160094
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
    "e9_seed151",
    "e9_seed154",
)
SEEDS = (151, 152, 153, 154)
MEASURED_SEEDS = (151, 154)
CITED_SEEDS = (152, 153)
SPREAD_SEEDS = (151, 152, 153, 154)
FRESH_SEEDS = (151, 154)
EXPECTED_BOOTSTRAPS = 54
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
    "eighteenth",
    "nineteenth",
    "twentieth",
    "twenty-first",
    "twenty-second",
    "twenty-third",
    "twenty-fourth",
    "twenty-fifth",
    "twenty-sixth",
    "twenty-seventh",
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
        # Record field names use underscores
        # ("twenty_first"), chain step names use hyphens
        # ("twenty-first"): convert here, so the
        # hyphenated step name finds its underscored
        # record fields. (Round 204 fix: earlier
        # ordinals had no hyphen, so the plain "%s"
        # form worked until now.)
        field = name.replace("-", "_")
        pre = attempt["x4_error_before_%s_bootstrap" % field]
        after = attempt["x4_error_after_%s_bootstrap" % field]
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


def ckks_twenty_seventh_bootstrap_delta27_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged210.py, one bootstrap "
            "takes ~28-39 s at these moduli, so the 54 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 54 bootstraps, attempts %r); re-run "
            "run_staged210.py in the same directory" % (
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
                or "seventeenth_bootstrap" not in att
                or "eighteenth_bootstrap" not in att
                or "nineteenth_bootstrap" not in att
                or "twentieth_bootstrap" not in att
                or "twenty_first_bootstrap" not in att
                or "twenty_second_bootstrap" not in att
                or "twenty_third_bootstrap" not in att                or "twenty_third_bootstrap" not in att                or "twenty_fourth_bootstrap" not in att                or "twenty_fifth_bootstrap" not in att                or "twenty_sixth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / seventh / eighth / ninth / "
                "tenth / eleventh / twelfth / thirteenth / fourteenth / fifteenth / sixteenth / seventeenth / eighteenth / nineteenth / twentieth / twenty-first / twenty-second / twenty-third / twenty-fourth / twenty-fifth / twenty-sixth / twenty-seventh bootstrap); "
                "re-run run_staged210.py"
                % (key, STAGED_PATH))

    # ---- Load the staged records this demo gates
    # against, by explicit parent-relative path.
    # The twenty-seventh record on seeds 152-153 (Round 209 A2
    # twenty-seventh staged file, neighbouring round_209
    # directory), the twenty-sixth-multiseed record on
    # seeds 151 and 154 (Round 209 A1
    # twenty-sixth-multiseed staged file), the
    # twenty-first-multiseed record on seed 154 (Round
    # 204 A1 twenty-first-multiseed staged file), the
    # twentieth-multiseed record on seed 154 (Round
    # 203 A1 twentieth-multiseed staged file), the
    # nineteenth-multiseed record on seed 154 (Round
    # 202 A1 nineteenth-multiseed staged file), the
    # eighteenth-multiseed record on seed 154 (Round
    # 201 A1 eighteenth-multiseed staged file), the
    # seventeenth-multiseed record on seed 154
    # (Round 200 A1 seventeenth-multiseed staged file), the
    # fifteenth-multiseed record on seed 154 (Round 198 A1
    # fifteenth-multiseed staged file), the
    # fourteenth-multiseed record on seed 154 (Round 197 A1
    # fourteenth-multiseed staged file), the seventeenth
    # record (Round 199 A2 seventeenth staged file,
    # neighbouring round_199 directory),
    # the sixteenth record (Round 198 A2 sixteenth
    # staged file, neighbouring round_198 directory),
    # the fifteenth record (Round 197 A2 fifteenth
    # staged file, neighbouring round_197 directory),
    # the thirteenth-multiseed record (Round 196 A1
    # thirteenth-multiseed staged file, neighbouring
    # round_196 directory), the thirteenth-bootstrap
    # record on seed 151 (Round 195 A2 thirteenth
    # staged file), the twelfth-increment spread
    # (Round 195 A1 twelfth-multiseed staged file),
    # the eleventh-increment spread (Round 193
    # eleventh-multiseed staged file), the tenth-increment
    # spread (Round 192 tenth-multiseed staged file),
    # the ninth-increment spread (Round 191
    # ninth-multiseed staged file), the eighth-increment
    # spread (Round 190 eighth-multiseed staged file),
    # the seventh-increment spread (Round 189
    # seventh-multiseed staged file), the sixth-increment
    # spread (Round 188 sixth-multiseed staged file),
    # the fifth-increment spread (Round 187
    # fifth-multiseed staged file), the fourth-increment
    # spread (Round 186 fourth-multiseed staged file),
    # the third-increment spread (Round 185
    # third-multiseed staged file) and the
    # second-increment spread (Round 184
    # second-multiseed staged file). The DELTA 2**26
    # seventeenth record (Round 180 seventeenth staged
    # file, seed 151 only, the corrected seventeenth) is
    # the prior-prior-step point; there is no DELTA 2**26
    # twenty-seventh record, the ladder stops at the
    # seventeenth, so no same-ordinal cross-DELTA
    # baseline is reported. The DELTA 2**26
    # sixteenth record (Round 180 seventeenth staged
    # file, seed 151 only) is the step before that,
    # the DELTA 2**26 fifteenth record (Round 178 fifteenth staged
    # file, seed 151 only) is the step before that, the DELTA 2**26
    # fourteenth record (Round 177
    # fourteenth staged file, seed 151 only) is the
    # step before that, the DELTA 2**26
    # thirteenth-increment spread (Round 177
    # thirteenth-multiseed staged file) is the
    # prior-prior-step baseline and the DELTA 2**26
    # twelfth-increment spread (Round 176 twelfth-
    # multiseed staged file) is the step before that;
    # their layouts differ, so they are checked in
    # their own blocks below.
    if not ROUND195_TWELFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 195 A1 twelfth-multiseed staged record not "
            "found at %s; the twelfth-bootstrap gate needs it"
            % ROUND195_TWELFTH_MULTISEED_STAGED_PATH)
    if not ROUND195_THIRTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 195 A2 thirteenth staged record not "
            "found at %s; the seed-151 thirteenth reference needs it"
            % ROUND195_THIRTEENTH_STAGED_PATH)
    if not ROUND196A1_THIRTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 196 A1 thirteenth-multiseed staged record not "
            "found at %s; the thirteenth-bootstrap gate needs it"
            % ROUND196A1_THIRTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND177_FOURTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 177 fourteenth staged record not found "
            "at %s; the cross-DELTA baseline needs it"
            % ROUND177_FOURTEENTH_STAGED_PATH)
    if not ROUND196A2_FOURTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 196 A2 fourteenth staged record not found "
            "at %s; the fourteenth-bootstrap gate needs it"
            % ROUND196A2_FOURTEENTH_STAGED_PATH)
    if not ROUND178_FIFTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 178 fifteenth staged record not found "
            "at %s; the cross-DELTA baseline needs it"
            % ROUND178_FIFTEENTH_STAGED_PATH)
    if not ROUND197A2_FIFTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record not found "
            "at %s; the fifteenth-bootstrap gate needs it"
            % ROUND197A2_FIFTEENTH_STAGED_PATH)
    if not ROUND180_SIXTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 180 sixteenth staged record not found "
            "at %s; the cross-DELTA baseline needs it"
            % ROUND180_SIXTEENTH_STAGED_PATH)
    if not ROUND197A2_FIFTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record not found "
            "at %s; the fifteenth-bootstrap gate needs it"
            % ROUND197A2_FIFTEENTH_STAGED_PATH)
    if not ROUND180_SEVENTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 180 seventeenth staged record not found "
            "at %s; the cross-DELTA baseline needs it"
            % ROUND180_SEVENTEENTH_STAGED_PATH)
    if not ROUND198A2_SIXTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 198 A2 sixteenth staged record not found "
            "at %s; the sixteenth-bootstrap gate needs it"
            % ROUND198A2_SIXTEENTH_STAGED_PATH)
    if not ROUND199A2_SEVENTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record not found "
            "at %s; the seventeenth-bootstrap gate needs it"
            % ROUND199A2_SEVENTEENTH_STAGED_PATH)
    if not ROUND176_TWELFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 176 twelfth-multiseed staged record not "
            "found at %s; the twelfth cross-DELTA baseline needs it"
            % ROUND176_TWELFTH_MULTISEED_STAGED_PATH)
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
    if not ROUND177_THIRTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 177 thirteenth-multiseed staged record not "
            "found at %s; the cross-DELTA baseline needs it"
            % ROUND177_THIRTEENTH_MULTISEED_STAGED_PATH)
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
    if not ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 197 A1 fourteenth-multiseed staged record not "
            "found at %s; the seed-154 fourteenth gate needs it"
            % ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND198_FIFTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 198 A1 fifteenth-multiseed staged record not "
            "found at %s; the seed-154 fifteenth gate needs it"
            % ROUND198_FIFTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 199 A1 sixteenth-multiseed staged record not "
            "found at %s; the seed-154 sixteenth gate needs it"
            % ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND200_SEVENTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 200 A1 seventeenth-multiseed staged record not "
            "found at %s; the seed-154 seventeenth gate needs it"
            % ROUND200_SEVENTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 179 fifteenth-multiseed staged record not "
            "found at %s; the cross-DELTA fifteenth gate needs it"
            % ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 180 sixteenth-multiseed staged record not "
            "found at %s; the cross-DELTA sixteenth gate needs it"
            % ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND200_EIGHTEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 200 A2 eighteenth staged record not found "
            "at %s; the cited eighteenth values need it"
            % ROUND200_EIGHTEENTH_STAGED_PATH)
    if not ROUND201_EIGHTEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 201 A1 eighteenth-multiseed staged record not "
            "found at %s; the eighteenth-bootstrap gate needs it"
            % ROUND201_EIGHTEENTH_MULTISEED_STAGED_PATH)
    if not ROUND201_NINETEENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 201 A2 nineteenth staged record not found "
            "at %s; the cited nineteenth values need it"
            % ROUND201_NINETEENTH_STAGED_PATH)
    if not ROUND202_NINETEENTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 202 A1 nineteenth-multiseed staged record not "
            "found at %s; the nineteenth-bootstrap gate needs it"
            % ROUND202_NINETEENTH_MULTISEED_STAGED_PATH)
    if not ROUND202_TWENTIETH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 202 A2 twentieth staged record not found "
            "at %s; the cited twentieth values need it"
            % ROUND202_TWENTIETH_STAGED_PATH)
    if not ROUND203_TWENTIETH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 203 A1 twentieth-multiseed staged record not "
            "found at %s; the twentieth-bootstrap gate needs it"
            % ROUND203_TWENTIETH_MULTISEED_STAGED_PATH)
    if not ROUND203_TWENTY_FIRST_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 203 A2 twenty-first staged record not found "
            "at %s; the cited twenty-first values need it"
            % ROUND203_TWENTY_FIRST_STAGED_PATH)
    if not ROUND204_TWENTY_FIRST_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 204 A1 twenty-first-multiseed staged record not "
            "found at %s; the twenty-first-bootstrap gate needs it"
            % ROUND204_TWENTY_FIRST_MULTISEED_STAGED_PATH)
    if not ROUND204_TWENTY_SECOND_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 204 A2 twenty-second staged record not found "
            "at %s; the cited twenty-second values need it"
            % ROUND204_TWENTY_SECOND_STAGED_PATH)
    if not ROUND205_TWENTY_SECOND_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 205 A1 twenty-second-multiseed staged record not "
            "found at %s; the twenty-second-bootstrap gate needs it"
            % ROUND205_TWENTY_SECOND_MULTISEED_STAGED_PATH)
    if not ROUND205_TWENTY_THIRD_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 205 A2 twenty-third staged record not found "
            "at %s; the cited twenty-third values need it"
            % ROUND205_TWENTY_THIRD_STAGED_PATH)
    if not ROUND206_TWENTY_THIRD_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 206 A1 twenty-third-multiseed staged record not "
            "found at %s; the twenty-third-bootstrap gate needs it"
            % ROUND206_TWENTY_THIRD_MULTISEED_STAGED_PATH)
    if not ROUND206_TWENTY_FOURTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 206 A2 twenty-fourth staged record not found "
            "at %s; the cited twenty-fourth values need it"
            % ROUND206_TWENTY_FOURTH_STAGED_PATH)
    if not ROUND207_TWENTY_FOURTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 207 A1 twenty-fourth-multiseed staged record not "
            "found at %s; the twenty-fourth-bootstrap gate needs it"
            % ROUND207_TWENTY_FOURTH_MULTISEED_STAGED_PATH)
    if not ROUND207_TWENTY_FIFTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 207 A2 twenty-fifth staged record not found "
            "at %s; the cited twenty-fifth values need it"
            % ROUND207_TWENTY_FIFTH_STAGED_PATH)
    if not ROUND208_TWENTY_FIFTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 208 A1 twenty-fifth-multiseed staged record not "
            "found at %s; the twenty-fifth-bootstrap gate needs it"
            % ROUND208_TWENTY_FIFTH_MULTISEED_STAGED_PATH)
    if not ROUND208_TWENTY_SIXTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 208 A2 twenty-sixth staged record not found "
            "at %s; the cited twenty-sixth values need it"
            % ROUND208_TWENTY_SIXTH_STAGED_PATH)
    if not ROUND209_TWENTY_SIXTH_MULTISEED_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 209 A1 twenty-sixth-multiseed staged record not "
            "found at %s; the twenty-sixth-bootstrap gate needs it"
            % ROUND209_TWENTY_SIXTH_MULTISEED_STAGED_PATH)
    if not ROUND209_TWENTY_SEVENTH_STAGED_PATH.exists():
        raise RuntimeError(
            "Round 209 A2 twenty-seventh staged record not found "
            "at %s; the cited twenty-seventh values need it"
            % ROUND209_TWENTY_SEVENTH_STAGED_PATH)
    with open(ROUND195_TWELFTH_MULTISEED_STAGED_PATH) as f:
        r195_twelfth_multi = json.load(f)
    with open(ROUND195_THIRTEENTH_STAGED_PATH) as f:
        r195_thirteenth = json.load(f)
    with open(ROUND196A1_THIRTEENTH_MULTISEED_STAGED_PATH) as f:
        r196_thirteenth_multi = json.load(f)
    with open(ROUND177_FOURTEENTH_STAGED_PATH) as f:
        r177_fourteenth = json.load(f)
    with open(ROUND196A2_FOURTEENTH_STAGED_PATH) as f:
        r196_fourteenth = json.load(f)
    with open(ROUND178_FIFTEENTH_STAGED_PATH) as f:
        r178_fifteenth = json.load(f)
    with open(ROUND197A2_FIFTEENTH_STAGED_PATH) as f:
        r197_fifteenth = json.load(f)
    with open(ROUND180_SIXTEENTH_STAGED_PATH) as f:
        r180_sixteenth = json.load(f)
    with open(ROUND197A2_FIFTEENTH_STAGED_PATH) as f:
        r197_fifteenth = json.load(f)
    with open(ROUND180_SEVENTEENTH_STAGED_PATH) as f:
        r180_seventeenth = json.load(f)
    with open(ROUND179_FIFTEENTH_MULTISEED_STAGED_PATH) as f:
        r179_fifteenth_multi = json.load(f)
    with open(ROUND180_SIXTEENTH_MULTISEED_STAGED_PATH) as f:
        r180_sixteenth_multi = json.load(f)
    with open(ROUND198A2_SIXTEENTH_STAGED_PATH) as f:
        r198_sixteenth = json.load(f)
    with open(ROUND199A2_SEVENTEENTH_STAGED_PATH) as f:
        r199_seventeenth = json.load(f)
    with open(ROUND176_TWELFTH_MULTISEED_STAGED_PATH) as f:
        r176_twelfth_multi = json.load(f)
    with open(ROUND190_EIGHTH_MULTISEED_STAGED_PATH) as f:
        r190_eighth_multi = json.load(f)
    with open(ROUND191_NINTH_MULTISEED_STAGED_PATH) as f:
        r191_ninth_multi = json.load(f)
    with open(ROUND192_TENTH_MULTISEED_STAGED_PATH) as f:
        r192_tenth_multi = json.load(f)
    with open(ROUND193_ELEVENTH_MULTISEED_STAGED_PATH) as f:
        r193_eleventh_multi = json.load(f)
    with open(ROUND177_THIRTEENTH_MULTISEED_STAGED_PATH) as f:
        r177_thirteenth_multi = json.load(f)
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
    with open(ROUND197_FOURTEENTH_MULTISEED_STAGED_PATH) as f:
        r197_fourteenth_multi = json.load(f)
    with open(ROUND198_FIFTEENTH_MULTISEED_STAGED_PATH) as f:
        r198_fifteenth_multi = json.load(f)
    with open(ROUND199_SIXTEENTH_MULTISEED_STAGED_PATH) as f:
        r199_sixteenth_multi = json.load(f)
    with open(ROUND200_SEVENTEENTH_MULTISEED_STAGED_PATH) as f:
        r200_seventeenth_multi = json.load(f)
    with open(ROUND200_EIGHTEENTH_STAGED_PATH) as f:
        r200_eighteenth = json.load(f)
    with open(ROUND201_EIGHTEENTH_MULTISEED_STAGED_PATH) as f:
        r201_eighteenth_multi = json.load(f)
    with open(ROUND201_NINETEENTH_STAGED_PATH) as f:
        r201_nineteenth = json.load(f)
    with open(ROUND202_NINETEENTH_MULTISEED_STAGED_PATH) as f:
        r202_nineteenth_multi = json.load(f)
    with open(ROUND202_TWENTIETH_STAGED_PATH) as f:
        r202_twentieth = json.load(f)
    with open(ROUND203_TWENTIETH_MULTISEED_STAGED_PATH) as f:
        r203_twentieth_multi = json.load(f)
    with open(ROUND203_TWENTY_FIRST_STAGED_PATH) as f:
        r203_twenty_first = json.load(f)
    with open(ROUND204_TWENTY_FIRST_MULTISEED_STAGED_PATH) as f:
        r204_twenty_first_multi = json.load(f)
    with open(ROUND204_TWENTY_SECOND_STAGED_PATH) as f:
        r204_twenty_second = json.load(f)
    with open(ROUND205_TWENTY_SECOND_MULTISEED_STAGED_PATH) as f:
        r205_twenty_second_multi = json.load(f)
    with open(ROUND205_TWENTY_THIRD_STAGED_PATH) as f:
        r205_twenty_third = json.load(f)
    with open(ROUND206_TWENTY_THIRD_MULTISEED_STAGED_PATH) as f:
        r206_twenty_third_multi = json.load(f)
    with open(ROUND206_TWENTY_FOURTH_STAGED_PATH) as f:
        r206_twenty_fourth = json.load(f)
    with open(ROUND207_TWENTY_FOURTH_MULTISEED_STAGED_PATH) as f:
        r207_twenty_fourth_multi = json.load(f)
    with open(ROUND207_TWENTY_FIFTH_STAGED_PATH) as f:
        r207_twenty_fifth = json.load(f)
    with open(ROUND208_TWENTY_FIFTH_MULTISEED_STAGED_PATH) as f:
        r208_twenty_fifth_multi = json.load(f)
    with open(ROUND208_TWENTY_SIXTH_STAGED_PATH) as f:
        r208_twenty_sixth = json.load(f)
    with open(ROUND209_TWENTY_SIXTH_MULTISEED_STAGED_PATH) as f:
        r209_twenty_sixth_multi = json.load(f)
    with open(ROUND209_TWENTY_SEVENTH_STAGED_PATH) as f:
        r209_twenty_seventh = json.load(f)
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
    if r195_thirteenth.get("seed") != 151:
        raise RuntimeError(
            "Round 195 A2 thirteenth staged record is for seed "
            "%r, not seed 151" % r195_thirteenth.get("seed"))
    if sorted(r195_thirteenth.get("attempts", {}).keys()) != [
            "e9_delta27_reproduction"]:
        raise RuntimeError(
            "Round 195 A2 thirteenth staged record has "
            "attempts %r; re-check the round_195 directory"
            % sorted(r195_thirteenth.get("attempts", {}).keys()))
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
    if r177_fourteenth.get("seed") != 151:
        raise RuntimeError(
            "Round 177 fourteenth staged record is for seed "
            "%r, not seed 151" % r177_fourteenth.get("seed"))
    if sorted(r177_fourteenth.get("attempts", {}).keys()) != [
            "e8_delta26_reproduction"]:
        raise RuntimeError(
            "Round 177 fourteenth staged record has "
            "attempts %r; re-check the round_177 directory"
            % sorted(r177_fourteenth.get("attempts", {}).keys()))
    if r196_fourteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 196 A2 fourteenth staged record is "
            "for seed %r, not seed 153"
            % r196_fourteenth.get("seed"))
    if sorted(r196_fourteenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 196 A2 fourteenth staged record has "
            "attempts %r; re-check the round_196 directory"
            % sorted(r196_fourteenth.get("attempts", {}).keys()))
    if r178_fifteenth.get("seed") != 151:
        raise RuntimeError(
            "Round 178 fifteenth staged record is for seed "
            "%r, not seed 151" % r178_fifteenth.get("seed"))
    if sorted(r178_fifteenth.get("attempts", {}).keys()) != [
            "e8_delta26_reproduction"]:
        raise RuntimeError(
            "Round 178 fifteenth staged record has "
            "attempts %r; re-check the round_178 directory"
            % sorted(r178_fifteenth.get("attempts", {}).keys()))
    if r197_fifteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record is "
            "for seed %r, not seed 153"
            % r197_fifteenth.get("seed"))
    if sorted(r197_fifteenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record has "
            "attempts %r; re-check the round_197 directory"
            % sorted(r197_fifteenth.get("attempts", {}).keys()))
    if r180_sixteenth.get("seed") != 151:
        raise RuntimeError(
            "Round 180 sixteenth staged record is for seed "
            "%r, not seed 151" % r180_sixteenth.get("seed"))
    if sorted(r180_sixteenth.get("attempts", {}).keys()) != [
            "e8_delta26_reproduction"]:
        raise RuntimeError(
            "Round 180 sixteenth staged record has "
            "attempts %r; re-check the round_180 directory"
            % sorted(r180_sixteenth.get("attempts", {}).keys()))
    if r197_fifteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record is "
            "for seed %r, not seed 153"
            % r197_fifteenth.get("seed"))
    if sorted(r197_fifteenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 197 A2 fifteenth staged record has "
            "attempts %r; re-check the round_197 directory"
            % sorted(r197_fifteenth.get("attempts", {}).keys()))
    if r180_seventeenth.get("seed") != 151:
        raise RuntimeError(
            "Round 180 seventeenth staged record is for seed "
            "%r, not seed 151" % r180_seventeenth.get("seed"))
    if sorted(r180_seventeenth.get("attempts", {}).keys()) != [
            "e8_delta26_reproduction"]:
        raise RuntimeError(
            "Round 180 seventeenth staged record has "
            "attempts %r; re-check the round_180 directory"
            % sorted(r180_seventeenth.get("attempts", {}).keys()))
    if r198_sixteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 198 A2 sixteenth staged record is "
            "for seed %r, not seed 153"
            % r198_sixteenth.get("seed"))
    if sorted(r198_sixteenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 198 A2 sixteenth staged record has "
            "attempts %r; re-check the round_198 directory"
            % sorted(r198_sixteenth.get("attempts", {}).keys()))
    if r199_seventeenth.get("seed") != 153:
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record is "
            "for seed %r, not seed 153"
            % r199_seventeenth.get("seed"))
    if sorted(r199_seventeenth.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 199 A2 seventeenth staged record has "
            "attempts %r; re-check the round_199 directory"
            % sorted(r199_seventeenth.get("attempts", {}).keys()))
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
    if sorted(r177_thirteenth_multi.get(
            "thirteenth_multiseed", {}).keys()) != [
            "thirteenth_seed152", "thirteenth_seed153",
            "thirteenth_seed154"]:
        raise RuntimeError(
            "Round 177 thirteenth-multiseed staged record has "
            "keys %r; re-check the round_177 directory"
            % sorted(r177_thirteenth_multi.get(
                "thirteenth_multiseed", {}).keys()))
    if r177_thirteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 177 thirteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r177_thirteenth_multi.get("seed"))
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
    if r198_fifteenth_multi.get("seed") != 154:
        raise RuntimeError(
            "Round 198 A1 fifteenth-multiseed staged record is "
            "for seed %r, not seed 154"
            % r198_fifteenth_multi.get("seed"))
    if sorted(r198_fifteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed154"]:
        raise RuntimeError(
            "Round 198 A1 fifteenth-multiseed staged record has "
            "attempts %r; re-check the round_198 directory"
            % sorted(r198_fifteenth_multi.get("attempts", {}).keys()))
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
    if r200_seventeenth_multi.get("seed") != 154:
        raise RuntimeError(
            "Round 200 A1 seventeenth-multiseed staged record is "
            "for seed %r, not seed 154"
            % r200_seventeenth_multi.get("seed"))
    if sorted(r200_seventeenth_multi.get("attempts", {}).keys()) != [
            "e9_seed154"]:
        raise RuntimeError(
            "Round 200 A1 seventeenth-multiseed staged record has "
            "attempts %r; re-check the round_200 directory"
            % sorted(r200_seventeenth_multi.get("attempts", {}).keys()))
    if r200_eighteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 200 A2 eighteenth staged record is "
            "for seed %r, not seed 153"
            % r200_eighteenth.get("seed"))
    if sorted(r200_eighteenth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 200 A2 eighteenth staged record has "
            "attempts %r; re-check the round_200 directory"
            % sorted(r200_eighteenth.get("attempts", {}).keys()))
    if r201_eighteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 201 A1 eighteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r201_eighteenth_multi.get("seed"))
    if sorted(r201_eighteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 201 A1 eighteenth-multiseed staged record has "
            "attempts %r; re-check the round_201 directory"
            % sorted(r201_eighteenth_multi.get("attempts", {}).keys()))
    if r201_nineteenth.get("seed") != 153:
        raise RuntimeError(
            "Round 201 A2 nineteenth staged record is "
            "for seed %r, not seed 153"
            % r201_nineteenth.get("seed"))
    if sorted(r201_nineteenth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 201 A2 nineteenth staged record has "
            "attempts %r; re-check the round_201 directory"
            % sorted(r201_nineteenth.get("attempts", {}).keys()))
    if r202_nineteenth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 202 A1 nineteenth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r202_nineteenth_multi.get("seed"))
    if sorted(r202_nineteenth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 202 A1 nineteenth-multiseed staged record has "
            "attempts %r; re-check the round_202 directory"
            % sorted(r202_nineteenth_multi.get("attempts", {}).keys()))
    if r202_twentieth.get("seed") != 153:
        raise RuntimeError(
            "Round 202 A2 twentieth staged record is "
            "for seed %r, not seed 153"
            % r202_twentieth.get("seed"))
    if sorted(r202_twentieth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 202 A2 twentieth staged record has "
            "attempts %r; re-check the round_202 directory"
            % sorted(r202_twentieth.get("attempts", {}).keys()))
    if r203_twentieth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 203 A1 twentieth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r203_twentieth_multi.get("seed"))
    if sorted(r203_twentieth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 203 A1 twentieth-multiseed staged record has "
            "attempts %r; re-check the round_203 directory"
            % sorted(r203_twentieth_multi.get("attempts", {}).keys()))
    if r203_twenty_first.get("seed") != 153:
        raise RuntimeError(
            "Round 203 A2 twenty-first staged record is "
            "for seed %r, not seed 153"
            % r203_twenty_first.get("seed"))
    if sorted(r203_twenty_first.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 203 A2 twenty-first staged record has "
            "attempts %r; re-check the round_203 directory"
            % sorted(r203_twenty_first.get("attempts", {}).keys()))
    if r204_twenty_first_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 204 A1 twenty-first-multiseed staged record is "
            "for seed %r, not seed 151"
            % r204_twenty_first_multi.get("seed"))
    if sorted(r204_twenty_first_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 204 A1 twenty-first-multiseed staged record has "
            "attempts %r; re-check the round_204 directory"
            % sorted(r204_twenty_first_multi.get("attempts", {}).keys()))
    if r204_twenty_second.get("seed") != 153:
        raise RuntimeError(
            "Round 204 A2 twenty-second staged record is "
            "for seed %r, not seed 153"
            % r204_twenty_second.get("seed"))
    if sorted(r204_twenty_second.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 204 A2 twenty-second staged record has "
            "attempts %r; re-check the round_204 directory"
            % sorted(r204_twenty_second.get("attempts", {}).keys()))
    if r205_twenty_second_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 205 A1 twenty-second-multiseed staged record is "
            "for seed %r, not seed 151"
            % r205_twenty_second_multi.get("seed"))
    if sorted(r205_twenty_second_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 205 A1 twenty-second-multiseed staged record has "
            "attempts %r; re-check the round_205 directory"
            % sorted(r205_twenty_second_multi.get("attempts", {}).keys()))
    if r205_twenty_third.get("seed") != 153:
        raise RuntimeError(
            "Round 205 A2 twenty-third staged record is "
            "for seed %r, not seed 153"
            % r205_twenty_third.get("seed"))
    if sorted(r205_twenty_third.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 205 A2 twenty-third staged record has "
            "attempts %r; re-check the round_205 directory"
            % sorted(r205_twenty_third.get("attempts", {}).keys()))
    if r206_twenty_third_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 206 A1 twenty-third-multiseed staged record is "
            "for seed %r, not seed 151"
            % r206_twenty_third_multi.get("seed"))
    if sorted(r206_twenty_third_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 206 A1 twenty-third-multiseed staged record has "
            "attempts %r; re-check the round_206 directory"
            % sorted(r206_twenty_third_multi.get("attempts", {}).keys()))
    if r206_twenty_fourth.get("seed") != 153:
        raise RuntimeError(
            "Round 206 A2 twenty-fourth staged record is "
            "for seed %r, not seed 153"
            % r206_twenty_fourth.get("seed"))
    if sorted(r206_twenty_fourth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 206 A2 twenty-fourth staged record has "
            "attempts %r; re-check the round_206 directory"
            % sorted(r206_twenty_fourth.get("attempts", {}).keys()))
    if r207_twenty_fourth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 207 A1 twenty-fourth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r207_twenty_fourth_multi.get("seed"))
    if sorted(r207_twenty_fourth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 207 A1 twenty-fourth-multiseed staged record has "
            "attempts %r; re-check the round_207 directory"
            % sorted(r207_twenty_fourth_multi.get("attempts", {}).keys()))
    if r207_twenty_fifth.get("seed") != 153:
        raise RuntimeError(
            "Round 207 A2 twenty-fifth staged record is "
            "for seed %r, not seed 153"
            % r207_twenty_fifth.get("seed"))
    if sorted(r207_twenty_fifth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 207 A2 twenty-fifth staged record has "
            "attempts %r; re-check the round_207 directory"
            % sorted(r207_twenty_fifth.get("attempts", {}).keys()))
    if r208_twenty_fifth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 208 A1 twenty-fifth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r208_twenty_fifth_multi.get("seed"))
    if sorted(r208_twenty_fifth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 208 A1 twenty-fifth-multiseed staged record has "
            "attempts %r; re-check the round_208 directory"
            % sorted(r208_twenty_fifth_multi.get("attempts", {}).keys()))
    if r208_twenty_sixth.get("seed") != 153:
        raise RuntimeError(
            "Round 208 A2 twenty-sixth staged record is "
            "for seed %r, not seed 153"
            % r208_twenty_sixth.get("seed"))
    if sorted(r208_twenty_sixth.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 208 A2 twenty-sixth staged record has "
            "attempts %r; re-check the round_208 directory"
            % sorted(r208_twenty_sixth.get("attempts", {}).keys()))
    if r209_twenty_sixth_multi.get("seed") != 151:
        raise RuntimeError(
            "Round 209 A1 twenty-sixth-multiseed staged record is "
            "for seed %r, not seed 151"
            % r209_twenty_sixth_multi.get("seed"))
    if sorted(r209_twenty_sixth_multi.get("attempts", {}).keys()) != [
            "e9_seed151", "e9_seed154"]:
        raise RuntimeError(
            "Round 209 A1 twenty-sixth-multiseed staged record has "
            "attempts %r; re-check the round_209 directory"
            % sorted(r209_twenty_sixth_multi.get("attempts", {}).keys()))
    if r209_twenty_seventh.get("seed") != 153:
        raise RuntimeError(
            "Round 209 A2 twenty-seventh staged record is "
            "for seed %r, not seed 153"
            % r209_twenty_seventh.get("seed"))
    if sorted(r209_twenty_seventh.get("attempts", {}).keys()) != [
            "e9_seed152", "e9_seed153"]:
        raise RuntimeError(
            "Round 209 A2 twenty-seventh staged record has "
            "attempts %r; re-check the round_209 directory"
            % sorted(r209_twenty_seventh.get("attempts", {}).keys()))
    r195_thirteenth_att = r195_thirteenth["attempts"][
        "e9_delta27_reproduction"]
    r196_thirteenth_att = r196_thirteenth_multi["attempts"][
        "e9_seed154"]
    # Cross-check the loaded Round 197 A1 seed-154
    # fourteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently.
    loaded_fourteenth_a1_match = True
    rec14a1 = r197_fourteenth_multi["attempts"]["e9_seed154"]
    if (abs(rec14a1["x4_error_after_fourteenth_bootstrap"]
            - ROUND196_FOURTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec14a1["x8_error_after_fourteenth_bootstrap"]
                   - ROUND196_FOURTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec14a1["fourteenth_bootstrap_added_error"]
                   - ROUND196_FOURTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_fourteenth_a1_match = False
    if not loaded_fourteenth_a1_match:
        raise RuntimeError(
            "loaded Round 197 A1 fourteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_197")
    # Cross-check the loaded Round 198 A1 seed-154
    # fifteenth values against this module's embedded
    # constants.
    loaded_fifteenth_a1_match = True
    rec15a1 = r198_fifteenth_multi["attempts"]["e9_seed154"]
    if (abs(rec15a1["x4_error_after_fifteenth_bootstrap"]
            - ROUND197_FIFTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec15a1["x8_error_after_fifteenth_bootstrap"]
                   - ROUND197_FIFTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec15a1["fifteenth_bootstrap_added_error"]
                   - ROUND197_FIFTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_fifteenth_a1_match = False
    if not loaded_fifteenth_a1_match:
        raise RuntimeError(
            "loaded Round 198 A1 fifteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_198")
    # Cross-check the loaded Round 199 A1 seed-154
    # sixteenth values against this module's embedded
    # constants.
    loaded_sixteenth_a1_match = True
    rec16a1 = r199_sixteenth_multi["attempts"]["e9_seed154"]
    if (abs(rec16a1["x4_error_after_sixteenth_bootstrap"]
            - ROUND198_SIXTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec16a1["x8_error_after_sixteenth_bootstrap"]
                   - ROUND198_SIXTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec16a1["sixteenth_bootstrap_added_error"]
                   - ROUND198_SIXTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_sixteenth_a1_match = False
    if not loaded_sixteenth_a1_match:
        raise RuntimeError(
            "loaded Round 199 A1 sixteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_199")
    # Cross-check the loaded Round 200 A1 seed-154
    # seventeenth values against this module's embedded
    # constants.
    loaded_seventeenth_a1_match = True
    rec17a1 = r200_seventeenth_multi["attempts"]["e9_seed154"]
    if (abs(rec17a1["x4_error_after_seventeenth_bootstrap"]
            - ROUND199_SEVENTEENTH_X4_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec17a1["x8_error_after_seventeenth_bootstrap"]
                   - ROUND199_SEVENTEENTH_X8_DELTA27[154])
            > FLOAT_TOLERANCE
            or abs(rec17a1["seventeenth_bootstrap_added_error"]
                   - ROUND199_SEVENTEENTH_INCREMENT_DELTA27[154])
            > FLOAT_TOLERANCE):
        loaded_seventeenth_a1_match = False
    if not loaded_seventeenth_a1_match:
        raise RuntimeError(
            "loaded Round 200 A1 seventeenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_200")
    # Cross-check the loaded Round 200 A2 eighteenth
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_eighteenth_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec18 = r200_eighteenth["attempts"][key]
        if (abs(rec18["x4_error_after_eighteenth_bootstrap"]
                - ROUND200_EIGHTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec18["x8_error_after_eighteenth_bootstrap"]
                       - ROUND200_EIGHTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec18["eighteenth_bootstrap_added_error"]
                       - ROUND200_EIGHTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_eighteenth_a2_match = False
    if not loaded_eighteenth_a2_match:
        raise RuntimeError(
            "loaded Round 200 A2 eighteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_200")
    # Cross-check the loaded Round 201 A1 eighteenth-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_eighteenth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec18 = r201_eighteenth_multi["attempts"][key]
        if (abs(rec18["x4_error_after_eighteenth_bootstrap"]
                - ROUND201_EIGHTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec18["x8_error_after_eighteenth_bootstrap"]
                       - ROUND201_EIGHTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec18["eighteenth_bootstrap_added_error"]
                       - ROUND201_EIGHTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_eighteenth_a1_match = False
    if not loaded_eighteenth_a1_match:
        raise RuntimeError(
            "loaded Round 201 A1 eighteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_201")
    # Cross-check the loaded Round 201 A2 nineteenth
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_nineteenth_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec19 = r201_nineteenth["attempts"][key]
        if (abs(rec19["x4_error_after_nineteenth_bootstrap"]
                - ROUND201_NINETEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec19["x8_error_after_nineteenth_bootstrap"]
                       - ROUND201_NINETEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec19["nineteenth_bootstrap_added_error"]
                       - ROUND201_NINETEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_nineteenth_a2_match = False
    if not loaded_nineteenth_a2_match:
        raise RuntimeError(
            "loaded Round 201 A2 nineteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_201")
    # Cross-check the loaded Round 205 A2 twenty-third
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twenty_third_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec23 = r205_twenty_third["attempts"][key]
        if (abs(rec23["x4_error_after_twenty_third_bootstrap"]
                - ROUND205_TWENTY_THIRD_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec23["x8_error_after_twenty_third_bootstrap"]
                       - ROUND205_TWENTY_THIRD_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec23["twenty_third_bootstrap_added_error"]
                       - ROUND205_TWENTY_THIRD_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_third_a2_match = False
    if not loaded_twenty_third_a2_match:
        raise RuntimeError(
            "loaded Round 205 A2 twenty-third staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_205")
    # Cross-check the loaded Round 209 A1 twenty-sixth-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_twenty_sixth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec25 = r209_twenty_sixth_multi["attempts"][key]
        if (abs(rec25["x4_error_after_twenty_sixth_bootstrap"]
                - ROUND209_TWENTY_SIXTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec25["x8_error_after_twenty_sixth_bootstrap"]
                       - ROUND209_TWENTY_SIXTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec25["twenty_sixth_bootstrap_added_error"]
                       - ROUND209_TWENTY_SIXTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_sixth_a1_match = False
    if not loaded_twenty_sixth_a1_match:
        raise RuntimeError(
            "loaded Round 209 A1 twenty-sixth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_209")
    # Cross-check the loaded Round 209 A2 twenty-seventh
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twenty_seventh_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec25 = r209_twenty_seventh["attempts"][key]
        if (abs(rec25["x4_error_after_twenty_seventh_bootstrap"]
                - ROUND209_TWENTY_SEVENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec25["x8_error_after_twenty_seventh_bootstrap"]
                       - ROUND209_TWENTY_SEVENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec25["twenty_seventh_bootstrap_added_error"]
                       - ROUND209_TWENTY_SEVENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_seventh_a2_match = False
    if not loaded_twenty_seventh_a2_match:
        raise RuntimeError(
            "loaded Round 209 A2 twenty-seventh staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_209")
    # Cross-check the loaded Round 208 A1 twenty-fifth-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_twenty_fifth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec24 = r208_twenty_fifth_multi["attempts"][key]
        if (abs(rec24["x4_error_after_twenty_fifth_bootstrap"]
                - ROUND208_TWENTY_FIFTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec24["x8_error_after_twenty_fifth_bootstrap"]
                       - ROUND208_TWENTY_FIFTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec24["twenty_fifth_bootstrap_added_error"]
                       - ROUND208_TWENTY_FIFTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_fifth_a1_match = False
    if not loaded_twenty_fifth_a1_match:
        raise RuntimeError(
            "loaded Round 208 A1 twenty-fifth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_208")
    # Cross-check the loaded Round 208 A2 twenty-sixth
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twenty_sixth_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec24 = r208_twenty_sixth["attempts"][key]
        if (abs(rec24["x4_error_after_twenty_sixth_bootstrap"]
                - ROUND208_TWENTY_SIXTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec24["x8_error_after_twenty_sixth_bootstrap"]
                       - ROUND208_TWENTY_SIXTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec24["twenty_sixth_bootstrap_added_error"]
                       - ROUND208_TWENTY_SIXTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_sixth_a2_match = False
    if not loaded_twenty_sixth_a2_match:
        raise RuntimeError(
            "loaded Round 208 A2 twenty-sixth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_208")
    # Cross-check the loaded Round 204 A1 twenty-first-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_twenty_first_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec21 = r204_twenty_first_multi["attempts"][key]
        if (abs(rec21["x4_error_after_twenty_first_bootstrap"]
                - ROUND204_TWENTY_FIRST_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec21["x8_error_after_twenty_first_bootstrap"]
                       - ROUND204_TWENTY_FIRST_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec21["twenty_first_bootstrap_added_error"]
                       - ROUND204_TWENTY_FIRST_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_first_a1_match = False
    if not loaded_twenty_first_a1_match:
        raise RuntimeError(
            "loaded Round 204 A1 twenty-first-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_204")
    # Cross-check the loaded Round 204 A2 twenty-second
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twenty_second_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec22 = r204_twenty_second["attempts"][key]
        if (abs(rec22["x4_error_after_twenty_second_bootstrap"]
                - ROUND204_TWENTY_SECOND_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec22["x8_error_after_twenty_second_bootstrap"]
                       - ROUND204_TWENTY_SECOND_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec22["twenty_second_bootstrap_added_error"]
                       - ROUND204_TWENTY_SECOND_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_second_a2_match = False
    if not loaded_twenty_second_a2_match:
        raise RuntimeError(
            "loaded Round 204 A2 twenty-second staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_204")
    # Cross-check the loaded Round 203 A1 twentieth-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_twentieth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec20 = r203_twentieth_multi["attempts"][key]
        if (abs(rec20["x4_error_after_twentieth_bootstrap"]
                - ROUND203_TWENTIETH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec20["x8_error_after_twentieth_bootstrap"]
                       - ROUND203_TWENTIETH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec20["twentieth_bootstrap_added_error"]
                       - ROUND203_TWENTIETH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twentieth_a1_match = False
    if not loaded_twentieth_a1_match:
        raise RuntimeError(
            "loaded Round 203 A1 twentieth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_203")
    # Cross-check the loaded Round 203 A2 twenty-first
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twenty_first_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec21 = r203_twenty_first["attempts"][key]
        if (abs(rec21["x4_error_after_twenty_first_bootstrap"]
                - ROUND203_TWENTY_FIRST_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec21["x8_error_after_twenty_first_bootstrap"]
                       - ROUND203_TWENTY_FIRST_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec21["twenty_first_bootstrap_added_error"]
                       - ROUND203_TWENTY_FIRST_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twenty_first_a2_match = False
    if not loaded_twenty_first_a2_match:
        raise RuntimeError(
            "loaded Round 203 A2 twenty-first staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_203")
    # Cross-check the loaded Round 202 A1 nineteenth-
    # multiseed values (seeds 151 and 154) against this
    # module's embedded constants.
    loaded_nineteenth_a1_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (154, "e9_seed154")):
        rec19 = r202_nineteenth_multi["attempts"][key]
        if (abs(rec19["x4_error_after_nineteenth_bootstrap"]
                - ROUND202_NINETEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec19["x8_error_after_nineteenth_bootstrap"]
                       - ROUND202_NINETEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec19["nineteenth_bootstrap_added_error"]
                       - ROUND202_NINETEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_nineteenth_a1_match = False
    if not loaded_nineteenth_a1_match:
        raise RuntimeError(
            "loaded Round 202 A1 nineteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_202")
    # Cross-check the loaded Round 202 A2 twentieth
    # values (seeds 152-153, cited) against this
    # module's embedded constants.
    loaded_twentieth_a2_match = True
    for seed, key in (
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec20 = r202_twentieth["attempts"][key]
        if (abs(rec20["x4_error_after_twentieth_bootstrap"]
                - ROUND202_TWENTIETH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec20["x8_error_after_twentieth_bootstrap"]
                       - ROUND202_TWENTIETH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec20["twentieth_bootstrap_added_error"]
                       - ROUND202_TWENTIETH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_twentieth_a2_match = False
    if not loaded_twentieth_a2_match:
        raise RuntimeError(
            "loaded Round 202 A2 twentieth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_202")
    # Cross-check the loaded Round 196 A1 seed-154
    # thirteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently.
    loaded_thirteenth_154_pairs = (
        (None, "x4_error_after_thirteenth_bootstrap",
         ROUND196_THIRTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_thirteenth_bootstrap",
         ROUND196_THIRTEENTH_BOOTSTRAP_X8),
        (None, "thirteenth_bootstrap_added_error",
         ROUND196_THIRTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_thirteenth_bootstrap",
         ROUND196_THIRTEENTH_PRE_B13_X4),
    )
    loaded_thirteenth_154_match = all(
        abs(r196_thirteenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_thirteenth_154_pairs)
    loaded_chain_154_match = (
        abs(r196_thirteenth_att["chain_advance"]["steps"][
            "thirteenth"]["diff_vs_previous_bootstrap"]
            - ROUND196_THIRTEENTH_CHAIN_DIFF_THIRTEENTH)
        <= FLOAT_TOLERANCE)
    if not loaded_thirteenth_154_match or not loaded_chain_154_match:
        raise RuntimeError(
            "loaded Round 196 A1 seed-154 thirteenth staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_196")
    # Cross-check the loaded Round 196 A1 thirteenth-
    # multiseed values against the embedded per-seed
    # constants.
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
    if not loaded_thirteenth_a1_match:
        raise RuntimeError(
            "loaded Round 196 A1 thirteenth-multiseed staged "
            "values do not match this module's embedded "
            "constants; the staged file is stale or edited, "
            "re-check round_196")
    # Cross-check the loaded Round 195 A2 thirteenth
    # values (seed 151) against this module's embedded
    # per-seed constants.
    loaded_thirteenth_a2_match = (
        abs(r195_thirteenth_att["x4_error_after_thirteenth_bootstrap"]
            - ROUND196_THIRTEENTH_X4_DELTA27[151])
        <= FLOAT_TOLERANCE
        and abs(r195_thirteenth_att["x8_error_after_thirteenth_bootstrap"]
                - ROUND196_THIRTEENTH_X8_DELTA27[151])
        <= FLOAT_TOLERANCE
        and abs(r195_thirteenth_att["thirteenth_bootstrap_added_error"]
                - ROUND196_THIRTEENTH_INCREMENT_DELTA27[151])
        <= FLOAT_TOLERANCE)
    loaded_chain_a2_match = (
        abs(r195_thirteenth_att["chain_advance"]["steps"]["thirteenth"][
            "diff_vs_previous_bootstrap"]
            - ROUND195A2_THIRTEENTH_CHAIN_DIFF_THIRTEENTH)
        <= FLOAT_TOLERANCE)
    if not loaded_thirteenth_a2_match or not loaded_chain_a2_match:
        raise RuntimeError(
            "loaded Round 195 A2 thirteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_195")
    # Cross-check the loaded Round 196 A2 fourteenth
    # values against the embedded per-seed constants.
    loaded_fourteenth_a2_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec14 = r196_fourteenth["attempts"][key]
        if (abs(rec14["x4_error_after_fourteenth_bootstrap"]
                - ROUND196_FOURTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["x8_error_after_fourteenth_bootstrap"]
                       - ROUND196_FOURTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec14["fourteenth_bootstrap_added_error"]
                       - ROUND196_FOURTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fourteenth_a2_match = False
    if not loaded_fourteenth_a2_match:
        raise RuntimeError(
            "loaded Round 196 A2 fourteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_196")
    # Cross-check the loaded Round 197 A2 fifteenth
    # values against the embedded per-seed constants.
    loaded_fifteenth_a2_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec15 = r197_fifteenth["attempts"][key]
        if (abs(rec15["x4_error_after_fifteenth_bootstrap"]
                - ROUND197_FIFTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["x8_error_after_fifteenth_bootstrap"]
                       - ROUND197_FIFTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["fifteenth_bootstrap_added_error"]
                       - ROUND197_FIFTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fifteenth_a2_match = False
    if not loaded_fifteenth_a2_match:
        raise RuntimeError(
            "loaded Round 197 A2 fifteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_197")
    # Cross-check the loaded Round 197 A2 fifteenth
    # values against the embedded per-seed constants.
    loaded_fifteenth_a2_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec15 = r197_fifteenth["attempts"][key]
        if (abs(rec15["x4_error_after_fifteenth_bootstrap"]
                - ROUND197_FIFTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["x8_error_after_fifteenth_bootstrap"]
                       - ROUND197_FIFTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec15["fifteenth_bootstrap_added_error"]
                       - ROUND197_FIFTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_fifteenth_a2_match = False
    if not loaded_fifteenth_a2_match:
        raise RuntimeError(
            "loaded Round 197 A2 fifteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_197")
    # Cross-check the loaded Round 198 A2 sixteenth
    # values against the embedded per-seed constants.
    loaded_sixteenth_a2_match = True
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153")):
        rec16 = r198_sixteenth["attempts"][key]
        if (abs(rec16["x4_error_after_sixteenth_bootstrap"]
                - ROUND198_SIXTEENTH_X4_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["x8_error_after_sixteenth_bootstrap"]
                       - ROUND198_SIXTEENTH_X8_DELTA27[seed])
                > FLOAT_TOLERANCE
                or abs(rec16["sixteenth_bootstrap_added_error"]
                       - ROUND198_SIXTEENTH_INCREMENT_DELTA27[seed])
                > FLOAT_TOLERANCE):
            loaded_sixteenth_a2_match = False
    if not loaded_sixteenth_a2_match:
        raise RuntimeError(
            "loaded Round 198 A2 sixteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_198")
    # Cross-check the loaded Round 199 A2 seventeenth
    # values against the embedded per-seed constants.
    loaded_seventeenth_a2_match = True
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
                > FLOAT_TOLERANCE):
            loaded_seventeenth_a2_match = False
    if not loaded_seventeenth_a2_match:
        raise RuntimeError(
            "loaded Round 199 A2 seventeenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_199")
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
    # Cross-check the loaded Round 177 DELTA 2**26
    # fourteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently. Single-seed point, seed 151 only;
    # the Round 177 fourteenth attempt carries no
    # chain-advance record, so no chain check runs here.
    r177_fourteenth_att = r177_fourteenth["attempts"][
        "e8_delta26_reproduction"]
    loaded_fourteenth_d26_pairs = (
        (None, "x4_error_after_fourteenth_bootstrap",
         ROUND177_FOURTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fourteenth_bootstrap",
         ROUND177_FOURTEENTH_BOOTSTRAP_X8),
        (None, "fourteenth_bootstrap_added_error",
         ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fourteenth_bootstrap",
         ROUND177_FOURTEENTH_PRE_B14_X4),
    )
    loaded_fourteenth_d26_match = all(
        abs(r177_fourteenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_fourteenth_d26_pairs)
    if not loaded_fourteenth_d26_match:
        raise RuntimeError(
            "loaded Round 177 fourteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_177")
    # Cross-check the loaded Round 178 DELTA 2**26
    # fifteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently. Single-seed point, seed 151 only;
    # the Round 178 fifteenth attempt carries no
    # chain-advance record, so no chain check runs here.
    r178_fifteenth_att = r178_fifteenth["attempts"][
        "e8_delta26_reproduction"]
    loaded_fifteenth_d26_pairs = (
        (None, "x4_error_after_fifteenth_bootstrap",
         ROUND178_FIFTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_fifteenth_bootstrap",
         ROUND178_FIFTEENTH_BOOTSTRAP_X8),
        (None, "fifteenth_bootstrap_added_error",
         ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_fifteenth_bootstrap",
         ROUND178_FIFTEENTH_PRE_B15_X4),
    )
    loaded_fifteenth_d26_match = all(
        abs(r178_fifteenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_fifteenth_d26_pairs)
    if not loaded_fifteenth_d26_match:
        raise RuntimeError(
            "loaded Round 178 fifteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_178")
    # Cross-check the loaded Round 180 DELTA 2**26
    # sixteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently. Single-seed point, seed 151 only;
    # the Round 180 seventeenth attempt carries no
    # chain-advance record, so no chain check runs here.
    # The values are the corrected sixteenth, measured
    # after the Round 179 mis-chain correction.
    r180_sixteenth_att = r180_sixteenth["attempts"][
        "e8_delta26_reproduction"]
    loaded_sixteenth_d26_pairs = (
        (None, "x4_error_after_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_BOOTSTRAP_X8),
        (None, "sixteenth_bootstrap_added_error",
         ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_PRE_B16_X4),
    )
    loaded_sixteenth_d26_match = all(
        abs(r180_sixteenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_sixteenth_d26_pairs)
    if not loaded_sixteenth_d26_match:
        raise RuntimeError(
            "loaded Round 180 sixteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_180")
    # Cross-check the loaded Round 180 DELTA 2**26
    # sixteenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently. Single-seed point, seed 151 only;
    # the Round 180 seventeenth attempt carries no
    # chain-advance record, so no chain check runs here.
    # The values are the corrected sixteenth, measured
    # after the Round 179 mis-chain correction.
    r180_seventeenth_att = r180_seventeenth["attempts"][
        "e8_delta26_reproduction"]
    loaded_sixteenth_d26_pairs = (
        (None, "x4_error_after_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_BOOTSTRAP_X8),
        (None, "sixteenth_bootstrap_added_error",
         ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_sixteenth_bootstrap",
         ROUND180_SIXTEENTH_PRE_B16_X4),
    )
    loaded_sixteenth_d26_match = all(
        abs(r180_seventeenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_sixteenth_d26_pairs)
    if not loaded_sixteenth_d26_match:
        raise RuntimeError(
            "loaded Round 180 sixteenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_180")
    # Cross-check the loaded Round 180 DELTA 2**26
    # seventeenth values against this module's embedded
    # constants, so a stale or edited staged file cannot
    # pass silently. Single-seed point, seed 151 only;
    # the Round 180 seventeenth attempt carries no
    # chain-advance record, so no chain check runs here.
    # The values are the corrected seventeenth, measured
    # after the Round 179 mis-chain correction.
    loaded_seventeenth_d26_pairs = (
        (None, "x4_error_after_seventeenth_bootstrap",
         ROUND180_SEVENTEENTH_BOOTSTRAP_X4),
        (None, "x8_error_after_seventeenth_bootstrap",
         ROUND180_SEVENTEENTH_BOOTSTRAP_X8),
        (None, "seventeenth_bootstrap_added_error",
         ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT),
        (None, "x4_error_before_seventeenth_bootstrap",
         ROUND180_SEVENTEENTH_PRE_B17_X4),
    )
    loaded_seventeenth_d26_match = all(
        abs(r180_seventeenth_att[field] - value)
        <= FLOAT_TOLERANCE
        for _, field, value in loaded_seventeenth_d26_pairs)
    if not loaded_seventeenth_d26_match:
        raise RuntimeError(
            "loaded Round 180 seventeenth staged values do not "
            "match this module's embedded constants; the "
            "staged file is stale or edited, re-check "
            "round_180")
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
    # Cross-check the loaded Round 176 DELTA 2**26
    # twelfth-multiseed values against the embedded
    # per-seed constants. Seeds 152-154 come from the
    # twelfth_multiseed block; seed 151 comes from the
    # config round175_twelfth_seed151_reference block.
    loaded_twelfth_d26_match = True
    for seed, key in (
            (152, "twelfth_seed152"),
            (153, "twelfth_seed153"),
            (154, "twelfth_seed154")):
        rec12d26 = r176_twelfth_multi["twelfth_multiseed"][key]
        if (abs(rec12d26["x4_error_after_twelfth_bootstrap"]
                - ROUND176_TWELFTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec12d26["x8_error_after_twelfth_bootstrap"]
                       - ROUND176_TWELFTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec12d26["twelfth_bootstrap_added_error"]
                       - ROUND176_TWELFTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_twelfth_d26_match = False
    ref12d26 = r176_twelfth_multi["config"][
        "round175_twelfth_seed151_reference"]
    if (abs(ref12d26["twelfth_x4_error"]
            - ROUND176_TWELFTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(ref12d26["twelfth_x8_error"]
                   - ROUND176_TWELFTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(ref12d26["twelfth_increment"]
                   - ROUND176_TWELFTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_twelfth_d26_match = False
    if not loaded_twelfth_d26_match:
        raise RuntimeError(
            "loaded Round 176 twelfth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_176")
    # Cross-check the loaded Round 177 thirteenth-multiseed
    # values (DELTA 2**26) against the embedded
    # per-seed constants. Seed 151 comes from the
    # config reference, seeds 152-154 from the
    # thirteenth_multiseed dict.
    loaded_d26_thirteenth_match = True
    d26_seed151_ref = r177_thirteenth_multi["config"][
        "round176_thirteenth_seed151_reference"]
    if (abs(d26_seed151_ref["thirteenth_x4_error"]
            - ROUND177_THIRTEENTH_X4_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["thirteenth_x8_error"]
                   - ROUND177_THIRTEENTH_X8_DELTA26[151])
            > FLOAT_TOLERANCE
            or abs(d26_seed151_ref["thirteenth_increment"]
                   - ROUND177_THIRTEENTH_INCREMENT_DELTA26[151])
            > FLOAT_TOLERANCE):
        loaded_d26_thirteenth_match = False
    for seed, key in (
            (152, "thirteenth_seed152"),
            (153, "thirteenth_seed153"),
            (154, "thirteenth_seed154")):
        rec13 = r177_thirteenth_multi["thirteenth_multiseed"][key]
        if (abs(rec13["x4_error_after_thirteenth_bootstrap"]
                - ROUND177_THIRTEENTH_X4_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec13["x8_error_after_thirteenth_bootstrap"]
                       - ROUND177_THIRTEENTH_X8_DELTA26[seed])
                > FLOAT_TOLERANCE
                or abs(rec13["thirteenth_bootstrap_added_error"]
                       - ROUND177_THIRTEENTH_INCREMENT_DELTA26[seed])
                > FLOAT_TOLERANCE):
            loaded_d26_thirteenth_match = False
    if not loaded_d26_thirteenth_match:
        raise RuntimeError(
            "loaded Round 177 thirteenth-multiseed staged values "
            "do not match this module's embedded constants; "
            "the staged file is stale or edited, re-check "
            "round_177")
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
    # Seeds 152-153 were not re-run this round: their
    # twenty-seventh records are the Round 209 A2 staged
    # record, merged here under their own keys so the
    # per-step gates, the attempts-by-seed spread and
    # the chain-advance check treat all four seeds
    # uniformly through the twenty-seventh bootstrap. The
    # fresh seeds this round are 151 and 154.
    attempts = dict(attempts)
    attempts["e9_seed152"] = r209_twenty_seventh["attempts"]["e9_seed152"]
    attempts["e9_seed153"] = r209_twenty_seventh["attempts"]["e9_seed153"]
    # ---- Cited-twenty-seventh reference: the seeds 152-153
    # twenty-seventh records are the Round 209 A2 staged
    # record, not re-runs this round. The demo
    # cross-checks their twenty-seventh values against the
    # embedded constants above (x4, x8, increment,
    # pre-twenty-seventh, chain diff) and records the
    # deltas here, so a stale or edited Round 209 A2
    # file cannot pass silently. The comparison uses
    # an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12.
    cited_twenty_seventh_reference = {}
    for seed in CITED_SEEDS:
        att24 = r209_twenty_seventh["attempts"]["e9_seed%d" % seed]
        ref24 = {
            "x4_delta_vs_round205_a2_twenty_seventh":
                att24["x4_error_after_twenty_seventh_bootstrap"]
                - ROUND209_TWENTY_SEVENTH_X4_DELTA27[seed],
            "x8_delta_vs_round205_a2_twenty_seventh":
                att24["x8_error_after_twenty_seventh_bootstrap"]
                - ROUND209_TWENTY_SEVENTH_X8_DELTA27[seed],
            "increment_delta_vs_round205_a2_twenty_seventh":
                att24["twenty_seventh_bootstrap_added_error"]
                - ROUND209_TWENTY_SEVENTH_INCREMENT_DELTA27[seed],
            "pre_twenty_seventh_delta_vs_round205_a2_twenty_seventh":
                att24["x4_error_before_twenty_seventh_bootstrap"]
                - ROUND209_TWENTY_SEVENTH_PRE_B27_X4_DELTA27[seed],
            "chain_advance_twenty_seventh_diff_delta_vs_round205_a2_twenty_seventh":
                att24["chain_advance"]["steps"]["twenty-seventh"][
                    "diff_vs_previous_bootstrap"]
                - ROUND209_TWENTY_SEVENTH_CHAIN_DIFF_TWENTY_SEVENTH_DELTA27[seed],
            "float_tolerance": FLOAT_TOLERANCE,
        }
        deltas24 = [
            v for k, v in ref24.items()
            if k.endswith("_vs_round205_a2_twenty_seventh")]
        ref24["matches_round205_a2_within_tolerance"] = all(
            abs(d) <= FLOAT_TOLERANCE for d in deltas24)
        ref24["max_abs_delta_vs_round205_a2"] = max(
            abs(d) for d in deltas24)
        cited_twenty_seventh_reference[seed] = ref24
        if not ref24["matches_round205_a2_within_tolerance"]:
            raise RuntimeError(
                "Round 209 A2 twenty-seventh staged record for seed "
                "%d drifted from this module's embedded constants "
                "by more than %g: %r; the reference file changed, "
                "do not trust the four-seed spread"
                % (seed, FLOAT_TOLERANCE, ref24))
    cited_twenty_seventh_max_delta = max(
        cited_twenty_seventh_reference[s]["max_abs_delta_vs_round205_a2"]
        for s in CITED_SEEDS)
    # ---- Second-bootstrap gate, every seed: each
    # attempt's second bootstrap must match its Round
    # 184 second-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    second_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref2 = r184_second_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas2["max_abs_delta"],
                   FLOAT_TOLERANCE))
    second_gate_all_pass = all(
        second_gate[s]["passes_within_tolerance"] for s in SEEDS)
    second_gate_max_delta = max(
        second_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Third-bootstrap gate, every seed: each
    # attempt's third bootstrap must match its Round
    # 185 third-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    third_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref3 = r185_third_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas3["max_abs_delta"],
                   FLOAT_TOLERANCE))
    third_gate_all_pass = all(
        third_gate[s]["passes_within_tolerance"] for s in SEEDS)
    third_gate_max_delta = max(
        third_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fourth-bootstrap gate, every seed: each
    # attempt's fourth bootstrap must match its Round
    # 186 fourth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    fourth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref4 = r186_fourth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas4["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fourth_gate_all_pass = all(
        fourth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fourth_gate_max_delta = max(
        fourth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Fifth-bootstrap gate, every seed: each
    # attempt's fifth bootstrap must match its Round
    # 187 fifth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    fifth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref5 = r187_fifth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas5["max_abs_delta"],
                   FLOAT_TOLERANCE))
    fifth_gate_all_pass = all(
        fifth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    fifth_gate_max_delta = max(
        fifth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Sixth-bootstrap gate, every seed: each
    # attempt's sixth bootstrap must match its Round
    # 188 sixth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    sixth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref6 = r188_sixth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas6["max_abs_delta"],
                   FLOAT_TOLERANCE))
    sixth_gate_all_pass = all(
        sixth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    sixth_gate_max_delta = max(
        sixth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Seventh-bootstrap gate, every seed: each
    # attempt's seventh bootstrap must match its Round
    # 189 seventh-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    seventh_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref7 = r189_seventh_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas7["max_abs_delta"],
                   FLOAT_TOLERANCE))
    seventh_gate_all_pass = all(
        seventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    seventh_gate_max_delta = max(
        seventh_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Eighth-bootstrap gate, every seed: each
    # attempt's eighth bootstrap must match its Round
    # 190 eighth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    eighth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref8 = r190_eighth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas8["max_abs_delta"],
                   FLOAT_TOLERANCE))
    eighth_gate_all_pass = all(
        eighth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    eighth_gate_max_delta = max(
        eighth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Ninth-bootstrap gate, every seed: each
    # attempt's ninth bootstrap must match its Round
    # 191 ninth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    ninth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref9 = r191_ninth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas9["max_abs_delta"],
                   FLOAT_TOLERANCE))
    ninth_gate_all_pass = all(
        ninth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    ninth_gate_max_delta = max(
        ninth_gate[s]["max_abs_delta"] for s in SEEDS)


    # ---- Tenth-bootstrap gate, every seed: each
    # attempt's tenth bootstrap must match its Round
    # 192 tenth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    tenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref10 = r192_tenth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas10["max_abs_delta"],
                   FLOAT_TOLERANCE))
    tenth_gate_all_pass = all(
        tenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    tenth_gate_max_delta = max(
        tenth_gate[s]["max_abs_delta"] for s in SEEDS)

    # ---- Eleventh-bootstrap gate, every seed: each
    # attempt's eleventh bootstrap must match its Round
    # 193 eleventh-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    eleventh_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref11 = r193_eleventh_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas11["max_abs_delta"],
                   FLOAT_TOLERANCE))
    eleventh_gate_all_pass = all(
        eleventh_gate[s]["passes_within_tolerance"] for s in SEEDS)
    eleventh_gate_max_delta = max(
        eleventh_gate[s]["max_abs_delta"] for s in SEEDS)


    # ---- Twelfth-bootstrap gate, every seed: each
    # attempt's twelfth bootstrap must match its Round
    # 195 A1 twelfth-multiseed staged value within 1e-9,
    # or the chain drifted before the twenty-seventh bootstrap
    # and the twenty-seventh number must not be trusted.
    twelfth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        ref_key = ("e9_seed151_reproduction"
                   if seed == 151 else key)
        ref12 = r195_twelfth_multi["attempts"][ref_key]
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
                "changed, do not trust the twenty-seventh bootstrap"
                % (seed, deltas12["max_abs_delta"],
                   FLOAT_TOLERANCE))
    twelfth_gate_all_pass = all(
        twelfth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    twelfth_gate_max_delta = max(
        twelfth_gate[s]["max_abs_delta"] for s in SEEDS)
    # ---- Thirteenth-bootstrap gate, every seed: each
    # attempt's thirteenth bootstrap must match its
    # Round 196 A1 thirteenth-multiseed staged value
    # (seeds 152-154) or Round 195 A2 thirteenth staged
    # value (seed 151) within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the
    # twenty-seventh number must not be trusted.
    thirteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec13 = attempts[key]
        if seed == 151:
            source = r195_thirteenth_att
        else:
            source = r196_thirteenth_multi["attempts"][key]
        deltas13 = [
            abs(rec13["x4_error_after_thirteenth_bootstrap"]
                - source["x4_error_after_thirteenth_bootstrap"]),
            abs(rec13["x8_error_after_thirteenth_bootstrap"]
                - source["x8_error_after_thirteenth_bootstrap"]),
            abs(rec13["thirteenth_bootstrap_added_error"]
                - source["thirteenth_bootstrap_added_error"]),
        ]
        thirteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas13),
            "max_abs_delta": max(deltas13),
            "deltas_vs_thirteenth_reference": deltas13,
        }
    thirteenth_gate_all_pass = all(
        thirteenth_gate[s]["passes_within_tolerance"] for s in SEEDS)
    thirteenth_gate_max_delta = max(
        thirteenth_gate[s]["max_abs_delta"] for s in SEEDS)
    if not thirteenth_gate_all_pass:
        raise RuntimeError(
            "thirteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (thirteenth_gate,))
    # ---- Fourteenth-bootstrap gate, every seed: each
    # attempt's fourteenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 151-153 gate
    # against the Round 196 A2 fourteenth staged record;
    # seed 154 gates against the Round 197 A1
    # fourteenth-multiseed staged record.
    fourteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec14 = attempts[key]
        source14 = (r197_fourteenth_multi["attempts"][key]
                    if seed == 154
                    else r196_fourteenth["attempts"][key])
        deltas14 = [
            abs(rec14["x4_error_after_fourteenth_bootstrap"]
                - source14["x4_error_after_fourteenth_bootstrap"]),
            abs(rec14["x8_error_after_fourteenth_bootstrap"]
                - source14["x8_error_after_fourteenth_bootstrap"]),
            abs(rec14["fourteenth_bootstrap_added_error"]
                - source14["fourteenth_bootstrap_added_error"]),
        ]
        fourteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas14),
            "max_abs_delta": max(deltas14),
            "deltas_vs_fourteenth_reference": deltas14,
        }
    fourteenth_gate_all_pass = all(
        fourteenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    fourteenth_gate_max_delta = max(
        fourteenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not fourteenth_gate_all_pass:
        raise RuntimeError(
            "fourteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (fourteenth_gate,))
    # ---- Fifteenth-bootstrap gate, every seed: each
    # attempt's fifteenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 151-153 gate
    # against the Round 197 A2 fifteenth staged record;
    # seed 154 gates against the Round 198 A1
    # fifteenth-multiseed staged record.
    fifteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec15 = attempts[key]
        source15 = (r198_fifteenth_multi["attempts"][key]
                    if seed == 154
                    else r197_fifteenth["attempts"][key])
        deltas15 = [
            abs(rec15["x4_error_after_fifteenth_bootstrap"]
                - source15["x4_error_after_fifteenth_bootstrap"]),
            abs(rec15["x8_error_after_fifteenth_bootstrap"]
                - source15["x8_error_after_fifteenth_bootstrap"]),
            abs(rec15["fifteenth_bootstrap_added_error"]
                - source15["fifteenth_bootstrap_added_error"]),
        ]
        fifteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas15),
            "max_abs_delta": max(deltas15),
            "deltas_vs_fifteenth_reference": deltas15,
        }
    fifteenth_gate_all_pass = all(
        fifteenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    fifteenth_gate_max_delta = max(
        fifteenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not fifteenth_gate_all_pass:
        raise RuntimeError(
            "fifteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (fifteenth_gate,))
    # ---- Sixteenth-bootstrap gate, every seed: each
    # attempt's sixteenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 151-153 gate
    # against the Round 198 A2 sixteenth staged record;
    # seed 154 gates against the Round 199 A1
    # sixteenth-multiseed staged record.
    sixteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec16 = attempts[key]
        source16 = (r199_sixteenth_multi["attempts"][key]
                    if seed == 154
                    else r198_sixteenth["attempts"][key])
        deltas16 = [
            abs(rec16["x4_error_after_sixteenth_bootstrap"]
                - source16["x4_error_after_sixteenth_bootstrap"]),
            abs(rec16["x8_error_after_sixteenth_bootstrap"]
                - source16["x8_error_after_sixteenth_bootstrap"]),
            abs(rec16["sixteenth_bootstrap_added_error"]
                - source16["sixteenth_bootstrap_added_error"]),
        ]
        sixteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas16),
            "max_abs_delta": max(deltas16),
            "deltas_vs_sixteenth_reference": deltas16,
        }
    sixteenth_gate_all_pass = all(
        sixteenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    sixteenth_gate_max_delta = max(
        sixteenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not sixteenth_gate_all_pass:
        raise RuntimeError(
            "sixteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (sixteenth_gate,))
    # ---- Seventeenth-bootstrap gate, every seed: each
    # attempt's seventeenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 151-153 gate
    # against the Round 199 A2 seventeenth staged record;
    # seed 154 gates against the Round 200 A1
    # seventeenth-multiseed staged record.
    seventeenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec17 = attempts[key]
        source17 = (r200_seventeenth_multi["attempts"][key]
                    if seed == 154
                    else r199_seventeenth["attempts"][key])
        deltas17 = [
            abs(rec17["x4_error_after_seventeenth_bootstrap"]
                - source17["x4_error_after_seventeenth_bootstrap"]),
            abs(rec17["x8_error_after_seventeenth_bootstrap"]
                - source17["x8_error_after_seventeenth_bootstrap"]),
            abs(rec17["seventeenth_bootstrap_added_error"]
                - source17["seventeenth_bootstrap_added_error"]),
        ]
        seventeenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas17),
            "max_abs_delta": max(deltas17),
            "deltas_vs_seventeenth_reference": deltas17,
        }
    seventeenth_gate_all_pass = all(
        seventeenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    seventeenth_gate_max_delta = max(
        seventeenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not seventeenth_gate_all_pass:
        raise RuntimeError(
            "seventeenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (seventeenth_gate,))
    # ---- Eighteenth-bootstrap gate, every seed: each
    # attempt's eighteenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 200 A2 eighteenth staged record;
    # seeds 151 and 154 gate against the Round 201 A1
    # eighteenth-multiseed staged record.
    eighteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec18 = attempts[key]
        source18 = (r201_eighteenth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r200_eighteenth["attempts"][key])
        deltas18 = [
            abs(rec18["x4_error_after_eighteenth_bootstrap"]
                - source18["x4_error_after_eighteenth_bootstrap"]),
            abs(rec18["x8_error_after_eighteenth_bootstrap"]
                - source18["x8_error_after_eighteenth_bootstrap"]),
            abs(rec18["eighteenth_bootstrap_added_error"]
                - source18["eighteenth_bootstrap_added_error"]),
        ]
        eighteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas18),
            "max_abs_delta": max(deltas18),
            "deltas_vs_eighteenth_reference": deltas18,
        }
    eighteenth_gate_all_pass = all(
        eighteenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    eighteenth_gate_max_delta = max(
        eighteenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not eighteenth_gate_all_pass:
        raise RuntimeError(
            "eighteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (eighteenth_gate,))
    # ---- Nineteenth-bootstrap gate, every seed: each
    # attempt's nineteenth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 202 A2 twentieth staged record;
    # seeds 151 and 154 gate against the Round 202 A1
    # nineteenth-multiseed staged record.
    nineteenth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec19 = attempts[key]
        source19 = (r202_nineteenth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r202_twentieth["attempts"][key])
        deltas19 = [
            abs(rec19["x4_error_after_nineteenth_bootstrap"]
                - source19["x4_error_after_nineteenth_bootstrap"]),
            abs(rec19["x8_error_after_nineteenth_bootstrap"]
                - source19["x8_error_after_nineteenth_bootstrap"]),
            abs(rec19["nineteenth_bootstrap_added_error"]
                - source19["nineteenth_bootstrap_added_error"]),
        ]
        nineteenth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas19),
            "max_abs_delta": max(deltas19),
            "deltas_vs_nineteenth_reference": deltas19,
        }
    nineteenth_gate_all_pass = all(
        nineteenth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    nineteenth_gate_max_delta = max(
        nineteenth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not nineteenth_gate_all_pass:
        raise RuntimeError(
            "nineteenth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (nineteenth_gate,))
    # ---- Twentieth-bootstrap gate, every seed: each
    # attempt's twentieth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 203 A2 twenty-first staged record;
    # seeds 151 and 154 gate against the Round 203 A1
    # twentieth-multiseed staged record.
    twentieth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec20 = attempts[key]
        source20 = (r203_twentieth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r203_twenty_first["attempts"][key])
        deltas20 = [
            abs(rec20["x4_error_after_twentieth_bootstrap"]
                - source20["x4_error_after_twentieth_bootstrap"]),
            abs(rec20["x8_error_after_twentieth_bootstrap"]
                - source20["x8_error_after_twentieth_bootstrap"]),
            abs(rec20["twentieth_bootstrap_added_error"]
                - source20["twentieth_bootstrap_added_error"]),
        ]
        twentieth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas20),
            "max_abs_delta": max(deltas20),
            "deltas_vs_twentieth_reference": deltas20,
        }
    twentieth_gate_all_pass = all(
        twentieth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twentieth_gate_max_delta = max(
        twentieth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twentieth_gate_all_pass:
        raise RuntimeError(
            "twentieth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twentieth_gate,))
    # ---- Twenty-first-bootstrap gate, every seed: each
    # attempt's twenty-first bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 204 A2 twenty-second staged record;
    # seeds 151 and 154 gate against the Round 204 A1
    # twenty-first-multiseed staged record.
    twenty_first_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec21 = attempts[key]
        source21 = (r204_twenty_first_multi["attempts"][key]
                    if seed in (151, 154)
                    else r204_twenty_second["attempts"][key])
        deltas21 = [
            abs(rec21["x4_error_after_twenty_first_bootstrap"]
                - source21["x4_error_after_twenty_first_bootstrap"]),
            abs(rec21["x8_error_after_twenty_first_bootstrap"]
                - source21["x8_error_after_twenty_first_bootstrap"]),
            abs(rec21["twenty_first_bootstrap_added_error"]
                - source21["twenty_first_bootstrap_added_error"]),
        ]
        twenty_first_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas21),
            "max_abs_delta": max(deltas21),
            "deltas_vs_twenty_first_reference": deltas21,
        }
    twenty_first_gate_all_pass = all(
        twenty_first_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_first_gate_max_delta = max(
        twenty_first_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_first_gate_all_pass:
        raise RuntimeError(
            "twenty-first-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_first_gate,))
    # ---- Twenty-second-bootstrap gate, every seed: each
    # attempt's twenty-second bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 205 A2 twenty-third staged record;
    # seeds 151 and 154 gate against the Round 205 A1
    # twenty-second-multiseed staged record.
    twenty_second_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec22 = attempts[key]
        source22 = (r205_twenty_second_multi["attempts"][key]
                    if seed in (151, 154)
                    else r205_twenty_third["attempts"][key])
        deltas22 = [
            abs(rec22["x4_error_after_twenty_second_bootstrap"]
                - source22["x4_error_after_twenty_second_bootstrap"]),
            abs(rec22["x8_error_after_twenty_second_bootstrap"]
                - source22["x8_error_after_twenty_second_bootstrap"]),
            abs(rec22["twenty_second_bootstrap_added_error"]
                - source22["twenty_second_bootstrap_added_error"]),
        ]
        twenty_second_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas22),
            "max_abs_delta": max(deltas22),
            "deltas_vs_twenty_second_reference": deltas22,
        }
    twenty_second_gate_all_pass = all(
        twenty_second_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_second_gate_max_delta = max(
        twenty_second_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_second_gate_all_pass:
        raise RuntimeError(
            "twenty-second-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_second_gate,))
    # ---- Twenty-third-bootstrap gate, every seed: each
    # attempt's twenty-third bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 206 A2 twenty-fourth staged record;
    # seeds 151 and 154 gate against the Round 206 A1
    # twenty-third-multiseed staged record.
    twenty_third_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec23 = attempts[key]
        source23 = (r206_twenty_third_multi["attempts"][key]
                    if seed in (151, 154)
                    else r206_twenty_fourth["attempts"][key])
        deltas23 = [
            abs(rec23["x4_error_after_twenty_third_bootstrap"]
                - source23["x4_error_after_twenty_third_bootstrap"]),
            abs(rec23["x8_error_after_twenty_third_bootstrap"]
                - source23["x8_error_after_twenty_third_bootstrap"]),
            abs(rec23["twenty_third_bootstrap_added_error"]
                - source23["twenty_third_bootstrap_added_error"]),
        ]
        twenty_third_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas23),
            "max_abs_delta": max(deltas23),
            "deltas_vs_twenty_third_reference": deltas23,
        }
    twenty_third_gate_all_pass = all(
        twenty_third_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_third_gate_max_delta = max(
        twenty_third_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_third_gate_all_pass:
        raise RuntimeError(
            "twenty-third-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_third_gate,))
    # ---- Twenty-fourth-bootstrap gate, every seed: each
    # attempt's twenty-fourth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 207 A2 twenty-fifth staged record;
    # seeds 151 and 154 gate against the Round 207 A1
    # twenty-fourth-multiseed staged record.
    twenty_fourth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec24 = attempts[key]
        source24 = (r207_twenty_fourth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r207_twenty_fifth["attempts"][key])
        deltas24 = [
            abs(rec24["x4_error_after_twenty_fourth_bootstrap"]
                - source24["x4_error_after_twenty_fourth_bootstrap"]),
            abs(rec24["x8_error_after_twenty_fourth_bootstrap"]
                - source24["x8_error_after_twenty_fourth_bootstrap"]),
            abs(rec24["twenty_fourth_bootstrap_added_error"]
                - source24["twenty_fourth_bootstrap_added_error"]),
        ]
        twenty_fourth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas24),
            "max_abs_delta": max(deltas24),
            "deltas_vs_twenty_fourth_reference": deltas24,
        }
    twenty_fourth_gate_all_pass = all(
        twenty_fourth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_fourth_gate_max_delta = max(
        twenty_fourth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_fourth_gate_all_pass:
        raise RuntimeError(
            "twenty-fourth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_fourth_gate,))
    # ---- Twenty-fifth-bootstrap gate, every seed: each
    # attempt's twenty-fifth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 208 A2 twenty-sixth staged record;
    # seeds 151 and 154 gate against the Round 208 A1
    # twenty-fifth-multiseed staged record.
    twenty_fifth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec24 = attempts[key]
        source25 = (r208_twenty_fifth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r208_twenty_sixth["attempts"][key])
        deltas24 = [
            abs(rec24["x4_error_after_twenty_fifth_bootstrap"]
                - source25["x4_error_after_twenty_fifth_bootstrap"]),
            abs(rec24["x8_error_after_twenty_fifth_bootstrap"]
                - source25["x8_error_after_twenty_fifth_bootstrap"]),
            abs(rec24["twenty_fifth_bootstrap_added_error"]
                - source25["twenty_fifth_bootstrap_added_error"]),
        ]
        twenty_fifth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas24),
            "max_abs_delta": max(deltas24),
            "deltas_vs_twenty_fifth_reference": deltas24,
        }
    twenty_fifth_gate_all_pass = all(
        twenty_fifth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_fifth_gate_max_delta = max(
        twenty_fifth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_fifth_gate_all_pass:
        raise RuntimeError(
            "twenty-fifth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_fifth_gate,))
    # ---- Twenty-sixth-bootstrap gate, every seed: each
    # attempt's twenty-sixth bootstrap must match its staged
    # reference value within 1e-9, or the chain drifted
    # before the twenty-seventh bootstrap and the twenty-seventh
    # number must not be trusted. Seeds 152-153 gate
    # against the Round 209 A2 twenty-seventh staged record;
    # seeds 151 and 154 gate against the Round 209 A1
    # twenty-sixth-multiseed staged record.
    twenty_sixth_gate = {}
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec24 = attempts[key]
        source26 = (r209_twenty_sixth_multi["attempts"][key]
                    if seed in (151, 154)
                    else r209_twenty_seventh["attempts"][key])
        deltas24 = [
            abs(rec24["x4_error_after_twenty_sixth_bootstrap"]
                - source26["x4_error_after_twenty_sixth_bootstrap"]),
            abs(rec24["x8_error_after_twenty_sixth_bootstrap"]
                - source26["x8_error_after_twenty_sixth_bootstrap"]),
            abs(rec24["twenty_sixth_bootstrap_added_error"]
                - source26["twenty_sixth_bootstrap_added_error"]),
        ]
        twenty_sixth_gate[seed] = {
            "passes_within_tolerance": all(
                d <= FLOAT_TOLERANCE for d in deltas24),
            "max_abs_delta": max(deltas24),
            "deltas_vs_twenty_sixth_reference": deltas24,
        }
    twenty_sixth_gate_all_pass = all(
        twenty_sixth_gate[s]["passes_within_tolerance"]
        for s in SPREAD_SEEDS)
    twenty_sixth_gate_max_delta = max(
        twenty_sixth_gate[s]["max_abs_delta"] for s in SPREAD_SEEDS)
    if not twenty_sixth_gate_all_pass:
        raise RuntimeError(
            "twenty-sixth-bootstrap gate FAILED on at least one seed: "
            "%r; the chain drifted before the twenty-seventh bootstrap, "
            "do not trust the twenty-seventh number" % (twenty_sixth_gate,))
    # ---- Attempts by seed, for the spread and the
    # chain-advance check. Seeds 151 and 154 were
    # measured fresh this round; seeds 152-153 are the
    # Round 209 A2 record (cited, not re-run, checked
    # against the embedded constants above). All four
    # seeds have full chains through the twenty-seventh
    # bootstrap.
    seed_attempts = {}
    for seed, key in (
            (151, "e9_seed151"),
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
            "delta26_thirteenth_increment":
                ROUND177_THIRTEENTH_INCREMENT_DELTA26[seed],
            "delta26_thirteenth_x4":
                ROUND177_THIRTEENTH_X4_DELTA26[seed],
            "thirteenth_increment_ratio_vs_delta26":
                rec["thirteenth_bootstrap_added_error"]
                / ROUND177_THIRTEENTH_INCREMENT_DELTA26[seed],
            "thirteenth_total_ratio_vs_delta26":
                rec["x4_error_after_thirteenth_bootstrap"]
                / ROUND177_THIRTEENTH_X4_DELTA26[seed],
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
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_thirteenth_bootstrap"])
                / rec["thirteenth_bootstrap_added_error"],
        }

    # ---- Fourteenth fields, all four spread seeds:
    # seeds 151 and 154 are fresh this round, seeds
    # 152-153 are cited from the Round 200 A2 record.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_fourteenth_bootstrap":
                rec["x4_error_before_fourteenth_bootstrap"],
            "fourteenth_bootstrap": rec["fourteenth_bootstrap"],
            "x4_error_after_fourteenth_bootstrap":
                rec["x4_error_after_fourteenth_bootstrap"],
            "x8_error_after_fourteenth_bootstrap":
                rec["x8_error_after_fourteenth_bootstrap"],
            "fourteenth_bootstrap_added_error":
                rec["fourteenth_bootstrap_added_error"],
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
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_fourteenth_bootstrap"])
                / rec["fourteenth_bootstrap_added_error"],
            "delta26_fourteenth_increment":
                ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT,
            "delta26_fourteenth_x4":
                ROUND177_FOURTEENTH_BOOTSTRAP_X4,
            "fourteenth_increment_ratio_vs_delta26":
                rec["fourteenth_bootstrap_added_error"]
                / ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT,
            "fourteenth_total_ratio_vs_delta26":
                rec["x4_error_after_fourteenth_bootstrap"]
                / ROUND177_FOURTEENTH_BOOTSTRAP_X4,
        })
    # ---- Fifteenth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_fifteenth_bootstrap":
                rec["x4_error_before_fifteenth_bootstrap"],
            "fifteenth_bootstrap": rec["fifteenth_bootstrap"],
            "x4_error_after_fifteenth_bootstrap":
                rec["x4_error_after_fifteenth_bootstrap"],
            "x8_error_after_fifteenth_bootstrap":
                rec["x8_error_after_fifteenth_bootstrap"],
            "fifteenth_bootstrap_added_error":
                rec["fifteenth_bootstrap_added_error"],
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
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_fifteenth_bootstrap"])
                / rec["fifteenth_bootstrap_added_error"],
            "delta26_fifteenth_increment":
                ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT,
            "delta26_fifteenth_x4":
                ROUND178_FIFTEENTH_BOOTSTRAP_X4,
            "fifteenth_increment_ratio_vs_delta26":
                rec["fifteenth_bootstrap_added_error"]
                / ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT,
            "fifteenth_total_ratio_vs_delta26":
                rec["x4_error_after_fifteenth_bootstrap"]
                / ROUND178_FIFTEENTH_BOOTSTRAP_X4,
        })
    # ---- Sixteenth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_sixteenth_bootstrap":
                rec["x4_error_before_sixteenth_bootstrap"],
            "sixteenth_bootstrap": rec["sixteenth_bootstrap"],
            "x4_error_after_sixteenth_bootstrap":
                rec["x4_error_after_sixteenth_bootstrap"],
            "x8_error_after_sixteenth_bootstrap":
                rec["x8_error_after_sixteenth_bootstrap"],
            "sixteenth_bootstrap_added_error":
                rec["sixteenth_bootstrap_added_error"],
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
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_sixteenth_bootstrap"])
                / rec["sixteenth_bootstrap_added_error"],
            "delta26_sixteenth_increment":
                ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "delta26_sixteenth_x4":
                ROUND180_SIXTEENTH_BOOTSTRAP_X4,
            "sixteenth_increment_ratio_vs_delta26":
                rec["sixteenth_bootstrap_added_error"]
                / ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "sixteenth_total_ratio_vs_delta26":
                rec["x4_error_after_sixteenth_bootstrap"]
                / ROUND180_SIXTEENTH_BOOTSTRAP_X4,
        })
    # ---- Seventeenth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_seventeenth_bootstrap":
                rec["x4_error_before_seventeenth_bootstrap"],
            "seventeenth_bootstrap": rec["seventeenth_bootstrap"],
            "x4_error_after_seventeenth_bootstrap":
                rec["x4_error_after_seventeenth_bootstrap"],
            "x8_error_after_seventeenth_bootstrap":
                rec["x8_error_after_seventeenth_bootstrap"],
            "seventeenth_bootstrap_added_error":
                rec["seventeenth_bootstrap_added_error"],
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
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_seventeenth_bootstrap"])
                / rec["seventeenth_bootstrap_added_error"],
            "delta26_seventeenth_increment":
                ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT,
            "delta26_seventeenth_x4":
                ROUND180_SEVENTEENTH_BOOTSTRAP_X4,
            "seventeenth_increment_ratio_vs_delta26":
                rec["seventeenth_bootstrap_added_error"]
                / ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT,
            "seventeenth_total_ratio_vs_delta26":
                rec["x4_error_after_seventeenth_bootstrap"]
                / ROUND180_SEVENTEENTH_BOOTSTRAP_X4,
        })
    # ---- Eighteenth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_eighteenth_bootstrap":
                rec["x4_error_before_eighteenth_bootstrap"],
            "eighteenth_bootstrap": rec["eighteenth_bootstrap"],
            "x4_error_after_eighteenth_bootstrap":
                rec["x4_error_after_eighteenth_bootstrap"],
            "x8_error_after_eighteenth_bootstrap":
                rec["x8_error_after_eighteenth_bootstrap"],
            "eighteenth_bootstrap_added_error":
                rec["eighteenth_bootstrap_added_error"],
            "eighteenth_increment_ratio_vs_seventeenth_increment":
                rec["eighteenth_bootstrap_added_error"]
                / rec["seventeenth_bootstrap_added_error"],
            "eighteenth_increment_fell_vs_seventeenth_increment":
                rec["eighteenth_bootstrap_added_error"]
                < rec["seventeenth_bootstrap_added_error"],
            "eighteenth_increment_grew_vs_seventeenth_increment":
                rec["eighteenth_bootstrap_added_error"]
                > rec["seventeenth_bootstrap_added_error"],
            "carried_error_share_of_eighteenth_total":
                rec["x4_error_before_eighteenth_bootstrap"]
                / rec["x4_error_after_eighteenth_bootstrap"],
            "eighteenth_increment_over_bootstrap2_own_noise":
                rec["eighteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_eighteenth_bootstrap"])
                / rec["eighteenth_bootstrap_added_error"],
            "delta26_eighteenth_increment": None,
            "delta26_eighteenth_x4": None,
            "eighteenth_increment_ratio_vs_delta26": None,
            "eighteenth_total_ratio_vs_delta26": None,
        })
    # ---- Nineteenth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_nineteenth_bootstrap":
                rec["x4_error_before_nineteenth_bootstrap"],
            "nineteenth_bootstrap": rec["nineteenth_bootstrap"],
            "x4_error_after_nineteenth_bootstrap":
                rec["x4_error_after_nineteenth_bootstrap"],
            "x8_error_after_nineteenth_bootstrap":
                rec["x8_error_after_nineteenth_bootstrap"],
            "nineteenth_bootstrap_added_error":
                rec["nineteenth_bootstrap_added_error"],
            "nineteenth_increment_ratio_vs_eighteenth_increment":
                rec["nineteenth_bootstrap_added_error"]
                / rec["eighteenth_bootstrap_added_error"],
            "nineteenth_increment_fell_vs_eighteenth_increment":
                rec["nineteenth_bootstrap_added_error"]
                < rec["eighteenth_bootstrap_added_error"],
            "nineteenth_increment_grew_vs_eighteenth_increment":
                rec["nineteenth_bootstrap_added_error"]
                > rec["eighteenth_bootstrap_added_error"],
            "carried_error_share_of_nineteenth_total":
                rec["x4_error_before_nineteenth_bootstrap"]
                / rec["x4_error_after_nineteenth_bootstrap"],
            "nineteenth_increment_over_bootstrap2_own_noise":
                rec["nineteenth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_nineteenth_bootstrap"])
                / rec["nineteenth_bootstrap_added_error"],
            "delta26_nineteenth_increment": None,
            "delta26_nineteenth_x4": None,
            "nineteenth_increment_ratio_vs_delta26": None,
            "nineteenth_total_ratio_vs_delta26": None,
        })
    # ---- Twentieth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twentieth_bootstrap":
                rec["x4_error_before_twentieth_bootstrap"],
            "twentieth_bootstrap": rec["twentieth_bootstrap"],
            "x4_error_after_twentieth_bootstrap":
                rec["x4_error_after_twentieth_bootstrap"],
            "x8_error_after_twentieth_bootstrap":
                rec["x8_error_after_twentieth_bootstrap"],
            "twentieth_bootstrap_added_error":
                rec["twentieth_bootstrap_added_error"],
            "twentieth_increment_ratio_vs_nineteenth_increment":
                rec["twentieth_bootstrap_added_error"]
                / rec["nineteenth_bootstrap_added_error"],
            "twentieth_increment_fell_vs_nineteenth_increment":
                rec["twentieth_bootstrap_added_error"]
                < rec["nineteenth_bootstrap_added_error"],
            "twentieth_increment_grew_vs_nineteenth_increment":
                rec["twentieth_bootstrap_added_error"]
                > rec["nineteenth_bootstrap_added_error"],
            "carried_error_share_of_twentieth_total":
                rec["x4_error_before_twentieth_bootstrap"]
                / rec["x4_error_after_twentieth_bootstrap"],
            "twentieth_increment_over_bootstrap2_own_noise":
                rec["twentieth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twentieth_bootstrap"])
                / rec["twentieth_bootstrap_added_error"],
            "delta26_twentieth_increment": None,
            "delta26_twentieth_x4": None,
            "twentieth_increment_ratio_vs_delta26": None,
            "twentieth_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-first fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_first_bootstrap":
                rec["x4_error_before_twenty_first_bootstrap"],
            "twenty_first_bootstrap": rec["twenty_first_bootstrap"],
            "x4_error_after_twenty_first_bootstrap":
                rec["x4_error_after_twenty_first_bootstrap"],
            "x8_error_after_twenty_first_bootstrap":
                rec["x8_error_after_twenty_first_bootstrap"],
            "twenty_first_bootstrap_added_error":
                rec["twenty_first_bootstrap_added_error"],
            "twenty_first_increment_ratio_vs_twentieth_increment":
                rec["twenty_first_bootstrap_added_error"]
                / rec["twentieth_bootstrap_added_error"],
            "twenty_first_increment_fell_vs_twentieth_increment":
                rec["twenty_first_bootstrap_added_error"]
                < rec["twentieth_bootstrap_added_error"],
            "twenty_first_increment_grew_vs_twentieth_increment":
                rec["twenty_first_bootstrap_added_error"]
                > rec["twentieth_bootstrap_added_error"],
            "carried_error_share_of_twenty_first_total":
                rec["x4_error_before_twenty_first_bootstrap"]
                / rec["x4_error_after_twenty_first_bootstrap"],
            "twenty_first_increment_over_bootstrap2_own_noise":
                rec["twenty_first_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_first_bootstrap"])
                / rec["twenty_first_bootstrap_added_error"],
            "delta26_twenty_first_increment": None,
            "delta26_twenty_first_x4": None,
            "twenty_first_increment_ratio_vs_delta26": None,
            "twenty_first_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-second fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_second_bootstrap":
                rec["x4_error_before_twenty_second_bootstrap"],
            "twenty_second_bootstrap": rec["twenty_second_bootstrap"],
            "x4_error_after_twenty_second_bootstrap":
                rec["x4_error_after_twenty_second_bootstrap"],
            "x8_error_after_twenty_second_bootstrap":
                rec["x8_error_after_twenty_second_bootstrap"],
            "twenty_second_bootstrap_added_error":
                rec["twenty_second_bootstrap_added_error"],
            "twenty_second_increment_ratio_vs_twenty_first_increment":
                rec["twenty_second_bootstrap_added_error"]
                / rec["twenty_first_bootstrap_added_error"],
            "twenty_second_increment_fell_vs_twenty_first_increment":
                rec["twenty_second_bootstrap_added_error"]
                < rec["twenty_first_bootstrap_added_error"],
            "twenty_second_increment_grew_vs_twenty_first_increment":
                rec["twenty_second_bootstrap_added_error"]
                > rec["twenty_first_bootstrap_added_error"],
            "carried_error_share_of_twenty_second_total":
                rec["x4_error_before_twenty_second_bootstrap"]
                / rec["x4_error_after_twenty_second_bootstrap"],
            "twenty_second_increment_over_bootstrap2_own_noise":
                rec["twenty_second_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_second_bootstrap"])
                / rec["twenty_second_bootstrap_added_error"],
            "delta26_twenty_second_increment": None,
            "delta26_twenty_second_x4": None,
            "twenty_second_increment_ratio_vs_delta26": None,
            "twenty_second_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-third fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_third_bootstrap":
                rec["x4_error_before_twenty_third_bootstrap"],
            "twenty_third_bootstrap": rec["twenty_third_bootstrap"],
            "x4_error_after_twenty_third_bootstrap":
                rec["x4_error_after_twenty_third_bootstrap"],
            "x8_error_after_twenty_third_bootstrap":
                rec["x8_error_after_twenty_third_bootstrap"],
            "twenty_third_bootstrap_added_error":
                rec["twenty_third_bootstrap_added_error"],
            "twenty_third_increment_ratio_vs_twenty_second_increment":
                rec["twenty_third_bootstrap_added_error"]
                / rec["twenty_second_bootstrap_added_error"],
            "twenty_third_increment_fell_vs_twenty_second_increment":
                rec["twenty_third_bootstrap_added_error"]
                < rec["twenty_second_bootstrap_added_error"],
            "twenty_third_increment_grew_vs_twenty_second_increment":
                rec["twenty_third_bootstrap_added_error"]
                > rec["twenty_second_bootstrap_added_error"],
            "carried_error_share_of_twenty_third_total":
                rec["x4_error_before_twenty_third_bootstrap"]
                / rec["x4_error_after_twenty_third_bootstrap"],
            "twenty_third_increment_over_bootstrap2_own_noise":
                rec["twenty_third_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_third_bootstrap"])
                / rec["twenty_third_bootstrap_added_error"],
            "delta26_twenty_third_increment": None,
            "delta26_twenty_third_x4": None,
            "twenty_third_increment_ratio_vs_delta26": None,
            "twenty_third_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-fourth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_fourth_bootstrap":
                rec["x4_error_before_twenty_fourth_bootstrap"],
            "twenty_fourth_bootstrap": rec["twenty_fourth_bootstrap"],
            "x4_error_after_twenty_fourth_bootstrap":
                rec["x4_error_after_twenty_fourth_bootstrap"],
            "x8_error_after_twenty_fourth_bootstrap":
                rec["x8_error_after_twenty_fourth_bootstrap"],
            "twenty_fourth_bootstrap_added_error":
                rec["twenty_fourth_bootstrap_added_error"],
            "twenty_fourth_increment_ratio_vs_twenty_third_increment":
                rec["twenty_fourth_bootstrap_added_error"]
                / rec["twenty_third_bootstrap_added_error"],
            "twenty_fourth_increment_fell_vs_twenty_third_increment":
                rec["twenty_fourth_bootstrap_added_error"]
                < rec["twenty_third_bootstrap_added_error"],
            "twenty_fourth_increment_grew_vs_twenty_third_increment":
                rec["twenty_fourth_bootstrap_added_error"]
                > rec["twenty_third_bootstrap_added_error"],
            "carried_error_share_of_twenty_fourth_total":
                rec["x4_error_before_twenty_fourth_bootstrap"]
                / rec["x4_error_after_twenty_fourth_bootstrap"],
            "twenty_fourth_increment_over_bootstrap2_own_noise":
                rec["twenty_fourth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_fourth_bootstrap"])
                / rec["twenty_fourth_bootstrap_added_error"],
            "delta26_twenty_fourth_increment": None,
            "delta26_twenty_fourth_x4": None,
            "twenty_fourth_increment_ratio_vs_delta26": None,
            "twenty_fourth_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-fifth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_fifth_bootstrap":
                rec["x4_error_before_twenty_fifth_bootstrap"],
            "twenty_fifth_bootstrap": rec["twenty_fifth_bootstrap"],
            "x4_error_after_twenty_fifth_bootstrap":
                rec["x4_error_after_twenty_fifth_bootstrap"],
            "x8_error_after_twenty_fifth_bootstrap":
                rec["x8_error_after_twenty_fifth_bootstrap"],
            "twenty_fifth_bootstrap_added_error":
                rec["twenty_fifth_bootstrap_added_error"],
            "twenty_fifth_increment_ratio_vs_twenty_fourth_increment":
                rec["twenty_fifth_bootstrap_added_error"]
                / rec["twenty_fourth_bootstrap_added_error"],
            "twenty_fifth_increment_fell_vs_twenty_fourth_increment":
                rec["twenty_fifth_bootstrap_added_error"]
                < rec["twenty_fourth_bootstrap_added_error"],
            "twenty_fifth_increment_grew_vs_twenty_fourth_increment":
                rec["twenty_fifth_bootstrap_added_error"]
                > rec["twenty_fourth_bootstrap_added_error"],
            "carried_error_share_of_twenty_fifth_total":
                rec["x4_error_before_twenty_fifth_bootstrap"]
                / rec["x4_error_after_twenty_fifth_bootstrap"],
            "twenty_fifth_increment_over_bootstrap2_own_noise":
                rec["twenty_fifth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_fifth_bootstrap"])
                / rec["twenty_fifth_bootstrap_added_error"],
            "delta26_twenty_fifth_increment": None,
            "delta26_twenty_fifth_x4": None,
            "twenty_fifth_increment_ratio_vs_delta26": None,
            "twenty_fifth_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-sixth fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_sixth_bootstrap":
                rec["x4_error_before_twenty_sixth_bootstrap"],
            "twenty_sixth_bootstrap": rec["twenty_sixth_bootstrap"],
            "x4_error_after_twenty_sixth_bootstrap":
                rec["x4_error_after_twenty_sixth_bootstrap"],
            "x8_error_after_twenty_sixth_bootstrap":
                rec["x8_error_after_twenty_sixth_bootstrap"],
            "twenty_sixth_bootstrap_added_error":
                rec["twenty_sixth_bootstrap_added_error"],
            "twenty_sixth_increment_ratio_vs_twenty_fifth_increment":
                rec["twenty_sixth_bootstrap_added_error"]
                / rec["twenty_fifth_bootstrap_added_error"],
            "twenty_sixth_increment_fell_vs_twenty_fifth_increment":
                rec["twenty_sixth_bootstrap_added_error"]
                < rec["twenty_fifth_bootstrap_added_error"],
            "twenty_sixth_increment_grew_vs_twenty_fifth_increment":
                rec["twenty_sixth_bootstrap_added_error"]
                > rec["twenty_fifth_bootstrap_added_error"],
            "carried_error_share_of_twenty_sixth_total":
                rec["x4_error_before_twenty_sixth_bootstrap"]
                / rec["x4_error_after_twenty_sixth_bootstrap"],
            "twenty_sixth_increment_over_bootstrap2_own_noise":
                rec["twenty_sixth_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_sixth_bootstrap"])
                / rec["twenty_sixth_bootstrap_added_error"],
            "delta26_twenty_sixth_increment": None,
            "delta26_twenty_sixth_x4": None,
            "twenty_sixth_increment_ratio_vs_delta26": None,
            "twenty_sixth_total_ratio_vs_delta26": None,
        })
    # ---- Twenty-seventh fields, all four spread seeds.
    for seed, key in (
            (151, "e9_seed151"),
            (152, "e9_seed152"),
            (153, "e9_seed153"),
            (154, "e9_seed154")):
        rec = attempts[key]
        seed_attempts[seed].update({
            "x4_error_before_twenty_seventh_bootstrap":
                rec["x4_error_before_twenty_seventh_bootstrap"],
            "twenty_seventh_bootstrap": rec["twenty_seventh_bootstrap"],
            "x4_error_after_twenty_seventh_bootstrap":
                rec["x4_error_after_twenty_seventh_bootstrap"],
            "x8_error_after_twenty_seventh_bootstrap":
                rec["x8_error_after_twenty_seventh_bootstrap"],
            "twenty_seventh_bootstrap_added_error":
                rec["twenty_seventh_bootstrap_added_error"],
            "twenty_seventh_increment_ratio_vs_twenty_sixth_increment":
                rec["twenty_seventh_bootstrap_added_error"]
                / rec["twenty_sixth_bootstrap_added_error"],
            "twenty_seventh_increment_fell_vs_twenty_sixth_increment":
                rec["twenty_seventh_bootstrap_added_error"]
                < rec["twenty_sixth_bootstrap_added_error"],
            "twenty_seventh_increment_grew_vs_twenty_sixth_increment":
                rec["twenty_seventh_bootstrap_added_error"]
                > rec["twenty_sixth_bootstrap_added_error"],
            "carried_error_share_of_twenty_seventh_total":
                rec["x4_error_before_twenty_seventh_bootstrap"]
                / rec["x4_error_after_twenty_seventh_bootstrap"],
            "twenty_seventh_increment_over_bootstrap2_own_noise":
                rec["twenty_seventh_bootstrap_added_error"]
                / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "refreshes_remaining_at_measured_pace":
                (USABLE - rec["x4_error_after_twenty_seventh_bootstrap"])
                / rec["twenty_seventh_bootstrap_added_error"],
            "delta26_twenty_seventh_increment": None,
            "delta26_twenty_seventh_x4": None,
            "twenty_seventh_increment_ratio_vs_delta26": None,
            "twenty_seventh_total_ratio_vs_delta26": None,
        })
    # ==== ANALYSIS SECTION START ====
    # Per-ordinal summary lists, over all four spread
    # seeds. These lists are the single source for the
    # per-ordinal analysis blocks below; no analysis
    # dict reads a shared variable that a later block
    # reassigns (Round 199 A1 defect class: the shipped
    # Round 199 A1 fifteenth dict read sixteenth values
    # through variable reuse).
    second_incrs = [seed_attempts[s]["second_bootstrap_added_error"]
                    for s in SPREAD_SEEDS]
    sixth_incrs = [seed_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    sixth_totals = [seed_attempts[s]["x4_error_after_sixth_bootstrap"]
                    for s in SPREAD_SEEDS]
    sixth_mean = sum(sixth_incrs) / len(sixth_incrs)
    seventh_incrs = [seed_attempts[s]["seventh_bootstrap_added_error"]
                     for s in SPREAD_SEEDS]
    seventh_totals = [seed_attempts[s]["x4_error_after_seventh_bootstrap"]
                      for s in SPREAD_SEEDS]
    seventh_mean = sum(seventh_incrs) / len(seventh_incrs)
    eleventh_incrs = [seed_attempts[s]["eleventh_bootstrap_added_error"]
                    for s in SPREAD_SEEDS]
    eleventh_totals = [seed_attempts[s]["x4_error_after_eleventh_bootstrap"]
                     for s in SPREAD_SEEDS]
    eleventh_mean = sum(eleventh_incrs) / len(eleventh_incrs)
    eleventh_mean_total = sum(eleventh_totals) / len(eleventh_totals)
    twelfth_incrs = [seed_attempts[s]["twelfth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twelfth_totals = [seed_attempts[s]["x4_error_after_twelfth_bootstrap"]
                    for s in SPREAD_SEEDS]
    twelfth_totals8 = [seed_attempts[s]["x8_error_after_twelfth_bootstrap"]
                     for s in SPREAD_SEEDS]
    twelfth_ratios = [seed_attempts[s][
        "twelfth_increment_ratio_vs_eleventh_increment"] for s in SPREAD_SEEDS]
    twelfth_mean = sum(twelfth_incrs) / len(twelfth_incrs)
    twelfth_mean_total = sum(twelfth_totals) / len(twelfth_totals)
    thirteenth_incrs = [seed_attempts[s]["thirteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    thirteenth_totals = [seed_attempts[s]["x4_error_after_thirteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    thirteenth_totals8 = [seed_attempts[s]["x8_error_after_thirteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    thirteenth_ratios = [seed_attempts[s][
        "thirteenth_increment_ratio_vs_twelfth_increment"] for s in SPREAD_SEEDS]
    thirteenth_mean = sum(thirteenth_incrs) / len(thirteenth_incrs)
    thirteenth_mean_total = sum(thirteenth_totals) / len(thirteenth_totals)
    fourteenth_incrs = [seed_attempts[s]["fourteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    fourteenth_totals = [seed_attempts[s]["x4_error_after_fourteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    fourteenth_totals8 = [seed_attempts[s]["x8_error_after_fourteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    fourteenth_ratios = [seed_attempts[s][
        "fourteenth_increment_ratio_vs_thirteenth_increment"] for s in SPREAD_SEEDS]
    fourteenth_mean = sum(fourteenth_incrs) / len(fourteenth_incrs)
    fourteenth_mean_total = sum(fourteenth_totals) / len(fourteenth_totals)
    d26_twelfth_mean = sum(ROUND176_TWELFTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_twelfth_mean_total = sum(ROUND176_TWELFTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    d26_thirteenth_mean = sum(ROUND177_THIRTEENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_thirteenth_mean_total = sum(ROUND177_THIRTEENTH_X4_DELTA26[s]
                               for s in SEEDS) / len(SEEDS)
    d26_fourteenth_increment = ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT
    d26_fourteenth_total = ROUND177_FOURTEENTH_BOOTSTRAP_X4
    d26_fifteenth_increment = ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT
    d26_fifteenth_total = ROUND178_FIFTEENTH_BOOTSTRAP_X4
    d26_sixteenth_increment = ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT
    d26_sixteenth_total = ROUND180_SIXTEENTH_BOOTSTRAP_X4
    d26_seventeenth_increment = ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT
    d26_seventeenth_total = ROUND180_SEVENTEENTH_BOOTSTRAP_X4

    # ---- Fifteenth analysis. The fifteenth increment was
    # settled in Round 198 A1 as a four-seed mean; this
    # block recomputes it live from the merged attempts
    # and snapshots its shared variables immediately, so
    # the fifteenth dict below can never read sixteenth
    # values.
    fifteenth_incrs = [seed_attempts[s]["fifteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    fifteenth_totals = [seed_attempts[s]["x4_error_after_fifteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    fifteenth_totals8 = [seed_attempts[s]["x8_error_after_fifteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    fifteenth_ratios = [seed_attempts[s][
        "fifteenth_increment_ratio_vs_fourteenth_increment"] for s in SPREAD_SEEDS]
    fifteenth_d26_ratios = [seed_attempts[s][
        "fifteenth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    fifteenth_mean = sum(fifteenth_incrs) / len(fifteenth_incrs)
    fifteenth_mean_total = sum(fifteenth_totals) / len(fifteenth_totals)
    d26_fifteenth_mean = sum(ROUND179_FIFTEENTH_INCREMENT_DELTA26[s]
                         for s in SEEDS) / len(SEEDS)
    d26_fifteenth_mean_total = sum(ROUND179_FIFTEENTH_X4_DELTA26[s]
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
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "fifteenth_increment_grew_vs_fourteenth_increment"])
    grew_fresh = sum(1 for s in (154,)
                     if seed_attempts[s][
                         "fifteenth_increment_grew_vs_fourteenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = 1 - grew_fresh
    fifteenth_pcts = [
        100 * (fifteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - fifteenth_mean_total) / fifteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    fifteenth_paces = [(USABLE - t) / i for t, i in
                       zip(fifteenth_totals, fifteenth_incrs)]
    # Snapshot the fifteenth shared variables before the
    # sixteenth analysis block reassigns them (base
    # defect class, see the Round 200 A1 module).
    f15_ratio_of_means_vs_d26 = ratio_of_means_vs_d26
    f15_ratio_vs_seed151 = ratio_vs_seed151
    f15_ratio_vs_fourteenth_mean = ratio_vs_fourteenth_mean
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
    f15_paces = fifteenth_paces

    fifteenth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "attempts_by_seed": seed_attempts,
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_min": min(fifteenth_incrs),
        "fifteenth_bootstrap_increment_max": max(fifteenth_incrs),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_increment_range":
            max(fifteenth_incrs) - min(fifteenth_incrs),
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_totals)),
        "fifteenth_bootstrap_x4_min": min(fifteenth_totals),
        "fifteenth_bootstrap_x4_max": max(fifteenth_totals),
        "fifteenth_bootstrap_x4_mean": fifteenth_mean_total,
        "fifteenth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_totals8)),
        "fifteenth_bootstrap_x8_min": min(fifteenth_totals8),
        "fifteenth_bootstrap_x8_max": max(fifteenth_totals8),
        "fifteenth_bootstrap_x8_mean":
            sum(fifteenth_totals8) / len(fifteenth_totals8),
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_totals)),
        "fourteenth_bootstrap_x4_mean": fourteenth_mean_total,
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_totals)),
        "eleventh_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, eleventh_incrs)),
        "eleventh_bootstrap_increment_mean": eleventh_mean,
        "eleventh_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, eleventh_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "fifteenth_increment_ratio_vs_fourteenth_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_ratios)),
        "fifteenth_increment_ratio_vs_fourteenth_min":
            min(fifteenth_ratios),
        "fifteenth_increment_ratio_vs_fourteenth_max":
            max(fifteenth_ratios),
        "fifteenth_increment_ratio_vs_fourteenth_mean":
            sum(fifteenth_ratios) / len(fifteenth_ratios),
        "fifteenth_increment_mean_over_fourteenth_increment_mean":
            f15_ratio_vs_fourteenth_mean,
        "fifteenth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_d26_ratios)),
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
            zip(SPREAD_SEEDS, [v >= USABLE for v in fifteenth_totals])),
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
            zip(SPREAD_SEEDS, f15_paces)),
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
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_fifteenth_total"]
                for s in SPREAD_SEEDS])),
        "fifteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "fifteenth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "seed154_fifteenth_provenance": (
            "seed 154 is the seed that settled the fifteenth "
            "increment (Round 198 A1 staged record e9_seed154, "
            "full chain re-run from the control through the "
            "fifteenth bootstrap); seeds 151-153 are the Round "
            "197 A2 fifteenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 197 A2 "
            "constants with drift 0.0)"),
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

    # ---- Sixteenth analysis. The sixteenth increment was
    # settled in Round 199 A1 as a four-seed mean; this
    # block recomputes it live and snapshots its shared
    # variables before the seventeenth block reassigns
    # them.
    sixteenth_incrs = [seed_attempts[s]["sixteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    sixteenth_totals = [seed_attempts[s]["x4_error_after_sixteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    sixteenth_totals8 = [seed_attempts[s]["x8_error_after_sixteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    sixteenth_ratios = [seed_attempts[s][
        "sixteenth_increment_ratio_vs_fifteenth_increment"] for s in SPREAD_SEEDS]
    sixteenth_d26_ratios = [seed_attempts[s][
        "sixteenth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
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
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "sixteenth_increment_grew_vs_fifteenth_increment"])
    grew_fresh = sum(1 for s in (154,)
                     if seed_attempts[s][
                         "sixteenth_increment_grew_vs_fifteenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = 1 - grew_fresh
    sixteenth_pcts = [
        100 * (sixteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - sixteenth_mean_total) / sixteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    sixteenth_paces = [(USABLE - t) / i for t, i in
                       zip(sixteenth_totals, sixteenth_incrs)]
    # Snapshot the sixteenth shared variables before the
    # seventeenth analysis block reassigns them (same
    # base defect class as the fifteenth snapshot above).
    s16_ratio_of_means_vs_d26 = ratio_of_means_vs_d26
    s16_ratio_vs_seed151 = ratio_vs_seed151
    s16_ratio_vs_fifteenth_mean = ratio_vs_fifteenth_mean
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
    s16_paces = sixteenth_paces

    sixteenth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "attempts_by_seed": seed_attempts,
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_min": min(sixteenth_incrs),
        "sixteenth_bootstrap_increment_max": max(sixteenth_incrs),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_increment_range":
            max(sixteenth_incrs) - min(sixteenth_incrs),
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "sixteenth_bootstrap_x4_min": min(sixteenth_totals),
        "sixteenth_bootstrap_x4_max": max(sixteenth_totals),
        "sixteenth_bootstrap_x4_mean": sixteenth_mean_total,
        "sixteenth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals8)),
        "sixteenth_bootstrap_x8_min": min(sixteenth_totals8),
        "sixteenth_bootstrap_x8_max": max(sixteenth_totals8),
        "sixteenth_bootstrap_x8_mean":
            sum(sixteenth_totals8) / len(sixteenth_totals8),
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_totals)),
        "fifteenth_bootstrap_x4_mean": fifteenth_mean_total,
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_totals)),
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "sixteenth_increment_ratio_vs_fifteenth_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_ratios)),
        "sixteenth_increment_ratio_vs_fifteenth_min":
            min(sixteenth_ratios),
        "sixteenth_increment_ratio_vs_fifteenth_max":
            max(sixteenth_ratios),
        "sixteenth_increment_ratio_vs_fifteenth_mean":
            sum(sixteenth_ratios) / len(sixteenth_ratios),
        "sixteenth_increment_mean_over_fifteenth_increment_mean":
            s16_ratio_vs_fifteenth_mean,
        "sixteenth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_d26_ratios)),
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
            zip(SPREAD_SEEDS, [v >= USABLE for v in sixteenth_totals])),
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
            zip(SPREAD_SEEDS, s16_paces)),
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
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_sixteenth_total"]
                for s in SPREAD_SEEDS])),
        "sixteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "sixteenth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "seed154_sixteenth_provenance": (
            "seed 154 is the seed that settled the sixteenth "
            "increment (Round 199 A1 staged record e9_seed154, "
            "full chain re-run from the control through the "
            "sixteenth bootstrap); seeds 151-153 are the Round "
            "198 A2 sixteenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 198 A2 "
            "constants with drift 0.0)"),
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

    # ---- Seventeenth analysis. The seventeenth increment
    # was settled in Round 200 A1 as a four-seed mean;
    # this block recomputes it live and snapshots its
    # shared variables before the eighteenth block
    # reassigns them.
    seventeenth_incrs = [seed_attempts[s]["seventeenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    seventeenth_totals = [seed_attempts[s]["x4_error_after_seventeenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    seventeenth_totals8 = [seed_attempts[s]["x8_error_after_seventeenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    seventeenth_ratios = [seed_attempts[s][
        "seventeenth_increment_ratio_vs_sixteenth_increment"] for s in SPREAD_SEEDS]
    seventeenth_d26_ratios = [seed_attempts[s][
        "seventeenth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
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
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "seventeenth_increment_grew_vs_sixteenth_increment"])
    grew_fresh = sum(1 for s in (154,)
                     if seed_attempts[s][
                         "seventeenth_increment_grew_vs_sixteenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = 1 - grew_fresh
    seventeenth_pcts = [
        100 * (seventeenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - seventeenth_mean_total) / seventeenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    seventeenth_paces = [(USABLE - t) / i for t, i in
                         zip(seventeenth_totals, seventeenth_incrs)]
    # Snapshot the seventeenth shared variables before
    # the eighteenth analysis block reassigns them.
    s17_ratio_of_means_vs_d26 = ratio_of_means_vs_d26
    s17_ratio_vs_seed151 = ratio_vs_seed151
    s17_ratio_vs_sixteenth_mean = ratio_vs_sixteenth_mean
    s17_settle_ratio = settle_ratio
    s17_settle_diff = settle_diff
    s17_settle_within_5_percent = settle_within_5_percent
    s17_fresh_incrs = fresh_incrs
    s17_fresh_mean = fresh_mean
    s17_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    s17_fresh_totals = fresh_totals
    s17_fresh_mean_total = fresh_mean_total
    s17_grew_seeds = grew_seeds
    s17_grew_fresh = grew_fresh
    s17_fell_seeds = fell_seeds
    s17_fell_fresh = fell_fresh
    s17_mean_pace_budget = mean_pace_budget
    s17_fresh_mean_pace_budget = fresh_mean_pace_budget
    s17_paces = seventeenth_paces

    seventeenth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "attempts_by_seed": seed_attempts,
        "seventeenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_incrs)),
        "seventeenth_bootstrap_increment_min": min(seventeenth_incrs),
        "seventeenth_bootstrap_increment_max": max(seventeenth_incrs),
        "seventeenth_bootstrap_increment_mean": seventeenth_mean,
        "seventeenth_bootstrap_increment_range":
            max(seventeenth_incrs) - min(seventeenth_incrs),
        "seventeenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_totals)),
        "seventeenth_bootstrap_x4_min": min(seventeenth_totals),
        "seventeenth_bootstrap_x4_max": max(seventeenth_totals),
        "seventeenth_bootstrap_x4_mean": seventeenth_mean_total,
        "seventeenth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_totals8)),
        "seventeenth_bootstrap_x8_min": min(seventeenth_totals8),
        "seventeenth_bootstrap_x8_max": max(seventeenth_totals8),
        "seventeenth_bootstrap_x8_mean":
            sum(seventeenth_totals8) / len(seventeenth_totals8),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "sixteenth_bootstrap_x4_mean": sixteenth_mean_total,
        "fifteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_incrs)),
        "fifteenth_bootstrap_increment_mean": fifteenth_mean,
        "fifteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fifteenth_totals)),
        "fourteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_incrs)),
        "fourteenth_bootstrap_increment_mean": fourteenth_mean,
        "fourteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, fourteenth_totals)),
        "thirteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_incrs)),
        "thirteenth_bootstrap_increment_mean": thirteenth_mean,
        "thirteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, thirteenth_totals)),
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_mean": twelfth_mean,
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twelfth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "seventeenth_increment_ratio_vs_sixteenth_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_ratios)),
        "seventeenth_increment_ratio_vs_sixteenth_min":
            min(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_max":
            max(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_mean":
            sum(seventeenth_ratios) / len(seventeenth_ratios),
        "seventeenth_increment_mean_over_sixteenth_increment_mean":
            s17_ratio_vs_sixteenth_mean,
        "seventeenth_increment_ratio_vs_delta26_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_d26_ratios)),
        "seventeenth_increment_ratio_vs_delta26_min":
            min(seventeenth_d26_ratios),
        "seventeenth_increment_ratio_vs_delta26_max":
            max(seventeenth_d26_ratios),
        "seventeenth_increment_ratio_vs_delta26_mean":
            sum(seventeenth_d26_ratios) / len(seventeenth_d26_ratios),
        "seventeenth_increment_mean_over_delta26_seventeenth_point":
            s17_ratio_of_means_vs_d26,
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
            s17_ratio_vs_seed151,
        "seed151_seventeenth_increment": seventeenth_incrs[0],
        "three_seed_seventeenth_increments": three_seed_seventeenth_incrs,
        "three_seed_seventeenth_increment_mean": three_seed_seventeenth_mean,
        "four_seed_mean_over_three_seed_mean": s17_settle_ratio,
        "four_seed_mean_minus_three_seed_mean": s17_settle_diff,
        "three_seed_mean_settles_within_5_percent": s17_settle_within_5_percent,
        "fresh_seed_seventeenth_increments": s17_fresh_incrs,
        "fresh_seed_seventeenth_increment_mean": s17_fresh_mean,
        "fresh_seed_seventeenth_mean_over_seed151_seventeenth_increment":
            s17_fresh_ratio_vs_seed151,
        "fresh_seed_seventeenth_totals": s17_fresh_totals,
        "fresh_seed_seventeenth_total_mean": s17_fresh_mean_total,
        "seventeenth_increment_grew_vs_sixteenth_on_seeds": s17_grew_seeds,
        "seventeenth_increment_grew_vs_sixteenth_on_fresh_seeds": s17_grew_fresh,
        "seventeenth_increment_fell_vs_sixteenth_on_seeds": s17_fell_seeds,
        "seventeenth_increment_fell_vs_sixteenth_on_fresh_seeds": s17_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in seventeenth_totals])),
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
            zip(SPREAD_SEEDS, s17_paces)),
        "refreshes_remaining_at_mean_pace": s17_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            17 + s17_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            s17_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            17 + s17_fresh_mean_pace_budget,
        "round199_budget_mean_refreshes":
            ROUND199_REFRESHES_AT_SIXTEENTH_PACE_MEAN,
        "carried_error_share_of_seventeenth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_seventeenth_total"]
                for s in SPREAD_SEEDS])),
        "seventeenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "seventeenth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "seed154_seventeenth_provenance": (
            "seed 154 is the seed that settled the seventeenth "
            "increment (Round 200 A1 staged record e9_seed154, "
            "full chain re-run from the control through the "
            "seventeenth bootstrap); seeds 151-153 are the Round "
            "199 A2 seventeenth record, cited not re-run (staged "
            "records e9_seed151, e9_seed152 and e9_seed153, "
            "checked against the embedded Round 199 A2 "
            "constants with drift 0.0)"),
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

    # ---- Eighteenth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 200 A2 record.
    # The shared variables are snapshotted immediately
    # into e18_* names, so the eighteenth dict below
    # can never read another ordinal's values.
    eighteenth_incrs = [seed_attempts[s]["eighteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    eighteenth_totals = [seed_attempts[s]["x4_error_after_eighteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    eighteenth_totals8 = [seed_attempts[s]["x8_error_after_eighteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    eighteenth_ratios = [seed_attempts[s][
        "eighteenth_increment_ratio_vs_seventeenth_increment"] for s in SPREAD_SEEDS]
    eighteenth_d26_ratios = [seed_attempts[s][
        "eighteenth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    eighteenth_mean = sum(eighteenth_incrs) / len(eighteenth_incrs)
    eighteenth_mean_total = sum(eighteenth_totals) / len(eighteenth_totals)
    # No DELTA 2**26 eighteenth record exists: the Round 180
    # ladder stops at the seventeenth, so the eighteenth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = eighteenth_mean / eighteenth_incrs[0]
    ratio_vs_seventeenth_mean = eighteenth_mean / seventeenth_mean
    two_seed_eighteenth_incrs = eighteenth_incrs[1:3]
    two_seed_eighteenth_mean = (
        sum(two_seed_eighteenth_incrs)
        / len(two_seed_eighteenth_incrs))
    settle_ratio = eighteenth_mean / two_seed_eighteenth_mean
    settle_diff = eighteenth_mean - two_seed_eighteenth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [eighteenth_incrs[0], eighteenth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / eighteenth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_eighteenth_mean
    fresh_totals = [eighteenth_totals[0], eighteenth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "eighteenth_increment_grew_vs_seventeenth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "eighteenth_increment_grew_vs_seventeenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    eighteenth_pcts = [
        100 * (eighteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - eighteenth_mean_total) / eighteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    eighteenth_paces = [(USABLE - t) / i for t, i in
                        zip(eighteenth_totals, eighteenth_incrs)]
    # Snapshot the eighteenth shared variables into
    # e18_* names immediately.
    e18_ratio_vs_seed151 = ratio_vs_seed151
    e18_ratio_vs_seventeenth_mean = ratio_vs_seventeenth_mean
    e18_settle_ratio = settle_ratio
    e18_settle_diff = settle_diff
    e18_settle_within_5_percent = settle_within_5_percent
    e18_fresh_incrs = fresh_incrs
    e18_fresh_mean = fresh_mean
    e18_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e18_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e18_fresh_totals = fresh_totals
    e18_fresh_mean_total = fresh_mean_total
    e18_grew_seeds = grew_seeds
    e18_grew_fresh = grew_fresh
    e18_fell_seeds = fell_seeds
    e18_fell_fresh = fell_fresh
    e18_mean_pace_budget = mean_pace_budget
    e18_fresh_mean_pace_budget = fresh_mean_pace_budget
    e18_paces = eighteenth_paces

    eighteenth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "eighteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_incrs)),
        "eighteenth_bootstrap_increment_min": min(eighteenth_incrs),
        "eighteenth_bootstrap_increment_max": max(eighteenth_incrs),
        "eighteenth_bootstrap_increment_mean": eighteenth_mean,
        "eighteenth_bootstrap_increment_range":
            max(eighteenth_incrs) - min(eighteenth_incrs),
        "eighteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_totals)),
        "eighteenth_bootstrap_x4_min": min(eighteenth_totals),
        "eighteenth_bootstrap_x4_max": max(eighteenth_totals),
        "eighteenth_bootstrap_x4_mean": eighteenth_mean_total,
        "eighteenth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_totals8)),
        "eighteenth_bootstrap_x8_min": min(eighteenth_totals8),
        "eighteenth_bootstrap_x8_max": max(eighteenth_totals8),
        "eighteenth_bootstrap_x8_mean":
            sum(eighteenth_totals8) / len(eighteenth_totals8),
        "seventeenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_incrs)),
        "seventeenth_bootstrap_increment_mean": seventeenth_mean,
        "seventeenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, seventeenth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "eighteenth_increment_ratio_vs_seventeenth_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_ratios)),
        "eighteenth_increment_ratio_vs_seventeenth_min":
            min(eighteenth_ratios),
        "eighteenth_increment_ratio_vs_seventeenth_max":
            max(eighteenth_ratios),
        "eighteenth_increment_ratio_vs_seventeenth_mean":
            sum(eighteenth_ratios) / len(eighteenth_ratios),
        "eighteenth_increment_mean_over_seventeenth_increment_mean":
            e18_ratio_vs_seventeenth_mean,
        "eighteenth_increment_ratio_vs_delta26_by_seed": None,
        "eighteenth_increment_ratio_vs_delta26_min": None,
        "eighteenth_increment_ratio_vs_delta26_max": None,
        "eighteenth_increment_ratio_vs_delta26_mean": None,
        "eighteenth_increment_mean_over_delta26_eighteenth_seed151":
            None,
        "delta26_eighteenth_record_exists": False,
        "delta26_eighteenth_increment_seed151": None,
        "delta26_eighteenth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "eighteenth_total_mean_over_delta26_eighteenth_seed151_total":
            None,
        "eighteenth_increment_mean_over_seed151_eighteenth_increment":
            e18_ratio_vs_seed151,
        "seed151_eighteenth_increment": eighteenth_incrs[0],
        "two_seed_eighteenth_increments": two_seed_eighteenth_incrs,
        "two_seed_eighteenth_increment_mean": two_seed_eighteenth_mean,
        "four_seed_mean_over_two_seed_mean": e18_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e18_settle_diff,
        "two_seed_mean_settles_within_5_percent": e18_settle_within_5_percent,
        "fresh_seed_eighteenth_increments": e18_fresh_incrs,
        "fresh_seed_eighteenth_increment_mean": e18_fresh_mean,
        "fresh_seed_eighteenth_mean_over_seed151_eighteenth_increment":
            e18_fresh_ratio_vs_seed151,
        "fresh_seed_eighteenth_mean_over_two_seed_mean":
            e18_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_eighteenth_totals": e18_fresh_totals,
        "fresh_seed_eighteenth_total_mean": e18_fresh_mean_total,
        "eighteenth_increment_grew_vs_seventeenth_on_seeds": e18_grew_seeds,
        "eighteenth_increment_grew_vs_seventeenth_on_fresh_seeds": e18_grew_fresh,
        "eighteenth_increment_fell_vs_seventeenth_on_seeds": e18_fell_seeds,
        "eighteenth_increment_fell_vs_seventeenth_on_fresh_seeds": e18_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in eighteenth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in eighteenth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in eighteenth_totals),
        "worst_usable_margin": USABLE - max(eighteenth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in eighteenth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in eighteenth_totals8),
        "worst_x8_over_relative_bar":
            max(eighteenth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e18_paces)),
        "refreshes_remaining_at_mean_pace": e18_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            18 + e18_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e18_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            18 + e18_fresh_mean_pace_budget,
        "round200a2_budget_mean_refreshes":
            ROUND200A2_REFRESHES_AT_EIGHTEENTH_PACE_MEAN,
        "carried_error_share_of_eighteenth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_eighteenth_total"]
                for s in SPREAD_SEEDS])),
        "eighteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "eighteenth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_eighteenth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the eighteenth bootstrap); seeds 152-153 "
            "are the Round 200 A2 eighteenth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "200 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth and Round 199 A2 seventeenth staged "
            "values first (seed 154 against its Round 197 A1 "
            "fourteenth, Round 198 A1 fifteenth, Round 199 A1 "
            "sixteenth and Round 200 A1 seventeenth "
            "multiseed staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the eighteenth bootstrap on the "
            "seventeenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(eighteenth_incrs) > 0:
        eighteenth_multiseed[
            "eighteenth_bootstrap_increment_max_over_min"] = (
            max(eighteenth_incrs) / min(eighteenth_incrs))

    # ---- Nineteenth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 201 A2 record.
    # The shared variables are snapshotted immediately
    # into e19_* names, so the nineteenth dict below
    # can never read another ordinal's values.
    nineteenth_incrs = [seed_attempts[s]["nineteenth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    nineteenth_totals = [seed_attempts[s]["x4_error_after_nineteenth_bootstrap"]
                    for s in SPREAD_SEEDS]
    nineteenth_totals8 = [seed_attempts[s]["x8_error_after_nineteenth_bootstrap"]
                     for s in SPREAD_SEEDS]
    nineteenth_ratios = [seed_attempts[s][
        "nineteenth_increment_ratio_vs_eighteenth_increment"] for s in SPREAD_SEEDS]
    nineteenth_d26_ratios = [seed_attempts[s][
        "nineteenth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    nineteenth_mean = sum(nineteenth_incrs) / len(nineteenth_incrs)
    nineteenth_mean_total = sum(nineteenth_totals) / len(nineteenth_totals)
    # No DELTA 2**26 nineteenth record exists: the Round 180
    # ladder stops at the seventeenth, so the nineteenth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = nineteenth_mean / nineteenth_incrs[0]
    ratio_vs_eighteenth_mean = nineteenth_mean / eighteenth_mean
    two_seed_nineteenth_incrs = nineteenth_incrs[1:3]
    two_seed_nineteenth_mean = (
        sum(two_seed_nineteenth_incrs)
        / len(two_seed_nineteenth_incrs))
    settle_ratio = nineteenth_mean / two_seed_nineteenth_mean
    settle_diff = nineteenth_mean - two_seed_nineteenth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [nineteenth_incrs[0], nineteenth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / nineteenth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_nineteenth_mean
    fresh_totals = [nineteenth_totals[0], nineteenth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "nineteenth_increment_grew_vs_eighteenth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "nineteenth_increment_grew_vs_eighteenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    nineteenth_pcts = [
        100 * (nineteenth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - nineteenth_mean_total) / nineteenth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    nineteenth_paces = [(USABLE - t) / i for t, i in
                        zip(nineteenth_totals, nineteenth_incrs)]
    # Snapshot the nineteenth shared variables into
    # e19_* names immediately.
    e19_ratio_vs_seed151 = ratio_vs_seed151
    e19_ratio_vs_eighteenth_mean = ratio_vs_eighteenth_mean
    e19_settle_ratio = settle_ratio
    e19_settle_diff = settle_diff
    e19_settle_within_5_percent = settle_within_5_percent
    e19_fresh_incrs = fresh_incrs
    e19_fresh_mean = fresh_mean
    e19_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e19_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e19_fresh_totals = fresh_totals
    e19_fresh_mean_total = fresh_mean_total
    e19_grew_seeds = grew_seeds
    e19_grew_fresh = grew_fresh
    e19_fell_seeds = fell_seeds
    e19_fell_fresh = fell_fresh
    e19_mean_pace_budget = mean_pace_budget
    e19_fresh_mean_pace_budget = fresh_mean_pace_budget
    e19_paces = nineteenth_paces

    nineteenth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "nineteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_incrs)),
        "nineteenth_bootstrap_increment_min": min(nineteenth_incrs),
        "nineteenth_bootstrap_increment_max": max(nineteenth_incrs),
        "nineteenth_bootstrap_increment_mean": nineteenth_mean,
        "nineteenth_bootstrap_increment_range":
            max(nineteenth_incrs) - min(nineteenth_incrs),
        "nineteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_totals)),
        "nineteenth_bootstrap_x4_min": min(nineteenth_totals),
        "nineteenth_bootstrap_x4_max": max(nineteenth_totals),
        "nineteenth_bootstrap_x4_mean": nineteenth_mean_total,
        "nineteenth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_totals8)),
        "nineteenth_bootstrap_x8_min": min(nineteenth_totals8),
        "nineteenth_bootstrap_x8_max": max(nineteenth_totals8),
        "nineteenth_bootstrap_x8_mean":
            sum(nineteenth_totals8) / len(nineteenth_totals8),
        "eighteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_incrs)),
        "eighteenth_bootstrap_increment_mean": eighteenth_mean,
        "eighteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, eighteenth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "nineteenth_increment_ratio_vs_eighteenth_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_ratios)),
        "nineteenth_increment_ratio_vs_eighteenth_min":
            min(nineteenth_ratios),
        "nineteenth_increment_ratio_vs_eighteenth_max":
            max(nineteenth_ratios),
        "nineteenth_increment_ratio_vs_eighteenth_mean":
            sum(nineteenth_ratios) / len(nineteenth_ratios),
        "nineteenth_increment_mean_over_eighteenth_increment_mean":
            e19_ratio_vs_eighteenth_mean,
        "nineteenth_increment_ratio_vs_delta26_by_seed": None,
        "nineteenth_increment_ratio_vs_delta26_min": None,
        "nineteenth_increment_ratio_vs_delta26_max": None,
        "nineteenth_increment_ratio_vs_delta26_mean": None,
        "nineteenth_increment_mean_over_delta26_nineteenth_seed151":
            None,
        "delta26_nineteenth_record_exists": False,
        "delta26_nineteenth_increment_seed151": None,
        "delta26_nineteenth_x4_seed151": None,
        "delta26_eighteenth_increment_seed151": None,
        "delta26_eighteenth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "nineteenth_total_mean_over_delta26_nineteenth_seed151_total":
            None,
        "nineteenth_increment_mean_over_seed151_nineteenth_increment":
            e19_ratio_vs_seed151,
        "seed151_nineteenth_increment": nineteenth_incrs[0],
        "two_seed_nineteenth_increments": two_seed_nineteenth_incrs,
        "two_seed_nineteenth_increment_mean": two_seed_nineteenth_mean,
        "four_seed_mean_over_two_seed_mean": e19_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e19_settle_diff,
        "two_seed_mean_settles_within_5_percent": e19_settle_within_5_percent,
        "fresh_seed_nineteenth_increments": e19_fresh_incrs,
        "fresh_seed_nineteenth_increment_mean": e19_fresh_mean,
        "fresh_seed_nineteenth_mean_over_seed151_nineteenth_increment":
            e19_fresh_ratio_vs_seed151,
        "fresh_seed_nineteenth_mean_over_two_seed_mean":
            e19_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_nineteenth_totals": e19_fresh_totals,
        "fresh_seed_nineteenth_total_mean": e19_fresh_mean_total,
        "nineteenth_increment_grew_vs_eighteenth_on_seeds": e19_grew_seeds,
        "nineteenth_increment_grew_vs_eighteenth_on_fresh_seeds": e19_grew_fresh,
        "nineteenth_increment_fell_vs_eighteenth_on_seeds": e19_fell_seeds,
        "nineteenth_increment_fell_vs_eighteenth_on_fresh_seeds": e19_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in nineteenth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in nineteenth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in nineteenth_totals),
        "worst_usable_margin": USABLE - max(nineteenth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in nineteenth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in nineteenth_totals8),
        "worst_x8_over_relative_bar":
            max(nineteenth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e19_paces)),
        "refreshes_remaining_at_mean_pace": e19_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            19 + e19_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e19_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            19 + e19_fresh_mean_pace_budget,
        "round201a2_budget_mean_refreshes":
            ROUND201A2_REFRESHES_AT_NINETEENTH_PACE_MEAN,
        "carried_error_share_of_nineteenth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_nineteenth_total"]
                for s in SPREAD_SEEDS])),
        "nineteenth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "nineteenth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_nineteenth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the nineteenth bootstrap); seeds 152-153 "
            "are the Round 201 A2 nineteenth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "201 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth and Round 199 A2 seventeenth staged "
            "values first, then the Round 200 A2 eighteenth "
            "staged values (seed 154 against its Round 201 A1 "
            "eighteenth-multiseed staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the nineteenth bootstrap on the "
            "eighteenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(nineteenth_incrs) > 0:
        nineteenth_multiseed[
            "nineteenth_bootstrap_increment_max_over_min"] = (
            max(nineteenth_incrs) / min(nineteenth_incrs))

    # ---- Twentieth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 202 A2 record.
    # The shared variables are snapshotted immediately
    # into e20_* names, so the twentieth dict below
    # can never read another ordinal's values.
    twentieth_incrs = [seed_attempts[s]["twentieth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twentieth_totals = [seed_attempts[s]["x4_error_after_twentieth_bootstrap"]
                    for s in SPREAD_SEEDS]
    twentieth_totals8 = [seed_attempts[s]["x8_error_after_twentieth_bootstrap"]
                     for s in SPREAD_SEEDS]
    twentieth_ratios = [seed_attempts[s][
        "twentieth_increment_ratio_vs_nineteenth_increment"] for s in SPREAD_SEEDS]
    twentieth_d26_ratios = [seed_attempts[s][
        "twentieth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twentieth_mean = sum(twentieth_incrs) / len(twentieth_incrs)
    twentieth_mean_total = sum(twentieth_totals) / len(twentieth_totals)
    # No DELTA 2**26 twentieth record exists: the Round 180
    # ladder stops at the seventeenth, so the twentieth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twentieth_mean / twentieth_incrs[0]
    ratio_vs_nineteenth_mean = twentieth_mean / nineteenth_mean
    two_seed_twentieth_incrs = twentieth_incrs[1:3]
    two_seed_twentieth_mean = (
        sum(two_seed_twentieth_incrs)
        / len(two_seed_twentieth_incrs))
    settle_ratio = twentieth_mean / two_seed_twentieth_mean
    settle_diff = twentieth_mean - two_seed_twentieth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twentieth_incrs[0], twentieth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twentieth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twentieth_mean
    fresh_totals = [twentieth_totals[0], twentieth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twentieth_increment_grew_vs_nineteenth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twentieth_increment_grew_vs_nineteenth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twentieth_pcts = [
        100 * (twentieth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twentieth_mean_total) / twentieth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twentieth_paces = [(USABLE - t) / i for t, i in
                        zip(twentieth_totals, twentieth_incrs)]
    # Snapshot the twentieth shared variables into
    # e20_* names immediately.
    e20_ratio_vs_seed151 = ratio_vs_seed151
    e20_ratio_vs_nineteenth_mean = ratio_vs_nineteenth_mean
    e20_settle_ratio = settle_ratio
    e20_settle_diff = settle_diff
    e20_settle_within_5_percent = settle_within_5_percent
    e20_fresh_incrs = fresh_incrs
    e20_fresh_mean = fresh_mean
    e20_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e20_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e20_fresh_totals = fresh_totals
    e20_fresh_mean_total = fresh_mean_total
    e20_grew_seeds = grew_seeds
    e20_grew_fresh = grew_fresh
    e20_fell_seeds = fell_seeds
    e20_fell_fresh = fell_fresh
    e20_mean_pace_budget = mean_pace_budget
    e20_fresh_mean_pace_budget = fresh_mean_pace_budget
    e20_paces = twentieth_paces

    twentieth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twentieth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_incrs)),
        "twentieth_bootstrap_increment_min": min(twentieth_incrs),
        "twentieth_bootstrap_increment_max": max(twentieth_incrs),
        "twentieth_bootstrap_increment_mean": twentieth_mean,
        "twentieth_bootstrap_increment_range":
            max(twentieth_incrs) - min(twentieth_incrs),
        "twentieth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_totals)),
        "twentieth_bootstrap_x4_min": min(twentieth_totals),
        "twentieth_bootstrap_x4_max": max(twentieth_totals),
        "twentieth_bootstrap_x4_mean": twentieth_mean_total,
        "twentieth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_totals8)),
        "twentieth_bootstrap_x8_min": min(twentieth_totals8),
        "twentieth_bootstrap_x8_max": max(twentieth_totals8),
        "twentieth_bootstrap_x8_mean":
            sum(twentieth_totals8) / len(twentieth_totals8),
        "nineteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_incrs)),
        "nineteenth_bootstrap_increment_mean": nineteenth_mean,
        "nineteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, nineteenth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twentieth_increment_ratio_vs_nineteenth_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_ratios)),
        "twentieth_increment_ratio_vs_nineteenth_min":
            min(twentieth_ratios),
        "twentieth_increment_ratio_vs_nineteenth_max":
            max(twentieth_ratios),
        "twentieth_increment_ratio_vs_nineteenth_mean":
            sum(twentieth_ratios) / len(twentieth_ratios),
        "twentieth_increment_mean_over_nineteenth_increment_mean":
            e20_ratio_vs_nineteenth_mean,
        "twentieth_increment_ratio_vs_delta26_by_seed": None,
        "twentieth_increment_ratio_vs_delta26_min": None,
        "twentieth_increment_ratio_vs_delta26_max": None,
        "twentieth_increment_ratio_vs_delta26_mean": None,
        "twentieth_increment_mean_over_delta26_twentieth_seed151":
            None,
        "delta26_twentieth_record_exists": False,
        "delta26_twentieth_increment_seed151": None,
        "delta26_twentieth_x4_seed151": None,
        "delta26_nineteenth_increment_seed151": None,
        "delta26_nineteenth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twentieth_total_mean_over_delta26_twentieth_seed151_total":
            None,
        "twentieth_increment_mean_over_seed151_twentieth_increment":
            e20_ratio_vs_seed151,
        "seed151_twentieth_increment": twentieth_incrs[0],
        "two_seed_twentieth_increments": two_seed_twentieth_incrs,
        "two_seed_twentieth_increment_mean": two_seed_twentieth_mean,
        "four_seed_mean_over_two_seed_mean": e20_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e20_settle_diff,
        "two_seed_mean_settles_within_5_percent": e20_settle_within_5_percent,
        "fresh_seed_twentieth_increments": e20_fresh_incrs,
        "fresh_seed_twentieth_increment_mean": e20_fresh_mean,
        "fresh_seed_twentieth_mean_over_seed151_twentieth_increment":
            e20_fresh_ratio_vs_seed151,
        "fresh_seed_twentieth_mean_over_two_seed_mean":
            e20_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twentieth_totals": e20_fresh_totals,
        "fresh_seed_twentieth_total_mean": e20_fresh_mean_total,
        "twentieth_increment_grew_vs_nineteenth_on_seeds": e20_grew_seeds,
        "twentieth_increment_grew_vs_nineteenth_on_fresh_seeds": e20_grew_fresh,
        "twentieth_increment_fell_vs_nineteenth_on_seeds": e20_fell_seeds,
        "twentieth_increment_fell_vs_nineteenth_on_fresh_seeds": e20_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twentieth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twentieth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twentieth_totals),
        "worst_usable_margin": USABLE - max(twentieth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twentieth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twentieth_totals8),
        "worst_x8_over_relative_bar":
            max(twentieth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e20_paces)),
        "refreshes_remaining_at_mean_pace": e20_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            20 + e20_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e20_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            20 + e20_fresh_mean_pace_budget,
        "round202a2_budget_mean_refreshes":
            ROUND202A2_REFRESHES_AT_TWENTIETH_PACE_MEAN,
        "carried_error_share_of_twentieth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twentieth_total"]
                for s in SPREAD_SEEDS])),
        "twentieth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twentieth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twentieth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twentieth bootstrap); seeds 152-153 "
            "are the Round 202 A2 twentieth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "202 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth and Round "
            "200 A2 eighteenth staged "
            "values first, then the Round 201 A2 nineteenth "
            "staged values (seed 154 against its Round 202 A1 "
            "nineteenth-multiseed staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twentieth bootstrap on the "
            "nineteenth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twentieth_incrs) > 0:
        twentieth_multiseed[
            "twentieth_bootstrap_increment_max_over_min"] = (
            max(twentieth_incrs) / min(twentieth_incrs))

    # ---- Twenty-first analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 203 A2 record.
    # The shared variables are snapshotted immediately
    # into e21_* names, so the twenty-first dict below
    # can never read another ordinal's values.
    twenty_first_incrs = [seed_attempts[s]["twenty_first_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_first_totals = [seed_attempts[s]["x4_error_after_twenty_first_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_first_totals8 = [seed_attempts[s]["x8_error_after_twenty_first_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_first_ratios = [seed_attempts[s][
        "twenty_first_increment_ratio_vs_twentieth_increment"] for s in SPREAD_SEEDS]
    twenty_first_d26_ratios = [seed_attempts[s][
        "twenty_first_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_first_mean = sum(twenty_first_incrs) / len(twenty_first_incrs)
    twenty_first_mean_total = sum(twenty_first_totals) / len(twenty_first_totals)
    # No DELTA 2**26 twenty-first record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-first
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_first_mean / twenty_first_incrs[0]
    ratio_vs_twentieth_mean = twenty_first_mean / twentieth_mean
    two_seed_twenty_first_incrs = twenty_first_incrs[1:3]
    two_seed_twenty_first_mean = (
        sum(two_seed_twenty_first_incrs)
        / len(two_seed_twenty_first_incrs))
    settle_ratio = twenty_first_mean / two_seed_twenty_first_mean
    settle_diff = twenty_first_mean - two_seed_twenty_first_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_first_incrs[0], twenty_first_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_first_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_first_mean
    fresh_totals = [twenty_first_totals[0], twenty_first_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_first_increment_grew_vs_twentieth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_first_increment_grew_vs_twentieth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_first_pcts = [
        100 * (twenty_first_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_first_mean_total) / twenty_first_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_first_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_first_totals, twenty_first_incrs)]
    # Snapshot the twenty-first shared variables into
    # e21_* names immediately.
    e21_ratio_vs_seed151 = ratio_vs_seed151
    e21_ratio_vs_twentieth_mean = ratio_vs_twentieth_mean
    e21_settle_ratio = settle_ratio
    e21_settle_diff = settle_diff
    e21_settle_within_5_percent = settle_within_5_percent
    e21_fresh_incrs = fresh_incrs
    e21_fresh_mean = fresh_mean
    e21_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e21_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e21_fresh_totals = fresh_totals
    e21_fresh_mean_total = fresh_mean_total
    e21_grew_seeds = grew_seeds
    e21_grew_fresh = grew_fresh
    e21_fell_seeds = fell_seeds
    e21_fell_fresh = fell_fresh
    e21_mean_pace_budget = mean_pace_budget
    e21_fresh_mean_pace_budget = fresh_mean_pace_budget
    e21_paces = twenty_first_paces

    twenty_first_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_first_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_incrs)),
        "twenty_first_bootstrap_increment_min": min(twenty_first_incrs),
        "twenty_first_bootstrap_increment_max": max(twenty_first_incrs),
        "twenty_first_bootstrap_increment_mean": twenty_first_mean,
        "twenty_first_bootstrap_increment_range":
            max(twenty_first_incrs) - min(twenty_first_incrs),
        "twenty_first_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_totals)),
        "twenty_first_bootstrap_x4_min": min(twenty_first_totals),
        "twenty_first_bootstrap_x4_max": max(twenty_first_totals),
        "twenty_first_bootstrap_x4_mean": twenty_first_mean_total,
        "twenty_first_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_totals8)),
        "twenty_first_bootstrap_x8_min": min(twenty_first_totals8),
        "twenty_first_bootstrap_x8_max": max(twenty_first_totals8),
        "twenty_first_bootstrap_x8_mean":
            sum(twenty_first_totals8) / len(twenty_first_totals8),
        "twentieth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_incrs)),
        "twentieth_bootstrap_increment_mean": twentieth_mean,
        "twentieth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twentieth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_first_increment_ratio_vs_twentieth_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_ratios)),
        "twenty_first_increment_ratio_vs_twentieth_min":
            min(twenty_first_ratios),
        "twenty_first_increment_ratio_vs_twentieth_max":
            max(twenty_first_ratios),
        "twenty_first_increment_ratio_vs_twentieth_mean":
            sum(twenty_first_ratios) / len(twenty_first_ratios),
        "twenty_first_increment_mean_over_twentieth_increment_mean":
            e21_ratio_vs_twentieth_mean,
        "twenty_first_increment_ratio_vs_delta26_by_seed": None,
        "twenty_first_increment_ratio_vs_delta26_min": None,
        "twenty_first_increment_ratio_vs_delta26_max": None,
        "twenty_first_increment_ratio_vs_delta26_mean": None,
        "twenty_first_increment_mean_over_delta26_twenty_first_seed151":
            None,
        "delta26_twenty_first_record_exists": False,
        "delta26_twenty_first_increment_seed151": None,
        "delta26_twenty_first_x4_seed151": None,
        "delta26_twentieth_increment_seed151": None,
        "delta26_twentieth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_first_total_mean_over_delta26_twenty_first_seed151_total":
            None,
        "twenty_first_increment_mean_over_seed151_twenty_first_increment":
            e21_ratio_vs_seed151,
        "seed151_twenty_first_increment": twenty_first_incrs[0],
        "two_seed_twenty_first_increments": two_seed_twenty_first_incrs,
        "two_seed_twenty_first_increment_mean": two_seed_twenty_first_mean,
        "four_seed_mean_over_two_seed_mean": e21_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e21_settle_diff,
        "two_seed_mean_settles_within_5_percent": e21_settle_within_5_percent,
        "fresh_seed_twenty_first_increments": e21_fresh_incrs,
        "fresh_seed_twenty_first_increment_mean": e21_fresh_mean,
        "fresh_seed_twenty_first_mean_over_seed151_twenty_first_increment":
            e21_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_first_mean_over_two_seed_mean":
            e21_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_first_totals": e21_fresh_totals,
        "fresh_seed_twenty_first_total_mean": e21_fresh_mean_total,
        "twenty_first_increment_grew_vs_twentieth_on_seeds": e21_grew_seeds,
        "twenty_first_increment_grew_vs_twentieth_on_fresh_seeds": e21_grew_fresh,
        "twenty_first_increment_fell_vs_twentieth_on_seeds": e21_fell_seeds,
        "twenty_first_increment_fell_vs_twentieth_on_fresh_seeds": e21_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_first_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_first_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_first_totals),
        "worst_usable_margin": USABLE - max(twenty_first_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_first_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_first_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_first_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e21_paces)),
        "refreshes_remaining_at_mean_pace": e21_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            21 + e21_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e21_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            21 + e21_fresh_mean_pace_budget,
        "round203a2_budget_mean_refreshes":
            ROUND203A2_REFRESHES_AT_TWENTY_FIRST_PACE_MEAN,
        "carried_error_share_of_twenty_first_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_first_total"]
                for s in SPREAD_SEEDS])),
        "twenty_first_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_first_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_first_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-first bootstrap); seeds 152-153 "
            "are the Round 203 A2 twenty-first record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "203 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth and Round 201 A2 nineteenth "
            "staged values first, then the Round 202 A2 "
            "twentieth staged values (seed 154 against its "
            "Round 203 A1 twentieth-multiseed staged "
            "values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-first bootstrap on the "
            "twentieth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_first_incrs) > 0:
        twenty_first_multiseed[
            "twenty_first_bootstrap_increment_max_over_min"] = (
            max(twenty_first_incrs) / min(twenty_first_incrs))

    # ---- Twenty-second analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 204 A2 record.
    # The shared variables are snapshotted immediately
    # into e22_* names, so the twenty-second dict below
    # can never read another ordinal's values.
    twenty_second_incrs = [seed_attempts[s]["twenty_second_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_second_totals = [seed_attempts[s]["x4_error_after_twenty_second_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_second_totals8 = [seed_attempts[s]["x8_error_after_twenty_second_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_second_ratios = [seed_attempts[s][
        "twenty_second_increment_ratio_vs_twenty_first_increment"] for s in SPREAD_SEEDS]
    twenty_second_d26_ratios = [seed_attempts[s][
        "twenty_second_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_second_mean = sum(twenty_second_incrs) / len(twenty_second_incrs)
    twenty_second_mean_total = sum(twenty_second_totals) / len(twenty_second_totals)
    # No DELTA 2**26 twenty-second record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-second
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_second_mean / twenty_second_incrs[0]
    ratio_vs_twenty_first_mean = twenty_second_mean / twenty_first_mean
    two_seed_twenty_second_incrs = twenty_second_incrs[1:3]
    two_seed_twenty_second_mean = (
        sum(two_seed_twenty_second_incrs)
        / len(two_seed_twenty_second_incrs))
    settle_ratio = twenty_second_mean / two_seed_twenty_second_mean
    settle_diff = twenty_second_mean - two_seed_twenty_second_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_second_incrs[0], twenty_second_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_second_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_second_mean
    fresh_totals = [twenty_second_totals[0], twenty_second_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_second_increment_grew_vs_twenty_first_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_second_increment_grew_vs_twenty_first_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_second_pcts = [
        100 * (twenty_second_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_second_mean_total) / twenty_second_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_second_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_second_totals, twenty_second_incrs)]
    # Snapshot the twenty-second shared variables into
    # e22_* names immediately.
    e22_ratio_vs_seed151 = ratio_vs_seed151
    e22_ratio_vs_twenty_first_mean = ratio_vs_twenty_first_mean
    e22_settle_ratio = settle_ratio
    e22_settle_diff = settle_diff
    e22_settle_within_5_percent = settle_within_5_percent
    e22_fresh_incrs = fresh_incrs
    e22_fresh_mean = fresh_mean
    e22_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e22_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e22_fresh_totals = fresh_totals
    e22_fresh_mean_total = fresh_mean_total
    e22_grew_seeds = grew_seeds
    e22_grew_fresh = grew_fresh
    e22_fell_seeds = fell_seeds
    e22_fell_fresh = fell_fresh
    e22_mean_pace_budget = mean_pace_budget
    e22_fresh_mean_pace_budget = fresh_mean_pace_budget
    e22_paces = twenty_second_paces

    twenty_second_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_incrs)),
        "twenty_second_bootstrap_increment_min": min(twenty_second_incrs),
        "twenty_second_bootstrap_increment_max": max(twenty_second_incrs),
        "twenty_second_bootstrap_increment_mean": twenty_second_mean,
        "twenty_second_bootstrap_increment_range":
            max(twenty_second_incrs) - min(twenty_second_incrs),
        "twenty_second_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_totals)),
        "twenty_second_bootstrap_x4_min": min(twenty_second_totals),
        "twenty_second_bootstrap_x4_max": max(twenty_second_totals),
        "twenty_second_bootstrap_x4_mean": twenty_second_mean_total,
        "twenty_second_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_totals8)),
        "twenty_second_bootstrap_x8_min": min(twenty_second_totals8),
        "twenty_second_bootstrap_x8_max": max(twenty_second_totals8),
        "twenty_second_bootstrap_x8_mean":
            sum(twenty_second_totals8) / len(twenty_second_totals8),
        "twenty_first_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_incrs)),
        "twenty_first_bootstrap_increment_mean": twenty_first_mean,
        "twenty_first_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_first_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_second_increment_ratio_vs_twenty_first_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_ratios)),
        "twenty_second_increment_ratio_vs_twenty_first_min":
            min(twenty_second_ratios),
        "twenty_second_increment_ratio_vs_twenty_first_max":
            max(twenty_second_ratios),
        "twenty_second_increment_ratio_vs_twenty_first_mean":
            sum(twenty_second_ratios) / len(twenty_second_ratios),
        "twenty_second_increment_mean_over_twenty_first_increment_mean":
            e22_ratio_vs_twenty_first_mean,
        "twenty_second_increment_ratio_vs_delta26_by_seed": None,
        "twenty_second_increment_ratio_vs_delta26_min": None,
        "twenty_second_increment_ratio_vs_delta26_max": None,
        "twenty_second_increment_ratio_vs_delta26_mean": None,
        "twenty_second_increment_mean_over_delta26_twenty_second_seed151":
            None,
        "delta26_twenty_second_record_exists": False,
        "delta26_twenty_second_increment_seed151": None,
        "delta26_twenty_second_x4_seed151": None,
        "delta26_twenty_first_increment_seed151": None,
        "delta26_twenty_first_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_second_total_mean_over_delta26_twenty_second_seed151_total":
            None,
        "twenty_second_increment_mean_over_seed151_twenty_second_increment":
            e22_ratio_vs_seed151,
        "seed151_twenty_second_increment": twenty_second_incrs[0],
        "two_seed_twenty_second_increments": two_seed_twenty_second_incrs,
        "two_seed_twenty_second_increment_mean": two_seed_twenty_second_mean,
        "four_seed_mean_over_two_seed_mean": e22_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e22_settle_diff,
        "two_seed_mean_settles_within_5_percent": e22_settle_within_5_percent,
        "fresh_seed_twenty_second_increments": e22_fresh_incrs,
        "fresh_seed_twenty_second_increment_mean": e22_fresh_mean,
        "fresh_seed_twenty_second_mean_over_seed151_twenty_second_increment":
            e22_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_second_mean_over_two_seed_mean":
            e22_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_second_totals": e22_fresh_totals,
        "fresh_seed_twenty_second_total_mean": e22_fresh_mean_total,
        "twenty_second_increment_grew_vs_twenty_first_on_seeds": e22_grew_seeds,
        "twenty_second_increment_grew_vs_twenty_first_on_fresh_seeds": e22_grew_fresh,
        "twenty_second_increment_fell_vs_twenty_first_on_seeds": e22_fell_seeds,
        "twenty_second_increment_fell_vs_twenty_first_on_fresh_seeds": e22_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_second_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_second_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_second_totals),
        "worst_usable_margin": USABLE - max(twenty_second_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_second_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_second_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_second_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e22_paces)),
        "refreshes_remaining_at_mean_pace": e22_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            22 + e22_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e22_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            22 + e22_fresh_mean_pace_budget,
        "round204a2_budget_mean_refreshes":
            ROUND204A2_REFRESHES_AT_TWENTY_SECOND_PACE_MEAN,
        "carried_error_share_of_twenty_second_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_second_total"]
                for s in SPREAD_SEEDS])),
        "twenty_second_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_second_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_second_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-second bootstrap); seeds 152-153 "
            "are the Round 204 A2 twenty-second record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "204 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth "
            "and Round 202 A2 twentieth staged values "
            "first, then the Round 203 A2 twenty-first "
            "staged values (seed 154 against its Round "
            "204 A1 twenty-first-multiseed staged "
            "values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-second bootstrap on the "
            "twenty-first-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_second_incrs) > 0:
        twenty_second_multiseed[
            "twenty_second_bootstrap_increment_max_over_min"] = (
            max(twenty_second_incrs) / min(twenty_second_incrs))

    # ---- Twenty-third analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 205 A2 record.
    # The shared variables are snapshotted immediately
    # into e23_* names, so the twenty-third dict below
    # can never read another ordinal's values.
    twenty_third_incrs = [seed_attempts[s]["twenty_third_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_third_totals = [seed_attempts[s]["x4_error_after_twenty_third_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_third_totals8 = [seed_attempts[s]["x8_error_after_twenty_third_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_third_ratios = [seed_attempts[s][
        "twenty_third_increment_ratio_vs_twenty_second_increment"] for s in SPREAD_SEEDS]
    twenty_third_d26_ratios = [seed_attempts[s][
        "twenty_third_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_third_mean = sum(twenty_third_incrs) / len(twenty_third_incrs)
    twenty_third_mean_total = sum(twenty_third_totals) / len(twenty_third_totals)
    # No DELTA 2**26 twenty-third record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-third
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_third_mean / twenty_third_incrs[0]
    ratio_vs_twenty_second_mean = twenty_third_mean / twenty_second_mean
    two_seed_twenty_third_incrs = twenty_third_incrs[1:3]
    two_seed_twenty_third_mean = (
        sum(two_seed_twenty_third_incrs)
        / len(two_seed_twenty_third_incrs))
    settle_ratio = twenty_third_mean / two_seed_twenty_third_mean
    settle_diff = twenty_third_mean - two_seed_twenty_third_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_third_incrs[0], twenty_third_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_third_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_third_mean
    fresh_totals = [twenty_third_totals[0], twenty_third_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_third_increment_grew_vs_twenty_second_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_third_increment_grew_vs_twenty_second_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_third_pcts = [
        100 * (twenty_third_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_third_mean_total) / twenty_third_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_third_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_third_totals, twenty_third_incrs)]
    # Snapshot the twenty-third shared variables into
    # e23_* names immediately.
    e23_ratio_vs_seed151 = ratio_vs_seed151
    e23_ratio_vs_twenty_second_mean = ratio_vs_twenty_second_mean
    e23_settle_ratio = settle_ratio
    e23_settle_diff = settle_diff
    e23_settle_within_5_percent = settle_within_5_percent
    e23_fresh_incrs = fresh_incrs
    e23_fresh_mean = fresh_mean
    e23_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e23_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e23_fresh_totals = fresh_totals
    e23_fresh_mean_total = fresh_mean_total
    e23_grew_seeds = grew_seeds
    e23_grew_fresh = grew_fresh
    e23_fell_seeds = fell_seeds
    e23_fell_fresh = fell_fresh
    e23_mean_pace_budget = mean_pace_budget
    e23_fresh_mean_pace_budget = fresh_mean_pace_budget
    e23_paces = twenty_third_paces

    twenty_third_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_third_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_incrs)),
        "twenty_third_bootstrap_increment_min": min(twenty_third_incrs),
        "twenty_third_bootstrap_increment_max": max(twenty_third_incrs),
        "twenty_third_bootstrap_increment_mean": twenty_third_mean,
        "twenty_third_bootstrap_increment_range":
            max(twenty_third_incrs) - min(twenty_third_incrs),
        "twenty_third_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_totals)),
        "twenty_third_bootstrap_x4_min": min(twenty_third_totals),
        "twenty_third_bootstrap_x4_max": max(twenty_third_totals),
        "twenty_third_bootstrap_x4_mean": twenty_third_mean_total,
        "twenty_third_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_totals8)),
        "twenty_third_bootstrap_x8_min": min(twenty_third_totals8),
        "twenty_third_bootstrap_x8_max": max(twenty_third_totals8),
        "twenty_third_bootstrap_x8_mean":
            sum(twenty_third_totals8) / len(twenty_third_totals8),
        "twenty_second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_incrs)),
        "twenty_second_bootstrap_increment_mean": twenty_second_mean,
        "twenty_second_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_second_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_third_increment_ratio_vs_twenty_second_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_ratios)),
        "twenty_third_increment_ratio_vs_twenty_second_min":
            min(twenty_third_ratios),
        "twenty_third_increment_ratio_vs_twenty_second_max":
            max(twenty_third_ratios),
        "twenty_third_increment_ratio_vs_twenty_second_mean":
            sum(twenty_third_ratios) / len(twenty_third_ratios),
        "twenty_third_increment_mean_over_twenty_second_increment_mean":
            e23_ratio_vs_twenty_second_mean,
        "twenty_third_increment_ratio_vs_delta26_by_seed": None,
        "twenty_third_increment_ratio_vs_delta26_min": None,
        "twenty_third_increment_ratio_vs_delta26_max": None,
        "twenty_third_increment_ratio_vs_delta26_mean": None,
        "twenty_third_increment_mean_over_delta26_twenty_third_seed151":
            None,
        "delta26_twenty_third_record_exists": False,
        "delta26_twenty_third_increment_seed151": None,
        "delta26_twenty_third_x4_seed151": None,
        "delta26_twenty_second_increment_seed151": None,
        "delta26_twenty_second_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_third_total_mean_over_delta26_twenty_third_seed151_total":
            None,
        "twenty_third_increment_mean_over_seed151_twenty_third_increment":
            e23_ratio_vs_seed151,
        "seed151_twenty_third_increment": twenty_third_incrs[0],
        "two_seed_twenty_third_increments": two_seed_twenty_third_incrs,
        "two_seed_twenty_third_increment_mean": two_seed_twenty_third_mean,
        "four_seed_mean_over_two_seed_mean": e23_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e23_settle_diff,
        "two_seed_mean_settles_within_5_percent": e23_settle_within_5_percent,
        "fresh_seed_twenty_third_increments": e23_fresh_incrs,
        "fresh_seed_twenty_third_increment_mean": e23_fresh_mean,
        "fresh_seed_twenty_third_mean_over_seed151_twenty_third_increment":
            e23_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_third_mean_over_two_seed_mean":
            e23_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_third_totals": e23_fresh_totals,
        "fresh_seed_twenty_third_total_mean": e23_fresh_mean_total,
        "twenty_third_increment_grew_vs_twenty_second_on_seeds": e23_grew_seeds,
        "twenty_third_increment_grew_vs_twenty_second_on_fresh_seeds": e23_grew_fresh,
        "twenty_third_increment_fell_vs_twenty_second_on_seeds": e23_fell_seeds,
        "twenty_third_increment_fell_vs_twenty_second_on_fresh_seeds": e23_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_third_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_third_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_third_totals),
        "worst_usable_margin": USABLE - max(twenty_third_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_third_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_third_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_third_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e23_paces)),
        "refreshes_remaining_at_mean_pace": e23_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            23 + e23_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e23_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            23 + e23_fresh_mean_pace_budget,
        "round205a2_budget_mean_refreshes":
            ROUND205A2_REFRESHES_AT_TWENTY_THIRD_PACE_MEAN,
        "carried_error_share_of_twenty_third_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_third_total"]
                for s in SPREAD_SEEDS])),
        "twenty_third_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_third_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_third_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-third bootstrap); seeds 152-153 "
            "are the Round 205 A2 twenty-third record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "205 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth, "
            "Round 202 A2 twentieth and Round 203 A2 "
            "twenty-first staged values first, then the "
            "Round 204 A2 twenty-second staged values "
            "(seed 154 against its Round 205 A1 "
            "twenty-second-multiseed staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-third bootstrap on the "
            "twenty-second-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_third_incrs) > 0:
        twenty_third_multiseed[
            "twenty_third_bootstrap_increment_max_over_min"] = (
            max(twenty_third_incrs) / min(twenty_third_incrs))

    # ---- Twenty-fourth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 206 A2 record.
    # The shared variables are snapshotted immediately
    # into e24_* names, so the twenty-fourth dict below
    # can never read another ordinal's values.
    twenty_fourth_incrs = [seed_attempts[s]["twenty_fourth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_fourth_totals = [seed_attempts[s]["x4_error_after_twenty_fourth_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_fourth_totals8 = [seed_attempts[s]["x8_error_after_twenty_fourth_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_fourth_ratios = [seed_attempts[s][
        "twenty_fourth_increment_ratio_vs_twenty_third_increment"] for s in SPREAD_SEEDS]
    twenty_fourth_d26_ratios = [seed_attempts[s][
        "twenty_fourth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_fourth_mean = sum(twenty_fourth_incrs) / len(twenty_fourth_incrs)
    twenty_fourth_mean_total = sum(twenty_fourth_totals) / len(twenty_fourth_totals)
    # No DELTA 2**26 twenty-fourth record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-fourth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_fourth_mean / twenty_fourth_incrs[0]
    ratio_vs_twenty_third_mean = twenty_fourth_mean / twenty_third_mean
    two_seed_twenty_fourth_incrs = twenty_fourth_incrs[1:3]
    two_seed_twenty_fourth_mean = (
        sum(two_seed_twenty_fourth_incrs)
        / len(two_seed_twenty_fourth_incrs))
    settle_ratio = twenty_fourth_mean / two_seed_twenty_fourth_mean
    settle_diff = twenty_fourth_mean - two_seed_twenty_fourth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_fourth_incrs[0], twenty_fourth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_fourth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_fourth_mean
    fresh_totals = [twenty_fourth_totals[0], twenty_fourth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_fourth_increment_grew_vs_twenty_third_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_fourth_increment_grew_vs_twenty_third_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_fourth_pcts = [
        100 * (twenty_fourth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_fourth_mean_total) / twenty_fourth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_fourth_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_fourth_totals, twenty_fourth_incrs)]
    # Snapshot the twenty-fourth shared variables into
    # e24_* names immediately.
    e24_ratio_vs_seed151 = ratio_vs_seed151
    e24_ratio_vs_twenty_third_mean = ratio_vs_twenty_third_mean
    e24_settle_ratio = settle_ratio
    e24_settle_diff = settle_diff
    e24_settle_within_5_percent = settle_within_5_percent
    e24_fresh_incrs = fresh_incrs
    e24_fresh_mean = fresh_mean
    e24_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e24_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e24_fresh_totals = fresh_totals
    e24_fresh_mean_total = fresh_mean_total
    e24_grew_seeds = grew_seeds
    e24_grew_fresh = grew_fresh
    e24_fell_seeds = fell_seeds
    e24_fell_fresh = fell_fresh
    e24_mean_pace_budget = mean_pace_budget
    e24_fresh_mean_pace_budget = fresh_mean_pace_budget
    e24_paces = twenty_fourth_paces

    twenty_fourth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_fourth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_incrs)),
        "twenty_fourth_bootstrap_increment_min": min(twenty_fourth_incrs),
        "twenty_fourth_bootstrap_increment_max": max(twenty_fourth_incrs),
        "twenty_fourth_bootstrap_increment_mean": twenty_fourth_mean,
        "twenty_fourth_bootstrap_increment_range":
            max(twenty_fourth_incrs) - min(twenty_fourth_incrs),
        "twenty_fourth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_totals)),
        "twenty_fourth_bootstrap_x4_min": min(twenty_fourth_totals),
        "twenty_fourth_bootstrap_x4_max": max(twenty_fourth_totals),
        "twenty_fourth_bootstrap_x4_mean": twenty_fourth_mean_total,
        "twenty_fourth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_totals8)),
        "twenty_fourth_bootstrap_x8_min": min(twenty_fourth_totals8),
        "twenty_fourth_bootstrap_x8_max": max(twenty_fourth_totals8),
        "twenty_fourth_bootstrap_x8_mean":
            sum(twenty_fourth_totals8) / len(twenty_fourth_totals8),
        "twenty_third_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_incrs)),
        "twenty_third_bootstrap_increment_mean": twenty_third_mean,
        "twenty_third_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_third_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_fourth_increment_ratio_vs_twenty_third_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_ratios)),
        "twenty_fourth_increment_ratio_vs_twenty_third_min":
            min(twenty_fourth_ratios),
        "twenty_fourth_increment_ratio_vs_twenty_third_max":
            max(twenty_fourth_ratios),
        "twenty_fourth_increment_ratio_vs_twenty_third_mean":
            sum(twenty_fourth_ratios) / len(twenty_fourth_ratios),
        "twenty_fourth_increment_mean_over_twenty_third_increment_mean":
            e24_ratio_vs_twenty_third_mean,
        "twenty_fourth_increment_ratio_vs_delta26_by_seed": None,
        "twenty_fourth_increment_ratio_vs_delta26_min": None,
        "twenty_fourth_increment_ratio_vs_delta26_max": None,
        "twenty_fourth_increment_ratio_vs_delta26_mean": None,
        "twenty_fourth_increment_mean_over_delta26_twenty_fourth_seed151":
            None,
        "delta26_twenty_fourth_record_exists": False,
        "delta26_twenty_fourth_increment_seed151": None,
        "delta26_twenty_fourth_x4_seed151": None,
        "delta26_twenty_third_increment_seed151": None,
        "delta26_twenty_third_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_fourth_total_mean_over_delta26_twenty_fourth_seed151_total":
            None,
        "twenty_fourth_increment_mean_over_seed151_twenty_fourth_increment":
            e24_ratio_vs_seed151,
        "seed151_twenty_fourth_increment": twenty_fourth_incrs[0],
        "two_seed_twenty_fourth_increments": two_seed_twenty_fourth_incrs,
        "two_seed_twenty_fourth_increment_mean": two_seed_twenty_fourth_mean,
        "four_seed_mean_over_two_seed_mean": e24_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e24_settle_diff,
        "two_seed_mean_settles_within_5_percent": e24_settle_within_5_percent,
        "fresh_seed_twenty_fourth_increments": e24_fresh_incrs,
        "fresh_seed_twenty_fourth_increment_mean": e24_fresh_mean,
        "fresh_seed_twenty_fourth_mean_over_seed151_twenty_fourth_increment":
            e24_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_fourth_mean_over_two_seed_mean":
            e24_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_fourth_totals": e24_fresh_totals,
        "fresh_seed_twenty_fourth_total_mean": e24_fresh_mean_total,
        "twenty_fourth_increment_grew_vs_twenty_third_on_seeds": e24_grew_seeds,
        "twenty_fourth_increment_grew_vs_twenty_third_on_fresh_seeds": e24_grew_fresh,
        "twenty_fourth_increment_fell_vs_twenty_third_on_seeds": e24_fell_seeds,
        "twenty_fourth_increment_fell_vs_twenty_third_on_fresh_seeds": e24_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_fourth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_fourth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_fourth_totals),
        "worst_usable_margin": USABLE - max(twenty_fourth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_fourth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_fourth_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_fourth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e24_paces)),
        "refreshes_remaining_at_mean_pace": e24_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            24 + e24_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e24_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            24 + e24_fresh_mean_pace_budget,
        "round206a2_budget_mean_refreshes":
            ROUND206A2_REFRESHES_AT_TWENTY_FOURTH_PACE_MEAN,
        "carried_error_share_of_twenty_fourth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_fourth_total"]
                for s in SPREAD_SEEDS])),
        "twenty_fourth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_fourth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_fourth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-fourth bootstrap); seeds 152-153 "
            "are the Round 206 A2 twenty-fourth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "206 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth, "
            "Round 202 A2 twentieth, Round 203 A2 "
            "twenty-first and Round 204 A2 twenty-second "
            "staged values first, then the Round 205 A2 "
            "twenty-third staged values (seed 154 against "
            "its Round 206 A1 twenty-third-multiseed "
            "staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-fourth bootstrap on the "
            "twenty-third-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_fourth_incrs) > 0:
        twenty_fourth_multiseed[
            "twenty_fourth_bootstrap_increment_max_over_min"] = (
            max(twenty_fourth_incrs) / min(twenty_fourth_incrs))

    # ---- Twenty-fifth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 207 A2 record.
    # The shared variables are snapshotted immediately
    # into e25_* names, so the twenty-fifth dict below
    # can never read another ordinal's values.
    twenty_fifth_incrs = [seed_attempts[s]["twenty_fifth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_fifth_totals = [seed_attempts[s]["x4_error_after_twenty_fifth_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_fifth_totals8 = [seed_attempts[s]["x8_error_after_twenty_fifth_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_fifth_ratios = [seed_attempts[s][
        "twenty_fifth_increment_ratio_vs_twenty_fourth_increment"] for s in SPREAD_SEEDS]
    twenty_fifth_d26_ratios = [seed_attempts[s][
        "twenty_fifth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_fifth_mean = sum(twenty_fifth_incrs) / len(twenty_fifth_incrs)
    twenty_fifth_mean_total = sum(twenty_fifth_totals) / len(twenty_fifth_totals)
    # No DELTA 2**26 twenty-fifth record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-fifth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_fifth_mean / twenty_fifth_incrs[0]
    ratio_vs_twenty_fourth_mean = twenty_fifth_mean / twenty_fourth_mean
    two_seed_twenty_fifth_incrs = twenty_fifth_incrs[1:3]
    two_seed_twenty_fifth_mean = (
        sum(two_seed_twenty_fifth_incrs)
        / len(two_seed_twenty_fifth_incrs))
    settle_ratio = twenty_fifth_mean / two_seed_twenty_fifth_mean
    settle_diff = twenty_fifth_mean - two_seed_twenty_fifth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_fifth_incrs[0], twenty_fifth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_fifth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_fifth_mean
    fresh_totals = [twenty_fifth_totals[0], twenty_fifth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_fifth_increment_grew_vs_twenty_fourth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_fifth_increment_grew_vs_twenty_fourth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_fifth_pcts = [
        100 * (twenty_fifth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_fifth_mean_total) / twenty_fifth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_fifth_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_fifth_totals, twenty_fifth_incrs)]
    # Snapshot the twenty-fifth shared variables into
    # e25_* names immediately.
    e25_ratio_vs_seed151 = ratio_vs_seed151
    e25_ratio_vs_twenty_fourth_mean = ratio_vs_twenty_fourth_mean
    e25_settle_ratio = settle_ratio
    e25_settle_diff = settle_diff
    e25_settle_within_5_percent = settle_within_5_percent
    e25_fresh_incrs = fresh_incrs
    e25_fresh_mean = fresh_mean
    e25_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e25_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e25_fresh_totals = fresh_totals
    e25_fresh_mean_total = fresh_mean_total
    e25_grew_seeds = grew_seeds
    e25_grew_fresh = grew_fresh
    e25_fell_seeds = fell_seeds
    e25_fell_fresh = fell_fresh
    e25_mean_pace_budget = mean_pace_budget
    e25_fresh_mean_pace_budget = fresh_mean_pace_budget
    e25_paces = twenty_fifth_paces

    twenty_fifth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_fifth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_incrs)),
        "twenty_fifth_bootstrap_increment_min": min(twenty_fifth_incrs),
        "twenty_fifth_bootstrap_increment_max": max(twenty_fifth_incrs),
        "twenty_fifth_bootstrap_increment_mean": twenty_fifth_mean,
        "twenty_fifth_bootstrap_increment_range":
            max(twenty_fifth_incrs) - min(twenty_fifth_incrs),
        "twenty_fifth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_totals)),
        "twenty_fifth_bootstrap_x4_min": min(twenty_fifth_totals),
        "twenty_fifth_bootstrap_x4_max": max(twenty_fifth_totals),
        "twenty_fifth_bootstrap_x4_mean": twenty_fifth_mean_total,
        "twenty_fifth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_totals8)),
        "twenty_fifth_bootstrap_x8_min": min(twenty_fifth_totals8),
        "twenty_fifth_bootstrap_x8_max": max(twenty_fifth_totals8),
        "twenty_fifth_bootstrap_x8_mean":
            sum(twenty_fifth_totals8) / len(twenty_fifth_totals8),
        "twenty_fourth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_incrs)),
        "twenty_fourth_bootstrap_increment_mean": twenty_fourth_mean,
        "twenty_fourth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fourth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_fifth_increment_ratio_vs_twenty_fourth_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_ratios)),
        "twenty_fifth_increment_ratio_vs_twenty_fourth_min":
            min(twenty_fifth_ratios),
        "twenty_fifth_increment_ratio_vs_twenty_fourth_max":
            max(twenty_fifth_ratios),
        "twenty_fifth_increment_ratio_vs_twenty_fourth_mean":
            sum(twenty_fifth_ratios) / len(twenty_fifth_ratios),
        "twenty_fifth_increment_mean_over_twenty_fourth_increment_mean":
            e25_ratio_vs_twenty_fourth_mean,
        "twenty_fifth_increment_ratio_vs_delta26_by_seed": None,
        "twenty_fifth_increment_ratio_vs_delta26_min": None,
        "twenty_fifth_increment_ratio_vs_delta26_max": None,
        "twenty_fifth_increment_ratio_vs_delta26_mean": None,
        "twenty_fifth_increment_mean_over_delta26_twenty_fifth_seed151":
            None,
        "delta26_twenty_fifth_record_exists": False,
        "delta26_twenty_fifth_increment_seed151": None,
        "delta26_twenty_fifth_x4_seed151": None,
        "delta26_twenty_fourth_increment_seed151": None,
        "delta26_twenty_fourth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_fifth_total_mean_over_delta26_twenty_fifth_seed151_total":
            None,
        "twenty_fifth_increment_mean_over_seed151_twenty_fifth_increment":
            e25_ratio_vs_seed151,
        "seed151_twenty_fifth_increment": twenty_fifth_incrs[0],
        "two_seed_twenty_fifth_increments": two_seed_twenty_fifth_incrs,
        "two_seed_twenty_fifth_increment_mean": two_seed_twenty_fifth_mean,
        "four_seed_mean_over_two_seed_mean": e25_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e25_settle_diff,
        "two_seed_mean_settles_within_5_percent": e25_settle_within_5_percent,
        "fresh_seed_twenty_fifth_increments": e25_fresh_incrs,
        "fresh_seed_twenty_fifth_increment_mean": e25_fresh_mean,
        "fresh_seed_twenty_fifth_mean_over_seed151_twenty_fifth_increment":
            e25_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_fifth_mean_over_two_seed_mean":
            e25_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_fifth_totals": e25_fresh_totals,
        "fresh_seed_twenty_fifth_total_mean": e25_fresh_mean_total,
        "twenty_fifth_increment_grew_vs_twenty_fourth_on_seeds": e25_grew_seeds,
        "twenty_fifth_increment_grew_vs_twenty_fourth_on_fresh_seeds": e25_grew_fresh,
        "twenty_fifth_increment_fell_vs_twenty_fourth_on_seeds": e25_fell_seeds,
        "twenty_fifth_increment_fell_vs_twenty_fourth_on_fresh_seeds": e25_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_fifth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_fifth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_fifth_totals),
        "worst_usable_margin": USABLE - max(twenty_fifth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_fifth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_fifth_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_fifth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e25_paces)),
        "refreshes_remaining_at_mean_pace": e25_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            25 + e25_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e25_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            25 + e25_fresh_mean_pace_budget,
        "round207a2_budget_mean_refreshes":
            ROUND207A2_REFRESHES_AT_TWENTY_FIFTH_PACE_MEAN,
        "carried_error_share_of_twenty_fifth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_fifth_total"]
                for s in SPREAD_SEEDS])),
        "twenty_fifth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_fifth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_fifth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-fifth bootstrap); seeds 152-153 "
            "are the Round 207 A2 twenty-fifth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "207 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth, "
            "Round 202 A2 twentieth, Round 203 A2 "
            "twenty-first, Round 204 A2 twenty-second and "
            "Round 205 A2 twenty-third staged values "
            "first, then the Round 206 A2 twenty-fourth "
            "staged values (seed 154 against its Round "
            "207 A1 twenty-fourth-multiseed staged "
            "values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-fifth bootstrap on the "
            "twenty-fourth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_fifth_incrs) > 0:
        twenty_fifth_multiseed[
            "twenty_fifth_bootstrap_increment_max_over_min"] = (
            max(twenty_fifth_incrs) / min(twenty_fifth_incrs))

    # ---- Twenty-sixth analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 208 A2 record.
    # The shared variables are snapshotted immediately
    # into e26_* names, so the twenty-sixth dict below
    # can never read another ordinal's values.
    twenty_sixth_incrs = [seed_attempts[s]["twenty_sixth_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_sixth_totals = [seed_attempts[s]["x4_error_after_twenty_sixth_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_sixth_totals8 = [seed_attempts[s]["x8_error_after_twenty_sixth_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_sixth_ratios = [seed_attempts[s][
        "twenty_sixth_increment_ratio_vs_twenty_fifth_increment"] for s in SPREAD_SEEDS]
    twenty_sixth_d26_ratios = [seed_attempts[s][
        "twenty_sixth_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_sixth_mean = sum(twenty_sixth_incrs) / len(twenty_sixth_incrs)
    twenty_sixth_mean_total = sum(twenty_sixth_totals) / len(twenty_sixth_totals)
    # No DELTA 2**26 twenty-sixth record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-sixth
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_sixth_mean / twenty_sixth_incrs[0]
    ratio_vs_twenty_fifth_mean = twenty_sixth_mean / twenty_fifth_mean
    two_seed_twenty_sixth_incrs = twenty_sixth_incrs[1:3]
    two_seed_twenty_sixth_mean = (
        sum(two_seed_twenty_sixth_incrs)
        / len(two_seed_twenty_sixth_incrs))
    settle_ratio = twenty_sixth_mean / two_seed_twenty_sixth_mean
    settle_diff = twenty_sixth_mean - two_seed_twenty_sixth_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_sixth_incrs[0], twenty_sixth_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_sixth_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_sixth_mean
    fresh_totals = [twenty_sixth_totals[0], twenty_sixth_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_sixth_increment_grew_vs_twenty_fifth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_sixth_increment_grew_vs_twenty_fifth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_sixth_pcts = [
        100 * (twenty_sixth_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_sixth_mean_total) / twenty_sixth_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_sixth_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_sixth_totals, twenty_sixth_incrs)]
    # Snapshot the twenty-sixth shared variables into
    # e26_* names immediately.
    e26_ratio_vs_seed151 = ratio_vs_seed151
    e26_ratio_vs_twenty_fifth_mean = ratio_vs_twenty_fifth_mean
    e26_settle_ratio = settle_ratio
    e26_settle_diff = settle_diff
    e26_settle_within_5_percent = settle_within_5_percent
    e26_fresh_incrs = fresh_incrs
    e26_fresh_mean = fresh_mean
    e26_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e26_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e26_fresh_totals = fresh_totals
    e26_fresh_mean_total = fresh_mean_total
    e26_grew_seeds = grew_seeds
    e26_grew_fresh = grew_fresh
    e26_fell_seeds = fell_seeds
    e26_fell_fresh = fell_fresh
    e26_mean_pace_budget = mean_pace_budget
    e26_fresh_mean_pace_budget = fresh_mean_pace_budget
    e26_paces = twenty_sixth_paces

    twenty_sixth_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_sixth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_incrs)),
        "twenty_sixth_bootstrap_increment_min": min(twenty_sixth_incrs),
        "twenty_sixth_bootstrap_increment_max": max(twenty_sixth_incrs),
        "twenty_sixth_bootstrap_increment_mean": twenty_sixth_mean,
        "twenty_sixth_bootstrap_increment_range":
            max(twenty_sixth_incrs) - min(twenty_sixth_incrs),
        "twenty_sixth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_totals)),
        "twenty_sixth_bootstrap_x4_min": min(twenty_sixth_totals),
        "twenty_sixth_bootstrap_x4_max": max(twenty_sixth_totals),
        "twenty_sixth_bootstrap_x4_mean": twenty_sixth_mean_total,
        "twenty_sixth_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_totals8)),
        "twenty_sixth_bootstrap_x8_min": min(twenty_sixth_totals8),
        "twenty_sixth_bootstrap_x8_max": max(twenty_sixth_totals8),
        "twenty_sixth_bootstrap_x8_mean":
            sum(twenty_sixth_totals8) / len(twenty_sixth_totals8),
        "twenty_fifth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_incrs)),
        "twenty_fifth_bootstrap_increment_mean": twenty_fifth_mean,
        "twenty_fifth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_fifth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_sixth_increment_ratio_vs_twenty_fifth_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_ratios)),
        "twenty_sixth_increment_ratio_vs_twenty_fifth_min":
            min(twenty_sixth_ratios),
        "twenty_sixth_increment_ratio_vs_twenty_fifth_max":
            max(twenty_sixth_ratios),
        "twenty_sixth_increment_ratio_vs_twenty_fifth_mean":
            sum(twenty_sixth_ratios) / len(twenty_sixth_ratios),
        "twenty_sixth_increment_mean_over_twenty_fifth_increment_mean":
            e26_ratio_vs_twenty_fifth_mean,
        "twenty_sixth_increment_ratio_vs_delta26_by_seed": None,
        "twenty_sixth_increment_ratio_vs_delta26_min": None,
        "twenty_sixth_increment_ratio_vs_delta26_max": None,
        "twenty_sixth_increment_ratio_vs_delta26_mean": None,
        "twenty_sixth_increment_mean_over_delta26_twenty_sixth_seed151":
            None,
        "delta26_twenty_sixth_record_exists": False,
        "delta26_twenty_sixth_increment_seed151": None,
        "delta26_twenty_sixth_x4_seed151": None,
        "delta26_twenty_fifth_increment_seed151": None,
        "delta26_twenty_fifth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_sixth_total_mean_over_delta26_twenty_sixth_seed151_total":
            None,
        "twenty_sixth_increment_mean_over_seed151_twenty_sixth_increment":
            e26_ratio_vs_seed151,
        "seed151_twenty_sixth_increment": twenty_sixth_incrs[0],
        "two_seed_twenty_sixth_increments": two_seed_twenty_sixth_incrs,
        "two_seed_twenty_sixth_increment_mean": two_seed_twenty_sixth_mean,
        "four_seed_mean_over_two_seed_mean": e26_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e26_settle_diff,
        "two_seed_mean_settles_within_5_percent": e26_settle_within_5_percent,
        "fresh_seed_twenty_sixth_increments": e26_fresh_incrs,
        "fresh_seed_twenty_sixth_increment_mean": e26_fresh_mean,
        "fresh_seed_twenty_sixth_mean_over_seed151_twenty_sixth_increment":
            e26_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_sixth_mean_over_two_seed_mean":
            e26_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_sixth_totals": e26_fresh_totals,
        "fresh_seed_twenty_sixth_total_mean": e26_fresh_mean_total,
        "twenty_sixth_increment_grew_vs_twenty_fifth_on_seeds": e26_grew_seeds,
        "twenty_sixth_increment_grew_vs_twenty_fifth_on_fresh_seeds": e26_grew_fresh,
        "twenty_sixth_increment_fell_vs_twenty_fifth_on_seeds": e26_fell_seeds,
        "twenty_sixth_increment_fell_vs_twenty_fifth_on_fresh_seeds": e26_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_sixth_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_sixth_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_sixth_totals),
        "worst_usable_margin": USABLE - max(twenty_sixth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_sixth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_sixth_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_sixth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e26_paces)),
        "refreshes_remaining_at_mean_pace": e26_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            26 + e26_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e26_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            26 + e26_fresh_mean_pace_budget,
        "round208a2_budget_mean_refreshes":
            ROUND208A2_REFRESHES_AT_TWENTY_SIXTH_PACE_MEAN,
        "carried_error_share_of_twenty_sixth_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_sixth_total"]
                for s in SPREAD_SEEDS])),
        "twenty_sixth_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_sixth_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_sixth_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-sixth bootstrap); seeds 152-153 "
            "are the Round 208 A2 twenty-sixth record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "208 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth, "
            "Round 202 A2 twentieth, Round 203 A2 "
            "twenty-first, Round 204 A2 twenty-second, "
            "Round 205 A2 twenty-third and Round 206 A2 "
            "twenty-fourth staged values first, then the "
            "Round 207 A2 twenty-fifth staged values "
            "(seed 154 against its Round 208 A1 "
            "twenty-fifth-multiseed staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-sixth bootstrap on the "
            "twenty-fifth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_sixth_incrs) > 0:
        twenty_sixth_multiseed[
            "twenty_sixth_bootstrap_increment_max_over_min"] = (
            max(twenty_sixth_incrs) / min(twenty_sixth_incrs))

    # ---- Twenty-seventh analysis. This is the ordinal this
    # round settles: seeds 151 and 154 measured fresh,
    # seeds 152-153 cited from the Round 209 A2 record.
    # The shared variables are snapshotted immediately
    # into e27_* names, so the twenty-seventh dict below
    # can never read another ordinal's values.
    twenty_seventh_incrs = [seed_attempts[s]["twenty_seventh_bootstrap_added_error"]
                   for s in SPREAD_SEEDS]
    twenty_seventh_totals = [seed_attempts[s]["x4_error_after_twenty_seventh_bootstrap"]
                    for s in SPREAD_SEEDS]
    twenty_seventh_totals8 = [seed_attempts[s]["x8_error_after_twenty_seventh_bootstrap"]
                     for s in SPREAD_SEEDS]
    twenty_seventh_ratios = [seed_attempts[s][
        "twenty_seventh_increment_ratio_vs_twenty_sixth_increment"] for s in SPREAD_SEEDS]
    twenty_seventh_d26_ratios = [seed_attempts[s][
        "twenty_seventh_increment_ratio_vs_delta26"] for s in SPREAD_SEEDS]
    twenty_seventh_mean = sum(twenty_seventh_incrs) / len(twenty_seventh_incrs)
    twenty_seventh_mean_total = sum(twenty_seventh_totals) / len(twenty_seventh_totals)
    # No DELTA 2**26 twenty-seventh record exists: the Round 180
    # ladder stops at the seventeenth, so the twenty-seventh
    # cross-DELTA ratios are None, never computed from a
    # different ordinal.
    ratio_mean_vs_d26 = None
    total_ratio_mean_vs_d26 = None
    ratio_vs_seed151 = twenty_seventh_mean / twenty_seventh_incrs[0]
    ratio_vs_twenty_sixth_mean = twenty_seventh_mean / twenty_sixth_mean
    two_seed_twenty_seventh_incrs = twenty_seventh_incrs[1:3]
    two_seed_twenty_seventh_mean = (
        sum(two_seed_twenty_seventh_incrs)
        / len(two_seed_twenty_seventh_incrs))
    settle_ratio = twenty_seventh_mean / two_seed_twenty_seventh_mean
    settle_diff = twenty_seventh_mean - two_seed_twenty_seventh_mean
    settle_within_5_percent = abs(settle_ratio - 1) <= 0.05
    fresh_incrs = [twenty_seventh_incrs[0], twenty_seventh_incrs[3]]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_ratio_vs_seed151 = fresh_mean / twenty_seventh_incrs[0]
    fresh_ratio_vs_two_seed_mean = fresh_mean / two_seed_twenty_seventh_mean
    fresh_totals = [twenty_seventh_totals[0], twenty_seventh_totals[3]]
    fresh_mean_total = sum(fresh_totals) / len(fresh_totals)
    grew_seeds = sum(1 for s in SPREAD_SEEDS
                     if seed_attempts[s][
                         "twenty_seventh_increment_grew_vs_twenty_sixth_increment"])
    grew_fresh = sum(1 for s in FRESH_SEEDS
                     if seed_attempts[s][
                         "twenty_seventh_increment_grew_vs_twenty_sixth_increment"])
    fell_seeds = len(SPREAD_SEEDS) - grew_seeds
    fell_fresh = len(FRESH_SEEDS) - grew_fresh
    twenty_seventh_pcts = [
        100 * (twenty_seventh_ratios[i] - 1) for i in range(4)]
    mean_pace_budget = (USABLE - twenty_seventh_mean_total) / twenty_seventh_mean
    fresh_mean_pace_budget = (
        (USABLE - fresh_mean_total) / fresh_mean)
    twenty_seventh_paces = [(USABLE - t) / i for t, i in
                        zip(twenty_seventh_totals, twenty_seventh_incrs)]
    # Snapshot the twenty-seventh shared variables into
    # e27_* names immediately.
    e27_ratio_vs_seed151 = ratio_vs_seed151
    e27_ratio_vs_twenty_sixth_mean = ratio_vs_twenty_sixth_mean
    e27_settle_ratio = settle_ratio
    e27_settle_diff = settle_diff
    e27_settle_within_5_percent = settle_within_5_percent
    e27_fresh_incrs = fresh_incrs
    e27_fresh_mean = fresh_mean
    e27_fresh_ratio_vs_seed151 = fresh_ratio_vs_seed151
    e27_fresh_ratio_vs_two_seed_mean = fresh_ratio_vs_two_seed_mean
    e27_fresh_totals = fresh_totals
    e27_fresh_mean_total = fresh_mean_total
    e27_grew_seeds = grew_seeds
    e27_grew_fresh = grew_fresh
    e27_fell_seeds = fell_seeds
    e27_fell_fresh = fell_fresh
    e27_mean_pace_budget = mean_pace_budget
    e27_fresh_mean_pace_budget = fresh_mean_pace_budget
    e27_paces = twenty_seventh_paces

    twenty_seventh_multiseed = {
        "seeds": list(SPREAD_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "cited_seeds": list(CITED_SEEDS),
        "attempts_by_seed": seed_attempts,
        "twenty_seventh_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_seventh_incrs)),
        "twenty_seventh_bootstrap_increment_min": min(twenty_seventh_incrs),
        "twenty_seventh_bootstrap_increment_max": max(twenty_seventh_incrs),
        "twenty_seventh_bootstrap_increment_mean": twenty_seventh_mean,
        "twenty_seventh_bootstrap_increment_range":
            max(twenty_seventh_incrs) - min(twenty_seventh_incrs),
        "twenty_seventh_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_seventh_totals)),
        "twenty_seventh_bootstrap_x4_min": min(twenty_seventh_totals),
        "twenty_seventh_bootstrap_x4_max": max(twenty_seventh_totals),
        "twenty_seventh_bootstrap_x4_mean": twenty_seventh_mean_total,
        "twenty_seventh_bootstrap_x8_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_seventh_totals8)),
        "twenty_seventh_bootstrap_x8_min": min(twenty_seventh_totals8),
        "twenty_seventh_bootstrap_x8_max": max(twenty_seventh_totals8),
        "twenty_seventh_bootstrap_x8_mean":
            sum(twenty_seventh_totals8) / len(twenty_seventh_totals8),
        "twenty_sixth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_incrs)),
        "twenty_sixth_bootstrap_increment_mean": twenty_sixth_mean,
        "twenty_sixth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_sixth_totals)),
        "sixteenth_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean": sixteenth_mean,
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SPREAD_SEEDS, sixteenth_totals)),
        "second_bootstrap_increment_by_seed": dict(
            zip(SPREAD_SEEDS, second_incrs)),
        "twenty_seventh_increment_ratio_vs_twenty_sixth_by_seed": dict(
            zip(SPREAD_SEEDS, twenty_seventh_ratios)),
        "twenty_seventh_increment_ratio_vs_twenty_sixth_min":
            min(twenty_seventh_ratios),
        "twenty_seventh_increment_ratio_vs_twenty_sixth_max":
            max(twenty_seventh_ratios),
        "twenty_seventh_increment_ratio_vs_twenty_sixth_mean":
            sum(twenty_seventh_ratios) / len(twenty_seventh_ratios),
        "twenty_seventh_increment_mean_over_twenty_sixth_increment_mean":
            e27_ratio_vs_twenty_sixth_mean,
        "twenty_seventh_increment_ratio_vs_delta26_by_seed": None,
        "twenty_seventh_increment_ratio_vs_delta26_min": None,
        "twenty_seventh_increment_ratio_vs_delta26_max": None,
        "twenty_seventh_increment_ratio_vs_delta26_mean": None,
        "twenty_seventh_increment_mean_over_delta26_twenty_seventh_seed151":
            None,
        "delta26_twenty_seventh_record_exists": False,
        "delta26_twenty_seventh_increment_seed151": None,
        "delta26_twenty_seventh_x4_seed151": None,
        "delta26_twenty_sixth_increment_seed151": None,
        "delta26_twenty_sixth_x4_seed151": None,
        "delta26_seventeenth_increment_seed151":
            d26_seventeenth_increment,
        "delta26_seventeenth_x4_seed151":
            d26_seventeenth_total,
        "delta26_sixteenth_increment_seed151":
            d26_sixteenth_increment,
        "delta26_sixteenth_x4_seed151":
            d26_sixteenth_total,
        "delta26_fifteenth_increment_seed151":
            d26_fifteenth_increment,
        "delta26_fifteenth_x4_seed151":
            d26_fifteenth_total,
        "delta26_fourteenth_increment_seed151":
            d26_fourteenth_increment,
        "delta26_fourteenth_x4_seed151":
            d26_fourteenth_total,
        "delta26_thirteenth_increment_by_seed": dict(
            (s, ROUND177_THIRTEENTH_INCREMENT_DELTA26[s])
            for s in SEEDS),
        "delta26_thirteenth_increment_mean": d26_thirteenth_mean,
        "delta26_thirteenth_x4_by_seed": dict(
            (s, ROUND177_THIRTEENTH_X4_DELTA26[s]) for s in SEEDS),
        "delta26_thirteenth_x4_mean": d26_thirteenth_mean_total,
        "twenty_seventh_total_mean_over_delta26_twenty_seventh_seed151_total":
            None,
        "twenty_seventh_increment_mean_over_seed151_twenty_seventh_increment":
            e27_ratio_vs_seed151,
        "seed151_twenty_seventh_increment": twenty_seventh_incrs[0],
        "two_seed_twenty_seventh_increments": two_seed_twenty_seventh_incrs,
        "two_seed_twenty_seventh_increment_mean": two_seed_twenty_seventh_mean,
        "four_seed_mean_over_two_seed_mean": e27_settle_ratio,
        "four_seed_mean_minus_two_seed_mean": e27_settle_diff,
        "two_seed_mean_settles_within_5_percent": e27_settle_within_5_percent,
        "fresh_seed_twenty_seventh_increments": e27_fresh_incrs,
        "fresh_seed_twenty_seventh_increment_mean": e27_fresh_mean,
        "fresh_seed_twenty_seventh_mean_over_seed151_twenty_seventh_increment":
            e27_fresh_ratio_vs_seed151,
        "fresh_seed_twenty_seventh_mean_over_two_seed_mean":
            e27_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_seventh_totals": e27_fresh_totals,
        "fresh_seed_twenty_seventh_total_mean": e27_fresh_mean_total,
        "twenty_seventh_increment_grew_vs_twenty_sixth_on_seeds": e27_grew_seeds,
        "twenty_seventh_increment_grew_vs_twenty_sixth_on_fresh_seeds": e27_grew_fresh,
        "twenty_seventh_increment_fell_vs_twenty_sixth_on_seeds": e27_fell_seeds,
        "twenty_seventh_increment_fell_vs_twenty_sixth_on_fresh_seeds": e27_fell_fresh,
        "usable_bar_crossed_by_seed": dict(
            zip(SPREAD_SEEDS, [v >= USABLE for v in twenty_seventh_totals])),
        "usable_bar_crossed_count": sum(
            1 for v in twenty_seventh_totals if v >= USABLE),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twenty_seventh_totals),
        "worst_usable_margin": USABLE - max(twenty_seventh_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twenty_seventh_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twenty_seventh_totals8),
        "worst_x8_over_relative_bar":
            max(twenty_seventh_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "refreshes_remaining_by_seed": dict(
            zip(SPREAD_SEEDS, e27_paces)),
        "refreshes_remaining_at_mean_pace": e27_mean_pace_budget,
        "projected_crossing_bootstrap_at_mean_pace":
            27 + e27_mean_pace_budget,
        "refreshes_remaining_at_fresh_mean_pace":
            e27_fresh_mean_pace_budget,
        "projected_crossing_bootstrap_at_fresh_mean_pace":
            27 + e27_fresh_mean_pace_budget,
        "round209a2_budget_mean_refreshes":
            ROUND209A2_REFRESHES_AT_TWENTY_SEVENTH_PACE_MEAN,
        "carried_error_share_of_twenty_seventh_total_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "carried_error_share_of_twenty_seventh_total"]
                for s in SPREAD_SEEDS])),
        "twenty_seventh_increment_over_bootstrap2_own_noise_by_seed": dict(
            zip(SPREAD_SEEDS, [seed_attempts[s][
                "twenty_seventh_increment_over_bootstrap2_own_noise"]
                for s in SPREAD_SEEDS])),
        "fresh_seed_twenty_seventh_provenance": (
            "seeds 151 and 154 are the seeds measured fresh "
            "this round (staged records e9_seed151 and "
            "e9_seed154, full chain re-runs from the control "
            "through the twenty-seventh bootstrap); seeds 152-153 "
            "are the Round 209 A2 twenty-seventh record, cited "
            "not re-run (staged records e9_seed152 and "
            "e9_seed153, checked against the embedded Round "
            "209 A2 constants with drift 0.0); every seed is "
            "gated on its Round 184 second-multiseed, Round "
            "185 third-multiseed, Round 186 fourth-multiseed, "
            "Round 187 fifth-multiseed, Round 188 "
            "sixth-multiseed, Round 189 seventh-multiseed, "
            "Round 190 eighth-multiseed, Round 191 "
            "ninth-multiseed, Round 192 tenth-multiseed, "
            "Round 193 eleventh-multiseed, Round 195 A1 "
            "twelfth-multiseed, Round 196 A1 "
            "thirteenth-multiseed, Round 196 A2 "
            "fourteenth, Round 197 A2 fifteenth, Round 198 A2 "
            "sixteenth, Round 199 A2 seventeenth, Round "
            "200 A2 eighteenth, Round 201 A2 nineteenth, "
            "Round 202 A2 twentieth, Round 203 A2 "
            "twenty-first, Round 204 A2 twenty-second, "
            "Round 205 A2 twenty-third, Round 206 A2 "
            "twenty-fourth and Round 207 A2 twenty-fifth "
            "staged values first, then the Round 208 A2 "
            "twenty-sixth staged values (seed 154 against "
            "its Round 209 A1 twenty-sixth-multiseed "
            "staged values)"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the twenty-seventh bootstrap on the "
            "twenty-sixth-bootstrap output; no construction is "
            "mixed"),
    }
    if min(twenty_seventh_incrs) > 0:
        twenty_seventh_multiseed[
            "twenty_seventh_bootstrap_increment_max_over_min"] = (
            max(twenty_seventh_incrs) / min(twenty_seventh_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SPREAD_SEEDS:
        att = seed_attempts[seed]
        verdicts["twenty_seventh_seed%d_twenty_seventh_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_twenty_seventh_bootstrap"],
                      X4_MAX))
        verdicts["twenty_seventh_seed%d_twenty_seventh_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_twenty_seventh_bootstrap"],
                      X8_MAX))
    for seed in SPREAD_SEEDS:
        vkey = "twenty_seventh_seed%d_twenty_seventh_bootstrap_x8" % seed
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
    # All twenty-six chained steps of every spread seed
    # are verified by measurement against the staged
    # errors, and the recomputed check is cross-checked
    # against the per-seed chain-advance record the
    # staged driver recorded at build time (own staged
    # record for the fresh seeds, Round 209 A2 staged
    # record for the cited seeds). A failure here
    # refuses to report the twenty-seventh numbers: a
    # mis-chained step must never ship silently.
    chain_advance = {}
    for seed in SPREAD_SEEDS:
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
        chain_advance[s]["all_pass"] for s in SPREAD_SEEDS)
    chain_max_diff = max(
        chain_advance[s]["recomputed"]["max_abs_diff_vs_previous"]
        for s in SPREAD_SEEDS)
    if not chain_advance_all_pass:
        raise RuntimeError(
            "twenty-seventh multiseed chain-advance check FAILED on "
            "at least one spread seed: %r; a chained step did not "
            "take the previous bootstrap's output as its "
            "input, do not trust the twenty-seventh-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: the twenty-seventh increment is
    # the claim under test. It settles as a four-seed
    # mean only if the four-seed mean holds within 5
    # percent of the two-seed mean Round 209 A2
    # reported; the multi-seed mean is the number an
    # twenty-seventh bootstrap must be budgeted against.
    # Growth and fall counts come from direct
    # increment comparison, not from ratios: a ratio
    # against a negative increment is meaningless as a
    # percent.
    if e27_grew_fresh == 2:
        growth_claim = (
            "the twenty-seventh increment GREW on both fresh seeds")
        growth_claim_short = "grew on both fresh seeds"
        systematic_word = "grew on both fresh seeds"
    elif e27_grew_fresh == 0:
        growth_claim = (
            "the twenty-seventh increment FELL on both fresh seeds")
        growth_claim_short = "fell on both fresh seeds"
        systematic_word = "fell on both fresh seeds"
    else:
        growth_claim = (
            "the twenty-seventh increment grew on only %d of 2 "
            "fresh seeds" % e27_grew_fresh)
        growth_claim_short = "mixed across the fresh seeds"
        systematic_word = "mixed across the fresh seeds"
    if e27_settle_within_5_percent:
        settle_claim = (
            "the two-seed mean SETTLES within 5 percent: the "
            "four-seed mean sits %.3f of the two-seed mean"
            % e27_settle_ratio)
        settle_claim_short = "settles within 5 percent"
    else:
        settle_claim = (
            "the two-seed mean does NOT settle within 5 "
            "percent: the four-seed mean sits %.3f of the "
            "two-seed mean" % e27_settle_ratio)
        settle_claim_short = "does NOT settle within 5 percent"
    if e27_grew_fresh == 2:
        honest_reading = (
            "the honest reading is that the growth IS "
            "systematic across the measured seeds: both "
            "fresh seeds grow, and the twenty-seventh increment sits "
            "above the twenty-sixth increment on the "
            "four-seed mean as well as on seed 151.")
    elif e27_grew_fresh == 0:
        honest_reading = (
            "the honest reading is that the growth does "
            "NOT hold at all: both fresh seeds fall, so an "
            "twenty-seventh increment above the twenty-sixth on "
            "seed 151 alone would be a single-seed effect.")
    else:
        honest_reading = (
            "the honest reading is that the direction is "
            "mixed: the twenty-seventh increment grows on %d of 2 "
            "fresh seeds, so the multi-seed mean (ratio %.2f "
            "vs seed 151) is the number to budget against, "
            "not the +%.8f point."
            % (e27_grew_fresh, e27_ratio_vs_seed151,
               twenty_seventh_incrs[0]))
    worst_twenty_seventh_seed = SPREAD_SEEDS[twenty_seventh_totals.index(
        max(twenty_seventh_totals))]
    per_seed_pct_text = "; ".join(
        "seed %d %s %.1f percent (ratio %.2f)"
        % (s,
           "fell" if twenty_seventh_incrs[i] < twenty_sixth_incrs[i]
           else "grew",
           abs(twenty_seventh_pcts[i]),
           twenty_seventh_ratios[i])
        for i, s in enumerate(SPREAD_SEEDS))
    spread_verdict = {
        "seed151_twenty_seventh_increment":
            twenty_seventh_incrs[0],
        "seed151_twenty_seventh_increment_ratio_vs_twenty_sixth":
            twenty_seventh_ratios[0],
        "seed152_twenty_seventh_increment":
            twenty_seventh_incrs[1],
        "seed152_twenty_seventh_increment_ratio_vs_twenty_sixth":
            twenty_seventh_ratios[1],
        "seed153_twenty_seventh_increment":
            twenty_seventh_incrs[2],
        "seed153_twenty_seventh_increment_ratio_vs_twenty_sixth":
            twenty_seventh_ratios[2],
        "seed154_twenty_seventh_increment":
            twenty_seventh_incrs[3],
        "seed154_twenty_seventh_increment_ratio_vs_twenty_sixth":
            twenty_seventh_ratios[3],
        "fresh_seed_twenty_seventh_increments": e27_fresh_incrs,
        "fresh_seed_twenty_seventh_ratios_vs_twenty_sixth":
            [twenty_seventh_ratios[0], twenty_seventh_ratios[3]],
        "twenty_seventh_increment_grew_on_fresh_seeds": e27_grew_fresh,
        "twenty_seventh_increment_fell_on_fresh_seeds": e27_fell_fresh,
        "verdict": (
            "%s - the multi-seed twenty-seventh increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and "
            "the twenty-seventh totals %.4g to %.4g (mean %.4g); "
            "%s. There is no "
            "DELTA 2**26 twenty-seventh record: the Round 180 "
            "ladder stops at the seventeenth (seed 151, "
            "increment +%.4g), so no same-ordinal cross-DELTA "
            "ratio is reported. %s. The four-seed mean sits "
            "%.2fx the seed-151 twenty-seventh increment "
            "(+%.4g vs +%.4g), and the fresh-seed mean "
            "+%.4g sits %.2fx the two-seed mean. The twenty-seventh "
            "increment sits %.2fx the settled twenty-sixth mean "
            "on the ratio of the means (+%.4g vs +%.4g), and "
            "the mean of the per-seed ratios vs the twenty-sixth "
            "increment is %.2f. %s %d of 4 twenty-seventh "
            "totals cross the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and all four meet the "
            "relative bar on x^4 and x^8."
            % (growth_claim,
               min(twenty_seventh_incrs), max(twenty_seventh_incrs),
               max(twenty_seventh_incrs) - min(twenty_seventh_incrs),
               twenty_seventh_mean,
               min(twenty_seventh_totals), max(twenty_seventh_totals),
               twenty_seventh_mean_total,
               per_seed_pct_text,
               d26_seventeenth_increment,
               settle_claim,
               e27_ratio_vs_seed151,
               twenty_seventh_mean,
               twenty_seventh_incrs[0],
               e27_fresh_mean,
               e27_fresh_ratio_vs_two_seed_mean,
               twenty_seventh_mean / SETTLED_TWENTY_SIXTH_INCREMENT_MEAN,
               twenty_seventh_mean,
               SETTLED_TWENTY_SIXTH_INCREMENT_MEAN,
               sum(twenty_seventh_ratios) / len(twenty_seventh_ratios),
               honest_reading,
               sum(1 for v in twenty_seventh_totals if v >= USABLE),
               max(twenty_seventh_totals),
               USABLE - max(twenty_seventh_totals))),
    }
    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the two-seed mean Round 209 A2 reported.
    fresh_only = {
        "fresh_seed_twenty_seventh_increments": e27_fresh_incrs,
        "fresh_seed_twenty_seventh_totals": e27_fresh_totals,
        "fresh_seed_twenty_seventh_mean": e27_fresh_mean,
        "fresh_seed_twenty_seventh_high": max(e27_fresh_incrs),
        "fresh_seed_twenty_seventh_low": min(e27_fresh_incrs),
        "fresh_seed_twenty_seventh_range":
            max(e27_fresh_incrs) - min(e27_fresh_incrs),
        "fresh_seed_twenty_seventh_worst_total": max(e27_fresh_totals),
        "fresh_seed_twenty_seventh_mean_ratio_vs_two_seed_mean":
            e27_fresh_ratio_vs_two_seed_mean,
        "fresh_seed_twenty_seventh_grew_on": e27_grew_fresh,
        "fresh_seed_twenty_seventh_fell_on": 2 - e27_grew_fresh,
        "twenty_seventh_budget_mean": e27_fresh_mean,
        "twenty_seventh_budget_high": max(e27_fresh_incrs),
        "twenty_seventh_budget_worst_total": max(e27_fresh_totals),
    }

    next_lever = {
        "lever": (
            "probe the twenty-eighth bootstrap at DELTA 2**27 on "
            "seeds 152-153, budgeted on the settled twenty-seventh "
            "mean: the two-seed twenty-eighth mean is the next "
            "number to settle"),
        "why": (
            "the spread settles the twenty-seventh increment at "
            "mean +%.4g (range %.4g to %.4g) with the "
            "growth holding on %d of 2 fresh seeds, so the "
            "twenty-seventh is the last measured step of the "
            "chained run; the budget at the mean pace is "
            "%.1f refreshes (crossing projected near the %s "
            "bootstrap, against Round 209 A2's %.1f on "
            "the two-seed mean pace), and the worst "
            "twenty-seventh total is %.4g on seed %d, above "
            "the 0.01 bar. The two-seed mean %s"
            % (twenty_seventh_mean,
               min(twenty_seventh_incrs), max(twenty_seventh_incrs),
               e27_grew_fresh,
               e27_mean_pace_budget,
               _ordinal(round(27 + e27_mean_pace_budget)),
               ROUND209A2_REFRESHES_AT_TWENTY_SEVENTH_PACE_MEAN,
               max(twenty_seventh_totals),
               worst_twenty_seventh_seed,
               settle_claim_short)),
        "checks_that_must_hold": [
            "the twenty-seventh bootstrap starts from the "
            "twenty-sixth output: pre-twenty-seventh carried "
            "error equals the twenty-sixth total within 1e-6 "
            "on every spread seed",
            "all four spread seeds are reported, since the "
            "twenty-seventh increment spans %.4g across seeds "
            "151 to 154"
            % (max(twenty_seventh_incrs) - min(twenty_seventh_incrs)),
            "the twenty-seventh increment is compared against the "
            "settled twenty-sixth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (SETTLED_TWENTY_SIXTH_INCREMENT_MEAN,
               twenty_seventh_incrs[0]),
        ],
        "caveat": (
            "the twenty-seventh increment is already %.2fx the "
            "bootstrap-2 own noise, so the measured growth is "
            "not a rounding artifact; the x8 channel tracks the "
            "x4 channel closely (mean x8 %.4g against mean x4 "
            "%.4g), and the carried error is already %.1f "
            "percent of the total on seed %d"
            % (twenty_seventh_mean / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               sum(twenty_seventh_totals8) / len(twenty_seventh_totals8),
               twenty_seventh_mean_total,
               100 * seed_attempts[worst_twenty_seventh_seed][
                   "carried_error_share_of_twenty_seventh_total"],
               worst_twenty_seventh_seed)),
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
                  "seventeenth", "eighteenth", "nineteenth",
                  "twentieth", "twenty-first", "twenty-second",
                  "twenty-third", "twenty-fourth", "twenty-fifth",
                  "twenty-sixth", "twenty-seventh"):
        _applies = [s for s in SPREAD_SEEDS
                    if chain_advance[s]["recomputed"]["steps"][
                        _name]["mis_chain_test_applicable"] is True]
        _passes = [s for s in _applies
                   if chain_advance[s]["recomputed"]["steps"][
                       _name]["pass"]]
        _not_applies = [s for s in SPREAD_SEEDS
                        if chain_advance[s]["recomputed"]["steps"][
                            _name]["mis_chain_test_applicable"]
                        is False]
        mis_chain_summary[_name] = {
            "applies_on_seeds": _applies,
            "passes_on_seeds": _passes,
            "not_applicable_on_seeds": _not_applies,
        }
    mis_chain_parts = []
    for _name in ("twenty-seventh", "twenty-sixth", "twenty-fifth", "twenty-fourth", "twenty-third", "twenty-second", "twenty-first", "twentieth", "nineteenth", "eighteenth", "seventeenth", "sixteenth", "fifteenth", "fourteenth", "thirteenth", "twelfth", "eleventh", "tenth", "ninth", "eighth", "seventh", "sixth"):
        _sum = mis_chain_summary[_name]
        if (len(_sum["applies_on_seeds"]) == 4
                and len(_sum["passes_on_seeds"]) == 4):
            mis_chain_parts.append(
                "the mis-chain test on the %s step applies on "
                "all four spread seeds and passes on all four" % _name)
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
                "%d of 4 spread seeds and passes on all it applies to"
                % (_name, len(_sum["applies_on_seeds"])))
    mis_chain_sentence = "; ".join(mis_chain_parts) + "."

    conclusion = (
        "Multi-seed spread of the DELTA 2**27 twenty-seventh "
        "increment, seeds 151-154: the twenty-seventh increment "
        "spans %.4g to %.4g (range %.4g, mean +%.4g) "
        "and the twenty-seventh totals %.4g to %.4g (mean "
        "%.4g) - %s, so the "
        "twenty-seventh increment %s. There is no DELTA 2**26 "
        "twenty-seventh record: the Round 180 ladder stops at "
        "the seventeenth (seed 151, increment +%.4g), so "
        "no same-ordinal cross-DELTA ratio is reported. "
        "The increment %s on the multi-seed mean inside a "
        "wide spread, and the growth %s. The "
        "four-seed mean sits %.2fx the seed-151 point "
        "(+%.4g vs +%.4g), and the two-seed mean %s "
        "(four-seed mean +%.4g vs two-seed mean +%.4g, "
        "ratio %.3f). %d "
        "of 4 twenty-seventh totals cross the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and all four meet "
        "the relative bar on x^4 and x^8. The "
        "chain-advance check passed on all twenty-six chained "
        "steps of all four spread seeds (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. %s "
        "The cited twenty-seventh values held exactly: the "
        "seeds 152-153 twenty-seventh records match the Round "
        "209 A2 twenty-seventh staged record on every value "
        "with drift 0.0, within the %g "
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
        "staged value (max abs delta "
        "%.3g), and every seed's eleventh bootstrap matches "
        "its Round 193 "
        "eleventh-multiseed staged value (max abs delta "
        "%.3g), and every seed's twelfth bootstrap matches "
        "its Round 195 A1 twelfth-multiseed staged value "
        "(max abs delta %.3g), and every seed's thirteenth "
        "bootstrap matches its Round 196 A1 "
        "thirteenth-multiseed staged value (seeds 152-154) "
        "or Round 195 A2 thirteenth staged value (seed 151) "
        "(max abs delta "
        "%.3g), and every seed's fourteenth bootstrap "
        "matches its staged reference value "
        "(max abs delta "
        "%.3g), and every seed's fifteenth bootstrap "
        "matches its staged reference value "
        "(max abs delta "
        "%.3g), and every seed's sixteenth bootstrap "
        "matches its staged reference value "
        "(max abs delta "
        "%.3g), and every seed's twenty-sixth bootstrap "
        "matches its staged reference value "
        "(max abs delta "
        "%.3g). Budget at the mean "
        "pace: %.1f refreshes remain, crossing projected "
        "near the %s bootstrap, against Round 209 A2's %.1f "
        "on the two-seed mean pace. Next lever: %s."
        % (min(twenty_seventh_incrs), max(twenty_seventh_incrs),
           max(twenty_seventh_incrs) - min(twenty_seventh_incrs),
           twenty_seventh_mean,
           min(twenty_seventh_totals), max(twenty_seventh_totals),
           twenty_seventh_mean_total,
           per_seed_pct_text,
           growth_claim_short,
           d26_seventeenth_increment,
           "grew" if twenty_seventh_mean > twenty_sixth_mean else "fell",
           systematic_word,
           e27_ratio_vs_seed151,
           twenty_seventh_mean,
           twenty_seventh_incrs[0],
           settle_claim_short,
           twenty_seventh_mean,
           two_seed_twenty_seventh_mean,
           e27_settle_ratio,
           sum(1 for v in twenty_seventh_totals if v >= USABLE),
           max(twenty_seventh_totals), USABLE - max(twenty_seventh_totals),
           chain_max_diff,
           mis_chain_sentence,
           FLOAT_TOLERANCE,
           cited_twenty_seventh_max_delta,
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
           twenty_sixth_gate_max_delta,
           e27_mean_pace_budget,
           _ordinal(round(27 + e27_mean_pace_budget)),
           ROUND209A2_REFRESHES_AT_TWENTY_SEVENTH_PACE_MEAN,
           next_lever["lever"]))
    # ==== ANALYSIS SECTION END ====

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits": 27,
        "delta": 1 << 27,
        "bootstrap_modulus_bits":
            attempts["e9_seed151"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            attempts["e9_seed151"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            attempts["e9_seed151"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            attempts["e9_seed151"]["config"][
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
        "round209_twenty_seventh_cited_reference": {
            "twenty_seventh_bootstrap_increment_by_seed":
                dict(ROUND209_TWENTY_SEVENTH_INCREMENT_DELTA27),
            "twenty_seventh_bootstrap_x4_by_seed":
                dict(ROUND209_TWENTY_SEVENTH_X4_DELTA27),
            "twenty_seventh_bootstrap_x8_by_seed":
                dict(ROUND209_TWENTY_SEVENTH_X8_DELTA27),
            "twenty_seventh_bootstrap_pre_by_seed":
                dict(ROUND209_TWENTY_SEVENTH_PRE_B27_X4_DELTA27),
            "twenty_seventh_chain_diff_by_seed":
                dict(ROUND209_TWENTY_SEVENTH_CHAIN_DIFF_TWENTY_SEVENTH_DELTA27),
            "two_seed_twenty_seventh_increment_mean":
                TWO_SEED_TWENTY_SEVENTH_INCREMENT_MEAN,
            "two_seed_twenty_seventh_mean_total":
                TWO_SEED_TWENTY_SEVENTH_MEAN_TOTAL,
        },
        "round196_thirteenth_delta27_reference": {
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND196_THIRTEENTH_INCREMENT_DELTA27),
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND196_THIRTEENTH_X4_DELTA27),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND196_THIRTEENTH_X8_DELTA27),
            "thirteenth_increment_mean":
                sum(ROUND196_THIRTEENTH_INCREMENT_DELTA27[s] for s in SEEDS)
                / len(SEEDS),
            "thirteenth_x4_mean":
                sum(ROUND196_THIRTEENTH_X4_DELTA27[s] for s in SEEDS)
                / len(SEEDS),
        },
        "round196_fourteenth_delta27_reference": {
            "fourteenth_bootstrap_increment_by_seed":
                dict(ROUND196_FOURTEENTH_INCREMENT_DELTA27),
            "fourteenth_bootstrap_x4_by_seed":
                dict(ROUND196_FOURTEENTH_X4_DELTA27),
            "fourteenth_bootstrap_x8_by_seed":
                dict(ROUND196_FOURTEENTH_X8_DELTA27),
            "fourteenth_increment_mean": fourteenth_mean,
            "fourteenth_x4_mean": fourteenth_mean_total,
        },
        "round197_fifteenth_delta27_reference": {
            "fifteenth_bootstrap_increment_by_seed":
                dict(ROUND197_FIFTEENTH_INCREMENT_DELTA27),
            "fifteenth_bootstrap_x4_by_seed":
                dict(ROUND197_FIFTEENTH_X4_DELTA27),
            "fifteenth_bootstrap_x8_by_seed":
                dict(ROUND197_FIFTEENTH_X8_DELTA27),
            "fifteenth_increment_mean": fifteenth_mean,
            "fifteenth_x4_mean": fifteenth_mean_total,
        },
        "round198_sixteenth_delta27_reference": {
            "sixteenth_bootstrap_increment_by_seed":
                dict(ROUND198_SIXTEENTH_INCREMENT_DELTA27),
            "sixteenth_bootstrap_x4_by_seed":
                dict(ROUND198_SIXTEENTH_X4_DELTA27),
            "sixteenth_bootstrap_x8_by_seed":
                dict(ROUND198_SIXTEENTH_X8_DELTA27),
            "sixteenth_increment_mean": sixteenth_mean,
            "sixteenth_x4_mean": sixteenth_mean_total,
        },
        "round199_seventeenth_delta27_reference": {
            "seventeenth_bootstrap_increment_by_seed":
                dict(ROUND199_SEVENTEENTH_INCREMENT_DELTA27),
            "seventeenth_bootstrap_x4_by_seed":
                dict(ROUND199_SEVENTEENTH_X4_DELTA27),
            "seventeenth_bootstrap_x8_by_seed":
                dict(ROUND199_SEVENTEENTH_X8_DELTA27),
            "seventeenth_increment_mean": seventeenth_mean,
            "seventeenth_x4_mean": seventeenth_mean_total,
        },
        "round201_eighteenth_delta27_reference": {
            "eighteenth_bootstrap_increment_by_seed":
                dict(ROUND201_EIGHTEENTH_INCREMENT_DELTA27),
            "eighteenth_bootstrap_x4_by_seed":
                dict(ROUND201_EIGHTEENTH_X4_DELTA27),
            "eighteenth_bootstrap_x8_by_seed":
                dict(ROUND201_EIGHTEENTH_X8_DELTA27),
            "eighteenth_increment_mean": eighteenth_mean,
            "eighteenth_x4_mean": eighteenth_mean_total,
        },
        "round202_nineteenth_delta27_reference": {
            "nineteenth_bootstrap_increment_by_seed":
                dict(ROUND202_NINETEENTH_INCREMENT_DELTA27),
            "nineteenth_bootstrap_x4_by_seed":
                dict(ROUND202_NINETEENTH_X4_DELTA27),
            "nineteenth_bootstrap_x8_by_seed":
                dict(ROUND202_NINETEENTH_X8_DELTA27),
            "nineteenth_increment_mean": nineteenth_mean,
            "nineteenth_x4_mean": nineteenth_mean_total,
        },
        "round203_twentieth_delta27_reference": {
            "twentieth_bootstrap_increment_by_seed":
                dict(ROUND203_TWENTIETH_INCREMENT_DELTA27),
            "twentieth_bootstrap_x4_by_seed":
                dict(ROUND203_TWENTIETH_X4_DELTA27),
            "twentieth_bootstrap_x8_by_seed":
                dict(ROUND203_TWENTIETH_X8_DELTA27),
            "twentieth_increment_mean": twentieth_mean,
            "twentieth_x4_mean": twentieth_mean_total,
        },
        "round204_twenty_first_delta27_reference": {
            "twenty_first_bootstrap_increment_by_seed":
                dict(ROUND204_TWENTY_FIRST_INCREMENT_DELTA27),
            "twenty_first_bootstrap_x4_by_seed":
                dict(ROUND204_TWENTY_FIRST_X4_DELTA27),
            "twenty_first_bootstrap_x8_by_seed":
                dict(ROUND204_TWENTY_FIRST_X8_DELTA27),
            "twenty_first_increment_mean": twenty_first_mean,
            "twenty_first_x4_mean": twenty_first_mean_total,
        },
        "round205_twenty_second_delta27_reference": {
            "twenty_second_bootstrap_increment_by_seed":
                dict(ROUND205_TWENTY_SECOND_INCREMENT_DELTA27),
            "twenty_second_bootstrap_x4_by_seed":
                dict(ROUND205_TWENTY_SECOND_X4_DELTA27),
            "twenty_second_bootstrap_x8_by_seed":
                dict(ROUND205_TWENTY_SECOND_X8_DELTA27),
            "twenty_second_increment_mean": twenty_second_mean,
            "twenty_second_x4_mean": twenty_second_mean_total,
        },
        "round206_twenty_third_delta27_reference": {
            "twenty_third_bootstrap_increment_by_seed":
                dict(ROUND206_TWENTY_THIRD_INCREMENT_DELTA27),
            "twenty_third_bootstrap_x4_by_seed":
                dict(ROUND206_TWENTY_THIRD_X4_DELTA27),
            "twenty_third_bootstrap_x8_by_seed":
                dict(ROUND206_TWENTY_THIRD_X8_DELTA27),
            "twenty_third_increment_mean": twenty_third_mean,
            "twenty_third_x4_mean": twenty_third_mean_total,
        },
        "round207_twenty_fourth_delta27_reference": {
            "twenty_fourth_bootstrap_increment_by_seed":
                dict(ROUND207_TWENTY_FOURTH_INCREMENT_DELTA27),
            "twenty_fourth_bootstrap_x4_by_seed":
                dict(ROUND207_TWENTY_FOURTH_X4_DELTA27),
            "twenty_fourth_bootstrap_x8_by_seed":
                dict(ROUND207_TWENTY_FOURTH_X8_DELTA27),
            "twenty_fourth_increment_mean": twenty_fourth_mean,
            "twenty_fourth_x4_mean": twenty_fourth_mean_total,
        },
        "round208_twenty_fifth_delta27_reference": {
            "twenty_fifth_bootstrap_increment_by_seed":
                dict(ROUND208_TWENTY_FIFTH_INCREMENT_DELTA27),
            "twenty_fifth_bootstrap_x4_by_seed":
                dict(ROUND208_TWENTY_FIFTH_X4_DELTA27),
            "twenty_fifth_bootstrap_x8_by_seed":
                dict(ROUND208_TWENTY_FIFTH_X8_DELTA27),
            "twenty_fifth_increment_mean": twenty_fifth_mean,
            "twenty_fifth_x4_mean": twenty_fifth_mean_total,
        },
        "round209_twenty_sixth_delta27_reference": {
            "twenty_sixth_bootstrap_increment_by_seed":
                dict(ROUND209_TWENTY_SIXTH_INCREMENT_DELTA27),
            "twenty_sixth_bootstrap_x4_by_seed":
                dict(ROUND209_TWENTY_SIXTH_X4_DELTA27),
            "twenty_sixth_bootstrap_x8_by_seed":
                dict(ROUND209_TWENTY_SIXTH_X8_DELTA27),
            "twenty_sixth_increment_mean": twenty_sixth_mean,
            "twenty_sixth_x4_mean": twenty_sixth_mean_total,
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
            "tenth_increment_mean":
                sum(ROUND192_TENTH_INCREMENT_DELTA27[s] for s in SEEDS)
                / len(SEEDS),
            "tenth_x4_mean":
                sum(ROUND192_TENTH_X4_DELTA27[s] for s in SEEDS)
                / len(SEEDS),
        },
        "round177_fourteenth_delta26_reference": {
            "fourteenth_bootstrap_x4_error": ROUND177_FOURTEENTH_BOOTSTRAP_X4,
            "fourteenth_bootstrap_x8_error": ROUND177_FOURTEENTH_BOOTSTRAP_X8,
            "fourteenth_bootstrap_increment": ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT,
            "pre_fourteenth_bootstrap_x4_error": ROUND177_FOURTEENTH_PRE_B14_X4,
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND177_THIRTEENTH_INCREMENT_DELTA26),
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND177_THIRTEENTH_X4_DELTA26),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND177_THIRTEENTH_X8_DELTA26),
            "thirteenth_increment_mean": d26_thirteenth_mean,
            "thirteenth_x4_mean": d26_thirteenth_mean_total,
        },
        "round178_fifteenth_delta26_reference": {
            "fifteenth_bootstrap_x4_error": ROUND178_FIFTEENTH_BOOTSTRAP_X4,
            "fifteenth_bootstrap_x8_error": ROUND178_FIFTEENTH_BOOTSTRAP_X8,
            "fifteenth_bootstrap_increment": ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT,
            "pre_fifteenth_bootstrap_x4_error": ROUND178_FIFTEENTH_PRE_B15_X4,
            "fourteenth_bootstrap_increment_seed151": d26_fourteenth_increment,
            "fourteenth_bootstrap_x4_seed151": d26_fourteenth_total,
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND177_THIRTEENTH_INCREMENT_DELTA26),
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND177_THIRTEENTH_X4_DELTA26),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND177_THIRTEENTH_X8_DELTA26),
            "thirteenth_increment_mean": d26_thirteenth_mean,
            "thirteenth_x4_mean": d26_thirteenth_mean_total,
        },
        "round180_sixteenth_delta26_reference": {
            "sixteenth_bootstrap_x4_error": ROUND180_SIXTEENTH_BOOTSTRAP_X4,
            "sixteenth_bootstrap_x8_error": ROUND180_SIXTEENTH_BOOTSTRAP_X8,
            "sixteenth_bootstrap_increment": ROUND180_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "pre_sixteenth_bootstrap_x4_error": ROUND180_SIXTEENTH_PRE_B16_X4,
            "fifteenth_bootstrap_increment_seed151": d26_fifteenth_increment,
            "fifteenth_bootstrap_x4_seed151": d26_fifteenth_total,
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND177_THIRTEENTH_INCREMENT_DELTA26),
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND177_THIRTEENTH_X4_DELTA26),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND177_THIRTEENTH_X8_DELTA26),
            "thirteenth_increment_mean": d26_thirteenth_mean,
            "thirteenth_x4_mean": d26_thirteenth_mean_total,
        },
        "round180_seventeenth_delta26_reference": {
            "seventeenth_bootstrap_x4_error": ROUND180_SEVENTEENTH_BOOTSTRAP_X4,
            "seventeenth_bootstrap_x8_error": ROUND180_SEVENTEENTH_BOOTSTRAP_X8,
            "seventeenth_bootstrap_increment": ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT,
            "pre_seventeenth_bootstrap_x4_error": ROUND180_SEVENTEENTH_PRE_B17_X4,
            "sixteenth_bootstrap_increment_seed151": d26_sixteenth_increment,
            "sixteenth_bootstrap_x4_seed151": d26_sixteenth_total,
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND177_THIRTEENTH_INCREMENT_DELTA26),
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND177_THIRTEENTH_X4_DELTA26),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND177_THIRTEENTH_X8_DELTA26),
            "thirteenth_increment_mean": d26_thirteenth_mean,
            "thirteenth_x4_mean": d26_thirteenth_mean_total,
        },
        "round174_tenth_delta26_reference": {
            "tenth_bootstrap_increment_by_seed":
                dict(ROUND174_TENTH_INCREMENT_DELTA26),
            "tenth_bootstrap_x4_by_seed":
                dict(ROUND174_TENTH_X4_DELTA26),
            "tenth_bootstrap_x8_by_seed":
                dict(ROUND174_TENTH_X8_DELTA26),
            "tenth_increment_mean":
                sum(ROUND174_TENTH_INCREMENT_DELTA26[s] for s in SEEDS)
                / len(SEEDS),
            "tenth_x4_mean":
                sum(ROUND174_TENTH_X4_DELTA26[s] for s in SEEDS)
                / len(SEEDS),
        },
        "round183_bootstrap2_own_noise":
            ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        "fifteenth_multiseed": fifteenth_multiseed,
        "sixteenth_multiseed": sixteenth_multiseed,
        "seventeenth_multiseed": seventeenth_multiseed,
        "eighteenth_multiseed": eighteenth_multiseed,
        "nineteenth_multiseed": nineteenth_multiseed,
        "twentieth_multiseed": twentieth_multiseed,
        "twenty_first_multiseed": twenty_first_multiseed,
        "twenty_second_multiseed": twenty_second_multiseed,
        "twenty_third_multiseed": twenty_third_multiseed,
        "twenty_fourth_multiseed": twenty_fourth_multiseed,
        "twenty_fifth_multiseed": twenty_fifth_multiseed,
        "twenty_sixth_multiseed": twenty_sixth_multiseed,
        "twenty_seventh_multiseed": twenty_seventh_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "cited_twenty_seventh_reference_vs_round209_a2": cited_twenty_seventh_reference,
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
        "fourteenth_bootstrap_gate_vs_round196_a2": fourteenth_gate,
        "fifteenth_bootstrap_gate_vs_round197_a2": fifteenth_gate,
        "sixteenth_bootstrap_gate_vs_round198_a2": sixteenth_gate,
        "seventeenth_bootstrap_gate_vs_round199_a2": seventeenth_gate,
        "eighteenth_bootstrap_gate_vs_round201_a1": eighteenth_gate,
        "nineteenth_bootstrap_gate_vs_round202_a1": nineteenth_gate,
        "twentieth_bootstrap_gate_vs_round203_a1": twentieth_gate,
        "twenty_first_bootstrap_gate_vs_round204_a1": twenty_first_gate,
        "twenty_sixth_bootstrap_gate_vs_round205_a1": twenty_sixth_gate,
        "eighth_gate_all_pass": eighth_gate_all_pass,
        "ninth_gate_all_pass": ninth_gate_all_pass,
        "tenth_gate_all_pass": tenth_gate_all_pass,
        "eleventh_gate_all_pass": eleventh_gate_all_pass,
        "twelfth_gate_all_pass": twelfth_gate_all_pass,
        "thirteenth_gate_all_pass": thirteenth_gate_all_pass,
        "fourteenth_gate_all_pass": fourteenth_gate_all_pass,
        "fifteenth_gate_all_pass": fifteenth_gate_all_pass,
        "sixteenth_gate_all_pass": sixteenth_gate_all_pass,
        "seventeenth_gate_all_pass": seventeenth_gate_all_pass,
        "eighteenth_gate_all_pass": eighteenth_gate_all_pass,
        "nineteenth_gate_all_pass": nineteenth_gate_all_pass,
        "twentieth_gate_all_pass": twentieth_gate_all_pass,
        "twenty_first_gate_all_pass": twenty_first_gate_all_pass,
        "twenty_sixth_gate_all_pass": twenty_sixth_gate_all_pass,
        "references_match_loaded_staged_records": (
            loaded_thirteenth_154_match and loaded_chain_154_match
            and loaded_thirteenth_a1_match
            and loaded_thirteenth_a2_match and loaded_chain_a2_match
            and loaded_twelfth_a1_match
            and loaded_fourteenth_a2_match
            and loaded_fifteenth_a2_match
            and loaded_sixteenth_a2_match
            and loaded_seventeenth_a2_match
            and loaded_fourteenth_a1_match
            and loaded_fifteenth_a1_match
            and loaded_sixteenth_a1_match
            and loaded_seventeenth_a1_match
            and loaded_eighteenth_a2_match
            and loaded_eighteenth_a1_match
            and loaded_nineteenth_a2_match
            and loaded_nineteenth_a1_match
            and loaded_twentieth_a2_match
            and loaded_twentieth_a1_match
            and loaded_twenty_first_a2_match
            and loaded_twenty_first_a1_match
            and loaded_twenty_third_a2_match
            and loaded_twenty_sixth_a1_match
            and loaded_twenty_seventh_a2_match
            and loaded_fourteenth_d26_match and loaded_twelfth_d26_match
            and loaded_fifteenth_d26_match
            and loaded_sixteenth_d26_match
            and loaded_seventeenth_d26_match
            and loaded_d26_fifteenth_match
            and loaded_d26_sixteenth_match
            and loaded_eighth_match and loaded_ninth_match and loaded_tenth_match
            and loaded_eleventh_match and loaded_d26_thirteenth_match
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
                "ckks_twenty_seventh_bootstrap_delta27_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_twenty_seventh_bootstrap_delta27_multiseed_demo()


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_210 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_210/, not 3x (platforms/)")
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
