"""Based rollups: L1 sequencing, preconfs, and liveness.

A based rollup lets the L1 proposer sequence its
transactions - no separate sequencer, no sequencer
fees, no sequencer downtime. The tradeoff: L1 block
time bounds rollup latency, and fast confirmations
need preconfirmations (preconfs) from the next L1
proposer, who can be penalized for breaking them.
Revenue that a centralized sequencer would keep flows
to L1 validators instead.
"""
import random


def based_rollups_demo() -> dict:
    rng = random.Random(20261212)
    slots = 1000
    l1_block_time = 12  # seconds
    # centralized sequencer: 2s soft confirmations
    # based rollup: L1 block time, unless preconf
    preconf_rate = 0.95
    preconf_time = 0.5
    preconf_broken = 0
    latencies = []
    for _slot in range(slots):
        if rng.random() < preconf_rate:
            latencies.append(preconf_time)
            if rng.random() < 0.001:
                preconf_broken += 1
        else:
            latencies.append(l1_block_time)
    avg_latency = sum(latencies) / slots
    # revenue: sequencer fees vs L1
    daily_tx = 1_000_000
    sequencer_fee_per_tx = 0.01
    based_fee_per_tx = 0.002  # only L1 data cost
    return {
        "slots": slots,
        "avg_confirmation_seconds": round(avg_latency, 2),
        "preconf_rate": preconf_rate,
        "preconfs_broken": preconf_broken,
        "centralized_sequencer_daily_revenue_usd":
            daily_tx * sequencer_fee_per_tx,
        "based_rollup_daily_l1_revenue_usd":
            daily_tx * based_fee_per_tx,
        "separate_sequencer_needed": False,
        "l1_finality_seconds": l1_block_time * 2 * 32,
    }
