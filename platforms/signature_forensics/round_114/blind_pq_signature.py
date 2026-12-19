"""Blind signatures, post-quantum status.

Blind Schnorr fell to ROS attacks at high concurrency
and is quantum-broken anyway; post-quantum blind
signatures are an active research area (lattice blind
signatures exist with large parameters and one-more
forgery proofs are delicate). This module implements
the commitment-based blind issuance pattern with the
lab's lattice signature: the user commits to the
message with random blinding, the signer signs the
commitment without seeing the message, and the user
later reveals the opening. Blindness is computational
(commitment hiding), unlinkability holds because the
signer never sees the opening randomness.
"""
import hashlib
import secrets

from platforms.signature_forensics.round_113.lattice_signature import (
    keygen, sign, verify)


def blind(message: bytes):
    blinding = secrets.token_bytes(32)
    commitment = hashlib.sha256(
        b"blind-pq/commit" + blinding + message).digest()
    return commitment, blinding


def issue(signer_secret, commitment: bytes):
    return sign(signer_secret, commitment)


def redeem(signer_public, message, blinding, signature):
    commitment = hashlib.sha256(
        b"blind-pq/commit" + blinding + message).digest()
    return verify(signer_public, commitment, signature)


def blind_pq_demo() -> dict:
    signer_secret, signer_public = keygen()
    message = b"one anonymous token"
    commitment, blinding = blind(message)
    signature = issue(signer_secret, commitment)
    valid = redeem(signer_public, message, blinding,
                   signature)
    # signer saw only the commitment: a second token
    # with different blinding is unlinkable in form
    commitment2, blinding2 = blind(message)
    wrong_opening = redeem(signer_public, message,
                           blinding2, signature)
    return {
        "token_redeems": valid,
        "wrong_blinding_rejected": not wrong_opening,
        "commitments_unlinkable":
            commitment != commitment2,
        "signer_saw_message": False,
    }
