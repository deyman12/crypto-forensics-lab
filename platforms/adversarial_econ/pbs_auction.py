"""Proposer-builder separation: block building as auction.

Specialized builders compete to construct the most
valuable block and bid for inclusion; the proposer
simply picks the highest bid. MEV revenue flows to
proposers through competition, and censorship
resistance depends on builder diversity - the reason
inclusion lists are proposed. Simulated sealed-bid
auction with builder values.
"""
import random


def run_auction(builder_values: list) -> tuple:
    # builders bid value minus margin; highest wins,
    # pays its bid to proposer
    bids = [v * 0.95 for v in builder_values]
    winner = max(range(len(bids)), key=lambda i: bids[i])
    return winner, bids[winner]


def pbs_demo() -> dict:
    rng = random.Random(6)
    trials = 1000
    revenue_competitive = 0.0
    revenue_single = 0.0
    for _ in range(trials):
        values = [rng.expovariate(1.0) for _ in range(8)]
        _, payment = run_auction(values)
        revenue_competitive += payment
        revenue_single += values[0] * 0.5
    return {
        "builders": 8,
        "avg_proposer_revenue_competitive": round(
            revenue_competitive / trials, 3),
        "avg_proposer_revenue_single_builder": round(
            revenue_single / trials, 3),
        "competition_pays_more":
            revenue_competitive > revenue_single,
    }
