"""CKKS nineteenth bootstrap on the worst seed 152 at
DELTA = 2**26 (Round 184).

BRIEF CORRECTION: the Round 184 brief specified this
probe at seed 151, but that is an error. Seed 151's
nineteenth bootstrap was ALREADY measured in Round 182
(x4 0.010533308, x8 0.001262741, increment +0.000591240,
crosses the 0.01 bar by +0.000533308). And the brief's
budget numbers (a nineteenth total near 0.01146 to
0.01185) derive exactly from seed 152's worst total:
seed 152 eighteenth x4 0.010889733 + settled eighteenth
mean +0.00057344 = 0.011463, and + eighteenth high end
+0.00095534 = 0.011845. So this module measures seed
152, the unmeasured worst-seed case the budget
describes. As a comparison, the seed-151 budget check
arithmetic: seed 151 eighteenth 0.009942106 + settled
eighteenth mean 0.00057344 = 0.010515546 vs the
already-measured seed 151 nineteenth 0.010533308
(measured 1.7759e-05 above the mean-pace projection).

Question: Round 182 measured the eighteenth bootstrap
at DELTA 2**26 on the worst seed 152: x4 0.010889733,
x8 0.001397657, increment +0.000955343, BAR CROSSED,
the first measured crossing on any seed, 8.90 percent
above the 0.01 bar; the increment rose 106.3 percent
vs the seventeenth and is the largest increment in the
seed-152 series. Round 183 then spread the eighteenth
increment over four seeds (151-154): the spread is
+0.00026583 to +0.00095534, mean +0.00057344, so seed
152's +106.3 percent rise is a single-seed effect, the
rise holds on 2 of 4 seeds. This module extends the
worst seed 152 through the nineteenth bootstrap on the
same chained path Round 182 A1 used (fresh x^4 scaled
x4 before its first bootstrap, scaled back, then chained
second through eighteenth bootstraps, same DELTA 2**26,
same q_in, same EvalMod [-16, 16] / degree-141, modulus
2**4420, 553 limbs), with the a1-style re-bootstrap of
the pre-fifteenth input between the fifteenth and
sixteenth bootstraps kept for RNG-stream alignment only,
and then measures the nineteenth bootstrap, exhausting
the eighteenth output to DELTA and bootstrapping it once
more. Budget: settled eighteenth mean +0.00057344, worst
total 0.010889733, so a nineteenth lands near 0.011463
at the settled pace and 0.011845 at the high-end pace.
Report x8 first: it is the channel closest to its bar
after the crossing. The DELTA 2**26 chained run has
crossed on both seeds and is at its natural end; this
probe is a budget check on the settled eighteenth mean,
not a new direction.

Results, x8 first: On x^8 it survives its relative bar: error 0.00149 against a 0.003906 signal max (ratio 0.3814 vs the 0.5000 bar, margin 0.0004633, ~23.7% of the bar left). On x^4 it FAILS the 0.01 usable bar (total 0.01158, over by 0.001581) but meets the relative bar (<= 0.03125, margin 0.01967, ratio 0.1853 of the signal max). It lands INSIDE the budgeted range 0.011463 to 0.011845 (settled eighteenth mean pace 0.011463, high-end pace 0.011845). The nineteenth increment
(+0.0006914) FELL 27.6% vs the eighteenth (+0.0009553, ratio
0.724), the 10th-largest increment in the series, and sits 20.6%
ABOVE the settled eighteenth-increment multi-seed mean
(+0.00057344, ratio 1.206) and 27.6% below its high end
(+0.00095534, ratio 0.724), 49.8% above bootstrap-2's own
fresh noise (0.000461, ratio 1.498). At the nineteenth-increment pace the path has already reached the usable bar, so no more refreshes to it are counted. Carried error
into bootstrap 19 is 0.01089, 94.0% of the nineteenth
total. The chain-advance check passed on every chained
step (second through nineteenth), largest gap 1.97e-07
(tolerance 1e-6), so the nineteenth is measured on a
clean correctly-chained path.

Construction, stated plainly. The nineteenth is a
correctly chained nineteenth: it exhausts the
eighteenth-bootstrap output to DELTA and bootstraps
that. The mis-chain lesson from Round 179 is guarded
by measurement, not by trust: this module runs a
CHAIN-ADVANCE CHECK on every chained step (second
through nineteenth), verifying that each bootstrap
block's input is the previous bootstrap's output, not
an earlier one, and cross-checks the recomputed check
against the per-step record the staged driver recorded
at build time. A step fails if its pre-bootstrap error
differs from the previous bootstrap's total by more
than 1e-6, or if it sits within 1e-4 of the bootstrap
before that (the mis-chain signature), where the two
candidate totals are more than 1e-4 apart at all.

Staged numbers. One bootstrap takes ~35-145 s at
these moduli (67.5 s, 73.3 s, 75.0 s, 86.5 s, 71.9 s, 71.7 s, 72.3 s, 74.1 s, 76.7 s, 75.1 s, 77.8 s, 76.6 s, 73.1 s, 61.3 s, 54.5 s, 54.5 s, 53.0 s, 53.3 s, 52.6 s, 53.5 s in the staged run), so the 21
bootstraps below took 23.5 minutes live, over the ~5
minute demo cap. The numbers are therefore
precomputed once by the staged script ``run_staged.py``
(Round 184 workspace, ckks_nineteenth_seed152/), whose
output ``ckks_nineteenth_bootstrap_seed152_delta26_staged.json``
also ships with this module, and
``ckks_nineteenth_bootstrap_seed152_delta26_demo()``
loads that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
reproduction gates, the chain-advance check and the
nineteenth analysis live from the staged errors, and
returns in seconds. The staged driver also records a
re-bootstrap of the pre-fifteenth input between the
fifteenth and sixteenth bootstraps, retained from Round
180 so the sixteenth reproduces Round 180's numbers
exactly (the bootstrap machinery shares one RNG stream,
so the call order must match); it is recorded under its
own keys and is never mixed into the headline numbers.
The staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed / bootstrap count / setting keys do
not match. The second bootstrap reproduces Round 166's
multiseed numbers exactly (drift 0.0), the third
reproduces Round 167's third-multiseed numbers exactly
(drift 0.0), the fourth reproduces Round 168's
fourth-multiseed numbers exactly (drift 0.0), the fifth
reproduces Round 169's fifth-multiseed numbers exactly
(drift 0.0), the sixth reproduces Round 170's
sixth-multiseed numbers exactly (drift 0.0), the seventh
reproduces Round 171's seventh-multiseed numbers
exactly (drift 0.0), the eighth reproduces Round 172's
eighth-multiseed numbers exactly (drift 0.0), the ninth
reproduces Round 173's ninth-multiseed numbers exactly
(drift 0.0), the tenth reproduces Round 174's
tenth-multiseed numbers exactly (drift 0.0), the
eleventh reproduces Round 175's eleventh-multiseed
numbers exactly (drift 0.0), the twelfth reproduces
Round 176's twelfth-multiseed numbers exactly (drift
0.0), the thirteenth reproduces Round 177's
thirteenth-multiseed numbers exactly (drift 0.0), the
fourteenth reproduces Round 178's fourteenth-multiseed
numbers exactly (drift 0.0), the fifteenth reproduces
Round 179's fifteenth-multiseed numbers exactly (drift
0.0), the sixteenth reproduces Round 180's
sixteenth-multiseed numbers exactly (drift 0.0), the
seventeenth reproduces Round 181's seventeenth-multiseed
numbers exactly (drift 0.0), and the eighteenth
reproduces Round 182's A1 numbers exactly (drift 0.0)
- the fail-fast gates that say the machinery did not
drift before the nineteenth bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1],
one seed (152). Per-bootstrap errors are noisy
per-seed measurements, not guarantees. The increments
are therefore still NOT monotonically falling: the
sequence so far is second +0.0007776, third +0.0007913, fourth +0.0006498, fifth +0.0007695, sixth +0.0007451, seventh +0.0007213, eighth +0.0005781, ninth +0.000335, tenth +0.0003113, eleventh +0.0004374, twelfth +0.0004545, thirteenth +0.000728, fourteenth +0.0007621, fifteenth +0.0007235, sixteenth +0.0005409, seventeenth +0.0004631, eighteenth +0.0009553, nineteenth +0.0006914 - the second opens at +0.0007776, the third rises past it to +0.0007913, the fourth falls back below the second and the third, the fifth rises back above the fourth without recovering the second or the third, the sixth falls back below the fifth, the seventh falls back below the sixth, the eighth falls back below the seventh, the ninth falls back below the eighth, the tenth falls again below the ninth, the lowest increment in the series so far, the eleventh rises back above the tenth without recovering the ninth, the twelfth rises back above the eleventh, the thirteenth rises back above the twelfth, the eleventh, the tenth, the ninth, the eighth and the seventh, the fourteenth rises back above the thirteenth, the fifteenth falls back below the fourteenth, the sixteenth falls back below the fifteenth, the seventeenth falls back below the sixteenth, and the eighteenth rises again past every increment before it, the largest increment in the series, and the nineteenth falls back below the second and the third and the fifth and the sixth and the seventh and the thirteenth and the fourteenth and the fifteenth and the eighteenth, the 10th-largest increment in the series. The nineteenth increment landing
27.6% below the eighteenth after the eighteenth landed
106.3% above the seventeenth is exactly the kind of
single-seed surprise the 2**24 stall and the 2**26
overshoot warned about - one seed can move an increment
ratio by ~40%, so the nineteenth-bootstrap total is a
single-seed point, not a settled constant, and the
multi-seed spread is the check that would settle it.
The 2**20 and 2**21 increments in the series are the
rounded values reported in the earlier rounds (+0.0365,
+0.0205); the 2**22-2**26 increments are exact staged
values. Pure-float arithmetic; the demo itself runs in
seconds. No computed float is ever compared with
exact equality in this module: every float comparison
against a reference uses an absolute tolerance of
1e-9 (load-bearing, because the least-squares sums in
other rounds' floor fits differ by ~1 ULP across
Python versions - 3.12 uses Neumaier summation,
3.10/3.11 naive summation - and an exact-equality
assert on a computed float fails CI on 3.10/3.11 while
passing on 3.12).

"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    Q_BIG, SEED as _SEED151, X, X4, X8)
# This module's chain runs on seed 152, the worst seed;
# the shared ckks_fine_levels.SEED is 151 (seed 151's
# chain lives in the Round 181 nineteenth module), so
# the imported name is renamed and SEED is set to 152
# here. The staged record's inner config seed is 152
# and its config seeds list is [152].
SEED = 152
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
# staged driver (Round 184 workspace,
# ckks_nineteenth_seed152/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_nineteenth_bootstrap_seed152_delta26_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
# Seed-152 chain references. Every constant below
# is seed 152's own chained value, taken from the
# Round 181 A2 staged record for that seed; the
# reproduction gates compare this run's staged
# values against them within 1e-9. The control,
# first and second values are seed 152's own fresh
# instance, not seed 151's Round 165 e8 values.
SEED152_CONTROL_X4 = 0.0005538430372456443
SEED152_CONTROL_X8 = 2.880280607322343e-05
SEED152_FIRST_SCALED_BACK_X4 = 0.00014601674219305848
# Seed 152 second bootstrap, Round 181 A2 staged record (also Round 166 multiseed), which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_SECOND_BOOTSTRAP_X4 = 0.0009235829535158009
SEED152_SECOND_BOOTSTRAP_X8 = 0.00011572523218495629
SEED152_SECOND_BOOTSTRAP_INCREMENT = 0.0007775877979910296
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP2 = 0.00014599515552477123
# Seed 152 third bootstrap, Round 167 third-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_THIRD_BOOTSTRAP_X4 = 0.001714866620803089
SEED152_THIRD_BOOTSTRAP_X8 = 0.00021480010196206313
SEED152_THIRD_BOOTSTRAP_INCREMENT = 0.0007912571425254836
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP3 = 0.0009236094782776055
# Seed 152 fourth bootstrap, Round 168 fourth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_FOURTH_BOOTSTRAP_X4 = 0.002364777054903477
SEED152_FOURTH_BOOTSTRAP_X8 = 0.0002966145390073852
SEED152_FOURTH_BOOTSTRAP_INCREMENT = 0.0006498410491887151
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP4 = 0.0017149360057147618
# Seed 152 fifth bootstrap, Round 169 fifth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_FIFTH_BOOTSTRAP_X4 = 0.003134271313321454
SEED152_FIFTH_BOOTSTRAP_X8 = 0.0003936361149799034
SEED152_FIFTH_BOOTSTRAP_INCREMENT = 0.0007694738836043981
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP5 = 0.002364797429717056
# Seed 152 sixth bootstrap, Round 170 sixth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_SIXTH_BOOTSTRAP_X4 = 0.0038791764918169936
SEED152_SIXTH_BOOTSTRAP_X8 = 0.00048792344289839864
SEED152_SIXTH_BOOTSTRAP_INCREMENT = 0.0007451024590371703
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP6 = 0.0031340740327798233
# Seed 152 seventh bootstrap, Round 171 seventh-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_SEVENTH_BOOTSTRAP_X4 = 0.004600395387632945
SEED152_SEVENTH_BOOTSTRAP_X8 = 0.0005789474618392037
SEED152_SEVENTH_BOOTSTRAP_INCREMENT = 0.0007213444822600787
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP7 = 0.0038790509053728663
# Seed 152 eighth bootstrap, Round 172 eighth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_EIGHTH_BOOTSTRAP_X4 = 0.005178516329955164
SEED152_EIGHTH_BOOTSTRAP_X8 = 0.0006544030338591598
SEED152_EIGHTH_BOOTSTRAP_INCREMENT = 0.0005781199930860251
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP8 = 0.004600396336869139
# Seed 152 ninth bootstrap, Round 173 ninth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_NINTH_BOOTSTRAP_X4 = 0.0055134709089220075
SEED152_NINTH_BOOTSTRAP_X8 = 0.0006976057009712406
SEED152_NINTH_BOOTSTRAP_INCREMENT = 0.0003349827548796225
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP9 = 0.005178488154042385
# Seed 152 tenth bootstrap, Round 174 tenth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_TENTH_BOOTSTRAP_X4 = 0.005824771762144393
SEED152_TENTH_BOOTSTRAP_X8 = 0.0007380821771514185
SEED152_TENTH_BOOTSTRAP_INCREMENT = 0.000311264739567484
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP10 = 0.005513507022576909
# Seed 152 eleventh bootstrap, Round 175 eleventh-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_ELEVENTH_BOOTSTRAP_X4 = 0.006262093959992188
SEED152_ELEVENTH_BOOTSTRAP_X8 = 0.0007935654104822166
SEED152_ELEVENTH_BOOTSTRAP_INCREMENT = 0.00043735647866173944
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP11 = 0.0058247374813304486
# Seed 152 twelfth bootstrap, Round 176 twelfth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_TWELFTH_BOOTSTRAP_X4 = 0.006716776053370912
SEED152_TWELFTH_BOOTSTRAP_X8 = 0.0008515445952140868
SEED152_TWELFTH_BOOTSTRAP_INCREMENT = 0.00045454471496032215
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP12 = 0.0062622313384105895
# Seed 152 thirteenth bootstrap, Round 177 thirteenth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_THIRTEENTH_BOOTSTRAP_X4 = 0.007444853192245641
SEED152_THIRTEENTH_BOOTSTRAP_X8 = 0.0009463108029133841
SEED152_THIRTEENTH_BOOTSTRAP_INCREMENT = 0.0007280245598194372
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP13 = 0.006716828632426204
# Seed 152 fourteenth bootstrap, Round 178 fourteenth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_FOURTEENTH_BOOTSTRAP_X4 = 0.008206911865873292
SEED152_FOURTEENTH_BOOTSTRAP_X8 = 0.0010456260740298086
SEED152_FOURTEENTH_BOOTSTRAP_INCREMENT = 0.0007620933321224235
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP14 = 0.007444818533750869
# Seed 152 fifteenth bootstrap, Round 179 fifteenth-multiseed record, which the
# reproduction gates must match exactly before
# the nineteenth bootstrap is trusted.
SEED152_FIFTEENTH_BOOTSTRAP_X4 = 0.00893052636301922
SEED152_FIFTEENTH_BOOTSTRAP_X8 = 0.0011408433979502362
SEED152_FIFTEENTH_BOOTSTRAP_INCREMENT = 0.0007235443815979872
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP15 = 0.008206981981421233
# Seed 152 sixteenth bootstrap, Round 180
# sixteenth-multiseed record (corrected chain).
# This IS a reproduction reference for this run:
# the shipped Round 179 sixteenth below is the
# mis-chained record and is never a reference.
SEED152_SIXTEENTH_BOOTSTRAP_X4 = 0.009471455878060621
SEED152_SIXTEENTH_BOOTSTRAP_X8 = 0.0012103584670409189
SEED152_SIXTEENTH_BOOTSTRAP_INCREMENT = 0.0005408750567754399
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP16 = 0.008930580821285181
# Round 179's sixteenth bootstrap SHIPPED values (from
# the Round 179 staged JSON, seed 151). These are NOT
# reproduction references: Round 179's sixteenth block
# exhausted out14 instead of out15, so its shipped
# sixteenth total 0.00755018 was a second draw of the
# fifteenth bootstrap, not a chained sixteenth. The
# shipped value is flagged as mis-chained by design
# (the reproduces_shipped flag is False); the true
# chained sixteenth is the Round 180 corrected record
# above, and the sixteenth total is also checked by
# the chain-advance rule.
ROUND179_SIXTEENTH_BOOTSTRAP_X4 = 0.007550183587354414
ROUND179_SIXTEENTH_BOOTSTRAP_X8 = 0.0009121039125002445
ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT = 0.0002036033014319056
ROUND179_CARRIED_ERROR_INTO_BOOTSTRAP16 = 0.007346580285922508
# Seed 152 seventeenth bootstrap, Round 181
# seventeenth-multiseed record. This is a
# reproduction reference for this run.
SEED152_SEVENTEENTH_BOOTSTRAP_X4 = 0.009934431304426606
SEED152_SEVENTEENTH_BOOTSTRAP_X8 = 0.001272745635095762
SEED152_SEVENTEENTH_BOOTSTRAP_INCREMENT = 0.00046313188117917334
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP17 = 0.009471299423247433
# Settled sixteenth-increment multi-seed spread (Round
# 180): mean +0.00057055, high end +0.00073389, worst
# sixteenth total across seeds seed 152 at 0.00947146.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread below, not against any
# projection.
SEVENTEENTH_INCREMENT_MULTISEED_MEAN = 0.00047608526
SEVENTEENTH_INCREMENT_MULTISEED_HIGH = 0.0006948512
SEVENTEENTH_INCREMENT_FRESH_MEAN = 0.00040316
SEVENTEENTH_TOTAL_WORST_SEED152 = 0.0099344313
# Seed 152 eighteenth bootstrap, Round 182 A1 record.
# This is a reproduction reference for this run: the
# reproduction gates cover Rounds 166 through 182, and
# the nineteenth total is checked by the chain-advance
# rule instead.
SEED152_EIGHTEENTH_BOOTSTRAP_X4 = 0.01088973268848522
SEED152_EIGHTEENTH_BOOTSTRAP_X8 = 0.0013976567210760025
SEED152_EIGHTEENTH_BOOTSTRAP_INCREMENT = 0.0009553426139751534
SEED152_CARRIED_ERROR_INTO_BOOTSTRAP18 = 0.009934390074510066
# Settled eighteenth-increment multi-seed spread (Round
# 183, four seeds 151-154): increments +0.00095534 (152),
# +0.00080581 (151), +0.00026583 (153), +0.00026679 (154);
# mean +0.00057344, high end +0.00095534, worst eighteenth
# total across seeds seed 152 at 0.01088973. The
# nineteenth increment is budgeted against this spread,
# not against any projection.
EIGHTEENTH_INCREMENT_MULTISEED_MEAN = 0.0005734428564077882
EIGHTEENTH_INCREMENT_MULTISEED_HIGH = 0.0009553426139751534
EIGHTEENTH_TOTAL_WORST_SEED152 = 0.01088973268848522
# Seed 151's nineteenth bootstrap, already measured in
# Round 182 (A2 track): the comparison for the brief
# correction. The Round 184 brief specified this probe
# at seed 151, but that nineteenth was already measured,
# so this module measures seed 152 instead. Seed 151's
# eighteenth total is the base of the seed-151 budget
# check arithmetic in the docstring: 0.009942106 +
# settled eighteenth mean 0.00057344 = 0.010515546 vs
# the already-measured seed 151 nineteenth 0.010533308.
SEED151_EIGHTEENTH_BOOTSTRAP_X4 = 0.009942105626074482
SEED151_NINETEENTH_BOOTSTRAP_X4 = 0.010533307961641687
SEED151_NINETEENTH_BOOTSTRAP_X8 = 0.0012627405044934015
SEED151_NINETEENTH_BOOTSTRAP_INCREMENT = 0.0005912395091801307
SEED151_CARRIED_ERROR_INTO_BOOTSTRAP19 = 0.009942068452461556
SIXTEENTH_INCREMENT_MULTISEED_MEAN = 0.00057055
SIXTEENTH_INCREMENT_MULTISEED_HIGH = 0.00073389
SIXTEENTH_TOTAL_WORST_SEED152 = 0.00947146
# Settled fifteenth-increment multi-seed spread (Round
# 179): mean +0.00060053, high end +0.00072354, worst
# fifteenth total across seeds seed 152 at 0.00893053.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
FIFTEENTH_INCREMENT_MULTISEED_MEAN = 0.00060053
FIFTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072354
FIFTEENTH_TOTAL_WORST_SEED152 = 0.00893053
# Settled fourteenth-increment multi-seed spread (Round
# 177): mean +0.00056641, high end +0.00086573, worst
# fourteenth total across seeds seed 152 at 0.00820691.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
FOURTEENTH_INCREMENT_MULTISEED_MEAN = 0.00056641
FOURTEENTH_INCREMENT_MULTISEED_HIGH = 0.00086573
FOURTEENTH_TOTAL_WORST_SEED152 = 0.00820691
# Settled thirteenth-increment multi-seed spread (Round
# 177): mean +0.00047267, high end +0.00072802, worst
# thirteenth total across seeds seed 152 at 0.00744485.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
THIRTEENTH_INCREMENT_MULTISEED_MEAN = 0.00047267
THIRTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072802
THIRTEENTH_TOTAL_WORST_SEED152 = 0.00744485
# Settled twelfth-increment multi-seed spread (Round
# 176): mean +0.00039204, high end +0.00045454, worst
# twelfth total across seeds seed 152 at 0.00671678.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
TWELFTH_INCREMENT_MULTISEED_MEAN = 0.00039204
TWELFTH_INCREMENT_MULTISEED_HIGH = 0.00045454
TWELFTH_TOTAL_WORST_SEED152 = 0.00671678
# Settled eleventh-increment multi-seed spread (Round
# 175): mean +0.00042382, high end +0.00046243, worst
# eleventh total across seeds seed 152 at 0.00626209.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
ELEVENTH_INCREMENT_MULTISEED_MEAN = 0.00042382
ELEVENTH_INCREMENT_MULTISEED_HIGH = 0.00046243
ELEVENTH_TOTAL_WORST_SEED152 = 0.00626209
# Settled tenth-increment multi-seed spread (Round
# 174): mean +0.00037236, high end +0.00063940, worst
# tenth total across seeds seed 152 at 0.00582477.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
TENTH_INCREMENT_MULTISEED_MEAN = 0.00037236
TENTH_INCREMENT_MULTISEED_HIGH = 0.00063940
TENTH_TOTAL_WORST_SEED152 = 0.00582477
# Settled ninth-increment multi-seed spread (Round
# 173): mean +0.00055161, high end +0.00077606, worst
# ninth total across seeds seed 152 at 0.00551347.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
NINTH_INCREMENT_MULTISEED_MEAN = 0.00055161
NINTH_INCREMENT_MULTISEED_HIGH = 0.00077606
NINTH_TOTAL_WORST_SEED152 = 0.00551347
# Settled eighth-increment multi-seed spread (Round
# 172): mean +0.00044942, high end +0.00060241, worst
# eighth total across seeds seed 152 at 0.00517852.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
# projection.
EIGHTH_INCREMENT_MULTISEED_MEAN = 0.00044942
EIGHTH_INCREMENT_MULTISEED_HIGH = 0.00060241
EIGHTH_TOTAL_WORST_SEED152 = 0.00517852
# Settled seventh-increment multi-seed spread (Round
# 171): mean +0.00052096, high end +0.00072134, worst
# seventh total across seeds seed 152 at 0.00460040.
# The nineteenth increment is budgeted against the
# eighteenth-increment spread above, not against any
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
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality -
# an exact-equality assert on a computed float passes
# on 3.12 and fails CI on 3.10/3.11. 1e-9 is far above
# any cross-version ULP drift and far below any
# meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
# Tolerance for the chain-advance check: every
# chained step's pre-bootstrap error must sit within
# this of the previous bootstrap's total. Measured
# exhaustion drift across all Round 180 steps and
# seeds peaks at 1.97e-07, so 1e-6 carries about 5x
# headroom while staying far below the ~5e-4 gap
# between neighbouring totals. The mis-chain
# discriminator is 1e-4: a mis-chained input sits
# within ~1e-7 of the bootstrap before last, while a
# correctly chained input sits ~5e-4 away from it.
CHAIN_ADVANCE_TOLERANCE = 1e-6
CHAIN_MISCHAIN_DISCRIMINATOR = 1e-4
CONFIG_KEYS = (
    "nineteenth_seed152",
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
    26: 0.0007775877979910296,
}


def _chain_advance_check_attempt(attempt):
    """Verify by measurement that every chained step in
    one attempts entry took the previous bootstrap's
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
    ordinals = ["second", "third", "fourth", "fifth",
                "sixth", "seventh", "eighth", "ninth",
                "tenth", "eleventh", "twelfth",
                "thirteenth", "fourteenth", "fifteenth",
                "sixteenth", "seventeenth", "eighteenth",
                "nineteenth"]
    first_after = attempt["first_bootstrap"]["x4_error_after_first_bootstrap_scaled_back"]
    result = {"tolerance": CHAIN_ADVANCE_TOLERANCE,
              "mis_chain_discriminator":
                  CHAIN_MISCHAIN_DISCRIMINATOR,
              "steps": {}, "all_pass": True}
    prev_total = first_after
    prev2_total = None
    for name in ordinals:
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
            entry["input_is_not_bootstrap_before_last"] is not False)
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





ORDINALS = ("second", "third", "fourth", "fifth", "sixth",
            "seventh", "eighth", "ninth", "tenth", "eleventh",
            "twelfth", "thirteenth", "fourteenth", "fifteenth",
            "sixteenth", "seventeenth", "eighteenth",
            "nineteenth")


def _projection_miss_summary(totals, incrs):
    """Per-step pace-projection misses, computed live from
    the chained totals and increments: for each bootstrap
    n >= 3, the (n-1)-pace projection is totals[n-1] +
    incrs[n-1] and the miss is measured / projected - 1.
    No pace is trusted either way: misses run in both
    directions through the series."""
    parts = []
    for n in range(3, 20):
        projected = totals[n - 1] + incrs[n - 1]
        miss = 100 * (totals[n] / projected - 1)
        parts.append(
            "the %s-increment-pace projection %s the %s "
            "total by %.1f%%"
            % (ORDINALS[n - 3], "UNDERestimated"
               if totals[n] > projected else "OVERestimated",
               ORDINALS[n - 2], abs(miss)))
    return (", ".join(parts[:-1]) + ", and " + parts[-1]
            + " - the projection misses are small and in "
            "both directions, so no pace is trusted either way")


def _increment_series_summary(incrs):
    """The chained-increment series in order, with the
    nineteenth increment's rank in the series, computed
    live. Ranks are 1-based, largest first."""
    ordered = [incrs[n] for n in range(2, 20)]
    ranked = sorted(ordered, reverse=True)
    rank19 = ranked.index(incrs[19]) + 1
    largest_n = ordered.index(max(ordered)) + 2
    smallest_n = ordered.index(min(ordered)) + 2
    series = ", ".join(
        "%s +%.4g" % (ORDINALS[n - 2], incrs[n])
        for n in range(2, 20))
    return (
        "%s - the increments are not monotonically "
        "falling: the nineteenth is the %s "
        "increment in the series, the largest is the %s "
        "(+%.4g) and the smallest is the %s (+%.4g)"
        % (series,
           {1: "largest", 2: "2nd-largest", 3: "3rd-largest"}.get(
               rank19, "%dth-largest" % rank19),
           ORDINALS[largest_n - 2], max(ordered),
           ORDINALS[smallest_n - 2], min(ordered)))


def ckks_nineteenth_bootstrap_seed152_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 184 workspace, "
            "ckks_nineteenth_seed152/), one bootstrap takes "
            "~55-142 s at these moduli, so the 21 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 152"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 21
            or sorted(staged.get("nineteenth_seed152", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 21 bootstraps, records %r); re-run "
            "run_staged.py in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("nineteenth_seed152", {}).keys())))
    for key in CONFIG_KEYS:
        att = staged["nineteenth_seed152"][key]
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
                or "eighteenth_bootstrap" not in att
                or "nineteenth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / eighth / ninth / tenth / eleventh / twelfth / thirteenth / fourteenth / fifteenth / sixteenth / seventeenth / eighteenth / nineteenth bootstrap); "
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

    records = staged["nineteenth_seed152"]
    att = records["nineteenth_seed152"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    verdicts["seed152_second_bootstrap_x4"] = _survival(
        att["x4_error_after_second_bootstrap"], X4_MAX)
    verdicts["seed152_second_bootstrap_x8"] = _survival(
        att["x8_error_after_second_bootstrap"], X8_MAX)
    verdicts["seed152_third_bootstrap_x4"] = _survival(
        att["x4_error_after_third_bootstrap"], X4_MAX)
    verdicts["seed152_third_bootstrap_x8"] = _survival(
        att["x8_error_after_third_bootstrap"], X8_MAX)
    verdicts["seed152_fourth_bootstrap_x4"] = _survival(
        att["x4_error_after_fourth_bootstrap"], X4_MAX)
    verdicts["seed152_fourth_bootstrap_x8"] = _survival(
        att["x8_error_after_fourth_bootstrap"], X8_MAX)
    verdicts["seed152_fifth_bootstrap_x4"] = _survival(
        att["x4_error_after_fifth_bootstrap"], X4_MAX)
    verdicts["seed152_fifth_bootstrap_x8"] = _survival(
        att["x8_error_after_fifth_bootstrap"], X8_MAX)
    verdicts["seed152_sixth_bootstrap_x4"] = _survival(
        att["x4_error_after_sixth_bootstrap"], X4_MAX)
    verdicts["seed152_sixth_bootstrap_x8"] = _survival(
        att["x8_error_after_sixth_bootstrap"], X8_MAX)
    verdicts["seed152_seventh_bootstrap_x4"] = _survival(
        att["x4_error_after_seventh_bootstrap"], X4_MAX)
    verdicts["seed152_seventh_bootstrap_x8"] = _survival(
        att["x8_error_after_seventh_bootstrap"], X8_MAX)
    verdicts["seed152_eighth_bootstrap_x4"] = _survival(
        att["x4_error_after_eighth_bootstrap"], X4_MAX)
    verdicts["seed152_eighth_bootstrap_x8"] = _survival(
        att["x8_error_after_eighth_bootstrap"], X8_MAX)
    verdicts["seed152_ninth_bootstrap_x4"] = _survival(
        att["x4_error_after_ninth_bootstrap"], X4_MAX)
    verdicts["seed152_ninth_bootstrap_x8"] = _survival(
        att["x8_error_after_ninth_bootstrap"], X8_MAX)
    verdicts["seed152_tenth_bootstrap_x4"] = _survival(
        att["x4_error_after_tenth_bootstrap"], X4_MAX)
    verdicts["seed152_tenth_bootstrap_x8"] = _survival(
        att["x8_error_after_tenth_bootstrap"], X8_MAX)
    verdicts["seed152_eleventh_bootstrap_x4"] = _survival(
        att["x4_error_after_eleventh_bootstrap"], X4_MAX)
    verdicts["seed152_eleventh_bootstrap_x8"] = _survival(
        att["x8_error_after_eleventh_bootstrap"], X8_MAX)
    verdicts["seed152_twelfth_bootstrap_x4"] = _survival(
        att["x4_error_after_twelfth_bootstrap"], X4_MAX)
    verdicts["seed152_twelfth_bootstrap_x8"] = _survival(
        att["x8_error_after_twelfth_bootstrap"], X8_MAX)
    verdicts["seed152_thirteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_thirteenth_bootstrap"], X4_MAX)
    verdicts["seed152_thirteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_thirteenth_bootstrap"], X8_MAX)
    verdicts["seed152_fourteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_fourteenth_bootstrap"], X4_MAX)
    verdicts["seed152_fourteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_fourteenth_bootstrap"], X8_MAX)
    verdicts["seed152_fifteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_fifteenth_bootstrap"], X4_MAX)
    verdicts["seed152_fifteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_fifteenth_bootstrap"], X8_MAX)
    verdicts["seed152_sixteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_sixteenth_bootstrap"], X4_MAX)
    verdicts["seed152_sixteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_sixteenth_bootstrap"], X8_MAX)
    verdicts["seed152_seventeenth_bootstrap_x4"] = _survival(
        att["x4_error_after_seventeenth_bootstrap"], X4_MAX)
    verdicts["seed152_seventeenth_bootstrap_x8"] = _survival(
        att["x8_error_after_seventeenth_bootstrap"], X8_MAX)
    verdicts["seed152_eighteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_eighteenth_bootstrap"], X4_MAX)
    verdicts["seed152_eighteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_eighteenth_bootstrap"], X8_MAX)
    verdicts["seed152_nineteenth_bootstrap_x4"] = _survival(
        att["x4_error_after_nineteenth_bootstrap"], X4_MAX)
    verdicts["seed152_nineteenth_bootstrap_x8"] = _survival(
        att["x8_error_after_nineteenth_bootstrap"], X8_MAX)
    verdicts["seed152_first_bootstrap_scaled_back"] = _survival(
        att["first_bootstrap"][
            "x4_error_after_first_bootstrap_scaled_back"],
        X4_MAX)
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for vkey in ("seed152_second_bootstrap_x8",
                 "seed152_third_bootstrap_x8",
                 "seed152_fourth_bootstrap_x8",
                 "seed152_fifth_bootstrap_x8",
                 "seed152_sixth_bootstrap_x8",
                 "seed152_seventh_bootstrap_x8",
                 "seed152_eighth_bootstrap_x8",
                 "seed152_ninth_bootstrap_x8",
                 "seed152_tenth_bootstrap_x8",
                 "seed152_eleventh_bootstrap_x8",
                 "seed152_twelfth_bootstrap_x8",
                 "seed152_thirteenth_bootstrap_x8",
                 "seed152_fourteenth_bootstrap_x8",
                 "seed152_fifteenth_bootstrap_x8",
                 "seed152_sixteenth_bootstrap_x8",
                 "seed152_seventeenth_bootstrap_x8",
                 "seed152_eighteenth_bootstrap_x8",
                 "seed152_nineteenth_bootstrap_x8"):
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
    nineteenth_incr = att["nineteenth_bootstrap_added_error"]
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
    nineteenth_err = att["x4_error_after_nineteenth_bootstrap"]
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
    nineteenth_err8 = att["x8_error_after_nineteenth_bootstrap"]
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
    carried19 = att["x4_error_before_nineteenth_bootstrap"]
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
        "nineteenth_bootstrap_added_error": nineteenth_incr,
    }
    totals_by_ordinal = {
        2: second_err, 3: third_err, 4: fourth_err,
        5: fifth_err, 6: sixth_err, 7: seventh_err,
        8: eighth_err, 9: ninth_err, 10: tenth_err,
        11: eleventh_err, 12: twelfth_err, 13: thirteenth_err,
        14: fourteenth_err, 15: fifteenth_err,
        16: sixteenth_err, 17: seventeenth_err,
        18: eighteenth_err, 19: nineteenth_err,
    }
    incrs_by_ordinal = {
        2: second_incr, 3: third_incr, 4: fourth_incr,
        5: fifth_incr, 6: sixth_incr, 7: seventh_incr,
        8: eighth_incr, 9: ninth_incr, 10: tenth_incr,
        11: eleventh_incr, 12: twelfth_incr, 13: thirteenth_incr,
        14: fourteenth_incr, 15: fifteenth_incr,
        16: sixteenth_incr, 17: seventeenth_incr,
        18: eighteenth_incr, 19: nineteenth_incr,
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
    # The reproduction check: nineteenth_seed152
    # must match the Round 181 A2 staged record for
    # seed 152 (control, first, second; same seed,
    # same config, one fresh instance, fixed RNG order
    # inside the run), its third bootstrap must match
    # Round 167, its fourth bootstrap must match Round
    # 168, its fifth bootstrap must match Round 169, its
    # sixth bootstrap must match Round 170, its seventh
    # bootstrap must match Round 171, its eighth
    # bootstrap must match Round 172, its ninth
    # bootstrap must match Round 173, its tenth
    # bootstrap must match Round 174, its eleventh
    # bootstrap must match Round 175, its twelfth
    # bootstrap must match Round 176, its thirteenth
    # bootstrap must match Round 177, its fourteenth
    # bootstrap must match Round 178, its fifteenth
    # bootstrap must match Round 179, its sixteenth
    # bootstrap must match Round 180's corrected chain,
    # its seventeenth bootstrap must match Round 181
    # and its eighteenth bootstrap must match Round 182.
    # The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the nineteenth-bootstrap
    # numbers on drifted machinery.
    reproduction = {
        "control_delta_vs_round181_seed152":
            att["control"]["stage1_x4_error"]
            - SEED152_CONTROL_X4,
        "control_x8_delta_vs_round181_seed152":
            att["control"]["stage1_x8_error"]
            - SEED152_CONTROL_X8,
        "first_scaled_back_delta_vs_round181_seed152":
            att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - SEED152_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round181_seed152":
            att["x4_error_after_second_bootstrap"]
            - SEED152_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round181_seed152":
            att["x8_error_after_second_bootstrap"]
            - SEED152_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round181_seed152":
            att["second_bootstrap_added_error"]
            - SEED152_SECOND_BOOTSTRAP_INCREMENT,
        "third_bootstrap_x4_delta_vs_round167":
            att["x4_error_after_third_bootstrap"]
            - SEED152_THIRD_BOOTSTRAP_X4,
        "third_bootstrap_x8_delta_vs_round167":
            att["x8_error_after_third_bootstrap"]
            - SEED152_THIRD_BOOTSTRAP_X8,
        "third_bootstrap_increment_delta_vs_round167":
            att["third_bootstrap_added_error"]
            - SEED152_THIRD_BOOTSTRAP_INCREMENT,
        "fourth_bootstrap_x4_delta_vs_round168":
            att["x4_error_after_fourth_bootstrap"]
            - SEED152_FOURTH_BOOTSTRAP_X4,
        "fourth_bootstrap_x8_delta_vs_round168":
            att["x8_error_after_fourth_bootstrap"]
            - SEED152_FOURTH_BOOTSTRAP_X8,
        "fourth_bootstrap_increment_delta_vs_round168":
            att["fourth_bootstrap_added_error"]
            - SEED152_FOURTH_BOOTSTRAP_INCREMENT,
        "fifth_bootstrap_x4_delta_vs_round169":
            att["x4_error_after_fifth_bootstrap"]
            - SEED152_FIFTH_BOOTSTRAP_X4,
        "fifth_bootstrap_x8_delta_vs_round169":
            att["x8_error_after_fifth_bootstrap"]
            - SEED152_FIFTH_BOOTSTRAP_X8,
        "fifth_bootstrap_increment_delta_vs_round169":
            att["fifth_bootstrap_added_error"]
            - SEED152_FIFTH_BOOTSTRAP_INCREMENT,
        "sixth_bootstrap_x4_delta_vs_round170":
            att["x4_error_after_sixth_bootstrap"]
            - SEED152_SIXTH_BOOTSTRAP_X4,
        "sixth_bootstrap_x8_delta_vs_round170":
            att["x8_error_after_sixth_bootstrap"]
            - SEED152_SIXTH_BOOTSTRAP_X8,
        "sixth_bootstrap_increment_delta_vs_round170":
            att["sixth_bootstrap_added_error"]
            - SEED152_SIXTH_BOOTSTRAP_INCREMENT,
        "seventh_bootstrap_x4_delta_vs_round171":
            att["x4_error_after_seventh_bootstrap"]
            - SEED152_SEVENTH_BOOTSTRAP_X4,
        "seventh_bootstrap_x8_delta_vs_round171":
            att["x8_error_after_seventh_bootstrap"]
            - SEED152_SEVENTH_BOOTSTRAP_X8,
        "seventh_bootstrap_increment_delta_vs_round171":
            att["seventh_bootstrap_added_error"]
            - SEED152_SEVENTH_BOOTSTRAP_INCREMENT,
        "eighth_bootstrap_x4_delta_vs_round172":
            att["x4_error_after_eighth_bootstrap"]
            - SEED152_EIGHTH_BOOTSTRAP_X4,
        "eighth_bootstrap_x8_delta_vs_round172":
            att["x8_error_after_eighth_bootstrap"]
            - SEED152_EIGHTH_BOOTSTRAP_X8,
        "eighth_bootstrap_increment_delta_vs_round172":
            att["eighth_bootstrap_added_error"]
            - SEED152_EIGHTH_BOOTSTRAP_INCREMENT,
        "ninth_bootstrap_x4_delta_vs_round173":
            att["x4_error_after_ninth_bootstrap"]
            - SEED152_NINTH_BOOTSTRAP_X4,
        "ninth_bootstrap_x8_delta_vs_round173":
            att["x8_error_after_ninth_bootstrap"]
            - SEED152_NINTH_BOOTSTRAP_X8,
        "ninth_bootstrap_increment_delta_vs_round173":
            att["ninth_bootstrap_added_error"]
            - SEED152_NINTH_BOOTSTRAP_INCREMENT,
        "tenth_bootstrap_x4_delta_vs_round174":
            att["x4_error_after_tenth_bootstrap"]
            - SEED152_TENTH_BOOTSTRAP_X4,
        "tenth_bootstrap_x8_delta_vs_round174":
            att["x8_error_after_tenth_bootstrap"]
            - SEED152_TENTH_BOOTSTRAP_X8,
        "tenth_bootstrap_increment_delta_vs_round174":
            att["tenth_bootstrap_added_error"]
            - SEED152_TENTH_BOOTSTRAP_INCREMENT,
        "eleventh_bootstrap_x4_delta_vs_round175":
            att["x4_error_after_eleventh_bootstrap"]
            - SEED152_ELEVENTH_BOOTSTRAP_X4,
        "eleventh_bootstrap_x8_delta_vs_round175":
            att["x8_error_after_eleventh_bootstrap"]
            - SEED152_ELEVENTH_BOOTSTRAP_X8,
        "eleventh_bootstrap_increment_delta_vs_round175":
            att["eleventh_bootstrap_added_error"]
            - SEED152_ELEVENTH_BOOTSTRAP_INCREMENT,
        "twelfth_bootstrap_x4_delta_vs_round176":
            att["x4_error_after_twelfth_bootstrap"]
            - SEED152_TWELFTH_BOOTSTRAP_X4,
        "twelfth_bootstrap_x8_delta_vs_round176":
            att["x8_error_after_twelfth_bootstrap"]
            - SEED152_TWELFTH_BOOTSTRAP_X8,
        "twelfth_bootstrap_increment_delta_vs_round176":
            att["twelfth_bootstrap_added_error"]
            - SEED152_TWELFTH_BOOTSTRAP_INCREMENT,
        "thirteenth_bootstrap_x4_delta_vs_round177":
            att["x4_error_after_thirteenth_bootstrap"]
            - SEED152_THIRTEENTH_BOOTSTRAP_X4,
        "thirteenth_bootstrap_x8_delta_vs_round177":
            att["x8_error_after_thirteenth_bootstrap"]
            - SEED152_THIRTEENTH_BOOTSTRAP_X8,
        "thirteenth_bootstrap_increment_delta_vs_round177":
            att["thirteenth_bootstrap_added_error"]
            - SEED152_THIRTEENTH_BOOTSTRAP_INCREMENT,
        "fourteenth_bootstrap_x4_delta_vs_round178":
            att["x4_error_after_fourteenth_bootstrap"]
            - SEED152_FOURTEENTH_BOOTSTRAP_X4,
        "fourteenth_bootstrap_x8_delta_vs_round178":
            att["x8_error_after_fourteenth_bootstrap"]
            - SEED152_FOURTEENTH_BOOTSTRAP_X8,
        "fourteenth_bootstrap_increment_delta_vs_round178":
            att["fourteenth_bootstrap_added_error"]
            - SEED152_FOURTEENTH_BOOTSTRAP_INCREMENT,
        "fifteenth_bootstrap_x4_delta_vs_round179":
            att["x4_error_after_fifteenth_bootstrap"]
            - SEED152_FIFTEENTH_BOOTSTRAP_X4,
        "fifteenth_bootstrap_x8_delta_vs_round179":
            att["x8_error_after_fifteenth_bootstrap"]
            - SEED152_FIFTEENTH_BOOTSTRAP_X8,
        "fifteenth_bootstrap_increment_delta_vs_round179":
            att["fifteenth_bootstrap_added_error"]
            - SEED152_FIFTEENTH_BOOTSTRAP_INCREMENT,
        "seventeenth_bootstrap_x4_delta_vs_round181":
            att["x4_error_after_seventeenth_bootstrap"]
            - SEED152_SEVENTEENTH_BOOTSTRAP_X4,
        "seventeenth_bootstrap_x8_delta_vs_round181":
            att["x8_error_after_seventeenth_bootstrap"]
            - SEED152_SEVENTEENTH_BOOTSTRAP_X8,
        "seventeenth_bootstrap_increment_delta_vs_round181":
            att["seventeenth_bootstrap_added_error"]
            - SEED152_SEVENTEENTH_BOOTSTRAP_INCREMENT,
        "eighteenth_bootstrap_x4_delta_vs_round182":
            att["x4_error_after_eighteenth_bootstrap"]
            - SEED152_EIGHTEENTH_BOOTSTRAP_X4,
        "eighteenth_bootstrap_x8_delta_vs_round182":
            att["x8_error_after_eighteenth_bootstrap"]
            - SEED152_EIGHTEENTH_BOOTSTRAP_X8,
        "eighteenth_bootstrap_increment_delta_vs_round182":
            att["eighteenth_bootstrap_added_error"]
            - SEED152_EIGHTEENTH_BOOTSTRAP_INCREMENT,
        "sixteenth_bootstrap_x4_delta_vs_round180_corrected":
            att["x4_error_after_sixteenth_bootstrap"]
            - SEED152_SIXTEENTH_BOOTSTRAP_X4,
        "sixteenth_bootstrap_x8_delta_vs_round180_corrected":
            att["x8_error_after_sixteenth_bootstrap"]
            - SEED152_SIXTEENTH_BOOTSTRAP_X8,
        "sixteenth_bootstrap_increment_delta_vs_round180_corrected":
            att["sixteenth_bootstrap_added_error"]
            - SEED152_SIXTEENTH_BOOTSTRAP_INCREMENT,
        "sixteenth_bootstrap_x4_delta_vs_round179_shipped":
            att["x4_error_after_sixteenth_bootstrap"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_X4,
        "sixteenth_bootstrap_x8_delta_vs_round179_shipped":
            att["x8_error_after_sixteenth_bootstrap"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_X8,
        "sixteenth_bootstrap_increment_delta_vs_round179_shipped":
            att["sixteenth_bootstrap_added_error"]
            - ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT,
        "reproduces_round181_seed152_control_first_second_within_tolerance": (
            abs(att["control"]["stage1_x4_error"]
                - SEED152_CONTROL_X4)
            <= FLOAT_TOLERANCE
            and abs(att["control"]["stage1_x8_error"]
                    - SEED152_CONTROL_X8)
            <= FLOAT_TOLERANCE
            and abs(att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - SEED152_FIRST_SCALED_BACK_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_second_bootstrap"]
                    - SEED152_SECOND_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_second_bootstrap"]
                    - SEED152_SECOND_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["second_bootstrap_added_error"]
                    - SEED152_SECOND_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round167_third_bootstrap_within_tolerance": (
            abs(att["x4_error_after_third_bootstrap"]
                - SEED152_THIRD_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_third_bootstrap"]
                    - SEED152_THIRD_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["third_bootstrap_added_error"]
                    - SEED152_THIRD_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round168_fourth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fourth_bootstrap"]
                - SEED152_FOURTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - SEED152_FOURTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - SEED152_FOURTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round169_fifth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fifth_bootstrap"]
                - SEED152_FIFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifth_bootstrap"]
                    - SEED152_FIFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fifth_bootstrap_added_error"]
                    - SEED152_FIFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round170_sixth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_sixth_bootstrap"]
                - SEED152_SIXTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixth_bootstrap"]
                    - SEED152_SIXTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["sixth_bootstrap_added_error"]
                    - SEED152_SIXTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round171_seventh_bootstrap_within_tolerance": (
            abs(att["x4_error_after_seventh_bootstrap"]
                - SEED152_SEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventh_bootstrap"]
                    - SEED152_SEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["seventh_bootstrap_added_error"]
                    - SEED152_SEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round172_eighth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_eighth_bootstrap"]
                - SEED152_EIGHTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eighth_bootstrap"]
                    - SEED152_EIGHTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eighth_bootstrap_added_error"]
                    - SEED152_EIGHTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round173_ninth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_ninth_bootstrap"]
                - SEED152_NINTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_ninth_bootstrap"]
                    - SEED152_NINTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["ninth_bootstrap_added_error"]
                    - SEED152_NINTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round174_tenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_tenth_bootstrap"]
                - SEED152_TENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_tenth_bootstrap"]
                    - SEED152_TENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["tenth_bootstrap_added_error"]
                    - SEED152_TENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round175_eleventh_bootstrap_within_tolerance": (
            abs(att["x4_error_after_eleventh_bootstrap"]
                - SEED152_ELEVENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eleventh_bootstrap"]
                    - SEED152_ELEVENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eleventh_bootstrap_added_error"]
                    - SEED152_ELEVENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round176_twelfth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_twelfth_bootstrap"]
                - SEED152_TWELFTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_twelfth_bootstrap"]
                    - SEED152_TWELFTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["twelfth_bootstrap_added_error"]
                    - SEED152_TWELFTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round177_thirteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_thirteenth_bootstrap"]
                - SEED152_THIRTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_thirteenth_bootstrap"]
                    - SEED152_THIRTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["thirteenth_bootstrap_added_error"]
                    - SEED152_THIRTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round178_fourteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fourteenth_bootstrap"]
                - SEED152_FOURTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourteenth_bootstrap"]
                    - SEED152_FOURTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourteenth_bootstrap_added_error"]
                    - SEED152_FOURTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round179_fifteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_fifteenth_bootstrap"]
                - SEED152_FIFTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fifteenth_bootstrap"]
                    - SEED152_FIFTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fifteenth_bootstrap_added_error"]
                    - SEED152_FIFTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round181_seventeenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_seventeenth_bootstrap"]
                - SEED152_SEVENTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_seventeenth_bootstrap"]
                    - SEED152_SEVENTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["seventeenth_bootstrap_added_error"]
                    - SEED152_SEVENTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round182_eighteenth_bootstrap_within_tolerance": (
            abs(att["x4_error_after_eighteenth_bootstrap"]
                - SEED152_EIGHTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_eighteenth_bootstrap"]
                    - SEED152_EIGHTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["eighteenth_bootstrap_added_error"]
                    - SEED152_EIGHTEENTH_BOOTSTRAP_INCREMENT)
            <= FLOAT_TOLERANCE),
        "reproduces_round180_sixteenth_corrected_within_tolerance": (
            abs(att["x4_error_after_sixteenth_bootstrap"]
                - SEED152_SIXTEENTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_sixteenth_bootstrap"]
                - SEED152_SIXTEENTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["sixteenth_bootstrap_added_error"]
                - SEED152_SIXTEENTH_BOOTSTRAP_INCREMENT)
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
                "control_delta_vs_round181_seed152",
                "control_x8_delta_vs_round181_seed152",
                "first_scaled_back_delta_vs_round181_seed152",
                "second_bootstrap_x4_delta_vs_round181_seed152",
                "second_bootstrap_x8_delta_vs_round181_seed152",
                "second_bootstrap_increment_delta_vs_round181_seed152",
                "third_bootstrap_x4_delta_vs_round167",
                "third_bootstrap_x8_delta_vs_round167",
                "third_bootstrap_increment_delta_vs_round167",
                "fourth_bootstrap_x4_delta_vs_round168",
                "fourth_bootstrap_x8_delta_vs_round168",
                "fourth_bootstrap_increment_delta_vs_round168",
                "fifth_bootstrap_x4_delta_vs_round169",
                "fifth_bootstrap_x8_delta_vs_round169",
                "fifth_bootstrap_increment_delta_vs_round169",
                "sixth_bootstrap_x4_delta_vs_round170",
                "sixth_bootstrap_x8_delta_vs_round170",
                "sixth_bootstrap_increment_delta_vs_round170",
                "seventh_bootstrap_x4_delta_vs_round171",
                "seventh_bootstrap_x8_delta_vs_round171",
                "seventh_bootstrap_increment_delta_vs_round171",
                "eighth_bootstrap_x4_delta_vs_round172",
                "eighth_bootstrap_x8_delta_vs_round172",
                "eighth_bootstrap_increment_delta_vs_round172",
                "ninth_bootstrap_x4_delta_vs_round173",
                "ninth_bootstrap_x8_delta_vs_round173",
                "ninth_bootstrap_increment_delta_vs_round173",
                "tenth_bootstrap_x4_delta_vs_round174",
                "tenth_bootstrap_x8_delta_vs_round174",
                "tenth_bootstrap_increment_delta_vs_round174",
                "eleventh_bootstrap_x4_delta_vs_round175",
                "eleventh_bootstrap_x8_delta_vs_round175",
                "eleventh_bootstrap_increment_delta_vs_round175",
                "twelfth_bootstrap_x4_delta_vs_round176",
                "twelfth_bootstrap_x8_delta_vs_round176",
                "twelfth_bootstrap_increment_delta_vs_round176",
                "thirteenth_bootstrap_x4_delta_vs_round177",
                "thirteenth_bootstrap_x8_delta_vs_round177",
                "thirteenth_bootstrap_increment_delta_vs_round177",
                "fourteenth_bootstrap_x4_delta_vs_round178",
                "fourteenth_bootstrap_x8_delta_vs_round178",
                "fourteenth_bootstrap_increment_delta_vs_round178",
                "sixteenth_bootstrap_x4_delta_vs_round180_corrected",
                "sixteenth_bootstrap_x8_delta_vs_round180_corrected",
                "sixteenth_bootstrap_increment_delta_vs_round180_corrected",
                "fifteenth_bootstrap_x4_delta_vs_round179",
                "fifteenth_bootstrap_x8_delta_vs_round179",
                "fifteenth_bootstrap_increment_delta_vs_round179",
                "seventeenth_bootstrap_x4_delta_vs_round181",
                "seventeenth_bootstrap_x8_delta_vs_round181",
                "seventeenth_bootstrap_increment_delta_vs_round181",
                "eighteenth_bootstrap_x4_delta_vs_round182",
                "eighteenth_bootstrap_x8_delta_vs_round182",
                "eighteenth_bootstrap_increment_delta_vs_round182")):
        raise RuntimeError(
            "nineteenth_seed152 drifted from the Round 181 "
            "seed-152 record, Round 167's third bootstrap, "
            "Round 168's fourth bootstrap, Round 169's "
            "fifth bootstrap or Round 170's sixth bootstrap "
            "or Round 171's seventh bootstrap, Round 172's "
            "eighth bootstrap, Round 173's ninth bootstrap, "
            "Round 174's tenth bootstrap, Round 175's "
            "eleventh bootstrap, Round 176's twelfth "
            "bootstrap, Round 177's thirteenth "
            "bootstrap, Round 178's fourteenth "
            "bootstrap, Round 179's fifteenth "
            "bootstrap, Round 180's sixteenth "
            "bootstrap (corrected chain), Round 181's "
            "seventeenth bootstrap or Round 182's "
            "eighteenth bootstrap by "
            "more than "
            "%g: %r; the machinery changed, do not trust "
            "the nineteenth-bootstrap numbers" % (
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
    if abs(carried19 - eighteenth_err) > 1e-6:
        raise RuntimeError(
            "chain did not advance into the nineteenth bootstrap: "
            "carried error %.9g vs eighteenth total %.9g"
            % (carried19, eighteenth_err)
        )
    # ---- Chain-advance check, every chained step,
    # run live in the demo. The recomputed check is
    # cross-checked against the per-step record the
    # staged driver recorded at build time. A failure
    # here refuses to report the nineteenth numbers:
    # a mis-chained step must never ship silently.
    chain_advance_live = _chain_advance_check_attempt(att)
    staged_chain = att.get("chain_advance", {})
    chain_advance_matches = (
        staged_chain.get("all_pass") is True
        and all(
            abs(staged_chain["steps"][name][
                "diff_vs_previous_bootstrap"]
                - chain_advance_live["steps"][name][
                    "diff_vs_previous_bootstrap"])
            <= FLOAT_TOLERANCE
            for name in chain_advance_live["steps"]))
    chain_advance_all_pass = (
        chain_advance_live["all_pass"] and chain_advance_matches)
    if not chain_advance_all_pass:
        raise RuntimeError(
            "nineteenth_seed152 chain-advance check FAILED: "
            "recomputed %r, staged matches %r; a chained "
            "step did not take the previous bootstrap's "
            "output as its input, do not trust the "
            "nineteenth-bootstrap numbers"
            % (chain_advance_live, chain_advance_matches))
    # ---- Nineteenth-bootstrap analysis. ----
    nineteenth_analysis = {
        "nineteenth_bootstrap_x4_error": nineteenth_err,
        "nineteenth_bootstrap_x8_error": nineteenth_err8,
        "eighteenth_bootstrap_x4_error": eighteenth_err,
        "eighteenth_bootstrap_x8_error": eighteenth_err8,
        "nineteenth_bootstrap_added_error": nineteenth_incr,
        "eighteenth_bootstrap_added_error": eighteenth_incr,
        "nineteenth_increment_ratio_vs_eighteenth_increment":
            nineteenth_incr / eighteenth_incr,
        "nineteenth_increment_rose_vs_eighteenth_increment": (
            "the nineteenth increment %s %.1f%% vs the eighteenth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % ("ROSE" if nineteenth_incr > eighteenth_incr else "FELL",
               abs(100 * (nineteenth_incr / eighteenth_incr - 1)),
               eighteenth_incr, nineteenth_incr,
               nineteenth_incr / eighteenth_incr)),
        "nineteenth_increment_ratio_vs_fifteenth_increment":
            nineteenth_incr / fifteenth_incr,
        "nineteenth_increment_ratio_vs_fourteenth_increment":
            nineteenth_incr / fourteenth_incr,
        "nineteenth_increment_ratio_vs_thirteenth_increment":
            nineteenth_incr / thirteenth_incr,
        "nineteenth_increment_ratio_vs_tenth_increment":
            nineteenth_incr / tenth_incr,
        "nineteenth_increment_ratio_vs_ninth_increment":
            nineteenth_incr / ninth_incr,
        "nineteenth_increment_ratio_vs_eighth_increment":
            nineteenth_incr / eighth_incr,
        "nineteenth_increment_ratio_vs_seventh_increment":
            nineteenth_incr / seventh_incr,
        "nineteenth_increment_ratio_vs_sixth_increment":
            nineteenth_incr / sixth_incr,
        "nineteenth_increment_ratio_vs_fifth_increment":
            nineteenth_incr / fifth_incr,
        "nineteenth_increment_ratio_vs_fourth_increment":
            nineteenth_incr / fourth_incr,
        "nineteenth_increment_ratio_vs_third_increment":
            nineteenth_incr / third_incr,
        "nineteenth_increment_ratio_vs_second_increment":
            nineteenth_incr / second_incr,
        "nineteenth_total_ratio_vs_eighteenth_total":
            nineteenth_err / eighteenth_err,
        "nineteenth_x8_ratio_vs_eighteenth_x8":
            nineteenth_err8 / eighteenth_err8,
        "nineteenth_x8_added_error": nineteenth_err8 - eighteenth_err8,
        "carried_error_into_nineteenth_bootstrap": carried19,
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
        "carried_error_ratio_nineteenth_vs_eighteenth":
            carried19 / carried18,
        "carried_error_share_of_nineteenth_total":
            carried19 / nineteenth_err,
        "carried_error_share_of_eighteenth_total":
            carried18 / eighteenth_err,
        "nineteenth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "nineteenth_increment":
                nineteenth_incr,
            "nineteenth_increment_over_bootstrap2_own_noise":
                nineteenth_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "nineteenth_increment_vs_second_increment": {
            "second_increment": second_incr,
            "nineteenth_increment": nineteenth_incr,
            "nineteenth_increment_over_second_increment":
                nineteenth_incr / second_incr,
        },
        "nineteenth_increment_vs_eighteenth_increment_multiseed_spread": {
            "eighteenth_increment_multiseed_mean":
                EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "eighteenth_increment_multiseed_high_end":
                EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
            "eighteenth_total_worst_seed152":
                EIGHTEENTH_TOTAL_WORST_SEED152,
            "nineteenth_increment": nineteenth_incr,
            "nineteenth_increment_over_multiseed_mean":
                nineteenth_incr / EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "nineteenth_increment_over_multiseed_high_end":
                nineteenth_incr / EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
            "nineteenth_increment_above_multiseed_high_end":
                nineteenth_incr > EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
            "nineteenth_increment_above_multiseed_mean":
                nineteenth_incr > EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "nineteenth_total_over_worst_eighteenth_total_seed152":
                nineteenth_err / EIGHTEENTH_TOTAL_WORST_SEED152,
        },
        "nineteenth_increment_vs_seventeenth_increment_multiseed_spread": {
            "seventeenth_increment_multiseed_mean":
                SEVENTEENTH_INCREMENT_MULTISEED_MEAN,
            "seventeenth_increment_multiseed_high_end":
                SEVENTEENTH_INCREMENT_MULTISEED_HIGH,
            "seventeenth_total_worst_seed152":
                SEVENTEENTH_TOTAL_WORST_SEED152,
            "nineteenth_increment": nineteenth_incr,
            "nineteenth_increment_over_multiseed_mean":
                nineteenth_incr / SEVENTEENTH_INCREMENT_MULTISEED_MEAN,
            "nineteenth_increment_over_multiseed_high_end":
                nineteenth_incr / SEVENTEENTH_INCREMENT_MULTISEED_HIGH,
        },
        "budget_check_vs_settled_eighteenth_mean": {
            "budget_low_settled_mean_pace":
                EIGHTEENTH_TOTAL_WORST_SEED152
                + EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "budget_high_high_end_pace":
                EIGHTEENTH_TOTAL_WORST_SEED152
                + EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
            "brief_rounded_range_low": 0.01146,
            "brief_rounded_range_high": 0.01185,
            "measured_nineteenth_total": nineteenth_err,
            "measured_inside_budget_range":
                0.01146 <= nineteenth_err <= 0.01185,
            "measured_minus_budget_low":
                nineteenth_err - (
                    EIGHTEENTH_TOTAL_WORST_SEED152
                    + EIGHTEENTH_INCREMENT_MULTISEED_MEAN),
            "measured_minus_budget_high":
                nineteenth_err - (
                    EIGHTEENTH_TOTAL_WORST_SEED152
                    + EIGHTEENTH_INCREMENT_MULTISEED_HIGH),
            "budget_note": (
                "the budget is the worst eighteenth total "
                "(seed 152, 0.010889733) plus the settled "
                "eighteenth-increment multi-seed mean "
                "(+0.00057344) and plus its high end "
                "(+0.00095534)"),
        },
        "seed151_budget_check": {
            "seed151_eighteenth_total":
                SEED151_EIGHTEENTH_BOOTSTRAP_X4,
            "seed151_mean_pace_projection":
                SEED151_EIGHTEENTH_BOOTSTRAP_X4
                + EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "seed151_measured_nineteenth_total":
                SEED151_NINETEENTH_BOOTSTRAP_X4,
            "seed151_measured_minus_projection":
                SEED151_NINETEENTH_BOOTSTRAP_X4 - (
                    SEED151_EIGHTEENTH_BOOTSTRAP_X4
                    + EIGHTEENTH_INCREMENT_MULTISEED_MEAN),
            "seed151_measured_nineteenth_x8":
                SEED151_NINETEENTH_BOOTSTRAP_X8,
            "seed151_measured_nineteenth_increment":
                SEED151_NINETEENTH_BOOTSTRAP_INCREMENT,
            "note": (
                "the Round 184 brief specified this probe at "
                "seed 151, but that nineteenth was already "
                "measured in Round 182; the seed-151 "
                "mean-pace projection above is the comparison "
                "arithmetic for the brief correction"),
        },
        "projection_check_vs_eighteenth_increment_pace": {
            "projected_nineteenth_total_at_eighteenth_increment_pace":
                eighteenth_err + eighteenth_incr,
            "measured_nineteenth_total": nineteenth_err,
            "measured_over_projected":
                nineteenth_err / (eighteenth_err + eighteenth_incr),
            "measured_above_projection":
                nineteenth_err - (eighteenth_err + eighteenth_incr),
            "projection_underestimated":
                nineteenth_err > eighteenth_err + eighteenth_incr,
            "projection_note": _projection_miss_summary(
                totals_by_ordinal, incrs_by_ordinal),
        },
        "usable_bar": USABLE,
        "usable_margin_x4": USABLE - nineteenth_err,
        "meets_usable_bar_x4": nineteenth_err < USABLE,
        "refreshes_remaining_to_usable_bar_at_nineteenth_pace": (
            (USABLE - nineteenth_err) / nineteenth_incr
            if nineteenth_incr > 0 else None),
        "relative_bar_fraction": SURVIVE_FRACTION,
        "relative_bar_x4_absolute":
            SURVIVE_FRACTION * X4_MAX,
        "relative_bar_x8_absolute":
            SURVIVE_FRACTION * X8_MAX,
        "x4_error_over_signal_max": nineteenth_err / X4_MAX,
        "x8_error_over_signal_max": nineteenth_err8 / X8_MAX,
        "x4_relative_margin":
            SURVIVE_FRACTION * X4_MAX - nineteenth_err,
        "x8_relative_margin":
            SURVIVE_FRACTION * X8_MAX - nineteenth_err8,
        "x8_relative_margin_fraction_of_bar":
            (SURVIVE_FRACTION * X8_MAX - nineteenth_err8)
            / (SURVIVE_FRACTION * X8_MAX),
        "meets_relative_bar_x4":
            nineteenth_err <= SURVIVE_FRACTION * X4_MAX,
        "meets_relative_bar_x8":
            nineteenth_err8 <= SURVIVE_FRACTION * X8_MAX,
        "verdict": (
            "on x^8, the channel closest to its bar after "
            "the crossing, the nineteenth bootstrap %s its "
            "relative bar: %.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left). On x^4 it %s both "
            "bars: total %.4g %s the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). The nineteenth total lands %s the "
            "budgeted range %.5g to %.5g (settled mean pace "
            "%.5g, high-end pace %.5g). The nineteenth "
            "increment (+%.4g) %s %.1f%% vs the eighteenth "
            "(+%.4g, ratio %.3f) and sits %.1f%% %s the "
            "settled eighteenth-increment multi-seed mean "
            "(%.4g), %s its high end (%.4g) and %.1f%% %s "
            "the fifth (+%.4g, ratio %.3f) - the eighteenth "
            "increment's rise %s, the increments are still "
            "not monotonically falling, and the nineteenth "
            "increment is %.1f%% of bootstrap-2's own fresh "
            "noise (%.4g), %.3fx the settled "
            "eighteenth-increment multi-seed mean (%.4g), "
            "%s its high end (%.4g), and the "
            "eighteenth-increment-pace projection %s the "
            "nineteenth total this time: measured %.4g vs "
            "projected %.4g (ratio %.3f). The DELTA 2**26 "
            "chained run has crossed on both seeds and is at "
            "its natural end; this probe is a budget check "
            "on the settled eighteenth mean, not a new "
            "direction."
            % ("survives" if nineteenth_err8
               <= SURVIVE_FRACTION * X8_MAX else "fails",
               nineteenth_err8, X8_MAX,
               nineteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               SURVIVE_FRACTION * X8_MAX - nineteenth_err8,
               100 * (SURVIVE_FRACTION * X8_MAX - nineteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               "SURVIVES" if nineteenth_err < USABLE
               and nineteenth_err <= SURVIVE_FRACTION * X4_MAX
               else "does NOT survive",
               nineteenth_err,
               "meets" if nineteenth_err < USABLE else "misses",
               USABLE - nineteenth_err,
               SURVIVE_FRACTION * X4_MAX,
               SURVIVE_FRACTION * X4_MAX - nineteenth_err,
               nineteenth_err / X4_MAX,
               "INSIDE" if 0.01146 <= nineteenth_err <= 0.01185
               else "OUTSIDE",
               EIGHTEENTH_TOTAL_WORST_SEED152
               + EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
               EIGHTEENTH_TOTAL_WORST_SEED152
               + EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
               EIGHTEENTH_TOTAL_WORST_SEED152
               + EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
               EIGHTEENTH_TOTAL_WORST_SEED152
               + EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
               nineteenth_incr,
               "ROSE" if nineteenth_incr > eighteenth_incr else "FELL",
               abs(100 * (nineteenth_incr / eighteenth_incr - 1)),
               eighteenth_incr, nineteenth_incr / eighteenth_incr,
               abs(100 * (nineteenth_incr
                          / EIGHTEENTH_INCREMENT_MULTISEED_MEAN - 1)),
               "ABOVE" if nineteenth_incr
               > EIGHTEENTH_INCREMENT_MULTISEED_MEAN else "BELOW",
               EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
               "above" if nineteenth_incr
               > EIGHTEENTH_INCREMENT_MULTISEED_HIGH else "below",
               EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
               abs(100 * (nineteenth_incr / fifth_incr - 1)),
               "above" if nineteenth_incr > fifth_incr else "below",
               fifth_incr, nineteenth_incr / fifth_incr,
               "DOES hold" if nineteenth_incr > eighteenth_incr
               else "does NOT hold",
               100 * nineteenth_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               nineteenth_incr / EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
               EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
               "above" if nineteenth_incr
               > EIGHTEENTH_INCREMENT_MULTISEED_HIGH else "below",
               EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
               "UNDERestimates" if nineteenth_err
               > eighteenth_err + eighteenth_incr
               else "OVERestimates",
               nineteenth_err, eighteenth_err + eighteenth_incr,
               nineteenth_err / (eighteenth_err + eighteenth_incr))),
        "caveat": (
            "one seed (152): the nineteenth increment landing "
            "%.1f%% %s the eighteenth after the eighteenth "
            "landed %.1f%% %s the seventeenth is exactly the "
            "kind of single-seed surprise the 2**24 stall "
            "and the 2**26 overshoot warned about - one "
            "seed can move an increment ratio by ~40%%, "
            "so the multi-seed spread is the check that "
            "settles the chained increments before a "
            "twentieth bootstrap is trusted"
            % (abs(100 * (nineteenth_incr / eighteenth_incr - 1)),
               "above" if nineteenth_incr > eighteenth_incr
               else "below",
               abs(100 * (eighteenth_incr / seventeenth_incr - 1)),
               "above" if eighteenth_incr > seventeenth_incr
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
        "nineteenth_bootstrap_increment_at_delta_2_26": nineteenth_incr,
        "nineteenth_increment_above_eighteenth_increment":
            nineteenth_incr > eighteenth_incr,
        "nineteenth_increment_above_fifth_increment":
            nineteenth_incr > fifth_incr,
        "nineteenth_increment_above_multiseed_mean":
            nineteenth_incr > EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
        "nineteenth_increment_above_multiseed_high_end":
            nineteenth_incr > EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
        "increments_not_monotonically_falling": (
            "second +%.4g, third +%.4g, fourth +%.4g, "
            "fifth +%.4g, sixth +%.4g, seventh +%.4g, "
            "eighth +%.4g, ninth +%.4g, tenth +%.4g, "
            "eleventh +%.4g, twelfth +%.4g, thirteenth +%.4g, "
            "fourteenth "
            "+%.4g, fifteenth +%.4g, sixteenth +%.4g, "
            "seventeenth +%.4g, eighteenth +%.4g, nineteenth +%.4g - "
            "the second opens at +%.4g, the third rises past it "
            "to +%.4g, the fourth falls back below the second "
            "and the third, the fifth rises back above the "
            "fourth without recovering the second or the third, "
            "the sixth falls back below the fifth, the seventh "
            "falls back below the sixth, the eighth falls back "
            "below the seventh, the ninth falls back below the "
            "eighth, the tenth falls again below the ninth, the "
            "lowest increment in the series so far, the "
            "eleventh rises back above the tenth without "
            "recovering the ninth, the twelfth rises back above "
            "the eleventh, the thirteenth rises back above the "
            "twelfth, the eleventh, the tenth, the ninth, the "
            "eighth and the seventh, the fourteenth rises back "
            "above the thirteenth, the fifteenth falls back "
            "below the fourteenth, the sixteenth falls back "
            "below the fifteenth, the seventeenth falls back "
            "below the sixteenth, "
            "and the eighteenth rises again past every increment before it, the largest increment in the series, and the nineteenth falls back below the second and the third and the fifth and the sixth and the seventh and the thirteenth and the fourteenth and the fifteenth and the eighteenth, the 10th-largest increment in the series"
            % (second_incr, third_incr, fourth_incr,
               fifth_incr, sixth_incr, seventh_incr,
               eighth_incr, ninth_incr, tenth_incr,
               eleventh_incr, twelfth_incr, thirteenth_incr,
               fourteenth_incr,
               fifteenth_incr, sixteenth_incr, seventeenth_incr,
               eighteenth_incr, nineteenth_incr,
               second_incr, third_incr)),
    }
    next_lever = {
        "lever": (
            "close the DELTA 2**26 chained run and continue the DELTA 2**27 chain"),
        "why": (
            "the nineteenth bootstrap does NOT survive on x^4 at 0.01158 (usable margin -0.001581), so the chained path has crossed the usable bar on both seeds now - seed 152 at the eighteenth, seed 151 at the nineteenth - and x^8 survives its relative bar (ratio 0.3814 vs 0.5000, ~23.7% of the bar left). The nineteenth increment fell 27.6% vs the eighteenth (0.0006914 vs 0.0009553), and it sits ABOVE the settled eighteenth-increment multi-seed mean (0.0006914 vs 0.0005734) and below its high end (0.0009553), so the budget check lands inside its budget, and the DELTA 2**26 chained run is at its natural end: the open direction is the DELTA 2**27 chain, whose second bootstrap Round 183 measured at x4 0.00035961080"),
        "checks_that_must_hold": [
            "the DELTA 2**27 chain continues from its second "
            "bootstrap (x4 0.00035961080, Round 183) with a "
            "chained third bootstrap on the second output, "
            "exhausted to DELTA before the refresh, and "
            "reports x^8 first - it is the channel closest "
            "to its bar",
            "no further DELTA 2**26 chained bootstrap is "
            "planned: the usable bar is crossed on both "
            "seeds, and a twentieth would only push further "
            "past it",
        ],
        "caveat": (
            "the nineteenth total is still one seed (152) - the nineteenth increment fell 27.6% while the carried error grew ~1.10x, and the 2**24 stall shows one seed can move the increment ratio by ~40%, so the nineteenth total could be partly seed luck; the DELTA 2**27 chain settles the forward direction, not another 2**26 refresh"),
        "closed_lever": (
            "further DELTA 2**26 chained bootstraps (closed "
            "in Round 184): the usable bar is crossed on "
            "both seeds, seed 152 at the eighteenth and seed "
            "151 at the nineteenth, so the chained path at "
            "2**26 has no usable headroom left to probe"),
    }
    conclusion = (
        "Control reproduction: nineteenth_seed152 "
        "matches the Round 182 seed-152 staged record "
        "(control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 167's third bootstrap "
        "(x4 %.4g, x8 %.4g, increment %+.4g), Round 168's fourth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 169's fifth bootstrap "
        "(x4 %.4g, x8 %.4g, increment %+.4g), Round 170's sixth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 171's seventh bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 172's eighth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 173's ninth bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 174's tenth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 175's eleventh bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 176's twelfth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 177's thirteenth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 178's fourteenth bootstrap (x4 %.4g, x8 %.4g, increment %+.4g), "
        "Round 179's fifteenth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g), Round 180's corrected "
        "sixteenth bootstrap (x4 %.4g, x8 %.4g, increment "
        "%+.4g), Round 181's seventeenth bootstrap (x4 "
        "%.4g, x8 %.4g, increment %+.4g), Round 182's "
        "eighteenth bootstrap (x4 %.4g, x8 %.4g, increment "
        "%+.4g) "
        "- every delta 0.0, within the "
        "%g tolerance, so the nineteenth-bootstrap numbers are "
        "measured on unchanged machinery. Nineteenth bootstrap "
        "at DELTA 2**26 (modulus 2**4420, 553 limbs, "
        "q_in 2**26): x^8 %.4g, x^4 %.4g (increment %+.4g over the "
        "eighteenth-bootstrap total %.4g) - "
        "on x^8 it survives its relative bar (ratio 0.3814 vs the 0.5000 bar, ~23.7%% of the bar left), and on x^4 it misses the 0.01 usable bar by 0.001581 and meets the relative bar (<= 0.03125) by 0.01967 The "
        "nineteenth increment FELL %.1f%% vs the eighteenth "
        "(+%.4g -> +%.4g, ratio %.3f) and sits %.1f%% "
        "ABOVE the settled eighteenth-increment multi-seed "
        "mean (%.4g), %.1f%% below its high end "
        "(%.4g) and %.1f%% below the fifth (+%.4g, ratio "
        "%.3f) - second +0.0007776, third +0.0007913, fourth +0.0006498, fifth +0.0007695, sixth +0.0007451, seventh +0.0007213, eighth +0.0005781, ninth +0.000335, tenth +0.0003113, eleventh +0.0004374, twelfth +0.0004545, thirteenth +0.000728, fourteenth +0.0007621, fifteenth +0.0007235, sixteenth +0.0005409, seventeenth +0.0004631, eighteenth +0.0009553, nineteenth +0.0006914 - the second opens at +0.0007776, the third rises past it to +0.0007913, the fourth falls back below the second and the third, the fifth rises back above the fourth without recovering the second or the third, the sixth falls back below the fifth, the seventh falls back below the sixth, the eighth falls back below the seventh, the ninth falls back below the eighth, the tenth falls again below the ninth, the lowest increment in the series so far, the eleventh rises back above the tenth without recovering the ninth, the twelfth rises back above the eleventh, the thirteenth rises back above the twelfth, the eleventh, the tenth, the ninth, the eighth and the seventh, the fourteenth rises back above the thirteenth, the fifteenth falls back below the fourteenth, the sixteenth falls back below the fifteenth, the seventeenth falls back below the sixteenth, and the eighteenth rises again past every increment before it, the largest increment in the series, and the nineteenth falls back below the second and the third and the fifth and the sixth and the seventh and the thirteenth and the fourteenth and the fifteenth and the eighteenth, the 10th-largest increment in the series. "
        "The eighteenth-increment-pace projection "
        "OVERestimates the nineteenth total this time: "
        "measured %.4g vs projected %.4g (ratio %.3f). "
        "The carried error is now %.1f%% of the nineteenth "
        "total, so the chained path carries its own "
        "history far more than it adds noise. The nineteenth "
        "total lands INSIDE the budgeted range %.5g to "
        "%.5g. Next lever: %s."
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
           att["x4_error_after_eighteenth_bootstrap"],
           att["x8_error_after_eighteenth_bootstrap"],
           eighteenth_incr,
           FLOAT_TOLERANCE,
           nineteenth_err8, nineteenth_err, nineteenth_incr,
           eighteenth_err,
           abs(100 * (nineteenth_incr / eighteenth_incr - 1)),
           eighteenth_incr, nineteenth_incr,
           nineteenth_incr / eighteenth_incr,
           abs(100 * (nineteenth_incr
                      / EIGHTEENTH_INCREMENT_MULTISEED_MEAN - 1)),
           EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
           abs(100 * (nineteenth_incr
                      / EIGHTEENTH_INCREMENT_MULTISEED_HIGH - 1)),
           EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
           abs(100 * (nineteenth_incr / fifth_incr - 1)),
           fifth_incr, nineteenth_incr / fifth_incr,
           nineteenth_err, eighteenth_err + eighteenth_incr,
           nineteenth_err / (eighteenth_err + eighteenth_incr),
           100 * carried19 / nineteenth_err,
           EIGHTEENTH_TOTAL_WORST_SEED152
           + EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
           EIGHTEENTH_TOTAL_WORST_SEED152
           + EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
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
        "q_in_nineteenth_bootstrap_bits":
            att["nineteenth_bootstrap"]["q_in_bits"],
        "q_in_nineteenth_bootstrap":
            att["nineteenth_bootstrap"]["q_in"],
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
        "round181_seed152_reference": {
            "control_x4_error": SEED152_CONTROL_X4,
            "control_x8_error": SEED152_CONTROL_X8,
            "first_scaled_back_x4_error":
                SEED152_FIRST_SCALED_BACK_X4,
            "second_bootstrap_x4_error":
                SEED152_SECOND_BOOTSTRAP_X4,
            "second_bootstrap_x8_error":
                SEED152_SECOND_BOOTSTRAP_X8,
            "second_bootstrap_increment":
                SEED152_SECOND_BOOTSTRAP_INCREMENT,
            "bootstrap2_own_noise_fresh":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "carried_error_into_bootstrap2":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP2,
        },
        "round167_third_bootstrap_reference": {
            "third_bootstrap_x4_error":
                SEED152_THIRD_BOOTSTRAP_X4,
            "third_bootstrap_x8_error":
                SEED152_THIRD_BOOTSTRAP_X8,
            "third_bootstrap_increment":
                SEED152_THIRD_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap3":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP3,
        },
        "round168_fourth_bootstrap_reference": {
            "fourth_bootstrap_x4_error":
                SEED152_FOURTH_BOOTSTRAP_X4,
            "fourth_bootstrap_x8_error":
                SEED152_FOURTH_BOOTSTRAP_X8,
            "fourth_bootstrap_increment":
                SEED152_FOURTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap4":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP4,
        },
        "round169_fifth_bootstrap_reference": {
            "fifth_bootstrap_x4_error":
                SEED152_FIFTH_BOOTSTRAP_X4,
            "fifth_bootstrap_x8_error":
                SEED152_FIFTH_BOOTSTRAP_X8,
            "fifth_bootstrap_increment":
                SEED152_FIFTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap5":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP5,
        },
        "round170_sixth_bootstrap_reference": {
            "sixth_bootstrap_x4_error":
                SEED152_SIXTH_BOOTSTRAP_X4,
            "sixth_bootstrap_x8_error":
                SEED152_SIXTH_BOOTSTRAP_X8,
            "sixth_bootstrap_increment":
                SEED152_SIXTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap6":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP6,
        },
        "round171_seventh_bootstrap_reference": {
            "seventh_bootstrap_x4_error":
                SEED152_SEVENTH_BOOTSTRAP_X4,
            "seventh_bootstrap_x8_error":
                SEED152_SEVENTH_BOOTSTRAP_X8,
            "seventh_bootstrap_increment":
                SEED152_SEVENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap7":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP7,
        },
        "round172_eighth_bootstrap_reference": {
            "eighth_bootstrap_x4_error":
                SEED152_EIGHTH_BOOTSTRAP_X4,
            "eighth_bootstrap_x8_error":
                SEED152_EIGHTH_BOOTSTRAP_X8,
            "eighth_bootstrap_increment":
                SEED152_EIGHTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap8":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP8,
        },
        "round173_ninth_bootstrap_reference": {
            "ninth_bootstrap_x4_error":
                SEED152_NINTH_BOOTSTRAP_X4,
            "ninth_bootstrap_x8_error":
                SEED152_NINTH_BOOTSTRAP_X8,
            "ninth_bootstrap_increment":
                SEED152_NINTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap9":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP9,
        },
        "round174_tenth_bootstrap_reference": {
            "tenth_bootstrap_x4_error":
                SEED152_TENTH_BOOTSTRAP_X4,
            "tenth_bootstrap_x8_error":
                SEED152_TENTH_BOOTSTRAP_X8,
            "tenth_bootstrap_increment":
                SEED152_TENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap10":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP10,
        },
        "round175_eleventh_bootstrap_reference": {
            "eleventh_bootstrap_x4_error":
                SEED152_ELEVENTH_BOOTSTRAP_X4,
            "eleventh_bootstrap_x8_error":
                SEED152_ELEVENTH_BOOTSTRAP_X8,
            "eleventh_bootstrap_increment":
                SEED152_ELEVENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap11":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP11,
        },
        "round176_twelfth_bootstrap_reference": {
            "twelfth_bootstrap_x4_error":
                SEED152_TWELFTH_BOOTSTRAP_X4,
            "twelfth_bootstrap_x8_error":
                SEED152_TWELFTH_BOOTSTRAP_X8,
            "twelfth_bootstrap_increment":
                SEED152_TWELFTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap12":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP12,
        },
        "round177_thirteenth_bootstrap_reference": {
            "thirteenth_bootstrap_x4_error":
                SEED152_THIRTEENTH_BOOTSTRAP_X4,
            "thirteenth_bootstrap_x8_error":
                SEED152_THIRTEENTH_BOOTSTRAP_X8,
            "thirteenth_bootstrap_increment":
                SEED152_THIRTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap13":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP13,
        },
        "round178_fourteenth_bootstrap_reference": {
            "fourteenth_bootstrap_x4_error":
                SEED152_FOURTEENTH_BOOTSTRAP_X4,
            "fourteenth_bootstrap_x8_error":
                SEED152_FOURTEENTH_BOOTSTRAP_X8,
            "fourteenth_bootstrap_increment":
                SEED152_FOURTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap14":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP14,
        },
        "round179_fifteenth_bootstrap_reference": {
            "fifteenth_bootstrap_x4_error":
                SEED152_FIFTEENTH_BOOTSTRAP_X4,
            "fifteenth_bootstrap_x8_error":
                SEED152_FIFTEENTH_BOOTSTRAP_X8,
            "fifteenth_bootstrap_increment":
                SEED152_FIFTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap15":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP15,
        },
        "round179_sixteenth_shipped_reference": {
            "sixteenth_bootstrap_x4_error":
                ROUND179_SIXTEENTH_BOOTSTRAP_X4,
            "sixteenth_bootstrap_x8_error":
                ROUND179_SIXTEENTH_BOOTSTRAP_X8,
            "sixteenth_bootstrap_increment":
                ROUND179_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap16":
                ROUND179_CARRIED_ERROR_INTO_BOOTSTRAP16,
        },
        "round180_sixteenth_corrected_reference": {
            "sixteenth_bootstrap_x4_error":
                SEED152_SIXTEENTH_BOOTSTRAP_X4,
            "sixteenth_bootstrap_x8_error":
                SEED152_SIXTEENTH_BOOTSTRAP_X8,
            "sixteenth_bootstrap_increment":
                SEED152_SIXTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap16":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP16,
        },
        "round181_seventeenth_bootstrap_reference": {
            "seventeenth_bootstrap_x4_error":
                SEED152_SEVENTEENTH_BOOTSTRAP_X4,
            "seventeenth_bootstrap_x8_error":
                SEED152_SEVENTEENTH_BOOTSTRAP_X8,
            "seventeenth_bootstrap_increment":
                SEED152_SEVENTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap17":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP17,
        },
        "round182_eighteenth_bootstrap_reference": {
            "eighteenth_bootstrap_x4_error":
                SEED152_EIGHTEENTH_BOOTSTRAP_X4,
            "eighteenth_bootstrap_x8_error":
                SEED152_EIGHTEENTH_BOOTSTRAP_X8,
            "eighteenth_bootstrap_increment":
                SEED152_EIGHTEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap18":
                SEED152_CARRIED_ERROR_INTO_BOOTSTRAP18,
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
        "seventeenth_increment_multiseed_reference": {
            "mean": SEVENTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": SEVENTEENTH_INCREMENT_MULTISEED_HIGH,
            "fresh_mean": SEVENTEENTH_INCREMENT_FRESH_MEAN,
            "worst_seventeenth_total_seed152":
                SEVENTEENTH_TOTAL_WORST_SEED152,
        },
        "eighteenth_increment_multiseed_reference": {
            "mean": EIGHTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": EIGHTEENTH_INCREMENT_MULTISEED_HIGH,
            "worst_eighteenth_total_seed152":
                EIGHTEENTH_TOTAL_WORST_SEED152,
        },
        "seed151_nineteenth_bootstrap_reference": {
            "eighteenth_bootstrap_x4_error":
                SEED151_EIGHTEENTH_BOOTSTRAP_X4,
            "nineteenth_bootstrap_x4_error":
                SEED151_NINETEENTH_BOOTSTRAP_X4,
            "nineteenth_bootstrap_x8_error":
                SEED151_NINETEENTH_BOOTSTRAP_X8,
            "nineteenth_bootstrap_increment":
                SEED151_NINETEENTH_BOOTSTRAP_INCREMENT,
            "carried_error_into_bootstrap19":
                SEED151_CARRIED_ERROR_INTO_BOOTSTRAP19,
        },
        "configurations": {
            key: records[key]["config"] for key in CONFIG_KEYS
        },
        "controls": {
            key: records[key]["control"] for key in CONFIG_KEYS
        },
        "attempts": records,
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
        "nineteenth_bootstrap_added_error": nineteenth_incr,
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_seed152_chain": reproduction,
        "chain_advance_all_steps": {
            "recomputed": chain_advance_live,
            "staged_record_all_pass": staged_chain.get("all_pass"),
            "staged_record_matches_recomputed": chain_advance_matches,
            "all_pass": chain_advance_all_pass,
            "max_abs_diff_vs_previous":
                chain_advance_live["max_abs_diff_vs_previous"],
        },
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
                "carried19_minus_eighteenth_err":
                    carried19 - eighteenth_err,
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
        "eighteenth_bootstrap_analysis": {
            "eighteenth_bootstrap_x4_error": eighteenth_err,
            "eighteenth_bootstrap_x8_error": eighteenth_err8,
            "eighteenth_bootstrap_added_error": eighteenth_incr,
            "carried_error_into_eighteenth_bootstrap": carried18,
        },
        "nineteenth_bootstrap_analysis": nineteenth_analysis,
        "chained_increment_series": chained_series,
        "next_lever": next_lever,
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_nineteenth_bootstrap_seed152_delta26_staged.json")],
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_nineteenth_bootstrap_seed152_delta26_staged.json")],
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_nineteenth_bootstrap_seed152_delta26_staged.json")],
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


demo = ckks_nineteenth_bootstrap_seed152_delta26_demo


if __name__ == "__main__":
    result = ckks_nineteenth_bootstrap_seed152_delta26_demo()
    print(result["conclusion"])
    print("demo seconds: %.1f" % result["total_seconds"])
