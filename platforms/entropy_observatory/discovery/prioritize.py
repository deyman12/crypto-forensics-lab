"""Evidence-based hypothesis prioritization.

Experiment 15 tested families in a fixed order. Real incident
work ranks hypotheses by what the evidence suggests: a known
device model promotes device-PRNG families, a known creation
window promotes timestamp families, a human-chosen wallet
promotes phrase families. Scores are transparent points, not a
black box - every point names the evidence that awarded it.
"""
RULES = (
    # (evidence key, family, points, reason)
    ("device_model_known", "device-prng", 5, "victims share a device model"),
    ("device_model_known", "lcg32", 2, "device firmware often uses small LCG-style seeds"),
    ("creation_window_known", "mwc1616-timestamp", 5, "creation time bounds a timestamp seed"),
    ("creation_window_known", "lcg32", 1, "time-seeded LCGs share the window"),
    ("human_chosen_secret", "brainwallet", 5, "the secret was chosen by a person"),
    ("sequential_pattern", "counter-hash", 4, "addresses suggest sequential generation"),
    ("sequential_pattern", "lcg32", 2, "sequential seeds are an LCG failure mode"),
    ("browser_wallet_era", "mwc1616-timestamp", 4, "browser wallets of the era used MWC-class PRNGs"),
    ("browser_wallet_era", "brainwallet", 1, "the same era popularized brainwallets"),
)

BASE_FAMILIES = ("brainwallet", "counter-hash", "mwc1616-timestamp",
                 "lcg32", "device-prng")


def prioritize(evidence: dict) -> list:
    """evidence: {rule_key: True/False}. Returns [(family, score,
    [reasons])] sorted by score descending."""
    scores = {name: 0 for name in BASE_FAMILIES}
    reasons = {name: [] for name in BASE_FAMILIES}
    for key, family, points, reason in RULES:
        if evidence.get(key):
            scores[family] += points
            reasons[family].append(f"+{points}: {reason}")
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [(name, score, reasons[name]) for name, score in ranked]
