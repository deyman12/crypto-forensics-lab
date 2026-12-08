"""Agent-based disclosure race.

Experiment 16's model is aggregate: daily hazards applied to a
population. This module rebuilds the same race with individual
agents - every wallet has an owner with a personal reaction
delay (or none: dormant owners), and sweepers work through the
enumerated class at a finite daily capacity. Having both
models is a sensitivity instrument: the aggregate model's
sweeper is a proportional hazard, this model's sweeper has an
absolute daily capacity, and the saved share moves materially
between them (the agent model is harsher). What does not move
across models: delay costs owners monotonically, and dormant
owners save nothing.
"""
import random


def run_agents(n_wallets=2000, days=365, disclosure_day=90,
               patch_day=90, dormant_fraction=0.40,
               sweeper_capacity_per_day=90, seed=11,
               owner_delay_mean=21, owner_delay_std=14) -> dict:
    rng = random.Random(seed)
    # Each wallet: (owner_migration_day or None)
    owners = []
    for _ in range(n_wallets):
        if rng.random() < dormant_fraction:
            owners.append(None)  # never migrates within the horizon
        else:
            # lognormal-ish reaction delay after disclosure
            delay = max(0, int(rng.gauss(owner_delay_mean, owner_delay_std)))
            owners.append(disclosure_day + delay)
    remaining = set(range(n_wallets))
    saved = swept = 0
    for day in range(days + 1):
        # owners who can act (patch exists) and whose day has come
        if day >= patch_day:
            ready = [i for i in remaining
                     if owners[i] is not None and owners[i] <= day]
            for i in ready:
                remaining.discard(i)
                saved += 1
        # sweepers work through what is left, at finite capacity
        if day >= disclosure_day and remaining:
            take = min(sweeper_capacity_per_day, len(remaining))
            victims = rng.sample(sorted(remaining), take)
            for i in victims:
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    return {
        "wallets": n_wallets,
        "saved_pct": round(100 * saved / n_wallets, 1),
        "swept_pct": round(100 * swept / n_wallets, 1),
        "at_risk_pct": round(100 * len(remaining) / n_wallets, 1),
    }
