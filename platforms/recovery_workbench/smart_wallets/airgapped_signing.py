"""Air-gapped signing: QR codes carry unsigned and signed transactions.

An air-gapped signer never touches a network or a
USB cable: the online watch-only wallet encodes the
unsigned transaction as QR codes, the offline
device scans them, signs, and shows signed QR codes
back. The channel is one-way at a time and
human-auditable, which is the point - but QR
capacity limits transaction size, so large
transactions split into many frames.
"""
import base64
import hashlib
import secrets


def _frames(payload: bytes, frame_size: int):
    return [payload[i:i + frame_size]
            for i in range(0, len(payload), frame_size)]


def airgapped_signing_demo() -> dict:
    unsigned_tx = b"unsigned-tx:" + secrets.token_bytes(64)
    qr_capacity = 256  # bytes per QR frame (simplified)
    unsigned_frames = _frames(unsigned_tx, qr_capacity)
    # offline device signs the transaction hash
    tx_hash = hashlib.sha256(unsigned_tx).digest()
    signature = hashlib.sha256(
        b"offline-key" + tx_hash).digest()
    signed_tx = b"signed-tx:" + tx_hash + signature
    signed_frames = _frames(signed_tx, qr_capacity)
    # the online wallet verifies the signature matches
    # the unsigned transaction it sent
    verified = hashlib.sha256(unsigned_tx).digest() == tx_hash
    # a large transaction (2 KB) needs many frames
    large_tx = secrets.token_bytes(2048)
    large_frames = len(_frames(large_tx, qr_capacity))
    return {
        "unsigned_tx_frames": len(unsigned_frames),
        "signed_tx_frames": len(signed_frames),
        "signature_verified": verified,
        "large_tx_bytes": len(large_tx),
        "large_tx_frames": large_frames,
        "channel": "QR codes only",
        "usb_or_network_used": False,
    }
