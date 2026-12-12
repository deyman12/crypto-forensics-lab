"""Sphinx mixnet packets: layered routing with integrity.

Sender builds a packet for a path of mixes; each mix
peels one layer, learns only the next hop, and cannot
link incoming to outgoing packets. Header carries an
integrity MAC per hop (gamma) over the encrypted
routing block (beta); payload is onion-encrypted.
Replay tags let mixes drop duplicates.

Simplified Sphinx: DH shared secrets per hop, HMAC
stream encryption, fixed-size payload with padding.
The full format adds filler generation so headers
stay indistinguishable across hops.
"""
import hashlib
import hmac
import secrets

from labcore.crypto import G, N, point_mul

PAYLOAD_SIZE = 256


def hkdf(ikm, info, length=32):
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


def stream_xor(key, data, label=b""):
    stream = b""
    counter = 0
    while len(stream) < len(data):
        stream += hmac.new(
            key, label + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(data, stream))


class Mix:
    def __init__(self, name):
        self.name = name
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)
        self.seen_tags = set()


def build_packet(path, destination: bytes,
                 message: bytes):
    """path: list of Mix. Returns packet dict for path[0]."""
    payload = message + b"\x00" * (
        PAYLOAD_SIZE - len(message))
    # onion-encrypt payload from last hop backwards
    hop_secrets = []
    ephemerals = []
    for mix in path:
        ephemeral = secrets.randbelow(N - 1) + 1
        shared = point_mul(ephemeral, mix.public)
        hop_secrets.append(hkdf(
            shared[0].to_bytes(32, "big"), b"sphinx/hop"))
        ephemerals.append(point_mul(ephemeral, G))
    for secret_key in reversed(hop_secrets):
        payload = stream_xor(secret_key, payload,
                             b"payload")
    # routing block: next-hop names, encrypted per layer
    routing = destination
    layers = []
    for i in reversed(range(len(path))):
        block = routing
        encrypted = stream_xor(hop_secrets[i], block,
                               b"routing")
        gamma = hmac.new(hop_secrets[i], encrypted,
                         hashlib.sha256).digest()
        layers.append((ephemerals[i], encrypted, gamma))
        routing = path[i].name.encode()
    layers.reverse()
    return {"layers": layers, "payload": payload}


def process_packet(mix: Mix, packet):
    """Returns (next_hop_or_destination, packet) or
    None for replay/integrity failure."""
    ephemeral_public, encrypted, gamma = \
        packet["layers"][0]
    shared = point_mul(mix.secret, ephemeral_public)
    key = hkdf(shared[0].to_bytes(32, "big"),
               b"sphinx/hop")
    expected = hmac.new(key, encrypted,
                        hashlib.sha256).digest()
    if not hmac.compare_digest(gamma, expected):
        return None
    tag = hashlib.sha256(
        ephemeral_public[0].to_bytes(32, "big")).digest()
    if tag in mix.seen_tags:
        return None
    mix.seen_tags.add(tag)
    routing = stream_xor(key, encrypted, b"routing")
    payload = stream_xor(key, packet["payload"],
                         b"payload")
    return routing, {"layers": packet["layers"][1:],
                     "payload": payload}


def sphinx_demo() -> dict:
    mixes = [Mix(f"mix-{i}") for i in range(3)]
    message = b"meet at the usual place"
    packet = build_packet(mixes, b"destination-node",
                          message)
    hops = []
    current = packet
    for mix in mixes:
        result = process_packet(mix, current)
        if result is None:
            break
        routing, current = result
        hops.append(routing.decode())
    delivered = current["payload"].rstrip(b"\x00")
    # replay the same packet at the first mix
    replay = process_packet(mixes[0], packet)
    return {
        "path_length": len(mixes),
        "routing_seen_by_hops": hops,
        "message_delivered": delivered == message,
        "replay_rejected": replay is None,
    }
