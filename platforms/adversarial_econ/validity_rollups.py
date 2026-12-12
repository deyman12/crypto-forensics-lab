"""Validity rollups: proof verification, finality, and cost.

A validity (ZK) rollup posts a proof with every
state update; L1 verifies it in constant time and
the state is final immediately - no 7-day challenge
window like optimistic rollups. The tradeoff is
prover cost and circuit complexity. This model
compares finality time and per-transaction cost
between validity and optimistic rollups.
"""
import math


def validity_rollups_demo() -> dict:
    # optimistic: 7-day challenge window; validity:
    # final when the proof verifies (~12 min for
    # proof generation + L1 inclusion)
    optimistic_finality_hours = 7 * 24
    validity_finality_minutes = 12
    # cost per tx: optimistic posts calldata/blobs only;
    # validity adds prover cost amortized over the batch
    batch_tx = 10_000
    blob_cost_per_batch_usd = 0.39
    prover_cost_per_batch_usd = 500.0
    optimistic_cost = blob_cost_per_batch_usd / batch_tx
    validity_cost = (blob_cost_per_batch_usd +
                     prover_cost_per_batch_usd) / batch_tx
    return {
        "optimistic_finality_hours": optimistic_finality_hours,
        "validity_finality_minutes": validity_finality_minutes,
        "finality_speedup": round(
            optimistic_finality_hours * 60 /
            validity_finality_minutes),
        "batch_transactions": batch_tx,
        "optimistic_cost_per_tx_usd": round(
            optimistic_cost, 5),
        "validity_cost_per_tx_usd": round(
            validity_cost, 4),
        "prover_cost_share_pct": round(
            prover_cost_per_batch_usd /
            (blob_cost_per_batch_usd +
             prover_cost_per_batch_usd) * 100, 1),
    }
