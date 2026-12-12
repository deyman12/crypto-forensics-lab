"""Gasless UX: the user never buys gas.

Gasless transactions hide the gas token: a paymaster
sponsors the gas, and the user pays in the token
they already hold - or pays nothing at all during
a promotion. The UX win is real (a first-time user
with no ETH can still transact), but the economics
must close: the paymaster needs a revenue share,
and a free paymaster is a spam vector, so rate
limits and per-user caps apply.
"""
import random


def gasless_ux_demo() -> dict:
    rng = random.Random(20261213)
    # gas cost of a simple transfer, sponsored
    gas_used = 21000
    gas_price_gwei = 20
    gas_cost_eth = gas_used * gas_price_gwei * 1e-9
    eth_price_usd = 3000
    gas_cost_usd = gas_cost_eth * eth_price_usd
    # user pays in USDC instead; paymaster takes a 10%
    # markup over the gas cost
    markup = 0.10
    user_pays_usd = gas_cost_usd * (1 + markup)
    # paymaster economics over 10,000 users/month
    users = 10000
    txs_per_user = 3
    revenue = users * txs_per_user * user_pays_usd
    cost = users * txs_per_user * gas_cost_usd
    profit = revenue - cost
    # spam: free tier capped at 5 txs/user/month
    free_tier_cap = 5
    spam_blocked = 0
    for _ in range(1000):
        if rng.randint(1, 50) > free_tier_cap:
            spam_blocked += 1
    return {
        "gas_cost_usd": round(gas_cost_usd, 4),
        "user_pays_usd": round(user_pays_usd, 4),
        "paymaster_markup": markup,
        "monthly_revenue_usd": round(revenue, 2),
        "monthly_profit_usd": round(profit, 2),
        "free_tier_cap_txs_per_month": free_tier_cap,
        "spam_attempts_blocked": spam_blocked,
        "user_needs_eth": False,
    }
