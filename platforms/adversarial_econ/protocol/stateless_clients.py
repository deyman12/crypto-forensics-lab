"""Stateless clients: witness sizes and verification cost.

A stateless client verifies blocks using witnesses -
proofs of the state a block touches - instead of
holding the full state. Witness size grows with the
number of accounts and storage slots accessed; Verkle
trees shrink witnesses by replacing per-level hashes
with one polynomial opening proof. This model compares
witness sizes for typical blocks under Merkle-Patricia
and Verkle state.
"""
import math

# bytes: 32-byte hash per level, ~10 levels for MPT
MPT_HASH_BYTES = 32
MPT_DEPTH = 10
VERKLE_PROOF_BYTES = 200  # one opening proof, ~constant


def mpt_witness_bytes(accounts, slots_per_account):
    # per account: path proof + account data + slots
    per_account = MPT_DEPTH * MPT_HASH_BYTES + 100
    per_slot = MPT_DEPTH * MPT_HASH_BYTES + 64
    return accounts * per_account + \
        accounts * slots_per_account * per_slot


def verkle_witness_bytes(accounts, slots_per_account):
    # one multiproof covers all accessed keys; per-key
    # data only, proof cost ~constant
    per_account = 100
    per_slot = 64
    return VERKLE_PROOF_BYTES + accounts * per_account + \
        accounts * slots_per_account * per_slot


def stateless_clients_demo() -> dict:
    scenarios = [(10, 2), (100, 3), (500, 5)]
    comparison = []
    for accounts, slots in scenarios:
        mpt = mpt_witness_bytes(accounts, slots)
        verkle = verkle_witness_bytes(accounts, slots)
        comparison.append({
            "accounts": accounts,
            "slots_per_account": slots,
            "mpt_witness_kb": round(mpt / 1024, 1),
            "verkle_witness_kb": round(verkle / 1024, 1),
            "shrink_factor": round(mpt / verkle, 1),
        })
    return {
        "scenarios": comparison,
        "verkle_proof_bytes": VERKLE_PROOF_BYTES,
        "stateless_block_verification": "witness only, "
        "no local state",
    }
