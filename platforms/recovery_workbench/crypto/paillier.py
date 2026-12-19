"""Paillier homomorphic encryption.

Paillier ciphertexts multiply to add plaintexts:
E(a) * E(b) = E(a + b), and raising to a constant
multiplies: E(a)^k = E(k*a). A tally can therefore be
computed over encrypted votes and only the total ever
decrypted - the e-voting and private-aggregation
primitive. Security rests on the decisional composite
residuosity assumption, a cousin of factoring. Demo
primes are small; production sizes start at 2048 bits.
"""
import math


class Paillier:
    def __init__(self, p: int, q: int):
        self.n = p * q
        self.n2 = self.n * self.n
        self.g = self.n + 1
        lam = math.lcm(p - 1, q - 1)
        self.lam = lam
        # mu = (L(g^lam mod n^2))^-1 mod n
        u = pow(self.g, lam, self.n2)
        self.mu = pow((u - 1) // self.n, -1, self.n)

    def encrypt(self, message: int, randomness: int) -> int:
        return (pow(self.g, message, self.n2)
                * pow(randomness, self.n, self.n2)) % self.n2

    def decrypt(self, ciphertext: int) -> int:
        u = pow(ciphertext, self.lam, self.n2)
        return ((u - 1) // self.n * self.mu) % self.n

    def add(self, c1: int, c2: int) -> int:
        return c1 * c2 % self.n2

    def scalar_mul(self, ciphertext: int, k: int) -> int:
        return pow(ciphertext, k, self.n2)


def paillier_demo() -> dict:
    cipher = Paillier(2 ** 127 - 1, 2 ** 107 - 1)
    votes = [1, 0, 1, 1, 0, 1, 1]
    encrypted = [cipher.encrypt(v, 1000 + i)
                 for i, v in enumerate(votes)]
    tally = encrypted[0]
    for c in encrypted[1:]:
        tally = cipher.add(tally, c)
    total = cipher.decrypt(tally)
    # scalar multiplication: E(21)^2 = E(42)
    doubled = cipher.decrypt(
        cipher.scalar_mul(cipher.encrypt(21, 777), 2))
    # same plaintext, different ciphertexts
    c1 = cipher.encrypt(5, 111)
    c2 = cipher.encrypt(5, 222)
    return {
        "votes": len(votes),
        "encrypted_tally": total,
        "tally_correct": total == sum(votes),
        "scalar_mul_correct": doubled == 42,
        "probabilistic": c1 != c2
        and cipher.decrypt(c1) == cipher.decrypt(c2) == 5,
    }
