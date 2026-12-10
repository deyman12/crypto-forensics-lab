"""Taproot script trees: tapleaf hashes and merkle proofs.

A Taproot output commits to an internal key tweaked by
the merkle root of a script tree. Spending by key path
reveals nothing about the tree; spending by script path
reveals one leaf plus a control block - the internal
key and the merkle path proving that leaf was committed.
Leaves hash with the TapLeaf tag over leaf version and
script, branches with TapBranch over the sorted pair,
so proofs are order-independent. Unused branches stay
hidden forever: a 2-of-3 fallback and a timelocked
recovery path can sit behind an output that looks like
any other single-key payment.
"""
import hashlib


def _tagged(tag: str, data: bytes) -> bytes:
    tag_hash = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(tag_hash + tag_hash + data).digest()


def _varint(value: int) -> bytes:
    if value < 0xFD:
        return bytes([value])
    return b"\xfd" + value.to_bytes(2, "little")


def tapleaf_hash(script: bytes, leaf_version: int = 0xC0) -> bytes:
    return _tagged("TapLeaf",
                   bytes([leaf_version])
                   + _varint(len(script)) + script)


def tapbranch_hash(left: bytes, right: bytes) -> bytes:
    first, second = sorted([left, right])
    return _tagged("TapBranch", first + second)


def merkle_root(leaf_hashes: list) -> bytes:
    if len(leaf_hashes) == 1:
        return leaf_hashes[0]
    level = leaf_hashes
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(tapbranch_hash(level[i], level[i + 1]))
        if len(level) % 2:
            nxt.append(level[-1])
        level = nxt
    return level[0]


def merkle_proof(leaf_hashes: list, index: int) -> list:
    proof = []
    level = leaf_hashes
    idx = index
    while len(level) > 1:
        sibling = idx ^ 1
        if sibling < len(level):
            proof.append(level[sibling])
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(tapbranch_hash(level[i], level[i + 1]))
        if len(level) % 2:
            nxt.append(level[-1])
        idx //= 2
        level = nxt
    return proof


def verify_proof(leaf_hash: bytes, proof: list,
                 root: bytes) -> bool:
    current = leaf_hash
    for sibling in proof:
        current = tapbranch_hash(current, sibling)
    return current == root


def taproot_tree_demo() -> dict:
    scripts = [
        b"\x20" + b"\xaa" * 32 + b"\xac",          # key A
        b"\x20" + b"\xbb" * 32 + b"\xac",          # key B
        b"\x03\x00\x35\x0c\xb2\x75"                # timelock
        + b"\x20" + b"\xcc" * 32 + b"\xac",        # recovery
        b"\x20" + b"\xdd" * 32 + b"\xac",          # key D
    ]
    leaves = [tapleaf_hash(s) for s in scripts]
    root = merkle_root(leaves)
    proofs_ok = all(
        verify_proof(leaves[i], merkle_proof(leaves, i), root)
        for i in range(len(leaves)))
    # tampered leaf fails against the same root
    forged = tapleaf_hash(b"\x51")
    forged_ok = verify_proof(
        forged, merkle_proof(leaves, 0), root)
    # branch hashing is order-independent
    order_independent = tapbranch_hash(leaves[0], leaves[1]) \
        == tapbranch_hash(leaves[1], leaves[0])
    return {
        "leaves": len(leaves),
        "merkle_root": root.hex(),
        "all_proofs_verify": proofs_ok,
        "proof_length": len(merkle_proof(leaves, 2)),
        "forged_leaf_rejected": not forged_ok,
        "branch_order_independent": order_independent,
    }
