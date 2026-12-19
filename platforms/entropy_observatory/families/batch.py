"""Batch census with Montgomery batch inversion.

Discovery search exits early on a match, so it converts keys
one at a time. A census - deriving the public keys of an entire
candidate space or population - converts all of them, and
batch inversion (one inversion for the whole batch, in
labcore.fastpub) is the textbook tool. This module measures
the difference on a fixed candidate block - and the measured
answer is that it does not help here (speedup ~1.0x): after
the Jacobian change, the scalar multiplication itself, not
the final inversion, dominates the cost in pure Python.
Batch inversion pays where inversions are the bottleneck
(affine arithmetic, some hardware paths); knowing where a
technique does *not* pay is part of the map.
"""
from labcore.bench import timed
from labcore.fastpub import pub_of_fast, pubs_of_fast

from platforms.entropy_observatory.families.families import generate


def batch_census(family: str = "lcg32", count: int = 300) -> dict:
    keys = [generate(family, i) for i in range(count)]
    sequential, dt_seq = timed(lambda: [pub_of_fast(k) for k in keys])
    batch, dt_batch = timed(lambda: pubs_of_fast(keys))
    return {
        "family": family,
        "count": count,
        "identical": sequential == batch,
        "sequential_seconds": round(dt_seq, 2),
        "batch_seconds": round(dt_batch, 2),
        "speedup": round(dt_seq / dt_batch, 2) if dt_batch else None,
    }
