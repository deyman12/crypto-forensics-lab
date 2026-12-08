"""Partial-nonce-leakage variant of the HNP stage.

The small-nonce model (Experiment 13) is one shape of bias. The
shape behind several real incidents is different: the nonce is
full-size, but some of its most significant bits leak (through
timing, a faulty RNG, or a side channel). Write each nonce as

    k_i = a_i + x_i,   a_i known,  0 <= x_i < B.

Substituting into s_i k_i = z_i + r_i d (mod N) gives

    x_i = t_i d + u_i' (mod N),
    t_i = r_i / s_i,  u_i' = (z_i - s_i a_i) / s_i,

which is exactly the HNP form Experiment 13 already solves,
with a shifted u. The lattice does not care where the bias came
from; only the size of the unknown part matters.
"""
import hashlib
import secrets
import sys

from labcore import ROOT
from labcore.crypto import N, ecdsa_sign

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _hnp  # noqa: E402


def make_leaked_signatures(priv: int, count: int, unknown_bits: int,
                           label="leak"):
    """Sign with nonces whose top (256 - unknown_bits) bits are
    'leaked' to the analyst. Returns (sigs, known_parts)."""
    bound = 2 ** unknown_bits
    sigs, known = [], []
    for i in range(count):
        z = int.from_bytes(
            hashlib.sha256(f"{label}-{i}".encode()).digest(), "big") % N
        a = secrets.randbelow(N // bound) * bound
        x = secrets.randbelow(bound)
        r, s = ecdsa_sign(priv, z, a + x)
        sigs.append((r, s, z))
        known.append(a)
    return sigs, known


def shift_signatures(sigs, known):
    """Rewrite leaked signatures as a standard small-unknown HNP
    instance: returns pseudo-signatures (r', s', z') is not
    possible directly, so this returns (t, u) pairs consumed by
    the shifted lattice builder below."""
    pairs = []
    for (r, s, z), a in zip(sigs, known):
        s_inv = pow(s, -1, N)
        t = r * s_inv % N
        u = (z - s * a) * s_inv % N
        pairs.append((t, u))
    return pairs


def build_shifted_lattice(pairs, bound: int):
    """Same construction as Experiment 13, from (t, u) pairs."""
    m = len(pairs)
    dim = m + 2
    basis = [[0] * dim for _ in range(dim)]
    for i in range(m):
        basis[i][i] = N * N
    for j, (t, _) in enumerate(pairs):
        basis[m][j] = N * t
    basis[m][m] = bound
    for j, (_, u) in enumerate(pairs):
        basis[m + 1][j] = N * u
    basis[m + 1][m + 1] = bound * N
    return basis


def extract_from_pairs(reduced, pairs, bound: int):
    """Mirror of Experiment 13's extraction, with the unknown
    nonce parts x_j in place of the nonces themselves."""
    m = len(pairs)
    for row in reduced:
        if any(row[j] % N != 0 for j in range(m)):
            continue
        xs = [row[j] // N for j in range(m)]
        if any(abs(x) >= bound for x in xs):
            continue
        t0, u0 = pairs[0]
        d = ((xs[0] - u0) * pow(t0, -1, N)) % N
        if all((t * d + u) % N == x % N and (t * d + u) % N < bound
               for (t, u), x in zip(pairs, xs)):
            return d
    return None


def recover_leaked(sigs, known, unknown_bits: int):
    bound = 2 ** unknown_bits
    pairs = shift_signatures(sigs, known)
    reduced = _hnp.lll_reduce(build_shifted_lattice(pairs, bound))
    return extract_from_pairs(reduced, pairs, bound)
