"""SeaSign at a larger prime with a 5-ary challenge space (Round 158).

This module scales the Round 157 SeaSign
(platforms/signature_forensics/csidh_seasign_large.py) on the
challenge axis only: the challenge is now a vector in
{-2, -1, 0, 1, 2}^10, i.e. 5^10 = 9,765,625 challenges
(~23.22 bits of entropy), 165x the 3^10 = 59049 of Round
157. A forger guessing the challenge, or a rewinding
argument that must enumerate challenges, now faces 165x as
many possibilities, and the Fiat-Shamir soundness error per
round drops from 1/59049 to 1/9765625. (Still far from
production SeaSign, which targets ~128 bits of challenge
entropy; see the disclosures at the end of this docstring.)

Why 5^10 and not 3^12. A 3^12 challenge space would need
12 challenge positions, i.e. 12 primes dividing p+1, i.e.
a fresh prime search plus a full CSIDH re-setup at a new
prime, which does not fit the runtime budget. 5^10 keeps
the same prime and the same 10-prime setup and widens the
challenge by using 5-ary digits instead of ternary ones.

Rejection sampling, re-derived for the wider challenge
range. The secret is sk in [-2, 2]^10, the randomness is
r in [-13, 13]^10 (unchanged from Round 157), the
challenge is now e in {-2, -1, 0, 1, 2}^10, and the
response z = r + e - sk is accepted only if every
coordinate lies in [-9, 9]^10. The widest possible shift
is now |e_i - sk_i| <= 2 + 2 = 4 (was 1 + 2 = 3), so the
acceptance window shrinks by one on each side: A = R - 4
= 9. For every possible e and sk, the acceptance window
is fully inside the support of z_i = r_i + e_i - sk_i, so
conditional on acceptance each z_i is exactly uniform
over [-9, 9], independent of sk, e, and the other
coordinates. The acceptance probability is therefore
secret-independent and exactly ((2A + 1) / (2R + 1))^10
= (19/27)^10 ~= 0.0298, i.e. about 33.5 trials per
signature (was (21/27)^10 ~= 0.0806, about 12.4 trials).
The randomness bound R is deliberately left at 13 so
that the acceptance drop from 0.0806 to 0.0298 is a clean
measurement of the cost of widening the challenge range
at fixed randomness; raising R to restore the old
acceptance rate is left as a measured trade-off for a
later round. The demo measures the acceptance rate over
all real signatures against this theory, and repeats the
Round 157 before/after leak comparison at the new
parameters: response means for extreme secrets, supports,
mean gap, and total-variation distance between the
response distributions of the two extreme secrets, before
rejection sampling (Round 155 scheme, r in [-2, 2]^10,
e in {-2, -1, 0, 1, 2}^10, response range [-6, 6]) and
after (real rejection-sampled signatures, plus large
synthetic samples in the random-oracle model).

The isogeny machinery is imported from the Round 157
module (same prime, same ten primes, same class-group
action); only the challenge hash, the rejection bounds,
and the sign/verify wrappers are new here. The class
number at this prime is NOT recomputed here, for the
same reason as in Round 157 (the b-loop counts reduced
forms up to sqrt(p/3) ~ 509,000 at this prime, and the
per-form factorisation cost makes that computation
minutes-long in pure Python); likewise the orders of the
ten prime ideals (and hence whether they generate the
whole class group) are not re-verified at this prime.
The demo does verify the group action itself at the
prime with a key exchange (Alice and Bob derive the same
shared j-invariant) and with keygen/sign/verify.

Remaining toy simplifications, disclosed. The challenge
space is 5^10 = 9765625 (~23 bits), still toy next to
the ~128-bit challenge entropy of production SeaSign,
and the secret/randomness bounds are small. The class
number and the ideal orders at the new prime are
unknown (see above), so no claim is made that the ten
ideals generate the class group. The commitment
distribution is uniform only up to the standard SeaSign
heuristic: given acceptance, r is uniform over a
secret-shifted box of 19^10 values, which is far larger
than the Round 155/156 class number 18625, so the
induced distribution on commitment curves is close to
uniform, but exact uniformity is proven here only for
the response, which is what rejection sampling controls.
The challenge hash is plain SHA-256 over
"commitment_j|message", as in Rounds 155-157.
"""
import hashlib
import math
import random
import time

from platforms.signature_forensics.round_157.csidh_seasign_large import (
    A_BOUND as _LARGE_A_BOUND,
)
from platforms.signature_forensics.round_157.csidh_seasign_large import (
    ELLS,
    E0,
    P,
    R_BOUND,
    _apply_key,
    _is_prime,
    _j_invariant,
    _response_stats,
    _sample_vector,
    _total_variation,
    seasign_large_keygen,
)

SK_BOUND = 2
A_BOUND = 9
CHALLENGE_BASE = 5
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS
EXPECTED_ACCEPTANCE = ((2 * A_BOUND + 1)
                       / (2 * R_BOUND + 1)) ** len(ELLS)

# Sanity: the acceptance window must satisfy R - A = 4,
# the maximum possible |e_i - sk_i| with e_i in {-2..2}
# and sk_i in [-2, 2]; otherwise the accepted response
# would not be exactly uniform and secret-independent.
assert R_BOUND - A_BOUND == 4
assert _LARGE_A_BOUND == 10, "Round 157 acceptance bound"


def _challenge(commitment_j, message):
    """Base-5 challenge: SHA-256 -> integer mod 5^10 ->
    10 base-5 digits mapped to {-2, -1, 0, 1, 2}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 2)
        n //= CHALLENGE_BASE
    if all(v == 0 for v in e):
        e[0] = 1
    return e


# ----------------------------------------------------------------
# SeaSign-style signatures with rejection sampling at the
# 5-ary challenge space.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^10.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^10 and
#   commitment C = [r]E0, challenge e = H(j(C) || m) in
#   {-2, -1, 0, 1, 2}^10, response z = r + e - sk, until
#   every coordinate of z lies in [-A_BOUND, A_BOUND]; that
#   accepted signature is returned. The rejection window is
#   what makes the accepted response uniform over
#   [-A_BOUND, A_BOUND]^10, independent of sk (see the
#   module docstring for the exactness argument: R - A = 4
#   is the maximum possible |e_i - sk_i|).
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def seasign_scaled_keygen(rng, secret=None):
    """Keygen is identical to Round 157 (same secret
    bound, same prime); reuse the Round 157 keygen."""
    return seasign_large_keygen(rng, secret=secret)


def seasign_scaled_sign(keypair, message, rng, max_trials=1000):
    """Sign with rejection sampling. Returns the signature
    dict, including the number of trials (commitments) it
    took; None if no trial was accepted within max_trials."""
    sk = keypair["secret"]
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R_BOUND)
        commitment = _apply_key(E0, r, rng)
        if commitment is None:
            continue
        commitment_j = _j_invariant(commitment)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        if all(-A_BOUND <= v <= A_BOUND for v in z):
            return {"commitment_curve": commitment,
                    "commitment_j": commitment_j,
                    "challenge": e, "response": z,
                    "trials": trial}
    return None


def seasign_scaled_sign_noreject(keypair, message, rng):
    """Round 155 replica at the 5-ary challenge (no
    rejection sampling), kept only as the leaky baseline
    for the before/after comparison: r in [-2, 2]^10,
    z = r + e - sk with e in {-2, -1, 0, 1, 2}^10,
    accepted unconditionally."""
    sk = keypair["secret"]
    r = _sample_vector(rng, SK_BOUND)
    commitment = _apply_key(E0, r, rng)
    if commitment is None:
        return None
    commitment_j = _j_invariant(commitment)
    e = _challenge(commitment_j, message)
    z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
    return {"commitment_curve": commitment,
            "commitment_j": commitment_j,
            "challenge": e, "response": z}


def seasign_scaled_verify(public_curve, message, sig):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0))
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0))
    if rhs is None:
        return False
    return _j_invariant(lhs) == _j_invariant(rhs)


def csidh_seasign_scaled_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P), "prime must be prime"
    assert P % 4 == 3, "p must be 3 mod 4"
    assert P % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 \
        * 37 * 47
    base_j = _j_invariant(E0)
    assert base_j == 1728, "base curve j-invariant"
    t_setup = time.time()

    rng_real = random.Random(158)
    rng_synth = random.Random(15801)

    # --- Key exchange at the same prime (setup check that
    # the class-group action works at the larger prime).
    alice = [2, -1, 1, 0, 1, -2, 1, -1, 2, 0]
    bob = [-1, 1, 0, 2, -1, 1, -1, 2, 0, -2]
    EA = _apply_key(E0, alice, rng_real)
    EB = _apply_key(E0, bob, rng_real)
    EAB = _apply_key(EB, alice, rng_real)
    EBA = _apply_key(EA, bob, rng_real)
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    assert jAB == jBA, "key exchange must agree"
    t_kex = time.time()

    secrets = {
        "all_minus2": [-2] * 10,
        "all_plus2": [2] * 10,
        "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1],
    }

    # --- Before: Round 155 scheme, no rejection sampling.
    # Synthetic response samples (r uniform in [-2, 2]^10,
    # e uniform in {-2, -1, 0, 1, 2}^10, z = r + e - sk):
    # the hash challenge is modelled as uniform, i.e. the
    # random-oracle model for SHA-256. The response range
    # is [-6, 6].
    n_before = 20000
    before_stats = {}
    before_counts = {}
    for name, sk in secrets.items():
        values = []
        counts = {v: 0 for v in range(-6, 7)}
        for _ in range(n_before):
            for i in range(10):
                z = (rng_synth.randint(-SK_BOUND, SK_BOUND)
                     + rng_synth.randint(-2, 2) - sk[i])
                values.append(z)
                counts[z] += 1
        before_stats[name] = _response_stats(values, -6, 6)
        before_stats[name]["expected_mean"] = -sum(sk) / 10
        before_counts[name] = counts
    tv_before = _total_variation(before_counts["all_minus2"],
                                 before_counts["all_plus2"])
    mean_gap_before = round(
        before_stats["all_minus2"]["mean"]
        - before_stats["all_plus2"]["mean"], 4)
    t_before_synth = time.time()

    # Ground the synthetic "before" model with real
    # no-rejection signatures (real commitments, real
    # SHA-256 challenges): their responses must land in
    # the predicted secret-dependent supports.
    before_real = {}
    for name, sk in secrets.items():
        kp = seasign_scaled_keygen(rng_real, secret=sk)
        assert kp is not None, "keygen must succeed"
        values = []
        for i in range(3):
            sig = seasign_scaled_sign_noreject(
                kp, f"seasign scaled round 158 baseline {name} {i}",
                rng_real)
            assert sig is not None, "baseline sign must succeed"
            assert seasign_scaled_verify(
                kp["public_curve"],
                f"seasign scaled round 158 baseline {name} {i}",
                sig), "baseline signature must verify"
            values.extend(sig["response"])
        before_real[name] = {
            "n": len(values),
            "mean": round(sum(values) / len(values), 4),
            "min": min(values),
            "max": max(values),
            "predicted_min": -4 - max(sk),
            "predicted_max": 4 - min(sk),
        }
    t_before_real = time.time()

    # --- After: SeaSign with rejection sampling (real
    # signatures, 15 per secret).
    sigs_per_secret = 15
    after_stats = {}
    after_counts = {}
    total_trials = 0
    total_sigs = 0
    sign_times = []
    verify_times = []
    verify_ok = 0
    first_sig = None
    first_keypair = None
    for name, sk in secrets.items():
        kp = seasign_scaled_keygen(rng_real, secret=sk)
        assert kp is not None, "keygen must succeed"
        values = []
        counts = {v: 0 for v in range(-A_BOUND, A_BOUND + 1)}
        for i in range(sigs_per_secret):
            message = f"seasign scaled round 158 {name} {i}"
            ts = time.time()
            sig = seasign_scaled_sign(kp, message, rng_real)
            sign_times.append(time.time() - ts)
            assert sig is not None, "sign must succeed"
            total_trials += sig["trials"]
            total_sigs += 1
            tv = time.time()
            ok = seasign_scaled_verify(kp["public_curve"],
                                       message, sig)
            verify_times.append(time.time() - tv)
            assert ok, "rejection-sampled signature must verify"
            verify_ok += 1
            values.extend(sig["response"])
            for v in sig["response"]:
                counts[v] += 1
            if first_sig is None:
                first_sig = sig
                first_keypair = kp
        after_stats[name] = _response_stats(values, -A_BOUND,
                                            A_BOUND)
        after_counts[name] = counts
    acceptance_rate = round(total_sigs / total_trials, 4)
    mean_gap_after = round(
        after_stats["all_minus2"]["mean"]
        - after_stats["all_plus2"]["mean"], 4)
    # TV between the two extreme secrets from the REAL
    # signatures (150 response coordinates per secret).
    # At n = 150 over 19 bins this is noise-dominated
    # (expected ~0.2 for two identical uniform
    # distributions), so the tight leak check is the
    # synthetic TV below, computed at n = 5000 accepted
    # signatures per secret.
    tv_after_real = _total_variation(
        after_counts["all_minus2"],
        after_counts["all_plus2"])
    t_after_real = time.time()

    # --- After: large synthetic samples in the
    # random-oracle model (r uniform in [-13, 13]^10, e
    # uniform in {-2, -1, 0, 1, 2}^10, keep z only if
    # every coordinate is in [-9, 9]). Tight statistics
    # for the uniformity / secret-independence claim.
    n_after = 5000
    after_synth_stats = {}
    after_synth_counts = {}
    for name, sk in secrets.items():
        values = []
        counts = {v: 0 for v in range(-A_BOUND, A_BOUND + 1)}
        accepted = 0
        while accepted < n_after:
            zs = []
            ok = True
            for i in range(10):
                z = (rng_synth.randint(-R_BOUND, R_BOUND)
                     + rng_synth.randint(-2, 2) - sk[i])
                if not (-A_BOUND <= z <= A_BOUND):
                    ok = False
                    break
                zs.append(z)
            if not ok:
                continue
            accepted += 1
            values.extend(zs)
            for z in zs:
                counts[z] += 1
        after_synth_stats[name] = _response_stats(
            values, -A_BOUND, A_BOUND)
        after_synth_counts[name] = counts
    tv_after_synth = _total_variation(
        after_synth_counts["all_minus2"],
        after_synth_counts["all_plus2"])
    mean_gap_after_synth = round(
        after_synth_stats["all_minus2"]["mean"]
        - after_synth_stats["all_plus2"]["mean"], 4)
    t_after_synth = time.time()

    # --- Tamper tests on one real rejection-sampled
    # signature: modified message, modified response
    # (still inside [-9, 9]), wrong public key.
    message0 = "seasign scaled round 158 all_minus2 0"
    tamper_message = seasign_scaled_verify(
        first_keypair["public_curve"],
        message0 + " (forged)", first_sig)
    tampered = dict(first_sig)
    tampered["response"] = list(first_sig["response"])
    idx = next(i for i, v in enumerate(tampered["response"])
               if v < A_BOUND)
    tampered["response"][idx] += 1
    tamper_response = seasign_scaled_verify(
        first_keypair["public_curve"], message0, tampered)
    other = seasign_scaled_keygen(rng_real)
    assert other is not None, "tamper keygen must succeed"
    tamper_pubkey = seasign_scaled_verify(
        other["public_curve"], message0, first_sig)
    tamper_rejected = (not tamper_message
                       and not tamper_response
                       and not tamper_pubkey)
    t_tamper = time.time()

    # --- Assertions on the measured claims.
    # Before: response mean tracks -sk (leak), supports
    # nearly disjoint, distributions far apart.
    for name, sk in secrets.items():
        assert abs(before_stats[name]["mean"]
                   - before_stats[name]["expected_mean"]) < 0.05
        assert before_real[name]["min"] >= \
            before_real[name]["predicted_min"]
        assert before_real[name]["max"] <= \
            before_real[name]["predicted_max"]
    assert tv_before > 0.4, "before: secrets far apart"
    assert abs(mean_gap_before - 4.0) < 0.1
    # After: acceptance close to theory, responses uniform
    # and secret-independent, every signature verifies,
    # key exchange agrees.
    assert abs(acceptance_rate - EXPECTED_ACCEPTANCE) < 0.05
    assert verify_ok == total_sigs
    for name in secrets:
        assert abs(after_stats[name]["mean"]) < 1.5
        assert abs(after_synth_stats[name]["mean"]) < 0.1
        assert after_synth_stats[name]["chi2_vs_uniform"] < 40
    assert tv_after_synth < 0.05, "after: secrets indistinguishable"
    assert abs(mean_gap_after_synth) < 0.1
    assert tamper_rejected

    return {
        "scheme": (
            "SeaSign-style Fiat-Shamir over the CSIDH "
            "class-group action with rejection sampling at "
            "a larger prime (SHA-256 challenge in "
            "{-2,-1,0,1,2}^10, response z = r + e - sk, "
            "verify [z]E_pk == [e]C)"),
        "prime": P,
        "prime_factorisation": (
            "p + 1 = 4*3*5*7*11*13*17*19*23*37*47"),
        "primes": list(ELLS),
        "prime_bits": P.bit_length(),
        "base_curve": "y^2 = x^3 + x",
        "base_j": base_j,
        "class_number": None,
        "class_number_note": (
            "not recomputed at this prime: the Round 155 "
            "b-loop counts reduced forms up to sqrt(p/3) "
            "~ 509,000 here, and the per-form factorisation "
            "cost makes it minutes-long in pure Python; "
            "the ideal orders, and whether the ten ideals "
            "generate the class group, are likewise not "
            "re-verified at this prime"),
        "key_exchange_shared_j": jAB,
        "key_exchange_match": jAB == jBA,
        "secret_bound": SK_BOUND,
        "randomness_bound": R_BOUND,
        "acceptance_bound": A_BOUND,
        "rejection_criterion": (
            "accept iff every coordinate of z = r + e - sk "
            "lies in [-9, 9]; R - A = 4 is the maximum "
            "possible |e_i - sk_i| with e_i in {-2..2} and "
            "sk_i in [-2, 2], so the accepted response is "
            "exactly uniform over [-9, 9]^10, independent "
            "of the secret key"),
        "challenge_space": CHALLENGE_SPACE,
        "challenge_space_description": "{-2,-1,0,1,2}^10 (5^10)",
        "challenge_space_bits": round(
            math.log2(CHALLENGE_SPACE), 2),
        "challenge_space_growth_vs_round_157": round(
            CHALLENGE_SPACE / 59049, 1),
        "challenge_base": CHALLENGE_BASE,
        "challenge_positions": CHALLENGE_POSITIONS,
        "challenge_space_pick_reason": (
            "5^10 keeps the same prime and the same "
            "10-prime setup; 3^12 would need 12 primes "
            "dividing p+1, i.e. a fresh prime search plus a "
            "full CSIDH re-setup at a new prime, which does "
            "not fit the runtime budget."),
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(19/27)^10",
        "expected_trials_per_signature": round(
            1 / EXPECTED_ACCEPTANCE, 2),
        "signatures_per_secret": sigs_per_secret,
        "total_signatures": total_sigs,
        "total_trials": total_trials,
        "acceptance_rate": acceptance_rate,
        "mean_sign_seconds": round(
            sum(sign_times) / len(sign_times), 3),
        "max_sign_seconds": round(max(sign_times), 3),
        "mean_verify_seconds": round(
            sum(verify_times) / len(verify_times), 3),
        "max_verify_seconds": round(max(verify_times), 3),
        "verify_ok": verify_ok,
        "verify_all_ok": verify_ok == total_sigs,
        "before_synthetic_samples_per_secret": n_before,
        "before_response_stats": before_stats,
        "before_total_variation_minus2_vs_plus2": tv_before,
        "before_mean_gap_minus2_vs_plus2": mean_gap_before,
        "before_leak": (
            "response mean equals -sk (gap 4.0 between the "
            "two extreme secrets); supports nearly disjoint "
            "([-2,6] for sk=-2 vs [-6,2] for sk=+2); "
            "P(z=6|sk=-2)=1/25, P(z=6|sk=+2)=0"),
        "before_real_signatures_per_secret": 3,
        "before_real_response_stats": before_real,
        "after_response_stats_real": after_stats,
        "after_mean_gap_minus2_vs_plus2_real": mean_gap_after,
        "after_total_variation_minus2_vs_plus2": tv_after_real,
        "after_total_variation_real_note": (
            "real signatures only: 150 response coordinates "
            "per secret over 19 bins, so this TV is "
            "noise-dominated (expected ~0.2 for two "
            "identical uniform distributions at this n); "
            "the tight leak check is the synthetic TV "
            "below at 5000 accepted signatures per secret"),
        "after_synthetic_accepted_per_secret": n_after,
        "after_response_stats_synthetic": after_synth_stats,
        "after_total_variation_minus2_vs_plus2_synthetic":
            tv_after_synth,
        "after_mean_gap_minus2_vs_plus2_synthetic":
            mean_gap_after_synth,
        "after_leak_closed": (
            "accepted response uniform over [-9, 9]^10 for "
            "every secret: per-secret means ~0, ranges "
            "coincide at [-9, 9], chi-square consistent "
            "with uniform, synthetic total-variation "
            "distance between the two extreme secrets "
            f"{tv_after_synth} (was {tv_before}); the "
            f"real-signature TV is {tv_after_real}, "
            "consistent with sampling noise at n = 150"),
        "tamper_message_rejected": not tamper_message,
        "tamper_response_rejected": not tamper_response,
        "tamper_pubkey_rejected": not tamper_pubkey,
        "tamper_rejected": tamper_rejected,
        "tamper_response_index": idx,
        "setup_seconds": round(t_setup - t0, 3),
        "key_exchange_seconds": round(t_kex - t_setup, 3),
        "before_synthetic_seconds": round(
            t_before_synth - t_kex, 1),
        "before_real_seconds": round(
            t_before_real - t_before_synth, 1),
        "after_real_seconds": round(
            t_after_real - t_before_real, 1),
        "after_synthetic_seconds": round(
            t_after_synth - t_after_real, 1),
        "tamper_seconds": round(t_tamper - t_after_synth, 3),
        "total_seconds": round(time.time() - t0, 1),
        "remaining_toy_simplifications": (
            "challenge space only 5^10 = 9765625 (~23 "
            "bits), still toy next to production SeaSign's "
            "~128 bits; small secret / randomness bounds; "
            "class number and ideal orders at the new prime "
            "unknown, so no claim that the ten ideals "
            "generate the class group; commitment "
            "distribution uniform only up to the SeaSign "
            "heuristic (accepted r uniform over a "
            "secret-shifted box of 19^10 values) - exact "
            "uniformity is proven here only for the "
            "response; acceptance fell to ~0.03 at fixed "
            "R = 13, so raising R to restore the Round 157 "
            "acceptance rate is an open trade-off"),
    }
