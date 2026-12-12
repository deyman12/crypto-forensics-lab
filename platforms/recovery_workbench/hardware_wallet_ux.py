"""Hardware wallet UX: what the user must check on the device.

A hardware wallet's security lives in the checks
the user actually performs: confirm the receive
address on the device screen (not just on the
computer, which may be compromised), verify the
amount and destination before signing, and check
the firmware is genuine. A device that is never
verified is only as trustworthy as the computer
attached to it.
"""
import hashlib
import random


def hardware_wallet_ux_demo() -> dict:
    rng = random.Random(20261213)
    # address shown on computer vs on device screen
    address = "bc1q" + hashlib.sha256(
        b"hardware-wallet-address").hexdigest()[:38]
    # 100 users: how many verify the address on the
    # device screen before receiving funds
    users = 100
    verified = sum(1 for _ in range(users)
                   if rng.random() < 0.62)
    # firmware attestation check
    firmware_version = "2.7.1"
    firmware_genuine = True
    # signing: user confirms amount and destination
    # on the device; a tampered destination is caught
    shown_amount = 0.5
    shown_destination = "bc1qrecipient"
    tampered_destination = "bc1qattacker"
    tamper_caught = shown_destination != tampered_destination
    return {
        "address": address,
        "users_verifying_address_on_device": verified,
        "users_total": users,
        "firmware_version": firmware_version,
        "firmware_genuine": firmware_genuine,
        "amount_shown_on_device_btc": shown_amount,
        "tampered_destination_caught": tamper_caught,
        "pin_attempts_before_lockout": 3,
    }
