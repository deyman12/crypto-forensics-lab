"""MEV burn: burning builder bids instead of paying proposers.

In MEV-Boost the winning builder bid goes to the
proposer, concentrating MEV income on whoever
proposes. MEV burn instead burns the bid (like the
EIP-1559 base fee): the builder still pays, but the
value accrues to all ETH holders through supply
reduction, and proposers earn only a flat attestation
reward. This model compares proposer income variance
and total burn under both designs.
"""
import random


def mev_burn_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    mev_boost_proposer = []
    mev_burn_proposer = []
    burned = []
    for _ in range(slots):
        mev = rng.uniform(0.05, 0.5)
        # MEV-Boost: proposer keeps 96% of the bid
        mev_boost_proposer.append(mev * 0.96)
        # MEV burn: proposer keeps a flat 0.01, the
        # rest is burned
        mev_burn_proposer.append(0.01)
        burned.append(mev * 0.96)
    def _variance(values):
        mean = sum(values) / len(values)
        return sum((v - mean) ** 2 for v in values) / \
            len(values)
    return {
        "slots": slots,
        "mev_boost_avg_proposer_income":
            round(sum(mev_boost_proposer) / slots, 4),
        "mev_burn_avg_proposer_income":
            round(sum(mev_burn_proposer) / slots, 4),
        "mev_boost_income_variance":
            round(_variance(mev_boost_proposer), 4),
        "mev_burn_income_variance":
            round(_variance(mev_burn_proposer), 6),
        "total_burned_per_1000_slots":
            round(sum(burned), 2),
        "burn_accrues_to": "all ETH holders via supply",
    }
