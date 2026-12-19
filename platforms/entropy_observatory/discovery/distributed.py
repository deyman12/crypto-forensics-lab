"""Simulated distributed discovery across families.

Experiment 15's researcher tests families sequentially; a
real incident team parallelizes: each worker owns one family
and burns its budget concurrently. The accounting mirrors
Flagship 3's parallel Kangaroo: wall-clock steps fall (the
right family's worker starts immediately instead of queueing
behind three wrong families), total candidates rise (every
worker burns steps until the winner reports). Parallelism
buys time with candidates.
"""
from labcore.fastpub import pub_of_fast as pub_of

from platforms.entropy_observatory.families.families import candidate_space, generate

CHUNK = 50


def distributed_discover(victim_pubs, plan, chunk=CHUNK) -> dict:
    """plan: [(family, budget), ...]. Workers advance in
    round-robin chunks; the search stops when a worker matches.
    wall_steps counts rounds x chunk (what the calendar feels);
    total_candidates sums all workers (what the bill feels)."""
    spaces = {name: candidate_space(name, budget)
              for name, budget in plan}
    budgets = dict(plan)
    used = {name: 0 for name, _ in plan}
    total = 0
    rounds = 0
    active = [name for name, _ in plan]
    while active:
        rounds += 1
        still = []
        for name in active:
            space = spaces[name]
            for _ in range(chunk):
                try:
                    param = next(space)
                except StopIteration:
                    break
                used[name] += 1
                total += 1
                if pub_of(generate(name, param)) in victim_pubs:
                    return {"found": True, "family": name,
                            "parameter": param,
                            "wall_steps": rounds * chunk,
                            "total_candidates": total,
                            "per_family": dict(used)}
            else:
                still.append(name)
                continue
            if used[name] < budgets[name]:
                still.append(name)
        active = still
    return {"found": False, "family": None, "parameter": None,
            "wall_steps": rounds * chunk, "total_candidates": total,
            "per_family": dict(used)}
