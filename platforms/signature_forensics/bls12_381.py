"""BLS12-381: real curve arithmetic and Tate pairing.

Round 68 modeled pairings in the exponent. This module
does the actual thing: Fp and Fp2 arithmetic, G1 and the
sextic-twist G2, an Fp2 -> Fp6 -> Fp12 tower, a Miller
loop, and the final exponentiation. The pairing is the
Tate pairing e(P, Q) = f_{r,Q}(P)^((p^12-1)/r), with Q
mapped from the twist into E(Fp12). It is slower than
the optimal ate pairing production libraries use, and
that is fine: bilinearity and non-degeneracy are the
properties being demonstrated, and both are tested.

Curve: y^2 = x^3 + 4 over Fp, twist y^2 = x^3 + 4(1+u)
over Fp2 = Fp[u]/(u^2+1).
"""

P_FIELD = int(
    "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf"
    "6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R_ORDER = int(
    "73eda753299d7d483339d80809a1d80553bda402fffe5bfe"
    "ffffffff00000001", 16)

# G1 generator x-coordinate (ZCash spec); y is derived
# as the square root of x^3+4 with even parity below.
_G1_X = int(
    "17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905"
    "a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb",
    16)
_G1_Y = pow((pow(_G1_X, 3, P_FIELD) + 4) % P_FIELD,
            (P_FIELD + 1) // 4, P_FIELD)
if _G1_Y % 2 == 1:
    _G1_Y = P_FIELD - _G1_Y
G1_GENERATOR = (_G1_X, _G1_Y)

# Canonical G2 generator on the twist, (x0, x1), (y0, y1)
# with element c0 + c1*u.
G2_GENERATOR = (
    (int("024aa2b2f08f0a91260805272dc51051c6e47ad4fa403b02"
         "b4510b647ae3d1770bac0326a805bbefd48056c8c121bdb8",
         16),
     int("13e02b6052719f607dacd3a088274f65596bd0d09920b61a"
         "b5da61bbdc7f5049334cf11213945d57e5ac7d055d042b7e",
         16)),
    (int("0ce5d527727d6e118cc9cdc6da2e351aadfd9baa8cbdd3a7"
         "6d429a695160d12c923ac9cc3baca289e193548608b82801",
         16),
     int("0606c4a02ea734cc32acd2b02bc28b99cb3e287e85a763af"
         "267492ab572e99ab3f370d275cec1da1aaa9075ff05f79be",
         16)))


# --- Fp2 ---------------------------------------------------

def fp2_add(a, b):
    return ((a[0] + b[0]) % P_FIELD,
            (a[1] + b[1]) % P_FIELD)


def fp2_sub(a, b):
    return ((a[0] - b[0]) % P_FIELD,
            (a[1] - b[1]) % P_FIELD)


def fp2_mul(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % P_FIELD,
            (a[0] * b[1] + a[1] * b[0]) % P_FIELD)


def fp2_inv(a):
    denom = pow((a[0] * a[0] + a[1] * a[1]) % P_FIELD,
                P_FIELD - 2, P_FIELD)
    return (a[0] * denom % P_FIELD,
            -a[1] * denom % P_FIELD)


def fp2_eq(a, b):
    return a[0] % P_FIELD == b[0] % P_FIELD and \
        a[1] % P_FIELD == b[1] % P_FIELD


# --- generic point arithmetic over a field given by ops ---

class Field:
    """Minimal field protocol: zero, one, add, sub, mul,
    inv, eq, from_int."""

    def __init__(self, zero, one, add, sub, mul, inv, eq,
                 from_int):
        self.zero, self.one = zero, one
        self.add, self.sub = add, sub
        self.mul, self.inv, self.eq = mul, inv, eq
        self.from_int = from_int


FP = Field(0, 1,
           lambda a, b: (a + b) % P_FIELD,
           lambda a, b: (a - b) % P_FIELD,
           lambda a, b: a * b % P_FIELD,
           lambda a: pow(a, P_FIELD - 2, P_FIELD),
           lambda a, b: a % P_FIELD == b % P_FIELD,
           lambda n: n % P_FIELD)

FP2 = Field((0, 0), (1, 0), fp2_add, fp2_sub, fp2_mul,
            fp2_inv, fp2_eq, lambda n: (n % P_FIELD, 0))


def point_add(field, p1, p2, b):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if field.eq(x1, x2) and field.eq(
            field.add(y1, y2), field.zero):
        return None
    if field.eq(x1, x2) and field.eq(y1, y2):
        slope = field.mul(
            field.mul(field.from_int(3),
                      field.mul(x1, x1)),
            field.inv(field.mul(field.from_int(2), y1)))
    else:
        slope = field.mul(field.sub(y2, y1),
                          field.inv(field.sub(x2, x1)))
    x3 = field.sub(field.sub(field.mul(slope, slope), x1),
                   x2)
    y3 = field.sub(field.mul(slope, field.sub(x1, x3)), y1)
    return x3, y3


def point_mul(field, scalar, point, b):
    result = None
    addend = point
    k = scalar % R_ORDER
    while k:
        if k & 1:
            result = point_add(field, result, addend, b)
        addend = point_add(field, addend, addend, b)
        k >>= 1
    return result


def on_curve(field, point, b):
    if point is None:
        return True
    x, y = point
    lhs = field.mul(y, y)
    rhs = field.add(
        field.mul(field.mul(x, x), x), b)
    return field.eq(lhs, rhs)


def g1_mul(scalar, point=G1_GENERATOR):
    return point_mul(FP, scalar, point, 4)


def g2_mul(scalar, point=G2_GENERATOR):
    return point_mul(FP2, scalar, point, (4, 4))


# --- Fp6 = Fp2[v]/(v^3 - (1+u)), Fp12 = Fp6[w]/(w^2 - v) --

def fp6_add(a, b):
    return tuple(fp2_add(x, y) for x, y in zip(a, b))


def fp6_sub(a, b):
    return tuple(fp2_sub(x, y) for x, y in zip(a, b))


def _mul_xi(a):
    # multiply Fp2 element by (1+u)
    return ((a[0] - a[1]) % P_FIELD,
            (a[0] + a[1]) % P_FIELD)


def fp6_mul(a, b):
    # schoolbook with v^3 = 1+u
    c = [(0, 0)] * 5
    c = list(c)
    for i in range(3):
        for j in range(3):
            c[i + j] = fp2_add(c[i + j],
                               fp2_mul(a[i], b[j]))
    for k in (4, 3):
        if c[k] != (0, 0):
            c[k - 3] = fp2_add(c[k - 3], _mul_xi(c[k]))
    return tuple(c[:3])


def fp6_inv(a):
    # solve via norm: use generic linear algebra over Fp2
    # Build multiplication-by-a matrix columns.
    basis = [((1, 0), (0, 0), (0, 0)),
             ((0, 0), (1, 0), (0, 0)),
             ((0, 0), (0, 0), (1, 0))]
    cols = [fp6_mul(a, e) for e in basis]
    # matrix rows
    rows = [[cols[j][i] for j in range(3)] +
            [(1, 0) if i == 0 else (0, 0)]
            for i in range(3)]
    for col in range(3):
        pivot = next(r for r in range(col, 3)
                     if rows[r][col] != (0, 0))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        inv_pivot = fp2_inv(rows[col][col])
        rows[col] = [fp2_mul(x, inv_pivot)
                     for x in rows[col]]
        for r in range(3):
            if r != col and rows[r][col] != (0, 0):
                factor = rows[r][col]
                rows[r] = [
                    fp2_sub(x, fp2_mul(factor, y))
                    for x, y in zip(rows[r], rows[col])]
    return tuple(rows[i][3] for i in range(3))


def fp12_add(a, b):
    return (fp6_add(a[0], b[0]), fp6_add(a[1], b[1]))


def fp12_sub(a, b):
    return (fp6_sub(a[0], b[0]), fp6_sub(a[1], b[1]))


def fp12_mul(a, b):
    # (a0 + a1 w)(b0 + b1 w), w^2 = v
    ac = fp6_mul(a[0], b[0])
    bd = fp6_mul(a[1], b[1])
    # bd * v: shift coefficients, v^3 = 1+u
    bd_v = (_mul_xi(bd[2]), bd[0], bd[1])
    cross = fp6_add(fp6_mul(a[0], b[1]),
                    fp6_mul(a[1], b[0]))
    return (fp6_add(ac, bd_v), cross)


def fp12_inv(a):
    # (a0 + a1 w)^-1 = (a0 - a1 w)/(a0^2 - a1^2 v)
    a0_sq = fp6_mul(a[0], a[0])
    a1_sq = fp6_mul(a[1], a[1])
    a1_sq_v = (_mul_xi(a1_sq[2]), a1_sq[0], a1_sq[1])
    denom_inv = fp6_inv(fp6_sub(a0_sq, a1_sq_v))
    neg_a1 = tuple(((-x[0]) % P_FIELD, (-x[1]) % P_FIELD)
                   for x in a[1])
    return (fp6_mul(a[0], denom_inv),
            fp6_mul(neg_a1, denom_inv))


def fp12_pow(a, exponent):
    result = FP12.one
    base = a
    e = exponent
    while e:
        if e & 1:
            result = fp12_mul(result, base)
        base = fp12_mul(base, base)
        e >>= 1
    return result


def fp12_from_fp2(a):
    return (((a, (0, 0), (0, 0))), ((0, 0),) * 3)


def fp12_from_int(n):
    return fp12_from_fp2((n % P_FIELD, 0))


FP12 = Field((((0, 0),) * 3, ((0, 0),) * 3),
             (((1, 0), (0, 0), (0, 0)), ((0, 0),) * 3),
             fp12_add, fp12_sub, fp12_mul, fp12_inv,
             lambda a, b: a == b, fp12_from_int)

# w in Fp12: (0, 1) with 1 = Fp6 one
_W = (((0, 0),) * 3, ((1, 0), (0, 0), (0, 0)))


def twist_to_fp12(point):
    """Map twist point (x', y') to E(Fp12):
    (x'/w^2, y'/w^3), since w^6 = 1+u."""
    x, y = point
    w2 = fp12_mul(_W, _W)
    w3 = fp12_mul(w2, _W)
    return (fp12_mul(fp12_from_fp2(x), fp12_inv(w2)),
            fp12_mul(fp12_from_fp2(y), fp12_inv(w3)))


def _line(field, t1, t2, p):
    """Line through t1, t2 (tangent if equal) at p,
    divided by the vertical line through t1+t2."""
    x1, y1 = t1
    x2, y2 = t2
    if field.eq(x1, x2) and field.eq(
            field.add(y1, y2), field.zero) and \
            not field.eq(y1, y2):
        # vertical line through t1 and -t1
        return field.sub(p[0], x1)
    if field.eq(x1, x2) and field.eq(y1, y2):
        slope = field.mul(
            field.mul(field.from_int(3),
                      field.mul(x1, x1)),
            field.inv(field.mul(field.from_int(2), y1)))
    else:
        slope = field.mul(field.sub(y2, y1),
                          field.inv(field.sub(x2, x1)))
    numerator = field.sub(
        field.sub(p[1], y1),
        field.mul(slope, field.sub(p[0], x1)))
    total = point_add(field, t1, t2, field.from_int(4))
    if total is None:
        return numerator
    denominator = field.sub(p[0], total[0])
    return field.mul(numerator, field.inv(denominator))


def miller(q_point, p_point):
    """f_{r,Q}(P) with Q, P on E(Fp12)."""
    f = FP12.one
    t = q_point
    bits = bin(R_ORDER)[3:]  # skip leading 1
    for bit in bits:
        f = fp12_mul(fp12_mul(f, f),
                     _line(FP12, t, t, p_point))
        t = point_add(FP12, t, t, FP12.from_int(4))
        if bit == "1":
            f = fp12_mul(f, _line(FP12, t, q_point,
                                  p_point))
            t = point_add(FP12, t, q_point,
                          FP12.from_int(4))
    return f


def pairing(p_g1, q_g2):
    """Tate pairing e(P, Q) in Fp12."""
    p12 = (fp12_from_int(p_g1[0]), fp12_from_int(p_g1[1]))
    q12 = twist_to_fp12(q_g2)
    f = miller(q12, p12)
    exponent = (P_FIELD ** 12 - 1) // R_ORDER
    return fp12_pow(f, exponent)


def pairing_product(pairs) -> object:
    """Product of pairings e(P_i, Q_i) with one shared
    final exponentiation."""
    f = FP12.one
    for p_g1, q_g2 in pairs:
        p12 = (fp12_from_int(p_g1[0]),
               fp12_from_int(p_g1[1]))
        f = fp12_mul(f, miller(twist_to_fp12(q_g2), p12))
    exponent = (P_FIELD ** 12 - 1) // R_ORDER
    return fp12_pow(f, exponent)


def bls12_381_demo() -> dict:
    import time
    start = time.time()
    g1_ok = on_curve(FP, G1_GENERATOR, 4)
    g2_ok = on_curve(FP2, G2_GENERATOR, (4, 4))
    e = pairing(G1_GENERATOR, G2_GENERATOR)
    e_2_3 = pairing(g1_mul(2), g2_mul(3))
    bilinear = e_2_3 == fp12_pow(e, 6)
    return {
        "g1_generator_on_curve": g1_ok,
        "g2_generator_on_curve": g2_ok,
        "pairing_non_degenerate": e != FP12.one,
        "bilinear_e_2P_3Q_equals_e_P_Q_pow_6": bilinear,
        "seconds": round(time.time() - start, 2),
    }
