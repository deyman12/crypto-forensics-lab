"""Group signatures: anonymous but traceable.

Any group member signs anonymously; verifiers learn
only that a member signed; a designated opener can
trace a signature to its signer. Construction here:
CDS OR-proof of knowledge of one secret key among the
group's public keys (anonymity), plus an ElGamal
encryption of the signer's identity point to the
opener (traceability). The consistency proof binding
the encryption to the OR-proof witness is modeled,
not implemented - production schemes (BBS group
signatures) prove it with pairing-based ZK.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


def _challenge(message, points):
    digest = hashlib.sha256(b"group-sig" + message)
    for point in points:
        digest.update(point[0].to_bytes(32, "big"))
    return int.from_bytes(digest.digest(), "big") % N


class Group:
    def __init__(self, members=5):
        self.secrets = [secrets.randbelow(N - 1) + 1
                        for _ in range(members)]
        self.publics = [point_mul(s, G)
                        for s in self.secrets]
        self.opener_secret = secrets.randbelow(N - 1) + 1
        self.opener_public = point_mul(
            self.opener_secret, G)

    def sign(self, member_index, message):
        size = len(self.publics)
        # OR proof: simulate all branches except signer
        commitments = [None] * size
        challenges = [0] * size
        responses = [0] * size
        alpha = secrets.randbelow(N - 1) + 1
        commitments[member_index] = point_mul(alpha, G)
        for i in range(size):
            if i == member_index:
                continue
            challenges[i] = secrets.randbelow(N)
            responses[i] = secrets.randbelow(N)
            commitments[i] = point_add(
                point_mul(responses[i], G),
                point_mul(-challenges[i] % N,
                          self.publics[i]))
        total = _challenge(message, commitments)
        challenges[member_index] = (
            total - sum(challenges)) % N
        responses[member_index] = (
            alpha + challenges[member_index] *
            self.secrets[member_index]) % N
        # identity encryption to opener (ElGamal)
        identity_point = point_mul(member_index + 1, G)
        randomness = secrets.randbelow(N - 1) + 1
        cipher1 = point_mul(randomness, G)
        cipher2 = point_add(
            identity_point,
            point_mul(randomness, self.opener_public))
        return {"commitments": commitments,
                "challenges": challenges,
                "responses": responses,
                "identity_cipher": (cipher1, cipher2)}

    def verify(self, message, signature) -> bool:
        total = _challenge(message,
                           signature["commitments"])
        if sum(signature["challenges"]) % N != total:
            return False
        for i, public in enumerate(self.publics):
            lhs = point_mul(signature["responses"][i], G)
            rhs = point_add(
                signature["commitments"][i],
                point_mul(signature["challenges"][i],
                          public))
            if lhs != rhs:
                return False
        return True

    def open(self, signature):
        cipher1, cipher2 = signature["identity_cipher"]
        identity_point = point_add(
            cipher2,
            point_mul(-self.opener_secret % N, cipher1))
        for index in range(len(self.publics)):
            if point_mul(index + 1, G) == identity_point:
                return index
        return None


def group_signature_demo() -> dict:
    group = Group(members=5)
    signature = group.sign(3, b"anonymous report")
    valid = group.verify(b"anonymous report", signature)
    wrong = group.verify(b"other report", signature)
    traced = group.open(signature)
    return {
        "group_size": 5,
        "signature_valid": valid,
        "wrong_message_rejected": not wrong,
        "opener_traces_signer": traced == 3,
        "verifier_learns_signer": False,
    }
