"""Isogeny key exchange: CSIDH group action (toy size).

CSIDH lets two parties walk the supersingular isogeny
graph by a commutative class-group action: Alice and
Bob apply secret exponent vectors over small-degree
isogenies and arrive at the same curve. Unlike SIDH -
broken in 2022 by Castryck-Decru using its auxiliary
torsion points - CSIDH publishes no auxiliary points.
Toy parameters here: p = 419 = 4*3*5*7 - 1, degrees
3, 5, 7, Velu isogenies computed over Fp and Fp2
(the -1 direction uses Frobenius-eigenvalue -1 kernel
points). Production CSIDH-512 uses a 512-bit prime
and 74 small primes; security is subexponential
quantum (Kuperberg), not exponential.
"""

P = 419
# Fp2 = Fp[i] / (i^2 - D), D a nonsquare mod p
D = 2
while pow(D, (P - 1) // 2, P) != P - 1:
    D += 1


def fp2_add(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)


def fp2_mul(x, y):
    return ((x[0] * y[0] + D * x[1] * y[1]) % P,
            (x[0] * y[1] + x[1] * y[0]) % P)


def fp2_inv(x):
    norm = (x[0] * x[0] - D * x[1] * x[1]) % P
    inv_norm = pow(norm, -1, P)
    return (x[0] * inv_norm % P, -x[1] * inv_norm % P)


def fp2_div(x, y):
    return fp2_mul(x, fp2_inv(y))


def _lift(value):
    return (value % P, 0)


def point_add(p1, p2, a):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and fp2_add(y1, y2) == (0, 0):
        return None
    if p1 == p2:
        numerator = fp2_add(
            fp2_mul(_lift(3), fp2_mul(x1, x1)), _lift(a))
        lam = fp2_div(numerator,
                      fp2_mul(_lift(2), y1))
    else:
        lam = fp2_div(fp2_add(y2, (-y1[0] % P,
                                  -y1[1] % P)),
                      fp2_add(x2, (-x1[0] % P,
                                   -x1[1] % P)))
    x3 = fp2_add(fp2_mul(lam, lam),
                 fp2_add((-x1[0] % P, -x1[1] % P),
                         (-x2[0] % P, -x2[1] % P)))
    y3 = fp2_add(fp2_mul(lam, fp2_add(
        x1, (-x3[0] % P, -x3[1] % P))),
        (-y1[0] % P, -y1[1] % P))
    return (x3, y3)


def point_mul(k, point, a):
    result = None
    while k:
        if k & 1:
            result = point_add(result, point, a)
        point = point_add(point, point, a)
        k >>= 1
    return result


def curve_points(a, b):
    points = []
    for x in range(P):
        rhs = (x ** 3 + a * x + b) % P
        for y in range(P):
            if y * y % P == rhs:
                points.append(((x, 0), (y, 0)))
    return points


def twist_points(a, b):
    """Points with x in Fp, y in Fp2 \\ Fp (eigenvalue
    -1 for Frobenius): y = y0 * i where y0^2 * D = rhs."""
    points = []
    for x in range(P):
        rhs = (x ** 3 + a * x + b) % P
        target = rhs * pow(D, -1, P) % P
        for y0 in range(P):
            if y0 * y0 % P == target:
                points.append(((x, 0), (0, y0)))
    return points


def find_kernel(a, b, degree, direction):
    candidates = curve_points(a, b) if direction > 0 \
        else twist_points(a, b)
    cofactor = (P + 1) // degree
    for point in candidates:
        kernel = point_mul(cofactor, point, a)
        if kernel is not None and \
                point_mul(degree, kernel, a) is None:
            return kernel
    return None


def velu_isogeny(a, b, kernel, degree):
    representatives = [point_mul(i, kernel, a)
                       for i in range(1, degree // 2 + 1)]

    def image(point):
        x, y = point
        xp, yp = x, y
        for xq, yq in representatives:
            t = fp2_add(fp2_mul(_lift(6),
                                fp2_mul(xq, xq)),
                        _lift(2 * a))
            u = fp2_mul(_lift(4), fp2_mul(yq, yq))
            diff = fp2_add(x, (-xq[0] % P, -xq[1] % P))
            diff_inv = fp2_inv(diff)
            diff_inv2 = fp2_mul(diff_inv, diff_inv)
            diff_inv3 = fp2_mul(diff_inv2, diff_inv)
            xp = fp2_add(xp, fp2_add(
                fp2_mul(t, diff_inv),
                fp2_mul(u, diff_inv2)))
            yp = fp2_add(yp, fp2_mul(
                (-y[0] % P, -y[1] % P),
                fp2_add(fp2_mul(t, diff_inv2),
                        fp2_mul(_lift(2),
                                fp2_mul(u, diff_inv3)))))
        return xp, yp

    # fit codomain a', b' from two rational images
    images = []
    for point in curve_points(a, b):
        if point[0] in [r[0] for r in representatives]:
            continue
        xp, yp = image(point)
        if xp[1] == 0 and yp[1] == 0:
            images.append((xp[0], yp[0]))
        if len(images) >= 40:
            break
    (x1, y1), (x2, y2) = images[0], images[10]
    r1 = (y1 * y1 - x1 ** 3) % P
    r2 = (y2 * y2 - x2 ** 3) % P
    a_new = (r1 - r2) * pow(x1 - x2, -1, P) % P
    b_new = (r1 - a_new * x1) % P
    return a_new, b_new


def apply_action(a, b, exponents):
    for degree, exponent in exponents.items():
        direction = 1 if exponent > 0 else -1
        for _ in range(abs(exponent)):
            kernel = find_kernel(a, b, degree, direction)
            a, b = velu_isogeny(a, b, kernel, degree)
    return a, b


def j_invariant(a, b):
    return 1728 * 4 * a ** 3 * pow(
        4 * a ** 3 + 27 * b * b, -1, P) % P


def isogeny_demo() -> dict:
    # starting curve y^2 = x^3 + x (j = 1728)
    alice_secret = {3: 1, 5: -1, 7: 1}
    bob_secret = {3: -1, 5: 1, 7: 1}
    alice_public = apply_action(1, 0, alice_secret)
    bob_public = apply_action(1, 0, bob_secret)
    shared_a = apply_action(*bob_public, alice_secret)
    shared_b = apply_action(*alice_public, bob_secret)
    return {
        "prime": P,
        "degrees": [3, 5, 7],
        "alice_public_j": j_invariant(*alice_public),
        "bob_public_j": j_invariant(*bob_public),
        "shared_secret_matches":
            j_invariant(*shared_a) ==
            j_invariant(*shared_b),
    }
