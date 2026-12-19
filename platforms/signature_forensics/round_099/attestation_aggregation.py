"""Attestation aggregation: many signatures, one check.

BLS aggregation compresses a committee's attestations
into one signature verified against summed public
keys. Aggregators gossip subnet aggregates upward in
a tree, so the proposer verifies a handful of
aggregates instead of thousands of signatures.
Modeled on the Round 68 exponent-pairing BLS.
"""
import time

from platforms.signature_forensics.round_068.bls_aggregation import (
    aggregate, bls_sign, bls_verify)
from platforms.signature_forensics.round_068.pairings import (
    ORDER, G2Point)


def aggregation_cost_demo() -> dict:
    secrets = [2000 + i for i in range(100)]
    message = b"attest-block-123"
    sigs = [bls_sign(s, message) for s in secrets]
    agg_pub = G2Point(sum(secrets) % ORDER)
    start = time.perf_counter()
    agg = aggregate(sigs)
    ok = bls_verify(agg_pub, message, agg)
    elapsed_ms = (time.perf_counter() - start) * 1000
    wrong = bls_verify(agg_pub, b"other-block", agg)
    return {
        "validators": 100,
        "aggregate_verifies": ok,
        "wrong_message_rejected": not wrong,
        "aggregate_one_point": True,
        "elapsed_ms": round(elapsed_ms, 2),
    }
