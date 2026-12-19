"""Data availability sampling: light clients verify by sampling.

Rollup data is erasure-coded 2x: any half of the
shares reconstructs the whole. A light client sampling
k random shares detects a withholding producer (who
must hide over half) with probability 1 - (1/2)^k.
Thirty samples give billion-to-one confidence without
downloading the block - the core of Danksharding and
Celestia-style DA layers.
"""
import random


def detection_probability(samples: int,
                          withheld_fraction: float = 0.5):
    return 1 - withheld_fraction ** samples


def simulate_sampling(samples: int, trials: int,
                      rng: random.Random) -> float:
    detected = 0
    for _ in range(trials):
        # producer withholds half the 1000 shares
        withheld = set(rng.sample(range(1000), 500))
        sampled = [rng.randrange(1000)
                   for _ in range(samples)]
        if any(s in withheld for s in sampled):
            detected += 1
    return detected / trials


def da_demo() -> dict:
    rng = random.Random(8)
    return {
        "samples_10_probability": round(
            detection_probability(10), 4),
        "samples_30_probability": round(
            detection_probability(30), 9),
        "simulated_10": round(
            simulate_sampling(10, 2000, rng), 3),
        "erasure_rate": "2x",
    }
