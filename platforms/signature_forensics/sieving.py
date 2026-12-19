"""Sieving-class reduction with G6K: faster, and a new wall.

Round 30 triangulated the 4-bit-bias wall from three
sides and recorded two levers left: BKZ block size >= 40
and sieving-class reduction. This module pulls the
second lever. G6K (the GaussSieve kernel library used by
production lattice cryptanalysis) replaces BKZ's
enumeration oracle with a sieve inside pump-and-jump
tours. It is an optional dependency with a heavy build
(see below); without it, available() is False and the
rest of the platform is unaffected.

Measured on the reproducible probe instances (seed 0,
centered embedding from round 30):

- Dimension 72 (70 signatures, 4-bit bias): G6K tours at
  block sizes 20/30/40/50 finish in 13.6 s total
  (LLL 1.7 s + tours 1.1/2.2/2.9/5.7 s) - about 15x
  faster than fpylll BKZ-40 on the same instance
  (209.1 s). Neither recovers the key: at this dimension
  the binding constraint is basis quality against the
  target's gap, not reducer speed.
- Dimension 86 (84 signatures, 4-bit bias): G6K does
  not finish at all. Three configurations - LLL-only
  pre-reduction, fpylll BKZ-20 pre-reduction, fpylll
  BKZ-30 pre-reduction - all die with fpylll's
  ReductionError "infinite number in GSO" inside G6K's
  internal LLL during vector insertion. Stronger
  pre-reduction only delays the crash by one tour stage
  (crash in the first tour, then at block 40, then at
  block 50): the failure tracks the lattice's
  conditioning as tours deepen, not the starting basis.
  This is a numerical wall in G6K 0.1.2's
  double-precision GSO on this embedding, not a time
  budget problem - the tours that complete take seconds.

The round's other lever - block size - is the one that
lands. fpylll BKZ-40 on the centered dimension-86
instance (84 signatures, 4-bit bias, seed 0) RECOVERS
the key: LLL 4.3 s + BKZ-40 4,930.2 s, 4,934.5 s total
(wall time on a shared machine; concurrent probes ran
during part of the run, so treat the figure as an upper
bound). Every previous reducer failed this instance:
the lab's exact and Decimal LLL, fpylll BKZ-30 on both
the plain (143.8 s) and centered (83.6 s) embeddings,
and G6K above. The centered embedding's extra bit of
gap plus beta=40's tighter reduction is the first
combination that crosses - the 4-bit wall, triangulated
in round 30, is now measured from the far side.

Install notes (measured the hard way): the PyPI sdist
builds a C++ kernel; on a bare Debian/Ubuntu Python it
needs system packages automake + libfplll-dev, a
setuptools<81 pin (G6K imports pkg_resources), and the
undeclared runtime dependencies scipy and six. The
venv used for these measurements: fpylll 0.6.4,
g6k 0.1.2, Python 3.12.
"""
import time

try:
    from fpylll import BKZ as _FBKZ, LLL as _FLLL, IntegerMatrix
    from g6k import Siever, SieverParams
    from g6k.algorithms.bkz import pump_n_jump_bkz_tour
    from g6k.utils.stats import dummy_tracer
    _HAVE = True
except Exception:
    _HAVE = False

from platforms.signature_forensics.round_030.centered import build_centered_lattice, extract_centered
from .tiny_bias import make_tiny_bias_signatures


def available() -> bool:
    return _HAVE


def _to_matrix(basis):
    mat = IntegerMatrix(len(basis), len(basis[0]))
    for i, row in enumerate(basis):
        for j, v in enumerate(row):
            mat[i, j] = int(v)
    return mat


def _from_matrix(mat):
    return [[int(mat[i, j]) for j in range(mat.ncols)]
            for i in range(mat.nrows)]


def attempt_g6k(sigs, bound, max_block=50, pre_bkz=0):
    """Centered lattice, optional fpylll pre-reduction,
    then G6K pump-and-jump tours at block sizes stepping
    by 10, extracting after each stage. Returns a dict:
    {stages: [{block, seconds, recovered}], crashed_at:
    block size or None, key: recovered key or None}."""
    out = {"stages": [], "crashed_at": None, "key": None}
    if not _HAVE:
        return out
    mat = _to_matrix(build_centered_lattice(sigs, bound))
    t0 = time.time()
    _FLLL.reduction(mat)
    if pre_bkz and pre_bkz > 2:
        _FBKZ.reduction(mat, _FBKZ.Param(block_size=pre_bkz))
    out["pre_seconds"] = round(time.time() - t0, 2)
    sv = Siever(mat, SieverParams(threads=1))
    stage = 20
    while stage <= max_block:
        t1 = time.time()
        try:
            pump_n_jump_bkz_tour(sv, dummy_tracer, stage)
        except Exception:
            out["crashed_at"] = stage
            out["stages"].append(
                {"block": stage,
                 "seconds": round(time.time() - t1, 2),
                 "recovered": False, "crashed": True})
            return out
        key = extract_centered(_from_matrix(mat), sigs, bound)
        out["stages"].append(
            {"block": stage,
             "seconds": round(time.time() - t1, 2),
             "recovered": key is not None})
        if key is not None:
            out["key"] = key
            return out
        stage += 10
    return out


def g6k_demo() -> dict:
    """The dimension-72 instance (70 signatures, 4-bit
    bias) where BKZ-40 needed 209.1 s: G6K's full tour
    ladder, fast - and still short of recovery."""
    out = {"available": _HAVE}
    if not _HAVE:
        return out
    import hashlib
    from labcore.crypto import N
    priv = int.from_bytes(
        hashlib.sha256(b"tiny-bias-0").digest(), "big") % (N - 1) + 1
    sigs = make_tiny_bias_signatures(priv, 70, 4, seed=0)
    res = attempt_g6k(sigs, 2 ** 252, max_block=50)
    total = res.get("pre_seconds", 0) + sum(
        s["seconds"] for s in res["stages"])
    out["dim72_4bit_70"] = {
        "recovered": res["key"] == priv,
        "total_seconds": round(total, 2),
        "stages": res["stages"],
        "note": "fpylll BKZ-40 on this instance: 209.1 s, "
                "also not recovered; G6K at dimension 86 "
                "crashes numerically - see module docstring"}
    return out
