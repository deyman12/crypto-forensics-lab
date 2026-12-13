"""CSIDH-based signatures at a larger prime (Round 155).

Round 153 ran CSIDH at p = 19399379 = 4*3*5*7*11*13*17*19 - 1
(seven small primes, class number 2581 = 29 * 89, all seven
prime ideals of order 2581). This round goes one step further:

- Prime. p = 911770859 = 4*3*5*7*11*13*17*19*47 - 1 (eight
  small primes, field about 47x larger than Round 153).
  Primality is verified with deterministic Miller-Rabin
  (bases 2, 7, 61), self-contained as in Round 153.
- Class number. The discriminant is D = -p. The class number
  h(D) is counted by enumerating reduced binary quadratic
  forms, as in Round 153, but through the equivalent b-loop:
  for odd b with |b| <= sqrt(|D|/3), every divisor a of
  (b^2 + p)/4 with b <= a <= sqrt((b^2+p)/4) gives a reduced
  form (a, b, (b^2+p)/(4a)), counted twice except when
  |b| = a or a = c (the negative-b twin is then not reduced).
  b must be odd because p = 3 mod 4. The method was
  cross-checked against the Round 153 direct enumeration at
  p = 19399379 (both give 2581). Result: h = 18625.
- Structure. 18625 = 5^3 * 149, so the class group is NOT
  forced cyclic (unlike Round 153's 29 * 89); its exact
  structure (cyclic vs. a product with a 5-part) is not
  determined here. What is verified is generation: every
  prime ideal's order divides h, and the lcm of the eight
  orders is h, so the eight prime ideals generate the whole
  class group.
- Key exchange at the new prime, as a setup check: Alice
  and Bob derive the same shared j-invariant.
- Signatures. A CSI-FiSh-style Fiat-Shamir signature over
  the class-group action (see csidh_signatures_* below):
  keygen picks a secret exponent vector sk and publishes
  the action on the base curve; signing commits to a random
  group element, hashes commitment + message with SHA-256
  to a challenge vector in {-1, 0, 1}^8, and responds with
  z = r + e - sk; verification checks [z]E_pk == [e]C.
  Tamper tests (modified message, modified response, wrong
  public key) are all rejected.

Simplifications, disclosed. The challenge space is only
{-1, 0, 1}^8 (3^8 = 6561 challenges) and the secret /
randomness exponents are small (-2..2), so this is a toy
instance, not a secure parameter set. No rejection
sampling is performed: the response z = r + e - sk ranges
over -5..5, so its distribution depends on the secret
key (real CSI-FiSh uses rejection sampling and larger
bounds to hide it). The challenge hash is plain SHA-256
over "commitment_j|message". The base curve
y^2 = x^3 + x has p + 1 points by the trace-zero argument
(p = 3 mod 4), as in Rounds 152-153; no full point count
is repeated at this size.

The isogeny machinery is a self-contained copy of the
Round 153 helpers at the new prime (patching the Round
152/153 globals would break their demos).
"""
import hashlib
import itertools
import math
import random
import time

P3 = 911770859
ELLS3 = [3, 5, 7, 11, 13, 17, 19, 47]
TWIST_D3 = 2
E0 = (0, 1, 0)


def _add(Pt, Qt, c):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % P3 == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, P3)) % P3
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P3)) % P3
    x3 = (lam * lam - a2 - x1 - x2) % P3
    y3 = (lam * (x1 - x3) - y1) % P3
    return (x3, y3)


def _mul(k, Pt, c):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c)
        Pt = _add(Pt, Pt, c)
        k >>= 1
    return R


def _find_point(c, rng):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(P3)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % P3
        if rhs != 0 and pow(rhs, (P3 - 1) // 2, P3) == 1:
            return (x, pow(rhs, (P3 + 1) // 4, P3))


def _j_invariant(c):
    a2, a4, a6 = c
    inv3 = pow(3, -1, P3)
    ap = (a4 - a2 * a2 * inv3) % P3
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, P3)) % P3
    den = (4 * ap ** 3 + 27 * bp * bp) % P3
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, P3)) % P3


def _solve3(rows):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % P3 != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, P3)
        M[col] = [(v * inv) % P3 for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % P3 != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % P3
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng):
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c)
            if T is None:
                return None
            xs = (xs + T[0]) % P3
            ys = (ys + T[1]) % P3
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng)
        T = phi(R)
        if T is not None:
            imgs.append(T)
        tries += 1
    if len(imgs) < 3:
        return None
    for combo in itertools.combinations(range(len(imgs)), 3):
        rows = []
        for i in combo:
            X, Y = imgs[i]
            rows.append([X * X % P3, X, 1,
                         (Y * Y - X ** 3) % P3])
        sol = _solve3(rows)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % P3 == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % P3:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng):
    for _ in range(20):
        R = _find_point(c, rng)
        Q = _mul((P3 + 1) // ell, R, c)
        if Q is not None and _mul(ell, Q, c) is None:
            return Q
    return None


def _twist(c, d):
    a2, a4, a6 = c
    return ((d * a2) % P3, (d * d * a4) % P3,
            (d ** 3 * a6) % P3)


def _apply_ell(c, ell, direction, rng):
    if direction > 0:
        Q = _torsion_point(c, ell, rng)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng)
    ct = _twist(c, TWIST_D3)
    Q = _torsion_point(ct, ell, rng)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D3, -1, P3))


def _apply_key(c, exps, rng):
    cur = c
    for ell, e in zip(ELLS3, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng)
            if cur is None:
                return None
    return cur


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^32 (bases
    2, 7, 61). No sympy dependency - CI installs only
    rich, so shipped modules must be stdlib-only."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _small_primes(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i, v in enumerate(sieve) if v]


_SMALL_PRIMES = _small_primes(20000)


def _factor(n):
    f = {}
    for pr in _SMALL_PRIMES:
        if pr * pr > n:
            break
        while n % pr == 0:
            f[pr] = f.get(pr, 0) + 1
            n //= pr
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _divisors(f):
    ds = [1]
    for pr, e in f.items():
        cur = []
        v = 1
        for _ in range(e + 1):
            cur += [d * v for d in ds]
            v *= pr
        ds = cur
    return sorted(ds)


def _class_number(p):
    """Count reduced binary quadratic forms of
    discriminant D = -p (p = 3 mod 4), via the b-loop
    described in the module docstring. Cross-checked
    against the Round 153 direct enumeration at
    p = 19399379 (both give 2581)."""
    lim = math.isqrt(p // 3)
    total = 0
    for b in range(1, lim + 1, 2):
        N = (b * b + p) // 4
        for a in _divisors(_factor(N)):
            if a < b:
                continue
            if a * a > N:
                break
            c = N // a
            if b == a or a == c:
                total += 1
            else:
                total += 2
    return total


def _ideal_order(ell, rng, j0, h):
    """Order of the prime ideal above ell in the class
    group, by iterating the CSIDH action on the base
    curve and recording the j-invariant at every proper
    divisor step of h. The order divides h, so it is
    the smallest divisor step whose j-invariant returns
    to j0 (or h itself if no proper divisor returns)."""
    divs = [d for d in _divisors(_factor(h)) if d < h]
    divs_set = set(divs)
    max_step = max(divs)
    hits = set()
    cur = E0
    for step in range(1, max_step + 1):
        cur = _apply_ell(cur, ell, 1, rng)
        if cur is None:
            return None
        if step in divs_set and _j_invariant(cur) == j0:
            hits.add(step)
    if hits:
        return min(hits)
    return h


# ----------------------------------------------------------------
# CSI-FiSh-style signatures over the class-group action.
#
# Secret key: exponent vector sk in [-2, 2]^8.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): sample r in [-2, 2]^8, commitment C = [r]E0,
#   challenge e = H(j(C) || m) in {-1, 0, 1}^8 (SHA-256),
#   response z = r + e - sk (componentwise).
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
#   This is the group-action analogue of Schnorr (the
#   challenge vector is added, not multiplied, because
#   the class group acts additively on exponent vectors).
# Toy simplifications (see module docstring): challenge
# space 3^8, small exponent ranges, no rejection sampling.
# ----------------------------------------------------------------


def _challenge(commitment_j, message):
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    e = [(b % 3) - 1 for b in digest[:8]]
    if all(v == 0 for v in e):
        e[0] = 1
    return e


def _sample_vector(rng, bound=2):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS3]
        if any(x != 0 for x in v):
            return v


def csidh_keygen(rng):
    sk = _sample_vector(rng)
    pk_curve = _apply_key(E0, sk, rng)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve)}


def csidh_sign(keypair, message, rng):
    r = _sample_vector(rng)
    commitment = _apply_key(E0, r, rng)
    if commitment is None:
        return None
    commitment_j = _j_invariant(commitment)
    e = _challenge(commitment_j, message)
    sk = keypair["secret"]
    z = [r[i] + e[i] - sk[i] for i in range(len(ELLS3))]
    return {"commitment_curve": commitment,
            "commitment_j": commitment_j, "challenge": e,
            "response": z}


def csidh_verify(public_curve, message, sig):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0))
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0))
    if rhs is None:
        return False
    return _j_invariant(lhs) == _j_invariant(rhs)


def csidh_signatures_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P3), "prime must be prime"
    assert P3 % 4 == 3, "p must be 3 mod 4"
    assert P3 % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    assert P3 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 47
    t_prime = time.time()
    h = _class_number(P3)
    t_class = time.time()
    factors = _factor(h)
    factor_str = " * ".join(
        f"{q}^{e}" if e > 1 else f"{q}"
        for q, e in sorted(factors.items()))
    if len(factors) == 2 and all(e == 1
                                 for e in factors.values()):
        group_str = (f"cyclic of order {h} = {factor_str}")
    else:
        group_str = (f"order {h} = {factor_str} "
                     "(not forced cyclic; structure "
                     "not determined)")
    base_j = _j_invariant(E0)
    rng = random.Random(155)
    # Key exchange at the new prime (setup check).
    alice = [2, -1, 1, 0, 1, -2, 1, -1]
    bob = [-1, 1, 0, 2, -1, 1, -1, 2]
    EA = _apply_key(E0, alice, rng)
    EB = _apply_key(E0, bob, rng)
    EAB = _apply_key(EB, alice, rng)
    EBA = _apply_key(EA, bob, rng)
    jA = _j_invariant(EA)
    jB = _j_invariant(EB)
    jAB = _j_invariant(EAB)
    jBA = _j_invariant(EBA)
    t_kex = time.time()
    # Orders of the eight prime ideals.
    orders = {}
    for ell in ELLS3:
        orders[ell] = _ideal_order(ell, rng, base_j, h)
    from math import gcd
    lcm = 1
    for o in orders.values():
        lcm = lcm * o // gcd(lcm, o)
    t_orders = time.time()
    # CSI-FiSh-style signatures.
    message = "csidh-signatures round 155"
    keypair = csidh_keygen(rng)
    sig = csidh_sign(keypair, message, rng)
    sign_ok = sig is not None
    verify_ok = (csidh_verify(keypair["public_curve"],
                              message, sig)
                 if sign_ok else False)
    # Tamper tests: modified message, modified response,
    # wrong public key - all must be rejected.
    tamper_message = csidh_verify(
        keypair["public_curve"], message + " (forged)", sig)
    tampered = dict(sig)
    tampered["response"] = list(sig["response"])
    tampered["response"][0] += 1
    tamper_response = csidh_verify(
        keypair["public_curve"], message, tampered)
    other = csidh_keygen(rng)
    tamper_pubkey = csidh_verify(
        other["public_curve"], message, sig)
    tamper_rejected = (not tamper_message
                       and not tamper_response
                       and not tamper_pubkey)
    t_sig = time.time()
    return {
        "prime": P3,
        "primes": list(ELLS3),
        "base_curve": "y^2 = x^3 + x",
        "base_point_count": P3 + 1,
        "base_j": base_j,
        "class_number": h,
        "class_group": group_str,
        "class_number_factors": {str(k): v
                                 for k, v in factors.items()},
        "ideal_orders": orders,
        "ideal_orders_lcm": lcm,
        "ideals_generate": lcm == h,
        "alice_exponents": alice,
        "bob_exponents": bob,
        "alice_public_j": jA,
        "bob_public_j": jB,
        "shared_j_alice": jAB,
        "shared_j_bob": jBA,
        "shared_match": jAB == jBA,
        "signature_scheme": (
            "CSI-FiSh-style Fiat-Shamir over the CSIDH "
            "class-group action (SHA-256 challenge in "
            "{-1,0,1}^8, response z = r + e - sk, verify "
            "[z]E_pk == [e]C; toy parameters, no "
            "rejection sampling)"),
        "signature_message": message,
        "signer_secret": keypair["secret"],
        "signer_public_j": keypair["public_j"],
        "commitment_j": sig["commitment_j"],
        "challenge": sig["challenge"],
        "response": sig["response"],
        "sign_ok": sign_ok,
        "verify_ok": verify_ok,
        "tamper_message_rejected": not tamper_message,
        "tamper_response_rejected": not tamper_response,
        "tamper_pubkey_rejected": not tamper_pubkey,
        "tamper_rejected": tamper_rejected,
        "prime_seconds": round(t_prime - t0, 1),
        "class_number_seconds": round(t_class - t_prime, 1),
        "key_exchange_seconds": round(t_kex - t_class, 1),
        "ideal_orders_seconds": round(t_orders - t_kex, 1),
        "signatures_seconds": round(t_sig - t_orders, 1),
        "total_seconds": round(time.time() - t0, 1),
    }
