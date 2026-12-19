"""Approval hygiene: the token approvals a wallet forgets.

Every dApp interaction leaves an ERC-20 allowance,
and unlimited allowances let a compromised contract
drain the whole balance later. Hygiene is an
inventory: list every approval, flag unlimited
ones, revoke the stale, and set expiries on new
ones. The cost of revoking is one transaction per
approval, so users batch it - which is why the
stale ones pile up.
"""
import random


def approval_hygiene_demo() -> dict:
    rng = random.Random(20261213)
    approvals = []
    for i in range(12):
        approvals.append({
            "spender": f"dapp-{i}",
            "token": rng.choice(["USDC", "DAI", "WETH"]),
            "allowance": "unlimited"
            if rng.random() < 0.4 else rng.randint(100, 5000),
            "last_used_days_ago": rng.randint(1, 400),
        })
    unlimited = [a for a in approvals
                 if a["allowance"] == "unlimited"]
    stale = [a for a in approvals
             if a["last_used_days_ago"] > 90]
    # revoke all stale approvals: one tx each
    revoke_cost_usd = len(stale) * 1.26
    # exposure: unlimited approvals on tokens with
    # a balance are the real risk
    at_risk = len(unlimited)
    return {
        "total_approvals": len(approvals),
        "unlimited_approvals": len(unlimited),
        "stale_approvals": len(stale),
        "revoke_all_stale_cost_usd": round(revoke_cost_usd, 2),
        "approvals_at_risk": at_risk,
        "recommended_action": "revoke stale, cap new "
        "approvals",
    }
