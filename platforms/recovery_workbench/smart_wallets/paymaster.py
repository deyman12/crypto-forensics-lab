"""Paymasters: sponsored gas under policy.

A paymaster deposits ETH at the EntryPoint and
agrees, per UserOperation, to pay the gas - enabling
gasless onboarding, ERC-20 gas payment, or app-
subsidized transactions. The policy check is the
security boundary: sponsor only allowlisted targets
and cap per-user spend, or the deposit drains.
"""


class Paymaster:
    def __init__(self, deposit: int, allowlist: set,
                 per_user_cap: int):
        self.deposit = deposit
        self.allowlist = allowlist
        self.per_user_cap = per_user_cap
        self.spent_by_user = {}

    def sponsor(self, user: str, target: str,
                gas_cost: int) -> str:
        if target not in self.allowlist:
            return "rejected: target not allowlisted"
        if self.spent_by_user.get(user, 0) + gas_cost \
                > self.per_user_cap:
            return "rejected: user cap exceeded"
        if gas_cost > self.deposit:
            return "rejected: deposit exhausted"
        self.deposit -= gas_cost
        self.spent_by_user[user] = \
            self.spent_by_user.get(user, 0) + gas_cost
        return "sponsored"


def paymaster_demo() -> dict:
    pm = Paymaster(deposit=10000,
                   allowlist={"app-contract"},
                   per_user_cap=500)
    first = pm.sponsor("alice", "app-contract", 100)
    drain_attempt = pm.sponsor("mallory", "casino", 9000)
    cap_hit = [pm.sponsor("alice", "app-contract", 100)
               for _ in range(5)]
    return {
        "sponsored": first == "sponsored",
        "non_allowlisted_rejected":
            "allowlisted" in drain_attempt,
        "cap_enforced": "cap" in cap_hit[-1],
        "deposit_remaining": pm.deposit,
    }
