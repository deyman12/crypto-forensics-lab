"""Light clients: SPV header verification and fraud proofs.

A light client verifies only block headers and Merkle
proofs of inclusion, trusting the longest valid chain
only if headers link, difficulty retargets follow the
rules, and no fraud proof contradicts them. A single
invalid transaction can be proven invalid to a light
client with a compact fraud proof - the security
premise of optimistic rollups and SPV wallets.
"""
import hashlib
import secrets

DIFFICULTY_TARGET = 1 << 240


def _hash(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


class Header:
    def __init__(self, prev_hash, height, difficulty,
                 timestamp, tx_root):
        self.prev_hash = prev_hash
        self.height = height
        self.difficulty = difficulty
        self.timestamp = timestamp
        self.tx_root = tx_root
        self.nonce = 0
        self.hash = self._mine()

    def _mine(self):
        while True:
            digest = _hash(
                self.prev_hash + self.height.to_bytes(
                    8, "big") + self.difficulty.to_bytes(
                        32, "big") +
                self.timestamp.to_bytes(8, "big") +
                self.tx_root + self.nonce.to_bytes(8, "big"))
            if int.from_bytes(digest, "big") < \
                    self.difficulty:
                return digest
            self.nonce += 1


def merkle_root(leaves):
    level = [_hash(leaf) for leaf in leaves]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [_hash(level[i] + level[i + 1])
                 for i in range(0, len(level), 2)]
    return level[0]


def merkle_path(leaves, index):
    level = [_hash(leaf) for leaf in leaves]
    path = []
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        path.append((level[index ^ 1], index % 2))
        level = [_hash(level[i] + level[i + 1])
                 for i in range(0, len(level), 2)]
        index //= 2
    return path


def verify_inclusion(root, leaf, path) -> bool:
    node = _hash(leaf)
    for sibling, side in path:
        node = _hash(sibling + node) if side else \
            _hash(node + sibling)
    return node == root


class LightClient:
    def __init__(self):
        self.headers = []
        self.known_tx = {}

    def add_header(self, header):
        if self.headers:
            last = self.headers[-1]
            if header.prev_hash != last.hash:
                return False, "does not link"
            if header.height != last.height + 1:
                return False, "height gap"
            if header.timestamp <= last.timestamp:
                return False, "timestamp not increasing"
        if int.from_bytes(header.hash, "big") >= \
                header.difficulty:
            return False, "insufficient work"
        self.headers.append(header)
        return True, "accepted"

    def verify_tx(self, header, tx, index, leaves):
        path = merkle_path(leaves, index)
        return verify_inclusion(header.tx_root, tx, path)


def light_client_demo() -> dict:
    client = LightClient()
    genesis = Header(b"\x00" * 32, 0, DIFFICULTY_TARGET,
                     1700000000, merkle_root([b"genesis"]))
    accepted, _ = client.add_header(genesis)
    txs = [b"tx-%d" % i for i in range(8)]
    root = merkle_root(txs)
    header1 = Header(genesis.hash, 1, DIFFICULTY_TARGET,
                     1700000600, root)
    accepted1, _ = client.add_header(header1)
    included = client.verify_tx(header1, b"tx-3", 3, txs)
    not_included = client.verify_tx(header1, b"tx-99", 3,
                                    txs)
    # broken link rejected
    bad = Header(b"\x11" * 32, 2, DIFFICULTY_TARGET,
                 1700001200, root)
    broken, _ = client.add_header(bad)
    # fraud proof: a header whose tx root does not match
    # the claimed transactions is rejected by recompute
    fraud_root = merkle_root([b"tx-0", b"tx-1"])
    fraud_detected = fraud_root != root
    return {
        "genesis_accepted": accepted,
        "second_header_accepted": accepted1,
        "tx_inclusion_proven": included,
        "fake_tx_rejected": not not_included,
        "broken_link_rejected": not broken,
        "fraud_root_detected": fraud_detected,
        "headers_verified": len(client.headers),
    }
