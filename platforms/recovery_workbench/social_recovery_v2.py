"""Social recovery v2: weighted guardians, timelocks, and veto.

Version 2 upgrades round 118's 3-of-5 recovery:
guardians carry weights (a hardware wallet counts
double), recovery needs a weight threshold, a
timelock lets the owner veto, and a recovery attempt
is public on-chain so the owner can react. The
attack cost is the cost of compromising enough
guardian weight before the timelock expires.
"""
import random


def social_recovery_v2_demo() -> dict:
    rng = random.Random(20261213)
    # guardians: (name, weight); threshold 5 of 7
    guardians = [("hardware-wallet", 2), ("phone", 1),
                 ("friend-a", 1), ("friend-b", 1),
                 ("lawyer", 1), ("family", 1)]
    total_weight = sum(w for _, w in guardians)
    threshold = 5
    # attack: adversary compromises guardians at random
    # with 20% probability each; recovery succeeds for
    # the attacker only if compromised weight >= 5
    trials = 10000
    attacker_success = 0
    for _ in range(trials):
        compromised = sum(w for _, w in guardians
                          if rng.random() < 0.20)
        if compromised >= threshold:
            attacker_success += 1
    # honest recovery: owner + 2 friends reach threshold
    honest_weight = 2 + 1 + 1 + 1  # hardware + phone + 2 friends
    timelock_hours = 72
    return {
        "guardians": len(guardians),
        "total_weight": total_weight,
        "threshold_weight": threshold,
        "attacker_success_rate": round(
            attacker_success / trials, 4),
        "honest_recovery_weight": honest_weight,
        "honest_recovery_possible":
            honest_weight >= threshold,
        "timelock_hours": timelock_hours,
        "owner_veto_available": True,
    }
