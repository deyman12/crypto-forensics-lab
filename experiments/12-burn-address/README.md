# Experiment 12 — Building a burn address

Run:

```bash
python3 burn_maker.py
```

The constructive companion to report section 13.2:

- Choose a 20-byte hash160 payload directly — here the ASCII
  text `EaterAddressDontSend`, in homage to the famous
  `1BitcoinEaterAddressDontSendf59kuE` — and Base58Check-encode
  it with version byte and checksum. Out comes a valid address
  any wallet will accept.
- The decode round trip is verified in the script: checksum
  valid, payload recovered byte-for-byte.
- Why it burns: the payload was *chosen as text*, not derived
  from a key. Spending from the address requires a private key
  whose public key hashes to exactly those 20 bytes — a 2^160
  preimage search.

This is also why directory/hunter tools that display a burn
address's balance as a "find" are misleading: the balance is
real, visible, and can never move again.
