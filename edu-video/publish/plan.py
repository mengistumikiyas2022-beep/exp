#!/usr/bin/env python3
"""Propose the next days of posts, for Mike to say yes or no to. Writes nothing to publish/requests/.

    python publish/plan.py --days 7 --start 2026-12-13

Each day (Addis Ababa time): a Short at 12:30, a long video at 17:00, a Short at 19:00, a long video at 20:30.
Each Short goes up the day after its long video, so the Short always points to a video that's already public.
Subjects rotate so no day has two of the same. Skips what's in published.jsonl and already_posted.txt.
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
LONG_SLOTS, SHORT_SLOTS = [(17, 0), (20, 30)], [(12, 30), (19, 0)]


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
    skip = done()
    first = dt.date.fromisoformat(a.start) if a.start else dt.date.today() + dt.timedelta(days=1)
    waiting = private_unscheduled()  # uploaded privately (e.g. the test), still needs a go-public time
    longs = [(ep, t) for ep, t in finished() if (ep, "youtube_main") in waiting] + \
            [(ep, t) for ep, t in finished() if (ep, "youtube_main") not in skip]
    # Shorts whose long is already public go first, then each new long's Short the next day.
    shorts = [ep for ep, _ in finished() if (ep, "youtube_main") in skip and (ep, "youtube_main") not in waiting
              and (ep, "youtube_short") not in skip]
    items, schedule = {}, []
    for d in range(a.days):
        day = first + dt.timedelta(days=d)
        today = []  # (time, ep) of longs going public today
        for hm in LONG_SLOTS:
            if longs:
                ep, title = longs.pop(0)
                utc, local = at(day, hm)
                main = {"privacy": "private", "publish_at": utc}
                if (ep, "youtube_main") in waiting:
                    main["video_id"] = waiting[(ep, "youtube_main")]
                items.setdefault(ep, {"ep": ep})["youtube_main"] = main
                schedule.append((utc, f"{local}  long   {title}"))
                today.append((hm, ep))
        for hm in SHORT_SLOTS:
            if shorts:
                ep = shorts.pop(0)
            else:  # nothing waiting: use today's long if it's already public by this slot
                early = [e for t, e in today if t < hm and (e, "youtube_short") not in skip]
                if not early:
                    continue
                ep = early[0]
                today = [(t, e) for t, e in today if e != ep]
            utc, local = at(day, hm)
            it = items.setdefault(ep, {"ep": ep})
            it["youtube_short"] = {"privacy": "private", "publish_at": utc}
            if (ep, "tiktok") not in skip and not a.no_tiktok:
                it["tiktok"] = True
            schedule.append((utc, f"{local}  Short  {ep}"))
        shorts += [e for _, e in today if (e, "youtube_short") not in skip]
    print("\n".join(line for _, line in sorted(schedule)), file=sys.stderr)
    print(json.dumps({"approved": {"by": None, "message_id": None, "at": None}, "items": list(items.values())},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
