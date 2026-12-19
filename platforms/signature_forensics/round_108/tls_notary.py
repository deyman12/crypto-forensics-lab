"""TLSNotary model: selective disclosure of TLS transcripts.

Client and notary secret-share the TLS session MAC key,
so neither can forge records alone; the notary attests
to a commitment over the transcript. The client later
reveals chosen byte ranges of the server response and
proves they belong to the attested transcript, with
the rest redacted. Commitment here is a Merkle tree
over transcript chunks; production TLSNotary uses
MPC-TLS with garbled circuits / VOLE and signed
attestations, modeled here by additive MAC shares and
an HMAC attestation key.
"""
import hashlib
import hmac
import secrets

CHUNK = 16


def merkle_root(chunks):
    level = [hashlib.sha256(b"leaf" + c).digest()
             for c in chunks]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(
            b"node" + level[i] + level[i + 1]).digest()
            for i in range(0, len(level), 2)]
    return level[0]


def merkle_proof(chunks, index):
    level = [hashlib.sha256(b"leaf" + c).digest()
             for c in chunks]
    proof = []
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        sibling = index ^ 1
        proof.append((sibling, level[sibling]))
        level = [hashlib.sha256(
            b"node" + level[i] + level[i + 1]).digest()
            for i in range(0, len(level), 2)]
        index //= 2
    return proof


def merkle_verify(chunk, index, proof, root) -> bool:
    node = hashlib.sha256(b"leaf" + chunk).digest()
    for sibling_index, sibling in proof:
        if sibling_index < index:
            node = hashlib.sha256(
                b"node" + sibling + node).digest()
        else:
            node = hashlib.sha256(
                b"node" + node + sibling).digest()
        index //= 2
    return node == root


class Session:
    """Additive shares of the record MAC key."""

    def __init__(self):
        self.client_share = secrets.token_bytes(32)
        self.notary_share = secrets.token_bytes(32)
        self.attestation_key = secrets.token_bytes(32)

    def record_mac(self, record: bytes) -> bytes:
        # each side MACs with its share; XOR of the two
        # tags is the joint tag neither can forge alone
        client_tag = hmac.new(self.client_share, record,
                              hashlib.sha256).digest()
        notary_tag = hmac.new(self.notary_share, record,
                              hashlib.sha256).digest()
        return bytes(a ^ b for a, b in
                     zip(client_tag, notary_tag))

    def attest(self, transcript: bytes) -> dict:
        chunks = [transcript[i:i + CHUNK]
                  for i in range(0, len(transcript), CHUNK)]
        root = merkle_root(chunks)
        mac = self.record_mac(transcript)
        signature = hmac.new(
            self.attestation_key, root + mac,
            hashlib.sha256).digest()
        return {"root": root, "mac": mac,
                "signature": signature,
                "chunk_count": len(chunks)}


def disclose(transcript: bytes, chunk_index: int):
    chunks = [transcript[i:i + CHUNK]
              for i in range(0, len(transcript), CHUNK)]
    return {
        "chunk_index": chunk_index,
        "chunk": chunks[chunk_index],
        "proof": merkle_proof(chunks, chunk_index),
    }


def verify_disclosure(session: Session, attestation,
                      disclosure) -> bool:
    expected = hmac.new(
        session.attestation_key,
        attestation["root"] + attestation["mac"],
        hashlib.sha256).digest()
    if not hmac.compare_digest(expected,
                               attestation["signature"]):
        return False
    return merkle_verify(disclosure["chunk"],
                         disclosure["chunk_index"],
                         disclosure["proof"],
                         attestation["root"])


def tls_notary_demo() -> dict:
    session = Session()
    transcript = (b"HTTP/1.1 200 OK\r\n"
                  b"content-type: application/json\r\n\r\n"
                  b'{"balance": 4242, "account": '
                  b'"secret-account-id", "tier": "gold"}')
    attestation = session.attest(transcript)
    # disclose the chunk containing the balance only
    balance_pos = transcript.index(b"4242")
    chunk_index = balance_pos // CHUNK
    disclosure = disclose(transcript, chunk_index)
    valid = verify_disclosure(session, attestation,
                              disclosure)
    forged = dict(disclosure)
    forged["chunk"] = b'{"balance": 9999'[:CHUNK]
    forged_rejected = not verify_disclosure(
        session, attestation, forged)
    return {
        "transcript_bytes": len(transcript),
        "chunks": attestation["chunk_count"],
        "disclosed_chunk": disclosure["chunk"].decode(
            errors="replace"),
        "disclosure_valid": valid,
        "forged_chunk_rejected": forged_rejected,
    }
