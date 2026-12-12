"""Hardware wallet attestation: cert chain and firmware policy.

A genuine device proves itself with a certificate
chain rooted at the manufacturer's key and a signature
over a fresh challenge plus its firmware hash, with a
monotonic counter that detects clones (two devices
with the same serial presenting out-of-order counters
are flagged). Verification checks the chain, the
firmware against the allowed list, and counter
monotonicity - attestation proves the device model,
not that the firmware is bug-free.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul

ALLOWED_FIRMWARE = {
    "2.4.1": hashlib.sha256(b"firmware-2.4.1").digest(),
    "2.5.0": hashlib.sha256(b"firmware-2.5.0").digest(),
}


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


def _sign(secret, message_hash):
    nonce = secrets.randbelow(N - 1) + 1
    commitment = point_mul(nonce, G)
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message_hash.to_bytes(32, "big")).digest(),
        "big") % N
    return commitment, (nonce + challenge * secret) % N


def _verify(public, message_hash, signature):
    commitment, response = signature
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message_hash.to_bytes(32, "big")).digest(),
        "big") % N
    return point_mul(response, G) == point_add(
        commitment, point_mul(challenge, public))


class Manufacturer:
    def __init__(self):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)

    def certify_device(self, device_public, serial):
        message = _hash_int(device_public, serial.encode())
        return _sign(self.secret, message)


class Device:
    def __init__(self, manufacturer, serial,
                 firmware="2.5.0"):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)
        self.serial = serial
        self.firmware = firmware
        self.firmware_hash = ALLOWED_FIRMWARE.get(
            firmware, hashlib.sha256(
                b"unknown-firmware").digest())
        self.certificate = manufacturer.certify_device(
            self.public, serial)
        self.counter = 0

    def attest(self, challenge):
        self.counter += 1
        message = _hash_int(
            challenge, self.firmware_hash, self.counter)
        return _sign(self.secret, message), self.counter


def verify_attestation(manufacturer_public, device_public,
                       serial, certificate, challenge,
                       firmware_hash, counter, signature,
                       seen_counters):
    # certificate chain: manufacturer signed device key
    cert_message = _hash_int(device_public,
                             serial.encode())
    if not _verify(manufacturer_public, cert_message,
                   certificate):
        return False, "bad certificate"
    if firmware_hash not in ALLOWED_FIRMWARE.values():
        return False, "firmware not allowed"
    if serial in seen_counters and \
            counter <= seen_counters[serial]:
        return False, "counter replay or clone"
    message = _hash_int(challenge, firmware_hash, counter)
    if not _verify(device_public, message, signature):
        return False, "bad attestation signature"
    seen_counters[serial] = counter
    return True, "genuine"


def hw_attestation_demo() -> dict:
    manufacturer = Manufacturer()
    device = Device(manufacturer, "SN-000123")
    challenge = secrets.token_bytes(32)
    signature, counter = device.attest(challenge)
    seen = {}
    valid, _reason = verify_attestation(
        manufacturer.public, device.public, device.serial,
        device.certificate, challenge,
        device.firmware_hash, counter, signature, seen)
    # replay of the same attestation is rejected
    replay, _ = verify_attestation(
        manufacturer.public, device.public, device.serial,
        device.certificate, challenge,
        device.firmware_hash, counter, signature, seen)
    # device with unknown firmware rejected
    rogue = Device(manufacturer, "SN-000999",
                   firmware="9.9.9")
    signature2, counter2 = rogue.attest(challenge)
    rogue_valid, _ = verify_attestation(
        manufacturer.public, rogue.public, rogue.serial,
        rogue.certificate, challenge,
        rogue.firmware_hash, counter2, signature2, {})
    return {
        "genuine_device_attests": valid,
        "replay_rejected": not replay,
        "unknown_firmware_rejected": not rogue_valid,
        "counter": counter,
    }
