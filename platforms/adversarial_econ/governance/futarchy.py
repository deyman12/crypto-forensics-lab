"""Futarchy: vote on values, bet on beliefs.

Two conditional prediction markets price an outcome
metric (e.g. token price in 6 months) under "proposal
passes" and "proposal fails". The policy with the
higher predicted metric is adopted automatically.
Manipulation requires moving a market against
informed traders who profit from correcting it.
"""
from platforms.adversarial_econ.governance.lmsr_market import LMSR


def futarchy_demo() -> dict:
    # metric markets: price of "metric high" shares as
    # proxy for expected metric under each branch
    pass_market = LMSR(outcomes=2, b=100.0)
    fail_market = LMSR(outcomes=2, b=100.0)
    # informed traders: proposal helps metric
    pass_market.cost(0, 80.0)
    fail_market.cost(1, 60.0)
    pass_expectation = pass_market.prices()[0]
    fail_expectation = fail_market.prices()[0]
    adopt = pass_expectation > fail_expectation
    return {
        "expected_metric_if_pass": round(
            pass_expectation, 3),
        "expected_metric_if_fail": round(
            fail_expectation, 3),
        "proposal_adopted": adopt,
    }
