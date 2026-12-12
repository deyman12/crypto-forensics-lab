"""Bridging UX: moving value between chains without losing it.

Bridging locks tokens on the source chain and mints
a representation on the destination - or burns and
releases on the way back. The UX risks are time
(finality on both sides), cost (two fees plus a
relayer fee), and the failure path: if the
destination step fails, the user must be able to
reclaim the locked funds, not watch them sit in a
contract forever.
"""
import random


def bridging_ux_demo() -> dict:
    rng = random.Random(20261213)
    amount = 1000.0  # USDC
    source_fee = 2.50
    relayer_fee = 1.00
    destination_fee = 1.50
    total_fee = source_fee + relayer_fee + destination_fee
    # finality: source 12 min, destination 2 min
    source_finality_min = 12
    destination_finality_min = 2
    total_minutes = source_finality_min + destination_finality_min
    # 100 bridges: 97 succeed, 2 fail with refund, 1 stuck
    trials = 100
    succeeded = 0
    refunded = 0
    stuck = 0
    for _ in range(trials):
        roll = rng.random()
        if roll < 0.97:
            succeeded += 1
        elif roll < 0.99:
            refunded += 1
        else:
            stuck += 1
    return {
        "amount_usdc": amount,
        "total_fee_usd": total_fee,
        "fee_percent": round(total_fee / amount * 100, 2),
        "total_time_minutes": total_minutes,
        "bridges_succeeded": succeeded,
        "bridges_refunded": refunded,
        "bridges_stuck": stuck,
        "refund_path_exists": True,
    }
