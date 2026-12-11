"""DNSSEC: a chain of signatures from root to record.

Each zone signs its records (RRSIG) and publishes a
hash of its key (DS) in the parent zone, which signs
that. Validation walks root -> TLD -> domain,
checking each link; a forged record or swapped key
breaks the chain. Modeled with HMAC signatures
standing in for RSA/ECDSA zone keys.
"""
import hashlib
import hmac


def _sign(key: bytes, data: bytes) -> bytes:
    return hmac.new(key, data, hashlib.sha256).digest()


def _ds_hash(dnskey: bytes) -> bytes:
    return hashlib.sha256(dnskey).digest()


class Zone:
    def __init__(self, name: str, key: bytes):
        self.name = name
        self.key = key
        self.records = {}

    def add_record(self, name: str, value: str):
        data = f"{name}={value}".encode()
        self.records[name] = (value, _sign(self.key, data))

    def ds_record(self) -> bytes:
        return _ds_hash(self.key)


def validate_chain(zones: list, ds_records: list,
                   record_name: str) -> bool:
    # each zone's key must match DS published by parent
    for zone, ds in zip(zones[1:], ds_records):
        if _ds_hash(zone.key) != ds:
            return False
    leaf = zones[-1]
    value, signature = leaf.records[record_name]
    expected = _sign(leaf.key,
                     f"{record_name}={value}".encode())
    return hmac.compare_digest(signature, expected)


def dnssec_demo() -> dict:
    root = Zone(".", b"root-key")
    tld = Zone("example", b"tld-key")
    domain = Zone("bank.example", b"domain-key")
    domain.add_record("bank.example", "192.0.2.1")
    zones = [root, tld, domain]
    ds_records = [tld.ds_record(), domain.ds_record()]
    valid = validate_chain(zones, ds_records,
                           "bank.example")
    # attacker swaps domain key
    attacker = Zone("bank.example", b"attacker-key")
    attacker.add_record("bank.example", "203.0.113.66")
    forged = validate_chain([root, tld, attacker],
                            ds_records, "bank.example")
    return {
        "chain_validates": valid,
        "swapped_key_rejected": not forged,
        "chain_length": len(zones),
    }
