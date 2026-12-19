"""Lattice basics: bases, Gram-Schmidt, LLL reduction.

A lattice is all integer combinations of basis vectors.
The same lattice has good bases (short, near-orthogonal)
and bad bases (long, skewed); cryptography publishes a
bad basis and keeps a good one, and LLL reduction is
the algorithm that partially recovers goodness -
polynomial time, approximation factor exponential in
dimension, which is exactly the gap LWE security rests
on. This lab met LLL as an attack tool in the HNP
rounds; here it is the foundation under post-quantum
schemes.
"""
import math
from fractions import Fraction


def gram_schmidt(basis: list):
    ortho = []
    mu = [[Fraction(0)] * len(basis) for _ in basis]
    for i, vector in enumerate(basis):
        v = [Fraction(x) for x in vector]
        for j in range(i):
            denom = sum(x * x for x in ortho[j])
            mu[i][j] = sum(v[k] * ortho[j][k]
                           for k in range(len(v))) / denom \
                if denom else Fraction(0)
            v = [v[k] - mu[i][j] * ortho[j][k]
                 for k in range(len(v))]
        ortho.append(v)
    return ortho, mu


def lll_reduce(basis: list, delta: Fraction = Fraction(3, 4)):
    basis = [list(map(Fraction, v)) for v in basis]
    n = len(basis)
    k = 1
    steps = 0
    while k < n:
        ortho, mu = gram_schmidt(basis)
        # size reduction
        for j in range(k - 1, -1, -1):
            r = round(mu[k][j])
            if r:
                basis[k] = [basis[k][i] - r * basis[j][i]
                            for i in range(len(basis[k]))]
                ortho, mu = gram_schmidt(basis)
        # Lovasz condition
        lhs = sum(x * x for x in ortho[k])
        rhs = (delta - mu[k][k - 1] ** 2) * sum(
            x * x for x in ortho[k - 1])
        if lhs >= rhs:
            k += 1
        else:
            basis[k], basis[k - 1] = basis[k - 1], basis[k]
            k = max(k - 1, 1)
        steps += 1
        if steps > 10000:
            break
    return [[int(x) for x in v] for v in basis]


def norm(vector: list) -> float:
    return math.sqrt(sum(x * x for x in vector))


def lattice_demo() -> dict:
    # bad basis for a lattice with short vectors
    bad = [[100, 1], [99, 2]]
    reduced = lll_reduce(bad)
    shortest = min(norm(v) for v in reduced)
    return {
        "bad_basis_norms": [round(norm(v), 1) for v in bad],
        "reduced_basis": reduced,
        "shortest_reduced": round(shortest, 2),
        "improvement": round(
            min(norm(v) for v in bad) / shortest, 1),
    }
