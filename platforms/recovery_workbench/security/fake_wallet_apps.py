"""Fake wallet apps: the app store is not a trust anchor.

Fake wallet apps copy a real wallet's name, icon,
and screenshots, and appear in app stores and
search ads. They work - they show a balance, they
accept deposits - and the seed they generate is
the attacker's. The defense is provenance: install
only from the wallet's official site, check the
publisher and download count, and never enter an
existing seed into a newly installed app without
verifying the source.
"""
import random


def fake_wallet_apps_demo() -> dict:
    rng = random.Random(20261213)
    # 20 fake apps found in a sweep
    fake_apps = 20
    # how many were caught by store review before
    # any downloads?
    caught_early = sum(1 for _ in range(fake_apps)
                       if rng.random() < 0.30)
    # downloads before takedown for the rest
    downloads = sum(rng.randint(100, 5000)
                    for _ in range(fake_apps - caught_early))
    # users who checked the publisher avoided them
    checked_publisher = 100
    avoided = sum(1 for _ in range(checked_publisher)
                  if rng.random() < 0.92)
    return {
        "fake_apps_found": fake_apps,
        "caught_before_downloads": caught_early,
        "downloads_before_takedown": downloads,
        "users_who_checked_publisher": checked_publisher,
        "avoided_by_checking": avoided,
        "defense": "install only from the official site",
    }
