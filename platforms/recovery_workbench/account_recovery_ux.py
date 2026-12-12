"""Account recovery UX: getting back in without losing the user.

Recovery is where wallets lose users: too much
friction and they abandon the account, too little
and attackers walk in. A good flow is guided and
staged - verify identity, wait out a timelock,
confirm on a second channel - and it tells the
user exactly where they are and how long is left.
The worst flow is a silent failure with no next
step.
"""
import random


def account_recovery_ux_demo() -> dict:
    rng = random.Random(20261213)
    # guided flow: 5 steps, each with a success rate
    steps = [
        ("identify_account", 0.98),
        ("verify_guardians", 0.90),
        ("timelock_wait_72h", 1.00),
        ("confirm_second_channel", 0.95),
        ("set_new_key", 0.99),
    ]
    overall = 1.0
    for _, rate in steps:
        overall *= rate
    # 100 users attempt recovery
    attempts = 100
    completed = sum(1 for _ in range(attempts)
                    if rng.random() < overall)
    abandoned = attempts - completed
    # median time to recover: timelock dominates
    median_hours = 72 + 2
    return {
        "steps": len(steps),
        "step_success_rates": [s[1] for s in steps],
        "overall_success_rate": round(overall, 3),
        "users_completing_recovery": completed,
        "users_abandoning": abandoned,
        "median_recovery_hours": median_hours,
        "timelock_hours": 72,
    }
