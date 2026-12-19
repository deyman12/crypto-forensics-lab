"""Hypothesis testing against victim public keys.

Mirrors Experiment 15's research loop at platform scale: each
family is tested in order, candidates are counted, and a match
must reproduce a victim pubkey exactly.

Round 15: candidate keys are converted with labcore.fastpub
(Jacobian arithmetic, ~4x faster than the affine reference on
full-size scalars). The reference implementation measured
~12 ms per candidate end-to-end; the fast path measures ~3 ms.
The match test itself is unchanged - exact pubkey equality.
"""
from labcore.fastpub import pub_of_fast as pub_of

from platforms.entropy_observatory.families.families import candidate_space, generate


def test_family(name, victim_pubs, budget):
    tried = 0
    for param in candidate_space(name, budget):
        tried += 1
        if pub_of(generate(name, param)) in victim_pubs:
            return {"family": name, "matched": True,
                    "parameter": param, "candidates": tried}
    return {"family": name, "matched": False, "parameter": None,
            "candidates": tried}


def discover(victim_pubs, plan):
    """plan: [(family_name, budget), ...] in testing order."""
    log = []
    total = 0
    for name, budget in plan:
        result = test_family(name, victim_pubs, budget)
        total += result["candidates"]
        result["cumulative"] = total
        log.append(result)
        if result["matched"]:
            break
    return log
