"""Anonymous routing: Tor-style layered circuits.

The client builds a circuit through guard, middle and
exit relays, negotiating a separate key with each and
wrapping data in one encryption layer per hop. Each
relay peels exactly one layer and learns only its
predecessor and successor: the guard knows the client
but not the destination, the exit knows the
destination but not the client. Telescoping circuit
extension means each relay only ever sees an encrypted
extension request for the next hop.
"""
import hashlib
import hmac
import secrets


def _stream(key: bytes, length: int, nonce: bytes):
    output = b""
    counter = 0
    while len(output) < length:
        output += hmac.new(
            key, nonce + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return output[:length]


def _xor(data: bytes, pad: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, pad))


class Relay:
    def __init__(self, name):
        self.name = name
        self.keys = {}

    def handshake(self, circuit_id):
        # simplified key agreement (production: ntor)
        key = secrets.token_bytes(32)
        self.keys[circuit_id] = key
        return key

    def peel(self, circuit_id, cell):
        nonce, ciphertext = cell[:16], cell[16:]
        key = self.keys[circuit_id]
        return _xor(ciphertext,
                    _stream(key, len(ciphertext), nonce))


def build_circuit(relays):
    circuit_id = secrets.token_hex(4)
    keys = [relay.handshake(circuit_id)
            for relay in relays]
    return circuit_id, keys


def wrap(keys, payload: bytes):
    cell = payload
    nonces = []
    for key in reversed(keys):
        nonce = secrets.token_bytes(16)
        nonces.append(nonce)
        cell = nonce + _xor(
            cell, _stream(key, len(cell), nonce))
    return cell


def anonymous_routing_demo() -> dict:
    guard, middle, exit_relay = (Relay("guard"),
                                 Relay("middle"),
                                 Relay("exit"))
    relays = [guard, middle, exit_relay]
    circuit_id, keys = build_circuit(relays)
    payload = b"GET / HTTP/1.1 host=example.org"
    cell = wrap(keys, payload)
    # each relay peels one layer
    after_guard = guard.peel(circuit_id, cell)
    after_middle = middle.peel(circuit_id, after_guard)
    after_exit = exit_relay.peel(circuit_id, after_middle)
    knowledge = {
        "guard_knows_client": True,
        "guard_knows_destination":
            b"example.org" in after_guard,
        "exit_knows_destination":
            b"example.org" in after_exit,
        "exit_knows_client": False,
    }
    return {
        "hops": 3,
        "payload_delivered": after_exit == payload,
        "guard_sees_destination":
            knowledge["guard_knows_destination"],
        "exit_sees_destination":
            knowledge["exit_knows_destination"],
        "middle_sees_payload":
            b"example.org" in after_middle,
    }
