#!/usr/bin/env python3
"""Build out/<ep>/publish.json: everything the uploaders need for one finished episode.

    python publish/meta.py 2017_physics_q06_wire_field

Reads the same inputs as pipeline/make_kit.py (episodes/<ep>/kit.json, script.json, out/<ep>/ files) and
checks platform limits. Exits non-zero, writing nothing, if a check fails, so a bad episode never gets posted.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pipeline"))
from make_kit import BANNED  # noqa: E402  (the series' public-copy rule)

YT_TITLE_MAX, YT_DESC_MAX, YT_TAGS_MAX = 100, 5000, 500
SHORT_MAX_S = 180      # YouTube Shorts limit
TIKTOK_MAX_S = 600     # TikTok upload limit for API clients (the series' own cap is 59.5 s)


def duration(p: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def size_wh(p: Path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout
    w, h = out.strip().split(",")[:2]
    return int(w), int(h)


CONFIG = Path(__file__).with_name("config.json")


def playlist_for(series):
    """Playlist id for a series, if Mike has filled publish/config.json; None otherwise."""
    if CONFIG.exists():
        return json.loads(CONFIG.read_text()).get("playlists", {}).get(series) or None
    return None


import re  # noqa: E402

_SUP = str.maketrans("0123456789+-−()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾ⁿ")


def _sup(m):
    t = m.group(1)
    return t.translate(_SUP) if all(c in "0123456789+-−()n" for c in t) else "^(" + t + ")"


_TEX = [(r"\[IMG:[^\]]*\]", "(ስዕሉ በቪዲዮው ውስጥ አለ)"), ("\ufeff", ""),
        (r"\\mathbb\{R\}", "ℝ"), (r"\\mathbb\{Z\}", "ℤ"), (r"\\mathbb\{N\}", "ℕ"), (r"\\in\b", "∈"),
        (r"\\le(q)?\b", "≤"), (r"\\ge(q)?\b", "≥"), (r"\\neq?\b", "≠"), (r"\\times\b", "×"), (r"\\cdot\b", "·"),
        (r"\\pi\b", "π"), (r"\\sqrt\{([^{}]*)\}", r"√(\1)"), (r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)"),
        (r"\\left|\\right", ""), (r"\\,|\\;|\\!|\\quad", " "),
        (r"\\(mathrm|text|mathbf|operatorname|widehat|hat)\{([^{}]*)\}", r"\2"),
        (r"\\overline\{([^{}]*)\}", lambda m: "".join(c + "\u0305" for c in m.group(1))),
        (r"\^\{?\\circ\}?", "°"), (r"\\circ\b", "°"), (r"\\angle\b", "∠"), (r"\\cup\b", "∪"), (r"\\cap\b", "∩"),
        (r"\\infty\b", "∞"), (r"\\(sin|cos|tan|csc|sec|cot|log|ln)\b", r"\1"),
        (r"\\begin\{[a-z]*matrix\}(.*?)\\end\{[a-z]*matrix\}",
         lambda m: "[ " + re.sub(r"\s*&\s*", "  ", m.group(1)).replace("\\\\", " ; ").strip() + " ]"),
        (r"\\begin\{cases\}(.*?)\\end\{cases\}",
         lambda m: re.sub(r"\s*&\s*", " ", m.group(1)).replace("\\\\", ";").strip()),
        (r"\^\{([^{}]*)\}", _sup), (r"\^([0-9n])", _sup), (r"_\{([^{}]*)\}", r"(\1)"), (r"\\([{}%&])", r"\1")]


def plain(text):
    """Exam wording as readable text for YouTube: no LaTeX marks, no picture links, no < or >."""
    for pat, rep in _TEX:
        text = re.sub(pat, rep, text, flags=re.S)
    return safe(text.replace("$", ""))


def safe(text):
    """YouTube refuses < and > anywhere in a title or description."""
    return text.replace("<", "＜").replace(">", "＞")


def description(kit, q, chapters, playlist=None):
    opts = "\n".join(f"{L}. {plain(t)}" for L, t in q["options"].items())
    return safe(kit["desc_hook"] + "\n\n📌 ጥያቄው (exact exam wording)\n" + plain(q["stem"]) + "\n" + opts +
            "\n\n⏸️ መልሱን ከማየታችሁ በፊት ቪዲዮውን አቁሙና ገምቱ — መልሳችሁን comment ላይ ጻፉ 👇"
            "\n\n⏱️ Chapters\n" + chapters +
            "\n\n🧠 በዚህ ቪዲዮ የምትማሩት\n" + "\n".join("• " + b for b in kit["learn"]) +
            "\n\n▶️ ቀጣይ ክፍል፦ " + kit["next"] +
            "\n🔔 Subscribe አድርጉና ደወሉን ተጫኑ — ሙሉውን ፈተና ጥያቄ በጥያቄ እንፈታለን፤ አንዱም እንዳያመልጣችሁ!" +
            (f"\n📚 ሙሉ ተከታታይ፦ https://www.youtube.com/playlist?list={playlist}" if playlist else "") +
            "\n\n" + " ".join(kit["hashtags"]))


def lesson_video_id(ep_name):
    """The long lesson's video id from publish/published.jsonl, once it has been uploaded."""
    led, vid = Path(__file__).with_name("published.jsonl"), None
    for x in led.read_text().splitlines() if led.exists() else []:
        r = json.loads(x) if x.strip() else {}
        if r.get("ok") and r.get("ep") == ep_name and r.get("target") == "youtube_main":
            vid = (r.get("result") or {}).get("video_id") or vid
    return vid


def with_lesson_link(desc, ep_name):
    """A lesson's Short points to the full lesson: a link line before the hashtags."""
    vid = lesson_video_id(ep_name)
    if not vid or vid in desc:
        return desc
    lines = desc.rstrip().split("\n")
    at = len(lines) - 1 if lines[-1].lstrip().startswith("#") else len(lines)
    lines.insert(at, f"▶️ ሙሉ ትምህርቱ፦ https://youtu.be/{vid}")
    return "\n".join(lines)


def tags_fit(tags):
    kept, n = [], 0
    for t in tags:
        cost = len(t) + (2 if " " in t else 0) + (1 if kept else 0)
        if n + cost > YT_TAGS_MAX:
            break
        kept.append(t)
        n += cost
    return kept


def build_promo(ep_name, kit, out):
    """A daily promo is one vertical Short: out/<ep>/<ep>_9x16.mp4 with its Amharic captions."""
    mp4, srt = out / f"{ep_name}_9x16.mp4", out / f"{ep_name}_am.srt"
    missing = [str(p.relative_to(ROOT)) for p in (mp4, srt) if not p.exists()]
    if missing:
        raise SystemExit(f"{ep_name}: missing " + ", ".join(missing))
    secs, (w, h) = duration(mp4), size_wh(mp4)
    checks = {"Short title length": len(kit["shorts_title"]) <= YT_TITLE_MAX,
              "description length": len(kit["shorts_desc"]) <= YT_DESC_MAX,
              "Short is vertical": h > w, "Short is 3 min or less": secs <= SHORT_MAX_S}
    for name in ("shorts_title", "shorts_desc"):
        checks[f"public-copy rule ({name})"] = BANNED.search(kit[name]) is None
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        raise SystemExit(f"{ep_name}: failed checks: {', '.join(failed)}")
    rel = lambda p: str(p.relative_to(ROOT))  # noqa: E731
    meta = {"ep": ep_name,
            "youtube_short": {"file": rel(mp4), "captions": rel(srt), "seconds": round(secs, 1),
                              "title": kit["shorts_title"], "description": kit["shorts_desc"],
                              "tags": tags_fit(kit["tags"]), "category_id": "27", "language": "am"},
            "checks": sorted(checks)}
    (out / "publish.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    return meta


def build(ep_name: str) -> dict:
    ep, out = ROOT / "episodes" / ep_name, ROOT / "out" / ep_name
    kit = json.loads((ep / "kit.json").read_text())
    if kit.get("kind") == "promo":
        return build_promo(ep_name, kit, out)
    q = json.loads((ep / "script.json").read_text())["question"]
    yt_mp4, tt_mp4 = out / f"{ep_name}_youtube_16x9.mp4", out / f"{ep_name}_tiktok_9x16.mp4"
    srt, chapters_txt = out / f"{ep_name}_youtube_am.srt", out / f"{ep_name}_youtube_chapters.txt"
    thumb = out / f"{ep_name}_thumbnail.png"

    problems = []
    for p in (yt_mp4, tt_mp4, srt, chapters_txt, thumb):
        if not p.exists():
            problems.append(f"missing {p.relative_to(ROOT)}")
    if problems:
        raise SystemExit(f"{ep_name}: " + "; ".join(problems))

    title = safe(kit["titles"][0])
    playlist = playlist_for(kit.get("series"))
    desc = description(kit, q, chapters_txt.read_text().strip(), playlist)
    short_title, short_desc = kit["shorts_title"], with_lesson_link(kit["shorts_desc"], ep_name)
    tiktok_caption = kit["tiktok"]
    tt_len, (tw, th) = duration(tt_mp4), size_wh(tt_mp4)

    checks = {
        "title length": len(title) <= YT_TITLE_MAX,
        "Shorts title length": len(short_title) <= YT_TITLE_MAX,
        "description length": len(desc) <= YT_DESC_MAX,
        "Short is vertical": th > tw,
        "Short is 3 min or less": tt_len <= SHORT_MAX_S,
        "TikTok length": tt_len <= TIKTOK_MAX_S,
        "TikTok caption length": len(tiktok_caption) <= 2200,
    }
    for name, text in dict(title=title, description=desc, short_title=short_title, short_desc=short_desc,
                           tiktok=tiktok_caption).items():
        hit = BANNED.search(text)
        checks[f"public-copy rule ({name})"] = hit is None
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        raise SystemExit(f"{ep_name}: failed checks: {', '.join(failed)}")

    rel = lambda p: str(p.relative_to(ROOT))  # noqa: E731
    meta = {
        "ep": ep_name,
        "youtube_main": {"file": rel(yt_mp4), "thumbnail": rel(thumb), "captions": rel(srt), "seconds": round(duration(yt_mp4), 1),
                         "title": title, "description": desc, "tags": tags_fit(kit["tags"]),
                         "category_id": "27", "language": "am", "playlist": playlist},
        "youtube_short": {"file": rel(tt_mp4), "seconds": round(tt_len, 1), "title": short_title,
                          "description": short_desc, "tags": tags_fit(kit["tags"]), "category_id": "27", "language": "am"},
        "tiktok": {"file": rel(tt_mp4), "seconds": round(tt_len, 1), "caption": tiktok_caption},
        "checks": sorted(checks),
    }
    (out / "publish.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    return meta


if __name__ == "__main__":
    for name in sys.argv[1:]:
        m = build(Path(name).name)
        parts = ", ".join(f"{k} {m[k]['seconds']} s" for k in ("youtube_main", "youtube_short") if k in m)
        print(f"{m['ep']}: ok ({len(m['checks'])} checks) {parts}")
