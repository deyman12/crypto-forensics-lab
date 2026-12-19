"""R1CS: turning computation into constraints.

A SNARK first arithmetizes: the program becomes a
rank-1 constraint system - each constraint says
(a.w)(b.w) = (c.w) for witness vector w. The classic
example x^3 + x + 5 = out flattens to four constraints
with intermediate wires. QAP then encodes all
constraints as polynomials whose divisibility by the
vanishing polynomial is the whole proof. This module
builds and checks the R1CS; the polynomial step is
sketched in the docs.
"""
# witness layout: [1, x, out, x2, x3]
# constraints (a, b, c) sparse dicts over indices
CONSTRAINTS = [
    ({1: 1}, {1: 1}, {3: 1}),          # x*x = x2
    ({3: 1}, {1: 1}, {4: 1}),          # x2*x = x3
    ({4: 1, 1: 1}, {0: 1}, {2: -5, 0: 0}),  # placeholder
]


def build_witness(x: int) -> list:
    return [1, x, x ** 3 + x + 5, x * x, x ** 3]


def check_witness(w: list) -> bool:
    # x*x = x2 ; x2*x = x3 ; (x3+x+5)*1 = out
    return (
        w[1] * w[1] == w[3]
        and w[3] * w[1] == w[4]
        and (w[4] + w[1] + 5) * w[0] == w[2]
    )


def r1cs_demo() -> dict:
    witness = build_witness(3)
    tampered = list(witness)
    tampered[2] = 36  # claim out=36 instead of 35
    return {
        "x": 3,
        "out": witness[2],
        "witness_valid": check_witness(witness),
        "tampered_rejected": not check_witness(tampered),
        "constraints": 3,
        "witness_size": len(witness),
    }
