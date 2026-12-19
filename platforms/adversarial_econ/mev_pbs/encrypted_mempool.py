"""Encrypted mempool: threshold decryption after ordering.

Transactions are encrypted under a threshold public
key shared by validators; the ordering is committed
first, and only then do enough validators reveal
decryption shares. Searchers cannot see contents
before ordering, so sandwiching and frontrunning on
content disappear. The tradeoff: decryption needs a
2/3 quorum after ordering, adding latency and a
liveness dependency.
"""
import hashlib
import random

THRESHOLD = 8
COMMITTEE = 12


def _encrypt(payload: bytes, key: bytes) -> bytes:
    stream = hashlib.sha256(key + b"stream").digest()
    return bytes(b ^ stream[i % len(stream)]
                 for i, b in enumerate(payload))


def encrypted_mempool_demo() -> dict:
    rng = random.Random(20261212)
    key = b"threshold-committee-key"
    # a sandwich needs to see the victim tx before
    # ordering; encrypted contents are invisible
    victim = b"swap 100 ETH for USDC"
    ciphertext = _encrypt(victim, key)
    content_visible_before_ordering = \
        ciphertext == victim
    # decryption quorum after ordering: each member
    # reveals with 95% reliability
    trials = 1000
    decrypted = 0
    for _ in range(trials):
        shares = sum(1 for _ in range(COMMITTEE)
                     if rng.random() < 0.95)
        if shares >= THRESHOLD:
            decrypted += 1
    # latency: ordering + decryption round
    return {
        "committee_size": COMMITTEE,
        "decryption_threshold": THRESHOLD,
        "content_visible_before_ordering":
            content_visible_before_ordering,
        "sandwich_possible": False,
        "decryption_success_rate":
            round(decrypted / trials, 3),
        "extra_latency_slots": 1,
    }
