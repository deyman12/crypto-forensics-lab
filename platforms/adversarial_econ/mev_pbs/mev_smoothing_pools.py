"""MEV smoothing pools: sharing block rewards across validators.

MEV is lumpy: most blocks earn little, a few earn a
lot. A smoothing pool collects all MEV from member
validators and redistributes it evenly, so a solo
validator's income approaches the network average
instead of a lottery. This model compares income
variance for solo validators inside and outside a
pool, and the pool's fee tradeoff.
"""
import random


def mev_smoothing_pools_demo() -> dict:
    rng = random.Random(20261213)
    validators = 100
    blocks = 1000
    # each block's MEV is heavy-tailed: mostly small,
    # occasionally huge
    block_mev = [rng.uniform(0.01, 0.1) if
                 rng.random() < 0.9 else
                 rng.uniform(1.0, 5.0)
                 for _ in range(blocks)]
    total_mev = sum(block_mev)
    # solo: a validator proposes ~blocks/validators
    # times; income is a lottery over its few blocks
    solo_incomes = []
    for _ in range(validators):
        proposals = rng.randint(5, 15)
        income = sum(rng.choice(block_mev)
                     for _ in range(proposals))
        solo_incomes.append(income)
    # pooled: everyone gets total/validators minus fee
    pool_fee = 0.02
    pooled_income = total_mev * (1 - pool_fee) / validators
    def _variance(values):
        mean = sum(values) / len(values)
        return sum((v - mean) ** 2 for v in values) / \
            len(values)
    return {
        "validators": validators,
        "blocks": blocks,
        "total_mev": round(total_mev, 2),
        "solo_mean_income": round(
            sum(solo_incomes) / validators, 2),
        "solo_income_variance": round(
            _variance(solo_incomes), 2),
        "pooled_income_per_validator":
            round(pooled_income, 2),
        "pooled_income_variance": 0.0,
        "pool_fee_pct": 2,
    }
