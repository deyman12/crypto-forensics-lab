"""Portfolio rebalancing: keeping allocations on target.

Rebalancing sells what drifted up and buys what
drifted down, back to target weights. A threshold
keeps it from trading on noise: rebalance only
when an asset is more than 5 points off target.
The cost is fees and taxable events, so the
discipline is to rebalance on a schedule or a
threshold, not on every market move.
"""
import random


def portfolio_rebalancing_demo() -> dict:
    rng = random.Random(20261213)
    targets = {"ETH": 0.50, "BTC": 0.30, "USDC": 0.20}
    # current weights after a rally
    current = {"ETH": 0.62, "BTC": 0.28, "USDC": 0.10}
    total = 100000
    threshold = 0.05
    drift = {a: round(current[a] - targets[a], 2)
             for a in targets}
    needs_rebalance = any(abs(d) > threshold
                          for d in drift.values())
    # trades to restore targets
    trades = {a: round(
        (targets[a] - current[a]) * total, 2)
        for a in targets}
    # rebalancing quarterly vs never: volatility drag
    return {
        "total_usd": total,
        "targets": targets,
        "current": current,
        "drift": drift,
        "threshold": threshold,
        "needs_rebalance": needs_rebalance,
        "trades_usd": trades,
        "rebalance_schedule": "quarterly or 5pt drift",
    }
