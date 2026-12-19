"""Passkeys: P-256 keys and WebAuthn assertion verification.

Smart accounts (Round 40) can validate any signature
scheme, and the one consumer devices already hold is the
passkey: a secp256r1 (NIST P-256) key in a secure
enclave, signing WebAuthn assertions. An assertion is
not a signature over the challenge alone - the
authenticator signs authenticatorData concatenated with
SHA-256(clientDataJSON), where the JSON carries the
challenge and origin and the authenticator data carries
the relying-party hash, user-presence/verification
flags, and a signature counter. Verifying means checking
all of it: origin, challenge, RP hash, flags, counter
monotonicity, and only then the ECDSA signature.

P-256 arithmetic and ECDSA are implemented here from the
curve parameters; the assertion structure follows the
WebAuthn model with synthetic data.
"""
import hashlib
import json

# NIST P-256 parameters
_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
_A = _P - 3
_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
_GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
_GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
_G = (_GX, _GY)


def _add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % _P == 0:
        return None
    if p1 == p2:
        slope = (3 * x1 * x1 + _A) * pow(2 * y1, -1, _P) % _P
    else:
        slope = (y2 - y1) * pow(x2 - x1, -1, _P) % _P
    x3 = (slope * slope - x1 - x2) % _P
    y3 = (slope * (x1 - x3) - y1) % _P
    return x3, y3


def _mul(scalar: int, point=_G):
    result = None
    addend = point
    while scalar:
        if scalar & 1:
            result = _add(result, addend)
        addend = _add(addend, addend)
        scalar >>= 1
    return result


def ecdsa_sign(secret: int, digest: bytes, k: int):
    z = int.from_bytes(digest, "big")
    r = _mul(k)[0] % _N
    s = (pow(k, -1, _N) * (z + r * secret)) % _N
    return r, s


def ecdsa_verify(pub, digest: bytes, r: int, s: int) -> bool:
    if not (1 <= r < _N and 1 <= s < _N):
        return False
    z = int.from_bytes(digest, "big")
    w = pow(s, -1, _N)
    point = _add(_mul(z * w % _N), _mul(r * w % _N, pub))
    return point is not None and point[0] % _N == r


def make_assertion(secret: int, rp_id: str, origin: str,
                   challenge: bytes, counter: int,
                   user_verified: bool = True):
    client_data = json.dumps({
        "type": "webauthn.get",
        "challenge": challenge.hex(),
        "origin": origin,
    }, separators=(",", ":")).encode()
    flags = 0x01 | (0x04 if user_verified else 0)
    auth_data = hashlib.sha256(rp_id.encode()).digest() \
        + bytes([flags]) + counter.to_bytes(4, "big")
    digest = hashlib.sha256(
        auth_data + hashlib.sha256(client_data).digest()
    ).digest()
    signature = ecdsa_sign(secret, digest, k=0x5EED)
    return auth_data, client_data, signature


def verify_assertion(pub, rp_id: str, origin: str,
                     challenge: bytes, auth_data: bytes,
                     client_data: bytes, signature,
                     last_counter: int) -> dict:
    checks = {}
    parsed = json.loads(client_data)
    checks["type_ok"] = parsed.get("type") == "webauthn.get"
    checks["challenge_ok"] = \
        parsed.get("challenge") == challenge.hex()
    checks["origin_ok"] = parsed.get("origin") == origin
    checks["rp_hash_ok"] = auth_data[:32] == \
        hashlib.sha256(rp_id.encode()).digest()
    flags = auth_data[32]
    checks["user_present"] = bool(flags & 0x01)
    checks["user_verified"] = bool(flags & 0x04)
    counter = int.from_bytes(auth_data[33:37], "big")
    checks["counter_advances"] = counter > last_counter
    digest = hashlib.sha256(
        auth_data + hashlib.sha256(client_data).digest()
    ).digest()
    checks["signature_ok"] = ecdsa_verify(
        pub, digest, *signature)
    checks["all_ok"] = all(checks.values())
    return checks


def passkey_demo() -> dict:
    secret = 0x9A55E1
    pub = _mul(secret)
    # generator sanity: n*G is the identity
    generator_order_ok = _mul(_N) is None
    auth_data, client_data, signature = make_assertion(
        secret, "example.com", "https://example.com",
        challenge=b"\x01" * 32, counter=7)
    good = verify_assertion(
        pub, "example.com", "https://example.com",
        b"\x01" * 32, auth_data, client_data, signature,
        last_counter=6)
    # phishing origin: signature is genuine, origin is not
    phish_auth, phish_client, phish_sig = make_assertion(
        secret, "example.com", "https://examp1e.com",
        challenge=b"\x01" * 32, counter=8)
    phish = verify_assertion(
        pub, "example.com", "https://example.com",
        b"\x01" * 32, phish_auth, phish_client, phish_sig,
        last_counter=7)
    # cloned authenticator: counter does not advance
    clone = verify_assertion(
        pub, "example.com", "https://example.com",
        b"\x01" * 32, auth_data, client_data, signature,
        last_counter=7)
    return {
        "generator_order_ok": generator_order_ok,
        "assertion_all_ok": good["all_ok"],
        "phishing_origin_rejected": not phish["all_ok"]
        and phish["signature_ok"]
        and not phish["origin_ok"],
        "cloned_counter_rejected":
            not clone["counter_advances"],
    }
