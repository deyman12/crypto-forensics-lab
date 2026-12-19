"""Adaptive adversaries and panicking owners.

F5's sweepers so far have fixed capacity and owners have
fixed habits. Reality adapts on both sides: disclosure
publicity grows sweeper capacity over the following weeks
(more actors join), and owners who see theft reports act
faster than owners who only saw a patch note. This module
adds both adaptations to the segmented model and compares
saved share against the static baseline on identical
populations (same seed).
"""
import random

from platforms.adversarial_econ.disclosure_race.segments import SEGMENTS


def run_adaptive(n_wallets=3000, days=365, disclosure_day=90,
                 patch_day=90, base_capacity=90, seed=11,
                 adapt=True) -> dict:
    rng = random.Random(seed)
    owners = []
    for name, cfg in SEGMENTS.items():
        count = int(n_wallets * cfg["share"])
        for _ in range(count):
            if rng.random() < cfg["dormant"]:
                owners.append((name, None))
            else:
                delay = max(0, int(rng.gauss(cfg["delay_mean"],
                                             cfg["delay_std"])))
                owners.append((name, disclosure_day + delay))
    remaining = set(range(len(owners)))
    saved = swept = 0
    panic_day = disclosure_day + 14  # first public theft reports
    for day in range(days + 1):
        if day >= patch_day:
            ready = []
            for i in remaining:
                m = owners[i][1]
                if m is None:
                    continue
                effective = m
                if adapt and day >= panic_day and m > panic_day:
                    # owners still waiting accelerate once
                    # thefts are public: halve remaining wait
                    effective = panic_day + (m - panic_day) // 2
                if effective <= day:
                    ready.append(i)
            for i in ready:
                remaining.discard(i)
                saved += 1
        if day >= disclosure_day and remaining:
            capacity = base_capacity
            if adapt:
                ramp = min(30, day - disclosure_day)
                capacity = int(base_capacity * (1 + 2 * ramp / 30))
            take = min(capacity, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    total = len(owners)
    return {"saved_pct": round(100 * saved / total, 1),
            "swept_pct": round(100 * swept / total, 1),
            "adapt": adapt}
