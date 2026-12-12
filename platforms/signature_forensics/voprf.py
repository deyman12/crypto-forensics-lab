"""Verifiable OPRF (RFC 9497 style) with DLEQ proof.

The client blinds its input, the server evaluates with
its secret key and proves - via a Chaum-Pedersen
discrete-log equality proof - that the same key behind
its public key was used. The client unblinds and
hashes. A server that evaluates under a different key
per client (tagging attacks) is caught by the proof.
Curve is secp256k1 here; RFC 9497 suites use Ristretto
or P-256.
"""
import hashlib
import secrets

from labcore.crypto import G, N, P, point_add, point_mul


def hash_to_point(data: bytes):
    counter = 0
    while True:
        digest = hashlib.sha256(
            b"voprf/H1" + data +
            counter.to_bytes(4, "big")).digest()
        x = int.from_bytes(digest, "big") % P
        y2 = (pow(x, 3, P) + 7) % P
        y = pow(y2, (P + 1) // 4, P)
        if y * y % P == y2:
            return (x, y if y % 2 == 0 else P - y)
        counter += 1


def _challenge(*points) -> int:
    digest = hashlib.sha256()
    for point in points:
        digest.update(point[0].to_bytes(32, "big"))
        digest.update(point[1].to_bytes(32, "big"))
    return int.from_bytes(digest.digest(), "big") % N


def dleq_prove(secret, base1, base2):
    """Prove log_{base1}(secret*base1) ==
    log_{base2}(secret*base2)."""
    nonce = secrets.randbelow(N - 1) + 1
    commitment1 = point_mul(nonce, base1)
    commitment2 = point_mul(nonce, base2)
    challenge = _challenge(base1, point_mul(secret, base1),
                           base2, point_mul(secret, base2),
                           commitment1, commitment2)
    response = (nonce - challenge * secret) % N
    return challenge, response


def dleq_verify(public1, base1, public2, base2, proof):
    challenge, response = proof
    commitment1 = point_add(
        point_mul(response, base1),
        point_mul(challenge, public1))
    commitment2 = point_add(
        point_mul(response, base2),
        point_mul(challenge, public2))
    expected = _challenge(base1, public1, base2, public2,
                          commitment1, commitment2)
    return expected == challenge


class Server:
    def __init__(self):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)

    def evaluate(self, blinded):
        evaluated = point_mul(self.secret, blinded)
        proof = dleq_prove(self.secret, G, blinded)
        return evaluated, proof


def client_evaluate(server_public, blinded, evaluated,
                    proof, blind, data: bytes):
    if not dleq_verify(server_public, G, evaluated,
                       blinded, proof):
        return None
    unblinded = point_mul(pow(blind, N - 2, N), evaluated)
    return hashlib.sha256(
        b"voprf/output" + data +
        unblinded[0].to_bytes(32, "big")).digest()


def voprf_demo() -> dict:
    server = Server()
    data = b"password123"
    blind = secrets.randbelow(N - 1) + 1
    blinded = point_mul(blind, hash_to_point(data))
    evaluated, proof = server.evaluate(blinded)
    output = client_evaluate(server.public, blinded,
                             evaluated, proof, blind, data)
    # deterministic: same input, fresh blind, same output
    blind2 = secrets.randbelow(N - 1) + 1
    blinded2 = point_mul(blind2, hash_to_point(data))
    evaluated2, proof2 = server.evaluate(blinded2)
    output2 = client_evaluate(server.public, blinded2,
                              evaluated2, proof2, blind2,
                              data)
    # cheating server evaluates under a different key
    rogue = Server()
    rogue_evaluated, rogue_proof = rogue.evaluate(blinded)
    rogue_output = client_evaluate(
        server.public, blinded, rogue_evaluated,
        rogue_proof, blind, data)
    return {
        "output_bytes": len(output),
        "deterministic_output": output == output2,
        "rogue_server_rejected": rogue_output is None,
    }
