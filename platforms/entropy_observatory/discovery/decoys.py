"""Decoys: why discovery confirms on more than one key.

Every discovery run so far matched a family against a
victim public-key *set* - implicitly assuming every key in
the set came from the flawed generator. A real audit set
is messier: it mixes keys from several devices, and a
family whose candidate stream is dense enough will
eventually collide with an unrelated key by chance at
small scales, producing a confident, wrong attribution.

This module plants that failure: a victim set holding one
key from family A and one from family B. A single-key
discovery 'finds' whichever it hits first and stops; the
confirmed discovery requires the family to explain *its*
keys and reports the leftover as unexplained instead of
absorbing it.
"""
from labcore.fastpub import pub_of_fast

from platforms.entropy_observatory.families.dsl import compile_family

FAMILY_A = {"name": "decoy-lcg", "kind": "lcg",
            "a": 1103515245, "c": 12345,
            "seed_bits": 20, "window": [0, 2300]}
FAMILY_B = {"name": "decoy-counter", "kind": "counter",
            "seed_bits": 20, "window": [0, 2300]}


def _gen(spec):
    return compile_family(spec)


def discover_single(victim_pubs: set, specs, budget=4000):
    """First hit wins - the naive behaviour."""
    total = 0
    for spec in specs:
        gen = _gen(spec)
        for param in range(spec["window"][0], spec["window"][1]):
            if total >= budget:
                break
            total += 1
            if pub_of_fast(gen(param)) in victim_pubs:
                return {"family": spec["name"], "param": param,
                        "total_candidates": total}
    return {"family": None, "param": None, "total_candidates": total}


def discover_confirmed(victim_pubs: set, specs, budget=8000):
    """Every family is run over the whole set; a family is
    attributed only the keys it actually generates, and
    unexplained keys are reported as unexplained."""
    remaining = set(victim_pubs)
    attributions = {}
    total = 0
    for spec in specs:
        gen = _gen(spec)
        found = []
        for param in range(spec["window"][0], spec["window"][1]):
            total += 1
            pub = pub_of_fast(gen(param))
            if pub in remaining:
                found.append(param)
                remaining.discard(pub)
        if found:
            attributions[spec["name"]] = found
    return {"attributions": attributions,
            "unexplained": len(remaining),
            "total_candidates": total}


def decoy_demo() -> dict:
    pub_a = pub_of_fast(_gen(FAMILY_A)(777))
    pub_b = pub_of_fast(_gen(FAMILY_B)(2222))
    victims = {pub_a, pub_b}
    specs = [FAMILY_A, FAMILY_B]
    single = discover_single(victims, specs)
    confirmed = discover_confirmed(victims, specs)
    return {"single_first_hit": single["family"],
            "confirmed": confirmed["attributions"],
            "unexplained": confirmed["unexplained"]}
