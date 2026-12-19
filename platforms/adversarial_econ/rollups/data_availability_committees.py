"""Data availability committees: trusted attestation vs sampling.

A data availability committee (DAC) is a small set
of parties that sign that data is available. DACs
are cheap and fast but trust the committee: if a
majority colludes, data can be withheld while
attestations claim otherwise. DAS replaces that
trust with sampling. This model compares the
collusion thresholds and failure costs of both, and
a hybrid where a DAC attestation is backed by DAS.
"""
import random


def data_availability_committees_demo() -> dict:
    rng = random.Random(20261213)
    # DAC of 10 members, 7-of-10 threshold: collusion
    # needs 7 members; each member corrupt with 10%
    # probability
    dac_size = 10
    dac_threshold = 7
    # exact binomial tail: P(>=7 corrupt of 10, p=0.1)
    import math
    dac_failure_prob = sum(
        math.comb(dac_size, k) * 0.10 ** k *
        0.90 ** (dac_size - k)
        for k in range(dac_threshold, dac_size + 1))
    # DAS: 30 samples, data 50% withheld
    das_failure = 0.5 ** 30
    # hybrid: DAC attests AND 30 samples verify
    hybrid_failure = dac_failure_prob * das_failure
    return {
        "dac_size": dac_size,
        "dac_threshold": dac_threshold,
        "dac_collusion_probability": dac_failure_prob,
        "das_failure_probability": das_failure,
        "hybrid_failure_probability": hybrid_failure,
        "trust_assumption_dac": "7-of-10 honest",
        "trust_assumption_das": "1 honest sampler",
    }
