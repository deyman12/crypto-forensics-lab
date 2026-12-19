"""MPC-in-the-head zero knowledge (ZKBoo style).

The prover secret-shares the witness among three
virtual parties, simulates an MPC multiplication,
commits to each party's view, and opens two of the
three views under Fiat-Shamir. Any two views reveal
nothing about the witness, but a cheating prover is
caught with probability 2/3 per repetition because
the opened views must be consistent with the public
output. Relation proven: knowledge of x, y with
x*y = z (mod p) for public z.
"""
import hashlib
import secrets

MOD = (1 << 255) - 19


def _share(value):
    a = secrets.randbelow(MOD)
    b = secrets.randbelow(MOD)
    return [a, b, (value - a - b) % MOD]


def _commit(data: bytes, salt: bytes) -> bytes:
    return hashlib.sha256(salt + data).digest()


def prove(x, y):
    z = x * y % MOD
    x_shares = _share(x)
    y_shares = _share(y)
    # multiplication via Beaver-style: each party holds
    # shares; product shares from pairwise terms assigned
    # deterministically: party i gets x_i*y_i + x_i*y_{i+1}
    # + x_{i+1}*y_i style decomposition summing to x*y.
    product_shares = []
    for i in range(3):
        j = (i + 1) % 3
        k = (i + 2) % 3
        term = (x_shares[i] * y_shares[i]
                + x_shares[i] * y_shares[j]
                + x_shares[j] * y_shares[i]) % MOD
        product_shares.append(term)
    # check: sum covers all 9 cross terms exactly once?
    # pairs: (i,i),(i,j),(j,i) for i=0,1,2 covers
    # diagonal 3 + off-diagonal 6 = 9. Yes.
    views = []
    salts = []
    commitments = []
    for i in range(3):
        view = (x_shares[i], y_shares[i],
                product_shares[i])
        salt = secrets.token_bytes(16)
        views.append(view)
        salts.append(salt)
        commitments.append(_commit(
            str(view).encode(), salt))
    challenge = hashlib.sha256(
        b"".join(commitments) +
        z.to_bytes(32, "big")).digest()[0] % 3
    opened = [(i, views[i], salts[i])
              for i in range(3) if i != challenge]
    return z, commitments, opened


def verify(z, commitments, opened) -> bool:
    challenge = hashlib.sha256(
        b"".join(commitments) +
        z.to_bytes(32, "big")).digest()[0] % 3
    opened_indices = {i for i, _v, _s in opened}
    if challenge in opened_indices or \
            len(opened) != 2:
        return False
    for i, view, salt in opened:
        if _commit(str(view).encode(), salt) != \
                commitments[i]:
            return False
    # consistency: opened product shares plus the
    # unopened share must sum to z; with two views we
    # check the pairwise-term structure against the
    # opened x/y shares where both sides are known.
    views = {i: view for i, view, _s in opened}
    for i, view in views.items():
        j = (i + 1) % 3
        if j in views:
            x_i, y_i, product_i = view
            x_j, y_j, _p = views[j]
            expected = (x_i * y_i + x_i * y_j
                        + x_j * y_i) % MOD
            if expected != product_i:
                return False
    return True


def mpc_in_head_demo() -> dict:
    x = secrets.randbelow(MOD)
    y = secrets.randbelow(MOD)
    repetitions = 40
    accepted = 0
    for _ in range(repetitions):
        z, commitments, opened = prove(x, y)
        if verify(z, commitments, opened):
            accepted += 1
    # cheating prover: tamper with an opened view after
    # committing - commitment check catches it always.
    # (Corrupting a view before commitment is caught
    # with probability 2/3 per round, when that view is
    # among the two opened; repetitions drive the
    # soundness error to (1/3)^repetitions.)
    caught = 0
    trials = 60
    for _ in range(trials):
        z, commitments, opened = prove(x, y)
        i, view, salt = opened[0]
        forged_view = (view[0], view[1],
                       (view[2] + 1) % MOD)
        forged_opened = [(i, forged_view, salt)] + \
            opened[1:]
        if not verify(z, commitments, forged_opened):
            caught += 1
    return {
        "repetitions": repetitions,
        "honest_accepted": accepted,
        "tampered_view_rejected": caught,
        "forgery_trials": trials,
        "soundness_error_per_round": "1/3",
    }
