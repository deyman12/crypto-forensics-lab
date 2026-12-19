"""Ciphertext-policy attribute-based encryption (BSW).

Functional encryption where the function is an access
policy: encrypt under a policy over attributes, issue
keys for attribute sets, and decryption succeeds
exactly when the key's attributes satisfy the policy.
LSSS secret sharing of the encryption randomness over
a pairing group (BLS12-381 here); collusion between
key holders does not combine, because each key is
randomized by its own t.
"""
import secrets

from platforms.signature_forensics.bls12_381 import (
    FP, FP2, G1_GENERATOR, G2_GENERATOR, P_FIELD,
    R_ORDER, fp12_inv, fp12_mul, fp12_pow, pairing,
    point_add, point_mul)
from platforms.signature_forensics.round_105.bbs_signatures import (
    hash_to_g1)

R = R_ORDER


def g1_mul(scalar, point=G1_GENERATOR):
    return point_mul(FP, scalar % R, point, 4)


def g1_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    return point_add(FP, p, q, 4)


def attribute_point(name: str):
    return hash_to_g1(b"abe/attr" + name.encode())


class Authority:
    def __init__(self):
        self.alpha = secrets.randbelow(R - 1) + 1
        self.a = secrets.randbelow(R - 1) + 1
        self.public = {
            "g_a": g1_mul(self.a),
            "egg_alpha": fp12_pow(
                pairing(G1_GENERATOR, G2_GENERATOR),
                self.alpha),
        }

    def keygen(self, attributes):
        t = secrets.randbelow(R - 1) + 1
        key = {
            "k": g1_add(g1_mul(self.alpha),
                        g1_mul(self.a * t % R)),
            "l": point_mul(FP2, t, G2_GENERATOR, (4, 4)),
            "attrs": {
                name: point_mul(FP2, t,
                                _attr_g2(name), (4, 4))
                for name in attributes},
        }
        return key


def _attr_g2(name: str):
    # attribute element in G2 via scalar hash (disclosed
    # simplification of hash-to-G2)
    import hashlib
    scalar = int.from_bytes(hashlib.sha256(
        b"abe/attr-g2" + name.encode()).digest(),
        "big") % R
    return point_mul(FP2, scalar, G2_GENERATOR, (4, 4))


def _attr_g1(name: str):
    import hashlib
    scalar = int.from_bytes(hashlib.sha256(
        b"abe/attr-g2" + name.encode()).digest(),
        "big") % R
    return g1_mul(scalar)


def encrypt(authority_public, policy_rows, message_gt):
    """policy_rows: list of (attribute, share) where the
    shares are LSSS shares of s chosen by caller via
    make_shares; returns ciphertext."""
    s, shares = policy_rows
    c = fp12_mul(message_gt,
                 fp12_pow(authority_public["egg_alpha"], s))
    c_prime = point_mul(FP2, s, G2_GENERATOR, (4, 4))
    components = []
    for attribute, share in shares:
        r_i = secrets.randbelow(R - 1) + 1
        c_i = g1_add(
            g1_mul(share, authority_public["g_a"]),
            g1_mul(-r_i, _attr_g1(attribute)))
        d_i = g1_mul(r_i)
        components.append((attribute, c_i, d_i))
    return {"c": c, "c_prime": c_prime,
            "components": components}


def make_and_shares(attributes):
    s = secrets.randbelow(R - 1) + 1
    r = secrets.randbelow(R)
    shares = [(attributes[0], (s + r) % R),
              (attributes[1], (-r) % R)]
    weights = {attributes[0]: 1, attributes[1]: 1}
    return s, shares, weights


def decrypt(key, ciphertext, weights):
    # product over rows of (e(C_i, L) * e(D_i, K_attr))^w
    accumulator = None
    for attribute, c_i, d_i in ciphertext["components"]:
        if attribute not in key["attrs"]:
            return None
        term = fp12_mul(pairing(c_i, key["l"]),
                        pairing(d_i, key["attrs"][attribute]))
        term = fp12_pow(term, weights[attribute])
        accumulator = term if accumulator is None else \
            fp12_mul(accumulator, term)
    numerator = pairing(key["k"], ciphertext["c_prime"])
    egg_alpha_s = fp12_mul(numerator,
                           fp12_inv(accumulator))
    return fp12_mul(ciphertext["c"],
                    fp12_inv(egg_alpha_s))


def abe_demo() -> dict:
    authority = Authority()
    message_gt = fp12_pow(
        pairing(G1_GENERATOR, G2_GENERATOR), 424242)
    s, shares, weights = make_and_shares(
        ["doctor", "hospital-a"])
    ciphertext = encrypt(authority.public, (s, shares),
                         message_gt)
    good_key = authority.keygen(["doctor", "hospital-a",
                                 "night-shift"])
    decrypted = decrypt(good_key, ciphertext, weights)
    bad_key = authority.keygen(["doctor", "hospital-b"])
    rejected = decrypt(bad_key, ciphertext, weights)
    return {
        "policy": "doctor AND hospital-a",
        "satisfying_key_decrypts":
            decrypted == message_gt,
        "non_satisfying_key_rejected": rejected is None,
    }
