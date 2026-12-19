"""Mutation, second family: affine-hash coefficients.

Round 21's mutation table covered LCG constants. The same
idea applies to the affine-hash family (key = SHA256(a*i + b)):
mutate (a, b) through small, human-chosen coefficient pairs,
the kind of constants a developer actually types. The demo
victim uses a=31, b=17: absent from the registry, absent
from the phase-2 templates (which carry a=7919, b=104729),
present in the mutation table.
"""
from labcore.fastpub import pub_of_fast as pub_of

from platforms.entropy_observatory.families.dsl import candidate_window, compile_family

AFFINE_COEFFICIENTS = [
    (31, 17), (33, 7), (37, 11), (101, 13), (131, 29),
    (257, 19), (1009, 37), (7919, 104729), (65599, 23), (31, 7),
]


def affine_specs(window=(0, 5000)) -> list:
    return [{"name": f"affine-{a}-{b}", "kind": "affine-hash",
             "a": a, "b": b, "seed_bits": 20, "window": list(window)}
            for a, b in AFFINE_COEFFICIENTS]


def discover_mutated_affine(victim_pubs, window=(0, 5000)) -> dict:
    total = 0
    for spec in affine_specs(window):
        gen = compile_family(spec)
        for param in candidate_window(spec):
            total += 1
            if pub_of(gen(param)) in victim_pubs:
                return {"family": spec["name"], "parameter": param,
                        "total_candidates": total}
    return {"family": None, "parameter": None,
            "total_candidates": total}
