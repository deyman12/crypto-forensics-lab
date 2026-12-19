"""Joux three-party Diffie-Hellman: one round, three keys.

Classic DH is two-party; extending it takes multiple
rounds. Pairings collapse it: Alice, Bob, Carol
broadcast aG1, bG2... each pairs their secret with the
other two's public values to reach e(G1,G2)^(abc) in a
single round. Joux's 2000 protocol was the first
practical use of pairings in cryptography.
"""
from platforms.signature_forensics.round_068.pairings import ORDER, G1Point, G2Point, pairing


def three_party_demo() -> dict:
    a, b, c = 111, 222, 333
    # broadcasts
    a_pub = G1Point(a)
    b_pub = G2Point(b)
    c_pub_g1 = G1Point(c)
    c_pub_g2 = G2Point(c)
    # Alice: e(bG2... pairing needs G1 x G2; model:
    # alice pairs (c in G1) with (b in G2), raises to a
    alice_key = pairing(c_pub_g1, b_pub) * a % ORDER
    bob_key = pairing(a_pub, c_pub_g2) * b % ORDER
    carol_key = pairing(a_pub, b_pub) * c % ORDER
    return {
        "all_agree": alice_key == bob_key == carol_key,
        "shared_secret_is_abc":
            alice_key == a * b * c % ORDER,
        "rounds": 1,
    }
