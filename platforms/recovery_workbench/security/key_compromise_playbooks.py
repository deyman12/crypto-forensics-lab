"""Key compromise playbooks: what to do in the first hour.

A compromised key has a playbook, not a panic:
freeze what can be frozen, move funds to a fresh
wallet from a clean device, revoke approvals,
rotate every key that shared the machine, and
tell the people who need to know. The playbook
differs by scenario - a leaked seed, a stolen
device, a malicious approval - but the order is
the same: stop the bleeding first, investigate
second.
"""
import random


PLAYBOOKS = {
    "leaked_seed": [
        "move funds to fresh wallet",
        "revoke all approvals",
        "rotate all derived keys",
        "notify counterparties",
    ],
    "stolen_device": [
        "remote wipe if enabled",
        "move funds from clean device",
        "revoke device sessions",
        "rotate keys",
    ],
    "malicious_approval": [
        "revoke the approval",
        "move remaining funds",
        "check for other approvals",
    ],
}


def key_compromise_playbooks_demo() -> dict:
    rng = random.Random(20261213)
    # 100 leaked-seed incidents: funds saved depends on
    # response time (minutes); rates, not counts, since
    # fast responses are rarer in the sample
    fast_cases = 0
    fast_saved = 0
    slow_cases = 0
    slow_saved = 0
    for _ in range(100):
        response_min = rng.uniform(5, 600)
        if response_min <= 60:
            fast_cases += 1
            fast_saved += 1 if rng.random() < 0.92 else 0
        else:
            slow_cases += 1
            slow_saved += 1 if rng.random() < 0.31 else 0
    fast_rate = round(fast_saved / max(fast_cases, 1), 2)
    slow_rate = round(slow_saved / max(slow_cases, 1), 2)
    return {
        "playbooks": list(PLAYBOOKS.keys()),
        "leaked_seed_steps": len(PLAYBOOKS["leaked_seed"]),
        "fast_response_cases": fast_cases,
        "fast_response_save_rate": fast_rate,
        "slow_response_cases": slow_cases,
        "slow_response_save_rate": slow_rate,
        "fast_response_minutes": 60,
        "order": "stop bleeding first, investigate second",
    }
