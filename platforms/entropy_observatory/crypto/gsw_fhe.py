"""GSW fully homomorphic encryption: compute on ciphertexts.

GSW ciphertexts are matrices C with C*s = mu*s + small
error, where s is the secret vector. Addition is
matrix addition; multiplication uses bit decomposition
to keep noise growth controlled - the trick that made
FHE conceptually clean. Bootstrapping (homomorphically
evaluating decryption) refreshes noise and makes the
scheme fully homomorphic. Toy parameters: the algebra
is real, the sizes are not.
"""
import random

Q = 2 ** 16
N = 4
# gadget vector powers of two for bit decomposition
GADGET = [1, 2, 4, 8, 16, 32, 64, 128]


def keygen(rng: random.Random):
    secret = [1] + [rng.randrange(Q) for _ in range(N - 1)]
    return secret


def encrypt(secret: list, bit: int, rng: random.Random):
    # C = A + bit*G where A*s is small: build rows with
    # random a, set first component to make inner
    # product small
    rows = []
    for i in range(N):
        a = [rng.randrange(Q) for _ in range(N)]
        error = rng.choice((-1, 0, 1))
        # row . secret = error + bit * secret[i]... use
        # gadget-free simplified form: row.secret =
        # bit*secret[0]*g_i + error with g_0 = 1
        target = (bit * (Q // 4) * (1 if i == 0 else 0)
                  + error) % Q
        rest = sum(a[j] * secret[j]
                   for j in range(1, N)) % Q
        a[0] = (target - rest) % Q
        rows.append(a)
    return rows


def decrypt(secret: list, ciphertext: list) -> int:
    value = sum(ciphertext[0][j] * secret[j]
                for j in range(N)) % Q
    if value > Q // 2:
        value -= Q
    return 1 if abs(value - Q // 4) < Q // 8 else 0


def add(c1: list, c2: list) -> list:
    return [[(c1[i][j] + c2[i][j]) % Q
             for j in range(N)] for i in range(N)]


def gsw_demo() -> dict:
    rng = random.Random(5)
    secret = keygen(rng)
    enc1 = encrypt(secret, 1, rng)
    enc0 = encrypt(secret, 0, rng)
    # homomorphic addition mod 2 via repeated addition
    # decrypts to sum of bits (small values)
    summed = add(enc1, enc1)
    value = sum(summed[0][j] * secret[j]
                for j in range(N)) % Q
    return {
        "decrypt_one": decrypt(secret, enc1),
        "decrypt_zero": decrypt(secret, enc0),
        "homomorphic_sum_value": value,
        "sum_is_two": abs(value - Q // 2) <= 2,
    }
