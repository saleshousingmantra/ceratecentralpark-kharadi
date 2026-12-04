# -*- coding: utf-8 -*-
"""Scheduled release of guides.

scripts/blog_schedule.json lists {"release": {"YYYY-MM-DD": [slug, ...]}}. A guide listed under a date is built only on or after that date;
every guide not listed is live from the start. Guides that are not due yet are removed from content.GUIDES, so they get no page, no hub card,
no sitemap entry and no card image, and build_site.py unwraps or drops any link to them. Run the normal build every day; the guides due
that day appear. Override the date for a dry run with BLOG_DATE=YYYY-MM-DD.
"""
import json, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))


def today():
    return os.environ.get("BLOG_DATE") or datetime.datetime.utcnow().date().isoformat()


def apply(C):
    path = os.path.join(HERE, "blog_schedule.json")
    C.UNPUBLISHED = []
    C.RELEASE_DATES = {}
    if not os.path.exists(path):
        return
    rel = json.load(open(path, encoding="utf-8")).get("release", {})
    due = today()
    when = {s: d for d, slugs in rel.items() for s in slugs}
    C.RELEASE_DATES = when
    keep = []
    for g in C.GUIDES:
        d = when.get(g["slug"])
        if d and d > due:
            C.UNPUBLISHED.append(g)
        else:
            keep.append(g)
    C.GUIDES[:] = keep
