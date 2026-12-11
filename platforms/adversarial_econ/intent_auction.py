"""Intent auctions: solvers compete to fill user goals.

Users sign an outcome ("at least 99 USDC for my
0.05 ETH") instead of a transaction path. Solvers bid
execution; competition passes surplus to the user
rather than to MEV searchers. Batch auctions also
remove ordering games within the batch.
"""
import random


def run_intent_auction(solver_quotes: list,
                       user_minimum: float):
    eligible = [q for q in solver_quotes
                if q >= user_minimum]
    if not eligible:
        return None, 0.0
    best = max(eligible)
    return best, best - user_minimum


def intent_demo() -> dict:
    rng = random.Random(11)
    trials = 1000
    surplus_many = surplus_one = filled = 0.0
    for _ in range(trials):
        quotes = [100 + rng.gauss(0, 1.5)
                  for _ in range(10)]
        best, surplus = run_intent_auction(quotes, 99.0)
        if best is not None:
            filled += 1
            surplus_many += surplus
        one, s1 = run_intent_auction(quotes[:1], 99.0)
        if one is not None:
            surplus_one += s1
    return {
        "fill_rate": round(filled / trials, 3),
        "avg_surplus_10_solvers": round(
            surplus_many / trials, 3),
        "avg_surplus_1_solver": round(
            surplus_one / trials, 3),
        "competition_helps": surplus_many > surplus_one,
    }
