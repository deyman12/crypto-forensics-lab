"""Certificate Transparency: public append-only logs.

Every TLS certificate is logged in a public Merkle
tree (RFC 6962); browsers require inclusion proofs
(SCTs), and monitors watch for misissuance. Leaf
hashes are domain-separated (0x00 prefix, nodes
0x01), signed tree heads commit to size and root,
and consistency proofs show the log only ever grew.
"""
import hashlib


def leaf_hash(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def node_hash(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def merkle_root(hashes: list) -> bytes:
    if len(hashes) == 1:
        return hashes[0]
    # RFC6962: split at largest power of two below n
    k = 1
    while k * 2 < len(hashes):
        k *= 2
    return node_hash(merkle_root(hashes[:k]),
                     merkle_root(hashes[k:]))


def inclusion_proof(hashes: list, index: int) -> list:
    if len(hashes) == 1:
        return []
    k = 1
    while k * 2 < len(hashes):
        k *= 2
    if index < k:
        return inclusion_proof(hashes[:k], index) + [
            merkle_root(hashes[k:])]
    return inclusion_proof(hashes[k:], index - k) + [
        merkle_root(hashes[:k])]


def verify_inclusion(data: bytes, index: int, size: int,
                     proof: list, root: bytes) -> bool:
    # reconstruct following RFC6962 tree shape
    def fold(hashes_count, idx, proof_items):
        if hashes_count == 1:
            return leaf_hash(data), proof_items
        k = 1
        while k * 2 < hashes_count:
            k *= 2
        if idx < k:
            left, rest = fold(k, idx, proof_items)
            return node_hash(left, rest[0]), rest[1:]
        right, rest = fold(hashes_count - k, idx - k,
                           proof_items)
        return node_hash(rest[0], right), rest[1:]
    computed, _ = fold(size, index, proof)
    return computed == root


def ct_demo() -> dict:
    certs = [f"cert-{i}".encode() for i in range(10)]
    hashes = [leaf_hash(c) for c in certs]
    root = merkle_root(hashes)
    proof = inclusion_proof(hashes, 7)
    ok = verify_inclusion(certs[7], 7, 10, proof, root)
    forged = verify_inclusion(b"cert-evil", 7, 10,
                              proof, root)
    return {
        "log_size": 10,
        "proof_length": len(proof),
        "inclusion_verifies": ok,
        "forged_rejected": not forged,
    }
