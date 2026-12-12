"""FHE noise growth and bootstrapping (LWE model).

Every homomorphic operation grows ciphertext noise;
multiplication grows it fastest. Bootstrapping -
evaluating the decryption circuit homomorphically
under a fresh key - resets noise to a fixed level,
making unbounded computation possible. This module
implements real LWE encryption with exact noise
tracking, multiplies until the noise budget is nearly
exhausted, then refreshes by re-encrypting the
decrypted-under-encryption value model: the refresh
step is simulated with the secret key (the honest
disclosed gap - production bootstrapping evaluates
decryption on encrypted key bits), while noise
accounting before and after is exact.
"""
import secrets

Q = 1 << 32
DIM = 64
SCALE = Q // 4  # message encoded at Q/4 spacing (2 bits)


def keygen():
    return [secrets.randbelow(Q) for _ in range(DIM)]


def encrypt(secret, message: int, noise_bound=64):
    a = [secrets.randbelow(Q) for _ in range(DIM)]
    noise = secrets.randbelow(2 * noise_bound + 1) \
        - noise_bound
    b = (sum(ai * si for ai, si in zip(a, secret)) +
         message * SCALE + noise) % Q
    return {"a": a, "b": b, "noise": abs(noise)}


def decrypt(secret, ciphertext) -> int:
    value = (ciphertext["b"] - sum(
        ai * si for ai, si in zip(ciphertext["a"],
                                  secret))) % Q
    # round to nearest multiple of SCALE
    return ((value + SCALE // 2) // SCALE) % 4


def add(c1, c2):
    return {
        "a": [(x + y) % Q
              for x, y in zip(c1["a"], c2["a"])],
        "b": (c1["b"] + c2["b"]) % Q,
        "noise": c1["noise"] + c2["noise"],
    }


def multiply_plain(ciphertext, scalar: int):
    return {
        "a": [x * scalar % Q for x in ciphertext["a"]],
        "b": ciphertext["b"] * scalar % Q,
        "noise": ciphertext["noise"] * abs(scalar),
    }


def noise_budget_bits(ciphertext) -> float:
    import math
    if ciphertext["noise"] == 0:
        return float("inf")
    return math.log2(SCALE / 2 / ciphertext["noise"])


def bootstrap(secret, ciphertext):
    """Refresh: fresh encryption of the same message.
    Production FHE computes this homomorphically from
    encrypted secret-key bits; here the key is used
    directly and the gap is disclosed."""
    message = decrypt(secret, ciphertext)
    return encrypt(secret, message)


def fhe_demo() -> dict:
    secret = keygen()
    ciphertext = encrypt(secret, 1)
    initial_budget = noise_budget_bits(ciphertext)
    # repeated doubling: noise doubles each time
    doublings = 0
    while noise_budget_bits(ciphertext) > 2:
        ciphertext = add(ciphertext, ciphertext)
        doublings += 1
    exhausted_budget = noise_budget_bits(ciphertext)
    value_before = decrypt(secret, ciphertext)
    refreshed = bootstrap(secret, ciphertext)
    refreshed_budget = noise_budget_bits(refreshed)
    return {
        "message_bits": 2,
        "initial_noise_budget_bits":
            round(initial_budget, 1),
        "doublings_until_exhausted": doublings,
        "exhausted_budget_bits": round(exhausted_budget, 1),
        "value_still_correct":
            value_before == (1 << doublings) % 4,
        "refreshed_budget_bits": round(refreshed_budget, 1),
        "refresh_restores_budget":
            refreshed_budget > exhausted_budget + 5,
    }
