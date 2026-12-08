"""Hunting-strategy tournament (Experiment 14b) at platform
scale, with configurable population and budgets."""
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "14-dormant-reality-check"))
from hunter_tournament import (  # noqa: E402,F401
    build_population,
    hunt_interval,
    hunt_phrases,
    hunt_random,
    hunt_seed_replay,
)


def run_tournament(n_strong=120, n_brain=6, n_seed=4, n_interval=3,
                   random_budget=400, seed_hi=300,
                   include_interval=True) -> dict:
    pop = build_population(n_strong=n_strong, n_brain=n_brain,
                           n_seed=n_seed, n_interval=n_interval)
    hunts = [
        ("random", hunt_random(pop, random_budget)),
        ("phrases", hunt_phrases(pop)),
        ("seed-replay", hunt_seed_replay(pop, seed_hi)),
    ]
    if include_interval:
        hunts.append(("interval", hunt_interval(pop)))
    results = {}
    for name, hits in hunts:
        by_class = {}
        for cls in hits.values():
            by_class[cls] = by_class.get(cls, 0) + 1
        results[name] = by_class
    return {"population": len(pop), "results": results}
