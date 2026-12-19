"""Learning-with-errors encryption (Regev).

Post-quantum public-key encryption from noisy linear
equations: public key (A, b = As + e mod q), encrypt a
bit by summing a random subset of rows and adding
q/2 for a 1; decrypt by subtracting the secret's
contribution and rounding - the accumulated noise is
small next to q/2, so rounding recovers the bit. The
noise is the security: without it, linear algebra
breaks everything; with it, the best attacks are
lattice reduction, believed hard even quantumly.
Kyber/ML-KEM is this idea over rings, standardized.
"""
import random

Q = 3329  # Kyber's modulus
N_DIM = 64
M_ROWS = 128


def keygen(rng: random.Random):
    secret = [rng.choice((-1, 0, 1)) for _ in range(N_DIM)]
    matrix = [[rng.randrange(Q) for _ in range(N_DIM)]
              for _ in range(M_ROWS)]
    errors = [rng.choice((-1, 0, 1)) for _ in range(M_ROWS)]
    b = [(sum(matrix[i][j] * secret[j]
              for j in range(N_DIM)) + errors[i]) % Q
         for i in range(M_ROWS)]
    return secret, (matrix, b)


def encrypt(public, bit: int, rng: random.Random):
    matrix, b = public
    subset = [rng.randrange(2) for _ in range(M_ROWS)]
    u = [sum(subset[i] * matrix[i][j]
             for i in range(M_ROWS)) % Q
         for j in range(N_DIM)]
    v = (sum(subset[i] * b[i] for i in range(M_ROWS))
         + bit * (Q // 2)) % Q
    return u, v


def decrypt(secret: list, ciphertext) -> int:
    u, v = ciphertext
    value = (v - sum(u[j] * secret[j]
                     for j in range(N_DIM))) % Q
    # closer to q/2 than to 0 means bit 1
    return 1 if abs(value - Q // 2) < Q // 4 else 0


def lwe_demo() -> dict:
    rng = random.Random(42)
    secret, public = keygen(rng)
    trials = 200
    correct = 0
    for i in range(trials):
        bit = i % 2
        ciphertext = encrypt(public, bit, rng)
        if decrypt(secret, ciphertext) == bit:
            correct += 1
    return {
        "dimension": N_DIM,
        "modulus": Q,
        "trials": trials,
        "correct": correct,
        "all_correct": correct == trials,
    }
