"""Privacy pools: fixed-denomination deposits with association sets.

Privacy pools (Buterin et al. 2023) keep the
anonymity of a mixer but let users prove their
deposit is not associated with a known-illicit set:
withdrawal proves membership in the pool's Merkle
tree and non-membership in a published bad set.
Fixed denominations break amount linkage; the
association set is the compliance compromise.
"""
import hashlib
import random
import secrets


def _leaf(commitment: bytes) -> bytes:
    return hashlib.sha256(b"leaf" + commitment).digest()


def _node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"node" + left + right).digest()


def privacy_pools_demo() -> dict:
    rng = random.Random(20261213)
    denomination = 1.0  # ETH
    deposits = 16
    commitments = [secrets.token_bytes(32)
                   for _ in range(deposits)]
    leaves = [_leaf(c) for c in commitments]
    level = leaves
    while len(level) > 1:
        level = [_node(level[i], level[i + 1])
                 for i in range(0, len(level), 2)]
    root = level[0]
    # withdraw deposit 5: prove membership via the
    # leaf and a Merkle path (recomputed here)
    target = 5
    path = []
    level = leaves
    index = target
    while len(level) > 1:
        sibling = level[index ^ 1]
        path.append((sibling, index % 2 == 1))
        level = [_node(level[i], level[i + 1])
                 for i in range(0, len(level), 2)]
        index //= 2
    current = leaves[target]
    for sibling, is_right in path:
        current = _node(sibling, current) if is_right \
            else _node(current, sibling)
    membership_ok = current == root
    # association set: 3 of 16 deposits are flagged
    flagged = {2, 7, 11}
    honest_withdraw_ok = target not in flagged
    flagged_withdraw_ok = 7 not in flagged
    # anonymity set size and wait time to blend in
    wait_hours = rng.uniform(2, 48)
    return {
        "denomination_eth": denomination,
        "pool_size": deposits,
        "membership_proof_valid": membership_ok,
        "honest_withdrawal_allowed": honest_withdraw_ok,
        "flagged_withdrawal_blocked": not flagged_withdraw_ok,
        "anonymity_set": deposits - len(flagged),
        "typical_wait_hours": round(wait_hours, 1),
    }
