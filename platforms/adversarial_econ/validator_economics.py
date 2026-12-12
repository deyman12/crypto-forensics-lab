"""Validator economics: issuance, APR, and solo-staking break-even.

Issuance falls as the square root of total stake, so
APR drops as more ETH stakes. A solo staker earns
consensus rewards plus execution tips and MEV; a
pooled staker pays a fee. This model computes APR
across stake levels and the break-even hardware cost
for a 32 ETH solo validator.
"""
import math

TOTAL_SUPPLY_ETH = 120_000_000
BASE_REWARD_FACTOR = 64  # per spec, scaled


def issuance_rate(total_staked_eth):
    """Annual issuance as a fraction of total staked."""
    # issuance ~ 164 * sqrt(staked) ETH per year
    # (about 900k ETH/year at 30M staked, ~3% APR)
    annual_issuance = 164 * math.sqrt(total_staked_eth)
    return annual_issuance / total_staked_eth


def validator_economics_demo() -> dict:
    scenarios = []
    for staked in [10_000_000, 30_000_000, 60_000_000]:
        consensus_apr = issuance_rate(staked)
        # execution layer: tips + MEV add ~1.5% APR
        execution_apr = 0.015
        total_apr = consensus_apr + execution_apr
        scenarios.append({
            "total_staked_eth": staked,
            "consensus_apr_pct": round(
                consensus_apr * 100, 2),
            "execution_apr_pct": 1.5,
            "total_apr_pct": round(total_apr * 100, 2),
        })
    # solo staker: 32 ETH, hardware + bandwidth cost
    solo_stake = 32
    solo_apr = issuance_rate(30_000_000) + 0.015
    annual_revenue_eth = solo_stake * solo_apr
    annual_cost_usd = 600  # hardware amortized + power
    eth_price = 3000
    return {
        "scenarios": scenarios,
        "solo_annual_revenue_eth":
            round(annual_revenue_eth, 3),
        "solo_annual_revenue_usd":
            round(annual_revenue_eth * eth_price),
        "solo_annual_cost_usd": annual_cost_usd,
        "solo_profitable": annual_revenue_eth *
        eth_price > annual_cost_usd,
    }
