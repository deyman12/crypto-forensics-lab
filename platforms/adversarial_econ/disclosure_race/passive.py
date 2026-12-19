"""The passive segment: what reaches the unreachable?

Round 21's segmentation showed passive holders barely move
under any announcement (59 of 750 saved even with targeted
outreach). This module tests the intervention aimed at them
specifically: custodian/recovery-service escalation, where a
third party migrates a covered fraction of passive wallets
on a set day (exchange users are already covered by their
custodian; this models services reaching self-custody
holders who never act themselves). Swept over coverage
(0 / 25% / 50%) and timing (day 90 / day 150), against the
segmented baseline.
"""
import random

from platforms.adversarial_econ.disclosure_race.segments import SEGMENTS


def run_passive_intervention(n_wallets=3000, days=365,
                             disclosure_day=90, patch_day=90,
                             sweeper_capacity_per_day=90, seed=11,
                             coverage=0.0, intervention_day=90) -> dict:
    rng = random.Random(seed)
    owners = []  # (segment, migrate_day or None)
    for name, cfg in SEGMENTS.items():
        count = int(n_wallets * cfg["share"])
        for _ in range(count):
            if rng.random() < cfg["dormant"]:
                migrate = None
                if name == "passive-holders" and \
                        rng.random() < coverage:
                    migrate = intervention_day
                owners.append((name, migrate))
            else:
                delay = max(0, int(rng.gauss(cfg["delay_mean"],
                                             cfg["delay_std"])))
                owners.append((name, disclosure_day + delay))
    remaining = set(range(len(owners)))
    saved_passive = 0
    passive_total = sum(1 for s, _ in owners if s == "passive-holders")
    swept = 0
    saved = 0
    for day in range(days + 1):
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i][1] is not None and owners[i][1] <= day]
            for i in ready:
                remaining.discard(i)
                saved += 1
                if owners[i][0] == "passive-holders":
                    saved_passive += 1
        if day >= disclosure_day and remaining:
            take = min(sweeper_capacity_per_day, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    total = len(owners)
    return {"coverage": coverage, "intervention_day": intervention_day,
            "saved_pct": round(100 * saved / total, 1),
            "passive_saved": saved_passive,
            "passive_total": passive_total,
            "passive_saved_pct": round(100 * saved_passive
                                       / passive_total, 1)}
