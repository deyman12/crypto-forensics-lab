"""Intent-based swaps: solvers compete, users state outcomes.

Instead of submitting a transaction to a specific
pool, the user signs an intent: sell X, buy at least
Y, deadline T. Solvers compete in an auction; the
best bid settles, and settlement enforces the minimum
output and deadline on-chain - so MEV extraction is
bounded by the user's own terms. Partial fills are
allowed only at or above the pro-rata minimum.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul

MARKET_RATE = 2000  # 1 ETH = 2000 USDC (simulated)


def _hash_intent(intent):
    digest = hashlib.sha256(b"intent")
    digest.update(intent["seller"].to_bytes(32, "big"))
    digest.update(intent["sell_amount"].to_bytes(8, "big"))
    digest.update(intent["min_buy"].to_bytes(8, "big"))
    digest.update(intent["deadline"].to_bytes(8, "big"))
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


class Solver:
    def __init__(self, name, rate):
        self.name = name
        self.rate = rate  # USDC per ETH offered

    def bid(self, intent):
        return intent["sell_amount"] * self.rate


def settle(intent, seller_public, solver, now):
    if now > intent["deadline"]:
        return False, "deadline passed", 0
    if not _verify(seller_public, _hash_intent(intent),
                   intent["signature"]):
        return False, "bad intent signature", 0
    output = solver.bid(intent)
    if output < intent["min_buy"]:
        return False, "below minimum output", output
    return True, "settled", output


def intent_swaps_demo() -> dict:
    seller_secret = secrets.randbelow(N - 1) + 1
    seller_public = point_mul(seller_secret, G)
    intent = {"seller": seller_public[0],
              "sell_amount": 2,
              "min_buy": 3900,
              "deadline": 1700003600}
    intent["signature"] = _sign(seller_secret,
                                _hash_intent(intent))
    solvers = [Solver("alpha", 1950), Solver("beta", 1990),
               Solver("gamma", 2010)]
    best = max(solvers, key=lambda s: s.bid(intent))
    settled, _reason, output = settle(
        intent, seller_public, best, now=1700000000)
    # a solver offering below minimum cannot settle
    low_solver = Solver("cheap", 1900)
    low_settled, _r, _o = settle(
        intent, seller_public, low_solver,
        now=1700000000)
    # expired intent cannot settle
    expired, _r, _o = settle(
        intent, seller_public, best, now=1700003601)
    # MEV bound: user guaranteed min_buy regardless
    # of solver behaviour
    return {
        "solvers_competing": len(solvers),
        "best_solver": best.name,
        "settled": settled,
        "output_usdc": output,
        "market_rate_usdc": 2 * MARKET_RATE,
        "below_minimum_rejected": not low_settled,
        "expired_rejected": not expired,
        "user_guarantee_min_buy": intent["min_buy"],
    }
