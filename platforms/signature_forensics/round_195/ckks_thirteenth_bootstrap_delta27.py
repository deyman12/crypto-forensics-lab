"""CKKS thirteenth bootstrap at DELTA = 2**27 (Round 195),
on the clean chained path Round 183 opened.

Question: Round 193 measured the twelfth bootstrap at
DELTA 2**27 at x4 0.00244729 (increment
+0.00031154). The twelfth increment GREW 154.3
percent vs the eleventh, the opposite direction from
DELTA 2**26 where the twelfth increment FELL 35.5
percent vs its eleventh. The flat eleventh-pace
projection missed low by 8.37 percent, and the
budget shrank to 24.24 refreshes remaining at the
twelfth pace, crossing projected near the 36th
bootstrap. The settled eleventh-increment mean
across seeds 151-154 is +0.00030212 (Round 193 A1),
so the seed-151 twelfth increment sits 1.03x the
settled eleventh pace. At DELTA 2**26
the increments grew along the chain (the seventeenth
ran 1.67x the second), so the flat-pace budget is an
optimistic upper bound. Does the runway hold at the
thirteenth bootstrap, or does the thirteenth increment turn
up again the way the 2**27 twelfth increment did?
This module measures the thirteenth bootstrap on the
same config, with the Round 193 run (control +
first bootstrap + chained second bootstrap +
chained third bootstrap + chained fourth bootstrap
+ chained fifth bootstrap + chained sixth
bootstrap + chained seventh bootstrap + chained
eighth bootstrap + chained ninth bootstrap +
chained tenth bootstrap + chained eleventh
bootstrap + chained twelfth bootstrap)
re-run first as the control.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e9_delta27_reproduction (DELTA 2**27, modulus
  2**4590, 574 limbs, q_in band 2**29, bit length 30,
  chained q_in 2**27, seed 151): the Round 193 config
  re-run as the control. It reproduces Round 193
  EXACTLY on this machine (control 0.000228487,
  first scaled-back 0.0000773359, second x4
  0.000359611, x8 0.0000197392, increment
  +0.000282220, third x4 0.000679882, x8
  0.0000394605, increment +0.000320233, fourth x4
  0.000756993, x8 0.0000596913, increment
  +0.000077138, fifth x4 0.000938308, x8
  0.0000829682, increment +0.000181272, sixth x4
  0.001176066, x8 0.0000976030, increment
  +0.000237762, seventh x4 0.001312064, x8
  0.000110403, increment +0.000135954, eighth x4
  0.001615690, x8 0.000118097, increment
  +0.000303652, ninth x4 0.001752926, x8
  0.000122339, increment +0.000137202, tenth x4
  0.002013170, x8 0.000130680, increment
  +0.000260323, eleventh x4 0.002135739, x8
  0.000179590, increment +0.000122527, twelfth x4
  0.002447294, x8 0.000217858, increment
  +0.000311540, every delta
  0.0, within the 1e-9 tolerance).

Measured outcome (see the staged file for the full
numbers): the thirteenth bootstrap lands at x4
**0.002769041453426**, x8 0.00023676614353, increment
**+0.00032175569976** - and the increment GREW 3.3
percent vs the twelfth (+0.000311539664 ->
+0.00032175569976, ratio 1.033), the SAME
direction from the DELTA 2**26 thirteenth bootstrap,
whose increment GREW 119.2 percent vs its twelfth
(+0.000298165 -> +0.000653629, ratio
2.192). The runway does NOT hold at the
twelfth-bootstrap pace: at the thirteenth
pace 22.5 refreshes remain to the 0.01 bar (vs
24.2 at the twelfth pace), with the crossing
projected near the 35th bootstrap (vs near the
36th), a 1.77-refresh (7.3 percent) loss. The
flat-pace projection of the thirteenth total itself
missed low by 0.37 percent (projected 0.002758833699907,
measured 0.002769041453426). The higher DELTA still buys
refreshes: 22.5 at the thirteenth pace is still 1.40x
the DELTA 2**26 actual run (16 refreshes after the
second on seed 152, 17 on seed 151, crossings at
the 18th and 19th bootstraps), and the thirteenth total
(0.002769041453426) is 0.427x the DELTA 2**26 thirteenth
total (0.006480954322609823) - but the thirteenth increment
itself (0.00032175569976) is 0.492x the DELTA 2**26
thirteenth increment (0.0006536293502731865), so the per-step
noise at 2**27 is now SMALLER than at 2**26 at the
same ordinal, back below after the twelfth step ran larger.

Decomposition context (Round 183 e9): bootstrap-2's
own fresh noise at 2**27 is 0.000259217.
The thirteenth
increment (0.00032175569976) is 1.241x that own noise -
ABOVE a fresh bootstrap's own noise, against the twelfth
(1.202x) and the eleventh
(0.473x) and the tenth (1.004x) and the ninth
(0.529x) and the eighth (1.171x) and the seventh
(0.524x) and the sixth (0.917x) and the fifth
(0.699x) and the fourth (0.298x). The chained thirteenth
step adds more than a fresh bootstrap would, so the
chain is no longer riding on the fresh-noise floor:
the carried error into bootstrap 13 (0.002447285753664)
is 88.4 percent of the thirteenth total, and the
increment grew even though the carried error is
only 1.15x the carried error into bootstrap 12.

Chain-advance check: all twelve chained steps sit
within 1e-6 of the previous bootstrap's total
(second diff +5.47e-08, third diff +3.80e-08, fourth diff -2.71e-08, fifth diff +4.25e-08, sixth diff -2.77e-09, seventh diff +4.39e-08, eighth diff -2.64e-08, ninth diff +3.44e-08, tenth diff -7.88e-08, eleventh diff +4.17e-08, twelfth diff +1.49e-08, thirteenth diff -8.28e-09), and the thirteenth step's mis-chain test applies and passes (its input sits 0.000312 away from the eleventh-bootstrap total, far outside the 1e-4 discriminator),
so each chained step demonstrably took the previous
bootstrap's output as its input. The fifth step's
mis-chain test does NOT apply (the fourth and third
totals sit within 1e-4), asserted as such. The check
is run live in the demo and cross-checked against
the record the staged driver wrote at build time; a
failure refuses to report the numbers.
The Round 179 sixteenth bootstrap was
mis-chained (its block re-ran the exhaustion on
the fourteenth output instead of the fifteenth);
its shipped value is flagged mis-chained and is
never used as a chain input. The thirteenth block
itself exhausts out12, the twelfth-bootstrap
output, never out11: the pre-thirteenth error was
asserted within 1e-6 of the twelfth total before
the refresh ran (Round 191 caught an
out8-instead-of-out9 block before launch the same
way).

Base defects fixed in this module (the Round 193
module's numbers were all verified correct; only
its wording was stale): the reproduction-gate
comment said the demo checks the reproduced totals
"through the seventh and eighth" while the code
checked through the eleventh, fixed here to
"through the twelfth"; the comment above the
ROUND190 ninth-bootstrap constants said "Round 191
tenth bootstrap", corrected to "Round 190 ninth
bootstrap"; and the twelfth-analysis caveat said
the twelfth increment is settled "before a twelfth
bootstrap is trusted", corrected to "before a
thirteenth bootstrap is trusted".

Staged numbers. One bootstrap takes ~28-71 s on
this machine at these moduli (control 28.6 s,
first 28.5 s, second 28.5 s, third 28.8 s, fourth
36.4 s, fifth 47.9 s, sixth 60.0 s, seventh 61.6 s,
eighth 71.0 s, ninth 58.7 s, tenth 59.8 s, eleventh
58.3 s, twelfth 59.5 s, thirteenth 58.4 s), so the 14 bootstraps
below took 687.3 s live, over the ~5
minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged195.py`` (Round 195 workspace,
a2/), whose output
``ckks_thirteenth_bootstrap_delta27_staged.json`` also
ships with this module, and
``ckks_thirteenth_bootstrap_delta27_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict,
the reproduction check, the thirteenth-bootstrap
analysis and the budget estimate live from the
staged errors, and returns in seconds. The staged
file records its seed, configuration and wall time;
the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match.
The demo also loads the Round 193 staged file
(parent-relative path, round 193 directory) and
checks the reproduced control, second, third,
fourth, fifth, sixth, seventh, eighth, ninth,
tenth, eleventh and twelfth totals against it exactly.
The control is reproduced procedurally on each
config's instance (fresh x^4 band bootstrap at
q_in = 4*DELTA).

Caveat: this thirteenth total is a single-seed probe
on seed 151. The eleventh increment is settled by a
multi-seed spread on seeds 152-154 (Round 193 A1,
mean +0.00030212); the settled interpretation of the
thirteenth awaits a spread of the later increments.

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, and the thirteenth increment
at 2**27 growing 3.3% while the 2**26 thirteenth
increment grew 119.2% is itself a two-DELTA
illustration of that spread, so the refresh
budget below is a pace at one seed, not a
crossing prediction, and the chained increments at
DELTA 2**26 grew past the second-bootstrap pace
by the seventeenth bootstrap. Pure-float
arithmetic; the demo itself runs in seconds. No
computed float is ever compared with exact equality
in this module: every float comparison against a
reference uses an absolute tolerance of 1e-9
(load-bearing, because the least-squares sums in
the floor fit differ by ~1 ULP across Python
versions - 3.12 uses Neumaier summation, 3.10/3.11
naive summation - and an exact-equality assert on a
computed float fails CI on 3.10/3.11 while passing
on 3.12).
"""

import json
import os
import sys
import time

from pathlib import Path

# Running the file directly (python3 <module>.py) needs
# the repo root on sys.path for the platform imports
# below. Four levels up from this file (round_195 ->
# signature_forensics -> platforms -> repo root) under
# the new per-round layout; three levels up resolves
# to platforms/, not the repo root.
_REPO_ROOT = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_STANDARD, SURVIVE_FRACTION, USABLE,
    _coeff_max, _evalmod_fit_error, _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)

# Seed set EXPLICITLY here. Never import SEED from a
# shared module: the Round 182 A1 defect imported
# SEED from ckks_fine_levels (where it is 151) while
# computing on seed 152, so the demo reported the
# wrong seed. The value below is the seed the staged
# numbers were actually computed on.
SEED = 151

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 195 workspace,
# a2/).
STAGED_PATH = (Path(__file__).resolve().parent
               / "ckks_thirteenth_bootstrap_delta27_staged.json")
# Round 193 staged results, loaded with an explicit
# parent-relative path: the demo checks the reproduced
# control, second, third, fourth, fifth, sixth, seventh, eighth, ninth, tenth, eleventh and twelfth totals against them
# exactly. Never os.path.dirname(os.path.abspath(
# __file__)) for a cross-round load, that only reaches
# this module's own round dir.
STAGED_PATH_ROUND193 = (
    Path(__file__).resolve().parent.parent / "round_193"
    / "ckks_twelfth_bootstrap_delta27_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 183 e9, which the reproduction config must
# match.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND183_E9_CONTROL_X4 = 0.0002284872193055319
ROUND183_E9_CONTROL_X8 = 2.1029835860399563e-05
ROUND183_E9_FIRST_SCALED_BACK_X4 = 7.733588826178599e-05
ROUND183_E9_PRE_SECOND_BOOTSTRAP_X4 = 7.739057122796818e-05
ROUND183_E9_SECOND_BOOTSTRAP_X4 = 0.0003596108038287828
ROUND183_E9_SECOND_BOOTSTRAP_X8 = 1.973918325514101e-05
ROUND183_E9_SECOND_BOOTSTRAP_INCREMENT = 0.0002822202326008146
ROUND183_E9_BOOTSTRAP2_OWN_NOISE = 0.00025921722189511503
ROUND183_E9_CARRIED_ERROR = 7.739057122796818e-05
# Round 183's budget at the second-bootstrap pace:
# 34.159 refreshes remain, crossing projected near
# the 36th bootstrap (2 + 34.159).
ROUND183_REFRESHES_AT_SECOND_PACE = 34.15910017269042
ROUND183_PROJECTED_CROSSING_BOOTSTRAP = 36.15910017269042
# Round 166 third bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the third increment.
ROUND166_THIRD_BOOTSTRAP_X4 = 0.0009590419498019656
ROUND166_THIRD_BOOTSTRAP_X8 = 0.00011948460124220867
ROUND166_THIRD_BOOTSTRAP_INCREMENT = 0.00023599748701568326
ROUND166_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
ROUND166_BOOTSTRAP2_OWN_NOISE = 0.0004614345168052453
# Round 184 third bootstrap at DELTA 2**27, the
# third-bootstrap analysis reference.
ROUND184_THIRD_BOOTSTRAP_X4 = 0.0006798818042373956
ROUND184_THIRD_BOOTSTRAP_X8 = 3.9460501788286546e-05
ROUND184_THIRD_BOOTSTRAP_INCREMENT = 0.0003202330446683101
ROUND184_PRE_THIRD_BOOTSTRAP_X4 = 0.0003596487595690855
# Round 184 budget at the third-bootstrap pace:
# 29.104 refreshes remain, crossing projected near
# the 32nd bootstrap (3 + 29.104).
ROUND184_REFRESHES_AT_THIRD_PACE = 29.104173822586503
ROUND184_PROJECTED_CROSSING_BOOTSTRAP = 32.1041738225865
# Round 185 fourth bootstrap at DELTA 2**27, the
# fourth-bootstrap analysis reference.
ROUND185_FOURTH_BOOTSTRAP_X4 = 0.0007569928319066642
ROUND185_FOURTH_BOOTSTRAP_X8 = 5.969133634256524e-05
ROUND185_FOURTH_BOOTSTRAP_INCREMENT = 7.713814597800587e-05
ROUND185_PRE_FOURTH_BOOTSTRAP_X4 = 0.0006798546859286583
# Round 185 budget at the fourth-bootstrap pace:
# 119.82 refreshes remain, crossing projected near
# the 124th bootstrap (4 + 119.82).
ROUND185_REFRESHES_AT_FOURTH_PACE = 119.82407732133933
ROUND185_PROJECTED_CROSSING_BOOTSTRAP = 123.82407732133933
# Round 186 fifth bootstrap at DELTA 2**27, the
# fifth-bootstrap analysis reference.
ROUND186_FIFTH_BOOTSTRAP_X4 = 0.0009383076146055808
ROUND186_FIFTH_BOOTSTRAP_X8 = 8.296824476679476e-05
ROUND186_FIFTH_BOOTSTRAP_INCREMENT = 0.00018127230343532494
ROUND186_PRE_FIFTH_BOOTSTRAP_X4 = 0.0007570353111702559
# Round 186 budget at the fifth-bootstrap pace:
# 49.99 refreshes remain, crossing projected near
# the 55th bootstrap (5 + 49.99).
ROUND186_REFRESHES_AT_FIFTH_PACE = 49.98939282871465
ROUND186_PROJECTED_CROSSING_BOOTSTRAP = 54.98939282871465
# Round 187 sixth bootstrap at DELTA 2**27, the
# sixth-bootstrap analysis reference.
ROUND187_SIXTH_BOOTSTRAP_X4 = 0.0011760663731849065
ROUND187_SIXTH_BOOTSTRAP_X8 = 9.760295786068764e-05
ROUND187_SIXTH_BOOTSTRAP_INCREMENT = 0.00023776152585347412
ROUND187_PRE_SIXTH_BOOTSTRAP_X4 = 0.0009383048473314324
# Round 187 budget at the sixth-bootstrap pace:
# 37.11 refreshes remain, crossing projected near
# the 43rd bootstrap (6 + 37.11).
ROUND187_REFRESHES_AT_SIXTH_PACE = 37.1125378470739
ROUND187_PROJECTED_CROSSING_BOOTSTRAP = 43.1125378470739
# Round 188 seventh bootstrap at DELTA 2**27, the
# seventh-bootstrap analysis reference.
ROUND188_SEVENTH_BOOTSTRAP_X4 = 0.0013120638913109782
ROUND188_SEVENTH_BOOTSTRAP_X8 = 0.00011040338166017091
ROUND188_SEVENTH_BOOTSTRAP_INCREMENT = 0.0001359536228894701
ROUND188_PRE_SEVENTH_BOOTSTRAP_X4 = 0.001176110268421508
# Round 188 budget at the seventh-bootstrap pace:
# 63.90 refreshes remain, crossing projected near
# the 71st bootstrap (7 + 63.90).
ROUND188_REFRESHES_AT_SEVENTH_PACE = 63.903674827056925
ROUND188_PROJECTED_CROSSING_BOOTSTRAP = 70.90367482705693
# Round 189 eighth bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly.
ROUND189_EIGHTH_BOOTSTRAP_X4 = 0.0016156897257973452
ROUND189_EIGHTH_BOOTSTRAP_X8 = 0.00011809735221194734
ROUND189_EIGHTH_BOOTSTRAP_INCREMENT = 0.0003036521975074882
ROUND189_PRE_EIGHTH_BOOTSTRAP_X4 = 0.001312037528289857
# Round 190 ninth bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly through the
# ninth bootstrap.
ROUND190_NINTH_BOOTSTRAP_X4 = 0.0017529261531540822
ROUND190_NINTH_BOOTSTRAP_X8 = 0.00012233876248931436
ROUND190_NINTH_BOOTSTRAP_INCREMENT = 0.0001372020204385364
ROUND190_PRE_NINTH_BOOTSTRAP_X4 = 0.0016157241327155458
# Round 191 tenth bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly through the
# tenth bootstrap.
ROUND191_TENTH_BOOTSTRAP_X4 = 0.00201317046413044
ROUND191_TENTH_BOOTSTRAP_X8 = 0.00013067970809223903
ROUND191_TENTH_BOOTSTRAP_INCREMENT = 0.0002603230717991877
ROUND191_PRE_TENTH_BOOTSTRAP_X4 = 0.0017528473923312524
# Round 189 budget at the eighth-bootstrap pace:
# 27.61 refreshes remain, crossing projected near
# the 36th bootstrap (8 + 27.61).
ROUND189_REFRESHES_AT_EIGHTH_PACE = 27.611558035887075
ROUND189_PROJECTED_CROSSING_BOOTSTRAP = 35.61155803588707
# Round 190 budget at the ninth-bootstrap pace:
# 60.11 refreshes remain, crossing projected near
# the 69th bootstrap (9 + 60.11).
ROUND190_REFRESHES_AT_NINTH_PACE = 60.10898250977604
ROUND190_PROJECTED_CROSSING_BOOTSTRAP = 69.10898250977604
# Round 191 budget at the tenth-bootstrap pace:
# 30.68 refreshes remain, crossing projected near
# the 41st bootstrap (10 + 30.68).
ROUND191_REFRESHES_AT_TENTH_PACE = 30.68045210387872
ROUND191_PROJECTED_CROSSING_BOOTSTRAP = 40.68045210387872
# Round 192 eleventh bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly through the
# eleventh bootstrap.
ROUND192_ELEVENTH_BOOTSTRAP_X4 = 0.002135739423311754
ROUND192_ELEVENTH_BOOTSTRAP_X8 = 0.00017958982904370485
ROUND192_ELEVENTH_BOOTSTRAP_INCREMENT = 0.0001225272212744175
ROUND192_PRE_ELEVENTH_BOOTSTRAP_X4 = 0.0020132122020373364
# Round 192 budget at the eleventh-bootstrap pace:
# 64.18 refreshes remain, crossing projected near
# the 75th bootstrap (11 + 64.18).
ROUND192_REFRESHES_AT_ELEVENTH_PACE = 64.18378295770778
ROUND192_PROJECTED_CROSSING_BOOTSTRAP = 75.18378295770778
# Round 193 twelfth bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly through the
# twelfth bootstrap.
ROUND193_TWELFTH_BOOTSTRAP_X4 = 0.00244729403590401
ROUND193_TWELFTH_BOOTSTRAP_X8 = 0.00021785805582296734
ROUND193_TWELFTH_BOOTSTRAP_INCREMENT = 0.0003115396640029065
ROUND193_PRE_TWELFTH_BOOTSTRAP_X4 = 0.0021357543719011034
# Round 193 budget at the twelfth-bootstrap pace:
# 24.243 refreshes remain, crossing projected near
# the 36th bootstrap (12 + 24.243).
ROUND193_REFRESHES_AT_TWELFTH_PACE = 24.24316013907471
ROUND193_PROJECTED_CROSSING_BOOTSTRAP = 36.24316013907471
# Round 172 ninth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the ninth increment.
ROUND172_NINTH_BOOTSTRAP_X4 = 0.004427333496973317
ROUND172_NINTH_BOOTSTRAP_X8 = 0.0005424050547171232
ROUND172_NINTH_BOOTSTRAP_INCREMENT = 0.0005922953976014275
ROUND172_PRE_NINTH_BOOTSTRAP_X4 = 0.0038350380993718894
# Round 173 tenth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the tenth increment.
ROUND173_TENTH_BOOTSTRAP_X4 = 0.0050668031013616326
ROUND173_TENTH_BOOTSTRAP_X8 = 0.0006196278327073566
ROUND173_TENTH_BOOTSTRAP_INCREMENT = 0.0006393978812591263
ROUND173_PRE_TENTH_BOOTSTRAP_X4 = 0.004427405220102506
# Round 174 eleventh bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the eleventh increment.
ROUND174_ELEVENTH_BOOTSTRAP_X4 = 0.0055290830649979755
ROUND174_ELEVENTH_BOOTSTRAP_X8 = 0.0006751862486707034
ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT = 0.00046243231972230465
ROUND174_PRE_ELEVENTH_BOOTSTRAP_X4 = 0.005066650745275671
# Round 175 twelfth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the twelfth increment
# (same ordinal: twelfth against twelfth).
ROUND175_TWELFTH_BOOTSTRAP_X4 = 0.005827218559982333
ROUND175_TWELFTH_BOOTSTRAP_X8 = 0.0007100241149083598
ROUND175_TWELFTH_BOOTSTRAP_INCREMENT = 0.0002981649653868096
ROUND175_PRE_TWELFTH_BOOTSTRAP_X4 = 0.005529053594595524
# Round 176 thirteenth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the thirteenth increment
# (same ordinal: thirteenth against thirteenth).
ROUND176_THIRTEENTH_BOOTSTRAP_X4 = 0.006480954322609823
ROUND176_THIRTEENTH_BOOTSTRAP_X8 = 0.0007874390842286435
ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT = 0.0006536293502731865
ROUND176_PRE_THIRTEENTH_BOOTSTRAP_X4 = 0.005827324972336637
# Round 171 eighth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the ninth increment ratio.
ROUND171_EIGHTH_BOOTSTRAP_X4 = 0.0038349785191778827
ROUND171_EIGHTH_BOOTSTRAP_X8 = 0.00047124313946610564
ROUND171_EIGHTH_BOOTSTRAP_INCREMENT = 0.0006024137354733701
# Round 168 fifth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the fifth increment.
ROUND168_FIFTH_BOOTSTRAP_X4 = 0.0023484421496727838
ROUND168_FIFTH_BOOTSTRAP_X8 = 0.00029098243670035336
ROUND168_FIFTH_BOOTSTRAP_INCREMENT = 0.0008349992806427778
ROUND168_PRE_FIFTH_BOOTSTRAP_X4 = 0.001513442869030006
# Round 169 sixth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the sixth increment.
ROUND169_SIXTH_BOOTSTRAP_X4 = 0.0027539378861103996
ROUND169_SIXTH_BOOTSTRAP_X8 = 0.00034030687843539356
ROUND169_SIXTH_BOOTSTRAP_INCREMENT = 0.0004053899270529812
ROUND169_PRE_SIXTH_BOOTSTRAP_X4 = 0.0023485479590574184
# Round 170 seventh bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the seventh increment.
ROUND170_SEVENTH_BOOTSTRAP_X4 = 0.0032325826620710277
ROUND170_SEVENTH_BOOTSTRAP_X8 = 0.00039869323228539755
ROUND170_SEVENTH_BOOTSTRAP_INCREMENT = 0.0004784890358566032
ROUND170_PRE_SEVENTH_BOOTSTRAP_X4 = 0.0027540936262144245
# Round 167 fourth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the fourth increment.
ROUND167_FOURTH_BOOTSTRAP_X4 = 0.0015134628519931582
ROUND167_FOURTH_BOOTSTRAP_X8 = 0.00018834233630248722
ROUND167_FOURTH_BOOTSTRAP_INCREMENT = 0.0005545878052543162
# The DELTA 2**26 chained run crossed the 0.01 usable
# bar at the eighteenth bootstrap on seed 152 (x4
# 0.010889733) and at the nineteenth on seed 151 (x4
# 0.010533308); the budget section below compares the
# DELTA 2**27 pace against both.
ROUND182_CROSSING_BOOTSTRAP_SEED152 = 18
ROUND182_CROSSING_X4_SEED152 = 0.010889733
ROUND183_CROSSING_BOOTSTRAP_SEED151 = 19
ROUND183_CROSSING_X4_SEED151 = 0.010533308
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
# Chain-advance tolerance: a chained step's
# pre-bootstrap error must sit within this of the
# previous bootstrap's total. The Round 179
# mis-chain sat 6.2e-4 away from the correct
# previous total, far outside this tolerance.
CHAIN_ADVANCE_TOLERANCE = 1e-6
# Mis-chain discriminator: where the previous two
# totals are more than this apart, a step's input
# must sit more than this far from the bootstrap
# before last, or it took the wrong output.
CHAIN_MISCHAIN_DISCRIMINATOR = 1e-4


def _ordinal_suffix(n):
    """Ordinal suffix for a positive integer: 1st, 2nd,
    3rd, 4th, 11th, 12th, 13th, 21st, 22nd, 23rd, 43rd.
    The 11/12/13 teens always take "th"."""
    if 10 <= (n % 100) <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def _ordinal(n):
    """Full ordinal string for a positive integer, e.g.
    "43rd"."""
    return "%d%s" % (n, _ordinal_suffix(n))


CONFIG_KEYS = (
    "e9_delta27_reproduction",
)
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


def ckks_thirteenth_bootstrap_delta27_demo() -> dict:
    t0 = time.time()
    if not STAGED_PATH.exists():
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged195.py (Round 195 workspace, "
            "a2/), one bootstrap takes "
            "~40-135 s at these moduli, so the 14 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 14
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 14 bootstraps, attempts %r); re-run "
            "run_staged195.py in the same directory" % (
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
                or "thirteenth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third "
                "/ fourth / fifth / sixth / seventh / eighth / ninth / tenth / eleventh / twelfth / thirteenth bootstrap); re-run run_staged195.py"
                % (key, STAGED_PATH))

    # ---- Config check: q_in_band_bits must be 30.
    # The band value is 2**29 (536870912); 30 is its
    # bit length. The Round 189 comment said "q_in
    # band 2**30" (the bit length, loose) while its
    # docstring said "q_in band 2**29" (the value,
    # correct); both readings are recorded here so
    # the next transform does not "fix" one into the
    # other. The demo refuses to run on a staged
    # file that says otherwise. ----
    for key in CONFIG_KEYS:
        _q_in_band_bits = staged["attempts"][key]["config"].get(
            "q_in_band_bits")
        if _q_in_band_bits != 30:
            raise RuntimeError(
                "staged config %s has q_in_band_bits %r, "
                "not 30; the config is not the DELTA 2**27 "
                "e9 config" % (key, _q_in_band_bits))

    # ---- Round 192 staged file: the reproduction gate
    # loads it from the parent-relative round_193 path
    # and checks the reproduced control, second,
    # third, fourth, fifth, sixth, seventh and eighth
    # totals against it exactly. ----
    if not STAGED_PATH_ROUND193.exists():
        raise RuntimeError(
            "Round 193 staged results not found at %s; "
            "the reproduction gate needs them"
            % STAGED_PATH_ROUND193)
    with open(STAGED_PATH_ROUND193) as f:
        staged_round193 = json.load(f)
    if staged_round193["seed"] != SEED:
        raise RuntimeError(
            "Round 193 staged results are for seed %r, "
            "not seed 151" % staged_round193.get("seed"))
    if (staged_round193.get("bootstraps_precomputed") != 13
            or "e9_delta27_reproduction" not in
            staged_round193.get("attempts", {})):
        raise RuntimeError(
            "Round 193 staged results at %s are "
            "incomplete" % STAGED_PATH_ROUND193)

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
            "at DELTA 2**20, 2**21, 2**22, 2**23, 2**24, "
            "2**25, 2**26 and 2**27"),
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
    # ---- Chain-advance check, every chained step, run
    # live in the demo. The recomputed check is
    # cross-checked against the per-step record the
    # staged driver recorded at build time. A failure
    # here refuses to report the numbers: a mis-chained
    # step must never ship silently (Round 179
    # precedent: its sixteenth block re-ran the
    # exhaustion on the fourteenth output instead of
    # the fifteenth, and the shipped value is flagged
    # mis-chained).
    chain_advance = {}
    for key in CONFIG_KEYS:
        att = attempts[key]
        live = _chain_advance_check_attempt(att)
        staged_chain = att.get("chain_advance", {})
        matches = (
            staged_chain.get("all_pass") is True
            and all(
                abs(staged_chain["steps"][name][
                    "diff_vs_previous_bootstrap"]
                    - live["steps"][name][
                        "diff_vs_previous_bootstrap"])
                <= FLOAT_TOLERANCE
                for name in CHAIN_STEP_NAMES))
        all_pass = live["all_pass"] and matches
        chain_advance[key] = {
            "live": live,
            "staged_matches_live": matches,
            "all_pass": all_pass,
        }
        if not all_pass:
            raise RuntimeError(
                "%s chain-advance check FAILED: recomputed "
                "%r, staged matches %r; a chained step did "
                "not take the previous bootstrap's output "
                "as its input, do not trust the numbers"
                % (key, live, matches))
    # ---- Verdicts, recomputed live from the staged errors. ----
    att = attempts["e9_delta27_reproduction"]
    verdicts = {}
    verdicts["e9_fourth_bootstrap_x4"] = _survival(
        att["x4_error_after_fourth_bootstrap"], X4_MAX)
    verdicts["e9_fourth_bootstrap_x8"] = _survival(
        att["x8_error_after_fourth_bootstrap"], X8_MAX)
    verdicts["e9_fifth_bootstrap_x4"] = _survival(
        att["x4_error_after_fifth_bootstrap"], X4_MAX)
    verdicts["e9_fifth_bootstrap_x8"] = _survival(
        att["x8_error_after_fifth_bootstrap"], X8_MAX)
    verdicts["e9_sixth_bootstrap_x4"] = _survival(
        att["x4_error_after_sixth_bootstrap"], X4_MAX)
    verdicts["e9_sixth_bootstrap_x8"] = _survival(
        att["x8_error_after_sixth_bootstrap"], X8_MAX)
    verdicts["e9_seventh_bootstrap_x4"] = _survival(
        att["x4_error_after_seventh_bootstrap"], X4_MAX)
    verdicts["e9_seventh_bootstrap_x8"] = _survival(
        att["x8_error_after_seventh_bootstrap"], X8_MAX)
    verdicts["e9_eighth_bootstrap_x4"] = _survival(
        att["x4_error_after_eighth_bootstrap"], X4_MAX)
    verdicts["e9_eighth_bootstrap_x8"] = _survival(
        att["x8_error_after_eighth_bootstrap"], X8_MAX)
    verdicts["e9_ninth_bootstrap_x4"] = _survival(
        att["x4_error_after_ninth_bootstrap"], X4_MAX)
    verdicts["e9_ninth_bootstrap_x8"] = _survival(
        att["x8_error_after_ninth_bootstrap"], X8_MAX)
    verdicts["e9_tenth_bootstrap_x4"] = _survival(
        att["x4_error_after_tenth_bootstrap"], X4_MAX)
    verdicts["e9_tenth_bootstrap_x8"] = _survival(
        att["x8_error_after_tenth_bootstrap"], X8_MAX)
    verdicts["e9_eleventh_bootstrap_x4"] = _survival(
        att["x4_error_after_eleventh_bootstrap"], X4_MAX)
    verdicts["e9_eleventh_bootstrap_x8"] = _survival(
        att["x8_error_after_eleventh_bootstrap"], X8_MAX)
    verdicts["e9_twelfth_bootstrap_x4"] = _survival(
        att["x4_error_after_twelfth_bootstrap"], X4_MAX)
    verdicts["e9_twelfth_bootstrap_x8"] = _survival(
        att["x8_error_after_twelfth_bootstrap"], X8_MAX)
    verdicts["e9_thirteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_thirteenth_bootstrap"], X4_MAX)
    verdicts["e9_thirteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_thirteenth_bootstrap"], X8_MAX)
    verdicts["e9_third_bootstrap_x4"] = _survival(
        att["x4_error_after_third_bootstrap"], X4_MAX)
    verdicts["e9_third_bootstrap_x8"] = _survival(
        att["x8_error_after_third_bootstrap"], X8_MAX)
    verdicts["e9_second_bootstrap_x4"] = _survival(
        att["x4_error_after_second_bootstrap"], X4_MAX)
    verdicts["e9_second_bootstrap_x8"] = _survival(
        att["x8_error_after_second_bootstrap"], X8_MAX)
    verdicts["e9_first_bootstrap_scaled_back"] = _survival(
        att["first_bootstrap"][
            "x4_error_after_first_bootstrap_scaled_back"],
        X4_MAX)
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for vkey in ("e9_thirteenth_bootstrap_x8",
                 "e9_twelfth_bootstrap_x8",
                 "e9_eleventh_bootstrap_x8",
                 "e9_tenth_bootstrap_x8",
                 "e9_ninth_bootstrap_x8",
                 "e9_eighth_bootstrap_x8",
                 "e9_seventh_bootstrap_x8",
                 "e9_sixth_bootstrap_x8",
                 "e9_fifth_bootstrap_x8",
                 "e9_fourth_bootstrap_x8",
                 "e9_third_bootstrap_x8",
                 "e9_second_bootstrap_x8"):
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
    # The second, third and fourth bootstraps' own added
    # errors on this attempt: after minus before.
    second_incr = att["second_bootstrap_added_error"]
    third_incr = att["third_bootstrap_added_error"]
    fourth_incr = att["fourth_bootstrap_added_error"]
    fifth_incr = att["fifth_bootstrap_added_error"]
    sixth_incr = att["sixth_bootstrap_added_error"]
    seventh_incr = att["seventh_bootstrap_added_error"]
    eighth_incr = att["eighth_bootstrap_added_error"]
    ninth_incr = att["ninth_bootstrap_added_error"]
    tenth_incr = att["tenth_bootstrap_added_error"]
    eleventh_incr = att["eleventh_bootstrap_added_error"]
    twelfth_incr = att["twelfth_bootstrap_added_error"]
    thirteenth_incr = att["thirteenth_bootstrap_added_error"]
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    fourth_err = att["x4_error_after_fourth_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    fourth_err8 = att["x8_error_after_fourth_bootstrap"]
    fifth_err = att["x4_error_after_fifth_bootstrap"]
    fifth_err8 = att["x8_error_after_fifth_bootstrap"]
    sixth_err = att["x4_error_after_sixth_bootstrap"]
    sixth_err8 = att["x8_error_after_sixth_bootstrap"]
    seventh_err = att["x4_error_after_seventh_bootstrap"]
    seventh_err8 = att["x8_error_after_seventh_bootstrap"]
    eighth_err = att["x4_error_after_eighth_bootstrap"]
    eighth_err8 = att["x8_error_after_eighth_bootstrap"]
    ninth_err = att["x4_error_after_ninth_bootstrap"]
    ninth_err8 = att["x8_error_after_ninth_bootstrap"]
    tenth_err = att["x4_error_after_tenth_bootstrap"]
    tenth_err8 = att["x8_error_after_tenth_bootstrap"]
    eleventh_err = att["x4_error_after_eleventh_bootstrap"]
    eleventh_err8 = att["x8_error_after_eleventh_bootstrap"]
    twelfth_err = att["x4_error_after_twelfth_bootstrap"]
    twelfth_err8 = att["x8_error_after_twelfth_bootstrap"]
    thirteenth_err = att["x4_error_after_thirteenth_bootstrap"]
    thirteenth_err8 = att["x8_error_after_thirteenth_bootstrap"]
    carried4 = att["x4_error_before_fourth_bootstrap"]
    carried5 = att["x4_error_before_fifth_bootstrap"]
    carried6 = att["x4_error_before_sixth_bootstrap"]
    carried7 = att["x4_error_before_seventh_bootstrap"]
    carried8 = att["x4_error_before_eighth_bootstrap"]
    carried9 = att["x4_error_before_ninth_bootstrap"]
    carried10 = att["x4_error_before_tenth_bootstrap"]
    carried11 = att["x4_error_before_eleventh_bootstrap"]
    carried12 = att["x4_error_before_twelfth_bootstrap"]
    carried13 = att["x4_error_before_thirteenth_bootstrap"]
    carried3 = att["x4_error_before_third_bootstrap"]
    carried2 = att["x4_error_before_second_bootstrap"]
    increments = {
        "second_bootstrap_added_error": second_incr,
        "third_bootstrap_added_error": third_incr,
        "fourth_bootstrap_added_error": fourth_incr,
        "fifth_bootstrap_added_error": fifth_incr,
        "sixth_bootstrap_added_error": sixth_incr,
        "seventh_bootstrap_added_error": seventh_incr,
        "eighth_bootstrap_added_error": eighth_incr,
        "ninth_bootstrap_added_error": ninth_incr,
        "tenth_bootstrap_added_error": tenth_incr,
        "eleventh_bootstrap_added_error": eleventh_incr,
        "twelfth_bootstrap_added_error": twelfth_incr,
        "thirteenth_bootstrap_added_error": thirteenth_incr,
    }
    # The 1/DELTA model check: the staged file already
    # records actual-over-predicted per config; collect
    # the ratios here for the comparison table.
    model_check = {
        "control_actual_over_predicted":
            att["control"][
                "actual_over_predicted_x4_error"],
        "second_bootstrap_actual_over_predicted":
            att["actual_over_predicted_second_bootstrap"],
    }
    # The reproduction check: e9_delta27_reproduction
    # must match Round 193 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config) through the twelfth bootstrap.
    # The comparison is against the Round 193 staged
    # file itself, loaded from the parent-relative
    # round_193 path, and cross-checked against the
    # hardcoded Round 193 constants. It uses an
    # absolute tolerance of 1e-9, never exact equality:
    # computed floats can differ by ~1 ULP across
    # Python versions (3.12 Neumaier summation vs
    # 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12. Any drift above the tolerance is
    # machinery drift, and the demo refuses to report
    # the thirteenth-bootstrap numbers on drifted machinery.
    r193 = staged_round193["attempts"]["e9_delta27_reproduction"]
    reproduction = {
        "control_delta_vs_round193":
            att["control"]["stage1_x4_error"]
            - r193["control"]["stage1_x4_error"],
        "control_x8_delta_vs_round193":
            att["control"]["stage1_x8_error"]
            - r193["control"]["stage1_x8_error"],
        "first_scaled_back_delta_vs_round193":
            att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - r193["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "second_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_second_bootstrap"]
            - r193["x4_error_after_second_bootstrap"],
        "second_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_second_bootstrap"]
            - r193["x8_error_after_second_bootstrap"],
        "second_bootstrap_increment_delta_vs_round193":
            att["second_bootstrap_added_error"]
            - r193["second_bootstrap_added_error"],
        "third_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_third_bootstrap"]
            - r193["x4_error_after_third_bootstrap"],
        "third_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_third_bootstrap"]
            - r193["x8_error_after_third_bootstrap"],
        "third_bootstrap_increment_delta_vs_round193":
            att["third_bootstrap_added_error"]
            - r193["third_bootstrap_added_error"],
        "third_bootstrap_x4_delta_vs_round184_constant":
            att["x4_error_after_third_bootstrap"]
            - ROUND184_THIRD_BOOTSTRAP_X4,
        "third_bootstrap_x8_delta_vs_round184_constant":
            att["x8_error_after_third_bootstrap"]
            - ROUND184_THIRD_BOOTSTRAP_X8,
        "third_bootstrap_increment_delta_vs_round184_constant":
            att["third_bootstrap_added_error"]
            - ROUND184_THIRD_BOOTSTRAP_INCREMENT,
        "fourth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_fourth_bootstrap"]
            - r193["x4_error_after_fourth_bootstrap"],
        "fourth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_fourth_bootstrap"]
            - r193["x8_error_after_fourth_bootstrap"],
        "fourth_bootstrap_increment_delta_vs_round193":
            att["fourth_bootstrap_added_error"]
            - r193["fourth_bootstrap_added_error"],
        "fourth_bootstrap_x4_delta_vs_round185_constant":
            att["x4_error_after_fourth_bootstrap"]
            - ROUND185_FOURTH_BOOTSTRAP_X4,
        "fourth_bootstrap_x8_delta_vs_round185_constant":
            att["x8_error_after_fourth_bootstrap"]
            - ROUND185_FOURTH_BOOTSTRAP_X8,
        "fourth_bootstrap_increment_delta_vs_round185_constant":
            att["fourth_bootstrap_added_error"]
            - ROUND185_FOURTH_BOOTSTRAP_INCREMENT,
        "fifth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_fifth_bootstrap"]
            - r193["x4_error_after_fifth_bootstrap"],
        "fifth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_fifth_bootstrap"]
            - r193["x8_error_after_fifth_bootstrap"],
        "fifth_bootstrap_increment_delta_vs_round193":
            att["fifth_bootstrap_added_error"]
            - r193["fifth_bootstrap_added_error"],
        "fifth_bootstrap_x4_delta_vs_round186_constant":
            att["x4_error_after_fifth_bootstrap"]
            - ROUND186_FIFTH_BOOTSTRAP_X4,
        "fifth_bootstrap_x8_delta_vs_round186_constant":
            att["x8_error_after_fifth_bootstrap"]
            - ROUND186_FIFTH_BOOTSTRAP_X8,
        "fifth_bootstrap_increment_delta_vs_round186_constant":
            att["fifth_bootstrap_added_error"]
            - ROUND186_FIFTH_BOOTSTRAP_INCREMENT,
        "sixth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_sixth_bootstrap"]
            - r193["x4_error_after_sixth_bootstrap"],
        "sixth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_sixth_bootstrap"]
            - r193["x8_error_after_sixth_bootstrap"],
        "sixth_bootstrap_increment_delta_vs_round193":
            att["sixth_bootstrap_added_error"]
            - r193["sixth_bootstrap_added_error"],
        "sixth_bootstrap_x4_delta_vs_round187_constant":
            att["x4_error_after_sixth_bootstrap"]
            - ROUND187_SIXTH_BOOTSTRAP_X4,
        "sixth_bootstrap_x8_delta_vs_round187_constant":
            att["x8_error_after_sixth_bootstrap"]
            - ROUND187_SIXTH_BOOTSTRAP_X8,
        "sixth_bootstrap_increment_delta_vs_round187_constant":
            att["sixth_bootstrap_added_error"]
            - ROUND187_SIXTH_BOOTSTRAP_INCREMENT,
        "seventh_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_seventh_bootstrap"]
            - r193["x4_error_after_seventh_bootstrap"],
        "seventh_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_seventh_bootstrap"]
            - r193["x8_error_after_seventh_bootstrap"],
        "seventh_bootstrap_increment_delta_vs_round193":
            att["seventh_bootstrap_added_error"]
            - r193["seventh_bootstrap_added_error"],
        "seventh_bootstrap_x4_delta_vs_round188_constant":
            att["x4_error_after_seventh_bootstrap"]
            - ROUND188_SEVENTH_BOOTSTRAP_X4,
        "seventh_bootstrap_x8_delta_vs_round188_constant":
            att["x8_error_after_seventh_bootstrap"]
            - ROUND188_SEVENTH_BOOTSTRAP_X8,
        "seventh_bootstrap_increment_delta_vs_round188_constant":
            att["seventh_bootstrap_added_error"]
            - ROUND188_SEVENTH_BOOTSTRAP_INCREMENT,
        "eighth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_eighth_bootstrap"]
            - r193["x4_error_after_eighth_bootstrap"],
        "eighth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_eighth_bootstrap"]
            - r193["x8_error_after_eighth_bootstrap"],
        "eighth_bootstrap_increment_delta_vs_round193":
            att["eighth_bootstrap_added_error"]
            - r193["eighth_bootstrap_added_error"],
        "eighth_bootstrap_x4_delta_vs_round189_constant":
            att["x4_error_after_eighth_bootstrap"]
            - ROUND189_EIGHTH_BOOTSTRAP_X4,
        "eighth_bootstrap_x8_delta_vs_round189_constant":
            att["x8_error_after_eighth_bootstrap"]
            - ROUND189_EIGHTH_BOOTSTRAP_X8,
        "eighth_bootstrap_increment_delta_vs_round189_constant":
            att["eighth_bootstrap_added_error"]
            - ROUND189_EIGHTH_BOOTSTRAP_INCREMENT,
        "ninth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_ninth_bootstrap"]
            - r193["x4_error_after_ninth_bootstrap"],
        "ninth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_ninth_bootstrap"]
            - r193["x8_error_after_ninth_bootstrap"],
        "ninth_bootstrap_increment_delta_vs_round193":
            att["ninth_bootstrap_added_error"]
            - r193["ninth_bootstrap_added_error"],
        "ninth_bootstrap_x4_delta_vs_round190_constant":
            att["x4_error_after_ninth_bootstrap"]
            - ROUND190_NINTH_BOOTSTRAP_X4,
        "ninth_bootstrap_x8_delta_vs_round190_constant":
            att["x8_error_after_ninth_bootstrap"]
            - ROUND190_NINTH_BOOTSTRAP_X8,
        "ninth_bootstrap_increment_delta_vs_round190_constant":
            att["ninth_bootstrap_added_error"]
            - ROUND190_NINTH_BOOTSTRAP_INCREMENT,
        "tenth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_tenth_bootstrap"]
            - r193["x4_error_after_tenth_bootstrap"],
        "tenth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_tenth_bootstrap"]
            - r193["x8_error_after_tenth_bootstrap"],
        "tenth_bootstrap_increment_delta_vs_round193":
            att["tenth_bootstrap_added_error"]
            - r193["tenth_bootstrap_added_error"],
        "tenth_bootstrap_x4_delta_vs_round191_constant":
            att["x4_error_after_tenth_bootstrap"]
            - ROUND191_TENTH_BOOTSTRAP_X4,
        "tenth_bootstrap_x8_delta_vs_round191_constant":
            att["x8_error_after_tenth_bootstrap"]
            - ROUND191_TENTH_BOOTSTRAP_X8,
        "tenth_bootstrap_increment_delta_vs_round191_constant":
            att["tenth_bootstrap_added_error"]
            - ROUND191_TENTH_BOOTSTRAP_INCREMENT,
        "eleventh_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_eleventh_bootstrap"]
            - r193["x4_error_after_eleventh_bootstrap"],
        "eleventh_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_eleventh_bootstrap"]
            - r193["x8_error_after_eleventh_bootstrap"],
        "eleventh_bootstrap_increment_delta_vs_round193":
            att["eleventh_bootstrap_added_error"]
            - r193["eleventh_bootstrap_added_error"],
        "eleventh_bootstrap_x4_delta_vs_round193_constant":
            att["x4_error_after_eleventh_bootstrap"]
            - ROUND192_ELEVENTH_BOOTSTRAP_X4,
        "eleventh_bootstrap_x8_delta_vs_round193_constant":
            att["x8_error_after_eleventh_bootstrap"]
            - ROUND192_ELEVENTH_BOOTSTRAP_X8,
        "eleventh_bootstrap_increment_delta_vs_round193_constant":
            att["eleventh_bootstrap_added_error"]
            - ROUND192_ELEVENTH_BOOTSTRAP_INCREMENT,
        "twelfth_bootstrap_x4_delta_vs_round193":
            att["x4_error_after_twelfth_bootstrap"]
            - r193["x4_error_after_twelfth_bootstrap"],
        "twelfth_bootstrap_x8_delta_vs_round193":
            att["x8_error_after_twelfth_bootstrap"]
            - r193["x8_error_after_twelfth_bootstrap"],
        "twelfth_bootstrap_increment_delta_vs_round193":
            att["twelfth_bootstrap_added_error"]
            - r193["twelfth_bootstrap_added_error"],
        "twelfth_bootstrap_x4_delta_vs_round193_constant":
            att["x4_error_after_twelfth_bootstrap"]
            - ROUND193_TWELFTH_BOOTSTRAP_X4,
        "twelfth_bootstrap_x8_delta_vs_round193_constant":
            att["x8_error_after_twelfth_bootstrap"]
            - ROUND193_TWELFTH_BOOTSTRAP_X8,
        "twelfth_bootstrap_increment_delta_vs_round193_constant":
            att["twelfth_bootstrap_added_error"]
            - ROUND193_TWELFTH_BOOTSTRAP_INCREMENT,
        "reproduces_round193_within_tolerance": (
            abs(att["control"]["stage1_x4_error"]
                - r193["control"]["stage1_x4_error"])
            <= FLOAT_TOLERANCE
            and abs(att["control"]["stage1_x8_error"]
                    - r193["control"]["stage1_x8_error"])
            <= FLOAT_TOLERANCE
            and abs(att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - r193["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_second_bootstrap"]
                    - r193["x4_error_after_second_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_second_bootstrap"]
                    - r193["x8_error_after_second_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["second_bootstrap_added_error"]
                    - r193["second_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_third_bootstrap"]
                    - r193["x4_error_after_third_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_third_bootstrap"]
                    - r193["x8_error_after_third_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["third_bootstrap_added_error"]
                    - r193["third_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_third_bootstrap"]
                    - ROUND184_THIRD_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_third_bootstrap"]
                    - ROUND184_THIRD_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["third_bootstrap_added_error"]
                    - ROUND184_THIRD_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_fourth_bootstrap"]
                    - r193["x4_error_after_fourth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - r193["x8_error_after_fourth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - r193["fourth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_fourth_bootstrap"]
                    - ROUND185_FOURTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - ROUND185_FOURTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - ROUND185_FOURTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_fifth_bootstrap"]
                    - r193["x4_error_after_fifth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifth_bootstrap"]
                    - r193["x8_error_after_fifth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["fifth_bootstrap_added_error"]
                    - r193["fifth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_fifth_bootstrap"]
                    - ROUND186_FIFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifth_bootstrap"]
                    - ROUND186_FIFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fifth_bootstrap_added_error"]
                    - ROUND186_FIFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_sixth_bootstrap"]
                    - r193["x4_error_after_sixth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixth_bootstrap"]
                    - r193["x8_error_after_sixth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["sixth_bootstrap_added_error"]
                    - r193["sixth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_sixth_bootstrap"]
                    - ROUND187_SIXTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixth_bootstrap"]
                    - ROUND187_SIXTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["sixth_bootstrap_added_error"]
                    - ROUND187_SIXTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_seventh_bootstrap"]
                    - r193["x4_error_after_seventh_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventh_bootstrap"]
                    - r193["x8_error_after_seventh_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["seventh_bootstrap_added_error"]
                    - r193["seventh_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_seventh_bootstrap"]
                    - ROUND188_SEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventh_bootstrap"]
                    - ROUND188_SEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["seventh_bootstrap_added_error"]
                    - ROUND188_SEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_eighth_bootstrap"]
                    - r193["x4_error_after_eighth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eighth_bootstrap"]
                    - r193["x8_error_after_eighth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["eighth_bootstrap_added_error"]
                    - r193["eighth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_eighth_bootstrap"]
                    - ROUND189_EIGHTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eighth_bootstrap"]
                    - ROUND189_EIGHTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eighth_bootstrap_added_error"]
                    - ROUND189_EIGHTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_ninth_bootstrap"]
                    - r193["x4_error_after_ninth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_ninth_bootstrap"]
                    - r193["x8_error_after_ninth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["ninth_bootstrap_added_error"]
                    - r193["ninth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_ninth_bootstrap"]
                    - ROUND190_NINTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_ninth_bootstrap"]
                    - ROUND190_NINTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["ninth_bootstrap_added_error"]
                    - ROUND190_NINTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_tenth_bootstrap"]
                    - r193["x4_error_after_tenth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_tenth_bootstrap"]
                    - r193["x8_error_after_tenth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["tenth_bootstrap_added_error"]
                    - r193["tenth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_tenth_bootstrap"]
                    - ROUND191_TENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_tenth_bootstrap"]
                    - ROUND191_TENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["tenth_bootstrap_added_error"]
                    - ROUND191_TENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_eleventh_bootstrap"]
                    - r193["x4_error_after_eleventh_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eleventh_bootstrap"]
                    - r193["x8_error_after_eleventh_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["eleventh_bootstrap_added_error"]
                    - r193["eleventh_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_eleventh_bootstrap"]
                    - ROUND192_ELEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eleventh_bootstrap"]
                    - ROUND192_ELEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eleventh_bootstrap_added_error"]
                    - ROUND192_ELEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_twelfth_bootstrap"]
                    - r193["x4_error_after_twelfth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_twelfth_bootstrap"]
                    - r193["x8_error_after_twelfth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["twelfth_bootstrap_added_error"]
                    - r193["twelfth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_twelfth_bootstrap"]
                    - ROUND193_TWELFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_twelfth_bootstrap"]
                    - ROUND193_TWELFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["twelfth_bootstrap_added_error"]
                    - ROUND193_TWELFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "float_tolerance": FLOAT_TOLERANCE,
        "tolerance_note": (
            "absolute tolerance 1e-9, never exact "
            "equality on a computed float: cross-version "
            "summation drift is ~1 ULP (~2e-19), far "
            "below this tolerance"),
    }
    if not all(
            abs(reproduction[k]) <= FLOAT_TOLERANCE
            for k in (
                "control_delta_vs_round193",
                "control_x8_delta_vs_round193",
                "first_scaled_back_delta_vs_round193",
                "second_bootstrap_x4_delta_vs_round193",
                "second_bootstrap_x8_delta_vs_round193",
                "second_bootstrap_increment_delta_vs_round193",
                "third_bootstrap_x4_delta_vs_round193",
                "third_bootstrap_x8_delta_vs_round193",
                "third_bootstrap_increment_delta_vs_round193",
                "third_bootstrap_x4_delta_vs_round184_constant",
                "third_bootstrap_x8_delta_vs_round184_constant",
                "third_bootstrap_increment_delta_vs_round184_constant",
                "fourth_bootstrap_x4_delta_vs_round193",
                "fourth_bootstrap_x8_delta_vs_round193",
                "fourth_bootstrap_increment_delta_vs_round193",
                "fourth_bootstrap_x4_delta_vs_round185_constant",
                "fourth_bootstrap_x8_delta_vs_round185_constant",
                "fourth_bootstrap_increment_delta_vs_round185_constant",
                "fifth_bootstrap_x4_delta_vs_round193",
                "fifth_bootstrap_x8_delta_vs_round193",
                "fifth_bootstrap_increment_delta_vs_round193",
                "fifth_bootstrap_x4_delta_vs_round186_constant",
                "fifth_bootstrap_x8_delta_vs_round186_constant",
                "fifth_bootstrap_increment_delta_vs_round186_constant",
                "sixth_bootstrap_x4_delta_vs_round193",
                "sixth_bootstrap_x8_delta_vs_round193",
                "sixth_bootstrap_increment_delta_vs_round193",
                "sixth_bootstrap_x4_delta_vs_round187_constant",
                "sixth_bootstrap_x8_delta_vs_round187_constant",
                "sixth_bootstrap_increment_delta_vs_round187_constant",
                "seventh_bootstrap_x4_delta_vs_round193",
                "seventh_bootstrap_x8_delta_vs_round193",
                "seventh_bootstrap_increment_delta_vs_round193",
                "seventh_bootstrap_x4_delta_vs_round188_constant",
                "seventh_bootstrap_x8_delta_vs_round188_constant",
                "seventh_bootstrap_increment_delta_vs_round188_constant",
                "eighth_bootstrap_x4_delta_vs_round193",
                "eighth_bootstrap_x8_delta_vs_round193",
                "eighth_bootstrap_increment_delta_vs_round193",
                "eighth_bootstrap_x4_delta_vs_round189_constant",
                "eighth_bootstrap_x8_delta_vs_round189_constant",
                "eighth_bootstrap_increment_delta_vs_round189_constant",
                "ninth_bootstrap_x4_delta_vs_round193",
                "ninth_bootstrap_x8_delta_vs_round193",
                "ninth_bootstrap_increment_delta_vs_round193",
                "ninth_bootstrap_x4_delta_vs_round190_constant",
                "ninth_bootstrap_x8_delta_vs_round190_constant",
                "ninth_bootstrap_increment_delta_vs_round190_constant",
                "tenth_bootstrap_x4_delta_vs_round193",
                "tenth_bootstrap_x8_delta_vs_round193",
                "tenth_bootstrap_increment_delta_vs_round193",
                "tenth_bootstrap_x4_delta_vs_round191_constant",
                "tenth_bootstrap_x8_delta_vs_round191_constant",
                "tenth_bootstrap_increment_delta_vs_round191_constant",
                "eleventh_bootstrap_x4_delta_vs_round193",
                "eleventh_bootstrap_x8_delta_vs_round193",
                "eleventh_bootstrap_increment_delta_vs_round193",
                "eleventh_bootstrap_x4_delta_vs_round193_constant",
                "eleventh_bootstrap_x8_delta_vs_round193_constant",
                "eleventh_bootstrap_increment_delta_vs_round193_constant",
                "twelfth_bootstrap_x4_delta_vs_round193",
                "twelfth_bootstrap_x8_delta_vs_round193",
                "twelfth_bootstrap_increment_delta_vs_round193",
                "twelfth_bootstrap_x4_delta_vs_round193_constant",
                "twelfth_bootstrap_x8_delta_vs_round193_constant",
                "twelfth_bootstrap_increment_delta_vs_round193_constant")):
        raise RuntimeError(
            "e9_delta27_reproduction drifted from Round 192 "
            "by more than %g: %r; the machinery changed, "
            "do not trust the thirteenth-bootstrap numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # ---- Third-bootstrap analysis. ----
    third_analysis = {
        "third_bootstrap_x4_error": third_err,
        "third_bootstrap_x8_error": third_err8,
        "second_bootstrap_x4_error": second_err,
        "second_bootstrap_x8_error": second_err8,
        "third_bootstrap_added_error": third_incr,
        "second_bootstrap_added_error": second_incr,
        "third_increment_ratio_vs_second_increment":
            third_incr / second_incr,
        "third_increment_grew_vs_second_increment": (
            "the third increment GREW %.1f%% vs the second "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (100 * (third_incr / second_incr - 1),
               second_incr, third_incr,
               third_incr / second_incr)),
        "third_total_ratio_vs_second_total":
            third_err / second_err,
        "third_x8_ratio_vs_second_x8":
            third_err8 / second_err8,
        "carried_error_into_third_bootstrap": carried3,
        "carried_error_into_second_bootstrap": carried2,
        "carried_error_ratio_third_vs_second":
            carried3 / carried2,
        "carried_error_share_of_third_total":
            carried3 / third_err,
        "carried_error_share_of_second_total":
            carried2 / second_err,
        "third_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "third_increment":
                third_incr,
            "third_increment_over_bootstrap2_own_noise":
                third_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "third_increment_vs_halved_second_increment": {
            "halved_second_increment": second_incr / 2,
            "third_increment": third_incr,
            "third_increment_over_halved_second_increment":
                third_incr / (second_incr / 2),
        },
        "third_increment_vs_delta26_third_increment": {
            "delta26_third_increment":
                ROUND166_THIRD_BOOTSTRAP_INCREMENT,
            "delta27_third_increment": third_incr,
            "ratio_delta27_over_delta26":
                third_incr / ROUND166_THIRD_BOOTSTRAP_INCREMENT,
            "delta26_third_increment_ratio_vs_its_second":
                ROUND166_THIRD_BOOTSTRAP_INCREMENT
                / ROUND166_SECOND_BOOTSTRAP_INCREMENT,
            "delta26_third_total":
                ROUND166_THIRD_BOOTSTRAP_X4,
            "delta27_third_total_over_delta26_third_total":
                third_err / ROUND166_THIRD_BOOTSTRAP_X4,
            "delta26_third_x8":
                ROUND166_THIRD_BOOTSTRAP_X8,
            "delta27_third_x8_over_delta26_third_x8":
                third_err8 / ROUND166_THIRD_BOOTSTRAP_X8,
            "delta26_third_increment_over_its_own_noise":
                ROUND166_THIRD_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "second_pace_projection_of_third_total": {
            "projected_third_total_at_second_pace":
                second_err + second_incr,
            "measured_third_total": third_err,
            "measured_over_projected":
                third_err / (second_err + second_incr),
            "projection_miss_percent":
                100 * (third_err / (second_err + second_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - third_err,
        "meets_usable_bar_x4": third_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": third_err / X4_MAX,
        "x8_error_over_signal_max": third_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - third_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - third_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - third_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            third_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            third_err8 <= SURVIVE_FRACTION * X8_MAX,
        "verdict": (
            "the third bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar "
            "comfortably: %.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). But the third "
            "increment (+%.4g) GREW %.1f%% vs the second "
            "(+%.4g, ratio %.3f) even though the carried "
            "error into bootstrap 3 (%.4g) was %.1fx the "
            "carried error into bootstrap 2 (%.4g) - the "
            "opposite of DELTA 2**26, where the third "
            "increment FELL 58.7%% vs its second "
            "(+%.4g -> +%.4g, ratio %.3f). The third "
            "increment is %.1f%% of bootstrap-2's own "
            "fresh noise (%.4g), ABOVE a fresh "
            "bootstrap's own noise, against 51.1%% at "
            "DELTA 2**26 - the chained third step now "
            "adds more than a fresh bootstrap would, so "
            "the chain is no longer riding on the "
            "fresh-noise floor. The carried error is now "
            "%.1f%% of the third total, so the chained "
            "path carries its own history more than it "
            "adds noise, and the flat second-pace "
            "projection of the third total (%.4g) missed "
            "low by %.1f%%"
            % (third_err, USABLE - third_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - third_err,
               third_err / X4_MAX,
               third_err8, X8_MAX,
               third_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - third_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - third_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               third_incr,
               100 * (third_incr / second_incr - 1),
               second_incr, third_incr / second_incr,
               carried3, carried3 / carried2, carried2,
               ROUND166_SECOND_BOOTSTRAP_INCREMENT,
               ROUND166_THIRD_BOOTSTRAP_INCREMENT,
               ROUND166_THIRD_BOOTSTRAP_INCREMENT
               / ROUND166_SECOND_BOOTSTRAP_INCREMENT,
               100 * third_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried3 / third_err,
               second_err + second_incr,
               100 * (third_err / (second_err + second_incr) - 1))),
        "caveat": (
            "one seed (151): the third increment growing "
            "13.5% while the DELTA 2**26 third increment "
            "fell 58.7% is exactly the kind of "
            "single-seed spread the 2**24 stall and the "
            "2**26 overshoot warned about - one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the third increment before a fourth "
            "bootstrap is trusted"),
    }
    # ---- Fourth-bootstrap analysis. ----
    fourth_ratio = fourth_incr / third_incr
    fourth_grew = fourth_ratio > 1
    fourth_change_word = "GREW" if fourth_grew else "FELL"
    fourth_change_percent = 100 * (fourth_ratio - 1)
    fourth_analysis = {
        "fourth_bootstrap_x4_error": fourth_err,
        "fourth_bootstrap_x8_error": fourth_err8,
        "third_bootstrap_x4_error": third_err,
        "third_bootstrap_x8_error": third_err8,
        "fourth_bootstrap_added_error": fourth_incr,
        "third_bootstrap_added_error": third_incr,
        "fourth_increment_ratio_vs_third_increment":
            fourth_ratio,
        "fourth_increment_change_vs_third_increment": (
            "the fourth increment %s %.1f%% vs the third "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (fourth_change_word,
               abs(fourth_change_percent),
               third_incr, fourth_incr, fourth_ratio)),
        "fourth_total_ratio_vs_third_total":
            fourth_err / third_err,
        "fourth_x8_ratio_vs_third_x8":
            fourth_err8 / third_err8,
        "carried_error_into_fourth_bootstrap": carried4,
        "carried_error_into_third_bootstrap": carried3,
        "carried_error_ratio_fourth_vs_third":
            carried4 / carried3,
        "carried_error_share_of_fourth_total":
            carried4 / fourth_err,
        "carried_error_share_of_third_total":
            carried3 / third_err,
        "fourth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "fourth_increment":
                fourth_incr,
            "fourth_increment_over_bootstrap2_own_noise":
                fourth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "fourth_increment_vs_delta26_fourth_increment": {
            "delta26_fourth_increment":
                ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
            "delta27_fourth_increment": fourth_incr,
            "ratio_delta27_over_delta26":
                fourth_incr / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
            "delta26_fourth_increment_ratio_vs_its_third":
                ROUND167_FOURTH_BOOTSTRAP_INCREMENT
                / ROUND166_THIRD_BOOTSTRAP_INCREMENT,
            "delta26_fourth_total":
                ROUND167_FOURTH_BOOTSTRAP_X4,
            "delta27_fourth_total_over_delta26_fourth_total":
                fourth_err / ROUND167_FOURTH_BOOTSTRAP_X4,
            "delta26_fourth_x8":
                ROUND167_FOURTH_BOOTSTRAP_X8,
            "delta27_fourth_x8_over_delta26_fourth_x8":
                fourth_err8 / ROUND167_FOURTH_BOOTSTRAP_X8,
            "delta26_fourth_increment_over_its_own_noise":
                ROUND167_FOURTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "third_pace_projection_of_fourth_total": {
            "projected_fourth_total_at_third_pace":
                third_err + third_incr,
            "measured_fourth_total": fourth_err,
            "measured_over_projected":
                fourth_err / (third_err + third_incr),
            "projection_miss_percent":
                100 * (fourth_err / (third_err + third_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - fourth_err,
        "meets_usable_bar_x4": fourth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": fourth_err / X4_MAX,
        "x8_error_over_signal_max": fourth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - fourth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - fourth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - fourth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            fourth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            fourth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the fourth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the fourth increment before a fifth "
            "bootstrap is trusted"),
    }
    if (fourth_err < USABLE
            and fourth_err <= SURVIVE_FRACTION * X4_MAX):
        fourth_analysis["verdict"] = (
            "the fourth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The fourth "
            "increment (+%.4g) %s %.1f%% vs the third "
            "(+%.4g, ratio %.3f), against the third "
            "increment having GREW 13.5%% vs the second "
            "at DELTA 2**27 and the DELTA 2**26 fourth "
            "increment running %.3fx its third "
            "(+%.4g -> +%.4g). The fourth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), BACK BELOW a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the fourth total, and the flat third-pace "
            "projection of the fourth total (%.4g) missed "
            "by %.1f%%"
            % (fourth_err, USABLE - fourth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - fourth_err,
               fourth_err / X4_MAX,
               fourth_err8, X8_MAX,
               fourth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - fourth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - fourth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               fourth_incr,
               fourth_change_word.lower(),
               abs(fourth_change_percent),
               third_incr, fourth_ratio,
               ROUND167_FOURTH_BOOTSTRAP_INCREMENT
               / ROUND166_THIRD_BOOTSTRAP_INCREMENT,
               ROUND166_THIRD_BOOTSTRAP_INCREMENT,
               ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
               100 * fourth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried4 / fourth_err,
               third_err + third_incr,
               100 * (fourth_err / (third_err + third_incr) - 1)))
    else:
        fourth_analysis["verdict"] = (
            "the fourth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The fourth increment (+%.4g) "
            "%s %.1f%% vs the third (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the fourth total"
            % (fourth_err, fourth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               fourth_err / X4_MAX,
               fourth_incr,
               fourth_change_word.lower(),
               abs(fourth_change_percent),
               third_incr, fourth_ratio,
               100 * fourth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried4 / fourth_err))
    # ---- Fifth-bootstrap analysis. ----
    fifth_ratio = fifth_incr / fourth_incr
    fifth_grew = fifth_ratio > 1
    fifth_change_word = "GREW" if fifth_grew else "FELL"
    fifth_change_percent = 100 * (fifth_ratio - 1)
    fifth_analysis = {
        "fifth_bootstrap_x4_error": fifth_err,
        "fifth_bootstrap_x8_error": fifth_err8,
        "fourth_bootstrap_x4_error": fourth_err,
        "fourth_bootstrap_x8_error": fourth_err8,
        "fifth_bootstrap_added_error": fifth_incr,
        "fourth_bootstrap_added_error": fourth_incr,
        "fifth_increment_ratio_vs_fourth_increment":
            fifth_ratio,
        "fifth_increment_change_vs_fourth_increment": (
            "the fifth increment %s %.1f%% vs the fourth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (fifth_change_word,
               abs(fifth_change_percent),
               fourth_incr, fifth_incr, fifth_ratio)),
        "fifth_total_ratio_vs_fourth_total":
            fifth_err / fourth_err,
        "fifth_x8_ratio_vs_fourth_x8":
            fifth_err8 / fourth_err8,
        "carried_error_into_fifth_bootstrap": carried5,
        "carried_error_into_fourth_bootstrap": carried4,
        "carried_error_ratio_fifth_vs_fourth":
            carried5 / carried4,
        "carried_error_share_of_fifth_total":
            carried5 / fifth_err,
        "carried_error_share_of_fourth_total":
            carried4 / fourth_err,
        "fifth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "fifth_increment":
                fifth_incr,
            "fifth_increment_over_bootstrap2_own_noise":
                fifth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "fifth_increment_vs_delta26_fifth_increment": {
            "delta26_fifth_increment":
                ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
            "delta27_fifth_increment": fifth_incr,
            "ratio_delta27_over_delta26":
                fifth_incr / ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
            "delta26_fifth_increment_ratio_vs_its_fourth":
                ROUND168_FIFTH_BOOTSTRAP_INCREMENT
                / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
            "delta26_fifth_total":
                ROUND168_FIFTH_BOOTSTRAP_X4,
            "delta27_fifth_total_over_delta26_fifth_total":
                fifth_err / ROUND168_FIFTH_BOOTSTRAP_X4,
            "delta26_fifth_x8":
                ROUND168_FIFTH_BOOTSTRAP_X8,
            "delta27_fifth_x8_over_delta26_fifth_x8":
                fifth_err8 / ROUND168_FIFTH_BOOTSTRAP_X8,
            "delta26_fifth_increment_over_its_own_noise":
                ROUND168_FIFTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "fourth_pace_projection_of_fifth_total": {
            "projected_fifth_total_at_fourth_pace":
                fourth_err + fourth_incr,
            "measured_fifth_total": fifth_err,
            "measured_over_projected":
                fifth_err / (fourth_err + fourth_incr),
            "projection_miss_percent":
                100 * (fifth_err / (fourth_err + fourth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - fifth_err,
        "meets_usable_bar_x4": fifth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": fifth_err / X4_MAX,
        "x8_error_over_signal_max": fifth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - fifth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - fifth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - fifth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            fifth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            fifth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the fifth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the fifth increment before a sixth "
            "bootstrap is trusted"),
    }
    if (fifth_err < USABLE
            and fifth_err <= SURVIVE_FRACTION * X4_MAX):
        fifth_analysis["verdict"] = (
            "the fifth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The fifth "
            "increment (+%.4g) %s %.1f%% vs the fourth "
            "(+%.4g, ratio %.3f), against the fourth "
            "increment having FELL 75.9%% vs the third "
            "at DELTA 2**27 and the DELTA 2**26 fifth "
            "increment running %.3fx its fourth "
            "(+%.4g -> +%.4g). The fifth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), still BELOW a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the fifth total, and the flat fourth-pace "
            "projection of the fifth total (%.4g) missed "
            "by %.1f%%"
            % (fifth_err, USABLE - fifth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - fifth_err,
               fifth_err / X4_MAX,
               fifth_err8, X8_MAX,
               fifth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - fifth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - fifth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               fifth_incr,
               fifth_change_word.lower(),
               abs(fifth_change_percent),
               fourth_incr, fifth_ratio,
               ROUND168_FIFTH_BOOTSTRAP_INCREMENT
               / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
               ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
               ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
               100 * fifth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried5 / fifth_err,
               fourth_err + fourth_incr,
               100 * (fifth_err / (fourth_err + fourth_incr) - 1)))
    else:
        fifth_analysis["verdict"] = (
            "the fifth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The fifth increment (+%.4g) "
            "%s %.1f%% vs the fourth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the fifth total"
            % (fifth_err, fifth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               fifth_err / X4_MAX,
               fifth_incr,
               fifth_change_word.lower(),
               abs(fifth_change_percent),
               fourth_incr, fifth_ratio,
               100 * fifth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried5 / fifth_err))
    # ---- Sixth-bootstrap analysis. ----
    sixth_ratio = sixth_incr / fifth_incr
    sixth_grew = sixth_ratio > 1
    sixth_change_word = "GREW" if sixth_grew else "FELL"
    sixth_change_percent = 100 * (sixth_ratio - 1)
    sixth_analysis = {
        "sixth_bootstrap_x4_error": sixth_err,
        "sixth_bootstrap_x8_error": sixth_err8,
        "fifth_bootstrap_x4_error": fifth_err,
        "fifth_bootstrap_x8_error": fifth_err8,
        "sixth_bootstrap_added_error": sixth_incr,
        "fifth_bootstrap_added_error": fifth_incr,
        "sixth_increment_ratio_vs_fifth_increment":
            sixth_ratio,
        "sixth_increment_change_vs_fifth_increment": (
            "the sixth increment %s %.1f%% vs the fifth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (sixth_change_word,
               abs(sixth_change_percent),
               fifth_incr, sixth_incr, sixth_ratio)),
        "sixth_total_ratio_vs_fifth_total":
            sixth_err / fifth_err,
        "sixth_x8_ratio_vs_fifth_x8":
            sixth_err8 / fifth_err8,
        "carried_error_into_sixth_bootstrap": carried6,
        "carried_error_into_fifth_bootstrap": carried5,
        "carried_error_ratio_sixth_vs_fifth":
            carried6 / carried5,
        "carried_error_share_of_sixth_total":
            carried6 / sixth_err,
        "carried_error_share_of_fifth_total":
            carried5 / fifth_err,
        "sixth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "sixth_increment":
                sixth_incr,
            "sixth_increment_over_bootstrap2_own_noise":
                sixth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "sixth_increment_vs_delta26_sixth_increment": {
            "delta26_sixth_increment":
                ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
            "delta27_sixth_increment": sixth_incr,
            "ratio_delta27_over_delta26":
                sixth_incr / ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
            "delta26_sixth_increment_ratio_vs_its_fifth":
                ROUND169_SIXTH_BOOTSTRAP_INCREMENT
                / ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
            "delta26_sixth_total":
                ROUND169_SIXTH_BOOTSTRAP_X4,
            "delta27_sixth_total_over_delta26_sixth_total":
                sixth_err / ROUND169_SIXTH_BOOTSTRAP_X4,
            "delta26_sixth_x8":
                ROUND169_SIXTH_BOOTSTRAP_X8,
            "delta27_sixth_x8_over_delta26_sixth_x8":
                sixth_err8 / ROUND169_SIXTH_BOOTSTRAP_X8,
            "delta26_sixth_increment_over_its_own_noise":
                ROUND169_SIXTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "fifth_pace_projection_of_sixth_total": {
            "projected_sixth_total_at_fifth_pace":
                fifth_err + fifth_incr,
            "measured_sixth_total": sixth_err,
            "measured_over_projected":
                sixth_err / (fifth_err + fifth_incr),
            "projection_miss_percent":
                100 * (sixth_err / (fifth_err + fifth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - sixth_err,
        "meets_usable_bar_x4": sixth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": sixth_err / X4_MAX,
        "x8_error_over_signal_max": sixth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - sixth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - sixth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - sixth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            sixth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            sixth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the sixth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the sixth increment before a seventh "
            "bootstrap is trusted"),
    }
    if (sixth_err < USABLE
            and sixth_err <= SURVIVE_FRACTION * X4_MAX):
        sixth_analysis["verdict"] = (
            "the sixth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The sixth "
            "increment (+%.4g) %s %.1f%% vs the fifth "
            "(+%.4g, ratio %.3f), against the fifth "
            "increment having GREW 135.0%% vs the fourth "
            "at DELTA 2**27 and the DELTA 2**26 sixth "
            "increment running %.3fx its fifth "
            "(+%.4g -> +%.4g). The sixth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), still BELOW a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the sixth total, and the flat fifth-pace "
            "projection of the sixth total (%.4g) missed "
            "by %.1f%%"
            % (sixth_err, USABLE - sixth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - sixth_err,
               sixth_err / X4_MAX,
               sixth_err8, X8_MAX,
               sixth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - sixth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - sixth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               sixth_incr,
               sixth_change_word.lower(),
               abs(sixth_change_percent),
               fifth_incr, sixth_ratio,
               ROUND169_SIXTH_BOOTSTRAP_INCREMENT
               / ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
               ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
               ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
               100 * sixth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried6 / sixth_err,
               fifth_err + fifth_incr,
               100 * (sixth_err / (fifth_err + fifth_incr) - 1)))
    else:
        sixth_analysis["verdict"] = (
            "the sixth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The sixth increment (+%.4g) "
            "%s %.1f%% vs the fifth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the sixth total"
            % (sixth_err, sixth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               sixth_err / X4_MAX,
               sixth_incr,
               sixth_change_word.lower(),
               abs(sixth_change_percent),
               fifth_incr, sixth_ratio,
               100 * sixth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried6 / sixth_err))
    # ---- Seventh-bootstrap analysis. ----
    seventh_ratio = seventh_incr / sixth_incr
    seventh_grew = seventh_ratio > 1
    seventh_change_word = "GREW" if seventh_grew else "FELL"
    seventh_change_percent = 100 * (seventh_ratio - 1)
    seventh_analysis = {
        "seventh_bootstrap_x4_error": seventh_err,
        "seventh_bootstrap_x8_error": seventh_err8,
        "sixth_bootstrap_x4_error": sixth_err,
        "sixth_bootstrap_x8_error": sixth_err8,
        "seventh_bootstrap_added_error": seventh_incr,
        "sixth_bootstrap_added_error": sixth_incr,
        "seventh_increment_ratio_vs_sixth_increment":
            seventh_ratio,
        "seventh_increment_change_vs_sixth_increment": (
            "the seventh increment %s %.1f%% vs the sixth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (seventh_change_word,
               abs(seventh_change_percent),
               sixth_incr, seventh_incr, seventh_ratio)),
        "seventh_total_ratio_vs_sixth_total":
            seventh_err / sixth_err,
        "seventh_x8_ratio_vs_sixth_x8":
            seventh_err8 / sixth_err8,
        "carried_error_into_seventh_bootstrap": carried7,
        "carried_error_into_sixth_bootstrap": carried6,
        "carried_error_ratio_seventh_vs_sixth":
            carried7 / carried6,
        "carried_error_share_of_seventh_total":
            carried7 / seventh_err,
        "carried_error_share_of_sixth_total":
            carried6 / sixth_err,
        "seventh_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "seventh_increment":
                seventh_incr,
            "seventh_increment_over_bootstrap2_own_noise":
                seventh_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "seventh_increment_vs_delta26_seventh_increment": {
            "delta26_seventh_increment":
                ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
            "delta27_seventh_increment": seventh_incr,
            "ratio_delta27_over_delta26":
                seventh_incr / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
            "delta26_seventh_increment_ratio_vs_its_sixth":
                ROUND170_SEVENTH_BOOTSTRAP_INCREMENT
                / ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
            "delta26_seventh_total":
                ROUND170_SEVENTH_BOOTSTRAP_X4,
            "delta27_seventh_total_over_delta26_seventh_total":
                seventh_err / ROUND170_SEVENTH_BOOTSTRAP_X4,
            "delta26_seventh_x8":
                ROUND170_SEVENTH_BOOTSTRAP_X8,
            "delta27_seventh_x8_over_delta26_seventh_x8":
                seventh_err8 / ROUND170_SEVENTH_BOOTSTRAP_X8,
            "delta26_seventh_increment_over_its_own_noise":
                ROUND170_SEVENTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "sixth_pace_projection_of_seventh_total": {
            "projected_seventh_total_at_sixth_pace":
                sixth_err + sixth_incr,
            "measured_seventh_total": seventh_err,
            "measured_over_projected":
                seventh_err / (sixth_err + sixth_incr),
            "projection_miss_percent":
                100 * (seventh_err / (sixth_err + sixth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - seventh_err,
        "meets_usable_bar_x4": seventh_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": seventh_err / X4_MAX,
        "x8_error_over_signal_max": seventh_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - seventh_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - seventh_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - seventh_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            seventh_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            seventh_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the seventh increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the seventh increment before an eighth "
            "bootstrap is trusted"),
    }
    if (seventh_err < USABLE
            and seventh_err <= SURVIVE_FRACTION * X4_MAX):
        seventh_analysis["verdict"] = (
            "the seventh bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The seventh "
            "increment (+%.4g) %s %.1f%% vs the sixth "
            "(+%.4g, ratio %.3f), against the sixth "
            "increment having GREW 31.2%% vs the fifth "
            "at DELTA 2**27 and the DELTA 2**26 seventh "
            "increment running %.3fx its sixth "
            "(+%.4g -> +%.4g). The seventh increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), still BELOW a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the seventh total, and the flat sixth-pace "
            "projection of the seventh total (%.4g) missed "
            "by %.1f%%"
            % (seventh_err, USABLE - seventh_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - seventh_err,
               seventh_err / X4_MAX,
               seventh_err8, X8_MAX,
               seventh_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - seventh_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - seventh_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               seventh_incr,
               seventh_change_word.lower(),
               abs(seventh_change_percent),
               sixth_incr, seventh_ratio,
               ROUND170_SEVENTH_BOOTSTRAP_INCREMENT
               / ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
               ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
               ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
               100 * seventh_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried7 / seventh_err,
               sixth_err + sixth_incr,
               100 * (seventh_err / (sixth_err + sixth_incr) - 1)))
    else:
        seventh_analysis["verdict"] = (
            "the seventh bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The seventh increment (+%.4g) "
            "%s %.1f%% vs the sixth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the seventh total"
            % (seventh_err, seventh_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               seventh_err / X4_MAX,
               seventh_incr,
               seventh_change_word.lower(),
               abs(seventh_change_percent),
               sixth_incr, seventh_ratio,
               100 * seventh_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried7 / seventh_err))
    # ---- Eighth-bootstrap analysis. ----
    eighth_ratio = eighth_incr / seventh_incr
    eighth_grew = eighth_ratio > 1
    eighth_change_word = "GREW" if eighth_grew else "FELL"
    eighth_change_percent = 100 * (eighth_ratio - 1)
    eighth_analysis = {
        "eighth_bootstrap_x4_error": eighth_err,
        "eighth_bootstrap_x8_error": eighth_err8,
        "seventh_bootstrap_x4_error": seventh_err,
        "seventh_bootstrap_x8_error": seventh_err8,
        "eighth_bootstrap_added_error": eighth_incr,
        "seventh_bootstrap_added_error": seventh_incr,
        "eighth_increment_ratio_vs_seventh_increment":
            eighth_ratio,
        "eighth_increment_change_vs_seventh_increment": (
            "the eighth increment %s %.1f%% vs the seventh "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (eighth_change_word,
               abs(eighth_change_percent),
               seventh_incr, eighth_incr, eighth_ratio)),
        "eighth_total_ratio_vs_seventh_total":
            eighth_err / seventh_err,
        "eighth_x8_ratio_vs_seventh_x8":
            eighth_err8 / seventh_err8,
        "carried_error_into_eighth_bootstrap": carried8,
        "carried_error_into_seventh_bootstrap": carried7,
        "carried_error_ratio_eighth_vs_seventh":
            carried8 / carried7,
        "carried_error_share_of_eighth_total":
            carried8 / eighth_err,
        "carried_error_share_of_seventh_total":
            carried7 / seventh_err,
        "eighth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "eighth_increment":
                eighth_incr,
            "eighth_increment_over_bootstrap2_own_noise":
                eighth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "eighth_increment_vs_delta26_eighth_increment": {
            "delta26_eighth_increment":
                ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
            "delta27_eighth_increment": eighth_incr,
            "ratio_delta27_over_delta26":
                eighth_incr / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
            "delta26_eighth_increment_ratio_vs_its_seventh":
                ROUND171_EIGHTH_BOOTSTRAP_INCREMENT
                / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
            "delta26_eighth_total":
                ROUND171_EIGHTH_BOOTSTRAP_X4,
            "delta27_eighth_total_over_delta26_eighth_total":
                eighth_err / ROUND171_EIGHTH_BOOTSTRAP_X4,
            "delta26_eighth_x8":
                ROUND171_EIGHTH_BOOTSTRAP_X8,
            "delta27_eighth_x8_over_delta26_eighth_x8":
                eighth_err8 / ROUND171_EIGHTH_BOOTSTRAP_X8,
            "delta26_eighth_increment_over_its_own_noise":
                ROUND171_EIGHTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "seventh_pace_projection_of_eighth_total": {
            "projected_eighth_total_at_seventh_pace":
                seventh_err + seventh_incr,
            "measured_eighth_total": eighth_err,
            "measured_over_projected":
                eighth_err / (seventh_err + seventh_incr),
            "projection_miss_percent":
                100 * (eighth_err / (seventh_err + seventh_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - eighth_err,
        "meets_usable_bar_x4": eighth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": eighth_err / X4_MAX,
        "x8_error_over_signal_max": eighth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - eighth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - eighth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - eighth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            eighth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            eighth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the eighth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the eighth increment before a ninth "
            "bootstrap is trusted"),
    }
    # The eighth increment sits above bootstrap-2's own
    # fresh noise (1.171x), so the SURVIVES verdict must
    # not inherit the seventh verdict's "still BELOW"
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    eighth_own_noise_word = (
        "still BELOW" if eighth_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (eighth_err < USABLE
            and eighth_err <= SURVIVE_FRACTION * X4_MAX):
        eighth_analysis["verdict"] = (
            "the eighth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The eighth "
            "increment (+%.4g) %s %.1f%% vs the seventh "
            "(+%.4g, ratio %.3f), against the seventh "
            "increment having FELL 42.8%% vs the sixth "
            "at DELTA 2**27 and the DELTA 2**26 eighth "
            "increment running %.3fx its seventh "
            "(+%.4g -> +%.4g). The eighth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the eighth total, and the flat seventh-pace "
            "projection of the eighth total (%.4g) missed "
            "by %.1f%%"
            % (eighth_err, USABLE - eighth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - eighth_err,
               eighth_err / X4_MAX,
               eighth_err8, X8_MAX,
               eighth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - eighth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - eighth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               eighth_incr,
               eighth_change_word.lower(),
               abs(eighth_change_percent),
               seventh_incr, eighth_ratio,
               ROUND171_EIGHTH_BOOTSTRAP_INCREMENT
               / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
               ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
               ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
               100 * eighth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               eighth_own_noise_word,
               100 * carried8 / eighth_err,
               seventh_err + seventh_incr,
               100 * (eighth_err / (seventh_err + seventh_incr) - 1)))
    else:
        eighth_analysis["verdict"] = (
            "the eighth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The eighth increment (+%.4g) "
            "%s %.1f%% vs the seventh (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the eighth total"
            % (eighth_err, eighth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               eighth_err / X4_MAX,
               eighth_incr,
               eighth_change_word.lower(),
               abs(eighth_change_percent),
               seventh_incr, eighth_ratio,
               100 * eighth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried8 / eighth_err))
    # ---- Ninth-bootstrap analysis. ----
    ninth_ratio = ninth_incr / eighth_incr
    ninth_grew = ninth_ratio > 1
    ninth_change_word = "GREW" if ninth_grew else "FELL"
    ninth_change_percent = 100 * (ninth_ratio - 1)
    ninth_analysis = {
        "ninth_bootstrap_x4_error": ninth_err,
        "ninth_bootstrap_x8_error": ninth_err8,
        "eighth_bootstrap_x4_error": eighth_err,
        "eighth_bootstrap_x8_error": eighth_err8,
        "ninth_bootstrap_added_error": ninth_incr,
        "eighth_bootstrap_added_error": eighth_incr,
        "ninth_increment_ratio_vs_eighth_increment":
            ninth_ratio,
        "ninth_increment_change_vs_eighth_increment": (
            "the ninth increment %s %.1f%% vs the eighth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (ninth_change_word,
               abs(ninth_change_percent),
               eighth_incr, ninth_incr, ninth_ratio)),
        "ninth_total_ratio_vs_eighth_total":
            ninth_err / eighth_err,
        "ninth_x8_ratio_vs_eighth_x8":
            ninth_err8 / eighth_err8,
        "carried_error_into_ninth_bootstrap": carried9,
        "carried_error_into_eighth_bootstrap": carried8,
        "carried_error_ratio_ninth_vs_eighth":
            carried9 / carried8,
        "carried_error_share_of_ninth_total":
            carried9 / ninth_err,
        "carried_error_share_of_eighth_total":
            carried8 / eighth_err,
        "ninth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "ninth_increment":
                ninth_incr,
            "ninth_increment_over_bootstrap2_own_noise":
                ninth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "ninth_increment_vs_delta26_ninth_increment": {
            "delta26_ninth_increment":
                ROUND172_NINTH_BOOTSTRAP_INCREMENT,
            "delta27_ninth_increment": ninth_incr,
            "ratio_delta27_over_delta26":
                ninth_incr / ROUND172_NINTH_BOOTSTRAP_INCREMENT,
            "delta26_ninth_increment_ratio_vs_its_eighth":
                ROUND172_NINTH_BOOTSTRAP_INCREMENT
                / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
            "delta26_ninth_total":
                ROUND172_NINTH_BOOTSTRAP_X4,
            "delta27_ninth_total_over_delta26_ninth_total":
                ninth_err / ROUND172_NINTH_BOOTSTRAP_X4,
            "delta26_ninth_x8":
                ROUND172_NINTH_BOOTSTRAP_X8,
            "delta27_ninth_x8_over_delta26_ninth_x8":
                ninth_err8 / ROUND172_NINTH_BOOTSTRAP_X8,
            "delta26_ninth_increment_over_its_own_noise":
                ROUND172_NINTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "eighth_pace_projection_of_ninth_total": {
            "projected_ninth_total_at_eighth_pace":
                eighth_err + eighth_incr,
            "measured_ninth_total": ninth_err,
            "measured_over_projected":
                ninth_err / (eighth_err + eighth_incr),
            "projection_miss_percent":
                100 * (ninth_err / (eighth_err + eighth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - ninth_err,
        "meets_usable_bar_x4": ninth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": ninth_err / X4_MAX,
        "x8_error_over_signal_max": ninth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - ninth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - ninth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - ninth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            ninth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            ninth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the ninth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the ninth increment before a tenth "
            "bootstrap is trusted"),
    }
    # The ninth increment may sit above or below
    # bootstrap-2's own fresh noise, so the SURVIVES
    # verdict must not inherit the eighth verdict's
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    ninth_own_noise_word = (
        "still BELOW" if ninth_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (ninth_err < USABLE
            and ninth_err <= SURVIVE_FRACTION * X4_MAX):
        ninth_analysis["verdict"] = (
            "the ninth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The ninth "
            "increment (+%.4g) %s %.1f%% vs the eighth "
            "(+%.4g, ratio %.3f), against the eighth "
            "increment having GREW 123.3%% vs the seventh "
            "at DELTA 2**27 and the DELTA 2**26 ninth "
            "increment running %.3fx its eighth "
            "(+%.4g -> +%.4g). The ninth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the ninth total, and the flat eighth-pace "
            "projection of the ninth total (%.4g) missed "
            "by %.1f%%"
            % (ninth_err, USABLE - ninth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - ninth_err,
               ninth_err / X4_MAX,
               ninth_err8, X8_MAX,
               ninth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - ninth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - ninth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               ninth_incr,
               ninth_change_word.lower(),
               abs(ninth_change_percent),
               eighth_incr, ninth_ratio,
               ROUND172_NINTH_BOOTSTRAP_INCREMENT
               / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
               ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
               ROUND172_NINTH_BOOTSTRAP_INCREMENT,
               100 * ninth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ninth_own_noise_word,
               100 * carried9 / ninth_err,
               eighth_err + eighth_incr,
               100 * (ninth_err / (eighth_err + eighth_incr) - 1)))
    else:
        ninth_analysis["verdict"] = (
            "the ninth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The ninth increment (+%.4g) "
            "%s %.1f%% vs the eighth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the ninth total"
            % (ninth_err, ninth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               ninth_err / X4_MAX,
               ninth_incr,
               ninth_change_word.lower(),
               abs(ninth_change_percent),
               eighth_incr, ninth_ratio,
               100 * ninth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried9 / ninth_err))
    # ---- Tenth-bootstrap analysis. ----
    tenth_ratio = tenth_incr / ninth_incr
    tenth_grew = tenth_ratio > 1
    tenth_change_word = "GREW" if tenth_grew else "FELL"
    tenth_change_percent = 100 * (tenth_ratio - 1)
    tenth_analysis = {
        "tenth_bootstrap_x4_error": tenth_err,
        "tenth_bootstrap_x8_error": tenth_err8,
        "ninth_bootstrap_x4_error": ninth_err,
        "ninth_bootstrap_x8_error": ninth_err8,
        "tenth_bootstrap_added_error": tenth_incr,
        "ninth_bootstrap_added_error": ninth_incr,
        "tenth_increment_ratio_vs_ninth_increment":
            tenth_ratio,
        "tenth_increment_change_vs_ninth_increment": (
            "the tenth increment %s %.1f%% vs the ninth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (tenth_change_word,
               abs(tenth_change_percent),
               ninth_incr, tenth_incr, tenth_ratio)),
        "tenth_total_ratio_vs_ninth_total":
            tenth_err / ninth_err,
        "tenth_x8_ratio_vs_ninth_x8":
            tenth_err8 / ninth_err8,
        "carried_error_into_tenth_bootstrap": carried10,
        "carried_error_into_ninth_bootstrap": carried9,
        "carried_error_ratio_tenth_vs_ninth":
            carried10 / carried9,
        "carried_error_share_of_tenth_total":
            carried10 / tenth_err,
        "carried_error_share_of_ninth_total":
            carried9 / ninth_err,
        "tenth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "tenth_increment":
                tenth_incr,
            "tenth_increment_over_bootstrap2_own_noise":
                tenth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "tenth_increment_vs_delta26_tenth_increment": {
            "delta26_tenth_increment":
                ROUND173_TENTH_BOOTSTRAP_INCREMENT,
            "delta27_tenth_increment": tenth_incr,
            "ratio_delta27_over_delta26":
                tenth_incr / ROUND173_TENTH_BOOTSTRAP_INCREMENT,
            "delta26_tenth_increment_ratio_vs_its_ninth":
                ROUND173_TENTH_BOOTSTRAP_INCREMENT
                / ROUND172_NINTH_BOOTSTRAP_INCREMENT,
            "delta26_tenth_total":
                ROUND173_TENTH_BOOTSTRAP_X4,
            "delta27_tenth_total_over_delta26_tenth_total":
                tenth_err / ROUND173_TENTH_BOOTSTRAP_X4,
            "delta26_tenth_x8":
                ROUND173_TENTH_BOOTSTRAP_X8,
            "delta27_tenth_x8_over_delta26_tenth_x8":
                tenth_err8 / ROUND173_TENTH_BOOTSTRAP_X8,
            "delta26_tenth_increment_over_its_own_noise":
                ROUND173_TENTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "ninth_pace_projection_of_tenth_total": {
            "projected_tenth_total_at_ninth_pace":
                ninth_err + ninth_incr,
            "measured_tenth_total": tenth_err,
            "measured_over_projected":
                tenth_err / (ninth_err + ninth_incr),
            "projection_miss_percent":
                100 * (tenth_err / (ninth_err + ninth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - tenth_err,
        "meets_usable_bar_x4": tenth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": tenth_err / X4_MAX,
        "x8_error_over_signal_max": tenth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - tenth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - tenth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - tenth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            tenth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            tenth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the tenth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the tenth increment before an eleventh "
            "bootstrap is trusted"),
    }
    # The tenth increment may sit above or below
    # bootstrap-2's own fresh noise, so the SURVIVES
    # verdict must not inherit the ninth verdict's
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    tenth_own_noise_word = (
        "still BELOW" if tenth_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (tenth_err < USABLE
            and tenth_err <= SURVIVE_FRACTION * X4_MAX):
        tenth_analysis["verdict"] = (
            "the tenth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The tenth "
            "increment (+%.4g) %s %.1f%% vs the ninth "
            "(+%.4g, ratio %.3f), against the ninth "
            "increment having FELL 54.8%% vs the eighth "
            "at DELTA 2**27 and the DELTA 2**26 tenth "
            "increment running %.3fx its ninth "
            "(+%.4g -> +%.4g). The tenth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the tenth total, and the flat ninth-pace "
            "projection of the tenth total (%.4g) missed "
            "by %.1f%%"
            % (tenth_err, USABLE - tenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - tenth_err,
               tenth_err / X4_MAX,
               tenth_err8, X8_MAX,
               tenth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - tenth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - tenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               tenth_incr,
               tenth_change_word.lower(),
               abs(tenth_change_percent),
               ninth_incr, tenth_ratio,
               ROUND173_TENTH_BOOTSTRAP_INCREMENT
               / ROUND172_NINTH_BOOTSTRAP_INCREMENT,
               ROUND172_NINTH_BOOTSTRAP_INCREMENT,
               ROUND173_TENTH_BOOTSTRAP_INCREMENT,
               100 * tenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               tenth_own_noise_word,
               100 * carried10 / tenth_err,
               ninth_err + ninth_incr,
               100 * (tenth_err / (ninth_err + ninth_incr) - 1)))
    else:
        tenth_analysis["verdict"] = (
            "the tenth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The tenth increment (+%.4g) "
            "%s %.1f%% vs the ninth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the tenth total"
            % (tenth_err, tenth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               tenth_err / X4_MAX,
               tenth_incr,
               tenth_change_word.lower(),
               abs(tenth_change_percent),
               ninth_incr, tenth_ratio,
               100 * tenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried10 / tenth_err))
    # ---- Eleventh-bootstrap analysis. ----
    eleventh_ratio = eleventh_incr / tenth_incr
    eleventh_grew = eleventh_ratio > 1
    eleventh_change_word = "GREW" if eleventh_grew else "FELL"
    eleventh_change_percent = 100 * (eleventh_ratio - 1)
    eleventh_analysis = {
        "eleventh_bootstrap_x4_error": eleventh_err,
        "eleventh_bootstrap_x8_error": eleventh_err8,
        "tenth_bootstrap_x4_error": tenth_err,
        "tenth_bootstrap_x8_error": tenth_err8,
        "eleventh_bootstrap_added_error": eleventh_incr,
        "tenth_bootstrap_added_error": tenth_incr,
        "eleventh_increment_ratio_vs_tenth_increment":
            eleventh_ratio,
        "eleventh_increment_change_vs_tenth_increment": (
            "the eleventh increment %s %.1f%% vs the tenth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (eleventh_change_word,
               abs(eleventh_change_percent),
               tenth_incr, eleventh_incr, eleventh_ratio)),
        "eleventh_total_ratio_vs_tenth_total":
            eleventh_err / tenth_err,
        "eleventh_x8_ratio_vs_tenth_x8":
            eleventh_err8 / tenth_err8,
        "carried_error_into_eleventh_bootstrap": carried11,
        "carried_error_into_tenth_bootstrap": carried10,
        "carried_error_ratio_eleventh_vs_tenth":
            carried11 / carried10,
        "carried_error_share_of_eleventh_total":
            carried11 / eleventh_err,
        "carried_error_share_of_tenth_total":
            carried10 / tenth_err,
        "eleventh_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "eleventh_increment":
                eleventh_incr,
            "eleventh_increment_over_bootstrap2_own_noise":
                eleventh_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "eleventh_increment_vs_delta26_eleventh_increment": {
            "delta26_eleventh_increment":
                ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
            "delta27_eleventh_increment": eleventh_incr,
            "ratio_delta27_over_delta26":
                eleventh_incr / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
            "delta26_eleventh_increment_ratio_vs_its_tenth":
                ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT
                / ROUND173_TENTH_BOOTSTRAP_INCREMENT,
            "delta26_eleventh_total":
                ROUND174_ELEVENTH_BOOTSTRAP_X4,
            "delta27_eleventh_total_over_delta26_eleventh_total":
                eleventh_err / ROUND174_ELEVENTH_BOOTSTRAP_X4,
            "delta26_eleventh_x8":
                ROUND174_ELEVENTH_BOOTSTRAP_X8,
            "delta27_eleventh_x8_over_delta26_eleventh_x8":
                eleventh_err8 / ROUND174_ELEVENTH_BOOTSTRAP_X8,
            "delta26_eleventh_increment_over_its_own_noise":
                ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "tenth_pace_projection_of_eleventh_total": {
            "projected_eleventh_total_at_tenth_pace":
                tenth_err + tenth_incr,
            "measured_eleventh_total": eleventh_err,
            "measured_over_projected":
                eleventh_err / (tenth_err + tenth_incr),
            "projection_miss_percent":
                100 * (eleventh_err / (tenth_err + tenth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - eleventh_err,
        "meets_usable_bar_x4": eleventh_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": eleventh_err / X4_MAX,
        "x8_error_over_signal_max": eleventh_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - eleventh_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - eleventh_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - eleventh_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            eleventh_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            eleventh_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the eleventh increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the eleventh increment before a twelfth "
            "bootstrap is trusted, and the eleventh total "
            "itself is a single-seed probe whose settled "
            "interpretation awaits the tenth-increment "
            "spread on seeds 152-154, run in parallel"),
    }
    # The eleventh increment may sit above or below
    # bootstrap-2's own fresh noise, so the SURVIVES
    # verdict must not inherit the tenth verdict's
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    eleventh_own_noise_word = (
        "still BELOW" if eleventh_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (eleventh_err < USABLE
            and eleventh_err <= SURVIVE_FRACTION * X4_MAX):
        eleventh_analysis["verdict"] = (
            "the eleventh bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The eleventh "
            "increment (+%.4g) %s %.1f%% vs the tenth "
            "(+%.4g, ratio %.3f), against the tenth "
            "increment having GREW 89.7%% vs the ninth "
            "at DELTA 2**27 and the DELTA 2**26 eleventh "
            "increment running %.3fx its tenth "
            "(+%.4g -> +%.4g). The eleventh increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the eleventh total, and the flat tenth-pace "
            "projection of the eleventh total (%.4g) missed "
            "by %.1f%%"
            % (eleventh_err, USABLE - eleventh_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - eleventh_err,
               eleventh_err / X4_MAX,
               eleventh_err8, X8_MAX,
               eleventh_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - eleventh_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - eleventh_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               eleventh_incr,
               eleventh_change_word.lower(),
               abs(eleventh_change_percent),
               tenth_incr, eleventh_ratio,
               ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT
               / ROUND173_TENTH_BOOTSTRAP_INCREMENT,
               ROUND173_TENTH_BOOTSTRAP_INCREMENT,
               ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
               100 * eleventh_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               eleventh_own_noise_word,
               100 * carried11 / eleventh_err,
               tenth_err + tenth_incr,
               100 * (eleventh_err / (tenth_err + tenth_incr) - 1)))
    else:
        eleventh_analysis["verdict"] = (
            "the eleventh bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The eleventh increment (+%.4g) "
            "%s %.1f%% vs the tenth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the eleventh total"
            % (eleventh_err, eleventh_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               eleventh_err / X4_MAX,
               eleventh_incr,
               eleventh_change_word.lower(),
               abs(eleventh_change_percent),
               tenth_incr, eleventh_ratio,
               100 * eleventh_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried11 / eleventh_err))
    # ---- Twelfth-bootstrap analysis. ----
    twelfth_ratio = twelfth_incr / eleventh_incr
    twelfth_grew = twelfth_ratio > 1
    twelfth_change_word = "GREW" if twelfth_grew else "FELL"
    twelfth_change_percent = 100 * (twelfth_ratio - 1)
    twelfth_analysis = {
        "twelfth_bootstrap_x4_error": twelfth_err,
        "twelfth_bootstrap_x8_error": twelfth_err8,
        "eleventh_bootstrap_x4_error": eleventh_err,
        "eleventh_bootstrap_x8_error": eleventh_err8,
        "twelfth_bootstrap_added_error": twelfth_incr,
        "eleventh_bootstrap_added_error": eleventh_incr,
        "twelfth_increment_ratio_vs_eleventh_increment":
            twelfth_ratio,
        "twelfth_increment_change_vs_eleventh_increment": (
            "the twelfth increment %s %.1f%% vs the eleventh "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (twelfth_change_word,
               abs(twelfth_change_percent),
               eleventh_incr, twelfth_incr, twelfth_ratio)),
        "twelfth_total_ratio_vs_eleventh_total":
            twelfth_err / eleventh_err,
        "twelfth_x8_ratio_vs_eleventh_x8":
            twelfth_err8 / eleventh_err8,
        "carried_error_into_twelfth_bootstrap": carried12,
        "carried_error_into_eleventh_bootstrap": carried11,
        "carried_error_ratio_twelfth_vs_eleventh":
            carried12 / carried11,
        "carried_error_share_of_twelfth_total":
            carried12 / twelfth_err,
        "carried_error_share_of_eleventh_total":
            carried11 / eleventh_err,
        "twelfth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "twelfth_increment":
                twelfth_incr,
            "twelfth_increment_over_bootstrap2_own_noise":
                twelfth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "twelfth_increment_vs_delta26_twelfth_increment": {
            "delta26_twelfth_increment":
                ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
            "delta27_twelfth_increment": twelfth_incr,
            "ratio_delta27_over_delta26":
                twelfth_incr / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
            "delta26_twelfth_increment_ratio_vs_its_eleventh":
                ROUND175_TWELFTH_BOOTSTRAP_INCREMENT
                / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
            "delta26_twelfth_total":
                ROUND175_TWELFTH_BOOTSTRAP_X4,
            "delta27_twelfth_total_over_delta26_twelfth_total":
                twelfth_err / ROUND175_TWELFTH_BOOTSTRAP_X4,
            "delta26_twelfth_x8":
                ROUND175_TWELFTH_BOOTSTRAP_X8,
            "delta27_twelfth_x8_over_delta26_twelfth_x8":
                twelfth_err8 / ROUND175_TWELFTH_BOOTSTRAP_X8,
            "delta26_twelfth_increment_over_its_own_noise":
                ROUND175_TWELFTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "eleventh_pace_projection_of_twelfth_total": {
            "projected_twelfth_total_at_eleventh_pace":
                eleventh_err + eleventh_incr,
            "measured_twelfth_total": twelfth_err,
            "measured_over_projected":
                twelfth_err / (eleventh_err + eleventh_incr),
            "projection_miss_percent":
                100 * (twelfth_err / (eleventh_err + eleventh_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - twelfth_err,
        "meets_usable_bar_x4": twelfth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": twelfth_err / X4_MAX,
        "x8_error_over_signal_max": twelfth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - twelfth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - twelfth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - twelfth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            twelfth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            twelfth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the twelfth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the twelfth increment before a thirteenth "
            "bootstrap is trusted, and the twelfth total "
            "itself is a single-seed probe whose settled "
            "interpretation awaits the eleventh-increment "
            "spread on seeds 152-154, run in parallel"),
    }
    # The twelfth increment may sit above or below
    # bootstrap-2's own fresh noise, so the SURVIVES
    # verdict must not inherit the eleventh verdict's
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    twelfth_own_noise_word = (
        "still BELOW" if twelfth_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (twelfth_err < USABLE
            and twelfth_err <= SURVIVE_FRACTION * X4_MAX):
        twelfth_analysis["verdict"] = (
            "the twelfth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The twelfth "
            "increment (+%.4g) %s %.1f%% vs the eleventh "
            "(+%.4g, ratio %.3f), against the eleventh "
            "increment having FELL 52.9%% vs the tenth "
            "at DELTA 2**27 and the DELTA 2**26 twelfth "
            "increment running %.3fx its eleventh "
            "(+%.4g -> +%.4g). The twelfth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the twelfth total, and the flat eleventh-pace "
            "projection of the twelfth total (%.4g) missed "
            "by %.1f%%"
            % (twelfth_err, USABLE - twelfth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - twelfth_err,
               twelfth_err / X4_MAX,
               twelfth_err8, X8_MAX,
               twelfth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - twelfth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - twelfth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               twelfth_incr,
               twelfth_change_word.lower(),
               abs(twelfth_change_percent),
               eleventh_incr, twelfth_ratio,
               ROUND175_TWELFTH_BOOTSTRAP_INCREMENT
               / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
               ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
               ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
               100 * twelfth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               twelfth_own_noise_word,
               100 * carried12 / twelfth_err,
               eleventh_err + eleventh_incr,
               100 * (twelfth_err / (eleventh_err + eleventh_incr) - 1)))
    else:
        twelfth_analysis["verdict"] = (
            "the twelfth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The twelfth increment (+%.4g) "
            "%s %.1f%% vs the eleventh (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the twelfth total"
            % (twelfth_err, twelfth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               twelfth_err / X4_MAX,
               twelfth_incr,
               twelfth_change_word.lower(),
               abs(twelfth_change_percent),
               eleventh_incr, twelfth_ratio,
               100 * twelfth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried12 / twelfth_err))
    # ---- Thirteenth-bootstrap analysis. ----
    thirteenth_ratio = thirteenth_incr / twelfth_incr
    thirteenth_grew = thirteenth_ratio > 1
    thirteenth_change_word = "GREW" if thirteenth_grew else "FELL"
    thirteenth_change_percent = 100 * (thirteenth_ratio - 1)
    thirteenth_analysis = {
        "thirteenth_bootstrap_x4_error": thirteenth_err,
        "thirteenth_bootstrap_x8_error": thirteenth_err8,
        "twelfth_bootstrap_x4_error": twelfth_err,
        "twelfth_bootstrap_x8_error": twelfth_err8,
        "thirteenth_bootstrap_added_error": thirteenth_incr,
        "twelfth_bootstrap_added_error": twelfth_incr,
        "thirteenth_increment_ratio_vs_twelfth_increment":
            thirteenth_ratio,
        "thirteenth_increment_change_vs_twelfth_increment": (
            "the thirteenth increment %s %.1f%% vs the twelfth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (thirteenth_change_word,
               abs(thirteenth_change_percent),
               twelfth_incr, thirteenth_incr, thirteenth_ratio)),
        "thirteenth_total_ratio_vs_twelfth_total":
            thirteenth_err / twelfth_err,
        "thirteenth_x8_ratio_vs_twelfth_x8":
            thirteenth_err8 / twelfth_err8,
        "carried_error_into_thirteenth_bootstrap": carried13,
        "carried_error_into_twelfth_bootstrap": carried12,
        "carried_error_ratio_thirteenth_vs_twelfth":
            carried13 / carried12,
        "carried_error_share_of_thirteenth_total":
            carried13 / thirteenth_err,
        "carried_error_share_of_twelfth_total":
            carried12 / twelfth_err,
        "thirteenth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round183":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
            "thirteenth_increment":
                thirteenth_incr,
            "thirteenth_increment_over_bootstrap2_own_noise":
                thirteenth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "thirteenth_increment_vs_delta26_thirteenth_increment": {
            "delta26_thirteenth_increment":
                ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
            "delta27_thirteenth_increment": thirteenth_incr,
            "ratio_delta27_over_delta26":
                thirteenth_incr / ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
            "delta26_thirteenth_increment_ratio_vs_its_twelfth":
                ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
                / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
            "delta26_thirteenth_total":
                ROUND176_THIRTEENTH_BOOTSTRAP_X4,
            "delta27_thirteenth_total_over_delta26_thirteenth_total":
                thirteenth_err / ROUND176_THIRTEENTH_BOOTSTRAP_X4,
            "delta26_thirteenth_x8":
                ROUND176_THIRTEENTH_BOOTSTRAP_X8,
            "delta27_thirteenth_x8_over_delta26_thirteenth_x8":
                thirteenth_err8 / ROUND176_THIRTEENTH_BOOTSTRAP_X8,
            "delta26_thirteenth_increment_over_its_own_noise":
                ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
                / ROUND166_BOOTSTRAP2_OWN_NOISE,
        },
        "twelfth_pace_projection_of_thirteenth_total": {
            "projected_thirteenth_total_at_twelfth_pace":
                twelfth_err + twelfth_incr,
            "measured_thirteenth_total": thirteenth_err,
            "measured_over_projected":
                thirteenth_err / (twelfth_err + twelfth_incr),
            "projection_miss_percent":
                100 * (thirteenth_err / (twelfth_err + twelfth_incr) - 1),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - thirteenth_err,
        "meets_usable_bar_x4": thirteenth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": thirteenth_err / X4_MAX,
        "x8_error_over_signal_max": thirteenth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - thirteenth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - thirteenth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            thirteenth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            thirteenth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "caveat": (
            "one seed (151): the thirteenth increment is a "
            "single-seed measurement, and the 2**24 stall "
            "and the 2**26 overshoot show one seed can "
            "move an increment ratio by ~40%, so the "
            "multi-seed spread is the check that settles "
            "the thirteenth increment before a fourteenth "
            "bootstrap is trusted, and the thirteenth total "
            "itself is a single-seed probe whose settled "
            "interpretation awaits a spread of the thirteenth "
            "increment on further seeds (the twelfth was "
            "settled by the multi-seed spread in this round)"),
    }
    # The thirteenth increment may sit above or below
    # bootstrap-2's own fresh noise, so the SURVIVES
    # verdict must not inherit the twelfth verdict's
    # wording: the word is computed from the measured
    # ratio, not hardcoded.
    thirteenth_own_noise_word = (
        "still BELOW" if thirteenth_incr
        <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else "now ABOVE")
    if (thirteenth_err < USABLE
            and thirteenth_err <= SURVIVE_FRACTION * X4_MAX):
        thirteenth_analysis["verdict"] = (
            "the thirteenth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). The thirteenth "
            "increment (+%.4g) %s %.1f%% vs the twelfth "
            "(+%.4g, ratio %.3f), against the twelfth "
            "increment having GREW 154.3%% vs the eleventh "
            "at DELTA 2**27 and the DELTA 2**26 thirteenth "
            "increment running %.3fx its twelfth "
            "(+%.4g -> +%.4g). The thirteenth increment is "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), %s a fresh bootstrap's own "
            "noise. The carried error is now %.1f%% of "
            "the thirteenth total, and the flat twelfth-pace "
            "projection of the thirteenth total (%.4g) missed "
            "by %.1f%%"
            % (thirteenth_err, USABLE - thirteenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - thirteenth_err,
               thirteenth_err / X4_MAX,
               thirteenth_err8, X8_MAX,
               thirteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - thirteenth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               thirteenth_incr,
               thirteenth_change_word.lower(),
               abs(thirteenth_change_percent),
               twelfth_incr, thirteenth_ratio,
               ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
               / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
               ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
               ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
               100 * thirteenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               thirteenth_own_noise_word,
               100 * carried13 / thirteenth_err,
               twelfth_err + twelfth_incr,
               100 * (thirteenth_err / (twelfth_err + twelfth_incr) - 1)))
    else:
        thirteenth_analysis["verdict"] = (
            "the thirteenth bootstrap FAILS the 0.01 usable "
            "bar on x^4: total %.4g exceeds it by %.4g "
            "(relative bar <= %.4g, ratio %.4f of the "
            "signal max). The thirteenth increment (+%.4g) "
            "%s %.1f%% vs the twelfth (+%.4g, ratio %.3f), "
            "and it is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g). The carried error is %.1f%% "
            "of the thirteenth total"
            % (thirteenth_err, thirteenth_err - USABLE,
               SURVIVE_FRACTION * X4_MAX,
               thirteenth_err / X4_MAX,
               thirteenth_incr,
               thirteenth_change_word.lower(),
               abs(thirteenth_change_percent),
               twelfth_incr, thirteenth_ratio,
               100 * thirteenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               100 * carried13 / thirteenth_err))
    # ---- Budget implication: how many more refreshes
    # to the 0.01 usable bar at the measured DELTA 2**27
    # thirteenth-bootstrap pace, against the twelfth-bootstrap
    # pace Round 193 reported and the eleventh-bootstrap
    # pace Round 192 reported. The estimator is linear:
    # the headroom past the thirteenth bootstrap divided by
    # the measured thirteenth increment. At DELTA 2**26 the
    # same estimator said 16.2 refreshes and the actual
    # crossing came at the 16th refresh after the
    # second (the eighteenth bootstrap on seed 152),
    # so the estimator is calibrated on the one run
    # that exists - but increments grow along a chain
    # (at DELTA 2**26 the seventeenth increment ran
    # 1.67x the second), so the linear number is an
    # optimistic upper bound and the true crossing
    # comes earlier.
    headroom_13 = USABLE - thirteenth_err
    refreshes_13 = headroom_13 / thirteenth_incr
    headroom_12 = USABLE - twelfth_err
    refreshes_12 = headroom_12 / twelfth_incr
    headroom_11 = USABLE - eleventh_err
    refreshes_11 = headroom_11 / eleventh_incr
    crossing13_ordinal = _ordinal(int(round(13 + refreshes_13)))
    budget = {
        "usable_bar": USABLE,
        "delta_2_27_thirteenth_bootstrap_total": thirteenth_err,
        "delta_2_27_headroom_to_bar": headroom_13,
        "delta_2_27_thirteenth_increment": thirteenth_incr,
        "delta_2_27_refreshes_remaining_at_thirteenth_pace":
            refreshes_13,
        "delta_2_27_projected_crossing_bootstrap":
            13 + refreshes_13,
        "delta_2_27_projected_crossing_bootstrap_ordinal":
            crossing13_ordinal,
        "delta_2_27_twelfth_bootstrap_total": twelfth_err,
        "delta_2_27_headroom_at_twelfth_bootstrap":
            headroom_12,
        "delta_2_27_twelfth_increment": twelfth_incr,
        "delta_2_27_refreshes_remaining_at_twelfth_pace":
            refreshes_12,
        "delta_2_27_round193_refreshes_at_twelfth_pace":
            ROUND193_REFRESHES_AT_TWELFTH_PACE,
        "delta_2_27_round193_projected_crossing_bootstrap":
            ROUND193_PROJECTED_CROSSING_BOOTSTRAP,
        "delta_2_27_eleventh_bootstrap_total": eleventh_err,
        "delta_2_27_headroom_at_eleventh_bootstrap":
            headroom_11,
        "delta_2_27_eleventh_increment": eleventh_incr,
        "delta_2_27_refreshes_remaining_at_eleventh_pace":
            refreshes_11,
        "delta_2_27_round192_refreshes_at_eleventh_pace":
            ROUND192_REFRESHES_AT_ELEVENTH_PACE,
        "delta_2_27_round192_projected_crossing_bootstrap":
            ROUND192_PROJECTED_CROSSING_BOOTSTRAP,
        "delta_2_27_refreshes_change_vs_twelfth_pace":
            refreshes_13 - refreshes_12,
        "delta_2_27_crossing_moved_by_bootstrap":
            (13 + refreshes_13)
            - ROUND193_PROJECTED_CROSSING_BOOTSTRAP,
        "delta_2_26_actual_crossing_bootstrap_seed152":
            ROUND182_CROSSING_BOOTSTRAP_SEED152,
        "delta_2_26_actual_crossing_x4_seed152":
            ROUND182_CROSSING_X4_SEED152,
        "delta_2_26_actual_crossing_bootstrap_seed151":
            ROUND183_CROSSING_BOOTSTRAP_SEED151,
        "delta_2_26_actual_crossing_x4_seed151":
            ROUND183_CROSSING_X4_SEED151,
        "delta_2_26_actual_refreshes_after_second_seed152":
            ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
        "delta_2_27_vs_delta_2_26_refreshes_ratio":
            refreshes_13 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
        "runway_holds_at_twelfth_pace":
            refreshes_13 >= refreshes_12,
        "caveat": (
            "one seed (151), one input, and a linear "
            "pace: the 2**24 stall and the 2**26 "
            "overshoot show one seed can move an "
            "increment ratio by ~40%%, and the chained "
            "increments at DELTA 2**26 grew past the "
            "second-bootstrap pace by the seventeenth "
            "bootstrap. The %.1f-refresh figure is the "
            "runway at the thirteenth-bootstrap pace, not a "
            "crossing prediction - the chained run itself "
            "is the check that settles it, and the "
            "thirteenth total itself is a single-seed probe "
            "whose settled interpretation awaits a spread "
            "of the later increments"
            % refreshes_13),
    }
    if refreshes_13 >= refreshes_12:
        budget["verdict"] = (
            "YES, at the twelfth-bootstrap pace and better: at "
            "the measured thirteenth-bootstrap pace the 0.01 "
            "bar sits %.1f refreshes past the thirteenth "
            "bootstrap (headroom %.4g over a +%.4g "
            "increment), against %.1f refreshes at the "
            "twelfth-bootstrap pace - the runway GREW by "
            "%.1f refreshes (%.1f%%) once the thirteenth "
            "increment was measured, and the crossing "
            "moved later from near the 36th bootstrap "
            "to near the %s. The higher DELTA still "
            "buys refreshes: %.1f at the thirteenth pace is "
            "still %.2fx the DELTA 2**26 actual run "
            "(%d refreshes after the second on seed 152, "
            "crossing at the %dth bootstrap, x4 %.4g; "
            "%dth on seed 151, x4 %.4g), and the thirteenth "
            "total (%.4g) is %.3fx the DELTA 2**26 thirteenth "
            "total (%.4g). But the number is an "
            "optimistic upper bound: increments grow along "
            "a chain, at DELTA 2**26 the seventeenth "
            "increment ran 1.67x the second, so the true "
            "DELTA 2**27 crossing comes earlier than the "
            "%s - the thirteenth probe says the higher "
            "DELTA buys far more headroom than the twelfth "
            "pace suggested, but one seed can move an "
            "increment ratio by ~40%%, so it does not say "
            "the run reaches %.0f refreshes"
            % (refreshes_13, headroom_13, thirteenth_incr,
               refreshes_12,
               refreshes_13 - refreshes_12,
               100 * (refreshes_13 - refreshes_12) / refreshes_12,
               crossing13_ordinal,
               refreshes_13,
               refreshes_13 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
               ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
               ROUND182_CROSSING_BOOTSTRAP_SEED152,
               ROUND182_CROSSING_X4_SEED152,
               ROUND183_CROSSING_BOOTSTRAP_SEED151,
               ROUND183_CROSSING_X4_SEED151,
               thirteenth_err,
               thirteenth_err / ROUND176_THIRTEENTH_BOOTSTRAP_X4,
               ROUND176_THIRTEENTH_BOOTSTRAP_X4,
               crossing13_ordinal,
               refreshes_13))
    else:
        budget["verdict"] = (
            "NO, not at the twelfth-bootstrap pace: at "
            "the measured thirteenth-bootstrap pace the 0.01 "
            "bar sits %.1f refreshes past the thirteenth "
            "bootstrap (headroom %.4g over a +%.4g "
            "increment), against %.1f refreshes at the "
            "twelfth-bootstrap pace - the runway SHRANK "
            "by %.1f refreshes (%.1f%%) once the thirteenth "
            "increment was measured, and the crossing "
            "moved earlier from near the 36th bootstrap "
            "to near the %s. The higher DELTA still "
            "buys refreshes: %.1f at the thirteenth pace is "
            "still %.2fx the DELTA 2**26 actual run "
            "(%d refreshes after the second on seed 152, "
            "crossing at the %dth bootstrap, x4 %.4g; "
            "%dth on seed 151, x4 %.4g), and the thirteenth "
            "total (%.4g) is %.3fx the DELTA 2**26 thirteenth "
            "total (%.4g). But the number is an "
            "optimistic upper bound twice over: "
            "increments grow along a chain, at DELTA "
            "2**26 the seventeenth increment ran 1.67x "
            "the second, and the thirteenth increment here "
            "already %s %.1f%% vs the twelfth, so the "
            "true DELTA 2**27 crossing comes earlier "
            "than the %s - the probe says the "
            "higher DELTA still buys headroom over the "
            "DELTA 2**26 run, it does not say the run "
            "reaches %.0f refreshes"
            % (refreshes_13, headroom_13, thirteenth_incr,
               refreshes_12,
               refreshes_12 - refreshes_13,
               100 * (refreshes_12 - refreshes_13) / refreshes_12,
               crossing13_ordinal,
               refreshes_13,
               refreshes_13 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
               ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
               ROUND182_CROSSING_BOOTSTRAP_SEED152,
               ROUND182_CROSSING_X4_SEED152,
               ROUND183_CROSSING_BOOTSTRAP_SEED151,
               ROUND183_CROSSING_X4_SEED151,
               thirteenth_err,
               thirteenth_err / ROUND176_THIRTEENTH_BOOTSTRAP_X4,
               ROUND176_THIRTEENTH_BOOTSTRAP_X4,
               thirteenth_change_word.lower(),
               abs(thirteenth_change_percent),
               crossing13_ordinal,
               refreshes_13))
    # The chained-increment series so far at DELTA
    # 2**27: the second, third and fourth bootstraps'
    # increments, against the DELTA 2**26 series.
    chained_series = {
        "second_bootstrap_increment_delta_2_27": second_incr,
        "third_bootstrap_increment_delta_2_27": third_incr,
        "fourth_bootstrap_increment_delta_2_27": fourth_incr,
        "fifth_bootstrap_increment_delta_2_27": fifth_incr,
        "sixth_bootstrap_increment_delta_2_27": sixth_incr,
        "seventh_bootstrap_increment_delta_2_27": seventh_incr,
        "eighth_bootstrap_increment_delta_2_27": eighth_incr,
        "ninth_bootstrap_increment_delta_2_27": ninth_incr,
        "tenth_bootstrap_increment_delta_2_27": tenth_incr,
        "eleventh_bootstrap_increment_delta_2_27": eleventh_incr,
        "twelfth_bootstrap_increment_delta_2_27": twelfth_incr,
        "thirteenth_bootstrap_increment_delta_2_27": thirteenth_incr,
        "fourth_increment_ratio_vs_third_delta_2_27":
            fourth_incr / third_incr,
        "fifth_increment_ratio_vs_fourth_delta_2_27":
            fifth_incr / fourth_incr,
        "sixth_increment_ratio_vs_fifth_delta_2_27":
            sixth_incr / fifth_incr,
        "seventh_increment_ratio_vs_sixth_delta_2_27":
            seventh_incr / sixth_incr,
        "eighth_increment_ratio_vs_seventh_delta_2_27":
            eighth_incr / seventh_incr,
        "ninth_increment_ratio_vs_eighth_delta_2_27":
            ninth_incr / eighth_incr,
        "tenth_increment_ratio_vs_ninth_delta_2_27":
            tenth_incr / ninth_incr,
        "eleventh_increment_ratio_vs_tenth_delta_2_27":
            eleventh_incr / tenth_incr,
        "twelfth_increment_ratio_vs_eleventh_delta_2_27":
            twelfth_incr / eleventh_incr,
        "thirteenth_increment_ratio_vs_twelfth_delta_2_27":
            thirteenth_incr / twelfth_incr,
        "third_increment_ratio_vs_second_delta_2_27":
            third_incr / second_incr,
        "second_bootstrap_increment_delta_2_26":
            ROUND166_SECOND_BOOTSTRAP_INCREMENT,
        "third_bootstrap_increment_delta_2_26":
            ROUND166_THIRD_BOOTSTRAP_INCREMENT,
        "fourth_bootstrap_increment_delta_2_26":
            ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
        "fifth_bootstrap_increment_delta_2_26":
            ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
        "sixth_bootstrap_increment_delta_2_26":
            ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
        "seventh_bootstrap_increment_delta_2_26":
            ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
        "eighth_bootstrap_increment_delta_2_26":
            ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
        "ninth_bootstrap_increment_delta_2_26":
            ROUND172_NINTH_BOOTSTRAP_INCREMENT,
        "tenth_bootstrap_increment_delta_2_26":
            ROUND173_TENTH_BOOTSTRAP_INCREMENT,
        "eleventh_bootstrap_increment_delta_2_26":
            ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
        "fourth_increment_ratio_vs_third_delta_2_26":
            ROUND167_FOURTH_BOOTSTRAP_INCREMENT
            / ROUND166_THIRD_BOOTSTRAP_INCREMENT,
        "fifth_increment_ratio_vs_fourth_delta_2_26":
            ROUND168_FIFTH_BOOTSTRAP_INCREMENT
            / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
        "sixth_increment_ratio_vs_fifth_delta_2_26":
            ROUND169_SIXTH_BOOTSTRAP_INCREMENT
            / ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
        "seventh_increment_ratio_vs_sixth_delta_2_26":
            ROUND170_SEVENTH_BOOTSTRAP_INCREMENT
            / ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
        "eighth_increment_ratio_vs_seventh_delta_2_26":
            ROUND171_EIGHTH_BOOTSTRAP_INCREMENT
            / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
        "ninth_increment_ratio_vs_eighth_delta_2_26":
            ROUND172_NINTH_BOOTSTRAP_INCREMENT
            / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
        "tenth_increment_ratio_vs_ninth_delta_2_26":
            ROUND173_TENTH_BOOTSTRAP_INCREMENT
            / ROUND172_NINTH_BOOTSTRAP_INCREMENT,
        "eleventh_increment_ratio_vs_tenth_delta_2_26":
            ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT
            / ROUND173_TENTH_BOOTSTRAP_INCREMENT,
        "twelfth_increment_ratio_vs_eleventh_delta_2_26":
            ROUND175_TWELFTH_BOOTSTRAP_INCREMENT
            / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
        "thirteenth_increment_ratio_vs_twelfth_delta_2_26":
            ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
            / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
        "third_increment_ratio_vs_second_delta_2_26":
            ROUND166_THIRD_BOOTSTRAP_INCREMENT
            / ROUND166_SECOND_BOOTSTRAP_INCREMENT,
        "fourth_increment_ratio_delta_2_27_over_delta_2_26":
            fourth_incr / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
        "fourth_total_ratio_delta_2_27_over_delta_2_26":
            fourth_err / ROUND167_FOURTH_BOOTSTRAP_X4,
        "fifth_increment_ratio_delta_2_27_over_delta_2_26":
            fifth_incr / ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
        "fifth_total_ratio_delta_2_27_over_delta_2_26":
            fifth_err / ROUND168_FIFTH_BOOTSTRAP_X4,
        "sixth_increment_ratio_delta_2_27_over_delta_2_26":
            sixth_incr / ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
        "sixth_total_ratio_delta_2_27_over_delta_2_26":
            sixth_err / ROUND169_SIXTH_BOOTSTRAP_X4,
        "seventh_increment_ratio_delta_2_27_over_delta_2_26":
            seventh_incr / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
        "seventh_total_ratio_delta_2_27_over_delta_2_26":
            seventh_err / ROUND170_SEVENTH_BOOTSTRAP_X4,
        "eighth_increment_ratio_delta_2_27_over_delta_2_26":
            eighth_incr / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
        "eighth_total_ratio_delta_2_27_over_delta_2_26":
            eighth_err / ROUND171_EIGHTH_BOOTSTRAP_X4,
        "ninth_increment_ratio_delta_2_27_over_delta_2_26":
            ninth_incr / ROUND172_NINTH_BOOTSTRAP_INCREMENT,
        "ninth_total_ratio_delta_2_27_over_delta_2_26":
            ninth_err / ROUND172_NINTH_BOOTSTRAP_X4,
        "tenth_increment_ratio_delta_2_27_over_delta_2_26":
            tenth_incr / ROUND173_TENTH_BOOTSTRAP_INCREMENT,
        "tenth_total_ratio_delta_2_27_over_delta_2_26":
            tenth_err / ROUND173_TENTH_BOOTSTRAP_X4,
        "eleventh_increment_ratio_delta_2_27_over_delta_2_26":
            eleventh_incr / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
        "eleventh_total_ratio_delta_2_27_over_delta_2_26":
            eleventh_err / ROUND174_ELEVENTH_BOOTSTRAP_X4,
        "twelfth_increment_ratio_delta_2_27_over_delta_2_26":
            twelfth_incr / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
        "twelfth_total_ratio_delta_2_27_over_delta_2_26":
            twelfth_err / ROUND175_TWELFTH_BOOTSTRAP_X4,
        "thirteenth_increment_ratio_delta_2_27_over_delta_2_26":
            thirteenth_incr / ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
        "thirteenth_total_ratio_delta_2_27_over_delta_2_26":
            thirteenth_err / ROUND176_THIRTEENTH_BOOTSTRAP_X4,
    }
    _delta26_sixth_change = 100 * (
        ROUND169_SIXTH_BOOTSTRAP_INCREMENT
        / ROUND168_FIFTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_seventh_change = 100 * (
        ROUND170_SEVENTH_BOOTSTRAP_INCREMENT
        / ROUND169_SIXTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_eighth_change = 100 * (
        ROUND171_EIGHTH_BOOTSTRAP_INCREMENT
        / ROUND170_SEVENTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_ninth_change = 100 * (
        ROUND172_NINTH_BOOTSTRAP_INCREMENT
        / ROUND171_EIGHTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_tenth_change = 100 * (
        ROUND173_TENTH_BOOTSTRAP_INCREMENT
        / ROUND172_NINTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_tenth_word = (
        "GREW" if _delta26_tenth_change > 0 else "FELL")
    _delta26_eleventh_change = 100 * (
        ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT
        / ROUND173_TENTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_eleventh_word = (
        "GREW" if _delta26_eleventh_change > 0 else "FELL")
    _delta26_twelfth_change = 100 * (
        ROUND175_TWELFTH_BOOTSTRAP_INCREMENT
        / ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_twelfth_word = (
        "GREW" if _delta26_twelfth_change > 0 else "FELL")
    _delta26_thirteenth_change = 100 * (
        ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
        / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT - 1)
    _delta26_thirteenth_word = (
        "GREW" if _delta26_thirteenth_change > 0 else "FELL")
    ninth_survives = (ninth_err < USABLE
                      and ninth_err <= SURVIVE_FRACTION * X4_MAX)
    ninth_survival_phrase = (
        "the ninth bootstrap survives both bars on "
        "x^4 at %.4g (usable margin %.4g, relative "
        "margin %.4g), so the chained path is still "
        "viable after nine refreshes"
        % (ninth_err, USABLE - ninth_err,
           SURVIVE_FRACTION * X4_MAX - ninth_err)
        if ninth_survives else
        "the ninth bootstrap FAILS the 0.01 usable bar "
        "on x^4 at %.4g (over by %.4g), so the chained "
        "path has crossed the usable bar at the ninth "
        "refresh"
        % (ninth_err, ninth_err - USABLE))
    if ninth_incr > ROUND183_E9_BOOTSTRAP2_OWN_NOISE:
        own_noise_clause = (
            "the ninth increment now exceeds "
            "bootstrap-2's own fresh noise, so the "
            "remaining error is chained-path noise, not "
            "scale")
    else:
        own_noise_clause = (
            "the ninth increment sits BELOW "
            "bootstrap-2's own fresh noise (%.3fx), so the "
            "chain is riding on the fresh-noise floor "
            "again and the remaining error is carried "
            "error, not fresh noise"
            % (ninth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE))
    tenth_survives = (tenth_err < USABLE
                      and tenth_err <= SURVIVE_FRACTION * X4_MAX)
    tenth_survival_phrase = (
        "the tenth bootstrap survives both bars on "
        "x^4 at %.4g (usable margin %.4g, relative "
        "margin %.4g), so the chained path is still "
        "viable after ten refreshes"
        % (tenth_err, USABLE - tenth_err,
           SURVIVE_FRACTION * X4_MAX - tenth_err)
        if tenth_survives else
        "the tenth bootstrap FAILS the 0.01 usable bar "
        "on x^4 at %.4g (over by %.4g), so the chained "
        "path has crossed the usable bar at the tenth "
        "refresh"
        % (tenth_err, tenth_err - USABLE))
    if tenth_incr > ROUND183_E9_BOOTSTRAP2_OWN_NOISE:
        tenth_own_noise_clause = (
            "the tenth increment now exceeds "
            "bootstrap-2's own fresh noise, so the "
            "remaining error is chained-path noise, not "
            "scale")
    else:
        tenth_own_noise_clause = (
            "the tenth increment sits BELOW "
            "bootstrap-2's own fresh noise (%.3fx), so the "
            "chain is riding on the fresh-noise floor "
            "again and the remaining error is carried "
            "error, not fresh noise"
            % (tenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE))
    eleventh_survives = (eleventh_err < USABLE
                      and eleventh_err <= SURVIVE_FRACTION * X4_MAX)
    eleventh_survival_phrase = (
        "the eleventh bootstrap survives both bars on "
        "x^4 at %.4g (usable margin %.4g, relative "
        "margin %.4g), so the chained path is still "
        "viable after eleven refreshes"
        % (eleventh_err, USABLE - eleventh_err,
           SURVIVE_FRACTION * X4_MAX - eleventh_err)
        if eleventh_survives else
        "the eleventh bootstrap FAILS the 0.01 usable bar "
        "on x^4 at %.4g (over by %.4g), so the chained "
        "path has crossed the usable bar at the eleventh "
        "refresh"
        % (eleventh_err, eleventh_err - USABLE))
    if eleventh_incr > ROUND183_E9_BOOTSTRAP2_OWN_NOISE:
        eleventh_own_noise_clause = (
            "the eleventh increment now exceeds "
            "bootstrap-2's own fresh noise, so the "
            "remaining error is chained-path noise, not "
            "scale")
    else:
        eleventh_own_noise_clause = (
            "the eleventh increment sits BELOW "
            "bootstrap-2's own fresh noise (%.3fx), so the "
            "chain is riding on the fresh-noise floor "
            "again and the remaining error is carried "
            "error, not fresh noise"
            % (eleventh_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE))
    thirteenth_survives = (thirteenth_err < USABLE
                      and thirteenth_err <= SURVIVE_FRACTION * X4_MAX)
    thirteenth_survival_phrase = (
        "the thirteenth bootstrap survives both bars on "
        "x^4 at %.4g (usable margin %.4g, relative "
        "margin %.4g), so the chained path is still "
        "viable after thirteen refreshes"
        % (thirteenth_err, USABLE - thirteenth_err,
           SURVIVE_FRACTION * X4_MAX - thirteenth_err)
        if thirteenth_survives else
        "the thirteenth bootstrap FAILS the 0.01 usable bar "
        "on x^4 at %.4g (over by %.4g), so the chained "
        "path has crossed the usable bar at the thirteenth "
        "refresh"
        % (thirteenth_err, thirteenth_err - USABLE))
    if thirteenth_incr > ROUND183_E9_BOOTSTRAP2_OWN_NOISE:
        thirteenth_own_noise_clause = (
            "the thirteenth increment now exceeds "
            "bootstrap-2's own fresh noise, so the "
            "remaining error is chained-path noise, not "
            "scale")
    else:
        thirteenth_own_noise_clause = (
            "the thirteenth increment sits BELOW "
            "bootstrap-2's own fresh noise (%.3fx), so the "
            "chain is riding on the fresh-noise floor "
            "again and the remaining error is carried "
            "error, not fresh noise"
            % (thirteenth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE))
    next_lever = {
        "lever": (
            "fourteenth-bootstrap probe on the clean DELTA "
            "2**27 chained path"),
        "why": (
            "%s - and x^8 survives its relative bar "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "But the thirteenth increment %s %.1f%% vs the "
            "twelfth (ratio %.3f), against the twelfth "
            "increment having GREW 154.3%% vs the eleventh, "
            "and it sits at %.3fx bootstrap-2's own fresh "
            "noise (%.4g vs %.4g) - the thirteenth total is "
            "a single-seed probe whose settled "
            "interpretation awaits a spread of the thirteenth "
            "increment on further seeds (the twelfth was "
            "settled by the multi-seed spread in this round), "
            "and the fourteenth bootstrap then tests whether "
            "the increment keeps growing or turns down again "
            "the way the 2**26 increments grew along the "
            "chain"
            % (thirteenth_survival_phrase,
               thirteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               thirteenth_change_word.lower(),
               abs(thirteenth_change_percent),
               thirteenth_incr / twelfth_incr,
               thirteenth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               thirteenth_incr, ROUND183_E9_BOOTSTRAP2_OWN_NOISE)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e9 config at "
            "2-3 further seeds and reports the twelfth and "
            "thirteenth increment ranges, not single points",
            "fourteenth bootstrap starts from the thirteenth "
            "output (total %.4g), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it grew %.3fx at the thirteenth step, "
            "against %.3fx for x^4"
            % (thirteenth_err, thirteenth_err8 / twelfth_err8,
               thirteenth_err / twelfth_err),
            "the chain-advance check runs on every chained "
            "step (tolerance 1e-6, mis-chain discriminator "
            "1e-4) and refuses to report on a failure",
        ],
        "caveat": (
            "the thirteenth total is still one seed (151) - "
            "the thirteenth increment %s %.1f%% while the "
            "DELTA 2**26 thirteenth increment %s %.1f%% "
            "vs its twelfth, and the 2**24 stall shows one "
            "seed can move the increment ratio by ~40%%, "
            "so the thirteenth increment could be partly seed "
            "luck; a spread of the thirteenth increment on "
            "further seeds settles that before any "
            "fourteenth-bootstrap total is trusted"
            % (thirteenth_change_word.lower(),
               abs(thirteenth_change_percent),
               _delta26_thirteenth_word,
               abs(_delta26_thirteenth_change))),
        "closed_lever": (
            "the flat twelfth-bootstrap pace as a budget "
            "for the DELTA 2**27 run: the thirteenth increment "
            "already moved the runway from 24.2 refreshes "
            "to %.1f, so the twelfth-pace budget is closed "
            "as a planning number - budget every next probe "
            "on the latest measured pace, not on the "
            "twelfth-bootstrap pace. Blind DELTA doubling "
            "past 2**27 as the main lever stays closed "
            "too: %s"
            % (refreshes_13, thirteenth_own_noise_clause)),
    }
    runway_phrase = (
        "the runway not only holds at the twelfth pace, it grows"
        if refreshes_13 >= refreshes_12 else
        "the runway does NOT hold at the twelfth pace")
    if (seventh_err < USABLE
            and seventh_err <= SURVIVE_FRACTION * X4_MAX):
        seventh_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - seventh_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - seventh_err,
               seventh_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - seventh_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        seventh_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (seventh_err - USABLE, seventh_err,
               SURVIVE_FRACTION * X4_MAX,
               seventh_err / X4_MAX))
    if (eighth_err < USABLE
            and eighth_err <= SURVIVE_FRACTION * X4_MAX):
        eighth_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - eighth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - eighth_err,
               eighth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - eighth_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        eighth_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (eighth_err - USABLE, eighth_err,
               SURVIVE_FRACTION * X4_MAX,
               eighth_err / X4_MAX))
    if (ninth_err < USABLE
            and ninth_err <= SURVIVE_FRACTION * X4_MAX):
        ninth_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - ninth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - ninth_err,
               ninth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - ninth_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        ninth_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (ninth_err - USABLE, ninth_err,
               SURVIVE_FRACTION * X4_MAX,
               ninth_err / X4_MAX))
    if (tenth_err < USABLE
            and tenth_err <= SURVIVE_FRACTION * X4_MAX):
        tenth_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - tenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - tenth_err,
               tenth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - tenth_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        tenth_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (tenth_err - USABLE, tenth_err,
               SURVIVE_FRACTION * X4_MAX,
               tenth_err / X4_MAX))
    _ninth_step = chain_advance["e9_delta27_reproduction"][
        "live"]["steps"]["ninth"]
    if _ninth_step["mis_chain_test_applicable"] is True:
        ninth_mis_chain_clause = (
            "ninth-step mis-chain test applicable and passed")
    elif _ninth_step["mis_chain_test_applicable"] is False:
        ninth_mis_chain_clause = (
            "ninth-step mis-chain test NOT applicable (the "
            "eighth and seventh totals sit within 1e-4)")
    else:
        ninth_mis_chain_clause = (
            "ninth-step mis-chain test not applicable (no "
            "bootstrap before last)")
    if (eleventh_err < USABLE
            and eleventh_err <= SURVIVE_FRACTION * X4_MAX):
        eleventh_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - eleventh_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - eleventh_err,
               eleventh_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - eleventh_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        eleventh_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (eleventh_err - USABLE, eleventh_err,
               SURVIVE_FRACTION * X4_MAX,
               eleventh_err / X4_MAX))
    if (thirteenth_err < USABLE
            and thirteenth_err <= SURVIVE_FRACTION * X4_MAX):
        thirteenth_bar_clause = (
            "MEETS the 0.01 usable bar by %.4g and the "
            "relative bar (<= %.4g) by %.4g on x^4, "
            "and survives the relative bar on x^8 "
            "(ratio %.4f vs the %.4f bar, "
            "~%.1f%% of the bar left)"
            % (USABLE - thirteenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - thirteenth_err,
               thirteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX)))
    else:
        thirteenth_bar_clause = (
            "FAILS the 0.01 usable bar on x^4 by %.4g "
            "(total %.4g, relative bar <= %.4g, ratio "
            "%.4f of the signal max)"
            % (thirteenth_err - USABLE, thirteenth_err,
               SURVIVE_FRACTION * X4_MAX,
               thirteenth_err / X4_MAX))
    _tenth_step = chain_advance["e9_delta27_reproduction"][
        "live"]["steps"]["tenth"]
    if _tenth_step["mis_chain_test_applicable"] is True:
        tenth_mis_chain_clause = (
            "tenth-step mis-chain test applicable and passed")
    elif _tenth_step["mis_chain_test_applicable"] is False:
        tenth_mis_chain_clause = (
            "tenth-step mis-chain test NOT applicable (the "
            "ninth and eighth totals sit within 1e-4)")
    else:
        tenth_mis_chain_clause = (
            "tenth-step mis-chain test not applicable (no "
            "bootstrap before last)")
    _d26_tenth_direction = (
        "the same direction as" if tenth_grew else
        "the opposite direction from")
    _tenth_noise_phrase = (
        "the chained tenth step still adds less than a "
        "fresh bootstrap would"
        if tenth_incr <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else
        "the chained tenth step now adds more than a "
        "fresh bootstrap would")
    _eleventh_step = chain_advance["e9_delta27_reproduction"][
        "live"]["steps"]["eleventh"]
    if _eleventh_step["mis_chain_test_applicable"] is True:
        eleventh_mis_chain_clause = (
            "eleventh-step mis-chain test applicable and passed")
    elif _eleventh_step["mis_chain_test_applicable"] is False:
        eleventh_mis_chain_clause = (
            "eleventh-step mis-chain test NOT applicable (the "
            "tenth and ninth totals sit within 1e-4)")
    else:
        eleventh_mis_chain_clause = (
            "eleventh-step mis-chain test not applicable (no "
            "bootstrap before last)")
    _thirteenth_step = chain_advance["e9_delta27_reproduction"][
        "live"]["steps"]["thirteenth"]
    if _thirteenth_step["mis_chain_test_applicable"] is True:
        thirteenth_mis_chain_clause = (
            "thirteenth-step mis-chain test applicable and passed")
    elif _thirteenth_step["mis_chain_test_applicable"] is False:
        thirteenth_mis_chain_clause = (
            "thirteenth-step mis-chain test NOT applicable (the "
            "twelfth and eleventh totals sit within 1e-4)")
    else:
        thirteenth_mis_chain_clause = (
            "thirteenth-step mis-chain test not applicable (no "
            "bootstrap before last)")
    _d26_eleventh_grew = _delta26_eleventh_change > 0
    _d26_eleventh_direction = (
        "the same direction as"
        if eleventh_grew == _d26_eleventh_grew else
        "the opposite direction from")
    _eleventh_noise_phrase = (
        "the chained eleventh step still adds less than a "
        "fresh bootstrap would"
        if eleventh_incr <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else
        "the chained eleventh step now adds more than a "
        "fresh bootstrap would")
    _d26_thirteenth_grew = _delta26_thirteenth_change > 0
    _d26_thirteenth_direction = (
        "the same direction as"
        if thirteenth_grew == _d26_thirteenth_grew else
        "the opposite direction from")
    _thirteenth_noise_phrase = (
        "the chained thirteenth step still adds less than a "
        "fresh bootstrap would"
        if thirteenth_incr <= ROUND183_E9_BOOTSTRAP2_OWN_NOISE else
        "the chained thirteenth step now adds more than a "
        "fresh bootstrap would")
    conclusion = (
        "Control reproduction: e9_delta27_reproduction "
        "matches Round 193 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g, third x4 %.4g, x8 %.4g, "
        "increment %+.4g, fourth x4 %.4g, x8 %.4g, "
        "increment %+.4g, fifth x4 %.4g, x8 %.4g, "
        "increment %+.4g, sixth x4 %.4g, x8 %.4g, "
        "increment %+.4g, seventh x4 %.4g, x8 %.4g, "
        "increment %+.4g, eighth x4 %.4g, x8 %.4g, "
        "increment %+.4g, ninth x4 %.4g, x8 %.4g, "
        "increment %+.4g, tenth x4 %.4g, x8 %.4g, "
        "increment %+.4g, eleventh x4 %.4g, x8 %.4g, "
        "increment %+.4g, twelfth x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the thirteenth-bootstrap numbers "
        "are measured on unchanged machinery. Thirteenth "
        "bootstrap at DELTA 2**27 (modulus 2**4590, 574 "
        "limbs, q_in 2**27): x^4 %.4g (increment %+.4g "
        "over the twelfth-bootstrap total %.4g), x^8 "
        "%.4g - %s. The thirteenth increment "
        "%s %.1f%% vs the twelfth (+%.4g -> +%.4g, "
        "ratio %.3f), %s DELTA 2**26 (ratio %.3f), and it is %.1f%% of "
        "bootstrap-2's own fresh noise (%.4g) - %s. The carried error is now "
        "%.1f%% of the thirteenth total. Budget: %.1f "
        "refreshes remain to the 0.01 bar at the thirteenth "
        "pace (vs %.1f at the twelfth pace), crossing "
        "projected near the %s bootstrap (vs near "
        "the 36th) - %s, but the higher DELTA still buys "
        "refreshes against the DELTA 2**26 actual "
        "crossings (18th seed 152, 19th seed 151). "
        "Chain-advance check passes on all twelve chained "
        "steps (second diff %.3g, third diff %.3g, "
        "fourth diff %.3g, fifth diff %.3g, sixth diff %.3g, seventh diff %.3g, eighth diff %.3g, ninth diff %.3g, tenth diff %.3g, eleventh diff %.3g, twelfth diff %.3g, thirteenth diff %.3g, tolerance %g; %s). Next "
        "lever: %s."
        % (att["control"]["stage1_x4_error"],
           att["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           att["x4_error_after_second_bootstrap"],
           att["x8_error_after_second_bootstrap"],
           second_incr,
           att["x4_error_after_third_bootstrap"],
           att["x8_error_after_third_bootstrap"],
           third_incr,
           att["x4_error_after_fourth_bootstrap"],
           att["x8_error_after_fourth_bootstrap"],
           fourth_incr,
           att["x4_error_after_fifth_bootstrap"],
           att["x8_error_after_fifth_bootstrap"],
           fifth_incr,
           att["x4_error_after_sixth_bootstrap"],
           att["x8_error_after_sixth_bootstrap"],
           sixth_incr,
           att["x4_error_after_seventh_bootstrap"],
           att["x8_error_after_seventh_bootstrap"],
           seventh_incr,
           att["x4_error_after_eighth_bootstrap"],
           att["x8_error_after_eighth_bootstrap"],
           eighth_incr,
           att["x4_error_after_ninth_bootstrap"],
           att["x8_error_after_ninth_bootstrap"],
           ninth_incr,
           att["x4_error_after_tenth_bootstrap"],
           att["x8_error_after_tenth_bootstrap"],
           tenth_incr,
           att["x4_error_after_eleventh_bootstrap"],
           att["x8_error_after_eleventh_bootstrap"],
           eleventh_incr,
           att["x4_error_after_twelfth_bootstrap"],
           att["x8_error_after_twelfth_bootstrap"],
           twelfth_incr,
           FLOAT_TOLERANCE,
           thirteenth_err, thirteenth_incr, twelfth_err,
           thirteenth_err8,
           thirteenth_bar_clause,
           thirteenth_change_word,
           abs(thirteenth_change_percent),
           twelfth_incr, thirteenth_incr,
           thirteenth_incr / twelfth_incr,
           _d26_thirteenth_direction,
           ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT
           / ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
           100 * thirteenth_incr
           / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
           ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
           _thirteenth_noise_phrase,
           100 * carried13 / thirteenth_err,
           refreshes_13, refreshes_12,
           crossing13_ordinal,
           runway_phrase,
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["second"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["third"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["fourth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["fifth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["sixth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["seventh"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["eighth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["ninth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["tenth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["eleventh"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["twelfth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["thirteenth"]["diff_vs_previous_bootstrap"],
           CHAIN_ADVANCE_TOLERANCE,
           thirteenth_mis_chain_clause,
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
        "round183_e9_reference": {
            "control_x4_error": ROUND183_E9_CONTROL_X4,
            "control_x8_error": ROUND183_E9_CONTROL_X8,
            "first_scaled_back_x4_error":
                ROUND183_E9_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                ROUND183_E9_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                ROUND183_E9_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                ROUND183_E9_SECOND_BOOTSTRAP_INCREMENT,
            "bootstrap2_own_noise":
                ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
        },
        "round166_third_bootstrap_delta26_reference": {
            "third_bootstrap_x4_error":
                ROUND166_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                ROUND166_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                ROUND166_THIRD_BOOTSTRAP_INCREMENT,
        },
        "round184_third_bootstrap_delta27_reference": {
            "third_bootstrap_x4_error":
                ROUND184_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                ROUND184_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                ROUND184_THIRD_BOOTSTRAP_INCREMENT,
        },
        "round185_fourth_bootstrap_delta27_reference": {
            "fourth_bootstrap_x4_error":
                ROUND185_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                ROUND185_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                ROUND185_FOURTH_BOOTSTRAP_INCREMENT,
        },
        "round186_fifth_bootstrap_delta27_reference": {
            "fifth_bootstrap_x4_error":
                ROUND186_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error":
                ROUND186_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment":
                ROUND186_FIFTH_BOOTSTRAP_INCREMENT,
        },
        "round187_sixth_bootstrap_delta27_reference": {
            "sixth_bootstrap_x4_error":
                ROUND187_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error":
                ROUND187_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment":
                ROUND187_SIXTH_BOOTSTRAP_INCREMENT,
        },
        "round188_seventh_bootstrap_delta27_reference": {
            "seventh_bootstrap_x4_error":
                ROUND188_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error":
                ROUND188_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment":
                ROUND188_SEVENTH_BOOTSTRAP_INCREMENT,
        },
        "round189_eighth_bootstrap_delta27_reference": {
            "eighth_bootstrap_x4_error":
                ROUND189_EIGHTH_BOOTSTRAP_X4,
            "eighth_bootstrap_x8_error":
                ROUND189_EIGHTH_BOOTSTRAP_X8,
            "eighth_bootstrap_increment":
                ROUND189_EIGHTH_BOOTSTRAP_INCREMENT,
        },
        "round172_ninth_bootstrap_delta26_reference": {
            "ninth_bootstrap_x4_error":
                ROUND172_NINTH_BOOTSTRAP_X4,
            "ninth_bootstrap_x8_error":
                ROUND172_NINTH_BOOTSTRAP_X8,
            "ninth_bootstrap_increment":
                ROUND172_NINTH_BOOTSTRAP_INCREMENT,
        },
        "round190_ninth_bootstrap_delta27_reference": {
            "ninth_bootstrap_x4_error":
                ROUND190_NINTH_BOOTSTRAP_X4,
            "ninth_bootstrap_x8_error":
                ROUND190_NINTH_BOOTSTRAP_X8,
            "ninth_bootstrap_increment":
                ROUND190_NINTH_BOOTSTRAP_INCREMENT,
        },
        "round173_tenth_bootstrap_delta26_reference": {
            "tenth_bootstrap_x4_error":
                ROUND173_TENTH_BOOTSTRAP_X4,
            "tenth_bootstrap_x8_error":
                ROUND173_TENTH_BOOTSTRAP_X8,
            "tenth_bootstrap_increment":
                ROUND173_TENTH_BOOTSTRAP_INCREMENT,
        },
        "round191_tenth_bootstrap_delta27_reference": {
            "tenth_bootstrap_x4_error":
                ROUND191_TENTH_BOOTSTRAP_X4,
            "tenth_bootstrap_x8_error":
                ROUND191_TENTH_BOOTSTRAP_X8,
            "tenth_bootstrap_increment":
                ROUND191_TENTH_BOOTSTRAP_INCREMENT,
        },
        "round192_eleventh_bootstrap_delta27_reference": {
            "eleventh_bootstrap_x4_error":
                ROUND192_ELEVENTH_BOOTSTRAP_X4,
            "eleventh_bootstrap_x8_error":
                ROUND192_ELEVENTH_BOOTSTRAP_X8,
            "eleventh_bootstrap_increment":
                ROUND192_ELEVENTH_BOOTSTRAP_INCREMENT,
        },
        "round193_twelfth_bootstrap_delta27_reference": {
            "twelfth_bootstrap_x4_error":
                ROUND193_TWELFTH_BOOTSTRAP_X4,
            "twelfth_bootstrap_x8_error":
                ROUND193_TWELFTH_BOOTSTRAP_X8,
            "twelfth_bootstrap_increment":
                ROUND193_TWELFTH_BOOTSTRAP_INCREMENT,
        },
        "round174_eleventh_bootstrap_delta26_reference": {
            "eleventh_bootstrap_x4_error":
                ROUND174_ELEVENTH_BOOTSTRAP_X4,
            "eleventh_bootstrap_x8_error":
                ROUND174_ELEVENTH_BOOTSTRAP_X8,
            "eleventh_bootstrap_increment":
                ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
        },
        "round175_twelfth_bootstrap_delta26_reference": {
            "twelfth_bootstrap_x4_error":
                ROUND175_TWELFTH_BOOTSTRAP_X4,
            "twelfth_bootstrap_x8_error":
                ROUND175_TWELFTH_BOOTSTRAP_X8,
            "twelfth_bootstrap_increment":
                ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
        },
        "round176_thirteenth_bootstrap_delta26_reference": {
            "thirteenth_bootstrap_x4_error":
                ROUND176_THIRTEENTH_BOOTSTRAP_X4,
            "thirteenth_bootstrap_x8_error":
                ROUND176_THIRTEENTH_BOOTSTRAP_X8,
            "thirteenth_bootstrap_increment":
                ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
        },
        "round170_seventh_bootstrap_delta26_reference": {
            "seventh_bootstrap_x4_error":
                ROUND170_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error":
                ROUND170_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment":
                ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
        },
        "round169_sixth_bootstrap_delta26_reference": {
            "sixth_bootstrap_x4_error":
                ROUND169_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error":
                ROUND169_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment":
                ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
        },
        "round168_fifth_bootstrap_delta26_reference": {
            "fifth_bootstrap_x4_error":
                ROUND168_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error":
                ROUND168_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment":
                ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
        },
        "round167_fourth_bootstrap_delta26_reference": {
            "fourth_bootstrap_x4_error":
                ROUND167_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                ROUND167_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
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
        "second_bootstrap_added_error": {
            "second": second_incr,
        },
        "third_bootstrap_added_error": {
            "third": third_incr,
        },
        "fourth_bootstrap_added_error": {
            "fourth": fourth_incr,
        },
        "fifth_bootstrap_added_error": {
            "fifth": fifth_incr,
        },
        "sixth_bootstrap_added_error": {
            "sixth": sixth_incr,
        },
        "seventh_bootstrap_added_error": {
            "seventh": seventh_incr,
        },
        "eighth_bootstrap_added_error": {
            "eighth": eighth_incr,
        },
        "ninth_bootstrap_added_error": {
            "ninth": ninth_incr,
        },
        "tenth_bootstrap_added_error": {
            "tenth": tenth_incr,
        },
        "eleventh_bootstrap_added_error": {
            "eleventh": eleventh_incr,
        },
        "twelfth_bootstrap_added_error": {
            "twelfth": twelfth_incr,
        },
        "thirteenth_bootstrap_added_error": {
            "thirteenth": thirteenth_incr,
        },
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round193": reproduction,
        "third_bootstrap_analysis": third_analysis,
        "fourth_bootstrap_analysis": fourth_analysis,
        "fifth_bootstrap_analysis": fifth_analysis,
        "sixth_bootstrap_analysis": sixth_analysis,
        "seventh_bootstrap_analysis": seventh_analysis,
        "eighth_bootstrap_analysis": eighth_analysis,
        "ninth_bootstrap_analysis": ninth_analysis,
        "tenth_bootstrap_analysis": tenth_analysis,
        "eleventh_bootstrap_analysis": eleventh_analysis,
        "twelfth_bootstrap_analysis": twelfth_analysis,
        "thirteenth_bootstrap_analysis": thirteenth_analysis,
        "budget_to_usable_bar": budget,
        "chain_advance_check": {
            key: {
                "all_pass": chain_advance[key]["all_pass"],
                "staged_matches_live":
                    chain_advance[key]["staged_matches_live"],
                "steps": chain_advance[key]["live"]["steps"],
                "tolerance": CHAIN_ADVANCE_TOLERANCE,
                "mis_chain_discriminator":
                    CHAIN_MISCHAIN_DISCRIMINATOR,
                "max_abs_diff_vs_previous":
                    chain_advance[key]["live"][
                        "max_abs_diff_vs_previous"],
            }
            for key in CONFIG_KEYS
        },
        "chained_increment_series": chained_series,
        "next_lever": next_lever,
        "staged": {
            "path": str(STAGED_PATH),
            "round193_staged_path": str(STAGED_PATH_ROUND193),
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "bootstraps_precomputed": staged.get("bootstraps_precomputed"),
            "why_staged": staged.get("why_staged"),
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }


if __name__ == "__main__":
    # The repo root, recomputed here with 4x dirname
    # (round_195 -> signature_forensics -> platforms
    # -> repo root); 3x dirname would resolve to
    # platforms/, not the repo root. Must match the
    # top-level bootstrap that the platform imports
    # above already used.
    _repo_root = os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, (
        "repo root must resolve 4x dirname up from "
        "round_195/, not 3x (platforms/)")
    _result = ckks_thirteenth_bootstrap_delta27_demo()
    print("seed %d, e9 thirteenth bootstrap x4 %.6g, x8 %.6g, "
          "increment %+.6g" % (
              _result["seed"],
              _result["attempts"]["e9_delta27_reproduction"][
                  "x4_error_after_thirteenth_bootstrap"],
              _result["attempts"]["e9_delta27_reproduction"][
                  "x8_error_after_thirteenth_bootstrap"],
              _result["thirteenth_bootstrap_added_error"]["thirteenth"]))
    print("thirteenth increment ratio vs twelfth %.3f, refreshes "
          "remaining %.1f, chain-advance %s" % (
              _result["thirteenth_bootstrap_analysis"][
                  "thirteenth_increment_ratio_vs_twelfth_increment"],
              _result["budget_to_usable_bar"][
                  "delta_2_27_refreshes_remaining_at_thirteenth_pace"],
              {k: v["all_pass"]
               for k, v in _result["chain_advance_check"].items()}))
    print("demo %.1fs" % _result["total_seconds"])
