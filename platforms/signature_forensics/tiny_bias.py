"""Tiny-bias HNP: the Breitner-Heninger regime (Round 25, F1).

Experiment 13 and the frontier module mapped the HNP attack
down to a 16-bit bias (nonces < 2^240, 17 signatures). This
module pushes the other way: the bias shrinks to 8, 4, 2 and
1 known bits per nonce (nonces < 2^248, 2^252, 2^254, 2^255)
and the signature count grows to compensate. Each signature
leaks only `bias_bits` of information about the key, so the
information floor is N >= ceil(256 / bias_bits) signatures -
32, 64, 128 and 256 respectively - and the lattice dimension
grows with it (N + 2).

Two walls meet here, and the module measures both:

- The information wall: below ceil(256 / bias_bits)
  signatures recovery is impossible in principle, for any
  algorithm; just above it the margin is thin and the
  lattice's approximation factor has to be earned.
- The arithmetic wall: the lab's exact LLL (Fraction
  Gram-Schmidt, even the incremental Round 14 version)
  costs minutes at dimension 35 and is unusable at
  dimension 100+. The first escape attempted here, a
  plain double-precision float LLL, is a measured dead
  end: on the (2^240, 17) control it returns a shortest
  vector of 2^688 where the exact LLL returns 2^496.
  The HNP basis is too skewed for doubles - its
  Gram-Schmidt norms span 2^480..2^1024, and the
  orthogonalization of the coefficient row cancels
  2^512-scale terms down to a 2^248 signal, far past a
  53-bit mantissa. The escape that works is a
  fixed-precision Decimal LLL (300 digits, stdlib only):
  same incremental bookkeeping as the exact version,
  but every Gram-Schmidt number is rounded to a bounded
  300 digits instead of growing without limit. It
  matches the exact LLL's shortest vectors bit-for-bit
  on the control and runs ~6x faster. Reduction quality
  is heuristic; correctness is not, because the final
  arbiter is still Experiment 13's verified extraction:
  a candidate key must re-derive every nonce.

All keys and signatures are the lab's own synthetic material.
Deterministic seeds make every probe reproducible; the sweep
runs each configuration in its own subprocess with a hard
timeout so no single configuration can hang the map.
"""
import hashlib
import json
import random
import subprocess
import sys
import time
from decimal import Decimal, localcontext, ROUND_HALF_UP
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from labcore import ROOT  # noqa: E402
from labcore.bench import timed  # noqa: E402
from labcore.crypto import N, ecdsa_sign  # noqa: E402

from platforms.signature_forensics.round_014.fastlattice import lll_fast  # noqa: E402

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _exp13  # noqa: E402

# (bias_bits, signature count) grid for the boundary map.
# The first count in each row is the information floor
# ceil(256 / bias_bits); the rest add margin.
BOUNDARY_GRID = (
    (8, (33, 36, 40, 48)),
    (4, (68, 76, 84)),
    (2, (136, 152)),
    (1, (272, 304)),
)

DEFAULT_PER_RUN_TIMEOUT = 300


def info_floor(bias_bits: int) -> int:
    """Minimum signatures for the leaked bits to cover 256."""
    return -(-256 // bias_bits)


def make_tiny_bias_signatures(priv: int, count: int, bias_bits: int,
                              seed: int = 0):
    """Deterministic synthetic signatures with a tiny nonce bias.

    Every nonce k satisfies 0 < k < 2^(256 - bias_bits): the top
    `bias_bits` of each nonce are zero. Message hashes come from
    a seeded stream so a probe is reproducible end to end.
    """
    bound = 1 << (256 - bias_bits)
    rng = random.Random(seed)
    sigs = []
    for i in range(count):
        z = rng.getrandbits(256) % N
        k = rng.randrange(1, bound)
        r, s = ecdsa_sign(priv, z, k)
        sigs.append((r, s, z))
    return sigs


def lll_float(basis, delta=0.99, max_iter=500000):
    """Floating-point LLL - MEASURED DEAD END, kept as a record.

    Gram-Schmidt in doubles on a scale-normalized copy of the
    basis, with all size reductions and swaps applied to the
    exact integer basis. On random small lattices this passes
    exact LLL verification, but on HNP lattices it fails
    catastrophically: on the (2^240, 17) control it returns a
    shortest vector of 2^688 where the exact LLL returns
    2^496, and it recovers nothing at 8-bit bias. Cause:
    the HNP basis is too skewed for a 53-bit mantissa - its
    Gram-Schmidt norms span 2^480..2^1024, and
    orthogonalizing the coefficient row cancels 2^512-scale
    terms down to a 2^248 signal, so the float Gram-Schmidt
    vectors for the small directions are pure rounding noise
    and the size-reduction coefficients that follow are
    garbage. The working escape is lll_decimal below.
    Returns (basis, converged).
    """
    b = [list(map(int, row)) for row in basis]
    n = len(b)
    dim = len(b[0])
    scale = 1 << max(abs(x).bit_length() for row in b for x in row)
    bf = [[x / scale for x in row] for row in b]

    def recompute():
        mu = [[0.0] * n for _ in range(n)]
        norms = [0.0] * n
        bstar = []
        for i in range(n):
            vi = list(bf[i])
            for j in range(i):
                mu[i][j] = sum(bf[i][t] * bstar[j][t]
                               for t in range(dim)) / norms[j]
                for t in range(dim):
                    vi[t] -= mu[i][j] * bstar[j][t]
            bstar.append(vi)
            norms[i] = sum(x * x for x in vi)
        return mu, norms

    mu, norms = recompute()
    swaps_since_recompute = 0

    def red(k, l):
        if abs(mu[k][l]) <= 0.5:
            return
        r = int(round(mu[k][l]))
        if r == 0:
            return
        for t in range(dim):
            b[k][t] -= r * b[l][t]
            bf[k][t] -= r * bf[l][t]
        for j in range(l):
            mu[k][j] -= r * mu[l][j]
        mu[k][l] -= r

    k = 1
    it = 0
    while k < n:
        it += 1
        if it > max_iter:
            return b, False
        red(k, k - 1)
        if norms[k] >= (delta - mu[k][k - 1] ** 2) * norms[k - 1]:
            for l in range(k - 2, -1, -1):
                red(k, l)
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            bf[k], bf[k - 1] = bf[k - 1], bf[k]
            swaps_since_recompute += 1
            if swaps_since_recompute >= 500:
                mu, norms = recompute()
                swaps_since_recompute = 0
            else:
                muu = mu[k][k - 1]
                bk, bkm1 = norms[k], norms[k - 1]
                new_km1 = bk + muu * muu * bkm1
                new_mu = muu * bkm1 / new_km1
                new_k = bkm1 * bk / new_km1
                for i in range(k + 1, n):
                    t = mu[i][k]
                    mu[i][k] = mu[i][k - 1] - muu * t
                    mu[i][k - 1] = t + new_mu * mu[i][k]
                for j in range(k - 1):
                    mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
                mu[k][k - 1] = new_mu
                norms[k - 1], norms[k] = new_km1, new_k
            k = max(k - 1, 1)
    return b, True


def lll_decimal(basis, delta="0.99", prec=300, max_iter=1000000):
    """Fixed-precision Decimal LLL (the working escape).

    The incremental bookkeeping of fastlattice.lll_fast, but
    every Gram-Schmidt number is a Decimal rounded to `prec`
    digits instead of an exact Fraction whose numerator and
    denominator grow without bound. The precision is chosen
    from the lattice's skew: the initial Gram-Schmidt norms
    span roughly 2^480..2^1024, and orthogonalizing the
    coefficient row cancels 2^512-scale terms down to a
    2^248 signal, so ~270 bits of headroom are consumed by
    cancellation alone; 300 digits (~1000 bits) leaves ample
    margin, and the basis entries themselves stay exact
    integers - only the reduction decisions are approximate.
    Returns (basis, converged).
    """
    with localcontext() as ctx:
        ctx.prec = prec
        D = Decimal
        delta = D(delta)
        half = D("0.5")
        b = [[D(x) for x in row] for row in basis]
        n = len(b)
        dim = len(b[0])
        mu = [[D(0)] * n for _ in range(n)]
        norms = [D(0)] * n

        def dot(u, v):
            return sum((x * y for x, y in zip(u, v)), D(0))

        bstar = []
        for i in range(n):
            bi = list(b[i])
            for j in range(i):
                mu[i][j] = dot(b[i], bstar[j]) / norms[j]
                for t in range(dim):
                    bi[t] -= mu[i][j] * bstar[j][t]
            bstar.append(bi)
            norms[i] = dot(bi, bi)

        def red(k, l):
            if abs(mu[k][l]) <= half:
                return
            r = int(mu[k][l].to_integral_value(rounding=ROUND_HALF_UP))
            if r == 0:
                return
            rd = D(r)
            for t in range(dim):
                b[k][t] -= rd * b[l][t]
            for j in range(l):
                mu[k][j] -= rd * mu[l][j]
            mu[k][l] -= rd

        def swap(k):
            b[k], b[k - 1] = b[k - 1], b[k]
            muu = mu[k][k - 1]
            bk, bkm1 = norms[k], norms[k - 1]
            new_km1 = bk + muu * muu * bkm1
            new_mu = muu * bkm1 / new_km1
            new_k = bkm1 * bk / new_km1
            for i in range(k + 1, n):
                t = mu[i][k]
                mu[i][k] = mu[i][k - 1] - muu * t
                mu[i][k - 1] = t + new_mu * mu[i][k]
            for j in range(k - 1):
                mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
            mu[k][k - 1] = new_mu
            norms[k - 1], norms[k] = new_km1, new_k

        k = 1
        it = 0
        while k < n:
            it += 1
            if it > max_iter:
                return [[int(x.to_integral_value()) for x in row]
                        for row in b], False
            red(k, k - 1)
            if norms[k] >= (delta - mu[k][k - 1] ** 2) * norms[k - 1]:
                for l in range(k - 2, -1, -1):
                    red(k, l)
                k += 1
            else:
                swap(k)
                k = max(k - 1, 1)
        return [[int(x.to_integral_value()) for x in row]
                for row in b], True


def verify_lll_reduced(basis, delta="0.99"):
    """Exact check that a basis is LLL-reduced (Fraction GS).

    Slow - only for small bases, as a test/validation tool
    for the approximate reducers. Returns (ok, reason).
    """
    from fractions import Fraction

    n = len(basis)
    dim = len(basis[0])
    d = Fraction(delta)
    mu = [[Fraction(0)] * n for _ in range(n)]
    norms = []
    bstar = []
    for i in range(n):
        v = [Fraction(x) for x in basis[i]]
        for j in range(i):
            mu[i][j] = sum(Fraction(basis[i][t]) * bstar[j][t]
                           for t in range(dim)) / norms[j]
            v = [v[t] - mu[i][j] * bstar[j][t] for t in range(dim)]
        bstar.append(v)
        norms.append(sum(x * x for x in v))
    for i in range(n):
        for j in range(i):
            if abs(mu[i][j]) > Fraction(1, 2):
                return False, f"size fail at ({i}, {j}): {mu[i][j]}"
    for k in range(1, n):
        if norms[k] < (d - mu[k][k - 1] ** 2) * norms[k - 1]:
            return False, f"Lovasz fail at {k}"
    return True, "ok"


def attempt(sigs, bound: int, method: str = "decimal"):
    """Reduce the HNP lattice and try the verified extraction.

    method 'decimal' uses lll_decimal (default); 'exact' uses
    the Round 14 incremental exact LLL; 'float' uses lll_float,
    the measured dead end (see its docstring). Returns
    (key_or_None, converged).
    """
    _exp13.B = bound
    basis = _exp13.build_lattice(sigs)
    if method == "exact":
        reduced = lll_fast(basis)
        converged = True
    elif method == "decimal":
        reduced, converged = lll_decimal(basis)
    elif method == "float":
        reduced, converged = lll_float(basis)
    else:
        raise ValueError(f"unknown method {method!r}")
    return _exp13.extract_key(reduced, sigs), converged


def probe_config(bias_bits: int, count: int, method: str = "decimal",
                 seed: int = 0, priv: int | None = None):
    """One boundary probe, in-process. Returns a result dict.

    The private key is derived from the seed when not given,
    so the whole probe is reproducible from (bias_bits, count,
    method, seed).
    """
    if priv is None:
        priv = int.from_bytes(
            hashlib.sha256(f"tiny-bias-{seed}".encode()).digest(),
            "big") % (N - 1) + 1
    bound = 1 << (256 - bias_bits)
    sigs = make_tiny_bias_signatures(priv, count, bias_bits, seed=seed)
    (key, converged), dt = timed(attempt, sigs, bound, method)
    return {
        "bias_bits": bias_bits,
        "signatures": count,
        "dimension": count + 2,
        "leaked_bits_total": count * bias_bits,
        "margin_bits": count * bias_bits - 256,
        "method": method,
        "seed": seed,
        "recovered": key == priv,
        "converged": converged,
        "seconds": round(dt, 1),
        "timed_out": False,
    }


def _probe_subprocess(bias_bits: int, count: int, method: str, seed: int,
                      timeout: int):
    """Run one probe in a subprocess with a hard timeout.

    The subprocess prints one JSON line; a timeout or crash
    becomes a timed_out / crashed row instead of hanging the
    map. stdout is capped so a pathological run cannot flood
    the parent.
    """
    cmd = [sys.executable, "-m", "platforms.signature_forensics.tiny_bias",
           "probe", str(bias_bits), str(count), method, str(seed)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              timeout=timeout, cwd=str(ROOT))
        line = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() \
            else ""
        row = json.loads(line)
        row["timed_out"] = False
        return row
    except subprocess.TimeoutExpired:
        return {
            "bias_bits": bias_bits, "signatures": count,
            "dimension": count + 2,
            "leaked_bits_total": count * bias_bits,
            "margin_bits": count * bias_bits - 256,
            "method": method, "seed": seed, "recovered": False,
            "converged": False, "seconds": timeout, "timed_out": True,
        }
    except Exception as exc:  # noqa: BLE001 - record, do not hang
        return {
            "bias_bits": bias_bits, "signatures": count,
            "dimension": count + 2,
            "leaked_bits_total": count * bias_bits,
            "margin_bits": count * bias_bits - 256,
            "method": method, "seed": seed, "recovered": False,
            "converged": False, "seconds": timeout, "timed_out": False,
            "crashed": repr(exc),
        }


def map_boundary(grid=BOUNDARY_GRID, methods=("decimal",), trials=1,
                 per_run_timeout=DEFAULT_PER_RUN_TIMEOUT):
    """Sweep the (bias_bits, signatures) grid, one subprocess
    per configuration. Returns a list of result dicts."""
    rows = []
    for bias_bits, counts in grid:
        for count in counts:
            for method in methods:
                for seed in range(trials):
                    rows.append(_probe_subprocess(
                        bias_bits, count, method, seed, per_run_timeout))
    return rows


def tiny_bias_demo():
    """Small deterministic demo for the test suite and run.py.

    8-bit bias, 44 signatures (352 leaked bits, 96 of margin),
    Decimal LLL, fixed seed: the smallest configuration on
    the measured boundary that recovers. Runs in ~40 s on
    the lab machine - slow for a unit test, but it is the
    boundary itself, so the suite measures it once rather
    than asserting a faster, easier case.
    """
    row = probe_config(8, 44, method="decimal", seed=0)
    return row


def _main(argv):
    if len(argv) >= 2 and argv[1] == "probe":
        _, _, bias_bits, count, method, seed = argv
        row = probe_config(int(bias_bits), int(count), method,
                           seed=int(seed))
        print(json.dumps(row))
        return 0
    if len(argv) >= 2 and argv[1] == "map":
        rows = map_boundary()
        for row in rows:
            print(f"  bias {row['bias_bits']}b x {row['signatures']} sigs "
                  f"(dim {row['dimension']}, {row['leaked_bits_total']} "
                  f"leaked bits) [{row['method']}]: "
                  f"{'RECOVERED' if row['recovered'] else 'failed'}"
                  f"{' (timeout)' if row['timed_out'] else ''} "
                  f"in {row['seconds']}s")
        return 0
    if len(argv) >= 2 and argv[1] == "demo":
        print(json.dumps(tiny_bias_demo(), indent=2))
        return 0
    print("usage: python -m platforms.signature_forensics.tiny_bias "
          "{probe <bias_bits> <count> <method> <seed> | map | demo}")
    return 2


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv))
