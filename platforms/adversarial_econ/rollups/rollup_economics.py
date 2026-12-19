"""Rollup economics: revenue, costs, and break-even throughput.

A rollup earns user fees and pays L1 for data
(blobs), proving, and settlement. Margins depend on
throughput: fixed costs dominate at low volume, so
small rollups lose money while large ones are very
profitable. This model computes monthly profit and
loss across TPS levels for an optimistic and a
validity rollup.
"""
import math


def rollup_economics_demo() -> dict:
    fee_per_tx_usd = 0.02
    seconds_per_month = 30 * 24 * 3600
    blob_cost_per_month = 0.39 * 6 * 7200  # 6 blobs/hr
    prover_cost_per_month = 50 * 7200  # per batch-hour
    fixed_cost_per_month = 10_000  # infra + team share
    scenarios = []
    for tps in [1, 10, 50, 200]:
        tx_per_month = tps * seconds_per_month
        revenue = tx_per_month * fee_per_tx_usd
        # optimistic: blobs + fixed; validity adds proving
        opt_cost = blob_cost_per_month + fixed_cost_per_month
        val_cost = opt_cost + prover_cost_per_month
        scenarios.append({
            "tps": tps,
            "monthly_revenue_usd": int(revenue),
            "optimistic_profit_usd": int(revenue - opt_cost),
            "validity_profit_usd": int(revenue - val_cost),
        })
    # break-even TPS for optimistic rollup
    break_even = (blob_cost_per_month + fixed_cost_per_month) / \
        (fee_per_tx_usd * seconds_per_month)
    return {
        "scenarios": scenarios,
        "blob_cost_per_month_usd": int(blob_cost_per_month),
        "prover_cost_per_month_usd": int(prover_cost_per_month),
        "optimistic_break_even_tps": round(break_even, 2),
    }
