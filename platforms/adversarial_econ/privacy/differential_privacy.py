"""Differential privacy: statistics without individuals.

Add Laplace noise scaled to sensitivity/epsilon and
the output distribution barely changes whether or not
any one person is in the dataset - epsilon quantifies
"barely". Smaller epsilon, more noise, stronger
privacy, worse accuracy; queries compose, spending a
privacy budget. The mechanism behind census releases
and telemetry that cannot single anyone out.
"""
import math
import random
import statistics


def laplace_noise(scale: float, rng: random.Random) -> float:
    u = rng.random() - 0.5
    return -scale * math.copysign(
        math.log(1 - 2 * abs(u)), u)


def private_count(true_count: int, epsilon: float,
                  rng: random.Random) -> float:
    return true_count + laplace_noise(1.0 / epsilon, rng)


def dp_demo() -> dict:
    rng = random.Random(42)
    true_count = 1000
    # accuracy improves with epsilon
    errors = {}
    for epsilon in (0.1, 1.0, 10.0):
        samples = [private_count(true_count, epsilon, rng)
                   for _ in range(2000)]
        errors[epsilon] = statistics.mean(
            abs(s - true_count) for s in samples)
    # neighboring datasets differ by 1; noise scale
    # 1/epsilon makes outputs hard to distinguish
    return {
        "mean_abs_error_eps_0_1": round(errors[0.1], 1),
        "mean_abs_error_eps_1": round(errors[1.0], 1),
        "mean_abs_error_eps_10": round(errors[10.0], 2),
        "accuracy_improves_with_epsilon":
            errors[0.1] > errors[1.0] > errors[10.0],
        "composition_budget": "epsilons add across queries",
    }
