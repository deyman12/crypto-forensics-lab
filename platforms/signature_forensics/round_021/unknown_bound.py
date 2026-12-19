"""HNP recovery when the nonce bound is NOT known.

Every earlier module takes the bias bound as given. A real
auditor is not told it. This module climbs a ladder of
candidate bounds in 16-bit steps (2^96 … 2^240) and tries
the fast recovery at each, cheapest first; the first bound
that produces a *verified* key wins, and the module reports
the bound it settled on.

Measured behaviour, both directions instructive: rungs
*below* the true bound always fail (the lattice assumption
is simply false there), and recovery settles on the first
rung *above* the truth, at 9 signatures with a true bound
of 2^200, the ladder settles at 2^208 in ~15 s. A coarser
32-bit ladder failed outright on the same instances: the
overshoot rung (2^224) weakened the geometry past what 7
signatures could carry. Bound granularity and signature
count trade against each other, which is why production
pipelines estimate the bound from signature statistics
before reducing.
"""
from labcore.crypto import address_of

from platforms.signature_forensics.round_014.fastlattice import recover_fast

LADDER = tuple(range(96, 241, 16))


def recover_unknown_bound(sigs, expected_address=None, ladder=LADDER):
    """Returns (key, bound_bits_tried) or (None, None). When
    expected_address is given, a recovery counts only if it
    verifies against it (the detector's calibration rule)."""
    for bits in ladder:
        try:
            key = recover_fast(sigs, 2 ** bits)
        except Exception:
            key = None
        if key is None:
            continue
        if expected_address is not None and \
                address_of(key) != expected_address:
            continue
        return key, bits
    return None, None
