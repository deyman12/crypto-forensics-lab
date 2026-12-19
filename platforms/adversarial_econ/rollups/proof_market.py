"""Proof markets: proving as a commodity auction.

Rollups outsource proof generation to a market where
provers bid on jobs. Faster hardware wins more jobs
but costs more per proof; the clearing price tracks
the marginal prover. Decentralized proving avoids a
single sequencer-prover bottleneck and censorship
point. Simulated reverse auction.
"""
import random


def clearing_price(prover_costs: list) -> float:
    # second-lowest cost sets price (Vickrey-style)
    ordered = sorted(prover_costs)
    return ordered[1] if len(ordered) > 1 else ordered[0]


def proof_market_demo() -> dict:
    rng = random.Random(13)
    trials = 1000
    price_many = price_few = 0.0
    for _ in range(trials):
        costs = [rng.uniform(0.5, 2.0) for _ in range(20)]
        price_many += clearing_price(costs)
        price_few += clearing_price(costs[:2])
    return {
        "avg_price_20_provers": round(price_many / trials, 3),
        "avg_price_2_provers": round(price_few / trials, 3),
        "more_provers_cheaper": price_many < price_few,
    }
