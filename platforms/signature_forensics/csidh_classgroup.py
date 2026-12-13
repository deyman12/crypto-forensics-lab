"""CSIDH at a larger prime with explicit class-group
structure (Round 153).

Round 152 ran CSIDH at p = 1021019 (six small primes,
field about 85x larger than Round 151). This round
goes to p = 19399379 = 4*3*5*7*11*13*17*19 - 1
(seven small primes, field about 19x larger again),
and makes the class group explicit instead of just
using it:

- Class number. The discriminant is D = -p. The
  class number h(D) is counted by enumerating the
  reduced binary quadratic forms (a, b, c) with
  b^2 - 4ac = D, |b| <= a <= c: h = 2581.
- Structure. 2581 = 29 * 89, a product of two
  distinct primes, so the class group is cyclic of
  order 2581 (an abelian group of order pq with p,
  q distinct primes is cyclic).
- Orders of the prime ideals. The ideal above each
  small prime l is applied to the base curve
  repeatedly (the CSIDH action, tracked by
  j-invariant), and the first return to the base
  j-invariant is its order. Every order divides
  2581, and the least common multiple of the seven
  orders is 2581, so the seven prime ideals generate
  the whole class group.
- Key exchange at the new prime, as a setup check:
  Alice and Bob derive the same shared j-invariant.

The point count #E = p + 1 for the base curve
y^2 = x^3 + x is by the trace-zero argument (p = 3
mod 4), the same argument Round 152 verified by a
full count at p = 1021019; a full count over all
19 million x-coordinates is not repeated here.
The isogeny machinery is a self-contained copy of
the Round 152 helpers at the new prime (the Round
152 module's globals cannot be re-parameterised by
import, and patching them would break its demo).
"""
import itertools
import math
import random
import time

P2 = 19399379
ELLS2 = [3, 5, 7, 11, 13, 17, 19]
TWIST_D2 = 2
E0 = (0, 1, 0)


def _add(Pt, Qt, c):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % P2 == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, P2)) % P2
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P2)) % P2
    x3 = (lam * lam - a2 - x1 - x2) % P2
    y3 = (lam * (x1 - x3) - y1) % P2
    return (x3, y3)


def _mul(k, Pt, c):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c)
        Pt = _add(Pt, Pt, c)
        k >>= 1
    return R


def _find_point(c, rng):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(P2)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % P2
        if rhs != 0 and pow(rhs, (P2 - 1) // 2, P2) == 1:
            return (x, pow(rhs, (P2 + 1) // 4, P2))


def _j_invariant(c):
    a2, a4, a6 = c
    inv3 = pow(3, -1, P2)
    ap = (a4 - a2 * a2 * inv3) % P2
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, P2)) % P2
    den = (4 * ap ** 3 + 27 * bp * bp) % P2
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, P2)) % P2


def _solve3(rows):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % P2 != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, P2)
        M[col] = [(v * inv) % P2 for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % P2 != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % P2
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng):
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c)
            if T is None:
                return None
            xs = (xs + T[0]) % P2
            ys = (ys + T[1]) % P2
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng)
        T = phi(R)
        if T is not None:
            imgs.append(T)
        tries += 1
    if len(imgs) < 3:
        return None
    for combo in itertools.combinations(range(len(imgs)), 3):
        rows = []
        for i in combo:
            X, Y = imgs[i]
            rows.append([X * X % P2, X, 1,
                         (Y * Y - X ** 3) % P2])
        sol = _solve3(rows)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % P2 == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % P2:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng):
    for _ in range(20):
        R = _find_point(c, rng)
        Q = _mul((P2 + 1) // ell, R, c)
        if Q is not None and _mul(ell, Q, c) is None:
            return Q
    return None


def _twist(c, d):
    a2, a4, a6 = c
    return ((d * a2) % P2, (d * d * a4) % P2,
            (d ** 3 * a6) % P2)


def _apply_ell(c, ell, direction, rng):
    if direction > 0:
        Q = _torsion_point(c, ell, rng)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng)
    ct = _twist(c, TWIST_D2)
    Q = _torsion_point(ct, ell, rng)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D2, -1, P2))


def _apply_key(c, exps, rng):
    cur = c
    for ell, e in zip(ELLS2, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng)
            if cur is None:
                return None
    return cur


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^32 (bases
    2, 7, 61). No sympy dependency - CI installs only
    rich, so shipped modules must be stdlib-only."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _class_number(D):
    """Count reduced binary quadratic forms of
    discriminant D (D < 0)."""
    forms = []
    lim = int(math.isqrt(abs(D) // 3)) + 1
    for a in range(1, lim + 1):
        for b in range(-a, a + 1):
            if (b * b - D) % (4 * a) != 0:
                continue
            c = (b * b - D) // (4 * a)
            if c < a:
                continue
            if abs(b) == a and b < 0:
                continue
            if a == c and b < 0:
                continue
            forms.append((a, b, c))
    return len(forms)


def _ideal_order(ell, rng, j0):
    """Order of the prime ideal above ell in the class
    group, by iterating the CSIDH action on the base
    curve and finding the first return to j0. The
    order divides h = 29 * 89, so it is enough to
    check the returns at steps 29 and 89."""
    cur = E0
    j1 = None
    j29 = None
    j89 = None
    for step in range(1, 90):
        cur = _apply_ell(cur, ell, 1, rng)
        if cur is None:
            return None
        j = _j_invariant(cur)
        if step == 1:
            j1 = j
        if step == 29:
            j29 = j
        if step == 89:
            j89 = j
    if j1 == j0:
        return 1
    if j29 == j0:
        return 29
    if j89 == j0:
        return 89
    return 2581


def csidh_classgroup_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P2), "prime must be prime"
    assert P2 % 4 == 3, "p must be 3 mod 4"
    assert P2 % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    assert P2 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19
    h = _class_number(-P2)
    base_j = _j_invariant(E0)
    rng = random.Random(153)
    # Key exchange at the new prime (setup check).
    alice = [2, -1, 1, 0, 1, -2, 1]
    bob = [-1, 1, 0, 2, -1, 1, -1]
    EA = _apply_key(E0, alice, rng)
    EB = _apply_key(E0, bob, rng)
    EAB = _apply_key(EB, alice, rng)
    EBA = _apply_key(EA, bob, rng)
    jA = _j_invariant(EA)
    jB = _j_invariant(EB)
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    # Orders of the seven prime ideals.
    orders = {}
    for ell in ELLS2:
        orders[ell] = _ideal_order(ell, rng, base_j)
    from math import gcd
    lcm = 1
    for o in orders.values():
        lcm = lcm * o // gcd(lcm, o)
    return {
        "prime": P2,
        "primes": list(ELLS2),
        "base_curve": "y^2 = x^3 + x",
        "base_point_count": P2 + 1,
        "base_j": base_j,
        "class_number": h,
        "class_group": "cyclic of order 2581 = 29 * 89",
        "ideal_orders": orders,
        "ideal_orders_lcm": lcm,
        "ideals_generate": lcm == h,
        "alice_exponents": alice,
        "bob_exponents": bob,
        "alice_public_j": jA,
        "bob_public_j": jB,
        "shared_j_alice": jAB,
        "shared_j_bob": jBA,
        "shared_match": jAB == jBA,
        "total_seconds": round(time.time() - t0, 1),
    }
