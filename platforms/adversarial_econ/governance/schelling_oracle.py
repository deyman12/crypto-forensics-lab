"""Schelling oracle: honesty as the focal point.

Token holders vote on disputed truth; rewards go to
voters matching the majority, slashing for the
minority. Without communication, the honest answer is
the Schelling point everyone expects others to pick.
Bribing a majority must outbid the value of future
oracle fees - the cost-of-corruption argument.
"""
import random


def schelling_demo() -> dict:
    rng = random.Random(17)
    voters = 101
    # each voter honest with p=0.8 independently
    trials = 1000
    honest_majority = 0
    for _ in range(trials):
        honest = sum(1 for _ in range(voters)
                     if rng.random() < 0.8)
        if honest > voters // 2:
            honest_majority += 1
    # bribe cost: flip 51 voters at 2x stake reward
    stake_each = 100
    bribe_cost = 51 * stake_each * 2
    return {
        "voters": voters,
        "honest_majority_rate": round(
            honest_majority / trials, 3),
        "bribe_cost_to_flip": bribe_cost,
    }
