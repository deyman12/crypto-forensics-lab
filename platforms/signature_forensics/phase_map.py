"""The HNP phase map: bias x signature count, one picture.

Rounds 12-19 mapped the frontier one point at a time, and
the tiny-bias module mapped the small-bias edge. This
module draws the whole map with the fastest reducer the
lab has per region (exact incremental LLL for fat biases,
the Decimal LLL for the many-signature region): for each
bias, the smallest signature count at which recovery
succeeds, against the information floor of
ceil(256 / bias_bits). The gap between the floor and the
measured boundary is the lattice's price.
"""
import secrets
import time

from labcore.crypto import N

from .hnp import make_biased_signatures
from .tiny_bias import attempt as decimal_attempt
from .fastlattice import recover_fast


def min_signatures(bias_bits: int, counts, method="decimal") -> dict:
    bound = 2 ** (256 - bias_bits)
    priv = secrets.randbelow(N - 1) + 1
    for count in counts:
        sigs = make_biased_signatures(priv, count, bound,
                                      label=f"phase-{bias_bits}")
        t0 = time.time()
        if method == "decimal":
            key, _conv = decimal_attempt(sigs, bound, method="decimal")
        else:
            key = recover_fast(sigs, bound)
        dt = time.time() - t0
        if key == priv:
            return {"bias_bits": bias_bits, "min_signatures": count,
                    "floor": -(-256 // bias_bits),
                    "seconds": round(dt, 1), "method": method}
    return {"bias_bits": bias_bits, "min_signatures": None,
            "floor": -(-256 // bias_bits), "seconds": None,
            "method": method}


def phase_map() -> list:
    """The cheap, reliable region of the map, measured live.
    The expensive region (bias <= 8 bits) is recorded in
    tiny_bias_boundary.json."""
    rows = []
    rows.append(min_signatures(64, (5, 6, 8), method="exact"))
    rows.append(min_signatures(32, (9, 10, 12), method="exact"))
    rows.append(min_signatures(16, (17, 20, 24), method="decimal"))
    return rows
