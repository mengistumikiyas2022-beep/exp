"""out/catalog/index.html: one page listing every built 2017 episode — subject, question, topic, answer, lengths,
answer-check flag and a link to its upload kit. Internal working page for the channel owner (not public copy).

    python tools/make_catalog.py
Kit links come from series/kit_urls.json (episode name → published kit URL); add each new kit there when published.
"""
import html
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "catalog"
ORDER = ["physics", "chemistry", "biology", "maths_natural", "maths_social", "english", "sat", "economics",
         "geography", "history"]


def length(p):
    if not p.exists():
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    try:
        s = float(r.stdout.strip())
    except ValueError:
        return None
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main():
    urls = json.loads((ROOT / "series" / "kit_urls.json").read_text())
    rows_by_subj = {}
    for ep in sorted((ROOT / "episodes").glob("2017_*")):
        name = ep.name
        yt = length(ROOT / "out" / name / f"{name}_youtube_16x9.mp4")
        if not yt or not (ep / "kit.json").exists():
            continue
        subj = name[5:name.index("_q")]
        kit = json.loads((ep / "kit.json").read_text())
        q = json.loads((ep / "script.json").read_text())["question"]
        sid = f"2017_{subj}"
        man = json.loads((ROOT / "series" / f"{sid}.json").read_text())
        mq = next((x for x in man["questions"] if x["n"] == kit["n"]), {})
        qmd = (ep / "question.md").read_text() if (ep / "question.md").exists() else ""
        rows_by_subj.setdefault(subj, []).append(dict(
            n=kit["n"], topic=kit.get("topic_title", ""), stem=q["stem"], answer=q.get("key") or "?",
            paper_key=mq.get("key"), flag="⚠️ Answer check" in qmd or "⚠ Answer check" in qmd,
            yt=yt, tt=length(ROOT / "out" / name / f"{name}_tiktok_9x16.mp4"), url=urls.get(name)))
    total = sum(len(v) for v in rows_by_subj.values())
    sections = []
    for subj in ORDER:
        rows = sorted(rows_by_subj.get(subj, []), key=lambda r: r["n"])
        if not rows:
            continue
        pl = json.loads((ROOT / "series" / f"2017_{subj}_playlist.json").read_text())
        trs = []
        for r in rows:
            src = ("matches paper key" if r["paper_key"] == r["answer"] else
                   "no key on paper — our answer" if not r["paper_key"] else f"paper key {r['paper_key']}")
            check = '<span class="flag">teacher check</span>' if r["flag"] or not r["paper_key"] else ""
            link = f'<a href="{html.escape(r["url"])}">upload kit</a>' if r["url"] else "—"
            trs.append(f"""<tr><td class="n">Q{r['n']}</td>
<td><div class="topic">{html.escape(r['topic'])}</div><div class="stem">{html.escape(r['stem'][:140])}</div></td>
<td class="ans"><b>{html.escape(r['answer'])}</b><div class="src">{src}</div>{check}</td>
<td class="len">{r['yt']}<br><span>{r['tt'] or ''}</span></td><td>{link}</td></tr>""")
        sections.append(f"""<section><h2>{html.escape(pl['subj_am'])} <span>{html.escape(pl['subj_en'])}</span>
<em>{len(rows)} built</em></h2><div class="scroll"><table><thead><tr><th></th><th>Question</th><th>Answer</th>
<th>YouTube<br>TikTok</th><th></th></tr></thead><tbody>{''.join(trs)}</tbody></table></div></section>""")
    page = f"""<title>Matric Episode Catalogue</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Ethiopic:wght@400;700&family=Inter:wght@400;600;700&display=swap">
<style>
:root {{ --bg:#F6F4EE; --fg:#1D1B16; --mut:#6B655A; --line:#DDD6C8; --card:#FFFFFF; --acc:#5B21B6; --flag:#B45309; --flagbg:#FEF3C7; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#0E1116; --fg:#ECE8DF; --mut:#9A9384; --line:#2A2F38; --card:#161A21; --acc:#A78BFA; --flag:#FBBF24; --flagbg:#3A2C0B; color-scheme:dark }} }}
:root[data-theme="dark"] {{ --bg:#0E1116; --fg:#ECE8DF; --mut:#9A9384; --line:#2A2F38; --card:#161A21; --acc:#A78BFA; --flag:#FBBF24; --flagbg:#3A2C0B; color-scheme:dark }}
body {{ background:var(--bg); color:var(--fg); font:15px/1.5 Inter,"Noto Sans Ethiopic",system-ui,sans-serif; }}
main {{ max-width:980px; margin:0 auto; padding-block:28px 56px; padding-left:max(16px,env(safe-area-inset-left,0px)); padding-right:max(16px,env(safe-area-inset-right,0px)); }}
h1 {{ font-size:1.7rem; margin:0 0 4px; text-wrap:balance; }} .lede {{ color:var(--mut); margin:0 0 24px; }}
section {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:14px 16px; margin:0 0 16px; }}
h2 {{ font-family:"Noto Sans Ethiopic",Inter,sans-serif; font-size:1.2rem; margin:0 0 8px; display:flex; gap:10px; align-items:baseline; flex-wrap:wrap; }}
h2 span {{ color:var(--acc); font:700 .8rem Inter,sans-serif; letter-spacing:.06em; }} h2 em {{ margin-left:auto; color:var(--mut); font:400 .85rem Inter,sans-serif; font-style:normal; }}
.scroll {{ overflow-x:auto; }} table {{ width:100%; border-collapse:collapse; min-width:560px; }}
th {{ text-align:left; font-size:.72rem; letter-spacing:.06em; text-transform:uppercase; color:var(--mut); padding:6px 8px; border-bottom:1px solid var(--line); }}
td {{ padding:10px 8px; border-bottom:1px solid var(--line); vertical-align:top; }} tr:last-child td {{ border-bottom:0; }}
.n {{ font-weight:700; color:var(--acc); white-space:nowrap; }} .topic {{ font-weight:600; }} .stem {{ color:var(--mut); font-size:.86rem; }}
.ans b {{ font-size:1.15rem; }} .src {{ color:var(--mut); font-size:.78rem; }} .len {{ font-variant-numeric:tabular-nums; white-space:nowrap; }} .len span {{ color:var(--mut); }}
.flag {{ display:inline-block; margin-top:4px; background:var(--flagbg); color:var(--flag); font-size:.72rem; font-weight:700; border-radius:999px; padding:1px 8px; }}
a {{ color:var(--acc); font-weight:600; white-space:nowrap; }}
</style>
<main><h1>2017 matric series — episode catalogue</h1>
<p class="lede">{total} episodes built. Each row links to its upload kit (titles, descriptions, tags, thumbnails, Shorts/TikTok copy).
Rows marked <span class="flag">teacher check</span> have no answer key on the paper or a flagged answer — worth a teacher's glance before posting.</p>
{''.join(sections)}</main>"""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(page)
    print(f"wrote {OUT / 'index.html'} ({total} episodes)")


if __name__ == "__main__":
    main()
