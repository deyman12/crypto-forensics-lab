"""Groth16 zk-SNARK over BLS12-381, end to end.

Trusted setup (toxic waste tau/alpha/beta/gamma/delta,
destroyed after setup in production; here generated per
run and discarded), QAP reduction of an R1CS circuit,
proving with blinding factors, and verification with
the pairing from bls12_381.py:

    e(A, B) = e(alpha, beta) * e(L, gamma) * e(C, delta)

Circuit: prove knowledge of x with x^3 + x + 5 = out,
out public, x private. Proof is three group elements
regardless of circuit size.
"""
import secrets

from platforms.signature_forensics.bls12_381 import (
    FP, FP2, G1_GENERATOR, G2_GENERATOR, R_ORDER,
    pairing_product, point_add, point_mul)

R = R_ORDER
# variables: [1, out, x, x2, x3]; public = indices 0,1
NUM_VARS = 5
NUM_PUBLIC = 2
# R1CS rows (A, B, C) coefficient vectors
CONSTRAINTS = [
    ([0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]),
    ([0, 0, 0, 1, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 1]),
    ([5, 0, 1, 0, 1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0]),
]
M = len(CONSTRAINTS)


# --- polynomials over the scalar field --------------------
# coefficient lists, lowest degree first

def poly_eval(poly, x):
    result = 0
    for coeff in reversed(poly):
        result = (result * x + coeff) % R
    return result


def poly_add(a, b):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) +
             (b[i] if i < len(b) else 0)) % R
            for i in range(n)]


def poly_mul(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            result[i + j] = (result[i + j] + ca * cb) % R
    return result


def poly_div(a, b):
    """Exact division; returns quotient."""
    a = list(a)
    quotient = [0] * (len(a) - len(b) + 1)
    inv_lead = pow(b[-1], R - 2, R)
    for i in range(len(a) - len(b), -1, -1):
        coeff = a[i + len(b) - 1] * inv_lead % R
        quotient[i] = coeff
        for j in range(len(b)):
            a[i + j] = (a[i + j] - coeff * b[j]) % R
    assert all(c == 0 for c in a), "not divisible"
    return quotient


def interpolate(xs, ys):
    """Lagrange interpolation, returns coefficients."""
    result = [0]
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        basis = [1]
        denom = 1
        for j, xj in enumerate(xs):
            if i == j:
                continue
            basis = poly_mul(basis, [(-xj) % R, 1])
            denom = denom * (xi - xj) % R
        scale = yi * pow(denom, R - 2, R) % R
        result = poly_add(result,
                          [c * scale % R for c in basis])
    return result


def qap_polynomials():
    """A_i, B_i, C_i per variable, interpolated over
    constraint points 1..M."""
    points = list(range(1, M + 1))
    polys = []
    for side in range(3):
        polys.append([
            interpolate(points,
                        [CONSTRAINTS[row][side][var]
                         for row in range(M)])
            for var in range(NUM_VARS)])
    return polys  # [A_polys, B_polys, C_polys]


def target_poly():
    result = [1]
    for point in range(1, M + 1):
        result = poly_mul(result, [(-point) % R, 1])
    return result


# --- group helpers -----------------------------------------

def g1(scalar):
    return point_mul(FP, scalar % R, G1_GENERATOR, 4)


def g2(scalar):
    return point_mul(FP2, scalar % R, G2_GENERATOR, (4, 4))


def g1_add(p, q):
    return point_add(FP, p, q, 4)


def g2_add(p, q):
    return point_add(FP2, p, q, (4, 4))


def g1_msm(scalars, points):
    result = None
    for scalar, point in zip(scalars, points):
        term = point_mul(FP, scalar % R, point, 4)
        result = term if result is None else \
            g1_add(result, term)
    return result


def g2_msm(scalars, points):
    result = None
    for scalar, point in zip(scalars, points):
        term = point_mul(FP2, scalar % R, point, (4, 4))
        result = term if result is None else \
            g2_add(result, term)
    return result


# --- setup / prove / verify --------------------------------

def setup():
    tau = secrets.randbelow(R)
    alpha = secrets.randbelow(R)
    beta = secrets.randbelow(R)
    gamma = secrets.randbelow(R)
    delta = secrets.randbelow(R)
    a_polys, b_polys, c_polys = qap_polynomials()
    a_tau = [poly_eval(p, tau) for p in a_polys]
    b_tau = [poly_eval(p, tau) for p in b_polys]
    c_tau = [poly_eval(p, tau) for p in c_polys]
    t_tau = poly_eval(target_poly(), tau)
    combined = [(beta * a_tau[i] + alpha * b_tau[i] +
                 c_tau[i]) % R for i in range(NUM_VARS)]
    gamma_inv = pow(gamma, R - 2, R)
    delta_inv = pow(delta, R - 2, R)
    proving_key = {
        "alpha_g1": g1(alpha),
        "beta_g1": g1(beta),
        "beta_g2": g2(beta),
        "delta_g1": g1(delta),
        "delta_g2": g2(delta),
        "a_g1": [g1(v) for v in a_tau],
        "b_g1": [g1(v) for v in b_tau],
        "b_g2": [g2(v) for v in b_tau],
        "private_combined_g1": [
            g1(combined[i] * delta_inv % R)
            for i in range(NUM_PUBLIC, NUM_VARS)],
        "h_g1": [g1(pow(tau, i, R) * t_tau % R *
                    delta_inv % R)
                 for i in range(M - 1)],
    }
    verifying_key = {
        "alpha_g1": g1(alpha),
        "beta_g2": g2(beta),
        "gamma_g2": g2(gamma),
        "delta_g2": g2(delta),
        "public_combined_g1": [
            g1(combined[i] * gamma_inv % R)
            for i in range(NUM_PUBLIC)],
    }
    return proving_key, verifying_key


def witness(x):
    return [1, (x ** 3 + x + 5) % R, x, x * x % R,
            x ** 3 % R]


def prove(proving_key, w):
    a_polys, b_polys, c_polys = qap_polynomials()

    def combine(polys):
        result = [0]
        for i in range(NUM_VARS):
            result = poly_add(
                result, [c * w[i] % R for c in polys[i]])
        return result

    a_poly = combine(a_polys)
    b_poly = combine(b_polys)
    c_poly = combine(c_polys)
    numerator = poly_add(poly_mul(a_poly, b_poly),
                         [(-c) % R for c in c_poly])
    h_poly = poly_div(numerator, target_poly())
    r_blind = secrets.randbelow(R)
    s_blind = secrets.randbelow(R)
    a_point = g1_add(
        g1_add(proving_key["alpha_g1"],
               g1_msm(w, proving_key["a_g1"])),
        point_mul(FP, r_blind, proving_key["delta_g1"],
                  4))
    b_point_g2 = g2_add(
        g2_add(proving_key["beta_g2"],
               g2_msm(w, proving_key["b_g2"])),
        point_mul(FP2, s_blind,
                  proving_key["delta_g2"], (4, 4)))
    b_point_g1 = g1_add(
        g1_add(proving_key["beta_g1"],
               g1_msm(w, proving_key["b_g1"])),
        point_mul(FP, s_blind, proving_key["delta_g1"],
                  4))
    c_point = g1_msm(w[NUM_PUBLIC:],
                     proving_key["private_combined_g1"])
    h_terms = g1_msm(h_poly + [0] * (M - 1 - len(h_poly)),
                     proving_key["h_g1"])
    c_point = g1_add(c_point, h_terms)
    c_point = g1_add(
        c_point,
        point_mul(FP, s_blind, a_point, 4))
    c_point = g1_add(
        c_point,
        point_mul(FP, r_blind, b_point_g1, 4))
    c_point = g1_add(
        c_point,
        point_mul(FP, (-r_blind * s_blind) % R,
                  proving_key["delta_g1"], 4))
    return {"a": a_point, "b": b_point_g2, "c": c_point}


def verify(verifying_key, public_inputs, proof) -> bool:
    # public_inputs: [out]; witness vector starts [1, out]
    w_public = [1] + list(public_inputs)
    l_point = g1_msm(w_public,
                     verifying_key["public_combined_g1"])
    # e(A,B) / (e(alpha,beta) e(L,gamma) e(C,delta)) == 1
    # via negated G1 points in the product.
    def neg(point):
        return (point[0], (-point[1]) % _p())
    result = pairing_product([
        (proof["a"], proof["b"]),
        (neg(verifying_key["alpha_g1"]),
         verifying_key["beta_g2"]),
        (neg(l_point), verifying_key["gamma_g2"]),
        (neg(proof["c"]), verifying_key["delta_g2"]),
    ])
    from platforms.signature_forensics.bls12_381 import FP12
    return result == FP12.one


def _p():
    from platforms.signature_forensics.bls12_381 import (
        P_FIELD)
    return P_FIELD


def groth16_demo() -> dict:
    import time
    start = time.time()
    proving_key, verifying_key = setup()
    w = witness(3)
    proof = prove(proving_key, w)
    valid = verify(verifying_key, [w[1]], proof)
    wrong = verify(verifying_key, [w[1] + 1], proof)
    return {
        "circuit": "x^3 + x + 5 = out",
        "public_output": w[1],
        "proof_valid": valid,
        "wrong_public_input_rejected": not wrong,
        "proof_group_elements": 3,
        "seconds": round(time.time() - start, 2),
    }
