"""Spending insights: where the money actually goes.

Spending insights categorize outflows - DeFi,
NFTs, transfers, fees - and show trends and
budgets: the user who set a $500 monthly DeFi
budget and spent $800 gets an alert, not a
lecture. Categories come from the destination
contract, and unknown destinations stay
uncategorized rather than guessed.
"""
import random


def spending_insights_demo() -> dict:
    rng = random.Random(20261213)
    categories = {
        "defi": 800,
        "nfts": 300,
        "transfers": 500,
        "fees": 120,
    }
    total = sum(categories.values())
    budgets = {"defi": 500, "nfts": 200, "transfers": 600,
               "fees": 150}
    over_budget = [c for c, spent in categories.items()
                   if spent > budgets[c]]
    # 6 months of spending, trending up 10% a month
    monthly = [round(1000 * (1.10 ** i), 2)
               for i in range(6)]
    return {
        "total_spent_usd": total,
        "categories": categories,
        "largest_category": max(categories,
                                key=categories.get),
        "over_budget": over_budget,
        "monthly_trend": monthly,
        "spending_growth_per_month": 0.10,
    }
