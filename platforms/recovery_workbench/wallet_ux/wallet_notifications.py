"""Wallet notifications: the right alert, to the right channel.

Wallet notifications cover incoming transfers,
outgoing confirmations, approvals, and security
events. Each has a channel - push for urgent,
email for summaries - and a preference, because
a wallet that notifies everything trains the user
to ignore everything. Spam filtering matters:
dust and airdrop spam should never reach the
notification feed.
"""
import random


def wallet_notifications_demo() -> dict:
    rng = random.Random(20261213)
    # 100 notifications in a week
    events = 100
    spam = sum(1 for _ in range(events) if rng.random() < 0.35)
    delivered = events - spam
    # channels: push for security, email for summaries
    push = 12
    email = delivered - push
    # user reads 90% of push, 30% of email
    push_read = round(push * 0.90)
    email_read = round(email * 0.30)
    return {
        "events_per_week": events,
        "spam_filtered": spam,
        "delivered": delivered,
        "push_notifications": push,
        "email_notifications": email,
        "push_read": push_read,
        "email_read": email_read,
        "spam_never_notified": True,
    }
