"""Biometric signing: the enclave gates the key on a biometric.

The private key lives in the secure enclave and is
usable only after a biometric (face/fingerprint)
unlocks it. Policy decides when the biometric is
required: every transaction, or once per session
with a spend cap. A biometric is not a secret - it
is a gate; the security rests on the enclave, and
the fallback is the device PIN, not a seed phrase.
"""
import random


def biometric_signing_demo() -> dict:
    rng = random.Random(20261213)
    # policy A: biometric per transaction (100 txs)
    # policy B: biometric per session, cap $100
    txs = 100
    # biometric false-reject rate ~2%, false-accept ~0.001%
    per_tx_prompts = txs
    per_tx_rejects = sum(1 for _ in range(txs)
                         if rng.random() < 0.02)
    # session policy: 1 prompt per 10 txs, cap enforced
    session_prompts = txs // 10
    capped = 0
    spent = 0.0
    for i in range(txs):
        if i % 10 == 0:
            spent = 0.0  # new session, cap resets
        amount = rng.uniform(1, 20)
        if spent + amount > 100:
            capped += 1
        else:
            spent += amount
    return {
        "transactions": txs,
        "per_tx_biometric_prompts": per_tx_prompts,
        "per_tx_false_rejects": per_tx_rejects,
        "session_biometric_prompts": session_prompts,
        "session_cap_usd": 100,
        "transactions_blocked_by_cap": capped,
        "biometric_is_a_secret": False,
        "key_storage": "secure enclave",
    }
