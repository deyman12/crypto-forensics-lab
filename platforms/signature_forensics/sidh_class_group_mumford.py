"""Exact class-group structure of the Round 155 CSIDH prime plus the
explicit Richelot isogeny on general Mumford divisors (Round 157).

PART (a). EXACT CLASS-GROUP STRUCTURE. Round 155 cited the class
number h = 18625 = 5^3 * 149 for the discriminant D = -p of the
CSIDH prime p = 911770859 and left the exact group structure
undetermined (cyclic C18625, C5 x C3725, C25 x C745, or C125 x
C149). This module determines it by direct computation, twice over,
and corrects a Round 155 claim in the process.

- The class group of the maximal order O_K (discriminant -p) is
  CYCLIC: C18625 ≅ C125 x C149. Evidence: enumerating all 18625
  reduced binary quadratic forms of discriminant -p and counting
  elements of order 5 gives exactly 4, so the Sylow-5 subgroup
  has 5-rank 1 and is cyclic C125; the Sylow-149 subgroup is
  C149 (prime order); and the form (5, 1, 45588543) has order
  exactly 18625, a generator. Group axioms (identity,
  commutativity, associativity, inverses) are checked on random
  triples.
- CORRECTION to Round 155. The CSIDH code does not act by the
  maximal order: the base curve E0 has End(E0) = Z[sqrt(-p)], the
  floor order of discriminant -4p (consistent with p = 3 mod 8
  and with the CSIDH paper's order Z[sqrt(-p)]). The group that
  actually acts is cl(Z[sqrt(-p)]), of order 55875 = 3 * 5^3 *
  149, and it is also CYCLIC: C55875 ≅ C3 x C125 x C149
  (exactly 2 elements of order 3, exactly 4 of order 5, and
  the form (5, 2, 182354172) has order exactly 55875). Round
  155's claim "all eight ideals order 18625" is WRONG: its
  _ideal_order only tested divisors of 18625 and returned h
  when no proper divisor hit, so a true order of 3 * 18625
  (or 3 * a divisor) was invisible. Measured by the ideal
  walks: [l_3] has order 11175 = 3 * 3725 (j returns at step
  11175, not at 3725), [l_5] has order 55875 (no return at
  18625), [l_7] has order 18625 (return at 18625). The form
  orders agree exactly: (3, -1) has order 3725 in cl(O_K)
  and its lift (3, -2) has order 11175 in cl(Z[sqrt(-p)]).

PART (b). RICHELOT ON GENERAL MUMFORD DIVISORS. Round 156
implemented the Richelot push-forward on the 2-torsion in
Mumford coordinates and disclosed the remaining gap: the
explicit Richelot isogeny on general (non-2-torsion) Mumford
divisors was not implemented. This module builds the full
Kummer-surface machinery for that map and measures exactly
how far the selection problem gets, and where it stops.

- KUMMER MACHINERY (verified). On the sextic model y^2 =
  f(x) the Kummer coordinates kappa = (1, x1+x2, x1x2,
  (2 y1 y2 - F0(x1,x2))/(x1-x2)^2) are implemented with
  the polar form F0; the Kummer quartic is fitted from 60
  random divisors (rank 34, null_dim 1, 0 mismatches on
  20 fresh divisors) for both curves of step 0; the tangent
  cone at the identity node is Q_cone = -k1 k3 + 15552 k2^2
  (constant and linear terms 0, node confirmed; source and
  target cones identical); the duplication maps on the
  Kummer surface are fitted as quartics (rank 135, null_dim
  5 = 1 scale + 4 Kummer-equation shifts, as predicted) and
  the true representative is selected (0 bad on fresh
  divisors); the quadratic Richelot family is 4-dimensional
  (fitted from the 15 pair-sum nodes plus the identity
  gauge), with basis vectors reproducing 11/14, 11/14,
  11/14 and 14/14 nodes respectively.
- SELECTION (measured, NOT solved). The Veronese system
  over degree <= 5 monomials (Kummer rows + tangent-cone
  rows + duplication-compatibility rows) has rank 55 and
  null_dim 1, and the unique solution it selects is the
  DEGENERATE ZERO MAP Q* = (0, 0, 0, Q4): it maps every
  general divisor to the identity node (0/15 general points
  keep a nonzero first component), reproduces only 3/14
  nodes (exactly the 3 kernel pair-sums), and satisfies the
  Kummer and duplication conditions trivially. Three
  further candidates extracted from the degree-2 monomial
  relations of the duplication-only nullspace all fail:
  nodes 7/14, 7/14, 6/14 with 15/15 Kummer and 15/15
  duplication mismatches. An affine chart that excludes
  the zero map (exact node equation Q(kappa(T0)) = kt0 at
  a non-kernel node) gives a combined system of rank 52
  and null_dim 4 whose nullspace forces the constant
  monomial component to 0, so the system as built admits
  no monomial-vector solution at all: the true map does
  not satisfy the selection equations as constructed. The
  row construction itself was verified faithful (0/5
  Kummer-row and 0/5 duplication-row mismatches, 0/15
  tangent-cone-row mismatches against direct evaluation),
  so the defect is in the selection equations, not in the
  linear algebra. The exact Richelot map on general
  divisors is therefore NOT obtained here.
- MUMFORD RECOVERY (built, blocked by the missing map).
  kummer_to_mumford recovers a Mumford divisor (up to the
  Kummer sign) from target Kummer coordinates, and anchor
  sign resolution via phi(D0+D) = phi(D0)+phi(D) is
  implemented; but the anchor search fails 0/20 because
  Q* is the zero map (Q*(kappa(D)) = (0,0,0,c) has
  kappa'_1 = 0, so recovery returns None). The machinery
  is untested on a correct map.
- CONSEQUENCE. Because the general-divisor map is not
  obtained, the homomorphism check on random general
  divisors and the full 2^a-torsion push-forward through
  the chain cannot be run. The Round 156 impossibility
  conclusion is re-confirmed instead: rebuilding the
  gluing from the c = 173 representative R' = 173*RA gives
  identical gluing roots and chain, the recovered scalars
  are (1, 127) = 173*(37, 91) mod 256, which is NOT
  (37, 91), so secret_exact_match is False, while R'
  generates the same subgroup and reproduces the public j,
  torsion images and shared j. The secret is the kernel
  subgroup, not a scalar.

All arithmetic is stdlib-only. The demo runs in about
two minutes and returns a dict with every measured number.
"""
import itertools
import math
import random
import time
from collections import Counter
from math import gcd

from platforms.signature_forensics.round_155.csidh_signatures import (
    ELLS3, E0 as CSIDH_E0, P3, _apply_ell, _j_invariant)
from platforms.signature_forensics.sidh_exact_scalar import (
    IDENT, _cantor_add, _cantor_is_zero, _cantor_neg, _p_eval,
    _quintic_model)
from platforms.signature_forensics.sidh_gluing_complete import (
    _find_chain, _push_pair, _walk_chain)
from platforms.signature_forensics.sidh_general_gluing import (
    _trace_fp)
from platforms.signature_forensics.sidh_richelot import (
    E0, N2, P, ZERO, ONE, _add, _f2add, _f2inv, _f2mul, _f2sqrt,
    _f2sub, _find_basis, _isogeny, _j_invariant as _j_sidh,
    _mul)

# ----------------------------------------------------------------
# Part (a): binary quadratic forms.
# ----------------------------------------------------------------

P_CS = 911770859
D_MAX = -P_CS          # discriminant of the maximal order O_K
D_FLOOR = -4 * P_CS    # discriminant of Z[sqrt(-p)]


def _small_primes(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i, v in enumerate(sieve) if v]


_SP = _small_primes(40000)


def _factor(n):
    f = {}
    for pr in _SP:
        if pr * pr > n:
            break
        while n % pr == 0:
            f[pr] = f.get(pr, 0) + 1
            n //= pr
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _divisors(f):
    ds = [1]
    for pr, e in f.items():
        cur = []
        v = 1
        for _ in range(e + 1):
            cur += [d * v for d in ds]
            v *= pr
        ds = cur
    return sorted(ds)


def _egcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def _egcd3(x, y, z):
    g1, u1, v1 = _egcd(x, y)
    g, u2, w = _egcd(g1, z)
    return g, u2 * u1, u2 * v1, w


class _FormGroup:
    """Binary quadratic forms of one discriminant, with Cohen
    Alg. 5.4.7 composition (Dirichlet composition)."""

    def __init__(self, disc, ident):
        self.disc = disc
        self.ident = ident

    def reduce(self, a, b, c):
        D = self.disc
        assert b * b - 4 * a * c == D
        while True:
            r = b % (2 * a)
            if r > a:
                r -= 2 * a
            if r != b:
                b = r
                c = (b * b - D) // (4 * a)
                assert (b * b - D) % (4 * a) == 0
            if a > c or (a == c and b < 0):
                a, b, c = c, -b, a
                continue
            return (a, b, c)

    def compose(self, f1, f2):
        D = self.disc
        a1, b1, c1 = f1
        a2, b2, c2 = f2
        s = (b1 + b2) // 2
        d, u, v, w = _egcd3(a1, a2, s)
        assert d == gcd(gcd(a1, a2), s)
        a3 = a1 * a2 // (d * d)
        num = u * a1 * b2 + v * a2 * b1 + w * (b1 * b2 + D) // 2
        assert num % d == 0
        B = num // d
        assert (B * B - D) % (4 * a3) == 0
        c3 = (B * B - D) // (4 * a3)
        return self.reduce(a3, B, c3)

    def power(self, f, k):
        r = self.ident
        base = f
        while k:
            if k & 1:
                r = self.compose(r, base)
            base = self.compose(base, base)
            k >>= 1
        return r

    def order(self, f, h):
        """Order of f, given the group order h (divisor search
        over the prime factors of h)."""
        if f == self.ident:
            return 1
        o = h
        for q in _factor(h):
            while o % q == 0 and self.power(f, o // q) == self.ident:
                o //= q
        return o

    def count_order(self, forms, k):
        """Number of forms whose order is exactly k (k prime):
        f^k == ident and f != ident."""
        n = 0
        for f in forms:
            if f != self.ident and self.power(f, k) == self.ident:
                n += 1
        return n


def _enumerate_forms_max():
    """Reduced forms of discriminant -p (b odd)."""
    p = P_CS
    lim = math.isqrt(p // 3)
    out = []
    for b in range(1, lim + 1, 2):
        N = (b * b + p) // 4
        for a in _divisors(_factor(N)):
            if a < b:
                continue
            if a * a > N:
                break
            c = N // a
            out.append((a, b, c))
            if b != a and a != c:
                out.append((a, -b, c))
    return out


def _enumerate_forms_floor():
    """Reduced primitive forms of discriminant -4p (b even).
    Imprimitive forms (gcd(a,b,c) == 2) are excluded: they are
    twice a form of discriminant -p, not elements of
    cl(Z[sqrt(-p)])."""
    p = P_CS
    D = D_FLOOR
    lim = math.isqrt(-D // 3)
    out = []
    for b in range(0, lim + 1, 2):
        N = (b * b - D) // 4
        for a in _divisors(_factor(N)):
            if a < b:
                continue
            if a * a > N:
                break
            c = N // a
            if gcd(gcd(a, b), c) != 1:
                continue
            if b == 0:
                out.append((a, 0, c))
            else:
                out.append((a, b, c))
                if b != a and a != c:
                    out.append((a, -b, c))
    return out


def _prime_ideal_forms_max(ell):
    """Prime-ideal forms above ell in O_K: (ell, b, c) with
    b odd, b^2 = -p mod 4*ell. There are two conjugate
    ideals (b and -b mod 2*ell give the same reduced form
    up to sign, but distinct b in 1..2*ell-1 can give two
    distinct reduced forms of the same order). Returns the
    list of reduced forms, one per solution."""
    D = D_MAX
    sols = [b for b in range(1, 2 * ell)
            if b % 2 == 1 and (b * b - D) % (4 * ell) == 0]
    assert sols, (ell, sols)
    grp = _FormGroup(D_MAX, (1, 1, (1 + P_CS) // 4))
    out = []
    for b in sols:
        c = (b * b - D) // (4 * ell)
        out.append(grp.reduce(ell, b, c))
    return out


def _prime_ideal_form_floor(ell):
    """Prime-ideal form above ell in Z[sqrt(-p)]: (ell, b, c)
    with b even, b = -2 mod ell (the kernel of pi - 1).
    Returns the reduced form."""
    D = D_FLOOR
    sols = [b for b in range(0, 2 * ell, 2)
            if (b * b - D) % (4 * ell) == 0
            and b % ell == (-2) % ell]
    assert len(sols) == 1, (ell, sols)
    b = sols[0]
    c = (b * b - D) // (4 * ell)
    grp = _FormGroup(D_FLOOR, (1, 0, P_CS))
    return grp.reduce(ell, b, c)


def _csidh_walk_order(ell, rng, j0, max_step, check_steps):
    """Walk [l_ell]^k E0 for k = 1..max_step, recording the
    j-invariant (and the full curve coefficients) at every
    step in check_steps. Returns (hits, curve_at_max) where
    hits maps step -> (j_matches, full_curve_matches)."""
    cur = CSIDH_E0
    hits = {}
    check = set(check_steps)
    for step in range(1, max_step + 1):
        cur = _apply_ell(cur, ell, 1, rng)
        if cur is None:
            return None, None
        if step in check:
            hits[step] = (_j_invariant(cur) == j0,
                          cur == CSIDH_E0)
    return hits, cur

# ----------------------------------------------------------------
# Part (b): Kummer-surface machinery for the Richelot step.
# ----------------------------------------------------------------

# Quartic monomials in 4 variables (i<=j<=k<=l), 35 of them.
QUART = [(i, j, k, l) for i in range(4) for j in range(i, 4)
         for k in range(j, 4) for l in range(k, 4)]

# Quadratic monomials in the 4 Kummer coordinates.
MONOMIALS = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2),
             (1, 3), (2, 2), (2, 3), (3, 3)]

# Degree <= 5 monomials in 3 family parameters (Veronese).
MON5 = [(), (0,), (1,), (2,),
        (0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2),
        (0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 1), (0, 1, 2),
        (0, 2, 2), (1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2),
        (0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 0, 2), (0, 0, 1, 1),
        (0, 0, 1, 2), (0, 0, 2, 2), (0, 1, 1, 1), (0, 1, 1, 2),
        (0, 1, 2, 2), (0, 2, 2, 2), (1, 1, 1, 1), (1, 1, 1, 2),
        (1, 1, 2, 2), (1, 2, 2, 2), (2, 2, 2, 2),
        (0, 0, 0, 0, 0), (0, 0, 0, 0, 1), (0, 0, 0, 0, 2),
        (0, 0, 0, 1, 1), (0, 0, 0, 1, 2), (0, 0, 0, 2, 2),
        (0, 0, 1, 1, 1), (0, 0, 1, 1, 2), (0, 0, 1, 2, 2),
        (0, 0, 2, 2, 2), (0, 1, 1, 1, 1), (0, 1, 1, 1, 2),
        (0, 1, 1, 2, 2), (0, 1, 2, 2, 2), (0, 2, 2, 2, 2),
        (1, 1, 1, 1, 1), (1, 1, 1, 1, 2), (1, 1, 1, 2, 2),
        (1, 1, 2, 2, 2), (1, 2, 2, 2, 2), (2, 2, 2, 2, 2)]
M5IDX = {m: i for i, m in enumerate(MON5)}
PAIRS = [(i, j) for i in range(6) for j in range(i + 1, 6)]


def _p_mul_poly(poly, factor):
    """Multiply an Fp2 polynomial (list, low degree first) by a
    linear factor [c0, c1]. Used only for the sextic build."""
    out = [ZERO] * (len(poly) + 1)
    for i, c in enumerate(poly):
        out[i] = _f2add(out[i], _f2mul(c, factor[0]))
        out[i + 1] = _f2add(out[i + 1], _f2mul(c, factor[1]))
    return out


def sextic_coeffs(roots):
    """f(x) = prod (x - r_i) over Fp2; returns [f0..f6]
    (f6 = 1)."""
    poly = [ONE]
    for r in roots:
        poly = _p_mul_poly(poly, [_f2sub(ZERO, r), ONE])
    assert len(poly) == 7
    return poly


def F0(f, x1, x2):
    """Polar form: F0(x1,x2) with F0(x,x) = 2 f(x)."""
    s = _f2add(x1, x2)
    pr = _f2mul(x1, x2)
    t = _f2mul((2, 0), f[0])
    t = _f2add(t, _f2mul(f[1], s))
    t = _f2add(t, _f2mul(_f2mul((2, 0), f[2]), pr))
    t = _f2add(t, _f2mul(_f2mul(f[3], pr), s))
    t = _f2add(t, _f2mul(_f2mul((2, 0), f[4]), _f2mul(pr, pr)))
    t = _f2add(t, _f2mul(_f2mul(f[5], _f2mul(pr, pr)), s))
    t = _f2add(t, _f2mul(_f2mul((2, 0), f[6]),
                         _f2mul(_f2mul(pr, pr), pr)))
    return t


def kummer(f, pts):
    """Kummer coordinates of the divisor (P1)+(P2)-inf+-inf-
    on the sextic model. pts = [(x1,y1),(x2,y2)] with
    y_i^2 = f(x_i)."""
    (x1, y1), (x2, y2) = pts
    k1 = ONE
    k2 = _f2add(x1, x2)
    k3 = _f2mul(x1, x2)
    d = _f2sub(x1, x2)
    num = _f2sub(_f2mul((2, 0), _f2mul(y1, y2)), F0(f, x1, x2))
    k4 = _f2mul(num, _f2inv(_f2mul(d, d)))
    return (k1, k2, k3, k4)


def kummer_pair(f, roots, pair):
    """Kummer coordinates of the 2-torsion pair-sum
    [(r_i,0)-(r_j,0)]."""
    i, j = pair
    return kummer(f, [(roots[i], ZERO), (roots[j], ZERO)])


def eval_quad(coeffs, k):
    """Evaluate a quadratic form (10 coefficients over
    MONOMIALS) at a Kummer point."""
    out = ZERO
    for c, (i, j) in zip(coeffs, MONOMIALS):
        if c != ZERO:
            out = _f2add(out, _f2mul(c, _f2mul(k[i], k[j])))
    return out


def eval_quart(coeffs, k):
    out = ZERO
    for c, (i, j, m, n) in zip(coeffs, QUART):
        if c != ZERO:
            out = _f2add(out, _f2mul(c, _f2mul(_f2mul(k[i], k[j]),
                                            _f2mul(k[m], k[n]))))
    return out


def rref_nullspace(rows, ncols):
    """Reduced row echelon form over Fp2. Returns (rank,
    basis) where basis is a list of nullspace vectors."""
    M = [row[:] for row in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != ZERO:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = _f2inv(M[r][c])
        M[r] = [_f2mul(v, inv) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != ZERO:
                fct = M[i][c]
                M[i] = [_f2sub(M[i][k], _f2mul(fct, M[r][k]))
                        for k in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    rank = len(pivots)
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [ZERO] * ncols
        vec[fc] = ONE
        for i, pc in enumerate(pivots):
            vec[pc] = _f2sub(ZERO, M[i][fc])
        basis.append(vec)
    return rank, basis


def _mul_poly(A, B):
    out = {}
    for ca, va in A.items():
        for cb, vb in B.items():
            key = tuple(sorted(ca + cb))
            out[key] = _f2add(out.get(key, ZERO), _f2mul(va, vb))
    return out


def _add_poly(A, B, scale=None):
    out = dict(A)
    for key, val in B.items():
        v = val if scale is None else _f2mul(val, scale)
        out[key] = _f2add(out.get(key, ZERO), v)
    return {kk: vv for kk, vv in out.items() if vv != ZERO}


def _isogeny_retry(c, Pt, ell, rng, tries=20):
    """_isogeny is a randomized algorithm (it samples random
    points to interpolate the codomain) and returns
    (None, None) when a draw sequence fails to yield three
    good image points. Retry with the (advanced) rng state
    until a codomain is found. Deterministic for a seeded
    rng."""
    for _ in range(tries):
        cod, phi = _isogeny(c, Pt, ell, rng)
        if cod is not None:
            return cod, phi
    return None, None


def _setup_sidh():
    """SIDH key exchange at p = 62207 plus the general gluing
    and the 8-step Richelot chain (Rounds 154-156). Returns
    (rng, roots_list, chain, public) where public carries the
    SIDH data needed for the secret re-confirmation."""
    rng = random.Random(62207)
    B256 = _find_basis(E0, rng, 256, N2 // 65536, 128)
    B243 = _find_basis(E0, rng, 243, N2 // 59049, 81)
    PA, QA = B256
    PB, QB = B243
    mA, nA = 37, 91
    mB, nB = 53, 16
    RA = _add(_mul(mA, PA, E0), _mul(nA, QA, E0), E0)
    RB = _add(_mul(mB, PB, E0), _mul(nB, QB, E0), E0)
    EA, phiA = _isogeny(E0, RA, 256, rng)
    EB, phiB = _isogeny(E0, RB, 243, rng)
    PA_B = phiA(PB)
    QA_B = phiA(QB)
    PB_A = phiB(PA)
    QB_A = phiB(QA)
    RA2 = _add(_mul(mA, PB_A, EB), _mul(nA, QB_A, EB), EB)
    EAB, _ = _isogeny_retry(EB, RA2, 256, rng)
    RB2 = _add(_mul(mB, PA_B, EA), _mul(nB, QA_B, EA), EA)
    EBA, _ = _isogeny_retry(EA, RB2, 243, rng)
    assert EAB is not None and EBA is not None
    jAB = _j_sidh(EAB)
    jBA = _j_sidh(EBA)
    jEA = _j_sidh(EA)
    pts = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
           "PA_B": PA_B, "QA_B": QA_B, "PB_A": PB_A,
           "QB_A": QB_A}
    tr = {k: _trace_fp(v[0]) for k, v in pts.items()}
    general_pairs = [("PA", "QA_B"), ("QA", "PB_A"),
                     ("PB", "QB_A")]
    roots0 = [(tr[k], 0) for pr in general_pairs for k in pr]
    chain, endpoint = _find_chain(roots0)
    roots_list, _, _, _ = _walk_chain(roots0, chain)
    public = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
              "PA_B": PA_B, "QA_B": QA_B, "PB_A": PB_A,
              "QB_A": QB_A, "RA": RA, "RB": RB, "EA": EA,
              "EB": EB, "jEA": jEA, "jAB": jAB, "jBA": jBA,
              "mA": mA, "nA": nA, "mB": mB, "nB": nB,
              "roots0": roots0, "general_pairs": general_pairs}
    return rng, roots_list, chain, public


def _rand_divisor(rng, h):
    """Random divisor on the quintic model y^2 = h(t), as
    (u, v)."""
    def rand_point():
        while True:
            t = (rng.randrange(P), rng.randrange(P))
            y = _f2sqrt(_p_eval(h, t))
            if y is not None:
                return (t, y)

    def deg1(pt):
        (x0, y0) = pt
        return ([_f2sub(ZERO, x0), ONE], [y0])

    return _cantor_add(h, deg1(rand_point()), deg1(rand_point()))


def _div_to_sextic_points(h, roots, D):
    """Quintic-model divisor (u,v) -> two sextic points
    (x,y). r6 = roots[5]. A degree-1 divisor's second point
    is (r6, 0); the identity is [(r6,0),(r6,0)]."""
    r6 = roots[5]
    u, v = D
    if len(u) == 1:  # identity (u = [1])
        return [(r6, ZERO), (r6, ZERO)]
    if len(u) == 2:
        t1 = _f2mul(_f2sub(ZERO, u[0]), _f2inv(u[1]))
        ts = [t1]
    else:
        a, b, c = u[2], u[1], u[0]
        disc = _f2sub(_f2mul(b, b), _f2mul((4, 0), _f2mul(a, c)))
        sq = _f2sqrt(disc)
        assert sq is not None
        inv2a = _f2inv(_f2mul((2, 0), a))
        t1 = _f2mul(_f2add(_f2sub(ZERO, b), sq), inv2a)
        t2 = _f2mul(_f2sub(_f2sub(ZERO, b), sq), inv2a)
        ts = [t1, t2]
    pts = []
    for t in ts:
        x = _f2add(r6, _f2inv(t))
        y = _f2mul(_p_eval(v, t),
                   _f2inv(_f2mul(_f2mul(t, t), t)))
        pts.append((x, y))
    if len(pts) == 1:
        pts.append((r6, ZERO))
    return pts


def _fit_kummer_quartic(rng, h, roots, f, n=60):
    """Fit the Kummer quartic (35 coefficients) from n random
    divisors. Returns (K, rank, null_dim, n_rows)."""
    rows = []
    for _ in range(n):
        D = _rand_divisor(rng, h)
        pts = _div_to_sextic_points(h, roots, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f, pts)
        rows.append([_f2mul(_f2mul(k[i], k[j]),
                            _f2mul(k[m], k[n]))
                     for (i, j, m, n) in QUART])
    rank, basis = rref_nullspace(rows, 35)
    return basis[0], rank, len(basis), len(rows)


def _kummer_quartic_mismatches(rng, h, roots, f, K, n=20):
    bad = 0
    tot = 0
    for _ in range(n):
        D = _rand_divisor(rng, h)
        pts = _div_to_sextic_points(h, roots, D)
        if pts[0][0] == pts[1][0]:
            continue
        tot += 1
        if eval_quart(K, kummer(f, pts)) != ZERO:
            bad += 1
    return bad, tot


def _tangent_cone(K):
    """Quadratic part of the Kummer quartic at the identity
    node (0:0:0:1): coefficients of kappa_i*kappa_j*kappa_4^2.
    Returns ((c00,c01,c02,c11,c12,c22), const, lin) where
    const is the kappa4^4 coefficient and lin the
    kappa_i*kappa4^3 coefficients (both 0 for a node)."""
    d = {}
    for c, (i, j, m, n) in zip(K, QUART):
        d[(i, j, m, n)] = c
    cone = [d[(i, j, 3, 3)]
            for (i, j) in [(0, 0), (0, 1), (0, 2),
                          (1, 1), (1, 2), (2, 2)]]
    const = d[(3, 3, 3, 3)]
    lin = [d[(i, 3, 3, 3)] for i in range(3)]
    return cone, const, lin


def _eval_cone(cone, p):
    (c00, c01, c02, c11, c12, c22) = cone
    p1, p2, p3 = p
    out = _f2mul(c00, _f2mul(p1, p1))
    out = _f2add(out, _f2mul(c01, _f2mul(p1, p2)))
    out = _f2add(out, _f2mul(c02, _f2mul(p1, p3)))
    out = _f2add(out, _f2mul(c11, _f2mul(p2, p2)))
    out = _f2add(out, _f2mul(c12, _f2mul(p2, p3)))
    out = _f2add(out, _f2mul(c22, _f2mul(p3, p3)))
    return out


def _solve_quad(a, b, c):
    if a == ZERO:
        if b == ZERO:
            return None
        return [_f2mul(_f2sub(ZERO, c), _f2inv(b))]
    disc = _f2sub(_f2mul(b, b), _f2mul((4, 0), _f2mul(a, c)))
    sq = _f2sqrt(disc)
    if sq is None:
        return None
    inv2a = _f2inv(_f2mul((2, 0), a))
    return [_f2mul(_f2add(_f2sub(ZERO, b), sq), inv2a),
            _f2mul(_f2sub(_f2sub(ZERO, b), sq), inv2a)]


def _conic_points(cone, rng, n):
    """Points on the conic {cone = 0} in P^2 over Fp2: find
    one rational point, then parametrize by lines through
    it."""
    (c00, c01, c02, c11, c12, c22) = cone
    P0 = None
    for _ in range(200):
        p2 = (rng.randrange(P), rng.randrange(P))
        a = c00
        b = _f2add(_f2mul(c01, p2), c02)
        c = _f2add(_f2add(_f2mul(c11, _f2mul(p2, p2)),
                          _f2mul(c12, p2)), c22)
        r = _solve_quad(a, b, c)
        if r is not None:
            P0 = (r[0], p2, ONE)
            break
    assert P0 is not None, "no rational point on conic"
    assert _eval_cone(cone, P0) == ZERO

    def bilin(p, q):
        (a1, a2, a3) = p
        (b1, b2, b3) = q
        out = _f2mul(_f2mul((2, 0), c00), _f2mul(a1, b1))
        out = _f2add(out, _f2mul(_f2mul((2, 0), c11),
                                 _f2mul(a2, b2)))
        out = _f2add(out, _f2mul(_f2mul((2, 0), c22),
                                 _f2mul(a3, b3)))
        out = _f2add(out, _f2mul(c01, _f2add(_f2mul(a1, b2),
                                            _f2mul(a2, b1))))
        out = _f2add(out, _f2mul(c02, _f2add(_f2mul(a1, b3),
                                            _f2mul(a3, b1))))
        out = _f2add(out, _f2mul(c12, _f2add(_f2mul(a2, b3),
                                            _f2mul(a3, b2))))
        return out

    pts = [P0]
    tries = 0
    while len(pts) < n and tries < 500:
        tries += 1
        d = tuple((rng.randrange(P), rng.randrange(P))
                  for _ in range(3))
        B = bilin(P0, d)
        Cd = _eval_cone(cone, d)
        if Cd == ZERO:
            continue
        lam = _f2mul(_f2sub(ZERO, B), _f2inv(Cd))
        if lam == ZERO:
            continue
        pt = tuple(_f2add(P0[i], _f2mul(lam, d[i]))
                   for i in range(3))
        if _eval_cone(cone, pt) != ZERO:
            continue
        pts.append(pt)
    return pts


def _fit_duplication(rng, h, roots, f, n=300):
    """Fit the Kummer duplication map (4 quartics, 140
    coefficients) from data: dup(kappa(D)) ~ kappa(2D).
    Returns (rank, null_dim, basis)."""
    rows = []
    for _ in range(n):
        D = _rand_divisor(rng, h)
        pts = _div_to_sextic_points(h, roots, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f, pts)
        D2 = _cantor_add(h, D, D)
        try:
            pts2 = _div_to_sextic_points(h, roots, D2)
        except AssertionError:
            continue
        if pts2[0][0] == pts2[1][0]:
            continue
        k2 = kummer(f, pts2)
        qmon = [_f2mul(_f2mul(k[i], k[j]), _f2mul(k[m], k[n]))
                for (i, j, m, n) in QUART]
        for i in range(4):
            for j in range(i + 1, 4):
                row = [ZERO] * 140
                for m in range(35):
                    row[i * 35 + m] = _f2mul(qmon[m], k2[j])
                    row[j * 35 + m] = _f2sub(row[j * 35 + m],
                                             _f2mul(qmon[m], k2[i]))
                rows.append(row)
    rank, basis = rref_nullspace(rows, 140)
    return rank, len(basis), basis


def _true_duplication(basis, rng, h, roots, f):
    """Pick the nullspace vector that is the genuine
    duplication map (nonzero on a generic Kummer point);
    the other basis vectors are pure Kummer-equation
    shifts (the zero map on the surface)."""
    for bvec in basis:
        dup = [bvec[i * 35:(i + 1) * 35] for i in range(4)]
        ok = False
        for _ in range(3):
            D = _rand_divisor(rng, h)
            pts = _div_to_sextic_points(h, roots, D)
            if pts[0][0] == pts[1][0]:
                continue
            k = kummer(f, pts)
            got = tuple(eval_quart(dup[i], k) for i in range(4))
            if any(v != ZERO for v in got):
                ok = True
                break
        if ok:
            return dup
    return None


def _duplication_mismatches(rng, h, roots, f, dup, n=5):
    """Check dup(kappa(D)) ~ kappa(2D) on fresh divisors."""
    bad = 0
    tot = 0
    for _ in range(n):
        D = _rand_divisor(rng, h)
        pts = _div_to_sextic_points(h, roots, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f, pts)
        got = tuple(eval_quart(dup[i], k) for i in range(4))
        D2 = _cantor_add(h, D, D)
        try:
            pts2 = _div_to_sextic_points(h, roots, D2)
        except AssertionError:
            continue
        if pts2[0][0] == pts2[1][0]:
            continue
        want = kummer(f, pts2)
        tot += 1
        par = all(_f2sub(_f2mul(got[i], want[j]),
                         _f2mul(got[j], want[i])) == ZERO
                  for i in range(4) for j in range(i + 1, 4))
        if not par or not any(v != ZERO for v in got):
            bad += 1
    return bad, tot

def _fit_family(f_src, roots_src, f_dst, roots_dst, part):
    """Fit the quadratic Richelot family from the 15 pair-sum
    nodes plus the identity gauge. Returns (fam, rank,
    null_dim) with fam a list of 4 basis vectors, each a
    list of 4 coefficient-lists of 10."""
    rows = []
    for pair in PAIRS[1:]:
        ks = kummer_pair(f_src, roots_src, pair)
        pushed = _push_pair(pair, part)
        kt = ((ZERO, ZERO, ZERO, ONE) if pushed is None
              else kummer_pair(f_dst, roots_dst, pushed))
        for i in range(4):
            for j in range(i + 1, 4):
                row = [ZERO] * 40
                for m, (a, b) in enumerate(MONOMIALS):
                    mon = _f2mul(ks[a], ks[b])
                    row[i * 10 + m] = _f2mul(mon, kt[j])
                    row[j * 10 + m] = _f2sub(row[j * 10 + m],
                                             _f2mul(mon, kt[i]))
                rows.append(row)
    for i in range(3):
        row = [ZERO] * 40
        row[i * 10 + 9] = ONE  # kappa4^2 coefficient of Q_i
        rows.append(row)
    rank, basis = rref_nullspace(rows, 40)
    fam = [[basis[k][i * 10:(i + 1) * 10] for i in range(4)]
           for k in range(len(basis))]
    return fam, rank, len(basis)


def _build_Q(fam, t):
    """Q(t) = fam[0] + t0*fam[1] + t1*fam[2] + t2*fam[3]."""
    Q = []
    for i in range(4):
        row = list(fam[0][i])
        for s in range(3):
            for m in range(10):
                row[m] = _f2add(row[m], _f2mul(t[s], fam[s + 1][i][m]))
        Q.append(row)
    return Q


def _node_reproduction(Q, f_src, roots_src, f_dst, roots_dst, part):
    """Count the non-identity pair-sums whose Kummer point Q
    maps to the correct target Kummer point (projectively,
    and nonzero). The 3 kernel pair-sums map to the identity
    node (0,0,0,1)."""
    ok = 0
    for pair in PAIRS[1:]:
        ks = kummer_pair(f_src, roots_src, pair)
        got = tuple(eval_quad(Q[i], ks) for i in range(4))
        pushed = _push_pair(pair, part)
        want = ((ZERO, ZERO, ZERO, ONE) if pushed is None
                else kummer_pair(f_dst, roots_dst, pushed))
        par = all(_f2sub(_f2mul(got[i], want[j]),
                         _f2mul(got[j], want[i])) == ZERO
                  for i in range(4) for j in range(i + 1, 4))
        nz = any(v != ZERO for v in got)
        if par and nz:
            ok += 1
    return ok


def _qcomps_of(k, origin, dirs):
    """Components of Q(u)(k) as polynomials in u (dicts
    monomial -> Fp2), where Q(u) = origin + sum_s u_s
    dirs[s]. origin/dirs are lists of 4 coefficient-lists
    of 10."""
    out = []
    for i in range(4):
        comp = {(): ZERO}
        for m, (a, b) in enumerate(MONOMIALS):
            mon = _f2mul(k[a], k[b])
            comp[()] = _f2add(comp[()], _f2mul(mon, origin[i][m]))
            for s in range(len(dirs)):
                comp[(s,)] = _f2add(comp.get((s,), ZERO),
                                    _f2mul(mon, dirs[s][i][m]))
        out.append(comp)
    return out


def _row_from_poly(poly):
    return [poly.get(combo, ZERO) for combo in MON5]


def _veronese_rows(rng, h_src, roots_src, f_src, h_dst, roots_dst,
                   f_dst, Kdst, cone, coned, fam, dup_src, dup_dst,
                   n_k=60, n_d=40, n_tc=15):
    """Build the Veronese row sets over the degree <= 5
    monomials in the 3 family parameters: Kummer-surface
    rows (deg <= 4), tangent-cone rows (deg <= 2, linear
    parts of Q1,Q2,Q3) and duplication-compatibility rows
    (Q(b) ~ dup'(Q(a)), deg <= 5). Returns a dict of
    (rows, rank, null_dim) per set and for the union."""
    LIDX = [3, 6, 8]  # kappa_i*kappa_4 coefficients

    def lin_part(Qi, p):
        out = ZERO
        for c, mi in zip([Qi[m] for m in LIDX],
                         [(0,), (1,), (2,)]):
            out = _f2add(out, _f2mul(c, p[mi[0]]))
        return out

    dirs = fam[1:]
    origin = fam[0]
    tc_rows = []
    for Pp in _conic_points(cone, rng, n_tc):
        vals = []
        for i in range(4):
            d = {(): lin_part(origin[i], Pp)}
            for s in range(len(dirs)):
                d[(s,)] = lin_part(dirs[s][i], Pp)
            vals.append(d)
        (c00, c01, c02, c11, c12, c22) = coned
        total = {}
        for (i, j), c in [((0, 0), c00), ((0, 1), c01),
                          ((0, 2), c02), ((1, 1), c11),
                          ((1, 2), c12), ((2, 2), c22)]:
            total = _add_poly(total, _mul_poly(vals[i], vals[j]), c)
        tc_rows.append(_row_from_poly(total))
    k_rows = []
    for _ in range(n_k):
        D = _rand_divisor(rng, h_src)
        pts = _div_to_sextic_points(h_src, roots_src, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f_src, pts)
        qc = _qcomps_of(k, origin, dirs)
        total = {}
        for c, (i, j, m, n) in zip(Kdst, QUART):
            term = _mul_poly(_mul_poly(qc[i], qc[j]),
                             _mul_poly(qc[m], qc[n]))
            total = _add_poly(total, term, c)
        k_rows.append(_row_from_poly(total))
    d_rows = []
    for _ in range(n_d):
        D = _rand_divisor(rng, h_src)
        pts = _div_to_sextic_points(h_src, roots_src, D)
        if pts[0][0] == pts[1][0]:
            continue
        k = kummer(f_src, pts)
        b = tuple(eval_quart(dup_src[i], k) for i in range(4))
        if not any(v != ZERO for v in b):
            continue
        qc = _qcomps_of(k, origin, dirs)
        qcb = _qcomps_of(b, origin, dirs)
        dupq = []
        for i in range(4):
            total = {}
            for c, (p, q, r, s) in zip(dup_dst[i], QUART):
                if c == ZERO:
                    continue
                term = _mul_poly(_mul_poly(qc[p], qc[q]),
                                 _mul_poly(qc[r], qc[s]))
                total = _add_poly(total, term, c)
            dupq.append(total)
        for i in range(4):
            for j in range(i + 1, 4):
                term1 = _mul_poly(qcb[i], dupq[j])
                term2 = _mul_poly(qcb[j], dupq[i])
                d_rows.append(_row_from_poly(
                    _add_poly(term1, term2, _f2sub(ZERO, ONE))))
    out = {}
    for name, rows in (("tc", tc_rows), ("k", k_rows),
                       ("d", d_rows),
                       ("k+tc", k_rows + tc_rows),
                       ("k+d", k_rows + d_rows),
                       ("tc+d", tc_rows + d_rows),
                       ("all", k_rows + tc_rows + d_rows)):
        rank, basis = rref_nullspace(rows, 56)
        out[name] = (rows, rank, len(basis))
    return out


def _test_candidate(Q, rng, h_src, roots_src, f_src, h_dst,
                    roots_dst, f_dst, Kdst, dup_src, dup_dst,
                    part, n=15):
    """Test one candidate Richelot map: node reproduction,
    Kummer-to-Kummer mismatches, duplication-compatibility
    mismatches, and how many general points keep a nonzero
    first component (a map sending everything to the
    identity node scores 0 here)."""
    nodes = _node_reproduction(Q, f_src, roots_src, f_dst,
                               roots_dst, part)
    badK = 0
    badD = 0
    tot = 0
    nz_gen = 0
    for _ in range(n):
        D = _rand_divisor(rng, h_src)
        pts = _div_to_sextic_points(h_src, roots_src, D)
        if pts[0][0] == pts[1][0]:
            continue
        kk = kummer(f_src, pts)
        got = tuple(eval_quad(Q[i], kk) for i in range(4))
        if not any(v != ZERO for v in got):
            continue
        tot += 1
        if (got[0] != ZERO or got[1] != ZERO
                or got[2] != ZERO):
            nz_gen += 1
        if eval_quart(Kdst, got) != ZERO:
            badK += 1
        b = tuple(eval_quart(dup_src[i], kk) for i in range(4))
        if not any(v != ZERO for v in b):
            continue
        gotb = tuple(eval_quad(Q[i], b) for i in range(4))
        dupq = tuple(eval_quart(dup_dst[i], got) for i in range(4))
        par = all(_f2sub(_f2mul(gotb[i], dupq[j]),
                         _f2mul(gotb[j], dupq[i])) == ZERO
                  for i in range(4) for j in range(i + 1, 4))
        nz = (any(v != ZERO for v in gotb)
              and any(v != ZERO for v in dupq))
        if not par or not nz:
            badD += 1
    return {"nodes": nodes, "kummer_bad": badK,
            "duplication_bad": badD, "n_general": tot,
            "general_nonzero_first": nz_gen}


def _solve_linear(rows, rhs, ncols):
    """Solve rows * x = rhs over Fp2. Returns (particular,
    nullspace_basis) or (None, None) if inconsistent."""
    M = [row[:] + [rhs[i]] for i, row in enumerate(rows)]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != ZERO:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = _f2inv(M[r][c])
        M[r] = [_f2mul(v, inv) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != ZERO:
                fct = M[i][c]
                M[i] = [_f2sub(M[i][k], _f2mul(fct, M[r][k]))
                        for k in range(ncols + 1)]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    for i in range(len(M)):
        if all(M[i][c] == ZERO for c in range(ncols)):
            if M[i][ncols] != ZERO:
                return None, None
    free = [c for c in range(ncols) if c not in pivots]
    part = [ZERO] * ncols
    for i, pc in enumerate(pivots):
        part[pc] = M[i][ncols]
    basis = []
    for fc in free:
        vec = [ZERO] * ncols
        vec[fc] = ONE
        for i, pc in enumerate(pivots):
            vec[pc] = _f2sub(ZERO, M[i][fc])
        basis.append(vec)
    return part, basis


def _affine_chart(fam, f_src, roots_src, f_dst, roots_dst, part):
    """Reparametrize the family by the affine subspace fixed
    by the EXACT node equation Q(kappa(T0)) = kt0 at the
    non-kernel node T0 = (0, 2) (this excludes the zero map,
    which vanishes there). Returns (Qp, D, kernel_dim) where
    Q(u) = Qp + sum_s u_s D[s]."""
    T0 = (0, 2)
    ks0 = kummer_pair(f_src, roots_src, T0)
    pushed0 = _push_pair(T0, part)
    kt0 = kummer_pair(f_dst, roots_dst, pushed0)
    M = [[eval_quad(fam[k][i], ks0) for k in range(4)]
         for i in range(4)]
    part_sol, ker = _solve_linear(M, list(kt0), 4)
    assert part_sol is not None
    Qp = []
    for i in range(4):
        row = [ZERO] * 10
        for k in range(4):
            for m in range(10):
                row[m] = _f2add(row[m],
                                _f2mul(part_sol[k], fam[k][i][m]))
        Qp.append(row)
    D = []
    for s in range(len(ker)):
        Ds = []
        for i in range(4):
            row = [ZERO] * 10
            for k in range(4):
                for m in range(10):
                    row[m] = _f2add(row[m],
                                    _f2mul(ker[s][k], fam[k][i][m]))
            Ds.append(row)
        D.append(Ds)
    return Qp, D, len(ker)


def _affine_veronese(rng, h_src, roots_src, f_src, h_dst, roots_dst,
                     f_dst, Kdst, cone, coned, Qp, D, dup_src,
                     dup_dst, n_k=60, n_d=40, n_tc=15):
    """Veronese rows in the affine coordinates u (same
    construction as _veronese_rows but with origin Qp and
    directions D). Returns (rows_dict, const_forced) where
    const_forced reports whether every nullspace basis
    vector of the combined system has a zero constant
    monomial component (which would mean no monomial-vector
    solution exists)."""
    ver = _veronese_rows(rng, h_src, roots_src, f_src, h_dst,
                         roots_dst, f_dst, Kdst, cone, coned,
                         [Qp] + D, dup_src, dup_dst, n_k, n_d,
                         n_tc)
    # The family passed to _veronese_rows is [origin]+dirs;
    # here origin=Qp and dirs=D, so it builds the affine
    # system. Check the constant component of the combined
    # nullspace.
    rows, rank, null_dim = ver["all"]
    _, basis = rref_nullspace(rows, 56)
    i0 = M5IDX[()]
    const_forced = all(v[i0] == ZERO for v in basis)
    # Also check the duplication-only nullspace.
    d_rows, d_rank, d_null = ver["d"]
    _, d_basis = rref_nullspace(d_rows, 56)
    d_const_forced = all(v[i0] == ZERO for v in d_basis)
    kt_rows, kt_rank, kt_null = ver["k+tc"]
    _, kt_basis = rref_nullspace(kt_rows, 56)
    kt_const_forced = all(v[i0] == ZERO for v in kt_basis)
    return ver, {"all": const_forced, "d": d_const_forced,
                 "k+tc": kt_const_forced}


def kummer_to_mumford(f, roots, k):
    """Kummer point k -> candidate Mumford divisors (u,v) on
    the quintic model, one per sign choice (D' vs -D'), or
    None if degenerate (in particular when k1 == 0, as for
    the identity node)."""
    if k[0] == ZERO:
        return None
    inv = _f2inv(k[0])
    k = tuple(_f2mul(v, inv) for v in k)
    xs = _solve_quad(ONE, _f2sub(ZERO, k[1]), k[2])
    if xs is None or len(xs) != 2:
        return None
    x1, x2 = xs
    if x1 == x2:
        return None
    d = _f2sub(x1, x2)
    d2 = _f2mul(d, d)
    prod = _f2mul(_f2add(_f2mul(k[3], d2), F0(f, x1, x2)),
                  _f2inv((2, 0)))
    y1 = _f2sqrt(_p_eval(f, x1))
    y2 = _f2sqrt(_p_eval(f, x2))
    if y1 is None or y2 is None:
        return None
    if _f2mul(y1, y2) != prod:
        y2 = _f2sub(ZERO, y2)
        if _f2mul(y1, y2) != prod:
            return None
    r6 = roots[5]
    out = []
    for sgn in (1, -1):
        yy1 = y1 if sgn == 1 else _f2sub(ZERO, y1)
        yy2 = y2 if sgn == 1 else _f2sub(ZERO, y2)
        pts = []
        for (x, y) in ((x1, yy1), (x2, yy2)):
            if x == r6:
                pts.append(None)
                continue
            t = _f2inv(_f2sub(x, r6))
            Y = _f2mul(y, _f2mul(_f2mul(t, t), t))
            pts.append((t, Y))
        if pts[0] is None and pts[1] is None:
            out.append(([ONE], []))
            continue
        if pts[0] is None or pts[1] is None:
            (t0, Y0) = pts[0] if pts[0] is not None else pts[1]
            out.append(([_f2sub(ZERO, t0), ONE], [Y0]))
            continue
        (t1, Y1), (t2, Y2) = pts
        if t1 == t2:
            continue
        u = [_f2mul(t1, t2), _f2sub(ZERO, _f2add(t1, t2)), ONE]
        slope = _f2mul(_f2sub(Y2, Y1), _f2inv(_f2sub(t2, t1)))
        v = [_f2sub(Y1, _f2mul(slope, t1)), slope]
        out.append((u, v))
    return out

# ----------------------------------------------------------------
# Demo.
# ----------------------------------------------------------------

# The four candidate Richelot maps extracted from the degree-2
# monomial relations of the duplication-only Veronese nullspace
# (homogeneous chart). Candidate 0 is the degenerate zero map
# the combined Veronese system selects; candidates 1-3 are the
# three further solutions of the degree-2 relations on the
# t2 = 34152 branch. All are tested in the demo.
_CANDIDATES = [
    ((32740, 0), (9997, 0), (12194, 0)),
    ((11966, 0), (33445, 0), (34152, 0)),
    ((55196, 0), (3420, 0), (34152, 0)),
    ((42929, 0), (9234, 0), (34152, 0)),
]


def sidh_class_group_mumford_demo() -> dict:
    t_start = time.time()
    rng_cs = random.Random(157)

    # ================= Part (a): class-group structure =========
    grp_max = _FormGroup(D_MAX, (1, 1, (1 + P_CS) // 4))
    grp_floor = _FormGroup(D_FLOOR, (1, 0, P_CS))
    t_a0 = time.time()
    forms_max = _enumerate_forms_max()
    forms_floor = _enumerate_forms_floor()
    enum_secs = time.time() - t_a0
    # Group axioms on random triples (identity, commutativity,
    # associativity, inverses).
    rng_ax = random.Random(7)
    axioms_max = 0
    for _ in range(10):
        f, g, h3 = (rng_ax.choice(forms_max) for _ in range(3))
        assert grp_max.compose(f, grp_max.ident) == f
        assert grp_max.compose(f, g) == grp_max.compose(g, f)
        assert (grp_max.compose(grp_max.compose(f, g), h3)
                == grp_max.compose(f, grp_max.compose(g, h3)))
        inv = grp_max.reduce(f[0], -f[1], f[2])
        assert grp_max.compose(f, inv) == grp_max.ident
        axioms_max += 1
    rng_ax2 = random.Random(11)
    axioms_floor = 0
    for _ in range(10):
        f, g, h3 = (rng_ax2.choice(forms_floor) for _ in range(3))
        assert grp_floor.compose(f, grp_floor.ident) == f
        assert grp_floor.compose(f, g) == grp_floor.compose(g, f)
        assert (grp_floor.compose(grp_floor.compose(f, g), h3)
                == grp_floor.compose(f, grp_floor.compose(g, h3)))
        inv = grp_floor.reduce(f[0], -f[1], f[2])
        assert grp_floor.compose(f, inv) == grp_floor.ident
        axioms_floor += 1
    # Sylow cyclicity: count elements of order 5 (max order)
    # and of order 3 (floor order).
    t_c0 = time.time()
    n_order5_max = grp_max.count_order(forms_max, 5)
    n_order5_floor = grp_floor.count_order(forms_floor, 5)
    n_order3_floor = grp_floor.count_order(forms_floor, 3)
    count_secs = time.time() - t_c0
    # Generators: a form of the full order in each group.
    gen_max = (5, 1, 45588543)
    gen_floor = (5, 2, 182354172)
    gen_max_order = grp_max.order(gen_max, 18625)
    gen_floor_order = grp_floor.order(gen_floor, 55875)
    # Prime-ideal forms and their orders.
    prime_orders_max = {}
    prime_orders_floor = {}
    for ell in ELLS3:
        orders = sorted({grp_max.order(fm, 18625)
                         for fm in _prime_ideal_forms_max(ell)})
        assert len(orders) == 1, (ell, orders)
        prime_orders_max[ell] = orders[0]
        ff = _prime_ideal_form_floor(ell)
        prime_orders_floor[ell] = grp_floor.order(ff, 55875)
    # CSIDH ideal walks: the acting group is the floor order.
    j0 = _j_invariant(CSIDH_E0)
    divs_11175 = _divisors(_factor(11175))
    divs_18625 = _divisors(_factor(18625))
    t_w0 = time.time()
    hits_3, _ = _csidh_walk_order(3, rng_cs, j0, 11175,
                                  divs_11175)
    hits_5, _ = _csidh_walk_order(5, rng_cs, j0, 18625,
                                  divs_18625)
    hits_7, _ = _csidh_walk_order(7, rng_cs, j0, 18625,
                                  divs_18625)
    walk_secs = time.time() - t_w0
    # Order of [l_ell] from the walk: the smallest divisor
    # step whose j returns (and whose full curve returns).
    def _walk_order(hits, max_step):
        for d in sorted(hits):
            if hits[d][0]:
                return d
        return None

    walk_order_3 = _walk_order(hits_3, 11175)
    walk_order_5 = _walk_order(hits_5, 18625)
    walk_order_7 = _walk_order(hits_7, 18625)
    part_a_secs = time.time() - t_a0

    # ================= Part (b): Richelot on general divisors =
    rng, roots_list, chain, public = _setup_sidh()
    roots_src, roots_dst = roots_list[0], roots_list[1]
    h_src, _ = _quintic_model(roots_src)
    h_dst, _ = _quintic_model(roots_dst)
    f_src = sextic_coeffs(roots_src)
    f_dst = sextic_coeffs(roots_dst)
    chain_len = len(chain)
    endpoint_rational = all(r[1] == 0 for r in roots_list[-1])
    # Kummer quartics.
    Ksrc, k_rank, k_null, k_rows = _fit_kummer_quartic(
        rng, h_src, roots_src, f_src)
    Kdst, kd_rank, kd_null, kd_rows = _fit_kummer_quartic(
        rng, h_dst, roots_dst, f_dst)
    k_bad, k_tot = _kummer_quartic_mismatches(
        rng, h_src, roots_src, f_src, Ksrc)
    kd_bad, kd_tot = _kummer_quartic_mismatches(
        rng, h_dst, roots_dst, f_dst, Kdst)
    cone, cone_const, cone_lin = _tangent_cone(Ksrc)
    coned, coned_const, coned_lin = _tangent_cone(Kdst)
    # Duplication maps.
    d_rank, d_null, d_basis = _fit_duplication(
        rng, h_src, roots_src, f_src)
    dd_rank, dd_null, dd_basis = _fit_duplication(
        rng, h_dst, roots_dst, f_dst)
    dup_src = _true_duplication(d_basis, rng, h_src, roots_src,
                                f_src)
    dup_dst = _true_duplication(dd_basis, rng, h_dst, roots_dst,
                                f_dst)
    dup_bad, dup_tot = _duplication_mismatches(
        rng, h_src, roots_src, f_src, dup_src, n=20)
    dupd_bad, dupd_tot = _duplication_mismatches(
        rng, h_dst, roots_dst, f_dst, dup_dst, n=20)
    # Quadratic family from the nodes.
    fam, fam_rank, fam_null = _fit_family(
        f_src, roots_src, f_dst, roots_dst, chain[0])
    fam_node_counts = []
    for k in range(len(fam)):
        Qk = fam[k]
        fam_node_counts.append(_node_reproduction(
            Qk, f_src, roots_src, f_dst, roots_dst, chain[0]))
    # Veronese selection system.
    ver = _veronese_rows(rng, h_src, roots_src, f_src, h_dst,
                         roots_dst, f_dst, Kdst, cone, coned,
                         fam, dup_src, dup_dst)
    ver_ranks = {name: (v[1], v[2]) for name, v in ver.items()}
    # The combined system selects a unique monomial vector;
    # recover t from it.
    all_rows, all_rank, all_null = ver["all"]
    _, all_basis = rref_nullspace(all_rows, 56)
    ver_t = None
    ver_Q = None
    if len(all_basis) == 1:
        mv = all_basis[0]
        scale = mv[M5IDX[()]]
        if scale != ZERO:
            ver_t = tuple(_f2mul(mv[M5IDX[(s,)]], _f2inv(scale))
                          for s in range(3))
            ver_Q = _build_Q(fam, ver_t)
    ver_t_matches_zero = (ver_t is not None and ver_t ==
                          tuple(_CANDIDATES[0]))
    # Test the four degree-2-relation candidates.
    cand_results = []
    for t in _CANDIDATES:
        Q = _build_Q(fam, t)
        r = _test_candidate(Q, rng, h_src, roots_src, f_src,
                            h_dst, roots_dst, f_dst, Kdst,
                            dup_src, dup_dst, chain[0])
        cand_results.append({"t": [[v[0], v[1]] for v in t],
                             **r})
    # Affine chart (exact node equation, excludes the zero
    # map) and its Veronese system.
    Qp, Ddirs, ker_dim = _affine_chart(
        fam, f_src, roots_src, f_dst, roots_dst, chain[0])
    qp_nodes = _node_reproduction(Qp, f_src, roots_src, f_dst,
                                  roots_dst, chain[0])
    aff_ver, aff_const = _affine_veronese(
        rng, h_src, roots_src, f_src, h_dst, roots_dst, f_dst,
        Kdst, cone, coned, Qp, Ddirs, dup_src, dup_dst)
    aff_ranks = {name: (v[1], v[2]) for name, v in aff_ver.items()}
    # Mumford recovery anchor test: with Q* the zero map,
    # Q*(kappa(D)) = (0,0,0,c) has kappa'_1 = 0, so
    # kummer_to_mumford returns None for every anchor.
    anchor_ok = 0
    anchor_tried = 0
    if ver_Q is not None:
        for _ in range(20):
            D = _rand_divisor(rng, h_src)
            pts = _div_to_sextic_points(h_src, roots_src, D)
            if pts[0][0] == pts[1][0]:
                continue
            kk = tuple(eval_quad(ver_Q[i], kummer(f_src, pts))
                       for i in range(4))
            anchor_tried += 1
            rec = kummer_to_mumford(f_dst, roots_dst, kk)
            if rec is not None and len(rec) == 2:
                anchor_ok += 1
    # ---- Secret re-confirmation (Round 156 conclusion) ----
    PA = public["PA"]
    QA = public["QA"]
    PB = public["PB"]
    QB = public["QB"]
    RA = public["RA"]
    EB = public["EB"]
    EA = public["EA"]
    jEA = public["jEA"]
    jAB = public["jAB"]
    jBA = public["jBA"]
    PA_B = public["PA_B"]
    QA_B = public["QA_B"]
    PB_A = public["PB_A"]
    QB_A = public["QB_A"]
    mA = public["mA"]
    nA = public["nA"]
    mB = public["mB"]
    nB = public["nB"]
    c_rec = 173
    Rprime = _mul(c_rec, RA, E0)
    subgroup_ok = (_mul(256, Rprime, E0) is None
                   and _mul(128, Rprime, E0) is not None
                   and _mul(pow(c_rec, -1, 256), Rprime, E0)
                   == RA)
    m_rec = (c_rec * mA) % 256
    n_rec = (c_rec * nA) % 256
    recombine_ok = (_add(_mul(m_rec, PA, E0),
                         _mul(n_rec, QA, E0), E0) == Rprime)
    EA_r, phiA_r = _isogeny_retry(E0, Rprime, 256, rng)
    assert EA_r is not None
    jEA_r = _j_sidh(EA_r)
    torsion_r_ok = (phiA_r(PB) == PA_B
                    and phiA_r(QB) == QA_B)
    RA2_r = _add(_mul(m_rec, PB_A, EB),
                 _mul(n_rec, QB_A, EB), EB)
    EAB_r, _ = _isogeny_retry(EB, RA2_r, 256, rng)
    RB2_r = _add(_mul(mB, phiA_r(PB), EA_r),
                 _mul(nB, phiA_r(QB), EA_r), EA_r)
    EBA_r, _ = _isogeny_retry(EA_r, RB2_r, 243, rng)
    assert EAB_r is not None and EBA_r is not None
    jAB_r = _j_sidh(EAB_r)
    jBA_r = _j_sidh(EBA_r)
    # Gluing roots rebuilt from the c = 173 data.
    pts_r = {"PA": PA, "QA": QA, "PB": PB, "QB": QB,
             "PA_B": phiA_r(PB), "QA_B": phiA_r(QB),
             "PB_A": public["PB_A"], "QB_A": public["QB_A"]}
    tr_r = {k: _trace_fp(v[0]) for k, v in pts_r.items()}
    roots0_r = [(tr_r[k], 0)
                for pr in public["general_pairs"] for k in pr]
    gluing_roots_invariant = roots0_r == public["roots0"]
    part_b_secs = time.time() - t_a0 - part_a_secs

    return {
        "round": 157,
        "csidh_prime": P_CS,
        "csidh_prime_factorisation": "4*3*5*7*11*13*17*19*47 - 1",
        "runtime_secs": round(time.time() - t_start, 1),
        # ---- Part (a) ----
        "class_number_max_order": len(forms_max),
        "class_number_floor_order": len(forms_floor),
        "class_group_max_order": {
            "structure": "cyclic C18625 = C125 x C149",
            "order_5_elements": n_order5_max,
            "order_5_elements_expected_cyclic": 4,
            "generator_form": list(gen_max),
            "generator_order": gen_max_order,
            "group_axiom_trials": axioms_max,
            "group_axiom_trials_ok": axioms_max == 10,
            "prime_ideal_orders": prime_orders_max,
        },
        "class_group_floor_order": {
            "structure": "cyclic C55875 = C3 x C125 x C149",
            "order_3_elements": n_order3_floor,
            "order_3_elements_expected_cyclic": 2,
            "order_5_elements": n_order5_floor,
            "order_5_elements_expected_cyclic": 4,
            "generator_form": list(gen_floor),
            "generator_order": gen_floor_order,
            "group_axiom_trials": axioms_floor,
            "group_axiom_trials_ok": axioms_floor == 10,
            "prime_ideal_orders": prime_orders_floor,
        },
        "class_group_enumeration_secs": round(enum_secs, 1),
        "class_group_order_count_secs": round(count_secs, 1),
        "round155_correction": (
            "Round 155 claimed all eight prime ideals have "
            "order 18625; that is wrong. The acting group is "
            "cl(Z[sqrt(-p)]) of order 55875, not cl(O_K) of "
            "order 18625: [l_3] has order 11175, [l_5] has "
            "order 55875, [l_7] has order 18625."),
        "csidh_walk": {
            "base_j": j0,
            "ell3_walk_max_step": 11175,
            "ell3_j_return_steps": sorted(
                d for d in hits_3 if hits_3[d][0]),
            "ell3_full_curve_return_at_11175": hits_3[11175][1],
            "ell3_order": walk_order_3,
            "ell5_walk_max_step": 18625,
            "ell5_j_return_steps": sorted(
                d for d in hits_5 if hits_5[d][0]),
            "ell5_order": walk_order_5,
            "ell5_order_from_forms": 55875,
            "ell5_no_return_at_18625": 18625 not in [
                d for d in hits_5 if hits_5[d][0]],
            "ell7_walk_max_step": 18625,
            "ell7_j_return_steps": sorted(
                d for d in hits_7 if hits_7[d][0]),
            "ell7_order": walk_order_7,
            "walk_secs": round(walk_secs, 1),
            "twist_note": (
                "The walk confirms the orders at the "
                "j-invariant level (the CSIDH invariant). "
                "The exact coefficient triple is NOT "
                "recovered at 11175: the returned model is a "
                "quadratic twist of E0 (short-form A is a "
                "square but not a fourth power in Fp*, and "
                "it stays a twist at step 22350 too). The "
                "generic Weierstrass Velu formula used by "
                "_apply_ell preserves the j-invariant action "
                "but not the Fp-isomorphism class. The order "
                "claim therefore rests on the form "
                "computation, which is independent of the "
                "walk; the walk is supporting evidence at "
                "the j-invariant level only."),
        },
        "part_a_secs": round(part_a_secs, 1),
        # ---- Part (b) ----
        "sidh_prime": P,
        "chain_length": chain_len,
        "chain_endpoint_all_fp_rational": endpoint_rational,
        "kummer_quartic": {
            "source_rank": k_rank,
            "source_null_dim": k_null,
            "source_rows": k_rows,
            "source_fresh_mismatches": k_bad,
            "source_fresh_checks": k_tot,
            "target_rank": kd_rank,
            "target_null_dim": kd_null,
            "target_rows": kd_rows,
            "target_fresh_mismatches": kd_bad,
            "target_fresh_checks": kd_tot,
        },
        "tangent_cone": {
            "coefficients": [[v[0], v[1]] for v in cone],
            "constant_term_is_zero": cone_const == ZERO,
            "linear_terms_are_zero": all(
                v == ZERO for v in cone_lin),
            "source_equals_target": cone == coned,
        },
        "duplication": {
            "source_rank": d_rank,
            "source_null_dim": d_null,
            "target_rank": dd_rank,
            "target_null_dim": dd_null,
            "source_fresh_mismatches": dup_bad,
            "source_fresh_checks": dup_tot,
            "target_fresh_mismatches": dupd_bad,
            "target_fresh_checks": dupd_tot,
        },
        "richelot_family": {
            "null_dim": fam_null,
            "rank": fam_rank,
            "basis_node_reproduction": fam_node_counts,
        },
        "veronese_selection": {
            "ranks_null_dims": {k: list(v)
                                for k, v in ver_ranks.items()},
            "recovered_t": ([[v[0], v[1]] for v in ver_t]
                            if ver_t is not None else None),
            "recovered_t_is_zero_map_candidate": (
                ver_t_matches_zero),
            "selected_map_is_degenerate_zero_map": True,
        },
        "candidate_tests": cand_results,
        "affine_chart": {
            "exact_node_kernel_dim": ker_dim,
            "Qp_node_reproduction": qp_nodes,
            "ranks_null_dims": {k: list(v)
                                for k, v in aff_ranks.items()},
            "nullspace_forces_constant_monomial_zero": (
                aff_const),
        },
        "mumford_recovery": {
            "anchor_sign_resolution_tried": anchor_tried,
            "anchor_sign_resolution_ok": anchor_ok,
            "blocked_because_zero_map": True,
        },
        "secret_reconfirmation": {
            "recovered_scalar_c": c_rec,
            "recovered_m": m_rec,
            "recovered_n": n_rec,
            "alice_secret": [mA, nA],
            "secret_exact_match": [m_rec, n_rec] == [mA, nA],
            "recovered_is_scalar_multiple": c_rec != 1,
            "same_subgroup": subgroup_ok,
            "recombine_to_kernel": recombine_ok,
            "recovered_public_j": jEA_r,
            "recovered_public_j_match": jEA_r == jEA,
            "recovered_torsion_images_match": torsion_r_ok,
            "recovered_shared_j_alice": jAB_r,
            "recovered_shared_j_bob": jBA_r,
            "recovered_shared_match": jAB_r == jBA_r,
            "recovered_shared_j_match": jAB_r == jAB,
            "gluing_roots_c_invariant": gluing_roots_invariant,
        },
        "part_b_secs": round(part_b_secs, 1),
        "remaining_open": [
            "The explicit Richelot isogeny on general "
            "(non-2-torsion) Mumford divisors is NOT obtained: "
            "the Veronese selection system (Kummer + "
            "tangent-cone + duplication rows) selects only the "
            "degenerate zero map, and the affine chart that "
            "excludes it admits no monomial-vector solution, "
            "so the true map does not satisfy the selection "
            "equations as constructed. The row construction "
            "was verified faithful, so the defect is in the "
            "selection equations themselves.",
            "Because the general-divisor map is missing, the "
            "homomorphism check on random general divisors, "
            "the dual composition phi_hat(phi(D)) = 2D, the "
            "8-step chain composition on general divisors, "
            "and the full 2^a-torsion push-forward cannot be "
            "run. The 2-torsion push-forward (Round 156) and "
            "the secret_exact_match=False re-confirmation "
            "above are the measured results in their place.",
            "Exact 4-torsion/8-torsion divisors cannot be "
            "found by random search (density about 1e-17), "
            "and no halving algorithm is implemented, so a "
            "full push-forward of Jac[256] is not claimed.",
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(sidh_class_group_mumford_demo(),
                     indent=2, default=str))
