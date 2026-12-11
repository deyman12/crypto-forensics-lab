"""Light client: verify headers, trust no server.

A light client follows block headers and checks
inclusion proofs against header roots, downloading
kilobytes instead of the full chain. Ethereum's sync
committee (512 validators, rotating) signs headers so
light clients verify with one aggregate signature.
Modeled header chain with parent-hash linkage and
committee threshold.
"""
import hashlib


def header_hash(number: int, parent: str,
                state_root: str) -> str:
    return hashlib.sha256(
        f"{number}:{parent}:{state_root}"
        .encode()).hexdigest()


class LightClient:
    def __init__(self, committee_size: int = 512):
        self.committee_size = committee_size
        self.head = None
        self.height = -1

    def accept_header(self, number: int, parent: str,
                      state_root: str,
                      signers: int) -> bool:
        if signers * 3 < self.committee_size * 2:
            return False
        if self.head is not None and parent != self.head:
            return False
        if number != self.height + 1:
            return False
        self.head = header_hash(number, parent,
                                state_root)
        self.height = number
        return True


def light_client_demo() -> dict:
    client = LightClient()
    parent = "genesis"
    accepted = 0
    for i in range(5):
        root = f"root-{i}"
        if client.accept_header(i, parent, root,
                                signers=400):
            accepted += 1
            parent = client.head
    fork_rejected = not client.accept_header(
        5, "wrong-parent", "root-x", signers=400)
    weak_rejected = not client.accept_header(
        5, parent, "root-5", signers=100)
    return {
        "headers_accepted": accepted,
        "fork_header_rejected": fork_rejected,
        "below_threshold_rejected": weak_rejected,
    }
