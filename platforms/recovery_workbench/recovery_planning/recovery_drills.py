"""Recovery drills: practice losing the wallet before it happens.

A recovery plan that has never been tested is a
hope, not a plan. A drill simulates losing the
device and recovering with the backup: time the
recovery, note where it stalls, and repeat until
it works under pressure. Users who drill recover
in minutes; users who do not discover the missing
step when the money is already at stake.
"""
import random


def recovery_drills_demo() -> dict:
    rng = random.Random(20261213)
    # 100 users drill quarterly; 100 never drill
    drilled_times = [rng.uniform(5, 30) for _ in range(100)]
    undrilled_times = [rng.uniform(30, 240) for _ in range(100)]
    drilled_avg = sum(drilled_times) / 100
    undrilled_avg = sum(undrilled_times) / 100
    # failure: 2% of drilled recoveries fail (bad backup),
    # 18% of undrilled recoveries fail
    drilled_failures = sum(1 for _ in range(100)
                           if rng.random() < 0.02)
    undrilled_failures = sum(1 for _ in range(100)
                             if rng.random() < 0.18)
    return {
        "drill_frequency": "quarterly",
        "drilled_avg_recovery_minutes": round(drilled_avg, 1),
        "undrilled_avg_recovery_minutes": round(
            undrilled_avg, 1),
        "drilled_failures_per_100": drilled_failures,
        "undrilled_failures_per_100": undrilled_failures,
        "speedup_factor": round(undrilled_avg / drilled_avg, 1),
    }
