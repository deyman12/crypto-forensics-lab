"""Sweeper competition: the race is not winner-take-all by
default - it is capacity against capacity.

Experiment 16 models one aggregate sweeper force. Reality has
several independent groups with different start days (who
learned first) and different daily capacities (who has the
infrastructure). This module runs competing sweepers over the
aggregate scenario-A population dynamics and reports how the
swept funds split, and what competition does to owners: more
total capacity earlier means fewer saved - the owner's enemy
is the *sum* of capacities, not any single rival.
"""
import random
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "16-disclosure-race"))
import disclosure_race as _exp16  # noqa: E402


def run_competition(groups=None, days=365, seed=42) -> dict:
    """groups: [(name, start_day, capacity_per_day), ...]"""
    if groups is None:
        groups = [("early-botnet", 90, 45), ("late-pool", 120, 45)]
    rng = random.Random(seed)
    n = _exp16.N_WALLETS
    dormant = _exp16.DORMANT_FRACTION
    # owner migration days under scenario A (disclosure day 90,
    # patch day 90): approximate the aggregate model's owner
    # behaviour with a per-owner hazard after day 90
    migrate_day = []
    for _ in range(n):
        if rng.random() < dormant:
            migrate_day.append(None)
        else:
            migrate_day.append(90 + int(rng.expovariate(1 / 18.0)))
    remaining = set(range(n))
    taken = {name: 0 for name, _, _ in groups}
    saved = 0
    for day in range(days + 1):
        ready = [i for i in remaining
                 if migrate_day[i] is not None and migrate_day[i] <= day]
        for i in ready:
            remaining.discard(i)
            saved += 1
        for name, start, cap in groups:
            if day >= start and remaining:
                take = min(cap, len(remaining))
                for i in rng.sample(sorted(remaining), take):
                    remaining.discard(i)
                    taken[name] += 1
        if not remaining:
            break
    return {"groups": {k: round(100 * v / n, 1)
                       for k, v in taken.items()},
            "saved_pct": round(100 * saved / n, 1),
            "at_risk_pct": round(100 * len(remaining) / n, 1)}
