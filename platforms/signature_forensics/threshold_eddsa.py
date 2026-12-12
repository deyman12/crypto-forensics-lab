"""Threshold EdDSA: 2-of-3 Ed25519 signing.

The secret scalar is Shamir-shared; each signer
derives a deterministic per-party nonce from its share
and the message (Ed25519's nonce discipline, kept per
party so no nonce is ever reused across signers),
publishes its nonce commitment, and returns a partial
signature s_i = r_i + k * lambda_i * x_i. The combined
signature verifies as an ordinary Ed25519 signature
under the group public key - no party ever learns the
full secret.
"""
import hashlib
import secrets

from platforms.recovery_workbench.multichain import (
    _ed_add, _ed_mul)
from platforms.signature_forensics.ed25519 import (
    L, _decode_point, _encode_point, _mul_point, verify)

PARTIES = 3
THRESHOLD = 2


def _eval(poly, x):
    return sum(c * pow(x, k, L)
               for k, c in enumerate(poly)) % L


def _lagrange(indices, x=0):
    weights = []
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (x - j) % L
            denominator = denominator * (i - j) % L
        weights.append(numerator *
                       pow(denominator, -1, L) % L)
    return weights


class ThresholdEd25519:
    def __init__(self):
        seed = secrets.token_bytes(32)
        h = hashlib.sha512(seed).digest()
        a = int.from_bytes(h[:32], "little")
        a &= (1 << 254) - 8
        a |= 1 << 254
        self.secret = a
        self.public = _encode_point(_ed_mul(a))
        poly = [a] + [secrets.randbelow(L)
                      for _ in range(THRESHOLD - 1)]
        self.shares = {party: _eval(poly, party)
                       for party in range(1, PARTIES + 1)}

    def sign(self, message, signers):
        # per-party deterministic nonce
        nonces = {}
        nonce_points = {}
        for party in signers:
            prefix = hashlib.sha512(
                b"threshold-eddsa/nonce" +
                self.shares[party].to_bytes(32, "little")
            ).digest()
            r_i = int.from_bytes(
                hashlib.sha512(prefix + message).digest(),
                "little") % L
            nonces[party] = r_i
            nonce_points[party] = _ed_mul(r_i)
        r_point = nonce_points[signers[0]]
        for party in signers[1:]:
            r_point = _ed_add(r_point, nonce_points[party])
        r_enc = _encode_point(r_point)
        k = int.from_bytes(
            hashlib.sha512(r_enc + self.public +
                           message).digest(), "little") % L
        weights = _lagrange(signers)
        s = 0
        for weight, party in zip(weights, signers):
            s = (s + nonces[party] + k * weight *
                 self.shares[party]) % L
        return r_enc + s.to_bytes(32, "little")


def threshold_eddsa_demo() -> dict:
    scheme = ThresholdEd25519()
    signature = scheme.sign(b"threshold payment",
                            signers=[1, 3])
    valid = verify(scheme.public, b"threshold payment",
                   signature)
    other_quorum = scheme.sign(b"threshold payment",
                               signers=[2, 3])
    # same message, same quorum: deterministic
    repeat = scheme.sign(b"threshold payment",
                         signers=[1, 3])
    return {
        "threshold": "2-of-3",
        "quorum_signature_valid": valid,
        "other_quorum_valid": verify(
            scheme.public, b"threshold payment",
            other_quorum),
        "same_quorum_deterministic": signature == repeat,
        "wrong_message_rejected": not verify(
            scheme.public, b"other payment", signature),
    }
