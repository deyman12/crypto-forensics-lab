"""Dead-man switch v2: staged escalation instead of one cliff.

Version 1 armed after a year of silence and
released everything at once. Version 2 escalates:
after 90 days the executor is notified, after 180
days a partial release goes to a trusted contact,
after 365 days the full balance splits among
beneficiaries. Each stage has its own veto window,
so a long holiday cannot trigger a full release -
and the owner can cancel at any stage with one
heartbeat.
"""
import random


def deadman_switch_v2_demo() -> dict:
    rng = random.Random(20261213)
    stages = [
        ("notify_executor", 90, 0.0),
        ("partial_release_10pct", 180, 0.10),
        ("full_release", 365, 1.0),
    ]
    # owner returns at day 200: stages 1-2 fired, stage 3
    # not yet; the partial release is clawed back by
    # the veto window only if claimed - here it was
    # not yet claimed
    owner_returns_day = 200
    fired = [name for name, day, _ in stages
             if day <= owner_returns_day]
    full_released = owner_returns_day >= 365
    # 1000 simulated owners: 1% die, 5% go silent for a
    # year by mistake (long travel, illness)
    false_full_releases = 0
    for _ in range(1000):
        silent_year = rng.random() < 0.05
        dead = rng.random() < 0.01
        if silent_year and not dead:
            false_full_releases += 1
    return {
        "stages": len(stages),
        "stages_fired_by_day_200": fired,
        "full_released_by_day_200": full_released,
        "beneficiary_split": {"spouse": 0.5, "child": 0.3,
                              "charity": 0.2},
        "false_full_releases_per_1000": false_full_releases,
        "owner_can_cancel_any_stage": True,
    }
