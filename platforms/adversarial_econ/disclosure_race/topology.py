"""Owner-network topology: scale-free vs. random contacts.

Round 17's word-of-mouth used uniform random contacts. Real
social graphs are heavy-tailed: a few hub owners (exchange
communities, forum moderators, family group admins) reach
many people. This module builds both topologies at the same
average degree - a preferential-attachment (scale-free) graph
and a random regular-ish graph - and runs the notification
race on each. Hubs are expected to accelerate the spread;
the size of the effect is measured, not assumed.
"""
import random


def _build_graph(n, mode, rng, degree=3):
    adj = {i: set() for i in range(n)}
    if mode == "random":
        for i in range(n):
            for _ in range(degree):
                j = rng.randrange(n)
                if j != i:
                    adj[i].add(j)
                    adj[j].add(i)
    elif mode == "scale-free":
        # preferential attachment: each new node links to
        # `degree` existing nodes with probability ~ degree
        adj[0].add(1)
        adj[1].add(0)
        for new in range(2, n):
            targets = set()
            pool = []
            for node in range(new):
                pool.extend([node] * (len(adj[node]) + 1))
            while len(targets) < min(degree, new):
                targets.add(rng.choice(pool))
            for t in targets:
                adj[new].add(t)
                adj[t].add(new)
    else:
        raise ValueError(mode)
    return adj


def run_topology(n_wallets=1500, days=365, disclosure_day=90,
                 patch_day=90, dormant_fraction=0.40,
                 sweeper_capacity_per_day=70, seed=11,
                 mode="scale-free") -> dict:
    rng = random.Random(seed)
    adj = _build_graph(n_wallets, mode, rng)
    owners = []
    for _ in range(n_wallets):
        if rng.random() < dormant_fraction:
            owners.append(None)
        else:
            owners.append(disclosure_day + max(0, int(rng.gauss(21, 14))))
    remaining = set(range(n_wallets))
    saved = swept = 0
    for day in range(days + 1):
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i] is not None and owners[i] <= day]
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
    return {"mode": mode,
            "saved_pct": round(100 * saved / n_wallets, 1),
            "swept_pct": round(100 * swept / n_wallets, 1)}
