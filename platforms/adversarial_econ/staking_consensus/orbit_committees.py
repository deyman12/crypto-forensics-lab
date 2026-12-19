"""Orbit committees: SSF without all validators every slot.

Single-slot finality needs 2/3 of stake to attest in
one slot, but asking a million validators to sign
every 12 seconds is heavy. Orbit committees rotate a
random subset (an orbit) each slot: the orbit is
large enough that an adversary controlling 1/3 of
stake still cannot fake 2/3 of the orbit except with
negligible probability. This model measures that
probability across orbit sizes.
"""
import math
import random


def orbit_failure_probability(orbit_size, adv_share=1/3):
    """Probability an orbit is 2/3 adversarial when
    the adversary holds 1/3 of stake. Binomial tail:
    P(X >= 2/3 * orbit)."""
    threshold = math.ceil(2 * orbit_size / 3)
    # log-space binomial tail (avoids huge integers)
    prob = 0.0
    for k in range(threshold, orbit_size + 1):
        log_pmf = math.lgamma(orbit_size + 1) - \
            math.lgamma(k + 1) - \
            math.lgamma(orbit_size - k + 1) + \
            k * math.log(adv_share) + \
            (orbit_size - k) * math.log(1 - adv_share)
        prob += math.exp(log_pmf)
    return prob


def orbit_committees_demo() -> dict:
    rng = random.Random(20261212)
    sizes = [128, 512, 2048, 8192]
    results = []
    for size in sizes:
        failure = orbit_failure_probability(size)
        results.append({
            "orbit_size": size,
            "failure_probability": failure,
        })
    # simulation check at size 512
    trials = 20000
    failures = 0
    for _ in range(trials):
        adversarial = sum(1 for _ in range(512)
                          if rng.random() < 1/3)
        if adversarial >= 2 * 512 / 3:
            failures += 1
    return {
        "orbit_sizes": results,
        "simulated_failure_rate_512": failures / trials,
        "full_validator_set": 1_000_000,
        "attestation_load_reduction_8192":
            1_000_000 // 8192,
    }
