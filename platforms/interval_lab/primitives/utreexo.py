"""Utreexo: a UTXO accumulator as a merkle forest.

A full node stores every unspent output. A Utreexo node
stores only the roots of a forest of perfect merkle
trees - one root per power of two, like binary counting
- and spenders attach a proof that their UTXO sits in
one of the trees. Adding a leaf merges trees exactly
like adding 1 in binary; deleting one (a spend) replaces
the leaf with its sibling subtree roots, splitting a
tree. State stays logarithmic while proofs stay short,
trading node storage for bandwidth - the statelessness
direction for validating nodes.
"""
import hashlib


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def _parent(left: bytes, right: bytes) -> bytes:
    return _hash(left + right)


class Forest:
    """Roots indexed by height; leaves tracked in a dict
    for proof generation in this model (a real bridge
    node serves proofs, validators keep only roots)."""

    def __init__(self):
        self.roots = {}          # height -> root hash
        self.trees = {}          # height -> list of leaves
        self.leaf_count = 0

    def add(self, leaf: bytes):
        height = 0
        leaves = [leaf]
        while height in self.roots:
            leaves = self.trees.pop(height) + leaves
            del self.roots[height]
            height += 1
        self.trees[height] = leaves
        self.roots[height] = self._root(leaves)
        self.leaf_count += 1

    def _root(self, leaves: list) -> bytes:
        level = leaves
        while len(level) > 1:
            level = [_parent(level[i], level[i + 1])
                     for i in range(0, len(level), 2)]
        return level[0]

    def prove(self, leaf: bytes):
        for height, leaves in self.trees.items():
            if leaf in leaves:
                index = leaves.index(leaf)
                proof = []
                level = leaves
                idx = index
                while len(level) > 1:
                    proof.append(level[idx ^ 1])
                    level = [_parent(level[i], level[i + 1])
                             for i in range(0, len(level), 2)]
                    idx //= 2
                return height, proof
        return None

    def verify_with_index(self, leaf: bytes, height: int,
                          index: int, proof: list) -> bool:
        if height not in self.roots:
            return False
        current = leaf
        idx = index
        for sibling in proof:
            if idx % 2 == 0:
                current = _parent(current, sibling)
            else:
                current = _parent(sibling, current)
            idx //= 2
        return current == self.roots[height]

    def delete(self, leaf: bytes) -> bool:
        for height, leaves in list(self.trees.items()):
            if leaf in leaves:
                remaining = [l for l in leaves if l != leaf]
                del self.trees[height]
                del self.roots[height]
                self.leaf_count -= 1
                # reinsert survivors; they re-merge into
                # smaller trees, splitting the original
                saved = self.leaf_count
                for survivor in remaining:
                    self.add(survivor)
                self.leaf_count = saved
                return True
        return False


def utreexo_demo() -> dict:
    forest = Forest()
    leaves = [_hash(f"utxo-{i}".encode()) for i in range(13)]
    for leaf in leaves:
        forest.add(leaf)
    # 13 = 8 + 4 + 1: three roots
    roots_before = sorted(forest.roots)
    height, proof = forest.prove(leaves[5])
    index = forest.trees[height].index(leaves[5])
    verifies = forest.verify_with_index(
        leaves[5], height, index, proof)
    forged = forest.verify_with_index(
        _hash(b"utxo-forged"), height, index, proof)
    forest.delete(leaves[5])
    after = forest.prove(leaves[5])
    survivor = forest.prove(leaves[6])
    s_height, s_proof = survivor
    s_index = forest.trees[s_height].index(leaves[6])
    survivor_ok = forest.verify_with_index(
        leaves[6], s_height, s_index, s_proof)
    return {
        "leaves": 13,
        "root_heights": roots_before,
        "root_count": len(roots_before),
        "proof_verifies": verifies,
        "proof_length": len(proof),
        "forged_rejected": not forged,
        "deleted_leaf_gone": after is None,
        "survivor_still_provable": survivor_ok,
        "leaf_count_after_delete": forest.leaf_count,
    }
