"""Reproducible builds: the same source, the same binary, everywhere.

A reproducible build lets anyone verify that a
released binary was built from the published
source: build the same source twice, on different
machines, and the hashes must match. If they do
not, something in the build - a timestamp, a
random seed, a compromised builder - changed the
output, and the release cannot be trusted until
the difference is explained.
"""
import hashlib
import random


def _build(source: bytes, builder_id: str,
           deterministic: bool) -> str:
    material = source
    if not deterministic:
        # nondeterministic builds embed timestamps
        material += f"built-by-{builder_id}".encode()
        material += str(random.random()).encode()
    return hashlib.sha256(material).hexdigest()


def reproducible_builds_demo() -> dict:
    source = b"wallet-source-v1.0.0"
    # deterministic builds: three builders, one hash
    hashes = [_build(source, f"builder-{i}", True)
              for i in range(3)]
    reproducible = len(set(hashes)) == 1
    # nondeterministic builds: hashes diverge
    random.seed(20261213)
    loose = [_build(source, f"builder-{i}", False)
             for i in range(3)]
    loose_reproducible = len(set(loose)) == 1
    return {
        "builders": 3,
        "deterministic_hashes_match": reproducible,
        "deterministic_hash": hashes[0][:16],
        "nondeterministic_hashes_match": loose_reproducible,
        "release_verifiable": reproducible,
    }
