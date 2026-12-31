"""TikTok trailer for a Matric QA lesson: hook + question + countdown from the lesson's own 9:16 cut,
then a hard cut to an end card that sends viewers to the full lesson on YouTube.
No new narration: it reuses the lesson's recorded audio. Output: tiktok/out/<ep>.mp4 + <ep>.json (caption).
Usage: python tiktok/make_trailer.py <ep> [<ep> ...]   (run from edu-video/, mp4s come from git if missing)
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tiktok" / "out"
FB = "/usr/share/fonts/truetype/noto/NotoSansEthiopic-Bold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSansEthiopic-Regular.ttf"
W, H, GAP = 1080, 1920, 0.28
BG, INK, YEL, RED = (14, 17, 22), (236, 239, 244), (250, 204, 21), (239, 68, 68)
BANNED = re.compile(r"temari|archive|ministry|ሚኒስቴር|EAES|NEAEA|\bAI\b|OmniVoice|affiliat|ግንኙነት የለንም", re.I)
SUBJ = {"biology": "ባዮሎጂ", "chemistry": "ኬሚስትሪ", "physics": "ፊዚክስ", "maths_natural": "ሒሳብ (Natural)",
        "maths_social": "ሒሳብ (Social)", "english": "እንግሊዝኛ", "sat": "SAT", "economics": "ኢኮኖሚክስ",
        "geography": "ጂኦግራፊ", "history": "ታሪክ", "civics": "ሲቪክስ"}


def sh(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout


LB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


class Mixed:
    """Ethiopic font for Ge'ez letters, a Latin font for everything else (Noto Sans Ethiopic has no Latin)."""
    def __init__(self, sz, bold=True):
        self.size, self.bold = sz, bold
        self.eth = ImageFont.truetype(FB if bold else FR, sz)
        self.lat = ImageFont.truetype(LB if bold else LR, int(sz * 0.92))

    def runs(self, text):
        out = []
        for ch in text:
            f = self.eth if "\u1200" <= ch <= "\u139f" or "\u2d80" <= ch <= "\u2ddf" else self.lat
            if ch == " " and out:
                f = out[-1][0]
            if out and out[-1][0] is f:
                out[-1][1] += ch
            else:
                out.append([f, ch])
        return out

    def width(self, d, text):
        return sum(d.textlength(t, font=f) for f, t in self.runs(text))

    def draw(self, d, x, y, text, fill):
        for f, t in self.runs(text):
            dy = 0 if f is self.eth else self.size * 0.06
            d.text((x, y + dy), t, font=f, fill=fill)
            x += d.textlength(t, font=f)


def font(sz, bold=True):
    return Mixed(sz, bold)


def centered(d, y, text, f, fill, maxw=960):
    while f.width(d, text) > maxw and f.size > 28:
        f = Mixed(f.size - 2, f.bold)
    f.draw(d, (W - f.width(d, text)) / 2, y, text, fill)
    return y + f.size * 1.35


def pill(d, y, text, f, fg, bg, pad=26):
    tw = f.width(d, text)
    x0 = (W - tw) / 2 - pad
    d.rounded_rectangle([x0, y, x0 + tw + 2 * pad, y + f.size * 1.5], radius=f.size * 0.6, fill=bg)
    f.draw(d, x0 + pad, y + f.size * 0.18, text, fg)
    return y + f.size * 1.5


def end_card(path, subj_am, qn):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    av = ROOT / "assets/brand/channel_avatar_800.png"
    y = 330
    if av.exists():
        a = Image.open(av).convert("RGBA").resize((260, 260))
        m = Image.new("L", a.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 259, 259], fill=255)
        im.paste(a, ((W - 260) // 2, y), m); y += 300
    y = centered(d, y, "መልሱ ምንድነው?", font(96), YEL) + 10
    y = centered(d, y, "ሙሉውን ትምህርትና መልሱን", font(56), INK)
    y = centered(d, y, "YouTube ላይ ይመልከቱ", font(56), INK) + 30
    y = pill(d, y, "Matric QA  ·  @Matricexamqa", font(54), INK, RED) + 40
    y = centered(d, y, "YouTube ላይ ፈልጉ፦", font(40, False), (160, 168, 180))
    y = centered(d, y, f"Matric QA {subj_am} ጥያቄ {qn}", font(52), YEL) + 30
    y = centered(d, y, "በየቀኑ 4 አዲስ ትምህርቶች · Subscribe ያድርጉ", font(46), INK)
    centered(d, y + 10, "መልሳችሁን comment ላይ ጻፉ", font(40, False), (160, 168, 180))
    im.save(path)


def banner(path):
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(40); t = "ሙሉው ትምህርት በ YouTube · Matric QA"
    tw = f.width(d, t); x0 = (W - tw) / 2 - 24
    d.rounded_rectangle([x0, 20, x0 + tw + 48, 100], radius=36, fill=(239, 68, 68, 235))
    f.draw(d, x0 + 24, 30, t, INK)
    im.save(path)


def src_mp4(ep, tmp):
    rel = f"edu-video/out/{ep}/{ep}_tiktok_9x16.mp4"
    p = ROOT / "out" / ep / f"{ep}_tiktok_9x16.mp4"
    if p.exists() and p.stat().st_size > 100000:
        return p
    q = Path(tmp) / f"{ep}.mp4"
    with open(q, "wb") as fh:
        subprocess.run(["git", "-C", str(ROOT), "show", f"FETCH_HEAD:{rel}"], stdout=fh, check=True)
    return q


def make(ep, yt_id):
    epd = ROOT / "episodes" / ep
    s = json.loads((epd / "script.json").read_text()); du = json.loads((epd / "durations.json").read_text())
    tl = s["timelines"]["tiktok"]
    stop = next(i for i, c in enumerate(tl) if "pause" in c)
    cut = sum(du[c]["dur"] + GAP for c in tl[: stop + 1]) - 0.1
    m = re.match(r"\d+_(.+)_q(\d+)_", ep); subj, qn = m.group(1), int(m.group(2))
    subj_am = SUBJ.get(subj, subj)
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = src_mp4(ep, tmp)
        end_card(f"{tmp}/end.png", subj_am, qn); banner(f"{tmp}/ban.png")
        ding = ROOT / "assets/sfx/whoosh.wav"
        out = OUT / f"{ep}.mp4"
        fc = ("[0:v]trim=0:{c},setpts=PTS-STARTPTS,scale=1080:1920,fps=30[v0];"
              "[v0][2:v]overlay=0:130[v1];"
              "[1:v]scale=1080:1920,fps=30,trim=0:5,setpts=PTS-STARTPTS,"
              "zoompan=z='min(1.0+0.0008*on,1.04)':d=1:s=1080x1920:fps=30[v2];"
              "[0:a]atrim=0:{c},asetpts=PTS-STARTPTS,afade=t=out:st={f}:d=0.12[a0];"
              "[3:a]aresample=48000,apad,atrim=0:5,volume=0.8[a2];"
              "[v1][a0][v2][a2]concat=n=2:v=1:a=1[v][a]").format(c=f"{cut:.2f}", f=f"{cut-0.12:.2f}")
        sh("ffmpeg", "-y", "-v", "error", "-i", str(src), "-loop", "1", "-t", "5", "-i", f"{tmp}/end.png",
           "-i", f"{tmp}/ban.png", "-i", str(ding), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", str(out))
    hook = s["cues"][s["timelines"]["tiktok"][0]]["sub"]
    kit = json.loads((epd / "kit.json").read_text())
    tags = " ".join(dict.fromkeys(["#ማትሪክ", "#Matric", "#Ethiopia", "#EUEE", "#Grade12"] + kit.get("hashtags", [])[2:4] + ["#fyp"]))
    ctas = ["መልሱና ሙሉ ማብራሪያው YouTube ላይ ነው 👉 Matric QA (@Matricexamqa)",
            "መልሱን ማወቅ ይፈልጋሉ? ሙሉ ትምህርቱ YouTube ላይ ነው 👉 Matric QA",
            "ሙሉውን ማብራሪያ YouTube ላይ ይመልከቱ 👉 @Matricexamqa",
            "ትክክለኛው መልስ ከነምክንያቱ YouTube ላይ ነው 👉 Matric QA"]
    cta = ctas[sum(map(ord, ep)) % len(ctas)]
    cap = (f"{hook}\n{cta}\n"
           f"YouTube ላይ ፈልጉ፦ Matric QA {subj_am} ጥያቄ {qn}\nመልሳችሁን comment ላይ ጻፉ 👇\n{tags}")
    assert not BANNED.search(cap), cap
    secs = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)))
    meta = {"ep": ep, "file": f"tiktok/out/{ep}.mp4", "seconds": round(secs, 1), "cut_at": round(cut, 2),
            "youtube_id": yt_id, "search": f"Matric QA {subj_am} ጥያቄ {qn}", "caption": cap}
    (OUT / f"{ep}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(ep, meta["seconds"], "s, cut", meta["cut_at"])


if __name__ == "__main__":
    pub = {}
    for l in (ROOT / "publish/published.jsonl").read_text().splitlines():
        d = json.loads(l); r = d.get("result") or {}
        if d["target"] == "youtube_main" and r.get("video_id"):
            pub[d["ep"]] = r["video_id"]
    for ep in sys.argv[1:]:
        make(ep, pub.get(ep))
