"""Mutation for MWC generators: the multiplier table.

Rounds 21-23 mutated the LCG constants, the affine-hash
coefficients, and the counter salt. The remaining registry
family with unpublished-parameter variants is the MWC1616
class: the same multiply-with-carry structure with
different multiplier pairs. An auditor who knows the
structure but not the build tries a table of candidate
pairs; each pair re-opens the full seed window.
"""
import hashlib

from labcore.crypto import N
from labcore.fastpub import pub_of_fast

# Candidate multiplier pairs (a0, a1) for the two-limb
# MWC1616 structure: the deployed pair first, then the
# variants an auditor's table would carry.
MWC_PAIRS = [
    (18273, 36909),   # the deployed JSBN pair
    (18030, 36909),
    (18273, 31727),
    (21463, 1291),
    (20077, 42045),
    (16358, 17961),
]


def mwc_key(seed: int, a0: int, a1: int) -> int:
    s0, s1 = seed & 0xFFFFFFFF, (seed >> 16) & 0xFFFFFFFF
    out = []
    for _ in range(8):
        s0 = (a0 * (s0 & 0xFFFF) + (s0 >> 16)) & 0xFFFFFFFF
        s1 = (a1 * (s1 & 0xFFFF) + (s1 >> 16)) & 0xFFFFFFFF
        out.append(((s0 & 0xFFFF) << 16) | (s1 & 0xFFFF))
    blob = b"".join(o.to_bytes(4, "big") for o in out)
    return int.from_bytes(hashlib.sha256(blob).digest(), "big") % N


def discover_mwc_variant(victim_pubs: set,
                         window=(1_500_000_000, 1_500_000_600)):
    total = 0
    for a0, a1 in MWC_PAIRS:
        for seed in range(window[0], window[1]):
            total += 1
            if pub_of_fast(mwc_key(seed, a0, a1)) in victim_pubs:
                return {"pair": (a0, a1), "seed": seed,
                        "total_candidates": total}
    return {"pair": None, "seed": None, "total_candidates": total}


def mwc_mutation_demo() -> dict:
    # the seed must exercise both limbs: a seed below 2^16
    # leaves the second limb at zero forever, and pairs that
    # share a0 become indistinguishable - a real modelling
    # trap this demo now avoids and documents.
    victim_pair = MWC_PAIRS[2]
    pub = pub_of_fast(mwc_key(1_500_000_300, *victim_pair))
    return discover_mwc_variant({pub})
