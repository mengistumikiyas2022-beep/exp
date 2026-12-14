#!/usr/bin/env python3
"""Propose the next days of posts, for Mike to say yes or no to. Writes nothing to publish/requests/.

    python publish/plan.py --days 7 --start 2026-12-13

Each day (Addis Ababa time): long videos at 17:00 and 20:30, each one's Short (that day's highlight) at 19:00 and 21:30.
All subjects move forward together: question 1 of every subject in turn, then question 2, and so on. Skips what's in published.jsonl and already_posted.txt.
Prints a draft request that a conversation commits only after his yes.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from run import done, private_unscheduled  # noqa: E402

ADDIS = dt.timezone(dt.timedelta(hours=3))
ROTATION = ["physics", "chemistry", "biology", "maths_natural", "maths_social", "english", "sat", "economics",
            "geography", "history"]
# (long video, its Short the same evening): the Short is that day's highlight and points to a video already public.
SLOTS = [((17, 0), (19, 0)), ((20, 30), (21, 30))]

def subject(series):
    for i, s in enumerate(ROTATION):
        if series.endswith("_" + s):
            return i
    return len(ROTATION)


def finished():
    eps = []
    for out in sorted((ROOT / "out").iterdir()):
        n = out.name
        kit = ROOT / "episodes" / n / "kit.json"
        if kit.exists() and (out / f"{n}_youtube_16x9.mp4").exists() and (out / f"{n}_tiktok_9x16.mp4").exists():
            k = json.loads(kit.read_text())
            eps.append(((k.get("n", 0), subject(k.get("series", ""))), n, k["titles"][0]))
    return [e[1:] for e in sorted(eps)]


def at(day, hm):
    w = dt.datetime.combine(day, dt.time(*hm), ADDIS)
    return w.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), w.strftime("%a %b %d %H:%M")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--start", default=None, help="first day, YYYY-MM-DD (default tomorrow)")
    ap.add_argument("--no-tiktok", action="store_true", help="leave TikTok out (until it's connected)")
    a = ap.parse_args()
    skip, waiting = done(), private_unscheduled()  # waiting: uploaded privately (the test), no go-public time yet
    first = dt.date.fromisoformat(a.start) if a.start else dt.date.today() + dt.timedelta(days=1)
    # Every subject moves forward together: question 1 of each subject in turn, then question 2, and so on.
    longs = [(ep, t) for ep, t in finished() if (ep, "youtube_main") not in skip or (ep, "youtube_main") in waiting]
    items, schedule = {}, []
    for d in range(a.days):
        day = first + dt.timedelta(days=d)
        for long_hm, short_hm in SLOTS:
            if not longs:
                break
            ep, title = longs.pop(0)
            utc, local = at(day, long_hm)
            main = {"privacy": "private", "publish_at": utc}
            if (ep, "youtube_main") in waiting:
                main["video_id"] = waiting[(ep, "youtube_main")]
            it = items.setdefault(ep, {"ep": ep})
            it["youtube_main"] = main
            schedule.append((utc, f"{local}  long   {title}"))
            if (ep, "youtube_short") not in skip:
                utc, local = at(day, short_hm)
                it["youtube_short"] = {"privacy": "private", "publish_at": utc}
                schedule.append((utc, f"{local}  Short  {ep}"))
            if (ep, "tiktok") not in skip and not a.no_tiktok:
                it["tiktok"] = True
    print("\n".join(line for _, line in sorted(schedule)), file=sys.stderr)
    print(json.dumps({"approved": {"by": None, "message_id": None, "at": None}, "items": list(items.values())},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
