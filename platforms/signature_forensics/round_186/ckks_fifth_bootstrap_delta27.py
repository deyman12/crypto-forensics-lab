"""CKKS fifth bootstrap at DELTA = 2**27 (Round 186),
on the clean chained path Round 183 opened.

Question: Round 185 measured the fourth bootstrap at
DELTA 2**27 at x4 0.00075699283 (increment
+0.00007713815). The fourth increment FELL 75.9
percent vs the third, the opposite of DELTA 2**26
where the fourth increment GREW 135.0 percent. The
flat third-pace projection missed high by 24.31
percent, and the budget grew to 119.82 refreshes
remaining at the fourth pace, crossing projected
near the 123.82nd bootstrap. At DELTA 2**26 the
increments grew along the chain (the seventeenth ran
1.67x the second), so the flat-pace budget is an
optimistic upper bound. Does the runway hold at the
fifth bootstrap, or does the fifth increment turn up
again the way the 2**26 increments grew? This
module measures the fifth bootstrap on the same
config, with the Round 185 run (control + first
bootstrap + chained second bootstrap + chained
third bootstrap + chained fourth bootstrap) re-run
first as the control.

Attempts, all x = [0.5, -0.25, 0.4, 0.1], standard
EvalMod [-16, 16] / degree-141 sine, fresh scale
S=4, one fresh CKKS instance per config (so each
config draws its own key/noise material):

- e9_delta27_reproduction (DELTA 2**27, modulus
  2**4590, 574 limbs, q_in band 2**29, chained q_in
  2**27, seed 151): the Round 185 config re-run
  as the control. It reproduces Round 185
  EXACTLY on this machine (control 0.000228487,
  first scaled-back 0.0000773359, second x4
  0.000359611, x8 0.0000197392, increment
  +0.000282220, third x4 0.000679882, x8
  0.0000394605, increment +0.000320233, fourth x4
  0.000756993, x8 0.0000596913, increment
  +0.000077138, every delta 0.0, within the 1e-9
  tolerance).

Measured outcome (see the staged file for the full
numbers): the fifth bootstrap lands at x4
**0.000938308**, x8 0.0000829682, increment
**+0.000181272** - and the increment GREW 135.0
percent vs the fourth (+0.000077138 ->
+0.000181272, ratio 2.350), the same direction as
the DELTA 2**26 fifth bootstrap, whose increment
GREW 50.6 percent vs its fourth (+0.000554588 ->
+0.000834999, ratio 1.506). The runway does NOT
hold at the fourth-bootstrap pace: at the fifth
pace 50.0 refreshes remain to the 0.01 bar (vs
119.8 at the fourth pace), with the crossing
projected near the 55th bootstrap (vs near the
124th), a 69.8-refresh (58.3 percent) loss. The
flat-pace projection of the fifth total itself
missed low by 12.5 percent (projected 0.000834131,
measured 0.000938308). The higher DELTA still buys
refreshes: 50.0 at the fifth pace is still ~3.1x
the DELTA 2**26 actual run (16 refreshes after the
second on seed 152, 17 on seed 151, crossings at
the 18th and 19th bootstraps), and the fifth total
(0.000938308) is 0.400x the DELTA 2**26 fifth total
(0.002348442) - and the fifth increment itself
(0.000181272) is only 0.217x the DELTA 2**26 fifth
increment (0.000834999), so the per-step noise at
2**27 is still far SMALLER than at 2**26, and the
chained step still adds less than a fresh bootstrap
would

Decomposition context (Round 183 e9): bootstrap-2's
own fresh noise at 2**27 is 0.000259217.
The fifth
increment (0.000181272) is 0.699x that own noise -
still BELOW a fresh bootstrap's own noise, the
same side as the fourth (0.298x), after the third
ran 1.235x. The chained fifth step adds less than
a fresh bootstrap would, so the chain is still
riding on the fresh-noise floor: the carried
error into bootstrap 5 (0.000757035) is 80.7
percent of the fifth total, and the increment grew
even though the carried error is only 1.11x the
carried error into bootstrap 4.

Chain-advance check: all four chained steps sit
within 1e-6 of the previous bootstrap's total
(second diff +5.47e-08, third diff +3.80e-08,
fourth diff -2.71e-08, fifth diff +4.25e-08), and the fifth step's
mis-chain test does not apply (the fourth and third
totals sit only 0.0000771 apart, below the 1e-4
discriminator), so the fifth step is judged on its
input-is-previous-output check alone, which passes
at +4.25e-08, so each
chained step demonstrably took the previous
bootstrap's output as its input. The check is run
live in the demo and cross-checked against the
record the staged driver wrote at build time; a
failure refuses to report the numbers.
The Round 179 sixteenth bootstrap was
mis-chained (its block re-ran the exhaustion on
the fourteenth output instead of the fifteenth);
its shipped value is flagged mis-chained and is
never used as a chain input.

Staged numbers. One bootstrap takes ~40-135 s on
this machine at these moduli, so the 6 bootstraps
below took 325.9 s live, over the ~5
minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged.py`` (Round 186 workspace,
ckks_delta27_fifth/), whose output
``ckks_fifth_bootstrap_delta27_staged.json`` also
ships with this module, and
``ckks_fifth_bootstrap_delta27_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict,
the reproduction check, the fifth-bootstrap
analysis and the budget estimate live from the
staged errors, and returns in seconds. The staged
file records its seed, configuration and wall time;
the demo refuses to run if the staged file is
absent or its seed/bootstrap count do not match.
The demo also loads the Round 185 staged file
(parent-relative path, round_185 directory) and
checks the reproduced control, second, third and
fourth totals against it exactly. The control is
reproduced procedurally on each config's instance
(fresh x^4 band bootstrap at q_in = 4*DELTA).

Every number is one seed (151) and one input,
x = [0.5, -0.25, 0.4, 0.1]; per-bootstrap errors
are noisy per-seed measurements, not guarantees -
the 2**24 stall and the 2**26 overshoot together
show a single seed can move an increment ratio by
~40% in either direction, and the fourth increment
at 2**27 falling 75.9% while the 2**26 fourth
increment grew 135.0% is itself a two-seed, two
DELTA illustration of that spread, so the refresh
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
import time

from pathlib import Path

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
# staged driver (Round 186 workspace,
# ckks_delta27_fifth/).
STAGED_PATH = (Path(__file__).resolve().parent
               / "ckks_fifth_bootstrap_delta27_staged.json")
# Round 185 staged results, loaded with an explicit
# parent-relative path: the demo checks the reproduced
# control, second, third and fourth totals against them
# exactly. Never os.path.dirname(os.path.abspath(
# __file__)) for a cross-round load, that only reaches
# this module's own round dir.
STAGED_PATH_ROUND185 = (
    Path(__file__).resolve().parent.parent / "round_185"
    / "ckks_fourth_bootstrap_delta27_staged.json")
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
# Round 185 fourth bootstrap at DELTA 2**27, which the
# reproduction gate must match exactly.
ROUND185_FOURTH_BOOTSTRAP_X4 = 0.0007569928319066642
ROUND185_FOURTH_BOOTSTRAP_X8 = 5.969133634256524e-05
ROUND185_FOURTH_BOOTSTRAP_INCREMENT = 7.713814597800587e-05
ROUND185_PRE_FOURTH_BOOTSTRAP_X4 = 0.0006798546859286583
# Round 185 budget at the fourth-bootstrap pace:
# 119.82 refreshes remain, crossing projected near
# the 124th bootstrap (4 + 119.82).
ROUND185_REFRESHES_AT_FOURTH_PACE = 119.82407732133933
ROUND185_PROJECTED_CROSSING_BOOTSTRAP = 123.82407732133933
# Round 168 fifth bootstrap at DELTA 2**26, the
# cross-DELTA comparison for the fifth increment.
ROUND168_FIFTH_BOOTSTRAP_X4 = 0.0023484421496727838
ROUND168_FIFTH_BOOTSTRAP_X8 = 0.00029098243670035336
ROUND168_FIFTH_BOOTSTRAP_INCREMENT = 0.0008349992806427778
ROUND168_PRE_FIFTH_BOOTSTRAP_X4 = 0.001513442869030006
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
CONFIG_KEYS = (
    "e9_delta27_reproduction",
)
CHAIN_STEP_NAMES = (
    "second",
    "third",
    "fourth",
    "fifth",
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


def ckks_fifth_bootstrap_delta27_demo() -> dict:
    t0 = time.time()
    if not STAGED_PATH.exists():
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 186 workspace, "
            "ckks_delta27_fifth/), one bootstrap takes "
            "~40-135 s at these moduli, so the 5 bootstraps "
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
                "(missing control / first / second / third "
                "/ fourth / fifth bootstrap); re-run run_staged.py"
                % (key, STAGED_PATH))

    # ---- Round 185 staged file: the reproduction gate
    # loads it from the parent-relative round_185 path
    # and checks the reproduced control, second and
    # third totals against it exactly. ----
    if not STAGED_PATH_ROUND185.exists():
        raise RuntimeError(
            "Round 185 staged results not found at %s; "
            "the reproduction gate needs them"
            % STAGED_PATH_ROUND185)
    with open(STAGED_PATH_ROUND185) as f:
        staged_round185 = json.load(f)
    if staged_round185["seed"] != SEED:
        raise RuntimeError(
            "Round 185 staged results are for seed %r, "
            "not seed 151" % staged_round185.get("seed"))
    if (staged_round185.get("bootstraps_precomputed") != 5
            or "e9_delta27_reproduction" not in
            staged_round185.get("attempts", {})):
        raise RuntimeError(
            "Round 185 staged results at %s are "
            "incomplete" % STAGED_PATH_ROUND185)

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
    for vkey in ("e9_fifth_bootstrap_x8",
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
    second_err = att["x4_error_after_second_bootstrap"]
    third_err = att["x4_error_after_third_bootstrap"]
    fourth_err = att["x4_error_after_fourth_bootstrap"]
    second_err8 = att["x8_error_after_second_bootstrap"]
    third_err8 = att["x8_error_after_third_bootstrap"]
    fourth_err8 = att["x8_error_after_fourth_bootstrap"]
    fifth_err = att["x4_error_after_fifth_bootstrap"]
    fifth_err8 = att["x8_error_after_fifth_bootstrap"]
    carried4 = att["x4_error_before_fourth_bootstrap"]
    carried5 = att["x4_error_before_fifth_bootstrap"]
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
    # The reproduction check: e9_delta27_reproduction
    # must match Round 185 (same seed, same config,
    # one fresh instance per config, fixed RNG order
    # inside a config) through the fourth bootstrap.
    # The comparison is against the Round 185 staged
    # file itself, loaded from the parent-relative
    # round_185 path, and cross-checked against the
    # hardcoded Round 185 constants. It uses an
    # absolute tolerance of 1e-9, never exact equality:
    # computed floats can differ by ~1 ULP across
    # Python versions (3.12 Neumaier summation vs
    # 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12. Any drift above the tolerance is
    # machinery drift, and the demo refuses to report
    # the fourth-bootstrap numbers on drifted machinery.
    r185 = staged_round185["attempts"]["e9_delta27_reproduction"]
    reproduction = {
        "control_delta_vs_round185":
            att["control"]["stage1_x4_error"]
            - r185["control"]["stage1_x4_error"],
        "control_x8_delta_vs_round185":
            att["control"]["stage1_x8_error"]
            - r185["control"]["stage1_x8_error"],
        "first_scaled_back_delta_vs_round185":
            att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - r185["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "second_bootstrap_x4_delta_vs_round185":
            att["x4_error_after_second_bootstrap"]
            - r185["x4_error_after_second_bootstrap"],
        "second_bootstrap_x8_delta_vs_round185":
            att["x8_error_after_second_bootstrap"]
            - r185["x8_error_after_second_bootstrap"],
        "second_bootstrap_increment_delta_vs_round185":
            att["second_bootstrap_added_error"]
            - r185["second_bootstrap_added_error"],
        "third_bootstrap_x4_delta_vs_round185":
            att["x4_error_after_third_bootstrap"]
            - r185["x4_error_after_third_bootstrap"],
        "third_bootstrap_x8_delta_vs_round185":
            att["x8_error_after_third_bootstrap"]
            - r185["x8_error_after_third_bootstrap"],
        "third_bootstrap_increment_delta_vs_round185":
            att["third_bootstrap_added_error"]
            - r185["third_bootstrap_added_error"],
        "third_bootstrap_x4_delta_vs_round184_constant":
            att["x4_error_after_third_bootstrap"]
            - ROUND184_THIRD_BOOTSTRAP_X4,
        "third_bootstrap_x8_delta_vs_round184_constant":
            att["x8_error_after_third_bootstrap"]
            - ROUND184_THIRD_BOOTSTRAP_X8,
        "third_bootstrap_increment_delta_vs_round184_constant":
            att["third_bootstrap_added_error"]
            - ROUND184_THIRD_BOOTSTRAP_INCREMENT,
        "fourth_bootstrap_x4_delta_vs_round185":
            att["x4_error_after_fourth_bootstrap"]
            - r185["x4_error_after_fourth_bootstrap"],
        "fourth_bootstrap_x8_delta_vs_round185":
            att["x8_error_after_fourth_bootstrap"]
            - r185["x8_error_after_fourth_bootstrap"],
        "fourth_bootstrap_increment_delta_vs_round185":
            att["fourth_bootstrap_added_error"]
            - r185["fourth_bootstrap_added_error"],
        "fourth_bootstrap_x4_delta_vs_round185_constant":
            att["x4_error_after_fourth_bootstrap"]
            - ROUND185_FOURTH_BOOTSTRAP_X4,
        "fourth_bootstrap_x8_delta_vs_round185_constant":
            att["x8_error_after_fourth_bootstrap"]
            - ROUND185_FOURTH_BOOTSTRAP_X8,
        "fourth_bootstrap_increment_delta_vs_round185_constant":
            att["fourth_bootstrap_added_error"]
            - ROUND185_FOURTH_BOOTSTRAP_INCREMENT,
        "reproduces_round185_within_tolerance": (
            abs(att["control"]["stage1_x4_error"]
                - r185["control"]["stage1_x4_error"])
            <= FLOAT_TOLERANCE
            and abs(att["control"]["stage1_x8_error"]
                    - r185["control"]["stage1_x8_error"])
            <= FLOAT_TOLERANCE
            and abs(att["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - r185["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_second_bootstrap"]
                    - r185["x4_error_after_second_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_second_bootstrap"]
                    - r185["x8_error_after_second_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["second_bootstrap_added_error"]
                    - r185["second_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_third_bootstrap"]
                    - r185["x4_error_after_third_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_third_bootstrap"]
                    - r185["x8_error_after_third_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["third_bootstrap_added_error"]
                    - r185["third_bootstrap_added_error"])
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
                    - r185["x4_error_after_fourth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - r185["x8_error_after_fourth_bootstrap"])
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - r185["fourth_bootstrap_added_error"])
            <= FLOAT_TOLERANCE
            and abs(att["x4_error_after_fourth_bootstrap"]
                    - ROUND185_FOURTH_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(att["x8_error_after_fourth_bootstrap"]
                    - ROUND185_FOURTH_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(att["fourth_bootstrap_added_error"]
                    - ROUND185_FOURTH_BOOTSTRAP_INCREMENT)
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
                "control_delta_vs_round185",
                "control_x8_delta_vs_round185",
                "first_scaled_back_delta_vs_round185",
                "second_bootstrap_x4_delta_vs_round185",
                "second_bootstrap_x8_delta_vs_round185",
                "second_bootstrap_increment_delta_vs_round185",
                "third_bootstrap_x4_delta_vs_round185",
                "third_bootstrap_x8_delta_vs_round185",
                "third_bootstrap_increment_delta_vs_round185",
                "third_bootstrap_x4_delta_vs_round184_constant",
                "third_bootstrap_x8_delta_vs_round184_constant",
                "third_bootstrap_increment_delta_vs_round184_constant",
                "fourth_bootstrap_x4_delta_vs_round185",
                "fourth_bootstrap_x8_delta_vs_round185",
                "fourth_bootstrap_increment_delta_vs_round185",
                "fourth_bootstrap_x4_delta_vs_round185_constant",
                "fourth_bootstrap_x8_delta_vs_round185_constant",
                "fourth_bootstrap_increment_delta_vs_round185_constant")):
        raise RuntimeError(
            "e9_delta27_reproduction drifted from Round 185 "
            "by more than %g: %r; the machinery changed, "
            "do not trust the fifth-bootstrap numbers" % (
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
            "13.5%% while the DELTA 2**26 third increment "
            "fell 58.7%% is exactly the kind of "
            "single-seed spread the 2**24 stall and the "
            "2**26 overshoot warned about - one seed can "
            "move an increment ratio by ~40%%, so the "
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
            "move an increment ratio by ~40%%, so the "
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
            "move an increment ratio by ~40%%, so the "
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
    # ---- Budget implication: how many more refreshes
    # to the 0.01 usable bar at the measured DELTA 2**27
    # fifth-bootstrap pace, against the fourth-bootstrap
    # pace Round 185 reported and the third-bootstrap
    # pace Round 184 reported. The estimator is linear:
    # the headroom past the fifth bootstrap divided by
    # the measured fifth increment. At DELTA 2**26 the
    # same estimator said 16.2 refreshes and the actual
    # crossing came at the 16th refresh after the
    # second (the eighteenth bootstrap on seed 152),
    # so the estimator is calibrated on the one run
    # that exists - but increments grow along a chain
    # (at DELTA 2**26 the seventeenth increment ran
    # 1.67x the second), so the linear number is an
    # optimistic upper bound and the true crossing
    # comes earlier.
    headroom_5 = USABLE - fifth_err
    refreshes_5 = headroom_5 / fifth_incr
    headroom_4 = USABLE - fourth_err
    refreshes_4 = headroom_4 / fourth_incr
    headroom_3 = USABLE - third_err
    refreshes_3 = headroom_3 / third_incr
    budget = {
        "usable_bar": USABLE,
        "delta_2_27_fifth_bootstrap_total": fifth_err,
        "delta_2_27_headroom_to_bar": headroom_5,
        "delta_2_27_fifth_increment": fifth_incr,
        "delta_2_27_refreshes_remaining_at_fifth_pace":
            refreshes_5,
        "delta_2_27_projected_crossing_bootstrap":
            5 + refreshes_5,
        "delta_2_27_fourth_bootstrap_total": fourth_err,
        "delta_2_27_headroom_at_fourth_bootstrap":
            headroom_4,
        "delta_2_27_fourth_increment": fourth_incr,
        "delta_2_27_refreshes_remaining_at_fourth_pace":
            refreshes_4,
        "delta_2_27_round185_refreshes_at_fourth_pace":
            ROUND185_REFRESHES_AT_FOURTH_PACE,
        "delta_2_27_round185_projected_crossing_bootstrap":
            ROUND185_PROJECTED_CROSSING_BOOTSTRAP,
        "delta_2_27_third_bootstrap_total": third_err,
        "delta_2_27_headroom_at_third_bootstrap":
            headroom_3,
        "delta_2_27_third_increment": third_incr,
        "delta_2_27_refreshes_remaining_at_third_pace":
            refreshes_3,
        "delta_2_27_round184_refreshes_at_third_pace":
            ROUND184_REFRESHES_AT_THIRD_PACE,
        "delta_2_27_round184_projected_crossing_bootstrap":
            ROUND184_PROJECTED_CROSSING_BOOTSTRAP,
        "delta_2_27_refreshes_change_vs_fourth_pace":
            refreshes_5 - refreshes_4,
        "delta_2_27_crossing_moved_by_bootstrap":
            (5 + refreshes_5)
            - ROUND185_PROJECTED_CROSSING_BOOTSTRAP,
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
            refreshes_5 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
        "runway_holds_at_fourth_pace":
            refreshes_5 >= refreshes_4,
        "caveat": (
            "one seed (151), one input, and a linear "
            "pace: the 2**24 stall and the 2**26 "
            "overshoot show one seed can move an "
            "increment ratio by ~40%%, and the chained "
            "increments at DELTA 2**26 grew past the "
            "second-bootstrap pace by the seventeenth "
            "bootstrap. The %.1f-refresh figure is the "
            "runway at the fifth-bootstrap pace, not a "
            "crossing prediction - the chained run itself "
            "is the check that settles it"
            % refreshes_5),
    }
    if refreshes_5 >= refreshes_4:
        budget["verdict"] = (
            "YES, at the fourth-bootstrap pace and better: at "
            "the measured fifth-bootstrap pace the 0.01 "
            "bar sits %.1f refreshes past the fifth "
            "bootstrap (headroom %.4g over a +%.4g "
            "increment), against %.1f refreshes at the "
            "fourth-bootstrap pace - the runway GREW by "
            "%.1f refreshes (%.1f%%) once the fifth "
            "increment was measured, and the crossing "
            "moved later from near the 124th bootstrap "
            "to near the %.0fth. The higher DELTA still "
            "buys refreshes: %.1f at the fifth pace is "
            "still %.2fx the DELTA 2**26 actual run "
            "(%d refreshes after the second on seed 152, "
            "crossing at the %dth bootstrap, x4 %.4g; "
            "%dth on seed 151, x4 %.4g), and the fifth "
            "total (%.4g) is %.3fx the DELTA 2**26 fifth "
            "total (%.4g). But the number is an "
            "optimistic upper bound: increments grow along "
            "a chain, at DELTA 2**26 the seventeenth "
            "increment ran 1.67x the second, so the true "
            "DELTA 2**27 crossing comes earlier than the "
            "%.0fth - the fifth probe says the higher "
            "DELTA buys far more headroom than the fourth "
            "pace suggested, but one seed can move an "
            "increment ratio by ~40%%, so it does not say "
            "the run reaches %.0f refreshes"
            % (refreshes_5, headroom_5, fifth_incr,
               refreshes_4,
               refreshes_5 - refreshes_4,
               100 * (refreshes_5 - refreshes_4) / refreshes_4,
               5 + refreshes_5,
               refreshes_5,
               refreshes_5 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
               ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
               ROUND182_CROSSING_BOOTSTRAP_SEED152,
               ROUND182_CROSSING_X4_SEED152,
               ROUND183_CROSSING_BOOTSTRAP_SEED151,
               ROUND183_CROSSING_X4_SEED151,
               fifth_err,
               fifth_err / ROUND168_FIFTH_BOOTSTRAP_X4,
               ROUND168_FIFTH_BOOTSTRAP_X4,
               5 + refreshes_5,
               refreshes_5))
    else:
        budget["verdict"] = (
            "NO, not at the fourth-bootstrap pace: at "
            "the measured fifth-bootstrap pace the 0.01 "
            "bar sits %.1f refreshes past the fifth "
            "bootstrap (headroom %.4g over a +%.4g "
            "increment), against %.1f refreshes at the "
            "fourth-bootstrap pace - the runway SHRANK "
            "by %.1f refreshes (%.1f%%) once the fifth "
            "increment was measured, and the crossing "
            "moved earlier from near the 124th bootstrap "
            "to near the %.0fth. The higher DELTA still "
            "buys refreshes: %.1f at the fifth pace is "
            "still %.2fx the DELTA 2**26 actual run "
            "(%d refreshes after the second on seed 152, "
            "crossing at the %dth bootstrap, x4 %.4g; "
            "%dth on seed 151, x4 %.4g), and the fifth "
            "total (%.4g) is %.3fx the DELTA 2**26 fifth "
            "total (%.4g). But the number is an "
            "optimistic upper bound twice over: "
            "increments grow along a chain, at DELTA "
            "2**26 the seventeenth increment ran 1.67x "
            "the second, and the fifth increment here "
            "already %s %.1f%% vs the fourth, so the "
            "true DELTA 2**27 crossing comes earlier "
            "than the %.0fth - the probe says the "
            "higher DELTA roughly doubles the headroom, "
            "it does not say the run reaches %.0f refreshes"
            % (refreshes_5, headroom_5, fifth_incr,
               refreshes_4,
               refreshes_4 - refreshes_5,
               100 * (refreshes_4 - refreshes_5) / refreshes_4,
               5 + refreshes_5,
               refreshes_5,
               refreshes_5 / (ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2),
               ROUND182_CROSSING_BOOTSTRAP_SEED152 - 2,
               ROUND182_CROSSING_BOOTSTRAP_SEED152,
               ROUND182_CROSSING_X4_SEED152,
               ROUND183_CROSSING_BOOTSTRAP_SEED151,
               ROUND183_CROSSING_X4_SEED151,
               fifth_err,
               fifth_err / ROUND168_FIFTH_BOOTSTRAP_X4,
               ROUND168_FIFTH_BOOTSTRAP_X4,
               fifth_change_word.lower(),
               abs(fifth_change_percent),
               5 + refreshes_5,
               refreshes_5))
    # The chained-increment series so far at DELTA
    # 2**27: the second, third and fourth bootstraps'
    # increments, against the DELTA 2**26 series.
    chained_series = {
        "second_bootstrap_increment_delta_2_27": second_incr,
        "third_bootstrap_increment_delta_2_27": third_incr,
        "fourth_bootstrap_increment_delta_2_27": fourth_incr,
        "fifth_bootstrap_increment_delta_2_27": fifth_incr,
        "fourth_increment_ratio_vs_third_delta_2_27":
            fourth_incr / third_incr,
        "fifth_increment_ratio_vs_fourth_delta_2_27":
            fifth_incr / fourth_incr,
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
        "fourth_increment_ratio_vs_third_delta_2_26":
            ROUND167_FOURTH_BOOTSTRAP_INCREMENT
            / ROUND166_THIRD_BOOTSTRAP_INCREMENT,
        "fifth_increment_ratio_vs_fourth_delta_2_26":
            ROUND168_FIFTH_BOOTSTRAP_INCREMENT
            / ROUND167_FOURTH_BOOTSTRAP_INCREMENT,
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
    }
    fifth_survives = (fifth_err < USABLE
                      and fifth_err <= SURVIVE_FRACTION * X4_MAX)
    fifth_survival_phrase = (
        "the fifth bootstrap survives both bars on "
        "x^4 at %.4g (usable margin %.4g, relative "
        "margin %.4g), so the chained path is still "
        "viable after five refreshes"
        % (fifth_err, USABLE - fifth_err,
           SURVIVE_FRACTION * X4_MAX - fifth_err)
        if fifth_survives else
        "the fifth bootstrap FAILS the 0.01 usable bar "
        "on x^4 at %.4g (over by %.4g), so the chained "
        "path has crossed the usable bar at the fifth "
        "refresh"
        % (fifth_err, fifth_err - USABLE))
    if fifth_incr > ROUND183_E9_BOOTSTRAP2_OWN_NOISE:
        own_noise_clause = (
            "the fifth increment now exceeds "
            "bootstrap-2's own fresh noise, so the "
            "remaining error is chained-path noise, not "
            "scale")
    else:
        own_noise_clause = (
            "the fifth increment sits BELOW "
            "bootstrap-2's own fresh noise (%.3fx), so the "
            "chain is riding on the fresh-noise floor "
            "again and the remaining error is carried "
            "error, not fresh noise"
            % (fifth_incr
               / ROUND183_E9_BOOTSTRAP2_OWN_NOISE))
    next_lever = {
        "lever": (
            "multi-seed spread of the 2**27 fifth "
            "increment, then a sixth-bootstrap probe on "
            "the clean DELTA 2**27 chained path"),
        "why": (
            "%s - and x^8 survives its relative bar "
            "(ratio %.4f vs %.4f, ~%.1f%% of the bar "
            "left), so x^8 is not the near-term limit. "
            "But the fifth increment %s %.1f%% vs the "
            "fourth (ratio %.3f), against the fourth "
            "increment having FELL 75.9%% vs the third, "
            "and it sits at %.3fx bootstrap-2's own fresh "
            "noise (%.4g vs %.4g) - before a sixth "
            "bootstrap is trusted, the multi-seed "
            "spread must settle whether the fifth "
            "increment (%.4g) is seed luck or the real "
            "chained behaviour at 2**27, and the sixth "
            "bootstrap then tests whether the increment "
            "keeps falling or turns up again the way the "
            "2**26 increments grew along the chain"
            % (fifth_survival_phrase,
               fifth_err8 / X8_MAX, SURVIVE_FRACTION,
               100 * (SURVIVE_FRACTION * X8_MAX - fifth_err8)
               / (SURVIVE_FRACTION * X8_MAX),
               fifth_change_word.lower(),
               abs(fifth_change_percent),
               fifth_incr / fourth_incr,
               fifth_incr / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               fifth_incr, ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
               fifth_incr)),
        "checks_that_must_hold": [
            "multi-seed spread re-runs the e9 config at "
            "2-3 further seeds and reports the fourth and "
            "fifth increment ranges, not single points",
            "sixth bootstrap starts from the fifth "
            "output (total %.4g), exhausted to "
            "DELTA before the refresh, and reports x^8 "
            "first - it grew %.3fx at the fifth step, "
            "against %.3fx for x^4"
            % (fifth_err, fifth_err8 / fourth_err8,
               fifth_err / fourth_err),
            "the chain-advance check runs on every chained "
            "step (tolerance 1e-6, mis-chain discriminator "
            "1e-4) and refuses to report on a failure",
        ],
        "caveat": (
            "the fifth total is still one seed (151) - "
            "the fifth increment %s %.1f%% while the "
            "DELTA 2**26 fifth increment grew %.1f%% "
            "vs its fourth, and the 2**24 stall shows one "
            "seed can move the increment ratio by ~40%%, "
            "so the fifth increment could be partly seed "
            "luck; the seed spread settles that before any "
            "sixth-bootstrap total is trusted"
            % (fifth_change_word.lower(),
               abs(fifth_change_percent),
               100 * (ROUND168_FIFTH_BOOTSTRAP_INCREMENT
                      / ROUND167_FOURTH_BOOTSTRAP_INCREMENT - 1))),
        "closed_lever": (
            "the flat fourth-bootstrap pace as a budget "
            "for the DELTA 2**27 run: the fifth increment "
            "already moved the runway from 119.8 refreshes "
            "to %.1f, so the fourth-pace budget is closed "
            "as a planning number - budget every next probe "
            "on the latest measured pace, not on the "
            "fourth-bootstrap pace. Blind DELTA doubling "
            "past 2**27 as the main lever stays closed "
            "too: %s"
            % (refreshes_5, own_noise_clause)),
    }
    runway_phrase = (
        "the runway not only holds at the fourth pace, it grows"
        if refreshes_5 >= refreshes_4 else
        "the runway does NOT hold at the fourth pace")
    conclusion = (
        "Control reproduction: e9_delta27_reproduction "
        "matches Round 185 (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g, third x4 %.4g, x8 %.4g, "
        "increment %+.4g, fourth x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the fifth-bootstrap numbers "
        "are measured on unchanged machinery. Fifth "
        "bootstrap at DELTA 2**27 (modulus 2**4590, 574 "
        "limbs, q_in 2**27): x^4 %.4g (increment %+.4g "
        "over the fourth-bootstrap total %.4g), x^8 "
        "%.4g - MEETS the 0.01 usable bar by %.4g and "
        "the relative bar (<= %.4g) by %.4g on x^4, "
        "and survives the relative bar on x^8 "
        "(ratio %.4f vs the %.4f bar, "
        "~%.1f%% of the bar left). The fifth increment "
        "%s %.1f%% vs the fourth (+%.4g -> +%.4g, "
        "ratio %.3f), the same direction as DELTA 2**26 (ratio 1.506), and it is %.1f%% of "
        "bootstrap-2's own fresh noise (%.4g) - the chained fifth step now adds less than a fresh bootstrap would. The carried error is now "
        "%.1f%% of the fifth total. Budget: %.1f "
        "refreshes remain to the 0.01 bar at the fifth "
        "pace (vs %.1f at the fourth pace), crossing "
        "projected near the %.0fth bootstrap (vs near "
        "the 124th) - %s, but the higher DELTA still buys "
        "refreshes against the DELTA 2**26 actual "
        "crossings (18th seed 152, 19th seed 151). "
        "Chain-advance check passes on all four chained "
        "steps (second diff %.3g, third diff %.3g, "
        "fourth diff %.3g, fifth diff %.3g, tolerance %g; fifth-step "
        "mis-chain test not applicable (fourth and third "
        "totals 0.0000771 apart, below the discriminator), "
        "input-is-previous-output check passed). Next "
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
           FLOAT_TOLERANCE,
           fifth_err, fifth_incr, fourth_err,
           fifth_err8,
           USABLE - fifth_err,
           SURVIVE_FRACTION * X4_MAX,
           SURVIVE_FRACTION * X4_MAX - fifth_err,
           fifth_err8 / X8_MAX, SURVIVE_FRACTION,
           100 * (SURVIVE_FRACTION * X8_MAX - fifth_err8)
           / (SURVIVE_FRACTION * X8_MAX),
           fifth_change_word,
           abs(fifth_change_percent),
           fourth_incr, fifth_incr,
           fifth_incr / fourth_incr,
           100 * fifth_incr
           / ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
           ROUND183_E9_BOOTSTRAP2_OWN_NOISE,
           100 * carried5 / fifth_err,
           refreshes_5, refreshes_4,
           5 + refreshes_5,
           runway_phrase,
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["second"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["third"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["fourth"]["diff_vs_previous_bootstrap"],
           chain_advance["e9_delta27_reproduction"]["live"][
               "steps"]["fifth"]["diff_vs_previous_bootstrap"],
           CHAIN_ADVANCE_TOLERANCE,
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
        "chained_bootstrap_added_errors": increments,
        "inverse_delta_model_check": model_check,
        "reproduction_vs_round185": reproduction,
        "third_bootstrap_analysis": third_analysis,
        "fourth_bootstrap_analysis": fourth_analysis,
        "fifth_bootstrap_analysis": fifth_analysis,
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
            "round185_staged_path": str(STAGED_PATH_ROUND185),
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "bootstraps_precomputed": staged.get("bootstraps_precomputed"),
            "why_staged": staged.get("why_staged"),
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }


if __name__ == "__main__":
    _result = ckks_fifth_bootstrap_delta27_demo()
    print("seed %d, e9 fifth bootstrap x4 %.6g, x8 %.6g, "
          "increment %+.6g" % (
              _result["seed"],
              _result["attempts"]["e9_delta27_reproduction"][
                  "x4_error_after_fifth_bootstrap"],
              _result["attempts"]["e9_delta27_reproduction"][
                  "x8_error_after_fifth_bootstrap"],
              _result["fifth_bootstrap_added_error"]["fifth"]))
    print("fifth increment ratio vs fourth %.3f, refreshes "
          "remaining %.1f, chain-advance %s" % (
              _result["fifth_bootstrap_analysis"][
                  "fifth_increment_ratio_vs_fourth_increment"],
              _result["budget_to_usable_bar"][
                  "delta_2_27_refreshes_remaining_at_fifth_pace"],
              {k: v["all_pass"]
               for k, v in _result["chain_advance_check"].items()}))
    print("demo %.1fs" % _result["total_seconds"])
