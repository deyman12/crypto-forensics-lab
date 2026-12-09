"""Overlapping disclosures: two flaws, one quarter.

F5 models one vulnerability at a time. Real incident
calendars collide: two products disclose in the same
quarter, sweeper capacity is shared across both pools, and
owner attention - the scarce resource in every F5 model -
fatigues: the second disclosure's migration response is
slower and smaller than the first's. This module runs one
pool hit by two staggered disclosures against the same
pool hit by one, on identical seeds.
"""
import random


def run_overlap(n_wallets=3000, days=365, seed=11,
                disclosures=(90,), fatigue=0.5,
                capacity=90) -> dict:
    rng = random.Random(seed)
    owners = []
    for _ in range(n_wallets):
        dormant = rng.random() < 0.40
        owners.append({"dormant": dormant,
                       "base_delay": max(0, int(rng.gauss(21, 14)))})
    remaining = set(range(n_wallets))
    saved = swept = 0
    migrate_day = {}
    for i, o in enumerate(owners):
        if o["dormant"]:
            migrate_day[i] = None
            continue
        # the owner responds to the *first* disclosure that
        # reaches them; a second one lands with fatigue
        first = disclosures[0]
        migrate_day[i] = first + o["base_delay"]
    if len(disclosures) > 1:
        second = disclosures[1]
        for i, o in enumerate(owners):
            if o["dormant"] or migrate_day[i] is None:
                continue
            # owners who had not yet moved by the second
            # disclosure split attention: half of them are
            # slowed by the fatigue factor
            if migrate_day[i] > second and rng.random() < 0.5:
                migrate_day[i] = second + int(
                    (migrate_day[i] - second) / max(0.1, fatigue))
    first_sweep_day = min(disclosures)
    sweep_rng = random.Random(999)  # identical sweep draws
    # across compared runs: migration timing is the only
    # difference under test
    for day in range(days + 1):
        ready = [i for i in remaining
                 if migrate_day[i] is not None
                 and migrate_day[i] <= day]
        for i in ready:
            remaining.discard(i)
            saved += 1
        if day >= first_sweep_day and remaining:
            take = min(capacity, len(remaining))
            for i in sweep_rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    total = n_wallets
    return {"saved_pct": round(100 * saved / total, 1),
            "swept_pct": round(100 * swept / total, 1),
            "disclosures": list(disclosures)}
