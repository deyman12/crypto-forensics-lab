"""Rainbow staking: heavy and light staking tiers.

Today every validator carries the same duties and
the same 32 ETH. Rainbow staking splits duties:
heavy stakers (large operators) do finalization work
and earn more, light stakers (solo operators, even
small stake) do lighter duties and earn less - but
stay in the validator set. The design keeps solo
stakers economically viable while SSF raises the
load, and decentralization is measured by the
Nakamoto coefficient of each tier.
"""
import random


def _nakamoto_coefficient(weights):
    total = sum(weights)
    sorted_weights = sorted(weights, reverse=True)
    cumulative = 0.0
    for i, weight in enumerate(sorted_weights, 1):
        cumulative += weight
        if cumulative > total / 3:
            return i
    return len(weights)


def rainbow_staking_demo() -> dict:
    rng = random.Random(20261212)
    # 100 heavy operators with 10k-100k ETH, 10000
    # light solo stakers with 32 ETH
    heavy = [rng.uniform(10_000, 100_000) for _ in
             range(100)]
    light = [32.0 for _ in range(10_000)]
    all_stake = heavy + light
    nakamoto_all = _nakamoto_coefficient(all_stake)
    nakamoto_light_only = _nakamoto_coefficient(light)
    heavy_share = sum(heavy) / sum(all_stake)
    # duties: heavy do finalization (SSF), light do
    # attestations only; rewards proportional to
    # duties with a light-tier floor
    heavy_apr = 0.04
    light_apr = 0.03
    return {
        "heavy_operators": len(heavy),
        "light_stakers": len(light),
        "heavy_stake_share": round(heavy_share, 2),
        "nakamoto_coefficient_all": nakamoto_all,
        "nakamoto_coefficient_light_only":
            nakamoto_light_only,
        "heavy_apr_pct": round(heavy_apr * 100, 1),
        "light_apr_pct": round(light_apr * 100, 1),
        "solo_stakers_remain_in_set": True,
    }
