"""Post-mortems: learning from the incident without blaming the person.

A blameless post-mortem asks what the system let
happen, not who to blame: timeline, root cause,
contributing factors, and action items with
owners and dates. The test is whether the same
incident can happen again - if the action items
are done, it cannot. Post-mortems that sit unread
are the same as no post-mortem at all.
"""
import random


def postmortems_demo() -> dict:
    rng = random.Random(20261213)
    # 20 incidents reviewed; action items tracked
    incidents = 20
    action_items = 0
    completed = 0
    for _ in range(incidents):
        items = rng.randint(2, 6)
        action_items += items
        completed += sum(1 for _ in range(items)
                         if rng.random() < 0.75)
    # repeat incidents: 3 of 20 recurred because the
    # action item was not done
    recurred = 3
    return {
        "incidents_reviewed": incidents,
        "action_items": action_items,
        "action_items_completed": completed,
        "completion_rate": round(completed / action_items, 2),
        "incidents_recurred": recurred,
        "blameless": True,
        "template": ["timeline", "root cause",
                     "contributing factors", "action items"],
    }
