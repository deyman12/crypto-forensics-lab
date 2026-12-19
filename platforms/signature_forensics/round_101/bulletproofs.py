"""Bulletproofs: inner-product argument and range proof.

Round 52 had a simple range proof. This is the real
Bulletproofs construction (Bunz et al. 2018): a
logarithmic inner-product argument over secp256k1, and
the range proof built on it, proving a committed value
lies in [0, 2^n) with proof size O(log n) group
elements. Generators are hash-derived points with
unknown discrete-log relations.
"""
import hashlib
import secrets

from labcore.crypto import N, P, point_add, point_mul

# --- generators -------------------------------------------

def hash_to_point(label: bytes):
    counter = 0
    while True:
        digest = hashlib.sha256(
            label + counter.to_bytes(4, "big")).digest()
        x = int.from_bytes(digest, "big") % P
        y2 = (pow(x, 3, P) + 7) % P
        y = pow(y2, (P + 1) // 4, P)
        if y * y % P == y2:
            return (x, y if y % 2 == 0 else P - y)
        counter += 1


G_BASE = hash_to_point(b"bulletproofs/G")
H_BASE = hash_to_point(b"bulletproofs/H")
U_BASE = hash_to_point(b"bulletproofs/U")


def generators(n):
    g = [hash_to_point(b"bulletproofs/g" +
                       i.to_bytes(4, "big"))
         for i in range(n)]
    h = [hash_to_point(b"bulletproofs/h" +
                       i.to_bytes(4, "big"))
         for i in range(n)]
    return g, h


def msm(scalars, points):
    result = None
    for scalar, point in zip(scalars, points):
        term = point_mul(scalar % N, point)
        result = term if result is None else \
            point_add(result, term)
    return result


def challenge(*parts) -> int:
    digest = hashlib.sha256()
    for part in parts:
        if isinstance(part, tuple):
            digest.update(part[0].to_bytes(32, "big"))
            digest.update(part[1].to_bytes(32, "big"))
        elif isinstance(part, int):
            digest.update((part % N).to_bytes(32, "big"))
        else:
            digest.update(part)
    return int.from_bytes(digest.digest(), "big") % N


# --- inner-product argument -------------------------------
# Statement: P = <a,g> + <b,h> + <a,b> U.

def ipa_prove(a, b, g, h, u=U_BASE):
    a, b, g, h = list(a), list(b), list(g), list(h)
    rounds = []
    while len(a) > 1:
        half = len(a) // 2
        a_lo, a_hi = a[:half], a[half:]
        b_lo, b_hi = b[:half], b[half:]
        g_lo, g_hi = g[:half], g[half:]
        h_lo, h_hi = h[:half], h[half:]
        c_l = sum(x * y for x, y in zip(a_lo, b_hi)) % N
        c_r = sum(x * y for x, y in zip(a_hi, b_lo)) % N
        left = point_add(
            point_add(msm(a_lo, g_hi), msm(b_hi, h_lo)),
            point_mul(c_l, u))
        right = point_add(
            point_add(msm(a_hi, g_lo), msm(b_lo, h_hi)),
            point_mul(c_r, u))
        x = challenge(left, right)
        x_inv = pow(x, N - 2, N)
        rounds.append((left, right))
        a = [(a_lo[i] * x + a_hi[i] * x_inv) % N
             for i in range(half)]
        b = [(b_lo[i] * x_inv + b_hi[i] * x) % N
             for i in range(half)]
        g = [point_add(point_mul(x_inv, g_lo[i]),
                       point_mul(x, g_hi[i]))
             for i in range(half)]
        h = [point_add(point_mul(x, h_lo[i]),
                       point_mul(x_inv, h_hi[i]))
             for i in range(half)]
    return {"rounds": rounds, "a": a[0], "b": b[0]}


def ipa_verify(statement, proof, g, h, u=U_BASE) -> bool:
    g, h = list(g), list(h)
    p = statement
    for left, right in proof["rounds"]:
        x = challenge(left, right)
        x_inv = pow(x, N - 2, N)
        p = point_add(
            point_add(point_mul(x * x % N, left), p),
            point_mul(x_inv * x_inv % N, right))
        half = len(g) // 2
        g = [point_add(point_mul(x_inv, g[i]),
                       point_mul(x, g[half + i]))
             for i in range(half)]
        h = [point_add(point_mul(x, h[i]),
                       point_mul(x_inv, h[half + i]))
             for i in range(half)]
    a, b = proof["a"], proof["b"]
    expected = point_add(
        point_add(point_mul(a, g[0]),
                  point_mul(b, h[0])),
        point_mul(a * b % N, u))
    return p == expected


# --- range proof ------------------------------------------

def range_prove(value: int, n: int = 16):
    if not 0 <= value < (1 << n):
        raise ValueError("value out of range")
    g, h = generators(n)
    gamma = secrets.randbelow(N)
    commitment = point_add(point_mul(value, G_BASE),
                           point_mul(gamma, H_BASE))
    a_l = [(value >> i) & 1 for i in range(n)]
    a_r = [bit - 1 for bit in a_l]
    alpha = secrets.randbelow(N)
    a_point = point_add(
        point_mul(alpha, H_BASE),
        point_add(msm(a_l, g), msm(a_r, h)))
    s_l = [secrets.randbelow(N) for _ in range(n)]
    s_r = [secrets.randbelow(N) for _ in range(n)]
    rho = secrets.randbelow(N)
    s_point = point_add(
        point_mul(rho, H_BASE),
        point_add(msm(s_l, g), msm(s_r, h)))
    y = challenge(a_point, s_point)
    z = challenge(y, a_point)
    y_powers = [pow(y, i, N) for i in range(n)]
    two_powers = [1 << i for i in range(n)]
    # l(X), r(X) coefficients
    l0 = [(a_l[i] - z) % N for i in range(n)]
    r0 = [(y_powers[i] * (a_r[i] + z) +
           z * z * two_powers[i]) % N for i in range(n)]
    t0 = sum(l0[i] * r0[i] for i in range(n)) % N
    # r(X) = y^i (aR_i + z + x sR_i) + z^2 2^i, so the
    # sR coefficient is scaled by y^i as well.
    r1 = [y_powers[i] * s_r[i] % N for i in range(n)]
    t1 = (sum(l0[i] * r1[i] for i in range(n)) +
          sum(s_l[i] * r0[i] for i in range(n))) % N
    t2 = sum(s_l[i] * r1[i] for i in range(n)) % N
    tau1, tau2 = secrets.randbelow(N), secrets.randbelow(N)
    t1_point = point_add(point_mul(t1, G_BASE),
                         point_mul(tau1, H_BASE))
    t2_point = point_add(point_mul(t2, G_BASE),
                         point_mul(tau2, H_BASE))
    x = challenge(t1_point, t2_point, y, z)
    l_vec = [(l0[i] + s_l[i] * x) % N for i in range(n)]
    r_vec = [(r0[i] + r1[i] * x) % N for i in range(n)]
    t_hat = sum(l_vec[i] * r_vec[i]
                for i in range(n)) % N
    tau_x = (tau2 * x * x + tau1 * x + z * z * gamma) % N
    mu = (alpha + rho * x) % N
    # IPA statement with h' scaled by y^-i and U scaled
    # by a fresh challenge w.
    w = challenge(t_hat, tau_x, mu)
    u_point = point_mul(w, U_BASE)
    h_prime = [point_mul(pow(y_powers[i], N - 2, N), h[i])
               for i in range(n)]
    ipa = ipa_prove(l_vec, r_vec, g, h_prime, u_point)
    proof = {
        "n": n, "commitment": commitment,
        "a_point": a_point, "s_point": s_point,
        "t1_point": t1_point, "t2_point": t2_point,
        "t_hat": t_hat, "tau_x": tau_x, "mu": mu,
        "ipa": ipa,
    }
    return proof


def range_verify(proof) -> bool:
    n = proof["n"]
    g, h = generators(n)
    y = challenge(proof["a_point"], proof["s_point"])
    z = challenge(y, proof["a_point"])
    x = challenge(proof["t1_point"], proof["t2_point"],
                  y, z)
    y_powers = [pow(y, i, N) for i in range(n)]
    two_powers = [1 << i for i in range(n)]
    delta = ((z - z * z) * sum(y_powers) -
             z ** 3 * sum(two_powers)) % N
    # t_hat G + tau_x H == z^2 V + delta G + x T1 + x^2 T2
    lhs = point_add(point_mul(proof["t_hat"], G_BASE),
                    point_mul(proof["tau_x"], H_BASE))
    rhs = point_add(
        point_add(point_mul(z * z % N,
                            proof["commitment"]),
                  point_mul(delta, G_BASE)),
        point_add(point_mul(x, proof["t1_point"]),
                  point_mul(x * x % N,
                            proof["t2_point"])))
    if lhs != rhs:
        return False
    # P = A + xS - z<g> + <z + z^2 2^i/y^i, h> - mu H
    #     + t_hat U
    w = challenge(proof["t_hat"], proof["tau_x"],
                  proof["mu"])
    u_point = point_mul(w, U_BASE)
    h_coeffs = [(z + z * z * two_powers[i] *
                 pow(y_powers[i], N - 2, N)) % N
                for i in range(n)]
    p = point_add(proof["a_point"],
                  point_mul(x, proof["s_point"]))
    p = point_add(p, msm([(-z) % N] * n, g))
    p = point_add(p, msm(h_coeffs, h))
    p = point_add(p, point_mul((-proof["mu"]) % N,
                               H_BASE))
    p = point_add(p, point_mul(proof["t_hat"], u_point))
    h_prime = [point_mul(pow(y_powers[i], N - 2, N), h[i])
               for i in range(n)]
    return ipa_verify(p, proof["ipa"], g, h_prime,
                      u_point)


def bulletproofs_demo() -> dict:
    import time
    start = time.time()
    proof = range_prove(4242, n=16)
    valid = range_verify(proof)
    tampered = dict(proof)
    tampered["t_hat"] = (proof["t_hat"] + 1) % N
    rejected = not range_verify(tampered)
    return {
        "range_bits": 16,
        "value_in_range_proven": valid,
        "tampered_proof_rejected": rejected,
        "ipa_rounds": len(proof["ipa"]["rounds"]),
        "group_elements_in_proof":
            5 + 2 * len(proof["ipa"]["rounds"]),
        "seconds": round(time.time() - start, 2),
    }
