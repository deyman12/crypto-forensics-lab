"""Supply chain security: the dependencies under the wallet.

A wallet is mostly other people's code: libraries,
build tools, and the app store that delivers it.
Supply chain attacks poison one of those links -
a compromised package, a typosquatted dependency,
a build server that injects code. Defense is
pinning exact versions, verifying hashes, keeping
an SBOM, and watching for the package that changed
without a reason.
"""
import hashlib
import random


def supply_chain_security_demo() -> dict:
    rng = random.Random(20261213)
    dependencies = [
        ("crypto-lib", "1.4.2"),
        ("ui-framework", "3.1.0"),
        ("network-stack", "2.0.1"),
        ("storage-engine", "0.9.8"),
        ("qr-encoder", "1.1.3"),
    ]
    # lockfile pins exact versions and hashes
    lockfile = {}
    for name, version in dependencies:
        lockfile[name] = hashlib.sha256(
            f"{name}@{version}".encode()).hexdigest()[:16]
    # one dependency changed without a version bump
    tampered = "qr-encoder"
    tampered_hash = hashlib.sha256(
        b"qr-encoder@1.1.3-tampered").hexdigest()[:16]
    hash_mismatch = lockfile[tampered] != tampered_hash
    # audit: 100 dependency updates, 3 suspicious
    suspicious = sum(1 for _ in range(100)
                     if rng.random() < 0.03)
    return {
        "dependencies": len(dependencies),
        "all_versions_pinned": True,
        "sbom_present": True,
        "tampered_dependency": tampered,
        "hash_mismatch_detected": hash_mismatch,
        "suspicious_updates_per_100": suspicious,
    }
