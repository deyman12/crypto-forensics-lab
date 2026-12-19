"""Proposer timing games: delaying a block to capture more MEV.

A proposer can delay its block within the slot to
collect more transactions and MEV - but late blocks
risk attesters voting for the parent instead, and
the next proposer may reorg them. The equilibrium
delay balances marginal MEV against the rising
probability of being orphaned. Timing games are why
protocol rules penalize late proposals.
"""
import random


def proposer_timing_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    # MEV grows with delay (more txs arrive), orphan
    # risk grows faster (attesters switch to parent)
    delays = [0, 1, 2, 3, 4, 6, 8, 10]
    results = []
    for delay in delays:
        mev = 0.10 + 0.02 * delay - 0.001 * delay ** 2
        orphan_prob = 0.001 * delay ** 2
        expected = mev * (1 - orphan_prob)
        results.append({
            "delay_seconds": delay,
            "mev": round(mev, 3),
            "orphan_probability": round(orphan_prob, 4),
            "expected_value": round(expected, 4),
        })
    best = max(results, key=lambda r: r["expected_value"])
    # honest vs strategic: fraction of proposers that
    # delay, and the orphan rate that results
    strategic_share = 0.3
    orphans = sum(1 for _ in range(slots)
                  if rng.random() < strategic_share and
                  rng.random() < 0.016)
    return {
        "delay_options": results,
        "equilibrium_delay_seconds":
            best["delay_seconds"],
        "equilibrium_expected_value":
            best["expected_value"],
        "orphaned_blocks_per_1000_slots": orphans,
    }
