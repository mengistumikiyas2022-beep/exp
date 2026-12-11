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


def done():
    rows = map(json.loads, LEDGER.read_text().splitlines()) if LEDGER.exists() else []
    return {(r["ep"], r["target"]) for r in rows if r.get("ok")} | by_hand()


def record(row):
    with LEDGER.open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def run(items, dry_run, request_name):
    already, results, failed = done(), [], False
    for it in items:
        m = meta.build(it["ep"])
        for target in TARGETS:
            opts = it.get(target)
            if not opts:
                continue
            if (it["ep"], target) in already:
                results.append((it["ep"], target, "skipped: already published"))
                continue
            try:
                if target == "tiktok":
                    res = tiktok.send(m["tiktok"], dry_run=dry_run)
                else:
                    o = opts if isinstance(opts, dict) else {}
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("request", nargs="?")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ep", action="append", help="dry run only: episodes to check without a request file")
    a = ap.parse_args()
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
