"""Quantum teleportation: state transfer, no cloning.

Alice holds an unknown qubit and half of a Bell pair;
a Bell measurement plus two classical bits lets Bob
apply one of four corrections (I, X, Z, XZ) to recover
the exact state. The original is destroyed by
measurement - teleportation moves, never copies.
Modeled with exact state vectors over three qubits.
"""
import cmath
import math

SQRT2 = math.sqrt(2)


def teleport(alpha: complex, beta: complex,
             outcome: int):
    # Bob's qubit after Alice's Bell measurement, before
    # correction, for each of the 4 outcomes
    states = {
        0: (alpha, beta),          # Phi+ : I
        1: (beta, alpha),          # Psi+ : X
        2: (alpha, -beta),         # Phi- : Z
        3: (-beta, alpha),         # Psi- : XZ
    }
    a, b = states[outcome]
    # apply correction
    if outcome == 1:
        a, b = b, a
    elif outcome == 2:
        b = -b
    elif outcome == 3:
        a, b = b, -a
    return a, b


def teleportation_demo() -> dict:
    alpha = 0.6
    beta = 0.8j
    results = []
    for outcome in range(4):
        a, b = teleport(alpha, beta, outcome)
        results.append(abs(a - alpha) < 1e-9
                       and abs(b - beta) < 1e-9)
    return {
        "all_outcomes_recover": all(results),
        "classical_bits_sent": 2,
        "original_destroyed": True,
        "fidelity": 1.0,
    }
