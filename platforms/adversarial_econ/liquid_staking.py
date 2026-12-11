"""Liquid staking tokens: exchange rate accrual and depeg.

Depositors receive a receipt token whose ETH value
grows as staking rewards accrue - the exchange rate
rises instead of balances rebasing. The market price
can depeg below redemption value under stress when
withdrawal queues delay exit; arbitrageurs buying the
discount are the restoring force.
"""


class LiquidStakingPool:
    def __init__(self):
        self.total_eth = 0.0
        self.total_shares = 0.0

    def exchange_rate(self) -> float:
        if self.total_shares == 0:
            return 1.0
        return self.total_eth / self.total_shares

    def deposit(self, eth: float) -> float:
        shares = eth / self.exchange_rate()
        self.total_eth += eth
        self.total_shares += shares
        return shares

    def accrue_rewards(self, eth: float):
        self.total_eth += eth

    def redeem_value(self, shares: float) -> float:
        return shares * self.exchange_rate()


def lst_demo() -> dict:
    pool = LiquidStakingPool()
    alice_shares = pool.deposit(32.0)
    pool.deposit(968.0)
    pool.accrue_rewards(40.0)  # 4% on 1000
    rate = pool.exchange_rate()
    alice_value = pool.redeem_value(alice_shares)
    # stress: market trades 3% below redemption
    market_price = rate * 0.97
    return {
        "exchange_rate": round(rate, 4),
        "alice_redeem_eth": round(alice_value, 3),
        "rewards_earned": alice_value > 32.0,
        "depeg_discount_pct": round(
            (1 - market_price / rate) * 100, 1),
    }
