"""The centered embedding: one free bit of gap.

Round 29's norm analysis showed the 4-bit frontier is a
geometry problem: at dimension ~98 the HNP target vector
sits only ~2^1.6 below the lattice's Gaussian heuristic,
inside every available reducer's approximation slack.
Rescaling the embedding cannot change that ratio (the
scaled lattices are the same lattice). But one real bit
was being given away for free: the nonces are uniform on
[0, B), so the target's first coordinates have RMS
B/sqrt(3) around a mean of B/2. Centering - building the
lattice for k'_i = k_i - B/2, uniform on [-B/2, B/2) -
cuts their RMS to B/sqrt(12): exactly one bit of extra
gap, at every dimension, for the price of shifting u_i
by B/2 in the last basis row and un-shifting at
extraction. This module implements the centered
construction and measures it against the uncentered one
on identical instances, with the lab's own reducers and
(with bkz_fpylll) the production one.

Measured (reproducible instances, seed 0):

- Control, 8-bit bias / 44 signatures: the centered
  lattice recovers under the lab's own Decimal LLL -
  centering breaks nothing.
- Frontier, 4-bit bias / 84 signatures, centered, with
  fpylll BKZ-30: NOT recovered (83.6 s, uncontended).
  Centering moves the target-vs-heuristic gap from
  ~2^1.6 to ~2^2.6 at this size - real, and not enough:
  BKZ-30's approximation slack at dimension 86 is
  larger still.
- Frontier, 4-bit bias / 110 signatures, centered,
  BKZ-30: exceeded a ~14-minute CPU time box without
  finishing - inconclusive on recovery, conclusive on
  cost: dimension-112 BKZ-30 on this hardware class is
  not an interactive operation.

The remaining levers are block size (beta >= 40) and
sieving-class reduction (the G6K route), both recorded
as the next step. The 4-bit wall is now triangulated
from three sides: the lab's reducers (dimension ~46),
the production reducer on the plain embedding
(dimension ~98, Round 29), and the production reducer
on the centered embedding (dimension 86, this round).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from labcore.crypto import N  # noqa: E402


def build_centered_lattice(sigs, bound: int):
    """Same shape as Experiment 13's build_lattice, with
    u shifted by -bound/2 so the target encodes the
    centered nonces k'_i = k_i - bound/2."""
    m = len(sigs)
    half = bound // 2
    t = [r * pow(s, -1, N) % N for r, s, _ in sigs]
    u = [(z * pow(s, -1, N) - half) % N for _, s, z in sigs]
    dim = m + 2
    basis = []
    for i in range(m):
        row = [0] * dim
        row[i] = N * N
        basis.append(row)
    basis.append([N * t[i] for i in range(m)] + [bound, 0])
    basis.append([N * u[i] for i in range(m)] + [0, bound * N])
    return basis


def extract_centered(reduced, sigs, bound: int):
    """A reduced row whose first m coordinates are N times
    values in [-bound/2, bound/2) encodes centered nonces;
    un-shift, derive d from the first coordinate, and
    verify against every signature (self-certifying, like
    Experiment 13's extractor)."""
    m = len(sigs)
    half = bound // 2
    t = [r * pow(s, -1, N) % N for r, s, _ in sigs]
    u = [z * pow(s, -1, N) % N for _, s, z in sigs]
    for row in reduced:
        if any(row[j] % N != 0 for j in range(m)):
            continue
        ks = [row[j] // N for j in range(m)]
        if any(abs(k) > half for k in ks):
            continue
        k0 = ks[0] + half
        d = ((k0 - u[0]) * pow(t[0], -1, N)) % N
        if all((t[j] * d + u[j]) % N == ks[j] + half
               and (t[j] * d + u[j]) % N < bound
               for j in range(m)):
            return d
    return None


def attempt_centered(sigs, bound: int, method: str = "decimal"):
    """Centered lattice + a lab reducer + centered
    extraction. Returns (key_or_None, converged)."""
    from platforms.signature_forensics.tiny_bias import lll_decimal, lll_float
    from platforms.signature_forensics.round_014.fastlattice import lll_fast
    basis = build_centered_lattice(sigs, bound)
    if method == "exact":
        reduced, converged = lll_fast(basis), True
    elif method == "decimal":
        reduced, converged = lll_decimal(basis)
    elif method == "float":
        reduced, converged = lll_float(basis)
    else:
        raise ValueError(f"unknown method {method!r}")
    return extract_centered(reduced, sigs, bound), converged


def centered_demo() -> dict:
    """The reproducible 8-bit/44 control through the
    centered construction with the lab's Decimal LLL -
    sanity that centering breaks nothing where the
    uncentered construction already worked."""
    import hashlib
    from platforms.signature_forensics.tiny_bias import make_tiny_bias_signatures
    priv = int.from_bytes(
        hashlib.sha256(b"tiny-bias-0").digest(), "big") % (N - 1) + 1
    sigs = make_tiny_bias_signatures(priv, 44, 8, seed=0)
    key, converged = attempt_centered(sigs, 2 ** 248, "decimal")
    return {"control_8bit_44_centered_decimal":
            {"recovered": key == priv, "converged": converged}}
