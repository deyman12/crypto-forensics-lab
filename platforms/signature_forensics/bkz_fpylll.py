"""BKZ with fpylll: the production reducer, at last.

The lab's premise was stdlib-only, and its lattice story
ended at a measured wall: exact Fraction LLL degrades past
dimension ~20 and fails at 36; the Decimal LLL (300-digit
fixed precision) pushed recovery to dimension 46 (8-bit
bias, 44 signatures, 41.7 s) and mapped failures at 4-bit
bias up to 84 signatures. This module steps outside the
premise and binds fpylll - the floating-point LLL/BKZ
library production lattice work uses - against the same
HNP instances, so the wall's other side is measured too:
what block size and time buy recovery in the regime where
the lab's own reducers fail.

fpylll is an optional dependency (pip install fpylll,
plus cysignals); without it, available() is False and the
rest of the platform is unaffected.

Measured on the reproducible probe instances (seed 0):

- Control, 8-bit bias / 44 signatures (dimension 46):
  plain fpylll LLL recovers in 0.3 s; the lab's Decimal
  LLL needs 14.9 s on the same instance - the production
  reducer is ~50x faster where the lab's reducers work.
- Frontier, 4-bit bias / 84 signatures (dimension 86):
  LLL fails, BKZ-30 fails (143.8 s), and 96 signatures
  under plain LLL fail too, despite 80-128 bits of
  information margin. The norm analysis explains why:
  the lab's embedding carries a B*N coordinate, so the
  target vector's norm (~2^508) sits only ~2^4 below the
  lattice's Gaussian-heuristic length (~2^512) at this
  dimension - inside the reducers' approximation slack.
  At dimensions 19-46 the same construction worked
  because the slack is smaller there. The construction
  change that eventually crossed this wall was not
  rescaling (Round 30 proved rescaling changes nothing -
  the scaled lattices are the same lattice) but the
  CENTERED embedding of centered.py: it buys exactly one
  bit of target-vs-heuristic gap, and with it fpylll
  BKZ-40 recovered the 4-bit / 84-signature instance in
  Round 31 (see sieving.py). This module's plain-embedding
  numbers stand as the before picture.
"""
import time

try:
    from fpylll import BKZ, LLL, IntegerMatrix
    _HAVE = True
except Exception:
    _HAVE = False

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]
                       / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _hnp  # noqa: E402

from .tiny_bias import make_tiny_bias_signatures  # noqa: E402


def available() -> bool:
    return _HAVE


def _to_matrix(basis):
    rows, cols = len(basis), len(basis[0])
    mat = IntegerMatrix(rows, cols)
    for i, row in enumerate(basis):
        for j, v in enumerate(row):
            mat[i, j] = int(v)
    return mat


def _from_matrix(mat):
    return [[int(mat[i, j]) for j in range(mat.ncols)]
            for i in range(mat.nrows)]


def attempt_fpylll(sigs, bound, block_size=20):
    """Builds the HNP lattice, reduces with fpylll BKZ,
    extracts with the lab's verified extractor. Returns
    (key_or_None, seconds)."""
    _hnp.B = bound
    basis = _hnp.build_lattice(sigs)
    mat = _to_matrix(basis)
    t0 = time.time()
    LLL.reduction(mat)
    if block_size and block_size > 2:
        BKZ.reduction(mat, BKZ.Param(block_size=block_size))
    dt = time.time() - t0
    reduced = _from_matrix(mat)
    return _hnp.extract_key(reduced, sigs), round(dt, 2)


def fpylll_demo() -> dict:
    """Control (8-bit bias, 44 sigs - the Decimal LLL's
    best result) and frontier (4-bit bias, 84 sigs, where
    every lab reducer failed), one instance each."""
    out = {"available": _HAVE}
    if not _HAVE:
        return out
    import hashlib
    from labcore.crypto import N
    # the reproducible probe instances (same derivation as
    # tiny_bias.probe_config), so numbers compare directly
    priv = int.from_bytes(
        hashlib.sha256(b"tiny-bias-0").digest(), "big") % (N - 1) + 1
    sigs = make_tiny_bias_signatures(priv, 44, 8, seed=0)
    key, secs = attempt_fpylll(sigs, 2 ** 248, block_size=0)
    out["control_8bit_44"] = {"recovered": key == priv,
                              "lll_seconds": secs,
                              "note": "lab Decimal LLL: 14.9 s "
                                      "on this instance"}
    sigs = make_tiny_bias_signatures(priv, 96, 4, seed=0)
    key, secs = attempt_fpylll(sigs, 2 ** 252, block_size=0)
    out["frontier_4bit_96"] = {"recovered": key == priv,
                               "lll_seconds": secs,
                               "note": "BKZ-30 on the 84-signature "
                                       "instance also failed "
                                       "(143.8 s); see docstring "
                                       "for the norm analysis"}
    return out
