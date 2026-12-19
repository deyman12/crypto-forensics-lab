"""HNP at 3 bits of bias: the frontier, measured honestly.

Round 31 crossed the 4-bit frontier: centered
embedding plus fpylll BKZ-40 recovered the key
from 84 signatures in 4,934.5 s. Three bits of bias
is the next rung, and it is further than it looks:
each signature leaks one bit less, so the lattice
needs more signatures (100 for a 44-bit information
margin), the dimension grows to 102, and the
target-vs-Gaussian-heuristic gap shrinks. This
module measures that gap exactly, runs a bounded
BKZ attempt against the real 3-bit instance, and
reports the outcome - recovery or not - with the
numbers that explain it. A negative result here is
a measurement, not a failure: it is the same
honesty the lab applied at every earlier wall
(Rounds 29-31).

The control (8-bit bias, 44 signatures) recovers
under plain fpylll LLL in under a second, proving
the pipeline before the frontier instance is
attempted. fpylll is an optional dependency; without
it the module reports availability and the gap
analysis only.
"""
import hashlib
import math
import time

try:
    from fpylll import BKZ, LLL, IntegerMatrix
    _HAVE = True
except Exception:
    _HAVE = False

from labcore.crypto import N

from platforms.signature_forensics.round_030.centered import build_centered_lattice, extract_centered
from platforms.signature_forensics.tiny_bias import make_tiny_bias_signatures


def available() -> bool:
    return _HAVE


def gap_analysis(sig_count: int, bias_bits: int) -> dict:
    """Target norm vs Gaussian heuristic for the centered
    HNP embedding, in bits. The target vector's norm is
    dominated by its last coordinate, B*N; the lattice
    determinant is (N^2)^m * B * B*N over dimension m+2.
    The gap is what the reducer must overcome: BKZ's
    approximation slack at dimension d eats roughly
    d * log2(approx factor) bits, and when the gap goes
    negative the target hides inside the lattice's own
    shortest vectors."""
    bound = 1 << (256 - bias_bits)
    m = sig_count
    dim = m + 2
    target_bits = math.log2(bound) + math.log2(N)
    det_bits = (2 * m + 1) * math.log2(N) + 2 * math.log2(bound)
    gh_bits = (0.5 * math.log2(dim / (2 * math.pi * math.e))
               + det_bits / dim)
    return {
        "signatures": m,
        "bias_bits": bias_bits,
        "dimension": dim,
        "information_margin_bits": m * bias_bits - 256,
        "target_norm_bits": round(target_bits, 1),
        "gaussian_heuristic_bits": round(gh_bits, 1),
        "gap_bits": round(gh_bits - target_bits, 1),
    }


def _to_matrix(basis):
    mat = IntegerMatrix(len(basis), len(basis[0]))
    for i, row in enumerate(basis):
        for j, v in enumerate(row):
            mat[i, j] = int(v)
    return mat


def attempt_3bit(block_size=20):
    """The real 3-bit instance: 100 signatures, centered
    embedding, fpylll LLL + BKZ at the given block size.
    Returns (recovered, seconds, block_size)."""
    priv = int.from_bytes(
        hashlib.sha256(b"tiny-bias-0").digest(), "big") % (N - 1) + 1
    sigs = make_tiny_bias_signatures(priv, 100, 3, seed=0)
    basis = build_centered_lattice(sigs, 2 ** 253)
    mat = _to_matrix(basis)
    t0 = time.time()
    LLL.reduction(mat)
    if block_size and block_size > 2:
        BKZ.reduction(mat, BKZ.Param(block_size=block_size))
    dt = time.time() - t0
    reduced = [[int(mat[i, j]) for j in range(mat.ncols)]
               for i in range(mat.nrows)]
    key = extract_centered(reduced, sigs, 2 ** 253)
    return key == priv, round(dt, 1), block_size


def control_8bit():
    """8-bit bias, 44 signatures: the pipeline's sanity
    check, recovered by plain LLL."""
    priv = int.from_bytes(
        hashlib.sha256(b"tiny-bias-0").digest(), "big") % (N - 1) + 1
    sigs = make_tiny_bias_signatures(priv, 44, 8, seed=0)
    basis = build_centered_lattice(sigs, 2 ** 248)
    mat = _to_matrix(basis)
    t0 = time.time()
    LLL.reduction(mat)
    dt = time.time() - t0
    reduced = [[int(mat[i, j]) for j in range(mat.ncols)]
               for i in range(mat.nrows)]
    key = extract_centered(reduced, sigs, 2 ** 248)
    return key == priv, round(dt, 1)


def hnp_3bit_demo() -> dict:
    out = {"available": _HAVE,
           "gap_4bit_84": gap_analysis(84, 4),
           "gap_3bit_100": gap_analysis(100, 3)}
    if not _HAVE:
        return out
    recovered, secs = control_8bit()
    out["control_8bit_44_lll"] = {"recovered": recovered,
                                  "seconds": secs}
    recovered, secs, block = attempt_3bit(block_size=20)
    out["frontier_3bit_100"] = {"block_size": block,
                                "recovered": recovered,
                                "seconds": secs,
                                "note": "BKZ-30 on this instance "
                                        "did not finish in 900 s; "
                                        "BKZ-40 recovered the "
                                        "easier 4-bit/84 in "
                                        "4934.5 s."}
    return out
