"""Owner-network effects in the disclosure race.

The agent model treats owners as isolated. Real owners talk:
exchanges email users, wallet communities amplify warnings,
and one owner's migration reminds others. This variant adds
word-of-mouth - every owner who migrates notifies a few random
reachable owners, pulling their migration day forward - and
measures how much of the dormant problem is actually a
communication problem. Dormant owners (no reachable channel)
stay unreachable by construction.
"""
import random


def run_agents_network(n_wallets=2000, days=365, disclosure_day=90,
                       patch_day=90, dormant_fraction=0.40,
                       sweeper_capacity_per_day=90, seed=11,
                       contacts=3) -> dict:
    rng = random.Random(seed)
    owners = []
    for _ in range(n_wallets):
        if rng.random() < dormant_fraction:
            owners.append(None)
        else:
            delay = max(0, int(rng.gauss(21, 14)))
            owners.append(disclosure_day + delay)
    remaining = set(range(n_wallets))
    saved = swept = 0
    for day in range(days + 1):
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i] is not None and owners[i] <= day]
            for i in ready:
                remaining.discard(i)
                saved += 1
                # word of mouth: notify reachable peers
                peers = [j for j in remaining if owners[j] is not None]
                for j in rng.sample(peers, min(contacts, len(peers))):
                    owners[j] = min(owners[j], day + rng.randrange(0, 4))
        if day >= disclosure_day and remaining:
            take = min(sweeper_capacity_per_day, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    return {
        "wallets": n_wallets,
        "saved_pct": round(100 * saved / n_wallets, 1),
        "swept_pct": round(100 * swept / n_wallets, 1),
        "at_risk_pct": round(100 * len(remaining) / n_wallets, 1),
        "contacts": contacts,
    }
