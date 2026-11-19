"""Build out/<ep>/upload_kit.html: every box to paste into YouTube / Shorts / TikTok / Telegram.

    python pipeline/make_kit.py episodes/<ep>

Inputs: episodes/<ep>/kit.json (the per-episode copy), script.json (exact question),
out/<ep>/*_chapters.txt + the rendered mp4s (lengths) + the srt (end-screen start).
Public-copy rule: nothing about sources, ministries, AI or how the video is made.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANNED = re.compile(r"temari|archive|ministry|ሚኒስቴር|EAES|NEAEA|\bAI\b|OmniVoice|affiliat|ግንኙነት የለንም", re.I)


def mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def length(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def srt_start(srt, text_prefix):
    blocks = srt.read_text().split("\n\n")
    for b in blocks:
        lines = b.strip().splitlines()
        if len(lines) >= 3 and lines[2].startswith(text_prefix):
            h, m, rest = lines[1].split(" --> ")[0].split(":")
            return int(h) * 3600 + int(m) * 60 + float(rest.replace(",", "."))
    return None


def series_meta(sid):
    """series/<sid>.json (questions) + series/<sid>_playlist.json (playlist title/intro/outro, cover labels)."""
    man = json.loads((ROOT / f"series/{sid}.json").read_text())
    pl = json.loads((ROOT / f"series/{sid}_playlist.json").read_text())
    return man, pl


def playlist_desc(kit_all, current_n, sid):
    man, pl = series_meta(sid)
    lines, last = [], 0
    for q in sorted(man["questions"], key=lambda q: q["n"]):
        k = kit_all.get(q["n"])
        if k and (q.get("status") == "done" or q["n"] == current_n):   # only what is already out (or going out now)
            lines.append(f"Q{q['n']} · {k['topic_title']} — {k['playlist_hook']}")
            last = max(last, q["n"])
    lines.append(f"Q{last + 1} · በቅርቡ")
    return (pl["intro"] + "\n\n✅ በእያንዳንዱ ቪዲዮ\n• ጥያቄው ልክ ፈተናው ላይ እንደቀረበ\n• ቆም ብላችሁ የምታስቡበት 3… 2… 1…\n"
            "• መልሱና ምክንያቱ በአኒሜሽን — በዓይናችሁ ታያላችሁ\n• ብዙዎች የሚሳሳቱበት ወጥመድና የፈተና ምክር\n\n"
            "📋 ጥያቄዎች\n" + "\n".join(lines) + "\n\n"
            "💾 ይህን playlist “Save” አድርጉት — አዲስ ጥያቄ ሲጨመር እዚሁ ታገኙታላችሁ።\n🔔 Subscribe አድርጉ — ቀጣዩ ጥያቄ እንዳያመልጣችሁ!")


def main():
    ep = Path(sys.argv[1]).resolve()
    name = ep.name
    out = ROOT / "out" / name
    kit = json.loads((ep / "kit.json").read_text())
    q = json.loads((ep / "script.json").read_text())["question"]
    chapters = (out / f"{name}_youtube_chapters.txt").read_text().strip()
    yt, tt = length(out / f"{name}_youtube_16x9.mp4"), length(out / f"{name}_tiktok_9x16.mp4")
    end_from = srt_start(out / f"{name}_youtube_am.srt", "ቀጣይ ክፍል") or max(0, yt - 18)
    trap_at = next((ln.split()[0] for ln in chapters.splitlines() if "trap" in ln.lower()), "1:00")

    sid = kit.get("series", "2018_ec_physics_v1")
    _, pl = series_meta(sid)
    kit_all = {}
    for d in (ROOT / "episodes").glob("*/kit.json"):
        k = json.loads(d.read_text())
        if k.get("series", "2018_ec_physics_v1") == sid:
            kit_all[k["n"]] = k

    opts = "\n".join(f"{L}. {t}" for L, t in q["options"].items())
    desc = (kit["desc_hook"] + "\n\n📌 ጥያቄው (exact exam wording)\n" + q["stem"] + "\n" + opts +
            "\n\n⏸️ መልሱን ከማየታችሁ በፊት ቪዲዮውን አቁሙና ገምቱ — መልሳችሁን comment ላይ ጻፉ 👇"
            "\n\n⏱️ Chapters\n" + chapters +
            "\n\n🧠 በዚህ ቪዲዮ የምትማሩት\n" + "\n".join("• " + b for b in kit["learn"]) +
            "\n\n▶️ ቀጣይ ክፍል፦ " + kit["next"] +
            "\n🔔 Subscribe አድርጉና ደወሉን ተጫኑ — ሙሉውን የ2018 ፈተና ጥያቄ በጥያቄ እንፈታለን፤ አንዱም እንዳያመልጣችሁ!"
            "\n📚 ሙሉ ተከታታይ፦ [PLAYLIST LINK]\n\n" + " ".join(kit["hashtags"]))
    blocks = dict(title_main=kit["titles"][0], title_hook=kit["titles"][1], title_en=kit["titles"][2], description=desc,
                  tags=", ".join(kit["tags"]), pinned=kit["pinned"], poll_text=kit["poll_text"], poll_opts="\n".join(kit["poll_opts"]),
                  reply=kit["reply"], shorts_title=kit["shorts_title"], shorts_desc=kit["shorts_desc"], tiktok=kit["tiktok"],
                  telegram=kit["telegram"], playlist_title=pl["title"],
                  playlist_desc=playlist_desc(kit_all, kit["n"], sid))
    for k, v in blocks.items():
        if BANNED.search(v):
            sys.exit(f"public-copy rule: '{k}' mentions a banned term: {BANNED.search(v).group(0)}")

    figs = []
    for th in kit["thumbs"]:
        badge = '<span class="badge">Use first</span> ' if th.get("first") else ""
        figs.append(f'''          <figure>
            <img src="img/{th["img"]}" alt="{html.escape(th["alt"])}">
            <figcaption><strong>{badge}{html.escape(th["title"])}</strong>
              {html.escape(th["caption"])}
              <code>{name}_{th["file"]}</code></figcaption>
          </figure>''')
    thumbs = '<div class="thumbs">\n' + "\n".join(figs) + "\n        </div>"

    t = (ROOT / "pipeline/kit_template.html").read_text()
    for k, v in blocks.items():
        t = t.replace("{{" + k + "}}", html.escape(v, quote=False))
    for k, v in dict(QTAG=f"Q{kit['n']}", TOPIC_TITLE=html.escape(kit["topic_title"]), YT_LEN=mmss(yt), TT_LEN=mmss(tt),
                     EP=name, END_FROM=mmss(end_from), TRAP_AT=trap_at, THUMBS=thumbs,
                     CHANNEL=html.escape(pl.get("channel", "ማትሪክ በዓይን")), YEAR=pl["year"], SUBJ_AM=html.escape(pl["subj_am"]),
                     PL_SHORT=html.escape(pl["title"].split(" | ")[0])).items():
        t = t.replace("{{" + k + "}}", v)
    assert "{{" not in t, re.findall(r"\{\{\w+\}\}", t)
    (out / "upload_kit.html").write_text(t)
    print("wrote", out / "upload_kit.html", f"(YouTube {mmss(yt)}, TikTok {mmss(tt)}, end screen from {mmss(end_from)})")


if __name__ == "__main__":
    main()
