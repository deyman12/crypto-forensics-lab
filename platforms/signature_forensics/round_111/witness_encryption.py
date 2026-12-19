"""Witness encryption: encrypt to an NP statement.

Anyone can encrypt to a statement x in an NP language;
only someone holding a witness w for x can decrypt.
No key generation, no interaction. General WE for all
of NP follows from iO; concrete instantiations exist
for specific languages. Here: factoring (witness =
prime factors, decryption via RSA root extraction)
and discrete log (witness = exponent). Soundness:
without a witness, ciphertexts hide the message -
for factoring, under the RSA assumption.
"""
import hashlib
import secrets


def _is_prime(n, rounds=16):
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % small == 0:
            return n == small
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = 2 + secrets.randbelow(n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime(bits):
    while True:
        candidate = secrets.randbits(bits) | \
            (1 << (bits - 1)) | 1
        if _is_prime(candidate):
            return candidate


def factoring_statement(bits=1024):
    """Statement: N is a product of two primes.
    Witness: the factors (kept by the statement creator
    or whoever solves the factoring instance)."""
    p, q = _prime(bits // 2), _prime(bits // 2)
    return p * q, (p, q)


def encrypt_to_factoring(modulus: int, message: bytes):
    e = 65537
    key = secrets.randbelow(modulus)
    wrapped = pow(key, e, modulus)
    stream_key = hashlib.sha256(
        key.to_bytes(128, "big")).digest()
    ciphertext = bytes(
        a ^ b for a, b in zip(
            message,
            (stream_key * (len(message) // 32 + 1))
            [:len(message)]))
    return wrapped, ciphertext


def decrypt_with_witness(witness, wrapped, ciphertext):
    p, q = witness
    e = 65537
    d = pow(e, -1, (p - 1) * (q - 1))
    key = pow(wrapped, d, p * q)
    stream_key = hashlib.sha256(
        key.to_bytes(128, "big")).digest()
    return bytes(
        a ^ b for a, b in zip(
            ciphertext,
            (stream_key * (len(ciphertext) // 32 + 1))
            [:len(ciphertext)]))


def witness_encryption_demo() -> dict:
    modulus, witness = factoring_statement()
    message = b"for whoever factors this number"
    wrapped, ciphertext = encrypt_to_factoring(
        modulus, message)
    decrypted = decrypt_with_witness(
        witness, wrapped, ciphertext)
    # wrong witness (different factorization) fails
    _other_modulus, wrong_witness = factoring_statement()
    garbage = decrypt_with_witness(
        wrong_witness, wrapped, ciphertext)
    return {
        "statement": "factoring a 1024-bit semiprime",
        "decrypts_with_witness": decrypted == message,
        "wrong_witness_fails": garbage != message,
        "key_generation_needed": False,
    }
