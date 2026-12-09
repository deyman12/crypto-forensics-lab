"""Mutation, third family: counter-hash salts.

The counter family derives key = SHA256(str(i)) or, in its
salted variant, SHA256(salt || str(i)) / SHA256(str(i) ||
salt) depending on the implementation. A salted victim is
invisible to every unsalted plan. This module mutates the
salt through a small dictionary of plausible salts — the
kind of strings that appear in real toy generators — in
both concatenation orders.
"""
import hashlib

from labcore.crypto import N
from labcore.fastpub import pub_of_fast as pub_of

SALTS = ["", "seed", "key", "btc", "wallet", "x1", "satoshi",
         "crypto", "entropy", "dev", "test", "v1"]


def _salted_key(salt: str, i: int, order: int) -> int:
    if order == 0:
        raw = f"{salt}{i}".encode()
    else:
        raw = f"{i}{salt}".encode()
    return int.from_bytes(hashlib.sha256(raw).digest(), "big") % (N - 1) + 1


def discover_mutated_counter(victim_pubs, window=(0, 5000)) -> dict:
    total = 0
    for order in (0, 1):
        for salt in SALTS:
            if order == 1 and salt == "":
                continue  # identical to order 0 unsalted
            for i in range(window[0], window[1]):
                total += 1
                if pub_of(_salted_key(salt, i, order)) in victim_pubs:
                    return {"family": f"counter-salt-{salt or 'none'}",
                            "order": order, "parameter": i,
                            "total_candidates": total}
    return {"family": None, "order": None, "parameter": None,
            "total_candidates": total}
