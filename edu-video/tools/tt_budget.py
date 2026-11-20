"""TikTok/Shorts length budget for an episode, before or after TTS.

    python tools/tt_budget.py episodes/<EP> [--limit 55]

Lists every cue on the TikTok timeline with its real voiced length (durations.json) or, if not voiced yet, the
draft estimate (0.155 s/char + 0.4 s, same as voicesync). Prints the total and, when it is over the limit, which
cues to shorten first: the longest ones that are TikTok-only (tt_*), then shared cues.
"""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--limit", type=float, default=55.0, help="narration budget in seconds (render adds ~2-4 s)")
    a = ap.parse_args()
    ep = Path(a.episode)
    s = json.loads((ep / "script.json").read_text())
    durs = json.loads((ep / "durations.json").read_text()) if (ep / "durations.json").exists() else {}
    rows, total = [], 0.0
    for cid in s["timelines"]["tiktok"]:
        if cid in durs:
            d, kind = durs[cid]["dur"], "voiced"
        else:
            d, kind = 0.155 * len(s["cues"][cid]["tts"]) + 0.4, "estimate"
        total += d
        rows.append((cid, d, kind))
    for cid, d, kind in rows:
        print(f"  {cid:12s} {d:5.1f}s  {kind}")
    print(f"TikTok narration: {total:.1f}s (budget {a.limit:.0f}s)")
    over = total - a.limit
    if over > 0:
        cand = sorted(rows, key=lambda r: (not r[0].startswith("tt_"), -r[1]))
        print(f"OVER by {over:.1f}s. Shorten first: " + ", ".join(f"{c} ({d:.0f}s)" for c, d, _ in cand[:3]))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
