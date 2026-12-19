"""Account recovery v2: faster recovery with a guardian veto.

Version 1 (Round 138) used a flat 72-hour timelock.
Version 2 shortens it to 24 hours when all
guardians approve immediately, and stretches it
to 7 days when any guardian objects - the veto
carries the security, not the wait. A recovery key
(a printed code kept offline) can skip the
timelock entirely, which is fast and dangerous in
equal measure.
"""
import random


def account_recovery_v2_demo() -> dict:
    rng = random.Random(20261213)
    # 100 recoveries: all guardians approve at once
    # 70% of the time, one objects 30%
    fast = 0
    slow = 0
    for _ in range(100):
        if rng.random() < 0.70:
            fast += 1
        else:
            slow += 1
    # recovery key skips the timelock
    recovery_key_used = 15
    # attacker with a stolen recovery key: instant
    # takeover unless the owner set a guardian veto
    # on recovery-key use
    veto_blocks_attacker = True
    return {
        "timelock_all_approve_hours": 24,
        "timelock_with_objection_hours": 168,
        "fast_recoveries": fast,
        "slow_recoveries": slow,
        "recovery_key_uses": recovery_key_used,
        "guardian_veto_blocks_stolen_key": veto_blocks_attacker,
        "v1_timelock_hours": 72,
        "median_v2_hours": 24,
    }
