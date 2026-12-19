"""Sequential adaptive discovery: iterative deepening.

The adaptive plan (adaptive.py) commits its budgets up
front; if the posterior's favourite family is wrong *and*
its budget is too small, the search still misses. The
sequential strategy never commits: it walks the families in
posterior order in deepening rounds (300, 600, 1,200, ...
candidates per family per round), keeping each family's
candidate iterator alive between rounds so no work repeats,
and re-ranks families after every failed round (a family
that failed at depth d is less likely, not impossible).
Coverage is guaranteed to any depth given time; the price
vs. an oracle that knew the family is a bounded overhead,
and the price vs. the fixed plan is measured in the run.
"""
from labcore.fastpub import pub_of_fast as pub_of

from platforms.entropy_observatory.discovery.adaptive import adaptive_plan
from platforms.entropy_observatory.families.families import candidate_space, generate

SPACE_HINT = {"brainwallet": 250, "counter-hash": 10 ** 9,
              "mwc1616-timestamp": 157_784_000, "lcg32": 2 ** 32}


def sequential_discover(victim_pubs, evidence, base_round=300,
                        max_rounds=5) -> dict:
    order = [name for name, _ in adaptive_plan(evidence)]
    iters = {name: candidate_space(name, 10 ** 9) for name in order}
    used = {name: 0 for name in order}
    scores = {name: 1.0 for name in order}
    total = 0
    depth = base_round
    for _round in range(max_rounds):
        ranked = sorted(order, key=lambda n: -scores[n])
        for name in ranked:
            space = iters[name]
            for _ in range(depth):
                try:
                    param = next(space)
                except StopIteration:
                    break
                used[name] += 1
                total += 1
                if pub_of(generate(name, param)) in victim_pubs:
                    return {"found": True, "family": name,
                            "parameter": param,
                            "total_candidates": total,
                            "per_family": dict(used)}
            # failure at this depth: discount, do not discard
            hint = SPACE_HINT.get(name, 10 ** 9)
            scores[name] *= max(0.05, 1.0 - used[name] / hint)
        depth *= 2
    return {"found": False, "family": None, "parameter": None,
            "total_candidates": total, "per_family": dict(used)}
