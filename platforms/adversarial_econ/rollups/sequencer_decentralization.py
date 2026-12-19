"""Sequencer decentralization: rotating sets, elections, and liveness.

A single sequencer is a single point of failure and
censorship. Decentralized designs rotate the
sequencer (round-robin or stake-weighted election),
run a BFT sequencer committee, or fall back to L1
(forced inclusion). This model compares liveness
and censorship resistance across designs.
"""
import random


def sequencer_decentralization_demo() -> dict:
    rng = random.Random(20261213)
    slots = 1000
    # single sequencer: down 2% of slots, censors
    # targeted txs in 100% of its slots
    single_down = sum(1 for _ in range(slots)
                      if rng.random() < 0.02)
    # rotating set of 10: a slot fails only if the
    # chosen sequencer is down (2% each) - same
    # downtime, but no single censor
    rotating_down = sum(1 for _ in range(slots)
                        if rng.random() < 0.02)
    # BFT committee of 10, 7-of-10 honest: fails only
    # if 4+ are down simultaneously
    bft_down = 0
    for _ in range(slots):
        down = sum(1 for _ in range(10)
                   if rng.random() < 0.02)
        if down >= 4:
            bft_down += 1
    # censorship: targeted tx included within 1 slot
    # under rotation (next sequencer is honest with
    # 90% probability), never under a censoring single
    return {
        "slots": slots,
        "single_sequencer_down_slots": single_down,
        "rotating_set_down_slots": rotating_down,
        "bft_committee_down_slots": bft_down,
        "single_sequencer_censors_targeted_tx": True,
        "rotating_set_censorship_window_slots": 1,
        "forced_inclusion_fallback": "L1 after 24h",
    }
