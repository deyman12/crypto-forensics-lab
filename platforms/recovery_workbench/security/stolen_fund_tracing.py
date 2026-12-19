"""Stolen-fund tracing: clustering, exchange freezes, victim reports.

Tracing stolen funds is clustering: addresses
that transact together belong to one actor, and
the cluster ends at an exchange deposit address.
The playbook is time-bound: report to the exchange
within hours with the cluster, the transaction
hashes, and a law-enforcement reference, and the
exchange can freeze the deposit. After the funds
leave the exchange, the trail usually ends. The
victim report is the input - without it, no
exchange will act.
"""
import random


def stolen_fund_tracing_demo() -> dict:
    rng = random.Random(20261213)
    # 50 theft cases traced
    cases = 50
    # clustering identifies the exchange deposit
    clustered = sum(1 for _ in range(cases)
                    if rng.random() < 0.72)
    # of those, the victim reported within 24 hours
    fast_report = sum(1 for _ in range(clustered)
                      if rng.random() < 0.55)
    # frozen by the exchange
    frozen = sum(1 for _ in range(fast_report)
                 if rng.random() < 0.60)
    # funds that reached a mixer are untraceable
    mixed = cases - clustered
    return {
        "cases": cases,
        "clustered_to_exchange": clustered,
        "reported_within_24h": fast_report,
        "frozen_by_exchange": frozen,
        "mixed_and_untraceable": mixed,
        "freeze_rate": round(frozen / cases, 2),
    }
