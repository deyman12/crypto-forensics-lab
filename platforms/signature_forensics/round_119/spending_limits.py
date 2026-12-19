"""Spending limits: rolling windows and delayed increases.

A wallet enforces per-token daily limits over a
rolling 24-hour window; spending above the limit is
blocked even with a valid signature. Raising a limit
requires a delay, so a compromised key cannot
immediately drain the wallet - the owner has time to
notice and revoke. Limits are per token, per window.
"""
import time

DAY = 86400
INCREASE_DELAY = 2 * DAY


class SpendingLimits:
    def __init__(self):
        self.limits = {}  # token -> limit
        self.spends = {}  # token -> [(timestamp, amount)]
        self.pending_increase = {}  # token -> (new, time)
        self.now = 1700000000

    def set_limit(self, token, limit):
        self.limits[token] = limit

    def request_increase(self, token, new_limit):
        self.pending_increase[token] = (new_limit,
                                        self.now)

    def apply_increase(self, token):
        pending = self.pending_increase.get(token)
        if pending is None:
            return False
        new_limit, requested_at = pending
        if self.now - requested_at < INCREASE_DELAY:
            return False
        self.limits[token] = new_limit
        del self.pending_increase[token]
        return True

    def _window_spent(self, token):
        cutoff = self.now - DAY
        return sum(amount for timestamp, amount in
                   self.spends.get(token, [])
                   if timestamp > cutoff)

    def spend(self, token, amount):
        limit = self.limits.get(token, 0)
        if self._window_spent(token) + amount > limit:
            return False, "limit exceeded"
        self.spends.setdefault(token, []).append(
            (self.now, amount))
        return True, "ok"

    def advance(self, seconds):
        self.now += seconds


def spending_limits_demo() -> dict:
    limits = SpendingLimits()
    limits.set_limit("ETH", 10)
    first, _ = limits.spend("ETH", 6)
    second, _ = limits.spend("ETH", 5)
    # next day: window rolls, full limit available
    limits.advance(DAY + 1)
    third, _ = limits.spend("ETH", 10)
    # limit increase needs the delay
    limits.request_increase("ETH", 100)
    early = limits.apply_increase("ETH")
    limits.advance(INCREASE_DELAY)
    late = limits.apply_increase("ETH")
    big, _ = limits.spend("ETH", 50)
    return {
        "daily_limit": 10,
        "within_limit_ok": first,
        "over_limit_blocked": not second,
        "window_rolls_over": third,
        "increase_delay_enforced": not early,
        "increase_applies_after_delay": late,
        "raised_limit_works": big,
    }
