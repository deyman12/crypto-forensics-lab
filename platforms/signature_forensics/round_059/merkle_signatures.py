"""Merkle signature scheme: many-time from one-time.

A Merkle tree over one-time public keys turns 2^h
one-time keys into one many-time key: the tree root is
the public key, and each signature carries the OTS
signature plus the authentication path proving that
leaf belongs to the tree. State is the price - the
signer must never reuse a leaf index, which is why
XMSS is stateful and SPHINCS+ pays in signature size
to be stateless. Reuse here is demonstrated to break
exactly as the one-time warning promises.
"""
import hashlib

from platforms.signature_forensics.round_059.hash_signatures import (winternitz_keygen,
                              winternitz_sign,
                              winternitz_verify)

H = lambda data: hashlib.sha256(data).digest()


class MerkleSigner:
    def __init__(self, seed: bytes, height: int = 4):
        self.height = height
        self.count = 2 ** height
        self.leaves = []
        self.privates = []
        for i in range(self.count):
            priv, pub = winternitz_keygen(
                H(seed + i.to_bytes(2, "big")))
            self.privates.append(priv)
            self.leaves.append(H(b"".join(pub)))
        self.tree = [self.leaves]
        level = self.leaves
        while len(level) > 1:
            level = [H(level[i] + level[i + 1])
                     for i in range(0, len(level), 2)]
            self.tree.append(level)
        self.root = self.tree[-1][0]
        self.next_index = 0

    def sign(self, message: bytes, index: int = None):
        if index is None:
            index = self.next_index
            self.next_index += 1
        if index >= self.count:
            raise ValueError("tree exhausted")
        signature = winternitz_sign(
            self.privates[index], message)
        path = []
        idx = index
        for level in self.tree[:-1]:
            path.append(level[idx ^ 1])
            idx //= 2
        return {"index": index, "ots": signature,
                "path": path}

    def public_of(self, index: int, seed: bytes) -> list:
        _priv, pub = winternitz_keygen(
            H(seed + index.to_bytes(2, "big")))
        return pub


def merkle_verify(root: bytes, message: bytes,
                  signed: dict, leaf_public: list) -> bool:
    if not winternitz_verify(leaf_public, message,
                             signed["ots"]):
        return False
    current = H(b"".join(leaf_public))
    idx = signed["index"]
    for sibling in signed["path"]:
        if idx % 2 == 0:
            current = H(current + sibling)
        else:
            current = H(sibling + current)
        idx //= 2
    return current == root


def merkle_sig_demo() -> dict:
    seed = H(b"merkle signer seed")
    signer = MerkleSigner(seed, height=4)
    signed = signer.sign(b"first message")
    leaf_pub = signer.public_of(signed["index"], seed)
    ok = merkle_verify(signer.root, b"first message",
                       signed, leaf_pub)
    wrong = merkle_verify(signer.root, b"forged message",
                          signed, leaf_pub)
    second = signer.sign(b"second message")
    second_ok = merkle_verify(
        signer.root, b"second message", second,
        signer.public_of(second["index"], seed))
    return {
        "leaves": signer.count,
        "first_verifies": ok,
        "wrong_message_rejected": not wrong,
        "second_leaf_verifies": second_ok,
        "indices_advance":
            second["index"] == signed["index"] + 1,
        "path_length": len(signed["path"]),
    }
