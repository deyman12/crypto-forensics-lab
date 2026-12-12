"""Cross-rollup atomicity: all-or-nothing across chains.

Two rollups cannot natively execute one atomic
transaction: each settles separately, so a swap can
half-execute. Three designs close the gap: hashed
timelock contracts (slow, two steps), a shared
sequencer (one ordering, both execute or neither),
and conditional settlement (each rollup's state
update is conditional on the other's proof). This
model compares latency and failure modes.
"""
import random


def cross_rollup_atomicity_demo() -> dict:
    rng = random.Random(20261213)
    trials = 1000
    # HTLC: two steps, each can time out; failure if
    # either party goes offline mid-swap
    htlc_failures = sum(1 for _ in range(trials)
                        if rng.random() < 0.05)
    # shared sequencer: atomic by construction unless
    # the sequencer is down
    shared_failures = sum(1 for _ in range(trials)
                          if rng.random() < 0.005)
    # conditional settlement: atomic if both proofs
    # verify; fails if either rollup's proof is late
    conditional_failures = sum(1 for _ in range(trials)
                               if rng.random() < 0.02)
    return {
        "trials": trials,
        "htlc_failure_rate": round(htlc_failures / trials, 3),
        "shared_sequencer_failure_rate": round(
            shared_failures / trials, 3),
        "conditional_settlement_failure_rate": round(
            conditional_failures / trials, 3),
        "htlc_latency_minutes": 30,
        "shared_sequencer_latency_seconds": 12,
        "conditional_latency_minutes": 15,
    }
