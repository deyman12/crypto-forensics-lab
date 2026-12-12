"""Issuance curve reform: capping the security budget.

Current issuance grows with the square root of
stake, so the security budget grows without bound
as more ETH stakes. Reform proposals cap issuance
(flat curve above a threshold, or a declining curve)
to bound ETH dilution and discourage excessive
staking that crowds out DeFi. This model compares
total issuance and validator APR under three curves
across stake levels.
"""
import math


def current_issuance(staked):
    return 164 * math.sqrt(staked)


def capped_issuance(staked, cap_at=30_000_000):
    return 164 * math.sqrt(min(staked, cap_at))


def declining_issuance(staked):
    # issuance falls after 30M staked
    base = 164 * math.sqrt(staked)
    if staked <= 30_000_000:
        return base
    return base * (30_000_000 / staked) ** 0.5


def issuance_curve_demo() -> dict:
    scenarios = []
    for staked in [10_000_000, 30_000_000, 60_000_000,
                   100_000_000]:
        current = current_issuance(staked)
        capped = capped_issuance(staked)
        declining = declining_issuance(staked)
        scenarios.append({
            "total_staked_eth": staked,
            "current_issuance_eth": int(current),
            "capped_issuance_eth": int(capped),
            "declining_issuance_eth": int(declining),
            "current_apr_pct": round(
                current / staked * 100, 2),
            "capped_apr_pct": round(
                capped / staked * 100, 2),
        })
    return {
        "scenarios": scenarios,
        "cap_threshold_eth": 30_000_000,
        "capped_savings_at_100m_eth": int(
            current_issuance(100_000_000) -
            capped_issuance(100_000_000)),
    }
