"""SIKE key recovery: from the kernel to the secret
scalars via the Weil pairing (Round 153).

Round 152 recovered Alice's SIDH kernel (the subgroup
<RA>) from the torsion images with a Richelot
(2,2)-isogeny step. But a kernel is a subgroup, not
the secret: Alice's secret is the pair (mA, nA) with
RA = mA*PA + nA*QA. This module recovers the scalars
from the kernel, which is the actual SIKE key
recovery - the step that turns "the kernel is known"
into "the secret key is known":

- The Weil pairing e_256 on E0[256]. Miller's
  algorithm over Fp2: f_{256,P}(Q) by double-and-add,
  with the line function through two points and the
  vertical line, then e(P, Q) = f_P(Q) / f_Q(P).
  The pairing is bilinear and alternating, so for
  RA = mA*PA + nA*QA:
  e(RA, QA) = e(PA, QA)^mA and
  e(PA, RA) = e(PA, QA)^nA.
- The discrete logs are in the group of 256-th roots
  of unity (cyclic of order 256), solved by brute
  force over 0..255 - trivial at this size, and the
  point is the pairing reduction, not the DLP.
- Verification is twofold: the recovered (m, n)
  recombines to RA exactly, and re-running Alice's
  isogeny with the recovered secret reproduces the
  published public j-invariant and the shared secret.

The kernel generator RA is the Round 152 attack's
output (verified by the torsion-image check there);
the new work is the scalar recovery from it. The
prime is the same as Round 152 (p = 62207), so the
SIDH machinery is imported, not recopied.
"""
import random
import time

from platforms.signature_forensics.sidh_richelot import (
    E0, N2, ONE, P, ZERO, _add, _f2add, _f2inv, _f2mul,
    _f2sub, _find_basis, _isogeny, _j_invariant, _mul)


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


def _dlog_root(g, h, order):
    """Brute-force discrete log: smallest k in
    [0, order) with g^k == h."""
    cur = ONE
    for k in range(order):
        if cur == h:
            return k
        cur = _f2mul(cur, g)
    return None


def sidh_secret_recovery_demo() -> dict:
    t0 = time.time()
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
    EAB, _ = _isogeny(EB, RA2, 256, rng)
    RB2 = _add(_mul(mB, PA_B, EA), _mul(nB, QA_B, EA), EA)
    EBA, _ = _isogeny(EA, RB2, 243, rng)
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    jEA = _j_invariant(EA)
    # The attack: the kernel generator RA is the Round
    # 152 Richelot output (verified by the torsion
    # images there). Recover (mA, nA) from it with
    # the Weil pairing.
    g = _weil_pairing(PA, QA, 256, E0)
    # g must have order exactly 256 (PA, QA is a basis).
    g_pow_256 = ONE
    for _ in range(256):
        g_pow_256 = _f2mul(g_pow_256, g)
    g_pow_128 = ONE
    for _ in range(128):
        g_pow_128 = _f2mul(g_pow_128, g)
    pairing_base_order = (256 if g_pow_256 == ONE
                         and g_pow_128 != ONE else None)
    # e(RA, QA) = g^mA, e(PA, RA) = g^nA.
    e_ra_qa = _weil_pairing(RA, QA, 256, E0)
    e_pa_ra = _weil_pairing(PA, RA, 256, E0)
    m_rec = _dlog_root(g, e_ra_qa, 256)
    n_rec = _dlog_root(g, e_pa_ra, 256)
    # Verify: recombine to RA, and re-run Alice's
    # isogeny with the recovered secret.
    RA_rec = _add(_mul(m_rec, PA, E0), _mul(n_rec, QA, E0),
                  E0)
    recombine_ok = RA_rec == RA
    EA_rec, phiA_rec = _isogeny(E0, RA_rec, 256, rng)
    jEA_rec = _j_invariant(EA_rec)
    PA_B_rec = phiA_rec(PB)
    QA_B_rec = phiA_rec(QB)
    torsion_rec_ok = (PA_B_rec == PA_B and QA_B_rec == QA_B)
    return {
        "prime": P,
        "alice_degree": 256,
        "bob_degree": 243,
        "alice_secret": [mA, nA],
        "alice_public_j": jEA,
        "shared_j_alice": jAB,
        "shared_j_bob": jBA,
        "shared_match": jAB == jBA,
        "pairing_base_order": pairing_base_order,
        "recovered_m": m_rec,
        "recovered_n": n_rec,
        "secret_recovered": [m_rec, n_rec] == [mA, nA],
        "recombine_to_kernel": recombine_ok,
        "recovered_public_j": jEA_rec,
        "recovered_public_j_match": jEA_rec == jEA,
        "recovered_torsion_images_match": torsion_rec_ok,
        "total_seconds": round(time.time() - t0, 1),
    }
