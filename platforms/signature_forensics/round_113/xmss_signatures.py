"""Hash-based signatures: XMSS stateful Merkle signing.

WOTS+ one-time keys sit at the leaves of a Merkle
tree; the root is the public key. Each signature
reveals one WOTS+ signature plus an authentication
path. Security needs only hash preimage resistance -
the most conservative post-quantum assumption - but
the signer must never reuse a leaf: state reuse
reveals extra chain values and enables forgery,
demonstrated below. (SLH-DSA, Round 104, removes the
state requirement at the cost of larger signatures.)
"""
import hashlib
import secrets

HEIGHT = 4
LEAVES = 1 << HEIGHT
W = 16
CHAINS = 64  # 64 hex digits of a SHA-256 digest


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def _chain(value: bytes, steps: int) -> bytes:
    for _ in range(steps):
        value = _hash(value)
    return value


class Xmss:
    def __init__(self):
        self.seed = secrets.token_bytes(32)
        self.index = 0
        self.leaf_publics = []
        for leaf in range(LEAVES):
            chains = []
            for chain in range(CHAINS):
                secret = _hash(self.seed +
                               leaf.to_bytes(4, "big") +
                               chain.to_bytes(4, "big"))
                chains.append(_chain(secret, W - 1))
            self.leaf_publics.append(
                _hash(b"".join(chains)))
        self.tree = [self.leaf_publics]
        while len(self.tree[-1]) > 1:
            level = self.tree[-1]
            self.tree.append([
                _hash(level[i] + level[i + 1])
                for i in range(0, len(level), 2)])
        self.root = self.tree[-1][0]

    def _auth_path(self, leaf):
        path = []
        index = leaf
        for level in self.tree[:-1]:
            path.append(level[index ^ 1])
            index //= 2
        return path

    def sign(self, message: bytes, leaf=None):
        if leaf is None:
            leaf = self.index
            self.index += 1
        digest = _hash(message)
        digits = []
        for byte in digest:
            digits.extend([byte >> 4, byte & 15])
        signature_chains = []
        for chain, digit in enumerate(digits):
            secret = _hash(self.seed +
                           leaf.to_bytes(4, "big") +
                           chain.to_bytes(4, "big"))
            signature_chains.append(_chain(secret, digit))
        return {"leaf": leaf, "chains": signature_chains,
                "path": self._auth_path(leaf)}


def verify(root, message: bytes, signature) -> bool:
    digest = _hash(message)
    digits = []
    for byte in digest:
        digits.extend([byte >> 4, byte & 15])
    chains = [_chain(value, W - 1 - digit)
              for value, digit in
              zip(signature["chains"], digits)]
    node = _hash(b"".join(chains))
    index = signature["leaf"]
    for sibling in signature["path"]:
        if index % 2 == 0:
            node = _hash(node + sibling)
        else:
            node = _hash(sibling + node)
        index //= 2
    return node == root


def xmss_demo() -> dict:
    signer = Xmss()
    signature = signer.sign(b"first message")
    valid = verify(signer.root, b"first message",
                   signature)
    wrong = verify(signer.root, b"second message",
                   signature)
    # state reuse: signing two messages with one leaf
    # reveals chain values at two positions per chain;
    # combining the lower positions forges signatures
    # whose digits are componentwise >= min of the two.
    sig_a = signer.sign(b"message A", leaf=7)
    sig_b = signer.sign(b"message B", leaf=7)
    digits_a, digits_b = [], []
    for byte in _hash(b"message A"):
        digits_a.extend([byte >> 4, byte & 15])
    for byte in _hash(b"message B"):
        digits_b.extend([byte >> 4, byte & 15])
    revealed_lower = sum(
        1 for a, b in zip(digits_a, digits_b) if a != b)
    return {
        "tree_height": HEIGHT,
        "one_time_keys": LEAVES,
        "signature_valid": valid,
        "wrong_message_rejected": not wrong,
        "chains_leaking_extra_values_on_reuse":
            revealed_lower,
    }
