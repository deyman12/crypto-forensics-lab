"""SIKE key recovery at a larger prime via the Weil
pairing (Round 154).

Round 153 recovered Alice's SIDH secret scalars from
her kernel at p = 62207 (Alice 2^8, Bob 3^5): the
Weil pairing e_256 on E0[256] reduces the recovery
to a discrete log in the group of 256-th roots of
unity, solved by brute force over 0..255. This module
scales the same attack up:

- A larger prime p = 2^a * 3^b - 1 with a = 15,
  b = 8, so p = 214990847 and p + 1 = 2^15 * 3^8.
  Primality is verified inside the demo with a
  self-contained deterministic Miller-Rabin (bases
  2, 7, 61, exact for n < 2^32). The -1 form is what
  the SIDH setup needs: E0(Fp2) has order (p+1)^2,
  so the full 2^15- and 3^8-torsion lives on E0
  over Fp2, and p == 3 (mod 4) keeps the Fp2 square
  root formula working.
- Alice's secret is a 2^15-isogeny, Bob's a
  3^8-isogeny; both sides still arrive at the same
  shared j-invariant.
- The discrete log now lives in the group of
  2^15-th roots of unity (order 32768). Brute force
  over 32768 values still works, but the shipped
  method is Pohlig-Hellman bit-by-bit for the
  2-group: with g of order 2^a and h = g^m, bit i
  of m is read off (h * g^-m_low)^(2^(a-1-i)),
  which is 1 or the unique element of order 2.
  Cost is O(a^2) Fp2 multiplications instead of
  O(2^a). Brute force is still run as a cross-check
  and both costs are reported.
- The SIDH helpers in sidh_richelot.py are tied to
  its global P = 62207, so the helpers needed here
  (Fp2 arithmetic, curve arithmetic, Velu isogeny,
  basis search, Miller/Weil pairing) are copied
  into this module, parametrised by the new prime
  PL. Nothing in the shared module is touched or
  re-bound, so the Round 152/153 demos are
  unaffected.

Verification, as in Round 153: the recovered
(m, n) recombines to the kernel generator RA
exactly, and re-running Alice's isogeny with the
recovered secret reproduces the published public
j-invariant and Bob's torsion images. The shared
j-invariant is also checked from both sides.
"""
import random
import time

# The larger prime: 2^15 * 3^8 - 1 = 214990847.
A_EXP = 15
B_EXP = 8
PL = 2 ** A_EXP * 3 ** B_EXP - 1
N2L = (PL + 1) ** 2
ZERO = (0, 0)
ONE = (1, 0)
E0 = (ZERO, ONE, ZERO)


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^32 (bases
    2, 7, 61). Self-contained; shipped modules must
    be stdlib-only."""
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


def _f2add(x, y):
    return ((x[0] + y[0]) % PL, (x[1] + y[1]) % PL)


def _f2sub(x, y):
    return ((x[0] - y[0]) % PL, (x[1] - y[1]) % PL)


def _f2mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % PL,
            (x[0] * y[1] + x[1] * y[0]) % PL)


def _f2inv(x):
    d = (x[0] * x[0] + x[1] * x[1]) % PL
    iv = pow(d, -1, PL)
    return (x[0] * iv % PL, (-x[1]) * iv % PL)


def _f2sqrt(x):
    """Square root in Fp2 via the norm formula
    (needs PL == 3 mod 4)."""
    u, v = x
    if x == ZERO:
        return ZERO
    N = (u * u + v * v) % PL
    r = pow(N, (PL + 1) // 4, PL)
    if (r * r) % PL != N:
        return None
    inv2 = pow(2, -1, PL)
    for rr in (r, (-r) % PL):
        s2 = ((u + rr) * inv2) % PL
        s = pow(s2, (PL + 1) // 4, PL)
        if (s * s) % PL != s2:
            continue
        if s == 0:
            t2 = (-u) % PL
            t = pow(t2, (PL + 1) // 4, PL)
            if (t * t) % PL == t2:
                return (0, t)
            continue
        t = (v * pow(2 * s, -1, PL)) % PL
        if _f2mul((s, t), (s, t)) == x:
            return (s, t)
    return None


def _add(Pt, Qt, c):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and _f2add(y1, y2) == ZERO:
        return None
    if Pt == Qt:
        lam = _f2mul(
            _f2add(_f2add(_f2mul((3, 0), _f2mul(x1, x1)),
                          _f2mul((2, 0), _f2mul(a2, x1))), a4),
            _f2inv(_f2mul((2, 0), y1)))
    else:
        lam = _f2mul(_f2sub(y2, y1), _f2inv(_f2sub(x2, x1)))
    x3 = _f2sub(_f2sub(_f2sub(_f2mul(lam, lam), a2), x1), x2)
    y3 = _f2sub(_f2mul(lam, _f2sub(x1, x3)), y1)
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
        x = (rng.randrange(PL), rng.randrange(PL))
        rhs = _f2add(_f2add(_f2add(
            _f2mul(_f2mul(x, x), x),
            _f2mul(a2, _f2mul(x, x))), _f2mul(a4, x)), a6)
        rt = _f2sqrt(rhs)
        if rt is not None:
            return (x, rt)


def _j_invariant(c):
    a2, a4, a6 = c
    inv3 = _f2inv((3, 0))
    ap = _f2sub(a4, _f2mul(_f2mul(a2, a2), inv3))
    bp = _f2add(
        _f2sub(a6, _f2mul(_f2mul(a2, a4), inv3)),
        _f2mul((2, 0), _f2mul(_f2mul(a2, a2),
                              _f2mul(a2, _f2inv((27, 0))))))
    den = _f2add(_f2mul((4, 0), _f2mul(_f2mul(ap, ap), ap)),
                 _f2mul((27, 0), _f2mul(bp, bp)))
    if den == ZERO:
        return None
    return _f2mul(_f2mul((1728, 0),
                         _f2mul((4, 0), _f2mul(_f2mul(ap, ap), ap))),
                  _f2inv(den))


def _solve3(rows):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] != ZERO), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = _f2inv(M[col][col])
        M[col] = [_f2mul(v, inv) for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != ZERO:
                f = M[r][col]
                M[r] = [_f2sub(M[r][k], _f2mul(f, M[col][k]))
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng):
    """Quotient of c by <Pt> (order ell) via Velu
    averaging. Returns (codomain, phi) or (None, None)."""
    import itertools
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c)

    def phi(R):
        xs = ZERO
        ys = ZERO
        for S in G:
            T = _add(R, S, c)
            if T is None:
                return None
            xs = _f2add(xs, T[0])
            ys = _f2add(ys, T[1])
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 60:
        R = _find_point(c, rng)
        T = phi(R)
        if T is not None:
            imgs.append(T)
        tries += 1
    if len(imgs) < 3:
        return None, None
    for combo in itertools.combinations(range(len(imgs)), 3):
        rows = []
        for i in combo:
            X, Y = imgs[i]
            rows.append([_f2mul(X, X), X, ONE,
                         _f2sub(_f2mul(Y, Y),
                                _f2mul(_f2mul(X, X), X))])
        sol = _solve3(rows)
        if sol is None:
            continue
        A2, A4, A6 = sol

        def oncurve(Pt):
            X, Y = Pt
            return _f2sub(
                _f2mul(Y, Y),
                _f2add(_f2add(_f2add(_f2mul(_f2mul(X, X), X),
                                    _f2mul(A2, _f2mul(X, X))),
                              _f2mul(A4, X)), A6)) == ZERO

        if not all(oncurve(Pt) for Pt in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng)
            T = phi(R)
            if T is None:
                continue
            if not oncurve(T):
                good = False
                break
        if good:
            return (A2, A4, A6), phi
    return None, None


def _point_of_order(c, rng, order, cofactor, half):
    for _ in range(80):
        R = _find_point(c, rng)
        Q = _mul(cofactor, R, c)
        if (Q is not None and _mul(order, Q, c) is None
                and _mul(half, Q, c) is not None):
            return Q
    return None


def _find_basis(c, rng, order, cofactor, half):
    P1 = _point_of_order(c, rng, order, cofactor, half)
    if P1 is None:
        return None
    sub = set()
    Q = None
    for _ in range(order):
        sub.add(Q)
        Q = _add(Q, P1, c)
    for _ in range(150):
        P2 = _point_of_order(c, rng, order, cofactor, half)
        if P2 is not None and P2 not in sub:
            return (P1, P2)
    return None


def _line(A, B, Q, c):
    """Line through A and B evaluated at Q (Fp2).
    Returns the Fp2 value l_{A,B}(Q)."""
    if A is None:
        return ONE
    if B is None:
        return ONE
    a2, a4, _a6 = c
    x1, y1 = A
    x2, y2 = B
    if x1 == x2 and _f2add(y1, y2) == ZERO:
        # Vertical line x - x1.
        return _f2sub(Q[0], x1)
    if A == B and y1 == ZERO:
        # Point of order 2: the tangent is vertical.
        return _f2sub(Q[0], x1)
    if A == B:
        lam = _f2mul(
            _f2add(_f2add(_f2mul((3, 0), _f2mul(x1, x1)),
                              _f2mul((2, 0), _f2mul(a2, x1))),
                   a4),
            _f2inv(_f2mul((2, 0), y1)))
    else:
        lam = _f2mul(_f2sub(y2, y1), _f2inv(_f2sub(x2, x1)))
    # (y_Q - y1) - lam * (x_Q - x1)
    return _f2sub(_f2sub(Q[1], y1),
                  _f2mul(lam, _f2sub(Q[0], x1)))


def _miller(Pt, Q, m, c):
    """Miller function f_{m,Pt}(Q)."""
    f = ONE
    T = Pt
    bits = bin(m)[3:]
    for bit in bits:
        # Doubling: f = f^2 * l_{T,T}(Q) / v_{2T}(Q).
        f = _f2mul(_f2mul(f, f), _line(T, T, Q, c))
        T2 = _add(T, T, c)
        if T2 is not None:
            f = _f2mul(f, _f2inv(_f2sub(Q[0], T2[0])))
        # (If 2T is infinity the vertical line is 1.)
        T = T2
        if bit == "1":
            # Addition: f = f * l_{T,Pt}(Q) / v_{T+Pt}(Q).
            f = _f2mul(f, _line(T, Pt, Q, c))
            T3 = _add(T, Pt, c)
            if T3 is not None:
                f = _f2mul(f, _f2inv(_f2sub(Q[0], T3[0])))
            T = T3
    return f


def _weil_pairing(Pt, Qt, m, c):
    """Weil pairing e_m(Pt, Qt) = f_{m,Pt}(Qt) /
    f_{m,Qt}(Pt)."""
    return _f2mul(_miller(Pt, Qt, m, c),
                  _f2inv(_miller(Qt, Pt, m, c)))


def _dlog_pohlig_hellman(g, h, a):
    """Discrete log in the 2-group <g> of order 2^a:
    find m in [0, 2^a) with g^m == h, bit by bit.
    Returns (m, cost) where cost counts Fp2
    multiplications (squarings included)."""
    # g2 = g^(2^(a-1)): the unique element of order 2.
    g2 = g
    for _ in range(a - 1):
        g2 = _f2mul(g2, g2)
    # Precompute g^(-2^i) for the running correction.
    ginv = _f2inv(g)
    ginv_pow2 = [ginv]
    for _ in range(a - 1):
        ginv_pow2.append(_f2mul(ginv_pow2[-1],
                                ginv_pow2[-1]))
    m = 0
    cur = h
    cost = 0
    for i in range(a):
        # t = cur^(2^(a-1-i)) == g2^(bit i of m).
        t = cur
        for _ in range(a - 1 - i):
            t = _f2mul(t, t)
            cost += 1
        if t == g2:
            m += 1 << i
            cur = _f2mul(cur, ginv_pow2[i])
            cost += 1
    return m, cost


def _dlog_bruteforce(g, h, order):
    """Brute-force discrete log: smallest k in
    [0, order) with g^k == h. Returns (k, steps)."""
    cur = ONE
    for k in range(order):
        if cur == h:
            return k, k + 1
        cur = _f2mul(cur, g)
    return None, order


def _run(a, b, mA, nA, mB, nB, seed):
    """SIDH key exchange at p = 2^a * 3^b - 1 and
    Weil-pairing recovery of Alice's secret. The
    module-global prime PL must already match
    2^a * 3^b - 1."""
    t0 = time.time()
    p = 2 ** a * 3 ** b - 1
    prime_form = "2^%d * 3^%d - 1" % (a, b)
    prime_ok = _is_prime(p) and p == PL
    degA = 2 ** a
    degB = 3 ** b
    rng = random.Random(seed)
    N2 = (p + 1) ** 2
    B2a = _find_basis(E0, rng, degA, N2 // degA ** 2,
                      degA // 2)
    B3b = _find_basis(E0, rng, degB, N2 // degB ** 2,
                      degB // 3)
    assert B2a is not None and B3b is not None
    PA, QA = B2a
    PB, QB = B3b
    RA = _add(_mul(mA, PA, E0), _mul(nA, QA, E0), E0)
    RB = _add(_mul(mB, PB, E0), _mul(nB, QB, E0), E0)
    # The kernels must have full order, else the
    # isogeny degrees would not be 2^a / 3^b.
    kernelA_full = (_mul(degA, RA, E0) is None
                    and _mul(degA // 2, RA, E0) is not None)
    kernelB_full = (_mul(degB, RB, E0) is None
                    and _mul(degB // 3, RB, E0) is not None)
    assert kernelA_full and kernelB_full
    EA, phiA = _isogeny(E0, RA, degA, rng)
    EB, phiB = _isogeny(E0, RB, degB, rng)
    assert EA is not None and EB is not None
    PA_B = phiA(PB)
    QA_B = phiA(QB)
    PB_A = phiB(PA)
    QB_A = phiB(QA)
    RA2 = _add(_mul(mA, PB_A, EB), _mul(nA, QB_A, EB), EB)
    EAB, _ = _isogeny(EB, RA2, degA, rng)
    RB2 = _add(_mul(mB, PA_B, EA), _mul(nB, QA_B, EA), EA)
    EBA, _ = _isogeny(EA, RB2, degB, rng)
    assert EAB is not None and EBA is not None
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    jEA = _j_invariant(EA)
    jEB = _j_invariant(EB)
    # The attack: recover (mA, nA) from the kernel
    # generator RA with the Weil pairing.
    g = _weil_pairing(PA, QA, degA, E0)
    # g must have order exactly 2^a.
    g_pow = g
    for _ in range(a):
        g_pow = _f2mul(g_pow, g_pow)
    g_pow_half = g
    for _ in range(a - 1):
        g_pow_half = _f2mul(g_pow_half, g_pow_half)
    pairing_base_order = (degA if g_pow == ONE
                         and g_pow_half != ONE else None)
    assert pairing_base_order == degA
    # e(RA, QA) = g^mA, e(PA, RA) = g^nA.
    e_ra_qa = _weil_pairing(RA, QA, degA, E0)
    e_pa_ra = _weil_pairing(PA, RA, degA, E0)
    m_rec, ph_cost_m = _dlog_pohlig_hellman(g, e_ra_qa, a)
    n_rec, ph_cost_n = _dlog_pohlig_hellman(g, e_pa_ra, a)
    # Cross-check: brute force over the 2^a values,
    # and the direct check g^m == h.
    m_bf, bf_steps_m = _dlog_bruteforce(g, e_ra_qa, degA)
    n_bf, bf_steps_n = _dlog_bruteforce(g, e_pa_ra, degA)
    ph_ok = (m_rec == m_bf and n_rec == n_bf)
    # Verify: recombine to RA, and re-run Alice's
    # isogeny with the recovered secret.
    RA_rec = _add(_mul(m_rec, PA, E0), _mul(n_rec, QA, E0),
                  E0)
    recombine_ok = RA_rec == RA
    EA_rec, phiA_rec = _isogeny(E0, RA_rec, degA, rng)
    assert EA_rec is not None
    jEA_rec = _j_invariant(EA_rec)
    PA_B_rec = phiA_rec(PB)
    QA_B_rec = phiA_rec(QB)
    torsion_rec_ok = (PA_B_rec == PA_B and QA_B_rec == QA_B)
    return {
        "prime": p,
        "a": a,
        "b": b,
        "prime_form": prime_form,
        "prime_verified_miller_rabin": prime_ok,
        "alice_degree": degA,
        "bob_degree": degB,
        "alice_secret": [mA, nA],
        "bob_secret": [mB, nB],
        "alice_public_j": jEA,
        "bob_public_j": jEB,
        "shared_j_alice": jAB,
        "shared_j_bob": jBA,
        "shared_match": jAB == jBA,
        "kernel_order_full": kernelA_full and kernelB_full,
        "pairing_base_order": pairing_base_order,
        "dlog_method": "pohlig-hellman-bit-by-bit",
        "dlog_ph_cost_fp2_muls": ph_cost_m + ph_cost_n,
        "dlog_bruteforce_crosscheck_steps": (
            bf_steps_m + bf_steps_n),
        "dlog_bruteforce_crosscheck_ok": ph_ok,
        "recovered_m": m_rec,
        "recovered_n": n_rec,
        "secret_recovered": [m_rec, n_rec] == [mA, nA],
        "recombine_to_kernel": recombine_ok,
        "recovered_public_j": jEA_rec,
        "recovered_public_j_match": jEA_rec == jEA,
        "recovered_torsion_images_match": torsion_rec_ok,
        "total_seconds": round(time.time() - t0, 1),
    }


def sidh_secret_recovery_large_demo() -> dict:
    """SIDH secret recovery via the Weil pairing at
    the larger prime p = 2^15 * 3^8 - 1."""
    return _run(A_EXP, B_EXP, 12345, 23456, 1234, 4321,
                PL)
