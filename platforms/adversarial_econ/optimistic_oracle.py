"""Optimistic oracle: bonded assertions, dispute if wrong.

Anyone posts a claim with a bond. If undisputed
through the liveness window, it is accepted as truth
- most claims are, so resolution is fast and cheap.
Disputes escalate to token-holder vote; the loser
forfeits bond. Security rests on bond size exceeding
profit from a false claim.
"""


class Assertion:
    def __init__(self, claim: str, bond: float,
                 liveness: int):
        self.claim = claim
        self.bond = bond
        self.liveness = liveness
        self.state = "pending"
        self.age = 0

    def tick(self):
        self.age += 1
        if self.state == "pending" \
                and self.age >= self.liveness:
            self.state = "accepted"

    def dispute(self, disputer_bond: float) -> bool:
        if self.state != "pending" \
                or disputer_bond < self.bond:
            return False
        self.state = "disputed"
        return True


def oracle_demo() -> dict:
    honest = Assertion("BTC close 97000", bond=1000,
                       liveness=10)
    for _ in range(10):
        honest.tick()
    false_claim = Assertion("BTC close 50000", bond=1000,
                            liveness=10)
    disputed = false_claim.dispute(1000)
    cheap_dispute = Assertion("x", bond=1000, liveness=10)
    rejected = cheap_dispute.dispute(10)
    return {
        "undisputed_accepted": honest.state == "accepted",
        "false_claim_disputed": disputed
        and false_claim.state == "disputed",
        "underbonded_dispute_rejected": not rejected,
    }
