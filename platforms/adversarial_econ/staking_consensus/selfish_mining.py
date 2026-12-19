"""Selfish mining: withholding blocks for outsized revenue.

Eyal and Sirer showed a miner who withholds found
blocks and releases them strategically earns more
than their hashrate share once above a threshold
(1/3 in the worst case, lower with network advantage
gamma). Honest miners waste work on orphaned blocks.
Simulated with the standard state machine: lead 0, 1,
2+; publish on catch-up.
"""
import random


def simulate(alpha: float, gamma: float, rounds: int,
             rng: random.Random) -> float:
    lead = 0
    race = False
    selfish_blocks = 0
    honest_blocks = 0
    for _ in range(rounds):
        selfish_finds = rng.random() < alpha
        if race:
            race = False
            if selfish_finds:
                selfish_blocks += 2
            elif rng.random() < gamma:
                selfish_blocks += 1
                honest_blocks += 1
            else:
                honest_blocks += 2
            lead = 0
        elif lead == 0:
            if selfish_finds:
                lead = 1
            else:
                honest_blocks += 1
        elif lead == 1:
            if selfish_finds:
                lead = 2
            else:
                race = True
        else:  # lead >= 2
            if selfish_finds:
                lead += 1
            else:
                selfish_blocks += 1
                lead -= 1
    total = selfish_blocks + honest_blocks
    return selfish_blocks / total if total else 0.0


def selfish_demo() -> dict:
    rng = random.Random(2)
    small = simulate(0.20, 0.0, 200000, rng)
    large = simulate(0.40, 0.0, 200000, rng)
    return {
        "alpha_20_revenue_share": round(small, 3),
        "alpha_20_profitable": small > 0.20,
        "alpha_40_revenue_share": round(large, 3),
        "alpha_40_profitable": large > 0.40,
    }
