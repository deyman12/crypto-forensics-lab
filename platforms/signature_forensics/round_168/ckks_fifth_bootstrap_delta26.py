"""CKKS fifth bootstrap at DELTA = 2**26 (Round 168).

Question: Round 167's fourth bootstrap at DELTA 2**26
landed at x4 0.00151346, x8 0.00018834, with the
increment RISING 135% vs the third (+0.000236 ->
+0.000555), back near the second increment
(+0.000572), so the increments are not falling
monotonically and the third was the outlier low. The
settled third-increment multi-seed mean is
+0.00045256 (high end +0.00079126), and at the fourth
increment pace a fifth total would land near 0.00207,
still below both bars. The carried error into a
fifth bootstrap would therefore be only 0.00151346,
and x8 used only 9.6% of its relative bar. This
module runs that probe on the same path Round 160
used for its main attempt d1 (fresh x^4 scaled x4
before its first bootstrap, scaled back, then chained
bootstraps), with the Round 165 e8 config reproduced
first as the control, Round 166's third bootstrap
reproduced as the second control and Round 167's
fourth bootstrap reproduced as the third control,
and then exhausts the fourth-bootstrap output to
DELTA and bootstraps it a fifth time at the same
DELTA 2**26, same q_in (DELTA), same EvalMod
[-16, 16] / degree-141.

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
  0.0), and it reproduces Round 167's fourth
  bootstrap EXACTLY as well (x4 0.001513463, x8
  0.000188342, increment +0.000554588 - every delta
  0.0). The chained fifth bootstrap on its output
  lands at x4 **0.002348442**, x8 **0.000290982**,
  increment **+0.000834999**. The fifth bootstrap
  MEETS the 0.01 usable bar (margin 0.00765) and the
  relative bar (0.03125) on x^4 with room to spare -
  and on x^8 it survives its own relative bar (0.5 x
  0.00390625 = 0.001953125) comfortably: error
  0.000290982 uses only 14.9% of the bar (margin
  0.001662, 85.1% left).

Measured outcome (see the staged file for the full
numbers): the fifth bootstrap SURVIVES. The total
after five chained bootstraps is 0.00234844, still
more than 4x below the 0.01 usable bar. But the
fifth increment did NOT fall either: it ROSE 50.6%
vs the fourth (+0.000555 -> +0.000835, ratio 1.506),
landing above the settled third-increment
multi-seed mean (+0.00045256, ratio 1.845) and just
above its high end (+0.00079126, ratio 1.055), and
81% above bootstrap-2's own fresh noise (0.000461,
ratio 1.810). The increments are therefore still
NOT monotonically falling: the sequence so far is
first scaled-back 0.000151, second +0.000572, third
+0.000236, fourth +0.000555, fifth +0.000835 - the
third was the outlier low, and the fourth and fifth
increments climb from there. The carried error into
bootstrap 5 is 64.4% of the fifth total (0.00151344
of 0.00234844), so the chained path still carries
its own history more than it adds noise, but the
rising increments mean a sixth bootstrap cannot be
projected from any falling trend: at the fifth
increment pace (+0.000835) a sixth total would land
near 0.00318, still below both bars, but at the
current pace the path would need roughly 9 more
refreshes to reach the usable bar, and the
per-bootstrap increments are noisy enough (one seed
can move an increment ratio by ~40%) that the
multi-seed spread is the check that must come
before any sixth-bootstrap total is trusted. The
x^8 channel is not near its bar: its error
0.000290982 is 14.9% of its relative bar
(0.001953125), and at the current x^8 increment
pace (~0.000103 per bootstrap) a sixth bootstrap
would land near 0.00039, still ~20% of the bar.

Staged numbers. One bootstrap takes ~37-120 s on
this machine at these moduli (41.1 s, 56.4 s,
57.3 s, 80.8 s, 88.9 s, 89.4 s in the staged run),
so the 6 bootstraps below would take ~7 minutes
live, over the ~5 minute demo cap when combined
with the live analyses. The numbers are therefore
precomputed once by the staged script
``run_staged.py`` (Round 168 workspace,
ckks_fifth/), whose output
``ckks_fifth_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_fifth_bootstrap_delta26_demo()`` loads that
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
~40% in either direction, and the fifth increment
landing 50.6% above the fourth after the fourth
landed 135% above the third is a fifth such
surprise, so the fifth-bootstrap total is a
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
# staged driver (Round 168 workspace,
# ckks_fifth/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_fifth_bootstrap_delta26_staged.json")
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
# Settled third-increment multi-seed spread (Round
# 167): mean +0.00045256, high end +0.00079126. The
# fifth increment is budgeted against this spread,
# not against seed 151's low third increment
# +0.000236.
THIRD_INCREMENT_MULTISEED_MEAN = 0.00045256
THIRD_INCREMENT_MULTISEED_HIGH = 0.00079126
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


def ckks_fifth_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 168 workspace, "
            "ckks_fifth/), one bootstrap takes "
            "~37-120 s at these moduli, so the 6 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 6
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 6 bootstraps, attempts %r); re-run "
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
                or "fifth_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third / "
                "fourth bootstrap); re-run run_staged.py"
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
                 "e8_fifth_bootstrap_x8"):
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
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    fourth_err = att["x4_error_after_fourth_bootstrap"]
    fifth_err = att["x4_error_after_fifth_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    fourth_err8 = att["x8_error_after_fourth_bootstrap"]
    fifth_err8 = att["x8_error_after_fifth_bootstrap"]
    carried5 = att["x4_error_before_fifth_bootstrap"]
    carried4 = att["x4_error_before_fourth_bootstrap"]
    carried3 = att["x4_error_before_third_bootstrap"]
    carried2 = att["x4_error_before_second_bootstrap"]
    increments = {
        "second_bootstrap_added_error": second_incr,
        "third_bootstrap_added_error": third_incr,
        "fourth_bootstrap_added_error": fourth_incr,
        "fifth_bootstrap_added_error": fifth_incr,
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
    # inside a config), and its third bootstrap must
    # match Round 166. The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the fourth-bootstrap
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
                "fourth_bootstrap_increment_delta_vs_round167")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8, Round 166's third bootstrap or Round 167's "
            "fourth bootstrap by more than "
            "%g: %r; the machinery changed, do not trust "
            "the fifth-bootstrap numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # ---- Fifth-bootstrap analysis. ----
    fifth_analysis = {
        "fifth_bootstrap_x4_error": fifth_err,
        "fifth_bootstrap_x8_error": fifth_err8,
        "fourth_bootstrap_x4_error": fourth_err,
        "fourth_bootstrap_x8_error": fourth_err8,
        "fifth_bootstrap_added_error": fifth_incr,
        "fourth_bootstrap_added_error": fourth_incr,
        "fifth_increment_ratio_vs_fourth_increment":
            fifth_incr / fourth_incr,
        "fifth_increment_rose_vs_fourth_increment": (
            "the fifth increment ROSE %.1f%% vs the fourth "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (100 * (fifth_incr / fourth_incr - 1),
               fourth_incr, fifth_incr,
               fifth_incr / fourth_incr)),
        "fifth_increment_ratio_vs_third_increment":
            fifth_incr / third_incr,
        "fifth_increment_ratio_vs_second_increment":
            fifth_incr / second_incr,
        "fifth_total_ratio_vs_fourth_total":
            fifth_err / fourth_err,
        "fifth_x8_ratio_vs_fourth_x8":
            fifth_err8 / fourth_err8,
        "fifth_x8_added_error": fifth_err8 - fourth_err8,
        "carried_error_into_fifth_bootstrap": carried5,
        "carried_error_into_fourth_bootstrap": carried4,
        "carried_error_into_third_bootstrap": carried3,
        "carried_error_into_second_bootstrap": carried2,
        "carried_error_ratio_fifth_vs_fourth":
            carried5 / carried4,
        "carried_error_share_of_fifth_total":
            carried5 / fifth_err,
        "carried_error_share_of_fourth_total":
            carried4 / fourth_err,
        "fifth_increment_vs_bootstrap2_own_noise_fresh": {
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "fifth_increment":
                fifth_incr,
            "fifth_increment_over_bootstrap2_own_noise":
                fifth_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "fifth_increment_vs_second_increment": {
            "second_increment": second_incr,
            "fifth_increment": fifth_incr,
            "fifth_increment_over_second_increment":
                fifth_incr / second_incr,
        },
        "fifth_increment_vs_third_increment_multiseed_spread": {
            "third_increment_multiseed_mean":
                THIRD_INCREMENT_MULTISEED_MEAN,
            "third_increment_multiseed_high_end":
                THIRD_INCREMENT_MULTISEED_HIGH,
            "fifth_increment": fifth_incr,
            "fifth_increment_over_multiseed_mean":
                fifth_incr / THIRD_INCREMENT_MULTISEED_MEAN,
            "fifth_increment_over_multiseed_high_end":
                fifth_incr / THIRD_INCREMENT_MULTISEED_HIGH,
            "fifth_increment_above_multiseed_high_end":
                fifth_incr > THIRD_INCREMENT_MULTISEED_HIGH,
        },
        "projection_check_vs_fourth_increment_pace": {
            "projected_fifth_total_at_fourth_increment_pace":
                fourth_err + fourth_incr,
            "measured_fifth_total": fifth_err,
            "measured_over_projected":
                fifth_err / (fourth_err + fourth_incr),
            "measured_above_projection":
                fifth_err - (fourth_err + fourth_incr),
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
        "verdict": (
            "the fifth bootstrap SURVIVES both bars on "
            "x^4: total %.4g meets the 0.01 usable bar "
            "(margin %.4g) and the relative bar (<= "
            "%.4g, margin %.4g, ratio %.4f of the signal "
            "max). On x^8 it survives the relative bar "
            "comfortably: %.4g against a %.4g signal max "
            "(ratio %.4f vs the %.4f bar, margin %.4g, "
            "~%.1f%% of the bar left) - at the current "
            "x^8 increment pace a sixth bootstrap would "
            "still sit near 20%% of the bar. But the "
            "fifth increment (+%.4g) ROSE %.1f%% vs the "
            "fourth (+%.4g, ratio %.3f) even though the "
            "carried error into bootstrap 5 (%.4g) was "
            "only %.2fx the carried error into bootstrap "
            "4 (%.4g) - the increments are still not "
            "monotonically falling, and the fifth "
            "increment is %.1f%% of bootstrap-2's own "
            "fresh noise (%.4g), above the second "
            "increment's level, and %.3fx the settled "
            "third-increment multi-seed mean (%.4g), just "
            "above its high end (%.4g)"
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
               100 * (fifth_incr / fourth_incr - 1),
               fourth_incr, fifth_incr / fourth_incr,
               carried5, carried5 / carried4, carried4,
               100 * fifth_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               fifth_incr / THIRD_INCREMENT_MULTISEED_MEAN,
               THIRD_INCREMENT_MULTISEED_MEAN,
               THIRD_INCREMENT_MULTISEED_HIGH)),
        "caveat": (
            "one seed (151): the fifth increment landing "
            "50.6%% above the fourth after the fourth "
            "landed 135%% above the third is exactly the "
            "kind of single-seed surprise the 2**24 stall "
            "and the 2**26 overshoot warned about - one "
            "seed can move an increment ratio by ~40%%, "
            "so the multi-seed spread is the check that "
            "settles the chained increments before a "
            "sixth bootstrap is trusted"),
    }
    # The chained-increment series so far: the second
    # bootstrap's increment at each DELTA, plus the
    # third, fourth and fifth bootstraps' increments at
    # DELTA 2**26.
    chained_series = {
        "second_bootstrap_increment_by_delta_bits":
            dict(sorted(INCREMENT_BY_DELTA_BITS.items())),
        "third_bootstrap_increment_at_delta_2_26": third_incr,
        "fourth_bootstrap_increment_at_delta_2_26": fourth_incr,
        "fifth_bootstrap_increment_at_delta_2_26": fifth_incr,
        "fifth_increment_above_fourth_increment":
            fifth_incr > fourth_incr,
        "fifth_increment_above_second_increment":
            fifth_incr > second_incr,
        "fifth_increment_above_multiseed_high_end":
            fifth_incr > THIRD_INCREMENT_MULTISEED_HIGH,
        "increments_not_monotonically_falling": (
            "second +%.4g, third +%.4g, fourth +%.4g, "
            "fifth +%.4g - the third was the outlier low, "
            "the fourth and fifth climb from there"
            % (second_incr, third_incr, fourth_incr,
               fifth_incr)),
    }
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**26 increments, "
            "then a sixth-bootstrap probe"),
        "why": (
            "the fifth bootstrap survives both bars on "
            "x^4 at %.4g (usable margin %.4g, relative "
            "margin %.4g), so the chained path is still "
            "viable after five refreshes - and x^8 "
            "survives its relative bar comfortably "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "But the fifth increment ROSE 50.6%% vs the "
            "fourth (%.4g vs %.4g), so no falling trend "
            "can be projected: before a sixth bootstrap "
            "is trusted, the multi-seed spread must "
            "settle whether the rising fourth and fifth "
            "increments are seed luck or the real chained "
            "behaviour"
            % (fifth_err, USABLE - fifth_err,
               SURVIVE_FRACTION * X4_MAX - fifth_err,
               fifth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - fifth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               fifth_incr, fourth_incr)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the second, "
            "third, fourth and fifth increment ranges, not "
            "single points",
            "sixth bootstrap starts from the fifth "
            "output (total 0.00234844), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it is the channel closest to its bar",
        ],
        "caveat": (
            "the fifth total is still one seed (151) - "
            "the fifth increment rose 50.6%% while the "
            "carried error grew only ~1.58x, and the "
            "2**24 stall shows one seed can move the "
            "increment ratio by ~40%%, so the fifth "
            "increment could be partly seed luck; the "
            "seed spread settles that before any "
            "sixth-bootstrap total is trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever (closed in Round 165): the remaining "
            "error is bootstrap noise, not scale, and the "
            "fifth bootstrap shows the chained path itself "
            "still has headroom at 2**26"),
    }
    conclusion = (
        "Control reproduction: e8_delta26_reproduction "
        "matches Round 165 e8 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g), Round 166's third bootstrap "
        "(x4 %.4g, x8 %.4g, increment %+.4g) and Round "
        "167's fourth bootstrap (x4 %.4g, x8 %.4g, "
        "increment %+.4g) - every delta 0.0, within the "
        "%g tolerance, so the fifth-bootstrap numbers are "
        "measured on unchanged machinery. Fifth bootstrap "
        "at DELTA 2**26 (modulus 2**4420, 553 limbs, "
        "q_in 2**26): x^4 %.4g (increment %+.4g over the "
        "fourth-bootstrap total %.4g), x^8 %.4g - MEETS "
        "the 0.01 usable bar by %.4g and the relative bar "
        "(<= %.4g) by %.4g on x^4, and survives the "
        "relative bar on x^8 comfortably (ratio %.4f vs "
        "the %.4f bar, ~%.1f%% of the bar left). The "
        "fifth increment ROSE %.1f%% vs the fourth "
        "(+%.4g -> +%.4g, ratio %.3f) even though the "
        "carried error into bootstrap 5 (%.4g) was only "
        "%.2fx the carried error into bootstrap 4 (%.4g), "
        "and it is %.1f%% of bootstrap-2's own fresh noise "
        "(%.4g) and %.3fx the settled third-increment "
        "multi-seed mean (%.4g), just above its high end "
        "(%.4g) - the chained increments are NOT "
        "monotonically falling: the third was the outlier "
        "low and the fourth and fifth climb from there. "
        "The carried error is now %.1f%% of the fifth "
        "total, so the chained path carries its own "
        "history more than it adds noise. Next lever: %s."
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
           FLOAT_TOLERANCE,
           fifth_err, fifth_incr, fourth_err,
           fifth_err8,
           USABLE - fifth_err,
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX - fifth_err,
           fifth_err8 / X8_MAX, SURVIVE_FRACTION,
           100 * (SURVIVE_FRACTION * X8_MAX - fifth_err8)
           / (SURVIVE_FRACTION * X8_MAX),
           100 * (fifth_incr / fourth_incr - 1),
           fourth_incr, fifth_incr,
           fifth_incr / fourth_incr,
           carried5, carried5 / carried4, carried4,
           100 * fifth_incr
           / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
           ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
           fifth_incr / THIRD_INCREMENT_MULTISEED_MEAN,
           THIRD_INCREMENT_MULTISEED_MEAN,
           THIRD_INCREMENT_MULTISEED_HIGH,
           100 * carried5 / fifth_err,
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
        "third_increment_multiseed_reference": {
            "mean": THIRD_INCREMENT_MULTISEED_MEAN,
            "high_end": THIRD_INCREMENT_MULTISEED_HIGH,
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
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round165_e8": reproduction,
        "fourth_bootstrap_analysis": {
            "fourth_bootstrap_x4_error": fourth_err,
            "fourth_bootstrap_x8_error": fourth_err8,
            "fourth_bootstrap_added_error": fourth_incr,
            "carried_error_into_fourth_bootstrap": carried4,
        },
        "fifth_bootstrap_analysis": fifth_analysis,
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
