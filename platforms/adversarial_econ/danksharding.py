"""Danksharding: blob gas market and throughput.

EIP-4844 introduced blobs (128 KiB each) with a
separate blob gas market: target 3 blobs per block,
maximum 6, base fee adjusting like EIP-1559. Full
danksharding targets 64 blobs per block with DAS.
This model simulates the blob base fee dynamics and
the throughput ladder from proto-danksharding to full
danksharding.
"""
import math

BLOB_SIZE_KIB = 128
BLOB_GAS = 131072
TARGET_BLOBS = 3
MAX_BLOBS = 6
FULL_DANKSHARDING_BLOBS = 64


def blob_base_fee(blocks, initial_fee=1):
    """EIP-4844 blob base fee over a sequence of
    per-block blob counts."""
    fee = initial_fee
    fees = []
    for count in blocks:
        excess = count - TARGET_BLOBS
        fee = fee * math.exp(excess * 0.125)
        fees.append(fee)
    return fees


def danksharding_demo() -> dict:
    # sustained demand above target drives fee up
    heavy = blob_base_fee([6] * 20)
    light = blob_base_fee([0] * 20)
    proto_throughput = MAX_BLOBS * BLOB_SIZE_KIB * 1024 / \
        12  # bytes per second
    full_throughput = FULL_DANKSHARDING_BLOBS * \
        BLOB_SIZE_KIB * 1024 / 12
    return {
        "blob_size_kib": BLOB_SIZE_KIB,
        "target_blobs_per_block": TARGET_BLOBS,
        "max_blobs_proto_danksharding": MAX_BLOBS,
        "full_danksharding_blobs": FULL_DANKSHARDING_BLOBS,
        "blob_fee_after_20_full_blocks":
            round(heavy[-1], 1),
        "blob_fee_after_20_empty_blocks":
            round(light[-1], 6),
        "proto_danksharding_bytes_per_second":
            int(proto_throughput),
        "full_danksharding_mb_per_second":
            round(full_throughput / 1_000_000, 2),
        "throughput_uplift": FULL_DANKSHARDING_BLOBS //
            MAX_BLOBS,
    }
