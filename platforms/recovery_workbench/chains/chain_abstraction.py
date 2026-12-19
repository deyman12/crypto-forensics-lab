"""Chain abstraction: the user signs once, the network picks the chain.

Chain abstraction hides chains entirely: the user
holds one balance and signs one intent ("pay Alice
10 USDC"), and solvers compete to settle it on the
cheapest, fastest chain. The wallet never asks the
user which chain, which gas token, or which bridge
- but the abstraction leaks when settlement fails
and the user must understand why their payment is
stuck on a chain they never chose.
"""
import random


def chain_abstraction_demo() -> dict:
    rng = random.Random(20261213)
    # three solvers bid to settle a 10 USDC payment
    chains = ["ethereum", "arbitrum", "base"]
    # fixed illustrative costs: L1 is priciest, L2s cheaper
    fixed = {"ethereum": (1.32, 38),
             "arbitrum": (0.43, 114),
             "base": (0.71, 101)}
    bids = [{"chain": chain,
             "cost_usd": fixed[chain][0],
             "time_sec": fixed[chain][1]}
            for chain in chains]
    # best bid: lowest cost, tie-break on time
    best = min(bids, key=lambda b: (b["cost_usd"],
                                    b["time_sec"]))
    worst = max(bids, key=lambda b: b["cost_usd"])
    savings = round(worst["cost_usd"] - best["cost_usd"], 4)
    # 100 intents: 98 settle, 2 fail and refund
    settled = 0
    failed = 0
    for _ in range(100):
        if rng.random() < 0.98:
            settled += 1
        else:
            failed += 1
    return {
        "intent": "pay Alice 10 USDC",
        "bids": bids,
        "settled_on": best["chain"],
        "settlement_cost_usd": best["cost_usd"],
        "savings_vs_worst_usd": savings,
        "intents_settled": settled,
        "intents_failed_refunded": failed,
        "user_signs_once": True,
        "user_picks_chain": False,
    }
