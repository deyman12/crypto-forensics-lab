"""Wallet UX research: what usability studies actually find.

Usability studies with new wallet users keep finding
the same failures: people cannot tell a receive
address from a contract address, they approve
transactions they do not understand, and they lose
the seed phrase on day one. This module models a
study: task success rates and System Usability
Scale scores across the five core tasks, so design
changes can be measured instead of guessed.
"""
import random


def wallet_ux_research_demo() -> dict:
    rng = random.Random(20261213)
    tasks = [
        ("create_wallet", 0.92),
        ("receive_funds", 0.78),
        ("send_funds", 0.64),
        ("backup_seed", 0.45),
        ("connect_to_dapp", 0.58),
    ]
    results = {}
    for name, rate in tasks:
        successes = sum(1 for _ in range(100)
                        if rng.random() < rate)
        results[name] = successes
    # SUS score (0-100); above 68 is average
    sus = 61.5
    worst_task = min(results, key=results.get)
    return {
        "participants": 100,
        "task_success_rates": results,
        "worst_task": worst_task,
        "worst_task_success": results[worst_task],
        "sus_score": sus,
        "sus_above_average": sus > 68,
    }
