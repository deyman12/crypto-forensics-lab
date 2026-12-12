"""Shared sequencing: one sequencer for many rollups.

Instead of each rollup running its own sequencer,
a shared sequencer orders transactions for all of
them. Rollups keep sovereignty over execution and
settlement, but inclusion and ordering are shared -
which enables cross-rollup transactions in one
block. The tradeoff: the shared sequencer becomes a
single point of liveness and ordering power, so it
needs decentralization (election, rotation, or
based sequencing).
"""
import random


def shared_sequencing_demo() -> dict:
    rng = random.Random(20261213)
    rollups = 5
    slots = 1000
    # each rollup alone: sequencer downtime hits it
    # alone; shared: downtime hits all at once, but
    # the shared sequencer is better resourced
    solo_downtime_prob = 0.02
    shared_downtime_prob = 0.005
    solo_affected = sum(1 for _ in range(slots)
                        if rng.random() < solo_downtime_prob)
    shared_affected = sum(1 for _ in range(slots)
                          if rng.random() <
                          shared_downtime_prob)
    # cross-rollup txs: only possible with shared
    # sequencing (or slow bridging)
    cross_rollup_tx_per_slot = 50
    # sequencer revenue: fees from all rollups
    fee_per_tx = 0.01
    shared_revenue = slots * cross_rollup_tx_per_slot * \
        fee_per_tx * rollups
    return {
        "rollups_sharing_sequencer": rollups,
        "solo_downtime_slots_per_1000": solo_affected,
        "shared_downtime_slots_per_1000": shared_affected,
        "cross_rollup_tx_per_slot": cross_rollup_tx_per_slot,
        "shared_sequencer_revenue_per_1000_slots_usd":
            round(shared_revenue, 2),
        "atomic_cross_rollup_possible": True,
    }
