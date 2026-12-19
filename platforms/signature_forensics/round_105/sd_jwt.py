"""SD-JWT selective disclosure (RFC 9901 style).

Issuer signs a JWT whose payload carries only salted
hashes (_sd) of claims; each claim travels as a
separate disclosure. The holder presents a subset;
the verifier checks the issuer signature, matches
disclosure hashes against _sd, and reconstructs only
the disclosed claims. Undisclosed claims are not
guessable from their salted hashes.

Signature is ES256 (ECDSA over P-256) as a JWS with
raw r||s encoding. Key binding JWT is omitted.
"""
import base64
import hashlib
import json
import secrets

# P-256 parameters
P256 = (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
A256 = P256 - 3
B256 = int("5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f6"
           "3bce3c3e27d2604b", 16)
GX = int("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0"
         "f4a13945d898c296", 16)
GY = int("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ece"
         "cbb6406837bf51f5", 16)
N256 = int("ffffffff00000000ffffffffffffffffbce6faada7179e84"
           "f3b9cac2fc632551", 16)


def point_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P256 == 0:
        return None
    if p1 == p2:
        slope = (3 * x1 * x1 + A256) * pow(
            2 * y1, P256 - 2, P256) % P256
    else:
        slope = (y2 - y1) * pow(x2 - x1, P256 - 2,
                                 P256) % P256
    x3 = (slope * slope - x1 - x2) % P256
    y3 = (slope * (x1 - x3) - y1) % P256
    return x3, y3


def point_mul(scalar, point=(GX, GY)):
    result = None
    addend = point
    k = scalar % N256
    while k:
        if k & 1:
            result = point_add(result, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return result


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(
        b"=").decode()


def b64url_decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(
        text + "=" * (-len(text) % 4))


def es256_sign(secret: int, signing_input: bytes) -> bytes:
    digest = int.from_bytes(
        hashlib.sha256(signing_input).digest(), "big")
    while True:
        k = secrets.randbelow(N256 - 1) + 1
        r = point_mul(k)[0] % N256
        if r == 0:
            continue
        s = pow(k, N256 - 2, N256) * \
            (digest + r * secret) % N256
        if s:
            return r.to_bytes(32, "big") + \
                s.to_bytes(32, "big")


def es256_verify(public, signing_input: bytes,
                 signature: bytes) -> bool:
    r = int.from_bytes(signature[:32], "big")
    s = int.from_bytes(signature[32:], "big")
    if not (1 <= r < N256 and 1 <= s < N256):
        return False
    digest = int.from_bytes(
        hashlib.sha256(signing_input).digest(), "big")
    w = pow(s, N256 - 2, N256)
    point = point_add(point_mul(digest * w % N256),
                      point_mul(r * w % N256, public))
    return point is not None and point[0] % N256 == r


def disclosure_digest(disclosure: str) -> str:
    return b64url(hashlib.sha256(
        disclosure.encode()).digest())


def issue(secret, claims: dict, sd_claims):
    """Returns (sd_jwt, disclosures dict name->str)."""
    disclosures = {}
    sd_hashes = []
    payload = {}
    for name, value in claims.items():
        if name in sd_claims:
            salt = b64url(secrets.token_bytes(16))
            disclosure = b64url(json.dumps(
                [salt, name, value],
                separators=(",", ":")).encode())
            disclosures[name] = disclosure
            sd_hashes.append(disclosure_digest(disclosure))
        else:
            payload[name] = value
    payload["_sd"] = sorted(sd_hashes)
    payload["_sd_alg"] = "sha-256"
    header = {"alg": "ES256", "typ": "sd+jwt"}
    signing_input = (
        b64url(json.dumps(header,
                          separators=(",", ":")).encode())
        + "." +
        b64url(json.dumps(payload,
                          separators=(",", ":")).encode()))
    signature = es256_sign(secret, signing_input.encode())
    sd_jwt = signing_input + "." + b64url(signature)
    return sd_jwt, disclosures


def present(sd_jwt: str, disclosures: dict, reveal):
    parts = [sd_jwt] + [disclosures[name]
                        for name in reveal]
    return "~".join(parts) + "~"


def verify(public, presentation: str):
    """Returns reconstructed claims or None."""
    parts = presentation.rstrip("~").split("~")
    jwt, disclosures = parts[0], parts[1:]
    header_b64, payload_b64, signature_b64 = jwt.split(".")
    signing_input = f"{header_b64}.{payload_b64}"
    if not es256_verify(public, signing_input.encode(),
                        b64url_decode(signature_b64)):
        return None
    payload = json.loads(b64url_decode(payload_b64))
    sd_hashes = set(payload.pop("_sd", []))
    payload.pop("_sd_alg", None)
    for disclosure in disclosures:
        if disclosure_digest(disclosure) not in sd_hashes:
            return None
        _salt, name, value = json.loads(
            b64url_decode(disclosure))
        payload[name] = value
    return payload


def sd_jwt_demo() -> dict:
    secret = secrets.randbelow(N256 - 1) + 1
    public = point_mul(secret)
    claims = {
        "iss": "https://issuer.example",
        "name": "Example Holder",
        "dob": "1990-01-01",
        "country": "XX",
        "license": "full",
    }
    sd_jwt, disclosures = issue(
        secret, claims, ["name", "dob", "country",
                         "license"])
    presentation = present(sd_jwt, disclosures,
                           ["country", "license"])
    reconstructed = verify(public, presentation)
    # tamper: forge a disclosure for a different country
    forged = b64url(json.dumps(
        [b64url(secrets.token_bytes(16)), "country", "YY"],
        separators=(",", ":")).encode())
    forged_presentation = sd_jwt + "~" + forged + "~"
    forged_result = verify(public, forged_presentation)
    return {
        "claims_issued": len(claims),
        "claims_disclosed": 2,
        "reconstructed": reconstructed,
        "undisclosed_absent":
            "name" not in reconstructed and
            "dob" not in reconstructed,
        "forged_disclosure_rejected":
            forged_result is None,
    }
