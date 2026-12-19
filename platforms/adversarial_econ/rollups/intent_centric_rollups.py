"""Intent-centric rollups: solvers compete to fill intents.

Instead of submitting transactions, users submit
intents ("swap 100 USDC for at least 99 DAI") and
solvers compete to fill them, keeping the spread.
The rollup settles the best fill. Intent UX is
better (no gas estimation, no failed txs, MEV
returned as better prices), but solvers need
capital and the auction must resist collusion.
This model compares user outcomes under direct
transactions versus intents.
"""
import random


def intent_centric_rollups_demo() -> dict:
    rng = random.Random(20261213)
    intents = 1000
    # direct tx: user pays gas + MEV leakage (sandwich
    # and slippage average 0.5%)
    direct_slippage_pct = 0.5
    direct_gas_usd = 0.02
    # intents: 3 solvers compete; best fill improves
    # price by up to 0.4%, user pays no gas on failure
    improvements = []
    failed = 0
    for _ in range(intents):
        bids = [rng.uniform(0.0, 0.4) for _ in range(3)]
        best = max(bids)
        improvements.append(best)
        if rng.random() < 0.01:
            failed += 1
    avg_improvement = sum(improvements) / intents
    return {
        "intents": intents,
        "direct_tx_slippage_pct": direct_slippage_pct,
        "direct_tx_gas_usd": direct_gas_usd,
        "avg_intent_price_improvement_pct": round(
            avg_improvement, 2),
        "intent_failure_rate": round(failed / intents, 3),
        "solvers_competing": 3,
        "user_pays_gas_on_failed_intent": False,
    }
