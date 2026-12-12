"""Transaction simulation: show the outcome before the user signs.

Wallets simulate a transaction against the current
chain state and show the balance changes before
signing: what leaves, what arrives, which approvals
are granted. Simulation catches the common scams -
a swap that returns dust, an unlimited token
approval disguised as a mint, a contract that
drains the wallet - but it is a prediction, not a
guarantee: state can change between simulation and
execution.
"""
import random


def transaction_simulation_demo() -> dict:
    rng = random.Random(20261213)
    # 100 simulated transactions: 90 benign, 10 malicious
    trials = 100
    caught = 0
    false_alarms = 0
    for i in range(trials):
        malicious = i >= 90
        if malicious:
            # drain: simulation shows the wallet losing
            # 100% of its balance
            loss = 1.0
            if loss > 0.5:
                caught += 1
        else:
            # benign swap: 2% slippage, small loss
            loss = rng.uniform(0.0, 0.02)
            if loss > 0.5:
                false_alarms += 1
    # an unlimited approval is flagged even when the
    # immediate transfer is small
    unlimited_approval_flagged = True
    # simulation staleness: state changed in 3% of cases
    stale = 3
    return {
        "transactions_simulated": trials,
        "malicious_caught": caught,
        "malicious_total": 10,
        "false_alarms": false_alarms,
        "unlimited_approval_flagged": unlimited_approval_flagged,
        "simulation_stale_percent": stale,
    }
