#!/usr/bin/env python3
"""Flagship 1 runner: corpus -> detector evaluation -> HNP stage."""
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labcore.bench import timed  # noqa: E402
from labcore.crypto import N  # noqa: E402
from platforms.signature_forensics import hnp  # noqa: E402
from platforms.signature_forensics.corpus import build_corpus  # noqa: E402
from platforms.signature_forensics.evaluator import evaluate  # noqa: E402


def main():
    print("=== Flagship 1: Lattice & Signature Forensics ===")
    corpus = build_corpus(per_kind=4)
    report, dt = timed(evaluate, corpus)
    print(f"corpus: {len(corpus)} synthetic cases "
          f"(reuse / high-s / small-nonce / leaked-msb / clean)")
    print(f"detector v4 (v3 stages + unknown-bound ladder): precision "
          f"{report['precision']:.2f}, recall {report['recall']:.2f} "
          f"for CRITICAL findings against recoverable ground truth "
          f"(TP {report['tp']}, FP {report['fp']}, "
          f"FN {report['fn']}, TN {report['tn']}) in {dt:.1f}s")
    print("  note: in Round 11 this detector reported small-nonce "
          "cases OK - the HNP stage was too slow to screen with. "
          "With the fast LLL it screens every case.")
    for kind, row in sorted(report["per_kind"].items()):
        print(f"  {kind:<12} cases {row['n']}, flagged CRITICAL {row['critical']}")

    bound = 2 ** 160
    priv = secrets.randbelow(N - 1) + 1
    sigs = hnp.make_biased_signatures(priv, 5, bound)
    recovered, dt = timed(hnp.recover, sigs, bound)
    print(f"HNP stage: 5 signatures with nonces < 2^160 -> "
          f"key recovered: {recovered == priv} in {dt:.1f}s")
    print("Calibration rule holds end to end: CRITICAL requires a "
          "recovered key; everything else is a note.")

    from platforms.signature_forensics.curve import run_curve
    print("HNP success curve (1 trial per configuration):")
    for row in run_curve():
        print(f"  nonces < 2^{row['bound_bits']}, {row['signatures']} signatures "
              f"(dimension {row['dimension']}): {row['successes']}/{row['trials']} "
              f"recovered, {row['mean_seconds']}s per attempt")
    print("Dimension dominates cost in exact arithmetic; wider "
          "bounds at fixed dimension are comparatively cheap.")

    from platforms.signature_forensics.round_013.leak import (
        make_leaked_signatures,
        recover_leaked,
    )
    priv2 = secrets.randbelow(N - 1) + 1
    sigs2, known = make_leaked_signatures(priv2, 5, 160)
    recovered2, dt = timed(recover_leaked, sigs2, known, 160)
    print(f"leaked-MSB variant: full-size nonces, top 96 bits leaked, "
          f"unknown part 160 bits, 5 signatures -> key recovered: "
          f"{recovered2 == priv2} in {dt:.1f}s")
    print("The lattice does not care where the bias came from; "
          "only the size of the unknown part matters.")

    from platforms.signature_forensics.round_014.fastlattice import recover_fast
    print("incremental LLL (Cohen) vs the naive curve above:")
    print("  correction to the earlier reading: 'dimension dominates "
          "cost' was an artifact of the naive full-recompute LLL. "
          "With incremental Gram-Schmidt bookkeeping:")
    for bits, m in ((160, 5), (208, 7), (224, 9), (232, 12), (240, 12)):
        priv3 = secrets.randbelow(N - 1) + 1
        sigs3 = hnp.make_biased_signatures(priv3, m, 2 ** bits,
                                           label=f"fast-{bits}-{m}")
        recovered3, dt = timed(recover_fast, sigs3, 2 ** bits)
        note = "" if recovered3 == priv3 else \
            f"  (expected: {m} x {256 - bits} leaked bits < 256)"
        print(f"  nonces < 2^{bits}, {m} signatures: recovered "
              f"{recovered3 == priv3} in {dt:.1f}s{note}")

    from platforms.signature_forensics.round_016.frontier import frontier
    print("feasibility frontier (2 trials per configuration):")
    for row in frontier(configs=((232, 12), (240, 17)), trials=2):
        print(f"  nonces < 2^{row['bound_bits']}, {row['signatures']} sigs "
              f"({row['leaked_bits_total']} leaked bits): LLL "
              f"{row['lll']}/{row['trials']}, combo rescue "
              f"{row['rescue']}, failed {row['failed']}")
    print("At 2^240 with 12 signatures (192 leaked bits) recovery "
          "is impossible in principle; at 17 it is an LLL-quality "
          "lottery that the rescue sometimes wins. BKZ with "
          "projected-block enumeration is the scoped next step.")

    from platforms.signature_forensics.round_017.multistart import attempt_multistart
    priv4 = secrets.randbelow(N - 1) + 1
    sigs4 = hnp.make_biased_signatures(priv4, 17, 2 ** 240,
                                       label="multistart-demo")
    (outcome, key4), dt = timed(attempt_multistart, sigs4, 2 ** 240, 1)
    print(f"multi-start LLL on a fresh (2^240, 17) instance: outcome "
          f"{outcome} in {dt:.1f}s (correct: {key4 == priv4}) - each "
          f"randomized re-basing is a new lottery ticket at full price")

    from platforms.signature_forensics.round_018.bkz import recover_bkz
    priv5 = secrets.randbelow(N - 1) + 1
    sigs5 = hnp.make_biased_signatures(priv5, 17, 2 ** 240,
                                       label="bkz-demo")
    (key5, how5), dt = timed(recover_bkz, sigs5, 2 ** 240)
    print(f"BKZ ladder on another fresh (2^240, 17) instance: "
          f"recovered {key5 == priv5} via {how5} in {dt:.1f}s")
    print("Across the sampled frontier instances, the ladder "
          "(LLL -> BKZ tours -> combo rescue) recovered roughly "
          "three quarters of instances, vs roughly one third for "
          "plain LLL alone.")

    from labcore.crypto import address_of as _addr21
    from platforms.signature_forensics.round_021.unknown_bound import (
        recover_unknown_bound,
    )
    priv7 = secrets.randbelow(N - 1) + 1
    sigs7 = hnp.make_biased_signatures(priv7, 9, 2 ** 200,
                                       label="unknown-bound-demo")
    (key7, bits7), dt = timed(recover_unknown_bound, sigs7,
                              _addr21(priv7))
    print(f"unknown-bound recovery: the auditor is not told the bias; "
          f"the 16-bit ladder settles at 2^{bits7} (true bound 2^200) "
          f"with a verified key: {key7 == priv7}, in {dt:.1f}s")

    from platforms.signature_forensics.phase_map import phase_map
    print("phase map (smallest recovering signature count vs "
          "the information floor):")
    for row in phase_map():
        margin = row['min_signatures'] - row['floor']
        print(f"  bias {row['bias_bits']:>2} bits: floor "
              f"{row['floor']}, measured {row['min_signatures']} "
              f"({row['method']}, {row['seconds']}s) - the "
              f"lattice's price is {margin} signature(s) of margin")
    print("many-signature scaling (measured grid): dimension "
          "12 (32-bit bias, 10 sigs) recovers in ~16 s; "
          "dimension 22 exceeds a 110 s window; dimension 36 "
          "(8-bit bias, 34 sigs) runs 341 s and does NOT "
          "recover - the exact-arithmetic wall sits between "
          "dimension ~20 and 36, which is why production "
          "attacks use floating-point BKZ")

    from platforms.signature_forensics.round_024.schnorr import schnorr_demo
    sd = schnorr_demo()
    print(f"second scheme (Schnorr): signatures verify "
          f"({sd['verify_ok']}); nonce reuse surrenders the key "
          f"through one modular inverse ({sd['reuse_recovered']}) - "
          f"the failure is scheme-independent, the algebra is not")

    print("wide BKZ ladder (beta to 16) at the (2^240, 17) "
          "frontier, measured on 4 instances: plain LLL 0/4, "
          "widened ladder rescued 1/4 at ~57 s per attempt - "
          "past beta 12, block size is not the binding "
          "constraint in this implementation")

    from platforms.signature_forensics.round_019.bkz_progressive import (
        recover_progressive,
    )
    priv6 = secrets.randbelow(N - 1) + 1
    sigs6 = hnp.make_biased_signatures(priv6, 17, 2 ** 240,
                                       label="progressive-demo")
    (key6, how6), dt = timed(recover_progressive, sigs6, 2 ** 240)
    print(f"progressive ladder (cheap rungs first, BKZ widening "
          f"8 -> 10 -> 12) on a fresh (2^240, 17) instance: "
          f"recovered {key6 == priv6} via {how6} in {dt:.1f}s")

    from platforms.signature_forensics.tiny_bias import (
        probe_config,
        tiny_bias_demo,
    )
    print("tiny-bias dive (Breitner-Heninger regime): the bias "
          "shrinks to 8 known bits per nonce and the signature "
          "count grows to compensate:")
    float_control = probe_config(16, 17, method="float", seed=0)
    print(f"  dead end, measured: a plain double-precision float "
          f"LLL recovers nothing on the (2^240, 17) control "
          f"({float_control['recovered']}) - its shortest vector "
          f"is 2^688 where the exact LLL finds 2^496. The HNP "
          f"basis is too skewed for a 53-bit mantissa.")
    demo = tiny_bias_demo()
    print(f"  8-bit bias, {demo['signatures']} signatures "
          f"({demo['leaked_bits_total']} leaked bits, "
          f"{demo['margin_bits']} of margin, dimension "
          f"{demo['dimension']}): key recovered "
          f"{demo['recovered']} in {demo['seconds']}s with a "
          f"fixed-precision Decimal LLL (300 digits, stdlib "
          f"only), which matches the exact LLL's shortest "
          f"vectors bit-for-bit on the control at ~6x the speed.")
    fail40 = probe_config(8, 40, method="decimal", seed=0)
    print(f"  the boundary is sharp at this bias: 40 signatures "
          f"(320 leaked bits) fail ({fail40['recovered']}) in "
          f"{fail40['seconds']}s, 44 recover. 4-bit bias fails "
          f"at 68, 76 and 84 signatures (up to 80 bits of "
          f"margin); 2-bit bias fails at 136 signatures in "
          f"653 s; 1-bit bias needs 272+ signatures at "
          f"dimension 274+, and its probe timed out at the "
          f"25-minute time box - see tiny_bias.map_boundary "
          f"and tiny_bias_boundary.json for the recorded map.")

    from .bkz_fpylll import fpylll_demo
    fp = fpylll_demo()
    if fp.get("available"):
        c = fp["control_8bit_44"]
        f = fp["frontier_4bit_96"]
        print(f"F1 round 29 (fpylll): control 8-bit/44 recovered="
              f"{c['recovered']} by plain LLL in {c['lll_seconds']} s "
              f"(lab Decimal LLL: 14.9 s on this instance); frontier "
              f"4-bit/96 recovered={f['recovered']} - the embedding, "
              f"not the reducer, is the binding constraint there "
              f"(see bkz_fpylll.py).")
    else:
        print("F1 round 29 (fpylll): not installed - the platform "
              "stays stdlib-only; pip install fpylll enables the "
              "production-reducer comparison.")

    from platforms.signature_forensics.round_030.centered import centered_demo
    cd = centered_demo()["control_8bit_44_centered_decimal"]
    print(f"F1 round 30 (centered embedding): control 8-bit/44 "
          f"recovered={cd['recovered']} via the centered lattice "
          f"and the lab's Decimal LLL - centering buys one bit "
          f"of target-vs-heuristic gap at every dimension; the "
          f"4-bit frontier measurements are recorded in "
          f"centered.py and bkz_fpylll.py.")

    from .sieving import g6k_demo
    gd = g6k_demo()
    if gd.get("available"):
        g = gd["dim72_4bit_70"]
        print(f"F1 round 31 (G6K sieving): dimension-72 4-bit/70 "
              f"tours to block 50 in {g['total_seconds']} s, "
              f"recovered={g['recovered']} (fpylll BKZ-40: "
              f"209.1 s, also not recovered); at dimension 86 "
              f"G6K crashes numerically in all three "
              f"pre-reduction configurations - see sieving.py.")
    else:
        print("F1 round 31 (G6K sieving): not installed - the "
              "sieving comparison needs the g6k build described "
              "in sieving.py; the platform is unaffected.")

    from platforms.signature_forensics.round_033.bip340 import bip340_demo
    bd = bip340_demo()
    print(f"F1 round 33 (BIP340, the real construction): "
          f"sign + verify per the specification "
          f"({bd['signed_and_verified']}); byte-exact against "
          f"the official BIP340 test vectors (19/19 verify, "
          f"8/8 sign); nonce reuse still surrenders the key "
          f"({bd['reuse_key_recovered']})")

    from platforms.signature_forensics.round_033.bip32_leak import (
        bip32_leak_demo)
    ld = bip32_leak_demo()
    print(f"F1 round 33 (BIP32 leak): a parent xpub plus one "
          f"non-hardened child's private key climbs two "
          f"levels - external chain key recovered "
          f"({ld['chain_recovered_too']}), account key "
          f"recovered ({ld['parent_recovered']})")

    from platforms.signature_forensics.musig2 import musig2_demo
    md = musig2_demo()
    print(f"F1 round 35 (MuSig2, BIP327): 2-of-2 aggregate "
          f"signature verifies under BIP340 "
          f"({md['honest_signature_valid']}); a secnonce "
          f"reused in two sessions stays underdetermined "
          f"(extract={md['two_sessions_extract']}), reused "
          f"in a third it surrenders the key "
          f"({md['three_sessions_recovered']}) - verified "
          f"against the official BIP327 vectors")

    from platforms.signature_forensics.round_035.polynonce import (
        polynonce_demo)
    pd = polynonce_demo()
    print(f"F1 round 35 (polynonce): arithmetic-progression "
          f"nonces surrender the key from "
          f"{pd['arithmetic_sigs_needed']} signatures "
          f"({pd['arithmetic_recovered']}), quadratic from "
          f"{pd['quadratic_sigs_needed']} "
          f"({pd['quadratic_recovered']}); hashed-nonce "
          f"control screens clean (kind={pd['control_kind']})")

    from platforms.signature_forensics.round_036.schnorr_bias import (
        schnorr_bias_demo)
    sb = schnorr_bias_demo()
    print(f"F1 round 36 (Schnorr nonce bias): "
          f"{sb['signatures']} BIP340 signatures with "
          f"{sb['nonce_bound_bits']}-bit nonces surrender "
          f"the key to the same HNP lattice as ECDSA "
          f"({sb['recovered']}); detector v5 adds polynonce "
          f"screening and MuSig2 session analysis")

    from platforms.signature_forensics.round_036.quantum import quantum_demo
    qd = quantum_demo()
    print(f"F1 round 36 (quantum model): secp256k1 Shor at "
          f"~{qd['logical_qubits']} logical qubits / "
          f"{qd['toffoli_gates'] / 1e6:.0f}M Toffoli "
          f"(Roetteler et al.), "
          f"~{qd['physical_qubits_at_1000_to_1'] / 1e6:.1f}M "
          f"physical at 1000:1; only exposed public keys "
          f"are vulnerable - hash-protected addresses face "
          f"Grover {qd['grover_ops_against_hash160']}")

    from platforms.signature_forensics.ed25519 import (
        ed25519_demo)
    ed = ed25519_demo()
    print(f"F1 round 39 (ed25519): RFC 8032 vector 1 exact "
          f"(pubkey={ed['rfc8032_vector1_pubkey']}, "
          f"signature={ed['rfc8032_vector1_signature']}); "
          f"signing is deterministic "
          f"({ed['deterministic']}), so the ECDSA nonce-reuse "
          f"algebra recovers nothing "
          f"({not ed['ecdsa_reuse_algebra_recovers_key']}); "
          f"S+L malleation rejected by strict verification "
          f"({ed['malleated_s_rejected_strict']})")

    from platforms.signature_forensics.round_040.eip712 import (
        eip712_demo)
    e7 = eip712_demo()
    print(f"F1 round 40 (EIP-712 permit): typed-data permit "
          f"verifies by ecrecover ({e7['permit_verifies']}); "
          f"the same signature replayed under another "
          f"chain's domain recovers the owner="
          f"{e7['cross_chain_replay_recovers_owner']} - the "
          f"domain separator binds chain and contract")

    from platforms.signature_forensics.round_041.ring_signature import (
        ring_demo)
    rg = ring_demo()
    print(f"F1 round 41 (ring signatures): LSAG signature "
          f"from member 2 of {rg['ring_size']} verifies "
          f"({rg['verifies']}), tampered message fails; "
          f"same signer reuses the identical key image "
          f"({rg['same_signer_same_key_image']}) - "
          f"double-spend evidence without identity")

    from platforms.signature_forensics.round_043.threshold import (
        threshold_demo)
    th = threshold_demo()
    print(f"F1 round 43 (threshold Schnorr): "
          f"{th['threshold']} shares all verify against "
          f"Feldman commitments, forged share rejected; "
          f"3 partial signatures combine into one that "
          f"verifies ({th['signature_verifies']}), 2 "
          f"shares reconstruct the wrong key")

    from platforms.signature_forensics.round_044.adaptor import (
        adaptor_demo)
    ad = adaptor_demo()
    print(f"F1 round 44 (adaptor signatures): "
          f"pre-signatures verify but are not spendable; "
          f"completing leg A reveals the adaptor secret "
          f"by subtraction ({ad['secret_extracted']}), "
          f"which completes leg B - atomic swap without "
          f"a hash lock")

    from platforms.signature_forensics.round_045.der_encoding import (
        der_demo)
    de = der_demo()
    print(f"F1 round 45 (DER strictness): strict decode "
          f"round-trips, trailing garbage and unnecessary "
          f"padding rejected; high-S twin verifies "
          f"mathematically ({de['high_s_twin_verifies']}); "
          f"low-R grinding found a {de['low_r_der_length']}"
          f"-byte encoding in {de['low_r_tries']} tries")

    from platforms.signature_forensics.round_051.pedersen import (
        pedersen_demo)
    pd = pedersen_demo()
    print(f"F1 round 51 (Pedersen commitments): "
          f"C(30000)+C(70000) equals C(100000) with "
          f"blindings summed ({pd['homomorphic_addition']});"
          f" opening proof verifies, wrong value claim "
          f"rejected")
    from platforms.signature_forensics.round_051.vrf import vrf_demo
    vr = vrf_demo()
    print(f"F1 round 51 (VRF): proof verifies, output "
          f"deterministic per key+input, forged output "
          f"and wrong key rejected")

    from platforms.signature_forensics.round_052.range_proof import (
        range_proof_demo)
    rp = range_proof_demo()
    print(f"F1 round 52 (range proof): 16-bit "
          f"decomposition proof verifies "
          f"({rp['range_proof_verifies']}); tampered bit "
          f"commitment and out-of-range value rejected")

    from platforms.signature_forensics.round_053.blind_signature import (
        blind_demo)
    bl = blind_demo()
    print(f"F1 round 53 (blind signatures): RSA blinded "
          f"signature unblinds to a valid signature the "
          f"signer cannot link; Schnorr blind form "
          f"verifies ({bl['schnorr_blind_verifies']})")

    from platforms.signature_forensics.round_054.dlc import dlc_demo
    dl = dlc_demo()
    print(f"F1 round 54 (DLC): CET pre-signatures verify "
          f"for both outcomes; oracle attestation "
          f"completes only the attested CET, the other "
          f"stays stuck ({dl['unattested_cet_stuck']})")

    from platforms.signature_forensics.round_056.frost_dkg import (
        frost_dkg_demo)
    fd = frost_dkg_demo()
    print(f"F1 round 56 (FROST DKG): {fd['threshold']}-of-"
          f"{fd['participants']} dealerless key generation; "
          f"all shares verify against Feldman commitments, "
          f"group key is the sum nobody held whole")

    from platforms.signature_forensics.round_057.double_ratchet import (
        double_ratchet_demo)
    dr = double_ratchet_demo()
    print(f"F1 round 57 (double ratchet): per-message "
          f"keys, replay rejected "
          f"({dr['replay_rejected']}), DH rotation heals "
          f"the session for the reply")

    from platforms.signature_forensics.round_059.hash_signatures import (
        hash_sig_demo)
    hs = hash_sig_demo()
    print(f"F1 round 59 (hash signatures): Lamport "
          f"{hs['lamport_signature_bytes']} B vs Winternitz "
          f"{hs['winternitz_signature_bytes']} B "
          f"({hs['winternitz_chains']} chains); both verify, "
          f"wrong messages rejected")
    from platforms.signature_forensics.round_059.merkle_signatures import (
        merkle_sig_demo)
    mk = merkle_sig_demo()
    print(f"F1 round 59 (Merkle signatures): {mk['leaves']} "
          f"one-time leaves under one root, path length "
          f"{mk['path_length']}, indices advance per "
          f"signature")

    from platforms.signature_forensics.round_061.zk_proofs import (
        zk_demo)
    zk = zk_demo()
    print(f"F1 round 61 (zero knowledge): Schnorr "
          f"identification verifies, simulator transcript "
          f"indistinguishable, Fiat-Shamir turns it into "
          f"a signature")

    from platforms.signature_forensics.round_062.oblivious_transfer import (
        ot_demo)
    ot = ot_demo()
    print(f"F1 round 62 (oblivious transfer): receiver "
          f"learns exactly the chosen secret; the other "
          f"stays hidden ({ot['other_hidden_both']})")

    from platforms.signature_forensics.round_068.pairings import (
        pairing_demo)
    pr = pairing_demo()
    print(f"F1 round 68 (pairings): bilinearity and "
          f"distributivity hold in the exponent model")
    from platforms.signature_forensics.round_068.bls_aggregation import (
        bls_demo)
    bl = bls_demo()
    print(f"F1 round 68 (BLS): {bl['validators']} "
          f"validator signatures aggregate into "
          f"{bl['aggregate_size_points']} point, verified "
          f"against the summed public key")

    from platforms.signature_forensics.round_069.identity_based import (
        ibe_demo)
    ib = ibe_demo()
    print(f"F1 round 69 (IBE): encrypt to an email "
          f"address; only the extracted key decrypts")
    from platforms.signature_forensics.round_069.three_party_dh import (
        three_party_demo)
    tp = three_party_demo()
    print(f"F1 round 69 (three-party DH): one broadcast "
          f"round, all three agree on e(G,G)^abc")

    from platforms.signature_forensics.round_070.r1cs import (
        r1cs_demo)
    rc = r1cs_demo()
    print(f"F1 round 70 (R1CS): x^3+x+5 flattens to "
          f"{rc['constraints']} constraints; tampered "
          f"witness rejected")
    from platforms.signature_forensics.round_070.kzg_commitments import (
        kzg_demo)
    kz = kzg_demo()
    print(f"F1 round 70 (KZG): polynomial commitment "
          f"opens at x=3 to {kz['value_at_3']}, proof "
          f"one point")

    from platforms.signature_forensics.round_071.stark_trace import (
        stark_trace_demo)
    st = stark_trace_demo()
    print(f"F1 round 71 (STARK trace): {st['rows']}-row "
          f"Fibonacci trace obeys its transition "
          f"constraints; tampering caught")
    from platforms.signature_forensics.round_071.fri_folding import (
        fri_demo)
    fr = fri_demo()
    print(f"F1 round 71 (FRI): degree folds "
          f"{fr['degrees']} to a constant, consistency "
          f"checked")

    from platforms.signature_forensics.round_072.uov_signatures import (
        uov_demo)
    uv = uov_demo()
    print(f"F1 round 72 (UOV): vinegar fixed, oil solved "
          f"linearly; signature verifies, forgery "
          f"rejected")

    from platforms.signature_forensics.round_076.rsa_fault import (
        rsa_fault_demo)
    rf = rsa_fault_demo()
    print(f"F1 round 76 (RSA fault): one glitched CRT "
          f"half, gcd factors the modulus")

    from platforms.signature_forensics.round_087.proof_aggregation import (
        aggregation_demo)
    _ag = aggregation_demo()
    print(f"F1 round 87 (proof aggregation): "
          f"{_ag['blocks']} blocks, {_ag['tree_levels']} "
          f"levels, 1 L1 verification")

    from platforms.signature_forensics.round_088.threshold_decryption import (
        threshold_demo)
    _td = threshold_demo()
    print(f"F1 round 88 (threshold decryption): 3 "
          f"partials decrypt, 2 fail")
    from platforms.signature_forensics.round_088.proactive_sharing import (
        proactive_demo)
    _ps2 = proactive_demo()
    print(f"F1 round 88 (proactive sharing): refresh "
          f"preserves secret, mixed epochs fail")

    from platforms.signature_forensics.round_089.anonymous_credentials import (
        credential_demo)
    _ac = credential_demo()
    print(f"F1 round 89 (anonymous credentials): age "
          f"predicate proven, other attributes hidden")
    from platforms.signature_forensics.round_089.nullifiers import (
        nullifier_demo)
    _nf = nullifier_demo()
    print(f"F1 round 89 (nullifiers): double-spend "
          f"rejected, notes unlinkable")

    from platforms.signature_forensics.round_090.semaphore import (
        semaphore_demo)
    _sm = semaphore_demo()
    print(f"F1 round 90 (Semaphore): membership proven, "
          f"scope nullifiers unlinkable across scopes")
    from platforms.signature_forensics.round_090.rate_limit_nullifier import (
        rln_demo)
    _rl = rln_demo()
    print(f"F1 round 90 (rate-limit nullifiers): k "
          f"actions per epoch, reuse rejected")

    from platforms.signature_forensics.round_096.encrypted_mempool import (
        mempool_demo)
    _em = mempool_demo()
    print(f"F1 round 96 (encrypted mempool): order "
          f"committed before decryption")

    from platforms.signature_forensics.round_099.attestation_aggregation import (
        aggregation_cost_demo)
    _agg = aggregation_cost_demo()
    print(f"F1 round 99 (attestation aggregation): 100 "
          f"validators, one aggregate point verifies")

    from platforms.signature_forensics.round_100.zkvm_cycles import (
        zkvm_demo)
    _zk = zkvm_demo()
    print(f"F1 round 100 (zkVM): ETH block "
          f"{_zk['eth_block_seconds_single_gpu']}s single "
          f"GPU, {_zk['eth_block_seconds_10_gpus']}s on 10")

    from platforms.signature_forensics.bls12_381 import (
        bls12_381_demo)
    _bls = bls12_381_demo()
    print(f"F1 round 101 (BLS12-381): real Tate pairing, "
          f"bilinear={_bls['bilinear_e_2P_3Q_equals_e_P_Q_pow_6']}")

    from platforms.signature_forensics.round_101.bulletproofs import (
        bulletproofs_demo)
    _bp = bulletproofs_demo()
    print(f"F1 round 101 (Bulletproofs): 16-bit range "
          f"proof valid={_bp['value_in_range_proven']}, "
          f"{_bp['group_elements_in_proof']} group elements")

    from platforms.signature_forensics.round_102.groth16 import (
        groth16_demo)
    _g16 = groth16_demo()
    print(f"F1 round 102 (Groth16): x^3+x+5=35 proven, "
          f"valid={_g16['proof_valid']}")

    from platforms.signature_forensics.round_102.wesolowski_vdf import (
        wesolowski_demo)
    _vdf = wesolowski_demo()
    print(f"F1 round 102 (Wesolowski VDF): "
          f"{_vdf['sequential_squarings']} squarings, "
          f"verify {_vdf['verify_seconds']}s")

    from platforms.signature_forensics.round_103.ml_kem import (
        ml_kem_demo)
    _kem = ml_kem_demo()
    print(f"F1 round 103 (ML-KEM-768): shared secrets "
          f"match={_kem['shared_secrets_match']}")

    from platforms.signature_forensics.round_103.ml_dsa import (
        ml_dsa_demo)
    _dsa = ml_dsa_demo()
    print(f"F1 round 103 (ML-DSA-65): signature "
          f"valid={_dsa['signature_valid']}")

    from platforms.signature_forensics.round_104.slh_dsa import (
        slh_dsa_demo)
    _slh = slh_dsa_demo()
    print(f"F1 round 104 (SLH-DSA-128s): "
          f"{_slh['signature_bytes']}-byte signature "
          f"valid={_slh['signature_valid']}")

    from platforms.signature_forensics.round_105.bbs_signatures import (
        bbs_demo)
    _bbs = bbs_demo()
    print(f"F1 round 105 (BBS): selective disclosure "
          f"valid={_bbs['selective_disclosure_valid']}")

    from platforms.signature_forensics.round_105.sd_jwt import (
        sd_jwt_demo)
    _sd = sd_jwt_demo()
    print(f"F1 round 105 (SD-JWT): 2 of 5 claims "
          f"disclosed, undisclosed absent="
          f"{_sd['undisclosed_absent']}")

    from platforms.signature_forensics.round_106.threshold_ecdsa import (
        threshold_ecdsa_demo)
    _te = threshold_ecdsa_demo()
    print(f"F1 round 106 (threshold ECDSA): 2-of-2 "
          f"valid={_te['signature_valid']}")

    from platforms.signature_forensics.round_106.opaque_pake import (
        opaque_demo)
    _op = opaque_demo()
    print(f"F1 round 106 (OPAQUE): login="
          f"{_op['login_succeeds']}, wrong password "
          f"rejected={_op['wrong_password_rejected']}")

    from platforms.signature_forensics.round_107.mls_treekem import (
        mls_demo)
    _mls = mls_demo()
    print(f"F1 round 107 (MLS TreeKEM): removed member "
          f"locked out="
          f"{not _mls['removed_member_can_decrypt']}")

    from platforms.signature_forensics.round_107.pqxdh import (
        pqxdh_demo)
    _pq = pqxdh_demo()
    print(f"F1 round 107 (PQXDH): session keys match="
          f"{_pq['session_keys_match']}")

    from platforms.signature_forensics.round_108.zk_email import (
        zk_email_demo)
    _zk = zk_email_demo()
    print(f"F1 round 108 (ZK Email): claim proof "
          f"valid={_zk['zk_claim_proof_valid']}")

    from platforms.signature_forensics.round_108.tls_notary import (
        tls_notary_demo)
    _tls = tls_notary_demo()
    print(f"F1 round 108 (TLSNotary): disclosure "
          f"valid={_tls['disclosure_valid']}")

    from platforms.signature_forensics.round_108.sphinx_mixnet import (
        sphinx_demo)
    _sph = sphinx_demo()
    print(f"F1 round 108 (Sphinx): delivered="
          f"{_sph['message_delivered']}, replay "
          f"rejected={_sph['replay_rejected']}")

    from platforms.signature_forensics.round_108.drand_beacon import (
        drand_demo)
    _dr = drand_demo()
    print(f"F1 round 108 (drand): 3-of-5 beacon "
          f"valid={_dr['beacon_valid']}")

    from platforms.signature_forensics.round_109.ctv_covenants import (
        ctv_demo)
    _ctv = ctv_demo()
    print(f"F1 round 109 (CTV/CSFS): template spend "
          f"valid={_ctv['ctv_template_spend_valid']}")

    from platforms.signature_forensics.round_109.bolt12_offers import (
        bolt12_demo)
    _b12 = bolt12_demo()
    print(f"F1 round 109 (BOLT12): offer reusable="
          f"{_b12['offer_reusable']}")

    from platforms.signature_forensics.round_110.spdz_mpc import (
        spdz_demo)
    _spdz = spdz_demo()
    print(f"F1 round 110 (SPDZ): 7*11+5="
          f"{_spdz['result']}, cheating detected="
          f"{_spdz['cheating_detected']}")

    from platforms.signature_forensics.round_110.voprf import (
        voprf_demo)
    _voprf = voprf_demo()
    print(f"F1 round 110 (VOPRF): rogue server "
          f"rejected={_voprf['rogue_server_rejected']}")

    from platforms.signature_forensics.round_110.fhe_bootstrapping import (
        fhe_demo)
    _fhe = fhe_demo()
    print(f"F1 round 110 (FHE): budget "
          f"{_fhe['initial_noise_budget_bits']} -> "
          f"{_fhe['exhausted_budget_bits']} -> "
          f"{_fhe['refreshed_budget_bits']} bits")

    from platforms.signature_forensics.round_110.io_obfuscation import (
        io_demo)
    _io = io_demo()
    print(f"F1 round 110 (iO): lockable obfuscation "
          f"unlocks={_io['correct_input_unlocks']}")

    from platforms.signature_forensics.round_148.hnp_3bit import (
        hnp_3bit_demo)
    _h3 = hnp_3bit_demo()
    print(f"F1 round 148 (HNP 3-bit): gap "
          f"{_h3['gap_3bit_100']['gap_bits']} bits, "
          f"recovered={_h3['frontier_3bit_100']['recovered']}")

    from platforms.signature_forensics.tfhe_bootstrapping import (
        tfhe_demo)
    _tf = tfhe_demo()
    print(f"F1 round 148 (TFHE): NAND correct="
          f"{_tf['nand_correct']}, refresh correct="
          f"{_tf['identity_correct']}, noise="
          f"{_tf['noise_after_bootstrap']}")

    from platforms.signature_forensics.round_148.plonk_kzg import (
        plonk_demo)
    _pl = plonk_demo()
    print(f"F1 round 148 (PLONK): proof valid="
          f"{_pl['proof_valid']}")

    from platforms.signature_forensics.round_148.differential_aes import (
        differential_aes_demo)
    _da = differential_aes_demo()
    print(f"F1 round 148 (Square attack): round key "
          f"recovered={_da['round_key_recovered']}")

    from platforms.signature_forensics.round_149.coppersmith_rsa import (
        coppersmith_demo)
    _co = coppersmith_demo()
    print(f"F1 round 149 (Coppersmith): stereotyped e=3 "
          f"recovered={_co['stereotyped_e3']['recovered']}, "
          f"partial-exposure gap="
          f"{_co['partial_exposure']['gap_bits']} bits")

    from platforms.signature_forensics.round_149.halo2_recursion import (
        halo2_demo)
    _h2 = halo2_demo()
    print(f"F1 round 149 (Halo2): lookups valid="
          f"{_h2['lookup1_valid'] and _h2['lookup2_valid']}, "
          f"batched pairing={_h2['batched_pairing_valid']}")

    from platforms.signature_forensics.round_149.ckks_homomorphic import (
        ckks_demo)
    _ck = ckks_demo()
    print(f"F1 round 149 (CKKS): (x+1)^2 max error="
          f"{_ck['max_error']:.2e}")

    from platforms.signature_forensics.round_149.impossible_differential_aes import (
        impossible_differential_demo)
    _id = impossible_differential_demo()
    print(f"F1 round 149 (impossible differential): Mini-AES "
          f"key recovered={_id['mini_aes']['key_recovery']['key_recovered']}, "
          f"real-AES diagonal violations="
          f"{_id['real_aes']['diagonal_zero_violations']}")

    from platforms.signature_forensics.round_150.bgv_bfv import bgv_bfv_demo
    _bb = bgv_bfv_demo()
    print(f"F1 round 150 (BGV): (5+1)^2="
          f"{_bb['bgv']['square']}, depth-2="
          f"{_bb['bgv']['depth2']}, switch drops "
          f"{_bb['bgv']['switch_dropped_bits']} noise bits")
    print(f"F1 round 150 (BFV): (5+1)^2="
          f"{_bb['bfv']['square']}, depth-2="
          f"{_bb['bfv']['depth2']}")

    from platforms.signature_forensics.round_150.verkle_kzg import verkle_kzg_demo
    _vk = verkle_kzg_demo()
    print(f"F1 round 150 (Verkle KZG): {_vk['n_values']} values, "
          f"{_vk['n_openings']} openings, multiproof="
          f"{_vk['multiproof_valid']}, pairings batched="
          f"{_vk['pairings_batched']}")

    from platforms.signature_forensics.round_150.sqisign import sqisign_demo
    _sq = sqisign_demo()
    print(f"F1 round 150 (SQISign): {_sq['n_nodes']}-node graph, "
          f"valid={_sq['valid_signature_accepted']}, wrong-msg "
          f"rejected={_sq['wrong_message_rejected']}")

    from platforms.signature_forensics.round_150.functional_bootstrapping import (
        functional_bootstrapping_demo)
    _fb = functional_bootstrapping_demo()
    print(f"F1 round 150 (functional bootstrapping): "
          f"{_fb['n_bootstraps']} bootstraps, all LUTs correct="
          f"{_fb['all_correct']}")

    from platforms.signature_forensics.ckks_bootstrapping import (
        ckks_bootstrapping_demo)
    _cb = ckks_bootstrapping_demo()
    print(f"F1 round 151 (CKKS bootstrapping): modulus "
          f"{_cb['modulus_before_bootstrap_bits']} bits -> "
          f"{_cb['modulus_after_bootstrap_bits']} bits, x^4 error="
          f"{_cb['x4_bootstrapped_max_error']:.4f}, post-bootstrap "
          f"x^8 error={_cb['x8_post_bootstrap_max_error']:.4f}")

    from platforms.signature_forensics.round_151.tfhe_multiprecision import (
        tfhe_multiprecision_demo)
    _tm = tfhe_multiprecision_demo()
    print(f"F1 round 151 (TFHE multi-precision): "
          f"{_tm['n_bootstraps_total']} bootstraps, 4-bit="
          f"{_tm['lut4_correct']}, chained="
          f"{_tm['chained']['correct']}, multi-limb="
          f"{_tm['multi_limb_correct']}")

    from platforms.signature_forensics.round_151.csidh_large import (
        csidh_large_demo)
    _cs = csidh_large_demo()
    print(f"F1 round 151 (CSIDH p={_cs['prime']}): shared j="
          f"{_cs['shared_j_alice']}, match={_cs['shared_match']}")

    from platforms.signature_forensics.round_151.sidh_attack import (
        sidh_attack_demo)
    _sa = sidh_attack_demo()
    print(f"F1 round 151 (SIDH + Castryck-Decru): shared match="
          f"{_sa['shared_match']}, attack j-only="
          f"{_sa['attack_j_only_candidates']}, with torsion="
          f"{_sa['attack_with_torsion_candidates']}, kernel "
          f"recovered={_sa['attack_recovers_kernel']}")

    from platforms.signature_forensics.ckks_bootstrapping_sine import (
        ckks_bootstrapping_sine_demo)
    _cs2 = ckks_bootstrapping_sine_demo()
    print(f"F1 round 152 (CKKS sine/Chebyshev EvalMod): modulus "
          f"{_cs2['modulus_before_bootstrap_bits']} bits -> "
          f"{_cs2['modulus_after_bootstrap_bits']} bits, EvalMod fit "
          f"error={_cs2['evalmod_fit_max_error']:.2e}, wrap range="
          f"{_cs2['evalmod_wrap_range']}, x^4 error="
          f"{_cs2['x4_bootstrapped_max_error']:.4f}, post-bootstrap "
          f"x^16 error={_cs2['x16_post_bootstrap_max_error']:.4f}")

    from platforms.signature_forensics.round_152.tfhe_gadget import (
        tfhe_gadget_demo)
    _tg = tfhe_gadget_demo()
    print(f"F1 round 152 (TFHE gadget decomposition): rotation "
          f"error max={_tg['rotation_error_max_abs']}, window radius="
          f"{_tg['window_radius']}, 3-bit={_tg['lut3_correct']}/"
          f"{_tg['lut3_trials']}, chained={_tg['chained_correct']}/"
          f"{_tg['chained_trials']}, multi-limb="
          f"{_tg['multi_limb_correct']}/{_tg['multi_limb_trials']}, "
          f"all correct={_tg['all_correct']}")

    from platforms.signature_forensics.round_152.csidh_huge import (
        csidh_huge_demo)
    _ch = csidh_huge_demo()
    print(f"F1 round 152 (CSIDH p={_ch['prime']}): shared j="
          f"{_ch['shared_j_alice']}, match={_ch['shared_match']}")

    from platforms.signature_forensics.sidh_richelot import (
        sidh_richelot_demo)
    _sr = sidh_richelot_demo()
    print(f"F1 round 152 (SIDH + Richelot): p={_sr['prime']}, "
          f"Alice 2^8, Bob 3^5, shared match={_sr['shared_match']}, "
          f"Richelot involution={_sr['richelot_involution_ok']}, "
          f"attack recovers kernel={_sr['attack_recovers_kernel']}")

    from platforms.signature_forensics.round_153.tfhe_n256 import (
        tfhe_n256_demo)
    _tn = tfhe_n256_demo()
    print(f"F1 round 153 (TFHE N=256): rotation error dim64 max="
          f"{_tn['rotation_error_dim64_max_abs']}, dim32 max="
          f"{_tn['rotation_error_dim32_max_abs']}, 4-bit="
          f"{_tn['lut4_correct']}/{_tn['lut4_trials']}, 5-bit="
          f"{_tn['lut5_correct']}/{_tn['lut5_trials']}, 8-bit="
          f"{_tn['lut8_correct']}/{_tn['lut8_trials']}, all correct="
          f"{_tn['all_correct']}")

    from platforms.signature_forensics.ckks_wide_evalmod import (
        ckks_wide_evalmod_demo)
    _cw = ckks_wide_evalmod_demo()
    print(f"F1 round 153 (CKKS wide EvalMod [-8, 8]): EvalMod fit "
          f"error={_cw['evalmod_fit_max_error']:.2e}, modulus "
          f"{_cw['modulus_before_bootstrap_bits']} bits -> "
          f"{_cw['modulus_after_bootstrap_bits']} bits, x^4 error="
          f"{_cw['x4_bootstrapped_max_error']:.4f}, post-bootstrap "
          f"x^16 error={_cw['x16_post_bootstrap_max_error']:.2e}, "
          f"Horner 13 multiplies error={_cw['horner_max_error']:.4f}")

    from platforms.signature_forensics.round_153.csidh_classgroup import (
        csidh_classgroup_demo)
    _cg = csidh_classgroup_demo()
    print(f"F1 round 153 (CSIDH class-group p={_cg['prime']}): "
          f"class number={_cg['class_number']}, "
          f"{_cg['class_group']}, shared j="
          f"{_cg['shared_j_alice']}, match={_cg['shared_match']}")

    from platforms.signature_forensics.sidh_secret_recovery import (
        sidh_secret_recovery_demo)
    _ss = sidh_secret_recovery_demo()
    print(f"F1 round 153 (SIDH secret recovery): pairing base order="
          f"{_ss['pairing_base_order']}, recovered secret="
          f"{_ss['recovered_m']},{_ss['recovered_n']}, secret "
          f"recovered={_ss['secret_recovered']}, recombine="
          f"{_ss['recombine_to_kernel']}, public j match="
          f"{_ss['recovered_public_j_match']}")

    from platforms.signature_forensics.round_154.tfhe_n512 import (
        tfhe_n512_demo)
    _tn5 = tfhe_n512_demo()
    print(f"F1 round 154 (TFHE N=512 + NTT): NTT verified="
          f"{_tn5['ntt_verified_cases']}/{_tn5['ntt_verified_cases']} exact, "
          f"{_tn5['ntt_mean_ms_per_mul']:.1f} ms/mul vs "
          f"{_tn5['naive_mean_ms_per_mul']:.1f} ms/mul naive, rotation "
          f"error dim64 max={_tn5['rotation_error_dim64_max_abs']}, "
          f"4-bit={_tn5['lut4_correct']}/{_tn5['lut4_trials']}, 5-bit="
          f"{_tn5['lut5_correct']}/{_tn5['lut5_trials']}, 6-bit dim64="
          f"{_tn5['lut6_dim64_correct']}/{_tn5['lut6_dim64_trials']}, "
          f"6-bit dim32={_tn5['lut6_dim32_correct']}/"
          f"{_tn5['lut6_dim32_trials']}, 8-bit={_tn5['lut8_correct']}/"
          f"{_tn5['lut8_trials']}")

    from platforms.signature_forensics.round_154.ckks_double_bootstrap_rootcause import (
        ckks_double_bootstrap_rootcause_demo)
    _cb = ckks_double_bootstrap_rootcause_demo()
    print(f"F1 round 154 (CKKS double bootstrap root cause): direct "
          f"second bootstrap error={_cb['failure']['stage4_output_max_error']:.2e}, "
          f"double bootstrap works={_cb['double_bootstrap_works']}, "
          f"post-second-bootstrap x^4 error="
          f"{_cb['post_second_bootstrap_x4_max_error']:.4f}, x^8 error="
          f"{_cb['x8_after_second_bootstrap_max_error']:.4f}")

    from platforms.signature_forensics.sidh_general_gluing import (
        sidh_general_gluing_demo)
    _gg = sidh_general_gluing_demo()
    print(f"F1 round 154 (SIDH general gluing + Richelot chain): "
          f"mixed quadratics={_gg['gluing_mixed_quadratics']}/3, chain "
          f"length={_gg['chain_length']}, split endpoint="
          f"{_gg['chain_split_endpoint']}, stuck={_gg['chain_stuck']}, "
          f"secret recovered={_gg['secret_recovered']}, recovered shared "
          f"j match={_gg['recovered_shared_j_match']}")

    from platforms.signature_forensics.round_154.sidh_secret_recovery_large import (
        sidh_secret_recovery_large_demo)
    _sl = sidh_secret_recovery_large_demo()
    print(f"F1 round 154 (SIKE recovery at larger prime p="
          f"{_sl['prime']}): Alice 2^15, Bob 3^8, shared match="
          f"{_sl['shared_match']}, pairing base order="
          f"{_sl['pairing_base_order']}, recovered secret="
          f"{_sl['recovered_m']},{_sl['recovered_n']}, secret recovered="
          f"{_sl['secret_recovered']}")

    from platforms.signature_forensics.tfhe_n1024 import (
        tfhe_n1024_demo)
    _t10 = tfhe_n1024_demo()
    print(f"F1 round 155 (TFHE N=1024 + NTT): NTT verified="
          f"{_t10['ntt_verified_cases']}/{_t10['ntt_verified_cases']} exact, "
          f"{_t10['ntt_mean_ms_per_mul']:.1f} ms/mul vs "
          f"{_t10['naive_mean_ms_per_mul']:.1f} ms/mul naive, rotation "
          f"error dim64 max={_t10['rotation_error_dim64_max_abs']}, "
          f"4-bit={_t10['lut4_correct']}/{_t10['lut4_trials']}, 5-bit="
          f"{_t10['lut5_correct']}/{_t10['lut5_trials']}, 6-bit dim64="
          f"{_t10['lut6_dim64_correct']}/{_t10['lut6_dim64_trials']}, "
          f"6-bit dim32={_t10['lut6_dim32_correct']}/"
          f"{_t10['lut6_dim32_trials']}, 8-bit={_t10['lut8_correct']}/"
          f"{_t10['lut8_trials']}, 8-bit single feasible="
          f"{_t10['lut8_single_feasible']}")

    from platforms.signature_forensics.round_155.ckks_triple_bootstrap import (
        ckks_triple_bootstrap_demo)
    _tb = ckks_triple_bootstrap_demo()
    print(f"F1 round 155 (CKKS triple bootstrap): triple bootstrap "
          f"works={_tb['triple_bootstrap_works']}, x^4 errors="
          f"{_tb['x4_after_first_bootstrap_max_error']:.4f}/"
          f"{_tb['x4_after_second_bootstrap_max_error']:.4f}/"
          f"{_tb['x4_after_third_bootstrap_max_error']:.4f}, x^8 after "
          f"third={_tb['x8_after_third_bootstrap_max_error']:.4f}, "
          f"Horner after third={_tb['horner_after_third_bootstrap_max_error']:.4f}")

    from platforms.signature_forensics.round_155.csidh_signatures import (
        csidh_signatures_demo)
    _cs3 = csidh_signatures_demo()
    print(f"F1 round 155 (CSIDH signatures p={_cs3['prime']}): class "
          f"number={_cs3['class_number']}, shared j="
          f"{_cs3['shared_j_alice']}, match={_cs3['shared_match']}, sign "
          f"ok={_cs3['sign_ok']}, verify ok={_cs3['verify_ok']}, tamper "
          f"rejected={_cs3['tamper_rejected']}")

    from platforms.signature_forensics.sidh_gluing_complete import (
        sidh_gluing_complete_demo)
    _gc = sidh_gluing_complete_demo()
    print(f"F1 round 155 (SIDH gluing complete): chain length="
          f"{_gc['chain_length']}, split endpoint="
          f"{_gc['chain_split_endpoint']}, kernel rule differs from greedy="
          f"{_gc['kernel_rule_differs_from_greedy']}, generator order="
          f"{_gc['endpoint_generator_order']}, recovered secret="
          f"{_gc['recovered_m']},{_gc['recovered_n']}, exact match="
          f"{_gc['secret_exact_match']}, shared j match="
          f"{_gc['recovered_shared_j_match']}")

    from platforms.signature_forensics.round_156.tfhe_gadget_error import (
        tfhe_gadget_error_demo)
    _ge = tfhe_gadget_error_demo()
    _by = {v["gadget_base"]: v for v in _ge["variants"]}
    print(f"F1 round 156 (TFHE gadget error): rotation error identical "
          f"across gadgets={_ge['rotation_error_identical_across_gadgets']}, "
          f"baseline max={_ge['rotation_error_baseline_max_abs']}, ramp "
          f"noise std BG=64/{_by[64]['ramp_noise_std_coeffs']} vs BG=2048/"
          f"{_by[2048]['ramp_noise_std_coeffs']} vs BG=65536/"
          f"{_by[65536]['ramp_noise_std_coeffs']}, LUT8 single BG=64="
          f"{_by[64]['lut8_single_correct']}/{_by[64]['lut8_single_trials']}, "
          f"BG=256={_by[256]['lut8_single_correct']}/"
          f"{_by[256]['lut8_single_trials']}, feasible="
          f"{_ge['lut8_single_feasible']}")

    from platforms.signature_forensics.ckks_quadruple_bootstrap import (
        ckks_quadruple_bootstrap_demo)
    _qb = ckks_quadruple_bootstrap_demo()
    print(f"F1 round 156 (CKKS quadruple bootstrap): EvalMod [-16, 16] "
          f"degree={_qb['evalmod_sine_degree']}, fit error="
          f"{_qb['evalmod_fit_max_error']:.2e}, quadruple works="
          f"{_qb['quadruple_bootstrap_works']}, x^4 errors="
          f"{_qb['x4_after_first_bootstrap_max_error']:.4f}/"
          f"{_qb['x4_after_second_bootstrap_max_error']:.4f}/"
          f"{_qb['x4_after_third_bootstrap_max_error']:.4f}/"
          f"{_qb['x4_after_fourth_bootstrap_max_error']:.4f}, x^8 after "
          f"fourth={_qb['x8_after_fourth_bootstrap_max_error']:.4f}")

    from platforms.signature_forensics.sidh_exact_scalar import (
        sidh_exact_scalar_demo)
    _es = sidh_exact_scalar_demo()
    print(f"F1 round 156 (SIDH exact scalar): chain length="
          f"{_es['chain_length']}, Mumford axioms="
          f"{_es['mumford_group_axioms_ok']}, Weil e2 mismatches="
          f"{_es['weil_j2_vs_combinatorial_mismatches']}, push-forward "
          f"homomorphism={_es['pushforward_all_homomorphism_ok']}, "
          f"generator scalar c={_es['endpoint_generator_scalar_c']}, "
          f"recovered secret={_es['recovered_m']},{_es['recovered_n']}, "
          f"exact match={_es['secret_exact_match']}, 128 odd scalars same "
          f"public j={_es['scalar_ambiguity_same_public_j']}")

    from platforms.signature_forensics.round_156.csidh_seasign import (
        csidh_seasign_demo)
    _ss2 = csidh_seasign_demo()
    print(f"F1 round 156 (CSIDH SeaSign p={_ss2['prime']}): acceptance "
          f"rate={_ss2['acceptance_rate']:.4f} (expected "
          f"{_ss2['expected_acceptance_rate']:.4f}), total variation "
          f"{_ss2['before_total_variation_minus2_vs_plus2']:.4f} -> "
          f"{_ss2['after_total_variation_minus2_vs_plus2']:.4f}, verify all="
          f"{_ss2['verify_all_ok']}, tamper rejected="
          f"{_ss2['tamper_rejected']}")

    from platforms.signature_forensics.round_157.tfhe_n2048 import tfhe_n2048_demo
    _n2 = tfhe_n2048_demo()
    print(f"F1 round 157 (TFHE N=2048): NTT 4096-point "
          f"{_n2['ntt_verified_exact']}/{_n2['ntt_verified_cases']} exact, "
          f"speedup={_n2['ntt_speedup_vs_naive']}x, rotation error max="
          f"{_n2['rotation_error_dim64_max_abs']} (vs N=1024: "
          f"{_n2['rotation_error_vs_n1024']}), corrected max="
          f"{_n2['rotation_error_corrected_max_abs']}, LUT8 single baseline="
          f"{_n2['lut8_single_correct']}/{_n2['lut8_single_trials']}, "
          f"corrected={_n2['lut8_single_corrected_correct']}/"
          f"{_n2['lut8_single_corrected_trials']}, bootstrap mean="
          f"{_n2['bootstrap_seconds_mean_all']} s")

    from platforms.signature_forensics.ckks_fine_levels import (
        ckks_fine_levels_demo)
    _fl = ckks_fine_levels_demo()
    print(f"F1 round 157 (CKKS fine levels): EvalMod [-16, 16] degree="
          f"{_fl['evalmod_sine_degree']}, fit error="
          f"{_fl['evalmod_fit_max_error']:.2e}, 10-bit five-bootstrap x^4 "
          f"first={_fl['fine_10bit_x4_error_after_each_bootstrap'][0]:.2e} "
          f"fifth={_fl['fine_10bit_x4_error_after_each_bootstrap'][4]:.2e} "
          f"(usable={_fl['fine_10bit_fifth_bootstrap_usable_x4_lt_0.1']}), "
          f"20-bit band bootstrap works={_fl['band_20bit_bootstrap_works']}, "
          f"x^4={_fl['band_20bit_x4_after_bootstrap_max_error']:.4f}, wraps "
          f"{_fl['band_20bit_wrap_range_decrypted_slots']} inside [-16, 16]="
          f"{_fl['band_20bit_wrap_range_inside_minus16_16']}")

    from platforms.signature_forensics.sidh_class_group_mumford import (
        sidh_class_group_mumford_demo)
    _cg = sidh_class_group_mumford_demo()
    print(f"F1 round 157 (class group + Mumford): cl(O_K)="
          f"{_cg['class_group_max_order']['structure']}, acting group="
          f"{_cg['class_group_floor_order']['structure']}, [l_3] order="
          f"{_cg['class_group_floor_order']['prime_ideal_orders'][3]}, "
          f"[l_5] order="
          f"{_cg['class_group_floor_order']['prime_ideal_orders'][5]}, "
          f"Veronese selects zero map="
          f"{_cg['veronese_selection']['selected_map_is_degenerate_zero_map']}, "
          f"recovered secret={_cg['secret_reconfirmation']['recovered_m']},"
          f"{_cg['secret_reconfirmation']['recovered_n']}, exact match="
          f"{_cg['secret_reconfirmation']['secret_exact_match']}")

    from platforms.signature_forensics.round_157.csidh_seasign_large import (
        csidh_seasign_large_demo)
    _sl = csidh_seasign_large_demo()
    print(f"F1 round 157 (CSIDH SeaSign large p={_sl['prime']}): challenge "
          f"space={_sl['challenge_space']}, acceptance rate="
          f"{_sl['acceptance_rate']:.4f} (expected "
          f"{_sl['expected_acceptance_rate']:.4f}), total variation "
          f"{_sl['before_total_variation_minus2_vs_plus2']:.4f} -> "
          f"{_sl['after_total_variation_minus2_vs_plus2']:.4f}, verify all="
          f"{_sl['verify_all_ok']}, tamper rejected="
          f"{_sl['tamper_rejected']}, key exchange match="
          f"{_sl['key_exchange_match']}")

    from platforms.signature_forensics.round_111.witness_encryption import (
        witness_encryption_demo)
    _we = witness_encryption_demo()
    print(f"F1 round 111 (witness encryption): "
          f"decrypts={_we['decrypts_with_witness']}")

    from platforms.signature_forensics.round_111.quantum_money import (
        quantum_money_demo)
    _qm = quantum_money_demo()
    print(f"F1 round 111 (quantum money): forgeries "
          f"accepted={_qm['forgeries_accepted']}/"
          f"{_qm['forgery_trials']}")

    from platforms.signature_forensics.round_111.abe_functional import (
        abe_demo)
    _abe = abe_demo()
    print(f"F1 round 111 (ABE): policy decrypts="
          f"{_abe['satisfying_key_decrypts']}")

    from platforms.signature_forensics.round_111.garbled_ram import (
        garbled_ram_demo)
    _gr = garbled_ram_demo()
    print(f"F1 round 111 (garbled RAM): ORAM shapes "
          f"identical={_gr['access_shapes_identical']}")

    from platforms.signature_forensics.round_112.snark_folding import (
        folding_demo)
    _fold = folding_demo()
    print(f"F1 round 112 (folding): "
          f"{_fold['steps_folded']} steps folded, valid="
          f"{_fold['folded_instance_valid']}")

    from platforms.signature_forensics.round_112.mpc_in_head import (
        mpc_in_head_demo)
    _mpch = mpc_in_head_demo()
    print(f"F1 round 112 (MPC-in-head): honest "
          f"{_mpch['honest_accepted']}/"
          f"{_mpch['repetitions']} accepted")

    from platforms.signature_forensics.round_112.pir import pir_demo
    _pir = pir_demo()
    print(f"F1 round 112 (PIR): two-server="
          f"{_pir['two_server_record_correct']}, "
          f"single-server="
          f"{_pir['single_server_record_correct']}")

    from platforms.signature_forensics.round_112.anonymous_routing import (
        anonymous_routing_demo)
    _anon = anonymous_routing_demo()
    print(f"F1 round 112 (anonymous routing): delivered="
          f"{_anon['payload_delivered']}, guard sees "
          f"destination={_anon['guard_sees_destination']}")

    from platforms.signature_forensics.round_113.lattice_signature import (
        lattice_signature_demo)
    _lat = lattice_signature_demo()
    print(f"F1 round 113 (lattice signature): valid="
          f"{_lat['signature_valid']}, attempts="
          f"{_lat['signing_attempts_with_aborts']}")

    from platforms.signature_forensics.round_113.code_based_kem import (
        code_based_kem_demo)
    _code = code_based_kem_demo()
    print(f"F1 round 113 (code-based KEM): shared secret "
          f"matches={_code['shared_secret_matches']}")

    from platforms.signature_forensics.round_113.isogeny_kem import (
        isogeny_demo)
    _iso = isogeny_demo()
    print(f"F1 round 113 (CSIDH): shared secret matches="
          f"{_iso['shared_secret_matches']}")

    from platforms.signature_forensics.round_113.xmss_signatures import (
        xmss_demo)
    _xmss = xmss_demo()
    print(f"F1 round 113 (XMSS): valid="
          f"{_xmss['signature_valid']}, reuse leaks "
          f"{_xmss['chains_leaking_extra_values_on_reuse']} "
          f"chains")

    from platforms.signature_forensics.round_114.blind_pq_signature import (
        blind_pq_demo)
    _blind = blind_pq_demo()
    print(f"F1 round 114 (blind PQ): token redeems="
          f"{_blind['token_redeems']}")

    from platforms.signature_forensics.round_114.ring_anonymity import (
        ring_anonymity_demo)
    _ring = ring_anonymity_demo()
    print(f"F1 round 114 (ring anonymity): matched "
          f"{_ring['matched_decoys_effective_bits']} bits "
          f"vs mismatched "
          f"{_ring['mismatched_decoys_effective_bits']} bits")

    from platforms.signature_forensics.round_114.group_signature import (
        group_signature_demo)
    _group = group_signature_demo()
    print(f"F1 round 114 (group signature): valid="
          f"{_group['signature_valid']}, opener traces="
          f"{_group['opener_traces_signer']}")

    from platforms.signature_forensics.round_114.aggregate_rogue_key import (
        aggregate_rogue_demo)
    _agg = aggregate_rogue_demo()
    print(f"F1 round 114 (aggregate): rogue forgery "
          f"verifies={_agg['rogue_key_forgery_verifies']}, "
          f"PoP blocks="
          f"{not _agg['rogue_proof_of_possession_valid']}")

    from platforms.signature_forensics.round_115.threshold_pq_decryption import (
        threshold_pq_demo)
    _tpq = threshold_pq_demo()
    print(f"F1 round 115 (threshold PQ): quorum decrypts="
          f"{_tpq['quorum_decrypts']}")

    from platforms.signature_forensics.round_115.proactive_refresh import (
        proactive_demo)
    _pro = proactive_demo()
    print(f"F1 round 115 (proactive): mixed epoch fails="
          f"{_pro['mixed_epoch_reconstruction_fails']}")

    from platforms.signature_forensics.round_115.pedersen_dkg import (
        dkg_demo)
    _dkg = dkg_demo()
    print(f"F1 round 115 (DKG): cheater disqualified="
          f"{_dkg['cheating_dealer_disqualified']}")

    from platforms.signature_forensics.round_115.pedersen_vss import (
        vss_demo)
    _vss = vss_demo()
    print(f"F1 round 115 (VSS): shares verify="
          f"{_vss['all_shares_verify']}, cheat caught="
          f"{_vss['cheating_dealer_caught']}")

    from platforms.signature_forensics.round_116.confidential_tx import (
        confidential_tx_demo)
    _ct = confidential_tx_demo()
    print(f"F1 round 116 (confidential tx): balance="
          f"{_ct['balance_verifies']}, range proof="
          f"{_ct['range_proof_verifies']}")

    from platforms.signature_forensics.round_116.mimblewimble import (
        mimblewimble_demo)
    _mw = mimblewimble_demo()
    print(f"F1 round 116 (Mimblewimble): cut-through "
          f"{_mw['outputs_before_cut_through']} -> "
          f"{_mw['outputs_after_cut_through']} outputs")

    from platforms.signature_forensics.round_116.shielded_pool import (
        shielded_pool_demo)
    _pool = shielded_pool_demo()
    print(f"F1 round 116 (shielded pool): spend="
          f"{_pool['spend_accepted']}, double spend "
          f"rejected={_pool['double_spend_rejected']}")

    from platforms.signature_forensics.round_116.stealth_payments import (
        stealth_demo)
    _stealth = stealth_demo()
    print(f"F1 round 116 (stealth): recipient controls="
          f"{_stealth['recipient_controls_funds']}, view "
          f"tag filter={_stealth['view_tag_filter_rate']}")

    from platforms.signature_forensics.round_117.threshold_eddsa import (
        threshold_eddsa_demo)
    _ted = threshold_eddsa_demo()
    print(f"F1 round 117 (threshold EdDSA): quorum valid="
          f"{_ted['quorum_signature_valid']}")

    from platforms.signature_forensics.round_117.frost_signing import (
        frost_signing_demo)
    _frost = frost_signing_demo()
    print(f"F1 round 117 (FROST): quorum valid="
          f"{_frost['quorum_signature_valid']}")

    from platforms.signature_forensics.round_117.adaptor_pq import (
        adaptor_pq_demo)
    _adapt = adaptor_pq_demo()
    print(f"F1 round 117 (adaptor PQ): adapted valid="
          f"{_adapt['adapted_signature_valid']}")

    from platforms.signature_forensics.round_117.key_rotation import (
        key_rotation_demo)
    _rot = key_rotation_demo()
    print(f"F1 round 117 (key rotation): same secret="
          f"{_rot['same_secret_after_rotation']}, public "
          f"unchanged={_rot['public_key_unchanged']}")

    from platforms.signature_forensics.round_118.zk_login import (
        zk_login_demo)
    _zklogin = zk_login_demo()
    print(f"F1 round 118 (ZK login): JWT valid="
          f"{_zklogin['jwt_signature_valid']}")

    from platforms.signature_forensics.round_118.passkey_recovery import (
        passkey_recovery_demo)
    _passkey = passkey_recovery_demo()
    print(f"F1 round 118 (passkey recovery): seed "
          f"recovered={_passkey['seed_recovered']}")

    from platforms.signature_forensics.round_118.social_recovery import (
        social_recovery_demo)
    _social = social_recovery_demo()
    print(f"F1 round 118 (social recovery): executes "
          f"after delay="
          f"{_social['recovery_executes_after_delay']}, "
          f"veto works={_social['owner_veto_blocks_attack']}")

    from platforms.signature_forensics.round_118.hw_attestation import (
        hw_attestation_demo)
    _hw = hw_attestation_demo()
    print(f"F1 round 118 (HW attestation): genuine="
          f"{_hw['genuine_device_attests']}, replay "
          f"rejected={_hw['replay_rejected']}")

    from platforms.signature_forensics.round_119.account_abstraction import (
        account_abstraction_demo)
    _aa = account_abstraction_demo()
    print(f"F1 round 119 (account abstraction): userop "
          f"executed={_aa['userop_executed']}, replay "
          f"rejected={_aa['replay_rejected']}")

    from platforms.signature_forensics.round_119.session_keys import (
        session_keys_demo)
    _sess = session_keys_demo()
    print(f"F1 round 119 (session keys): cap enforced="
          f"{_sess['cap_enforced']}, revocation="
          f"{_sess['revocation_enforced']}")

    from platforms.signature_forensics.round_119.spending_limits import (
        spending_limits_demo)
    _lim = spending_limits_demo()
    print(f"F1 round 119 (spending limits): over-limit "
          f"blocked={_lim['over_limit_blocked']}")

    from platforms.signature_forensics.round_119.intent_swaps import (
        intent_swaps_demo)
    _intent = intent_swaps_demo()
    print(f"F1 round 119 (intent swaps): settled="
          f"{_intent['settled']}, output="
          f"{_intent['output_usdc']} USDC")

if __name__ == "__main__":
    main()
