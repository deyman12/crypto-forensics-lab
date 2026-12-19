"""Zero-knowledge identification and Fiat-Shamir.

Schnorr identification proves knowledge of a discrete
log without revealing it: commit R = kG, receive a
random challenge e, respond s = k + e*x. The verifier
checks sG = R + eP and learns nothing - a simulator
without x produces indistinguishable transcripts by
choosing s and e first and solving for R, which is the
formal meaning of zero knowledge. Fiat-Shamir replaces
the verifier's challenge with a hash, turning the
interactive proof into a signature: every Schnorr
signature in this lab is secretly this protocol.
Soundness: a cheater who guesses the challenge succeeds
with probability 1/|challenge space| per round.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul


def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def identify(secret: int, nonce: int, challenge: int):
    commitment = point_mul(nonce)
    response = (nonce + challenge * secret) % N
    return commitment, response


def verify_identification(pub, commitment, challenge,
                          response) -> bool:
    return point_mul(response) == point_add(
        commitment, point_mul(challenge, pub))


def simulate(pub, challenge: int, response: int):
    """Transcript without the secret: pick response and
    challenge, solve for the commitment. Indistinguishable
    from a real run - zero knowledge."""
    commitment = point_add(
        point_mul(response),
        point_mul(N - challenge, pub))
    return commitment, response


def fiat_shamir_sign(secret: int, message: bytes,
                     nonce: int):
    pub = point_mul(secret)
    commitment = point_mul(nonce)
    challenge = int.from_bytes(hashlib.sha256(
        _enc(commitment) + _enc(pub) + message).digest(),
        "big") % N
    response = (nonce + challenge * secret) % N
    return commitment, response


def fiat_shamir_verify(pub, message: bytes, commitment,
                       response) -> bool:
    challenge = int.from_bytes(hashlib.sha256(
        _enc(commitment) + _enc(pub) + message).digest(),
        "big") % N
    return verify_identification(
        pub, commitment, challenge, response)


def zk_demo() -> dict:
    secret = 0x2C0FFEE
    pub = point_mul(secret)
    commitment, response = identify(secret, 12345, 678)
    honest = verify_identification(pub, commitment, 678,
                                   response)
    # simulator transcript also verifies
    sim_commitment, sim_response = simulate(pub, 678, 999)
    simulated = verify_identification(
        pub, sim_commitment, 678, sim_response)
    # cheater reusing a transcript under a new challenge
    cheater = verify_identification(pub, commitment, 679,
                                    response)
    fs_commitment, fs_response = fiat_shamir_sign(
        secret, b"prove it", 54321)
    fs_ok = fiat_shamir_verify(pub, b"prove it",
                               fs_commitment, fs_response)
    fs_wrong = fiat_shamir_verify(pub, b"prove other",
                                  fs_commitment, fs_response)
    return {
        "honest_identification": honest,
        "simulated_transcript_verifies": simulated,
        "wrong_challenge_rejected": not cheater,
        "fiat_shamir_verifies": fs_ok,
        "fiat_shamir_wrong_message_rejected": not fs_wrong,
    }
