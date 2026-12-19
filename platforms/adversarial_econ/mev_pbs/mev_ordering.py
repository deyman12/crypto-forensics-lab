"""MEV ordering: sandwich attacks on AMM swaps.

A searcher who sees a large pending swap buys before
it (pushing price up), lets the victim execute at the
worse price, then sells. Profit comes from the
victim's slippage. Constant-product AMM modeled
exactly; defenses are private orderflow, slippage
limits, and batch auctions.
"""


class AMM:
    def __init__(self, reserve_x: float, reserve_y: float):
        self.x = reserve_x
        self.y = reserve_y

    def swap_x_for_y(self, amount_x: float) -> float:
        amount_y = self.y - (self.x * self.y) / (
            self.x + amount_x)
        self.x += amount_x
        self.y -= amount_y
        return amount_y

    def swap_y_for_x(self, amount_y: float) -> float:
        amount_x = self.x - (self.x * self.y) / (
            self.y + amount_y)
        self.y += amount_y
        self.x -= amount_x
        return amount_x


def mev_demo() -> dict:
    # victim alone
    amm = AMM(1000.0, 1000.0)
    victim_alone = amm.swap_x_for_y(100.0)
    # sandwiched: attacker front-runs 50, victim, back-run
    amm = AMM(1000.0, 1000.0)
    attacker_got_y = amm.swap_x_for_y(50.0)
    victim_sandwiched = amm.swap_x_for_y(100.0)
    attacker_back_x = amm.swap_y_for_x(attacker_got_y)
    attacker_profit = attacker_back_x - 50.0
    return {
        "victim_alone_y": round(victim_alone, 2),
        "victim_sandwiched_y": round(victim_sandwiched, 2),
        "victim_loss_y": round(
            victim_alone - victim_sandwiched, 2),
        "attacker_profit_x": round(attacker_profit, 2),
        "sandwich_profitable": attacker_profit > 0,
    }
