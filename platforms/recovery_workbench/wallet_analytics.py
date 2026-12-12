"""Wallet analytics: what the transaction history actually says.

Wallet analytics turns a raw transaction list into
patterns: how often the wallet transacts, who the
repeat counterparties are, which chains it uses,
and whether activity is growing or fading. The
privacy cost is real - the same analysis an
investigator runs on someone else's wallet - so
analytics should run locally, on the user's own
data, and never upload the history.
"""
import random


def wallet_analytics_demo() -> dict:
    rng = random.Random(20261213)
    # 12 months of activity
    monthly_tx = [rng.randint(5, 40) for _ in range(12)]
    total_tx = sum(monthly_tx)
    avg_monthly = total_tx / 12
    # repeat counterparties: 5 addresses cover 60% of txs
    top_counterparties = 5
    top_share = 0.60
    # chains used
    chains = {"ethereum": 0.5, "arbitrum": 0.3,
              "base": 0.2}
    growing = monthly_tx[-1] > monthly_tx[0]
    return {
        "months": 12,
        "total_transactions": total_tx,
        "avg_monthly_transactions": round(avg_monthly, 1),
        "top_counterparties": top_counterparties,
        "top_counterparty_share": top_share,
        "chain_split": chains,
        "activity_growing": growing,
        "analytics_run_locally": True,
    }
