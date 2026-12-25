"""Build one Chombe Kids episode: timeline -> voice track -> animation -> mix -> MP4 + thumbnail.

    python kids/pipeline/build.py kids/episodes/fidel_le            # full 1080p
    python kids/pipeline/build.py kids/episodes/fidel_le --draft    # 540p, fast, works before the voice exists

The narration (audio/<cue>.wav + durations.json) comes from tts.py, which runs on GitHub's
machines. Without it, --draft estimates each line's length so the picture can be checked.
"""
import argparse, json, math, os, subprocess, sys, tempfile
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import soundfile as sf
import cairo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import art  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
FPS = 25
LEAD = 0.15        # silence before a line starts inside its beat


# ------------------------------------------------------------------ timeline
def estimate(tts):
    return 0.45 + 0.13 * len(tts.replace(" ", ""))


def build_timeline(script, durations):
    beats, t = [], 0.0
    for b in script["timeline"]:
        b = dict(b)
        vd = 0.0
        if "cue" in b:
            d = durations.get(b["cue"])
            vd = d["dur"] if d else estimate(script["cues"][b["cue"]]["tts"])
            b["voice"] = (t + LEAD, vd)
        dur = (LEAD + vd + b.get("pad", 0.3) + b.get("repeat", 0.0)) if "cue" in b else b.get("hold", 2.0)
        b["t0"], b["dur"] = t, dur
        beats.append(b)
        t += dur
    return beats, t


# ------------------------------------------------------------------ audio
def load(path, sr=SR):
    x, s = sf.read(path, dtype="float32", always_2d=True)
    x = x.mean(axis=1)
    if s != sr:
        idx = np.arange(0, len(x), s / sr)
        x = np.interp(idx, np.arange(len(x)), x).astype(np.float32)
    return x


def place(track, x, t):
    i = int(t * SR)
    if i >= len(track):
        return
    n = min(len(x), len(track) - i)
    track[i:i + n] += x[:n]


def audio_tracks(ep, script, beats, total, have_voice):
    n = int((total + 1) * SR)
    voice = np.zeros(n, np.float32)
    sfx = np.zeros(n, np.float32)
    sfxd = {p.stem: load(p) for p in (ROOT / "assets" / "sfx").glob("*.wav")}
    for b in beats:
        if "voice" in b and have_voice:
            place(voice, load(ep / "audio" / f"{b['cue']}.wav") * 0.95, b["voice"][0])
        if b["scene"] == "letter":
            place(sfx, sfxd["pop"] * 0.5, b["t0"])
        if b["scene"] == "word":
            place(sfx, sfxd["sparkle"] * 0.45, b["t0"])
        if b["scene"] == "row" and b.get("cue") == "seven":
            for k in range(7):
                place(sfx, sfxd["pop"] * 0.35, b["t0"] + 0.9 + k * 0.22)
        if b.get("sfx"):
            place(sfx, sfxd[b["sfx"]] * 0.7, b["t0"] + 0.1)
        if b.get("bubu") == "hop":
            place(sfx, sfxd["boing"] * 0.35, b["t0"] + 0.2)
        if b.get("confetti"):
            place(sfx, sfxd["cheer"] * 0.5, b["t0"])
        if b["scene"] == "title":
            place(sfx, sfxd["sparkle"] * 0.4, b["t0"] + 0.4)
    # music bed, looped with short crossfades, ducked under the voice
    bed = load(ROOT / "assets" / "music" / "bed.wav")
    music = np.zeros(n, np.float32)
    xf = int(0.05 * SR)
    pos = 0
    while pos < n:
        seg = bed.copy()
        seg[:xf] *= np.linspace(0, 1, xf)
        seg[-xf:] *= np.linspace(1, 0, xf)
        m = min(len(seg), n - pos)
        music[pos:pos + m] += seg[:m]
        pos += len(seg) - xf
    venv = envelope(voice, 0.25)
    if not have_voice:  # draft: pretend the voice is there so the ducking can be heard
        for b in beats:
            if "voice" in b:
                a, d = int(b["voice"][0] * SR), int(b["voice"][1] * SR)
                venv[a:a + d] = 1.0
    gain = 0.30 - 0.20 * np.clip(venv / (venv.max() + 1e-9) * 2.5, 0, 1)
    fade = np.ones(n, np.float32)
    end = int(total * SR)
    fl = int(2.0 * SR)
    fade[end - fl:end] = np.linspace(1, 0, fl)
    fade[end:] = 0
    mix = voice + sfx * 0.8 + music * gain * fade
    return mix[:end], voice[:end]


def envelope(x, smooth=0.06):
    k = max(1, int(smooth * SR))
    e = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(k) / k, mode="same"))
    return e.astype(np.float32)


def talk_curve(voice, beats, total, have_voice):
    """Per-frame mouth opening 0..1 from the voice loudness (or a fake babble in drafts)."""
    nf = int(total * FPS) + 1
    out = np.zeros(nf, np.float32)
    if have_voice:
        hop = SR // FPS
        for f in range(nf):
            seg = voice[f * hop:(f + 1) * hop]
            out[f] = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0
        out = out / (np.percentile(out[out > 0], 95) + 1e-9) if (out > 0).any() else out
    else:
        for b in beats:
            if "voice" in b:
                a, d = b["voice"]
                for f in range(int(a * FPS), int((a + d) * FPS)):
                    if f < nf:
                        out[f] = 0.5 + 0.5 * abs(math.sin(f * 1.7))
    return np.clip(out, 0, 1)


# ------------------------------------------------------------------ picture
class Scene:
    def __init__(self, script, beats, talk, W, H):
        self.s, self.beats, self.talk, self.W, self.H = script, beats, talk, W, H
        self.k = H / 1080

    def beat_at(self, t):
        for b in self.beats:
            if b["t0"] <= t < b["t0"] + b["dur"]:
                return b
        return self.beats[-1]

    def frame(self, f):
        t = f / FPS
        W, H, k = self.W, self.H, self.k
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        cr = cairo.Context(surf)
        cr.set_antialias(cairo.ANTIALIAS_GOOD)
        b = self.beat_at(t)
        lt = t - b["t0"]
        talk = float(self.talk[min(f, len(self.talk) - 1)])
        blink = (f % 97) in (0, 1, 2)
        cr.save()
        cr.scale(k, k)
        art.landscape(cr, 1920, 1080, t)
        getattr(self, "s_" + b["scene"])(cr, b, t, lt, talk, blink)
        cr.restore()
        cue = b.get("cue")
        if cue and b["scene"] not in ("chant",) and b["scene"] != "letter":
            c = self.s["cues"][cue]
            a = min(1, lt * 4)
            art.subtitle(cr, W, H, c["sub"], c.get("en"), a)
        if b.get("confetti"):
            art.confetti(cr, W, H, t, b["t0"])
        return surf

    # ---- helpers
    def chombe_at(self, cr, x, y, s, t, lt, talk, blink, **kw):
        bob = math.sin(t * 3.2) * 6
        art.chombe(cr, x, y + bob, s, t, talk=talk, blink=blink, **kw)

    def tiles_row(self, cr, y, size, lt, appear=None, lit=None, dim_except=None, bounce=None):
        L = self.s["letters"]
        gap = size * 1.22
        x0 = 960 - gap * 3
        for i, ch in enumerate(L):
            sc = 1.0
            if appear is not None:
                sc = art.ease_out_back((lt - appear - i * 0.22) / 0.35)
                if sc <= 0.01:
                    continue
            if bounce is not None and i == bounce[0]:
                sc *= 1 + 0.25 * math.sin(min(1, bounce[1]) * math.pi)
            alpha = 1.0 if dim_except is None or i == dim_except else 0.45
            art.tile(cr, x0 + i * gap, y, size, ch, art.TILE_COLORS[i], sc, lit == i, alpha)

    # ---- scenes
    def s_title(self, cr, b, t, lt, talk, blink):
        a = art.ease_out_back(lt / 0.6)
        cr.save()
        cr.translate(960, 300)
        cr.scale(a, a)
        art.text(cr, "ፊደል ከቾምቤ ጋር", 0, 0, 150, (1.0, 0.85, 0.2), ow=16)
        cr.restore()
        if lt > 0.5:
            art.text(cr, "Amharic Alphabet with Chombe", 960, 420, 54, art.WHITE, font=art.EN_FONT, ow=8,
                     alpha=min(1, (lt - 0.5) * 3))
        self.tiles_row(cr, 590, 130, lt, appear=0.8)
        pop = art.ease_out_back((lt - 1.2) / 0.5)
        if pop > 0:
            art.chombe(cr, 1640, 1040, 0.75 * pop, t, talk=0, wave=1.0, blink=blink)

    def s_greet(self, cr, b, t, lt, talk, blink):
        wave = 1.0 if b.get("wave") or (b.get("cue") == "hello" and lt < 2.5) else 0.0
        self.chombe_at(cr, 760, 930, 1.05, t, lt, talk, blink, wave=wave, look=0.6)
        hop = 0.0
        bl = 0.0
        if b.get("bubu") == "hop":
            hop = min(1.0, max(0.0, (lt - 0.2) / 0.6)) if lt < 1.6 else 0.0
            if lt > 0.8:
                hop = ((lt - 0.8) / 0.6) % 1.0 if lt < 2.0 else 0.0
        if b.get("bubu") == "bleat":
            bl = math.sin(min(1, lt / 0.8) * math.pi)
        art.bubu(cr, 1260, 930, 1.05, t, hop=hop, bleat=bl, flip=True, blink=blink)
        if b.get("bubu") == "bleat" and lt < 1.2:
            art.text(cr, "ሜእእ!", 1330, 600, 80, art.WHITE, ow=10, alpha=min(1, lt * 4))

    def s_board(self, cr, b, t, lt, talk, blink):
        a = art.ease_out_back(lt / 0.5)
        cr.save()
        cr.translate(1060, 470)
        cr.scale(a, a)
        art.board(cr, -480, -330, 960, 560)
        art.text(cr, "ለ", -170, -40, 330, (1.0, 0.9, 0.3), ow=18)
        art.text(cr, "ቤተሰብ", 190, -30, 130, art.WHITE, ow=10)
        art.text(cr, "the ለ family", 190, 100, 50, (0.85, 1.0, 0.85), font=art.EN_FONT, outline=None)
        cr.restore()
        self.chombe_at(cr, 330, 960, 0.8, t, lt, talk, blink, look=1.0)

    def s_row(self, cr, b, t, lt, talk, blink):
        art.board(cr, 220, 230, 1480, 420)
        appear = 0.9 if b.get("cue") == "seven" else None
        self.tiles_row(cr, 440, 160, lt, appear=appear)
        self.chombe_at(cr, 250, 1010, 0.62, t, lt, talk, blink, wave=0.6 if b.get("cue") in ("together", "again") else 0,
                       look=1.0)
        art.bubu(cr, 1690, 1000, 0.62, t, flip=True, blink=blink)

    def s_letter(self, cr, b, t, lt, talk, blink):
        i = b["i"]
        art.board(cr, 260, 60, 1400, 190)
        self.tiles_row(cr, 155, 120, lt, dim_except=i, lit=i)
        a = art.ease_out_back(lt / 0.45)
        pulse = 1 + 0.06 * talk
        art.tile(cr, 1010, 580, 380, self.s["letters"][i], art.TILE_COLORS[i], a * pulse, lit=True)
        vend = b["voice"][0] - b["t0"] + b["voice"][1]
        listen = lt > vend + 0.25
        self.chombe_at(cr, 420, 1000, 0.78, t, lt, talk, blink, look=1.0, wave=0.7 if listen else 0.0)
        if listen:
            k = min(1, (lt - vend - 0.25) * 4)
            cr.save()
            cr.translate(1500, 520)
            cr.scale(k, k)
            art.rrect(cr, -170, -90, 340, 180, 60)
            art.outlined(cr, art.WHITE, art.INK, 6)
            cr.move_to(-100, 80)
            cr.line_to(-160, 150)
            cr.line_to(-40, 88)
            art.outlined(cr, art.WHITE, art.INK, 6)
            art.rrect(cr, -164, -84, 328, 168, 56)
            art.rgb(cr, art.WHITE)
            cr.fill()
            art.text(cr, "ድገሙ!", 0, -15, 78, art.TILE_COLORS[i], ow=8)
            art.text(cr, "Your turn!", 0, 52, 40, art.INK, font=art.EN_FONT, outline=None)
            cr.restore()
        else:
            art.text(cr, self.s["cues"][b["cue"]]["en"], 1010, 860, 64, art.WHITE, font=art.EN_FONT, ow=8,
                     alpha=min(1, lt * 3))

    def s_chant(self, cr, b, t, lt, talk, blink):
        art.board(cr, 220, 230, 1480, 420)
        v0, vd = b["voice"]
        p = (t - v0) / vd if vd else 0
        idx = int(p * 7) if 0 <= p < 1 else None
        bounce = (idx, (p * 7) % 1.0) if idx is not None else None
        self.tiles_row(cr, 440, 160, lt, lit=idx, bounce=bounce)
        self.chombe_at(cr, 250, 1010, 0.62, t, lt, talk, blink, squash=abs(math.sin(t * 6)) if idx is not None else 0,
                       look=1.0)
        art.bubu(cr, 1690, 1000, 0.62, t, hop=(t * 1.6) % 1.0 if idx is not None else 0, flip=True, blink=blink)

    def s_ask(self, cr, b, t, lt, talk, blink):
        i = b["i"]
        a = art.ease_out_back(lt / 0.45)
        art.tile(cr, 640, 480, 300, self.s["letters"][i], art.TILE_COLORS[i], a, lit=True)
        for j in range(3):
            y = 360 + math.sin(t * 4 + j) * 20
            art.text(cr, "?", 1100 + j * 150, y - j * 30, 150 + j * 20, art.TILE_COLORS[(i + j + 1) % 7], ow=12,
                     alpha=min(1, max(0, (lt - j * 0.25) * 3)))
        self.chombe_at(cr, 1450, 1000, 0.7, t, lt, talk, blink, look=-1.0)

    def s_word(self, cr, b, t, lt, talk, blink):
        i = b["i"]
        art.tile(cr, 420, 420, 240, self.s["letters"][i], art.TILE_COLORS[i], 1.0, lit=True)
        a = art.ease_out_back(lt / 0.55)
        cr.save()
        cr.translate(1050, 760)
        cr.scale(a, a)
        cr.arc(0, -200, 300, 0, math.tau)
        art.rgb(cr, art.WHITE, 0.55)
        cr.fill()
        pic = b["pic"]
        if pic == "cow":
            art.cow(cr, -20, 0, 1.25, t)
        elif pic == "lemon":
            art.lemon(cr, 0, -60, 1.5, t)
        else:
            art.child(cr, 0, 40, 1.05, t)
        cr.restore()
        if lt > 0.4:
            word = b["word"]
            size = 170
            w = art.text_width(cr, word, size)
            first_w = art.text_width(cr, word[0], size)
            x0 = 1500 - w / 2
            art.text(cr, word[0], x0, 420, size, art.TILE_COLORS[i], anchor="l", ow=14)
            if len(word) > 1:
                art.text(cr, word[1:], x0 + first_w, 420, size, art.WHITE, anchor="l", ow=14)
        self.chombe_at(cr, 230, 1020, 0.6, t, lt, talk, blink, wave=0.5)

    def s_end(self, cr, b, t, lt, talk, blink):
        self.chombe_at(cr, 760, 930, 1.0, t, lt, 0.0, blink, wave=1.0)
        art.bubu(cr, 1260, 930, 1.0, t, hop=(t * 1.2) % 1.0, flip=True, blink=blink)
        a = art.ease_out_back(lt / 0.6)
        cr.save()
        cr.translate(960, 230)
        cr.scale(a, a)
        art.text(cr, "ቻው ቻው!", 0, 0, 150, (1.0, 0.85, 0.2), ow=16)
        art.text(cr, "See you next time!", 0, 120, 56, art.WHITE, font=art.EN_FONT, ow=8)
        cr.restore()


_scene = None


def _init(script, beats, talk, W, H):
    global _scene
    _scene = Scene(script, beats, talk, W, H)


def _render_chunk(args):
    a, b, path, W, H = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(a, b):
        surf = _scene.frame(f)
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    return path


def thumbnail(script, path):
    W, H = 1280, 720
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    cr = cairo.Context(surf)
    k = H / 1080
    cr.scale(k, k)
    art.landscape(cr, 1920, 1080, 3.0)
    art.board(cr, 120, 300, 980, 470)
    L = script["letters"]
    for i, ch in enumerate(L[:4]):
        art.tile(cr, 260 + i * 235, 445, 190, ch, art.TILE_COLORS[i])
    for i, ch in enumerate(L[4:]):
        art.tile(cr, 375 + i * 235, 650, 190, ch, art.TILE_COLORS[i + 4])
    art.chombe(cr, 1460, 1060, 1.15, 0.5, talk=0.8, wave=1.0)
    art.text(cr, "ፊደል", 560, 160, 210, (1.0, 0.86, 0.2), ow=20)
    art.text(cr, "Amharic Alphabet", 1450, 160, 76, art.WHITE, font=art.EN_FONT, ow=12)
    surf.write_to_png(str(path))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    ep = Path(a.episode).resolve()
    script = json.loads((ep / "script.json").read_text())
    dpath = ep / "durations.json"
    durations = json.loads(dpath.read_text()) if dpath.exists() else {}
    have_voice = all(c in durations for c in script["cues"]) and \
        all((ep / "audio" / f"{c}.wav").exists() for c in script["cues"])
    if not have_voice and not a.draft:
        sys.exit("No narration yet: run tts.py (on GitHub) first, or pass --draft.")
    beats, total = build_timeline(script, durations)
    print(f"{script['id']}: {len(beats)} beats, {total:.1f}s, voice={'yes' if have_voice else 'estimated'}")
    out = Path(a.out) if a.out else ROOT / "out" / script["id"]
    out.mkdir(parents=True, exist_ok=True)
    mix, voice = audio_tracks(ep, script, beats, total, have_voice)
    talk = talk_curve(voice, beats, total, have_voice)
    W, H = (960, 540) if a.draft else (1920, 1080)
    nf = int(total * FPS)
    with tempfile.TemporaryDirectory() as td:
        sf.write(f"{td}/mix.wav", mix, SR)
        n = max(1, a.jobs)
        step = math.ceil(nf / n)
        jobs = [(i, min(nf, i + step), f"{td}/part{j:02d}.mp4", W, H) for j, i in enumerate(range(0, nf, step))]
        with Pool(n, initializer=_init, initargs=(script, beats, talk, W, H)) as pool:
            parts = pool.map(_render_chunk, jobs)
        Path(f"{td}/list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
        name = f"{script['id']}{'_draft' if a.draft else ''}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{td}/list.txt",
                        "-i", f"{td}/mix.wav", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                        str(out / name)], check=True)
    thumbnail(script, out / f"{script['id']}_thumb.png")
    # chapters + timings for the upload description
    (out / f"{script['id']}_timeline.json").write_text(json.dumps(
        [{"t0": round(b["t0"], 2), "dur": round(b["dur"], 2), "scene": b["scene"], "cue": b.get("cue")} for b in beats],
        indent=1, ensure_ascii=False))
    print("wrote", out / name)


if __name__ == "__main__":
    main()
