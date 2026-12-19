"""Ring signatures (LSAG): sign as one of many, spend once.

Monero's sender anonymity comes from ring signatures: a
transaction is signed by one member of a ring of public
keys, and a verifier learns that *some* member signed -
never which. Double-spending is prevented without
identity by the key image I = x * Hp(P): deterministic
per key, so the same output spent twice produces the
same key image and the network rejects the second, while
the image itself reveals nothing about which ring member
it came from.

This is the LSAG construction (the ancestor of Monero's
MLSAG/CLSAG) over ed25519, with the lab's hash-to-point
teaching model. The demo signs with ring member 2 of 5,
verifies, shows a tampered message failing, shows the
same signer producing the identical key image on a
different message (linkability = double-spend evidence),
and a different signer producing a different one.
"""
from platforms.recovery_workbench.chains.monero import (
    L, encode_point, hash_to_point, hash_to_scalar)
from platforms.recovery_workbench.multichain import (
    _ed_add, _ed_mul)


def _challenge(message: bytes, l_point, r_point) -> int:
    return hash_to_scalar(
        message + encode_point(l_point)
        + encode_point(r_point))


def key_image(secret: int, pub) -> object:
    return _ed_mul(secret, hash_to_point(encode_point(pub)))


def ring_sign(message: bytes, ring: list, signer: int,
              secret: int, alpha: int, decoy_rs: list):
    """Returns (key_image, c0, [r_i]). Randomness is an
    explicit parameter so demos are reproducible; a real
    signer draws alpha and decoy responses uniformly."""
    n = len(ring)
    image = key_image(secret, ring[signer])
    hp_signer = hash_to_point(encode_point(ring[signer]))
    challenges = [0] * n
    responses = [0] * n
    l_point = _ed_mul(alpha)
    r_point = _ed_mul(alpha, hp_signer)
    challenges[(signer + 1) % n] = _challenge(
        message, l_point, r_point)
    for step in range(1, n):
        i = (signer + step) % n
        responses[i] = decoy_rs[i] % L
        l_point = _ed_add(
            _ed_mul(responses[i]),
            _ed_mul(challenges[i], ring[i]))
        r_point = _ed_add(
            _ed_mul(responses[i],
                    hash_to_point(encode_point(ring[i]))),
            _ed_mul(challenges[i], image))
        challenges[(i + 1) % n] = _challenge(
            message, l_point, r_point)
    responses[signer] = (alpha
                         - challenges[signer] * secret) % L
    return image, challenges[0], responses


def ring_verify(message: bytes, ring: list, image,
                c0: int, responses: list) -> bool:
    challenge = c0
    for i, pub in enumerate(ring):
        l_point = _ed_add(_ed_mul(responses[i]),
                          _ed_mul(challenge, pub))
        r_point = _ed_add(
            _ed_mul(responses[i],
                    hash_to_point(encode_point(pub))),
            _ed_mul(challenge, image))
        challenge = _challenge(message, l_point, r_point)
    return challenge == c0


def ring_demo() -> dict:
    secrets = [1000 + 111 * i for i in range(5)]
    ring = [_ed_mul(x) for x in secrets]
    signer = 2
    decoys = [5000 + 77 * i for i in range(5)]
    image, c0, responses = ring_sign(
        b"spend output #42", ring, signer,
        secrets[signer], alpha=987654, decoy_rs=decoys)
    verifies = ring_verify(b"spend output #42", ring,
                           image, c0, responses)
    tampered = ring_verify(b"spend output #43", ring,
                           image, c0, responses)
    # same signer, different message/ring order context:
    # identical key image - the double-spend tell
    image2, c02, responses2 = ring_sign(
        b"spend output #42 again", ring, signer,
        secrets[signer], alpha=13579, decoy_rs=decoys)
    # a different member signs: different key image
    image3, _, _ = ring_sign(
        b"spend output #42", ring, 4, secrets[4],
        alpha=24680, decoy_rs=decoys)
    return {
        "ring_size": len(ring),
        "verifies": verifies,
        "tampered_message_verifies": tampered,
        "same_signer_same_key_image": image == image2,
        "second_signature_verifies": ring_verify(
            b"spend output #42 again", ring, image2,
            c02, responses2),
        "different_signer_different_image": image != image3,
    }
