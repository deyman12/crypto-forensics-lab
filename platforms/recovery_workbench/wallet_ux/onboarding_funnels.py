"""Onboarding funnels: where new users drop off.

An onboarding funnel shows the leak: 1,000 people
install, how many create a wallet, back it up,
fund it, and make a first transaction. Each step
loses users, and the biggest leak is usually the
backup step - the exact step that protects them.
Cutting steps helps, but cutting the backup step
helps conversion while hurting security.
"""
import random


def onboarding_funnels_demo() -> dict:
    rng = random.Random(20261213)
    steps = [
        ("install", 1000, 1.00),
        ("create_wallet", None, 0.72),
        ("backup_seed", None, 0.48),
        ("fund_wallet", None, 0.65),
        ("first_transaction", None, 0.80),
    ]
    counts = []
    current = 1000
    for name, _, rate in steps:
        if name == "install":
            counts.append((name, current))
            continue
        current = int(current * rate)
        counts.append((name, current))
    conversion = counts[-1][1] / counts[0][1]
    # biggest single drop
    drops = [(counts[i][0], counts[i - 1][1] - counts[i][1])
             for i in range(1, len(counts))]
    biggest = max(drops, key=lambda d: d[1])
    # variant B: seedless onboarding (backup step removed)
    variant_b = int(1000 * 0.72 * 0.65 * 0.80)
    return {
        "funnel": dict(counts),
        "overall_conversion": round(conversion, 3),
        "biggest_drop_step": biggest[0],
        "biggest_drop_users": biggest[1],
        "seedless_variant_first_tx": variant_b,
        "seedless_conversion": round(variant_b / 1000, 3),
    }
