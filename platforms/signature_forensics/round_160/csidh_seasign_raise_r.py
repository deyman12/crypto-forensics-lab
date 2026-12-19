"""SeaSign acceptance restored by raising R (Round 160).

This module extends the Round 159 SeaSign
(platforms/signature_forensics/csidh_seasign_larger.py) on
exactly the trade-off that module left open: at the fresh
50-bit prime p = 922565315211539 with the 5^12 challenge
space {-2, -1, 0, 1, 2}^12, the randomness bound was left
at R = 13, so acceptance fell to (19/27)^12 ~= 0.0147
(measured 0.0156 over 45 signatures / 2881 trials) from
(19/27)^10 ~= 0.0298 in Round 158. Here R is raised, in
two steps, keeping the R - A = 4 relation the Round 159
module documents (the maximum possible |e_i - sk_i| with
e_i in {-2..2} and sk_i in [-2, 2]):

- R = 17, A = 13: expected acceptance (27/35)^12 ~= 0.0444,
  about 22.5 trials per signature.
- R = 21, A = 17: expected acceptance (35/43)^12 ~= 0.0846,
  about 11.8 trials per signature.

That is a 3.0x / 5.8x acceptance recovery over R = 13 at
the same 5^12 challenge space, and 1.5x / 2.8x over the
Round 158 rate (19/27)^10 ~= 0.0298 - the R = 21 rate
exceeds the Round 158 rate even though the challenge
space is 25x larger. The price is a wider randomness
support (2R + 1 values per coordinate instead of 27) and
a wider acceptance window (2A + 1 values instead of 19),
so each trial costs more group-action steps (the
randomness vector has larger entries) and each accepted
response carries more bits - but the uniformity argument
is unchanged: for every possible e and sk, the acceptance
window [-A, A] is fully inside the support of
z_i = r_i + e_i - sk_i (because |e_i - sk_i| <= 4 = R - A),
so conditional on acceptance each z_i is exactly uniform
over [-A, A], independent of sk, e, and the other
coordinates. The leak therefore stays closed at every R,
which the demo measures rather than assumes: synthetic
after-statistics (5000 accepted signatures per secret)
and real-signature statistics (45 signatures per R) at
both new R values, against the same leaky no-reject
baseline the Round 159 module staged (response mean
equals -sk, total-variation distance 0.6395 between the
two extreme secrets before rejection sampling).

What this module reuses, and what is new. Key
generation, the group action, the challenge hash, and
verification are imported unchanged from the Round 159
module - verification is R-independent (it checks
[z]E_pk == [e]C and recomputes e from the commitment,
never the bounds), so the same verifier covers R = 13,
17, and 21. Only the signing loop is re-implemented,
parameterised by (R, A); the Round 159 sign function
hard-codes its module globals. The staged drivers live
in the round workspace (seasign_raise_r/, NOT /tmp,
which VM restarts clear); each stage writes per-stage
JSON plus a log recording the stage command, seed,
input size, and start time, and the signature stage
checkpoints after each secret so a restart resumes from
the last completed secret. The staged artifacts ship
with this module, so the demo loads them and runs only
a small live set: one fresh keygen and two fresh
signatures (sign + verify) per R, re-verification of
two staged signatures per R, and the four tamper tests
live per R.

Measured costs (before the staged run). One _apply_key
with a full R = 17 randomness vector takes ~0.19 s and
with R = 21 ~0.22 s (was ~0.14 s at R = 13 on this VM
quiet), so a signature costs ~22.5 * 0.19 s ~= 4.3 s at
R = 17 and ~11.8 * 0.22 s ~= 2.6 s at R = 21, and each
45-signature batch stages in a few minutes.

Remaining toy simplifications, disclosed. Same as
Round 159: the challenge space is 5^12 = 244140625
(~28 bits), still toy next to production SeaSign's
~128 bits; small secret / randomness bounds; the class
number and ideal orders at this prime are unknown, so
no claim is made that the twelve ideals generate the
class group; the commitment distribution is uniform
only up to the SeaSign heuristic - exact uniformity is
proven here only for the response, which is what
rejection sampling controls. Raising R widens the
accepted response range (2A + 1 = 27 values at R = 17,
35 at R = 21, vs 19 at R = 13), which is the intended
cost of restoring acceptance; it does not weaken the
uniformity argument, because the window still satisfies
R - A = 4.
"""
import json
import math
import os
import random
import time

from platforms.signature_forensics.round_159.csidh_seasign_larger import (
    A_BOUND as _A13,
)
from platforms.signature_forensics.round_159.csidh_seasign_larger import (
    EXPECTED_ACCEPTANCE as _EXPECTED_13,
)
from platforms.signature_forensics.round_159.csidh_seasign_larger import (
    P,
    R_BOUND as _R13,
)
from platforms.signature_forensics.round_159.csidh_seasign_larger import (
    CHALLENGE_POSITIONS,
    CHALLENGE_SPACE,
    E0,
    ELLS,
    SK_BOUND,
    _apply_key,
    _challenge,
    _counts_from_values,
    _is_prime,
    _j_invariant,
    _load_stage as _load_larger_stage,
    _response_stats,
    _sample_vector,
    _sig_from_json,
    _total_variation,
    seasign_larger_keygen,
    seasign_larger_verify,
)

# New randomness bounds and their acceptance windows,
# keeping R - A = 4. R = 13 / A = 9 is the Round 159
# baseline, loaded from that module's staged artifacts
# for comparison, not re-run here.
R_CONFIGS = {
    17: {"acceptance_bound": 13},
    21: {"acceptance_bound": 17},
}
BASELINE_R = _R13
BASELINE_A = _A13

SECRETS = {
    "all_minus2": [-2] * 12,
    "all_plus2": [2] * 12,
    "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1],
}

assert all(R - cfg["acceptance_bound"] == 4
           for R, cfg in R_CONFIGS.items())
assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47


def expected_acceptance(R, A):
    """Acceptance probability ((2A + 1) / (2R + 1))^12."""
    return ((2 * A + 1) / (2 * R + 1)) ** CHALLENGE_POSITIONS


EXPECTED_ACCEPTANCE = {
    R: expected_acceptance(R, cfg["acceptance_bound"])
    for R, cfg in R_CONFIGS.items()
}


def seasign_raise_r_sign(keypair, message, rng, R, A,
                         max_trials=2000):
    """Sign with rejection sampling at bound (R, A).

    Same loop as the Round 159 signer, parameterised:
    r in [-R, R]^12, commitment C = [r]E0, challenge
    e = H(j(C) || m) in {-2, -1, 0, 1, 2}^12, response
    z = r + e - sk, accepted only if every coordinate of
    z lies in [-A, A]. Returns the signature dict
    including the trial count, or None if no trial was
    accepted within max_trials."""
    sk = keypair["secret"]
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R)
        commitment = _apply_key(E0, r, rng)
        if commitment is None:
            continue
        commitment_j = _j_invariant(commitment)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        if all(-A <= v <= A for v in z):
            return {"commitment_curve": commitment,
                    "commitment_j": commitment_j,
                    "challenge": e, "response": z,
                    "trials": trial}
    return None


# Verification is R-independent: it recomputes e from
# the commitment and checks [z]E_pk == [e]C, never the
# bounds. The Round 159 verifier therefore covers
# R = 13, 17, and 21 unchanged.
seasign_raise_r_verify = seasign_larger_verify


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_raise_r_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver in round160/seasign_raise_r/ first")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_raise_r_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P), "prime must be prime"
    assert P % 4 == 3, "p must be 3 mod 4"
    assert P % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    base_j = _j_invariant(E0)
    assert base_j == 1728, "base curve j-invariant"
    t_setup = time.time()

    # --- Load staged artifacts: per-R signature batches
    # and synthetic after-statistics, plus one tamper
    # stage covering both R values.
    sigs_stage = {}
    after_synth = {}
    for R in R_CONFIGS:
        sigs_stage[R] = _load_stage(f"stage3_r{R}.json")
        after_synth[R] = _load_stage(f"stage4_synth_r{R}.json")
    tamper_stage = _load_stage("stage5_tamper.json")
    # --- Round 159 baseline (R = 13) for comparison,
    # loaded from that module's shipped staged artifacts.
    larger_sigs = _load_larger_stage("stage3_signatures.json")
    larger_before = _load_larger_stage("stage2_before.json")
    t_load = time.time()

    # --- Re-derive the staged leak numbers from the
    # staged counts (checks the staged JSON, not just its
    # summary fields).
    def _norm_counts(d):
        return {int(k): v for k, v in d.items()}

    before_counts = {n: _norm_counts(c) for n, c in
                     larger_before["before_counts"].items()}
    tv_before = _total_variation(
        before_counts["all_minus2"],
        before_counts["all_plus2"])
    assert abs(tv_before
               - larger_before["before_total_variation"]) < 0.001

    per_r = {}
    for R, cfg in R_CONFIGS.items():
        A = cfg["acceptance_bound"]
        stage = sigs_stage[R]
        synth = after_synth[R]
        assert stage["secrets"] == SECRETS, \
            f"staged secrets must match (R={R})"
        assert stage["randomness_bound"] == R
        assert stage["acceptance_bound"] == A
        assert stage["verify_ok"] == stage["total_signatures"]
        after_counts = {n: _norm_counts(c) for n, c in
                        stage["after_counts"].items()}
        tv_after_real = _total_variation(
            after_counts["all_minus2"],
            after_counts["all_plus2"])
        assert abs(tv_after_real
                   - stage["after_total_variation_real"]) < 0.001
        synth_counts = {n: _norm_counts(c) for n, c in
                        synth["after_synth_counts"].items()}
        tv_after_synth = _total_variation(
            synth_counts["all_minus2"],
            synth_counts["all_plus2"])
        assert abs(tv_after_synth
                   - synth["after_total_variation_synthetic"]) \
            < 0.001
        per_r[R] = {
            "stage": stage,
            "synth": synth,
            "tv_after_real": tv_after_real,
            "tv_after_synth": tv_after_synth,
        }
    t_recheck = time.time()

    # --- Live set per R: one fresh keygen, two fresh
    # signatures (sign + verify), re-verification of two
    # staged signatures, and the four tamper tests live.
    rng_live = random.Random(1609)
    live = {}
    for R, cfg in R_CONFIGS.items():
        A = cfg["acceptance_bound"]
        stage = sigs_stage[R]
        kp = seasign_larger_keygen(rng_live,
                                   secret=SECRETS["mixed"])
        assert kp is not None, f"live keygen must succeed (R={R})"
        live_sigs = []
        live_sign_times = []
        live_verify_times = []
        live_verify_ok = 0
        for i in range(2):
            message = f"seasign raise r round 160 R{R} live mixed {i}"
            ts = time.time()
            sig = seasign_raise_r_sign(kp, message, rng_live, R, A)
            live_sign_times.append(time.time() - ts)
            assert sig is not None, f"live sign must succeed (R={R})"
            tv = time.time()
            ok = seasign_raise_r_verify(kp["public_curve"],
                                        message, sig)
            live_verify_times.append(time.time() - tv)
            assert ok, f"live signature must verify (R={R})"
            live_verify_ok += 1
            live_sigs.append(sig)

        staged_reverify = []
        for name in ("all_minus2", "mixed"):
            entry = stage["signatures"][name][0]
            sig = _sig_from_json(entry)
            pk_curve = tuple(stage["public_curves"][name])
            ok = seasign_raise_r_verify(
                pk_curve,
                f"seasign raise r round 160 R{R} {name} 0", sig)
            assert ok, f"staged signature {name} 0 must verify " \
                       f"live (R={R})"
            staged_reverify.append({"secret": name,
                                    "verified": ok})

        # Tamper tests, live, on the first staged
        # signature (all_minus2 0): modified message,
        # modified response (still inside [-A, A]),
        # modified challenge, wrong public key. All four
        # must be rejected.
        first_entry = stage["signatures"]["all_minus2"][0]
        first_sig = _sig_from_json(first_entry)
        first_pk = tuple(stage["public_curves"]["all_minus2"])
        message0 = f"seasign raise r round 160 R{R} all_minus2 0"
        tamper_message = seasign_raise_r_verify(
            first_pk, message0 + " (forged)", first_sig)
        tampered = dict(first_sig)
        tampered["response"] = list(first_sig["response"])
        idx = next(i for i, v in enumerate(tampered["response"])
                   if v < A)
        tampered["response"][idx] += 1
        tamper_response = seasign_raise_r_verify(
            first_pk, message0, tampered)
        tampered_ch = dict(first_sig)
        tampered_ch["challenge"] = list(first_sig["challenge"])
        tampered_ch["challenge"][0] = \
            -2 if tampered_ch["challenge"][0] == 2 else \
            tampered_ch["challenge"][0] + 1
        tamper_challenge = seasign_raise_r_verify(
            first_pk, message0, tampered_ch)
        other = seasign_larger_keygen(rng_live)
        assert other is not None, \
            f"tamper keygen must succeed (R={R})"
        tamper_pubkey = seasign_raise_r_verify(
            other["public_curve"], message0, first_sig)
        tamper_rejected = (not tamper_message
                           and not tamper_response
                           and not tamper_challenge
                           and not tamper_pubkey)
        assert tamper_rejected, \
            f"all four tamper tests must reject (R={R})"
        # The staged tamper stage must agree with the
        # live run.
        staged_t = tamper_stage["per_r"][str(R)]
        assert staged_t["tamper_rejected"] is True
        assert staged_t["tamper_message_rejected"] is True
        assert staged_t["tamper_response_rejected"] is True
        assert staged_t["tamper_challenge_rejected"] is True
        assert staged_t["tamper_pubkey_rejected"] is True
        live[R] = {
            "public_j": kp["public_j"],
            "live_sign_trials": [s["trials"] for s in live_sigs],
            "live_sign_seconds": [round(t, 3)
                                  for t in live_sign_times],
            "live_verify_ok": live_verify_ok,
            "live_verify_seconds": [round(t, 3)
                                    for t in live_verify_times],
            "staged_reverify": staged_reverify,
            "tamper_message_rejected": not tamper_message,
            "tamper_response_rejected": not tamper_response,
            "tamper_challenge_rejected": not tamper_challenge,
            "tamper_pubkey_rejected": not tamper_pubkey,
            "tamper_rejected": tamper_rejected,
            "tamper_response_index": idx,
        }
    t_live = time.time()

    # --- Assertions on the staged claims, per R.
    before_stats = larger_before["before_response_stats"]
    mean_gap_before = round(
        before_stats["all_minus2"]["mean"]
        - before_stats["all_plus2"]["mean"], 4)
    assert tv_before > 0.4, "before: secrets far apart"
    assert abs(mean_gap_before - 4.0) < 0.1
    results = {}
    for R, cfg in R_CONFIGS.items():
        A = cfg["acceptance_bound"]
        stage = sigs_stage[R]
        synth = after_synth[R]
        d = per_r[R]
        acceptance_rate = stage["acceptance_rate"]
        assert abs(acceptance_rate
                   - EXPECTED_ACCEPTANCE[R]) < 0.05
        after_stats = stage["after_response_stats_real"]
        synth_stats = synth["after_response_stats_synthetic"]
        for name in SECRETS:
            assert abs(after_stats[name]["mean"]) < 1.5
            assert abs(synth_stats[name]["mean"]) < 0.1
            # Sanity bound only (chi2 df = 2A: 26 at R = 17,
            # 34 at R = 21, so the mean is 26 / 34); the tight
            # leak check is the synthetic TV below.
            assert synth_stats[name]["chi2_vs_uniform"] < 80
        assert d["tv_after_synth"] < 0.05, \
            f"after: secrets indistinguishable (R={R})"
        mean_gap_after_synth = round(
            synth_stats["all_minus2"]["mean"]
            - synth_stats["all_plus2"]["mean"], 4)
        assert abs(mean_gap_after_synth) < 0.1
        mean_gap_after = round(
            after_stats["all_minus2"]["mean"]
            - after_stats["all_plus2"]["mean"], 4)
        results[R] = {
            "randomness_bound": R,
            "acceptance_bound": A,
            "rejection_criterion": (
                "accept iff every coordinate of z = r + e - sk "
                f"lies in [-{A}, {A}]; R - A = 4 is the maximum "
                "possible |e_i - sk_i| with e_i in {-2..2} and "
                "sk_i in [-2, 2], so the accepted response is "
                f"exactly uniform over [-{A}, {A}]^12, "
                "independent of the secret key"),
            "expected_acceptance_rate": round(
                EXPECTED_ACCEPTANCE[R], 4),
            "expected_acceptance_formula": (
                f"(({2 * A + 1})/({2 * R + 1}))^12"),
            "expected_trials_per_signature": round(
                1 / EXPECTED_ACCEPTANCE[R], 2),
            "signatures_per_secret":
                stage["signatures_per_secret"],
            "total_signatures": stage["total_signatures"],
            "total_trials": stage["total_trials"],
            "acceptance_rate": acceptance_rate,
            "acceptance_growth_vs_r13": round(
                acceptance_rate / larger_sigs["acceptance_rate"], 2),
            "acceptance_growth_vs_round_158": round(
                acceptance_rate / 0.0298, 2),
            "mean_sign_seconds_staged":
                stage["mean_sign_seconds"],
            "max_sign_seconds_staged":
                stage["max_sign_seconds"],
            "mean_verify_seconds_staged":
                stage["mean_verify_seconds"],
            "max_verify_seconds_staged":
                stage["max_verify_seconds"],
            "verify_ok": stage["verify_ok"],
            "verify_all_ok": stage["verify_ok"]
                == stage["total_signatures"],
            "staged_signature_seconds":
                stage["elapsed_seconds"],
            "after_response_stats_real": after_stats,
            "after_mean_gap_minus2_vs_plus2_real": mean_gap_after,
            "after_total_variation_minus2_vs_plus2":
                d["tv_after_real"],
            "after_total_variation_real_note": (
                "real signatures only: 180 response coordinates "
                f"per secret over {2 * A + 1} bins, so this TV is "
                "noise-dominated (expected ~0.18 for two "
                "identical uniform distributions at this n); "
                "the tight leak check is the synthetic TV "
                "below at 5000 accepted signatures per secret"),
            "after_synthetic_accepted_per_secret":
                synth["n_after"],
            "after_response_stats_synthetic": synth_stats,
            "after_total_variation_minus2_vs_plus2_synthetic":
                d["tv_after_synth"],
            "after_mean_gap_minus2_vs_plus2_synthetic":
                mean_gap_after_synth,
            "after_leak_closed": (
                "accepted response uniform over "
                f"[-{A}, {A}]^12 for every secret: per-secret "
                "means ~0, ranges coincide at "
                f"[-{A}, {A}], chi-square consistent with "
                "uniform, synthetic total-variation distance "
                "between the two extreme secrets "
                f"{d['tv_after_synth']} (was {tv_before}); the "
                f"real-signature TV is {d['tv_after_real']}, "
                "consistent with sampling noise at n = 180"),
            "after_synthetic_seconds_staged":
                synth["elapsed_seconds"],
            "live_keygen_public_j": live[R]["public_j"],
            "live_signatures": 2,
            "live_sign_trials": live[R]["live_sign_trials"],
            "live_sign_seconds": live[R]["live_sign_seconds"],
            "live_verify_ok": live[R]["live_verify_ok"],
            "live_verify_seconds":
                live[R]["live_verify_seconds"],
            "staged_signatures_reverified_live":
                live[R]["staged_reverify"],
            "tamper_message_rejected":
                live[R]["tamper_message_rejected"],
            "tamper_response_rejected":
                live[R]["tamper_response_rejected"],
            "tamper_challenge_rejected":
                live[R]["tamper_challenge_rejected"],
            "tamper_pubkey_rejected":
                live[R]["tamper_pubkey_rejected"],
            "tamper_rejected": live[R]["tamper_rejected"],
            "tamper_response_index":
                live[R]["tamper_response_index"],
            "tamper_seconds_staged":
                tamper_stage["elapsed_seconds"],
        }

    baseline = {
        "randomness_bound": BASELINE_R,
        "acceptance_bound": BASELINE_A,
        "expected_acceptance_rate": round(_EXPECTED_13, 4),
        "expected_acceptance_formula": "(19/27)^12",
        "expected_trials_per_signature": round(1 / _EXPECTED_13, 2),
        "total_signatures": larger_sigs["total_signatures"],
        "total_trials": larger_sigs["total_trials"],
        "acceptance_rate": larger_sigs["acceptance_rate"],
        "verify_ok": larger_sigs["verify_ok"],
        "mean_sign_seconds_staged":
            larger_sigs["mean_sign_seconds"],
    }
    # The Round 159 synthetic after-TV lives in its stage 4
    # artifact, not the stage 3 file.
    larger_synth = _load_larger_stage("stage4_after_synth.json")
    baseline["after_total_variation_minus2_vs_plus2_synthetic"] = \
        larger_synth["after_total_variation_synthetic"]
    baseline["after_total_variation_minus2_vs_plus2_real"] = \
        larger_sigs["after_total_variation_real"]

    trade_off = (
        "Raising R restores acceptance without reopening the "
        "leak. At R = 17 acceptance is "
        f"{results[17]['acceptance_rate']} (expected "
        f"{results[17]['expected_acceptance_rate']}), "
        f"{results[17]['acceptance_growth_vs_r13']}x the R = 13 "
        f"rate {larger_sigs['acceptance_rate']}; at R = 21 it is "
        f"{results[21]['acceptance_rate']} (expected "
        f"{results[21]['expected_acceptance_rate']}), "
        f"{results[21]['acceptance_growth_vs_r13']}x the R = 13 "
        "rate and "
        f"{results[21]['acceptance_growth_vs_round_158']}x the "
        "Round 158 rate 0.0298, so R = 21 more than restores "
        "the Round 158 acceptance at a 25x larger challenge "
        "space. The synthetic total-variation distance "
        "between the two extreme secrets stays below 0.05 "
        "at both R values "
        f"({results[17]['after_total_variation_minus2_vs_plus2_synthetic']} "
        "at R = 17, "
        f"{results[21]['after_total_variation_minus2_vs_plus2_synthetic']} "
        "at R = 21, vs 0.0081 at R = 13), so the leak stays "
        "closed: the uniformity argument depends only on "
        "R - A = 4, which holds at every R tried. "
        "Verification is unaffected - 45/45 staged "
        "signatures verify at each R, the live signatures "
        "verify, and all four tamper tests reject at each "
        "R. The cost of raising R is a wider randomness "
        "support and a wider accepted response range "
        "(27 values at R = 17, 35 at R = 21, vs 19 at "
        "R = 13), plus a slower trial (larger randomness "
        "entries mean more group-action steps per "
        "commitment); the trial-count saving dominates, so "
        "mean signing time per signature falls with R. No "
        "R value tried breaks verification or the "
        "uniformity argument.")

    return {
        "scheme": (
            "SeaSign-style Fiat-Shamir over the CSIDH "
            "class-group action with rejection sampling at "
            "a fresh prime (SHA-256 challenge in "
            "{-2,-1,0,1,2}^12, response z = r + e - sk, "
            "verify [z]E_pk == [e]C) - Round 160 raises the "
            "rejection-sampling bound R"),
        "prime": P,
        "prime_factorisation": (
            "p + 1 = 4*3*5*7*11*13*17*19*23*29*37*41*47"),
        "primes": list(ELLS),
        "prime_bits": P.bit_length(),
        "base_curve": "y^2 = x^3 + x",
        "base_j": base_j,
        "class_number": None,
        "class_number_note": (
            "not recomputed at this prime: the Round 155 "
            "b-loop counts reduced forms up to sqrt(p/3) "
            "~ 15,600,000 here, far beyond a minutes-long "
            "pure-Python computation; the ideal orders, and "
            "whether the twelve ideals generate the class "
            "group, are likewise not re-verified at this "
            "prime"),
        "secret_bound": SK_BOUND,
        "challenge_space": CHALLENGE_SPACE,
        "challenge_space_description": "{-2,-1,0,1,2}^12 (5^12)",
        "challenge_space_bits": round(math.log2(CHALLENGE_SPACE), 2),
        "challenge_base": 5,
        "challenge_positions": CHALLENGE_POSITIONS,
        "baseline_r13": baseline,
        "before_synthetic_samples_per_secret":
            larger_before["n_before"],
        "before_response_stats": before_stats,
        "before_total_variation_minus2_vs_plus2": tv_before,
        "before_mean_gap_minus2_vs_plus2": mean_gap_before,
        "before_leak": (
            "response mean equals -sk (gap 4.0 between the "
            "two extreme secrets); supports nearly disjoint "
            "([-2,6] for sk=-2 vs [-6,2] for sk=+2); "
            "P(z=6|sk=-2)=1/25, P(z=6|sk=+2)=0"),
        "per_r": {str(R): results[R] for R in R_CONFIGS},
        "trade_off": trade_off,
        "setup_seconds": round(t_setup - t0, 3),
        "load_staged_seconds": round(t_load - t_setup, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "live_seconds": round(t_live - t_recheck, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_raise_r_" + n) for n in
            ("stage3_r17.json", "stage3_r21.json",
             "stage4_synth_r17.json", "stage4_synth_r21.json",
             "stage5_tamper.json")],
        "remaining_toy_simplifications": (
            "challenge space only 5^12 = 244140625 (~28 "
            "bits), still toy next to production SeaSign's "
            "~128 bits; small secret / randomness bounds; "
            "class number and ideal orders at the new prime "
            "unknown, so no claim that the twelve ideals "
            "generate the class group; commitment "
            "distribution uniform only up to the SeaSign "
            "heuristic (accepted r uniform over a "
            "secret-shifted box of (2A+1)^12 values) - exact "
            "uniformity is proven here only for the "
            "response; raising R widens the accepted "
            "response range, which is the intended cost of "
            "restoring acceptance"),
    }
