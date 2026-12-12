"""Wiesner quantum money: unforgeable banknotes.

The bank prepares qubits in random BB84 bases and
records the classical description under a serial
number. Verification measures each qubit in its
prepared basis. A counterfeiter who does not know the
bases must guess: measuring in the wrong basis
disturbs the state, and no-cloning forbids copying.
Per-qubit forgery success is bounded by
(1/2 + 1/(2*sqrt(2))) ~ 0.854 for optimal attacks,
so a 100-qubit note is unforgeable in practice.
State-vector simulation of single qubits.
"""
import math
import random
import secrets

# qubit states as (alpha, beta) amplitudes
STATES = {
    (0, 0): (1.0, 0.0),                    # |0>
    (0, 1): (0.0, 1.0),                    # |1>
    (1, 0): (1 / math.sqrt(2), 1 / math.sqrt(2)),   # |+>
    (1, 1): (1 / math.sqrt(2), -1 / math.sqrt(2)),  # |->
}


def measure(state, basis: int, rng: random.Random):
    """Measure in basis 0 (Z) or 1 (X); returns
    (outcome_bit, collapsed_state)."""
    alpha, beta = state
    if basis == 0:
        prob_one = beta * beta
    else:
        # rotate to X basis
        prob_one = ((alpha - beta) / math.sqrt(2)) ** 2
    outcome = 1 if rng.random() < prob_one else 0
    return outcome, STATES[(basis, outcome)]


class Bank:
    def __init__(self, qubits: int = 100):
        self.qubits = qubits
        self.records = {}

    def mint(self):
        serial = secrets.token_hex(8)
        description = [(secrets.randbelow(2),
                        secrets.randbelow(2))
                       for _ in range(self.qubits)]
        note = [STATES[entry] for entry in description]
        self.records[serial] = description
        return serial, note

    def verify(self, serial, note, rng) -> bool:
        description = self.records.get(serial)
        if description is None:
            return False
        for (basis, bit), state in zip(description, note):
            outcome, _collapsed = measure(state, basis, rng)
            if outcome != bit:
                return False
        return True


def counterfeit(note, rng: random.Random):
    """Attacker measures each qubit in a guessed basis
    and reprepares the measured state."""
    forged = []
    for state in note:
        guessed_basis = rng.randrange(2)
        _outcome, collapsed = measure(
            state, guessed_basis, rng)
        forged.append(collapsed)
    return forged


def quantum_money_demo() -> dict:
    rng = random.Random(20261212)
    bank = Bank(qubits=100)
    serial, note = bank.mint()
    genuine = bank.verify(serial, list(note), rng)
    # fresh note for forgery attempts (verification
    # measurement disturbs nothing when basis is right,
    # but keep trials independent)
    trials = 200
    forged_accepted = 0
    for _ in range(trials):
        serial2, note2 = bank.mint()
        forged = counterfeit(note2, rng)
        if bank.verify(serial2, forged, rng):
            forged_accepted += 1
    return {
        "qubits_per_note": 100,
        "genuine_note_verifies": genuine,
        "forgery_trials": trials,
        "forgeries_accepted": forged_accepted,
        "per_qubit_bound": round(
            0.5 + 1 / (2 * math.sqrt(2)), 3),
    }
