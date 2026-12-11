#!/usr/bin/env python3
"""Propose the next batch to publish, for Mike to say yes or no to. Writes nothing to publish/requests/.

    python publish/plan.py --count 3 --start 2026-12-12 --hour 18

Picks finished episodes (both MP4s in out/) that are not in published.jsonl and not listed in
already_posted.txt (videos Mike put up by hand), one per day at the given Addis Ababa hour.
Prints a draft request that a conversation commits only after his yes.
"""
import argparse
import datetime as dt
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ADDIS = dt.timezone(dt.timedelta(hours=3))


def finished():
    eps = []
    for out in sorted((ROOT / "out").iterdir()):
        n = out.name
        kit = ROOT / "episodes" / n / "kit.json"
        if kit.exists() and (out / f"{n}_youtube_16x9.mp4").exists() and (out / f"{n}_tiktok_9x16.mp4").exists():
            k = json.loads(kit.read_text())
            eps.append((k.get("series", ""), k.get("n", 0), n, k["titles"][0]))
    return sorted(eps)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--start", default=None, help="first day, YYYY-MM-DD (default tomorrow)")
    ap.add_argument("--hour", type=int, default=18, help="Addis Ababa hour to go public")
    a = ap.parse_args()

    skip = set()
    led = HERE / "published.jsonl"
    if led.exists():
        skip |= {json.loads(l)["ep"] for l in led.read_text().splitlines() if json.loads(l).get("ok")}
    by_hand = HERE / "already_posted.txt"
    if by_hand.exists():
        skip |= {l.strip() for l in by_hand.read_text().splitlines() if l.strip() and not l.startswith("#")}

    day = dt.date.fromisoformat(a.start) if a.start else dt.date.today() + dt.timedelta(days=1)
    items = []
    for _, _, ep, title in finished():
        if ep in skip or len(items) >= a.count:
            continue
        when = dt.datetime.combine(day + dt.timedelta(days=len(items)), dt.time(a.hour), ADDIS)
        at = when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        items.append({"ep": ep, "title": title, "goes_public_addis": when.strftime("%a %b %d, %H:%M"),
                      "youtube_main": {"privacy": "private", "publish_at": at},
                      "youtube_short": {"privacy": "private", "publish_at": at},
                      "tiktok": True})
    print(json.dumps({"approved": {"by": None, "message_id": None, "at": None}, "items": items},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
