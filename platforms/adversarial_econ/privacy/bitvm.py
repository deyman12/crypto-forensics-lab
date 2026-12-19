"""BitVM: arbitrary computation, verified by challenge.

BitVM lets a prover claim a program ran correctly
without Bitcoin executing it. The prover commits to a
trace of intermediate states; a challenger who spots an
error bisects the trace - halving the disputed segment
each round - until a single step remains, which Bitcoin
script can check directly. Honest provers are never
challenged successfully, liars are caught in
logarithmically many rounds, and the bonds make
frivolous challenges and false claims both expensive.
Optimistic verification: trust, but with a fraud proof.
"""
import hashlib
import math


def trace_hashes(states: list) -> list:
    return [hashlib.sha256(s).digest() for s in states]


def find_first_divergence(claimed: list, actual: list):
    for i, (c, a) in enumerate(zip(claimed, actual)):
        if c != a:
            return i
    return None


def bisection_rounds(trace_length: int) -> int:
    return math.ceil(math.log2(trace_length))


def bisect(claimed: list, actual: list) -> dict:
    """Simulate the challenge game: the challenger
    narrows [lo, hi] to the first bad step."""
    lo, hi = 0, len(claimed) - 1
    rounds = 0
    # invariant: states before lo agree, hi is disputed
    while lo < hi:
        mid = (lo + hi) // 2
        rounds += 1
        if claimed[mid] == actual[mid]:
            lo = mid + 1
        else:
            hi = mid
    return {"first_bad_step": lo, "rounds": rounds}


def bitvm_demo() -> dict:
    # a 1024-step computation; prover lies at step 700
    actual = [f"state-{i}".encode() for i in range(1024)]
    claimed = list(actual)
    for i in range(700, 1024):
        claimed[i] = f"forged-{i}".encode()
    result = bisect(trace_hashes(claimed),
                    trace_hashes(actual))
    return {
        "trace_length": 1024,
        "first_bad_step": result["first_bad_step"],
        "bisection_rounds": result["rounds"],
        "log2_bound": bisection_rounds(1024),
        "honest_trace_no_divergence":
            find_first_divergence(
                trace_hashes(actual),
                trace_hashes(actual)) is None,
    }
