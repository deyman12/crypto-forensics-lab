"""Biased-nonce Schnorr: the HNP attack crosses schemes.

A BIP340 signature is s = k + e*d' (mod n), where d' is
the even-Y-normalized secret. If the effective nonces k
are small - say under 2^128, half their bits zero - each
signature leaks half the key's worth of information and
the Hidden Number Problem machinery built for ECDSA
applies unchanged: k = (-e)*d' + s is the same linear
form k = t*d + u with t = -e, u = s. Four signatures
recover the key through the lab's fast LLL.

One BIP340 subtlety: the effective nonce is k or n-k
depending on R's parity, so a signer who merely draws
small k values produces half small, half huge effective
nonces. The signer modeled here re-rolls until R has
even Y (nonce grinding), keeping every effective nonce
small - the variant where the bias survives into the
signature. Against the naive variant the attacker
filters subsets; the lattice is the same.
"""
import hashlib

from labcore.crypto import N, point_mul

from platforms.signature_forensics.round_033.bip340 import _bytes, _challenge, pubkey_of, sign_with_nonce, \
    verify
from platforms.signature_forensics.round_014.fastlattice import lll_fast

BOUND = 2 ** 128


def sign_small_nonce(seckey: int, msg: bytes, k_start: int):
    """Sign with an effective nonce under BOUND, grinding
    k upward until R has even Y. Returns (sig, k_used)."""
    k = k_start
    while point_mul(k)[1] % 2 == 1:
        k += 1
    return sign_with_nonce(seckey, msg, k), k


def _build_lattice(pairs, bound):
    m = len(pairs)
    dim = m + 2
    basis = []
    for i in range(m):
        row = [0] * dim
        row[i] = N * N
        basis.append(row)
    basis.append([N * t for t, _u in pairs] + [bound, 0])
    basis.append([N * u for _t, u in pairs] + [0, bound * N])
    return basis


def recover_biased_schnorr(pubkey: bytes, sigs_msgs,
                           bound: int = BOUND):
    """sigs_msgs: [(sig, msg), ...]. Returns d' (the
    even-Y secret) or None."""
    p_x = int.from_bytes(pubkey, "big")
    pairs = []
    for sig, msg in sigs_msgs:
        r = int.from_bytes(sig[:32], "big")
        s = int.from_bytes(sig[32:], "big")
        e = _challenge(r, p_x, msg)
        pairs.append(((-e) % N, s))
    m = len(pairs)
    reduced = lll_fast(_build_lattice(pairs, bound))
    for row in reduced:
        if any(row[j] % N != 0 for j in range(m)):
            continue
        ks = [row[j] // N for j in range(m)]
        if any(abs(k) >= bound for k in ks):
            continue
        t0, u0 = pairs[0]
        d = ((ks[0] - u0) * pow(t0, -1, N)) % N
        if all((t * d + u) % N == k % N and (t * d + u) % N < bound
               for (t, u), k in zip(pairs, ks)):
            if pubkey_of(d) == pubkey:
                return d
    return None


def schnorr_bias_demo() -> dict:
    seckey = int.from_bytes(
        hashlib.sha256(b"lab schnorr bias key").digest(),
        "big") % (N - 1) + 1
    pubkey = pubkey_of(seckey)
    sigs_msgs = []
    for i in range(4):
        msg = f"biased {i}".encode()
        k_start = int.from_bytes(hashlib.sha256(
            b"small nonce" + i.to_bytes(4, "big")).digest()[:16],
            "big") + 1
        sig, _k = sign_small_nonce(seckey, msg, k_start)
        assert verify(pubkey, msg, sig)
        sigs_msgs.append((sig, msg))
    d = recover_biased_schnorr(pubkey, sigs_msgs)
    return {
        "pubkey": pubkey.hex(),
        "signatures": len(sigs_msgs),
        "nonce_bound_bits": 128,
        "recovered": d is not None
        and pubkey_of(d) == pubkey,
    }
