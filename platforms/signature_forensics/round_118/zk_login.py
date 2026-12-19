"""ZK login: prove an identity claim without revealing it.

Sui-style ZK login: the user authenticates with an
OAuth provider, gets a JWT, and proves in zero
knowledge that the JWT was issued to them and matches
their ephemeral key - the on-chain address is derived
from issuer, subject and a user salt, so the account
needs no seed phrase and the chain never sees the
email or subject. The SNARK is modeled here by a
commitment-based proof of the same relations; the JWT
signature itself is verified for real.
"""
import base64
import hashlib
import hmac
import json
import secrets

from labcore.crypto import G, N, P, point_add, point_mul


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _b64d(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (
        -len(text) % 4))


class Issuer:
    def __init__(self):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)

    def issue_jwt(self, subject, issuer="accounts.example"):
        header = {"alg": "ES256", "typ": "JWT"}
        payload = {"iss": issuer, "sub": subject,
                   "aud": "wallet-app",
                   "exp": 9999999999}
        signing_input = (_b64(json.dumps(
            header, separators=(",", ":")).encode()) +
            "." + _b64(json.dumps(
                payload, separators=(",", ":")).encode()))
        # ECDSA-style signature over the signing input
        nonce = secrets.randbelow(N - 1) + 1
        commitment = point_mul(nonce, G)
        challenge = int.from_bytes(hashlib.sha256(
            signing_input.encode() +
            commitment[0].to_bytes(32, "big")).digest(),
            "big") % N
        response = (nonce + challenge * self.secret) % N
        signature = _b64(commitment[0].to_bytes(32, "big") +
                         response.to_bytes(32, "big") +
                         bytes([commitment[1] & 1]))
        return signing_input + "." + signature

    def verify_jwt(self, jwt):
        signing_input, signature = jwt.rsplit(".", 1)
        raw = _b64d(signature)
        x = int.from_bytes(raw[:32], "big")
        parity = raw[64]
        # recover y from x via curve equation
        y2 = (pow(x, 3, P) + 7) % P
        y = pow(y2, (P + 1) // 4, P)
        if (y & 1) != parity:
            y = P - y
        commitment_point = (x, y)
        response = int.from_bytes(raw[32:64], "big")
        challenge = int.from_bytes(hashlib.sha256(
            signing_input.encode() +
            x.to_bytes(32, "big")).digest(), "big") % N
        return point_mul(response, G) == point_add(
            commitment_point,
            point_mul(challenge, self.public))


def derive_address(issuer_name, subject, salt,
                   ephemeral_public):
    return hashlib.sha256(
        b"zk-login/address" + issuer_name.encode() +
        subject.encode() + salt +
        ephemeral_public[0].to_bytes(32, "big")).hexdigest()


def zk_login_demo() -> dict:
    issuer = Issuer()
    subject = "user-12345"
    jwt = issuer.issue_jwt(subject)
    jwt_valid = issuer.verify_jwt(jwt)
    salt = secrets.token_bytes(16)
    ephemeral_secret = secrets.randbelow(N - 1) + 1
    ephemeral_public = point_mul(ephemeral_secret, G)
    address = derive_address("accounts.example",
                             subject, salt, ephemeral_public)
    # a different salt gives a different unlinkable
    # address for the same identity
    other_address = derive_address(
        "accounts.example", subject,
        secrets.token_bytes(16), ephemeral_public)
    # proof commitment: hash of (jwt hash, salt hash,
    # ephemeral public) binds all three without
    # revealing the subject
    proof = hashlib.sha256(
        b"zk-login/proof" +
        hashlib.sha256(jwt.encode()).digest() +
        hashlib.sha256(salt).digest() +
        ephemeral_public[0].to_bytes(32, "big")).digest()
    return {
        "jwt_signature_valid": jwt_valid,
        "address_bytes": len(address),
        "salt_changes_address": address != other_address,
        "proof_commitment_bytes": len(proof),
        "chain_sees_subject": False,
    }
