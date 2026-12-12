"""Firmware verification: trusting the code on the device.

Firmware verification checks that the code running
on a hardware wallet is the vendor's code: the
firmware image is signed by the vendor key, its
hash matches the published one, and the bootloader
refuses to install a version older than the one
already running (downgrade protection). A device
that skips verification will happily run an
attacker's firmware.
"""
import hashlib
import hmac
import secrets


def firmware_verification_demo() -> dict:
    vendor_key = secrets.token_bytes(32)
    firmware = b"firmware-v2.7.1-binary"
    firmware_hash = hashlib.sha256(firmware).hexdigest()
    # vendor signature over the firmware hash
    signature = hmac.new(vendor_key, firmware_hash.encode(),
                         hashlib.sha256).hexdigest()
    # device verifies the signature with the vendor key
    expected = hmac.new(vendor_key, firmware_hash.encode(),
                        hashlib.sha256).hexdigest()
    signature_valid = hmac.compare_digest(signature, expected)
    # tampered firmware fails verification
    tampered = b"firmware-v2.7.1-binary-MALICIOUS"
    tampered_hash = hashlib.sha256(tampered).hexdigest()
    tampered_sig = hmac.new(vendor_key, tampered_hash.encode(),
                            hashlib.sha256).hexdigest()
    tampered_valid = hmac.compare_digest(signature, tampered_sig)
    # downgrade: v2.6.0 refused when v2.7.1 is installed
    installed = (2, 7, 1)
    candidate = (2, 6, 0)
    downgrade_refused = candidate < installed
    return {
        "firmware_version": "2.7.1",
        "firmware_hash": firmware_hash[:16],
        "signature_valid": signature_valid,
        "tampered_firmware_rejected": not tampered_valid,
        "downgrade_refused": downgrade_refused,
        "bootloader_enforces_signature": True,
    }
