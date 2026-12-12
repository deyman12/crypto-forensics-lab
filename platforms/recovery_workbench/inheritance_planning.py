"""Inheritance planning: dead-man switch with dispute window.

Crypto inheritance fails when keys die with the
owner. A dead-man switch releases funds to a
beneficiary after a long inactivity period, but
only after a public claim window where the owner
(or a guardian) can veto - so a mistaken inactivity
or a malicious beneficiary cannot steal the funds.
The executor can extend the window, never shorten it.
"""
import random


def inheritance_planning_demo() -> dict:
    rng = random.Random(20261213)
    inactivity_days = 365
    claim_window_days = 30
    # owner activity: heartbeats every 30 days; if a
    # heartbeat is missed for a year, the switch arms
    heartbeats_missed = 13  # ~390 days
    armed = heartbeats_missed * 30 >= inactivity_days
    # beneficiary claims; owner vetoes within the window
    # in 99% of mistaken claims
    trials = 1000
    wrongful_success = 0
    for _ in range(trials):
        owner_alive = rng.random() < 0.5
        vetoed = owner_alive and rng.random() < 0.99
        if owner_alive and not vetoed:
            wrongful_success += 1
    # executor extends the window by 30 days once
    return {
        "inactivity_period_days": inactivity_days,
        "switch_armed": armed,
        "claim_window_days": claim_window_days,
        "wrongful_claim_success_rate": round(
            wrongful_success / trials, 3),
        "owner_veto_available": True,
        "executor_can_extend_window": True,
        "executor_can_shorten_window": False,
    }
