"""CKKS EvalMod replication: d141-vs-d161 on the bigger modulus at
seeds 152-154, plus the multi-seed spread of the third increment
at DELTA = 2**26 (Round 167, Track A2).

Question: Round 166 left two single-draw claims standing.
First, on ONE seed-151 instance with the bigger bootstrap
modulus (2**4940), degree-161 EvalMod beat the standard
degree-141 by 2.7x on the total (0.00068425 vs 0.00185215)
and 4.1x on the increment (+0.00037818 vs +0.00154607),
against a 1.8x multi-seed spread of the standard
increment - the one contrast in the round that cleared
the seed spread, with late-stage limb-count noise as the
leading hypothesis and an explicit warning that seed
151's big_std draw might be a bad draw rather than a
good d161 draw. Second, the third bootstrap at seed 151
only landed at 0.00095904 with increment +0.000235997,
49% below bootstrap-2's own fresh noise, and Round 166
read the chained increments as falling - again on one
seed. This module replicates the first claim on fresh
seeds and spreads the second claim over seeds 151-154.

Part A design: seeds 152, 153, 154, bigger modulus
2**4940 (190 levels, 618 limbs), same parameters as
Round 166. Each seed gets its own fresh instance, one
chained prefix (control + first bootstrap + exhaustion
to DELTA, standard EvalMod) and BOTH second bootstraps,
degree 141 then degree 161, on the SAME
pre-second-bootstrap ciphertext, so the contrast is not
confounded by the instance. Seed 151 is Round 166's
staged record, cited as constants.

Part A results, second-bootstrap x^4 totals (increment
in brackets), per seed:

- seed 151: std 0.00185215 (+0.00154607), d161
  0.00068425 (+0.00037818), contrast 4.09x.
- seed 152: std 0.00086201 (+0.00068292), d161
  0.00056457 (+0.00038548), contrast 1.77x.
- seed 153: std 0.00138904 (+0.00113053), d161
  0.00100139 (+0.00074288), contrast 1.52x.
- seed 154: std 0.00076531 (+0.00061840), d161
  0.00077853 (+0.00063163), contrast 0.98x.

Degree 161 wins 3 of 4 seeds on the increment and on
the total, but the 4.1x seed-151 contrast does NOT
replicate at that size: the fresh-seed contrasts are
1.77x, 1.52x and 0.98x (mean 1.42x), below the 1.77x
seed-spread bar from Round 166, and degree 161 loses
outright on seed 154. The four-seed mean contrast is
2.09x on the increment and 1.65x on the total, but both
means are driven by seed 151, whose big_std increment
(+0.00154607) is the worst standard draw in the set by
1.37x over the next worst (+0.00113053, seed 153).
The degree-161 increments themselves span 2.0x across
seeds (+0.00037818 to +0.00074288, mean +0.00053454)
and the standard increments 2.5x (+0.00061840 to
+0.00154607, mean +0.00099448), so the per-seed noise
is as large as the effect. The honest reading is a real
but modest degree-161 edge of roughly 1.4x on fresh
seeds, not a 4.1x win, and not reliable per seed.

Part B design: seeds 152, 153, 154, small modulus
2**4420 (170 levels, 553 limbs), standard EvalMod
[-16, 16] / degree-141, full chained path (control +
first bootstrap + second bootstrap + exhaustion +
third bootstrap) on a fresh instance per seed. The
second bootstrap must reproduce Round 166's multiseed
numbers exactly (drift 0.0 on every seed, within the
1e-9 tolerance) - the fail-fast gate that says the
machinery did not drift before the third bootstrap is
trusted. Seed 151 is Round 166's staged record.

Part B results, third-bootstrap x^4 totals (increment
in brackets, ratio of third to second increment after):

- seed 151: 0.00095904 (+0.00023600, ratio 0.41).
- seed 152: 0.00171487 (+0.00079126, ratio 1.02).
- seed 153: 0.00096749 (+0.00032730, ratio 0.75).
- seed 154: 0.00134236 (+0.00045569, ratio 0.60).

The third increment spans +0.00023600 to +0.00079126
(3.35x, mean +0.00045256), the third totals 0.00095904
to 0.00171487 (mean 0.00124594), and the third-to-second
ratios 0.41 to 1.02 (mean 0.70). Seed 151's falling
third increment was the LOW end of the spread, not the
typical value: on seed 152 the third increment did not
fall at all (ratio 1.02), and the multi-seed mean is
1.92x seed 151's point. The "increments are falling"
reading from Round 166 is therefore seed luck at the
low end. All four third totals meet the 0.01 usable bar
(worst 0.00171487, margin 0.00828513) and the relative
bar on x^4 and on x^8 (worst x^8 0.00021480, 11.0% of
its relative bar), so a fourth bootstrap remains
viable - but it must be budgeted against the settled
third increment (mean +0.00045256, high end
+0.00079126), not against seed 151's +0.00023600.

Measured outcome (see the staged file for the full
numbers): the d161 lead survives only in weakened
form, and the falling third increment does not
survive as a general claim. The late-stage limb-count
hypothesis is likewise weakened, not refuted: degree
161 leaves the smaller post-EvalMod modulus (2**391
vs 2**911) on every seed and wins 3 of 4, but the
seed-154 reversal shows limb count is not the whole
story - the per-seed noise (2.0-2.5x on the increments
themselves) is as large as the degree effect. The
fourth bootstrap is the next probe, budgeted on the
multi-seed third increment, not on the seed-151 point.

Staged numbers. One bootstrap takes ~40-140 s at
these moduli, so the 24 bootstraps below would take
~26 minutes live, over the ~5 minute demo cap. The
numbers are therefore precomputed once by the staged
script ``run_staged.py`` (Round 167 workspace,
ckks_evalmod_replicate/), whose output
``ckks_second_bootstrap_evalmod_replicate_staged.json``
also ships with this module, and
``ckks_second_bootstrap_evalmod_replicate_demo()``
loads that file, re-runs the cheap plaintext analyses
live (EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
replication contrast, the third-increment spread and
the reproduction gate live from the staged errors,
and returns in seconds. The staged file records its
seed, configuration and wall time; the demo refuses
to run if the staged file is absent or its seed /
bootstrap count / setting keys do not match. A VM
restart killed the first staged process mid-seed-152
- it resumed from its checkpoint, and the resumed
control reproduced the pre-restart value exactly.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the replication is four seeds (151-154) and the third
spread is four seeds (151-154). Per-bootstrap errors
are noisy per-seed measurements, not guarantees - the
spreads themselves show the standard increment moves
2.5x across seeds on the big modulus and the third
increment 3.35x, so any single-seed gain or fall
inside those bands is seed luck until replicated.
Pure-float arithmetic; the demo itself runs in
seconds. No computed float is ever compared with
exact equality in this module: every float comparison
against a reference uses an absolute tolerance of
1e-9 (load-bearing, because the least-squares sums in
other rounds' floor fits differ by ~1 ULP across
Python versions - 3.12 uses Neumaier summation,
3.10/3.11 naive summation - and an exact-equality
assert on a computed float fails CI on 3.10/3.11
while passing on 3.12).
"""
import json
import math
import os
import time

from platforms.signature_forensics.ckks_fine_levels import (
    SEED, X, X4, X8)
from platforms.signature_forensics.ckks_noise_floor_cascade import (
    ARCSIN_LIMIT, EVALMOD_STANDARD, SURVIVE_FRACTION, USABLE,
    _coeff_max, _survival)
from platforms.signature_forensics.ckks_quadruple_bootstrap import (
    _evalmod_fit_error_wide16)
from platforms.signature_forensics.ckks_bootstrapping_sine import (
    _cheb_fit, _eval_poly, _sine_evalmod_coefficients)
from platforms.signature_forensics.ckks_wide_evalmod import (
    _clenshaw_eval)

X4_MAX = max(abs(v) for v in X4)
X8_MAX = max(abs(v) for v in X8)
# The staged bootstrap results ship with the module.
# The demo loads the shipped file, so it also runs on
# CI, where the goal workspace does not exist. The
# working copy they were built from lives with the
# staged driver (Round 167 workspace,
# ckks_evalmod_replicate/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_evalmod_replicate_staged.json")
# Round 165 e8, the seed-151 reference every config is
# measured against.
ROUND165_E8_CONTROL_X4 = 0.0007351695312154741
ROUND165_E8_CONTROL_X8 = 9.195712311261282e-05
ROUND165_E8_FIRST_SCALED_BACK_X4 = 0.0001514933789435872
ROUND165_E8_SECOND_BOOTSTRAP_X4 = 0.0007231562235647124
ROUND165_E8_SECOND_BOOTSTRAP_X8 = 9.015629880433087e-05
ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
# Round 166 big-modulus contrast, seed 151 only: the
# single draw this round replicates.
ROUND166_BIG_SEED151_PREFIX_CONTROL_X4 = 0.001469397149473286
ROUND166_BIG_SEED151_PREFIX_FIRST_SCALED_BACK_X4 = (
    0.00030643977062340194)
ROUND166_BIG_SEED151_PRE_SECOND_BOOTSTRAP_X4 = (
    0.00030607661149214963)
ROUND166_BIG_SEED151_STD_X4 = 0.0018521513527875334
ROUND166_BIG_SEED151_STD_INCREMENT = 0.0015460747412953837
ROUND166_BIG_SEED151_D161_X4 = 0.0006842526484910429
ROUND166_BIG_SEED151_D161_INCREMENT = 0.00037817603699889324
# Round 166 multiseed second-bootstrap totals, small
# modulus, standard EvalMod - the reproduction gate
# for the third-increment part (the second bootstrap
# must match these exactly, same seed, same config,
# same RNG order).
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
# Round 166 third bootstrap, seed 151 only: the
# single-seed point the multi-seed spread settles.
ROUND166_THIRD_SEED151_X4 = 0.0009590419498019656
ROUND166_THIRD_SEED151_X8 = 0.00011948460124220867
ROUND166_THIRD_SEED151_INCREMENT = 0.00023599748701568326
ROUND166_THIRD_SEED151_PRE_B3 = 0.0007230444627862823
ROUND166_THIRD_SEED151_SECOND_X4 = 0.0007231562235647124
ROUND166_THIRD_SEED151_SECOND_INCREMENT = 0.0005717067549115826
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
BIG_KEYS = (
    "big_seed152",
    "big_seed153",
    "big_seed154",
)
THIRD_KEYS = (
    "third_seed152",
    "third_seed153",
    "third_seed154",
)
REPLICATION_SEEDS = (151, 152, 153, 154)
THIRD_SEEDS = (151, 152, 153, 154)
EXPECTED_BOOTSTRAPS = 24


def _evalmod_fit_error_general(evalmod_range, sine_degree):
    """Plaintext composed-EvalMod fit error at the
    given range and sine degree: Clenshaw sine plus
    the degree-9 arcsin Taylor, on v = K + true with
    |true| <= 0.05, K in [-R, R] - the same grid
    Round 156 used at [-16, 16]."""
    c_sin = _cheb_fit(lambda x: math.sin(2 * math.pi * x),
                      evalmod_range, sine_degree)
    _, mono_arc = _sine_evalmod_coefficients()
    fit_err = 0.0
    for K in range(-int(evalmod_range),
                   int(evalmod_range) + 1):
        for i in range(21):
            v = K - 0.05 + 0.1 * i / 20
            f = _eval_poly(mono_arc,
                           _clenshaw_eval(c_sin, v,
                                          evalmod_range))
            fit_err = max(fit_err, abs(f - (v - round(v))))
    return fit_err


def ckks_second_bootstrap_evalmod_replicate_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 167 workspace, "
            "ckks_evalmod_replicate/) - one bootstrap takes "
            "~35-160 s at these moduli, so the 24 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != EXPECTED_BOOTSTRAPS
            or sorted(staged.get("big_replication", {}).keys())
            != sorted(BIG_KEYS)
            or sorted(staged.get("third_multiseed", {}).keys())
            != sorted(THIRD_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 24 bootstraps, big_replication %r, "
            "third_multiseed %r); re-run run_staged.py in "
            "the same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("big_replication", {}).keys()),
                sorted(staged.get("third_multiseed", {}).keys())))
    for key in BIG_KEYS:
        rec = staged["big_replication"][key]
        if ("big_std" not in rec or "big_d161" not in rec
                or "x4_error_before_second_bootstrap" not in rec):
            raise RuntimeError(
                "staged big replication %s at %s is "
                "incomplete (missing big_std / big_d161 / "
                "prefix); re-run run_staged.py"
                % (key, STAGED_PATH))
    for key in THIRD_KEYS:
        rec = staged["third_multiseed"][key]
        if ("control" not in rec
                or "first_bootstrap" not in rec
                or "second_bootstrap" not in rec
                or "third_bootstrap" not in rec):
            raise RuntimeError(
                "staged third multiseed %s at %s is "
                "incomplete (missing control / first / "
                "second / third bootstrap); re-run "
                "run_staged.py" % (key, STAGED_PATH))

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    fit_d161 = _evalmod_fit_error_general(16.0, 161)
    fit_by_degree = {
        141: fit_standard,
        161: fit_d161,
    }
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
            "between settings are noise and level "
            "accounting, not EvalMod fit"
            % coeff_table["4*x4"]),
    }

    big_rep = staged["big_replication"]
    third_ms = staged["third_multiseed"]

    # ---- Reproduction gate: the third part's second
    # bootstrap must match Round 166's multiseed
    # numbers exactly (same seed, same config, same
    # RNG order through the second bootstrap). The
    # comparison uses an absolute tolerance of 1e-9,
    # never exact equality: computed floats can differ
    # by ~1 ULP across Python versions (3.12 Neumaier
    # summation vs 3.10/3.11 naive summation in
    # sum()), and an exact-equality assert on a
    # computed float is what failed Round 164's CI on
    # 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the third-bootstrap
    # numbers on drifted machinery.
    reproduction = {}
    for seed in (152, 153, 154):
        rec = third_ms["third_seed%d" % seed]
        reproduction[seed] = {
            "second_bootstrap_x4_delta_vs_round166":
                rec["x4_error_after_second_bootstrap"]
                - ROUND166_MULTISEED_SECOND_X4[seed],
            "second_bootstrap_increment_delta_vs_round166":
                rec["second_bootstrap_added_error"]
                - ROUND166_MULTISEED_SECOND_INCREMENT[seed],
            "reproduces_round166_multiseed_within_tolerance": (
                abs(rec["x4_error_after_second_bootstrap"]
                    - ROUND166_MULTISEED_SECOND_X4[seed])
                <= FLOAT_TOLERANCE
                and abs(rec["second_bootstrap_added_error"]
                        - ROUND166_MULTISEED_SECOND_INCREMENT[seed])
                <= FLOAT_TOLERANCE),
        }
    reproduction_all = all(
        reproduction[s][
            "reproduces_round166_multiseed_within_tolerance"]
        for s in (152, 153, 154))
    if not reproduction_all:
        raise RuntimeError(
            "third part second bootstraps drifted from "
            "Round 166 multiseed by more than %g: %r; "
            "the machinery changed, do not trust the "
            "third-bootstrap numbers"
            % (FLOAT_TOLERANCE, reproduction))

    # ---- Part A: d141-vs-d161 replication on the big
    # modulus, seeds 151-154. Seed 151 is Round 166's
    # staged record (constants in this module); seeds
    # 152-154 were measured in this round, both degrees
    # on the same instance per seed.
    big_attempts = {
        151: {
            "prefix_control_x4_error":
                ROUND166_BIG_SEED151_PREFIX_CONTROL_X4,
            "prefix_first_scaled_back_x4_error":
                ROUND166_BIG_SEED151_PREFIX_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND166_BIG_SEED151_PRE_SECOND_BOOTSTRAP_X4,
            "big_std_x4_error": ROUND166_BIG_SEED151_STD_X4,
            "big_std_increment":
                ROUND166_BIG_SEED151_STD_INCREMENT,
            "big_d161_x4_error": ROUND166_BIG_SEED151_D161_X4,
            "big_d161_increment":
                ROUND166_BIG_SEED151_D161_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = big_rep["big_seed%d" % seed]
        big_attempts[seed] = {
            "prefix_control_x4_error":
                rec["control"]["stage1_x4_error"],
            "prefix_first_scaled_back_x4_error":
                rec["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"],
            "x4_error_before_second_bootstrap":
                rec["x4_error_before_second_bootstrap"],
            "big_std_x4_error":
                rec["big_std"]["x4_error_after_second_bootstrap"],
            "big_std_x8_error":
                rec["big_std"]["x8_error_after_second_bootstrap"],
            "big_std_increment":
                rec["big_std"]["second_bootstrap_added_error"],
            "big_std_output_modulus_bits":
                rec["big_std"]["output_modulus_bits"],
            "big_std_levels_consumed":
                rec["big_std"]["evalmod_levels_consumed"],
            "big_d161_x4_error":
                rec["big_d161"]["x4_error_after_second_bootstrap"],
            "big_d161_x8_error":
                rec["big_d161"]["x8_error_after_second_bootstrap"],
            "big_d161_increment":
                rec["big_d161"]["second_bootstrap_added_error"],
            "big_d161_output_modulus_bits":
                rec["big_d161"]["output_modulus_bits"],
            "big_d161_levels_consumed":
                rec["big_d161"]["evalmod_levels_consumed"],
        }
    for seed in REPLICATION_SEEDS:
        att = big_attempts[seed]
        att["big_d161_x4_ratio_vs_big_std"] = (
            att["big_d161_x4_error"] / att["big_std_x4_error"])
        att["big_d161_increment_ratio_vs_big_std"] = (
            att["big_d161_increment"] / att["big_std_increment"])
        att["big_std_increment_over_big_d161_increment"] = (
            att["big_std_increment"] / att["big_d161_increment"])
        att["big_std_x4_over_big_d161_x4"] = (
            att["big_std_x4_error"] / att["big_d161_x4_error"])
    incr_ratios = [big_attempts[s][
        "big_std_increment_over_big_d161_increment"]
        for s in REPLICATION_SEEDS]
    x4_ratios = [big_attempts[s]["big_std_x4_over_big_d161_x4"]
                 for s in REPLICATION_SEEDS]
    std_incrs = [big_attempts[s]["big_std_increment"]
                 for s in REPLICATION_SEEDS]
    d161_incrs = [big_attempts[s]["big_d161_increment"]
                  for s in REPLICATION_SEEDS]
    std_totals = [big_attempts[s]["big_std_x4_error"]
                  for s in REPLICATION_SEEDS]
    d161_totals = [big_attempts[s]["big_d161_x4_error"]
                   for s in REPLICATION_SEEDS]
    # The seed spread bar from Round 166: the standard
    # second increment spans 1.8x across seeds
    # 151-154 on the small modulus. A degree-161 lead
    # replicates meaningfully only if it clears that
    # bar on fresh seeds, not just on seed 151.
    seed_spread_bar = (
        max(ROUND166_MULTISEED_SECOND_INCREMENT.values())
        / min(ROUND166_MULTISEED_SECOND_INCREMENT.values()))
    big_replication = {
        "seeds": list(REPLICATION_SEEDS),
        "attempts_by_seed": big_attempts,
        "big_std_increment_by_seed": dict(
            zip(REPLICATION_SEEDS, std_incrs)),
        "big_std_increment_min": min(std_incrs),
        "big_std_increment_max": max(std_incrs),
        "big_std_increment_mean":
            sum(std_incrs) / len(std_incrs),
        "big_std_increment_max_over_min":
            max(std_incrs) / min(std_incrs),
        "big_d161_increment_by_seed": dict(
            zip(REPLICATION_SEEDS, d161_incrs)),
        "big_d161_increment_min": min(d161_incrs),
        "big_d161_increment_max": max(d161_incrs),
        "big_d161_increment_mean":
            sum(d161_incrs) / len(d161_incrs),
        "big_d161_increment_max_over_min":
            max(d161_incrs) / min(d161_incrs),
        "big_std_x4_by_seed": dict(
            zip(REPLICATION_SEEDS, std_totals)),
        "big_d161_x4_by_seed": dict(
            zip(REPLICATION_SEEDS, d161_totals)),
        "increment_contrast_big_std_over_big_d161_by_seed": dict(
            zip(REPLICATION_SEEDS, incr_ratios)),
        "increment_contrast_min": min(incr_ratios),
        "increment_contrast_max": max(incr_ratios),
        "increment_contrast_mean":
            sum(incr_ratios) / len(incr_ratios),
        "x4_contrast_big_std_over_big_d161_by_seed": dict(
            zip(REPLICATION_SEEDS, x4_ratios)),
        "x4_contrast_min": min(x4_ratios),
        "x4_contrast_max": max(x4_ratios),
        "x4_contrast_mean":
            sum(x4_ratios) / len(x4_ratios),
        "d161_wins_on_every_seed_by_increment": all(
            r > 1.0 for r in incr_ratios),
        "d161_wins_on_every_seed_by_total": all(
            r > 1.0 for r in x4_ratios),
        "seed_spread_bar_round166_standard_increment": (
            seed_spread_bar),
        "replication_clears_seed_spread_on_every_seed": all(
            r > seed_spread_bar for r in incr_ratios),
        "replication_clears_seed_spread_on_mean": (
            sum(incr_ratios) / len(incr_ratios)
            > seed_spread_bar),
        "seed151_contrast_provenance": (
            "seed 151 is Round 166's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round, both degrees "
            "on the same instance per seed"),
    }
    # ---- Part B: multi-seed spread of the third
    # increment, seeds 151-154, standard EvalMod.
    # Seed 151 is Round 166's staged record; seeds
    # 152-154 were measured in this round.
    third_attempts = {
        151: {
            "control_x4_error": ROUND165_E8_CONTROL_X4,
            "first_scaled_back_x4_error":
                ROUND165_E8_FIRST_SCALED_BACK_X4,
            "x4_error_before_second_bootstrap":
                ROUND165_E8_SECOND_BOOTSTRAP_X4
                - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
            "x4_error_after_second_bootstrap":
                ROUND166_THIRD_SEED151_SECOND_X4,
            "second_bootstrap_added_error":
                ROUND166_THIRD_SEED151_SECOND_INCREMENT,
            "x4_error_before_third_bootstrap":
                ROUND166_THIRD_SEED151_PRE_B3,
            "x4_error_after_third_bootstrap":
                ROUND166_THIRD_SEED151_X4,
            "x8_error_after_third_bootstrap":
                ROUND166_THIRD_SEED151_X8,
            "third_bootstrap_added_error":
                ROUND166_THIRD_SEED151_INCREMENT,
        },
    }
    for seed in (152, 153, 154):
        rec = third_ms["third_seed%d" % seed]
        third_attempts[seed] = {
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
        }
    for seed in THIRD_SEEDS:
        att = third_attempts[seed]
        att["third_increment_ratio_vs_second_increment"] = (
            att["third_bootstrap_added_error"]
            / att["second_bootstrap_added_error"])
        att["third_total_ratio_vs_second_total"] = (
            att["x4_error_after_third_bootstrap"]
            / att["x4_error_after_second_bootstrap"])
        att["carried_error_share_of_third_total"] = (
            att["x4_error_before_third_bootstrap"]
            / att["x4_error_after_third_bootstrap"])
    third_incrs = [third_attempts[s]["third_bootstrap_added_error"]
                   for s in THIRD_SEEDS]
    third_totals = [third_attempts[s]["x4_error_after_third_bootstrap"]
                    for s in THIRD_SEEDS]
    third_totals8 = [third_attempts[s]["x8_error_after_third_bootstrap"]
                     for s in THIRD_SEEDS]
    third_ratios = [third_attempts[s][
        "third_increment_ratio_vs_second_increment"]
        for s in THIRD_SEEDS]
    second_incrs = [third_attempts[s]["second_bootstrap_added_error"]
                    for s in THIRD_SEEDS]
    third_multiseed = {
        "seeds": list(THIRD_SEEDS),
        "attempts_by_seed": third_attempts,
        "third_bootstrap_increment_by_seed": dict(
            zip(THIRD_SEEDS, third_incrs)),
        "third_bootstrap_increment_min": min(third_incrs),
        "third_bootstrap_increment_max": max(third_incrs),
        "third_bootstrap_increment_mean":
            sum(third_incrs) / len(third_incrs),
        "third_bootstrap_increment_max_over_min":
            max(third_incrs) / min(third_incrs),
        "third_bootstrap_x4_by_seed": dict(
            zip(THIRD_SEEDS, third_totals)),
        "third_bootstrap_x4_min": min(third_totals),
        "third_bootstrap_x4_max": max(third_totals),
        "third_bootstrap_x4_mean":
            sum(third_totals) / len(third_totals),
        "third_bootstrap_x4_max_over_min":
            max(third_totals) / min(third_totals),
        "third_bootstrap_x8_by_seed": dict(
            zip(THIRD_SEEDS, third_totals8)),
        "third_bootstrap_x8_min": min(third_totals8),
        "third_bootstrap_x8_max": max(third_totals8),
        "third_increment_ratio_vs_second_by_seed": dict(
            zip(THIRD_SEEDS, third_ratios)),
        "third_increment_ratio_vs_second_min":
            min(third_ratios),
        "third_increment_ratio_vs_second_max":
            max(third_ratios),
        "third_increment_ratio_vs_second_mean":
            sum(third_ratios) / len(third_ratios),
        "third_increment_below_second_increment_on_every_seed":
            all(r < 1.0 for r in third_ratios),
        "third_increment_below_halved_second_increment_on_every_seed":
            all(r < 0.5 for r in third_ratios),
        "second_bootstrap_increment_mean":
            sum(second_incrs) / len(second_incrs),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in third_totals),
        "worst_usable_margin": USABLE - max(third_totals),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in third_totals),
        "relative_bar_met_on_all_seeds_x8":
            all(v <= SURVIVE_FRACTION * X8_MAX
                for v in third_totals8),
        "seed151_third_provenance": (
            "seed 151 is Round 166's staged record "
            "(constants in this module); seeds 152-154 "
            "were measured in this round"),
    }

    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for seed in REPLICATION_SEEDS:
        att = big_attempts[seed]
        verdicts["big_seed%d_std_second_bootstrap_x4" % seed] = (
            _survival(att["big_std_x4_error"], X4_MAX))
        verdicts["big_seed%d_d161_second_bootstrap_x4" % seed] = (
            _survival(att["big_d161_x4_error"], X4_MAX))
    for seed in THIRD_SEEDS:
        att = third_attempts[seed]
        verdicts["third_seed%d_third_bootstrap_x4" % seed] = (
            _survival(att["x4_error_after_third_bootstrap"],
                      X4_MAX))
        verdicts["third_seed%d_third_bootstrap_x8" % seed] = (
            _survival(att["x8_error_after_third_bootstrap"],
                      X8_MAX))
    for seed in THIRD_SEEDS:
        vkey = "third_seed%d_third_bootstrap_x8" % seed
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

    # ---- Replication verdict (Part A): the 4.1x
    # seed-151 contrast is the claim under test. It
    # replicates at that size only if the fresh-seed
    # contrasts clear the 1.77x seed-spread bar from
    # Round 166; the fresh-seed mean is the honest
    # size of the degree-161 edge.
    fresh_incr_contrasts = incr_ratios[1:]
    fresh_x4_contrasts = x4_ratios[1:]
    d161_wins_incr = sum(
        1 for r in incr_ratios if r > 1.0)
    d161_wins_x4 = sum(
        1 for r in x4_ratios if r > 1.0)
    replication_verdict = {
        "seed151_increment_contrast": incr_ratios[0],
        "fresh_seed_increment_contrasts": fresh_incr_contrasts,
        "fresh_seed_increment_contrast_min":
            min(fresh_incr_contrasts),
        "fresh_seed_increment_contrast_max":
            max(fresh_incr_contrasts),
        "fresh_seed_increment_contrast_mean":
            sum(fresh_incr_contrasts)
            / len(fresh_incr_contrasts),
        "fresh_seed_x4_contrast_mean":
            sum(fresh_x4_contrasts)
            / len(fresh_x4_contrasts),
        "d161_wins_by_increment_seeds": d161_wins_incr,
        "d161_wins_by_total_seeds": d161_wins_x4,
        "seed151_big_std_increment_is_worst_by_factor":
            max(std_incrs) / sorted(std_incrs)[-2],
        "verdict": (
            "the 4.1x seed-151 contrast does NOT "
            "replicate at that size: on fresh seeds "
            "152-154 the increment contrast is %.2fx, "
            "%.2fx and %.2fx (mean %.2fx), below the "
            "%.2fx seed-spread bar, and degree 161 "
            "loses outright on seed 154 (%.2fx). Degree "
            "161 still wins %d of 4 seeds on the "
            "increment and %d of 4 on the total (mean "
            "contrasts %.2fx and %.2fx), but both means "
            "are driven by seed 151, whose big_std "
            "increment (+%.4g) is the worst standard "
            "draw in the set by %.2fx over the next "
            "worst. The honest reading is a real but "
            "modest degree-161 edge of roughly %.2fx "
            "on fresh seeds, not a 4.1x win, and not "
            "reliable per seed"
            % (incr_ratios[1], incr_ratios[2],
               incr_ratios[3],
               sum(fresh_incr_contrasts)
               / len(fresh_incr_contrasts),
               seed_spread_bar,
               incr_ratios[3],
               d161_wins_incr, d161_wins_x4,
               sum(incr_ratios) / len(incr_ratios),
               sum(x4_ratios) / len(x4_ratios),
               max(std_incrs),
               max(std_incrs) / sorted(std_incrs)[-2],
               sum(fresh_incr_contrasts)
               / len(fresh_incr_contrasts))),
    }
    # ---- Third-increment verdict (Part B): seed 151's
    # falling third increment is the claim under test.
    # It settles as a general claim only if the fresh
    # seeds also fall; the multi-seed mean is the
    # number a fourth bootstrap must be budgeted
    # against.
    third_verdict = {
        "seed151_third_increment": ROUND166_THIRD_SEED151_INCREMENT,
        "fresh_seed_third_increments": third_incrs[1:],
        "third_increment_below_second_on_fresh_seeds": sum(
            1 for r in third_ratios[1:] if r < 1.0),
        "verdict": (
            "seed 151's falling third increment was the "
            "LOW end of the spread, not the typical "
            "value: the multi-seed third increment spans "
            "+%.4g to +%.4g (%.2fx, mean +%.4g), and on "
            "seed 152 the third increment (+%.4g, ratio "
            "%.2f vs the second) did not fall at all. "
            "The 'increments are falling' reading from "
            "Round 166 is therefore seed luck at the low "
            "end; the settled number a fourth bootstrap "
            "must be budgeted against is the mean "
            "+%.4g, with the high end +%.4g. All four "
            "third totals meet the 0.01 usable bar "
            "(worst %.4g, margin %.4g) and the relative "
            "bar on x^4 and x^8, so a fourth bootstrap "
            "remains viable"
            % (min(third_incrs), max(third_incrs),
               max(third_incrs) / min(third_incrs),
               sum(third_incrs) / len(third_incrs),
               third_incrs[1], third_ratios[1],
               sum(third_incrs) / len(third_incrs),
               max(third_incrs),
               max(third_totals),
               USABLE - max(third_totals))),
    }
    next_lever = {
        "lever": (
            "a fourth-bootstrap probe, budgeted on the "
            "multi-seed third increment"),
        "why": (
            "the replication leaves degree 161 as a "
            "modest ~1.4x edge on fresh seeds, not a "
            "4.1x win, and the third-increment spread "
            "settles the single-seed third increment at "
            "mean +%.4g (range +%.4g to +%.4g) - so the "
            "next probe is a fourth bootstrap starting "
            "from the third output (worst total %.4g), "
            "with its increment expected near the "
            "settled third mean rather than near seed "
            "151's +%.4g"
            % (sum(third_incrs) / len(third_incrs),
               min(third_incrs), max(third_incrs),
               max(third_totals),
               ROUND166_THIRD_SEED151_INCREMENT)),
        "checks_that_must_hold": [
            "the fourth bootstrap starts from the third "
            "output, exhausted to DELTA before the "
            "refresh, and reports x^8 first - it is the "
            "channel closest to its bar",
            "the fourth bootstrap is run on at least two "
            "seeds, since the third increment spans "
            "3.35x across seeds and one seed cannot "
            "settle it",
            "a degree-161 fourth bootstrap is compared "
            "against a degree-141 fourth bootstrap on "
            "the SAME instance, since the replication "
            "shows the degree edge is ~1.4x and not "
            "reliable per seed",
        ],
        "caveat": (
            "the third totals already reach %.4g on seed "
            "152; at the settled third-increment pace "
            "(mean +%.4g, high end +%.4g) a fourth "
            "bootstrap would land near %.4g to %.4g - "
            "still below the 0.01 bar, but the margin "
            "is narrowing, and x^8 (worst %.4g, %.1f%% "
            "of its relative bar) is the channel to "
            "watch"
            % (max(third_totals),
               sum(third_incrs) / len(third_incrs),
               max(third_incrs),
               max(third_totals)
               + sum(third_incrs) / len(third_incrs),
               max(third_totals) + max(third_incrs),
               max(third_totals8),
               100 * max(third_totals8)
               / (SURVIVE_FRACTION * X8_MAX))),
    }
    conclusion = (
        "Replication of the degree-161 lead, seeds "
        "151-154 on the bigger modulus (2**4940): "
        "degree 161 wins %d of 4 seeds on the increment "
        "and %d of 4 on the total, but the 4.1x seed-151 "
        "contrast does NOT replicate at that size - the "
        "fresh-seed increment contrasts are %.2fx, %.2fx "
        "and %.2fx (mean %.2fx), below the %.2fx "
        "seed-spread bar, and degree 161 loses outright "
        "on seed 154 (%.2fx). The four-seed mean "
        "contrasts are %.2fx on the increment and %.2fx "
        "on the total, both driven by seed 151, whose "
        "big_std increment (+%.4g) is the worst standard "
        "draw by %.2fx. The honest degree-161 edge is "
        "roughly %.2fx on fresh seeds. Multi-seed spread "
        "of the third increment, seeds 151-154: the "
        "third increment spans +%.4g to +%.4g (%.2fx, "
        "mean +%.4g) and the third totals %.4g to %.4g "
        "(mean %.4g) - seed 151's +%.4g was the low end, "
        "and on seed 152 the third increment did not "
        "fall at all (ratio %.2f vs the second), so the "
        "'increments are falling' reading was seed luck. "
        "All four third totals meet the 0.01 usable bar "
        "(worst %.4g, margin %.4g) and the relative bar "
        "on x^4 and x^8. The reproduction gate held "
        "exactly: every second bootstrap reproduced "
        "Round 166's multiseed numbers with drift 0.0, "
        "within the %g tolerance. Next lever: %s."
        % (d161_wins_incr, d161_wins_x4,
           incr_ratios[1], incr_ratios[2], incr_ratios[3],
           sum(fresh_incr_contrasts)
           / len(fresh_incr_contrasts),
           seed_spread_bar,
           incr_ratios[3],
           sum(incr_ratios) / len(incr_ratios),
           sum(x4_ratios) / len(x4_ratios),
           max(std_incrs),
           max(std_incrs) / sorted(std_incrs)[-2],
           sum(fresh_incr_contrasts)
           / len(fresh_incr_contrasts),
           min(third_incrs), max(third_incrs),
           max(third_incrs) / min(third_incrs),
           sum(third_incrs) / len(third_incrs),
           min(third_totals), max(third_totals),
           sum(third_totals) / len(third_totals),
           ROUND166_THIRD_SEED151_INCREMENT,
           third_ratios[1],
           max(third_totals), USABLE - max(third_totals),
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
        "bootstrap_modulus_bits_big":
            big_rep["big_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_bits_small":
            third_ms["third_seed152"]["config"][
                "bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs_big":
            big_rep["big_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "bootstrap_modulus_limbs_small":
            third_ms["third_seed152"]["config"][
                "bootstrap_modulus_limbs"],
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_fit_error_standard_live": fit_standard,
        "evalmod_fit_error_d161_live": fit_d161,
        "evalmod_fit_error_by_degree_live": fit_by_degree,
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
        },
        "round166_big_seed151_reference": {
            "prefix_control_x4_error":
                ROUND166_BIG_SEED151_PREFIX_CONTROL_X4,
            "prefix_first_scaled_back_x4_error":
                ROUND166_BIG_SEED151_PREFIX_FIRST_SCALED_BACK_X4,
            "pre_second_bootstrap_x4_error":
                ROUND166_BIG_SEED151_PRE_SECOND_BOOTSTRAP_X4,
            "big_std_x4_error": ROUND166_BIG_SEED151_STD_X4,
            "big_std_increment":
                ROUND166_BIG_SEED151_STD_INCREMENT,
            "big_d161_x4_error": ROUND166_BIG_SEED151_D161_X4,
            "big_d161_increment":
                ROUND166_BIG_SEED151_D161_INCREMENT,
        },
        "round166_multiseed_second_reference": {
            "second_bootstrap_x4_by_seed":
                dict(ROUND166_MULTISEED_SECOND_X4),
            "second_bootstrap_increment_by_seed":
                dict(ROUND166_MULTISEED_SECOND_INCREMENT),
        },
        "round166_third_seed151_reference": {
            "third_x4_error": ROUND166_THIRD_SEED151_X4,
            "third_x8_error": ROUND166_THIRD_SEED151_X8,
            "third_increment": ROUND166_THIRD_SEED151_INCREMENT,
            "pre_third_bootstrap_error":
                ROUND166_THIRD_SEED151_PRE_B3,
            "second_x4_error":
                ROUND166_THIRD_SEED151_SECOND_X4,
            "second_increment":
                ROUND166_THIRD_SEED151_SECOND_INCREMENT,
        },
        "big_replication": big_replication,
        "third_multiseed": third_multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round166_multiseed": reproduction,
        "reproduction_all_within_tolerance": reproduction_all,
        "replication_verdict": replication_verdict,
        "third_increment_verdict": third_verdict,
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
