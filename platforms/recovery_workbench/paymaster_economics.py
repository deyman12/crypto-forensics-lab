"""Paymaster economics: who pays for gas, and how it stays solvent.

A paymaster sponsors user gas, either from a
marketing budget or by charging ERC-20 tokens at a
rate. The business only works if sponsorship cost
per user stays below lifetime value, token price
feeds are manipulation-resistant, and abuse (drain
via worthless tokens or loops) is rate-limited. This
model computes break-even and the abuse bound.
"""
import random


def paymaster_economics_demo() -> dict:
    rng = random.Random(20261213)
    users = 10_000
    # sponsorship: $0.05 gas per user per day
    gas_cost_per_user_day = 0.05
    # revenue: 20% of users convert to paying
    # ($5/month subscription) or pay token fees
    paying_share = 0.20
    monthly_fee = 5.0
    monthly_cost = users * gas_cost_per_user_day * 30
    monthly_revenue = users * paying_share * monthly_fee
    # token paymaster: user pays in USDC at a 5%
    # markup over gas cost
    token_markup = 0.05
    token_revenue_per_user_day = gas_cost_per_user_day * \
        (1 + token_markup)
    # abuse: attacker drains via 1000 fake accounts
    # unless rate-limited to 10 sponsored txs/day
    rate_limit = 10
    max_drain_per_day = 1000 * rate_limit * 0.05
    return {
        "users": users,
        "monthly_sponsorship_cost_usd": int(monthly_cost),
        "monthly_revenue_usd": int(monthly_revenue),
        "monthly_profit_usd": int(
            monthly_revenue - monthly_cost),
        "break_even_paying_share_pct": round(
            monthly_cost / (users * monthly_fee) * 100, 1),
        "token_markup_pct": token_markup * 100,
        "max_abuse_drain_per_day_usd": int(max_drain_per_day),
        "rate_limit_txs_per_day": rate_limit,
    }
