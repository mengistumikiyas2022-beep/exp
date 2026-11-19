"""out/playlists/index.html: copy-ready YouTube playlist title + description + cover for every series.

    python tools/make_playlists_kit.py            (re-run after each episode is marked done)
"""
import html, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pipeline"))
from make_kit import BANNED, playlist_desc  # noqa: E402

ORDER = [("Natural science · የተፈጥሮ ሳይንስ", ["2017_physics", "2017_chemistry", "2017_biology", "2017_maths_natural"]),
         ("Social science · የማህበራዊ ሳይንስ", ["2017_economics", "2017_geography", "2017_history", "2017_maths_social"]),
         ("Both streams · ለሁለቱም", ["2017_english", "2017_sat"]),
         ("2018 E.C.", ["2018_ec_physics_v1"])]
OUT = ROOT / "out/playlists"


def kits_for(sid):
    ks = {}
    for f in (ROOT / "episodes").glob("*/kit.json"):
        k = json.loads(f.read_text())
        if k.get("series", "2018_ec_physics_v1") == sid:
            ks[k["n"]] = k
    return ks


def main():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    groups = []
    for gname, sids in ORDER:
        cards = []
        for sid in sids:
            pl = json.loads((ROOT / f"series/{sid}_playlist.json").read_text())
            man = json.loads((ROOT / f"series/{sid}.json").read_text())
            done = sum(q.get("status") == "done" for q in man["questions"])
            ks = kits_for(sid)
            desc = playlist_desc(ks, 0, sid)      # lists only questions already marked done

            for v in (pl["title"], desc):
                if BANNED.search(v):
                    sys.exit(f"public-copy rule: {sid} mentions {BANNED.search(v).group(0)}")
            cover = ROOT / f"series/{sid}_playlist_cover.png"
            if sid == "2018_ec_physics_v1":
                cover = ROOT / "series/2018_ec_physics_playlist_cover.png"
            shutil.copy(cover, OUT / f"img/{sid}.png")
            cards.append(f'''
      <article class="pl" id="{sid}">
        <img src="img/{sid}.png" alt="Playlist cover: {html.escape(pl['year'])} ማትሪክ {html.escape(pl['subj_am'])}, {pl['total']} question tiles" loading="lazy">
        <div class="body">
          <h3>{html.escape(pl['year'])} · {html.escape(pl['subj_am'])} <span>{html.escape(pl['subj_en'].title())}</span></h3>
          <p class="meta">{pl['total']} questions · {done} published</p>
          <div class="field"><div class="fh"><b>Title</b><small class="count"></small><button type="button" class="copy">Copy</button></div><pre>{html.escape(pl['title'])}</pre></div>
          <div class="field"><div class="fh"><b>Description</b><small class="count"></small><button type="button" class="copy">Copy</button></div><pre>{html.escape(desc)}</pre></div>
        </div>
      </article>''')
        groups.append(f'<section><h2>{html.escape(gname)}</h2><div class="grid">{"".join(cards)}</div></section>')
    t = (ROOT / "tools/playlists_template.html").read_text().replace("{{GROUPS}}", "\n".join(groups))
    (OUT / "index.html").write_text(t)
    print("wrote", OUT / "index.html")


if __name__ == "__main__":
    main()
