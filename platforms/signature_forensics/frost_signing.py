"""FROST threshold Schnorr signing (RFC draft).

Two rounds: each signer commits to two nonces
(d_i, e_i), then responds with z_i = d_i + rho_i*e_i
+ lambda_i * c * x_i, where rho_i is the binding
factor hashing all commitments and the message
(removing the Drijvers attack on naive nonce
aggregation), and c is the Schnorr challenge. The
aggregate signature is a single ordinary Schnorr
signature under the group public key.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul

PARTIES = 5
THRESHOLD = 3


def _eval(poly, x):
    return sum(c * pow(x, k, N)
               for k, c in enumerate(poly)) % N


def _lagrange(indices):
    weights = []
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % N
            denominator = denominator * (i - j) % N
        weights.append(numerator *
                       pow(denominator, -1, N) % N)
    return weights


def _hash_int(*parts):
    digest = hashlib.sha256()
    for part in parts:
        if isinstance(part, int):
            digest.update(part.to_bytes(32, "big"))
        elif isinstance(part, tuple):
            digest.update(part[0].to_bytes(32, "big"))
            digest.update(part[1].to_bytes(32, "big"))
        else:
            digest.update(part)
    return int.from_bytes(digest.digest(), "big") % N


class Frost:
    def __init__(self):
        secret = secrets.randbelow(N - 1) + 1
        self.secret = secret
        self.group_public = point_mul(secret, G)
        poly = [secret] + [secrets.randbelow(N)
                           for _ in range(THRESHOLD - 1)]
        self.shares = {party: _eval(poly, party)
                       for party in range(1, PARTIES + 1)}

    def sign(self, message, signers):
        # round 1: nonce commitments
        d = {party: secrets.randbelow(N - 1) + 1
             for party in signers}
        e = {party: secrets.randbelow(N - 1) + 1
             for party in signers}
        commitments = {
            party: (point_mul(d[party], G),
                    point_mul(e[party], G))
            for party in signers}
        commitment_list = b"".join(
            point[0].to_bytes(32, "big") +
            point[1].to_bytes(32, "big")
            for party in signers
            for point in commitments[party])
        # binding factors and aggregate nonce
        r_point = None
        for party in signers:
            rho = _hash_int(party, message, commitment_list)
            term = point_add(commitments[party][0],
                             point_mul(rho,
                                       commitments[party][1]))
            r_point = term if r_point is None else \
                point_add(r_point, term)
        challenge = _hash_int(r_point, self.group_public,
                              message)
        weights = _lagrange(signers)
        z = 0
        for weight, party in zip(weights, signers):
            rho = _hash_int(party, message,
                            commitment_list)
            z = (z + d[party] + rho * e[party] +
                 weight * challenge * self.shares[party]) % N
        return r_point, z

    def verify(self, message, signature) -> bool:
        r_point, z = signature
        challenge = _hash_int(r_point, self.group_public,
                              message)
        return point_mul(z, G) == point_add(
            r_point, point_mul(challenge, self.group_public))


def frost_signing_demo() -> dict:
    scheme = Frost()
    signature = scheme.sign(b"block 999", [1, 3, 5])
    valid = scheme.verify(b"block 999", signature)
    other = scheme.sign(b"block 999", [2, 4, 5])
    return {
        "threshold": "3-of-5",
        "quorum_signature_valid": valid,
        "other_quorum_valid": scheme.verify(
            b"block 999", other),
        "wrong_message_rejected": not scheme.verify(
            b"block 998", signature),
        "signature_size": "one Schnorr signature",
    }
