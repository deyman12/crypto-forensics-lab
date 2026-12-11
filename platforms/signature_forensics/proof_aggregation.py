"""Recursive proof aggregation: proofs of proofs.

A validity proof can verify other proofs inside its
circuit, forming a tree: 1024 block proofs aggregate
through 10 levels into one root proof the L1 checks
once. Verification cost on-chain becomes constant in
the number of blocks; proving cost grows with the
tree but parallelizes across provers.
"""
import hashlib


def leaf_proof(block_id: int) -> str:
    return hashlib.sha256(
        f"block:{block_id}".encode()).hexdigest()


def aggregate(left: str, right: str) -> str:
    return hashlib.sha256(
        f"agg:{left}:{right}".encode()).hexdigest()


def build_tree(blocks: int) -> tuple:
    level = [leaf_proof(i) for i in range(blocks)]
    levels = 0
    total_proofs = blocks
    while len(level) > 1:
        level = [aggregate(level[i], level[i + 1])
                 for i in range(0, len(level), 2)]
        levels += 1
        total_proofs += len(level)
    return level[0], levels, total_proofs


def aggregation_demo() -> dict:
    root, levels, total = build_tree(1024)
    root2, _, _ = build_tree(1024)
    return {
        "blocks": 1024,
        "tree_levels": levels,
        "total_proofs_generated": total,
        "l1_verifications": 1,
        "deterministic_root": root == root2,
    }
