"""CKKS seventh bootstrap at DELTA = 2**26 (Round 170).

Question: Round 169's sixth bootstrap at DELTA 2**26
landed at x4 0.00275394, x8 0.00034031, with the
increment FALLING 51.5% vs the fifth (+0.000835 ->
+0.000405), so the rise BREAKS and the increments
are still not falling monotonically: the third was
the outlier low, the fourth and fifth climbed from
there, and the sixth falls back below the second.
The settled fifth-increment multi-seed mean is
+0.00063187 (high end +0.00083500), the worst fifth
total across seeds is seed 152 at 0.00313427, and
the sixth increment fell below that settled mean
(ratio 0.641). No rising trend is projected here.
This module runs the seventh probe on the same path
Round 160 used for its main attempt d1 (fresh x^4
scaled x4 before its first bootstrap, scaled back,
then chained bootstraps), with the Round 165 e8
config reproduced first as the control, Round 166's
third bootstrap reproduced as the second control,
Round 167's fourth bootstrap reproduced as the third
control, Round 168's fifth bootstrap reproduced as
the fourth control and Round 169's sixth bootstrap
reproduced as the fifth control, and then exhausts
the sixth-bootstrap output to DELTA and bootstraps
it a seventh time at the same DELTA 2**26, same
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
  +0.000834999 - every delta 0.0), and it
  reproduces Round 169's sixth bootstrap EXACTLY
  too (x4 0.002753938, x8 0.000340307, increment
  +0.000405390 - every delta 0.0). The chained
  seventh bootstrap on its output lands at x4
  **0.003232583**, x8 **0.000398693**, increment
  **+0.000478489**. The seventh bootstrap MEETS the
  0.01 usable bar (margin 0.00677) and the relative
  bar (0.03125) on x^4 with room to spare - and on
  x^8 it survives its own relative bar (0.5 x
  0.00390625 = 0.001953125) comfortably: error
  0.000398693 uses only 20.4% of the bar (margin
  0.001554, 79.6% left).

Measured outcome (see the staged file for the full
numbers): the seventh bootstrap SURVIVES. The total
after seven chained bootstraps is 0.00323258, still
more than 3.1x below the 0.01 usable bar. And the
sixth increment's fall PARTIALLY REVERSES: the
seventh increment ROSE 18.0% vs the sixth
(+0.000405 -> +0.000478, ratio 1.180), but it stays
42.7% below the fifth (+0.000835, ratio 0.573) and
24.3% below the settled fifth-increment multi-seed
mean (+0.00063187, ratio 0.757), below its high end
(+0.00083500, ratio 0.573), and 5.9% below the
settled fourth-increment multi-seed mean
(+0.00050831, ratio 0.941), while sitting 3.7%
above bootstrap-2's own fresh noise (0.000461,
ratio 1.037). The increments are therefore still
NOT monotonically falling: the sequence so far is
first scaled-back 0.000151, second +0.000572, third
+0.000236, fourth +0.000555, fifth +0.000835, sixth
+0.000405, seventh +0.000478 - the third was the
outlier low, the fourth and fifth climbed from
there, the sixth fell back below the second, and
the seventh ticks back up without recovering the
fifth's level. The carried error into bootstrap 7
is 85.2% of the seventh total (0.00275409 of
0.00323258), so the chained path still carries its
own history far more than it adds noise, and the
sixth-increment-pace projection is MISSED the other
way: measured 0.00323258 lands 0.00007325 above the
projected 0.00315933 (ratio 1.023), so the
projection underestimated the seventh total by
2.3%, after the fifth-increment-pace projection
overestimated the sixth total by 15.6%. At the
seventh-increment pace the path would need roughly
14 more refreshes to reach the usable bar, and the
per-bootstrap increments are noisy enough (one seed
can move an increment ratio by ~40%) that the
multi-seed spread is the check that must come
before any eighth-bootstrap total is trusted. The
x^8 channel is not near its bar: its error
0.000398693 is 20.4% of its relative bar
(0.001953125), and at the current x^8 increment
pace (~0.0000584 per bootstrap) an eighth bootstrap
would land near 0.000457, still ~23% of the bar.

Staged numbers. One bootstrap takes ~49-89 s on
this machine at these moduli (48.8 s, 57.4 s,
63.2 s, 86.1 s, 88.7 s, 85.7 s, 86.0 s, 89.4 s in
the staged run),
so the 8 bootstraps below would take ~10 minutes
live, over the ~5 minute demo cap when combined
with the live analyses. The numbers are therefore
precomputed once by the staged script
``run_staged.py`` (Round 170 workspace,
ckks_seventh/), whose output
``ckks_seventh_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_seventh_bootstrap_delta26_demo()`` loads that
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
~40% in either direction, and the seventh increment
landing 18.0% above the sixth after the sixth
landed 51.5% below the fifth is a seventh such
surprise, so the seventh-bootstrap total is a
single-seed point, not a settled constant, and the
multi-seed spread is the check that would settle
it. The 2**20 and 2**21 increments in the series
are the rounded values reported in the earlier
rounds (+0.0365, +0.0205); the 2**22-2**26
increments are exact staged values. Pure-float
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
# staged driver (Round 170 workspace,
# ckks_seventh/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_seventh_bootstrap_delta26_staged.json")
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
# the seventh bootstrap is trusted.
ROUND169_SIXTH_BOOTSTRAP_X4 = 0.0027539378861103996
ROUND169_SIXTH_BOOTSTRAP_X8 = 0.00034030687843539356
ROUND169_SIXTH_BOOTSTRAP_INCREMENT = 0.0004053899270529812
ROUND169_CARRIED_ERROR_INTO_BOOTSTRAP6 = 0.0023485479590574184
# Settled fifth-increment multi-seed spread (Round
# 169): mean +0.00063187, high end +0.00083500, worst
# fifth total across seeds seed 152 at 0.00313427.
# The seventh increment is budgeted against this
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
# The seventh increment is also compared against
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


def ckks_seventh_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 170 workspace, "
            "ckks_seventh/), one bootstrap takes "
            "~49-89 s at these moduli, so the 8 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 8
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 8 bootstraps, attempts %r); re-run "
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
                or "seventh_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth / fifth / sixth / seventh bootstrap); "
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
                 "e8_seventh_bootstrap_x8"):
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
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    fourth_err = att["x4_error_after_fourth_bootstrap"]
    fifth_err = att["x4_error_after_fifth_bootstrap"]
    sixth_err = att["x4_error_after_sixth_bootstrap"]
    seventh_err = att["x4_error_after_seventh_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    fourth_err8 = att["x8_error_after_fourth_bootstrap"]
    fifth_err8 = att["x8_error_after_fifth_bootstrap"]
    sixth_err8 = att["x8_error_after_sixth_bootstrap"]
    seventh_err8 = att["x8_error_after_seventh_bootstrap"]
    carried6 = att["x4_error_before_sixth_bootstrap"]
    carried7 = att["x4_error_before_seventh_bootstrap"]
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
    # 167, its fifth bootstrap must match Round 168 and
    # its sixth bootstrap must match Round 169.
    # The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the seventh-bootstrap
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
                "sixth_bootstrap_increment_delta_vs_round169")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8, Round 166's third bootstrap, Round 167's "
            "fourth bootstrap, Round 168's fifth bootstrap "
            "or Round 169's sixth bootstrap by more than "
            "%g: %r; the machinery changed, do not trust "
            "the seventh-bootstrap numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # ---- Seventh-bootstrap analysis. ----
    seventh_analysis = {
        "seventh_bootstrap_x4_error": seventh_err,
        "seventh_bootstrap_x8_error": seventh_err8,
        "sixth_bootstrap_x4_error": sixth_err,
        "sixth_bootstrap_x8_error": sixth_err8,
        "seventh_bootstrap_added_error": seventh_incr,
        "sixth_bootstrap_added_error": sixth_incr,
        "seventh_increment_ratio_vs_sixth_increment":
            seventh_incr / sixth_incr,
        "seventh_increment_rose_vs_sixth_increment": (
            "the seventh increment ROSE %.1f%% vs the sixth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (100 * (seventh_incr / sixth_incr - 1),
               sixth_incr, seventh_incr,
               seventh_incr / sixth_incr)),
        "seventh_increment_ratio_vs_fifth_increment":
            seventh_incr / fifth_incr,
        "seventh_increment_ratio_vs_fourth_increment":
            seventh_incr / fourth_incr,
        "seventh_increment_ratio_vs_third_increment":
            seventh_incr / third_incr,
        "seventh_increment_ratio_vs_second_increment":
            seventh_incr / second_incr,
        "seventh_total_ratio_vs_sixth_total":
            seventh_err / sixth_err,
        "seventh_x8_ratio_vs_sixth_x8":
            seventh_err8 / sixth_err8,
        "seventh_x8_added_error": seventh_err8 - sixth_err8,
        "carried_error_into_seventh_bootstrap": carried7,
        "carried_error_into_sixth_bootstrap": carried6,
        "carried_error_into_fifth_bootstrap": carried5,
        "carried_error_into_fourth_bootstrap": carried4,
        "carried_error_into_third_bootstrap": carried3,
        "carried_error_into_second_bootstrap": carried2,
        "carried_error_ratio_seventh_vs_sixth":
            carried7 / carried6,
        "carried_error_share_of_seventh_total":
            carried7 / seventh_err,
        "carried_error_share_of_sixth_total":
            carried6 / sixth_err,
        "seventh_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "seventh_increment":
                seventh_incr,
            "seventh_increment_over_bootstrap2_own_noise":
                seventh_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "seventh_increment_vs_second_increment": {
            "second_increment": second_incr,
            "seventh_increment": seventh_incr,
            "seventh_increment_over_second_increment":
                seventh_incr / second_incr,
        },
        "seventh_increment_vs_fifth_increment_multiseed_spread": {
            "fifth_increment_multiseed_mean":
                FIFTH_INCREMENT_MULTISEED_MEAN,
            "fifth_increment_multiseed_high_end":
                FIFTH_INCREMENT_MULTISEED_HIGH,
            "fifth_total_worst_seed152":
                FIFTH_TOTAL_WORST_SEED152,
            "seventh_increment": seventh_incr,
            "seventh_increment_over_multiseed_mean":
                seventh_incr / FIFTH_INCREMENT_MULTISEED_MEAN,
            "seventh_increment_over_multiseed_high_end":
                seventh_incr / FIFTH_INCREMENT_MULTISEED_HIGH,
            "seventh_increment_above_multiseed_high_end":
                seventh_incr > FIFTH_INCREMENT_MULTISEED_HIGH,
            "seventh_total_over_worst_fifth_total_seed152":
                seventh_err / FIFTH_TOTAL_WORST_SEED152,
        },
        "seventh_increment_vs_fourth_increment_multiseed_spread": {
            "fourth_increment_multiseed_mean":
                FOURTH_INCREMENT_MULTISEED_MEAN,
            "fourth_increment_multiseed_high_end":
                FOURTH_INCREMENT_MULTISEED_HIGH,
            "fourth_total_worst_seed152":
                FOURTH_TOTAL_WORST_SEED152,
            "seventh_increment": seventh_incr,
            "seventh_increment_over_multiseed_mean":
                seventh_incr / FOURTH_INCREMENT_MULTISEED_MEAN,
            "seventh_increment_over_multiseed_high_end":
                seventh_incr / FOURTH_INCREMENT_MULTISEED_HIGH,
        },
        "projection_check_vs_sixth_increment_pace": {
            "projected_seventh_total_at_sixth_increment_pace":
                sixth_err + sixth_incr,
            "measured_seventh_total": seventh_err,
            "measured_over_projected":
                seventh_err / (sixth_err + sixth_incr),
            "measured_above_projection":
                seventh_err - (sixth_err + sixth_incr),
            "projection_refuted":
                seventh_err > sixth_err + sixth_incr,
            "projection_note": (
                "the sixth-increment-pace projection "
                "UNDERestimated the seventh total by 2.3%% "
                "(measured above projected), after the "
                "fifth-increment-pace projection "
                "overestimated the sixth total by 15.6%% - "
                "single-increment projections miss in both "
                "directions, so no pace is trusted"),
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
        "verdict": (
            "the seventh bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar "
            "comfortably: %.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left) - at the current "
            "x^8 increment pace an eighth bootstrap would "
            "still sit near 23%% of the bar. But the "
            "seventh increment (+%.4g) ROSE %.1f%% vs the "
            "sixth (+%.4g, ratio %.3f) even though it "
            "stays %.1f%% below the fifth (+%.4g, ratio "
            "%.3f) - the sixth increment's fall PARTIALLY "
            "REVERSES, the increments are still not "
            "monotonically falling, and the seventh "
            "increment is %.1f%% of bootstrap-2's own "
            "fresh noise (%.4g), %.3fx the settled "
            "fifth-increment multi-seed mean (%.4g), "
            "below its high end (%.4g), and the "
            "sixth-increment-pace projection is MISSED the "
            "other way: measured %.4g vs projected %.4g "
            "(ratio %.3f)"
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
               100 * (seventh_incr / sixth_incr - 1),
               sixth_incr, seventh_incr / sixth_incr,
               100 * (1 - seventh_incr / fifth_incr),
               fifth_incr, seventh_incr / fifth_incr,
               100 * seventh_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               seventh_incr / FIFTH_INCREMENT_MULTISEED_MEAN,
               FIFTH_INCREMENT_MULTISEED_MEAN,
               FIFTH_INCREMENT_MULTISEED_HIGH,
               seventh_err, sixth_err + sixth_incr,
               seventh_err / (sixth_err + sixth_incr))),
        "caveat": (
            "one seed (151): the seventh increment landing "
            "18.0%% above the sixth after the sixth "
            "landed 51.5%% below the fifth is exactly the "
            "kind of single-seed surprise the 2**24 stall "
            "and the 2**26 overshoot warned about - one "
            "seed can move an increment ratio by ~40%%, "
            "so the multi-seed spread is the check that "
            "settles the chained increments before an "
            "eighth bootstrap is trusted"),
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
        "seventh_increment_above_sixth_increment":
            seventh_incr > sixth_incr,
        "seventh_increment_below_fifth_increment":
            seventh_incr < fifth_incr,
        "seventh_increment_below_multiseed_mean":
            seventh_incr < FIFTH_INCREMENT_MULTISEED_MEAN,
        "seventh_increment_below_multiseed_high_end":
            seventh_incr < FIFTH_INCREMENT_MULTISEED_HIGH,
        "increments_not_monotonically_falling": (
            "second +%.4g, third +%.4g, fourth +%.4g, "
            "fifth +%.4g, sixth +%.4g, seventh +%.4g - the "
            "third was the outlier low, the fourth and "
            "fifth climb from there, the sixth falls back "
            "below the second, and the seventh ticks back "
            "up without recovering the fifth's level"
            % (second_incr, third_incr, fourth_incr,
               fifth_incr, sixth_incr, seventh_incr)),
    }
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**26 increments, "
            "then an eighth-bootstrap probe"),
        "why": (
            "the seventh bootstrap survives both bars on "
            "x^4 at %.4g (usable margin %.4g, relative "
            "margin %.4g), so the chained path is still "
            "viable after seven refreshes - and x^8 "
            "survives its relative bar comfortably "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "But the seventh increment ROSE 18.0%% vs the "
            "sixth (%.4g vs %.4g), so the sixth "
            "increment's fall only partially reverses and "
            "no trend can be projected at all: before an "
            "eighth bootstrap is trusted, the multi-seed "
            "spread must settle whether the seventh "
            "increment's tick back up is seed luck or the "
            "real chained behaviour"
            % (seventh_err, USABLE - seventh_err,
               SURVIVE_FRACTION * X4_MAX - seventh_err,
               seventh_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - seventh_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               seventh_incr, sixth_incr)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the second, "
            "third, fourth, fifth, sixth and seventh "
            "increment ranges, not single points",
            "eighth bootstrap starts from the seventh "
            "output (total 0.00323258), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it is the channel closest to its bar",
        ],
        "caveat": (
            "the seventh total is still one seed (151) - "
            "the seventh increment rose 18.0%% while the "
            "carried error grew ~1.17x, and the "
            "2**24 stall shows one seed can move the "
            "increment ratio by ~40%%, so the seventh "
            "increment could be partly seed luck; the "
            "seed spread settles that before any "
            "eighth-bootstrap total is trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever (closed in Round 165): the remaining "
            "error is bootstrap noise, not scale, and the "
            "seventh bootstrap shows the chained path itself "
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
        "(x4 %.4g, x8 %.4g, increment %+.4g) and Round "
        "169's sixth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g) "
        "- every delta 0.0, within the "
        "%g tolerance, so the seventh-bootstrap numbers are "
        "measured on unchanged machinery. Seventh bootstrap "
        "at DELTA 2**26 (modulus 2**4420, 553 limbs, "
        "q_in 2**26): x^4 %.4g (increment %+.4g over the "
        "sixth-bootstrap total %.4g), x^8 %.4g - MEETS "
        "the 0.01 usable bar by %.4g and the relative bar "
        "(<= %.4g) by %.4g on x^4, and survives the "
        "relative bar on x^8 comfortably (ratio %.4f vs "
        "the %.4f bar, ~%.1f%% of the bar left). The "
        "seventh increment ROSE %.1f%% vs the sixth "
        "(+%.4g -> +%.4g, ratio %.3f) even though it "
        "stays %.1f%% below the fifth (+%.4g, ratio %.3f) "
        "and %.1f%% below the settled fifth-increment "
        "multi-seed mean (%.4g), below its high end "
        "(%.4g) - the chained increments are NOT "
        "monotonically falling: the third was the outlier "
        "low, the fourth and fifth climb from there, the "
        "sixth falls back below the second, and the "
        "seventh ticks back up without recovering the "
        "fifth's level. The sixth-increment-pace "
        "projection is MISSED the other way: measured "
        "%.4g vs projected %.4g (ratio %.3f). "
        "The carried error is now %.1f%% of the seventh "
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
           FLOAT_TOLERANCE,
           seventh_err, seventh_incr, sixth_err,
           seventh_err8,
           USABLE - seventh_err,
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX - seventh_err,
           seventh_err8 / X8_MAX, SURVIVE_FRACTION,
           100 * (SURVIVE_FRACTION * X8_MAX - seventh_err8)
           / (SURVIVE_FRACTION * X8_MAX),
           100 * (seventh_incr / sixth_incr - 1),
           sixth_incr, seventh_incr,
           seventh_incr / sixth_incr,
           100 * (1 - seventh_incr / fifth_incr),
           fifth_incr, seventh_incr / fifth_incr,
           100 * (1 - seventh_incr
                  / FIFTH_INCREMENT_MULTISEED_MEAN),
           FIFTH_INCREMENT_MULTISEED_MEAN,
           FIFTH_INCREMENT_MULTISEED_HIGH,
           seventh_err, sixth_err + sixth_incr,
           seventh_err / (sixth_err + sixth_incr),
           100 * carried7 / seventh_err,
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
        "seventh_bootstrap_analysis": seventh_analysis,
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
