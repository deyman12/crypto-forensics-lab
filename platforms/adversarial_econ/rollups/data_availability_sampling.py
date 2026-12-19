"""Data availability sampling: light clients sampling erasure-coded data.

Blob data is erasure-coded into a 512x512 matrix
(2D Reed-Solomon): any 50% of cells reconstructs the
whole. A light client samples a few random cells; if
the data were unavailable, the chance of sampling
only available cells is (available_fraction)^samples,
which vanishes fast. Validators custody rows and
columns so any missing cell can be fetched.
"""
import math
import random


MATRIX = 512


def sampling_failure_probability(available_fraction,
                                 samples):
    """Probability a light client misses unavailability."""
    return available_fraction ** samples


def samples_for_security(available_fraction,
                         target_failure=1e-9):
    samples = math.ceil(
        math.log(target_failure) /
        math.log(available_fraction))
    return samples


def custody_assignment(validators, rows=MATRIX,
                       cols=MATRIX):
    """Each validator custodies 8 random rows and
    columns; measure coverage of the matrix."""
    rng = random.Random(20261212)
    covered = set()
    for _ in range(validators):
        for _ in range(8):
            row = rng.randrange(rows)
            for col in range(cols):
                covered.add((row, col))
            col = rng.randrange(cols)
            for row2 in range(rows):
                covered.add((row2, col))
    return len(covered) / (rows * cols)


def das_demo() -> dict:
    # attacker withholds 50% of data: 30 samples miss
    # with probability 0.5^30
    failure_30 = sampling_failure_probability(0.5, 30)
    failure_75 = sampling_failure_probability(0.75, 30)
    samples_needed = samples_for_security(0.5)
    coverage = custody_assignment(10000)
    return {
        "matrix_size": f"{MATRIX}x{MATRIX}",
        "failure_prob_30_samples_half_withheld":
            failure_30,
        "failure_prob_30_samples_quarter_withheld":
            round(failure_75, 6),
        "samples_for_1e9_security": samples_needed,
        "custody_coverage_10000_validators":
            round(coverage, 4),
        "reconstruction_threshold": "50%",
    }
