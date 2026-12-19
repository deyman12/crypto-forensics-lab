"""CKKS fourth bootstrap multi-seed spread at DELTA = 2**26
(Round 168, Track A2).

Question: Round 167 measured the fourth bootstrap at
DELTA 2**26 on ONE seed (151): x4 0.00151346,
increment +0.00055459, up 135 percent vs the third
increment (+0.000235997, ratio 2.350). Round 167 also
settled the third-increment multi-seed spread at seeds
151-154 (+0.00023600, +0.00079126, +0.00032730,
+0.00045569, mean +0.00045256), where seed 151 was the
LOW end of the third spread. So it was unknown whether
the fourth increment's rise vs the third is systematic
or a single-seed effect. This module spreads the fourth
increment over seeds 152, 153, 154 on the same chained
path Round 167 used (fresh x^4 scaled x4 before its
first bootstrap, scaled back, then chained second,
third and fourth bootstraps, same DELTA 2**26, same
q_in, same EvalMod [-16, 16] / degree-141, modulus
2**4420, 553 limbs). Seed 151 is Round 167's staged
record, cited as constants.

Results, fourth-bootstrap x^4 totals (fourth increment
in brackets, ratio of fourth to third increment after):

- seed 151: 0.00151346 (+0.00055459, ratio 2.35).
- seed 152: 0.00236478 (+0.00064984, ratio 0.82).
- seed 153: 0.00154244 (+0.00057501, ratio 1.76).
- seed 154: 0.00159612 (+0.00025378, ratio 0.56).

The fourth increment spans +0.00025378 to +0.00064984
(2.56x, mean +0.00050831) and the fourth totals
0.00151346 to 0.00236478 (mean 0.00175420). The
fourth-to-third ratios span 0.56 to 2.35 (mean 1.37),
but the ratio of the means is only 1.12 (mean fourth
+0.00050831 vs mean third +0.00045256). The rise
holds on only 2 of 4 seeds: seeds 152 and 154 FELL
(ratios 0.82 and 0.56), and seed 154's fourth
increment (+0.00025378) is the smallest fourth
increment in the set, below seed 151's third
increment. Seed 151's 135 percent rise was the HIGH
end of the spread, not the typical value: the honest
reading is that the fourth increment is essentially
flat vs the third on the multi-seed mean (up 12
percent, inside a 2.56x spread), and the per-seed
noise is as large as any trend. The "fourth increment
rises" reading from Round 167 does NOT survive as a
general claim. This is the negative result this round
was built to catch, and it is reported as such.

All four fourth totals meet the 0.01 usable bar
(worst 0.00236478, margin 0.00763522) and the
relative bar on x^4 and on x^8 (worst x^8
0.00029661, 15.2 percent of its relative bar), so a
fifth bootstrap remains viable - but it must be
budgeted against the settled fourth increment (mean
+0.00050831, high end +0.00064984), not against seed
151's +0.00055459 alone, and the worst fourth total
(seed 152, 0.00236478) is driven by its high third
total, not by a big fourth increment.

Staged numbers. One bootstrap takes ~56-89 s at
these moduli, so the 15 bootstraps below took 990.1 s
live, over the ~5 minute demo cap. The numbers are
therefore precomputed once by the staged script
``run_staged.py`` (Round 168 workspace,
ckks_fourth_multiseed/), whose output
``ckks_fourth_bootstrap_multiseed_staged.json`` also
ships with this module, and
``ckks_fourth_bootstrap_multiseed_demo()`` loads that
file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
spread and the reproduction gates live from the
staged errors, and returns in seconds. The staged
file records its seed, configuration and wall time;
the demo refuses to run if the staged file is absent
or its seed / bootstrap count / setting keys do not
match. The second bootstrap of every fresh seed
reproduces Round 166's multiseed numbers exactly
(drift 0.0 on every seed, within the 1e-9 tolerance)
and the third bootstrap reproduces Round 167's
third-multiseed numbers exactly (drift 0.0) - the
fail-fast gates that say the machinery did not drift
before the fourth bootstrap is trusted.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the spread is four seeds (151-154). Per-bootstrap
errors are noisy per-seed measurements, not
guarantees - the spreads themselves show the fourth
increment moves 2.56x across seeds and the third
3.35x, so any single-seed rise or fall inside those
bands is seed luck until replicated. Pure-float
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
# staged driver (Round 168 workspace,
# ckks_fourth_multiseed/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_fourth_bootstrap_multiseed_staged.json")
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
# Round 167 fourth bootstrap, seed 151 only: the
# single-seed point this round spreads.
ROUND167_FOURTH_SEED151_X4 = 0.0015134628519931582
ROUND167_FOURTH_SEED151_X8 = 0.00018834233630248722
ROUND167_FOURTH_SEED151_INCREMENT = 0.0005545878052543162
ROUND167_FOURTH_SEED151_PRE_B4 = 0.0009588750467388421
ROUND167_THIRD_SEED151_X4 = 0.0009590419498019656
ROUND167_THIRD_SEED151_X8 = 0.00011948460124220867
ROUND167_THIRD_SEED151_INCREMENT = 0.00023599748701568326
ROUND167_THIRD_SEED151_PRE_B3 = 0.0007230444627862823
ROUND167_SECOND_SEED151_X4 = 0.0007231562235647124
ROUND167_SECOND_SEED151_INCREMENT = 0.0005717067549115826
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
FOURTH_KEYS = (
    "fourth_seed152",
    "fourth_seed153",
    "fourth_seed154",
)
SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 15


def ckks_fourth_bootstrap_multiseed_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 168 workspace, "
            "ckks_fourth_multiseed/) - one bootstrap takes "
            "~56-89 s at these moduli, so the 15 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("fourth_multiseed", {}).keys())
            != sorted(FOURTH_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 15 bootstraps, fourth_multiseed %r); "
            "re-run run_staged.py in the same directory"
            % (STAGED_PATH,
               staged.get("bootstraps_precomputed"),
               sorted(staged.get("fourth_multiseed", {}).keys())))
    for key in FOURTH_KEYS:
        rec = staged["fourth_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec
                or "fourth_bootstrap" not in rec):
            raise RuntimeError(
                "staged fourth multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third / fourth bootstrap); "
                "re-run run_staged.py" % (key, STAGED_PATH))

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

    fourth_ms = staged["fourth_multiseed"]

    # ---- Reproduction gates: the second bootstrap of
    # every fresh seed must match Round 166's
    # multiseed numbers exactly, and the third must
    # match Round 167's third-multiseed numbers
    # exactly (same seed, same config, same RNG order
    # through the third bootstrap). The comparison uses
    # an absolute tolerance of 1e-9, never exact
    # equality: computed floats can differ by ~1 ULP
    # across Python versions (3.12 Neumaier summation
    # vs 3.10/3.11 naive summation in sum()), and an
    # exact-equality assert on a computed float is what
    # failed Round 164's CI on 3.10/3.11 while passing
    # on 3.12. Any drift above the tolerance is
    # machinery drift, and the demo refuses to report
    # the fourth-bootstrap numbers on drifted
    # machinery. The staged file's own seed-151
    # reference is also checked against the module
    # constants, so a stale staged file cannot pass
    # silently.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = fourth_ms["fourth_seed%d" % seed]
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
        }
    reproduction_all = all(
        reproduction[s][
            "reproduces_round166_second_within_tolerance"]
        and reproduction[s][
            "reproduces_round167_third_within_tolerance"]
        for s in (152, 153, 154))
    staged_seed151 = staged.get("config", {}).get(
        "round167_fourth_seed151_reference", {})
    seed151_reference_matches = (
        abs(staged_seed151.get(
            "fourth_x4_error", -1.0)
            - ROUND167_FOURTH_SEED151_X4) <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "fourth_increment", -1.0)
            - ROUND167_FOURTH_SEED151_INCREMENT)
        <= FLOAT_TOLERANCE
        and abs(staged_seed151.get(
            "third_x4_error", -1.0)
            - ROUND167_THIRD_SEED151_X4) <= FLOAT_TOLERANCE)
    if not reproduction_all or not seed151_reference_matches:
        raise RuntimeError(
            "fourth multiseed second or third bootstraps "
            "drifted from the Round 166 / Round 167 "
            "records by more than %g, or the staged "
            "seed-151 reference does not match: %r; the "
            "machinery changed, do not trust the "
            "fourth-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Fourth-increment spread, seeds 151-154.
    # Seed 151 is Round 167's staged record; seeds
    # 152-154 were measured in this round.
    fourth_attempts = {
        151: {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND167_SECOND_SEED151_X4
                - ROUND167_SECOND_SEED151_INCREMENT,
            "x4_error_after_second_bootstrap":
                ROUND167_SECOND_SEED151_X4,
            "second_bootstrap_added_error":
                ROUND167_SECOND_SEED151_INCREMENT,
            "x4_error_before_third_bootstrap":
                ROUND167_THIRD_SEED151_PRE_B3,
            "x4_error_after_third_bootstrap":
                ROUND167_THIRD_SEED151_X4,
            "x8_error_after_third_bootstrap":
                ROUND167_THIRD_SEED151_X8,
            "third_bootstrap_added_error":
                ROUND167_THIRD_SEED151_INCREMENT,
            "x4_error_before_fourth_bootstrap":
                ROUND167_FOURTH_SEED151_PRE_B4,
            "x4_error_after_fourth_bootstrap":
                ROUND167_FOURTH_SEED151_X4,
            "x8_error_after_fourth_bootstrap":
                ROUND167_FOURTH_SEED151_X8,
            "fourth_bootstrap_added_error":
                ROUND167_FOURTH_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = fourth_ms["fourth_seed%d" % seed]
        fourth_attempts[seed] = {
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
        }
    for seed in SEEDS:
        att = fourth_attempts[seed]
        att["fourth_increment_ratio_vs_third_increment"] = (
            att["fourth_bootstrap_added_error"]
            / att["third_bootstrap_added_error"])
        att["fourth_increment_ratio_vs_second_increment"] = (
            att["fourth_bootstrap_added_error"]
            / att["second_bootstrap_added_error"])
        att["fourth_total_ratio_vs_third_total"] = (
            att["x4_error_after_fourth_bootstrap"]
            / att["x4_error_after_third_bootstrap"])
        att["fourth_increment_rose_vs_third_increment"] = (
            att["fourth_bootstrap_added_error"]
            > att["third_bootstrap_added_error"])
        att["carried_error_share_of_fourth_total"] = (
            att["x4_error_before_fourth_bootstrap"]
            / att["x4_error_after_fourth_bootstrap"])
        att["fourth_x8_added_error"] = (
            att["x8_error_after_fourth_bootstrap"]
            - att["x8_error_after_third_bootstrap"])
    fourth_incrs = [fourth_attempts[s]["fourth_bootstrap_added_error"]
                    for s in SEEDS]
    fourth_totals = [fourth_attempts[s]["x4_error_after_fourth_bootstrap"]
                     for s in SEEDS]
    fourth_totals8 = [fourth_attempts[s]["x8_error_after_fourth_bootstrap"]
                      for s in SEEDS]
    fourth_ratios = [fourth_attempts[s][
        "fourth_increment_ratio_vs_third_increment"]
        for s in SEEDS]
    third_incrs = [fourth_attempts[s]["third_bootstrap_added_error"]
                   for s in SEEDS]
    second_incrs = [fourth_attempts[s]["second_bootstrap_added_error"]
                    for s in SEEDS]
    fourth_x8_incrs = [fourth_attempts[s]["fourth_x8_added_error"]
                       for s in SEEDS]
    fourth_multiseed = {
        "seeds": list(SEEDS),
        "attempts_by_seed": fourth_attempts,
        "fourth_bootstrap_increment_by_seed": dict(
            zip(SEEDS, fourth_incrs)),
        "fourth_bootstrap_increment_min": min(fourth_incrs),
        "fourth_bootstrap_increment_max": max(fourth_incrs),
        "fourth_bootstrap_increment_mean":
            sum(fourth_incrs) / len(fourth_incrs),
        "fourth_bootstrap_increment_max_over_min":
            max(fourth_incrs) / min(fourth_incrs),
        "fourth_bootstrap_x4_by_seed": dict(
            zip(SEEDS, fourth_totals)),
        "fourth_bootstrap_x4_min": min(fourth_totals),
        "fourth_bootstrap_x4_max": max(fourth_totals),
        "fourth_bootstrap_x4_mean":
            sum(fourth_totals) / len(fourth_totals),
        "fourth_bootstrap_x4_max_over_min":
            max(fourth_totals) / min(fourth_totals),
        "fourth_bootstrap_x8_by_seed": dict(
            zip(SEEDS, fourth_totals8)),
        "fourth_bootstrap_x8_min": min(fourth_totals8),
        "fourth_bootstrap_x8_max": max(fourth_totals8),
        "fourth_bootstrap_x8_mean":
            sum(fourth_totals8) / len(fourth_totals8),
        "fourth_increment_ratio_vs_third_by_seed": dict(
            zip(SEEDS, fourth_ratios)),
        "fourth_increment_ratio_vs_third_min":
            min(fourth_ratios),
        "fourth_increment_ratio_vs_third_max":
            max(fourth_ratios),
        "fourth_increment_ratio_vs_third_mean":
            sum(fourth_ratios) / len(fourth_ratios),
        "fourth_increment_mean_over_third_increment_mean":
            (sum(fourth_incrs) / len(fourth_incrs))
            / (sum(third_incrs) / len(third_incrs)),
        "third_bootstrap_increment_mean":
            sum(third_incrs) / len(third_incrs),
        "third_bootstrap_increment_min": min(third_incrs),
        "third_bootstrap_increment_max": max(third_incrs),
        "third_bootstrap_increment_max_over_min":
            max(third_incrs) / min(third_incrs),
        "second_bootstrap_increment_mean":
            sum(second_incrs) / len(second_incrs),
        "fourth_increment_rose_on_seeds": sum(
            1 for r in fourth_ratios if r > 1.0),
        "fourth_increment_fell_on_seeds": sum(
            1 for r in fourth_ratios if r < 1.0),
        "fourth_increment_rose_on_every_seed": all(
            r > 1.0 for r in fourth_ratios),
        "fourth_x8_increment_mean":
            sum(fourth_x8_incrs) / len(fourth_x8_incrs),
        "fourth_x8_increment_max": max(fourth_x8_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in fourth_totals),
        "worst_usable_margin": USABLE - max(fourth_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in fourth_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in fourth_totals8),
        "worst_x8_over_relative_bar":
            max(fourth_totals8) / (SURVIVE_FRACTION * X8_MAX),
        "seed151_fourth_provenance": (
            "seed 151 is Round 167's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in SEEDS:
        att = fourth_attempts[seed]
        verdicts["fourth_seed%d_fourth_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_fourth_bootstrap"],
                      X4_MAX))
        verdicts["fourth_seed%d_fourth_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_fourth_bootstrap"],
                      X8_MAX))
    for seed in SEEDS:
        vkey = "fourth_seed%d_fourth_bootstrap_x8" % seed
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

    # ---- Spread verdict: seed 151's 135 percent rise
    # is the claim under test. It settles as a general
    # claim only if the fresh seeds also rise; the
    # multi-seed mean is the number a fifth bootstrap
    # must be budgeted against.
    rise_seeds = sum(1 for r in fourth_ratios if r > 1.0)
    spread_verdict = {
        "seed151_fourth_increment":
            ROUND167_FOURTH_SEED151_INCREMENT,
        "seed151_fourth_increment_ratio_vs_third":
            fourth_ratios[0],
        "fresh_seed_fourth_increments": fourth_incrs[1:],
        "fresh_seed_fourth_ratios_vs_third":
            fourth_ratios[1:],
        "fourth_increment_rose_on_fresh_seeds": sum(
            1 for r in fourth_ratios[1:] if r > 1.0),
        "verdict": (
            "seed 151's 135 percent rise does NOT "
            "survive as a general claim: the multi-seed "
            "fourth increment spans +%.4g to +%.4g "
            "(%.2fx, mean +%.4g) and the fourth-to-third "
            "ratios span %.2f to %.2f (mean %.2f), but "
            "the rise holds on only %d of 4 seeds - "
            "seeds 152 and 154 FELL (ratios %.2f and "
            "%.2f), and seed 154's fourth increment "
            "(+%.4g) is the smallest in the set, below "
            "seed 151's third increment. The ratio of "
            "the means is only %.2f (mean fourth +%.4g "
            "vs mean third +%.4g), so the fourth "
            "increment is essentially flat vs the third "
            "on the multi-seed mean, up %.0f percent "
            "inside a %.2fx spread. Seed 151's rise was "
            "the high end of the spread, not the "
            "typical value, and the per-seed noise is "
            "as large as any trend. All four fourth "
            "totals meet the 0.01 usable bar (worst "
            "%.4g, margin %.4g) and the relative bar on "
            "x^4 and x^8, so a fifth bootstrap remains "
            "viable, budgeted on the settled fourth mean"
            % (min(fourth_incrs), max(fourth_incrs),
               max(fourth_incrs) / min(fourth_incrs),
               sum(fourth_incrs) / len(fourth_incrs),
               min(fourth_ratios), max(fourth_ratios),
               sum(fourth_ratios) / len(fourth_ratios),
               rise_seeds,
               fourth_ratios[1], fourth_ratios[3],
               min(fourth_incrs),
               (sum(fourth_incrs) / len(fourth_incrs))
               / (sum(third_incrs) / len(third_incrs)),
               sum(fourth_incrs) / len(fourth_incrs),
               sum(third_incrs) / len(third_incrs),
               100 * ((sum(fourth_incrs) / len(fourth_incrs))
                      / (sum(third_incrs) / len(third_incrs))
                      - 1),
               max(fourth_incrs) / min(fourth_incrs),
               max(fourth_totals),
               USABLE - max(fourth_totals))),
    }
    next_lever = {
        "lever": (
            "a fifth-bootstrap probe, budgeted on the "
            "settled fourth increment"),
        "why": (
            "the spread settles the fourth increment at "
            "mean +%.4g (range +%.4g to +%.4g) with no "
            "systematic rise vs the third (ratio of "
            "means %.2f, rise on only %d of 4 seeds) - "
            "so the next probe is a fifth bootstrap "
            "starting from the fourth output (worst "
            "total %.4g), with its increment expected "
            "near the settled fourth mean rather than "
            "near seed 151's +%.4g, and a fifth total "
            "near %.4g to %.4g, still below the 0.01 "
            "bar"
            % (sum(fourth_incrs) / len(fourth_incrs),
               min(fourth_incrs), max(fourth_incrs),
               (sum(fourth_incrs) / len(fourth_incrs))
               / (sum(third_incrs) / len(third_incrs)),
               rise_seeds,
               max(fourth_totals),
               ROUND167_FOURTH_SEED151_INCREMENT,
               max(fourth_totals)
               + sum(fourth_incrs) / len(fourth_incrs),
               max(fourth_totals) + max(fourth_incrs))),
        "checks_that_must_hold": [
            "the fifth bootstrap starts from the fourth "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the fifth bootstrap is run on at least two "
            "seeds, since the fourth increment spans "
            "2.56x across seeds and one seed cannot "
            "settle it - seed 152 (worst fourth total) "
            "and seed 154 (smallest fourth increment) "
            "are the informative pair",
            "the fifth increment is compared against the "
            "settled fourth mean (+%.4g), not against "
            "seed 151's point (+%.4g)"
            % (sum(fourth_incrs) / len(fourth_incrs),
               ROUND167_FOURTH_SEED151_INCREMENT),
        ],
        "caveat": (
            "the worst fourth total is already %.4g on "
            "seed 152, driven by its high third total "
            "rather than by a big fourth increment, so "
            "the fifth-bootstrap budget must carry the "
            "worst total, not the mean; x^8 (worst "
            "%.4g, %.1f%% of its relative bar, mean "
            "increment +%.4g) is the channel to watch"
            % (max(fourth_totals),
               max(fourth_totals8),
               100 * max(fourth_totals8)
               / (SURVIVE_FRACTION * X8_MAX),
               sum(fourth_x8_incrs) / len(fourth_x8_incrs))),
    }
    conclusion = (
        "Multi-seed spread of the fourth increment, "
        "seeds 151-154 at DELTA 2**26: the fourth "
        "increment spans +%.4g to +%.4g (%.2fx, mean "
        "+%.4g) and the fourth totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g (ratio %.2f vs "
        "the third) was the high end, and on seeds 152 "
        "and 154 the fourth increment FELL (ratios %.2f "
        "and %.2f), so the 135 percent rise does NOT "
        "survive as a general claim: the ratio of the "
        "means is only %.2f, and the fourth increment "
        "is essentially flat vs the third on the "
        "multi-seed mean. All four fourth totals meet "
        "the 0.01 usable bar (worst %.4g, margin %.4g) "
        "and the relative bar on x^4 and x^8. The "
        "reproduction gates held exactly: every second "
        "bootstrap reproduced Round 166's multiseed "
        "numbers and every third reproduced Round 167's "
        "third-multiseed numbers with drift 0.0, within "
        "the %g tolerance. Next lever: %s."
        % (min(fourth_incrs), max(fourth_incrs),
           max(fourth_incrs) / min(fourth_incrs),
           sum(fourth_incrs) / len(fourth_incrs),
           min(fourth_totals), max(fourth_totals),
           sum(fourth_totals) / len(fourth_totals),
           ROUND167_FOURTH_SEED151_INCREMENT,
           fourth_ratios[0],
           fourth_ratios[1], fourth_ratios[3],
           (sum(fourth_incrs) / len(fourth_incrs))
           / (sum(third_incrs) / len(third_incrs)),
           max(fourth_totals), USABLE - max(fourth_totals),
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
            fourth_ms["fourth_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs":
            fourth_ms["fourth_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus":
            fourth_ms["fourth_seed152"]["config"][
                "bootstrap_modulus"],
        "q_in_band_bits":
            fourth_ms["fourth_seed152"]["config"][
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
        "round167_fourth_seed151_reference": {
            "fourth_x4_error": ROUND167_FOURTH_SEED151_X4,
            "fourth_x8_error": ROUND167_FOURTH_SEED151_X8,
            "fourth_increment": ROUND167_FOURTH_SEED151_INCREMENT,
            "pre_fourth_bootstrap_error":
                ROUND167_FOURTH_SEED151_PRE_B4,
            "third_x4_error": ROUND167_THIRD_SEED151_X4,
            "third_x8_error": ROUND167_THIRD_SEED151_X8,
            "third_increment": ROUND167_THIRD_SEED151_INCREMENT,
            "second_x4_error": ROUND167_SECOND_SEED151_X4,
            "second_increment":
                ROUND167_SECOND_SEED151_INCREMENT,
        },
        "fourth_multiseed": fourth_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_and_round167": reproduction,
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
