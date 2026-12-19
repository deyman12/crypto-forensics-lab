"""LMSR: logarithmic market scoring rule.

Hanson's automated market maker quotes prices from
share quantities: p_i = exp(q_i/b) / sum exp(q_j/b),
always summing to 1. The market maker's worst-case
loss is bounded by b*ln(n) - the subsidy for
information. Buying pushes price toward belief.
"""
import math


class LMSR:
    def __init__(self, outcomes: int, b: float):
        self.q = [0.0] * outcomes
        self.b = b

    def prices(self) -> list:
        exps = [math.exp(x / self.b) for x in self.q]
        total = sum(exps)
        return [e / total for e in exps]

    def cost(self, outcome: int, shares: float) -> float:
        def c(q):
            return self.b * math.log(
                sum(math.exp(x / self.b) for x in q))
        before = c(self.q)
        self.q[outcome] += shares
        return c(self.q) - before

    def max_loss(self) -> float:
        return self.b * math.log(len(self.q))


def lmsr_demo() -> dict:
    market = LMSR(outcomes=2, b=100.0)
    initial = market.prices()
    paid = market.cost(0, 50.0)
    after = market.prices()
    return {
        "initial_price": round(initial[0], 3),
        "price_after_buying_50": round(after[0], 3),
        "cost_paid": round(paid, 2),
        "prices_sum_to_one": abs(sum(after) - 1) < 1e-9,
        "max_maker_loss": round(market.max_loss(), 2),
    }
