#!/usr/bin/env python3
"""Experiment 13 - The Hidden Number Problem: biased nonces + lattice.

Report section 10.3 in executable form. The lab's signer is broken
in a subtler way than nonce reuse: every nonce k is *small* -
drawn below B = 2^128, i.e. the top half of every nonce is zero.
No two signatures share a nonce, so Experiment 02's algebra does
not apply. But each signature leaks the same structural fact:

    s = k^-1 (z + r d)  =>  k = t*d + u  (mod n),
    with t = r/s mod n and u = z/s mod n, and 0 <= k < B.

Collect m signatures and the unknown d must make all m values
t_i*d + u_i (mod n) simultaneously small. That is the Hidden
Number Problem (Boneh-Venkatesan). It is solved by building a
lattice whose unusually short vector encodes (k_1..k_m, d):

    rows:  n^2 * e_i                    (modulus rows)
           (n t_1..n t_m, B, 0)         (coefficient d)
           (n u_1..n u_m, 0, B*n)       (constant row)
    target combination: (n k_1..n k_m, d*B, B*n) - short because
    every k_i < B << n.

The lattice is reduced with an exact LLL implementation
(Fraction arithmetic, no external dependencies) written for this
lab. With m = 6 signatures the reduced basis contains the target
(up to sign), d falls out, and the lab verifies it by re-deriving
the signer's address.

Pure Python and small on purpose: production HNP work uses
fpylll/SageMath with BKZ and dozens to hundreds of signatures
for smaller biases. The mechanism is identical. All keys and
signatures are the lab's own.
"""
import hashlib
import secrets
import sys
import time
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import N, ecdsa_sign, p2pkh_address  # noqa: E402

B = 2 ** 128          # nonce bound: top 128 bits of every nonce are zero
M = 6                 # number of signatures collected


def lll_reduce(basis, delta=Fraction(99, 100)):
    """Exact LLL reduction (Fraction Gram-Schmidt). Teaching
    implementation: correct, not fast."""
    b = [row[:] for row in basis]
    n = len(b)

    def gram_schmidt():
        mu = [[Fraction(0)] * n for _ in range(n)]
        bstar = []
        norms = []
        for i in range(n):
            v = [Fraction(x) for x in b[i]]
            for j in range(i):
                num = sum(Fraction(b[i][k]) * bstar[j][k] for k in range(n))
                mu[i][j] = num / norms[j]
                v = [v[k] - mu[i][j] * bstar[j][k] for k in range(n)]
            bstar.append(v)
            norms.append(sum(x * x for x in v))
        return mu, norms

    mu, norms = gram_schmidt()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                q = round(mu[k][j])
                b[k] = [b[k][t] - q * b[j][t] for t in range(n)]
                mu, norms = gram_schmidt()
        if norms[k] >= (delta - mu[k][k - 1] ** 2) * norms[k - 1]:
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            mu, norms = gram_schmidt()
            k = max(k - 1, 1)
    return b


def build_lattice(sigs):
    """sigs: list of (r, s, z). Returns (basis, m)."""
    m = len(sigs)
    t = [r * pow(s, -1, N) % N for r, s, _ in sigs]
    u = [z * pow(s, -1, N) % N for _, s, z in sigs]
    dim = m + 2
    basis = []
    for i in range(m):
        row = [0] * dim
        row[i] = N * N
        basis.append(row)
    row = [N * t[i] for i in range(m)] + [B, 0]
    basis.append(row)
    row = [N * u[i] for i in range(m)] + [0, B * N]
    basis.append(row)
    return basis


def extract_key(reduced, sigs):
    """Robust extraction: a reduced row whose first m coordinates
    are n * (small values) encodes candidate nonces. Derive d from
    the first coordinate and *verify* it against every signature -
    the correct row is self-certifying, near-miss short vectors
    are not."""
    m = len(sigs)
    t = [r * pow(s, -1, N) % N for r, s, _ in sigs]
    u = [z * pow(s, -1, N) % N for _, s, z in sigs]
    for row in reduced:
        if any(row[j] % N != 0 for j in range(m)):
            continue
        ks = [row[j] // N for j in range(m)]
        if any(abs(k) >= B for k in ks):
            continue
        d = ((ks[0] - u[0]) * pow(t[0], -1, N)) % N
        if all((t[j] * d + u[j]) % N == ks[j] % N and (t[j] * d + u[j]) % N < B
               for j in range(m)):
            return d
    return None


def main():
    priv = secrets.randbelow(N - 1) + 1
    addr = p2pkh_address(priv)
    print(f"Lab signer address: {addr} (synthetic)")
    print(f"Signer defect: every nonce k < 2^128 (top half always zero)\n")

    sigs = []
    for i in range(M):
        z = int.from_bytes(
            hashlib.sha256(f"hnp lab message {i}".encode()).digest(), "big") % N
        k = secrets.randbelow(B - 1) + 1
        r, s = ecdsa_sign(priv, z, k)
        sigs.append((r, s, z))
    print(f"Collected {M} signatures; no nonce repeats "
          f"(Experiment 02 algebra does not apply).")

    t0 = time.time()
    reduced = lll_reduce(build_lattice(sigs))
    dt = time.time() - t0
    d = extract_key(reduced, sigs)
    print(f"LLL reduction (dimension {M + 2}, exact fractions): {dt:.1f}s")
    print(f"Recovered key matches signer: {d == priv}")
    if d is not None:
        print(f"Re-derived address matches:  {p2pkh_address(d) == addr}")
    print("\nWhy it works: 6 signatures x 128 leaked bits of structure")
    print("= 768 bits of constraint on a 256-bit secret, expressed as")
    print("geometry. The short vector is the secret, wearing the")
    print("nonces as coordinates. Reduce the bias (smaller known part")
    print("of k) and the same attack needs more signatures and BKZ;")
    print("remove the bias (RFC6979 / proper RNG) and it needs the")
    print("heat death of the universe. That gradient - not a binary")
    print("'vulnerable/safe' - is what real nonce research measures.")


if __name__ == "__main__":
    main()
