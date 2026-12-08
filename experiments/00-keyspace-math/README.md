# Experiment 00 — Keyspace math

Run:

```bash
python3 ../../tools/keyspace_calculator.py
python3 ../../tools/keyspace_calculator.py --bits 71 --speed 150000000000
```

Questions this experiment answers with arithmetic alone:

- How long does the full 2^256 keyspace take at the speed shown in
  a typical browser-based tool demo (~2,000 keys/s)? At a large puzzle pool's speed
  (~150 billion keys/s)?
- What is the probability that random guesses ever hit one of the
  ~58 million funded addresses among 2^160 possible addresses?
- Why are a 32-bit space (Milk Sad), a ~48-bit effective space
  (Randstorm worst cases), and the Bitcoin Puzzle ranges (2^66,
  2^70) a completely different universe from 2^256?

Finding: every historical "discovery" of a funded wallet came from
one of the collapsed spaces. None came from the full space.
