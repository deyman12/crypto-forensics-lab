"""CKKS twelfth bootstrap multi-seed spread at DELTA = 2**26
(Round 176, Track A2).

Question: Round 175 measured the twelfth bootstrap at
DELTA 2**26 on ONE seed (151): x4 0.00582722,
increment +0.00029816, down 35.5 percent vs the
eleventh increment (+0.00046243, ratio 0.64), the
second fall in a row and the first back-to-back fall
in the whole series, 29.6 percent BELOW the settled
eleventh-increment multi-seed mean (+0.00042382),
the first increment to sit below the eleventh mean,
and 19.9 percent BELOW the settled tenth-increment
multi-seed mean (+0.00037236), the first increment
to sit below the tenth mean, and the lowest increment
since the third (+0.000236). Round 175 also settled
the eleventh-increment multi-seed spread at seeds
151-154 (+0.00046243, +0.00043736, +0.00039971,
+0.00039580, mean +0.00042382), where the eleventh
increment's fall held on only 1 of 4 seeds. So it was
unknown whether the twelfth increment's second
consecutive fall vs the eleventh is systematic or a
single-seed effect. This module spreads the twelfth
increment over seeds 152, 153, 154 on the same
chained path Round 175 used (fresh x^4 scaled x4
before its first bootstrap, scaled back, then chained
second, third, fourth, fifth, sixth, seventh, eighth,
ninth, tenth, eleventh and twelfth bootstraps, same
DELTA 2**26, same q_in, same EvalMod [-16, 16] /
degree-141, modulus 2**4420, 553 limbs). Seed 151 is
Round 175's staged record, cited as constants.

Results, twelfth-bootstrap x^4 totals (twelfth
increment in brackets, ratio of twelfth to eleventh
increment after):

- seed 151: 0.00582722 (+0.00029816, ratio 0.64).
- seed 152: 0.00671678 (+0.00045454, ratio 1.04).
- seed 153: 0.00493854 (+0.00044773, ratio 1.12).
- seed 154: 0.00515072 (+0.00036773, ratio 0.93).

The twelfth increment spans +0.00029816 to
+0.00045454 (1.52x, mean +0.00039204) and the
twelfth totals 0.00493854 to 0.00671678 (mean
0.00565831). The twelfth-to-eleventh ratios span 0.64
to 1.12 (mean 0.93), and the ratio of the means is
0.93 (mean twelfth +0.00039204 vs mean eleventh
+0.00042382), down 7.5 percent. The fall holds on
2 of 4 seeds: seed 151 fell 35.5 percent (ratio
0.64) and seed 154 fell 7.1 percent (ratio 0.93),
while seed 152 ROSE 3.9 percent (ratio 1.04) and
seed 153 ROSE 12.0 percent (ratio 1.12). The fresh
seeds split 2 rises and 1 fall, so seed 151's fall
was not the typical one. The twelfth increment's
second consecutive fall after the eleventh's fall
does NOT survive as a general claim: it is a
single-seed effect in EITHER direction, and the
honest reading is that no direction is settled,
though the multi-seed mean points down 7.5 percent.
The settled twelfth mean (+0.00039204) sits below
the settled eleventh mean (+0.00042382) but above
the settled tenth mean (+0.00037236), and the
twelfth spread (1.52x) is wider than the eleventh's
1.17x but far narrower than the tenth's 2.85x and
the ninth's 2.32x.

All four twelfth totals meet the 0.01 usable bar
(worst 0.00671678, margin 0.00328322) and the
relative bar on x^4 and on x^8 (worst x^8
0.00085154, 43.6 percent of its relative bar), so
a thirteenth bootstrap remains viable, but it must
be budgeted against the settled twelfth increment
(mean +0.00039204, high end +0.00045454), not
against seed 151's +0.00029816 alone, and the
worst twelfth total (seed 152, 0.00671678) is
driven by its high eleventh total, not by a big
twelfth increment: seed 152's twelfth increment
(+0.00045454) is the largest in the set, yet its
twelfth total is high because it carried 0.00626223
into the bootstrap, 93.2 percent of its total. At
the settled twelfth pace about 8.4 more refreshes
reach the 0.01 usable bar from the worst total.

Staged numbers. One bootstrap takes ~40-125 s at
these moduli, so the 39 bootstraps below took
3289.0 s live in a single uninterrupted launch,
over the ~5 minute demo cap. The numbers are
therefore precomputed once by the staged script
``run_staged.py`` (Round 176 workspace,
ckks_twelfth_multiseed/), whose output
``ckks_twelfth_bootstrap_multiseed_staged.json``
also ships with this module, and
``ckks_twelfth_bootstrap_multiseed_demo()`` loads
that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes,
the arcsin safety check), recomputes every
verdict, the spread and the reproduction gates
live from the staged errors, and returns in
seconds. The staged file records its seed,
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
numbers exactly (drift 0.0), and the eleventh
reproduces Round 175's eleventh-multiseed numbers
exactly (drift 0.0) - the fail-fast gates that say
the machinery did not drift before the twelfth
bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the
twelfth increment moves 1.52x across seeds and
the eleventh 1.17x, so any single-seed rise or fall
inside those bands is seed luck until replicated.
Pure-float arithmetic; the demo itself runs in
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
# staged driver (Round 176 workspace,
# ckks_twelfth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_twelfth_bootstrap_multiseed_staged.json")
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
TWELFTH_KEYS = (
    "twelfth_seed152",
    "twelfth_seed153",
    "twelfth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 39


def ckks_twelfth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 176 workspace, "
            "ckks_twelfth_multiseed/) - one bootstrap takes "
            "~40-145 s at these moduli, so the 39 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("twelfth_multiseed", {}).keys())
            != sorted(TWELFTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 39 bootstraps, twelfth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("twelfth_multiseed", {}).keys())))
    for key in TWELFTH_KEYS:
        rec = staged["twelfth_multiseed"][key]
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
                or "twelfth_bootstrap" not in rec):
            raise RuntimeError(
                "staged twelfth multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth / fifth / sixth / "
                "seventh / eighth / ninth / tenth / eleventh / "
                "twelfth bootstrap); "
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

    twelfth_ms = staged["twelfth_multiseed"]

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
    # exactly (same seed, same config, same RNG order
    # through the eleventh bootstrap). The comparison
    # uses an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is
    # what failed Round 164's CI on 3.10/3.11 while
    # passing on 3.12. Any drift above the tolerance
    # is machinery drift, and the demo refuses to
    # report the twelfth-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = twelfth_ms["twelfth_seed%d" % seed]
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
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round175_twelfth_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "twelfth_x4_error", -1.0)
            - ROUND175_TWELFTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "twelfth_increment", -1.0)
            - ROUND175_TWELFTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "eleventh_x4_error", -1.0)
            - ROUND174_ELEVENTH_SEED151_X4) <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "twelfth multiseed second, third, fourth, "
            "fifth, sixth, seventh, eighth, ninth, tenth "
            "or eleventh bootstraps drifted from the "
            "Round 166 / Round 167 / Round 168 / Round "
            "169 / Round 170 / Round 171 / Round 172 / "
            "Round 173 / Round 174 / Round 175 records "
            "by more than "
            "%g, or the staged seed-151 reference does "
            "not match: %r; the machinery changed, do "
            "not trust the twelfth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Twelfth-increment spread, seeds 151-154.
    # Seed 151 is Round 175's staged record; seeds
    # 152-154 were measured in this round.
    twelfth_attempts = {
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
        },
    }
    for seed in (152, 153, 154):
        rec = twelfth_ms["twelfth_seed%d" % seed]
        twelfth_attempts[seed] = {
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
        }
    for seed in SEEDS:
        att = twelfth_attempts[seed]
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
    twelfth_incrs = [twelfth_attempts[s]["twelfth_bootstrap_added_error"]
                   for s in SEEDS]
    twelfth_totals = [twelfth_attempts[s]["x4_error_after_twelfth_bootstrap"]
                    for s in SEEDS]
    twelfth_totals8 = [twelfth_attempts[s]["x8_error_after_twelfth_bootstrap"]
                     for s in SEEDS]
    twelfth_ratios = [twelfth_attempts[s][
        "twelfth_increment_ratio_vs_eleventh_increment"]
        for s in SEEDS]
    eleventh_incrs = [twelfth_attempts[s]["eleventh_bootstrap_added_error"]
                   for s in SEEDS]
    eleventh_totals = [twelfth_attempts[s]["x4_error_after_eleventh_bootstrap"]
                    for s in SEEDS]
    tenth_incrs = [twelfth_attempts[s]["tenth_bootstrap_added_error"]
                   for s in SEEDS]
    tenth_totals = [twelfth_attempts[s]["x4_error_after_tenth_bootstrap"]
                    for s in SEEDS]
    ninth_incrs = [twelfth_attempts[s]["ninth_bootstrap_added_error"]
                   for s in SEEDS]
    ninth_totals = [twelfth_attempts[s]["x4_error_after_ninth_bootstrap"]
                    for s in SEEDS]
    eighth_incrs = [twelfth_attempts[s]["eighth_bootstrap_added_error"]
                   for s in SEEDS]
    seventh_incrs = [twelfth_attempts[s]["seventh_bootstrap_added_error"]
                   for s in SEEDS]
    sixth_incrs = [twelfth_attempts[s]["sixth_bootstrap_added_error"]
                   for s in SEEDS]
    fifth_incrs = [twelfth_attempts[s]["fifth_bootstrap_added_error"]
                    for s in SEEDS]
    fourth_incrs = [twelfth_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    third_incrs = [twelfth_attempts[s]["third_bootstrap_added_error"]
                    for s in SEEDS]
    second_incrs = [twelfth_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    twelfth_x8_incrs = [twelfth_attempts[s]["twelfth_x8_added_error"]
                      for s in SEEDS]
    eleventh_x8_incrs = [twelfth_attempts[s]["eleventh_x8_added_error"]
                      for s in SEEDS]
    tenth_x8_incrs = [twelfth_attempts[s]["tenth_x8_added_error"]
                      for s in SEEDS]
    ninth_x8_incrs = [twelfth_attempts[s]["ninth_x8_added_error"]
                      for s in SEEDS]
    twelfth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": twelfth_attempts,
        "twelfth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, twelfth_incrs)),
        "twelfth_bootstrap_increment_min": min(twelfth_incrs),
        "twelfth_bootstrap_increment_max": max(twelfth_incrs),
        "twelfth_bootstrap_increment_mean":
            sum(twelfth_incrs) / len(twelfth_incrs),
        "twelfth_bootstrap_increment_max_over_min":
            max(twelfth_incrs) / min(twelfth_incrs),
        "twelfth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, twelfth_totals)),
        "twelfth_bootstrap_x4_min": min(twelfth_totals),
        "twelfth_bootstrap_x4_max": max(twelfth_totals),
        "twelfth_bootstrap_x4_mean":
            sum(twelfth_totals) / len(twelfth_totals),
        "twelfth_bootstrap_x4_max_over_min":
            max(twelfth_totals) / min(twelfth_totals),
        "twelfth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, twelfth_totals8)),
        "twelfth_bootstrap_x8_min": min(twelfth_totals8),
        "twelfth_bootstrap_x8_max": max(twelfth_totals8),
        "twelfth_bootstrap_x8_mean":
            sum(twelfth_totals8) / len(twelfth_totals8),
        "twelfth_increment_ratio_vs_eleventh_by_seed": dict(
            zip(SEEDS, twelfth_ratios)),
        "twelfth_increment_ratio_vs_eleventh_min":
            min(twelfth_ratios),
        "twelfth_increment_ratio_vs_eleventh_max":
            max(twelfth_ratios),
        "twelfth_increment_ratio_vs_eleventh_mean":
            sum(twelfth_ratios) / len(twelfth_ratios),
        "twelfth_increment_mean_over_eleventh_increment_mean":
            (sum(twelfth_incrs) / len(twelfth_incrs))
            / (sum(eleventh_incrs) / len(eleventh_incrs)),
        "eleventh_bootstrap_increment_mean":
            sum(eleventh_incrs) / len(eleventh_incrs),
        "eleventh_bootstrap_increment_min": min(eleventh_incrs),
        "eleventh_bootstrap_increment_max": max(eleventh_incrs),
        "eleventh_bootstrap_increment_max_over_min":
            max(eleventh_incrs) / min(eleventh_incrs),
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
        "twelfth_increment_fell_on_seeds": sum(
            1 for r in twelfth_ratios if r < 1.0),
        "twelfth_increment_rose_on_seeds": sum(
            1 for r in twelfth_ratios if r > 1.0),
        "twelfth_increment_fell_on_every_seed": all(
            r < 1.0 for r in twelfth_ratios),
        "twelfth_x8_increment_mean":
            sum(twelfth_x8_incrs) / len(twelfth_x8_incrs),
        "twelfth_x8_increment_max": max(twelfth_x8_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in twelfth_totals),
        "worst_usable_margin": USABLE - max(twelfth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in twelfth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in twelfth_totals8),
        "worst_x8_over_relative_bar":
            max(twelfth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "seed151_twelfth_provenance": (
            "seed 151 is Round 175's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = twelfth_attempts[seed]
        verdicts["twelfth_seed%d_twelfth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_twelfth_bootstrap"],
                      X4_MAX))
        verdicts["twelfth_seed%d_twelfth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_twelfth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "twelfth_seed%d_twelfth_bootstrap_x8" % seed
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

    # ---- Spread verdict: seed 151's 35.5 percent fall
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also fall; the
    # multi-seed mean is the number a thirteenth
    # bootstrap must be budgeted against.
    fall_seeds = sum(1 for r in twelfth_ratios if r < 1.0)
    rise_seeds = sum(1 for r in twelfth_ratios if r > 1.0)
    ratio_of_means = (
        (sum(twelfth_incrs) / len(twelfth_incrs))
        / (sum(eleventh_incrs) / len(eleventh_incrs)))
    seed151_fall_pct = 100 * (1 - twelfth_ratios[0])
    if fall_seeds == len(SEEDS):
        fall_claim = (
            "seed 151's %.1f percent fall survives as a "
            "general claim: the fall holds on all 4 seeds"
            % seed151_fall_pct)
        fall_claim_short = "survives as a general claim"
        systematic_word = "systematic"
        typical_word = "indeed"
    else:
        fall_claim = (
            "seed 151's %.1f percent fall does NOT "
            "survive as a general claim: the fall holds "
            "on only %d of 4 seeds"
            % (seed151_fall_pct, fall_seeds))
        fall_claim_short = "does NOT survive as a general claim"
        systematic_word = "a single-seed effect"
        typical_word = "not"
    if fall_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the fall IS "
            "systematic: all four seeds fall, and the "
            "twelfth increment sits below the eleventh on "
            "the multi-seed mean as well as on every seed.")
    elif rise_seeds == len(SEEDS):
        honest_reading = (
            "the honest reading is that the fall does NOT "
            "hold at all: all four seeds rise, so seed "
            "151's fall was a single-seed effect in the "
            "other direction, and the second consecutive "
            "fall is not a systematic turn either.")
    else:
        honest_reading = (
            "the honest reading is that no direction is "
            "settled: the twelfth increment is a "
            "single-seed effect in EITHER direction, and "
            "the second consecutive fall is not a "
            "systematic turn.")
    if 0 < fall_seeds < len(SEEDS):
        direction_word = "no"
    elif fall_seeds == len(SEEDS):
        direction_word = "the fall"
    else:
        direction_word = "the rise"
    worst_twelfth_seed = SEEDS[twelfth_totals.index(
        max(twelfth_totals))]
    biggest_fall_seed = SEEDS[twelfth_ratios.index(
        min(twelfth_ratios))]
    spread_verdict = {
        "seed151_twelfth_increment":
            ROUND175_TWELFTH_SEED151_INCREMENT,
        "seed151_twelfth_increment_ratio_vs_eleventh":
            twelfth_ratios[0],
        "fresh_seed_twelfth_increments": twelfth_incrs[1:],
        "fresh_seed_twelfth_ratios_vs_eleventh":
            twelfth_ratios[1:],
        "twelfth_increment_fell_on_fresh_seeds": sum(
            1 for r in twelfth_ratios[1:] if r < 1.0),
        "twelfth_increment_rose_on_fresh_seeds": sum(
            1 for r in twelfth_ratios[1:] if r > 1.0),
        "verdict": (
            "%s - the multi-seed twelfth increment spans "
            "+%.4g to +%.4g (%.2fx, mean +%.4g) and the "
            "twelfth-to-eleventh ratios span %.2f to %.2f "
            "(mean %.2f), and the fall holds on %d of 4 "
            "seeds - seed 151 %s %.1f percent (ratio "
            "%.2f), seed 152 %s %.1f percent (ratio %.2f), "
            "seed 153 %s %.1f percent (ratio %.2f), and "
            "seed 154 %s %.1f percent (ratio %.2f). The "
            "ratio of the means is %.2f (mean twelfth "
            "+%.4g vs mean eleventh +%.4g), so the twelfth "
            "increment is %s %.1f percent on the "
            "multi-seed mean, inside a %.2fx spread. "
            "Seed 151's fall was %s the typical one: "
            "the fresh seeds split %d rises and %d falls. "
            "%s All four twelfth totals meet the 0.01 usable "
            "bar (worst %.4g, margin %.4g) and the "
            "relative bar on x^4 and x^8, so a thirteenth "
            "bootstrap remains viable, budgeted on the "
            "settled twelfth mean"
            % (fall_claim,
               min(twelfth_incrs), max(twelfth_incrs),
               max(twelfth_incrs) / min(twelfth_incrs),
               sum(twelfth_incrs) / len(twelfth_incrs),
               min(twelfth_ratios), max(twelfth_ratios),
               sum(twelfth_ratios) / len(twelfth_ratios),
               fall_seeds,
               "rose" if twelfth_ratios[0] > 1.0 else "fell",
               100 * abs(twelfth_ratios[0] - 1),
               twelfth_ratios[0],
               "rose" if twelfth_ratios[1] > 1.0 else "fell",
               100 * abs(twelfth_ratios[1] - 1),
               twelfth_ratios[1],
               "rose" if twelfth_ratios[2] > 1.0 else "fell",
               100 * abs(twelfth_ratios[2] - 1),
               twelfth_ratios[2],
               "rose" if twelfth_ratios[3] > 1.0 else "fell",
               100 * abs(twelfth_ratios[3] - 1),
               twelfth_ratios[3],
               ratio_of_means,
               sum(twelfth_incrs) / len(twelfth_incrs),
               sum(eleventh_incrs) / len(eleventh_incrs),
               "UP" if ratio_of_means >= 1.0 else "DOWN",
               100 * abs(ratio_of_means - 1),
               max(twelfth_incrs) / min(twelfth_incrs),
               typical_word,
               sum(1 for r in twelfth_ratios[1:] if r > 1.0),
               sum(1 for r in twelfth_ratios[1:] if r < 1.0),
               honest_reading,
               max(twelfth_totals),
               USABLE - max(twelfth_totals))),
    }
    next_lever = {
        "lever": (
            "a thirteenth-bootstrap probe, budgeted on the "
            "settled twelfth increment"),
        "why": (
            "the spread settles the twelfth increment at "
            "mean +%.4g (range +%.4g to +%.4g) with %s "
            "direction settled vs the eleventh (ratio of "
            "means %.2f, fall on %d of 4 seeds, rise on "
            "%d of 4) - so the next probe is a thirteenth "
            "bootstrap starting from the twelfth output "
            "(worst total %.4g), with its increment "
            "expected near the settled twelfth mean rather "
            "than near seed 151's +%.4g, and a thirteenth "
            "total near %.4g to %.4g, still below the "
            "0.01 bar"
            % (sum(twelfth_incrs) / len(twelfth_incrs),
               min(twelfth_incrs), max(twelfth_incrs),
               direction_word,
               ratio_of_means,
               fall_seeds, rise_seeds,
               max(twelfth_totals),
               ROUND175_TWELFTH_SEED151_INCREMENT,
               max(twelfth_totals)
               + sum(twelfth_incrs) / len(twelfth_incrs),
               max(twelfth_totals) + max(twelfth_incrs))),
        "checks_that_must_hold": [
            "the thirteenth bootstrap starts from the twelfth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the thirteenth bootstrap is run on at least two "
            "seeds, since the twelfth increment spans "
            "%.2fx across seeds and one seed cannot "
            "settle it - seed %d (worst twelfth total) "
            "and seed %d (largest twelfth-to-eleventh fall) "
            "are the informative pair"
            % (max(twelfth_incrs) / min(twelfth_incrs),
               worst_twelfth_seed, biggest_fall_seed),
            "the thirteenth increment is compared against the "
            "settled twelfth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(twelfth_incrs) / len(twelfth_incrs),
               ROUND175_TWELFTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst twelfth total is already %.4g on "
            "seed %d, of which %.1f percent is carried "
            "error from the eleventh total, so the "
            "thirteenth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(twelfth_totals),
               worst_twelfth_seed,
               100 * twelfth_attempts[worst_twelfth_seed][
                   "carried_error_share_of_twelfth_total"],
               max(twelfth_totals8),
               100 * max(twelfth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(twelfth_x8_incrs) / len(twelfth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the twelfth increment, "
        "seeds 151-154 at DELTA 2**26: the twelfth "
        "increment spans +%.4g to +%.4g (%.2fx, mean "
        "+%.4g) and the twelfth totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the eleventh) %s %.1f percent, seed 152 %s %.1f "
        "percent (ratio %.2f), seed 153 %s %.1f "
        "percent (ratio %.2f), and seed 154 %s %.1f "
        "percent (ratio %.2f), so the 35.5 percent fall "
        "%s: the ratio of the means is %.2f, %s %.1f "
        "percent, the twelfth increment %s on the "
        "multi-seed mean inside a wide spread, and the "
        "second consecutive fall is %s. All four "
        "twelfth totals meet the 0.01 usable bar (worst "
        "%.4g, margin %.4g) and the relative bar on x^4 "
        "and x^8. The reproduction gates held exactly: "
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
        "and every eleventh reproduced Round 175's "
        "eleventh-multiseed numbers "
        "with drift 0.0, within the %g tolerance. Next "
        "lever: %s."
        % (min(twelfth_incrs), max(twelfth_incrs),
           max(twelfth_incrs) / min(twelfth_incrs),
           sum(twelfth_incrs) / len(twelfth_incrs),
           min(twelfth_totals), max(twelfth_totals),
           sum(twelfth_totals) / len(twelfth_totals),
           ROUND175_TWELFTH_SEED151_INCREMENT,
           twelfth_ratios[0],
           "rose" if twelfth_ratios[0] > 1.0 else "fell",
           100 * abs(twelfth_ratios[0] - 1),
           "rose" if twelfth_ratios[1] > 1.0 else "fell",
           100 * abs(twelfth_ratios[1] - 1),
           twelfth_ratios[1],
           "rose" if twelfth_ratios[2] > 1.0 else "fell",
           100 * abs(twelfth_ratios[2] - 1),
           twelfth_ratios[2],
           "rose" if twelfth_ratios[3] > 1.0 else "fell",
           100 * abs(twelfth_ratios[3] - 1),
           twelfth_ratios[3],
           fall_claim_short,
           ratio_of_means,
           "up" if ratio_of_means >= 1.0 else "down",
           100 * abs(ratio_of_means - 1),
           "rose" if ratio_of_means >= 1.0 else "fell",
           systematic_word,
           max(twelfth_totals), USABLE - max(twelfth_totals),
           FLOAT_TOLERANCE,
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
            twelfth_ms["twelfth_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            twelfth_ms["twelfth_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            twelfth_ms["twelfth_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            twelfth_ms["twelfth_seed152"]["config"][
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
        "twelfth_multiseed": twelfth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_round167_round168_round169_round170_round171_round172_round173_round174_and_round175":
            reproduction,
        "reproduction_all_within_tolerance": reproduction_all,
        "seed151_reference_matches_staged": seed151_reference_matches,
        "spread_verdict": spread_verdict,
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
    }


def demo() -> dict:
    """Fast demo: load the staged JSON and recompute the
    verdicts. Kept short so the module also runs as a
    script."""
    return ckks_twelfth_bootstrap_multiseed_demo()


if __name__ == "__main__":
    result = demo()
    print(result["conclusion"])
    print("demo seconds: %s" % result["total_seconds"])
