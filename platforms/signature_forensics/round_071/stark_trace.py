"""STARK traces: computation as a table that must obey rules.

A STARK proves an execution trace - rows of machine
state - satisfies transition constraints between
consecutive rows and boundary constraints at the ends,
without revealing the trace. The Fibonacci trace here:
each row is (a, b), next row (b, a+b). Constraint
polynomials vanish on every valid row pair; the proof
shows the committed trace polynomial makes them vanish
everywhere on the domain, via FRI. No trusted setup,
hash-based, post-quantum - at the price of larger
proofs than SNARKs.
"""
MOD = 2 ** 61 - 1


def fibonacci_trace(steps: int) -> list:
    trace = [(1, 1)]
    for _ in range(steps - 1):
        a, b = trace[-1]
        trace.append((b, (a + b) % MOD))
    return trace


def check_trace(trace: list) -> bool:
    if trace[0] != (1, 1):
        return False
    for (a, b), (c, d) in zip(trace, trace[1:]):
        if c != b or d != (a + b) % MOD:
            return False
    return True


def stark_trace_demo() -> dict:
    trace = fibonacci_trace(64)
    tampered = list(trace)
    a, b = tampered[30]
    tampered[30] = (a, b + 1)
    return {
        "rows": len(trace),
        "final_value": trace[-1][1],
        "trace_valid": check_trace(trace),
        "tampered_rejected": not check_trace(tampered),
        "trusted_setup_required": False,
    }
