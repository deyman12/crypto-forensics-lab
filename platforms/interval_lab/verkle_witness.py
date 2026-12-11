"""Verkle trees: vector commitments shrink witnesses.

A Merkle proof carries a hash per level; a Verkle
proof carries one commitment opening for a wide
(256-ary) tree, so depth collapses from ~17 binary
levels to ~3 and witness size drops by an order of
magnitude - enabling stateless block verification
where witnesses travel with blocks. Size model.
"""
import math


def merkle_witness_bytes(leaves: int,
                         hash_bytes: int = 32) -> int:
    depth = math.ceil(math.log2(leaves))
    return depth * hash_bytes


def verkle_witness_bytes(leaves: int, width: int = 256,
                         commitment_bytes: int = 32,
                         proof_bytes: int = 100) -> int:
    depth = math.ceil(math.log(leaves) / math.log(width))
    return depth * commitment_bytes + proof_bytes


def verkle_demo() -> dict:
    leaves = 2**24  # ~16M accounts
    merkle = merkle_witness_bytes(leaves)
    verkle = verkle_witness_bytes(leaves)
    return {
        "accounts": leaves,
        "merkle_witness_bytes": merkle,
        "verkle_witness_bytes": verkle,
        "reduction_factor": round(merkle / verkle, 1),
    }
