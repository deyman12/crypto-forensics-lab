"""Attestation aggregation: compressing a million signatures.

Every slot, tens of thousands of validators attest.
BLS signature aggregation compresses any number of
signatures on the same message into one 96-byte
signature, and a bitfield records who participated.
Aggregators collect attestations into subnets and
merge them; the cost is coordination, not bytes.
This model measures the compression from raw
signatures to aggregated form across validator counts.
"""
import math

BLS_SIG_BYTES = 96
BITFIELD_BYTES_PER_VALIDATOR = 1 / 8


def attestation_aggregation_demo() -> dict:
    scenarios = []
    for validators in [10_000, 100_000, 1_000_000]:
        per_slot = validators // 32
        raw_bytes = per_slot * BLS_SIG_BYTES
        # aggregated: one signature + bitfield for the
        # whole validator set + committee overhead
        aggregated_bytes = BLS_SIG_BYTES + \
            int(validators * BITFIELD_BYTES_PER_VALIDATOR)
        scenarios.append({
            "validators": validators,
            "attestations_per_slot": per_slot,
            "raw_signatures_kb": round(raw_bytes / 1024, 1),
            "aggregated_kb": round(aggregated_bytes / 1024, 1),
            "compression_ratio": round(
                raw_bytes / aggregated_bytes, 1),
        })
    return {
        "scenarios": scenarios,
        "aggregation": "BLS, one signature per committee",
    }
