"""Verifiable random functions: unpredictable, then provable.

A VRF is a pseudorandom function with a proof: the key
holder evaluates it on an input and publishes output
plus proof; anyone can verify the output is the unique
correct one for that key and input, but nobody without
the key can predict it beforehand. That combination -
unpredictable before, undeniable after - selects block
proposers and sortition committees (Algorand, Cardano
leader election) without a trusted randomness beacon.

Construction here follows the ECVRF shape over
secp256k1: hash the input to a curve point H, output
point Gamma = xH, and prove with a Chaum-Pedersen
equality-of-discrete-log proof that the same x maps
G to the public key and H to Gamma. The output is a
hash of Gamma. Hash-to-curve is a labeled
try-and-increment model.
"""
import hashlib

from labcore.crypto import N, P, point_add, point_mul

from platforms.signature_forensics.round_051.pedersen import _hash_to_point


def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def hash_to_curve(message: bytes):
    return _hash_to_point(b"vrf-input:" + message)


def vrf_prove(secret: int, message: bytes, k: int) -> dict:
    pub = point_mul(secret)
    h_point = hash_to_curve(message)
    gamma = point_mul(secret, h_point)
    # Chaum-Pedersen: announce kG and kH, respond k + e*x
    a_g = point_mul(k)
    a_h = point_mul(k, h_point)
    e = int.from_bytes(hashlib.sha256(
        _enc(pub) + _enc(h_point) + _enc(gamma)
        + _enc(a_g) + _enc(a_h)).digest(), "big") % N
    response = (k + e * secret) % N
    output = hashlib.sha256(_enc(gamma)).digest()
    return {"pub": pub, "gamma": gamma, "e": e,
            "response": response, "output": output}


def vrf_verify(pub, message: bytes, proof: dict) -> bool:
    h_point = hash_to_curve(message)
    gamma = proof["gamma"]
    e, response = proof["e"], proof["response"]
    # reconstruct announcements
    a_g = point_add(point_mul(response),
                    point_mul((-e) % N, pub))
    a_h = point_add(point_mul(response, h_point),
                    point_mul((-e) % N, gamma))
    e_check = int.from_bytes(hashlib.sha256(
        _enc(pub) + _enc(h_point) + _enc(gamma)
        + _enc(a_g) + _enc(a_h)).digest(), "big") % N
    if e_check != e:
        return False
    return proof["output"] == hashlib.sha256(
        _enc(gamma)).digest()


def vrf_demo() -> dict:
    secret = 0xBEEF
    proof = vrf_prove(secret, b"slot 1000", k=31337)
    verifies = vrf_verify(proof["pub"], b"slot 1000", proof)
    # deterministic: same key+input, same output
    again = vrf_prove(secret, b"slot 1000", k=999)
    deterministic = again["output"] == proof["output"]
    # different input, different output
    other = vrf_prove(secret, b"slot 1001", k=31337)
    # forged output rejected
    forged = dict(proof, output=b"\x00" * 32)
    # wrong key cannot verify
    wrong_pub = point_mul(0xCAFE)
    return {
        "proof_verifies": verifies,
        "deterministic_output": deterministic,
        "input_changes_output":
            other["output"] != proof["output"],
        "forged_output_rejected":
            not vrf_verify(proof["pub"], b"slot 1000", forged),
        "wrong_key_rejected":
            not vrf_verify(wrong_pub, b"slot 1000", proof),
        "output_hex": proof["output"].hex(),
    }
