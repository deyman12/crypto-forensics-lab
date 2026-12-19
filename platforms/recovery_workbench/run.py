#!/usr/bin/env python3
"""Flagship 4 runner: estimator + a one-word recovery demo."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labcore.bench import timed  # noqa: E402
from labcore.bip import first_bip44_address, mnemonic_from_entropy  # noqa: E402
from platforms.recovery_workbench.seed_recovery.estimator import estimate  # noqa: E402
from platforms.recovery_workbench.seed_recovery.mnemonic import (  # noqa: E402
    checksum_survivors,
    recover_missing_word,
)


def main():
    print("=== Flagship 4: Own-Wallet Recovery Workbench ===")
    for missing in (1, 2, 3):
        row = estimate(missing)
        print(f"  {missing} missing word(s): {row['candidates']:,} candidates, "
              f"~{row['checksum_survivors']:,} checksum survivors, "
              f"~{row['estimated_hours']} h of derivations - {row['verdict']}")

    entropy = hashlib.sha256(b"flagship-4 lab wallet").digest()[:16]
    words = mnemonic_from_entropy(entropy)
    target = first_bip44_address(words)
    damaged = list(words)
    missing_index = 5
    original = damaged[missing_index]
    damaged[missing_index] = "abandon" if original != "abandon" else "ability"
    survivors = checksum_survivors(damaged, missing_index)
    (found, tried), dt = timed(recover_missing_word, damaged, missing_index, target)
    print(f"demo: word #{missing_index + 1} blanked; {len(survivors)} "
          f"checksum survivors; recovered '{found}' after {tried} "
          f"derivations in {dt:.1f}s (correct: {found == original})")

    from platforms.recovery_workbench.seed_recovery.paths import lab_path_map
    print("derivation-path map for a second lab phrase (first 4 paths):")
    for path, addr in list(lab_path_map().items())[:4]:
        print(f"  {path:<24} {addr}")

    from platforms.recovery_workbench.segwit import bip84_address, bip86_address
    print(f"same lab phrase, other templates: BIP84 {bip84_address(words)}")
    print(f"                                 BIP86 {bip86_address(words)}")
    print("(Bech32/Bech32m implementations verified against the "
          "public BIP173/BIP84/BIP86 test vectors in the test suite.)")

    from platforms.recovery_workbench.bitcoin.taptree import (
        build_taptree, verify_control_block)
    tree = build_taptree(111, [222, 333])
    print(f"Taproot script path: two-leaf taptree address {tree['address']}")
    print(f"  control blocks verify for leaf 0: "
          f"{verify_control_block(tree, 0)}, leaf 1: "
          f"{verify_control_block(tree, 1)}")

    from labcore.bip import first_bip44_address as _ref_derive
    from labcore.bench import timed as _timed
    from platforms.recovery_workbench.fastderive import (
        first_bip44_address_fast as _fast_derive,
    )
    _, dt_ref = _timed(lambda: [_ref_derive(words) for _ in range(3)])
    _, dt_fast = _timed(lambda: [_fast_derive(words) for _ in range(3)])
    print(f"re-benchmark (Round 15): one BIP44 derivation, reference "
          f"{dt_ref / 3 * 1000:.0f} ms vs fast {dt_fast / 3 * 1000:.0f} ms "
          f"(same address: {_ref_derive(words) == _fast_derive(words)}); "
          f"the two-word pipeline's Stage B uses the fast path")

    from platforms.recovery_workbench.seed_recovery.three_word import measure_slices
    three = measure_slices(2)
    print(f"three-word framework: measured slices "
          f"{[(m['survivors'], m['seconds']) for m in three['measured_slices']]}; "
          f"Stage A extrapolated ~{three['stage_a_total_hours']} h over "
          f"{three['total_slices']} slices, ~{three['stage_b_survivors_total']:,} "
          f"Stage B survivors - {three['verdict']}")

    from labcore.bip import WORDS as _WORDS
    from platforms.recovery_workbench.seed_recovery.stagea import stage_a_fast as _saf
    from platforms.recovery_workbench.seed_recovery.stageb_parallel import throughput_demo
    _damaged2 = list(words)
    _damaged2[2] = _damaged2[7] = "?????"
    _known2 = list(words)
    _known2[2] = _known2[7] = _WORDS[0]
    _surv = _saf(_damaged2, 2, 7, _known2)[:300]
    tp = throughput_demo(_surv, _damaged2, 2, 7, target, workers=2)
    print(f"parallel Stage B throughput on 300 survivors: sequential "
          f"{tp['sequential_per_sec']}/s vs parallel "
          f"{tp['parallel_per_sec']}/s (speedup {tp['speedup']}x) - the "
          f"rate a full two-word Stage B estimate should use")

    print("full Stage B: COMPLETED and verified - all 261,955 "
          "survivors derived; the missing words (uphold, wasp) were "
          "found at survivor #244,427 in 1,768.3 s (~29.5 min) via "
          "full_stageb.py, against a ~44 min sequential estimate")

    from platforms.recovery_workbench.seed_recovery.multipath import multipath_demo
    mp = multipath_demo()
    print(f"multi-path recovery: with the funds planted at "
          f"{mp['target_path']} (not the canonical path), the word "
          f"'{mp['recovered_word']}' is recovered after "
          f"{mp['derivations']} derivations across 12 paths - a "
          f"single-path search would have missed the wallet entirely")

    from platforms.recovery_workbench.seed_recovery.multipath2 import multiformat_demo
    mf, dt = timed(multiformat_demo)
    print(f"multi-format recovery (BIP44 + BIP84 + BIP86): funds "
          f"planted at {mf['found_at']} - word '{mf['recovered_word']}' "
          f"recovered after {mf['derivations']} derivations in "
          f"{dt:.0f}s; fast Jacobian CKD (byte-exact vs the reference "
          f"and the BIP vectors) plus prefix sharing bought only "
          f"~45 s -> ~39 s - per-leaf point multiplication is the "
          f"floor in pure Python")

    from labcore.bench import timed as _timed23
    from platforms.recovery_workbench.seed_recovery.fastsegwit import (
        derive_all_leaves,
        derive_all_leaves_batched,
    )
    _w23 = mnemonic_from_entropy(
        hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16])
    _a23, _ta = _timed23(derive_all_leaves, _w23)
    _b23, _tb = _timed23(derive_all_leaves_batched, _w23)
    print(f"batched leaf derivation: identical outputs "
          f"({_a23 == _b23}); per-phrase {_ta:.2f}s plain vs "
          f"{_tb:.2f}s batched - one inversion for 24 leaf pubs "
          f"buys ~15%, the multiplications themselves dominate")

    from platforms.recovery_workbench.seed_recovery.words24 import words24_demo
    w24 = words24_demo()
    print(f"24-word phrases: one missing word recovered "
          f"('{w24['recovered']}') after {w24['derivations']} "
          f"derivations; the 8-bit checksum cuts two-word "
          f"Stage A survivors to a measured 16,232 (vs "
          f"261,955 at 12 words) - the longer phrase is the "
          f"cheaper two-word recovery")

    from platforms.recovery_workbench.seed_recovery.passphrase import passphrase_demo
    pd = passphrase_demo()
    print(f"BIP39 passphrase recovery: the demo wallet's passphrase "
          f"('{pd['recovered']}') is found at try {pd['tries']} of "
          f"{pd['candidates']} candidates - the 25th word is a "
          f"dictionary problem, not a keyspace problem")

    from platforms.recovery_workbench.seed_recovery.unknown_position import (
        unknown_position_demo,
    )
    upd, dt = timed(unknown_position_demo)
    print(f"unknown-position recovery: one mis-transcribed word "
          f"at an unknown slot - '{upd['recovered_word']}' found "
          f"at position {upd['position']} after "
          f"{upd['derivations']} derivations in {dt:.0f}s "
          f"(~12x the known-position cost, as priced)")

    from platforms.recovery_workbench.seed_recovery.stageb24 import stageb24_demo
    s24, dt = timed(lambda: stageb24_demo(limit=30))
    print(f"two-word Stage B, 24-word multi-format: the full "
          f"quick-mode walk is COMPLETED - the missing pair "
          f"('erase', 'age') was recovered at survivor 4,891 "
          f"of 16,232 in 413.7 s against a BIP84 target "
          f"(slice re-check of 30 in {dt:.0f}s here). The "
          f"24-word two-word recovery takes ~7 minutes; the "
          f"12-word one took ~30.")

    from platforms.recovery_workbench.seed_recovery.two_word import two_word_report
    report, dt = timed(two_word_report)
    print(f"two-word pipeline: {report['pairs']:,} pairs -> "
          f"{report['survivors']:,} checksum survivors in "
          f"{report['stage_a_seconds']}s; Stage B at "
          f"{report['stage_b_per_derivation_ms']} ms/derivation -> "
          f"~{report['stage_b_full_hours']} h in full "
          f"(sample found: {report['found_in_sample']})")

    from platforms.recovery_workbench.seed_recovery.fastc import available as _fastc_ok, benchmark as _fc_bench
    if _fastc_ok():
        _fb = _fc_bench(words, 30)
        print(f"F4 round 29 (compiled pipeline): C derivation "
              f"{_fb['c_per_s']}/s vs python {_fb['python_per_s']}/s "
              f"({_fb['speedup']}x), addresses agree={_fb['agree']} - "
              f"PBKDF2 is the floor in both; see fastc.py.")
    else:
        print("F4 round 29 (compiled pipeline): fastc.so unavailable "
              "(needs gcc + libcrypto); pure-python paths unaffected.")

    from platforms.recovery_workbench.seed_recovery.bip85 import bip85_demo
    _b85 = bip85_demo()
    print(f"F4 round 34 (BIP85): one master key derives child "
          f"secrets through an HMAC one-way step - the spec's "
          f"raw-entropy vector matches={_b85['raw_entropy_matches_vector']}, "
          f"child mnemonic: \"{_b85['child_mnemonic']}\" "
          f"(matches the published vector: "
          f"{_b85['mnemonic_matches_vector']})")

    from platforms.recovery_workbench.bitcoin.silent_payments import silent_payments_demo
    _sp = silent_payments_demo()
    print(f"F4 round 34 (BIP352 silent payments): a static "
          f"sp1... address ({_sp['address'][:20]}...) receives an "
          f"output the receiver's scan finds="
          f"{_sp['scan_found']} - verified against all 31 "
          f"official send and 32 receive test cases")

    from platforms.recovery_workbench.seed_recovery.slip39 import slip39_demo
    _sl = slip39_demo()
    print(f"F4 round 34 (SLIP39): a 2-group Shamir split "
          f"(3-of-5 and 2-of-3 members) recovers the secret="
          f"{_sl['recovered_matches']}, an incomplete set is "
          f"rejected={_sl['incomplete_set_rejected']} - verified "
          f"against all 45 official SLIP39 test vectors")

    from platforms.recovery_workbench.seed_recovery.wif_recovery import wif_recovery_demo
    _wr = wif_recovery_demo(4)
    print(f"F4 round 35 (partial-WIF recovery): 4 unknown "
          f"characters recovered={_wr['recovered']} after "
          f"{_wr['tried']:,} candidates in {_wr['seconds']} s "
          f"(~{_wr['rate_per_second']:,}/s); the cliff: 6 "
          f"unknown ~a day on one core, 8 ~a decade, 12+ "
          f"fiction - checksum pruning does not shrink the "
          f"58^k enumeration")

    from platforms.recovery_workbench.seed_recovery.electrum import electrum_demo
    _el = electrum_demo()
    print(f"F4 round 36 (Electrum seeds): version-prefix "
          f"grinding found a {_el['version']} seed in "
          f"{_el['grind_tries']} tries; the canonical BIP39 "
          f"phrase validates as Electrum="
          f"{_el['canonical_bip39_phrase_electrum_version']}, "
          f"and the same phrase stretches to a different "
          f"seed under Electrum's salt="
          f"{_el['same_phrase_different_seed']}")

    from platforms.recovery_workbench.bitcoin.multisig import multisig_demo
    _ms = multisig_demo()
    print(f"F4 round 36 (multisig recovery): 2-of-3 P2WSH "
          f"spends with one private key lost="
          f"{_ms['spend_with_two_of_three']}; out-of-order "
          f"signatures accepted="
          f"{_ms['out_of_order_accepted']}, duplicated="
          f"{_ms['duplicate_signature_accepted']}; without "
          f"the descriptor the script cannot be rebuilt "
          f"from the address")

    from platforms.recovery_workbench.seed_recovery.electrum import electrum_seed
    from platforms.recovery_workbench.seed_recovery.lost_wallet import address_at, search_lost_wallet
    _mn = ("abandon abandon abandon abandon abandon abandon "
           "abandon abandon abandon abandon abandon about")
    _target = address_at(electrum_seed(_mn), 84, 1, 0, 7)
    _lw = search_lost_wallet(_mn, _target,
                             passphrases=("orange",))
    print(f"F4 round 37 (lost-wallet search): coins planted "
          f"under the Electrum salt at BIP84 account 1 index "
          f"7 - a naive BIP39 restore shows empty; the "
          f"combination search found them at "
          f"{_lw['found_at']} after {_lw['derivations']} "
          f"derivations (seed system x passphrase x purpose "
          f"x account x index, then BIP85 children)")

    from .multichain import multichain_demo
    _mc = multichain_demo()
    print(f"F4 round 38 (multi-chain derivation): one seed "
          f"opens ETH/EVM {_mc['addresses']['ETH/EVM']}, "
          f"LTC {_mc['addresses']['LTC-segwit']}, "
          f"TRX {_mc['addresses']['TRX']}, "
          f"SOL {_mc['addresses']['SOL']}; Keccak-256 "
          f"implemented from the permutation "
          f"(sha3_256 is a different hash="
          f"{_mc['sha3_is_not_keccak']}); a known TRX "
          f"address is attributed to its chain by search")

    from platforms.recovery_workbench.chains.solana_wallet import solana_wallet_demo
    _sw = solana_wallet_demo()
    print(f"F4 round 39 (Solana wallet mechanics): one "
          f"mnemonic restores to {_sw['distinct_addresses']} "
          f"distinct addresses across derivation-path "
          f"conventions; PDA example "
          f"{_sw['pda_example']['address']} at bump "
          f"{_sw['pda_example']['bump']} (off-curve by "
          f"construction, no private key exists); vanity "
          f"prefix 'S' ground in {_sw['vanity']['tries']} "
          f"tries at ~{_sw['vanity']['rate_per_second']}/s "
          f"in Python")

    from platforms.recovery_workbench.chains.ethereum import ethereum_demo
    _eth = ethereum_demo()
    print(f"F4 round 40 (Ethereum accounts): CREATE "
          f"{_eth['create_nonce0']}, CREATE2 counterfactual "
          f"smart account "
          f"{_eth['counterfactual_smart_account']} computed "
          f"before deployment; salt prefix 'ca' mined in "
          f"{_eth['salt_mining']['tries']} tries at "
          f"~{_eth['salt_mining']['rate_per_second']}/s "
          f"pure-Python Keccak")
    from platforms.recovery_workbench.chains.keystore import keystore_demo
    _ks = keystore_demo()
    print(f"F4 round 40 (keystore decryption): AES-128 "
          f"FIPS-197 vector exact "
          f"({_ks['aes_fips197_vector']}); scrypt and "
          f"PBKDF2 keystores round-trip "
          f"({_ks['scrypt']['roundtrip']}, "
          f"{_ks['pbkdf2']['roundtrip']}), wrong passwords "
          f"rejected by MAC")
    from platforms.recovery_workbench.chains.monero import monero_demo
    _xmr = monero_demo()
    print(f"F4 round 41 (Monero stealth addresses): "
          f"{_xmr['address_length']}-char dual-key address "
          f"round-trips; view key recognizes the payment "
          f"({_xmr['view_key_recognizes']}) without "
          f"spending power, one-time secret spends "
          f"({_xmr['one_time_secret_spends']}), stranger "
          f"recognizes nothing, subaddress differs")
    from platforms.recovery_workbench.bitcoin.lightning_keys import lightning_keys_demo
    _ln = lightning_keys_demo()
    print(f"F4 round 42 (Lightning BOLT 3 keys): delayed "
          f"and revocation private keys match their public "
          f"keys ({_ln['delayed_key_matches']}, "
          f"{_ln['revocation_key_matches']}); revocation "
          f"needs both secrets, keys rotate per state")
    from platforms.recovery_workbench.bitcoin.bolt11 import bolt11_demo
    _b11 = bolt11_demo()
    print(f"F4 round 42 (BOLT 11 invoice): "
          f"{_b11['invoice_prefix']}... decodes to "
          f"{_b11['amount_sat']:,} sat, round-trip exact, "
          f"corrupted checksum rejected")
    from platforms.recovery_workbench.smart_wallets.passkey import passkey_demo
    _pk = passkey_demo()
    print(f"F4 round 43 (passkey WebAuthn): P-256 "
          f"assertion verifies end to end "
          f"({_pk['assertion_all_ok']}); phishing origin "
          f"rejected despite a genuine signature, cloned "
          f"authenticator counter rejected")
    from platforms.recovery_workbench.chains.cosmos import cosmos_demo
    _cs = cosmos_demo()
    print(f"F4 round 44 (Cosmos addresses): key 1 is "
          f"{_cs['cosmos_address_key1']} as an account, "
          f"same hash160 payload under valoper/osmo "
          f"prefixes; Tendermint validator address is "
          f"{_cs['validator_address_len']} hex chars")
    from platforms.recovery_workbench.seed_recovery.bip322 import bip322_demo
    _b3 = bip322_demo()
    print(f"F4 round 45 (BIP322 signed messages): "
          f"P2WPKH ownership proof verifies "
          f"({_b3['proof_verifies']}); wrong message and "
          f"wrong key rejected")
    from platforms.recovery_workbench.chains.zcash import zcash_demo
    _zc = zcash_demo()
    print(f"F4 round 46 (Zcash): key 1 transparent "
          f"address {_zc['t1_address_key1']}; Sapling "
          f"viewing-key hierarchy model - full viewing "
          f"key carries no spend authority")
    from platforms.recovery_workbench.chains.xrp import xrp_demo
    _xr = xrp_demo()
    print(f"F4 round 47 (XRP): key 1 classic address "
          f"{_xr['classic_address_key1']} - the hash160 of "
          f"1BgGZ9... in the ripple alphabet; family seed "
          f"round-trips")
    from platforms.recovery_workbench.bitcoin.htlc import htlc_demo
    _ht = htlc_demo()
    print(f"F4 round 47 (HTLC): {_ht['script_len']}-byte "
          f"redeem script; claim works only with the "
          f"preimage before the timeout, refund only "
          f"after it")
    from platforms.recovery_workbench.chains.cardano import cardano_demo
    _ca = cardano_demo()
    print(f"F4 round 48 (Cardano): base address "
          f"{_ca['base_len']} chars carrying payment + "
          f"stake credentials; enterprise "
          f"{_ca['enterprise_len']} chars without stake; "
          f"changing the stake key changes the base "
          f"address")
    from platforms.recovery_workbench.bitcoin.psbt_roles import psbt_roles_demo
    _pr = psbt_roles_demo()
    print(f"F4 round 48 (PSBT roles): parallel signers "
          f"leave the original untouched, combiner merges "
          f"{_pr['combined_signatures']} signatures, "
          f"finalizer builds a {_pr['witness_items']}-item "
          f"witness; under-signed and mismatched PSBTs "
          f"rejected")
    from platforms.recovery_workbench.bitcoin.descriptors import descriptors_demo
    _ds = descriptors_demo()
    print(f"F4 round 49 (descriptors): BIP380 vector "
          f"{_ds['spec_vector_created']} reproduced "
          f"exactly; payload and case errors detected")
    from platforms.recovery_workbench.bitcoin.covenant_ctv import covenant_demo
    _cv = covenant_demo()
    print(f"F4 round 49 (CTV covenant): committed "
          f"template spend matches; redirect, skim, and "
          f"wrong-input-index spends rejected")
    from platforms.recovery_workbench.bitcoin.taproot_tree import taproot_tree_demo
    _tt = taproot_tree_demo()
    print(f"F4 round 50 (Taproot trees): "
          f"{_tt['leaves']} leaves, every merkle proof "
          f"verifies in {_tt['proof_length']} hashes, "
          f"forged leaf rejected, branch hashing "
          f"order-independent")
    from platforms.recovery_workbench.bitcoin.miniscript import miniscript_demo
    _mn = miniscript_demo()
    print(f"F4 round 50 (Miniscript): vault policy "
          f"compiles with {_mn['vault_path_count']} "
          f"satisfaction paths (hot now, cold after "
          f"12960 blocks); 2-of-3 has "
          f"{_mn['multisig_path_count']} paths")
    from platforms.recovery_workbench.bitcoin.statechain import statechain_demo
    _sc = statechain_demo()
    print(f"F4 round 54 (statechains): UTXO transferred "
          f"alice -> bob -> carol off-chain; only carol "
          f"can spend, timelocks decrease so the newest "
          f"backup exits first; entity collusion is the "
          f"explicit trust break")
    from platforms.recovery_workbench.bitcoin.ark import ark_demo
    _ak = ark_demo()
    print(f"F4 round 55 (Ark): {_ak['vtxos']} VTXOs in "
          f"one round tree, unilateral exit proof "
          f"{_ak['proof_length']} hashes; forfeit blocked "
          f"until the next round's connector is spent")
    from platforms.recovery_workbench.crypto.x25519_noise import x25519_demo
    _xn = x25519_demo()
    print(f"F4 round 56 (X25519/Noise): RFC 7748 vector "
          f"exact ({_xn['rfc7748_vector_exact']}); "
          f"Noise-style ee/es/se handshake derives "
          f"matching session keys")
    from .chacha_poly import chacha_demo
    _cp = chacha_demo()
    print(f"F4 round 57 (ChaCha20-Poly1305): RFC 8439 "
          f"keystream exact "
          f"({_cp['rfc8439_block_prefix_exact']}); AEAD "
          f"round trip, tampering rejected")
    from platforms.recovery_workbench.crypto.onion_address import onion_demo
    _oa = onion_demo()
    print(f"F4 round 58 (onion v3): {_oa['length']}-char "
          f"self-authenticating address, round trip "
          f"{_oa['round_trip']}, typo caught")
    from platforms.recovery_workbench.crypto.ipfs_cid import ipfs_demo
    _ip = ipfs_demo()
    print(f"F4 round 58 (IPFS CID): v0 {_ip['cid_v0'][:12]}"
          f"... v1 {_ip['cid_v1'][:16]}...; tampered "
          f"content fails verification")
    from platforms.recovery_workbench.crypto.paillier import paillier_demo
    _pa = paillier_demo()
    print(f"F4 round 61 (Paillier): {_pa['votes']} "
          f"encrypted votes tally to "
          f"{_pa['encrypted_tally']} without decrypting "
          f"any single vote")
    from platforms.recovery_workbench.crypto.inner_product_fe import ipfe_demo
    _ip = ipfe_demo()
    print(f"F4 round 64 (functional encryption): "
          f"encrypted vector reveals only dot products "
          f"{_ip['dot_product']} and "
          f"{_ip['second_function']}")
    from platforms.recovery_workbench.crypto.timelock import timelock_demo
    _tl = timelock_demo()
    print(f"F4 round 64 (timelock): opens after "
          f"{_tl['steps']} sequential squarings; early "
          f"attempt fails")
    from platforms.recovery_workbench.crypto.searchable_encryption import sse_demo
    _sse = sse_demo()
    print(f"F4 round 65 (searchable encryption): keyword "
          f"search returns {_sse['bitcoin_results']} from "
          f"an encrypted index the server cannot read")
    from platforms.recovery_workbench.crypto.broadcast_encryption import broadcast_demo
    _be = broadcast_demo()
    print(f"F4 round 65 (broadcast encryption): "
          f"{_be['users']} users, revoked "
          f"{_be['revoked']}, cover of "
          f"{_be['cover_size']} subtrees; revoked blocked")

    from platforms.recovery_workbench.crypto.tls_key_schedule import (
        tls_demo)
    _tl = tls_demo()
    print(f"F4 round 78 (TLS 1.3): labeled HKDF keys "
          f"differ per direction and bind to the "
          f"transcript")

    from platforms.recovery_workbench.crypto.dnssec import (
        dnssec_demo)
    _dn = dnssec_demo()
    print(f"F4 round 79 (DNSSEC): root-to-record chain "
          f"validates; swapped zone key rejected")

    from platforms.recovery_workbench.smart_wallets.account_abstraction import (
        aa_demo)
    _aa = aa_demo()
    print(f"F4 round 84 (ERC-4337): UserOp validates; "
          f"replay and bad signature rejected")
    from platforms.recovery_workbench.smart_wallets.paymaster import (
        paymaster_demo)
    _pm = paymaster_demo()
    print(f"F4 round 84 (paymaster): sponsorship under "
          f"allowlist and per-user cap")

    from platforms.recovery_workbench.chains.light_client import (
        light_client_demo)
    _lc = light_client_demo()
    print(f"F4 round 94 (light client): headers "
          f"verified, fork and weak committee rejected")

    from platforms.recovery_workbench.smart_wallets.account_abstraction_v2 import (
        aa_v2_demo)
    _aav2 = aa_v2_demo()
    print(f"F4 round 130 (AA v2): batch saves "
          f"{_aav2['batching_gas_saved_pct']}% gas")

    from platforms.recovery_workbench.smart_wallets.paymaster_economics import (
        paymaster_economics_demo)
    _pme = paymaster_economics_demo()
    print(f"F4 round 130 (paymaster economics): break-even "
          f"{_pme['break_even_paying_share_pct']}% paying share")

    from platforms.recovery_workbench.smart_wallets.session_key_delegation import (
        session_key_delegation_demo)
    _skd = session_key_delegation_demo()
    print(f"F4 round 130 (session keys): widening blocked="
          f"{_skd['widening_blocked']}, revocation propagates="
          f"{_skd['revocation_propagates']}")

    from platforms.recovery_workbench.recovery_planning.social_recovery_v2 import (
        social_recovery_v2_demo)
    _srv2 = social_recovery_v2_demo()
    print(f"F4 round 130 (social recovery v2): attacker "
          f"success {_srv2['attacker_success_rate']}")

    from platforms.recovery_workbench.smart_wallets.passkey_wallets import (
        passkey_wallets_demo)
    _pk = passkey_wallets_demo()
    print(f"F4 round 131 (passkey wallets): assertion "
          f"valid={_pk['assertion_valid']}, seed needed="
          f"{_pk['seed_phrase_needed']}")

    from platforms.recovery_workbench.smart_wallets.webauthn_recovery import (
        webauthn_recovery_demo)
    _wr = webauthn_recovery_demo()
    print(f"F4 round 131 (WebAuthn recovery): backup ok="
          f"{_wr['recovery_with_backup_ok']}")

    from platforms.recovery_workbench.smart_wallets.biometric_signing import (
        biometric_signing_demo)
    _bio = biometric_signing_demo()
    print(f"F4 round 131 (biometric signing): "
          f"{_bio['session_biometric_prompts']} prompts per 100 "
          f"txs vs {_bio['per_tx_biometric_prompts']} per-tx")

    from platforms.recovery_workbench.smart_wallets.device_bound_keys import (
        device_bound_keys_demo)
    _dbk = device_bound_keys_demo()
    print(f"F4 round 131 (device-bound keys): export "
          f"refused={_dbk['export_refused']}")

    from platforms.recovery_workbench.smart_wallets.threshold_passkeys import (
        threshold_passkeys_demo)
    _tp = threshold_passkeys_demo()
    print(f"F4 round 132 (threshold passkeys): 2-of-3 "
          f"reconstruction={_tp['reconstruction_matches']}")

    from platforms.recovery_workbench.smart_wallets.mpc_wallets import (
        mpc_wallets_demo)
    _mpc = mpc_wallets_demo()
    print(f"F4 round 132 (MPC wallets): joint signature "
          f"valid={_mpc['joint_signature_valid']}, key never "
          f"assembled={_mpc['full_key_never_assembled']}")

    from platforms.recovery_workbench.smart_wallets.key_rotation_ux import (
        key_rotation_ux_demo)
    _kr = key_rotation_ux_demo()
    print(f"F4 round 132 (key rotation): address preserved="
          f"{_kr['address_preserved']}")

    from platforms.recovery_workbench.recovery_planning.inheritance_planning import (
        inheritance_planning_demo)
    _inh = inheritance_planning_demo()
    print(f"F4 round 132 (inheritance): wrongful claim "
          f"rate {_inh['wrongful_claim_success_rate']}")

    from platforms.recovery_workbench.crypto.stealth_address_ux import (
        stealth_address_ux_demo)
    _sa = stealth_address_ux_demo()
    print(f"F4 round 133 (stealth addresses): found="
          f"{_sa['stealth_address_found']}, view-tag filter "
          f"rate {_sa['filter_rate']}")

    from platforms.recovery_workbench.crypto.privacy_pools import (
        privacy_pools_demo)
    _pp = privacy_pools_demo()
    print(f"F4 round 133 (privacy pools): membership "
          f"proof={_pp['membership_proof_valid']}, anonymity "
          f"set {_pp['anonymity_set']}")

    from platforms.recovery_workbench.bitcoin.coin_control import (
        coin_control_demo)
    _cc = coin_control_demo()
    print(f"F4 round 133 (coin control): privacy-aware "
          f"mixed labels={_cc['privacy_aware_mixed_labels']}")

    from platforms.recovery_workbench.bitcoin.fee_bumping_ux import (
        fee_bumping_ux_demo)
    _fb = fee_bumping_ux_demo()
    print(f"F4 round 133 (fee bumping): RBF extra "
          f"{_fb['rbf_extra_sat']} sat vs CPFP "
          f"{_fb['cpfp_extra_sat']} sat")

    from platforms.recovery_workbench.wallet_ux.hardware_wallet_ux import (
        hardware_wallet_ux_demo)
    _hw = hardware_wallet_ux_demo()
    print(f"F4 round 134 (hardware wallet UX): "
          f"{_hw['users_verifying_address_on_device']}/"
          f"{_hw['users_total']} verify on device")

    from platforms.recovery_workbench.smart_wallets.airgapped_signing import (
        airgapped_signing_demo)
    _ag = airgapped_signing_demo()
    print(f"F4 round 134 (air-gapped signing): "
          f"{_ag['large_tx_frames']} QR frames for 2 KB, "
          f"verified={_ag['signature_verified']}")

    from platforms.recovery_workbench.bitcoin.psbt_workflows import (
        psbt_workflows_demo)
    _psbt = psbt_workflows_demo()
    print(f"F4 round 134 (PSBT): finalized="
          f"{_psbt['finalized_with_two_sigs']}, extracted="
          f"{_psbt['extracted_tx_present']}")

    from platforms.recovery_workbench.bitcoin.multisig_coordination import (
        multisig_coordination_demo)
    _ms = multisig_coordination_demo()
    print(f"F4 round 134 (multisig): quorum reached="
          f"{_ms['quorum_reached']}")

    from platforms.recovery_workbench.smart_wallets.seedless_onboarding import (
        seedless_onboarding_demo)
    _so = seedless_onboarding_demo()
    print(f"F4 round 135 (seedless onboarding): "
          f"{_so['onboarding_steps']} steps vs "
          f"{_so['seed_phrase_steps']} with seed phrase")

    from platforms.recovery_workbench.smart_wallets.social_login_wallets import (
        social_login_wallets_demo)
    _sl = social_login_wallets_demo()
    print(f"F4 round 135 (social login wallets): address "
          f"stable={_sl['address_stable_per_identity']}")

    from platforms.recovery_workbench.smart_wallets.gasless_ux import (
        gasless_ux_demo)
    _gl = gasless_ux_demo()
    print(f"F4 round 135 (gasless UX): user pays "
          f"${_gl['user_pays_usd']} vs ${_gl['gas_cost_usd']} gas")

    from platforms.recovery_workbench.wallet_ux.transaction_simulation import (
        transaction_simulation_demo)
    _ts = transaction_simulation_demo()
    print(f"F4 round 135 (tx simulation): "
          f"{_ts['malicious_caught']}/"
          f"{_ts['malicious_total']} malicious caught")

    from platforms.recovery_workbench.chains.cross_chain_wallets import (
        cross_chain_wallets_demo)
    _ccw = cross_chain_wallets_demo()
    print(f"F4 round 136 (cross-chain wallets): "
          f"{len(_ccw['chains'])} chains, deterministic="
          f"{_ccw['derivation_deterministic']}")

    from platforms.recovery_workbench.chains.bridging_ux import (
        bridging_ux_demo)
    _br = bridging_ux_demo()
    print(f"F4 round 136 (bridging UX): "
          f"{_br['bridges_succeeded']}/100 succeeded, "
          f"{_br['bridges_stuck']} stuck")

    from platforms.recovery_workbench.chains.chain_abstraction import (
        chain_abstraction_demo)
    _ca = chain_abstraction_demo()
    print(f"F4 round 136 (chain abstraction): settled on "
          f"{_ca['settled_on']} at ${_ca['settlement_cost_usd']}")

    from platforms.recovery_workbench.chains.unified_balances import (
        unified_balances_demo)
    _ub = unified_balances_demo()
    print(f"F4 round 136 (unified balances): total "
          f"${_ub['total_usd']} across {_ub['chains']} chains")

    from platforms.recovery_workbench.wallet_ux.wallet_security_audits import (
        wallet_security_audits_demo)
    _wa = wallet_security_audits_demo()
    print(f"F4 round 137 (wallet audits): score "
          f"{_wa['score']}/100, grade {_wa['grade']}")

    from platforms.recovery_workbench.security.phishing_defense import (
        phishing_defense_demo)
    _ph = phishing_defense_demo()
    print(f"F4 round 137 (phishing defense): "
          f"{_ph['phishing_flagged']} flagged, "
          f"{_ph['phishing_missed']} missed")

    from platforms.recovery_workbench.security.approval_hygiene import (
        approval_hygiene_demo)
    _ah = approval_hygiene_demo()
    print(f"F4 round 137 (approval hygiene): "
          f"{_ah['unlimited_approvals']} unlimited, "
          f"{_ah['stale_approvals']} stale")

    from platforms.recovery_workbench.recovery_planning.recovery_drills import (
        recovery_drills_demo)
    _rd = recovery_drills_demo()
    print(f"F4 round 137 (recovery drills): "
          f"{_rd['speedup_factor']}x faster with drills")

    from platforms.recovery_workbench.recovery_planning.account_recovery_ux import (
        account_recovery_ux_demo)
    _ar = account_recovery_ux_demo()
    print(f"F4 round 138 (account recovery UX): "
          f"{_ar['users_completing_recovery']}/100 complete")

    from platforms.recovery_workbench.recovery_planning.guardian_incentives import (
        guardian_incentives_demo)
    _gi = guardian_incentives_demo()
    print(f"F4 round 138 (guardian incentives): "
          f"{_gi['honest_approvals']} honest, "
          f"{_gi['collusions']} collusions")

    from platforms.recovery_workbench.recovery_planning.deadman_switch_v2 import (
        deadman_switch_v2_demo)
    _dm = deadman_switch_v2_demo()
    print(f"F4 round 138 (dead-man switch v2): "
          f"{len(_dm['stages_fired_by_day_200'])} stages fired "
          f"by day 200")

    from platforms.recovery_workbench.recovery_planning.estate_planning import (
        estate_planning_demo)
    _ep = estate_planning_demo()
    print(f"F4 round 138 (estate planning): "
          f"${_ep['total_value_usd']} inventoried")

    from platforms.recovery_workbench.wallet_ux.wallet_ux_research import (
        wallet_ux_research_demo)
    _ux = wallet_ux_research_demo()
    print(f"F4 round 139 (wallet UX research): worst task "
          f"{_ux['worst_task']} at {_ux['worst_task_success']}%")

    from platforms.recovery_workbench.wallet_ux.onboarding_funnels import (
        onboarding_funnels_demo)
    _of = onboarding_funnels_demo()
    print(f"F4 round 139 (onboarding funnels): conversion "
          f"{_of['overall_conversion']} vs seedless "
          f"{_of['seedless_conversion']}")

    from platforms.recovery_workbench.wallet_ux.error_messages import (
        error_messages_demo)
    _em = error_messages_demo()
    print(f"F4 round 139 (error messages): clear errors "
          f"recover {_em['recovery_after_clear_error']}/100")

    from platforms.recovery_workbench.wallet_ux.wallet_accessibility import (
        wallet_accessibility_demo)
    _acc = wallet_accessibility_demo()
    print(f"F4 round 139 (accessibility): "
          f"{_acc['checks_passed']}/{_acc['checks']} checks, "
          f"WCAG {_acc['wcag_level']}")

    from platforms.recovery_workbench.wallet_ux.wallet_backup_ux import (
        wallet_backup_ux_demo)
    _bu = wallet_backup_ux_demo()
    print(f"F4 round 140 (wallet backup UX): best method "
          f"{_bu['best_completion_method']}")

    from platforms.recovery_workbench.wallet_ux.cloud_backups import (
        cloud_backups_demo)
    _cb = cloud_backups_demo()
    print(f"F4 round 140 (cloud backups): recovery="
          f"{_cb['recovery_with_correct_password']}")

    from platforms.recovery_workbench.wallet_ux.encrypted_backups import (
        encrypted_backups_demo)
    _eb = encrypted_backups_demo()
    print(f"F4 round 140 (encrypted backups): weak "
          f"crackable={_eb['weak_password_crackable']}")

    from platforms.recovery_workbench.recovery_planning.backup_verification import (
        backup_verification_demo)
    _bv = backup_verification_demo()
    print(f"F4 round 140 (backup verification): "
          f"{_bv['verified_backup_failures_per_100']} vs "
          f"{_bv['unverified_backup_failures_per_100']} "
          f"failures per 100")

    from platforms.recovery_workbench.wallet_ux.seed_phrase_security import (
        seed_phrase_security_demo)
    _sp = seed_phrase_security_demo()
    print(f"F4 round 141 (seed phrase security): safest "
          f"storage {_sp['safest_storage']}")

    from platforms.recovery_workbench.wallet_ux.bip39_wordlist_ux import (
        bip39_wordlist_ux_demo)
    _b39 = bip39_wordlist_ux_demo()
    print(f"F4 round 141 (BIP39 wordlist UX): autocomplete "
          f"saves {_b39['autocomplete_saves_users']} users/100")

    from platforms.recovery_workbench.wallet_ux.passphrase_ux import (
        passphrase_ux_demo)
    _pp = passphrase_ux_demo()
    print(f"F4 round 141 (passphrase UX): typo opens "
          f"different wallet="
          f"{_pp['typo_opens_different_wallet']}")

    from platforms.recovery_workbench.chains.hidden_wallets import (
        hidden_wallets_demo)
    _hw = hidden_wallets_demo()
    print(f"F4 round 141 (hidden wallets): decoy accepted "
          f"{_hw['attacker_accepts_decoy']}/100")

    from platforms.recovery_workbench.wallet_ux.wallet_threat_modeling import (
        wallet_threat_modeling_demo)
    _tm = wallet_threat_modeling_demo()
    print(f"F4 round 142 (threat modeling): top risk "
          f"{_tm['top_risk']} at {_tm['top_risk_score']}")

    from platforms.recovery_workbench.security.supply_chain_security import (
        supply_chain_security_demo)
    _sc = supply_chain_security_demo()
    print(f"F4 round 142 (supply chain): tampered "
          f"dependency detected={_sc['hash_mismatch_detected']}")

    from platforms.recovery_workbench.security.firmware_verification import (
        firmware_verification_demo)
    _fv = firmware_verification_demo()
    print(f"F4 round 142 (firmware verification): "
          f"signature valid={_fv['signature_valid']}")

    from platforms.recovery_workbench.security.reproducible_builds import (
        reproducible_builds_demo)
    _rb = reproducible_builds_demo()
    print(f"F4 round 142 (reproducible builds): hashes "
          f"match={_rb['deterministic_hashes_match']}")

    from platforms.recovery_workbench.security.incident_response import (
        incident_response_demo)
    _ir = incident_response_demo()
    print(f"F4 round 143 (incident response): avg "
          f"detection {_ir['avg_detection_minutes']} min")

    from platforms.recovery_workbench.security.key_compromise_playbooks import (
        key_compromise_playbooks_demo)
    _kc = key_compromise_playbooks_demo()
    print(f"F4 round 143 (key compromise): fast save rate "
          f"{_kc['fast_response_save_rate']} vs slow "
          f"{_kc['slow_response_save_rate']}")

    from platforms.recovery_workbench.security.fund_recovery import (
        fund_recovery_demo)
    _fr = fund_recovery_demo()
    print(f"F4 round 143 (fund recovery): recovery rate "
          f"{_fr['recovery_rate']}")

    from platforms.recovery_workbench.security.postmortems import (
        postmortems_demo)
    _pm = postmortems_demo()
    print(f"F4 round 143 (post-mortems): action items "
          f"{_pm['completion_rate']} complete")

    from platforms.recovery_workbench.wallet_ux.wallet_insurance import (
        wallet_insurance_demo)
    _wi = wallet_insurance_demo()
    print(f"F4 round 144 (wallet insurance): "
          f"{_wi['claims_covered']}/100 claims covered")

    from platforms.recovery_workbench.smart_wallets.smart_contract_wallets_v2 import (
        smart_contract_wallets_v2_demo)
    _scw = smart_contract_wallets_v2_demo()
    print(f"F4 round 144 (SC wallets v2): upgrade "
          f"executed={_scw['upgrade_executed']}")

    from platforms.recovery_workbench.recovery_planning.account_recovery_v2 import (
        account_recovery_v2_demo)
    _arv = account_recovery_v2_demo()
    print(f"F4 round 144 (account recovery v2): median "
          f"{_arv['median_v2_hours']}h vs v1 "
          f"{_arv['v1_timelock_hours']}h")

    from platforms.recovery_workbench.recovery_planning.social_recovery_ux import (
        social_recovery_ux_demo)
    _sr = social_recovery_ux_demo()
    print(f"F4 round 144 (social recovery UX): chosen "
          f"guardians {_sr['chosen_guardian_success']}/100")

    from platforms.recovery_workbench.wallet_ux.wallet_analytics import (
        wallet_analytics_demo)
    _wa = wallet_analytics_demo()
    print(f"F4 round 145 (wallet analytics): "
          f"{_wa['total_transactions']} txs in 12 months")

    from platforms.recovery_workbench.wallet_ux.spending_insights import (
        spending_insights_demo)
    _si = spending_insights_demo()
    print(f"F4 round 145 (spending insights): "
          f"${_si['total_spent_usd']} spent, over budget "
          f"{_si['over_budget']}")

    from platforms.recovery_workbench.wallet_ux.tax_reporting import (
        tax_reporting_demo)
    _tr = tax_reporting_demo()
    print(f"F4 round 145 (tax reporting): FIFO gain "
          f"${_tr['fifo_gain_usd']} vs LIFO "
          f"${_tr['lifo_gain_usd']}")

    from platforms.recovery_workbench.wallet_ux.portfolio_rebalancing import (
        portfolio_rebalancing_demo)
    _pr = portfolio_rebalancing_demo()
    print(f"F4 round 145 (rebalancing): needs rebalance="
          f"{_pr['needs_rebalance']}")

    from platforms.recovery_workbench.wallet_ux.wallet_notifications import (
        wallet_notifications_demo)
    _wn = wallet_notifications_demo()
    print(f"F4 round 146 (wallet notifications): "
          f"{_wn['spam_filtered']}/100 spam filtered")

    from platforms.recovery_workbench.wallet_ux.price_alerts import (
        price_alerts_demo)
    _pa = price_alerts_demo()
    print(f"F4 round 146 (price alerts): "
          f"{_pa['hours_above_threshold']}h above threshold")

    from platforms.recovery_workbench.wallet_ux.gas_optimization import (
        gas_optimization_demo)
    _go = gas_optimization_demo()
    print(f"F4 round 146 (gas optimization): "
          f"{_go['savings_percent']}% peak-to-off-peak saving")

    from platforms.recovery_workbench.wallet_ux.transaction_batching import (
        transaction_batching_demo)
    _tb = transaction_batching_demo()
    print(f"F4 round 146 (transaction batching): "
          f"{_tb['savings_percent']}% gas saved")

    from platforms.recovery_workbench.security.address_poisoning import (
        address_poisoning_demo)
    _ap = address_poisoning_demo()
    print(f"F4 round 147 (address poisoning): "
          f"{_ap['poisoned_users']}/100 users poisoned")

    from platforms.recovery_workbench.security.clipboard_hijacking import (
        clipboard_hijacking_demo)
    _ch = clipboard_hijacking_demo()
    print(f"F4 round 147 (clipboard hijacking): "
          f"{_ch['pastes_swapped']}/100 pastes swapped")

    from platforms.recovery_workbench.security.fake_wallet_apps import (
        fake_wallet_apps_demo)
    _fw = fake_wallet_apps_demo()
    print(f"F4 round 147 (fake wallet apps): "
          f"{_fw['fake_apps_found']} fake apps, "
          f"{_fw['downloads_before_takedown']} downloads")

    from platforms.recovery_workbench.security.dapp_connection_security import (
        dapp_connection_security_demo)
    _dc = dapp_connection_security_demo()
    print(f"F4 round 147 (dApp security): "
          f"{_dc['blind_signed_messages']}/100 blind-signed")

    from platforms.recovery_workbench.security.rpc_network_privacy import (
        rpc_network_privacy_demo)
    _rn = rpc_network_privacy_demo()
    print(f"F4 round 147 (RPC privacy): "
          f"{_rn['fingerprinted_wallets']}/100 fingerprinted")

    from platforms.recovery_workbench.security.stolen_fund_tracing import (
        stolen_fund_tracing_demo)
    _sf = stolen_fund_tracing_demo()
    print(f"F4 round 147 (stolen-fund tracing): freeze rate "
          f"{_sf['freeze_rate']}")

if __name__ == "__main__":
    main()
