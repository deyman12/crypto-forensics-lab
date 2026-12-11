"""Conviction voting: support accumulates over time.

Token holders stake behind proposals continuously;
conviction grows toward stake asymptotically with a
half-life, and proposals pass when conviction crosses
a threshold scaled by requested funds. Flash-loan
governance attacks fail because borrowed stake has no
time to accumulate conviction.
"""


class Conviction:
    def __init__(self, half_life: float = 10.0):
        self.decay = 0.5 ** (1.0 / half_life)
        self.value = 0.0

    def step(self, stake: float):
        self.value = self.value * self.decay \
            + stake * (1 - self.decay)


def conviction_demo() -> dict:
    sustained = Conviction(half_life=10)
    for _ in range(30):
        sustained.step(100.0)
    flash = Conviction(half_life=10)
    flash.step(1000.0)  # one-block borrowed stake
    threshold = 80.0
    return {
        "sustained_conviction": round(sustained.value, 1),
        "flash_loan_conviction": round(flash.value, 1),
        "sustained_passes": sustained.value > threshold,
        "flash_loan_fails": flash.value < threshold,
    }
