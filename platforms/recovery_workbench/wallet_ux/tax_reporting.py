"""Tax reporting: cost basis and capital gains from the history.

Tax reporting matches sells to buys: FIFO sells
the oldest lot first, LIFO the newest, and the
choice changes the gain. Every swap is a taxable
event in most jurisdictions, including
crypto-to-crypto, which surprises users who
thought only cashing out counts. This module
computes gains under both methods from the same
history - and discloses that it is not tax advice.
"""
import random


def tax_reporting_demo() -> dict:
    # buys: (amount, price) lots
    buys = [(1.0, 2000), (0.5, 3000), (0.5, 2500)]
    # sell 1.2 ETH at $4000
    sell_amount = 1.2
    sell_price = 4000
    # FIFO: sell 1.0 @ 2000, then 0.2 @ 3000
    fifo_cost = 1.0 * 2000 + 0.2 * 3000
    fifo_gain = sell_amount * sell_price - fifo_cost
    # LIFO: sell 0.5 @ 2500, 0.5 @ 3000, 0.2 @ 2000
    lifo_cost = 0.5 * 2500 + 0.5 * 3000 + 0.2 * 2000
    lifo_gain = sell_amount * sell_price - lifo_cost
    # swaps are taxable events too
    swaps = 14
    return {
        "sell_amount_eth": sell_amount,
        "sell_price_usd": sell_price,
        "fifo_gain_usd": fifo_gain,
        "lifo_gain_usd": lifo_gain,
        "fifo_lower_gain": fifo_gain < lifo_gain,
        "taxable_swaps": swaps,
        "not_tax_advice": True,
    }
