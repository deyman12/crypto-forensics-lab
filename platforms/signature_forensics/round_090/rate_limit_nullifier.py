"""Rate-limiting nullifiers: k anonymous actions per epoch.

Extending Semaphore: a member may act up to k times
per epoch, each action revealing nullifier
H(secret, epoch, counter). Counter beyond k is
rejected by the proof; reusing a counter repeats the
nullifier and is rejected by the set. Anonymous rate
limiting for faucets, voting, and API access.
"""
import hashlib


def epoch_nullifier(secret: str, epoch: int,
                    counter: int) -> str:
    return hashlib.sha256(
        f"rln:{secret}:{epoch}:{counter}"
        .encode()).hexdigest()


class RateLimiter:
    def __init__(self, limit_per_epoch: int):
        self.limit = limit_per_epoch
        self.seen = set()

    def act(self, secret: str, epoch: int,
            counter: int) -> bool:
        if counter >= self.limit:
            return False
        nf = epoch_nullifier(secret, epoch, counter)
        if nf in self.seen:
            return False
        self.seen.add(nf)
        return True


def rln_demo() -> dict:
    limiter = RateLimiter(limit_per_epoch=3)
    actions = [limiter.act("alice", 1, c)
               for c in range(3)]
    over_limit = limiter.act("alice", 1, 3)
    reuse = limiter.act("alice", 1, 0)
    next_epoch = limiter.act("alice", 2, 0)
    return {
        "three_actions_ok": all(actions),
        "over_limit_rejected": not over_limit,
        "counter_reuse_rejected": not reuse,
        "next_epoch_resets": next_epoch,
    }
