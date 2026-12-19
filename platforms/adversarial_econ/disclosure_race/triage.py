"""Value-based triage: sweepers are not random either.

Every sweeper so far drains the pool in random order. A
real sweeper with a capacity constraint triages: drain the
most valuable wallets first. With a lognormal value
distribution (many small wallets, few large ones), the
*count* of wallets saved can look identical while the
*value* saved collapses - the metric owners actually feel.
This module runs the disclosure race twice on one
population (random order vs value order) and reports both
metrics.
"""
import random


def run_triage(n_wallets=3000, days=365, disclosure_day=90,
               capacity=90, dormant_fraction=0.40, seed=11,
               value_order=False) -> dict:
    rng = random.Random(seed)
    wallets = []
    for _ in range(n_wallets):
        value = round(rng.lognormvariate(-1.0, 1.6), 4)  # BTC-ish
        if rng.random() < dormant_fraction:
            migrate = None
        else:
            migrate = disclosure_day + max(
                0, int(rng.gauss(21, 14)))
        wallets.append({"value": value, "migrate": migrate,
                        "gone": False, "saved": False})
    total_value = sum(w["value"] for w in wallets)
    for day in range(days + 1):
        for w in wallets:
            if (not w["gone"] and w["migrate"] is not None
                    and w["migrate"] <= day):
                w["gone"] = True
                w["saved"] = True
        if day >= disclosure_day:
            pool = [w for w in wallets if not w["gone"]]
            if value_order:
                pool.sort(key=lambda w: -w["value"])
            else:
                rng.shuffle(pool)
            for w in pool[:capacity]:
                w["gone"] = True
        if all(w["gone"] for w in wallets):
            break
    saved_n = sum(1 for w in wallets if w["saved"])
    saved_v = sum(w["value"] for w in wallets if w["saved"])
    return {"saved_count_pct": round(100 * saved_n / n_wallets, 1),
            "saved_value_pct": round(100 * saved_v / total_value, 1),
            "value_order": value_order}
