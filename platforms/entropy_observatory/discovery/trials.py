"""Randomized-flaw discovery trials with false-discovery control.

Each trial plants a victim from a family chosen by a seeded RNG
(the 'researcher' code does not know which), then runs the fixed
hypothesis plan. A separate control checks that a purely strong
victim is never 'discovered' by any family in the plan.
"""
import random
import sys

from labcore import ROOT
from labcore.crypto import pub_of
from labcore.populations import key_from_label
from labcore.rng import FAMILIES

from platforms.entropy_observatory.discovery.discovery import discover

sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
from brain_drain import FAMOUS  # noqa: E402

PLAN = [("brainwallet", 120), ("counter-hash", 150),
        ("mwc1616-timestamp", 150), ("lcg32", 200)]
BASE_TS = 1325376000


def _plant(rng):
    family = rng.choice(list(FAMILIES))
    if family == "brainwallet":
        param = rng.choice(FAMOUS[:40])
    elif family == "mwc1616-timestamp":
        param = BASE_TS + rng.randrange(150)
    elif family == "lcg32":
        param = rng.randrange(200)
    else:
        param = rng.randrange(150)
    return family, param, FAMILIES[family]["generate"](param)


def run_trials(n_trials: int = 6, seed: int = 42) -> dict:
    rng = random.Random(seed)
    rows = []
    for _ in range(n_trials):
        family, param, key = _plant(rng)
        log = discover({pub_of(key)}, PLAN)
        found = log[-1]
        rows.append({
            "planted": family,
            "discovered": found["family"] if found["matched"] else None,
            "correct": bool(found["matched"] and found["family"] == family),
            "candidates": found["cumulative"],
        })
    # False-discovery control: a strong victim must never match.
    strong_pub = {pub_of(key_from_label("f2-control-strong"))}
    control_log = discover(strong_pub, PLAN)
    false_discovery = any(row["matched"] for row in control_log)
    return {
        "trials": rows,
        "correct": sum(r["correct"] for r in rows),
        "total": len(rows),
        "false_discovery_on_strong": false_discovery,
    }
