"""Guardian incentives: paying guardians to stay available and honest.

Guardians do unpaid work - staying reachable,
verifying a recovery, refusing a bribe. Incentives
align them: a small fee per recovery they approve,
a bond they lose if they approve a fraudulent
recovery, and a reputation score that future users
see. Without incentives, guardians drift away and
the recovery that needs them finds them gone.
"""
import random


def guardian_incentives_demo() -> dict:
    rng = random.Random(20261213)
    guardians = 5
    approval_fee_usd = 5.0
    bond_usd = 100.0
    # 100 recovery events: guardians approve honestly
    # 97% of the time, collude 1%, unavailable 2%
    honest = 0
    colluded = 0
    unavailable = 0
    for _ in range(100):
        roll = rng.random()
        if roll < 0.97:
            honest += 1
        elif roll < 0.98:
            colluded += 1
        else:
            unavailable += 1
    # colluding guardians lose their bond
    bonds_slashed = colluded
    # a recovery needs 3 of 5 approvals; with 2%
    # unavailability the quorum usually still forms
    quorum_reached = 0
    for _ in range(100):
        available = sum(1 for _ in range(guardians)
                        if rng.random() > 0.02)
        if available >= 3:
            quorum_reached += 1
    return {
        "guardians": guardians,
        "approval_fee_usd": approval_fee_usd,
        "bond_usd": bond_usd,
        "honest_approvals": honest,
        "collusions": colluded,
        "unavailable": unavailable,
        "bonds_slashed": bonds_slashed,
        "quorum_reached_per_100": quorum_reached,
    }
