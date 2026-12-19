"""Price alerts: thresholds, moves, and alert fatigue.

Price alerts fire on thresholds (ETH above $4,000)
or on moves (down 10% in an hour). The failure mode
is alert fatigue: a user with 20 alerts stops
reading any of them, so the one alert that mattered
- the portfolio down 30% - is missed. The fix is
fewer, wider alerts: one per asset, with a
cooldown so the same move does not fire twice.
"""
import random


def price_alerts_demo() -> dict:
    rng = random.Random(20261213)
    # price series: 100 hourly prices, random walk
    prices = [3000.0]
    for _ in range(99):
        prices.append(prices[-1] * (1 + rng.uniform(-0.02, 0.02)))
    threshold = 2900
    crossed = sum(1 for p in prices if p > threshold)
    # 10% move in 24 hours
    moves = 0
    for i in range(24, 100):
        change = prices[i] / prices[i - 24] - 1
        if abs(change) >= 0.10:
            moves += 1
    # alert fatigue: 20 alerts, user reads 15%
    alerts_set = 20
    read_rate_many = 0.15
    alerts_few = 3
    read_rate_few = 0.85
    return {
        "hours": 100,
        "threshold_usd": threshold,
        "hours_above_threshold": crossed,
        "ten_percent_moves_24h": moves,
        "alerts_set_many": alerts_set,
        "read_rate_many": read_rate_many,
        "alerts_set_few": alerts_few,
        "read_rate_few": read_rate_few,
        "cooldown_hours": 4,
    }
