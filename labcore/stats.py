"""Small statistics helpers for repeated lab runs."""
import math
import statistics


def mean(values):
    return statistics.mean(values) if values else 0.0


def stdev(values):
    return statistics.stdev(values) if len(values) > 1 else 0.0


def ci95(values):
    """Mean and an approximate 95% confidence interval half-width."""
    if not values:
        return 0.0, 0.0
    if len(values) == 1:
        return float(values[0]), 0.0
    return mean(values), 1.96 * stdev(values) / math.sqrt(len(values))


def success_rate(successes, total):
    return successes / total if total else 0.0
