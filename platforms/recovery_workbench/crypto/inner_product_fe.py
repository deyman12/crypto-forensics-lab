"""Inner-product functional encryption.

Encrypt a vector x; issue a functional key for a
vector y; the key holder learns only the dot product
<x, y> and nothing else about x. DDH construction:
master secret s, public h_i = s_i G; ciphertext
(rG, x_i G + r h_i); functional key sk_y = <s, y>;
decryption combines components into <x,y> G and solves
a small discrete log. Weighted sums over encrypted
data - statistics, scoring, billing - without exposing
the underlying values.
"""
from labcore.crypto import N, point_add, point_mul


def setup(master_secret: list) -> list:
    return [point_mul(s) for s in master_secret]


def encrypt(public: list, vector: list, randomness: int):
    c0 = point_mul(randomness)
    components = [
        point_add(point_mul(x),
                  point_mul(randomness, h))
        for x, h in zip(vector, public)]
    return c0, components


def functional_key(master_secret: list, y: list) -> int:
    return sum(s * yi for s, yi in zip(master_secret, y)) % N


def decrypt(ciphertext, y: list, sk_y: int,
            bound: int = 100000):
    c0, components = ciphertext
    combined = None
    for yi, component in zip(y, components):
        term = point_mul(yi, component)
        combined = term if combined is None \
            else point_add(combined, term)
    shared = point_mul(sk_y, c0)
    neg = (shared[0],
           (-shared[1]) % (2 ** 256 - 2 ** 32 - 977))
    result_point = point_add(combined, neg)
    # small discrete log by table
    from labcore.crypto import G
    candidate = None
    for value in range(bound + 1):
        if candidate == result_point:
            return value
        candidate = G if candidate is None \
            else point_add(candidate, G)
    return None


def ipfe_demo() -> dict:
    master = [11, 22, 33, 44]
    public = setup(master)
    x = [100, 200, 300, 400]
    y = [1, 2, 3, 4]
    ciphertext = encrypt(public, x, 777)
    sk_y = functional_key(master, y)
    dot = decrypt(ciphertext, y, sk_y)
    # a different functional key gives a different sum
    y2 = [4, 3, 2, 1]
    dot2 = decrypt(ciphertext, y2,
                   functional_key(master, y2))
    return {
        "dot_product": dot,
        "dot_correct": dot == sum(
            a * b for a, b in zip(x, y)),
        "second_function": dot2,
        "second_correct": dot2 == sum(
            a * b for a, b in zip(x, y2)),
    }
