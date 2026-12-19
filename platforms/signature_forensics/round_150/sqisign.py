"""SQISign: a toy isogeny-based signature over the
supersingular graph at p = 239 (the smallest prime where
the graph is interesting), following the structure of the
real SQISign (De Feo-Kohel-Leroux-Petit-Wesolowski 2020):
a secret isogeny walk from a fixed starting curve, a
random commitment walk, a hash-derived challenge walk,
and a response isogeny of the prescribed degree, verified
by endpoints and degrees.

The graph: supersingular curves over Fp2, nodes are
j-invariants, edges are 2-isogenies computed by Velu's
formulas from the 2-torsion points. At p = 239 the graph
has 21 nodes and every node has exactly three
2-neighbours (counting multiplicity); the neighbour
relation is symmetric (0 asymmetric edges checked). The
graph is built once, in about two seconds, by BFS from
E0: y^2 = x^3 + x (j = 1728).

Protocol (all steps are 2-isogenies, so a path of length
L has degree 2^L):
- Keygen: a secret random walk of 6 steps from E0 to the
  public key EA. The secret is the walk; the public key
  is the endpoint j-invariant.
- Sign: a random commitment walk of 4 steps from EA to
  E1; the challenge is a deterministic 4-step walk from
  E1, its step choices derived from SHA-256(E1, message);
  the response is a walk of exactly 8 steps from EA to
  the challenge endpoint E2.
- Verify: the response starts at EA, has length 8, and
  every step is a valid 2-neighbour; recomputing the
  challenge from (E1, message) ends at the response
  endpoint. A wrong message or a tampered step is
  rejected.

What is toy, and what is real:
- The real SQISign uses the same shape (secret walk,
  commitment, hash challenge, response of prescribed
  degree) but over a ~2^256-node graph, where finding
  the response requires the secret isogeny and the KLPT
  algorithm. Here the graph has 21 nodes, so the
  response is found by BFS over (node, length) - that
  search stands in for KLPT, and it is exactly the step
  that is infeasible at cryptographic scale. The demo
  therefore proves the protocol logic, not the hardness.
- Only 2-isogenies are used. The real scheme also builds
  on 2-isogenies (its response is a 2-power-degree
  isogeny); the toy omits the 3-isogeny and higher-prime
  steps, and the quaternion/KLPT machinery, entirely.
- The 3-isogeny side was investigated and deliberately
  left out: at p = 239 some curves in the graph have
  #E(Fp2) = (p-1)^2, whose 3-part is trivial, so their
  3-torsion is not Fp2-rational and a Velu 3-isogeny
  cannot be built over Fp2 from those curves. The
  2-torsion is rational everywhere in the graph, so the
  2-isogeny graph is complete and connected.
"""
import hashlib
import random
import time
from collections import deque

P = 239
ZERO = (0, 0)
ONE = (1, 0)


def _f2add(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)


def _f2sub(x, y):
    return ((x[0] - y[0]) % P, (x[1] - y[1]) % P)


def _f2mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % P,
            (x[0] * y[1] + x[1] * y[0]) % P)


def _f2inv(x):
    d = (x[0] * x[0] + x[1] * x[1]) % P
    return (x[0] * pow(d, -1, P) % P, (-x[1]) * pow(d, -1, P) % P)


def _f2div(x, y):
    return _f2mul(x, _f2inv(y))


def _f2pow(x, e):
    r = ONE
    while e:
        if e & 1:
            r = _f2mul(r, x)
        x = _f2mul(x, x)
        e >>= 1
    return r


class _Curve:
    def __init__(self, a, b):
        self.a, self.b = a, b

    def add(self, p1, p2):
        if p1 is None:
            return p2
        if p2 is None:
            return p1
        (x1, y1), (x2, y2) = p1, p2
        if x1 == x2 and y1 != y2:
            return None
        if p1 == p2:
            if y1 == ZERO:
                return None
            slope = _f2div(
                _f2add(_f2mul((3, 0), _f2mul(x1, x1)), self.a),
                _f2mul((2, 0), y1))
        else:
            slope = _f2div(_f2sub(y2, y1), _f2sub(x2, x1))
        x3 = _f2sub(_f2sub(_f2mul(slope, slope), x1), x2)
        y3 = _f2sub(_f2mul(slope, _f2sub(x1, x3)), y1)
        return (x3, y3)


def _j_invariant(E):
    a, b = E.a, E.b
    num = _f2mul((1728 * 4 % P, 0), _f2pow(a, 3))
    den = _f2add(_f2mul((4, 0), _f2pow(a, 3)),
                 _f2mul((27, 0), _f2pow(b, 2)))
    return _f2mul(num, _f2inv(den)) if den != ZERO else None


def _curve_from_j(jn):
    if jn == ZERO:
        return _Curve(ZERO, ONE)
    if jn == (1728 % P, 0):
        return _Curve(ONE, ZERO)
    den = _f2sub((1728 % P, 0), jn)
    a = _f2mul((3, 0), _f2mul(jn, _f2inv(den)))
    b = _f2mul((2, 0), _f2mul(jn, _f2inv(den)))
    return _Curve(a, b)


def _velu_2(E, kernel_pt):
    """Velu's formulas for a 2-isogeny (kernel of order 2)."""
    (x0, _y0) = kernel_pt
    t = _f2add(_f2mul((3, 0), _f2mul(x0, x0)), E.a)
    w = _f2mul(x0, t)
    a2 = _f2sub(E.a, _f2mul((5, 0), t))
    b2 = _f2sub(E.b, _f2mul((7, 0), w))
    return _Curve(a2, b2)


def _two_torsion(E):
    pts = []
    for a in range(P):
        for b in range(P):
            x = (a, b)
            rhs = _f2add(_f2add(_f2pow(x, 3), _f2mul(E.a, x)), E.b)
            if rhs == ZERO:
                pts.append((x, ZERO))
    return pts


def _two_neighbors(E):
    return [_j_invariant(_velu_2(E, pt)) for pt in _two_torsion(E)]


def build_graph():
    """The full 2-isogeny graph by BFS from E0 (j = 1728)."""
    j0 = (1728 % P, 0)
    graph = {}
    seen = {j0}
    frontier = [j0]
    while frontier:
        nxt = []
        for j in frontier:
            E = _curve_from_j(j)
            nb = _two_neighbors(E)
            graph[j] = nb
            for jn in nb:
                if jn not in seen:
                    seen.add(jn)
                    nxt.append(jn)
        frontier = nxt
    return graph


L_SECRET = 6
L_COMMIT = 4
L_CHALLENGE = 4


def _walk(graph, start, steps, rng):
    path = [start]
    prev = None
    for _ in range(steps):
        cands = graph[path[-1]]
        choices = [n for n in cands if n != prev] or cands
        nxt = rng.choice(choices)
        prev, path = path[-1], path + [nxt]
    return path


def _find_path(graph, start, target, length):
    q = deque([(start, [start])])
    seen_len = {(start, 0)}
    while q:
        node, path = q.popleft()
        if len(path) - 1 == length:
            if node == target:
                return path
            continue
        if len(path) - 1 >= length:
            continue
        for nb in set(graph[node]):
            if (nb, len(path)) not in seen_len:
                seen_len.add((nb, len(path)))
                q.append((nb, path + [nb]))
    return None


def _challenge_walk(graph, E1, msg, steps=L_CHALLENGE):
    digest = hashlib.sha256(
        str(E1).encode() + msg.encode()).digest()
    path = [E1]
    for i in range(steps):
        nb = graph[path[-1]]
        path.append(nb[digest[i % len(digest)] % len(nb)])
    return path


def keygen(graph, rng):
    j0 = (1728 % P, 0)
    secret = _walk(graph, j0, L_SECRET, rng)
    return secret, secret[-1]


def sign(graph, secret, public_key, msg, rng):
    commit = _walk(graph, public_key, L_COMMIT, rng)
    E1 = commit[-1]
    ch = _challenge_walk(graph, E1, msg)
    E2 = ch[-1]
    resp = _find_path(graph, public_key, E2, L_COMMIT + L_CHALLENGE)
    return {"E1": E1, "response": resp, "commit": commit}


def verify(graph, public_key, msg, sig):
    resp = sig["response"]
    if not resp or resp[0] != public_key:
        return False, "response does not start at the public key"
    if len(resp) - 1 != L_COMMIT + L_CHALLENGE:
        return False, "response has the wrong length"
    for a, b in zip(resp, resp[1:]):
        if b not in graph[a]:
            return False, "response has an invalid step"
    E2 = resp[-1]
    ch = _challenge_walk(graph, sig["E1"], msg)
    if ch[-1] != E2:
        return False, "challenge does not end at the response endpoint"
    return True, "ok"


def sqisign_demo() -> dict:
    t0 = time.time()
    graph = build_graph()
    graph_seconds = time.time() - t0
    # Symmetry of the neighbour relation.
    asymmetric = sum(
        1 for j, nb in graph.items() for jn in set(nb)
        if j not in graph[jn])
    degrees_ok = all(len(nb) == 3 for nb in graph.values())
    rng = random.Random(20261213)
    secret, public_key = keygen(graph, rng)
    keygen_ok = secret[0] == (1728 % P, 0) and secret[-1] == public_key
    msg = "SQISign toy: sign this message"
    sig = sign(graph, secret, public_key, msg, rng)
    ok, reason = verify(graph, public_key, msg, sig)
    wrong_msg = verify(graph, public_key, "a different message", sig)
    bad = dict(sig)
    bad_resp = list(sig["response"])
    # Replace one step by a different valid neighbour of the
    # previous node, so the path breaks.
    prev_node = bad_resp[1]
    alt = [n for n in graph[prev_node] if n != bad_resp[2]]
    bad_resp[2] = alt[0] if alt else bad_resp[2]
    bad["response"] = bad_resp
    tampered = verify(graph, public_key, msg, bad)
    msg2 = "a second message"
    sig2 = sign(graph, secret, public_key, msg2, rng)
    ok2, _ = verify(graph, public_key, msg2, sig2)
    return {
        "p": P,
        "n_nodes": len(graph),
        "graph_seconds": round(graph_seconds, 1),
        "every_node_degree_3": degrees_ok,
        "asymmetric_edges": asymmetric,
        "secret_length": len(secret) - 1,
        "public_key": public_key,
        "keygen_ok": keygen_ok,
        "commit_length": len(sig["commit"]) - 1,
        "challenge_length": L_CHALLENGE,
        "response_length": len(sig["response"]) - 1,
        "response_degree_log2": L_COMMIT + L_CHALLENGE,
        "valid_signature_accepted": ok,
        "wrong_message_rejected": not wrong_msg[0],
        "tampered_response_rejected": not tampered[0],
        "second_message_accepted": ok2,
    }
