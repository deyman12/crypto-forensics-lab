"""Calibration to a documented incident (stylized).

Every F5 model so far is calibrated to other models. This
one anchors to the lab's documented real-world case: a
hardware-wallet seed-generation flaw whose postmortem
records thefts beginning the day before public
confirmation, a fix two days after thefts began, and an
aggregate outcome of more than 8,600 addresses drained
(~1,778.84 BTC) out of an affected population that was
never published exactly.

The calibration is therefore stylized and says so: assume
10,000 vulnerable wallets; the documented outcome implies
~86% were eventually swept. Disclosure/fix lands on day 2
(unusually fast — the vendor confirmed within a day of the
first thefts). The question the model answers: what
sweeper capacity and owner response are consistent with
86% swept despite a day-2 fix? The answer quantifies how
much of the loss was locked in by the dormant share, not
by disclosure speed.
"""
import random


def run_incident(n_wallets=10000, days=365, disclosure_day=2,
                 dormant_fraction=0.55, sweeper_capacity=120,
                 owner_delay_mean=21, seed=5) -> dict:
    rng = random.Random(seed)
    owners = []
    for _ in range(n_wallets):
        if rng.random() < dormant_fraction:
            owners.append(None)
        else:
            delay = max(0, int(rng.gauss(owner_delay_mean, 10)))
            owners.append(disclosure_day + delay)
    remaining = set(range(n_wallets))
    saved = swept = 0
    for day in range(days + 1):
        ready = [i for i in remaining
                 if owners[i] is not None and owners[i] <= day]
        for i in ready:
            remaining.discard(i)
            saved += 1
        if day >= 0 and remaining:  # thefts began at day 0
            take = min(sweeper_capacity, len(remaining))
            for i in rng.sample(sorted(remaining), take):
                remaining.discard(i)
                swept += 1
        if not remaining:
            break
    total = n_wallets
    return {"swept_pct": round(100 * swept / total, 1),
            "saved_pct": round(100 * saved / total, 1),
            "at_risk_pct": round(100 * len(remaining) / total, 1),
            "capacity": sweeper_capacity,
            "dormant_fraction": dormant_fraction}


def calibrate_incident(target_swept=86.0) -> dict:
    """Grid-search (capacity, dormant share) pairs whose
    simulated outcome brackets the documented aggregate."""
    fits = []
    for capacity in (60, 90, 120, 180, 240):
        for dormant in (0.40, 0.55, 0.70):
            out = run_incident(sweeper_capacity=capacity,
                               dormant_fraction=dormant)
            fits.append({**out, "error": round(
                abs(out["swept_pct"] - target_swept), 1)})
    fits.sort(key=lambda r: r["error"])
    return {"target_swept_pct": target_swept, "best": fits[0],
            "runner_up": fits[1]}
