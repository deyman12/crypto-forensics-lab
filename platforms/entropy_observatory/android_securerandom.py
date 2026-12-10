"""Android SecureRandom (2013): nonce collisions from a
PRNG that was never seeded.

In August 2013, Bitcoin wallets on Android lost funds
because the platform SecureRandom - backed by OpenSSL's
PRNG - was not seeded with proper entropy unless the
app did it explicitly. Processes started from near-
identical PRNG state, so ECDSA signing nonces repeated
across transactions. Two signatures with the same nonce
under one key surrender the key by plain algebra (the
lab's experiment 02), and that is exactly what happened
on-chain.

This module models the mechanism, not the byte-exact
OpenSSL state machine: a process-lifetime PRNG whose
stream restarts deterministically from a low-entropy
seed (pid/time-class inputs). A wallet app that signs
once per process lifetime emits the same first nonce
every time. The demo signs two different messages in
two "process lifetimes", observes identical r values,
and recovers the key. A control with proper seeding
shows distinct nonces and no recovery.

The archaeology point: Randstorm (browser), Milk Sad
(libbitcoin), Profanity (vanity generator), Coldcard
(hardware), and Android SecureRandom (mobile OS) are
one failure wearing five costumes - the entropy source
silently was not one.
"""
import hashlib

from labcore.crypto import N, point_mul


class UnseededPRNG:
    """Deterministic stream from a low-entropy seed: the
    same seed restarts the same stream, every process."""

    def __init__(self, seed: int):
        self._state = seed.to_bytes(8, "big")
        self._counter = 0

    def next_bytes(self, n: int) -> bytes:
        out = b""
        while len(out) < n:
            out += hashlib.sha256(
                self._state
                + self._counter.to_bytes(4, "big")).digest()
            self._counter += 1
        return out[:n]

    def next_nonce(self) -> int:
        return int.from_bytes(self.next_bytes(32), "big") % N


def _sign(key: int, z: int, k: int):
    r = point_mul(k)[0] % N
    s = (pow(k, -1, N) * (z + r * key)) % N
    return r, s


def recover_from_reuse(z1, r, s1, z2, s2) -> int:
    k = ((z1 - z2) * pow(s1 - s2, -1, N)) % N
    return ((s1 * k - z1) * pow(r, -1, N)) % N


def android_demo() -> dict:
    key = int.from_bytes(hashlib.sha256(
        b"android-2013-victim").digest(), "big") % N
    z1 = int.from_bytes(hashlib.sha256(b"tx one").digest(),
                        "big") % N
    z2 = int.from_bytes(hashlib.sha256(b"tx two").digest(),
                        "big") % N
    # two process lifetimes, same unseeded state: the app
    # signs once per launch and always draws nonce #1
    process_seed = 1234  # pid/time-class entropy
    k1 = UnseededPRNG(process_seed).next_nonce()
    k2 = UnseededPRNG(process_seed).next_nonce()
    r1, s1 = _sign(key, z1, k1)
    r2, s2 = _sign(key, z2, k2)
    recovered = recover_from_reuse(z1, r1, s1, z2, s2)
    # control: properly seeded processes diverge
    kc1 = UnseededPRNG(2 ** 63 + 1).next_nonce()
    kc2 = UnseededPRNG(2 ** 63 + 2).next_nonce()
    # seed-space replay: an observer who sees one nonce
    # stream output can brute the low-entropy seed window
    target_stream = UnseededPRNG(process_seed).next_bytes(16)
    replay_tries = None
    for candidate in range(100_000):
        if UnseededPRNG(candidate).next_bytes(16) \
                == target_stream:
            replay_tries = candidate + 1
            break
    return {
        "same_nonce_across_processes": k1 == k2,
        "same_r": r1 == r2,
        "key_recovered": recovered == key,
        "control_nonces_differ": kc1 != kc2,
        "seed_replay_tries": replay_tries,
    }
