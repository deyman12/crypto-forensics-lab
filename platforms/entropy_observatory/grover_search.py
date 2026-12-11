"""Grover search: quadratic speedup by amplitude amplification.

Each Grover iteration rotates the state toward the
marked item by 2*theta, where sin(theta) = 1/sqrt(N).
After about pi/4*sqrt(N) iterations the marked item
dominates; iterating further rotates past it - the
famous souffle problem. Quadratic, not exponential:
AES-256 falls to AES-128-equivalent, which is why
post-quantum symmetric guidance doubles key sizes.
"""
import math


def grover_probability(n_items: int, iterations: int,
                       marked: int = 1) -> float:
    theta = math.asin(math.sqrt(marked / n_items))
    angle = (2 * iterations + 1) * theta
    return math.sin(angle) ** 2


def optimal_iterations(n_items: int,
                       marked: int = 1) -> int:
    return round(math.pi / 4 * math.sqrt(n_items / marked))


def grover_demo() -> dict:
    n = 1024
    optimal = optimal_iterations(n)
    return {
        "items": n,
        "optimal_iterations": optimal,
        "success_probability": round(
            grover_probability(n, optimal), 4),
        "overshoot_probability": round(
            grover_probability(n, optimal * 2), 4),
        "classical_expected": n // 2,
    }
