"""Synthetic ECDSA signature corpus with ground-truth labels."""
import hashlib
import secrets

from labcore.crypto import N, ecdsa_sign
from labcore.populations import key_from_label


def _z(label: str) -> int:
    return int.from_bytes(hashlib.sha256(label.encode()).digest(), "big") % N


def make_case(kind: str, index: int) -> dict:
    priv = key_from_label(f"f1-{kind}-{index}")
    sigs = []
    if kind == "reuse":
        k = 900_000 + index
        sigs = [ecdsa_sign(priv, _z(f"reuse-{index}-a"), k),
                ecdsa_sign(priv, _z(f"reuse-{index}-b"), k)]
        sigs = [(r, s, z) for (r, s), z in
                zip(sigs, (_z(f"reuse-{index}-a"), _z(f"reuse-{index}-b")))]
    elif kind == "high-s":
        for j in range(3):
            z = _z(f"highs-{index}-{j}")
            r, s = ecdsa_sign(priv, z, secrets.randbelow(N - 1) + 1)
            sigs.append((r, max(s, N - s), z))
    elif kind == "small-nonce":
        for j in range(5):
            z = _z(f"small-{index}-{j}")
            r, s = ecdsa_sign(priv, z, secrets.randbelow(2 ** 160 - 1) + 1)
            sigs.append((r, s, z))
    elif kind == "leaked-msb":
        from platforms.signature_forensics.round_013.leak import make_leaked_signatures
        sigs, known = make_leaked_signatures(priv, 5, 160,
                                             label=f"leaked-{index}")
        return {"kind": kind, "priv": priv, "sigs": sigs,
                "known": known}
    elif kind == "polynonce":
        a, b = 0xA11CE + index, 0xB0B + index
        for j in range(5):
            z = _z(f"poly-{index}-{j}")
            r, s = ecdsa_sign(priv, z, a + j * b)
            sigs.append((r, s, z))
    elif kind == "clean":
        for j in range(3):
            z = _z(f"clean-{index}-{j}")
            r, s = ecdsa_sign(priv, z, secrets.randbelow(N - 1) + 1)
            if s > N // 2:
                s = N - s
            sigs.append((r, s, z))
    else:
        raise ValueError(kind)
    return {"kind": kind, "priv": priv, "sigs": sigs}


def build_corpus(per_kind: int = 4) -> list:
    corpus = []
    for kind in ("reuse", "high-s", "small-nonce", "leaked-msb",
                 "polynonce", "clean"):
        for i in range(per_kind):
            corpus.append(make_case(kind, i))
    return corpus
