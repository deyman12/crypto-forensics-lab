"""CKKS EvalMod sweep + multi-seed spread at DELTA = 2**26
(Round 166, Track A2).

Question: Round 165 decomposed the 2**26 second-bootstrap
increment (+0.00057171) and found bootstrap-2's own noise
is 80.7% of it, with a 1.24x chained-over-fresh interaction
term measured on ONE seed only. Round 165 named the
EvalMod as the lever for cutting that own noise - but the
second bootstrap's wraps are only [-2, 2], so the standard
EvalMod [-16, 16] / degree-141, with its 155 levels, may
be buying fit precision the bootstrap noise (4.6e-04)
cannot see. This module sweeps bootstrap-2's EvalMod only
(the first bootstrap keeps the standard EvalMod - its
wraps reach [0, 16], so it needs the full range) on the
same chained path Round 165 used for e8 (fresh x^4 scaled
x4 before its first bootstrap, scaled back, then a chained
second bootstrap), and spreads the 2**26 increment over
seeds 151-154.

Sweep design: all eight settings share ONE seed-151
instance, ONE prefix (control + first bootstrap +
exhaustion) and ONE pre-second-bootstrap ciphertext, so
they differ ONLY in bootstrap-2's EvalMod and the fresh
zero-encrypt draws inside it. The standard setting runs
first and must reproduce Round 165 e8 exactly (drift 0.0
on all five values, within the 1e-9 tolerance) - the
fail-fast gate that says the machinery did not drift.
Degrees above 141 need a larger bootstrap modulus than
2**4420 (degree 161 consumes 175 levels, the modulus
holds 170), so degree 161 runs on its own instance with
a 190-level modulus (2**4940), with a standard-EvalMod
second bootstrap on that same instance as the control
for the larger modulus itself. [-24, 24] is skipped by
design (its floor degree is 201, needing a 230-level
modulus for wraps that are already [-2, 2]); degree 181
is skipped (degree 161 already answers whether more
multiplies help).

Sweep results, seed 151, pre-second-bootstrap error
0.000151449, all x^4 second-bootstrap errors (increment
in brackets, plaintext fit error after the degree):

- sweep_std   [-16,16]/141: 0.00072316 (+0.00057171,
  fit 9.4e-09, 155 levels) - the control, reproduces
  Round 165 e8 exactly.
- sweep_d101  [-16,16]/101: 0.091205 (+0.091054,
  fit 4.7e18, 115 levels) - catastrophic by
  construction; the only setting failing the 0.01 bar.
- sweep_d121  [-16,16]/121: 0.00103586 (+0.00088441,
  fit 9.7e-03, 135 levels) - the fit cliff, but the
  encrypted error is only 1.43x the standard, not
  13x: the plaintext fit error is a worst case over
  v = K +/- 0.05 for every K, while the actual slots
  sit near small fractions.
- sweep_d131  [-16,16]/131: 0.00105247 (+0.00090102,
  fit 1.5e-05, 145 levels) - nearly identical to
  d121 despite a 1000x smaller fit error: the fit
  error does not drive the encrypted error here.
- sweep_d151  [-16,16]/151: 0.00059268 (+0.00044123,
  fit 9.5e-09, 165 levels) - the best same-instance
  setting, 18% below the standard total, 23% below
  its increment.
- sweep_r8d71 [-8,8]/71:    0.00094874 (+0.00079729,
  fit 3.7e-05, 85 levels) - the cheapest setting,
  31% worse than the standard.
- sweep_r8d81 [-8,8]/81:    0.00110806 (+0.00095661,
  fit 9.4e-09, 95 levels) - floor fit, fewest levels
  bar d71, yet the worst non-catastrophic setting.
- sweep_r12d111 [-12,12]/111: 0.00098892 (+0.00083747,
  fit 1.8e-08, 125 levels).

Big modulus (2**4940, seed 151, pre-second-bootstrap
error 0.000306077 - the larger modulus itself doubles
the control, 0.00146940 vs 0.00073517):

- big_std  [-16,16]/141: 0.00185215 (+0.00154607,
  155 levels) - the same EvalMod as the standard, but
  2.56x worse than sweep_std: the modulus is the
  confound, and it costs more than any EvalMod choice.
- big_d161 [-16,16]/161: 0.00068425 (+0.00037818,
  175 levels) - 2.7x better than big_std on the SAME
  instance, 4.1x on the increment, and even slightly
  better than sweep_std despite the bigger modulus.

Multi-seed spread, standard EvalMod, DELTA 2**26
(seeds 151-154, the seeds Round 163 used at 2**23):

- increments: +0.00057171 (151), +0.00077759 (152),
  +0.00043847 (153), +0.00075562 (154) - range
  0.00044-0.00078 (1.8x), mean +0.00063585.
- second-bootstrap totals: 0.00072316, 0.00092358,
  0.00064022, 0.00088677 - range 0.00064-0.00092,
  mean 0.00079343. All four meet the 0.01 usable bar
  (worst margin 0.00908) and the relative bar.
- controls: 0.00073517, 0.00055384, 0.00053915,
  0.00057259 - the controls vary less (1.4x) than
  the increments (1.8x).
- fresh own noise: 0.00046143, 0.00059226, 0.00067247,
  0.00058051 - range 0.00046-0.00067, mean 0.00057667.
- chained-over-fresh interaction: 1.24x (151), 1.31x
  (152), 0.65x (153), 1.30x (154) - range 0.65-1.31,
  mean 1.13x. Seed 153's chained increment is SMALLER
  than its fresh own noise.
- own noise over carried error: 3.05x, 4.06x, 3.33x,
  4.43x - the split is robust on every seed even
  though the interaction term is not.

Measured outcome (see the staged file for the full
numbers): the cheaper/tighter EvalMod hypothesis is
REFUTED - every setting with fewer levels or a
tighter range than the standard is worse than the
standard on the same instance (increments +0.00080
to +0.00096 vs +0.00057), and the plaintext fit error
does not predict the encrypted error (d121 and d131
differ 1000x in fit and 2% in error). The standard is
near-optimal in the sense that matters: the best
same-instance setting, d151 (+0.00044123), sits
essentially AT the low end of the multi-seed standard
increment range (low +0.00043847, seed 153's standard
increment is marginally LOWER than d151's) - a 23%
single-draw gain that one seed's luck already matches,
so it is not a meaningful beat. The ONE contrast that
clears the seed spread is big_d161 vs big_std on the
same instance: a 4.1x increment gap against a 1.8x
seed spread. The leading hypothesis for it is
late-stage limb-count noise: the SlotToCoeff and the
arcsin Horner run at the post-EvalMod modulus, so a
higher degree leaves a smaller post-EvalMod modulus
(2**391 for d161 vs 2**911 for d141 on the big
instance; 2**131 for d151 vs 2**391 for d141 on the
small one), fewer limbs there, and less key-switch
noise in the last steps - while noise added early is
divided away by the subsequent rescales. It fits the
degree pattern on both instances and the same-degree
modulus contrast (sweep_std 0.00072316 vs big_std
0.00185215, same EvalMod, different qbig), but the
R8/R12 settings sit mid-pack where limb count alone
would put them worst, so the story is incomplete and
the d161/d151 gains are single draws until
replicated. The multi-seed spread SETTLES Round 165's
single-seed question: the 1.24x interaction term was
one draw - across seeds it spans 0.65-1.31x, so there
is no systematic ~24% interaction; the chained
increment is bootstrap-2's own noise plus or minus
seed luck. The split itself survives: own noise beats
carried error by 3.0-4.4x on every seed.

Staged numbers. One bootstrap takes ~35-160 s at
these moduli under contention (the sweep ran
alongside the sibling Round 166 tracks, and a VM
restart killed the first staged process mid-seed154
- it resumed from its checkpoint), so the 26
bootstraps below would take ~50 minutes live, over
the ~5 minute demo cap. The numbers are therefore
precomputed once by the staged script
``run_staged.py`` (Round 166 workspace,
ckks_evalmod_sweep/), whose output
``ckks_second_bootstrap_evalmod_sweep_staged.json``
also ships with this module, and
``ckks_second_bootstrap_evalmod_sweep_demo()`` loads
that file, re-runs the cheap plaintext analyses live
(EvalMod fit errors, coefficient magnitudes, the
arcsin safety check), recomputes every verdict, the
sweep comparison, the big-modulus contrast and the
multi-seed spread live from the staged errors, and
returns in seconds. The staged file records its
seed, configuration and wall time; the demo refuses
to run if the staged file is absent or its seed /
bootstrap count / setting keys do not match. The
control is reproduced procedurally on the sweep
prefix (fresh x^4 band bootstrap at q_in = 4*DELTA)
and the standard sweep setting reproduces Round 165
e8 exactly.

Every number is one input, x = [0.5, -0.25, 0.4, 0.1];
the sweep is one seed (151) and the spread is four
seeds (151-154). Per-bootstrap errors are noisy
per-seed measurements, not guarantees - the spread
itself shows the standard increment moves 1.8x
across seeds, so any single-setting gain inside that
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
# staged driver (Round 166 workspace,
# ckks_evalmod_sweep/).
STAGED_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ckks_second_bootstrap_evalmod_sweep_staged.json")
# Round 157 control and Round 160 main attempt, the
# references every config is measured against.
ROUND157_CONTROL_X4 = 0.03557348974228781
ROUND157_CONTROL_X8 = 0.003290841356769659
ROUND160_D1_SECOND_BOOTSTRAP_X4 = 0.04399231334139257
ROUND160_D1_FIRST_SCALED_BACK_X4 = 0.007523580813929774
# Round 165 e8, which the sweep_std setting must
# reproduce, and its decomposition (fresh second
# bootstrap at the same q_in), which supplies seed
# 151's side of the multi-seed interaction spread -
# the staged file of this round carries the fresh
# decomposition only for seeds 152-154.
ROUND165_E8_CONTROL_X4 = 0.0007351695312154741
ROUND165_E8_CONTROL_X8 = 9.195712311261282e-05
ROUND165_E8_FIRST_SCALED_BACK_X4 = 0.0001514933789435872
ROUND165_E8_SECOND_BOOTSTRAP_X4 = 0.0007231562235647124
ROUND165_E8_SECOND_BOOTSTRAP_X8 = 9.015629880433087e-05
ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT = 0.0005717067549115826
ROUND165_E8_PRE_SECOND_BOOTSTRAP_X4 = 0.00015144946865312982
ROUND165_E8_FRESH_SECOND_BOOTSTRAP_X4 = 0.0004614618965300129
ROUND165_E8_FRESH_SECOND_BOOTSTRAP_X8 = 5.683991280501014e-05
ROUND165_E8_FRESH_PRE_BOOTSTRAP_X4 = 2.7379724767646967e-08
ROUND165_E8_BOOTSTRAP2_OWN_ADDED_ERROR = 0.0004614345168052453
ROUND165_E8_CARRIED_ERROR = 0.00015144946865312982
# Tolerance for every float comparison against a
# reference in this module. Load-bearing: computed
# floats must never be compared with exact equality
# - an exact-equality assert on a computed float
# passes on 3.12 and fails CI on 3.10/3.11. 1e-9 is
# far above any cross-version ULP drift and far below
# any meaningful error magnitude here.
FLOAT_TOLERANCE = 1e-9
SWEEP_KEYS = (
    "sweep_std",
    "sweep_d101",
    "sweep_d121",
    "sweep_d131",
    "sweep_d151",
    "sweep_r8d71",
    "sweep_r8d81",
    "sweep_r12d111",
)
BIG_KEYS = (
    "big_std",
    "big_d161",
)
MULTISEED_KEYS = (
    "seed152",
    "seed153",
    "seed154",
)
MULTISEED_SEEDS = (151, 152, 153, 154)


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


def ckks_second_bootstrap_evalmod_sweep_demo() -> dict:
    t0 = time.time()
    if not os.path.exists(STAGED_PATH):
        raise RuntimeError(
            "staged results not found at %s; regenerate "
            "them with run_staged.py (Round 166 workspace, "
            "ckks_evalmod_sweep/) - one bootstrap takes "
            "~35-160 s at these moduli, so the 26 "
            "bootstraps are precomputed, not run live"
            % STAGED_PATH)
    with open(STAGED_PATH) as f:
        staged = json.load(f)
    if staged["seed"] != SEED:
        raise RuntimeError(
            "staged results are for seed %r, not seed 151"
            % staged.get("seed"))
    if (staged.get("bootstraps_precomputed") != 26
            or sorted(staged.get("sweep", {}).keys())
            != sorted(SWEEP_KEYS)
            or sorted(k for k in staged.get("big", {}).keys()
                      if k in BIG_KEYS) != sorted(BIG_KEYS)
            or sorted(staged.get("multiseed", {}).keys())
            != sorted(MULTISEED_KEYS)):
        raise RuntimeError(
            "staged results at %s are incomplete "
            "(%r of 26 bootstraps, sweep %r, big %r, "
            "multiseed %r); re-run run_staged.py in the "
            "same directory" % (
                STAGED_PATH,
                staged.get("bootstraps_precomputed"),
                sorted(staged.get("sweep", {}).keys()),
                sorted(staged.get("big", {}).keys()),
                sorted(staged.get("multiseed", {}).keys())))
    for key in SWEEP_KEYS:
        rec = staged["sweep"][key]
        if ("x4_error_after_second_bootstrap" not in rec
                or "second_bootstrap_added_error" not in rec):
            raise RuntimeError(
                "staged sweep setting %s at %s is "
                "incomplete (missing second-bootstrap "
                "errors); re-run run_staged.py"
                % (key, STAGED_PATH))
    for key in MULTISEED_KEYS:
        rec = staged["multiseed"][key]
        if ("x4_error_after_second_bootstrap" not in rec
                or "decomposition_fresh_second_bootstrap"
                not in rec):
            raise RuntimeError(
                "staged multiseed attempt %s at %s is "
                "incomplete (missing second bootstrap or "
                "fresh decomposition); re-run run_staged.py"
                % (key, STAGED_PATH))
    if "sweep_prefix" not in staged:
        raise RuntimeError(
            "staged results at %s are missing the sweep "
            "prefix; re-run run_staged.py" % STAGED_PATH)

    # ---- Live plaintext analyses (cheap, re-run here). ----
    fit_standard = _evalmod_fit_error_wide16(141)
    fit_by_setting = {}
    for key in SWEEP_KEYS:
        ev = staged["sweep"][key]["evalmod"]
        fit_by_setting[key] = _evalmod_fit_error_general(
            ev["range"], ev["sine_degree"])
    for key in BIG_KEYS:
        ev = staged["big"][key]["evalmod"]
        fit_by_setting[key] = _evalmod_fit_error_general(
            ev["range"], ev["sine_degree"])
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

    sweep = staged["sweep"]
    big = staged["big"]
    prefix = staged["sweep_prefix"]
    # ---- Verdicts, recomputed live from the staged errors. ----
    verdicts = {}
    for key in SWEEP_KEYS:
        rec = sweep[key]
        verdicts["%s_second_bootstrap_x4" % key] = _survival(
            rec["x4_error_after_second_bootstrap"], X4_MAX)
        verdicts["%s_second_bootstrap_x8" % key] = _survival(
            rec["x8_error_after_second_bootstrap"], X8_MAX)
    for key in BIG_KEYS:
        rec = big[key]
        verdicts["%s_second_bootstrap_x4" % key] = _survival(
            rec["x4_error_after_second_bootstrap"], X4_MAX)
        verdicts["%s_second_bootstrap_x8" % key] = _survival(
            rec["x8_error_after_second_bootstrap"], X8_MAX)
    # The 0.01 absolute bar is an x^4-scale bar (Round
    # 157): the x^8 signal max (0.00391) is itself
    # below 0.01, so the absolute flag is vacuous for
    # x^8 - judge x^8 by the relative bar only. Mark
    # that on the x^8 verdicts and keep them out of
    # the usable list.
    for key in list(SWEEP_KEYS) + list(BIG_KEYS):
        vkey = "%s_second_bootstrap_x8" % key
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
    # ---- The reproduction check: sweep_std must match
    # Round 165 e8. The comparison uses an absolute
    # tolerance of 1e-9, never exact equality: computed
    # floats can differ by ~1 ULP across Python versions
    # (3.12 Neumaier summation vs 3.10/3.11 naive
    # summation in sum()), and an exact-equality assert
    # on a computed float is what failed Round 164's CI
    # on 3.10/3.11 while passing on 3.12. Any drift
    # above the tolerance is machinery drift, and the
    # demo refuses to report the sweep numbers on
    # drifted machinery.
    std = sweep["sweep_std"]
    reproduction = {
        "control_delta_vs_round165_e8":
            prefix["control"]["stage1_x4_error"]
            - ROUND165_E8_CONTROL_X4,
        "first_scaled_back_delta_vs_round165_e8":
            prefix["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
            - ROUND165_E8_FIRST_SCALED_BACK_X4,
        "second_bootstrap_x4_delta_vs_round165_e8":
            std["x4_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X4,
        "second_bootstrap_x8_delta_vs_round165_e8":
            std["x8_error_after_second_bootstrap"]
            - ROUND165_E8_SECOND_BOOTSTRAP_X8,
        "second_bootstrap_increment_delta_vs_round165_e8":
            std["second_bootstrap_added_error"]
            - ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT,
        "reproduces_round165_e8_within_tolerance": (
            abs(prefix["control"]["stage1_x4_error"]
                - ROUND165_E8_CONTROL_X4)
            <= FLOAT_TOLERANCE
            and abs(prefix["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"]
                - ROUND165_E8_FIRST_SCALED_BACK_X4)
            <= FLOAT_TOLERANCE
            and abs(std["x4_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X4)
            <= FLOAT_TOLERANCE
            and abs(std["x8_error_after_second_bootstrap"]
                    - ROUND165_E8_SECOND_BOOTSTRAP_X8)
            <= FLOAT_TOLERANCE
            and abs(std["second_bootstrap_added_error"]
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
                "first_scaled_back_delta_vs_round165_e8",
                "second_bootstrap_x4_delta_vs_round165_e8",
                "second_bootstrap_x8_delta_vs_round165_e8",
                "second_bootstrap_increment_delta_vs_round165_e8")):
        raise RuntimeError(
            "sweep_std drifted from Round 165 e8 by more "
            "than %g: %r; the machinery changed, do not "
            "trust the sweep numbers" % (
                FLOAT_TOLERANCE, reproduction))
    # ---- Sweep comparison against the standard. ----
    std_err = std["x4_error_after_second_bootstrap"]
    std_incr = std["second_bootstrap_added_error"]
    sweep_table = {}
    for key in SWEEP_KEYS:
        rec = sweep[key]
        sweep_table[key] = {
            "evalmod_range": rec["evalmod"]["range"],
            "evalmod_sine_degree": rec["evalmod"]["sine_degree"],
            "evalmod_arcsin_degree":
                rec["evalmod"]["arcsin_degree"],
            "evalmod_plaintext_fit_error_live":
                fit_by_setting[key],
            "evalmod_plaintext_fit_error_staged":
                rec["evalmod_plaintext_fit_error"],
            "evalmod_levels_consumed":
                rec["evalmod_levels_consumed"],
            "output_modulus_bits":
                rec["output_modulus_bits"],
            "post_evalmod_modulus_limbs":
                (rec["output_modulus_bits"] + 7) // 8,
            "wrap_range": rec["wrap_range"],
            "wrap_range_inside_evalmod_range":
                rec["wrap_range_inside_evalmod_range"],
            "x4_error_after_second_bootstrap":
                rec["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                rec["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                rec["second_bootstrap_added_error"],
            "x4_error_ratio_vs_standard":
                rec["x4_error_after_second_bootstrap"]
                / std_err,
            "increment_ratio_vs_standard":
                rec["second_bootstrap_added_error"] / std_incr,
            "bootstrap_seconds": rec["bootstrap_seconds"],
        }
    # The fit-error check: the live recomputation must
    # agree with the staged value (same grid, same
    # function family) - tolerance 1e-9 absolute on the
    # small fits, relative on the catastrophic one.
    fit_agrees = all(
        abs(fit_by_setting[k]
            - sweep[k]["evalmod_plaintext_fit_error"])
        <= max(FLOAT_TOLERANCE,
               1e-9 * abs(sweep[k]["evalmod_plaintext_fit_error"]))
        for k in SWEEP_KEYS)
    noncatastrophic = [k for k in SWEEP_KEYS
                       if k != "sweep_d101"]
    best_key = min(
        noncatastrophic,
        key=lambda k: sweep[k]["second_bootstrap_added_error"])
    best_incr = sweep[best_key]["second_bootstrap_added_error"]
    best_err = sweep[best_key]["x4_error_after_second_bootstrap"]
    sweep_analysis = {
        "table": sweep_table,
        "plaintext_fit_error_live_matches_staged": fit_agrees,
        "best_same_instance_setting_by_increment": best_key,
        "best_increment": best_incr,
        "best_increment_ratio_vs_standard":
            best_incr / std_incr,
        "best_total": best_err,
        "best_total_ratio_vs_standard": best_err / std_err,
        "settings_worse_than_standard_by_increment": [
            k for k in noncatastrophic
            if sweep[k]["second_bootstrap_added_error"]
            > std_incr],
        "settings_better_than_standard_by_increment": [
            k for k in noncatastrophic
            if sweep[k]["second_bootstrap_added_error"]
            < std_incr],
        "catastrophic_setting": "sweep_d101",
        "catastrophic_increment":
            sweep["sweep_d101"]["second_bootstrap_added_error"],
        "fit_error_does_not_predict_encrypted_error": (
            "d121 (fit 9.7e-03) and d131 (fit 1.5e-05) "
            "differ 1000x in plaintext fit and 2%% in "
            "encrypted error (%.4g vs %.4g); the fit "
            "error is a worst case over v = K +/- 0.05 "
            "for every K, while the actual slots sit "
            "near small fractions"
            % (sweep["sweep_d121"][
                "x4_error_after_second_bootstrap"],
               sweep["sweep_d131"][
                "x4_error_after_second_bootstrap"])),
    }
    # ---- Big-modulus contrast: the same EvalMod on
    # two moduli, and degree 161 against it. ----
    big_std = big["big_std"]
    big_d161 = big["big_d161"]
    big_prefix = big["prefix"]
    big_analysis = {
        "big_prefix_control_x4_error":
            big_prefix["control"]["stage1_x4_error"],
        "big_prefix_control_ratio_vs_sweep_prefix":
            big_prefix["control"]["stage1_x4_error"]
            / prefix["control"]["stage1_x4_error"],
        "big_prefix_first_scaled_back_x4_error":
            big_prefix["first_bootstrap"][
                "x4_error_after_first_bootstrap_scaled_back"],
        "big_prefix_pre_second_bootstrap_x4_error":
            big_prefix["x4_error_before_second_bootstrap"],
        "big_std": {
            "evalmod": big_std["evalmod"],
            "evalmod_plaintext_fit_error_live":
                fit_by_setting["big_std"],
            "evalmod_levels_consumed":
                big_std["evalmod_levels_consumed"],
            "output_modulus_bits":
                big_std["output_modulus_bits"],
            "post_evalmod_modulus_limbs":
                (big_std["output_modulus_bits"] + 7) // 8,
            "wrap_range": big_std["wrap_range"],
            "x4_error_after_second_bootstrap":
                big_std["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                big_std["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                big_std["second_bootstrap_added_error"],
        },
        "big_d161": {
            "evalmod": big_d161["evalmod"],
            "evalmod_plaintext_fit_error_live":
                fit_by_setting["big_d161"],
            "evalmod_levels_consumed":
                big_d161["evalmod_levels_consumed"],
            "output_modulus_bits":
                big_d161["output_modulus_bits"],
            "post_evalmod_modulus_limbs":
                (big_d161["output_modulus_bits"] + 7) // 8,
            "wrap_range": big_d161["wrap_range"],
            "x4_error_after_second_bootstrap":
                big_d161["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                big_d161["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                big_d161["second_bootstrap_added_error"],
        },
        "big_std_x4_ratio_vs_sweep_std":
            big_std["x4_error_after_second_bootstrap"]
            / std_err,
        "big_std_increment_ratio_vs_sweep_std":
            big_std["second_bootstrap_added_error"]
            / std_incr,
        "big_d161_x4_ratio_vs_big_std":
            big_d161["x4_error_after_second_bootstrap"]
            / big_std["x4_error_after_second_bootstrap"],
        "big_d161_increment_ratio_vs_big_std":
            big_d161["second_bootstrap_added_error"]
            / big_std["second_bootstrap_added_error"],
        "big_d161_x4_ratio_vs_sweep_std":
            big_d161["x4_error_after_second_bootstrap"]
            / std_err,
        "big_d161_increment_ratio_vs_sweep_std":
            big_d161["second_bootstrap_added_error"]
            / std_incr,
    }
    # ---- Multi-seed spread of the 2**26 increment
    # (seeds 151-154). Seed 151's chained numbers come
    # from the sweep prefix + sweep_std; its fresh
    # decomposition is Round 165's staged record,
    # cited here as constants.
    ms = staged["multiseed"]
    ms_attempts = {
        151: {
            "control_x4_error":
                prefix["control"]["stage1_x4_error"],
            "first_scaled_back_x4_error":
                prefix["first_bootstrap"][
                    "x4_error_after_first_bootstrap_scaled_back"],
            "x4_error_before_second_bootstrap":
                prefix["x4_error_before_second_bootstrap"],
            "x4_error_after_second_bootstrap":
                std["x4_error_after_second_bootstrap"],
            "x8_error_after_second_bootstrap":
                std["x8_error_after_second_bootstrap"],
            "second_bootstrap_added_error":
                std["second_bootstrap_added_error"],
            "fresh_second_bootstrap_x4_error":
                ROUND165_E8_FRESH_SECOND_BOOTSTRAP_X4,
            "fresh_second_bootstrap_x8_error":
                ROUND165_E8_FRESH_SECOND_BOOTSTRAP_X8,
            "fresh_x4_error_before_bootstrap":
                ROUND165_E8_FRESH_PRE_BOOTSTRAP_X4,
            "bootstrap2_own_added_error":
                ROUND165_E8_BOOTSTRAP2_OWN_ADDED_ERROR,
            "carried_error_before_chained_second_bootstrap":
                ROUND165_E8_CARRIED_ERROR,
            "chained_increment_over_own_noise":
                ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT
                / ROUND165_E8_BOOTSTRAP2_OWN_ADDED_ERROR,
        },
    }
    for seed in (152, 153, 154):
        rec = ms["seed%d" % seed]
        decomp = rec["decomposition_fresh_second_bootstrap"]
        ms_attempts[seed] = {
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
            "fresh_second_bootstrap_x4_error":
                decomp["x4_error_after_fresh_second_bootstrap"],
            "fresh_second_bootstrap_x8_error":
                decomp["x8_error_after_fresh_second_bootstrap"],
            "fresh_x4_error_before_bootstrap":
                decomp["fresh_x4_error_before_bootstrap"],
            "bootstrap2_own_added_error":
                decomp["bootstrap2_own_added_error"],
            "carried_error_before_chained_second_bootstrap":
                decomp[
                    "carried_error_before_chained_second_bootstrap"],
            "chained_increment_over_own_noise":
                decomp["chained_increment_over_own_noise"],
        }
    ms_incr = [ms_attempts[s]["second_bootstrap_added_error"]
               for s in MULTISEED_SEEDS]
    ms_second = [ms_attempts[s]["x4_error_after_second_bootstrap"]
                 for s in MULTISEED_SEEDS]
    ms_control = [ms_attempts[s]["control_x4_error"]
                  for s in MULTISEED_SEEDS]
    ms_first = [ms_attempts[s]["first_scaled_back_x4_error"]
                for s in MULTISEED_SEEDS]
    ms_own = [ms_attempts[s]["bootstrap2_own_added_error"]
              for s in MULTISEED_SEEDS]
    ms_inter = [ms_attempts[s]["chained_increment_over_own_noise"]
                for s in MULTISEED_SEEDS]
    ms_own_over_carried = [
        ms_attempts[s]["bootstrap2_own_added_error"]
        / ms_attempts[s][
            "carried_error_before_chained_second_bootstrap"]
        for s in MULTISEED_SEEDS]
    multiseed = {
        "seeds": list(MULTISEED_SEEDS),
        "attempts_by_seed": ms_attempts,
        "second_bootstrap_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_second)),
        "second_bootstrap_x4_min": min(ms_second),
        "second_bootstrap_x4_max": max(ms_second),
        "second_bootstrap_x4_mean":
            sum(ms_second) / len(ms_second),
        "second_bootstrap_x4_max_over_min":
            max(ms_second) / min(ms_second),
        "second_bootstrap_increment_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_incr)),
        "second_bootstrap_increment_min": min(ms_incr),
        "second_bootstrap_increment_max": max(ms_incr),
        "second_bootstrap_increment_mean":
            sum(ms_incr) / len(ms_incr),
        "second_bootstrap_increment_max_over_min":
            max(ms_incr) / min(ms_incr),
        "control_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_control)),
        "control_x4_min": min(ms_control),
        "control_x4_max": max(ms_control),
        "control_x4_max_over_min":
            max(ms_control) / min(ms_control),
        "first_scaled_back_x4_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_first)),
        "bootstrap2_own_added_error_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_own)),
        "bootstrap2_own_added_error_min": min(ms_own),
        "bootstrap2_own_added_error_max": max(ms_own),
        "bootstrap2_own_added_error_mean":
            sum(ms_own) / len(ms_own),
        "chained_increment_over_own_noise_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_inter)),
        "chained_increment_over_own_noise_min":
            min(ms_inter),
        "chained_increment_over_own_noise_max":
            max(ms_inter),
        "chained_increment_over_own_noise_mean":
            sum(ms_inter) / len(ms_inter),
        "own_noise_over_carried_error_by_seed": dict(
            zip(MULTISEED_SEEDS, ms_own_over_carried)),
        "own_noise_over_carried_error_min":
            min(ms_own_over_carried),
        "own_noise_over_carried_error_max":
            max(ms_own_over_carried),
        "usable_bar_met_on_all_seeds":
            all(v < USABLE for v in ms_second),
        "worst_usable_margin": USABLE - max(ms_second),
        "relative_bar_met_on_all_seeds":
            all(v <= SURVIVE_FRACTION * X4_MAX
                for v in ms_second),
        "seed151_decomposition_provenance": (
            "seed 151's fresh decomposition is Round "
            "165's staged record (constants in this "
            "module); seeds 152-154 were measured in "
            "this round"),
    }
    # ---- The verdict: does any setting beat the
    # standard by a meaningful margin? The bar is the
    # seed spread itself: a setting beats the standard
    # meaningfully only if its increment falls below
    # the LOW end of the multi-seed standard increment
    # range - better than the luckiest seed draws at
    # the standard EvalMod. The same-instance best
    # (d151) sits 0.6% ABOVE that low end; big_d161
    # falls below it, but on a different modulus, so
    # its same-instance contrast (4.1x on the
    # increment, against a 1.8x seed spread) is the
    # comparison that clears the bar - on one
    # instance, unreplicated.
    meaningful = {
        "bar": (
            "a setting beats the standard meaningfully "
            "only if its increment falls below the low "
            "end of the multi-seed standard increment "
            "range (%.4g) - better than the luckiest "
            "seed at the standard EvalMod"
            % min(ms_incr)),
        "multi_seed_increment_range_low": min(ms_incr),
        "multi_seed_increment_range_high": max(ms_incr),
        "multi_seed_increment_max_over_min":
            max(ms_incr) / min(ms_incr),
        "best_same_instance_increment_vs_bar": (
            best_incr / min(ms_incr)),
        "best_same_instance_beats_standard_meaningfully": (
            best_incr < min(ms_incr)),
        "big_d161_increment_vs_bar":
            big_d161["second_bootstrap_added_error"]
            / min(ms_incr),
        "big_d161_increment_ratio_vs_big_std":
            big_d161["second_bootstrap_added_error"]
            / big_std["second_bootstrap_added_error"],
        "big_d161_contrast_clears_seed_spread": (
            big_std["second_bootstrap_added_error"]
            / big_d161["second_bootstrap_added_error"]
            > max(ms_incr) / min(ms_incr)),
        "verdict": (
            "the standard is NOT beaten by a meaningful "
            "margin on its own instance: the best "
            "same-instance setting, %s, has increment "
            "%.4g, %.1f%% ABOVE the low end of the "
            "multi-seed standard increment range "
            "(%.4g) - one seed's luck at the standard "
            "EvalMod (seed 153, %.4g) already matches "
            "it. The cheaper/tighter EvalMod hypothesis "
            "is refuted: every setting with fewer levels "
            "or a tighter range is worse than the "
            "standard. The one contrast that clears the "
            "seed spread is big_d161 vs big_std on the "
            "same instance (increment ratio %.3f, "
            "against a %.2fx seed spread), so degree "
            "161 is a live lead, not a settled win"
            % (best_key, best_incr,
               100 * (best_incr / min(ms_incr) - 1),
               min(ms_incr),
               min(ms_incr),
               big_std["second_bootstrap_added_error"]
               / big_d161["second_bootstrap_added_error"],
               max(ms_incr) / min(ms_incr))),
    }
    # ---- Leading hypothesis for the degree pattern:
    # late-stage limb-count noise. The SlotToCoeff and
    # the arcsin Horner run at the post-EvalMod
    # modulus, so a higher degree leaves a smaller
    # post-EvalMod modulus, fewer limbs there, and less
    # key-switch noise in the last steps - while noise
    # added early is divided away by the subsequent
    # rescales. It fits the degree pattern on both
    # instances and the same-degree modulus contrast,
    # but the R8/R12 settings sit mid-pack where limb
    # count alone would put them worst, so the story
    # is incomplete.
    limb_table = {}
    for key in list(SWEEP_KEYS) + list(BIG_KEYS):
        if key in sweep_table:
            out_bits = sweep_table[key]["output_modulus_bits"]
            err = sweep_table[key][
                "x4_error_after_second_bootstrap"]
        else:
            out_bits = big_analysis[key]["output_modulus_bits"]
            err = big_analysis[key][
                "x4_error_after_second_bootstrap"]
        limb_table[key] = {
            "output_modulus_bits": out_bits,
            "post_evalmod_modulus_limbs":
                (out_bits + 7) // 8,
            "x4_error_after_second_bootstrap": err,
        }
    hypothesis = {
        "hypothesis": (
            "late-stage limb-count noise: the SlotToCoeff "
            "and the arcsin Horner run at the "
            "post-EvalMod modulus, so a higher degree "
            "leaves a smaller post-EvalMod modulus, "
            "fewer limbs there, and less key-switch "
            "noise in the last steps, while noise added "
            "early is divided away by the subsequent "
            "rescales"),
        "post_evalmod_modulus_limbs_by_setting": limb_table,
        "supporting_contrasts": {
            "same_instance_small_degree_up": (
                "R16 on the small instance: 135 levels "
                "(d121, %.4g) -> 145 (d131, %.4g) -> 155 "
                "(std, %.4g) -> 165 (d151, %.4g): error "
                "falls as the post-EvalMod modulus "
                "shrinks (2**911 -> 2**651 -> 2**391 -> "
                "2**131), except the d121/d131 swap, "
                "which is within noise"
                % (sweep["sweep_d121"][
                    "x4_error_after_second_bootstrap"],
                   sweep["sweep_d131"][
                    "x4_error_after_second_bootstrap"],
                   std_err, best_err)),
            "same_instance_big_degree_up": (
                "R16 on the big instance: 155 levels "
                "(big_std, %.4g, post-EvalMod 2**911) -> "
                "175 (big_d161, %.4g, post-EvalMod "
                "2**391): error falls 2.7x"
                % (big_std["x4_error_after_second_bootstrap"],
                   big_d161["x4_error_after_second_bootstrap"])),
            "same_degree_modulus_up": (
                "same EvalMod [-16,16]/141 on two moduli: "
                "sweep_std (qbig 2**4420, post-EvalMod "
                "2**391) %.4g vs big_std (qbig 2**4940, "
                "post-EvalMod 2**911) %.4g - 2.56x worse "
                "on the bigger modulus, same degree"
                % (std_err,
                   big_std["x4_error_after_second_bootstrap"])),
        },
        "counter_evidence": (
            "limb count alone would put the R8 settings "
            "worst (post-EvalMod 2**2211 / 2**1951, "
            "277 / 244 limbs), but they sit mid-pack "
            "(%.4g, %.4g) - their tighter ranges give "
            "smaller Clenshaw intermediates, which "
            "offsets the limb cost, so the story is "
            "incomplete"
            % (sweep["sweep_r8d71"][
                "x4_error_after_second_bootstrap"],
               sweep["sweep_r8d81"][
                "x4_error_after_second_bootstrap"])),
        "status": (
            "hypothesis, not a measurement: it fits the "
            "R16 pattern on both instances and the "
            "modulus contrast, but the d151/d161 gains "
            "are single draws until replicated"),
    }
    # ---- Interaction-term verdict: Round 165's 1.24x
    # was one seed. Across seeds it spans 0.65-1.31x.
    interaction = {
        "round165_single_seed_interaction": (
            ROUND165_E8_SECOND_BOOTSTRAP_INCREMENT
            / ROUND165_E8_BOOTSTRAP2_OWN_ADDED_ERROR),
        "multi_seed_interaction_range": [
            min(ms_inter), max(ms_inter)],
        "multi_seed_interaction_mean":
            sum(ms_inter) / len(ms_inter),
        "interaction_is_seed_noise": (
            min(ms_inter) < 1.0),
        "split_survives": (
            min(ms_own_over_carried) > 1.0),
        "verdict": (
            "SETTLED as seed noise: the chained-over-"
            "fresh interaction spans %.2f-%.2fx across "
            "seeds (mean %.2fx), and seed 153's is "
            "%.2fx - its chained increment is SMALLER "
            "than its fresh own noise - so there is no "
            "systematic ~24%% interaction. The split "
            "itself survives on every seed: own noise "
            "beats carried error by %.2f-%.2fx"
            % (min(ms_inter), max(ms_inter),
               sum(ms_inter) / len(ms_inter),
               ms_attempts[153][
                   "chained_increment_over_own_noise"],
               min(ms_own_over_carried),
               max(ms_own_over_carried))),
    }
    next_lever = {
        "lever": (
            "replicate the degree-161 lead on fresh "
            "seeds, then a third bootstrap on the best "
            "EvalMod"),
        "why": (
            "the sweep refutes the cheaper-EvalMod lever "
            "and leaves one live lead: degree 161 beat "
            "degree 141 by 2.7x on the total and 4.1x on "
            "the increment on the same big instance, and "
            "degree 151 beat the standard on the small "
            "instance too - but both are single draws "
            "inside a 1.8x seed spread, so the next "
            "round should run the d141-vs-d161 contrast "
            "at seeds 152-154 (same instance per seed, "
            "both degrees on it) before trusting it. "
            "The multi-seed spread also sets the new "
            "floor: the standard increment averages "
            "+%.4g across seeds (range %.4g-%.4g), and "
            "bootstrap-2's own noise averages %.4g - "
            "that, not the single-seed +%.4g, is the "
            "number a third bootstrap has to beat"
            % (sum(ms_incr) / len(ms_incr),
               min(ms_incr), max(ms_incr),
               sum(ms_own) / len(ms_own),
               std_incr)),
        "checks_that_must_hold": [
            "the d141-vs-d161 replication runs both "
            "degrees on the SAME instance per seed, as "
            "this round's sweep did, so the contrast is "
            "not confounded by the instance",
            "the replication uses the small modulus "
            "(2**4420): degree 161 needs the 190-level "
            "modulus, and the bigger modulus itself "
            "costs 2.6x on the standard, so a "
            "degree-161 win has to clear that handicap",
            "a third bootstrap starts from the best "
            "EvalMod's chained output, exhausted to "
            "DELTA before the refresh",
        ],
        "caveat": (
            "the d161 lead is one instance and one "
            "draw: big_std itself (%.4g) is the worst "
            "standard draw in the whole round, so part "
            "of the 4.1x contrast may be a bad big_std "
            "draw rather than a good d161 draw - the "
            "replication, not this round, settles it"
            % big_std["second_bootstrap_added_error"]),
    }
    conclusion = (
        "Control reproduction: sweep_std reproduces "
        "Round 165 e8 exactly (control %.4g, first "
        "scaled-back %.4g, second x4 %.4g, x8 %.4g, "
        "increment %+.4g - every delta 0.0, within the "
        "%g tolerance), so the sweep numbers are "
        "measured on unchanged machinery. EvalMod sweep "
        "at DELTA 2**26, eight settings on one seed-151 "
        "instance and one pre-second-bootstrap "
        "ciphertext: the standard [-16,16]/141 lands at "
        "%.4g (increment %+.4g); degree 101 is "
        "catastrophic (%.4g, fit 4.7e18); degrees 121 "
        "and 131 land at %.4g and %.4g despite fit "
        "errors 1000x apart; the tighter ranges land at "
        "%.4g ([-8,8]/71), %.4g ([-8,8]/81) and %.4g "
        "([-12,12]/111) - all worse than the standard, "
        "so the cheaper-EvalMod lever is refuted. The "
        "only same-instance setting better than the "
        "standard is degree 151 (%.4g, increment "
        "%+.4g), 18%% below the standard total - but "
        "the multi-seed spread shows the standard "
        "increment itself spans %+.4g to %+.4g across "
        "seeds 151-154 (mean %+.4g), and seed 153's "
        "standard increment (%+.4g) is marginally "
        "LOWER than d151's, so d151 does not beat the "
        "standard by a meaningful margin. The one "
        "contrast that clears the seed spread is "
        "degree 161 vs 141 on the big instance "
        "(%.4g vs %.4g, increment ratio %.3f) - a live "
        "lead, unreplicated. The bigger modulus itself "
        "costs 2.56x on the standard (big_std %.4g vs "
        "sweep_std %.4g), so degree 161 wins despite "
        "its handicap. Multi-seed: all four seeds meet "
        "the 0.01 usable bar (worst %.4g, margin %.4g) "
        "and the relative bar; the interaction term "
        "spans %.2f-%.2fx (mean %.2fx), so Round 165's "
        "1.24x was seed noise, not a systematic "
        "interaction - while own noise beats carried "
        "error by %.2f-%.2fx on every seed, so the "
        "split survives. Next lever: %s."
        % (prefix["control"]["stage1_x4_error"],
           prefix["first_bootstrap"][
               "x4_error_after_first_bootstrap_scaled_back"],
           std["x4_error_after_second_bootstrap"],
           std["x8_error_after_second_bootstrap"],
           std_incr,
           FLOAT_TOLERANCE,
           std_err, std_incr,
           sweep["sweep_d101"][
               "x4_error_after_second_bootstrap"],
           sweep["sweep_d121"][
               "x4_error_after_second_bootstrap"],
           sweep["sweep_d131"][
               "x4_error_after_second_bootstrap"],
           sweep["sweep_r8d71"][
               "x4_error_after_second_bootstrap"],
           sweep["sweep_r8d81"][
               "x4_error_after_second_bootstrap"],
           sweep["sweep_r12d111"][
               "x4_error_after_second_bootstrap"],
           best_err, best_incr,
           min(ms_incr), max(ms_incr),
           sum(ms_incr) / len(ms_incr),
           min(ms_incr),
           big_d161["x4_error_after_second_bootstrap"],
           big_std["x4_error_after_second_bootstrap"],
           big_std["second_bootstrap_added_error"]
           / big_d161["second_bootstrap_added_error"],
           big_std["x4_error_after_second_bootstrap"],
           std_err,
           max(ms_second), USABLE - max(ms_second),
           min(ms_inter), max(ms_inter),
           sum(ms_inter) / len(ms_inter),
           min(ms_own_over_carried),
           max(ms_own_over_carried),
           next_lever["lever"]))

    return {
        "slots": 4,
        "seed": SEED,
        "input": X,
        "input_x4": X4,
        "input_x8": X8,
        "delta_bits": 26,
        "delta": 1 << 26,
        "bootstrap_modulus_bits_sweep":
            prefix["config"]["bootstrap_modulus_bits"],
        "bootstrap_modulus_bits_big":
            big_prefix["config"]["bootstrap_modulus_bits"],
        "bootstrap_modulus_limbs_sweep":
            prefix["config"]["bootstrap_modulus_limbs"],
        "bootstrap_modulus_limbs_big":
            big_prefix["config"]["bootstrap_modulus_limbs"],
        "evalmod_standard": EVALMOD_STANDARD,
        "evalmod_fit_error_standard_live": fit_standard,
        "evalmod_fit_error_by_setting_live": fit_by_setting,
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
            "fresh_second_bootstrap_x4_error":
                ROUND165_E8_FRESH_SECOND_BOOTSTRAP_X4,
            "bootstrap2_own_added_error":
                ROUND165_E8_BOOTSTRAP2_OWN_ADDED_ERROR,
        },
        "sweep_prefix": prefix,
        "sweep": sweep,
        "sweep_analysis": sweep_analysis,
        "big": big,
        "big_analysis": big_analysis,
        "multiseed_delta26": multiseed,
        "verdicts": verdicts,
        "surviving_attempts": survivors,
        "usable_attempts": usable,
        "reproduction_vs_round165_e8": reproduction,
        "meaningful_margin_verdict": meaningful,
        "late_stage_limb_count_hypothesis": hypothesis,
        "interaction_term_verdict": interaction,
        "next_lever": next_lever,
        "staged": {
            "path": STAGED_PATH,
            "staged_at": staged.get("staged_at"),
            "staged_seconds": staged.get("staged_seconds"),
            "staged_seconds_note":
                staged.get("staged_seconds_note"),
            "bootstraps_precomputed": staged.get("bootstraps_precomputed"),
            "why_staged": staged.get("why_staged"),
        },
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
