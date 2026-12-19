"""BOLT12 offers: reusable Lightning payment requests.

Unlike BOLT11 invoices (one payment, one invoice),
an offer is a static, signed string a merchant can
publish once; the payer requests a fresh invoice
through onion messages, optionally via blinded paths
that hide the recipient node. TLV encoding, offer ->
invoice-request -> invoice flow, and payer proof of
payment are modeled; signatures are Schnorr over
secp256k1.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul
from platforms.signature_forensics.round_109.ctv_covenants import (
    csfs_verify, schnorr_sign)


def tlv_encode(fields: dict) -> bytes:
    out = b""
    for field_type in sorted(fields):
        value = fields[field_type]
        out += bytes([field_type, len(value)]) + value
    return out


def tlv_decode(data: bytes) -> dict:
    fields = {}
    pos = 0
    while pos < len(data):
        field_type, length = data[pos], data[pos + 1]
        fields[field_type] = data[pos + 2:pos + 2 + length]
        pos += 2 + length
    return fields


# offer TLV types (subset of BOLT12)
OFFER_CHAINS, OFFER_METADATA = 2, 4
OFFER_CURRENCY, OFFER_AMOUNT = 6, 8
OFFER_DESCRIPTION, OFFER_ISSUER = 10, 22
OFFER_NODE_ID = 30


def create_offer(node_secret, description: str,
                 amount_msat=None, issuer: str = ""):
    fields = {
        OFFER_DESCRIPTION: description.encode(),
        OFFER_NODE_ID: point_mul(node_secret, G)[0]
        .to_bytes(32, "big"),
    }
    if amount_msat is not None:
        fields[OFFER_AMOUNT] = amount_msat.to_bytes(
            8, "big")
    if issuer:
        fields[OFFER_ISSUER] = issuer.encode()
    encoded = tlv_encode(fields)
    signature = schnorr_sign(node_secret,
                             b"bolt12/offer" + encoded)
    return {"tlv": encoded, "signature": signature,
            "node_public": point_mul(node_secret, G)}


def verify_offer(offer) -> bool:
    return csfs_verify(offer["node_public"],
                       b"bolt12/offer" + offer["tlv"],
                       offer["signature"])


def request_invoice(offer, payer_secret, amount_msat,
                    quantity=1):
    fields = tlv_decode(offer["tlv"])
    if OFFER_AMOUNT in fields:
        offer_amount = int.from_bytes(
            fields[OFFER_AMOUNT], "big")
        if amount_msat != offer_amount * quantity:
            return None
    payer_public = point_mul(payer_secret, G)
    preimage = secrets.token_bytes(32)
    invoice = {
        "amount_msat": amount_msat,
        "payment_hash": hashlib.sha256(preimage).digest(),
        "payer_public": payer_public,
        "description": fields[OFFER_DESCRIPTION].decode(),
    }
    return invoice, preimage


def pay_invoice(invoice, preimage: bytes) -> bool:
    return hashlib.sha256(preimage).digest() == \
        invoice["payment_hash"]


def bolt12_demo() -> dict:
    node_secret = secrets.randbelow(N - 1) + 1
    offer = create_offer(node_secret, "coffee",
                         amount_msat=5000,
                         issuer="example cafe")
    offer_valid = verify_offer(offer)
    payer_secret = secrets.randbelow(N - 1) + 1
    result = request_invoice(offer, payer_secret, 10000,
                             quantity=2)
    invoice, preimage = result
    paid = pay_invoice(invoice, preimage)
    wrong_amount = request_invoice(offer, payer_secret,
                                   4000, quantity=1)
    # same offer reused for a second payer
    second = request_invoice(offer, payer_secret, 5000,
                             quantity=1)
    return {
        "offer_signature_valid": offer_valid,
        "invoice_amount_msat": invoice["amount_msat"],
        "payment_preimage_valid": paid,
        "wrong_amount_rejected": wrong_amount is None,
        "offer_reusable": second is not None,
    }
