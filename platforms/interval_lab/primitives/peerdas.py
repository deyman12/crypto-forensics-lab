"""PeerDAS: column sampling for blob data availability.

Blobs are erasure-extended into 128 columns; each
node custodies a few columns and samples others.
Reconstruction needs any 64 columns, so withholding
requires hiding half the columns from the whole
network. Sampling confidence compounds across nodes.
"""
import random


def peerdas_demo() -> dict:
    rng = random.Random(19)
    columns = 128
    needed = 64
    # attacker withholds 65 columns (just over half)
    withheld = set(rng.sample(range(columns), 65))
    trials = 1000
    detected = 0
    for _ in range(trials):
        samples = [rng.randrange(columns)
                   for _ in range(8)]
        if any(s in withheld for s in samples):
            detected += 1
    return {
        "columns": columns,
        "reconstruction_threshold": needed,
        "samples_per_node": 8,
        "detection_rate": round(detected / trials, 3),
    }
