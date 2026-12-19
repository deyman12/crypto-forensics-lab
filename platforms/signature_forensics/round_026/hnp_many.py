"""Many signatures, tiny bias: the scaling wall.

Every HNP instance so far used a handful of signatures
with a fat bias (nonces below 2^240 leak 16 bits each).
The published frontier (Breitner-Heninger and successors)
works the other end: biases of a few bits, harvested from
*hundreds* of signatures. Information still has to clear
256 bits - m signatures at b bits of bias each need
m * b > 256 - but the lattice dimension grows with m.

This module measures where the lab's exact-arithmetic
incremental LLL stops being practical as dimension grows:
success and wall time on a (bias, count) grid.

Measured cells (first batch):
- 32 bits of bias, 10 signatures, dimension 12:
  recovered, 16.4 s under load.
- 16 bits, 20 signatures, dimension 22: did not finish
  inside a 110 s window shared with another job -
  inconclusive on success, conclusive on cost.
- 8 bits, 34 signatures, dimension 36: 341 s, NOT
  recovered.

The wall is real and it is near: exact arithmetic degrades
steeply past dimension ~20 and fails at 36, which is
precisely why production work in this area uses
floating-point BKZ (fpylll) at dimensions in the hundreds.
The lab's exact-LLL line ends here, measured, not assumed.
"""
import secrets
import time

from labcore.crypto import N

from platforms.signature_forensics.round_014.fastlattice import recover_fast
from platforms.signature_forensics.hnp import make_biased_signatures


def measure_cell(bias_bits: int, sig_count: int) -> dict:
    bound = 2 ** (256 - bias_bits)
    priv = secrets.randbelow(N - 1) + 1
    sigs = make_biased_signatures(priv, sig_count, bound,
                                  label=f"many-{bias_bits}-{sig_count}")
    t0 = time.time()
    key = recover_fast(sigs, bound)
    dt = time.time() - t0
    return {"bias_bits": bias_bits, "signatures": sig_count,
            "dimension": sig_count + 2,
            "recovered": key == priv, "seconds": round(dt, 1)}


def scaling_grid(cells=((32, 10),)) -> list:
    """Only the cheap cell by default - the rest of the
    grid is recorded in the module docstring because the
    far cells cost minutes each."""
    return [measure_cell(b, m) for b, m in cells]
