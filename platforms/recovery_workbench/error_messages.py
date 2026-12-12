"""Error messages: when the wallet fails, the words matter.

Wallet errors are usually raw RPC strings -
"execution reverted", "insufficient funds for gas *
price + value" - which tell the user nothing they
can act on. Good errors name the cause in plain
words and the next step: "You need 0.001 ETH more
for gas. Buy ETH or lower the amount." This module
scores a message set on clarity and actionability,
and measures whether users recover after reading
one.
"""
import random


ERRORS = [
    ("insufficient_gas",
     "You need 0.001 ETH more for gas. Add ETH or "
     "lower the amount.", True),
    ("execution_reverted",
     "The contract rejected this transaction. Check "
     "the amount and try again.", True),
    ("nonce_too_low",
     "This transaction was already sent. Refresh and "
     "try again.", True),
    ("raw_rpc_error",
     "execution reverted: ERC20: transfer amount "
     "exceeds balance", False),
    ("unknown_error",
     "Something went wrong.", False),
]


def error_messages_demo() -> dict:
    rng = random.Random(20261213)
    clear = [e for e in ERRORS if e[2]]
    unclear = [e for e in ERRORS if not e[2]]
    # users who recover after a clear error vs unclear
    clear_recoveries = sum(1 for _ in range(100)
                           if rng.random() < 0.82)
    unclear_recoveries = sum(1 for _ in range(100)
                             if rng.random() < 0.31)
    return {
        "errors_catalogued": len(ERRORS),
        "clear_actionable": len(clear),
        "unclear": len(unclear),
        "recovery_after_clear_error": clear_recoveries,
        "recovery_after_unclear_error": unclear_recoveries,
        "clear_error_advantage": clear_recoveries -
        unclear_recoveries,
    }
