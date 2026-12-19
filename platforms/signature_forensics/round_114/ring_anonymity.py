"""Ring signature anonymity in practice: decoy selection.

A ring of 16 gives at most 4 bits of anonymity, and
only if decoys are indistinguishable from the real
spend. Monero samples decoy ages from a gamma
distribution fitted to real spend ages; mismatched
decoy selection (uniform over all outputs) leaks the
real input because real spends skew recent. This
module measures effective anonymity (entropy of the
attacker's posterior) under matched vs mismatched
decoy selection, and verification cost vs ring size
using the lab's LSAG.
"""
import math
import random
import time

from platforms.recovery_workbench.multichain import _ed_mul
from platforms.signature_forensics.round_041.ring_signature import (
    ring_sign, ring_verify)


def effective_anonymity_bits(ring_size, real_age_rank,
                             decoy_age_ranks):
    """Attacker knows real spends follow an exponential
    age distribution; posterior over ring members."""
    weights = []
    for rank in [real_age_rank] + decoy_age_ranks:
        weights.append(math.exp(-rank / 20.0))
    total = sum(weights)
    posterior = [w / total for w in weights]
    entropy = -sum(p * math.log2(p) for p in posterior
                   if p > 0)
    return entropy


def ring_anonymity_demo() -> dict:
    rng = random.Random(20261212)
    ring_size = 16
    trials = 200
    matched_entropy = 0.0
    mismatched_entropy = 0.0
    for _ in range(trials):
        real_rank = int(rng.expovariate(1 / 20.0))
        matched = [int(rng.expovariate(1 / 20.0))
                   for _ in range(ring_size - 1)]
        mismatched = [rng.randrange(10000)
                      for _ in range(ring_size - 1)]
        matched_entropy += effective_anonymity_bits(
            ring_size, real_rank, matched)
        mismatched_entropy += effective_anonymity_bits(
            ring_size, real_rank, mismatched)
    # verification scaling
    timings = {}
    for size in (5, 16):
        secrets_list = [1000 + 111 * i for i in range(size)]
        ring = [_ed_mul(x) for x in secrets_list]
        decoys = [5000 + 77 * i for i in range(size)]
        image, c0, responses = ring_sign(
            b"spend", ring, 2, secrets_list[2],
            alpha=987654, decoy_rs=decoys)
        start = time.time()
        ok = ring_verify(b"spend", ring, image, c0,
                         responses)
        timings[size] = (ok, time.time() - start)
    return {
        "ring_size": ring_size,
        "max_anonymity_bits": 4.0,
        "matched_decoys_effective_bits":
            round(matched_entropy / trials, 2),
        "mismatched_decoys_effective_bits":
            round(mismatched_entropy / trials, 2),
        "verify_ring5_ok": timings[5][0],
        "verify_ring16_ok": timings[16][0],
    }
