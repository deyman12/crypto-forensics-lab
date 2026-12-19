"""Learned templates: mutating the families that failed.

Phase-2 fallback (hybrid.py) tries a fixed template list.
This module goes one step further: when an LCG-shaped
hypothesis fails, mutate its constants through the table of
historically deployed LCG parameters (the constants real
systems actually shipped) and test each mutation. The victim
in the demo uses the MSVC constants - absent from both the
registry and the phase-2 templates, present in the mutation
table, because that is where real generators live.
"""
from labcore.fastpub import pub_of_fast as pub_of

from platforms.entropy_observatory.families.dsl import candidate_window, compile_family

KNOWN_LCG_CONSTANTS = [
    ("glibc", 1103515245, 12345),
    ("numerical-recipes", 1664525, 1013904223),
    ("msvc", 214013, 2531011),
    ("borland", 22695477, 1),
    ("mmix", 6364136223846793005 % (2 ** 32), 1442695040888963407 % (2 ** 32)),
]


def mutated_specs(window=(0, 5000)) -> list:
    return [{"name": f"lcg-{name}", "kind": "lcg", "a": a, "c": c,
             "seed_bits": 32, "window": list(window)}
            for name, a, c in KNOWN_LCG_CONSTANTS]


def discover_mutated(victim_pubs, window=(0, 5000)) -> dict:
    total = 0
    for spec in mutated_specs(window):
        gen = compile_family(spec)
        for param in candidate_window(spec):
            total += 1
            if pub_of(gen(param)) in victim_pubs:
                return {"family": spec["name"], "parameter": param,
                        "total_candidates": total}
    return {"family": None, "parameter": None,
            "total_candidates": total}
