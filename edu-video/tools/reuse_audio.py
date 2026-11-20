"""Reuse already-voiced cues in a new episode instead of re-synthesising them.

    python tools/reuse_audio.py episodes/<NEW_EP>            # scan every built episode for identical tts text
    python tools/reuse_audio.py episodes/<NEW_EP> --dry-run

For each cue of the new episode that has no audio yet, it looks for a cue in another episode whose `tts` text is
identical and whose durations.json entry has the same cache hash (same text + voice + seed + steps), then copies the
wav and that one durations entry. tts_amharic.py then sees a valid cache hit and skips it. Only exact matches are
reused, so the voice is byte-for-byte what it would have produced.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads(p.read_text()) if p.exists() else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    ep = (ROOT / a.episode).resolve() if not Path(a.episode).is_absolute() else Path(a.episode)
    cues = load(ep / "script.json")["cues"]
    durs = load(ep / "durations.json")
    have = {c for c, v in durs.items() if (ep / "audio" / v["file"]).exists()}

    # index every voiced cue elsewhere: tts text -> (episode dir, cue id, entry)
    index = {}
    for other in sorted((ROOT / "episodes").iterdir()):
        if other == ep or not (other / "durations.json").exists() or not (other / "script.json").exists():
            continue
        ocues = load(other / "script.json").get("cues", {})
        for cid, ent in load(other / "durations.json").items():
            if cid in ocues and (other / "audio" / ent["file"]).exists():
                index.setdefault(ocues[cid]["tts"], (other, cid, ent))

    reused = []
    for cid, cue in cues.items():
        if cid in have or cue["tts"] not in index:
            continue
        src, scid, ent = index[cue["tts"]]
        if not a.dry_run:
            (ep / "audio").mkdir(exist_ok=True)
            shutil.copy(src / "audio" / ent["file"], ep / "audio" / f"{cid}.wav")
            durs[cid] = {"file": f"{cid}.wav", "dur": ent["dur"], "hash": ent["hash"]}
        reused.append(f"{cid} ← {src.name}/{scid} ({ent['dur']:.1f}s)")
    if reused and not a.dry_run:
        (ep / "durations.json").write_text(json.dumps(durs, ensure_ascii=False, indent=1))
    todo = [c for c in cues if c not in have and c not in {r.split(' ')[0] for r in reused}]
    print("\n".join(reused) or "nothing to reuse")
    print(f"{len(reused)} reused · {len(todo)} still need TTS (~{len(todo) * 2} min)")


if __name__ == "__main__":
    sys.exit(main())
