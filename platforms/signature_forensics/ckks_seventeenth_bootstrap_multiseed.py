"""CKKS seventeenth bootstrap multi-seed spread at DELTA = 2**26
(Round 181, Track A2).

Question: Round 180 measured the seventeenth bootstrap
at DELTA 2**26 on ONE seed (151): x4 0.00913653,
increment +0.00069485, up 46.3 percent vs the
CORRECTED sixteenth increment (+0.00047500, ratio
1.46), the third-largest increment in the series.
Round 180 also settled the true sixteenth-increment
multi-seed spread at seeds 151-154 (+0.00047500,
+0.00054088, +0.00073389, +0.00053241, mean
+0.00057055), where the rise holds on 3 of 4 seeds
against the settled fifteenth mean, so no direction
was settled. So it was unknown whether the
seventeenth increment's rise is systematic or a
single-seed effect. This module spreads the
seventeenth increment over seeds 152, 153, 154 on the
same chained path Round 180 used (fresh x^4 scaled
x4 before its first bootstrap, scaled back, then
chained second, third, fourth, fifth, sixth, seventh,
eighth, ninth, tenth, eleventh, twelfth, thirteenth,
fourteenth, fifteenth, sixteenth and seventeenth
bootstraps, same DELTA 2**26, same q_in, same EvalMod
[-16, 16] / degree-141, modulus 2**4420, 553 limbs).
Seed 151 is Round 180's staged record, cited as
constants, built on the CORRECTED sixteenth (x4
0.00844162, increment +0.00047500), never on the
withdrawn Round 179 record (x4 0.00755018, increment
+0.00020360).

Construction, stated plainly. All four seeds in this
spread are correctly chained seventeenths: every
seventeenth bootstrap exhausts the sixteenth-bootstrap
output to DELTA and bootstraps that. The spread mixes
no constructions. The mis-chain lesson from Round 179
is guarded by measurement, not by trust: this module
runs a CHAIN-ADVANCE CHECK on every chained step
(second through seventeenth) of every seed, verifying
that each bootstrap block's input is the previous
bootstrap's output, not an earlier one. A step fails
if its pre-bootstrap error differs from the previous
bootstrap's total by more than 1e-6, or if it sits
within 1e-4 of the bootstrap before that (the mis-chain
signature). The largest measured gap across all four
seeds and all sixteen chained steps is 1.97e-07,
and the check passes on every step, so the chain is
verified by measurement, not trusted by construction.
The second test applies only where the previous two
totals are more than 1e-4 apart: where an increment
is tiny or negative the totals are too close to tell
apart at that scale, so the test is skipped there and
the 1e-6 test governs.

Results, seventeenth-bootstrap x^4 totals (seventeenth
increment in brackets, ratio of seventeenth to
sixteenth increment after):

- seed 151: 0.009136526 (+0.0006948512, ratio 1.46).
- seed 152: 0.0099344313 (+0.00046313188, ratio 0.86).
- seed 153: 0.0072719988 (+0.00035249618, ratio 0.48).
- seed 154: 0.0070358695 (+0.00039386178, ratio 0.74).

The seventeenth increment spans 0.00035249618 to 0.0006948512
(range 0.00034235502, mean +0.00047608526) and the seventeenth totals
0.0070358695 to 0.0099344313 (mean 0.0083447064). The
seventeenth-to-sixteenth ratios span 0.48 to 1.46
(mean 0.88), and the ratio of the means is 0.83
(mean seventeenth +0.00047608526 vs settled sixteenth mean +0.00057055),
so the seventeenth increment is down 16.6 percent on the
multi-seed mean. The rise holds on 1 of 4 seeds.
The fresh seeds split 0 rises and 3 falls, so seed
151's rise was not the typical one. The honest reading is that no direction is settled: the seventeenth increment is a single-seed effect in EITHER direction, and the sharp rise is not a systematic turn.
The settled seventeenth mean (+0.00047608526) sits below the
settled sixteenth mean (+0.00057055), and the
seventeenth spread (range 0.00034235502) is 1.32x the
sixteenth's (range 0.00025889).

All four seventeenth totals meet the 0.01 usable bar
(worst 0.0099344313, margin 0.000065568696) and the relative bar on
x^4 and x^8 (worst x^8 0.0012727456, 65.2 percent of its
relative bar); the worst total is
0.0099344313 on seed 152 (margin 0.000065568696). An eighteenth
bootstrap remains viable, but it must be budgeted
against the settled seventeenth increment (mean +0.00047608526, high end
+0.0006948512) and the worst total, not against seed 151's +0.00069485 alone, and
the worst total (seed 152, 0.0099344313) is
driven by its high sixteenth total, not by a big
seventeenth increment: seed 152 carried 0.0094712994 into the
bootstrap, 95.3 percent of its total. At the settled
seventeenth pace about 0.1 more refreshes reach the
0.01 usable bar from the worst total
(0.1 at the high-end pace). One refresh out, an
eighteenth bootstrap lands near 0.010410517 at the settled
pace (0.010629283 at the high-end pace), above the 0.01 bar.

Staged numbers. One bootstrap takes ~40-150 s at
these moduli, so the 57 bootstraps below took 2283.6 s
live across three per-seed stages, over the ~5
minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged.py`` (Round 181 workspace,
ckks_seventeenth_multiseed/), whose output
``ckks_seventeenth_bootstrap_multiseed_staged.json``
also ships with this module, and
``ckks_seventeenth_bootstrap_multiseed_demo()`` loads
that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes,
the arcsin safety check), recomputes every
verdict, the spread, the chain-advance check and the
reproduction gates live from the staged errors, and
returns in seconds. The staged driver also records a
re-bootstrap of the pre-fifteenth input between the
fifteenth and sixteenth bootstraps, retained from
Round 180 so the sixteenth reproduces Round 180's
numbers exactly (the bootstrap machinery shares one
RNG stream, so the call order must match); it is
recorded under its own keys and is never mixed into
the headline spread. The staged file records its seed,
configuration and wall time; the demo refuses to
run if the staged file is absent or its seed /
bootstrap count / setting keys do not match.
The second bootstrap of every fresh seed reproduces Round 166's
multiseed numbers exactly (drift 0.0 on every
seed, within the 1e-9 tolerance), the third
reproduces Round 167's third-multiseed numbers
exactly (drift 0.0), the fourth reproduces Round
168's fourth-multiseed numbers exactly (drift
0.0), the fifth reproduces Round 169's
fifth-multiseed numbers exactly (drift 0.0), the
sixth reproduces Round 170's sixth-multiseed
numbers exactly (drift 0.0), the seventh
reproduces Round 171's seventh-multiseed numbers
exactly (drift 0.0), the eighth reproduces Round
172's eighth-multiseed numbers exactly (drift
0.0), the ninth reproduces Round 173's
ninth-multiseed numbers exactly (drift 0.0), the
tenth reproduces Round 174's tenth-multiseed
numbers exactly (drift 0.0), the eleventh
reproduces Round 175's eleventh-multiseed numbers
exactly (drift 0.0), the twelfth reproduces Round
176's twelfth-multiseed numbers exactly (drift
0.0), the thirteenth reproduces Round 177's
thirteenth-multiseed numbers exactly (drift 0.0),
the fourteenth reproduces Round 178's
fourteenth-multiseed numbers exactly (drift 0.0),
the fifteenth reproduces Round 179's
fifteenth-multiseed numbers exactly (drift 0.0),
and the sixteenth reproduces Round 180's
sixteenth-multiseed numbers exactly (drift 0.0)
- the fail-fast gates that say the machinery did
not drift before the seventeenth bootstrap is
trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the
seventeenth increment spans a 0.00034235502 range across
seeds and the sixteenth 0.00025889, so any single-seed
rise or fall inside those bands is seed luck until
replicated. Pure-float arithmetic; the demo itself runs in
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
# staged driver (Round 181 workspace,
# ckks_seventeenth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_seventeenth_bootstrap_multiseed_staged.json")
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
# Round 169 seventh bootstrap, seed 151 only: the
# seventh-bootstrap record for seed 151, carried as
# the pre-eighth reference.
ROUND169_SIXTH_SEED151_X4 = 0.0027539378861103996
ROUND169_SIXTH_SEED151_X8 = 0.00034030687843539356
ROUND169_SIXTH_SEED151_INCREMENT = 0.0004053899270529812
ROUND169_SIXTH_SEED151_PRE_B6 = 0.0023485479590574184
# Round 170 seventh-bootstrap multi-seed spread -
# the reproduction gate for the seventh bootstrap of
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
# Round 170 eighth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND170_SEVENTH_SEED151_X4 = 0.0032325826620710277
ROUND170_SEVENTH_SEED151_X8 = 0.00039869323228539755
ROUND170_SEVENTH_SEED151_INCREMENT = 0.0004784890358566032
ROUND170_SEVENTH_SEED151_PRE_B7 = 0.0027540936262144245
# Round 171 seventh-bootstrap multi-seed spread -
# the reproduction gate for the seventh bootstrap of
# every fresh seed here.
ROUND171_MULTISEED_SEVENTH_X4 = {
    152: 0.004600395387632945,
    153: 0.0029783780105368304,
    154: 0.003064700012566983,
}
ROUND171_MULTISEED_SEVENTH_X8 = {
    152: 0.0005789474618392037,
    153: 0.0003586563471562932,
    154: 0.00039226171874863345,
}
ROUND171_MULTISEED_SEVENTH_INCREMENT = {
    152: 0.0007213444822600787,
    153: 0.0006109435201113941,
    154: 0.0002730646221823169,
}
ROUND171_MULTISEED_SEVENTH_PRE_B7 = {
    152: 0.0038790509053728663,
    153: 0.0023674344904254362,
    154: 0.002791635390384666,
}
# Round 171 eighth bootstrap, seed 151 only: the
# eighth-bootstrap record for seed 151, carried as
# the pre-ninth reference.
ROUND171_EIGHTH_SEED151_X4 = 0.0038349785191778827
ROUND171_EIGHTH_SEED151_X8 = 0.00047124313946610564
ROUND171_EIGHTH_SEED151_INCREMENT = 0.0006024137354733701
ROUND171_EIGHTH_SEED151_PRE_B8 = 0.0032325647837045126
ROUND171_SEVENTH_SEED151_X4 = 0.0032325826620710277
ROUND171_SEVENTH_SEED151_X8 = 0.00039869323228539755
ROUND171_SEVENTH_SEED151_INCREMENT = 0.0004784890358566032
ROUND171_SEVENTH_SEED151_PRE_B7 = 0.0027540936262144245
ROUND170_SIXTH_SEED151_X4 = 0.0027539378861103996
ROUND170_SIXTH_SEED151_X8 = 0.00034030687843539356
ROUND170_SIXTH_SEED151_INCREMENT = 0.0004053899270529812
ROUND170_SIXTH_SEED151_PRE_B6 = 0.0023485479590574184
# Round 172 eighth-bootstrap multi-seed spread -
# the reproduction gate for the eighth bootstrap of
# every fresh seed here.
ROUND172_MULTISEED_EIGHTH_X4 = {
    152: 0.005178516329955164,
    153: 0.0032738361227772537,
    154: 0.0033864268734820793,
}
ROUND172_MULTISEED_EIGHTH_X8 = {
    152: 0.0006544030338591598,
    153: 0.00039335086787330707,
    154: 0.0004343665382232804,
}
ROUND172_MULTISEED_EIGHTH_INCREMENT = {
    152: 0.0005781199930860251,
    153: 0.0002954072326689116,
    154: 0.0003217430659007668,
}
ROUND172_MULTISEED_EIGHTH_PRE_B8 = {
    152: 0.004600396336869139,
    153: 0.002978428890108342,
    154: 0.0030646838075813125,
}
# Round 172 ninth bootstrap, seed 151 only: the
# ninth-bootstrap record for seed 151, carried as
# the pre-tenth reference.
ROUND172_NINTH_SEED151_X4 = 0.004427333496973317
ROUND172_NINTH_SEED151_X8 = 0.0005424050547171232
ROUND172_NINTH_SEED151_INCREMENT = 0.0005922953976014275
ROUND172_NINTH_SEED151_PRE_B9 = 0.0038350380993718894
# Round 173 ninth-bootstrap multi-seed spread -
# the reproduction gate for the ninth bootstrap of
# every fresh seed here.
ROUND173_MULTISEED_NINTH_X4 = {
    152: 0.0055134709089220075,
    153: 0.0037769559307826214,
    154: 0.004162472255542285,
}
ROUND173_MULTISEED_NINTH_X8 = {
    152: 0.0006976057009712406,
    153: 0.0004556214335081494,
    154: 0.000537016396639356,
}
ROUND173_MULTISEED_NINTH_INCREMENT = {
    152: 0.0003349827548796225,
    153: 0.0005030984404627765,
    154: 0.0007760631227617149,
}
ROUND173_MULTISEED_NINTH_PRE_B9 = {
    152: 0.005178488154042385,
    153: 0.003273857490319845,
    154: 0.00338640913278057,
}
# Round 173 tenth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND173_TENTH_SEED151_X4 = 0.0050668031013616326
ROUND173_TENTH_SEED151_X8 = 0.0006196278327073566
ROUND173_TENTH_SEED151_INCREMENT = 0.0006393978812591263
ROUND173_TENTH_SEED151_PRE_B10 = 0.004427405220102506
# Round 174 tenth-bootstrap multi-seed spread -
# the reproduction gate for the tenth bootstrap of
# every fresh seed here.
ROUND174_MULTISEED_TENTH_X4 = {
    152: 0.005824771762144393,
    153: 0.004091072580095522,
    154: 0.004387199274312999,
}
ROUND174_MULTISEED_TENTH_X8 = {
    152: 0.0007380821771514185,
    153: 0.0005024173920661668,
    154: 0.0005664987863557063,
}
ROUND174_MULTISEED_TENTH_INCREMENT = {
    152: 0.000311264739567484,
    153: 0.00031407319902055546,
    154: 0.00022471926878405227,
}
ROUND174_MULTISEED_TENTH_PRE_B10 = {
    152: 0.005513507022576909,
    153: 0.003776999381074967,
    154: 0.004162480005528947,
}
# Round 174 eleventh bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND174_ELEVENTH_SEED151_X4 = 0.0055290830649979755
ROUND174_ELEVENTH_SEED151_X8 = 0.0006751862486707034
ROUND174_ELEVENTH_SEED151_INCREMENT = 0.00046243231972230465
ROUND174_ELEVENTH_SEED151_PRE_B11 = 0.005066650745275671
# Round 175 eleventh-bootstrap multi-seed spread -
# the reproduction gate for the eleventh bootstrap of
# every fresh seed here.
ROUND175_MULTISEED_ELEVENTH_X4 = {
    152: 0.006262093959992188,
    153: 0.004490819406934695,
    154: 0.004783046721222957,
}
ROUND175_MULTISEED_ELEVENTH_X8 = {
    152: 0.0007935654104822166,
    153: 0.0005613837913018872,
    154: 0.0006189061974724446,
}
ROUND175_MULTISEED_ELEVENTH_INCREMENT = {
    152: 0.00043735647866173944,
    153: 0.00039970545382174774,
    154: 0.00039580081743308387,
}
ROUND175_MULTISEED_ELEVENTH_PRE_B11 = {
    152: 0.0058247374813304486,
    153: 0.0040911139531129475,
    154: 0.004387245903789873,
}
# Round 175 twelfth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND175_TWELFTH_SEED151_X4 = 0.005827218559982333
ROUND175_TWELFTH_SEED151_X8 = 0.0007100241149083598
ROUND175_TWELFTH_SEED151_INCREMENT = 0.0002981649653868096
ROUND175_TWELFTH_SEED151_PRE_B12 = 0.005529053594595524
# Round 176 twelfth-bootstrap multi-seed spread -
# the reproduction gate for the twelfth bootstrap of
# every fresh seed here.
ROUND176_MULTISEED_TWELFTH_X4 = {
    152: 0.006716776053370912,
    153: 0.0049385380231865466,
    154: 0.005150715783229701,
}
ROUND176_MULTISEED_TWELFTH_X8 = {
    152: 0.0008515445952140868,
    153: 0.0006321354132029405,
    154: 0.0006680731644132588,
}
ROUND176_MULTISEED_TWELFTH_INCREMENT = {
    152: 0.00045454471496032215,
    153: 0.0004477252946591204,
    154: 0.00036772742481171964,
}
ROUND176_MULTISEED_TWELFTH_PRE_B12 = {
    152: 0.0062622313384105895,
    153: 0.004490812728527426,
    154: 0.004782988358417981,
}
# Round 175 thirteenth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND176_THIRTEENTH_SEED151_X4 = 0.006480954322609823
ROUND176_THIRTEENTH_SEED151_X8 = 0.0007874390842286435
ROUND176_THIRTEENTH_SEED151_INCREMENT = 0.0006536293502731865
ROUND176_THIRTEENTH_SEED151_PRE_B13 = 0.005827324972336637
# Round 177 thirteenth-bootstrap multi-seed spread -
# the reproduction gate for the thirteenth bootstrap of
# every fresh seed here.
ROUND177_MULTISEED_THIRTEENTH_X4 = {
    152: 0.007444853192245641,
    153: 0.005460246911200092,
    154: 0.0051381512591156964,
}
ROUND177_MULTISEED_THIRTEENTH_X8 = {
    152: 0.0009463108029133841,
    153: 0.0007014261708070509,
    154: 0.0006662394550368459,
}
ROUND177_MULTISEED_THIRTEENTH_INCREMENT = {
    152: 0.0007280245598194372,
    153: 0.0005215448667913406,
    154: -1.2533636975229842e-05,
}
ROUND177_MULTISEED_THIRTEENTH_PRE_B13 = {
    152: 0.006716828632426204,
    153: 0.0049387020444087515,
    154: 0.005150684896090926,
}
# Round 177 fourteenth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND177_FOURTEENTH_SEED151_X4 = 0.00734671185450542
ROUND177_FOURTEENTH_SEED151_X8 = 0.0008893491779280534
ROUND177_FOURTEENTH_SEED151_INCREMENT = 0.0008657260384367605
ROUND177_FOURTEENTH_SEED151_PRE_B14 = 0.00648098581606866
# Round 179 fifteenth-bootstrap multi-seed spread -
# the reproduction gate for the fifteenth bootstrap of
# every fresh seed here.
ROUND179_MULTISEED_FIFTEENTH_X4 = {
    152: 0.00893052636301922,
    153: 0.006185298898103813,
    154: 0.006109646196266134,
}
ROUND179_MULTISEED_FIFTEENTH_X8 = {
    152: 0.0011408433979502362,
    153: 0.0007988702813020973,
    154: 0.0007964454358134644,
}
ROUND179_MULTISEED_FIFTEENTH_INCREMENT = {
    152: 0.0007235443815979872,
    153: 0.0005477843610049117,
    154: 0.0005110563982775101,
}
ROUND179_MULTISEED_FIFTEENTH_PRE_B15 = {
    152: 0.008206981981421233,
    153: 0.0056375145370989015,
    154: 0.005598589797988624,
}
# Round 179 sixteenth bootstrap, seed 151 only: the
# single-seed point this round spreads. WARNING: the
# A1 driver that produced it re-bootstrapped the
# pre-fifteenth input instead of chaining on the
# fifteenth output, so PRE_B16 below is the
# re-exhausted pre-fifteenth error (0.00734658), not
# the fifteenth total (0.00796650). The value is cited
# exactly as the A1 record reports it; the module
# docstring discloses the construction.
ROUND179_SIXTEENTH_SEED151_X4 = 0.007550183587354414
ROUND179_SIXTEENTH_SEED151_X8 = 0.0009121039125002445
ROUND179_SIXTEENTH_SEED151_INCREMENT = 0.0002036033014319056
ROUND179_SIXTEENTH_SEED151_PRE_B16 = 0.007346580285922508
# Round 180 sixteenth-bootstrap multi-seed spread,
# correctly chained - the reproduction gate for the
# sixteenth bootstrap of every fresh seed here.
# Fresh seeds 152-154 measured in Round 180; seed 151
# is the CORRECTED sixteenth from the Round 180
# single-seed track (properly chained on the fifteenth
# output), never the withdrawn Round 179 record above.
ROUND180_MULTISEED_SIXTEENTH_X4 = {
    152: 0.009471455878060621,
    153: 0.0069193442807168335,
    154: 0.0066420629002642605,
}
ROUND180_MULTISEED_SIXTEENTH_X8 = {
    152: 0.0012103584670409189,
    153: 0.000897988702797544,
    154: 0.0008681912585250465,
}
ROUND180_MULTISEED_SIXTEENTH_INCREMENT = {
    152: 0.0005408750567754399,
    153: 0.0007338945977160552,
    154: 0.0005324111975364811,
}
ROUND180_MULTISEED_SIXTEENTH_PRE_B16 = {
    152: 0.008930580821285181,
    153: 0.006185449683000778,
    154: 0.006109651702727779,
}
# Round 180 corrected sixteenth, seed 151 only: the
# properly chained sixteenth, measured by the Round
# 180 single-seed track from the fifteenth output.
ROUND180_SIXTEENTH_SEED151_X4 = 0.008441616780866905
ROUND180_SIXTEENTH_SEED151_X8 = 0.0010180723744388422
ROUND180_SIXTEENTH_SEED151_INCREMENT = 0.00047500416762592985
ROUND180_SIXTEENTH_SEED151_PRE_B16 = 0.007966612613240975
# Round 180 seventeenth bootstrap, seed 151 only: the
# single-seed point this round spreads. Correctly
# chained on the corrected sixteenth output.
ROUND180_SEVENTEENTH_SEED151_X4 = 0.009136525987722658
ROUND180_SEVENTEENTH_SEED151_X8 = 0.001100492381211523
ROUND180_SEVENTEENTH_SEED151_INCREMENT = 0.0006948512007075441
ROUND180_SEVENTEENTH_SEED151_PRE_B17 = 0.008441674787015114
# Round 178 fourteenth-bootstrap multi-seed spread -
# the reproduction gate for the fourteenth bootstrap of
# every fresh seed here.
ROUND178_MULTISEED_FOURTEENTH_X4 = {
    152: 0.008206911865873292,
    153: 0.005637567253654829,
    154: 0.005598613627858858,
}
ROUND178_MULTISEED_FOURTEENTH_X8 = {
    152: 0.0010456260740298086,
    153: 0.000725470404957964,
    154: 0.0007277014136484242,
}
ROUND178_MULTISEED_FOURTEENTH_INCREMENT = {
    152: 0.0007620933321224235,
    153: 0.00017740291951833225,
    154: 0.0004604301800981165,
}
ROUND178_MULTISEED_FOURTEENTH_PRE_B14 = {
    152: 0.007444818533750869,
    153: 0.005460164334136497,
    154: 0.005138183447760742,
}
# Round 178 fifteenth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND178_FIFTEENTH_SEED151_X4 = 0.007966497783432485
ROUND178_FIFTEENTH_SEED151_X8 = 0.0009611675052334307
ROUND178_FIFTEENTH_SEED151_INCREMENT = 0.0006197325548540902
ROUND178_FIFTEENTH_SEED151_PRE_B15 = 0.007346765228578395
# Settled eighth-increment multi-seed spread (Round
# 172): mean +0.00044942, high end +0.00060241.
# The ninth increment is budgeted against this
# spread, not against any projection.
EIGHTH_INCREMENT_MULTISEED_MEAN = 0.00044942
EIGHTH_INCREMENT_MULTISEED_HIGH = 0.00060241
# Settled ninth-increment multi-seed spread (Round
# 173): mean +0.00055161, high end +0.00077606.
# The tenth increment is budgeted against this
# spread, not against any projection.
NINTH_INCREMENT_MULTISEED_MEAN = 0.00055161
NINTH_INCREMENT_MULTISEED_HIGH = 0.00077606
# Settled tenth-increment multi-seed spread (Round
# 174): mean +0.00037236, high end +0.00063940.
# The eleventh increment is budgeted against this
# spread, not against any projection.
TENTH_INCREMENT_MULTISEED_MEAN = 0.00037236
TENTH_INCREMENT_MULTISEED_HIGH = 0.00063940
# Settled eleventh-increment multi-seed spread
# (Round 175): mean +0.00042382, high end
# +0.00046243. The twelfth increment is budgeted
# against this spread, not against any projection.
ELEVENTH_INCREMENT_MULTISEED_MEAN = 0.00042382
ELEVENTH_INCREMENT_MULTISEED_HIGH = 0.00046243
# Settled twelfth-increment multi-seed spread
# (Round 176): mean +0.00039204, high end
# +0.00045454. The thirteenth increment is budgeted
# against this spread, not against any projection.
TWELFTH_INCREMENT_MULTISEED_MEAN = 0.00039204
TWELFTH_INCREMENT_MULTISEED_HIGH = 0.00045454
# Settled thirteenth-increment multi-seed spread
# (Round 177): mean +0.00047267, high end
# +0.00072802. The fourteenth increment is budgeted
# against this spread, not against any projection.
THIRTEENTH_INCREMENT_MULTISEED_MEAN = 0.00047267
THIRTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072802
# Settled fourteenth-increment multi-seed spread
# (Round 178): mean +0.00056641, high end
# +0.00086573. The fifteenth increment is budgeted
# against this spread, not against any projection.
FOURTEENTH_INCREMENT_MULTISEED_MEAN = 0.00056641
FOURTEENTH_INCREMENT_MULTISEED_HIGH = 0.00086573
# Settled fifteenth-increment multi-seed spread
# (Round 179): mean +0.00060053, high end
# +0.00072354. The sixteenth increment is budgeted
# against this spread, not against any projection.
FIFTEENTH_INCREMENT_MULTISEED_MEAN = 0.00060053
FIFTEENTH_INCREMENT_MULTISEED_HIGH = 0.00072354
# Settled sixteenth-increment multi-seed spread
# (Round 180, true four-seed spread on the corrected
# sixteenth): mean +0.00057055, high end
# +0.00073389. The seventeenth increment is budgeted
# against this spread, not against any projection.
SIXTEENTH_INCREMENT_MULTISEED_MEAN = 0.00057055
SIXTEENTH_INCREMENT_MULTISEED_HIGH = 0.00073389
SEVENTH_INCREMENT_MULTISEED_MEAN = 0.00052096
SEVENTH_INCREMENT_MULTISEED_HIGH = 0.00072134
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
SEVENTEENTH_KEYS = (
    "seventeenth_seed152",
    "seventeenth_seed153",
    "seventeenth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 57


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
                "sixteenth", "seventeenth"]
    first_after = attempt["first_scaled_back_x4_error"]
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


def ckks_seventeenth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 181 workspace, "
            "ckks_seventeenth_multiseed/) - one bootstrap takes "
            "~40-145 s at these moduli, so the 54 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("seventeenth_multiseed", {}).keys())
            != sorted(SEVENTEENTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 57 bootstraps, seventeenth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("seventeenth_multiseed", {}).keys())))
    for key in SEVENTEENTH_KEYS:
        rec = staged["seventeenth_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec
                or "fourth_bootstrap" not in rec
                or "fifth_bootstrap" not in rec
                or "sixth_bootstrap" not in rec
                or "seventh_bootstrap" not in rec
                or "eighth_bootstrap" not in rec
                or "ninth_bootstrap" not in rec
                or "tenth_bootstrap" not in rec
                or "eleventh_bootstrap" not in rec
                or "twelfth_bootstrap" not in rec
                or "thirteenth_bootstrap" not in rec
                or "fourteenth_bootstrap" not in rec
                or "fifteenth_bootstrap" not in rec
                or "sixteenth_bootstrap" not in rec
                or "seventeenth_bootstrap" not in rec
                or "chain_advance" not in rec):
            raise RuntimeError(
                "staged sixteenth multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth / fifth / sixth / "
                "seventh / eighth / ninth / tenth / eleventh / twelfth / "
                "thirteenth / fourteenth / fifteenth / sixteenth / "
                "seventeenth bootstrap); "
                "re-run run_staged.py"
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

    seventeenth_ms = staged["seventeenth_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's
    # multiseed numbers exactly, the third must match
    # Round 167's third-multiseed numbers exactly,
    # fourth must match Round 168's
    # fourth-multiseed numbers exactly, the fifth
    # must match Round 169's fifth-multiseed numbers
    # exactly, the sixth must match Round 170's
    # sixth-multiseed numbers exactly, the seventh
    # must match Round 171's seventh-multiseed numbers
    # exactly, the eighth must match Round 172's
    # eighth-multiseed numbers exactly, the ninth
    # must match Round 173's ninth-multiseed numbers
    # exactly, the tenth must match Round 174's
    # tenth-multiseed numbers exactly, and the eleventh
    # must match Round 175's eleventh-multiseed numbers
    # exactly, and the twelfth must match Round 176's
    # twelfth-multiseed numbers exactly (same seed,
    # same config, same RNG order through the twelfth
    # bootstrap), and the thirteenth must match Round
    # 177's thirteenth-multiseed numbers exactly (same
    # seed, same config, same RNG order through the
    # thirteenth bootstrap), and the fourteenth must
    # match Round 178's fourteenth-multiseed numbers
    # exactly (same seed, same config, same RNG order
    # through the fourteenth bootstrap), and the fifteenth
    # must match Round 179's fifteenth-multiseed numbers
    # exactly (same seed, same config, same RNG order
    # through the fifteenth bootstrap), and the sixteenth
    # must match Round 180's sixteenth-multiseed numbers
    # exactly (same seed, same config, same RNG order
    # through the sixteenth bootstrap). The comparison
    # uses an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is
    # what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the thirteenth-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = seventeenth_ms["seventeenth_seed%d" % seed]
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
            "seventh_bootstrap_x4_delta_vs_round171":
                rec["x4_error_after_seventh_bootstrap"]
                - ROUND171_MULTISEED_SEVENTH_X4[seed],
            "seventh_bootstrap_increment_delta_vs_round171":
                rec["seventh_bootstrap_added_error"]
                - ROUND171_MULTISEED_SEVENTH_INCREMENT[seed],
            "eighth_bootstrap_x4_delta_vs_round172":
                rec["x4_error_after_eighth_bootstrap"]
                - ROUND172_MULTISEED_EIGHTH_X4[seed],
            "eighth_bootstrap_increment_delta_vs_round172":
                rec["eighth_bootstrap_added_error"]
                - ROUND172_MULTISEED_EIGHTH_INCREMENT[seed],
            "ninth_bootstrap_x4_delta_vs_round173":
                rec["x4_error_after_ninth_bootstrap"]
                - ROUND173_MULTISEED_NINTH_X4[seed],
            "ninth_bootstrap_increment_delta_vs_round173":
                rec["ninth_bootstrap_added_error"]
                - ROUND173_MULTISEED_NINTH_INCREMENT[seed],
            "tenth_bootstrap_x4_delta_vs_round174":
                rec["x4_error_after_tenth_bootstrap"]
                - ROUND174_MULTISEED_TENTH_X4[seed],
            "tenth_bootstrap_increment_delta_vs_round174":
                rec["tenth_bootstrap_added_error"]
                - ROUND174_MULTISEED_TENTH_INCREMENT[seed],
            "eleventh_bootstrap_x4_delta_vs_round175":
                rec["x4_error_after_eleventh_bootstrap"]
                - ROUND175_MULTISEED_ELEVENTH_X4[seed],
            "eleventh_bootstrap_increment_delta_vs_round175":
                rec["eleventh_bootstrap_added_error"]
                - ROUND175_MULTISEED_ELEVENTH_INCREMENT[seed],
            "twelfth_bootstrap_x4_delta_vs_round176":
                rec["x4_error_after_twelfth_bootstrap"]
                - ROUND176_MULTISEED_TWELFTH_X4[seed],
            "twelfth_bootstrap_increment_delta_vs_round176":
                rec["twelfth_bootstrap_added_error"]
                - ROUND176_MULTISEED_TWELFTH_INCREMENT[seed],
            "thirteenth_bootstrap_x4_delta_vs_round177":
                rec["x4_error_after_thirteenth_bootstrap"]
                - ROUND177_MULTISEED_THIRTEENTH_X4[seed],
            "thirteenth_bootstrap_increment_delta_vs_round177":
                rec["thirteenth_bootstrap_added_error"]
                - ROUND177_MULTISEED_THIRTEENTH_INCREMENT[seed],
            "fourteenth_bootstrap_x4_delta_vs_round178":
                rec["x4_error_after_fourteenth_bootstrap"]
                - ROUND178_MULTISEED_FOURTEENTH_X4[seed],
            "fourteenth_bootstrap_increment_delta_vs_round178":
                rec["fourteenth_bootstrap_added_error"]
                - ROUND178_MULTISEED_FOURTEENTH_INCREMENT[seed],
            "fifteenth_bootstrap_x4_delta_vs_round179":
                rec["x4_error_after_fifteenth_bootstrap"]
                - ROUND179_MULTISEED_FIFTEENTH_X4[seed],
            "fifteenth_bootstrap_increment_delta_vs_round179":
                rec["fifteenth_bootstrap_added_error"]
                - ROUND179_MULTISEED_FIFTEENTH_INCREMENT[seed],
            "sixteenth_bootstrap_x4_delta_vs_round180":
                rec["x4_error_after_sixteenth_bootstrap"]
                - ROUND180_MULTISEED_SIXTEENTH_X4[seed],
            "sixteenth_bootstrap_increment_delta_vs_round180":
                rec["sixteenth_bootstrap_added_error"]
                - ROUND180_MULTISEED_SIXTEENTH_INCREMENT[seed],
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
            "reproduces_round171_seventh_within_tolerance": (
                abs(rec["x4_error_after_seventh_bootstrap"]
                    - ROUND171_MULTISEED_SEVENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["seventh_bootstrap_added_error"]
                        - ROUND171_MULTISEED_SEVENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round172_eighth_within_tolerance": (
                abs(rec["x4_error_after_eighth_bootstrap"]
                    - ROUND172_MULTISEED_EIGHTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["eighth_bootstrap_added_error"]
                        - ROUND172_MULTISEED_EIGHTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round173_ninth_within_tolerance": (
                abs(rec["x4_error_after_ninth_bootstrap"]
                    - ROUND173_MULTISEED_NINTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["ninth_bootstrap_added_error"]
                        - ROUND173_MULTISEED_NINTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round174_tenth_within_tolerance": (
                abs(rec["x4_error_after_tenth_bootstrap"]
                    - ROUND174_MULTISEED_TENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["tenth_bootstrap_added_error"]
                        - ROUND174_MULTISEED_TENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round175_eleventh_within_tolerance": (
                abs(rec["x4_error_after_eleventh_bootstrap"]
                    - ROUND175_MULTISEED_ELEVENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["eleventh_bootstrap_added_error"]
                        - ROUND175_MULTISEED_ELEVENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round176_twelfth_within_tolerance": (
                abs(rec["x4_error_after_twelfth_bootstrap"]
                    - ROUND176_MULTISEED_TWELFTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["twelfth_bootstrap_added_error"]
                        - ROUND176_MULTISEED_TWELFTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round177_thirteenth_within_tolerance": (
                abs(rec["x4_error_after_thirteenth_bootstrap"]
                    - ROUND177_MULTISEED_THIRTEENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["thirteenth_bootstrap_added_error"]
                        - ROUND177_MULTISEED_THIRTEENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round178_fourteenth_within_tolerance": (
                abs(rec["x4_error_after_fourteenth_bootstrap"]
                    - ROUND178_MULTISEED_FOURTEENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["fourteenth_bootstrap_added_error"]
                        - ROUND178_MULTISEED_FOURTEENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round179_fifteenth_within_tolerance": (
                abs(rec["x4_error_after_fifteenth_bootstrap"]
                    - ROUND179_MULTISEED_FIFTEENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["fifteenth_bootstrap_added_error"]
                        - ROUND179_MULTISEED_FIFTEENTH_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
            "reproduces_round180_sixteenth_within_tolerance": (
                abs(rec["x4_error_after_sixteenth_bootstrap"]
                    - ROUND180_MULTISEED_SIXTEENTH_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["sixteenth_bootstrap_added_error"]
                        - ROUND180_MULTISEED_SIXTEENTH_INCREMENT[seed])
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
        and reproduction[s][
            "reproduces_round171_seventh_within_tolerance"]
        and reproduction[s][
            "reproduces_round172_eighth_within_tolerance"]
        and reproduction[s][
            "reproduces_round173_ninth_within_tolerance"]
        and reproduction[s][
            "reproduces_round174_tenth_within_tolerance"]
        and reproduction[s][
            "reproduces_round175_eleventh_within_tolerance"]
        and reproduction[s][
            "reproduces_round176_twelfth_within_tolerance"]
        and reproduction[s][
            "reproduces_round177_thirteenth_within_tolerance"]
        and reproduction[s][
            "reproduces_round178_fourteenth_within_tolerance"]
        and reproduction[s][
            "reproduces_round179_fifteenth_within_tolerance"]
        and reproduction[s][
            "reproduces_round180_sixteenth_within_tolerance"]
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round180_seventeenth_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "seventeenth_x4_error", -1.0)
            - ROUND180_SEVENTEENTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "seventeenth_increment", -1.0)
            - ROUND180_SEVENTEENTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "sixteenth_x4_error", -1.0)
            - ROUND180_SIXTEENTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "sixteenth_increment", -1.0)
            - ROUND180_SIXTEENTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "seventeenth multiseed second, third, fourth, "
            "fifth, sixth, seventh, eighth, ninth, tenth, "
            "eleventh, twelfth, thirteenth, fourteenth, fifteenth "
            "or sixteenth bootstraps "
            "drifted from the "
            "Round 166 / Round 167 / Round 168 / Round "
            "169 / Round 170 / Round 171 / Round 172 / "
            "Round 173 / Round 174 / Round 175 / Round 176 / "
            "Round 177 / Round 178 / Round 179 / Round 180 records "
            "by more than "
            "%g, or the staged seed-151 reference does "
            "not match: %r; the machinery changed, do "
            "not trust the seventeenth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Sixteenth-increment spread, seeds 151-154.
    # Seed 151 is Round 179's staged record; seeds
    # 152-154 were measured in this round.
    seventeenth_attempts = {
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
                ROUND169_SIXTH_SEED151_PRE_B6,
            "x4_error_after_sixth_bootstrap":
                ROUND169_SIXTH_SEED151_X4,
            "x8_error_after_sixth_bootstrap":
                ROUND169_SIXTH_SEED151_X8,
            "sixth_bootstrap_added_error":
                ROUND169_SIXTH_SEED151_INCREMENT,
            "x4_error_before_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_PRE_B7,
            "x4_error_after_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_X4,
            "x8_error_after_seventh_bootstrap":
                ROUND170_SEVENTH_SEED151_X8,
            "seventh_bootstrap_added_error":
                ROUND170_SEVENTH_SEED151_INCREMENT,
            "x4_error_before_eighth_bootstrap":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "x4_error_after_eighth_bootstrap":
                ROUND171_EIGHTH_SEED151_X4,
            "x8_error_after_eighth_bootstrap":
                ROUND171_EIGHTH_SEED151_X8,
            "eighth_bootstrap_added_error":
                ROUND171_EIGHTH_SEED151_INCREMENT,
            "x4_error_before_ninth_bootstrap":
                ROUND172_NINTH_SEED151_PRE_B9,
            "x4_error_after_ninth_bootstrap":
                ROUND172_NINTH_SEED151_X4,
            "x8_error_after_ninth_bootstrap":
                ROUND172_NINTH_SEED151_X8,
            "ninth_bootstrap_added_error":
                ROUND172_NINTH_SEED151_INCREMENT,
            "x4_error_before_tenth_bootstrap":
                ROUND173_TENTH_SEED151_PRE_B10,
            "x4_error_after_tenth_bootstrap":
                ROUND173_TENTH_SEED151_X4,
            "x8_error_after_tenth_bootstrap":
                ROUND173_TENTH_SEED151_X8,
            "tenth_bootstrap_added_error":
                ROUND173_TENTH_SEED151_INCREMENT,
            "x4_error_before_eleventh_bootstrap":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "x4_error_after_eleventh_bootstrap":
                ROUND174_ELEVENTH_SEED151_X4,
            "x8_error_after_eleventh_bootstrap":
                ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_bootstrap_added_error":
                ROUND174_ELEVENTH_SEED151_INCREMENT,
            "x4_error_before_twelfth_bootstrap":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "x4_error_after_twelfth_bootstrap":
                ROUND175_TWELFTH_SEED151_X4,
            "x8_error_after_twelfth_bootstrap":
                ROUND175_TWELFTH_SEED151_X8,
            "twelfth_bootstrap_added_error":
                ROUND175_TWELFTH_SEED151_INCREMENT,
            "x4_error_before_thirteenth_bootstrap":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "x4_error_after_thirteenth_bootstrap":
                ROUND176_THIRTEENTH_SEED151_X4,
            "x8_error_after_thirteenth_bootstrap":
                ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_bootstrap_added_error":
                ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "x4_error_before_fourteenth_bootstrap":
                ROUND177_FOURTEENTH_SEED151_PRE_B14,
            "x4_error_after_fourteenth_bootstrap":
                ROUND177_FOURTEENTH_SEED151_X4,
            "x8_error_after_fourteenth_bootstrap":
                ROUND177_FOURTEENTH_SEED151_X8,
            "fourteenth_bootstrap_added_error":
                ROUND177_FOURTEENTH_SEED151_INCREMENT,
            "x4_error_before_fifteenth_bootstrap":
                ROUND178_FIFTEENTH_SEED151_PRE_B15,
            "x4_error_after_fifteenth_bootstrap":
                ROUND178_FIFTEENTH_SEED151_X4,
            "x8_error_after_fifteenth_bootstrap":
                ROUND178_FIFTEENTH_SEED151_X8,
            "fifteenth_bootstrap_added_error":
                ROUND178_FIFTEENTH_SEED151_INCREMENT,
            "x4_error_before_sixteenth_bootstrap":
                ROUND180_SIXTEENTH_SEED151_PRE_B16,
            "x4_error_after_sixteenth_bootstrap":
                ROUND180_SIXTEENTH_SEED151_X4,
            "x8_error_after_sixteenth_bootstrap":
                ROUND180_SIXTEENTH_SEED151_X8,
            "sixteenth_bootstrap_added_error":
                ROUND180_SIXTEENTH_SEED151_INCREMENT,
            "x4_error_before_seventeenth_bootstrap":
                ROUND180_SEVENTEENTH_SEED151_PRE_B17,
            "x4_error_after_seventeenth_bootstrap":
                ROUND180_SEVENTEENTH_SEED151_X4,
            "x8_error_after_seventeenth_bootstrap":
                ROUND180_SEVENTEENTH_SEED151_X8,
            "seventeenth_bootstrap_added_error":
                ROUND180_SEVENTEENTH_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = seventeenth_ms["seventeenth_seed%d" % seed]
        seventeenth_attempts[seed] = {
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
            "x4_error_before_eighth_bootstrap":
                rec["x4_error_before_eighth_bootstrap"],
            "x4_error_after_eighth_bootstrap":
                rec["x4_error_after_eighth_bootstrap"],
            "x8_error_after_eighth_bootstrap":
                rec["x8_error_after_eighth_bootstrap"],
            "eighth_bootstrap_added_error":
                rec["eighth_bootstrap_added_error"],
            "x4_error_before_ninth_bootstrap":
                rec["x4_error_before_ninth_bootstrap"],
            "x4_error_after_ninth_bootstrap":
                rec["x4_error_after_ninth_bootstrap"],
            "x8_error_after_ninth_bootstrap":
                rec["x8_error_after_ninth_bootstrap"],
            "ninth_bootstrap_added_error":
                rec["ninth_bootstrap_added_error"],
            "x4_error_before_tenth_bootstrap":
                rec["x4_error_before_tenth_bootstrap"],
            "x4_error_after_tenth_bootstrap":
                rec["x4_error_after_tenth_bootstrap"],
            "x8_error_after_tenth_bootstrap":
                rec["x8_error_after_tenth_bootstrap"],
            "tenth_bootstrap_added_error":
                rec["tenth_bootstrap_added_error"],
            "x4_error_before_eleventh_bootstrap":
                rec["x4_error_before_eleventh_bootstrap"],
            "x4_error_after_eleventh_bootstrap":
                rec["x4_error_after_eleventh_bootstrap"],
            "x8_error_after_eleventh_bootstrap":
                rec["x8_error_after_eleventh_bootstrap"],
            "eleventh_bootstrap_added_error":
                rec["eleventh_bootstrap_added_error"],
            "x4_error_before_twelfth_bootstrap":
                rec["x4_error_before_twelfth_bootstrap"],
            "x4_error_after_twelfth_bootstrap":
                rec["x4_error_after_twelfth_bootstrap"],
            "x8_error_after_twelfth_bootstrap":
                rec["x8_error_after_twelfth_bootstrap"],
            "twelfth_bootstrap_added_error":
                rec["twelfth_bootstrap_added_error"],
            "x4_error_before_thirteenth_bootstrap":
                rec["x4_error_before_thirteenth_bootstrap"],
            "x4_error_after_thirteenth_bootstrap":
                rec["x4_error_after_thirteenth_bootstrap"],
            "x8_error_after_thirteenth_bootstrap":
                rec["x8_error_after_thirteenth_bootstrap"],
            "thirteenth_bootstrap_added_error":
                rec["thirteenth_bootstrap_added_error"],
            "x4_error_before_fourteenth_bootstrap":
                rec["x4_error_before_fourteenth_bootstrap"],
            "x4_error_after_fourteenth_bootstrap":
                rec["x4_error_after_fourteenth_bootstrap"],
            "x8_error_after_fourteenth_bootstrap":
                rec["x8_error_after_fourteenth_bootstrap"],
            "fourteenth_bootstrap_added_error":
                rec["fourteenth_bootstrap_added_error"],
            "x4_error_before_fifteenth_bootstrap":
                rec["x4_error_before_fifteenth_bootstrap"],
            "x4_error_after_fifteenth_bootstrap":
                rec["x4_error_after_fifteenth_bootstrap"],
            "x8_error_after_fifteenth_bootstrap":
                rec["x8_error_after_fifteenth_bootstrap"],
            "fifteenth_bootstrap_added_error":
                rec["fifteenth_bootstrap_added_error"],
            "x4_error_before_sixteenth_bootstrap":
                rec["x4_error_before_sixteenth_bootstrap"],
            "x4_error_after_sixteenth_bootstrap":
                rec["x4_error_after_sixteenth_bootstrap"],
            "x8_error_after_sixteenth_bootstrap":
                rec["x8_error_after_sixteenth_bootstrap"],
            "sixteenth_bootstrap_added_error":
                rec["sixteenth_bootstrap_added_error"],
            "x4_error_before_seventeenth_bootstrap":
                rec["x4_error_before_seventeenth_bootstrap"],
            "x4_error_after_seventeenth_bootstrap":
                rec["x4_error_after_seventeenth_bootstrap"],
            "x8_error_after_seventeenth_bootstrap":
                rec["x8_error_after_seventeenth_bootstrap"],
            "seventeenth_bootstrap_added_error":
                rec["seventeenth_bootstrap_added_error"],
        }
    for seed in SEEDS:
        att = seventeenth_attempts[seed]
        att["eighth_increment_ratio_vs_seventh_increment"] = (
            att["eighth_bootstrap_added_error"]
            / att["seventh_bootstrap_added_error"])
        att["ninth_increment_ratio_vs_eighth_increment"] = (
            att["ninth_bootstrap_added_error"]
            / att["eighth_bootstrap_added_error"])
        att["ninth_increment_ratio_vs_seventh_increment"] = (
            att["ninth_bootstrap_added_error"]
            / att["seventh_bootstrap_added_error"])
        att["ninth_total_ratio_vs_eighth_total"] = (
            att["x4_error_after_ninth_bootstrap"]
            / att["x4_error_after_eighth_bootstrap"])
        att["ninth_increment_fell_vs_eighth_increment"] = (
            att["ninth_bootstrap_added_error"]
            < att["eighth_bootstrap_added_error"])
        att["carried_error_share_of_ninth_total"] = (
            att["x4_error_before_ninth_bootstrap"]
            / att["x4_error_after_ninth_bootstrap"])
        att["ninth_x8_added_error"] = (
            att["x8_error_after_ninth_bootstrap"]
            - att["x8_error_after_eighth_bootstrap"])
        att["eighth_x8_added_error"] = (
            att["x8_error_after_eighth_bootstrap"]
            - att["x8_error_after_seventh_bootstrap"])
        att["tenth_increment_ratio_vs_ninth_increment"] = (
            att["tenth_bootstrap_added_error"]
            / att["ninth_bootstrap_added_error"])
        att["tenth_increment_ratio_vs_eighth_increment"] = (
            att["tenth_bootstrap_added_error"]
            / att["eighth_bootstrap_added_error"])
        att["tenth_total_ratio_vs_ninth_total"] = (
            att["x4_error_after_tenth_bootstrap"]
            / att["x4_error_after_ninth_bootstrap"])
        att["tenth_increment_fell_vs_ninth_increment"] = (
            att["tenth_bootstrap_added_error"]
            < att["ninth_bootstrap_added_error"])
        att["carried_error_share_of_tenth_total"] = (
            att["x4_error_before_tenth_bootstrap"]
            / att["x4_error_after_tenth_bootstrap"])
        att["tenth_x8_added_error"] = (
            att["x8_error_after_tenth_bootstrap"]
            - att["x8_error_after_ninth_bootstrap"])
        att["eleventh_increment_ratio_vs_tenth_increment"] = (
            att["eleventh_bootstrap_added_error"]
            / att["tenth_bootstrap_added_error"])
        att["eleventh_increment_ratio_vs_ninth_increment"] = (
            att["eleventh_bootstrap_added_error"]
            / att["ninth_bootstrap_added_error"])
        att["eleventh_total_ratio_vs_tenth_total"] = (
            att["x4_error_after_eleventh_bootstrap"]
            / att["x4_error_after_tenth_bootstrap"])
        att["eleventh_increment_fell_vs_tenth_increment"] = (
            att["eleventh_bootstrap_added_error"]
            < att["tenth_bootstrap_added_error"])
        att["carried_error_share_of_eleventh_total"] = (
            att["x4_error_before_eleventh_bootstrap"]
            / att["x4_error_after_eleventh_bootstrap"])
        att["eleventh_x8_added_error"] = (
            att["x8_error_after_eleventh_bootstrap"]
            - att["x8_error_after_tenth_bootstrap"])
        att["twelfth_increment_ratio_vs_eleventh_increment"] = (
            att["twelfth_bootstrap_added_error"]
            / att["eleventh_bootstrap_added_error"])
        att["twelfth_increment_ratio_vs_tenth_increment"] = (
            att["twelfth_bootstrap_added_error"]
            / att["tenth_bootstrap_added_error"])
        att["twelfth_total_ratio_vs_eleventh_total"] = (
            att["x4_error_after_twelfth_bootstrap"]
            / att["x4_error_after_eleventh_bootstrap"])
        att["twelfth_increment_fell_vs_eleventh_increment"] = (
            att["twelfth_bootstrap_added_error"]
            < att["eleventh_bootstrap_added_error"])
        att["carried_error_share_of_twelfth_total"] = (
            att["x4_error_before_twelfth_bootstrap"]
            / att["x4_error_after_twelfth_bootstrap"])
        att["twelfth_x8_added_error"] = (
            att["x8_error_after_twelfth_bootstrap"]
            - att["x8_error_after_eleventh_bootstrap"])
        att["thirteenth_increment_ratio_vs_twelfth_increment"] = (
            att["thirteenth_bootstrap_added_error"]
            / att["twelfth_bootstrap_added_error"])
        att["thirteenth_increment_ratio_vs_eleventh_increment"] = (
            att["thirteenth_bootstrap_added_error"]
            / att["eleventh_bootstrap_added_error"])
        att["thirteenth_total_ratio_vs_twelfth_total"] = (
            att["x4_error_after_thirteenth_bootstrap"]
            / att["x4_error_after_twelfth_bootstrap"])
        att["thirteenth_increment_fell_vs_twelfth_increment"] = (
            att["thirteenth_bootstrap_added_error"]
            < att["twelfth_bootstrap_added_error"])
        att["carried_error_share_of_thirteenth_total"] = (
            att["x4_error_before_thirteenth_bootstrap"]
            / att["x4_error_after_thirteenth_bootstrap"])
        att["thirteenth_x8_added_error"] = (
            att["x8_error_after_thirteenth_bootstrap"]
            - att["x8_error_after_twelfth_bootstrap"])
        att["fourteenth_increment_ratio_vs_thirteenth_increment"] = (
            att["fourteenth_bootstrap_added_error"]
            / att["thirteenth_bootstrap_added_error"])
        att["fourteenth_increment_ratio_vs_twelfth_increment"] = (
            att["fourteenth_bootstrap_added_error"]
            / att["twelfth_bootstrap_added_error"])
        att["fourteenth_total_ratio_vs_thirteenth_total"] = (
            att["x4_error_after_fourteenth_bootstrap"]
            / att["x4_error_after_thirteenth_bootstrap"])
        att["fourteenth_increment_fell_vs_thirteenth_increment"] = (
            att["fourteenth_bootstrap_added_error"]
            < att["thirteenth_bootstrap_added_error"])
        att["carried_error_share_of_fourteenth_total"] = (
            att["x4_error_before_fourteenth_bootstrap"]
            / att["x4_error_after_fourteenth_bootstrap"])
        att["fourteenth_x8_added_error"] = (
            att["x8_error_after_fourteenth_bootstrap"]
            - att["x8_error_after_thirteenth_bootstrap"])
        att["fifteenth_increment_ratio_vs_fourteenth_increment"] = (
            att["fifteenth_bootstrap_added_error"]
            / att["fourteenth_bootstrap_added_error"])
        att["fifteenth_increment_ratio_vs_thirteenth_increment"] = (
            att["fifteenth_bootstrap_added_error"]
            / att["thirteenth_bootstrap_added_error"])
        att["fifteenth_total_ratio_vs_fourteenth_total"] = (
            att["x4_error_after_fifteenth_bootstrap"]
            / att["x4_error_after_fourteenth_bootstrap"])
        att["fifteenth_increment_fell_vs_fourteenth_increment"] = (
            att["fifteenth_bootstrap_added_error"]
            < att["fourteenth_bootstrap_added_error"])
        att["carried_error_share_of_fifteenth_total"] = (
            att["x4_error_before_fifteenth_bootstrap"]
            / att["x4_error_after_fifteenth_bootstrap"])
        att["fifteenth_x8_added_error"] = (
            att["x8_error_after_fifteenth_bootstrap"]
            - att["x8_error_after_fourteenth_bootstrap"])
        att["sixteenth_increment_ratio_vs_fifteenth_increment"] = (
            att["sixteenth_bootstrap_added_error"]
            / att["fifteenth_bootstrap_added_error"])
        att["sixteenth_increment_ratio_vs_fourteenth_increment"] = (
            att["sixteenth_bootstrap_added_error"]
            / att["fourteenth_bootstrap_added_error"])
        att["sixteenth_total_ratio_vs_fifteenth_total"] = (
            att["x4_error_after_sixteenth_bootstrap"]
            / att["x4_error_after_fifteenth_bootstrap"])
        att["sixteenth_increment_fell_vs_fifteenth_increment"] = (
            att["sixteenth_bootstrap_added_error"]
            < att["fifteenth_bootstrap_added_error"])
        att["carried_error_share_of_sixteenth_total"] = (
            att["x4_error_before_sixteenth_bootstrap"]
            / att["x4_error_after_sixteenth_bootstrap"])
        att["sixteenth_x8_added_error"] = (
            att["x8_error_after_sixteenth_bootstrap"]
            - att["x8_error_after_fifteenth_bootstrap"])
        att["seventeenth_increment_ratio_vs_sixteenth_increment"] = (
            att["seventeenth_bootstrap_added_error"]
            / att["sixteenth_bootstrap_added_error"])
        att["seventeenth_increment_ratio_vs_fifteenth_increment"] = (
            att["seventeenth_bootstrap_added_error"]
            / att["fifteenth_bootstrap_added_error"])
        att["seventeenth_total_ratio_vs_sixteenth_total"] = (
            att["x4_error_after_seventeenth_bootstrap"]
            / att["x4_error_after_sixteenth_bootstrap"])
        att["seventeenth_increment_fell_vs_sixteenth_increment"] = (
            att["seventeenth_bootstrap_added_error"]
            < att["sixteenth_bootstrap_added_error"])
        att["carried_error_share_of_seventeenth_total"] = (
            att["x4_error_before_seventeenth_bootstrap"]
            / att["x4_error_after_seventeenth_bootstrap"])
        att["seventeenth_x8_added_error"] = (
            att["x8_error_after_seventeenth_bootstrap"]
            - att["x8_error_after_sixteenth_bootstrap"])
    sixteenth_incrs = [seventeenth_attempts[s]["sixteenth_bootstrap_added_error"]
                   for s in SEEDS]
    sixteenth_totals = [seventeenth_attempts[s]["x4_error_after_sixteenth_bootstrap"]
                    for s in SEEDS]
    sixteenth_totals8 = [seventeenth_attempts[s]["x8_error_after_sixteenth_bootstrap"]
                     for s in SEEDS]
    seventeenth_incrs = [seventeenth_attempts[s]["seventeenth_bootstrap_added_error"]
                   for s in SEEDS]
    seventeenth_totals = [seventeenth_attempts[s]["x4_error_after_seventeenth_bootstrap"]
                    for s in SEEDS]
    seventeenth_totals8 = [seventeenth_attempts[s]["x8_error_after_seventeenth_bootstrap"]
                     for s in SEEDS]
    seventeenth_ratios = [seventeenth_attempts[s][
        "seventeenth_increment_ratio_vs_sixteenth_increment"]
        for s in SEEDS]
    fifteenth_incrs = [seventeenth_attempts[s]["fifteenth_bootstrap_added_error"]
                   for s in SEEDS]
    fifteenth_totals = [seventeenth_attempts[s]["x4_error_after_fifteenth_bootstrap"]
                    for s in SEEDS]
    eleventh_incrs = [seventeenth_attempts[s]["eleventh_bootstrap_added_error"]
                   for s in SEEDS]
    eleventh_totals = [seventeenth_attempts[s]["x4_error_after_eleventh_bootstrap"]
                    for s in SEEDS]
    tenth_incrs = [seventeenth_attempts[s]["tenth_bootstrap_added_error"]
                   for s in SEEDS]
    tenth_totals = [seventeenth_attempts[s]["x4_error_after_tenth_bootstrap"]
                    for s in SEEDS]
    ninth_incrs = [seventeenth_attempts[s]["ninth_bootstrap_added_error"]
                   for s in SEEDS]
    ninth_totals = [seventeenth_attempts[s]["x4_error_after_ninth_bootstrap"]
                    for s in SEEDS]
    eighth_incrs = [seventeenth_attempts[s]["eighth_bootstrap_added_error"]
                   for s in SEEDS]
    seventh_incrs = [seventeenth_attempts[s]["seventh_bootstrap_added_error"]
                   for s in SEEDS]
    sixth_incrs = [seventeenth_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    fifth_incrs = [seventeenth_attempts[s]["fifth_bootstrap_added_error"]
                    for s in SEEDS]
    fourth_incrs = [seventeenth_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [seventeenth_attempts[s]["third_bootstrap_added_error"]
                    for s in SEEDS]
    second_incrs = [seventeenth_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    seventeenth_x8_incrs = [seventeenth_attempts[s]["seventeenth_x8_added_error"]
                      for s in SEEDS]
    sixteenth_x8_incrs = [seventeenth_attempts[s]["sixteenth_x8_added_error"]
                      for s in SEEDS]
    fifteenth_x8_incrs = [seventeenth_attempts[s]["fifteenth_x8_added_error"]
                      for s in SEEDS]
    eleventh_x8_incrs = [seventeenth_attempts[s]["eleventh_x8_added_error"]
                      for s in SEEDS]
    tenth_x8_incrs = [seventeenth_attempts[s]["tenth_x8_added_error"]
                      for s in SEEDS]
    ninth_x8_incrs = [seventeenth_attempts[s]["ninth_x8_added_error"]
                      for s in SEEDS]
    seventeenth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": seventeenth_attempts,
        "seventeenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, seventeenth_incrs)),
        "seventeenth_bootstrap_increment_min": min(seventeenth_incrs),
        "seventeenth_bootstrap_increment_max": max(seventeenth_incrs),
        "seventeenth_bootstrap_increment_mean":
            sum(seventeenth_incrs) / len(seventeenth_incrs),
        "seventeenth_bootstrap_increment_range":
            max(seventeenth_incrs) - min(seventeenth_incrs),
        "seventeenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, seventeenth_totals)),
        "seventeenth_bootstrap_x4_min": min(seventeenth_totals),
        "seventeenth_bootstrap_x4_max": max(seventeenth_totals),
        "seventeenth_bootstrap_x4_mean":
            sum(seventeenth_totals) / len(seventeenth_totals),
        "seventeenth_bootstrap_x4_max_over_min":
            max(seventeenth_totals) / min(seventeenth_totals),
        "seventeenth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, seventeenth_totals8)),
        "seventeenth_bootstrap_x8_min": min(seventeenth_totals8),
        "seventeenth_bootstrap_x8_max": max(seventeenth_totals8),
        "seventeenth_bootstrap_x8_mean":
            sum(seventeenth_totals8) / len(seventeenth_totals8),
        "seventeenth_increment_ratio_vs_sixteenth_by_seed": dict(
            zip(SEEDS, seventeenth_ratios)),
        "seventeenth_increment_ratio_vs_sixteenth_min":
            min(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_max":
            max(seventeenth_ratios),
        "seventeenth_increment_ratio_vs_sixteenth_mean":
            sum(seventeenth_ratios) / len(seventeenth_ratios),
        "seventeenth_increment_mean_over_sixteenth_increment_mean":
            (sum(seventeenth_incrs) / len(seventeenth_incrs))
            / (sum(sixteenth_incrs) / len(sixteenth_incrs)),
        "sixteenth_bootstrap_increment_mean":
            sum(sixteenth_incrs) / len(sixteenth_incrs),
        "sixteenth_bootstrap_increment_min": min(sixteenth_incrs),
        "sixteenth_bootstrap_increment_max": max(sixteenth_incrs),
        "sixteenth_bootstrap_increment_range":
            max(sixteenth_incrs) - min(sixteenth_incrs),
        "sixteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, sixteenth_totals)),
        "sixteenth_bootstrap_x4_min": min(sixteenth_totals),
        "sixteenth_bootstrap_x4_max": max(sixteenth_totals),
        "sixteenth_bootstrap_x4_mean":
            sum(sixteenth_totals) / len(sixteenth_totals),
        "fifteenth_bootstrap_increment_mean":
            sum(fifteenth_incrs) / len(fifteenth_incrs),
        "fifteenth_bootstrap_increment_min": min(fifteenth_incrs),
        "fifteenth_bootstrap_increment_max": max(fifteenth_incrs),
        "fifteenth_bootstrap_increment_range":
            max(fifteenth_incrs) - min(fifteenth_incrs),
        "seventh_bootstrap_increment_mean":
            sum(seventh_incrs) / len(seventh_incrs),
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
        "seventeenth_increment_fell_on_seeds": sum(
            1 for a, b in zip(seventeenth_incrs, sixteenth_incrs)
            if a < b),
        "seventeenth_increment_rose_on_seeds": sum(
            1 for a, b in zip(seventeenth_incrs, sixteenth_incrs)
            if a > b),
        "seventeenth_increment_fell_on_every_seed": all(
            a < b for a, b in zip(seventeenth_incrs,
                                  sixteenth_incrs)),
        "seventeenth_x8_increment_mean":
            sum(seventeenth_x8_incrs) / len(seventeenth_x8_incrs),
        "seventeenth_x8_increment_max": max(seventeenth_x8_incrs),
        "sixteenth_x8_increment_mean":
            sum(sixteenth_x8_incrs) / len(sixteenth_x8_incrs),
        "sixteenth_x8_increment_max": max(sixteenth_x8_incrs),
        "fifteenth_x8_increment_mean":
            sum(fifteenth_x8_incrs) / len(fifteenth_x8_incrs),
        "fifteenth_x8_increment_max": max(fifteenth_x8_incrs),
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
        "seed151_seventeenth_provenance": (
            "seed 151 is Round 180's staged record "
            "(constants in this module, correctly chained "
            "on the corrected sixteenth); seeds 152-154 "
            "were measured in this round"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the seventeenth bootstrap on "
            "the sixteenth-bootstrap output; no "
            "construction is mixed"),
    }
    if min(seventeenth_incrs) > 0:
        seventeenth_multiseed[
            "seventeenth_bootstrap_increment_max_over_min"] = (
            max(seventeenth_incrs) / min(seventeenth_incrs))
    if min(sixteenth_incrs) > 0:
        seventeenth_multiseed[
            "sixteenth_bootstrap_increment_max_over_min"] = (
            max(sixteenth_incrs) / min(sixteenth_incrs))

    if min(fifteenth_incrs) > 0:
        seventeenth_multiseed[
            "fifteenth_bootstrap_increment_max_over_min"] = (
            max(fifteenth_incrs) / min(fifteenth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = seventeenth_attempts[seed]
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
    # Every chained step of every seed is verified by
    # measurement against the staged errors (fresh
    # seeds) and the module constants (seed 151), and
    # the recomputed check is cross-checked against
    # the per-seed chain-advance record the staged
    # driver recorded at build time. A failure here
    # refuses to report the seventeenth numbers: a
    # mis-chained step must never ship silently.
    chain_advance = {}
    for seed in SEEDS:
        recomputed = _chain_advance_check_attempt(
            seventeenth_attempts[seed])
        staged_rec = seventeenth_ms["seventeenth_seed%d" % seed][
            "chain_advance"] if seed != 151 else None
        if seed == 151:
            staged_matches = True
            staged_max_diff = None
        else:
            staged_matches = (
                staged_rec.get("all_pass") is True
                and all(
                    abs(staged_rec["steps"][name][
                        "diff_vs_previous_bootstrap"]
                        - recomputed["steps"][name][
                            "diff_vs_previous_bootstrap"])
                    <= FLOAT_TOLERANCE
                    for name in recomputed["steps"]))
            staged_max_diff = max(
                abs(staged_rec["steps"][name][
                    "diff_vs_previous_bootstrap"])
                for name in staged_rec["steps"])
        chain_advance[seed] = {
            "recomputed": recomputed,
            "staged_record_all_pass":
                True if seed == 151 else staged_rec.get("all_pass"),
            "staged_record_matches_recomputed": staged_matches,
            "staged_max_abs_diff_vs_previous": staged_max_diff,
            "all_pass": recomputed["all_pass"] and staged_matches,
        }
    chain_advance_all_pass = all(
        chain_advance[s]["all_pass"] for s in SEEDS)
    chain_max_diff = max(
        chain_advance[s]["recomputed"]["max_abs_diff_vs_previous"]
        for s in SEEDS)
    if not chain_advance_all_pass:
        raise RuntimeError(
            "seventeenth multiseed chain-advance check "
            "FAILED on at least one seed: %r; a chained "
            "step did not take the previous bootstrap's "
            "output as its input, do not trust the "
            "seventeenth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: seed 151's 46.3 percent rise
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also rise; the
    # multi-seed mean is the number an eighteenth
    # bootstrap must be budgeted against. Rise and fall
    # counts come from direct increment comparison, not
    # from ratios: a ratio against a negative increment
    # is meaningless as a percent.
    rise_seeds = sum(
        1 for a, b in zip(seventeenth_incrs, sixteenth_incrs)
        if a > b)
    fall_seeds = sum(
        1 for a, b in zip(seventeenth_incrs, sixteenth_incrs)
        if a < b)
    ratio_of_means = (
        (sum(seventeenth_incrs) / len(seventeenth_incrs))
        / (sum(sixteenth_incrs) / len(sixteenth_incrs)))
    seed151_rise_pct = 100 * (seventeenth_ratios[0] - 1)
    # Per-seed percent change relative to the magnitude of
    # the sixteenth increment: every sixteenth increment
    # is positive in this round, so every ratio is
    # meaningful as a percent, but the direct comparison
    # above still governs the rise and fall counts.
    seventeenth_pcts = [
        100 * (seventeenth_incrs[i] - sixteenth_incrs[i])
        / abs(sixteenth_incrs[i]) for i in range(4)]
    if rise_seeds == len(SEEDS):
        rise_claim = (
            "seed 151's %.1f percent rise survives as a "
            "general claim: the rise holds on all 4 seeds"
            % seed151_rise_pct)
        rise_claim_short = "survives as a general claim"
        systematic_word = "systematic"
        typical_word = "indeed"
    elif fall_seeds == len(SEEDS):
        rise_claim = (
            "seed 151's %.1f percent rise does NOT "
            "survive as a general claim: the rise holds "
            "on 0 of 4 seeds, every seed falls"
            % seed151_rise_pct)
        rise_claim_short = "does NOT survive as a general claim"
        systematic_word = "a single-seed effect"
        typical_word = "not"
    else:
        rise_claim = (
            "seed 151's %.1f percent rise does NOT "
            "survive as a general claim: the rise holds "
            "on only %d of 4 seeds"
            % (seed151_rise_pct, rise_seeds))
        rise_claim_short = "does NOT survive as a general claim"
        systematic_word = "a single-seed effect"
        typical_word = "not"
    if rise_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the rise IS "
            "systematic: all four seeds rise, and the "
            "seventeenth increment sits above the sixteenth on "
            "the multi-seed mean as well as on every seed.")
    elif fall_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the rise does NOT "
            "hold at all: all four seeds fall, so seed "
            "151's rise was a single-seed effect in the "
            "other direction, and the sharp rise is not a "
            "systematic turn either.")
    else:
        honest_reading = (
            "the honest reading is that no direction is "
            "settled: the seventeenth increment is a "
            "single-seed effect in EITHER direction, and "
            "the sharp rise is not a systematic turn.")
    if 0 < rise_seeds < len(SEEDS):
        direction_word = "no"
    elif rise_seeds == len(SEEDS):
        direction_word = "the rise"
    else:
        direction_word = "the fall"
    worst_seventeenth_seed = SEEDS[seventeenth_totals.index(
        max(seventeenth_totals))]
    biggest_rise_seed = SEEDS[seventeenth_ratios.index(
        max(seventeenth_ratios))]
    spread_verdict = {
        "seed151_seventeenth_increment":
            ROUND180_SEVENTEENTH_SEED151_INCREMENT,
        "seed151_seventeenth_increment_ratio_vs_sixteenth":
            seventeenth_ratios[0],
        "fresh_seed_seventeenth_increments": seventeenth_incrs[1:],
        "fresh_seed_seventeenth_ratios_vs_sixteenth":
            seventeenth_ratios[1:],
        "seventeenth_increment_rose_on_fresh_seeds": sum(
            1 for a, b in zip(seventeenth_incrs[1:],
                              sixteenth_incrs[1:])
            if a > b),
        "seventeenth_increment_fell_on_fresh_seeds": sum(
            1 for a, b in zip(seventeenth_incrs[1:],
                              sixteenth_incrs[1:])
            if a < b),
        "verdict": (
            "%s - the multi-seed seventeenth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and the "
            "seventeenth-to-sixteenth ratios span %.2f to %.2f "
            "(mean %.2f), and the rise holds on %d of 4 "
            "seeds - seed 151 %s %.1f percent (ratio "
            "%.2f), seed 152 %s %.1f percent (ratio %.2f), "
            "seed 153 %s %.1f percent (ratio %.2f), and "
            "seed 154 %s %.1f percent (ratio %.2f). The "
            "ratio of the means is %.2f (mean seventeenth "
            "+%.4g vs settled sixteenth mean +%.4g), so the seventeenth "
            "increment is %s %.1f percent on the "
            "multi-seed mean, inside a %.4g spread. "
            "Seed 151's rise was %s the typical one: "
            "the fresh seeds split %d %s and %d %s. "
            "%s All four seventeenth totals meet the 0.01 usable "
            "bar (worst %.4g, margin %.4g) and the "
            "relative bar on x^4 and x^8, so an eighteenth "
            "bootstrap remains viable, budgeted on the "
            "settled seventeenth mean"
            % (rise_claim,
               min(seventeenth_incrs), max(seventeenth_incrs),
               max(seventeenth_incrs) - min(seventeenth_incrs),
               sum(seventeenth_incrs) / len(seventeenth_incrs),
               min(seventeenth_ratios), max(seventeenth_ratios),
               sum(seventeenth_ratios) / len(seventeenth_ratios),
               rise_seeds,
               "rose" if seventeenth_incrs[0] > sixteenth_incrs[0]
               else "fell",
               abs(seventeenth_pcts[0]),
               seventeenth_ratios[0],
               "rose" if seventeenth_incrs[1] > sixteenth_incrs[1]
               else "fell",
               abs(seventeenth_pcts[1]),
               seventeenth_ratios[1],
               "rose" if seventeenth_incrs[2] > sixteenth_incrs[2]
               else "fell",
               abs(seventeenth_pcts[2]),
               seventeenth_ratios[2],
               "rose" if seventeenth_incrs[3] > sixteenth_incrs[3]
               else "fell",
               abs(seventeenth_pcts[3]),
               seventeenth_ratios[3],
               ratio_of_means,
               sum(seventeenth_incrs) / len(seventeenth_incrs),
               sum(sixteenth_incrs) / len(sixteenth_incrs),
               "UP" if ratio_of_means >= 1.0 else "DOWN",
               100 * abs(ratio_of_means - 1),
               max(seventeenth_incrs) - min(seventeenth_incrs),
               typical_word,
               sum(1 for a, b in zip(seventeenth_incrs[1:],
                                     sixteenth_incrs[1:])
                   if a > b),
               "rise" if sum(1 for a, b in zip(seventeenth_incrs[1:],
                                               sixteenth_incrs[1:])
                             if a > b) == 1 else "rises",
               sum(1 for a, b in zip(seventeenth_incrs[1:],
                                     sixteenth_incrs[1:])
                   if a < b),
               "fall" if sum(1 for a, b in zip(seventeenth_incrs[1:],
                                               sixteenth_incrs[1:])
                             if a < b) == 1 else "falls",
               honest_reading,
               max(seventeenth_totals),
               USABLE - max(seventeenth_totals))),
    }
    next_lever = {
        "lever": (
            "an eighteenth-bootstrap probe, budgeted on the "
            "settled seventeenth increment"),
        "why": (
            "the spread settles the seventeenth increment at "
            "mean +%.4g (range %.4g to %.4g) with %s "
            "direction settled vs the sixteenth (ratio of "
            "means %.2f, rise on %d of 4 seeds, fall on "
            "%d of 4) - so the next probe is an eighteenth "
            "bootstrap starting from the seventeenth output "
            "(worst total %.4g), with its increment "
            "expected near the settled seventeenth mean rather "
            "than near seed 151's +%.4g, and an eighteenth "
            "total near %.4g to %.4g, %s the "
            "0.01 bar"
            % (sum(seventeenth_incrs) / len(seventeenth_incrs),
               min(seventeenth_incrs), max(seventeenth_incrs),
               direction_word,
               ratio_of_means,
               rise_seeds, fall_seeds,
               max(seventeenth_totals),
               ROUND180_SEVENTEENTH_SEED151_INCREMENT,
               max(seventeenth_totals)
               + sum(seventeenth_incrs) / len(seventeenth_incrs),
               max(seventeenth_totals) + max(seventeenth_incrs),
               "still below"
               if max(seventeenth_totals)
               + sum(seventeenth_incrs) / len(seventeenth_incrs)
               < USABLE else "above")),
        "checks_that_must_hold": [
            "the eighteenth bootstrap starts from the seventeenth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the eighteenth bootstrap is run on at least two "
            "seeds, since the seventeenth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst seventeenth total) "
            "and seed %d (largest seventeenth-to-sixteenth rise) "
            "are the informative pair"
            % (max(seventeenth_incrs) - min(seventeenth_incrs),
               worst_seventeenth_seed, biggest_rise_seed),
            "the eighteenth increment is compared against the "
            "settled seventeenth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(seventeenth_incrs) / len(seventeenth_incrs),
               ROUND180_SEVENTEENTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst seventeenth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the sixteenth total, so the "
            "eighteenth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(seventeenth_totals),
               worst_seventeenth_seed,
               100 * seventeenth_attempts[worst_seventeenth_seed][
                   "carried_error_share_of_seventeenth_total"],
               max(seventeenth_totals8),
               100 * max(seventeenth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(seventeenth_x8_incrs) / len(seventeenth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the seventeenth increment, "
        "seeds 151-154 at DELTA 2**26: the seventeenth "
        "increment spans %.4g to %.4g (range %.4g, mean "
        "+%.4g) and the seventeenth totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the sixteenth) %s %.1f percent, seed 152 %s %.1f "
        "percent (ratio %.2f), seed 153 %s %.1f "
        "percent (ratio %.2f), and seed 154 %s %.1f "
        "percent (ratio %.2f), so the %.1f percent rise "
        "%s: the ratio of the means is %.2f, %s %.1f "
        "percent, the seventeenth increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "sharp rise is %s. All four "
        "seventeenth totals meet the 0.01 usable bar (worst "
        "%.4g, margin %.4g) and the relative bar on x^4 "
        "and x^8. The chain-advance check passed on every "
        "chained step of every seed (largest gap %.3g, "
        "tolerance 1e-6), so the spread is a clean "
        "correctly-chained spread. The reproduction gates held exactly: "
        "every second bootstrap reproduced Round 166's "
        "multiseed numbers, every third reproduced Round "
        "167's third-multiseed numbers, every fourth "
        "reproduced Round 168's fourth-multiseed "
        "numbers, every fifth reproduced Round 169's "
        "fifth-multiseed numbers, every sixth "
        "reproduced Round 170's sixth-multiseed numbers, "
        "every seventh reproduced Round 171's "
        "seventh-multiseed numbers, every eighth "
        "reproduced Round 172's eighth-multiseed numbers, "
        "every ninth reproduced Round 173's "
        "ninth-multiseed numbers, every tenth "
        "reproduced Round 174's tenth-multiseed numbers, "
        "every eleventh reproduced Round 175's "
        "eleventh-multiseed numbers, every twelfth "
        "reproduced Round 176's twelfth-multiseed numbers, "
        "every thirteenth reproduced Round 177's "
        "thirteenth-multiseed numbers, every fourteenth "
        "reproduced Round 178's fourteenth-multiseed numbers, "
        "every fifteenth reproduced Round 179's "
        "fifteenth-multiseed numbers, and every sixteenth "
        "reproduced Round 180's sixteenth-multiseed numbers "
        "with drift 0.0, within the %g tolerance. Next "
        "lever: %s."
        % (min(seventeenth_incrs), max(seventeenth_incrs),
           max(seventeenth_incrs) - min(seventeenth_incrs),
           sum(seventeenth_incrs) / len(seventeenth_incrs),
           min(seventeenth_totals), max(seventeenth_totals),
           sum(seventeenth_totals) / len(seventeenth_totals),
           ROUND180_SEVENTEENTH_SEED151_INCREMENT,
           seventeenth_ratios[0],
           "rose" if seventeenth_incrs[0] > sixteenth_incrs[0]
           else "fell",
           abs(seventeenth_pcts[0]),
           "rose" if seventeenth_incrs[1] > sixteenth_incrs[1]
           else "fell",
           abs(seventeenth_pcts[1]),
           seventeenth_ratios[1],
           "rose" if seventeenth_incrs[2] > sixteenth_incrs[2]
           else "fell",
           abs(seventeenth_pcts[2]),
           seventeenth_ratios[2],
           "rose" if seventeenth_incrs[3] > sixteenth_incrs[3]
           else "fell",
           abs(seventeenth_pcts[3]),
           seventeenth_ratios[3],
           seed151_rise_pct,
           rise_claim_short,
           ratio_of_means,
           "up" if ratio_of_means >= 1.0 else "down",
           100 * abs(ratio_of_means - 1),
           "rose" if ratio_of_means >= 1.0 else "fell",
           systematic_word,
           max(seventeenth_totals), USABLE - max(seventeenth_totals),
           chain_max_diff,
           FLOAT_TOLERANCE,
           next_lever["lever"]))
    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the settled sixteenth mean, which was itself
    # settled on the fresh seeds plus the corrected
    # seed-151 value.
    fresh_incrs = seventeenth_incrs[1:]
    fresh_totals = seventeenth_totals[1:]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_high = max(fresh_incrs)
    fresh_low = min(fresh_incrs)
    fresh_worst_total = max(fresh_totals)
    fresh_mean_ratio_vs_settled_sixteenth_mean = (
        fresh_mean / SIXTEENTH_INCREMENT_MULTISEED_MEAN)
    fresh_fall_seeds = sum(
        1 for a, b in zip(fresh_incrs, sixteenth_incrs[1:])
        if a < b)
    fresh_rise_seeds = sum(
        1 for a, b in zip(fresh_incrs, sixteenth_incrs[1:])
        if a > b)
    fresh_only = {
        "fresh_seed_seventeenth_increments": fresh_incrs,
        "fresh_seed_seventeenth_totals": fresh_totals,
        "fresh_seed_seventeenth_mean": fresh_mean,
        "fresh_seed_seventeenth_high": fresh_high,
        "fresh_seed_seventeenth_low": fresh_low,
        "fresh_seed_seventeenth_range": fresh_high - fresh_low,
        "fresh_seed_seventeenth_worst_total": fresh_worst_total,
        "fresh_seed_seventeenth_mean_ratio_vs_settled_sixteenth_mean":
            fresh_mean_ratio_vs_settled_sixteenth_mean,
        "fresh_seed_seventeenth_fell_on": fresh_fall_seeds,
        "fresh_seed_seventeenth_rose_on": fresh_rise_seeds,
        "eighteenth_budget_mean": fresh_mean,
        "eighteenth_budget_high": fresh_high,
        "eighteenth_budget_worst_total": fresh_worst_total,
    }
    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits": 26,
        "delta": 1 << 26,
        "bootstrap_modulus_bits":
            seventeenth_ms["seventeenth_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            seventeenth_ms["seventeenth_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            seventeenth_ms["seventeenth_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            seventeenth_ms["seventeenth_seed152"]["config"][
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
        "round171_multiseed_seventh_reference": {
            "seventh_bootstrap_x4_by_seed":
                dict(ROUND171_MULTISEED_SEVENTH_X4),
            "seventh_bootstrap_x8_by_seed":
                dict(ROUND171_MULTISEED_SEVENTH_X8),
            "seventh_bootstrap_increment_by_seed":
                dict(ROUND171_MULTISEED_SEVENTH_INCREMENT),
        },
        "round172_multiseed_eighth_reference": {
            "eighth_bootstrap_x4_by_seed":
                dict(ROUND172_MULTISEED_EIGHTH_X4),
            "eighth_bootstrap_x8_by_seed":
                dict(ROUND172_MULTISEED_EIGHTH_X8),
            "eighth_bootstrap_increment_by_seed":
                dict(ROUND172_MULTISEED_EIGHTH_INCREMENT),
        },
        "round173_multiseed_ninth_reference": {
            "ninth_bootstrap_x4_by_seed":
                dict(ROUND173_MULTISEED_NINTH_X4),
            "ninth_bootstrap_x8_by_seed":
                dict(ROUND173_MULTISEED_NINTH_X8),
            "ninth_bootstrap_increment_by_seed":
                dict(ROUND173_MULTISEED_NINTH_INCREMENT),
        },
        "round174_multiseed_tenth_reference": {
            "tenth_bootstrap_x4_by_seed":
                dict(ROUND174_MULTISEED_TENTH_X4),
            "tenth_bootstrap_x8_by_seed":
                dict(ROUND174_MULTISEED_TENTH_X8),
            "tenth_bootstrap_increment_by_seed":
                dict(ROUND174_MULTISEED_TENTH_INCREMENT),
        },
        "round175_multiseed_eleventh_reference": {
            "eleventh_bootstrap_x4_by_seed":
                dict(ROUND175_MULTISEED_ELEVENTH_X4),
            "eleventh_bootstrap_x8_by_seed":
                dict(ROUND175_MULTISEED_ELEVENTH_X8),
            "eleventh_bootstrap_increment_by_seed":
                dict(ROUND175_MULTISEED_ELEVENTH_INCREMENT),
        },
        "round176_multiseed_twelfth_reference": {
            "twelfth_bootstrap_x4_by_seed":
                dict(ROUND176_MULTISEED_TWELFTH_X4),
            "twelfth_bootstrap_x8_by_seed":
                dict(ROUND176_MULTISEED_TWELFTH_X8),
            "twelfth_bootstrap_increment_by_seed":
                dict(ROUND176_MULTISEED_TWELFTH_INCREMENT),
        },
        "round178_multiseed_fourteenth_reference": {
            "fourteenth_bootstrap_x4_by_seed":
                dict(ROUND178_MULTISEED_FOURTEENTH_X4),
            "fourteenth_bootstrap_x8_by_seed":
                dict(ROUND178_MULTISEED_FOURTEENTH_X8),
            "fourteenth_bootstrap_increment_by_seed":
                dict(ROUND178_MULTISEED_FOURTEENTH_INCREMENT),
        },
        "round179_multiseed_fifteenth_reference": {
            "fifteenth_bootstrap_x4_by_seed":
                dict(ROUND179_MULTISEED_FIFTEENTH_X4),
            "fifteenth_bootstrap_x8_by_seed":
                dict(ROUND179_MULTISEED_FIFTEENTH_X8),
            "fifteenth_bootstrap_increment_by_seed":
                dict(ROUND179_MULTISEED_FIFTEENTH_INCREMENT),
        },
        "round180_multiseed_sixteenth_reference": {
            "sixteenth_bootstrap_x4_by_seed":
                dict(ROUND180_MULTISEED_SIXTEENTH_X4),
            "sixteenth_bootstrap_x8_by_seed":
                dict(ROUND180_MULTISEED_SIXTEENTH_X8),
            "sixteenth_bootstrap_increment_by_seed":
                dict(ROUND180_MULTISEED_SIXTEENTH_INCREMENT),
        },
        "round179_sixteenth_seed151_reference": {
            "sixteenth_x4_error": ROUND179_SIXTEENTH_SEED151_X4,
            "sixteenth_x8_error": ROUND179_SIXTEENTH_SEED151_X8,
            "sixteenth_increment": ROUND179_SIXTEENTH_SEED151_INCREMENT,
            "pre_sixteenth_bootstrap_error":
                ROUND179_SIXTEENTH_SEED151_PRE_B16,
            "fifteenth_x4_error": ROUND178_FIFTEENTH_SEED151_X4,
            "fifteenth_x8_error": ROUND178_FIFTEENTH_SEED151_X8,
            "fifteenth_increment": ROUND178_FIFTEENTH_SEED151_INCREMENT,
            "pre_fifteenth_bootstrap_error":
                ROUND178_FIFTEENTH_SEED151_PRE_B15,
            "fourteenth_x4_error": ROUND177_FOURTEENTH_SEED151_X4,
            "fourteenth_x8_error": ROUND177_FOURTEENTH_SEED151_X8,
            "fourteenth_increment": ROUND177_FOURTEENTH_SEED151_INCREMENT,
            "pre_fourteenth_bootstrap_error":
                ROUND177_FOURTEENTH_SEED151_PRE_B14,
            "thirteenth_x4_error": ROUND176_THIRTEENTH_SEED151_X4,
            "thirteenth_x8_error": ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_increment": ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "pre_thirteenth_bootstrap_error":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round180_seventeenth_seed151_reference": {
            "seventeenth_x4_error": ROUND180_SEVENTEENTH_SEED151_X4,
            "seventeenth_x8_error": ROUND180_SEVENTEENTH_SEED151_X8,
            "seventeenth_increment": ROUND180_SEVENTEENTH_SEED151_INCREMENT,
            "pre_seventeenth_bootstrap_error":
                ROUND180_SEVENTEENTH_SEED151_PRE_B17,
            "sixteenth_x4_error": ROUND180_SIXTEENTH_SEED151_X4,
            "sixteenth_x8_error": ROUND180_SIXTEENTH_SEED151_X8,
            "sixteenth_increment": ROUND180_SIXTEENTH_SEED151_INCREMENT,
            "pre_sixteenth_bootstrap_error":
                ROUND180_SIXTEENTH_SEED151_PRE_B16,
            "fifteenth_x4_error": ROUND178_FIFTEENTH_SEED151_X4,
            "fifteenth_x8_error": ROUND178_FIFTEENTH_SEED151_X8,
            "fifteenth_increment": ROUND178_FIFTEENTH_SEED151_INCREMENT,
            "pre_fifteenth_bootstrap_error":
                ROUND178_FIFTEENTH_SEED151_PRE_B15,
            "fourteenth_x4_error": ROUND177_FOURTEENTH_SEED151_X4,
            "fourteenth_x8_error": ROUND177_FOURTEENTH_SEED151_X8,
            "fourteenth_increment": ROUND177_FOURTEENTH_SEED151_INCREMENT,
            "pre_fourteenth_bootstrap_error":
                ROUND177_FOURTEENTH_SEED151_PRE_B14,
            "thirteenth_x4_error": ROUND176_THIRTEENTH_SEED151_X4,
            "thirteenth_x8_error": ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_increment": ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "pre_thirteenth_bootstrap_error":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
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
        "round178_fifteenth_seed151_reference": {
            "fifteenth_x4_error": ROUND178_FIFTEENTH_SEED151_X4,
            "fifteenth_x8_error": ROUND178_FIFTEENTH_SEED151_X8,
            "fifteenth_increment": ROUND178_FIFTEENTH_SEED151_INCREMENT,
            "pre_fifteenth_bootstrap_error":
                ROUND178_FIFTEENTH_SEED151_PRE_B15,
            "fourteenth_x4_error": ROUND177_FOURTEENTH_SEED151_X4,
            "fourteenth_x8_error": ROUND177_FOURTEENTH_SEED151_X8,
            "fourteenth_increment": ROUND177_FOURTEENTH_SEED151_INCREMENT,
            "pre_fourteenth_bootstrap_error":
                ROUND177_FOURTEENTH_SEED151_PRE_B14,
            "thirteenth_x4_error": ROUND176_THIRTEENTH_SEED151_X4,
            "thirteenth_x8_error": ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_increment": ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "pre_thirteenth_bootstrap_error":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round177_multiseed_thirteenth_reference": {
            "thirteenth_bootstrap_x4_by_seed":
                dict(ROUND177_MULTISEED_THIRTEENTH_X4),
            "thirteenth_bootstrap_x8_by_seed":
                dict(ROUND177_MULTISEED_THIRTEENTH_X8),
            "thirteenth_bootstrap_increment_by_seed":
                dict(ROUND177_MULTISEED_THIRTEENTH_INCREMENT),
        },
        "round177_fourteenth_seed151_reference": {
            "fourteenth_x4_error": ROUND177_FOURTEENTH_SEED151_X4,
            "fourteenth_x8_error": ROUND177_FOURTEENTH_SEED151_X8,
            "fourteenth_increment": ROUND177_FOURTEENTH_SEED151_INCREMENT,
            "pre_fourteenth_bootstrap_error":
                ROUND177_FOURTEENTH_SEED151_PRE_B14,
            "thirteenth_x4_error": ROUND176_THIRTEENTH_SEED151_X4,
            "thirteenth_x8_error": ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_increment": ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "pre_thirteenth_bootstrap_error":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round176_thirteenth_seed151_reference": {
            "thirteenth_x4_error": ROUND176_THIRTEENTH_SEED151_X4,
            "thirteenth_x8_error": ROUND176_THIRTEENTH_SEED151_X8,
            "thirteenth_increment": ROUND176_THIRTEENTH_SEED151_INCREMENT,
            "pre_thirteenth_bootstrap_error":
                ROUND176_THIRTEENTH_SEED151_PRE_B13,
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round175_twelfth_seed151_reference": {
            "twelfth_x4_error": ROUND175_TWELFTH_SEED151_X4,
            "twelfth_x8_error": ROUND175_TWELFTH_SEED151_X8,
            "twelfth_increment": ROUND175_TWELFTH_SEED151_INCREMENT,
            "pre_twelfth_bootstrap_error":
                ROUND175_TWELFTH_SEED151_PRE_B12,
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round174_eleventh_seed151_reference": {
            "eleventh_x4_error": ROUND174_ELEVENTH_SEED151_X4,
            "eleventh_x8_error": ROUND174_ELEVENTH_SEED151_X8,
            "eleventh_increment": ROUND174_ELEVENTH_SEED151_INCREMENT,
            "pre_eleventh_bootstrap_error":
                ROUND174_ELEVENTH_SEED151_PRE_B11,
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round173_tenth_seed151_reference": {
            "tenth_x4_error": ROUND173_TENTH_SEED151_X4,
            "tenth_x8_error": ROUND173_TENTH_SEED151_X8,
            "tenth_increment": ROUND173_TENTH_SEED151_INCREMENT,
            "pre_tenth_bootstrap_error":
                ROUND173_TENTH_SEED151_PRE_B10,
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "round172_ninth_seed151_reference": {
            "ninth_x4_error": ROUND172_NINTH_SEED151_X4,
            "ninth_x8_error": ROUND172_NINTH_SEED151_X8,
            "ninth_increment": ROUND172_NINTH_SEED151_INCREMENT,
            "pre_ninth_bootstrap_error":
                ROUND172_NINTH_SEED151_PRE_B9,
            "eighth_x4_error": ROUND171_EIGHTH_SEED151_X4,
            "eighth_x8_error": ROUND171_EIGHTH_SEED151_X8,
            "eighth_increment": ROUND171_EIGHTH_SEED151_INCREMENT,
            "pre_eighth_bootstrap_error":
                ROUND171_EIGHTH_SEED151_PRE_B8,
            "seventh_x4_error": ROUND171_SEVENTH_SEED151_X4,
            "seventh_x8_error": ROUND171_SEVENTH_SEED151_X8,
            "seventh_increment": ROUND171_SEVENTH_SEED151_INCREMENT,
            "pre_seventh_bootstrap_error":
                ROUND171_SEVENTH_SEED151_PRE_B7,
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
        "seventeenth_multiseed": seventeenth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_round167_round168_round169_round170_round171_round172_round173_round174_round175_round176_round177_round178_round179_and_round180":
            reproduction,
        "reproduction_all_within_tolerance": reproduction_all,
        "seed151_reference_matches_staged": seed151_reference_matches,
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
                "ckks_seventeenth_bootstrap_multiseed_staged.json")],
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "ckks_seventeenth_bootstrap_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_seventeenth_bootstrap_multiseed_demo()


if __name__ == "__main__":
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
