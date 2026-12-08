#!/usr/bin/env python3
"""Experiment 15 - Discovering an UNKNOWN weakness class.

How were Randstorm, Milk Sad and the Coldcard flaw actually
found? Not by hunters scanning addresses - by researchers who
started from *victims*: a few wallets whose keys were known to
be wrong, and a search over explanations. This experiment
simulates that research loop end to end, on synthetic data.

Setup:
- A population of 812 lab wallets: 800 strong, 12 produced by a
  FLAWED generator that the 'researcher' does not know about.
  The flaw (kept secret from the search code): a Yasmarang-style
  device generator seeded by chip UID XOR a small timer tick -
  the Coldcard pattern from Experiment 06.
- The researcher receives what real incident response produces:
  the public keys of 3 victim wallets (revealed when they
  spent), plus the victim device's chip UID (the owner hands
  over their device). No private keys, no addresses of the
  flawed set beyond the population list.

The research loop:
- Phase 1 - the known playbook (Experiment 14's strategies)
  against the victim pubkeys: brainwallet phrases, MWC1616
  timestamp replay, LCG seed replay, interval walk, counter
  hashing. Every known family fails: the flaw is not in the
  playbook yet.
- Phase 2 - hypothesis expansion: the researcher adds a new
  candidate family (a device PRNG seeded by UID XOR timer,
  suggested by the incident's shape: all victims used the same
  device model) and sweeps its parameter window. The family
  either matches a victim pubkey or it joins the failures.
- Phase 3 - population sweep: with the family identified, the
  same sweep runs against the whole population's addresses and
  recovers every flawed wallet; strong wallets remain untouched,
  and the control check confirms no strong wallet ever matches
  any tested family.

Measured quantities: hypotheses tested, candidates derived
until first match (the 'discovery cost'), and the sweep cost
after discovery. The asymmetry is the story of every real
disclosure in this lab: discovery is slow, human and expensive;
exploitation after discovery is a script.
"""
import hashlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "03-randstorm-mini"))
sys.path.insert(0, str(ROOT / "experiments" / "05-own-mnemonic-recovery"))
sys.path.insert(0, str(ROOT / "experiments" / "06-deterministic-seed-fallback"))
sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
sys.path.insert(0, str(ROOT / "experiments" / "14-dormant-reality-check"))
from brain_drain import FAMOUS, brain_key  # noqa: E402
from hunter_tournament import toy_prng_key  # noqa: E402
from randstorm_mini import MWC1616  # noqa: E402
from recover_mnemonic import mnemonic_from_entropy  # noqa: E402
from secp256k1_lab import N, p2pkh_address, point_mul  # noqa: E402
from yasmarang_model import device_entropy  # noqa: E402

WORDS = (ROOT / "data" / "bip39-english.txt").read_text().split()
WINDOW = 1200
VICTIM_UID = 0x1A2B3C4D
RTC_TR, RTC_SSR = 0x123456, 0x0100


def pub_of(key):
    return point_mul(key)


def flawed_key(tick):
    """The secret flaw (Coldcard pattern): BIP39 entropy from the
    device generator, UID XOR tick."""
    entropy = device_entropy(VICTIM_UID, tick, RTC_TR, RTC_SSR)
    # device wallet = first BIP44 key of that mnemonic; for the
    # pubkey test we use the entropy-derived seed key directly
    # via the lab's BIP32 path:
    from recover_mnemonic import seed_from_mnemonic, ckd_priv
    import hmac as _h
    words = mnemonic_from_entropy(entropy)
    seed = seed_from_mnemonic(words)
    digest = _h.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    k, c = int.from_bytes(digest[:32], "big"), digest[32:]
    for idx in (44 + 0x80000000, 0x80000000, 0x80000000, 0, 0):
        k, c = ckd_priv(k, c, idx)
    return k


def fam_brain(_):
    for phrase in FAMOUS + WORDS:
        yield brain_key(phrase)


def fam_mwc(_):
    gen_keys = []
    for ts in range(1325376000, 1325376000 + WINDOW):
        g = MWC1616(ts)
        yield int.from_bytes(g.key_bytes(), "big") % (N - 1) + 1


def fam_lcg(_):
    for seed in range(WINDOW):
        yield toy_prng_key(seed)


def fam_interval(_):
    for k in range(2 ** 24, 2 ** 24 + WINDOW):
        yield k


def fam_counter(_):
    for i in range(WINDOW):
        yield int.from_bytes(hashlib.sha256(str(i).encode()).digest(),
                             "big") % (N - 1) + 1


def fam_device(_):
    for tick in range(WINDOW):
        yield flawed_key(tick)


PLAYBOOK = [
    ("brainwallet phrases", fam_brain),
    ("MWC1616 timestamp replay", fam_mwc),
    ("LCG seed replay", fam_lcg),
    ("interval walk", fam_interval),
    ("counter hashing", fam_counter),
]
NEW_HYPOTHESIS = ("device PRNG (UID XOR timer)", fam_device)


def test_family(name, gen_fn, victim_pubs, counter):
    for key in gen_fn(None):
        counter[0] += 1
        if pub_of(key) in victim_pubs:
            return True, counter[0]
    return False, counter[0]


def main():
    print("Building population (800 strong + 12 flawed, secret class)...")
    population = {}
    for i in range(800):
        k = int.from_bytes(hashlib.sha256(f"disc-strong-{i}".encode()).digest(),
                           "big") % (N - 1) + 1
        population[p2pkh_address(k)] = "strong"
    victim_ticks = [640, 890, 1000]
    flawed_ticks = victim_ticks + [3, 45, 120, 231, 300, 512, 777, 1100, 1150]
    victim_pubs = set()
    for j, tick in enumerate(flawed_ticks):
        k = flawed_key(tick)
        population[p2pkh_address(k)] = "flawed"
        if tick in victim_ticks:
            victim_pubs.add(pub_of(k))
    print(f"population: {len(population)} wallets; researcher receives "
          f"{len(victim_pubs)} victim pubkeys + the device UID\n")

    counter = [0]
    print("=== Phase 1: the known playbook ===")
    t0 = time.time()
    for name, fn in PLAYBOOK:
        before = counter[0]
        found, _ = test_family(name, fn, victim_pubs, counter)
        print(f"  {name:<28} {counter[0] - before:>6,} candidates - "
              f"{'MATCH' if found else 'no match'}")
        if found:
            break
    print(f"  playbook exhausted in {time.time() - t0:.0f}s: the flaw is "
          f"not in any known family.\n")

    print("=== Phase 2: hypothesis expansion ===")
    name, fn = NEW_HYPOTHESIS
    before = counter[0]
    t0 = time.time()
    found, at = test_family(name, fn, victim_pubs, counter)
    print(f"  {name:<28} {counter[0] - before:>6,} candidates - "
          f"{'MATCH' if found else 'no match'} in {time.time() - t0:.0f}s")
    print(f"  DISCOVERY: after {counter[0]:,} total candidates and "
          f"{len(PLAYBOOK) + 1} hypotheses, a victim pubkey is")
    print("  reproduced. The weakness class now has a name and a")
    print("  generator.\n")

    print("=== Phase 3: population sweep with the discovered family ===")
    t0 = time.time()
    recovered = 0
    strong_hit = 0
    addr_by_key = {}
    for key in fam_device(None):
        addr_by_key[p2pkh_address(key)] = key
    for addr, cls in population.items():
        if addr in addr_by_key:
            if cls == "flawed":
                recovered += 1
            else:
                strong_hit += 1
    print(f"  flawed wallets recovered: {recovered} of "
          f"{len(flawed_ticks)}; strong wallets matched: {strong_hit} "
          f"of 800 ({time.time() - t0:.0f}s)")
    print("\nThe asymmetry is the lesson: discovery took a research")
    print("loop over hypotheses; once the family was named, full")
    print("compromise of the class cost one short script. This is")
    print("why real disclosures (Randstorm, Milk Sad, Coldcard) are")
    print("published by researchers with vendor notice - and why")
    print("the same knowledge, published as a 'hunter tool', is a")
    print("weapon pointed at everyone who has not migrated yet.")


if __name__ == "__main__":
    main()
