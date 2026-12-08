"""Deterministic synthetic key/population generation.

Every population in the lab is generated from labeled seeds so a
run can be reproduced exactly and no real wallet is ever a
target.
"""
import hashlib

from .crypto import N, address_of


def key_from_label(label: str) -> int:
    digest = hashlib.sha256(label.encode()).digest()
    return int.from_bytes(digest, "big") % (N - 1) + 1


def strong_population(count: int, prefix: str = "pop") -> dict:
    """address -> 'strong' for `count` deterministic strong keys."""
    return {address_of(key_from_label(f"{prefix}-{i}")): "strong"
            for i in range(count)}
