"""Verifiable delay functions: provably slow, fast to check.

A VDF takes a prescribed number of sequential steps -
repeated squaring in an RSA group, which cannot be
parallelized - yet anyone can verify the result
quickly with Wesolowski's proof: challenge l is hashed
from input and output, the prover supplies
pi = g^(2^T / l), and the verifier checks
pi^l * g^r = y where r = 2^T mod l. Uses: randomness
beacons nobody can bias by computing ahead, leader
election, proof-of-time. The delay is the security.
"""
import hashlib


def _challenge(x: int, y: int, modulus: int) -> int:
    digest = hashlib.sha256(
        x.to_bytes(32, "big") + y.to_bytes(32, "big")
    ).digest()
    return int.from_bytes(digest[:16], "big") | 1


def vdf_eval(generator: int, steps: int, modulus: int):
    y = generator
    for _ in range(steps):
        y = y * y % modulus
    # Wesolowski proof: pi = g^floor(2^T / l)
    ell = _challenge(generator, y, modulus)
    quotient = (2 ** steps) // ell
    proof = pow(generator, quotient, modulus)
    return y, proof, ell


def vdf_verify(generator: int, steps: int, modulus: int,
               y: int, proof: int) -> bool:
    ell = _challenge(generator, y, modulus)
    remainder = (2 ** steps) % ell
    return (pow(proof, ell, modulus)
            * pow(generator, remainder, modulus)
            % modulus) == y


def vdf_demo() -> dict:
    modulus = (2 ** 127 - 1) * (2 ** 107 - 1)
    generator = 2
    steps = 100000
    y, proof, ell = vdf_eval(generator, steps, modulus)
    ok = vdf_verify(generator, steps, modulus, y, proof)
    # wrong step count fails
    wrong = vdf_verify(generator, steps - 1, modulus,
                       y, proof)
    # tampered output fails
    tampered = vdf_verify(generator, steps, modulus,
                          y ^ 1, proof)
    return {
        "steps": steps,
        "verifies": ok,
        "wrong_steps_rejected": not wrong,
        "tampered_output_rejected": not tampered,
        "proof_bytes": (proof.bit_length() + 7) // 8,
    }
