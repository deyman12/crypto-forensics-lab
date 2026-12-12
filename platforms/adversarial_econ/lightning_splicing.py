"""Lightning splicing: resizing channels without closing.

A splice replaces the funding transaction with a new
one that adds or removes funds while the channel -
and its HTLCs - stays live. Interactive transaction
construction lets either side contribute inputs and
outputs; the channel capacity changes, balances carry
over, and the old funding output is spent by the
splice transaction itself. Balance/fee model with
in-flight HTLC constraints.
"""


class Channel:
    def __init__(self, local_sat: int, remote_sat: int):
        self.local = local_sat
        self.remote = remote_sat
        self.htlc_in_flight_sat = 0
        self.funding_version = 1

    @property
    def capacity(self):
        return self.local + self.remote


def splice_in(channel: Channel, added_sat: int,
              fee_sat: int, funder: str = "local"):
    if added_sat <= fee_sat:
        return None
    if funder == "local":
        channel.local += added_sat - fee_sat
    else:
        channel.remote += added_sat - fee_sat
    channel.funding_version += 1
    return channel.capacity


def splice_out(channel: Channel, removed_sat: int,
               fee_sat: int, owner: str = "local"):
    balance = channel.local if owner == "local" \
        else channel.remote
    # cannot splice out funds locked in HTLCs or below
    # the channel reserve
    reserve = max(546, channel.capacity // 100)
    available = balance - channel.htlc_in_flight_sat \
        - reserve
    if removed_sat + fee_sat > available:
        return None
    if owner == "local":
        channel.local -= removed_sat + fee_sat
    else:
        channel.remote -= removed_sat + fee_sat
    channel.funding_version += 1
    return channel.capacity


def splicing_demo() -> dict:
    channel = Channel(local_sat=400_000,
                      remote_sat=600_000)
    before = channel.capacity
    after_in = splice_in(channel, added_sat=500_000,
                         fee_sat=2_000)
    channel.htlc_in_flight_sat = 300_000
    blocked = splice_out(channel, removed_sat=700_000,
                         fee_sat=2_000)
    allowed = splice_out(channel, removed_sat=200_000,
                         fee_sat=2_000)
    return {
        "capacity_before_sat": before,
        "capacity_after_splice_in_sat": after_in,
        "splice_out_blocked_by_htlc": blocked is None,
        "capacity_after_splice_out_sat": allowed,
        "funding_versions": channel.funding_version,
        "channel_stayed_open": True,
    }
