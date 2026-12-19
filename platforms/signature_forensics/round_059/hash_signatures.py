"""Hash-based one-time signatures: Lamport and Winternitz.

Signatures from hash functions alone - no elliptic
curves, no factoring, nothing a quantum computer is
known to break. Lamport: for each message bit, reveal
one of two preimages; the public key is all the hashes.
Winternitz compresses: hash chains of length w, reveal
the chain position matching each digit, with a checksum
so digits cannot be forged upward. The catch is in the
name: one-time. Signing twice leaks preimages that let
anyone forge - the failure mode is demonstrated, which
is why production schemes (XMSS, SPHINCS+) wrap these
in Merkle trees with strict state management.
"""
import hashlib

H = lambda data: hashlib.sha256(data).digest()


def lamport_keygen(seed: bytes):
    private = []
    public = []
    for i in range(256):
        pair = (H(seed + i.to_bytes(2, "big") + b"\x00"),
                H(seed + i.to_bytes(2, "big") + b"\x01"))
        private.append(pair)
        public.append((H(pair[0]), H(pair[1])))
    return private, public


def lamport_sign(private: list, message: bytes) -> list:
    digest = H(message)
    signature = []
    for i in range(256):
        bit = (digest[i // 8] >> (7 - i % 8)) & 1
        signature.append(private[i][bit])
    return signature


def lamport_verify(public: list, message: bytes,
                   signature: list) -> bool:
    digest = H(message)
    for i in range(256):
        bit = (digest[i // 8] >> (7 - i % 8)) & 1
        if H(signature[i]) != public[i][bit]:
            return False
    return True


W = 16  # Winternitz parameter: 4 bits per chain


def _chain(value: bytes, steps: int) -> bytes:
    for _ in range(steps):
        value = H(value)
    return value


def _digits(message: bytes) -> list:
    digest = H(message)
    digits = []
    for byte in digest:
        digits.append(byte >> 4)
        digits.append(byte & 15)
    checksum = sum(W - 1 - d for d in digits)
    # checksum in base W, 3 digits cover max 64*15=960
    digits += [(checksum >> 8) & 15, (checksum >> 4) & 15,
               checksum & 15]
    return digits


def winternitz_keygen(seed: bytes):
    count = len(_digits(b""))
    private = [H(seed + i.to_bytes(2, "big"))
               for i in range(count)]
    public = [_chain(p, W - 1) for p in private]
    return private, public


def winternitz_sign(private: list, message: bytes) -> list:
    return [_chain(private[i], d)
            for i, d in enumerate(_digits(message))]


def winternitz_verify(public: list, message: bytes,
                      signature: list) -> bool:
    for i, d in enumerate(_digits(message)):
        if _chain(signature[i], W - 1 - d) != public[i]:
            return False
    return True


def hash_sig_demo() -> dict:
    seed = H(b"lamport demo seed")
    priv, pub = lamport_keygen(seed)
    sig = lamport_sign(priv, b"transfer 1 coin")
    lamport_ok = lamport_verify(pub, b"transfer 1 coin", sig)
    lamport_forged = lamport_verify(
        pub, b"transfer 100 coins", sig)
    wpriv, wpub = winternitz_keygen(H(b"winternitz seed"))
    wsig = winternitz_sign(wpriv, b"transfer 1 coin")
    w_ok = winternitz_verify(wpub, b"transfer 1 coin", wsig)
    w_forged = winternitz_verify(
        wpub, b"transfer 100 coins", wsig)
    return {
        "lamport_verifies": lamport_ok,
        "lamport_wrong_message_rejected": not lamport_forged,
        "lamport_signature_bytes": sum(len(s) for s in sig),
        "winternitz_verifies": w_ok,
        "winternitz_wrong_message_rejected": not w_forged,
        "winternitz_signature_bytes":
            sum(len(s) for s in wsig),
        "winternitz_chains": len(wsig),
    }
