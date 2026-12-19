"""PLONK with KZG commitments: a real SNARK, end to end.

Groth16 (Round 102) proved one circuit with a
circuit-specific trusted setup. PLONK proves any
circuit up to a size bound with one universal
setup, and its two ideas are the ones that matter:

- Arithmetization: the circuit is a table of
  gates. Each gate has three wires (a, b, c) and
  five selectors (qL, qR, qO, qM, qC); the gate
  holds when qL*a + qR*b + qO*c + qM*a*b + qC = 0.
  The circuit here proves knowledge of x with
  x^2 + x + 5 = 17, in three gates.
- The permutation argument: wires that must hold
  the same value are linked by a permutation
  sigma, and a grand-product polynomial Z(X)
  proves the linkage holds at every gate, with
  only two evaluations (at zeta and omega*zeta).

Everything is committed with KZG over the real
BLS12-381 curve (the same pairing Groth16 uses),
and every opening is verified by a pairing
equation. The setup secret tau is a small fixed
value here - toxic waste that a real ceremony
must destroy.

Measured: the prover runs in about a minute in
pure Python, dominated by the pairing checks;
each KZG opening verification is one
pairing_product call.
"""
import hashlib

from platforms.signature_forensics.bls12_381 import R_ORDER as R
from platforms.signature_forensics.round_102.groth16 import g1, g2, g1_add, g1_msm, pairing_product

N_GATES = 8
TAU = 1234567  # toxic waste: a real setup destroys this

# --- polynomial arithmetic mod R (coeffs low -> high) ---


def _padd(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = (a[i] if i < len(a) else 0) % R
        y = (b[i] if i < len(b) else 0) % R
        out.append((x + y) % R)
    return out


def _psub(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = (a[i] if i < len(a) else 0) % R
        y = (b[i] if i < len(b) else 0) % R
        out.append((x - y) % R)
    return out


def _pscale(a, s):
    return [(c * s) % R for c in a]


def _pmul(a, b):
    if not a or not b:
        return [0]
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y == 0:
                continue
            out[i + j] = (out[i + j] + x * y) % R
    return out


def _peval(p, x):
    acc = 0
    for c in reversed(p):
        acc = (acc * x + c) % R
    return acc


def _pdiv_exact(num, den):
    """Exact polynomial division; returns the quotient."""
    num = list(num)
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    den = list(den)
    while len(den) > 1 and den[-1] == 0:
        den.pop()
    if len(num) < len(den):
        return [0]
    inv_lead = pow(den[-1], -1, R)
    quot = [0] * (len(num) - len(den) + 1)
    rem = num[:]
    for i in range(len(num) - len(den), -1, -1):
        coeff = rem[i + len(den) - 1] * inv_lead % R
        quot[i] = coeff
        for j in range(len(den)):
            rem[i + j] = (rem[i + j] - coeff * den[j]) % R
    assert all(v == 0 for v in rem), "division not exact"
    return quot


def _interpolate(xs, ys):
    """Lagrange interpolation through (xs, ys)."""
    n = len(xs)
    result = [0]
    for i in range(n):
        num = [1]
        den = 1
        for j in range(n):
            if i == j:
                continue
            num = _pmul(num, [(-xs[j]) % R, 1])
            den = den * (xs[i] - xs[j]) % R
        term = _pscale(num, ys[i] * pow(den, -1, R) % R)
        result = _padd(result, term)
    return result


def _omega():
    for g in (7, 11, 13, 17, 19, 23):
        w = pow(g, (R - 1) // N_GATES, R)
        if pow(w, N_GATES, R) == 1 and pow(w, N_GATES // 2, R) != 1:
            return w
    raise RuntimeError("no 8th root of unity found")


OMEGA = _omega()
DOMAIN = [pow(OMEGA, i, R) for i in range(N_GATES)]
ZH = [(-1) % R] + [0] * (N_GATES - 1) + [1]  # X^8 - 1

# Circuit: x = 3, x^2 + x + 5 = 17.
# Gate 0: a=x, b=x, c=x^2 (qM=1, qO=-1)
# Gate 1: a=x^2, b=x, c=x^2+x (qL=1, qR=1, qO=-1)
# Gate 2: a=x^2+x, b=0, c=17 (qL=1, qO=-1, qC=5)
A_VALS = [3, 9, 12, 0, 0, 0, 0, 0]
B_VALS = [3, 3, 0, 0, 0, 0, 0, 0]
C_VALS = [9, 12, 17, 0, 0, 0, 0, 0]
QL = [0, 1, 1, 0, 0, 0, 0, 0]
QR = [0, 1, 0, 0, 0, 0, 0, 0]
QO = [R - 1, R - 1, R - 1, 0, 0, 0, 0, 0]
QM = [1, 0, 0, 0, 0, 0, 0, 0]
QC = [0, 0, 5, 0, 0, 0, 0, 0]
PUBLIC_OUTPUT = 17

# Copy constraints: positions (gate, col), col 0=a, 1=b, 2=c.
CYCLES = [[(0, 0), (0, 1), (1, 1)],  # x
          [(0, 2), (1, 0)],           # x^2
          [(1, 2), (2, 0)]]           # x^2 + x
K = [1, 2, 3]  # coset representatives for the three columns


def _sigma_map():
    sigma = {}
    for cycle in CYCLES:
        for i, pos in enumerate(cycle):
            sigma[pos] = cycle[(i + 1) % len(cycle)]
    for g in range(N_GATES):
        for col in range(3):
            sigma.setdefault((g, col), (g, col))
    return sigma


SIGMA = _sigma_map()


def _id_label(pos):
    g, col = pos
    return K[col] * DOMAIN[g] % R


def _sigma_label(pos):
    return _id_label(SIGMA[pos])


def _fs(*parts):
    h = hashlib.sha256()
    for p in parts:
        h.update(str(p).encode())
    return int.from_bytes(h.digest(), "big") % R


class _KZG:
    def __init__(self):
        self.srs_g1 = [g1(pow(TAU, i, R))
                       for i in range(32)]
        self.srs_g2 = g2(TAU)

    def commit(self, poly):
        scalars = [c % R for c in poly]
        points = self.srs_g1[:len(scalars)]
        terms = [(s, p) for s, p in zip(scalars, points)
                 if s != 0]
        if not terms:
            return g1(0)
        return g1_msm([s for s, _ in terms],
                      [p for _, p in terms])

    def open(self, poly, z):
        y = _peval(poly, z)
        quot = _pdiv_exact(_psub(poly, [y]), [(-z) % R, 1])
        return y, self.commit(quot)

def _verify_opening(kzg, commitment, z, y, proof):
    """True iff e(C - yG, H) * e(-proof, (tau-z)H) == 1,
    computed as one pairing_product with a negated G1."""
    from platforms.signature_forensics.round_102.groth16 import g2 as _g2
    left_g1 = g1_add(commitment, g1((-y) % R))
    # Negate proof by multiplying by R-1 (scalar -1).
    from platforms.signature_forensics.bls12_381 import point_mul, FP
    neg_proof = point_mul(FP, R - 1, proof, 4)
    from platforms.signature_forensics.bls12_381 import FP12
    f = pairing_product([(left_g1, _g2(1)),
                         (neg_proof, _g2((TAU - z) % R))])
    # The product equals the Fp12 identity iff the
    # opening is valid.
    return f == FP12.one


def plonk_demo() -> dict:
    kzg = _KZG()
    a_poly = _interpolate(DOMAIN, A_VALS)
    b_poly = _interpolate(DOMAIN, B_VALS)
    c_poly = _interpolate(DOMAIN, C_VALS)
    ql_poly = _interpolate(DOMAIN, QL)
    qr_poly = _interpolate(DOMAIN, QR)
    qo_poly = _interpolate(DOMAIN, QO)
    qm_poly = _interpolate(DOMAIN, QM)
    qc_poly = _interpolate(DOMAIN, QC)
    sigma_a = _interpolate(
        DOMAIN, [_sigma_label((g, 0)) for g in range(N_GATES)])
    sigma_b = _interpolate(
        DOMAIN, [_sigma_label((g, 1)) for g in range(N_GATES)])
    sigma_c = _interpolate(
        DOMAIN, [_sigma_label((g, 2)) for g in range(N_GATES)])
    id_a = _interpolate(
        DOMAIN, [_id_label((g, 0)) for g in range(N_GATES)])
    id_b = _interpolate(
        DOMAIN, [_id_label((g, 1)) for g in range(N_GATES)])
    id_c = _interpolate(
        DOMAIN, [_id_label((g, 2)) for g in range(N_GATES)])
    l1_poly = _interpolate(DOMAIN, [1, 0, 0, 0, 0, 0, 0, 0])

    # Commitments to the wire polynomials.
    a_com = kzg.commit(a_poly)
    b_com = kzg.commit(b_poly)
    c_com = kzg.commit(c_poly)

    # Fiat-Shamir challenges.
    beta = _fs("beta", a_com, b_com, c_com)
    gamma = _fs("gamma", beta)
    alpha = _fs("alpha", gamma)

    # Grand-product polynomial Z(X).
    # Grand product: z_{i+1} = z_i * (sigma-product) /
    # (identity-product); the permutation identity below
    # is the same ratio the other way round.
    z_vals = [1]
    for i in range(N_GATES - 1):
        num = ((A_VALS[i] + beta * _sigma_label((i, 0)) + gamma) *
               (B_VALS[i] + beta * _sigma_label((i, 1)) + gamma) *
               (C_VALS[i] + beta * _sigma_label((i, 2)) + gamma)) % R
        den = ((A_VALS[i] + beta * _id_label((i, 0)) + gamma) *
               (B_VALS[i] + beta * _id_label((i, 1)) + gamma) *
               (C_VALS[i] + beta * _id_label((i, 2)) + gamma)) % R
        z_vals.append(z_vals[-1] * num % R * pow(den, -1, R) % R)
    z_poly = _interpolate(DOMAIN, z_vals)
    z_com = kzg.commit(z_poly)
    # The product telescopes to 1: check the last gate.
    last_num = ((A_VALS[7] + beta * _sigma_label((7, 0)) + gamma) *
                (B_VALS[7] + beta * _sigma_label((7, 1)) + gamma) *
                (C_VALS[7] + beta * _sigma_label((7, 2)) + gamma)) % R
    last_den = ((A_VALS[7] + beta * _id_label((7, 0)) + gamma) *
                (B_VALS[7] + beta * _id_label((7, 1)) + gamma) *
                (C_VALS[7] + beta * _id_label((7, 2)) + gamma)) % R
    telescopes = (z_vals[-1] * last_num % R *
                  pow(last_den, -1, R) % R) == 1

    # Quotient polynomial.
    gate = _padd(_padd(_padd(_pmul(ql_poly, a_poly),
                            _pmul(qr_poly, b_poly)),
                       _pmul(qo_poly, c_poly)),
                 _padd(_pmul(qm_poly, _pmul(a_poly, b_poly)),
                       qc_poly))

    def _shift(poly):
        return [c * pow(OMEGA, i, R) % R
                for i, c in enumerate(poly)]

    z_shift = _shift(z_poly)
    perm1_left = _pmul(_pmul(_padd(_padd(a_poly,
                                        _pscale(sigma_a, beta)),
                                  [gamma]),
                            _padd(_padd(b_poly,
                                        _pscale(sigma_b, beta)),
                                  [gamma])),
                       _padd(_padd(c_poly,
                                   _pscale(sigma_c, beta)),
                             [gamma]))
    perm1_left = _pmul(perm1_left, z_poly)
    perm1_right = _pmul(_pmul(_padd(_padd(a_poly,
                                         _pscale(id_a, beta)),
                                   [gamma]),
                             _padd(_padd(b_poly,
                                         _pscale(id_b, beta)),
                                   [gamma])),
                        _padd(_padd(c_poly,
                                    _pscale(id_c, beta)),
                              [gamma]))
    perm1_right = _pmul(perm1_right, z_shift)
    perm1 = _psub(perm1_right, perm1_left)
    perm2 = _pmul(_psub(z_poly, [1]), l1_poly)
    numer = _padd(_padd(gate, _pscale(perm1, alpha)),
                  _pscale(perm2, alpha * alpha % R))
    t_poly = _pdiv_exact(numer, ZH)
    t_com = kzg.commit(t_poly)

    # Openings at zeta (and omega*zeta for Z).
    zeta = _fs("zeta", t_com)
    a_z, a_proof = kzg.open(a_poly, zeta)
    b_z, b_proof = kzg.open(b_poly, zeta)
    c_z, c_proof = kzg.open(c_poly, zeta)
    z_z, z_proof = kzg.open(z_poly, zeta)
    zw_z, zw_proof = kzg.open(z_poly, zeta * OMEGA % R)
    t_z, t_proof = kzg.open(t_poly, zeta)
    # Public input: c at omega^2 must be 17.
    c_pub, c_pub_proof = kzg.open(c_poly, DOMAIN[2])

    # --- verification ---
    ok_open = all([
        _verify_opening(kzg, a_com, zeta, a_z, a_proof),
        _verify_opening(kzg, b_com, zeta, b_z, b_proof),
        _verify_opening(kzg, c_com, zeta, c_z, c_proof),
        _verify_opening(kzg, z_com, zeta, z_z, z_proof),
        _verify_opening(kzg, z_com, zeta * OMEGA % R,
                        zw_z, zw_proof),
        _verify_opening(kzg, t_com, zeta, t_z, t_proof),
        _verify_opening(kzg, c_com, DOMAIN[2], c_pub,
                        c_pub_proof),
    ])
    public_ok = c_pub == PUBLIC_OUTPUT
    # Gate identity at zeta from the openings.
    ql_z = _peval(ql_poly, zeta)
    qr_z = _peval(qr_poly, zeta)
    qo_z = _peval(qo_poly, zeta)
    qm_z = _peval(qm_poly, zeta)
    qc_z = _peval(qc_poly, zeta)
    gate_z = (ql_z * a_z + qr_z * b_z + qo_z * c_z +
              qm_z * a_z * b_z + qc_z) % R
    sa_z = _peval(sigma_a, zeta)
    sb_z = _peval(sigma_b, zeta)
    sc_z = _peval(sigma_c, zeta)
    ia_z = _peval(id_a, zeta)
    ib_z = _peval(id_b, zeta)
    ic_z = _peval(id_c, zeta)
    perm1_z = ((a_z + beta * ia_z + gamma) *
               (b_z + beta * ib_z + gamma) *
               (c_z + beta * ic_z + gamma) * zw_z -
               (a_z + beta * sa_z + gamma) *
               (b_z + beta * sb_z + gamma) *
               (c_z + beta * sc_z + gamma) * z_z) % R
    l1_z = _peval(l1_poly, zeta)
    perm2_z = (z_z - 1) * l1_z % R
    zh_z = _peval(ZH, zeta)
    quotient_ok = (t_z * zh_z) % R == (
        gate_z + alpha * perm1_z +
        alpha * alpha % R * perm2_z) % R
    return {
        "circuit": "x^2 + x + 5 = 17, x = 3 (private)",
        "gates": N_GATES,
        "grand_product_telescopes": telescopes,
        "all_openings_verify": ok_open,
        "public_output_ok": public_ok,
        "quotient_identity_holds": quotient_ok,
        "proof_valid": ok_open and public_ok and
        quotient_ok and telescopes,
    }
