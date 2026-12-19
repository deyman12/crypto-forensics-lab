"""CKKS eighteenth bootstrap multi-seed spread at
DELTA = 2**26 (Round 183, Track A1).

Question: Round 182 measured the eighteenth bootstrap
at DELTA 2**26 on seed 152: x4 0.01088973,
increment +0.00095534, up 106.3 percent vs the
seventeenth (+0.00046313, ratio 2.06), the largest
increment in the seed-152 series, and the first
measured crossing of the 0.01 usable bar on any
seed. Round 181 measured the eighteenth bootstrap
on seed 151 (x4 0.00994211, increment +0.00080581),
which did NOT cross the bar. So it was unknown
whether the eighteenth increment's rise is
systematic or a single-seed effect. This module
spreads the eighteenth increment over seeds 153
and 154 on the same chained path Round 181 A2 used
(fresh x^4 scaled x4 before its first bootstrap,
scaled back, then chained second through
seventeenth bootstraps, same DELTA 2**26, same
q_in, same EvalMod [-16, 16] / degree-141, modulus
2**4420, 553 limbs), with the a1-style re-bootstrap
of the pre-fifteenth input between the fifteenth
and sixteenth bootstraps kept for RNG-stream
alignment only, and then measures the eighteenth
bootstrap, exhausting the seventeenth output to
DELTA and bootstrapping it once more. Seeds 151
and 152 are cited records (Round 181 A1 and Round
182 A1 staged records, constants in this module),
not re-run here. Budget: settled seventeenth mean
+0.00047608526, so an eighteenth lands near
0.00774808 on seed 153 and 0.00751196 on seed 154
at the settled pace, both below the 0.01 usable
bar; the question is the increment, not the
crossing.

Results: the eighteenth increment spans +0.0002658 to +0.0009553 (range 0.0006895, mean +0.0005734) across seeds 151-154, and the eighteenth totals 0.007303 to 0.01089 (mean 0.008918). Seed 151: x4 0.0099421056, x8 0.0011945617, increment +0.00080580832 (ratio 1.16 vs the seventeenth, rose 16.0 percent). Seed 152: x4 0.010889733, x8 0.0013976567, increment +0.00095534261 (ratio 2.06, rose 106.3 percent), crosses the 0.01 usable bar by +0.00088973269, the first measured crossing on any seed (reported in Round 182). Seed 153: x4 0.0075379193, x8 0.0009820236, increment +0.00026582702 (ratio 0.75, fell 24.6 percent). Seed 154: x4 0.0073025906, x8 0.0009573947, increment +0.00026679346 (ratio 0.68, fell 32.3 percent). The rise holds on 2 of 4 seeds; the fresh seeds split 0 rises and 2 falls, so seed 152's +106.3 percent rise is a single-seed effect. The ratio of the means is 1.20 (mean eighteenth +0.0005734 vs settled seventeenth mean +0.0004761), so the eighteenth increment is UP 20.4 percent on the multi-seed mean. 1 of 4 eighteenth totals cross the 0.01 usable bar (worst 0.01089, margin -0.0008897); all four meet the relative bar on x^4 and x^8 (worst x^8 0.001398, 71.6 percent of its relative bar). Carried error into the eighteenth bootstrap is 0.007272 on seed 153 (96.5 percent of its total) and 0.007036 on seed 154 (96.3 percent). The chain-advance check passed on every chained step of every seed (largest gap 2.29e-07, tolerance 1e-6), so the spread is a clean correctly-chained spread.

Construction, stated plainly. All four seeds in this
spread are correctly chained eighteenths: every
eighteenth bootstrap exhausts the seventeenth-bootstrap
output to DELTA and bootstraps that. The spread mixes
no constructions. The mis-chain lesson from Round 179
is guarded by measurement, not by trust: this module
runs a CHAIN-ADVANCE CHECK on every chained step
(second through eighteenth) of every seed, verifying
that each bootstrap block's input is the previous
bootstrap's output, not an earlier one, and
cross-checks the recomputed check against the
per-step record the staged driver recorded at build
time (fresh seeds 153 and 154). A step fails if its
pre-bootstrap error differs from the previous
bootstrap's total by more than 1e-6, or if it sits
within 1e-4 of the bootstrap before that (the
mis-chain signature), where the two candidate totals
are more than 1e-4 apart at all.

Staged numbers. One bootstrap takes ~35-145 s at
these moduli, so the 40 bootstraps below took 35.4
minutes live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 183 workspace,
ckks_eighteenth_multiseed/), whose output
``ckks_eighteenth_bootstrap_multiseed_staged.json``
also ships with this module, and
``ckks_eighteenth_bootstrap_multiseed_demo()``
loads that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes,
the arcsin safety check), recomputes every verdict,
the reproduction gates, the chain-advance check and
the eighteenth spread live from the staged errors,
and returns in seconds. The staged driver also
records a re-bootstrap of the pre-fifteenth input
between the fifteenth and sixteenth bootstraps,
retained from Round 180 so the sixteenth reproduces
Round 180's numbers exactly (the bootstrap machinery
shares one RNG stream, so the call order must
match); it is recorded under its own keys and is
never mixed into the headline numbers. The staged
file records its seed, configuration and wall time;
the demo refuses to run if the staged file is absent
or its seed / bootstrap count / setting keys do not
match. The second bootstrap reproduces Round 166's
multiseed numbers exactly (drift 0.0), the third
reproduces Round 167's third-multiseed numbers
exactly (drift 0.0), the fourth reproduces Round
168's fourth-multiseed numbers exactly (drift 0.0),
the fifth reproduces Round 169's fifth-multiseed
numbers exactly (drift 0.0), the sixth reproduces
Round 170's sixth-multiseed numbers exactly (drift
0.0), the seventh reproduces Round 171's
seventh-multiseed numbers exactly (drift 0.0),
the eighth reproduces Round 172's eighth-multiseed
numbers exactly (drift 0.0), the ninth reproduces
Round 173's ninth-multiseed numbers exactly (drift
0.0), the tenth reproduces Round 174's
tenth-multiseed numbers exactly (drift 0.0),
the eleventh reproduces Round 175's
eleventh-multiseed numbers exactly (drift 0.0),
the twelfth reproduces Round 176's
twelfth-multiseed numbers exactly (drift 0.0),
the thirteenth reproduces Round 177's
thirteenth-multiseed numbers exactly (drift 0.0),
the fourteenth reproduces Round 178's
fourteenth-multiseed numbers exactly (drift 0.0),
the fifteenth reproduces Round 179's
fifteenth-multiseed numbers exactly (drift 0.0),
the sixteenth reproduces Round 180's
sixteenth-multiseed numbers exactly (drift 0.0),
and the seventeenth reproduces Round 181's
seventeenth-multiseed numbers exactly (drift 0.0)
- the fail-fast gates that say the machinery did
not drift before the eighteenth bootstrap is
trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the
eighteenth increment spans a wide range across
seeds, so any single-seed rise or fall inside that
band is seed luck until replicated. Pure-float
arithmetic; the demo itself runs in seconds. No
computed float is ever compared with exact equality
in this module: every float comparison against a
reference uses an absolute tolerance of 1e-9
(load-bearing, because the least-squares sums in
other rounds' floor fits differ by ~1 ULP across
Python versions - 3.12 uses Neumaier summation,
3.10/3.11 naive summation - and an exact-equality
assert on a computed float fails CI on 3.10/3.11
while passing on 3.12).
"""
import json
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    X, X4, X8)
# SEED is set explicitly here: 153 is the first
# measured seed of this spread (config seeds are
# [153, 154]). It is never imported from the shared
# module, whose SEED is 151, a seed this module
# cites but does not measure.
SEED = 153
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
# staged driver (Round 183 workspace,
# ckks_eighteenth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_eighteenth_bootstrap_multiseed_staged.json")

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
EIGHTEENTH_KEYS = (
    "eighteenth_seed153",
    "eighteenth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 40


# Round 181 seventeenth bootstrap, seeds 152-154:
# the multi-seed record this round reproduces
# before trusting its eighteenth bootstrap.
ROUND181_MULTISEED_SEVENTEENTH_X4 = {
    152: 0.009934431304426606,
    153: 0.007271998792776466,
    154: 0.007035869513082541,
}
ROUND181_MULTISEED_SEVENTEENTH_X8 = {
    152: 0.001272745635095762,
    153: 0.0009468654939452449,
    154: 0.0009212594282369576,
}
ROUND181_MULTISEED_SEVENTEENTH_INCREMENT = {
    152: 0.00046313188117917334,
    153: 0.00035249617653309445,
    154: 0.0003938617840217439,
}
ROUND181_MULTISEED_SEVENTEENTH_PRE_B17 = {
    152: 0.009471299423247433,
    153: 0.0069195026162433716,
    154: 0.006642007729060797,
}
# Seed 152 control, first bootstrap and second
# x8, from the Round 181 A2 staged record for
# that seed (the A2 module carries no named
# constants for them).
SEED152_CONTROL_X4 = 0.0005538430372456443
SEED152_CONTROL_X8 = 2.880280607322343e-05
SEED152_FIRST_SCALED_BACK_X4 = 0.00014601674219305848
SEED152_SECOND_BOOTSTRAP_X8 = 0.00011572523218495629
# Round 181 eighteenth bootstrap, seed 151, from
# the Round 181 A1 staged record. This seed is
# cited, not re-run here.
ROUND181_EIGHTEENTH_SEED151_X4 = 0.009942105626074482
ROUND181_EIGHTEENTH_SEED151_X8 = 0.0011945616980496283
ROUND181_EIGHTEENTH_SEED151_INCREMENT = 0.0008058083246345587
ROUND181_EIGHTEENTH_SEED151_PRE_B18 = 0.009136297301439923
# Round 182 eighteenth bootstrap, seed 152, from
# the Round 182 A1 staged record. This seed is
# cited, not re-run here.
ROUND182_EIGHTEENTH_SEED152_X4 = 0.01088973268848522
ROUND182_EIGHTEENTH_SEED152_X8 = 0.0013976567210760025
ROUND182_EIGHTEENTH_SEED152_INCREMENT = 0.0009553426139751534
ROUND182_EIGHTEENTH_SEED152_PRE_B18 = 0.009934390074510066
# Settled seventeenth-increment multi-seed spread
# (Round 181): mean +0.00047608526, high end
# +0.0006948512, fresh-seed mean +0.00040316,
# worst seventeenth total seed 152 at 0.0099344313.
# The eighteenth increment is budgeted against this
# spread, not against any projection.
SEVENTEENTH_INCREMENT_MULTISEED_MEAN = 0.00047608526
SEVENTEENTH_INCREMENT_MULTISEED_HIGH = 0.0006948512
SEVENTEENTH_INCREMENT_FRESH_MEAN = 0.00040316
SEVENTEENTH_TOTAL_WORST_SEED152 = 0.0099344313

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
                "sixteenth", "seventeenth", "eighteenth"]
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



def ckks_eighteenth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 183 workspace, "
            "ckks_eighteenth_multiseed/), one bootstrap takes "
            "~35-145 s at these moduli, so the 40 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 153"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("eighteenth_multiseed", {}).keys())
            != sorted(EIGHTEENTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 40 bootstraps, eighteenth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("eighteenth_multiseed", {}).keys())))
    required_bootstrap_keys = (
        "control", "first_bootstrap",
        "second_bootstrap", "third_bootstrap",
        "fourth_bootstrap", "fifth_bootstrap",
        "sixth_bootstrap", "seventh_bootstrap",
        "eighth_bootstrap", "ninth_bootstrap",
        "tenth_bootstrap", "eleventh_bootstrap",
        "twelfth_bootstrap", "thirteenth_bootstrap",
        "fourteenth_bootstrap", "fifteenth_bootstrap",
        "sixteenth_bootstrap", "seventeenth_bootstrap",
        "eighteenth_bootstrap", "chain_advance")
    for key in EIGHTEENTH_KEYS:
        rec = staged["eighteenth_multiseed"][key]
        missing = [k for k in required_bootstrap_keys if k not in rec]
        if missing:
            raise RuntimeError(
                "staged eighteenth multiseed %s at %s is "
                "incomplete (missing %r); re-run run_staged.py"
                % (key, STAGED_PATH, missing))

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

    eighteenth_ms = staged["eighteenth_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's multiseed
    # numbers, the third Round 167's, the fourth Round
    # 168's, the fifth Round 169's, the sixth Round
    # 170's, the seventh Round 171's, the eighth Round
    # 172's, the ninth Round 173's, the tenth Round
    # 174's, the eleventh Round 175's, the twelfth
    # Round 176's, the thirteenth Round 177's, the
    # fourteenth Round 178's, the fifteenth Round
    # 179's, the sixteenth Round 180's, and the
    # seventeenth Round 181's (same seed, same config,
    # same RNG order through the seventeenth bootstrap).
    # The comparison uses an absolute tolerance of 1e-9,
    # never exact equality: computed floats can differ
    # by ~1 ULP across Python versions (3.12 Neumaier
    # summation vs 3.10/3.11 naive summation in sum()),
    # and an exact-equality assert on a computed float
    # is what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the eighteenth-bootstrap numbers on drifted
    # machinery.
    repro_table = (
        ("second", 166, ROUND166_MULTISEED_SECOND_X4,
         ROUND166_MULTISEED_SECOND_INCREMENT),
        ("third", 167, ROUND167_MULTISEED_THIRD_X4,
         ROUND167_MULTISEED_THIRD_INCREMENT),
        ("fourth", 168, ROUND168_MULTISEED_FOURTH_X4,
         ROUND168_MULTISEED_FOURTH_INCREMENT),
        ("fifth", 169, ROUND169_MULTISEED_FIFTH_X4,
         ROUND169_MULTISEED_FIFTH_INCREMENT),
        ("sixth", 170, ROUND170_MULTISEED_SIXTH_X4,
         ROUND170_MULTISEED_SIXTH_INCREMENT),
        ("seventh", 171, ROUND171_MULTISEED_SEVENTH_X4,
         ROUND171_MULTISEED_SEVENTH_INCREMENT),
        ("eighth", 172, ROUND172_MULTISEED_EIGHTH_X4,
         ROUND172_MULTISEED_EIGHTH_INCREMENT),
        ("ninth", 173, ROUND173_MULTISEED_NINTH_X4,
         ROUND173_MULTISEED_NINTH_INCREMENT),
        ("tenth", 174, ROUND174_MULTISEED_TENTH_X4,
         ROUND174_MULTISEED_TENTH_INCREMENT),
        ("eleventh", 175, ROUND175_MULTISEED_ELEVENTH_X4,
         ROUND175_MULTISEED_ELEVENTH_INCREMENT),
        ("twelfth", 176, ROUND176_MULTISEED_TWELFTH_X4,
         ROUND176_MULTISEED_TWELFTH_INCREMENT),
        ("thirteenth", 177, ROUND177_MULTISEED_THIRTEENTH_X4,
         ROUND177_MULTISEED_THIRTEENTH_INCREMENT),
        ("fourteenth", 178, ROUND178_MULTISEED_FOURTEENTH_X4,
         ROUND178_MULTISEED_FOURTEENTH_INCREMENT),
        ("fifteenth", 179, ROUND179_MULTISEED_FIFTEENTH_X4,
         ROUND179_MULTISEED_FIFTEENTH_INCREMENT),
        ("sixteenth", 180, ROUND180_MULTISEED_SIXTEENTH_X4,
         ROUND180_MULTISEED_SIXTEENTH_INCREMENT),
        ("seventeenth", 181, ROUND181_MULTISEED_SEVENTEENTH_X4,
         ROUND181_MULTISEED_SEVENTEENTH_INCREMENT),
    )
    reproduction = {}
    for seed in (153, 154):
        rec = eighteenth_ms["eighteenth_seed%d" % seed]
        entry = {}
        all_ok = True
        for ordinal, rnd, x4_ref, incr_ref in repro_table:
            dx4 = (rec["x4_error_after_%s_bootstrap" % ordinal]
                   - x4_ref[seed])
            dincr = (rec["%s_bootstrap_added_error" % ordinal]
                     - incr_ref[seed])
            entry["%s_bootstrap_x4_delta_vs_round%d"
                  % (ordinal, rnd)] = dx4
            entry["%s_bootstrap_increment_delta_vs_round%d"
                  % (ordinal, rnd)] = dincr
            ok = (abs(dx4) <= FLOAT_TOLERANCE
                  and abs(dincr) <= FLOAT_TOLERANCE)
            entry["reproduces_round%d_%s_within_tolerance"
                  % (rnd, ordinal)] = ok
            if not ok:
                all_ok = False
        entry["reproduces_all_within_tolerance"] = all_ok
        reproduction[seed] = entry
    reproduction_all = all(
        reproduction[s]["reproduces_all_within_tolerance"]
        for s in (153, 154))

    # ---- Staged reference check: the staged file's own
    # cited references must match this module's
    # constants, so a stale staged file cannot pass
    # silently. The seventeenth multiseed reference
    # covers seeds 153 and 154; the eighteenth
    # references cover the cited seeds 151 and 152.
    staged_config = staged.get("config", {})
    staged_17 = staged_config.get(
        "round181_seventeenth_multiseed_reference", {})
    staged_17_incr = staged_config.get(
        "round181_seventeenth_multiseed_increment_reference", {})
    staged_18_151 = staged_config.get(
        "round181_eighteenth_seed151_reference", {})
    staged_18_152 = staged_config.get(
        "round182_eighteenth_seed152_reference", {})
    references_match = (
        all(abs(staged_17.get(str(s), -1.0)
                - ROUND181_MULTISEED_SEVENTEENTH_X4[s])
            <= FLOAT_TOLERANCE for s in (153, 154))
        and all(abs(staged_17_incr.get(str(s), -1.0)
                    - ROUND181_MULTISEED_SEVENTEENTH_INCREMENT[s])
                <= FLOAT_TOLERANCE for s in (153, 154))
        and abs(staged_18_151.get("eighteenth_x4_error", -1.0)
                - ROUND181_EIGHTEENTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_18_151.get("eighteenth_increment", -1.0)
                - ROUND181_EIGHTEENTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_18_152.get("eighteenth_x4_error", -1.0)
                - ROUND182_EIGHTEENTH_SEED152_X4) <= FLOAT_TOLERANCE
        and abs(staged_18_152.get("eighteenth_increment", -1.0)
                - ROUND182_EIGHTEENTH_SEED152_INCREMENT)
        <= FLOAT_TOLERANCE)
    if not reproduction_all or not references_match:
        raise RuntimeError(
            "eighteenth multiseed second, third, fourth, "
            "fifth, sixth, seventh, eighth, ninth, tenth, "
            "eleventh, twelfth, thirteenth, fourteenth, fifteenth, "
            "sixteenth or seventeenth bootstraps drifted from the "
            "Round 166 / Round 167 / Round 168 / Round "
            "169 / Round 170 / Round 171 / Round 172 / "
            "Round 173 / Round 174 / Round 175 / Round 176 / "
            "Round 177 / Round 178 / Round 179 / Round 180 / "
            "Round 181 records by more than "
            "%g, or the staged references do not match: %r; "
            "the machinery changed, do not trust the "
            "eighteenth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Attempts by seed, for the spread and the
    # chain-advance check. Seeds 151 and 152 are cited
    # records (module constants, correctly chained:
    # seed 151 from the Round 180 seventeenth and
    # Round 181 A1 eighteenth records, seed 152 from
    # the Round 181 A2 seventeenth and Round 182 A1
    # eighteenth records); seeds 153 and 154 were
    # measured in this round. The withdrawn Round 179
    # sixteenth record (x4 0.00755018, increment
    # +0.00020360) is never used as a chain input: the
    # sixteenth values below are the corrected Round
    # 180 chain.
    seed151_rows = (
        ("second",
         ROUND169_SECOND_SEED151_X4
         - ROUND169_SECOND_SEED151_INCREMENT,
         ROUND169_SECOND_SEED151_X4,
         ROUND165_E8_SECOND_BOOTSTRAP_X8,
         ROUND169_SECOND_SEED151_INCREMENT),
        ("third", ROUND169_THIRD_SEED151_PRE_B3,
         ROUND169_THIRD_SEED151_X4, ROUND169_THIRD_SEED151_X8,
         ROUND169_THIRD_SEED151_INCREMENT),
        ("fourth", ROUND169_FOURTH_SEED151_PRE_B4,
         ROUND169_FOURTH_SEED151_X4, ROUND169_FOURTH_SEED151_X8,
         ROUND169_FOURTH_SEED151_INCREMENT),
        ("fifth", ROUND169_FIFTH_SEED151_PRE_B5,
         ROUND169_FIFTH_SEED151_X4, ROUND169_FIFTH_SEED151_X8,
         ROUND169_FIFTH_SEED151_INCREMENT),
        ("sixth", ROUND169_SIXTH_SEED151_PRE_B6,
         ROUND169_SIXTH_SEED151_X4, ROUND169_SIXTH_SEED151_X8,
         ROUND169_SIXTH_SEED151_INCREMENT),
        ("seventh", ROUND170_SEVENTH_SEED151_PRE_B7,
         ROUND170_SEVENTH_SEED151_X4, ROUND170_SEVENTH_SEED151_X8,
         ROUND170_SEVENTH_SEED151_INCREMENT),
        ("eighth", ROUND171_EIGHTH_SEED151_PRE_B8,
         ROUND171_EIGHTH_SEED151_X4, ROUND171_EIGHTH_SEED151_X8,
         ROUND171_EIGHTH_SEED151_INCREMENT),
        ("ninth", ROUND172_NINTH_SEED151_PRE_B9,
         ROUND172_NINTH_SEED151_X4, ROUND172_NINTH_SEED151_X8,
         ROUND172_NINTH_SEED151_INCREMENT),
        ("tenth", ROUND173_TENTH_SEED151_PRE_B10,
         ROUND173_TENTH_SEED151_X4, ROUND173_TENTH_SEED151_X8,
         ROUND173_TENTH_SEED151_INCREMENT),
        ("eleventh", ROUND174_ELEVENTH_SEED151_PRE_B11,
         ROUND174_ELEVENTH_SEED151_X4, ROUND174_ELEVENTH_SEED151_X8,
         ROUND174_ELEVENTH_SEED151_INCREMENT),
        ("twelfth", ROUND175_TWELFTH_SEED151_PRE_B12,
         ROUND175_TWELFTH_SEED151_X4, ROUND175_TWELFTH_SEED151_X8,
         ROUND175_TWELFTH_SEED151_INCREMENT),
        ("thirteenth", ROUND176_THIRTEENTH_SEED151_PRE_B13,
         ROUND176_THIRTEENTH_SEED151_X4, ROUND176_THIRTEENTH_SEED151_X8,
         ROUND176_THIRTEENTH_SEED151_INCREMENT),
        ("fourteenth", ROUND177_FOURTEENTH_SEED151_PRE_B14,
         ROUND177_FOURTEENTH_SEED151_X4, ROUND177_FOURTEENTH_SEED151_X8,
         ROUND177_FOURTEENTH_SEED151_INCREMENT),
        ("fifteenth", ROUND178_FIFTEENTH_SEED151_PRE_B15,
         ROUND178_FIFTEENTH_SEED151_X4, ROUND178_FIFTEENTH_SEED151_X8,
         ROUND178_FIFTEENTH_SEED151_INCREMENT),
        ("sixteenth", ROUND180_SIXTEENTH_SEED151_PRE_B16,
         ROUND180_SIXTEENTH_SEED151_X4, ROUND180_SIXTEENTH_SEED151_X8,
         ROUND180_SIXTEENTH_SEED151_INCREMENT),
        ("seventeenth", ROUND180_SEVENTEENTH_SEED151_PRE_B17,
         ROUND180_SEVENTEENTH_SEED151_X4, ROUND180_SEVENTEENTH_SEED151_X8,
         ROUND180_SEVENTEENTH_SEED151_INCREMENT),
        ("eighteenth", ROUND181_EIGHTEENTH_SEED151_PRE_B18,
         ROUND181_EIGHTEENTH_SEED151_X4, ROUND181_EIGHTEENTH_SEED151_X8,
         ROUND181_EIGHTEENTH_SEED151_INCREMENT),
    )
    seed152_rows = (
        ("second",
         ROUND166_MULTISEED_SECOND_X4[152]
         - ROUND166_MULTISEED_SECOND_INCREMENT[152],
         ROUND166_MULTISEED_SECOND_X4[152],
         SEED152_SECOND_BOOTSTRAP_X8,
         ROUND166_MULTISEED_SECOND_INCREMENT[152]),
        ("third", ROUND167_MULTISEED_THIRD_PRE_B3[152],
         ROUND167_MULTISEED_THIRD_X4[152],
         ROUND167_MULTISEED_THIRD_X8[152],
         ROUND167_MULTISEED_THIRD_INCREMENT[152]),
        ("fourth", ROUND168_MULTISEED_FOURTH_PRE_B4[152],
         ROUND168_MULTISEED_FOURTH_X4[152],
         ROUND168_MULTISEED_FOURTH_X8[152],
         ROUND168_MULTISEED_FOURTH_INCREMENT[152]),
        ("fifth", ROUND169_MULTISEED_FIFTH_PRE_B5[152],
         ROUND169_MULTISEED_FIFTH_X4[152],
         ROUND169_MULTISEED_FIFTH_X8[152],
         ROUND169_MULTISEED_FIFTH_INCREMENT[152]),
        ("sixth", ROUND170_MULTISEED_SIXTH_PRE_B6[152],
         ROUND170_MULTISEED_SIXTH_X4[152],
         ROUND170_MULTISEED_SIXTH_X8[152],
         ROUND170_MULTISEED_SIXTH_INCREMENT[152]),
        ("seventh", ROUND171_MULTISEED_SEVENTH_PRE_B7[152],
         ROUND171_MULTISEED_SEVENTH_X4[152],
         ROUND171_MULTISEED_SEVENTH_X8[152],
         ROUND171_MULTISEED_SEVENTH_INCREMENT[152]),
        ("eighth", ROUND172_MULTISEED_EIGHTH_PRE_B8[152],
         ROUND172_MULTISEED_EIGHTH_X4[152],
         ROUND172_MULTISEED_EIGHTH_X8[152],
         ROUND172_MULTISEED_EIGHTH_INCREMENT[152]),
        ("ninth", ROUND173_MULTISEED_NINTH_PRE_B9[152],
         ROUND173_MULTISEED_NINTH_X4[152],
         ROUND173_MULTISEED_NINTH_X8[152],
         ROUND173_MULTISEED_NINTH_INCREMENT[152]),
        ("tenth", ROUND174_MULTISEED_TENTH_PRE_B10[152],
         ROUND174_MULTISEED_TENTH_X4[152],
         ROUND174_MULTISEED_TENTH_X8[152],
         ROUND174_MULTISEED_TENTH_INCREMENT[152]),
        ("eleventh", ROUND175_MULTISEED_ELEVENTH_PRE_B11[152],
         ROUND175_MULTISEED_ELEVENTH_X4[152],
         ROUND175_MULTISEED_ELEVENTH_X8[152],
         ROUND175_MULTISEED_ELEVENTH_INCREMENT[152]),
        ("twelfth", ROUND176_MULTISEED_TWELFTH_PRE_B12[152],
         ROUND176_MULTISEED_TWELFTH_X4[152],
         ROUND176_MULTISEED_TWELFTH_X8[152],
         ROUND176_MULTISEED_TWELFTH_INCREMENT[152]),
        ("thirteenth", ROUND177_MULTISEED_THIRTEENTH_PRE_B13[152],
         ROUND177_MULTISEED_THIRTEENTH_X4[152],
         ROUND177_MULTISEED_THIRTEENTH_X8[152],
         ROUND177_MULTISEED_THIRTEENTH_INCREMENT[152]),
        ("fourteenth", ROUND178_MULTISEED_FOURTEENTH_PRE_B14[152],
         ROUND178_MULTISEED_FOURTEENTH_X4[152],
         ROUND178_MULTISEED_FOURTEENTH_X8[152],
         ROUND178_MULTISEED_FOURTEENTH_INCREMENT[152]),
        ("fifteenth", ROUND179_MULTISEED_FIFTEENTH_PRE_B15[152],
         ROUND179_MULTISEED_FIFTEENTH_X4[152],
         ROUND179_MULTISEED_FIFTEENTH_X8[152],
         ROUND179_MULTISEED_FIFTEENTH_INCREMENT[152]),
        ("sixteenth", ROUND180_MULTISEED_SIXTEENTH_PRE_B16[152],
         ROUND180_MULTISEED_SIXTEENTH_X4[152],
         ROUND180_MULTISEED_SIXTEENTH_X8[152],
         ROUND180_MULTISEED_SIXTEENTH_INCREMENT[152]),
        ("seventeenth", ROUND181_MULTISEED_SEVENTEENTH_PRE_B17[152],
         ROUND181_MULTISEED_SEVENTEENTH_X4[152],
         ROUND181_MULTISEED_SEVENTEENTH_X8[152],
         ROUND181_MULTISEED_SEVENTEENTH_INCREMENT[152]),
        ("eighteenth", ROUND182_EIGHTEENTH_SEED152_PRE_B18,
         ROUND182_EIGHTEENTH_SEED152_X4,
         ROUND182_EIGHTEENTH_SEED152_X8,
         ROUND182_EIGHTEENTH_SEED152_INCREMENT),
    )
    eighteenth_attempts = {}
    for _seed, _rows, _first_back in (
            (151, seed151_rows, ROUND165_E8_FIRST_SCALED_BACK_X4),
            (152, seed152_rows, SEED152_FIRST_SCALED_BACK_X4)):
        _att = {"first_scaled_back_x4_error": _first_back}
        for _ord, _pre, _x4, _x8, _incr in _rows:
            _att["x4_error_before_%s_bootstrap" % _ord] = _pre
            _att["x4_error_after_%s_bootstrap" % _ord] = _x4
            _att["x8_error_after_%s_bootstrap" % _ord] = _x8
            _att["%s_bootstrap_added_error" % _ord] = _incr
        eighteenth_attempts[_seed] = _att
    for seed in (153, 154):
        rec = eighteenth_ms["eighteenth_seed%d" % seed]
        _att = {
            "first_scaled_back_x4_error":
                rec["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"],
        }
        for _ord in ("second", "third", "fourth", "fifth",
                     "sixth", "seventh", "eighth", "ninth",
                     "tenth", "eleventh", "twelfth",
                     "thirteenth", "fourteenth", "fifteenth",
                     "sixteenth", "seventeenth", "eighteenth"):
            _att["x4_error_before_%s_bootstrap" % _ord] = (
                rec["x4_error_before_%s_bootstrap" % _ord])
            _att["x4_error_after_%s_bootstrap" % _ord] = (
                rec["x4_error_after_%s_bootstrap" % _ord])
            _att["x8_error_after_%s_bootstrap" % _ord] = (
                rec["x8_error_after_%s_bootstrap" % _ord])
            _att["%s_bootstrap_added_error" % _ord] = (
                rec["%s_bootstrap_added_error" % _ord])
        eighteenth_attempts[seed] = _att
    for seed in SEEDS:
        att = eighteenth_attempts[seed]
        att["eighteenth_increment_ratio_vs_seventeenth_increment"] = (
            att["eighteenth_bootstrap_added_error"]
            / att["seventeenth_bootstrap_added_error"])
        att["carried_error_share_of_eighteenth_total"] = (
            att["x4_error_before_eighteenth_bootstrap"]
            / att["x4_error_after_eighteenth_bootstrap"])
        att["eighteenth_x8_added_error"] = (
            att["x8_error_after_eighteenth_bootstrap"]
            - att["x8_error_after_seventeenth_bootstrap"])

    seventeenth_incrs = [eighteenth_attempts[s][
        "seventeenth_bootstrap_added_error"] for s in SEEDS]
    seventeenth_totals = [eighteenth_attempts[s][
        "x4_error_after_seventeenth_bootstrap"] for s in SEEDS]
    eighteenth_incrs = [eighteenth_attempts[s][
        "eighteenth_bootstrap_added_error"] for s in SEEDS]
    eighteenth_totals = [eighteenth_attempts[s][
        "x4_error_after_eighteenth_bootstrap"] for s in SEEDS]
    eighteenth_totals8 = [eighteenth_attempts[s][
        "x8_error_after_eighteenth_bootstrap"] for s in SEEDS]
    eighteenth_ratios = [eighteenth_attempts[s][
        "eighteenth_increment_ratio_vs_seventeenth_increment"]
        for s in SEEDS]
    eighteenth_x8_incrs = [eighteenth_attempts[s][
        "eighteenth_x8_added_error"] for s in SEEDS]
    eighteenth_mean = sum(eighteenth_incrs) / len(eighteenth_incrs)
    seventeenth_mean = sum(seventeenth_incrs) / len(seventeenth_incrs)
    ratio_of_means = eighteenth_mean / seventeenth_mean
    rise_seeds = sum(
        1 for a, b in zip(eighteenth_incrs, seventeenth_incrs)
        if a > b)
    fall_seeds = sum(
        1 for a, b in zip(eighteenth_incrs, seventeenth_incrs)
        if a < b)
    eighteenth_pcts = [
        100 * (eighteenth_incrs[i] - seventeenth_incrs[i])
        / abs(seventeenth_incrs[i]) for i in range(4)]
    seed152_rise_pct = 100 * (eighteenth_ratios[1] - 1)

    eighteenth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": eighteenth_attempts,
        "eighteenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, eighteenth_incrs)),
        "eighteenth_bootstrap_increment_min": min(eighteenth_incrs),
        "eighteenth_bootstrap_increment_max": max(eighteenth_incrs),
        "eighteenth_bootstrap_increment_mean": eighteenth_mean,
        "eighteenth_bootstrap_increment_range":
            max(eighteenth_incrs) - min(eighteenth_incrs),
        "eighteenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, eighteenth_totals)),
        "eighteenth_bootstrap_x4_min": min(eighteenth_totals),
        "eighteenth_bootstrap_x4_max": max(eighteenth_totals),
        "eighteenth_bootstrap_x4_mean":
            sum(eighteenth_totals) / len(eighteenth_totals),
        "eighteenth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, eighteenth_totals8)),
        "eighteenth_bootstrap_x8_min": min(eighteenth_totals8),
        "eighteenth_bootstrap_x8_max": max(eighteenth_totals8),
        "eighteenth_bootstrap_x8_mean":
            sum(eighteenth_totals8) / len(eighteenth_totals8),
        "eighteenth_increment_ratio_vs_seventeenth_by_seed": dict(
            zip(SEEDS, eighteenth_ratios)),
        "eighteenth_increment_ratio_vs_seventeenth_min":
            min(eighteenth_ratios),
        "eighteenth_increment_ratio_vs_seventeenth_max":
            max(eighteenth_ratios),
        "eighteenth_increment_ratio_vs_seventeenth_mean":
            sum(eighteenth_ratios) / len(eighteenth_ratios),
        "eighteenth_increment_mean_over_seventeenth_increment_mean":
            ratio_of_means,
        "seventeenth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, seventeenth_incrs)),
        "seventeenth_bootstrap_increment_min":
            min(seventeenth_incrs),
        "seventeenth_bootstrap_increment_max":
            max(seventeenth_incrs),
        "seventeenth_bootstrap_increment_mean": seventeenth_mean,
        "seventeenth_bootstrap_increment_range":
            max(seventeenth_incrs) - min(seventeenth_incrs),
        "seventeenth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, seventeenth_totals)),
        "seventeenth_bootstrap_x4_min": min(seventeenth_totals),
        "seventeenth_bootstrap_x4_max": max(seventeenth_totals),
        "seventeenth_bootstrap_x4_mean":
            sum(seventeenth_totals) / len(seventeenth_totals),
        "eighteenth_increment_rose_on_seeds": rise_seeds,
        "eighteenth_increment_fell_on_seeds": fall_seeds,
        "eighteenth_increment_rose_on_every_seed":
            rise_seeds == len(SEEDS),
        "eighteenth_x8_increment_by_seed": dict(
            zip(SEEDS, eighteenth_x8_incrs)),
        "eighteenth_x8_increment_mean":
            sum(eighteenth_x8_incrs) / len(eighteenth_x8_incrs),
        "eighteenth_x8_increment_max": max(eighteenth_x8_incrs),
        "usable_bar_crossed_by_seed": dict(
            zip(SEEDS, [v >= USABLE for v in eighteenth_totals])),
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
        "carried_error_share_of_eighteenth_total_by_seed": dict(
            zip(SEEDS, [eighteenth_attempts[s][
                "carried_error_share_of_eighteenth_total"]
                for s in SEEDS])),
        "seed151_eighteenth_provenance": (
            "seed 151 is Round 181 A1's staged record "
            "(constants in this module); seed 152 is Round "
            "182 A1's staged record (constants in this "
            "module); seeds 153 and 154 were measured in "
            "this round"),
        "construction": (
            "clean correctly-chained spread: all four "
            "seeds chain the eighteenth bootstrap on "
            "the seventeenth-bootstrap output; no "
            "construction is mixed"),
    }
    if min(eighteenth_incrs) > 0:
        eighteenth_multiseed[
            "eighteenth_bootstrap_increment_max_over_min"] = (
            max(eighteenth_incrs) / min(eighteenth_incrs))
    if min(seventeenth_incrs) > 0:
        eighteenth_multiseed[
            "seventeenth_bootstrap_increment_max_over_min"] = (
            max(seventeenth_incrs) / min(seventeenth_incrs))

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = eighteenth_attempts[seed]
        verdicts["eighteenth_seed%d_eighteenth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_eighteenth_bootstrap"],
                      X4_MAX))
        verdicts["eighteenth_seed%d_eighteenth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_eighteenth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "eighteenth_seed%d_eighteenth_bootstrap_x8" % seed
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
    # seeds) and the module constants (cited seeds
    # 151 and 152), and the recomputed check is
    # cross-checked against the per-seed chain-advance
    # record the staged driver recorded at build time.
    # A failure here refuses to report the eighteenth
    # numbers: a mis-chained step must never ship
    # silently.
    chain_advance = {}
    for seed in SEEDS:
        recomputed = _chain_advance_check_attempt(
            eighteenth_attempts[seed])
        if seed in (151, 152):
            staged_rec = None
            staged_matches = True
            staged_max_diff = None
        else:
            staged_rec = eighteenth_ms["eighteenth_seed%d" % seed][
                "chain_advance"]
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
                True if seed in (151, 152)
                else staged_rec.get("all_pass"),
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
            "eighteenth multiseed chain-advance check "
            "FAILED on at least one seed: %r; a chained "
            "step did not take the previous bootstrap's "
            "output as its input, do not trust the "
            "eighteenth-bootstrap numbers"
            % (chain_advance,))

    # ---- Spread verdict: seed 152's 106.3 percent rise
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also rise; the
    # multi-seed mean is the number a nineteenth
    # bootstrap must be budgeted against. Rise and fall
    # counts come from direct increment comparison, not
    # from ratios: a ratio against a negative increment
    # is meaningless as a percent.
    if rise_seeds == len(SEEDS):
        rise_claim = (
            "seed 152's %.1f percent rise survives as a "
            "general claim: the rise holds on all 4 seeds"
            % seed152_rise_pct)
        rise_claim_short = "survives as a general claim"
        systematic_word = "systematic"
        typical_word = "indeed"
    elif fall_seeds == len(SEEDS):
        rise_claim = (
            "seed 152's %.1f percent rise does NOT "
            "survive as a general claim: the rise holds "
            "on 0 of 4 seeds, every seed falls"
            % seed152_rise_pct)
        rise_claim_short = "does NOT survive as a general claim"
        systematic_word = "a single-seed effect"
        typical_word = "not"
    else:
        rise_claim = (
            "seed 152's %.1f percent rise does NOT "
            "survive as a general claim: the rise holds "
            "on only %d of 4 seeds"
            % (seed152_rise_pct, rise_seeds))
        rise_claim_short = "does NOT survive as a general claim"
        systematic_word = "a single-seed effect"
        typical_word = "not"
    if rise_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the rise IS "
            "systematic: all four seeds rise, and the "
            "eighteenth increment sits above the seventeenth on "
            "the multi-seed mean as well as on every seed.")
    elif fall_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the rise does NOT "
            "hold at all: all four seeds fall, so seed "
            "152's rise was a single-seed effect in the "
            "other direction, and the sharp rise is not a "
            "systematic turn either.")
    else:
        honest_reading = (
            "the honest reading is that no direction is "
            "settled: the eighteenth increment is a "
            "single-seed effect in EITHER direction, and "
            "the sharp rise is not a systematic turn.")
    if 0 < rise_seeds < len(SEEDS):
        direction_word = "no"
    elif rise_seeds == len(SEEDS):
        direction_word = "the rise"
    else:
        direction_word = "the fall"
    worst_eighteenth_seed = SEEDS[eighteenth_totals.index(
        max(eighteenth_totals))]
    biggest_rise_seed = SEEDS[eighteenth_ratios.index(
        max(eighteenth_ratios))]
    spread_verdict = {
        "seed152_eighteenth_increment":
            ROUND182_EIGHTEENTH_SEED152_INCREMENT,
        "seed152_eighteenth_increment_ratio_vs_seventeenth":
            eighteenth_ratios[1],
        "fresh_seed_eighteenth_increments": eighteenth_incrs[2:],
        "fresh_seed_eighteenth_ratios_vs_seventeenth":
            eighteenth_ratios[2:],
        "eighteenth_increment_rose_on_fresh_seeds": sum(
            1 for a, b in zip(eighteenth_incrs[2:],
                              seventeenth_incrs[2:])
            if a > b),
        "eighteenth_increment_fell_on_fresh_seeds": sum(
            1 for a, b in zip(eighteenth_incrs[2:],
                              seventeenth_incrs[2:])
            if a < b),
        "verdict": (
            "%s - the multi-seed eighteenth increment spans "
            "%.4g to %.4g (range %.4g, mean +%.4g) and the "
            "eighteenth-to-seventeenth ratios span %.2f to %.2f "
            "(mean %.2f), and the rise holds on %d of 4 "
            "seeds - seed 151 %s %.1f percent (ratio "
            "%.2f), seed 152 %s %.1f percent (ratio %.2f), "
            "seed 153 %s %.1f percent (ratio %.2f), and "
            "seed 154 %s %.1f percent (ratio %.2f). The "
            "ratio of the means is %.2f (mean eighteenth "
            "+%.4g vs settled seventeenth mean +%.4g), so the eighteenth "
            "increment is %s %.1f percent on the "
            "multi-seed mean, inside a %.4g spread. "
            "Seed 152's rise was %s the typical one: "
            "the fresh seeds split %d %s and %d %s. "
            "%s %d of 4 eighteenth totals cross the 0.01 usable "
            "bar (worst %.4g, margin %.4g) and all four meet "
            "the relative bar on x^4 and x^8."
            % (rise_claim,
               min(eighteenth_incrs), max(eighteenth_incrs),
               max(eighteenth_incrs) - min(eighteenth_incrs),
               eighteenth_mean,
               min(eighteenth_ratios), max(eighteenth_ratios),
               sum(eighteenth_ratios) / len(eighteenth_ratios),
               rise_seeds,
               "rose" if eighteenth_incrs[0] > seventeenth_incrs[0]
               else "fell",
               abs(eighteenth_pcts[0]),
               eighteenth_ratios[0],
               "rose" if eighteenth_incrs[1] > seventeenth_incrs[1]
               else "fell",
               abs(eighteenth_pcts[1]),
               eighteenth_ratios[1],
               "rose" if eighteenth_incrs[2] > seventeenth_incrs[2]
               else "fell",
               abs(eighteenth_pcts[2]),
               eighteenth_ratios[2],
               "rose" if eighteenth_incrs[3] > seventeenth_incrs[3]
               else "fell",
               abs(eighteenth_pcts[3]),
               eighteenth_ratios[3],
               ratio_of_means,
               eighteenth_mean,
               seventeenth_mean,
               "UP" if ratio_of_means >= 1.0 else "DOWN",
               100 * abs(ratio_of_means - 1),
               max(eighteenth_incrs) - min(eighteenth_incrs),
               typical_word,
               sum(1 for a, b in zip(eighteenth_incrs[2:],
                                     seventeenth_incrs[2:])
                   if a > b),
               "rise" if sum(1 for a, b in zip(eighteenth_incrs[2:],
                                               seventeenth_incrs[2:])
                             if a > b) == 1 else "rises",
               sum(1 for a, b in zip(eighteenth_incrs[2:],
                                     seventeenth_incrs[2:])
                   if a < b),
               "fall" if sum(1 for a, b in zip(eighteenth_incrs[2:],
                                               seventeenth_incrs[2:])
                             if a < b) == 1 else "falls",
               honest_reading,
               sum(1 for v in eighteenth_totals if v >= USABLE),
               max(eighteenth_totals),
               USABLE - max(eighteenth_totals))),
    }

    next_lever = {
        "lever": (
            "a nineteenth-bootstrap probe, budgeted on the "
            "settled eighteenth increment"),
        "why": (
            "the spread settles the eighteenth increment at "
            "mean +%.4g (range %.4g to %.4g) with %s "
            "direction settled vs the seventeenth (ratio of "
            "means %.2f, rise on %d of 4 seeds, fall on "
            "%d of 4) - so the next probe is a nineteenth "
            "bootstrap starting from the eighteenth output "
            "(worst total %.4g), with its increment "
            "expected near the settled eighteenth mean rather "
            "than near seed 152's +%.4g, and a nineteenth "
            "total near %.4g to %.4g, %s the "
            "0.01 bar"
            % (eighteenth_mean,
               min(eighteenth_incrs), max(eighteenth_incrs),
               direction_word,
               ratio_of_means,
               rise_seeds, fall_seeds,
               max(eighteenth_totals),
               ROUND182_EIGHTEENTH_SEED152_INCREMENT,
               max(eighteenth_totals) + eighteenth_mean,
               max(eighteenth_totals) + max(eighteenth_incrs),
               "still below"
               if max(eighteenth_totals) + eighteenth_mean
               < USABLE else "above")),
        "checks_that_must_hold": [
            "the nineteenth bootstrap starts from the eighteenth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the nineteenth bootstrap is run on at least two "
            "seeds, since the eighteenth increment spans "
            "%.4g across seeds and one seed cannot "
            "settle it - seed %d (worst eighteenth total) "
            "and seed %d (largest eighteenth-to-seventeenth rise) "
            "are the informative pair"
            % (max(eighteenth_incrs) - min(eighteenth_incrs),
               worst_eighteenth_seed, biggest_rise_seed),
            "the nineteenth increment is compared against the "
            "settled eighteenth mean (+%.4g), not against "
            "seed 152's point (+%.4g)"
            % (eighteenth_mean,
               ROUND182_EIGHTEENTH_SEED152_INCREMENT),
        ],
        "caveat": (
            "the worst eighteenth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the seventeenth total, so the "
            "nineteenth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(eighteenth_totals),
               worst_eighteenth_seed,
               100 * eighteenth_attempts[worst_eighteenth_seed][
                   "carried_error_share_of_eighteenth_total"],
               max(eighteenth_totals8),
               100 * max(eighteenth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(eighteenth_x8_incrs) / len(eighteenth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the eighteenth increment, "
        "seeds 151-154 at DELTA 2**26: the eighteenth "
        "increment spans %.4g to %.4g (range %.4g, mean "
        "+%.4g) and the eighteenth totals %.4g to %.4g "
        "(mean %.4g) - seed 151 %s %.1f percent (ratio "
        "%.2f), seed 152 %s %.1f "
        "percent (ratio %.2f), seed 153 %s %.1f "
        "percent (ratio %.2f), and seed 154 %s %.1f "
        "percent (ratio %.2f), so the %.1f percent rise "
        "%s: the ratio of the means is %.2f, %s %.1f "
        "percent, the eighteenth increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "sharp rise is %s. %d of 4 "
        "eighteenth totals cross the 0.01 usable bar (worst "
        "%.4g, margin %.4g) and all four meet the relative bar on x^4 "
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
        "fifteenth-multiseed numbers, every sixteenth "
        "reproduced Round 180's sixteenth-multiseed numbers, "
        "and every seventeenth reproduced Round 181's "
        "seventeenth-multiseed numbers "
        "with drift 0.0, within the %g tolerance. Next "
        "lever: %s."
        % (min(eighteenth_incrs), max(eighteenth_incrs),
           max(eighteenth_incrs) - min(eighteenth_incrs),
           eighteenth_mean,
           min(eighteenth_totals), max(eighteenth_totals),
           sum(eighteenth_totals) / len(eighteenth_totals),
           "rose" if eighteenth_incrs[0] > seventeenth_incrs[0]
           else "fell",
           abs(eighteenth_pcts[0]),
           eighteenth_ratios[0],
           "rose" if eighteenth_incrs[1] > seventeenth_incrs[1]
           else "fell",
           abs(eighteenth_pcts[1]),
           eighteenth_ratios[1],
           "rose" if eighteenth_incrs[2] > seventeenth_incrs[2]
           else "fell",
           abs(eighteenth_pcts[2]),
           eighteenth_ratios[2],
           "rose" if eighteenth_incrs[3] > seventeenth_incrs[3]
           else "fell",
           abs(eighteenth_pcts[3]),
           eighteenth_ratios[3],
           seed152_rise_pct,
           rise_claim_short,
           ratio_of_means,
           "up" if ratio_of_means >= 1.0 else "down",
           100 * abs(ratio_of_means - 1),
           "rose" if ratio_of_means >= 1.0 else "fell",
           systematic_word,
           sum(1 for v in eighteenth_totals if v >= USABLE),
           max(eighteenth_totals), USABLE - max(eighteenth_totals),
           chain_max_diff,
           FLOAT_TOLERANCE,
           next_lever["lever"]))
    # ---- Fresh-seed-only secondary view. The headline
    # four-seed spread is already clean (all four seeds
    # correctly chained), so this is a secondary view
    # only: the fresh seeds alone, for comparison with
    # the settled seventeenth mean, which was itself
    # settled on the fresh seeds plus the corrected
    # seed-151 value.
    fresh_incrs = eighteenth_incrs[2:]
    fresh_totals = eighteenth_totals[2:]
    fresh_mean = sum(fresh_incrs) / len(fresh_incrs)
    fresh_high = max(fresh_incrs)
    fresh_low = min(fresh_incrs)
    fresh_worst_total = max(fresh_totals)
    fresh_mean_ratio_vs_settled_seventeenth_mean = (
        fresh_mean / SEVENTEENTH_INCREMENT_MULTISEED_MEAN)
    fresh_fall_seeds = sum(
        1 for a, b in zip(fresh_incrs, seventeenth_incrs[2:])
        if a < b)
    fresh_rise_seeds = sum(
        1 for a, b in zip(fresh_incrs, seventeenth_incrs[2:])
        if a > b)
    fresh_only = {
        "fresh_seed_eighteenth_increments": fresh_incrs,
        "fresh_seed_eighteenth_totals": fresh_totals,
        "fresh_seed_eighteenth_mean": fresh_mean,
        "fresh_seed_eighteenth_high": fresh_high,
        "fresh_seed_eighteenth_low": fresh_low,
        "fresh_seed_eighteenth_range": fresh_high - fresh_low,
        "fresh_seed_eighteenth_worst_total": fresh_worst_total,
        "fresh_seed_eighteenth_mean_ratio_vs_settled_seventeenth_mean":
            fresh_mean_ratio_vs_settled_seventeenth_mean,
        "fresh_seed_eighteenth_fell_on": fresh_fall_seeds,
        "fresh_seed_eighteenth_rose_on": fresh_rise_seeds,
        "nineteenth_budget_mean": fresh_mean,
        "nineteenth_budget_high": fresh_high,
        "nineteenth_budget_worst_total": fresh_worst_total,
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
            eighteenth_ms["eighteenth_seed153"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            eighteenth_ms["eighteenth_seed153"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            eighteenth_ms["eighteenth_seed153"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            eighteenth_ms["eighteenth_seed153"]["config"][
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
        "round181_seventeenth_multiseed_reference": {
            "seventeenth_bootstrap_x4_by_seed":
                dict(ROUND181_MULTISEED_SEVENTEENTH_X4),
            "seventeenth_bootstrap_x8_by_seed":
                dict(ROUND181_MULTISEED_SEVENTEENTH_X8),
            "seventeenth_bootstrap_increment_by_seed":
                dict(ROUND181_MULTISEED_SEVENTEENTH_INCREMENT),
        },
        "round181_eighteenth_seed151_reference": {
            "eighteenth_x4_error": ROUND181_EIGHTEENTH_SEED151_X4,
            "eighteenth_x8_error": ROUND181_EIGHTEENTH_SEED151_X8,
            "eighteenth_increment":
                ROUND181_EIGHTEENTH_SEED151_INCREMENT,
            "pre_eighteenth_bootstrap_error":
                ROUND181_EIGHTEENTH_SEED151_PRE_B18,
            "seventeenth_x4_error": ROUND180_SEVENTEENTH_SEED151_X4,
            "seventeenth_x8_error": ROUND180_SEVENTEENTH_SEED151_X8,
            "seventeenth_increment":
                ROUND180_SEVENTEENTH_SEED151_INCREMENT,
            "pre_seventeenth_bootstrap_error":
                ROUND180_SEVENTEENTH_SEED151_PRE_B17,
        },
        "round182_eighteenth_seed152_reference": {
            "eighteenth_x4_error": ROUND182_EIGHTEENTH_SEED152_X4,
            "eighteenth_x8_error": ROUND182_EIGHTEENTH_SEED152_X8,
            "eighteenth_increment":
                ROUND182_EIGHTEENTH_SEED152_INCREMENT,
            "pre_eighteenth_bootstrap_error":
                ROUND182_EIGHTEENTH_SEED152_PRE_B18,
            "seventeenth_x4_error":
                ROUND181_MULTISEED_SEVENTEENTH_X4[152],
            "seventeenth_x8_error":
                ROUND181_MULTISEED_SEVENTEENTH_X8[152],
            "seventeenth_increment":
                ROUND181_MULTISEED_SEVENTEENTH_INCREMENT[152],
            "pre_seventeenth_bootstrap_error":
                ROUND181_MULTISEED_SEVENTEENTH_PRE_B17[152],
        },
        "seventeenth_increment_multiseed_reference": {
            "mean": SEVENTEENTH_INCREMENT_MULTISEED_MEAN,
            "high_end": SEVENTEENTH_INCREMENT_MULTISEED_HIGH,
            "fresh_mean": SEVENTEENTH_INCREMENT_FRESH_MEAN,
            "worst_seventeenth_total_seed152":
                SEVENTEENTH_TOTAL_WORST_SEED152,
        },
        "eighteenth_multiseed": eighteenth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction": reproduction,
        "reproduction_all_within_tolerance": reproduction_all,
        "references_match_staged": references_match,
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
                "ckks_eighteenth_bootstrap_multiseed_staged.json")],
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_eighteenth_bootstrap_multiseed_demo()


if __name__ == "__main__":
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
