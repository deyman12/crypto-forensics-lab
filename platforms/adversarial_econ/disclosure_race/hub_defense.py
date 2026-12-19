"""Hub-first intervention on the scale-free owner network.

If hubs accelerate warnings (topology.py), then protecting
hubs *first* - direct outreach at disclosure, migration
support before the public patch - should compound: each
protected hub becomes an early broadcaster. This module
compares the plain scale-free race with a variant where the
top-degree owners are migrated at the patch day regardless
of their personal delay, and measures the difference. The
intervention budget is tiny (the top 1% of owners); the
question is whether position beats size.
"""
import random

from platforms.adversarial_econ.disclosure_race.topology import _build_graph


def run_hub_defense(n_wallets=1500, days=365, disclosure_day=90,
                    patch_day=90, dormant_fraction=0.40,
                    sweeper_capacity_per_day=70, seed=11,
                    hub_fraction=0.01) -> dict:
    rng = random.Random(seed)
    adj = _build_graph(n_wallets, "scale-free", rng)
    owners = []
    for _ in range(n_wallets):
        if rng.random() < dormant_fraction:
            owners.append(None)
        else:
            owners.append(disclosure_day + max(0, int(rng.gauss(21, 14))))
    hubs = sorted(range(n_wallets),
                  key=lambda i: -len(adj[i]))[:max(1, int(n_wallets * hub_fraction))]
    hub_set = set(hubs)
    remaining = set(range(n_wallets))
    saved = swept = 0
    for day in range(days + 1):
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i] is not None
                     and (owners[i] <= day or i in hub_set)]
            for i in ready:
                remaining.discard(i)
                saved += 1
                for j in adj[i]:
                    if j in remaining and owners[j] is not None:
                        owners[j] = min(owners[j],
                                         day + rng.randrange(0, 4))
        if day >= disclosure_day and remaining:
            take = min(sweeper_capacity_per_day, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    return {"hubs_protected": len(hub_set),
            "saved_pct": round(100 * saved / n_wallets, 1),
            "swept_pct": round(100 * swept / n_wallets, 1)}
