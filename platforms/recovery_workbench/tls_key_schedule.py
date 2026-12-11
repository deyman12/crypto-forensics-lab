"""TLS 1.3 key schedule: one secret, many labeled keys.

HKDF-Extract mixes the ECDHE shared secret into an
early/handshake/master secret chain; HKDF-Expand-Label
derives per-purpose keys (client/server traffic,
finished, exporter) bound to the transcript hash, so
keys are unique to this handshake's exact messages.
Forward secrecy comes from ephemeral ECDHE; PSK
resumption mixes in the ticket secret.
"""
import hashlib
import hmac


def hkdf_extract(salt: bytes, ikm: bytes) -> bytes:
    if not salt:
        salt = bytes(32)
    return hmac.new(salt, ikm, hashlib.sha256).digest()


def hkdf_expand(prk: bytes, info: bytes,
                length: int) -> bytes:
    out, block, counter = b"", b"", 1
    while len(out) < length:
        block = hmac.new(
            prk, block + info + bytes([counter]),
            hashlib.sha256).digest()
        out += block
        counter += 1
    return out[:length]


def expand_label(secret: bytes, label: str,
                 context: bytes, length: int) -> bytes:
    full_label = b"tls13 " + label.encode()
    info = (length.to_bytes(2, "big")
            + bytes([len(full_label)]) + full_label
            + bytes([len(context)]) + context)
    return hkdf_expand(secret, info, length)


def tls_demo() -> dict:
    ecdhe_secret = bytes(range(32))
    transcript = hashlib.sha256(b"ClientHello..ServerHello").digest()
    early = hkdf_extract(b"", bytes(32))
    derived = expand_label(
        early, "derived",
        hashlib.sha256(b"").digest(), 32)
    handshake = hkdf_extract(derived, ecdhe_secret)
    client_key = expand_label(
        handshake, "c hs traffic", transcript, 32)
    server_key = expand_label(
        handshake, "s hs traffic", transcript, 32)
    # different transcript -> different keys
    other_transcript = hashlib.sha256(b"tampered").digest()
    client_key_other = expand_label(
        handshake, "c hs traffic", other_transcript, 32)
    return {
        "client_server_keys_differ": client_key != server_key,
        "transcript_binding": client_key != client_key_other,
        "key_length": len(client_key),
    }
