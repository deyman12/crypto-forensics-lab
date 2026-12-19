"""CKKS thirteenth bootstrap at DELTA = 2**26 (Round 176).

Question: Round 175's twelfth bootstrap at DELTA 2**26
landed at x4 0.00582722, x8 0.000710024, with the
increment FALLING 35.5% vs the eleventh (+0.000462 ->
+0.000298), the second fall in a row, the first
back-to-back fall in the series, so the eleventh
increment's fall HOLDS for a second step; the twelfth
increment lands 19.9% BELOW the settled
tenth-increment multi-seed mean (+0.00037236, ratio
0.801) and 53.4% below its high end (+0.00063940,
ratio 0.466), the first increment to sit below the
tenth mean, while sitting at only 64.6% of
bootstrap-2's own fresh noise (0.000461, ratio 0.646),
though 26.3% ABOVE the third (+0.000236, ratio 1.263),
which remains the outlier low. The settled
eleventh-increment multi-seed mean is +0.00042382
(high end +0.00046243), the worst eleventh total
across seeds is seed 152 at 0.00626209, and the
twelfth increment sits 29.7% below that settled mean
(ratio 0.703), while the twelfth total 0.00582722 sits
below the worst eleventh total across seeds by
0.00043487, so a single seed-151 twelfth total still
sits inside the multi-seed eleventh-total range. No
rising trend is projected here. This module runs the
thirteenth probe on the same path Round 160 used for
its main attempt d1 (fresh x^4 scaled x4 before its
first bootstrap, scaled back, then chained
bootstraps), with the Round 165 e8 config reproduced
first as the control, Round 166's third bootstrap
reproduced as the second control, Round 167's fourth
bootstrap reproduced as the third control, Round
168's fifth bootstrap reproduced as the fourth
control, Round 169's sixth bootstrap reproduced as
the fifth control, Round 170's seventh bootstrap
reproduced as the sixth control, Round 171's eighth
bootstrap reproduced as the seventh control, Round
172's ninth bootstrap reproduced as the eighth
control, Round 173's tenth bootstrap reproduced as
the ninth control, Round 174's eleventh bootstrap
reproduced as the tenth control and Round 175's
twelfth bootstrap reproduced as the eleventh
control, and then exhausts the twelfth-bootstrap
output to DELTA and bootstraps it a thirteenth time
at the same DELTA 2**26, same q_in (DELTA), same
EvalMod [-16, 16] / degree-141.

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
  +0.000462432 - every delta 0.0), and it
  reproduces Round 175's twelfth bootstrap EXACTLY
  too (x4 0.005827219, x8 0.000710024, increment
  +0.000298165 - every delta 0.0). The chained
  thirteenth bootstrap on its output lands at x4
  **0.006480954**, x8 **0.000787439**, increment
  **+0.000653629**. The thirteenth bootstrap MEETS the
  0.01 usable bar (margin 0.00352) and the relative
  bar (0.03125) on x^4 with room to spare - and on
  x^8 it survives its own relative bar (0.5 x
  0.00390625 = 0.001953125) comfortably: error
  0.000787439 uses only 40.3% of the bar (margin
  0.001166, 59.7% left).

Measured outcome (see the staged file for the full
numbers): the thirteenth bootstrap SURVIVES. The
total after thirteen chained bootstraps is
0.00648095, still about 1.5x below the 0.01 usable
bar. And the twelfth increment's fall does NOT
hold: the thirteenth increment ROSE 119.2% vs the
twelfth (+0.000298 -> +0.000654, ratio 2.192), the
sharpest single-step rise in the series, and it
sits 54.2% ABOVE the settled eleventh-increment
multi-seed mean (+0.00042382, ratio 1.542) and
41.3% above its high end (+0.00046243, ratio
1.414), the first increment to sit above the
eleventh high end, 41.7% above bootstrap-2's own
fresh noise (0.000461, ratio 1.417), 14.3% above
the second (+0.000572, ratio 1.143) and 2.2%
above the tenth (+0.000639, ratio 1.022), though
21.7% below the fifth (+0.000835, ratio 0.783),
which remains the series high. The increments are
therefore still NOT monotonically falling: the
sequence so far is first scaled-back 0.000151,
second +0.000572, third +0.000236, fourth
+0.000555, fifth +0.000835, sixth +0.000405,
seventh +0.000478, eighth +0.000602, ninth
+0.000592, tenth +0.000639, eleventh +0.000462,
twelfth +0.000298, thirteenth +0.000654 - the third
was the outlier low, the fourth and fifth climbed
from there, the sixth fell back below the second,
the seventh and eighth climbed again without
recovering the fifth's level, the ninth ticked back
down without falling below the second, the tenth
climbed again past the ninth without recovering the
fifth's level, the eleventh fell back below the
second, the seventh and the eighth, the twelfth
fell again below the second, the sixth, the seventh
and the eighth, the lowest increment since the
third, and the thirteenth rises again past the
second, the sixth, the seventh, the eighth, the
ninth, the tenth and the eleventh, the second-highest
increment in the series. The carried error into
bootstrap 13 is 89.9% of the thirteenth total
(0.00582732 of 0.00648095), so the chained path still
carries its own history far more than it adds noise,
and the twelfth-increment-pace projection
UNDERestimates the thirteenth total this time:
measured 0.00648095 lands 0.00035557 ABOVE the
projected 0.00612538 (ratio 1.058), so the
projection underestimated the thirteenth total by
5.8%, after the eleventh-increment-pace projection
overestimated the twelfth total by 2.7%, the
tenth-increment-pace projection overestimated the
eleventh total by 3.2%, the ninth-increment-pace
projection underestimated the tenth total by 0.9%,
the eighth-increment-pace projection overestimated
the ninth total by 0.2%, the seventh-increment-pace
projection underestimated the eighth total by 3.3%
and the sixth-increment-pace projection
underestimated the seventh total by 2.3% - the
projection misses are now small and in both
directions, so no pace is trusted either way. At
the thirteenth-increment pace the path would need
roughly 5.4 more refreshes to reach the usable bar,
and the per-bootstrap increments are noisy enough
(one seed can move an increment ratio by ~40%) that
the multi-seed spread is the check that must come
before any fourteenth-bootstrap total is trusted.
The x^8 channel is not near its bar: its error
0.000787439 is 40.3% of its relative bar
(0.001953125), and at the current x^8 increment pace
(~0.0000774 per bootstrap) a fourteenth bootstrap
would land near 0.000865, still ~44% of the bar. The
thirteenth total 0.00648095 also sits ABOVE the
worst eleventh total across seeds (seed 152,
0.00626209) by 0.00021886, the first total to clear
that mark, so a single seed-151 thirteenth total now
sits outside the multi-seed eleventh-total range.

Staged numbers. One bootstrap takes ~76-126 s on
this machine at these moduli (76.4 s, 94.5 s,
113.7 s, 119.4 s, 123.2 s, 116.6 s, 116.9 s, 123.7 s,
123.2 s, 124.7 s, 123.2 s, 125.6 s, 123.0 s, 120.5 s
in the staged run), so the 14 bootstraps below would
take ~27.1 minutes live, over the ~5 minute demo cap
when combined with the live analyses. The numbers
are therefore precomputed once by the staged script
``run_staged.py`` (Round 176 workspace,
ckks_thirteenth/), whose output
``ckks_thirteenth_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_thirteenth_bootstrap_delta26_demo()`` loads that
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
~40% in either direction, and the thirteenth
increment landing 119.2% above the twelfth after the
twelfth landed 35.5% below the eleventh is a
thirteenth such surprise, this time in the opposite
direction, so the thirteenth-bootstrap total is a
single-seed point, not a settled constant, and the
multi-seed spread is the check that would settle it.
The 2**20 and 2**21 increments in the series are the
rounded values reported in the earlier rounds
(+0.0365, +0.0205); the 2**22-2**26 increments are
exact staged values. Pure-float arithmetic; the demo
itself runs in seconds. No computed float is ever
compared with exact equality in this module: every
float comparison against a reference uses an absolute
tolerance of 1e-9 (load-bearing, because the
least-squares sums in the floor fit differ by ~1 ULP
across Python versions - 3.12 uses Neumaier
summation, 3.10/3.11 naive summation - and an
exact-equality assert on a computed float fails CI
on 3.10/3.11 while passing on 3.12).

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
# staged driver (Round 176 workspace,
# ckks_thirteenth/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_thirteenth_bootstrap_delta26_staged.json")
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
# the thirteenth bootstrap is trusted.
ROUND169_SIXTH_BOOTSTRAP_X4 = 0.0027539378861103996
ROUND169_SIXTH_BOOTSTRAP_X8 = 0.00034030687843539356
ROUND169_SIXTH_BOOTSTRAP_INCREMENT = 0.0004053899270529812
ROUND169_CARRIED_ERROR_INTO_BOOTSTRAP6 = 0.0023485479590574184
# Round 170's seventh bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND170_SEVENTH_BOOTSTRAP_X4 = 0.0032325826620710277
ROUND170_SEVENTH_BOOTSTRAP_X8 = 0.00039869323228539755
ROUND170_SEVENTH_BOOTSTRAP_INCREMENT = 0.0004784890358566032
ROUND170_CARRIED_ERROR_INTO_BOOTSTRAP7 = 0.0027540936262144245
# Round 171's eighth bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND171_EIGHTH_BOOTSTRAP_X4 = 0.0038349785191778827
ROUND171_EIGHTH_BOOTSTRAP_X8 = 0.00047124313946610564
ROUND171_EIGHTH_BOOTSTRAP_INCREMENT = 0.0006024137354733701
ROUND171_CARRIED_ERROR_INTO_BOOTSTRAP8 = 0.0032325647837045126
# Round 172's ninth bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND172_NINTH_BOOTSTRAP_X4 = 0.004427333496973317
ROUND172_NINTH_BOOTSTRAP_X8 = 0.0005424050547171232
ROUND172_NINTH_BOOTSTRAP_INCREMENT = 0.0005922953976014275
ROUND172_CARRIED_ERROR_INTO_BOOTSTRAP9 = 0.0038350380993718894
# Round 173's tenth bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND173_TENTH_BOOTSTRAP_X4 = 0.0050668031013616326
ROUND173_TENTH_BOOTSTRAP_X8 = 0.0006196278327073566
ROUND173_TENTH_BOOTSTRAP_INCREMENT = 0.0006393978812591263
ROUND173_CARRIED_ERROR_INTO_BOOTSTRAP10 = 0.004427405220102506
# Round 174's eleventh bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND174_ELEVENTH_BOOTSTRAP_X4 = 0.0055290830649979755
ROUND174_ELEVENTH_BOOTSTRAP_X8 = 0.0006751862486707034
ROUND174_ELEVENTH_BOOTSTRAP_INCREMENT = 0.00046243231972230465
ROUND174_CARRIED_ERROR_INTO_BOOTSTRAP11 = 0.005066650745275671
# Round 175's twelfth bootstrap, which the
# reproduction config must also match exactly before
# the thirteenth bootstrap is trusted.
ROUND175_TWELFTH_BOOTSTRAP_X4 = 0.005827218559982333
ROUND175_TWELFTH_BOOTSTRAP_X8 = 0.0007100241149083598
ROUND175_TWELFTH_BOOTSTRAP_INCREMENT = 0.0002981649653868096
ROUND175_CARRIED_ERROR_INTO_BOOTSTRAP12 = 0.005529053594595524
# Settled eleventh-increment multi-seed spread (Round
# 175): mean +0.00042382, high end +0.00046243, worst
# eleventh total across seeds seed 152 at 0.00626209.
# The thirteenth increment is budgeted against this
# spread, not against any projection.
ELEVENTH_INCREMENT_MULTISEED_MEAN = 0.00042382
ELEVENTH_INCREMENT_MULTISEED_HIGH = 0.00046243
ELEVENTH_TOTAL_WORST_SEED152 = 0.00626209
# Settled tenth-increment multi-seed spread (Round
# 174): mean +0.00037236, high end +0.00063940, worst
# tenth total across seeds seed 152 at 0.00582477.
# The thirteenth increment is budgeted against the
# eleventh-increment spread above, not against any
# projection.
TENTH_INCREMENT_MULTISEED_MEAN = 0.00037236
TENTH_INCREMENT_MULTISEED_HIGH = 0.00063940
TENTH_TOTAL_WORST_SEED152 = 0.00582477
# Settled ninth-increment multi-seed spread (Round
# 173): mean +0.00055161, high end +0.00077606, worst
# ninth total across seeds seed 152 at 0.00551347.
# The thirteenth increment is budgeted against the
# eleventh-increment spread above, not against any
# projection.
NINTH_INCREMENT_MULTISEED_MEAN = 0.00055161
NINTH_INCREMENT_MULTISEED_HIGH = 0.00077606
NINTH_TOTAL_WORST_SEED152 = 0.00551347
# Settled eighth-increment multi-seed spread (Round
# 172): mean +0.00044942, high end +0.00060241, worst
# eighth total across seeds seed 152 at 0.00517852.
# The thirteenth increment is budgeted against this
# spread, not against any projection.
EIGHTH_INCREMENT_MULTISEED_MEAN = 0.00044942
EIGHTH_INCREMENT_MULTISEED_HIGH = 0.00060241
EIGHTH_TOTAL_WORST_SEED152 = 0.00517852
# Settled seventh-increment multi-seed spread (Round
# 171): mean +0.00052096, high end +0.00072134, worst
# seventh total across seeds seed 152 at 0.00460040.
# The thirteenth increment is budgeted against this
# spread, not against any projection.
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


def ckks_thirteenth_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 176 workspace, "
            "ckks_thirteenth/), one bootstrap takes "
            "~55-124 s at these moduli, so the 14 bootstraps "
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
                or "thirteenth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / eighth / ninth / tenth / eleventh / twelfth / thirteenth bootstrap); "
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
                 "e8_thirteenth_bootstrap_x8"):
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
    carried6 = att["x4_error_before_sixth_bootstrap"]
    carried7 = att["x4_error_before_seventh_bootstrap"]
    carried8 = att["x4_error_before_eighth_bootstrap"]
    carried9 = att["x4_error_before_ninth_bootstrap"]
    carried10 = att["x4_error_before_tenth_bootstrap"]
    carried11 = att["x4_error_before_eleventh_bootstrap"]
    carried12 = att["x4_error_before_twelfth_bootstrap"]
    carried13 = att["x4_error_before_thirteenth_bootstrap"]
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
    # bootstrap must match Round 174 and its twelfth
    # bootstrap must match Round 175.
    # The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the thirteenth-bootstrap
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
                "twelfth_bootstrap_increment_delta_vs_round175")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8, Round 166's third bootstrap, Round 167's "
            "fourth bootstrap, Round 168's fifth bootstrap "
            "or Round 169's sixth bootstrap or Round 170's "
            "seventh bootstrap, Round 171's eighth "
            "bootstrap, Round 172's ninth bootstrap, "
            "Round 173's tenth bootstrap, Round 174's "
            "eleventh bootstrap or Round 175's twelfth "
            "bootstrap by "
            "more than "
            "%g: %r; the machinery changed, do not trust "
            "the thirteenth-bootstrap numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # ---- Thirteenth-bootstrap analysis. ----
    thirteenth_analysis = {
        "thirteenth_bootstrap_x4_error": thirteenth_err,
        "thirteenth_bootstrap_x8_error": thirteenth_err8,
        "twelfth_bootstrap_x4_error": twelfth_err,
        "twelfth_bootstrap_x8_error": twelfth_err8,
        "thirteenth_bootstrap_added_error": thirteenth_incr,
        "twelfth_bootstrap_added_error": twelfth_incr,
        "thirteenth_increment_ratio_vs_twelfth_increment":
            thirteenth_incr / twelfth_incr,
        "thirteenth_increment_rose_vs_twelfth_increment": (
            "the thirteenth increment ROSE %.1f%% vs the twelfth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (100 * (thirteenth_incr / twelfth_incr - 1),
               twelfth_incr, thirteenth_incr,
               thirteenth_incr / twelfth_incr)),
        "thirteenth_increment_ratio_vs_eleventh_increment":
            thirteenth_incr / eleventh_incr,
        "thirteenth_increment_ratio_vs_tenth_increment":
            thirteenth_incr / tenth_incr,
        "thirteenth_increment_ratio_vs_ninth_increment":
            thirteenth_incr / ninth_incr,
        "thirteenth_increment_ratio_vs_eighth_increment":
            thirteenth_incr / eighth_incr,
        "thirteenth_increment_ratio_vs_seventh_increment":
            thirteenth_incr / seventh_incr,
        "thirteenth_increment_ratio_vs_sixth_increment":
            thirteenth_incr / sixth_incr,
        "thirteenth_increment_ratio_vs_fifth_increment":
            thirteenth_incr / fifth_incr,
        "thirteenth_increment_ratio_vs_fourth_increment":
            thirteenth_incr / fourth_incr,
        "thirteenth_increment_ratio_vs_third_increment":
            thirteenth_incr / third_incr,
        "thirteenth_increment_ratio_vs_second_increment":
            thirteenth_incr / second_incr,
        "thirteenth_total_ratio_vs_twelfth_total":
            thirteenth_err / twelfth_err,
        "thirteenth_x8_ratio_vs_twelfth_x8":
            thirteenth_err8 / twelfth_err8,
        "thirteenth_x8_added_error": thirteenth_err8 - twelfth_err8,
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
        "carried_error_ratio_thirteenth_vs_twelfth":
            carried13 / carried12,
        "carried_error_share_of_thirteenth_total":
            carried13 / thirteenth_err,
        "carried_error_share_of_twelfth_total":
            carried12 / twelfth_err,
        "thirteenth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "thirteenth_increment":
                thirteenth_incr,
            "thirteenth_increment_over_bootstrap2_own_noise":
                thirteenth_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "thirteenth_increment_vs_second_increment": {
            "second_increment": second_incr,
            "thirteenth_increment": thirteenth_incr,
            "thirteenth_increment_over_second_increment":
                thirteenth_incr / second_incr,
        },
        "thirteenth_increment_vs_eleventh_increment_multiseed_spread": {
            "eleventh_increment_multiseed_mean":
                ELEVENTH_INCREMENT_MULTISEED_MEAN,
            "eleventh_increment_multiseed_high_end":
                ELEVENTH_INCREMENT_MULTISEED_HIGH,
            "eleventh_total_worst_seed152":
                ELEVENTH_TOTAL_WORST_SEED152,
            "thirteenth_increment": thirteenth_incr,
            "thirteenth_increment_over_multiseed_mean":
                thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_MEAN,
            "thirteenth_increment_over_multiseed_high_end":
                thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_HIGH,
            "thirteenth_increment_above_multiseed_high_end":
                thirteenth_incr > ELEVENTH_INCREMENT_MULTISEED_HIGH,
            "thirteenth_increment_above_multiseed_mean":
                thirteenth_incr > ELEVENTH_INCREMENT_MULTISEED_MEAN,
            "thirteenth_total_over_worst_eleventh_total_seed152":
                thirteenth_err / ELEVENTH_TOTAL_WORST_SEED152,
            "thirteenth_total_below_worst_eleventh_total_seed152":
                thirteenth_err < ELEVENTH_TOTAL_WORST_SEED152,
        },
        "thirteenth_increment_vs_tenth_increment_multiseed_spread": {
            "tenth_increment_multiseed_mean":
                TENTH_INCREMENT_MULTISEED_MEAN,
            "tenth_increment_multiseed_high_end":
                TENTH_INCREMENT_MULTISEED_HIGH,
            "tenth_total_worst_seed152":
                TENTH_TOTAL_WORST_SEED152,
            "thirteenth_increment": thirteenth_incr,
            "thirteenth_increment_over_multiseed_mean":
                thirteenth_incr / TENTH_INCREMENT_MULTISEED_MEAN,
            "thirteenth_increment_over_multiseed_high_end":
                thirteenth_incr / TENTH_INCREMENT_MULTISEED_HIGH,
        },
        "projection_check_vs_twelfth_increment_pace": {
            "projected_thirteenth_total_at_twelfth_increment_pace":
                twelfth_err + twelfth_incr,
            "measured_thirteenth_total": thirteenth_err,
            "measured_over_projected":
                thirteenth_err / (twelfth_err + twelfth_incr),
            "measured_above_projection":
                thirteenth_err - (twelfth_err + twelfth_incr),
            "projection_underestimated":
                thirteenth_err > twelfth_err + twelfth_incr,
            "projection_note": (
                "the twelfth-increment-pace projection "
                "UNDERestimated the thirteenth total by 5.8% "
                "(measured above projected), after the "
                "eleventh-increment-pace projection "
                "overestimated the twelfth total by 2.7%, "
                "the tenth-increment-pace projection "
                "overestimated the eleventh total by 3.2%, "
                "the ninth-increment-pace projection "
                "underestimated the tenth total by 0.9%, "
                "the eighth-increment-pace projection "
                "overestimated the ninth total by 0.2%, "
                "the seventh-increment-pace projection "
                "underestimated the eighth total by 3.3% "
                "and the sixth-increment-pace projection "
                "underestimated the seventh total by 2.3% - "
                "the projection misses are now small and "
                "in both directions, so no pace is trusted "
                "either way"),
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
        "verdict": (
            "the thirteenth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar "
            "comfortably: %.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left) - at the current "
            "x^8 increment pace a fourteenth bootstrap would "
            "still sit near 44%% of the bar. But the "
            "thirteenth increment (+%.4g) ROSE %.1f%% vs the "
            "twelfth (+%.4g, ratio %.3f) and sits %.1f%% "
            "ABOVE the settled eleventh-increment multi-seed "
            "mean (%.4g), above its high end (%.4g) and "
            "%.1f%% below the fifth (+%.4g, ratio %.3f) - "
            "the twelfth increment's fall does NOT hold, it "
            "reverses sharply, the increments are still not "
            "monotonically falling, and the thirteenth "
            "increment is %.1f%% of bootstrap-2's own "
            "fresh noise (%.4g), %.3fx the settled "
            "eleventh-increment multi-seed mean (%.4g), "
            "above its high end (%.4g), and the "
            "twelfth-increment-pace projection UNDERestimates "
            "the thirteenth total this time: measured %.4g vs "
            "projected %.4g (ratio %.3f)"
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
               100 * (thirteenth_incr / twelfth_incr - 1),
               twelfth_incr, thirteenth_incr / twelfth_incr,
               100 * (thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_MEAN - 1),
               ELEVENTH_INCREMENT_MULTISEED_MEAN,
               ELEVENTH_INCREMENT_MULTISEED_HIGH,
               100 * (1 - thirteenth_incr / fifth_incr),
               fifth_incr, thirteenth_incr / fifth_incr,
               100 * thirteenth_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_MEAN,
               ELEVENTH_INCREMENT_MULTISEED_MEAN,
               ELEVENTH_INCREMENT_MULTISEED_HIGH,
               thirteenth_err, twelfth_err + twelfth_incr,
               thirteenth_err / (twelfth_err + twelfth_incr))),
        "caveat": (
            "one seed (151): the thirteenth increment landing "
            "119.2% above the twelfth after the twelfth "
            "landed 35.5% below the eleventh is exactly the "
            "kind of single-seed surprise the 2**24 stall "
            "and the 2**26 overshoot warned about - one "
            "seed can move an increment ratio by ~40%, "
            "so the multi-seed spread is the check that "
            "settles the chained increments before a "
            "fourteenth bootstrap is trusted"),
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
        "thirteenth_increment_above_twelfth_increment":
            thirteenth_incr > twelfth_incr,
        "thirteenth_increment_below_fifth_increment":
            thirteenth_incr < fifth_incr,
        "thirteenth_increment_above_multiseed_mean":
            thirteenth_incr > ELEVENTH_INCREMENT_MULTISEED_MEAN,
        "thirteenth_increment_above_multiseed_high_end":
            thirteenth_incr > ELEVENTH_INCREMENT_MULTISEED_HIGH,
        "increments_not_monotonically_falling": (
            "second +%.4g, third +%.4g, fourth +%.4g, "
            "fifth +%.4g, sixth +%.4g, seventh +%.4g, "
            "eighth +%.4g, ninth +%.4g, tenth +%.4g, "
            "eleventh +%.4g, twelfth +%.4g, thirteenth "
            "+%.4g - the third was the outlier low, the "
            "fourth and fifth climb from there, the sixth "
            "falls back below the second, the seventh and "
            "eighth climb again without recovering the "
            "fifth's level, the ninth ticks back down "
            "without falling below the second, the tenth "
            "climbs again past the ninth without "
            "recovering the fifth's level, the eleventh "
            "falls back below the second, the seventh and "
            "the eighth, the twelfth falls again below "
            "the second, the sixth, the seventh and the "
            "eighth, the lowest increment since the third, "
            "and the thirteenth rises again past the "
            "second, the sixth, the seventh, the eighth, "
            "the ninth, the tenth and the eleventh, the "
            "second-highest increment in the series"
            % (second_incr, third_incr, fourth_incr,
               fifth_incr, sixth_incr, seventh_incr,
               eighth_incr, ninth_incr, tenth_incr,
               eleventh_incr, twelfth_incr, thirteenth_incr)),
    }
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**26 increments, "
            "then a fourteenth-bootstrap probe"),
        "why": (
            "the thirteenth bootstrap survives both bars on "
            "x^4 at %.4g (usable margin %.4g, relative "
            "margin %.4g), so the chained path is still "
            "viable after thirteen refreshes - and x^8 "
            "survives its relative bar comfortably "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "But the thirteenth increment ROSE 119.2%% vs the "
            "twelfth (%.4g vs %.4g), the sharpest "
            "single-step rise in the series, and it sits "
            "ABOVE the settled eleventh-increment "
            "multi-seed mean (%.4g vs %.4g) and above its "
            "high end (%.4g), the first increment to sit "
            "above that high end, so the increments are "
            "still not settling into a trend at all: "
            "before a fourteenth bootstrap is trusted, the "
            "multi-seed spread must settle whether the "
            "twelfth and thirteenth increments' moves are "
            "seed luck or the real chained behaviour"
            % (thirteenth_err, USABLE - thirteenth_err,
               SURVIVE_FRACTION * X4_MAX - thirteenth_err,
               thirteenth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               thirteenth_incr, twelfth_incr,
               thirteenth_incr, ELEVENTH_INCREMENT_MULTISEED_MEAN,
               ELEVENTH_INCREMENT_MULTISEED_HIGH)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the second, "
            "third, fourth, fifth, sixth, seventh, eighth, "
            "ninth, tenth, eleventh, twelfth and thirteenth "
            "increment ranges, not single points",
            "fourteenth bootstrap starts from the thirteenth "
            "output (total 0.00648095), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it is the channel closest to its bar",
        ],
        "caveat": (
            "the thirteenth total is still one seed (151) - "
            "the thirteenth increment rose 119.2% while the "
            "carried error grew ~1.05x, and the "
            "2**24 stall shows one seed can move the "
            "increment ratio by ~40%, so the thirteenth "
            "increment could be partly seed luck; the "
            "seed spread settles that before any "
            "fourteenth-bootstrap total is trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever (closed in Round 165): the remaining "
            "error is bootstrap noise, not scale, and the "
            "thirteenth bootstrap shows the chained path itself "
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
        "bootstrap (x4 %.4g, x8 %.4g, increment %+.4g) "
        "and Round 175's twelfth bootstrap (x4 %.4g, x8 "
        "%.4g, increment %+.4g) "
        "- every delta 0.0, within the "
        "%g tolerance, so the thirteenth-bootstrap numbers are "
        "measured on unchanged machinery. Thirteenth bootstrap "
        "at DELTA 2**26 (modulus 2**4420, 553 limbs, "
        "q_in 2**26): x^4 %.4g (increment %+.4g over the "
        "twelfth-bootstrap total %.4g), x^8 %.4g - MEETS "
        "the 0.01 usable bar by %.4g and the relative bar "
        "(<= %.4g) by %.4g on x^4, and survives the "
        "relative bar on x^8 comfortably (ratio %.4f vs "
        "the %.4f bar, ~%.1f%% of the bar left). The "
        "thirteenth increment ROSE %.1f%% vs the twelfth "
        "(+%.4g -> +%.4g, ratio %.3f) and sits %.1f%% "
        "ABOVE the settled eleventh-increment multi-seed "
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
        "increment since the third, and the thirteenth "
        "rises again past the second, the sixth, the "
        "seventh, the eighth, the ninth, the tenth and "
        "the eleventh, the second-highest increment in "
        "the series. The twelfth-increment-pace projection "
        "UNDERestimates the thirteenth total this time: "
        "measured %.4g vs projected %.4g (ratio %.3f). "
        "The carried error is now %.1f%% of the thirteenth "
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
           FLOAT_TOLERANCE,
           thirteenth_err, thirteenth_incr, twelfth_err,
           thirteenth_err8,
           USABLE - thirteenth_err,
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX - thirteenth_err,
           thirteenth_err8 / X8_MAX, SURVIVE_FRACTION,
           100 * (SURVIVE_FRACTION * X8_MAX - thirteenth_err8)
           / (SURVIVE_FRACTION * X8_MAX),
           100 * (thirteenth_incr / twelfth_incr - 1),
           twelfth_incr, thirteenth_incr,
           thirteenth_incr / twelfth_incr,
           100 * (thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_MEAN - 1),
           ELEVENTH_INCREMENT_MULTISEED_MEAN,
           100 * (thirteenth_incr / ELEVENTH_INCREMENT_MULTISEED_HIGH - 1),
           ELEVENTH_INCREMENT_MULTISEED_HIGH,
           100 * (1 - thirteenth_incr / fifth_incr),
           fifth_incr, thirteenth_incr / fifth_incr,
           thirteenth_err, twelfth_err + twelfth_incr,
           thirteenth_err / (twelfth_err + twelfth_incr),
           100 * carried13 / thirteenth_err,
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
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round165_e8": reproduction,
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
        "thirteenth_bootstrap_analysis": thirteenth_analysis,
        "chained_increment_series": chained_series,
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


demo = ckks_thirteenth_bootstrap_delta26_demo


if __name__ == "__main__":
    result = ckks_thirteenth_bootstrap_delta26_demo()
    print(result["conclusion"])
    print("demo seconds: %.1f" % result["total_seconds"])
