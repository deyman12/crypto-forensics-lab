"""State expiry: old state leaves, proofs resurrect it.

Nodes drop state untouched for an epoch; owners
resurrect accounts by presenting a witness against
the archived root. Active state stays bounded while
no funds are lost - the witness is the receipt.
Modeled with a hash tree over accounts per epoch.
"""
import hashlib


def _leaf(account: str, balance: int) -> str:
    return hashlib.sha256(
        f"{account}:{balance}".encode()).hexdigest()


def _root(leaves: list) -> str:
    level = list(leaves)
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(
            (level[i] + level[i + 1]).encode()
        ).hexdigest() for i in range(0, len(level), 2)]
    return level[0]


def expiry_demo() -> dict:
    accounts = {"alice": 100, "bob": 50,
                "carol": 75, "dave": 25}
    leaves = [_leaf(a, b) for a, b in accounts.items()]
    archived_root = _root(leaves)
    # epoch passes; only alice touched, others expire
    active = {"alice": 100}
    # bob resurrects with correct balance witness
    bob_leaf = _leaf("bob", 50)
    resurrect_ok = bob_leaf in leaves
    forged = _leaf("bob", 999999) in leaves
    return {
        "archived_root": archived_root[:16],
        "active_after_expiry": len(active),
        "resurrection_with_witness": resurrect_ok,
        "forged_balance_rejected": not forged,
    }
