"""Pre-TTS script lint: catch narration problems before spending ~2 min of CPU per cue.

    python tools/lint_script.py episodes/<EP>        # exit 1 on errors, prints warnings too

Checks every cue:
  ERROR  public-copy rule (same BANNED words as make_kit) in sub or tts
  ERROR  Latin letters or digits left in `tts` (the voice reads Ge'ez only: transliterate, spell numbers out)
  WARN   estimated length > 12 s (0.155 s/char + 0.4) — long cues are where the voice and the ASR check fail
  WARN   more than 3 sentences (።) in one cue — split it
  WARN   cue on a timeline but missing from cues, or cue defined but unused
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
try:
    from make_kit import BANNED  # noqa: E402
except Exception:  # make_kit may import heavy deps; fall back to the same pattern
    BANNED = re.compile(r"temari|archive|ministry|ሚኒስቴር|EAES|NEAEA|\bAI\b|OmniVoice|affiliat|ግንኙነት የለንም", re.I)

LATIN = re.compile(r"[A-Za-z0-9]")


def main():
    ep = Path(sys.argv[1])
    s = json.loads((ep / "script.json").read_text())
    cues = s["cues"]
    errors, warns = [], []
    for cid, c in cues.items():
        for field in ("sub", "tts"):
            m = BANNED.search(c.get(field, ""))
            if m:
                errors.append(f"{cid}.{field}: banned public term '{m.group(0)}'")
        bad = sorted(set(LATIN.findall(c["tts"])))
        if bad:
            errors.append(f"{cid}.tts: Latin letters/digits {''.join(bad)} — transliterate / spell out")
        est = 0.155 * len(c["tts"]) + 0.4
        if est > 12.0:
            warns.append(f"{cid}: ~{est:.1f}s spoken — consider splitting (long cues fail the voice/ASR more often)")
        n = c["tts"].count("።")
        if n > 3 and "opt" not in cid:   # option read-outs are naturally one sentence per option
            warns.append(f"{cid}: {n} sentences in one cue — split it")
        if len(re.findall(r"(?:^|[\s።፣?!])[^\s።፣?!]{1,4}[?]", c["tts"])) >= 2:
            warns.append(f"{cid}: several one-word questions (e.g. 'ኬቭ? ዴን?') — the voice tends to repeat/garble them;"
                         " join them into one sentence")
    used = {cid for ids in s["timelines"].values() for cid in ids}
    for cid in sorted(used - set(cues)):
        errors.append(f"timeline uses '{cid}' but it is not in cues")
    for cid in sorted(set(cues) - used):
        warns.append(f"cue '{cid}' is defined but on no timeline")
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"{len(cues)} cues · {len(errors)} errors · {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
