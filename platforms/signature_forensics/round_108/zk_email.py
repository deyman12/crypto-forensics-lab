"""ZK Email model: DKIM signatures proven in zero knowledge.

Real ZK Email proves in a SNARK that a DKIM RSA
signature verifies over email headers containing a
claim (sender domain, a subject pattern), revealing
only the claim. This module implements the two real
ingredients around the circuit: DKIM-style RSA signing
of canonicalized headers, and a Guillou-Quisquater
zero-knowledge proof of knowledge of the RSA signature
(s^e = encoded digest mod n) bound to the disclosed
claim, so the signature and headers stay hidden.

Disclosed gap: the claim-to-headers binding that a
SNARK circuit enforces is modeled here by including
the claim in the proof challenge and the header digest
in the statement; a malicious prover with a valid
signature over different headers is exactly what the
circuit exists to exclude.
"""
import hashlib
import secrets


def _is_prime(n, rounds=16):
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % small == 0:
            return n == small
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = 2 + secrets.randbelow(n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime(bits):
    while True:
        candidate = secrets.randbits(bits) | \
            (1 << (bits - 1)) | 1
        if _is_prime(candidate):
            return candidate


def dkim_keygen(bits=1024):
    p, q = _prime(bits // 2), _prime(bits // 2)
    n = p * q
    e = 65537
    d = pow(e, -1, (p - 1) * (q - 1))
    return (n, e), d


def canonical_headers(headers: dict) -> bytes:
    lines = []
    for name in ("from", "to", "subject", "date"):
        value = " ".join(headers[name].split())
        lines.append(f"{name}:{value}")
    return "\r\n".join(lines).encode()


def header_digest(headers: dict) -> bytes:
    return hashlib.sha256(
        canonical_headers(headers)).digest()


def dkim_sign(private_d, public, headers) -> int:
    n, _e = public
    digest = int.from_bytes(header_digest(headers), "big")
    return pow(digest, private_d, n)


def dkim_verify(public, headers, signature) -> bool:
    n, e = public
    digest = int.from_bytes(header_digest(headers), "big")
    return pow(signature, e, n) == digest


def prove_claim(public, headers, signature, claim: str):
    """Guillou-Quisquater proof of knowledge of s with
    s^e = digest (mod n), challenge bound to claim."""
    n, e = public
    digest = int.from_bytes(header_digest(headers), "big")
    r = secrets.randbelow(n - 1) + 1
    commitment = pow(r, e, n)
    challenge = int.from_bytes(hashlib.sha256(
        commitment.to_bytes(128, "big") +
        digest.to_bytes(32, "big") +
        claim.encode()).digest(), "big") % (1 << 128)
    response = r * pow(signature, challenge, n) % n
    return {
        "claim": claim,
        "header_digest": digest,
        "commitment": commitment,
        "response": response,
    }


def verify_claim(public, proof) -> bool:
    n, e = public
    challenge = int.from_bytes(hashlib.sha256(
        proof["commitment"].to_bytes(128, "big") +
        proof["header_digest"].to_bytes(32, "big") +
        proof["claim"].encode()).digest(),
        "big") % (1 << 128)
    lhs = pow(proof["response"], e, n)
    rhs = proof["commitment"] * pow(
        proof["header_digest"], challenge, n) % n
    return lhs == rhs


def zk_email_demo() -> dict:
    public, private_d = dkim_keygen()
    headers = {
        "from": "alice@example.com",
        "to": "bob@example.org",
        "subject": "Your receipt #12345",
        "date": "Sat, 12 Dec 2026 13:00:00 +0700",
    }
    signature = dkim_sign(private_d, public, headers)
    dkim_valid = dkim_verify(public, headers, signature)
    proof = prove_claim(public, headers, signature,
                        "from-domain:example.com")
    proof_valid = verify_claim(public, proof)
    forged = dict(proof)
    forged["claim"] = "from-domain:evil.example"
    forged_rejected = not verify_claim(public, forged)
    return {
        "dkim_signature_valid": dkim_valid,
        "zk_claim_proof_valid": proof_valid,
        "forged_claim_rejected": forged_rejected,
        "headers_revealed": False,
    }
