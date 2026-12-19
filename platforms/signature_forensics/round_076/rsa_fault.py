"""Bellcore fault attack: one glitch factors RSA.

RSA-CRT signing computes mod p and mod q separately
and recombines. A single fault in one half produces a
signature correct mod p but wrong mod q; then
gcd(s^e - m, N) reveals q. Voltage/clock glitching
smartcards made this practical in the 1990s; defenses
verify before releasing or add redundancy checks.
Demonstrated with demo primes.
"""
import math

P = 2 ** 127 - 1
Q = 2 ** 107 - 1
N = P * Q
E = 65537


def rsa_fault_demo() -> dict:
    phi = (P - 1) * (Q - 1)
    d = pow(E, -1, phi)
    message = 123456789
    correct = pow(message, d, N)
    # CRT halves
    sp = pow(message, d % (P - 1), P)
    sq = pow(message, d % (Q - 1), Q)
    # fault: corrupt the mod-q half
    sq_faulty = (sq + 1) % Q
    # Garner recombination with faulty half
    q_inv = pow(Q, -1, P)
    h = (sp - sq_faulty) * q_inv % P
    faulty = sq_faulty + h * Q
    recovered = math.gcd(pow(faulty, E, N) - message, N)
    return {
        "correct_verifies": pow(correct, E, N) == message,
        "faulty_fails": pow(faulty, E, N) != message,
        "recovered_factor_is_q": recovered == Q,
        "factored_from_one_fault": recovered in (P, Q),
    }
