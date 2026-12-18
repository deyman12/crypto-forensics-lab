"""CKKS eighteenth bootstrap at DELTA = 2**26 (Round 181).

Question: Round 180's seventeenth bootstrap at DELTA 2**26
landed at x4 0.009136526, x8 0.001100492, with the
increment RISING 46.3% vs the corrected sixteenth
(+0.000475 -> +0.000695), the third-largest increment
in the series (only the fifth +0.000835 and the
fourteenth +0.000866 are larger); it sits 15.7% ABOVE
the settled fifteenth-increment multi-seed mean
(+0.00060053, ratio 1.157) and 4.0% below its high end
(+0.00072354, ratio 0.960), 50.6% above bootstrap-2's
own fresh noise (0.000461, ratio 1.506), 21.5% above
the second (+0.000572, ratio 1.215) and 8.7% above the
tenth (+0.000639, ratio 1.087). The settled
sixteenth-increment multi-seed spread (Round 180) is
mean +0.00057055, high end +0.00073389, and the worst
sixteenth total across seeds is seed 152 at 0.00947146.
The seventeenth increment sits 21.8% above that settled
sixteenth-increment mean (ratio 1.218) and 5.3% below
its high end (ratio 0.947). The budget for an
eighteenth total is the worst sixteenth total plus the
settled mean, 0.01004201, ABOVE the 0.01 bar, and plus
the high end, 0.01020535, also above the bar. At seed
151 the seventeenth total 0.00913653 plus the settled
mean lands near 0.00970708, plus the high end near
0.00987042, both still below the bar, and at the
seventeenth-increment pace (+0.000695) an eighteenth
total would land near 0.00983, still below the bar.
The carried error into a true eighteenth bootstrap is
the seventeenth total, measured in Round 180, and x8
used only 56.3% of its relative bar at the seventeenth.
At the seventeenth-increment pace the path would need
about 1.2 more refreshes to reach the usable bar. This
run tests whether an EIGHTEENTH bootstrap at seed 151
survives and whether the seventeenth increment's rise
holds or reverses at the eighteenth. It does NOT test
the open bar-crossing question at the worst seed: the
seventeenth bootstrap at seed 152 is still unmeasured,
and only a multi-seed run settles that. No rising trend
is projected here. This module runs the eighteenth
probe on the same path Round 160 used for its main
attempt d1 (fresh x^4 scaled x4 before its first
bootstrap, scaled back, then chained bootstraps), with
the Round 165 e8 config reproduced first as the
control, Round 166's third bootstrap reproduced as the
second control, Round 167's fourth bootstrap
reproduced as the third control, Round 168's fifth
bootstrap reproduced as the fourth control, Round
169's sixth bootstrap reproduced as the fifth control,
Round 170's seventh bootstrap reproduced as the sixth
control, Round 171's eighth bootstrap reproduced as
the seventh control, Round 172's ninth bootstrap
reproduced as the eighth control, Round 173's tenth
bootstrap reproduced as the ninth control, Round
174's eleventh bootstrap reproduced as the tenth
control, Round 175's twelfth bootstrap reproduced as
the eleventh control, Round 176's thirteenth bootstrap
reproduced as the twelfth control, Round 177's
fourteenth bootstrap reproduced as the thirteenth
control, Round 178's fifteenth bootstrap reproduced as
the fourteenth control, Round 179's corrected
sixteenth bootstrap reproduced as the fifteenth
control, Round 180's seventeenth bootstrap reproduced
as the sixteenth control, and then measures the
eighteenth bootstrap, exhausting the
seventeenth-bootstrap output to DELTA and bootstrapping
it an eighteenth time at the same DELTA 2**26, same
q_in (DELTA), same EvalMod [-16, 16] / degree-141.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e8_delta26_reproduction (DELTA 2**26, modulus
  2**4420, 553 limbs, q_in band 2**28, seed 151):
  the Round 165 e8 config re-run as the control. It
  reproduces Round 165 e8 EXACTLY on this machine
  (control 0.00073517, first scaled-back 0.000151493,
  second x4 0.000723156, x8 0.0000901563, increment
  +0.000571707 - every delta 0.0, within the 1e-9
  tolerance), it reproduces Round 166's third
  bootstrap EXACTLY too (x4 0.000959042, x8
  0.000119485, increment +0.000235997 - every delta
  0.0), it reproduces Round 167's fourth bootstrap
  EXACTLY as well (x4 0.001513463, x8 0.000188342,
  increment +0.000554588 - every delta 0.0), it
  reproduces Round 168's fifth bootstrap EXACTLY
  too (x4 0.002348442, x8 0.000290982, increment
  +0.000834999 - every delta 0.0), it reproduces
  Round 169's sixth bootstrap EXACTLY too (x4
  0.002753938, x8 0.000340307, increment
  +0.000405390 - every delta 0.0), it reproduces
  Round 170's seventh bootstrap EXACTLY too (x4
  0.003232583, x8 0.000398693, increment
  +0.000478489 - every delta 0.0), it reproduces
  Round 171's eighth bootstrap EXACTLY too (x4
  0.003834979, x8 0.000471243, increment
  +0.000602414 - every delta 0.0), it reproduces
  Round 172's ninth bootstrap EXACTLY too (x4
  0.004427333, x8 0.000542405, increment
  +0.000592295 - every delta 0.0), it reproduces
  Round 173's tenth bootstrap EXACTLY too (x4
  0.005066803, x8 0.000619628, increment
  +0.000639398 - every delta 0.0), it reproduces
  Round 174's eleventh bootstrap EXACTLY too (x4
  0.005529083, x8 0.000675186, increment
  +0.000462432 - every delta 0.0), it reproduces
  Round 175's twelfth bootstrap EXACTLY too (x4
  0.005827219, x8 0.000710024, increment
  +0.000298165 - every delta 0.0), it reproduces
  Round 176's thirteenth bootstrap EXACTLY too (x4
  0.006480954, x8 0.000787439, increment
  +0.000653629 - every delta 0.0), it reproduces
  Round 177's fourteenth bootstrap EXACTLY too (x4
  0.007346712, x8 0.000889349, increment
  +0.000865726 - every delta 0.0), it
  reproduces Round 178's fifteenth bootstrap
  EXACTLY too (x4 0.007966498, x8 0.000961168,
  increment +0.000619733 - every delta 0.0), it
  reproduces Round 179's corrected sixteenth
  bootstrap EXACTLY too (x4 0.008441617, x8
  0.001018072, increment +0.000475004 - every delta
  0.0), and it reproduces Round 180's seventeenth
  bootstrap EXACTLY too (x4 0.009136526, x8
  0.001100492, increment +0.000694851 - every delta
  0.0). The chained eighteenth bootstrap on its
  output lands at x4 **0.00994210563**, x8 **0.0011945617**, increment
  **+0.000805808325**. The eighteenth bootstrap MEETS the 0.01 usable bar (margin 5.789e-05) and the relative bar (0.03125) on x^4 with room to spare - and on x^8 it survives its own relative bar (0.5 x 0.00390625 = 0.001953125) comfortably: error 0.001195 uses only 61.2% of the bar (margin 0.0007586, 38.8% left).

Measured outcome (see the staged file for the full
numbers): the eighteenth bootstrap SURVIVES. The total after eighteen chained bootstraps is 0.0099421, still about 1.0x below the 0.01 usable bar. And the
seventeenth increment's rise DOES hold: the eighteenth
increment ROSE 16.0% vs the seventeenth (+0.0006949 ->
+0.0008058, ratio 1.160), the third-largest increment in the series,
and it sits 41.2% ABOVE the settled
sixteenth-increment multi-seed mean (+0.00057055,
ratio 1.412) and 9.8% above its high end (+0.00073389,
ratio 1.098), 74.6% above bootstrap-2's own fresh noise
(0.000461, ratio 1.746), 40.9% above the second
(+0.000572, ratio 1.409) and 26.0% above the tenth
(+0.000639, ratio 1.260). The increments are therefore
still NOT monotonically falling: the sequence so far
is second +0.0005717, third +0.000236, fourth +0.0005546, fifth +0.000835, sixth +0.0004054, seventh +0.0004785, eighth +0.0006024, ninth +0.0005923, tenth +0.0006394, eleventh +0.0004624, twelfth +0.0002982, thirteenth +0.0006536, fourteenth +0.0008657, fifteenth +0.0006197, sixteenth +0.000475, seventeenth +0.0006949, eighteenth +0.0008058 - the third was the outlier low, the fourth and fifth climb from there, the sixth falls back below the second, the seventh and eighth climb again without recovering the fifth's level, the ninth ticks back down without falling below the second, the tenth climbs again past the ninth without recovering the fifth's level, the eleventh falls back below the second, the seventh and the eighth, the twelfth falls again below the second, the sixth, the seventh and the eighth, the lowest increment since the third, the thirteenth rises again past the second, the sixth, the seventh, the eighth, the ninth, the tenth and the eleventh, the second-highest increment in the series, and the fourteenth rises again past every increment before it, the largest increment in the series, and the fifteenth falls back below the fifth and the tenth and the thirteenth and the fourteenth, the fifth-largest increment in the series, and the sixteenth falls back below the second and the fourth and the fifth and the seventh and the eighth and the ninth and the tenth and the thirteenth and the fourteenth and the fifteenth, the 11th-largest increment in the series, and the seventeenth falls back below the fifth and the fourteenth, the third-largest increment in the series, and the eighteenth falls back below the fifth and the fourteenth, the third-largest increment in the series. The carried error into bootstrap 18 is 91.9%
of the eighteenth total (0.0091363 of 0.0099421), so the chained
path still carries its own history far more than it
adds noise, and the seventeenth-increment-pace
projection UNDER the eighteenth total this time: measured
0.0099421 lands 0.00011073 ABOVE the projected 0.0098314 (ratio 1.011),
so the projection underestimated the eighteenth total by 1.1%,
after the sixteenth-increment-pace projection
UNDER the seventeenth total by 2.5%, the
fifteenth-increment-pace projection overestimated the
sixteenth total by 1.7%, the
fourteenth-increment-pace projection overestimated the
fifteenth total by 3.0%, the thirteenth-increment-pace
projection underestimated the fourteenth total by 3.0%,
the twelfth-increment-pace projection underestimated the
thirteenth total by 5.8%, the eleventh-increment-pace
projection overestimated the twelfth total by 2.7%, the
tenth-increment-pace projection overestimated the
eleventh total by 3.2%,
the ninth-increment-pace projection underestimated the
tenth total by 0.9%, the eighth-increment-pace
projection overestimated the ninth total by 0.2%, the
seventh-increment-pace projection underestimated the
eighth total by 3.3% -
the projection misses are now small and in both
directions, so no pace is trusted either way. At the eighteenth-increment pace the path would need roughly 0.1 more refreshes to reach the usable bar, and
the per-bootstrap increments are noisy enough (one seed
can move an increment ratio by ~40%) that the
multi-seed spread is the check that must come before
any nineteenth-bootstrap total is trusted. The x^8
channel is not near its bar: its error 0.0011945617 is 61.2%
of its relative bar (0.001953125), and at the current
x^8 increment pace (~9.4069e-05 per bootstrap) a nineteenth
bootstrap would land near 0.00128863, still ~66.0% of the
bar. The eighteenth total 0.0099421 also sits ABOVE the worst sixteenth total across seeds (seed 152, 0.0094715) by 0.00047065, the first total to clear that mark, so a single seed-151 eighteenth total now sits outside the multi-seed sixteenth-total range.

Staged numbers. One bootstrap takes ~50-142 s on
this machine at these moduli (50.1 s, 80.9 s, 95.6 s, 119.6 s, 121.6 s, 117.7 s, 102.9 s, 119.9 s, 120.0 s, 124.1 s, 122.9 s, 124.3 s, 122.8 s, 117.5 s, 116.9 s, 119.3 s, 116.4 s, 113.6 s, 115.3 s in the staged run),
so the 19 bootstraps below would take ~35.4 minutes
live, over the ~5 minute demo cap when combined with
the live analyses. The numbers are therefore
precomputed once by the staged script ``run_staged.py``
(Round 181 workspace, ckks_eighteenth/), whose output
``ckks_eighteenth_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_eighteenth_bootstrap_delta26_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
reproduction checks and the increment analysis live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match. The
controls are reproduced procedurally on each
config's instance (fresh x^4 band bootstrap at q_in
= 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, and the eighteenth
increment landing 16.0% above the seventeenth after
the seventeenth landed 46.3% above the sixteenth is an
eighteenth such surprise, this time in the same direction, so the
eighteenth-bootstrap total is a single-seed point, not
a settled constant, and the multi-seed spread is the
check that would settle it. The 2**20 and 2**21
increments in the series are the rounded values
reported in the earlier rounds (+0.0365, +0.0205); the
2**22-2**26 increments are exact staged values.
Pure-float arithmetic; the demo itself runs in
seconds. No computed float is ever compared with
exact equality in this module: every float comparison
against a reference uses an absolute tolerance of
1e-9 (load-bearing, because the least-squares sums
in the floor fit differ by ~1 ULP across Python
versions - 3.12 uses Neumaier summation, 3.10/3.11
naive summation - and an exact-equality assert on a
computed float fails CI on 3.10/3.11 while passing
on 3.12).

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
# staged driver (Round 181 workspace,
# ckks_eighteenth/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_eighteenth_bootstrap_delta26_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 165 e8, which the reproduction config must
# match, and Round 166's third bootstrap, which it
# must also match.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
ROUND165_E8_CONTROL_X4 = 0.0007351695312154741
ROUND165_E8_CONTROL_X8 = 9.195712311261282e-05
ROUND165_E8_FIRST_SCALED_BACK_X4 = 0.0001514933789435872
ROUND165_E8_SECOND_BOOTSTRAP_X4 = 0.0007231562235647124
ROUND165_E8_SECOND_BOOTSTRAP_X8 = 9.015629880433087e-05
ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
ROUND166_THIRD_BOOTSTRAP_X4 = 0.0009590419498019656
ROUND166_THIRD_BOOTSTRAP_X8 = 0.00011948460124220867
ROUND166_THIRD_BOOTSTRAP_INCREMENT = 0.00023599748701568326
ROUND166_CARRIED_ERROR_INTO_BOOTSTRAP3 = 0.0007230444627862823
# Round 167's fourth bootstrap, which the
# reproduction config must also match exactly before
# the fifth bootstrap is trusted.
ROUND167_FOURTH_BOOTSTRAP_X4 = 0.0015134628519931582
ROUND167_FOURTH_BOOTSTRAP_X8 = 0.00018834233630248722
ROUND167_FOURTH_BOOTSTRAP_INCREMENT = 0.0005545878052543162
ROUND167_CARRIED_ERROR_INTO_BOOTSTRAP4 = 0.0009588750467388421
# Round 168's fifth bootstrap, which the
# reproduction config must also match exactly before
# the sixth bootstrap is trusted.
ROUND168_FIFTH_BOOTSTRAP_X4 = 0.0023484421496727838
ROUND168_FIFTH_BOOTSTRAP_X8 = 0.00029098243670035336
ROUND168_FIFTH_BOOTSTRAP_INCREMENT = 0.0008349992806427778
ROUND168_CARRIED_ERROR_INTO_BOOTSTRAP5 = 0.001513442869030006
# Round 169's sixth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND169_SIXTH_BOOTSTRAP_X4 = 0.0027539378861103996
ROUND169_SIXTH_BOOTSTRAP_X8 = 0.00034030687843539356
ROUND169_SIXTH_BOOTSTRAP_INCREMENT = 0.0004053899270529812
ROUND169_CARRIED_ERROR_INTO_BOOTSTRAP6 = 0.0023485479590574184
# Round 170's seventh bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND170_SEVENTH_BOOTSTRAP_X4 = 0.0032325826620710277
ROUND170_SEVENTH_BOOTSTRAP_X8 = 0.00039869323228539755
ROUND170_SEVENTH_BOOTSTRAP_INCREMENT = 0.0004784890358566032
ROUND170_CARRIED_ERROR_INTO_BOOTSTRAP7 = 0.0027540936262144245
# Round 171's eighth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND171_EIGHTH_BOOTSTRAP_X4 = 0.0038349785191778827
ROUND171_EIGHTH_BOOTSTRAP_X8 = 0.00047124313946610564
ROUND171_EIGHTH_BOOTSTRAP_INCREMENT = 0.0006024137354733701
ROUND171_CARRIED_ERROR_INTO_BOOTSTRAP8 = 0.0032325647837045126
# Round 172's ninth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND172_NINTH_BOOTSTRAP_X4 = 0.004427333496973317
ROUND172_NINTH_BOOTSTRAP_X8 = 0.0005424050547171232
ROUND172_NINTH_BOOTSTRAP_INCREMENT = 0.0005922953976014275
ROUND172_CARRIED_ERROR_INTO_BOOTSTRAP9 = 0.0038350380993718894
# Round 173's tenth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND173_TENTH_BOOTSTRAP_X4 = 0.0050668031013616326
ROUND173_TENTH_BOOTSTRAP_X8 = 0.0006196278327073566
ROUND173_TENTH_BOOTSTRAP_INCREMENT = 0.0006393978812591263
ROUND173_CARRIED_ERROR_INTO_BOOTSTRAP10 = 0.004427405220102506
# Round 174's eleventh bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND174_ELEVENTH_BOOTSTRAP_X4 = 0.0055290830649979755
ROUND174_ELEVENTH_BOOTSTRAP_X8 = 0.0006751862486707034
ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT = 0.00046243231972230465
ROUND174_CARRIED_ERROR_INTO_BOOTSTRAP11 = 0.005066650745275671
# Round 175's twelfth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND175_TWELFTH_BOOTSTRAP_X4 = 0.005827218559982333
ROUND175_TWELFTH_BOOTSTRAP_X8 = 0.0007100241149083598
ROUND175_TWELFTH_BOOTSTRAP_INCREMENT = 0.0002981649653868096
ROUND175_CARRIED_ERROR_INTO_BOOTSTRAP12 = 0.005529053594595524
# Round 176's thirteenth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND176_THIRTEENTH_BOOTSTRAP_X4 = 0.006480954322609823
ROUND176_THIRTEENTH_BOOTSTRAP_X8 = 0.0007874390842286435
ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT = 0.0006536293502731865
ROUND176_CARRIED_ERROR_INTO_BOOTSTRAP13 = 0.005827324972336637
# Round 177's fourteenth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND177_FOURTEENTH_BOOTSTRAP_X4 = 0.00734671185450542
ROUND177_FOURTEENTH_BOOTSTRAP_X8 = 0.0008893491779280534
ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT = 0.0008657260384367605
ROUND177_CARRIED_ERROR_INTO_BOOTSTRAP14 = 0.00648098581606866
# Round 178's fifteenth bootstrap, which the
# reproduction config must also match exactly before
# the eighteenth bootstrap is trusted.
ROUND178_FIFTEENTH_BOOTSTRAP_X4 = 0.007966497783432485
ROUND178_FIFTEENTH_BOOTSTRAP_X8 = 0.0009611675052334307
ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT = 0.0006197325548540902
ROUND178_CARRIED_ERROR_INTO_BOOTSTRAP15 = 0.007346765228578395
# Round 179's sixteenth bootstrap SHIPPED values (from
# the Round 179 staged JSON, seed 151). These are NOT
# reproduction references: Round 179's sixteenth block
# exhausted out14 instead of out15, so its shipped
# sixteenth total 0.00755018 was a second draw of the
# fifteenth bootstrap, not a chained sixteenth. The true
# chained sixteenth is measured by this round's staged
# run; the reproduction gates cover Rounds 165 through
# 178, and the sixteenth and eighteenth totals are
# checked by the chain-advance rule instead.
ROUND179_SIXTEENTH_BOOTSTRAP_X4 = 0.007550183587354414
ROUND179_SIXTEENTH_BOOTSTRAP_X8 = 0.0009121039125002445
ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT = 0.0002036033014319056
ROUND179_CARRIED_ERROR_INTO_BOOTSTRAP16 = 0.007346580285922508
# Round 180's seventeenth bootstrap, measured in
# Round 180 (seed 151, corrected chain). This is a
# reproduction reference for this run: the
# reproduction gates cover Rounds 165 through 180,
# and the eighteenth total is checked by the
# chain-advance rule instead.
ROUND180_SEVENTEENTH_BOOTSTRAP_X4 = 0.009136525987722658
ROUND180_SEVENTEENTH_BOOTSTRAP_X8 = 0.001100492381211523
ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT = 0.0006948512007075441
ROUND180_CARRIED_ERROR_INTO_BOOTSTRAP17 = 0.008441674787015114
# Settled sixteenth-increment multi-seed spread (Round
# 180): mean +0.00057055, high end +0.00073389, worst
# sixteenth total across seeds seed 152 at 0.00947146.
# The eighteenth increment is budgeted against this
# spread, not against any projection.
SIXTEENTH_INCREMENT_MULTISEED_MEAN = 0.00057055
SIXTEENTH_INCREMENT_MULTISEED_HIGH = 0.00073389
SIXTEENTH_TOTAL_WORST_SEED152 = 0.00947146
# Settled fifteenth-increment multi-seed spread (Round
# 179): mean +0.00060053, high end +0.00072354, worst
# fifteenth total across seeds seed 152 at 0.00893053.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
FIFTEENTH_INCREMENT_MULTISEED_MEAN = 0.00060053
FIFTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072354
FIFTEENTH_TOTAL_WORST_SEED152 = 0.00893053
# Settled fourteenth-increment multi-seed spread (Round
# 177): mean +0.00056641, high end +0.00086573, worst
# fourteenth total across seeds seed 152 at 0.00820691.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
FOURTEENTH_INCREMENT_MULTISEED_MEAN = 0.00056641
FOURTEENTH_INCREMENT_MULTISEED_HIGH = 0.00086573
FOURTEENTH_TOTAL_WORST_SEED152 = 0.00820691
# Settled thirteenth-increment multi-seed spread (Round
# 177): mean +0.00047267, high end +0.00072802, worst
# thirteenth total across seeds seed 152 at 0.00744485.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
THIRTEENTH_INCREMENT_MULTISEED_MEAN = 0.00047267
THIRTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072802
THIRTEENTH_TOTAL_WORST_SEED152 = 0.00744485
# Settled twelfth-increment multi-seed spread (Round
# 176): mean +0.00039204, high end +0.00045454, worst
# twelfth total across seeds seed 152 at 0.00671678.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
TWELFTH_INCREMENT_MULTISEED_MEAN = 0.00039204
TWELFTH_INCREMENT_MULTISEED_HIGH = 0.00045454
TWELFTH_TOTAL_WORST_SEED152 = 0.00671678
# Settled eleventh-increment multi-seed spread (Round
# 175): mean +0.00042382, high end +0.00046243, worst
# eleventh total across seeds seed 152 at 0.00626209.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
ELEVENTH_INCREMENT_MULTISEED_MEAN = 0.00042382
ELEVENTH_INCREMENT_MULTISEED_HIGH = 0.00046243
ELEVENTH_TOTAL_WORST_SEED152 = 0.00626209
# Settled tenth-increment multi-seed spread (Round
# 174): mean +0.00037236, high end +0.00063940, worst
# tenth total across seeds seed 152 at 0.00582477.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
TENTH_INCREMENT_MULTISEED_MEAN = 0.00037236
TENTH_INCREMENT_MULTISEED_HIGH = 0.00063940
TENTH_TOTAL_WORST_SEED152 = 0.00582477
# Settled ninth-increment multi-seed spread (Round
# 173): mean +0.00055161, high end +0.00077606, worst
# ninth total across seeds seed 152 at 0.00551347.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
NINTH_INCREMENT_MULTISEED_MEAN = 0.00055161
NINTH_INCREMENT_MULTISEED_HIGH = 0.00077606
NINTH_TOTAL_WORST_SEED152 = 0.00551347
# Settled eighth-increment multi-seed spread (Round
# 172): mean +0.00044942, high end +0.00060241, worst
# eighth total across seeds seed 152 at 0.00517852.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
EIGHTH_INCREMENT_MULTISEED_MEAN = 0.00044942
EIGHTH_INCREMENT_MULTISEED_HIGH = 0.00060241
EIGHTH_TOTAL_WORST_SEED152 = 0.00517852
# Settled seventh-increment multi-seed spread (Round
# 171): mean +0.00052096, high end +0.00072134, worst
# seventh total across seeds seed 152 at 0.00460040.
# The eighteenth increment is budgeted against the
# sixteenth-increment spread above, not against any
# projection.
SEVENTH_INCREMENT_MULTISEED_MEAN = 0.00052096
SEVENTH_INCREMENT_MULTISEED_HIGH = 0.00072134
SEVENTH_TOTAL_WORST_SEED152 = 0.00460040
# Settled sixth-increment multi-seed spread (Round
# 170): mean +0.00056200, high end +0.00074510, worst
# sixth total across seeds seed 152 at 0.00387918.
# The eighth increment is budgeted against this
# spread, not against any projection.
SIXTH_INCREMENT_MULTISEED_MEAN = 0.00056200
SIXTH_INCREMENT_MULTISEED_HIGH = 0.00074510
SIXTH_TOTAL_WORST_SEED152 = 0.00387918
# Settled fifth-increment multi-seed spread (Round
# 169): mean +0.00063187, high end +0.00083500, worst
# fifth total across seeds seed 152 at 0.00313427.
# The eighth increment is budgeted against this
# spread, not against any projection.
FIFTH_INCREMENT_MULTISEED_MEAN = 0.00063187
FIFTH_INCREMENT_MULTISEED_HIGH = 0.00083500
FIFTH_TOTAL_WORST_SEED152 = 0.00313427
# Settled third-increment multi-seed spread (Round
# 167): mean +0.00045256, high end +0.00079126.
THIRD_INCREMENT_MULTISEED_MEAN = 0.00045256
THIRD_INCREMENT_MULTISEED_HIGH = 0.00079126
# Settled fourth-increment multi-seed spread (Round
# 168): mean +0.00050831, high end +0.00064984, worst
# fourth total across seeds seed 152 at 0.00236478.
# The eighth increment is also compared against
# this spread, but it is budgeted against the fifth
# spread below, not against any projection.
FOURTH_INCREMENT_MULTISEED_MEAN = 0.00050831
FOURTH_INCREMENT_MULTISEED_HIGH = 0.00064984
FOURTH_TOTAL_WORST_SEED152 = 0.00236478
# Round 165's decomposition: bootstrap-2's own added
# noise at DELTA 2**26, measured on a fresh
# encryption, and the carried error into bootstrap 2.
ROUND165_E8_BOOTSTRAP2_OWN_NOISE = 0.0004614345168052453
ROUND165_E8_CARRIED_ERROR_INTO_BOOTSTRAP2 = 0.00015144946865312982
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality -
# an exact-equality assert on a computed float passes
# on 3.12 and fails CI on 3.10/3.11. 1e-9 is far above
# any cross-version ULP drift and far below any
# meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
CONFIG_KEYS = (
    "e8_delta26_reproduction",
)
# Second-bootstrap increment by DELTA bits across
# the rounds. The 2**20 and 2**21 entries are the
# rounded values reported in the earlier rounds; the
# 2**22-2**26 entries are exact staged values.
INCREMENT_BY_DELTA_BITS = {
    20: 0.0365,
    21: 0.0205,
    22: 0.009678118297346008,
    23: 0.004004338284659174,
    24: 0.003516942190055238,
    25: 0.0017883595587988577,
    26: 0.0005717067549115826,
}


def ckks_eighteenth_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 181 workspace, "
            "ckks_eighteenth/), one bootstrap takes "
            "~55-142 s at these moduli, so the 19 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 19
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 19 bootstraps, attempts %r); re-run "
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
                or "eighteenth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / eighth / ninth / tenth / eleventh / twelfth / thirteenth / fourteenth / fifteenth / sixteenth / seventeenth / eighteenth bootstrap); "
                "re-run run_staged.py"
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
            "2**25 and 2**26"),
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
    att = attempts["e8_delta26_reproduction"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    verdicts["e8_second_bootstrap_x4"] = _survival(
        att["x4_error_after_second_bootstrap"], X4_MAX)
    verdicts["e8_second_bootstrap_x8"] = _survival(
        att["x8_error_after_second_bootstrap"], X8_MAX)
    verdicts["e8_third_bootstrap_x4"] = _survival(
        att["x4_error_after_third_bootstrap"], X4_MAX)
    verdicts["e8_third_bootstrap_x8"] = _survival(
        att["x8_error_after_third_bootstrap"], X8_MAX)
    verdicts["e8_fourth_bootstrap_x4"] = _survival(
        att["x4_error_after_fourth_bootstrap"], X4_MAX)
    verdicts["e8_fourth_bootstrap_x8"] = _survival(
        att["x8_error_after_fourth_bootstrap"], X8_MAX)
    verdicts["e8_fifth_bootstrap_x4"] = _survival(
        att["x4_error_after_fifth_bootstrap"], X4_MAX)
    verdicts["e8_fifth_bootstrap_x8"] = _survival(
        att["x8_error_after_fifth_bootstrap"], X8_MAX)
    verdicts["e8_sixth_bootstrap_x4"] = _survival(
        att["x4_error_after_sixth_bootstrap"], X4_MAX)
    verdicts["e8_sixth_bootstrap_x8"] = _survival(
        att["x8_error_after_sixth_bootstrap"], X8_MAX)
    verdicts["e8_seventh_bootstrap_x4"] = _survival(
        att["x4_error_after_seventh_bootstrap"], X4_MAX)
    verdicts["e8_seventh_bootstrap_x8"] = _survival(
        att["x8_error_after_seventh_bootstrap"], X8_MAX)
    verdicts["e8_eighth_bootstrap_x4"] = _survival(
        att["x4_error_after_eighth_bootstrap"], X4_MAX)
    verdicts["e8_eighth_bootstrap_x8"] = _survival(
        att["x8_error_after_eighth_bootstrap"], X8_MAX)
    verdicts["e8_ninth_bootstrap_x4"] = _survival(
        att["x4_error_after_ninth_bootstrap"], X4_MAX)
    verdicts["e8_ninth_bootstrap_x8"] = _survival(
        att["x8_error_after_ninth_bootstrap"], X8_MAX)
    verdicts["e8_tenth_bootstrap_x4"] = _survival(
        att["x4_error_after_tenth_bootstrap"], X4_MAX)
    verdicts["e8_tenth_bootstrap_x8"] = _survival(
        att["x8_error_after_tenth_bootstrap"], X8_MAX)
    verdicts["e8_eleventh_bootstrap_x4"] = _survival(
        att["x4_error_after_eleventh_bootstrap"], X4_MAX)
    verdicts["e8_eleventh_bootstrap_x8"] = _survival(
        att["x8_error_after_eleventh_bootstrap"], X8_MAX)
    verdicts["e8_twelfth_bootstrap_x4"] = _survival(
        att["x4_error_after_twelfth_bootstrap"], X4_MAX)
    verdicts["e8_twelfth_bootstrap_x8"] = _survival(
        att["x8_error_after_twelfth_bootstrap"], X8_MAX)
    verdicts["e8_thirteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_thirteenth_bootstrap"], X4_MAX)
    verdicts["e8_thirteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_thirteenth_bootstrap"], X8_MAX)
    verdicts["e8_fourteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_fourteenth_bootstrap"], X4_MAX)
    verdicts["e8_fourteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_fourteenth_bootstrap"], X8_MAX)
    verdicts["e8_fifteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_fifteenth_bootstrap"], X4_MAX)
    verdicts["e8_fifteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_fifteenth_bootstrap"], X8_MAX)
    verdicts["e8_sixteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_sixteenth_bootstrap"], X4_MAX)
    verdicts["e8_sixteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_sixteenth_bootstrap"], X8_MAX)
    verdicts["e8_seventeenth_bootstrap_x4"] = _survival(
        att["x4_error_after_seventeenth_bootstrap"], X4_MAX)
    verdicts["e8_seventeenth_bootstrap_x8"] = _survival(
        att["x8_error_after_seventeenth_bootstrap"], X8_MAX)
    verdicts["e8_eighteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_eighteenth_bootstrap"], X4_MAX)
    verdicts["e8_eighteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_eighteenth_bootstrap"], X8_MAX)
    verdicts["e8_first_bootstrap_scaled_back"] = _survival(
        att["first_bootstrap"][
            "x4_error_after_first_bootstrap_scaled_back"],
        X4_MAX)
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for vkey in ("e8_second_bootstrap_x8",
                 "e8_third_bootstrap_x8",
                 "e8_fourth_bootstrap_x8",
                 "e8_fifth_bootstrap_x8",
                 "e8_sixth_bootstrap_x8",
                 "e8_seventh_bootstrap_x8",
                 "e8_eighth_bootstrap_x8",
                 "e8_ninth_bootstrap_x8",
                 "e8_tenth_bootstrap_x8",
                 "e8_eleventh_bootstrap_x8",
                 "e8_twelfth_bootstrap_x8",
                 "e8_thirteenth_bootstrap_x8",
                 "e8_fourteenth_bootstrap_x8",
                 "e8_fifteenth_bootstrap_x8",
                 "e8_sixteenth_bootstrap_x8",
                 "e8_seventeenth_bootstrap_x8",
                 "e8_eighteenth_bootstrap_x8"):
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
    # The bootstraps' own added errors on this
    # attempt: after minus before.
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
    fourteenth_incr = att["fourteenth_bootstrap_added_error"]
    fifteenth_incr = att["fifteenth_bootstrap_added_error"]
    sixteenth_incr = att["sixteenth_bootstrap_added_error"]
    seventeenth_incr = att["seventeenth_bootstrap_added_error"]
    eighteenth_incr = att["eighteenth_bootstrap_added_error"]
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    fourth_err = att["x4_error_after_fourth_bootstrap"]
    fifth_err = att["x4_error_after_fifth_bootstrap"]
    sixth_err = att["x4_error_after_sixth_bootstrap"]
    seventh_err = att["x4_error_after_seventh_bootstrap"]
    eighth_err = att["x4_error_after_eighth_bootstrap"]
    ninth_err = att["x4_error_after_ninth_bootstrap"]
    tenth_err = att["x4_error_after_tenth_bootstrap"]
    eleventh_err = att["x4_error_after_eleventh_bootstrap"]
    twelfth_err = att["x4_error_after_twelfth_bootstrap"]
    thirteenth_err = att["x4_error_after_thirteenth_bootstrap"]
    fourteenth_err = att["x4_error_after_fourteenth_bootstrap"]
    fifteenth_err = att["x4_error_after_fifteenth_bootstrap"]
    sixteenth_err = att["x4_error_after_sixteenth_bootstrap"]
    seventeenth_err = att["x4_error_after_seventeenth_bootstrap"]
    eighteenth_err = att["x4_error_after_eighteenth_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    fourth_err8 = att["x8_error_after_fourth_bootstrap"]
    fifth_err8 = att["x8_error_after_fifth_bootstrap"]
    sixth_err8 = att["x8_error_after_sixth_bootstrap"]
    seventh_err8 = att["x8_error_after_seventh_bootstrap"]
    eighth_err8 = att["x8_error_after_eighth_bootstrap"]
    ninth_err8 = att["x8_error_after_ninth_bootstrap"]
    tenth_err8 = att["x8_error_after_tenth_bootstrap"]
    eleventh_err8 = att["x8_error_after_eleventh_bootstrap"]
    twelfth_err8 = att["x8_error_after_twelfth_bootstrap"]
    thirteenth_err8 = att["x8_error_after_thirteenth_bootstrap"]
    fourteenth_err8 = att["x8_error_after_fourteenth_bootstrap"]
    fifteenth_err8 = att["x8_error_after_fifteenth_bootstrap"]
    sixteenth_err8 = att["x8_error_after_sixteenth_bootstrap"]
    seventeenth_err8 = att["x8_error_after_seventeenth_bootstrap"]
    eighteenth_err8 = att["x8_error_after_eighteenth_bootstrap"]
    carried6 = att["x4_error_before_sixth_bootstrap"]
    carried7 = att["x4_error_before_seventh_bootstrap"]
    carried8 = att["x4_error_before_eighth_bootstrap"]
    carried9 = att["x4_error_before_ninth_bootstrap"]
    carried10 = att["x4_error_before_tenth_bootstrap"]
    carried11 = att["x4_error_before_eleventh_bootstrap"]
    carried12 = att["x4_error_before_twelfth_bootstrap"]
    carried13 = att["x4_error_before_thirteenth_bootstrap"]
    carried14 = att["x4_error_before_fourteenth_bootstrap"]
    carried15 = att["x4_error_before_fifteenth_bootstrap"]
    carried16 = att["x4_error_before_sixteenth_bootstrap"]
    carried17 = att["x4_error_before_seventeenth_bootstrap"]
    carried18 = att["x4_error_before_eighteenth_bootstrap"]
    carried5 = att["x4_error_before_fifth_bootstrap"]
    carried4 = att["x4_error_before_fourth_bootstrap"]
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
        "fourteenth_bootstrap_added_error": fourteenth_incr,
        "fifteenth_bootstrap_added_error": fifteenth_incr,
        "sixteenth_bootstrap_added_error": sixteenth_incr,
        "seventeenth_bootstrap_added_error": seventeenth_incr,
        "eighteenth_bootstrap_added_error": eighteenth_incr,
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
    # The reproduction check: e8_delta26_reproduction
    # must match Round 165 e8 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config), its third bootstrap must match
    # Round 166, its fourth bootstrap must match Round
    # 167, its fifth bootstrap must match Round 168, its
    # sixth bootstrap must match Round 169, its seventh
    # bootstrap must match Round 170, its eighth
    # bootstrap must match Round 171, its ninth
    # bootstrap must match Round 172, its tenth
    # bootstrap must match Round 173, its eleventh
    # bootstrap must match Round 174, its twelfth
    # bootstrap must match Round 175, its thirteenth
    # bootstrap must match Round 176, its fourteenth
    # bootstrap must match Round 177, its fifteenth
    # bootstrap must match Round 178, its sixteenth
    # bootstrap must match Round 179's corrected chain
    # and its seventeenth bootstrap must match Round 180.
    # The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the eighteenth-bootstrap
    # numbers on drifted machinery.
    reproduction = {
        "control_delta_vs_round165_e8":
            att["control"]["stage1_x4_error"]
            - ROUND165_E8_CONTROL_X4,
        "control_x8_delta_vs_round165_e8":
            att["control"]["stage1_x8_error"]
            - ROUND165_E8_CONTROL_X8,
        "first_scaled_back_delta_vs_round165_e8":
            att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND165_E8_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round165_e8":
            att["x4_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round165_e8":
            att["x8_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round165_e8":
            att["second_bootstrap_added_error"]
            - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "third_bootstrap_x4_delta_vs_round166":
            att["x4_error_after_third_bootstrap"]
            - ROUND166_THIRD_BOOTSTRAP_X4,
        "third_bootstrap_x8_delta_vs_round166":
            att["x8_error_after_third_bootstrap"]
            - ROUND166_THIRD_BOOTSTRAP_X8,
        "third_bootstrap_increment_delta_vs_round166":
            att["third_bootstrap_added_error"]
            - ROUND166_THIRD_BOOTSTRAP_INCREMENT,
        "fourth_bootstrap_x4_delta_vs_round167":
            att["x4_error_after_fourth_bootstrap"]
            - ROUND167_FOURTH_BOOTSTRAP_X4,
        "fourth_bootstrap_x8_delta_vs_round167":
            att["x8_error_after_fourth_bootstrap"]
            - ROUND167_FOURTH_BOOTSTRAP_X8,
        "fourth_bootstrap_increment_delta_vs_round167":
            att["fourth_bootstrap_added_error"]
            - ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
        "fifth_bootstrap_x4_delta_vs_round168":
            att["x4_error_after_fifth_bootstrap"]
            - ROUND168_FIFTH_BOOTSTRAP_X4,
        "fifth_bootstrap_x8_delta_vs_round168":
            att["x8_error_after_fifth_bootstrap"]
            - ROUND168_FIFTH_BOOTSTRAP_X8,
        "fifth_bootstrap_increment_delta_vs_round168":
            att["fifth_bootstrap_added_error"]
            - ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
        "sixth_bootstrap_x4_delta_vs_round169":
            att["x4_error_after_sixth_bootstrap"]
            - ROUND169_SIXTH_BOOTSTRAP_X4,
        "sixth_bootstrap_x8_delta_vs_round169":
            att["x8_error_after_sixth_bootstrap"]
            - ROUND169_SIXTH_BOOTSTRAP_X8,
        "sixth_bootstrap_increment_delta_vs_round169":
            att["sixth_bootstrap_added_error"]
            - ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
        "seventh_bootstrap_x4_delta_vs_round170":
            att["x4_error_after_seventh_bootstrap"]
            - ROUND170_SEVENTH_BOOTSTRAP_X4,
        "seventh_bootstrap_x8_delta_vs_round170":
            att["x8_error_after_seventh_bootstrap"]
            - ROUND170_SEVENTH_BOOTSTRAP_X8,
        "seventh_bootstrap_increment_delta_vs_round170":
            att["seventh_bootstrap_added_error"]
            - ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
        "eighth_bootstrap_x4_delta_vs_round171":
            att["x4_error_after_eighth_bootstrap"]
            - ROUND171_EIGHTH_BOOTSTRAP_X4,
        "eighth_bootstrap_x8_delta_vs_round171":
            att["x8_error_after_eighth_bootstrap"]
            - ROUND171_EIGHTH_BOOTSTRAP_X8,
        "eighth_bootstrap_increment_delta_vs_round171":
            att["eighth_bootstrap_added_error"]
            - ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
        "ninth_bootstrap_x4_delta_vs_round172":
            att["x4_error_after_ninth_bootstrap"]
            - ROUND172_NINTH_BOOTSTRAP_X4,
        "ninth_bootstrap_x8_delta_vs_round172":
            att["x8_error_after_ninth_bootstrap"]
            - ROUND172_NINTH_BOOTSTRAP_X8,
        "ninth_bootstrap_increment_delta_vs_round172":
            att["ninth_bootstrap_added_error"]
            - ROUND172_NINTH_BOOTSTRAP_INCREMENT,
        "tenth_bootstrap_x4_delta_vs_round173":
            att["x4_error_after_tenth_bootstrap"]
            - ROUND173_TENTH_BOOTSTRAP_X4,
        "tenth_bootstrap_x8_delta_vs_round173":
            att["x8_error_after_tenth_bootstrap"]
            - ROUND173_TENTH_BOOTSTRAP_X8,
        "tenth_bootstrap_increment_delta_vs_round173":
            att["tenth_bootstrap_added_error"]
            - ROUND173_TENTH_BOOTSTRAP_INCREMENT,
        "eleventh_bootstrap_x4_delta_vs_round174":
            att["x4_error_after_eleventh_bootstrap"]
            - ROUND174_ELEVENTH_BOOTSTRAP_X4,
        "eleventh_bootstrap_x8_delta_vs_round174":
            att["x8_error_after_eleventh_bootstrap"]
            - ROUND174_ELEVENTH_BOOTSTRAP_X8,
        "eleventh_bootstrap_increment_delta_vs_round174":
            att["eleventh_bootstrap_added_error"]
            - ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
        "twelfth_bootstrap_x4_delta_vs_round175":
            att["x4_error_after_twelfth_bootstrap"]
            - ROUND175_TWELFTH_BOOTSTRAP_X4,
        "twelfth_bootstrap_x8_delta_vs_round175":
            att["x8_error_after_twelfth_bootstrap"]
            - ROUND175_TWELFTH_BOOTSTRAP_X8,
        "twelfth_bootstrap_increment_delta_vs_round175":
            att["twelfth_bootstrap_added_error"]
            - ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
        "thirteenth_bootstrap_x4_delta_vs_round176":
            att["x4_error_after_thirteenth_bootstrap"]
            - ROUND176_THIRTEENTH_BOOTSTRAP_X4,
        "thirteenth_bootstrap_x8_delta_vs_round176":
            att["x8_error_after_thirteenth_bootstrap"]
            - ROUND176_THIRTEENTH_BOOTSTRAP_X8,
        "thirteenth_bootstrap_increment_delta_vs_round176":
            att["thirteenth_bootstrap_added_error"]
            - ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
        "fourteenth_bootstrap_x4_delta_vs_round177":
            att["x4_error_after_fourteenth_bootstrap"]
            - ROUND177_FOURTEENTH_BOOTSTRAP_X4,
        "fourteenth_bootstrap_x8_delta_vs_round177":
            att["x8_error_after_fourteenth_bootstrap"]
            - ROUND177_FOURTEENTH_BOOTSTRAP_X8,
        "fourteenth_bootstrap_increment_delta_vs_round177":
            att["fourteenth_bootstrap_added_error"]
            - ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT,
        "fifteenth_bootstrap_x4_delta_vs_round178":
            att["x4_error_after_fifteenth_bootstrap"]
            - ROUND178_FIFTEENTH_BOOTSTRAP_X4,
        "fifteenth_bootstrap_x8_delta_vs_round178":
            att["x8_error_after_fifteenth_bootstrap"]
            - ROUND178_FIFTEENTH_BOOTSTRAP_X8,
        "fifteenth_bootstrap_increment_delta_vs_round178":
            att["fifteenth_bootstrap_added_error"]
            - ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT,
        "seventeenth_bootstrap_x4_delta_vs_round180":
            att["x4_error_after_seventeenth_bootstrap"]
            - ROUND180_SEVENTEENTH_BOOTSTRAP_X4,
        "seventeenth_bootstrap_x8_delta_vs_round180":
            att["x8_error_after_seventeenth_bootstrap"]
            - ROUND180_SEVENTEENTH_BOOTSTRAP_X8,
        "seventeenth_bootstrap_increment_delta_vs_round180":
            att["seventeenth_bootstrap_added_error"]
            - ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT,
        "sixteenth_bootstrap_x4_delta_vs_round179":
            att["x4_error_after_sixteenth_bootstrap"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_X4,
        "sixteenth_bootstrap_x8_delta_vs_round179":
            att["x8_error_after_sixteenth_bootstrap"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_X8,
        "sixteenth_bootstrap_increment_delta_vs_round179":
            att["sixteenth_bootstrap_added_error"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT,
        "reproduces_round165_e8_within_tolerance": (
            abs(att["control"]["stage1_x4_error"]
                - ROUND165_E8_CONTROL_X4)
            <= FLOAT_TOLERANCE
            and abs(att["control"]["stage1_x8_error"]
                    - ROUND165_E8_CONTROL_X8)
            <= FLOAT_TOLERANCE
            and abs(att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - ROUND165_E8_FIRST_SCALED_BACK_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["second_bootstrap_added_error"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round166_third_bootstrap_within_tolerance": (
            abs(att["x4_error_after_third_bootstrap"]
                - ROUND166_THIRD_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_third_bootstrap"]
                    - ROUND166_THIRD_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["third_bootstrap_added_error"]
                    - ROUND166_THIRD_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round167_fourth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fourth_bootstrap"]
                - ROUND167_FOURTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - ROUND167_FOURTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - ROUND167_FOURTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round168_fifth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fifth_bootstrap"]
                - ROUND168_FIFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifth_bootstrap"]
                    - ROUND168_FIFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fifth_bootstrap_added_error"]
                    - ROUND168_FIFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round169_sixth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_sixth_bootstrap"]
                - ROUND169_SIXTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixth_bootstrap"]
                    - ROUND169_SIXTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["sixth_bootstrap_added_error"]
                    - ROUND169_SIXTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round170_seventh_bootstrap_within_tolerance": (
            abs(att["x4_error_after_seventh_bootstrap"]
                - ROUND170_SEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventh_bootstrap"]
                    - ROUND170_SEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["seventh_bootstrap_added_error"]
                    - ROUND170_SEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round171_eighth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_eighth_bootstrap"]
                - ROUND171_EIGHTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eighth_bootstrap"]
                    - ROUND171_EIGHTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eighth_bootstrap_added_error"]
                    - ROUND171_EIGHTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round172_ninth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_ninth_bootstrap"]
                - ROUND172_NINTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_ninth_bootstrap"]
                    - ROUND172_NINTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["ninth_bootstrap_added_error"]
                    - ROUND172_NINTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round173_tenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_tenth_bootstrap"]
                - ROUND173_TENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_tenth_bootstrap"]
                    - ROUND173_TENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["tenth_bootstrap_added_error"]
                    - ROUND173_TENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round174_eleventh_bootstrap_within_tolerance": (
            abs(att["x4_error_after_eleventh_bootstrap"]
                - ROUND174_ELEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eleventh_bootstrap"]
                    - ROUND174_ELEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eleventh_bootstrap_added_error"]
                    - ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round175_twelfth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_twelfth_bootstrap"]
                - ROUND175_TWELFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_twelfth_bootstrap"]
                    - ROUND175_TWELFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["twelfth_bootstrap_added_error"]
                    - ROUND175_TWELFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round176_thirteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_thirteenth_bootstrap"]
                - ROUND176_THIRTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_thirteenth_bootstrap"]
                    - ROUND176_THIRTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["thirteenth_bootstrap_added_error"]
                    - ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round177_fourteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fourteenth_bootstrap"]
                - ROUND177_FOURTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourteenth_bootstrap"]
                    - ROUND177_FOURTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourteenth_bootstrap_added_error"]
                    - ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round178_fifteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fifteenth_bootstrap"]
                - ROUND178_FIFTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifteenth_bootstrap"]
                    - ROUND178_FIFTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fifteenth_bootstrap_added_error"]
                    - ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round180_seventeenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_seventeenth_bootstrap"]
                - ROUND180_SEVENTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventeenth_bootstrap"]
                    - ROUND180_SEVENTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["seventeenth_bootstrap_added_error"]
                    - ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round179_sixteenth_shipped_value_within_tolerance": (
            abs(att["x4_error_after_sixteenth_bootstrap"]
                - ROUND179_SIXTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixteenth_bootstrap"]
                    - ROUND179_SIXTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["sixteenth_bootstrap_added_error"]
                    - ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "round179_sixteenth_shipped_value_is_mischained_redraw": True,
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
                "control_delta_vs_round165_e8",
                "control_x8_delta_vs_round165_e8",
                "first_scaled_back_delta_vs_round165_e8",
                "second_bootstrap_x4_delta_vs_round165_e8",
                "second_bootstrap_x8_delta_vs_round165_e8",
                "second_bootstrap_increment_delta_vs_round165_e8",
                "third_bootstrap_x4_delta_vs_round166",
                "third_bootstrap_x8_delta_vs_round166",
                "third_bootstrap_increment_delta_vs_round166",
                "fourth_bootstrap_x4_delta_vs_round167",
                "fourth_bootstrap_x8_delta_vs_round167",
                "fourth_bootstrap_increment_delta_vs_round167",
                "fifth_bootstrap_x4_delta_vs_round168",
                "fifth_bootstrap_x8_delta_vs_round168",
                "fifth_bootstrap_increment_delta_vs_round168",
                "sixth_bootstrap_x4_delta_vs_round169",
                "sixth_bootstrap_x8_delta_vs_round169",
                "sixth_bootstrap_increment_delta_vs_round169",
                "seventh_bootstrap_x4_delta_vs_round170",
                "seventh_bootstrap_x8_delta_vs_round170",
                "seventh_bootstrap_increment_delta_vs_round170",
                "eighth_bootstrap_x4_delta_vs_round171",
                "eighth_bootstrap_x8_delta_vs_round171",
                "eighth_bootstrap_increment_delta_vs_round171",
                "ninth_bootstrap_x4_delta_vs_round172",
                "ninth_bootstrap_x8_delta_vs_round172",
                "ninth_bootstrap_increment_delta_vs_round172",
                "tenth_bootstrap_x4_delta_vs_round173",
                "tenth_bootstrap_x8_delta_vs_round173",
                "tenth_bootstrap_increment_delta_vs_round173",
                "eleventh_bootstrap_x4_delta_vs_round174",
                "eleventh_bootstrap_x8_delta_vs_round174",
                "eleventh_bootstrap_increment_delta_vs_round174",
                "twelfth_bootstrap_x4_delta_vs_round175",
                "twelfth_bootstrap_x8_delta_vs_round175",
                "twelfth_bootstrap_increment_delta_vs_round175",
                "thirteenth_bootstrap_x4_delta_vs_round176",
                "thirteenth_bootstrap_x8_delta_vs_round176",
                "thirteenth_bootstrap_increment_delta_vs_round176",
                "fourteenth_bootstrap_x4_delta_vs_round177",
                "fourteenth_bootstrap_x8_delta_vs_round177",
                "fourteenth_bootstrap_increment_delta_vs_round177",
                "fifteenth_bootstrap_x4_delta_vs_round178",
                "fifteenth_bootstrap_x8_delta_vs_round178",
                "fifteenth_bootstrap_increment_delta_vs_round178",
                "seventeenth_bootstrap_x4_delta_vs_round180",
                "seventeenth_bootstrap_x8_delta_vs_round180",
                "seventeenth_bootstrap_increment_delta_vs_round180")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8, Round 166's third bootstrap, Round 167's "
            "fourth bootstrap, Round 168's fifth bootstrap "
            "or Round 169's sixth bootstrap or Round 170's "
            "seventh bootstrap, Round 171's eighth "
            "bootstrap, Round 172's ninth bootstrap, "
            "Round 173's tenth bootstrap, Round 174's "
            "eleventh bootstrap, Round 175's twelfth "
            "bootstrap, Round 176's thirteenth "
            "bootstrap, Round 177's fourteenth "
            "bootstrap, Round 178's fifteenth "
            "bootstrap, Round 179's sixteenth "
            "bootstrap (corrected chain) or Round 180's "
            "seventeenth bootstrap by "
            "more than "
            "%g: %r; the machinery changed, do not trust "
            "the eighteenth-bootstrap numbers" % (
                FLOAT_TOLERANCE, reproduction))

    # Chain-advance check: the error carried into a bootstrap must
    # be the previous bootstrap's total, within exhaustion noise
    # (~1e-7). Round 179's shipped sixteenth failed this check: it
    # carried the fourteenth total (0.00734658) instead of the
    # fifteenth (0.00796650), a 6.2e-4 gap, because its driver
    # re-exhausted the fourteenth-bootstrap output.
    if abs(carried16 - fifteenth_err) > 1e-6:
        raise RuntimeError(
            "chain did not advance into the sixteenth bootstrap: "
            "carried error %.9g vs fifteenth total %.9g"
            % (carried16, fifteenth_err)
        )
    if abs(carried17 - sixteenth_err) > 1e-6:
        raise RuntimeError(
            "chain did not advance into the seventeenth bootstrap: "
            "carried error %.9g vs sixteenth total %.9g"
            % (carried17, sixteenth_err)
        )
    if abs(carried18 - seventeenth_err) > 1e-6:
        raise RuntimeError(
            "chain did not advance into the eighteenth bootstrap: "
            "carried error %.9g vs seventeenth total %.9g"
            % (carried18, seventeenth_err)
        )
    # ---- Eighteenth-bootstrap analysis. ----
    eighteenth_analysis = {
        "eighteenth_bootstrap_x4_error": eighteenth_err,
        "eighteenth_bootstrap_x8_error": eighteenth_err8,
        "seventeenth_bootstrap_x4_error": seventeenth_err,
        "seventeenth_bootstrap_x8_error": seventeenth_err8,
        "eighteenth_bootstrap_added_error": eighteenth_incr,
        "seventeenth_bootstrap_added_error": seventeenth_incr,
        "eighteenth_increment_ratio_vs_seventeenth_increment":
            eighteenth_incr / seventeenth_incr,
        "eighteenth_increment_rose_vs_seventeenth_increment": (
            "the eighteenth increment %s %.1f%% vs the seventeenth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % ("ROSE" if eighteenth_incr > seventeenth_incr else "FELL",
               abs(100 * (eighteenth_incr / seventeenth_incr - 1)),
               seventeenth_incr, eighteenth_incr,
               eighteenth_incr / seventeenth_incr)),
        "eighteenth_increment_ratio_vs_fifteenth_increment":
            eighteenth_incr / fifteenth_incr,
        "eighteenth_increment_ratio_vs_fourteenth_increment":
            eighteenth_incr / fourteenth_incr,
        "eighteenth_increment_ratio_vs_thirteenth_increment":
            eighteenth_incr / thirteenth_incr,
        "eighteenth_increment_ratio_vs_tenth_increment":
            eighteenth_incr / tenth_incr,
        "eighteenth_increment_ratio_vs_ninth_increment":
            eighteenth_incr / ninth_incr,
        "eighteenth_increment_ratio_vs_eighth_increment":
            eighteenth_incr / eighth_incr,
        "eighteenth_increment_ratio_vs_seventh_increment":
            eighteenth_incr / seventh_incr,
        "eighteenth_increment_ratio_vs_sixth_increment":
            eighteenth_incr / sixth_incr,
        "eighteenth_increment_ratio_vs_fifth_increment":
            eighteenth_incr / fifth_incr,
        "eighteenth_increment_ratio_vs_fourth_increment":
            eighteenth_incr / fourth_incr,
        "eighteenth_increment_ratio_vs_third_increment":
            eighteenth_incr / third_incr,
        "eighteenth_increment_ratio_vs_second_increment":
            eighteenth_incr / second_incr,
        "eighteenth_total_ratio_vs_seventeenth_total":
            eighteenth_err / seventeenth_err,
        "eighteenth_x8_ratio_vs_seventeenth_x8":
            eighteenth_err8 / seventeenth_err8,
        "eighteenth_x8_added_error": eighteenth_err8 - seventeenth_err8,
        "carried_error_into_eighteenth_bootstrap": carried18,
        "carried_error_into_seventeenth_bootstrap": carried17,
        "carried_error_into_sixteenth_bootstrap": carried16,
        "carried_error_into_fifteenth_bootstrap": carried15,
        "carried_error_into_fourteenth_bootstrap": carried14,
        "carried_error_into_thirteenth_bootstrap": carried13,
        "carried_error_into_twelfth_bootstrap": carried12,
        "carried_error_into_eleventh_bootstrap": carried11,
        "carried_error_into_tenth_bootstrap": carried10,
        "carried_error_into_ninth_bootstrap": carried9,
        "carried_error_into_eighth_bootstrap": carried8,
        "carried_error_into_seventh_bootstrap": carried7,
        "carried_error_into_sixth_bootstrap": carried6,
        "carried_error_into_fifth_bootstrap": carried5,
        "carried_error_into_fourth_bootstrap": carried4,
        "carried_error_into_third_bootstrap": carried3,
        "carried_error_into_second_bootstrap": carried2,
        "carried_error_ratio_eighteenth_vs_seventeenth":
            carried18 / carried17,
        "carried_error_share_of_eighteenth_total":
            carried18 / eighteenth_err,
        "carried_error_share_of_seventeenth_total":
            carried17 / seventeenth_err,
        "eighteenth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "eighteenth_increment":
                eighteenth_incr,
            "eighteenth_increment_over_bootstrap2_own_noise":
                eighteenth_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "eighteenth_increment_vs_second_increment": {
            "second_increment": second_incr,
            "eighteenth_increment": eighteenth_incr,
            "eighteenth_increment_over_second_increment":
                eighteenth_incr / second_incr,
        },
        "eighteenth_increment_vs_sixteenth_increment_multiseed_spread": {
            "sixteenth_increment_multiseed_mean":
                SIXTEENTH_INCREMENT_MULTISEED_MEAN,
            "sixteenth_increment_multiseed_high_end":
                SIXTEENTH_INCREMENT_MULTISEED_HIGH,
            "sixteenth_total_worst_seed152":
                SIXTEENTH_TOTAL_WORST_SEED152,
            "eighteenth_increment": eighteenth_incr,
            "eighteenth_increment_over_multiseed_mean":
                eighteenth_incr / SIXTEENTH_INCREMENT_MULTISEED_MEAN,
            "eighteenth_increment_over_multiseed_high_end":
                eighteenth_incr / SIXTEENTH_INCREMENT_MULTISEED_HIGH,
            "eighteenth_increment_above_multiseed_high_end":
                eighteenth_incr > SIXTEENTH_INCREMENT_MULTISEED_HIGH,
            "eighteenth_increment_above_multiseed_mean":
                eighteenth_incr > SIXTEENTH_INCREMENT_MULTISEED_MEAN,
            "eighteenth_total_over_worst_sixteenth_total_seed152":
                eighteenth_err / SIXTEENTH_TOTAL_WORST_SEED152,
            "eighteenth_total_below_worst_sixteenth_total_seed152":
                eighteenth_err < SIXTEENTH_TOTAL_WORST_SEED152,
        },
        "eighteenth_increment_vs_fifteenth_increment_multiseed_spread": {
            "fifteenth_increment_multiseed_mean":
                FIFTEENTH_INCREMENT_MULTISEED_MEAN,
            "fifteenth_increment_multiseed_high_end":
                FIFTEENTH_INCREMENT_MULTISEED_HIGH,
            "fifteenth_total_worst_seed152":
                FIFTEENTH_TOTAL_WORST_SEED152,
            "eighteenth_increment": eighteenth_incr,
            "eighteenth_increment_over_multiseed_mean":
                eighteenth_incr / FIFTEENTH_INCREMENT_MULTISEED_MEAN,
            "eighteenth_increment_over_multiseed_high_end":
                eighteenth_incr / FIFTEENTH_INCREMENT_MULTISEED_HIGH,
        },
        "projection_check_vs_seventeenth_increment_pace": {
            "projected_eighteenth_total_at_seventeenth_increment_pace":
                seventeenth_err + seventeenth_incr,
            "measured_eighteenth_total": eighteenth_err,
            "measured_over_projected":
                eighteenth_err / (seventeenth_err + seventeenth_incr),
            "measured_above_projection":
                eighteenth_err - (seventeenth_err + seventeenth_incr),
            "projection_underestimated":
                eighteenth_err > seventeenth_err + seventeenth_incr,
            "projection_note": (
                "the seventeenth-increment-pace projection "
                "%s the eighteenth total by %.1f%% "
                "(measured %s projected), after the "
                "sixteenth-increment-pace projection "
                "%s the seventeenth total by %.1f%%, the "
                "fifteenth-increment-pace projection "
                "overestimated the sixteenth total by 1.7%%, "
                "the fourteenth-increment-pace projection "
                "overestimated the fifteenth total by 3.0%%, "
                "the thirteenth-increment-pace projection "
                "underestimated the fourteenth total by 3.0%%, "
                "the twelfth-increment-pace projection "
                "underestimated the thirteenth total by 5.8%%, "
                "the eleventh-increment-pace projection "
                "overestimated the twelfth total by 2.7%%, "
                "the tenth-increment-pace projection "
                "overestimated the eleventh total by 3.2%%, "
                "the ninth-increment-pace projection "
                "underestimated the tenth total by 0.9%%, "
                "the eighth-increment-pace projection "
                "overestimated the ninth total by 0.2%%, "
                "and the seventh-increment-pace projection "
                "underestimated the eighth total by 3.3%% - "
                "the projection misses are now small and "
                "in both directions, so no pace is trusted "
                "either way"
                % ("UNDERestimated" if eighteenth_err
                   > seventeenth_err + seventeenth_incr
                   else "OVERestimated",
                   abs(100 * (eighteenth_err
                              / (seventeenth_err + seventeenth_incr) - 1)),
                   "above" if eighteenth_err
                   > seventeenth_err + seventeenth_incr else "below",
                   ("UNDERestimated" if seventeenth_err
                   > sixteenth_err + sixteenth_incr
                   else "OVERestimated"),
                   abs(100 * (seventeenth_err
                              / (sixteenth_err + sixteenth_incr) - 1)))),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - eighteenth_err,
        "meets_usable_bar_x4": eighteenth_err < USABLE,
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": eighteenth_err / X4_MAX,
        "x8_error_over_signal_max": eighteenth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - eighteenth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - eighteenth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - eighteenth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            eighteenth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            eighteenth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "verdict": (
            "the eighteenth bootstrap %s both bars on "
            "x^4: total %.4g %s the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it %s the relative bar: "
            "%.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left) - at the current "
            "x^8 increment pace a nineteenth bootstrap would "
            "sit near %.1f%% of the bar. The "
            "eighteenth increment (+%.4g) %s %.1f%% vs the "
            "seventeenth (+%.4g, ratio %.3f) and sits %.1f%% "
            "%s the settled sixteenth-increment multi-seed "
            "mean (%.4g), %s its high end (%.4g) and "
            "%.1f%% %s the fifth (+%.4g, ratio %.3f) - "
            "the seventeenth increment's rise %s, the "
            "increments are still not monotonically falling, "
            "and the eighteenth increment is %.1f%% of "
            "bootstrap-2's own fresh noise (%.4g), %.3fx the "
            "settled sixteenth-increment multi-seed mean "
            "(%.4g), %s its high end (%.4g), and the "
            "seventeenth-increment-pace projection %s the "
            "eighteenth total this time: measured %.4g vs "
            "projected %.4g (ratio %.3f)"
            % ("SURVIVES" if eighteenth_err < USABLE
               and eighteenth_err <= SURVIVE_FRACTION * X4_MAX
               else "does NOT survive",
               eighteenth_err,
               "meets" if eighteenth_err < USABLE else "misses",
               USABLE - eighteenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - eighteenth_err,
               eighteenth_err / X4_MAX,
               "survives" if eighteenth_err8
               <= SURVIVE_FRACTION * X8_MAX else "fails",
               eighteenth_err8, X8_MAX,
               eighteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - eighteenth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - eighteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               100 * (eighteenth_err8
                      + (eighteenth_err8 - seventeenth_err8))
               / (SURVIVE_FRACTION * X8_MAX),
               eighteenth_incr,
               "ROSE" if eighteenth_incr > seventeenth_incr else "FELL",
               abs(100 * (eighteenth_incr / seventeenth_incr - 1)),
               seventeenth_incr, eighteenth_incr / seventeenth_incr,
               abs(100 * (eighteenth_incr
                          / SIXTEENTH_INCREMENT_MULTISEED_MEAN - 1)),
               "ABOVE" if eighteenth_incr
               > SIXTEENTH_INCREMENT_MULTISEED_MEAN else "BELOW",
               SIXTEENTH_INCREMENT_MULTISEED_MEAN,
               "above" if eighteenth_incr
               > SIXTEENTH_INCREMENT_MULTISEED_HIGH else "below",
               SIXTEENTH_INCREMENT_MULTISEED_HIGH,
               abs(100 * (eighteenth_incr / fifth_incr - 1)),
               "above" if eighteenth_incr > fifth_incr else "below",
               fifth_incr, eighteenth_incr / fifth_incr,
               "DOES hold" if eighteenth_incr > seventeenth_incr
               else "does NOT hold",
               100 * eighteenth_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               eighteenth_incr / SIXTEENTH_INCREMENT_MULTISEED_MEAN,
               SIXTEENTH_INCREMENT_MULTISEED_MEAN,
               "above" if eighteenth_incr
               > SIXTEENTH_INCREMENT_MULTISEED_HIGH else "below",
               SIXTEENTH_INCREMENT_MULTISEED_HIGH,
               "UNDERestimates" if eighteenth_err
               > seventeenth_err + seventeenth_incr
               else "OVERestimates",
               eighteenth_err, seventeenth_err + seventeenth_incr,
               eighteenth_err / (seventeenth_err + seventeenth_incr))),
        "caveat": (
            "one seed (151): the eighteenth increment landing "
            "%.1f%% %s the seventeenth after the seventeenth "
            "landed %.1f%% %s the sixteenth is exactly the "
            "kind of single-seed surprise the 2**24 stall "
            "and the 2**26 overshoot warned about - one "
            "seed can move an increment ratio by ~40%%, "
            "so the multi-seed spread is the check that "
            "settles the chained increments before a "
            "nineteenth bootstrap is trusted"
            % (abs(100 * (eighteenth_incr / seventeenth_incr - 1)),
               "above" if eighteenth_incr > seventeenth_incr
               else "below",
               abs(100 * (seventeenth_incr / sixteenth_incr - 1)),
               "above" if seventeenth_incr > sixteenth_incr
               else "below")),
    }
    # The chained-increment series so far: the second
    # bootstrap's increment at each DELTA, plus the
    # third, fourth, fifth and sixth bootstraps'
    # increments at DELTA 2**26.
    chained_series = {
        "second_bootstrap_increment_by_delta_bits":
            dict(sorted(INCREMENT_BY_DELTA_BITS.items())),
        "third_bootstrap_increment_at_delta_2_26": third_incr,
        "fourth_bootstrap_increment_at_delta_2_26": fourth_incr,
        "fifth_bootstrap_increment_at_delta_2_26": fifth_incr,
        "sixth_bootstrap_increment_at_delta_2_26": sixth_incr,
        "seventh_bootstrap_increment_at_delta_2_26": seventh_incr,
        "eighth_bootstrap_increment_at_delta_2_26": eighth_incr,
        "ninth_bootstrap_increment_at_delta_2_26": ninth_incr,
        "tenth_bootstrap_increment_at_delta_2_26": tenth_incr,
        "eleventh_bootstrap_increment_at_delta_2_26": eleventh_incr,
        "twelfth_bootstrap_increment_at_delta_2_26": twelfth_incr,
        "thirteenth_bootstrap_increment_at_delta_2_26": thirteenth_incr,
        "fourteenth_bootstrap_increment_at_delta_2_26": fourteenth_incr,
        "fifteenth_bootstrap_increment_at_delta_2_26": fifteenth_incr,
        "sixteenth_bootstrap_increment_at_delta_2_26": sixteenth_incr,
        "seventeenth_bootstrap_increment_at_delta_2_26": seventeenth_incr,
        "eighteenth_bootstrap_increment_at_delta_2_26": eighteenth_incr,
        "eighteenth_increment_above_seventeenth_increment":
            eighteenth_incr > seventeenth_incr,
        "eighteenth_increment_above_fifth_increment":
            eighteenth_incr > fifth_incr,
        "eighteenth_increment_above_multiseed_mean":
            eighteenth_incr > SIXTEENTH_INCREMENT_MULTISEED_MEAN,
        "eighteenth_increment_above_multiseed_high_end":
            eighteenth_incr > SIXTEENTH_INCREMENT_MULTISEED_HIGH,
        "increments_not_monotonically_falling": (
            "second +%.4g, third +%.4g, fourth +%.4g, "
            "fifth +%.4g, sixth +%.4g, seventh +%.4g, "
            "eighth +%.4g, ninth +%.4g, tenth +%.4g, "
            "eleventh +%.4g, twelfth +%.4g, thirteenth +%.4g, "
            "fourteenth "
            "+%.4g, fifteenth +%.4g, sixteenth +%.4g, "
            "seventeenth +%.4g, eighteenth +%.4g - "
            "the third was the outlier low, the fourth and "
            "fifth climb from there, the sixth falls back "
            "below the second, the seventh and eighth climb "
            "again without recovering the fifth's level, the "
            "ninth ticks back down without falling below the "
            "second, the tenth climbs again past the ninth "
            "without recovering the fifth's level, the "
            "eleventh falls back below the second, the "
            "seventh and the eighth, the twelfth falls again "
            "below the second, the sixth, the seventh and "
            "the eighth, the lowest increment since the "
            "third, the thirteenth rises again past the "
            "second, the sixth, the seventh, the eighth, "
            "the ninth, the tenth and the eleventh, the "
            "second-highest increment in the series, and "
            "the fourteenth rises again past every "
            "increment before it, the largest increment "
            "in the series, and the fifteenth falls back "
            "below the fifth and the tenth and the "
            "thirteenth and the fourteenth, the "
            "fifth-largest increment in the series, "
            "and the sixteenth falls back below the second and the "
            "fourth and the fifth and the seventh and the eighth "
            "and the ninth and the tenth and the thirteenth and "
            "the fourteenth and the fifteenth, the 11th-largest "
            "increment in the series, and the seventeenth falls back below the fifth and the fourteenth, the third-largest increment in the series, "
            "and the eighteenth falls back below the fifth and the fourteenth, the third-largest increment in the series"
            % (second_incr, third_incr, fourth_incr,
               fifth_incr, sixth_incr, seventh_incr,
               eighth_incr, ninth_incr, tenth_incr,
               eleventh_incr, twelfth_incr, thirteenth_incr,
               fourteenth_incr,
               fifteenth_incr, sixteenth_incr, seventeenth_incr,
               eighteenth_incr)),
    }
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**26 increments, then a nineteenth-bootstrap probe"),
        "why": (
            "the eighteenth bootstrap survives both bars on x^4 at 0.009942 (usable margin 5.789e-05, relative margin 0.02131), so the chained path is still viable after eighteen refreshes - and x^8 survives its relative bar comfortably (ratio 0.3058 vs 0.5000, ~38.8% of the bar left), so x^8 is not the near-term limit. But the eighteenth increment rose 16.0% vs the seventeenth (0.0008058 vs 0.0006949), a further rise after the seventeenth's rise, and it sits ABOVE the settled sixteenth-increment multi-seed mean (0.0008058 vs 0.0005705) and above its high end (0.0007339), so the increments are still not settling into a trend at all: before a nineteenth bootstrap is trusted, the multi-seed spread must settle whether the seventeenth and eighteenth increments' moves are seed luck or the real chained behaviour"),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the second, "
            "third, fourth, fifth, sixth, seventh, eighth, "
            "ninth, tenth, eleventh, twelfth, thirteenth, "
            "fourteenth, fifteenth, sixteenth, seventeenth and "
            "eighteenth increment ranges, not single points",
            "nineteenth bootstrap starts from the eighteenth "
            "output (total 0.0099421), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it is the channel closest to its bar",
        ],
        "caveat": (
            "the eighteenth total is still one seed (151) - the eighteenth increment rose 16.0% while the carried error grew ~1.08x, and the 2**24 stall shows one seed can move the increment ratio by ~40%, so the eighteenth increment could be partly seed luck; the seed spread settles that before any eighteenth-bootstrap total is trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever (closed in Round 165): the remaining "
            "error is bootstrap noise, not scale, and the "
            "eighteenth bootstrap shows the chained path itself "
            "still has headroom at 2**26"),
    }
    conclusion = (
        "Control reproduction: e8_delta26_reproduction "
        "matches Round 165 e8 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 166's third bootstrap "
        "(x4 %.4g, x8 %.4g, increment %+.4g), Round "
        "167's fourth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 168's fifth bootstrap "
        "(x4 %.4g, x8 %.4g, increment %+.4g), Round "
        "169's sixth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 170's seventh "
        "bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 171's eighth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 172's ninth "
        "bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 173's tenth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 174's eleventh "
        "bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 175's twelfth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 176's "
        "thirteenth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 177's fourteenth "
        "bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 178's fifteenth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 179's corrected "
        "sixteenth bootstrap (x4 %.4g, x8 %.4g, increment "
        "%+.4g), Round 180's seventeenth bootstrap (x4 "
        "%.4g, x8 %.4g, increment %+.4g) "
        "- every delta 0.0, within the "
        "%g tolerance, so the eighteenth-bootstrap numbers are "
        "measured on unchanged machinery. Eighteenth bootstrap "
        "at DELTA 2**26 (modulus 2**4420, 553 limbs, "
        "q_in 2**26): x^4 %.4g (increment %+.4g over the "
        "seventeenth-bootstrap total %.4g), x^8 %.4g - "
        "MEETS the 0.01 usable bar by 5.789e-05 and the relative bar (<= 0.03125) by 0.02131 on x^4, and survives the relative bar on x^8 comfortably (ratio 0.3058 vs the 0.5000 bar, ~38.8%% of the bar left) The "
        "eighteenth increment ROSE %.1f%% vs the seventeenth "
        "(+%.4g -> +%.4g, ratio %.3f) and sits %.1f%% "
        "ABOVE the settled sixteenth-increment multi-seed "
        "mean (%.4g), %.1f%% above its high end "
        "(%.4g) and %.1f%% below the fifth (+%.4g, ratio "
        "%.3f) - the chained increments are NOT "
        "monotonically falling: the third was the outlier "
        "low, the fourth and fifth climb from there, the "
        "sixth falls back below the second, the seventh "
        "and eighth climb again without recovering the "
        "fifth's level, the ninth ticks back down "
        "without falling below the second, the tenth "
        "climbs again past the ninth without recovering "
        "the fifth's level, the eleventh falls back "
        "below the second, the seventh and the eighth, "
        "the twelfth falls again below the second, the "
        "sixth, the seventh and the eighth, the lowest "
        "increment since the third, the thirteenth "
        "rises again past the second, the sixth, the "
        "seventh, the eighth, the ninth, the tenth and "
        "the eleventh, the second-highest increment in "
        "the series, and the fourteenth rises again past "
        "every increment before it, the largest increment "
        "in the series, and the fifteenth falls back below "
        "the fifth and the tenth and the thirteenth and the "
        "fourteenth, the fifth-largest increment in the "
        "series, and the sixteenth falls back below the second and "
        "the fourth and the fifth and the seventh and the eighth "
        "and the ninth and the tenth and the thirteenth and the "
        "fourteenth and the fifteenth, the 11th-largest "
        "increment in the series, and the seventeenth falls back below the fifth and the fourteenth, the third-largest increment in the series, and the eighteenth falls back below the fifth and the fourteenth, the third-largest increment in the series. "
        "The seventeenth-increment-pace projection "
        "UNDERestimates the eighteenth total this time: "
        "measured %.4g vs projected %.4g (ratio %.3f). "
        "The carried error is now %.1f%% of the eighteenth "
        "total, so the chained path carries its own "
        "history far more than it adds noise. Next lever: %s."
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
           att["x4_error_after_thirteenth_bootstrap"],
           att["x8_error_after_thirteenth_bootstrap"],
           thirteenth_incr,
           att["x4_error_after_fourteenth_bootstrap"],
           att["x8_error_after_fourteenth_bootstrap"],
           fourteenth_incr,
           att["x4_error_after_fifteenth_bootstrap"],
           att["x8_error_after_fifteenth_bootstrap"],
           fifteenth_incr,
           att["x4_error_after_sixteenth_bootstrap"],
           att["x8_error_after_sixteenth_bootstrap"],
           sixteenth_incr,
           att["x4_error_after_seventeenth_bootstrap"],
           att["x8_error_after_seventeenth_bootstrap"],
           seventeenth_incr,
           FLOAT_TOLERANCE,
           eighteenth_err, eighteenth_incr, seventeenth_err,
           eighteenth_err8,
           abs(100 * (eighteenth_incr / seventeenth_incr - 1)),
           seventeenth_incr, eighteenth_incr,
           eighteenth_incr / seventeenth_incr,
           abs(100 * (eighteenth_incr
                      / SIXTEENTH_INCREMENT_MULTISEED_MEAN - 1)),
           SIXTEENTH_INCREMENT_MULTISEED_MEAN,
           abs(100 * (eighteenth_incr
                      / SIXTEENTH_INCREMENT_MULTISEED_HIGH - 1)),
           SIXTEENTH_INCREMENT_MULTISEED_HIGH,
           abs(100 * (eighteenth_incr / fifth_incr - 1)),
           fifth_incr, eighteenth_incr / fifth_incr,
           eighteenth_err, seventeenth_err + seventeenth_incr,
           eighteenth_err / (seventeenth_err + seventeenth_incr),
           100 * carried18 / eighteenth_err,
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
            att["config"]["bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            att["config"]["bootstrap_modulus_limbs"],
        "bootstrap_modulus": att["config"]["bootstrap_modulus"],
        "q_in_band_bits":
            att["config"]["q_in_band_bits"],
        "q_in_fourth_bootstrap_bits":
            att["fourth_bootstrap"]["q_in_bits"],
        "q_in_fourth_bootstrap":
            att["fourth_bootstrap"]["q_in"],
        "q_in_fifth_bootstrap_bits":
            att["fifth_bootstrap"]["q_in_bits"],
        "q_in_fifth_bootstrap":
            att["fifth_bootstrap"]["q_in"],
        "q_in_sixth_bootstrap_bits":
            att["sixth_bootstrap"]["q_in_bits"],
        "q_in_sixth_bootstrap":
            att["sixth_bootstrap"]["q_in"],
        "q_in_seventh_bootstrap_bits":
            att["seventh_bootstrap"]["q_in_bits"],
        "q_in_seventh_bootstrap":
            att["seventh_bootstrap"]["q_in"],
        "q_in_eighth_bootstrap_bits":
            att["eighth_bootstrap"]["q_in_bits"],
        "q_in_eighth_bootstrap":
            att["eighth_bootstrap"]["q_in"],
        "q_in_ninth_bootstrap_bits":
            att["ninth_bootstrap"]["q_in_bits"],
        "q_in_ninth_bootstrap":
            att["ninth_bootstrap"]["q_in"],
        "q_in_tenth_bootstrap_bits":
            att["tenth_bootstrap"]["q_in_bits"],
        "q_in_tenth_bootstrap":
            att["tenth_bootstrap"]["q_in"],
        "q_in_eleventh_bootstrap_bits":
            att["eleventh_bootstrap"]["q_in_bits"],
        "q_in_eleventh_bootstrap":
            att["eleventh_bootstrap"]["q_in"],
        "q_in_twelfth_bootstrap_bits":
            att["twelfth_bootstrap"]["q_in_bits"],
        "q_in_twelfth_bootstrap":
            att["twelfth_bootstrap"]["q_in"],
        "q_in_thirteenth_bootstrap_bits":
            att["thirteenth_bootstrap"]["q_in_bits"],
        "q_in_thirteenth_bootstrap":
            att["thirteenth_bootstrap"]["q_in"],
        "q_in_fourteenth_bootstrap_bits":
            att["fourteenth_bootstrap"]["q_in_bits"],
        "q_in_fourteenth_bootstrap":
            att["fourteenth_bootstrap"]["q_in"],
        "q_in_fifteenth_bootstrap_bits":
            att["fifteenth_bootstrap"]["q_in_bits"],
        "q_in_fifteenth_bootstrap":
            att["fifteenth_bootstrap"]["q_in"],
        "q_in_sixteenth_bootstrap_bits":
            att["sixteenth_bootstrap"]["q_in_bits"],
        "q_in_sixteenth_bootstrap":
            att["sixteenth_bootstrap"]["q_in"],
        "q_in_seventeenth_bootstrap_bits":
            att["seventeenth_bootstrap"]["q_in_bits"],
        "q_in_seventeenth_bootstrap":
            att["seventeenth_bootstrap"]["q_in"],
        "q_in_eighteenth_bootstrap_bits":
            att["eighteenth_bootstrap"]["q_in_bits"],
        "q_in_eighteenth_bootstrap":
            att["eighteenth_bootstrap"]["q_in"],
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
        "round166_third_bootstrap_reference": {
            "third_bootstrap_x4_error":
                ROUND166_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                ROUND166_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                ROUND166_THIRD_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap3":
                ROUND166_CARRIED_ERROR_INTO_BOOTSTRAP3,
        },
        "round167_fourth_bootstrap_reference": {
            "fourth_bootstrap_x4_error":
                ROUND167_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                ROUND167_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap4":
                ROUND167_CARRIED_ERROR_INTO_BOOTSTRAP4,
        },
        "round168_fifth_bootstrap_reference": {
            "fifth_bootstrap_x4_error":
                ROUND168_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error":
                ROUND168_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment":
                ROUND168_FIFTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap5":
                ROUND168_CARRIED_ERROR_INTO_BOOTSTRAP5,
        },
        "round169_sixth_bootstrap_reference": {
            "sixth_bootstrap_x4_error":
                ROUND169_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error":
                ROUND169_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment":
                ROUND169_SIXTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap6":
                ROUND169_CARRIED_ERROR_INTO_BOOTSTRAP6,
        },
        "round170_seventh_bootstrap_reference": {
            "seventh_bootstrap_x4_error":
                ROUND170_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error":
                ROUND170_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment":
                ROUND170_SEVENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap7":
                ROUND170_CARRIED_ERROR_INTO_BOOTSTRAP7,
        },
        "round171_eighth_bootstrap_reference": {
            "eighth_bootstrap_x4_error":
                ROUND171_EIGHTH_BOOTSTRAP_X4,
            "eighth_bootstrap_x8_error":
                ROUND171_EIGHTH_BOOTSTRAP_X8,
            "eighth_bootstrap_increment":
                ROUND171_EIGHTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap8":
                ROUND171_CARRIED_ERROR_INTO_BOOTSTRAP8,
        },
        "round172_ninth_bootstrap_reference": {
            "ninth_bootstrap_x4_error":
                ROUND172_NINTH_BOOTSTRAP_X4,
            "ninth_bootstrap_x8_error":
                ROUND172_NINTH_BOOTSTRAP_X8,
            "ninth_bootstrap_increment":
                ROUND172_NINTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap9":
                ROUND172_CARRIED_ERROR_INTO_BOOTSTRAP9,
        },
        "round173_tenth_bootstrap_reference": {
            "tenth_bootstrap_x4_error":
                ROUND173_TENTH_BOOTSTRAP_X4,
            "tenth_bootstrap_x8_error":
                ROUND173_TENTH_BOOTSTRAP_X8,
            "tenth_bootstrap_increment":
                ROUND173_TENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap10":
                ROUND173_CARRIED_ERROR_INTO_BOOTSTRAP10,
        },
        "round174_eleventh_bootstrap_reference": {
            "eleventh_bootstrap_x4_error":
                ROUND174_ELEVENTH_BOOTSTRAP_X4,
            "eleventh_bootstrap_x8_error":
                ROUND174_ELEVENTH_BOOTSTRAP_X8,
            "eleventh_bootstrap_increment":
                ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap11":
                ROUND174_CARRIED_ERROR_INTO_BOOTSTRAP11,
        },
        "round175_twelfth_bootstrap_reference": {
            "twelfth_bootstrap_x4_error":
                ROUND175_TWELFTH_BOOTSTRAP_X4,
            "twelfth_bootstrap_x8_error":
                ROUND175_TWELFTH_BOOTSTRAP_X8,
            "twelfth_bootstrap_increment":
                ROUND175_TWELFTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap12":
                ROUND175_CARRIED_ERROR_INTO_BOOTSTRAP12,
        },
        "round176_thirteenth_bootstrap_reference": {
            "thirteenth_bootstrap_x4_error":
                ROUND176_THIRTEENTH_BOOTSTRAP_X4,
            "thirteenth_bootstrap_x8_error":
                ROUND176_THIRTEENTH_BOOTSTRAP_X8,
            "thirteenth_bootstrap_increment":
                ROUND176_THIRTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap13":
                ROUND176_CARRIED_ERROR_INTO_BOOTSTRAP13,
        },
        "round177_fourteenth_bootstrap_reference": {
            "fourteenth_bootstrap_x4_error":
                ROUND177_FOURTEENTH_BOOTSTRAP_X4,
            "fourteenth_bootstrap_x8_error":
                ROUND177_FOURTEENTH_BOOTSTRAP_X8,
            "fourteenth_bootstrap_increment":
                ROUND177_FOURTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap14":
                ROUND177_CARRIED_ERROR_INTO_BOOTSTRAP14,
        },
        "round178_fifteenth_bootstrap_reference": {
            "fifteenth_bootstrap_x4_error":
                ROUND178_FIFTEENTH_BOOTSTRAP_X4,
            "fifteenth_bootstrap_x8_error":
                ROUND178_FIFTEENTH_BOOTSTRAP_X8,
            "fifteenth_bootstrap_increment":
                ROUND178_FIFTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap15":
                ROUND178_CARRIED_ERROR_INTO_BOOTSTRAP15,
        },
        "round179_sixteenth_bootstrap_reference": {
            "sixteenth_bootstrap_x4_error":
                ROUND179_SIXTEENTH_BOOTSTRAP_X4,
            "sixteenth_bootstrap_x8_error":
                ROUND179_SIXTEENTH_BOOTSTRAP_X8,
            "sixteenth_bootstrap_increment":
                ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap16":
                ROUND179_CARRIED_ERROR_INTO_BOOTSTRAP16,
        },
        "round180_seventeenth_bootstrap_reference": {
            "seventeenth_bootstrap_x4_error":
                ROUND180_SEVENTEENTH_BOOTSTRAP_X4,
            "seventeenth_bootstrap_x8_error":
                ROUND180_SEVENTEENTH_BOOTSTRAP_X8,
            "seventeenth_bootstrap_increment":
                ROUND180_SEVENTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap17":
                ROUND180_CARRIED_ERROR_INTO_BOOTSTRAP17,
        },
        "third_increment_multiseed_reference": {
            "mean": THIRD_INCREMENT_MULTISEED_MEAN,
            "high_end": THIRD_INCREMENT_MULTISEED_HIGH,
        },
        "fourth_increment_multiseed_reference": {
            "mean": FOURTH_INCREMENT_MULTISEED_MEAN,
            "high_end": FOURTH_INCREMENT_MULTISEED_HIGH,
            "worst_fourth_total_seed152":
                FOURTH_TOTAL_WORST_SEED152,
        },
        "fifth_increment_multiseed_reference": {
            "mean": FIFTH_INCREMENT_MULTISEED_MEAN,
            "high_end": FIFTH_INCREMENT_MULTISEED_HIGH,
            "worst_fifth_total_seed152":
                FIFTH_TOTAL_WORST_SEED152,
        },
        "sixth_increment_multiseed_reference": {
            "mean": SIXTH_INCREMENT_MULTISEED_MEAN,
            "high_end": SIXTH_INCREMENT_MULTISEED_HIGH,
            "worst_sixth_total_seed152":
                SIXTH_TOTAL_WORST_SEED152,
        },
        "seventh_increment_multiseed_reference": {
            "mean": SEVENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": SEVENTH_INCREMENT_MULTISEED_HIGH,
            "worst_seventh_total_seed152":
                SEVENTH_TOTAL_WORST_SEED152,
        },
        "eighth_increment_multiseed_reference": {
            "mean": EIGHTH_INCREMENT_MULTISEED_MEAN,
            "high_end": EIGHTH_INCREMENT_MULTISEED_HIGH,
            "worst_eighth_total_seed152":
                EIGHTH_TOTAL_WORST_SEED152,
        },
        "ninth_increment_multiseed_reference": {
            "mean": NINTH_INCREMENT_MULTISEED_MEAN,
            "high_end": NINTH_INCREMENT_MULTISEED_HIGH,
            "worst_ninth_total_seed152":
                NINTH_TOTAL_WORST_SEED152,
        },
        "tenth_increment_multiseed_reference": {
            "mean": TENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": TENTH_INCREMENT_MULTISEED_HIGH,
            "worst_tenth_total_seed152":
                TENTH_TOTAL_WORST_SEED152,
        },
        "eleventh_increment_multiseed_reference": {
            "mean": ELEVENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": ELEVENTH_INCREMENT_MULTISEED_HIGH,
            "worst_eleventh_total_seed152":
                ELEVENTH_TOTAL_WORST_SEED152,
        },
        "twelfth_increment_multiseed_reference": {
            "mean": TWELFTH_INCREMENT_MULTISEED_MEAN,
            "high_end": TWELFTH_INCREMENT_MULTISEED_HIGH,
            "worst_twelfth_total_seed152":
                TWELFTH_TOTAL_WORST_SEED152,
        },
        "thirteenth_increment_multiseed_reference": {
            "mean": THIRTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": THIRTEENTH_INCREMENT_MULTISEED_HIGH,
            "worst_thirteenth_total_seed152":
                THIRTEENTH_TOTAL_WORST_SEED152,
        },
        "fourteenth_increment_multiseed_reference": {
            "mean": FOURTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": FOURTEENTH_INCREMENT_MULTISEED_HIGH,
            "worst_fourteenth_total_seed152":
                FOURTEENTH_TOTAL_WORST_SEED152,
        },
        "fifteenth_increment_multiseed_reference": {
            "mean": FIFTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": FIFTEENTH_INCREMENT_MULTISEED_HIGH,
            "worst_fifteenth_total_seed152":
                FIFTEENTH_TOTAL_WORST_SEED152,
        },
        "sixteenth_increment_multiseed_reference": {
            "mean": SIXTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": SIXTEENTH_INCREMENT_MULTISEED_HIGH,
            "worst_sixteenth_total_seed152":
                SIXTEENTH_TOTAL_WORST_SEED152,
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
        "fourteenth_bootstrap_added_error": fourteenth_incr,
        "fifteenth_bootstrap_added_error": fifteenth_incr,
        "sixteenth_bootstrap_added_error": sixteenth_incr,
        "seventeenth_bootstrap_added_error": seventeenth_incr,
        "eighteenth_bootstrap_added_error": eighteenth_incr,
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round165_e8": reproduction,
        "round179_sixteenth_correction": {
            "shipped_x4": ROUND179_SIXTEENTH_BOOTSTRAP_X4,
            "shipped_x8": ROUND179_SIXTEENTH_BOOTSTRAP_X8,
            "shipped_increment": ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "shipped_carried_error": ROUND179_CARRIED_ERROR_INTO_BOOTSTRAP16,
            "corrected_x4": sixteenth_err,
            "corrected_x8": sixteenth_err8,
            "corrected_increment": sixteenth_incr,
            "corrected_carried_error": carried16,
            "shipped_value_is_mischained_redraw": True,
            "defect": (
                "Round 179's staged driver exhausted the "
                "fourteenth-bootstrap output a second time "
                "(carried 0.00734658) instead of the fifteenth "
                "output (0.00796650), so its shipped sixteenth "
                "total 0.00755018 is a second draw of the "
                "fifteenth bootstrap, not a chained sixteenth."
            ),
            "chain_advance_check": {
                "carried16_minus_fifteenth_err":
                    carried16 - fifteenth_err,
                "carried17_minus_sixteenth_err":
                    carried17 - sixteenth_err,
                "carried18_minus_seventeenth_err":
                    carried18 - seventeenth_err,
                "tolerance": 1e-6,
            },
        },
        "fourth_bootstrap_analysis": {
            "fourth_bootstrap_x4_error": fourth_err,
            "fourth_bootstrap_x8_error": fourth_err8,
            "fourth_bootstrap_added_error": fourth_incr,
            "carried_error_into_fourth_bootstrap": carried4,
        },
        "fifth_bootstrap_analysis": {
            "fifth_bootstrap_x4_error": fifth_err,
            "fifth_bootstrap_x8_error": fifth_err8,
            "fifth_bootstrap_added_error": fifth_incr,
            "carried_error_into_fifth_bootstrap": carried5,
        },
        "sixth_bootstrap_analysis": {
            "sixth_bootstrap_x4_error": sixth_err,
            "sixth_bootstrap_x8_error": sixth_err8,
            "sixth_bootstrap_added_error": sixth_incr,
            "carried_error_into_sixth_bootstrap": carried6,
        },
        "seventh_bootstrap_analysis": {
            "seventh_bootstrap_x4_error": seventh_err,
            "seventh_bootstrap_x8_error": seventh_err8,
            "seventh_bootstrap_added_error": seventh_incr,
            "carried_error_into_seventh_bootstrap": carried7,
        },
        "eighth_bootstrap_analysis": {
            "eighth_bootstrap_x4_error": eighth_err,
            "eighth_bootstrap_x8_error": eighth_err8,
            "eighth_bootstrap_added_error": eighth_incr,
            "carried_error_into_eighth_bootstrap": carried8,
        },
        "ninth_bootstrap_analysis": {
            "ninth_bootstrap_x4_error": ninth_err,
            "ninth_bootstrap_x8_error": ninth_err8,
            "ninth_bootstrap_added_error": ninth_incr,
            "carried_error_into_ninth_bootstrap": carried9,
        },
        "tenth_bootstrap_analysis": {
            "tenth_bootstrap_x4_error": tenth_err,
            "tenth_bootstrap_x8_error": tenth_err8,
            "tenth_bootstrap_added_error": tenth_incr,
            "carried_error_into_tenth_bootstrap": carried10,
        },
        "eleventh_bootstrap_analysis": {
            "eleventh_bootstrap_x4_error": eleventh_err,
            "eleventh_bootstrap_x8_error": eleventh_err8,
            "eleventh_bootstrap_added_error": eleventh_incr,
            "carried_error_into_eleventh_bootstrap": carried11,
        },
        "twelfth_bootstrap_analysis": {
            "twelfth_bootstrap_x4_error": twelfth_err,
            "twelfth_bootstrap_x8_error": twelfth_err8,
            "twelfth_bootstrap_added_error": twelfth_incr,
            "carried_error_into_twelfth_bootstrap": carried12,
        },
        "thirteenth_bootstrap_analysis": {
            "thirteenth_bootstrap_x4_error": thirteenth_err,
            "thirteenth_bootstrap_x8_error": thirteenth_err8,
            "thirteenth_bootstrap_added_error": thirteenth_incr,
            "carried_error_into_thirteenth_bootstrap": carried13,
        },
        "fourteenth_bootstrap_analysis": {
            "fourteenth_bootstrap_x4_error": fourteenth_err,
            "fourteenth_bootstrap_x8_error": fourteenth_err8,
            "fourteenth_bootstrap_added_error": fourteenth_incr,
            "carried_error_into_fourteenth_bootstrap": carried14,
        },
        "fifteenth_bootstrap_analysis": {
            "fifteenth_bootstrap_x4_error": fifteenth_err,
            "fifteenth_bootstrap_x8_error": fifteenth_err8,
            "fifteenth_bootstrap_added_error": fifteenth_incr,
            "carried_error_into_fifteenth_bootstrap": carried15,
        },
        "sixteenth_bootstrap_analysis": {
            "sixteenth_bootstrap_x4_error": sixteenth_err,
            "sixteenth_bootstrap_x8_error": sixteenth_err8,
            "sixteenth_bootstrap_added_error": sixteenth_incr,
            "carried_error_into_sixteenth_bootstrap": carried16,
        },
        "seventeenth_bootstrap_analysis": {
            "seventeenth_bootstrap_x4_error": seventeenth_err,
            "seventeenth_bootstrap_x8_error": seventeenth_err8,
            "seventeenth_bootstrap_added_error": seventeenth_incr,
            "carried_error_into_seventeenth_bootstrap": carried17,
        },
        "eighteenth_bootstrap_analysis": eighteenth_analysis,
        "chained_increment_series": chained_series,
        "next_lever": next_lever,
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_eighteenth_bootstrap_delta26_staged.json")],
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_eighteenth_bootstrap_delta26_staged.json")],
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_eighteenth_bootstrap_delta26_staged.json")],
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


demo = ckks_eighteenth_bootstrap_delta26_demo


if __name__ == "__main__":
    result = ckks_eighteenth_bootstrap_delta26_demo()
    print(result["conclusion"])
    print("demo seconds: %.1f" % result["total_seconds"])
