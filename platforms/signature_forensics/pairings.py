"""Bilinear pairings: the exponent-model intuition.

A pairing e: G1 x G2 -> GT is bilinear:
e(aP, bQ) = e(P, Q)^(ab). That one property unlocks
BLS signatures, identity-based encryption, and
one-round three-party key exchange. Real pairings live
on special curves (BLS12-381) with Miller loops over
extension fields; this module models the algebra in
exponent form - points are exponents of generators,
the pairing multiplies them - so the equations can be
checked exactly while the curve arithmetic is labeled
as abstracted away.
"""
# toy group order (prime)
ORDER = 2 ** 127 - 1


class G1Point:
    def __init__(self, exponent: int):
        self.exponent = exponent % ORDER

    def __add__(self, other):
        return G1Point(self.exponent + other.exponent)

    def scale(self, k: int):
        return G1Point(self.exponent * k)

    def __eq__(self, other):
        return self.exponent == other.exponent


class G2Point(G1Point):
    pass


def pairing(p: G1Point, q: G2Point) -> int:
    """GT element as exponent of the target generator."""
    return p.exponent * q.exponent % ORDER


def pairing_demo() -> dict:
    p = G1Point(1)
    q = G2Point(1)
    a, b = 12345, 67890
    left = pairing(p.scale(a), q.scale(b))
    right = pairing(p, q) * a * b % ORDER
    # distributivity: e(P1+P2, Q) = e(P1,Q) * e(P2,Q)
    p1, p2 = G1Point(111), G1Point(222)
    dist_left = pairing(p1 + p2, q.scale(7))
    dist_right = (pairing(p1, q.scale(7))
                  + pairing(p2, q.scale(7))) % ORDER
    return {
        "bilinearity_holds": left == right,
        "distributivity_holds": dist_left == dist_right,
        "non_degenerate": pairing(p, q) == 1,
    }
