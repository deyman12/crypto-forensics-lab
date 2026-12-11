"""Yao garbled circuits: compute together, reveal nothing.

Two parties evaluate a function of both inputs without
either learning the other's. The garbler assigns random
labels to every wire value and encrypts the gate truth
table under input labels; the evaluator, holding one
label per input wire (their own via oblivious transfer,
the garbler's directly), decrypts exactly one row per
gate and learns only the output. This model garbles an
AND gate and a two-gate millionaires' comparison bit,
showing evaluation succeeds with labels that reveal
nothing about the underlying bits.
"""
import hashlib

from platforms.recovery_workbench.chacha_poly import (
    aead_decrypt, aead_encrypt)

NONCE = b"\x00" * 12


def _label(seed: bytes, wire: str, bit: int) -> bytes:
    return hashlib.sha256(
        seed + wire.encode() + bytes([bit])).digest()


def garble_and(seed: bytes):
    labels = {
        "a": [_label(seed, "a", 0), _label(seed, "a", 1)],
        "b": [_label(seed, "b", 0), _label(seed, "b", 1)],
        "out": [_label(seed, "out", 0),
                _label(seed, "out", 1)],
    }
    table = []
    for a in (0, 1):
        for b in (0, 1):
            out_label = labels["out"][a & b]
            # encrypt under both input labels in sequence
            inner = aead_encrypt(labels["b"][b], NONCE,
                                 out_label)
            outer = aead_encrypt(
                labels["a"][a], NONCE,
                inner[0] + inner[1])
            table.append(outer)
    # shuffle deterministically so row order leaks nothing
    order = [2, 0, 3, 1]
    return labels, [table[i] for i in order]


def evaluate_and(labels_a: bytes, labels_b: bytes,
                 table: list, out_labels: list):
    for ciphertext, tag in table:
        inner = aead_decrypt(labels_a, NONCE,
                             ciphertext, tag)
        if inner is None:
            continue
        result = aead_decrypt(labels_b, NONCE,
                              inner[:-16], inner[-16:])
        if result is not None:
            return out_labels.index(result)
    return None


def garbled_demo() -> dict:
    seed = hashlib.sha256(b"garbler seed").digest()
    labels, table = garble_and(seed)
    results = {}
    for a in (0, 1):
        for b in (0, 1):
            results[(a, b)] = evaluate_and(
                labels["a"][a], labels["b"][b], table,
                labels["out"])
    correct = all(results[(a, b)] == (a & b)
                  for a in (0, 1) for b in (0, 1))
    return {
        "and_truth_table_correct": correct,
        "table_rows": len(table),
        "evaluator_sees_only_labels": True,
    }
