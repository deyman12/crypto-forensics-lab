"""Execution tickets: auctioning the right to propose execution payloads.

Execution tickets (ETs) separate execution-block
proposal from consensus: tickets are sold in advance
at a market price, the holder proposes the execution
payload when their ticket is drawn, and the sale
revenue goes to the protocol. This front-loads MEV
capture into the ticket price, smoothing proposer
income and letting the protocol capture value that
today flows to builders.
"""
import random


def execution_tickets_demo() -> dict:
    rng = random.Random(20261213)
    slots = 1000
    # ticket price tracks expected MEV per slot with
    # noise; holders earn MEV minus ticket price
    ticket_price = 0.15
    holder_profits = []
    ticket_prices = []
    protocol_revenue = 0.0
    proposer_mev_alone = []
    for _ in range(slots):
        mev = rng.uniform(0.05, 0.5)
        # price adjusts toward realized MEV (AMM-style)
        ticket_price += 0.1 * (mev - ticket_price)
        ticket_prices.append(ticket_price)
        holder_profits.append(mev - ticket_price)
        protocol_revenue += ticket_price
        proposer_mev_alone.append(mev)
    avg_profit = sum(holder_profits) / slots
    # variance: ticket holders face less variance than
    # proposers who keep raw MEV (they pay a smoothed
    # price, but still bear per-slot MEV noise)
    def _variance(values):
        mean = sum(values) / len(values)
        return sum((v - mean) ** 2 for v in values) / \
            len(values)
    return {
        "slots": slots,
        "avg_ticket_price": round(
            protocol_revenue / slots, 4),
        "avg_holder_profit_per_slot": round(avg_profit, 4),
        "protocol_revenue_per_1000_slots":
            round(protocol_revenue, 2),
        "proposer_mev_variance":
            round(_variance(proposer_mev_alone), 4),
        "ticket_holder_profit_variance":
            round(_variance(holder_profits), 4),
        # proposers under ETs earn ticket revenue, whose
        # price moves slowly: far less variance than raw MEV
        "ticket_revenue_variance":
            round(_variance(ticket_prices), 4),
    }
