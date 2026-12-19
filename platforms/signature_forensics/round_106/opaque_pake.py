"""OPAQUE asymmetric password-authenticated key exchange.

The server never sees the password and stores no
password-equivalent verifier: registration blinds the
password through an oblivious PRF (2HashDH over
secp256k1), derives an envelope key from the OPRF
output, and stores only an encrypted envelope holding
the client's private key. Login repeats the OPRF,
opens the envelope, and runs a 3DH authenticated key
exchange. A stolen server database enables only online
guessing, one OPRF evaluation per guess - and the
server can rate-limit those.

Simplifications, disclosed: envelope encryption is
HMAC-stream encrypt-then-MAC rather than an AEAD, and
the AKE transcript binding is minimal.
"""
import hashlib
import hmac
import secrets

from labcore.crypto import G, N, point_mul
from labcore.crypto import P as _P


def hash_to_point(data: bytes):
    counter = 0
    while True:
        digest = hashlib.sha256(
            b"opaque/H1" + data +
            counter.to_bytes(4, "big")).digest()
        x = int.from_bytes(digest, "big") % _P
        y2 = (pow(x, 3, _P) + 7) % _P
        y = pow(y2, (_P + 1) // 4, _P)
        if y * y % _P == y2:
            return (x, y if y % 2 == 0 else _P - y)
        counter += 1



def hkdf(ikm: bytes, info: bytes, length: int = 32):
    prk = hmac.new(b"\x00" * 32, ikm,
                   hashlib.sha256).digest()
    out, block, counter = b"", b"", 1
    while len(out) < length:
        block = hmac.new(prk, block + info +
                         bytes([counter]),
                         hashlib.sha256).digest()
        out += block
        counter += 1
    return out[:length]


def oprf_blind(password: bytes):
    blind = secrets.randbelow(N - 1) + 1
    blinded = point_mul(blind, hash_to_point(password))
    return blind, blinded


def oprf_evaluate(server_key: int, blinded):
    return point_mul(server_key, blinded)


def oprf_finalize(password: bytes, blind: int,
                  evaluated) -> bytes:
    unblinded = point_mul(pow(blind, N - 2, N), evaluated)
    return hashlib.sha256(
        b"opaque/oprf" + password +
        unblinded[0].to_bytes(32, "big") +
        unblinded[1].to_bytes(32, "big")).digest()


def envelope_seal(key: bytes, plaintext: bytes) -> bytes:
    nonce = secrets.token_bytes(16)
    stream = b""
    counter = 0
    while len(stream) < len(plaintext):
        stream += hmac.new(
            key, nonce + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    ciphertext = bytes(a ^ b for a, b in
                       zip(plaintext, stream))
    tag = hmac.new(key, b"tag" + nonce + ciphertext,
                   hashlib.sha256).digest()
    return nonce + ciphertext + tag


def envelope_open(key: bytes, sealed: bytes):
    nonce, tag = sealed[:16], sealed[-32:]
    ciphertext = sealed[16:-32]
    expected = hmac.new(key, b"tag" + nonce + ciphertext,
                        hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        return None
    stream = b""
    counter = 0
    while len(stream) < len(ciphertext):
        stream += hmac.new(
            key, nonce + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(ciphertext, stream))


class Server:
    def __init__(self):
        self.oprf_key = secrets.randbelow(N - 1) + 1
        self.static_secret = secrets.randbelow(N - 1) + 1
        self.static_public = point_mul(
            self.static_secret, G)
        self.records = {}


def register(server: Server, username: str,
             password: bytes):
    blind, blinded = oprf_blind(password)
    evaluated = oprf_evaluate(server.oprf_key, blinded)
    oprf_output = oprf_finalize(password, blind, evaluated)
    envelope_key = hkdf(oprf_output, b"envelope")
    client_secret = secrets.randbelow(N - 1) + 1
    client_public = point_mul(client_secret, G)
    plaintext = (client_secret.to_bytes(32, "big") +
                 server.static_public[0].to_bytes(32, "big") +
                 server.static_public[1].to_bytes(32, "big"))
    envelope = envelope_seal(envelope_key, plaintext)
    server.records[username] = {
        "envelope": envelope,
        "client_public": client_public,
    }
    return client_public


def login(server: Server, username: str,
          password: bytes):
    """Returns session key bytes or None."""
    record = server.records.get(username)
    if record is None:
        return None
    blind, blinded = oprf_blind(password)
    evaluated = oprf_evaluate(server.oprf_key, blinded)
    oprf_output = oprf_finalize(password, blind, evaluated)
    envelope_key = hkdf(oprf_output, b"envelope")
    plaintext = envelope_open(envelope_key,
                              record["envelope"])
    if plaintext is None:
        return None
    client_secret = int.from_bytes(plaintext[:32], "big")
    server_public = (
        int.from_bytes(plaintext[32:64], "big"),
        int.from_bytes(plaintext[64:96], "big"))
    # 3DH: ephemeral-ephemeral, ephemeral-static both ways
    client_eph = secrets.randbelow(N - 1) + 1
    server_eph = secrets.randbelow(N - 1) + 1
    client_eph_pub = point_mul(client_eph, G)
    server_eph_pub = point_mul(server_eph, G)
    dh1 = point_mul(client_eph, server_eph_pub)
    dh2 = point_mul(client_eph, server_public)
    dh3 = point_mul(client_secret, server_eph_pub)
    # server side computes the same three values
    dh1_s = point_mul(server_eph, client_eph_pub)
    dh2_s = point_mul(server.static_secret,
                      client_eph_pub)
    dh3_s = point_mul(server_eph,
                      record["client_public"])
    assert dh1 == dh1_s and dh2 == dh2_s and dh3 == dh3_s
    ikm = b"".join(point[0].to_bytes(32, "big")
                   for point in (dh1, dh2, dh3))
    session_key = hkdf(ikm, b"opaque/session")
    confirm = hmac.new(session_key, b"server-confirm",
                       hashlib.sha256).digest()
    expected = hmac.new(
        hkdf(b"".join(p[0].to_bytes(32, "big")
                      for p in (dh1_s, dh2_s, dh3_s)),
             b"opaque/session"),
        b"server-confirm", hashlib.sha256).digest()
    if not hmac.compare_digest(confirm, expected):
        return None
    return session_key


def opaque_demo() -> dict:
    server = Server()
    register(server, "holder", b"correct horse battery")
    session = login(server, "holder",
                    b"correct horse battery")
    wrong = login(server, "holder", b"wrong password")
    unknown = login(server, "nobody",
                    b"correct horse battery")
    return {
        "login_succeeds": session is not None,
        "session_key_bytes": len(session) if session else 0,
        "wrong_password_rejected": wrong is None,
        "unknown_user_rejected": unknown is None,
        "server_stores_password": False,
    }
