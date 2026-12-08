"""Probabilistic hypothesis ranking (naive Bayes over evidence).

The point-score ranking (prioritize.py) is transparent but
arbitrary. This module expresses the same knowledge as
probabilities: a prior over families, and for each evidence
feature a likelihood under each family. Posteriors are then
comparable across cases and update multiplicatively as new
evidence arrives. The numbers are stated assumptions, printed
with the result - the model's honesty is that its inputs are
visible.
"""
import math

FAMILIES = ("brainwallet", "counter-hash", "mwc1616-timestamp",
            "lcg32", "device-prng")

PRIORS = {"brainwallet": 0.30, "counter-hash": 0.10,
          "mwc1616-timestamp": 0.20, "lcg32": 0.15, "device-prng": 0.25}

# P(feature | family)
LIKELIHOODS = {
    "device_model_known": {
        "brainwallet": 0.05, "counter-hash": 0.10,
        "mwc1616-timestamp": 0.20, "lcg32": 0.35, "device-prng": 0.90},
    "creation_window_known": {
        "brainwallet": 0.20, "counter-hash": 0.20,
        "mwc1616-timestamp": 0.85, "lcg32": 0.55, "device-prng": 0.30},
    "human_chosen_secret": {
        "brainwallet": 0.90, "counter-hash": 0.05,
        "mwc1616-timestamp": 0.05, "lcg32": 0.05, "device-prng": 0.05},
    "sequential_pattern": {
        "brainwallet": 0.05, "counter-hash": 0.85,
        "mwc1616-timestamp": 0.10, "lcg32": 0.45, "device-prng": 0.20},
    "browser_wallet_era": {
        "brainwallet": 0.45, "counter-hash": 0.10,
        "mwc1616-timestamp": 0.90, "lcg32": 0.25, "device-prng": 0.05},
}


def posterior(evidence: dict) -> list:
    """evidence: {feature: True} for observed features.
    Returns [(family, posterior_probability)] sorted descending."""
    logp = {f: math.log(PRIORS[f]) for f in FAMILIES}
    for feature, present in evidence.items():
        if not present or feature not in LIKELIHOODS:
            continue
        for f in FAMILIES:
            logp[f] += math.log(LIKELIHOODS[feature][f])
    top = max(logp.values())
    weights = {f: math.exp(v - top) for f, v in logp.items()}
    total = sum(weights.values())
    ranked = sorted(weights.items(), key=lambda kv: -kv[1])
    return [(f, round(w / total, 4)) for f, w in ranked]
