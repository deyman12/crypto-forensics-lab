"""Estate planning: the will, the inventory, and the executor.

Crypto estate planning is three documents, not
one: a will that names the executor, an inventory
that lists every wallet and chain without putting
secrets in it, and sealed instructions the executor
opens only on death. The inventory must stay
current - a wallet opened after the last update is
invisible to the estate - so the plan includes a
yearly review reminder and a valuation snapshot
for tax.
"""
import hashlib


def estate_planning_demo() -> dict:
    inventory = [
        {"wallet": "hardware-1", "chain": "bitcoin",
         "value_usd": 50000},
        {"wallet": "hardware-2", "chain": "ethereum",
         "value_usd": 30000},
        {"wallet": "mobile", "chain": "solana",
         "value_usd": 15000},
        {"wallet": "exchange", "chain": "multiple",
         "value_usd": 5000},
    ]
    total = sum(item["value_usd"] for item in inventory)
    # sealed instructions: hash only, secrets stay sealed
    instructions_hash = hashlib.sha256(
        b"sealed-instructions").hexdigest()[:16]
    # executor access: 2 of 3 (executor + lawyer +
    # family member) must agree to open the seal
    seal_openers = 2
    # yearly review: last review 11 months ago
    months_since_review = 11
    review_due = months_since_review >= 12
    return {
        "wallets_in_inventory": len(inventory),
        "total_value_usd": total,
        "instructions_hash": instructions_hash,
        "secrets_in_inventory": False,
        "seal_openers_required": seal_openers,
        "months_since_review": months_since_review,
        "review_due": review_due,
    }
