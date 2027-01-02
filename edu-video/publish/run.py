#!/usr/bin/env python3
"""Carry out a publish request: upload the episodes it names, record each result in published.jsonl.

    python publish/run.py publish/requests/<file>.json        # real run (GitHub Actions does this)
    python publish/run.py --dry-run --ep 2017_physics_q06_wire_field   # checks + prints requests, sends nothing

A request file is the record of Mike's yes. Only a conversation where he said yes to those exact posts
may commit one. Scheduled production runs never write to publish/requests/.

Request format:
{
  "approved": {"by": "Mike", "message_id": "cmsg_...", "at": "2026-12-11T12:00:00Z"},
  "items": [
    {"ep": "2017_physics_q06_wire_field",
     "youtube_main":  {"privacy": "private", "publish_at": "2026-12-12T15:00:00Z"},
     "youtube_short": {"privacy": "private", "publish_at": "2026-12-12T15:00:00Z"},
     "tiktok": true}
  ]
}
Leave a target out to skip it. publish_at is UTC; YouTube keeps the video private until then.
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import meta  # noqa: E402
import tiktok  # noqa: E402
import youtube  # noqa: E402

LEDGER = HERE / "published.jsonl"
TARGETS = ("youtube_main", "youtube_short", "tiktok")


def by_hand():
    """already_posted.txt: '<episode>' (everything is up) or '<episode> <target>' per line."""
    f, out = HERE / "already_posted.txt", set()
    if f.exists():
        for line in f.read_text().splitlines():
            parts = line.split("#")[0].split()
            if parts:
                out |= {(parts[0], t) for t in (parts[1:] or TARGETS)}
    return out


def rows():
    return [json.loads(x) for x in LEDGER.read_text().splitlines()] if LEDGER.exists() else []


def done():
    return {(r["ep"], r["target"]) for r in rows() if r.get("ok")} | by_hand()


def private_unscheduled():
    """{(ep, target): video_id} for uploads that are private with no go-public time yet (like a private test)."""
    out = {}
    for r in rows():
        res = r.get("result") or {}
        if r.get("ok") and res.get("video_id") and r["target"] != "tiktok":
            if res.get("privacy") == "private" and not res.get("publish_at"):
                out[(r["ep"], r["target"])] = res["video_id"]
            else:
                out.pop((r["ep"], r["target"]), None)
    return out


def set_times():
    """{video_id: the go-public time last recorded for it}"""
    out = {}
    for r in rows():
        res = r.get("result") or {}
        if r.get("ok") and res.get("video_id"):
            out[res["video_id"]] = res.get("publish_at")
    return out


def same_time(a, b, now=None):
    """True when the recorded go-public time `a` already honours the requested time `b`.
    A requested time that was too close (or past) gets pushed to now+20 min when it is set,
    so a recorded time at or after a requested time that has already passed counts as done.
    Without this, every later run would move it again, and a video already public would be
    set back to private."""
    if not a or not b:
        return a == b
    f = lambda x: dt.datetime.fromisoformat(x.replace("Z", "+00:00"))  # noqa: E731
    now = now or dt.datetime.now(dt.timezone.utc)
    if f(a) == f(b):
        return True
    return f(b) < now + dt.timedelta(minutes=20) and f(a) >= f(b)


def record(row):
    with LEDGER.open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    # Stage the ledger right away. A workflow that checks out only some folders can't `git add` it later
    # without --sparse, and a lost record means the same video is uploaded again on the next run.
    subprocess.run(["git", "-C", str(HERE), "add", "--sparse", "-f", str(LEDGER)], capture_output=True)


REQUESTS = HERE / "requests"
MAX_PER_RUN = 8  # YouTube stopped Chombe Kids at 13 uploads in a day; stay well under that


def pending(hours, now=None):
    """Targets from every approved request that go public within `hours` and aren't done yet.
    A week's yes is one request file; this uploads it a day or so ahead, a few at a time."""
    now = now or dt.datetime.now(dt.timezone.utc)
    soon, skip, out = now + dt.timedelta(hours=hours), done(), []
    for f in sorted(REQUESTS.glob("*.json")):
        req = json.loads(f.read_text())
        if not req.get("approved", {}).get("by"):
            continue
        for it in req["items"]:
            for target in TARGETS:
                o = it.get(target)
                if not o:
                    continue
                o = o if isinstance(o, dict) else {}
                if o.get("hold"):
                    continue  # being fixed; released by clearing "hold" once the new render is in
                if (it["ep"], target) in skip and not o.get("video_id"):
                    continue
                if o.get("video_id") and (it["ep"], target) not in private_unscheduled():
                    if same_time(set_times().get(o["video_id"]), o.get("publish_at"), now):
                        continue  # its go-public time is already set to this
                when = o.get("publish_at")
                if when and dt.datetime.fromisoformat(when.replace("Z", "+00:00")) > soon:
                    continue
                if when and dt.datetime.fromisoformat(when.replace("Z", "+00:00")) < now + dt.timedelta(minutes=20):
                    o = dict(o, publish_at=(now + dt.timedelta(minutes=20)).strftime("%Y-%m-%dT%H:%M:%SZ"))
                out.append(({"ep": it["ep"], target: o or True}, f.name, when or ""))
    out.sort(key=lambda x: x[2])
    return out[:MAX_PER_RUN]


def run(items, dry_run, request_name):
    already, results, failed = done(), [], False
    for it in items:
        m = None  # built only when something is uploaded; a time change needs no files
        for target in TARGETS:
            opts = it.get(target)
            if not opts:
                continue
            o = opts if isinstance(opts, dict) else {}
            if (it["ep"], target) in already and not o.get("video_id"):
                results.append((it["ep"], target, "skipped: already published"))
                continue
            try:
                if o.get("video_id"):  # already uploaded privately: only set when it goes public
                    res = youtube.schedule(o["video_id"], o["publish_at"], dry_run=dry_run)
                else:
                    m = m or meta.build(it["ep"])
                    if target == "tiktok":
                        res = tiktok.send(m["tiktok"], dry_run=dry_run)
                    else:
                        res = youtube.upload(m[target], privacy=o.get("privacy", "private"),
                                             publish_at=o.get("publish_at"), dry_run=dry_run)
                ok = True
            except SystemExit as e:  # an API refusal: record it, carry on with the next one
                res, ok, failed = {"error": str(e)}, False, True
            results.append((it["ep"], target, res))
            if not dry_run:
                record({"ep": it["ep"], "target": target, "ok": ok, "result": res, "request": request_name,
                        "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
    return results, failed


def backfill_captions():
    """Add Amharic captions to uploads that went up without them (the sign-in of the day couldn't add them)."""
    rows_ = rows()
    fixed = {(r["ep"], r.get("for")) for r in rows_ if r.get("target") == "captions" and r.get("ok")}
    todo = []
    for r in rows_:
        res = r.get("result") or {}
        if r.get("ok") and res.get("video_id") and any("captions skipped" in n for n in res.get("notes", [])) \
                and (r["ep"], r["target"]) not in fixed and r["target"] in ("youtube_main", "youtube_short"):
            todo.append(r)
    if not todo:
        return
    tok = youtube.caption_token()
    if not tok:
        print(f"Captions still missing on {len(todo)} uploads; no sign-in that can add them.")
        return
    for r in todo:
        ep, vid = r["ep"], r["result"]["video_id"]
        meta_ = subprocess.run(["git", "-C", str(HERE), "show", f"HEAD:edu-video/out/{ep}/publish.json"], capture_output=True)
        try:
            cands = ["edu-video/" + json.loads(meta_.stdout)[r["target"]]["captions"]]
        except Exception:
            cands = [f"edu-video/out/{ep}/{ep}_youtube_am.srt"] if r["target"] == "youtube_main" else \
                [f"edu-video/out/{ep}/{ep}_am.srt", f"edu-video/out/{ep}/{ep}_tiktok_am.srt"]
        for rel in cands:
            got = subprocess.run(["git", "-C", str(HERE), "show", f"HEAD:{rel}"], capture_output=True)
            if not got.returncode and got.stdout:
                break
        if got.returncode or not got.stdout:
            print(f"captions for {ep}: no subtitle file")
            continue
        try:
            youtube.add_captions(vid, got.stdout, tok)
            record({"ep": ep, "target": "captions", "for": r["target"], "ok": True, "result": {"video_id": vid},
                    "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
            print(f"captions added: {ep} ({vid})")
        except SystemExit as e:
            print(f"captions for {ep} failed: {str(e)[:200]}")


def refresh_description_links(cap=3000):
    """After the uploads: previous/next-lesson links in descriptions, within what is left of today's API quota."""
    try:
        sys.path.insert(0, str(HERE.parents[1] / "youtube-hub"))
        import hub
        left = hub.QUOTA_BUDGET - hub.quota_used_today() - 1500  # keep room for the next run's uploads
    except Exception:
        left = 1500
    if min(cap, left) < 200:
        print("description links: skipped, daily API quota nearly used")
        return
    res = youtube.refresh_links(min(cap, left), dry_run=False)
    print(f"description links: {len(res['updated'])} updated, {res['units']} units")
    if res["updated"] or res["skipped"]:
        record({"ep": "_description_links", "target": "links", "ok": True, "at": res["at"],
                "result": {"units": res["units"], "updated": len(res["updated"]), "skipped": res["skipped"][:20]}})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("request", nargs="?")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ep", action="append", help="dry run only: episodes to check without a request file")
    ap.add_argument("--pending", type=float, metavar="HOURS",
                    help="upload whatever approved requests have going public in the next HOURS (the daily run)")
    a = ap.parse_args()
    if a.pending is not None:
        if not a.dry_run:
            try:
                backfill_captions()
            except Exception as e:  # never let this stop the uploads
                print(f"caption backfill skipped: {e}")
        todo, failed = pending(a.pending), False
        if not todo:
            print("Nothing due.")
        for item, name, _ in todo:
            results, f = run([item], a.dry_run, name)
            failed |= f
            for ep, target, res in results:
                print(f"\n== {ep} / {target}  ({name})")
                print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])
        if not a.dry_run:
            refresh_description_links()
        sys.exit(1 if failed else 0)
    if a.request:
        req = json.loads(Path(a.request).read_text())
        if not req.get("approved", {}).get("by"):
            sys.exit("Request has no 'approved' record; refusing to publish.")
        items, name = req["items"], Path(a.request).name
    elif a.dry_run and a.ep:
        items, name = [{"ep": e, "youtube_main": {"privacy": "private"}, "youtube_short": {"privacy": "private"},
                        "tiktok": True} for e in a.ep], "dry-run"
    else:
        sys.exit("Give a request file, or --dry-run with --ep.")
    results, failed = run(items, a.dry_run, name)
    for ep, target, res in results:
        print(f"\n== {ep} / {target}")
        print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
