"""PeerDAS: peer-to-peer data availability sampling.

PeerDAS lets every validator sample blob data from
peers instead of downloading full blobs. Each
validator custodies a few columns of the erasure-
coded matrix and gossips samples on request; a
validator that cannot fetch its samples refuses to
attest. Bandwidth per node stays near-constant as
blob count grows, because custody is proportional
to stake, not to total data.
"""
import random


def peerdas_demo() -> dict:
    rng = random.Random(20261213)
    matrix_cols = 512
    # custody: each validator holds 8 of 512 columns
    custody_cols = 8
    validators = 10_000
    # coverage: probability a given column is held by
    # at least one honest validator
    honest_validators = int(validators * 0.9)
    col_uncovered = (1 - custody_cols / matrix_cols) ** \
        honest_validators
    # sampling: 8 samples per validator per slot;
    # bandwidth per node per slot in KiB
    sample_size_kib = 0.5
    bandwidth_kib = 8 * sample_size_kib
    # reconstruction: 256 of 512 columns suffice
    # (2D erasure coding, 50% threshold)
    available_cols = sum(1 for _ in range(matrix_cols)
                         if rng.random() < 0.95)
    reconstructable = available_cols >= 256
    return {
        "matrix_columns": matrix_cols,
        "custody_columns_per_validator": custody_cols,
        "column_uncovered_probability": col_uncovered,
        "bandwidth_kib_per_node_per_slot": bandwidth_kib,
        "available_columns": available_cols,
        "reconstructable": reconstructable,
        "reconstruction_threshold_columns": 256,
    }
