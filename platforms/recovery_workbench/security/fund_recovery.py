"""Fund recovery: tracing stolen funds and the odds of getting them back.

Stolen funds move through mixers, bridges, and
exchanges. Recovery depends on speed and luck:
funds that reach a regulated exchange can be
frozen with a law-enforcement request, funds that
reach a mixer usually cannot. The honest numbers
are low - most stolen crypto is never recovered -
which is why prevention beats recovery every time.
"""
import random


def fund_recovery_demo() -> dict:
    rng = random.Random(20261213)
    # 100 thefts of $100,000 each
    cases = 100
    frozen_at_exchange = 0
    recovered_full = 0
    recovered_partial = 0
    lost = 0
    for _ in range(cases):
        roll = rng.random()
        if roll < 0.12:
            frozen_at_exchange += 1
            recovered_full += 1
        elif roll < 0.20:
            recovered_partial += 1
        else:
            lost += 1
    # time matters: reported within 1 hour vs after 24h
    fast_reports = 0
    slow_reports = 0
    for _ in range(100):
        if rng.random() < 0.35:
            fast_reports += 1
        else:
            slow_reports += 1
    return {
        "cases": cases,
        "frozen_at_exchange": frozen_at_exchange,
        "fully_recovered": recovered_full,
        "partially_recovered": recovered_partial,
        "lost": lost,
        "recovery_rate": round(
            (recovered_full + recovered_partial) / cases, 2),
        "reported_within_1h": fast_reports,
        "reported_after_24h": slow_reports,
    }
