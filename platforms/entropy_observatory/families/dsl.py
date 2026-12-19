"""Generator families defined as data (a small DSL).

A family spec is a plain dict:

    {"name": "nursery-lcg", "kind": "lcg",
     "a": 1664525, "c": 1013904223, "seed_bits": 32,
     "window": [0, 100000]}

`compile_family` turns a spec into a parameter -> key function.
New weakness classes can be proposed, shared, and tested without
writing new code - the same reason real generator bugs recur:
the family is a pattern, not a program.
"""
import hashlib

from labcore.crypto import N

_KINDS = ("lcg", "counter", "affine-hash")


def _lcg_key(seed: int, a: int, c: int) -> int:
    state = seed & 0xFFFFFFFF
    out = bytearray()
    while len(out) < 32:
        state = (a * state + c) & 0xFFFFFFFF
        out += state.to_bytes(4, "big")
    return int.from_bytes(bytes(out[:32]), "big") % (N - 1) + 1


def compile_family(spec: dict):
    kind = spec["kind"]
    if kind == "lcg":
        a, c = spec["a"], spec["c"]
        return lambda seed: _lcg_key(seed, a, c)
    if kind == "counter":
        salt = spec.get("salt", "")
        return lambda i: int.from_bytes(
            hashlib.sha256(f"{salt}{i}".encode()).digest(), "big") % (N - 1) + 1
    if kind == "affine-hash":
        a, b = spec["a"], spec["b"]
        return lambda i: int.from_bytes(
            hashlib.sha256(str(a * i + b).encode()).digest(), "big") % (N - 1) + 1
    raise ValueError(f"unknown DSL kind {kind}")


def candidate_window(spec: dict):
    lo, hi = spec["window"]
    return iter(range(lo, hi))
