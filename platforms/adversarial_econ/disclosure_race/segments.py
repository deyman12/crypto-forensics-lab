"""Segmented disclosure: owners are not one population.

The aggregate models treat owners uniformly. Real populations
segment: exchange-custodied users migrate when the exchange
acts (fast, coordinated), active self-custody users follow
news (medium), and passive holders barely move (slow, high
dormant share). This module runs the disclosure race per
segment - once with a uniform disclosure, once with segment-
targeted outreach (earlier, louder notification per segment)
- and reports saved share per segment and overall. The
question is whether targeting beats uniformity at the same
total effort.
"""
import random


SEGMENTS = {
    "exchange-custodied": {"share": 0.35, "dormant": 0.10,
                           "delay_mean": 7, "delay_std": 5},
    "active-self-custody": {"share": 0.40, "dormant": 0.35,
                            "delay_mean": 21, "delay_std": 14},
    "passive-holders": {"share": 0.25, "dormant": 0.75,
                        "delay_mean": 45, "delay_std": 20},
}


def run_segmented(n_wallets=3000, days=365, disclosure_day=90,
                  patch_day=90, sweeper_capacity_per_day=90,
                  seed=11, targeted=False) -> dict:
    rng = random.Random(seed)
    owners = []  # (segment, migrate_day or None)
    for name, cfg in SEGMENTS.items():
        count = int(n_wallets * cfg["share"])
        notify_day = disclosure_day - (14 if targeted else 0)
        for _ in range(count):
            if rng.random() < cfg["dormant"]:
                owners.append((name, None))
            else:
                delay = max(0, int(rng.gauss(cfg["delay_mean"],
                                             cfg["delay_std"])))
                if targeted:
                    delay = max(0, int(delay * 0.6))
                owners.append((name, notify_day + delay))
    remaining = set(range(len(owners)))
    saved_by = {name: 0 for name in SEGMENTS}
    swept = 0
    for day in range(days + 1):
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i][1] is not None and owners[i][1] <= day]
            for i in ready:
                remaining.discard(i)
                saved_by[owners[i][0]] += 1
        if day >= disclosure_day and remaining:
            take = min(sweeper_capacity_per_day, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    total = len(owners)
    return {"saved_pct": round(100 * sum(saved_by.values()) / total, 1),
            "swept_pct": round(100 * swept / total, 1),
            "by_segment": {name: saved_by[name] for name in SEGMENTS},
            "targeted": targeted}
