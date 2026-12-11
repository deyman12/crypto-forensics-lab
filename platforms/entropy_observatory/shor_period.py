"""Shor period finding: factoring becomes period hunting.

To factor N, pick a coprime base a and find the
period r of a^x mod N. If r is even and a^(r/2) is not
-1 mod N, then gcd(a^(r/2) +/- 1, N) gives nontrivial
factors. Classically period finding is the hard part;
quantum Fourier transform extracts it efficiently -
the algorithm that breaks RSA and ECC at scale. Here
the period is found by direct evaluation for N=15
and N=21, the reduction itself exact.
"""
import math


def find_period(a: int, n: int) -> int:
    value = 1
    for r in range(1, n * n):
        value = value * a % n
        if value == 1:
            return r
    raise ValueError("no period")


def factor_via_period(n: int, a: int):
    if math.gcd(a, n) != 1:
        return math.gcd(a, n), n // math.gcd(a, n)
    r = find_period(a, n)
    if r % 2:
        return None
    x = pow(a, r // 2, n)
    if x == n - 1:
        return None
    f1 = math.gcd(x - 1, n)
    f2 = math.gcd(x + 1, n)
    for f in (f1, f2):
        if 1 < f < n:
            return f, n // f
    return None


def shor_demo() -> dict:
    f15 = factor_via_period(15, 7)
    f21 = factor_via_period(21, 2)
    return {
        "period_7_mod_15": find_period(7, 15),
        "factors_15": sorted(f15),
        "factors_21": sorted(f21),
        "both_factored": f15 is not None and f21 is not None,
    }
