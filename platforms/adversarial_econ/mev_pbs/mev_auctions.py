"""MEV auctions: MEV-Boost builder competition.

Builders bid for the proposer's block; the highest bid
wins and the proposer keeps the payment. Competition
among builders compresses their margin toward the
true MEV, but the auction also centralizes: the
builder with the best private order flow wins most
blocks, and censoring builders can exclude
transactions. Measured over simulated slots.
"""
import random


def mev_auctions_demo() -> dict:
    rng = random.Random(20261212)
    builders = ["alpha", "beta", "gamma", "delta"]
    # order-flow advantage: alpha sees 40% of flow
    flow_share = {"alpha": 0.40, "beta": 0.25,
                  "gamma": 0.20, "delta": 0.15}
    slots = 1000
    wins = {name: 0 for name in builders}
    proposer_revenue = 0.0
    total_mev = 0.0
    censored_tx = 0
    censoring_builders = {"delta"}
    for _slot in range(slots):
        mev = rng.uniform(0.05, 0.5)
        total_mev += mev
        # bids: builder bids (1 - margin) * (its MEV
        # estimate); better flow -> higher estimate
        bids = {}
        for name in builders:
            estimate = mev * (0.7 + 0.6 *
                              flow_share[name]) * \
                rng.uniform(0.7, 1.3)
            margin = rng.uniform(0.02, 0.10)
            bids[name] = estimate * (1 - margin)
        winner = max(bids, key=bids.get)
        wins[winner] += 1
        proposer_revenue += bids[winner]
        if winner in censoring_builders and \
                rng.random() < 0.3:
            censored_tx += 1
    return {
        "slots": slots,
        "builder_wins": wins,
        "alpha_win_share": round(wins["alpha"] / slots, 2),
        "proposer_revenue_share":
            round(proposer_revenue / total_mev, 2),
        "builder_margin_retained":
            round(1 - proposer_revenue / total_mev, 2),
        "censored_transactions": censored_tx,
    }
