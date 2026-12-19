"""Restaking: one stake securing many services.

Operators opt staked ETH into additional services
(AVSs), earning extra yield while exposing the same
stake to each service's slashing conditions. The
efficiency is real - shared security - and so is the
correlation: one operator fault can be slashed by
several services at once, and total slashable value
can exceed the stake backing it.
"""


class Operator:
    def __init__(self, stake: float):
        self.stake = stake
        self.services = {}

    def opt_in(self, service: str, slash_fraction: float,
               yield_rate: float):
        self.services[service] = (slash_fraction,
                                  yield_rate)

    def total_yield(self) -> float:
        return self.stake * sum(
            y for _, y in self.services.values())

    def worst_case_slash(self) -> float:
        return self.stake * sum(
            s for s, _ in self.services.values())


def restaking_demo() -> dict:
    op = Operator(stake=32.0)
    op.opt_in("base-pos", 0.0, 0.03)
    op.opt_in("avs-oracle", 0.10, 0.01)
    op.opt_in("avs-bridge", 0.25, 0.02)
    op.opt_in("avs-da", 0.50, 0.015)
    return {
        "services": len(op.services),
        "annual_yield_eth": round(op.total_yield(), 3),
        "worst_case_slash_eth": round(
            op.worst_case_slash(), 2),
        "slash_exceeds_half_stake":
            op.worst_case_slash() > op.stake / 2,
    }
