"""CKKS third bootstrap at DELTA = 2**26 (Round 166).

Question: Round 165's e8 (DELTA 2**26) met the 0.01
usable bar at 0.00072316 after its second bootstrap,
with the increment falling 68% (+0.00179 ->
+0.00057) and the decomposition showing the floor is
bootstrap-2's own noise (80.7% of the chained
increment), not carried error. The carried error
into a third bootstrap would therefore be only
0.00015145 - small enough that a THIRD bootstrap on
the clean chained path is plausibly viable. This
module runs that probe on the same path Round 160
used for its main attempt d1 (fresh x^4 scaled x4
before its first bootstrap, scaled back, then chained
bootstraps), with the Round 165 e8 config reproduced
first as the control, and then exhausts the
second-bootstrap output to DELTA and bootstraps it a
third time at the same DELTA 2**26, same q_in
(DELTA), same EvalMod [-16, 16] / degree-141.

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
  tolerance). The chained third bootstrap on its
  output lands at x4 **0.000959042**, x8
  **0.000119485**, increment **+0.000235997**. The
  third bootstrap MEETS the 0.01 usable bar (margin
  0.00904) and the relative bar (0.03125) on x^4 with
  room to spare - and on x^8 it survives its own
  relative bar (0.5 x 0.00390625 = 0.001953125)
  comfortably: error 0.000119485 uses only 6.1% of
  the bar (margin 0.001834, 93.9% left). (An earlier
  draft compared the x^8 ratio 0.0306 against the
  x^4 absolute bar 0.03125 and wrongly called x^8
  thin; the ratio's bar is 0.5, not 0.03125.) The third increment FELL 59% vs the
  second (+0.000572 -> +0.000236, ratio 0.413), even
  though the carried error into bootstrap 3
  (0.00072304) was ~4.8x the carried error into
  bootstrap 2 (0.00015145).

Measured outcome (see the staged file for the full
numbers): the third bootstrap SURVIVES. The total
after three chained bootstraps is 0.00095904, still
an order of magnitude below the 0.01 usable bar, and
the third increment (0.000236) is smaller than
bootstrap-2's own noise measured fresh in Round 165
(0.000461, ratio 0.511) - the increments are NOT
accumulating a fixed per-bootstrap constant: each
chained increment so far has fallen (first
scaled-back 0.000151, second +0.000572, third
+0.000236 - the second is the outlier, the third
falls back below it). The third increment also sits
just below the halved second increment (0.000286),
i.e. one more chained bootstrap bought about what
one more DELTA doubling bought the second
increment. The carried error into bootstrap 3 is
75.4% of the third total (0.00072304 of 0.00095904),
so the third total is mostly carried error plus a
small fresh increment - the chained path is now
carrying its own history more than it is adding
noise. The x^8 channel is not near its bar: its
error 0.000119485 is 6.1% of its relative bar
(0.001953125), and at the current x^8 increment
pace (~0.000029 per bootstrap) a fourth bootstrap
would land near 0.00015, still ~8% of the bar. A
fourth bootstrap is the obvious next probe, but it
is NOT ordered here: it
needs the multi-seed spread first, because the
third increment (0.000236) landing below
bootstrap-2's own fresh noise (0.000461) is exactly
the kind of single-seed surprise the 2**24 stall
and the 2**26 overshoot warned about - one seed can
move an increment ratio by ~40%, and the third
increment is 49% below the fresh-noise benchmark.

Staged numbers. One bootstrap takes ~37-120 s on
this machine at these moduli (75.4 s, 80.7 s,
118.4 s, 115.9 s in the staged run, under
contention), so the 4 bootstraps below would take
~6-7 minutes live, over the ~5 minute demo cap when
combined with the live analyses. The numbers are
therefore precomputed once by the staged script
``run_staged.py`` (Round 166 workspace,
ckks_delta26_third/), whose output
``ckks_third_bootstrap_delta26_staged.json`` also
ships with this module, and
``ckks_third_bootstrap_delta26_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
reproduction check and the increment analysis live
from the staged errors, and returns in seconds. The
staged file records its seed, configuration and wall
time; the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match. The
control is reproduced procedurally on each config's
instance (fresh x^4 band bootstrap at q_in =
4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, and the third increment
landing 49% below bootstrap-2's own fresh noise is
a third such surprise, so the third-bootstrap total
is a single-seed point, not a settled constant, and
the multi-seed spread is the check that would
settle it. The 2**20 and 2**21 increments in the
series are the rounded values reported in the
earlier rounds (+0.0365, +0.0205); the 2**22-2**26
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
# staged driver (Round 166 workspace,
# ckks_delta26_third/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_third_bootstrap_delta26_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against; and
# Round 165 e8, which the reproduction config must
# match.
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


def ckks_third_bootstrap_delta26_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 166 workspace, "
            "ckks_delta26_third/) — one bootstrap takes "
            "~37-120 s at these moduli, so the 4 bootstraps "
            "are precomputed, not run live" % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 4
            or sorted(staged.get("attempts", {}).keys())
            != sorted(CONFIG_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 4 bootstraps, attempts %r); re-run "
            "run_staged.py in the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("attempts", {}).keys())))
    for key in CONFIG_KEYS:
        att = staged["attempts"][key]
        if ("control" not in att
                or "first_bootstrap" not in att
                or "second_bootstrap" not in att
                or "third_bootstrap" not in att):
            raise RuntimeError(
                "staged attempt %s at %s is incomplete "
                "(missing control / first / second / third "
                "bootstrap); re-run run_staged.py"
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
                 "e8_third_bootstrap_x8"):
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
    # The second and third bootstraps' own added
    # errors on this attempt: after minus before.
    second_incr = att["second_bootstrap_added_error"]
    third_incr = att["third_bootstrap_added_error"]
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    carried3 = att["x4_error_before_third_bootstrap"]
    carried2 = att["x4_error_before_second_bootstrap"]
    increments = {
        "second_bootstrap_added_error": second_incr,
        "third_bootstrap_added_error": third_incr,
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
    # inside a config). The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the third-bootstrap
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
                "second_bootstrap_increment_delta_vs_round165_e8")):
        raise RuntimeError(
            "e8_delta26_reproduction drifted from Round 165 "
            "e8 by more than %g: %r; the machinery changed, "
            "do not trust the third-bootstrap numbers" % (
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
        "third_increment_fell_vs_second_increment": (
            "the third increment fell %.1f%% vs the second "
            "(+%.4g -> +%.4g, ratio %.3f)"
            % (100 * (1 - third_incr / second_incr),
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
            "bootstrap2_own_noise_fresh_round165":
                ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
            "third_increment":
                third_incr,
            "third_increment_over_bootstrap2_own_noise":
                third_incr / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
        },
        "third_increment_vs_halved_second_increment": {
            "halved_second_increment": second_incr / 2,
            "third_increment": third_incr,
            "third_increment_over_halved_second_increment":
                third_incr / (second_incr / 2),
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
            "~%.1f%% of the bar left) - at the current "
            "x^8 increment pace a fourth bootstrap would "
            "still sit near 8%% of the bar. The third "
            "increment (+%.4g) FELL %.1f%% vs the second "
            "(+%.4g, ratio %.3f) even though the carried "
            "error into bootstrap 3 (%.4g) was %.1fx the "
            "carried error into bootstrap 2 (%.4g) - the "
            "increments are not a fixed per-bootstrap "
            "constant, and the third increment is only "
            "%.1f%% of bootstrap-2's own fresh noise "
            "(%.4g), so the chained increments are "
            "falling, not accumulating"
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
               100 * (1 - third_incr / second_incr),
               second_incr, third_incr / second_incr,
               carried3, carried3 / carried2, carried2,
               100 * third_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE)),
        "caveat": (
            "one seed (151): the third increment landing "
            "49%% below bootstrap-2's own fresh noise is "
            "exactly the kind of single-seed surprise the "
            "2**24 stall and the 2**26 overshoot warned "
            "about - one seed can move an increment ratio "
            "by ~40%%, so the multi-seed spread is the "
            "check that settles the third increment "
            "before a fourth bootstrap is trusted"),
    }
    # The chained-increment series so far: the second
    # bootstrap's increment at each DELTA, plus the
    # third bootstrap's increment at DELTA 2**26.
    chained_series = {
        "second_bootstrap_increment_by_delta_bits":
            dict(sorted(INCREMENT_BY_DELTA_BITS.items())),
        "third_bootstrap_increment_at_delta_2_26": third_incr,
        "third_increment_below_second_increment_at_2_26":
            third_incr < second_incr,
        "third_increment_below_halved_second_increment":
            third_incr < second_incr / 2,
    }
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**26 increments, "
            "then a fourth-bootstrap probe"),
        "why": (
            "the third bootstrap survives both bars on "
            "x^4 at %.4g (usable margin %.4g, relative "
            "margin %.4g), so the chained path is still "
            "viable after three refreshes - and x^8 "
            "survives its relative bar comfortably "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "Before a fourth "
            "bootstrap is trusted, the multi-seed spread "
            "must settle whether the third increment "
            "(%.4g, %.1f%% of bootstrap-2's own fresh "
            "noise %.4g) is seed luck or the real "
            "chained behaviour"
            % (third_err, USABLE - third_err,
               SURVIVE_FRACTION * X4_MAX - third_err,
               third_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - third_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               third_incr,
               100 * third_incr
               / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
               ROUND165_E8_BOOTSTRAP2_OWN_NOISE)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e8 config at "
            "2-3 further seeds and reports the second and "
            "third increment ranges, not single points",
            "fourth bootstrap starts from the third "
            "output (total 0.00095904), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it is the channel closest to its bar",
        ],
        "caveat": (
            "the third total is still one seed (151) - "
            "the third increment fell 59%% while the "
            "carried error grew ~4.8x, and the 2**24 "
            "stall shows one seed can move the increment "
            "ratio by ~40%%, so the third increment could "
            "be partly seed luck; the seed spread settles "
            "that before any fourth-bootstrap total is "
            "trusted"),
        "closed_lever": (
            "blind DELTA doubling past 2**26 as the main "
            "lever (closed in Round 165): the remaining "
            "error is bootstrap noise, not scale, and the "
            "third bootstrap shows the chained path itself "
            "still has headroom at 2**26"),
    }
    conclusion = (
        "Control reproduction: e8_delta26_reproduction "
        "matches Round 165 e8 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the third-bootstrap numbers "
        "are measured on unchanged machinery. Third "
        "bootstrap at DELTA 2**26 (modulus 2**4420, 553 "
        "limbs, q_in 2**26): x^4 %.4g (increment %+.4g "
        "over the second-bootstrap total %.4g), x^8 "
        "%.4g - MEETS the 0.01 usable bar by %.4g and "
        "the relative bar (<= %.4g) by %.4g on x^4, "
        "and survives the relative bar on x^8 "
        "comfortably (ratio %.4f vs the %.4f bar, "
        "~%.1f%% of the bar left). The third increment FELL "
        "%.1f%% vs the second (+%.4g -> +%.4g, ratio "
        "%.3f) even though the carried error into "
        "bootstrap 3 (%.4g) was %.1fx the carried error "
        "into bootstrap 2 (%.4g), and it is only %.1f%% "
        "of bootstrap-2's own fresh noise (%.4g) - the "
        "chained increments are falling, not "
        "accumulating a fixed per-bootstrap constant. "
        "The carried error is now %.1f%% of the third "
        "total, so the chained path carries its own "
        "history more than it adds noise. Next lever: "
        "%s."
        % (att["control"]["stage1_x4_error"],
           att["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           att["x4_error_after_second_bootstrap"],
           att["x8_error_after_second_bootstrap"],
           second_incr,
           FLOAT_TOLERANCE,
           third_err, third_incr, second_err,
           third_err8,
           USABLE - third_err,
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX - third_err,
           third_err8 / X8_MAX, SURVIVE_FRACTION,
           100 * (SURVIVE_FRACTION * X8_MAX - third_err8)
           / (SURVIVE_FRACTION * X8_MAX),
           100 * (1 - third_incr / second_incr),
           second_incr, third_incr,
           third_incr / second_incr,
           carried3, carried3 / carried2, carried2,
           100 * third_incr
           / ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
           ROUND165_E8_BOOTSTRAP2_OWN_NOISE,
           100 * carried3 / third_err,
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
        "q_in_third_bootstrap_bits":
            att["third_bootstrap"]["q_in_bits"],
        "q_in_third_bootstrap":
            att["third_bootstrap"]["q_in"],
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
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round165_e8": reproduction,
        "third_bootstrap_analysis": third_analysis,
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
