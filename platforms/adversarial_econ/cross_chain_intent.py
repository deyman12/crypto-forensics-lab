"""Cross-chain intents: escrow, fill, prove, settle.

ERC-7683-style flow: user escrows on the origin
chain, a filler delivers on the destination from its
own inventory within seconds, then proves the fill
to claim the escrow. Users get speed without bridge
latency; fillers carry inventory and settlement risk.
Timeout refunds protect users if nobody fills.
"""
import hashlib


class CrossChainOrder:
    def __init__(self, user: str, amount: int,
                 destination: str, deadline: int):
        self.user = user
        self.amount = amount
        self.destination = destination
        self.deadline = deadline
        self.state = "escrowed"
        self.filler = None

    def fill(self, filler: str, now: int) -> bool:
        if self.state != "escrowed" or now > self.deadline:
            return False
        self.filler = filler
        self.state = "filled"
        return True

    def settle(self, proof: str) -> bool:
        expected = hashlib.sha256(
            f"{self.user}:{self.amount}:"
            f"{self.destination}".encode()).hexdigest()
        if self.state == "filled" and proof == expected:
            self.state = "settled"
            return True
        return False

    def refund(self, now: int) -> bool:
        if self.state == "escrowed" and now > self.deadline:
            self.state = "refunded"
            return True
        return False


def cross_chain_demo() -> dict:
    order = CrossChainOrder("alice", 1000, "chainB", 100)
    filled = order.fill("filler1", now=10)
    proof = hashlib.sha256(
        b"alice:1000:chainB").hexdigest()
    settled = order.settle(proof)
    stale = CrossChainOrder("bob", 500, "chainC", 50)
    refunded = stale.refund(now=60)
    late_fill = stale.fill("filler2", now=61)
    return {
        "filled_fast": filled,
        "settled_with_proof": settled,
        "timeout_refund": refunded,
        "late_fill_rejected": not late_fill,
    }
