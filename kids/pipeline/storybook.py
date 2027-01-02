"""Chombe Kids sample, storybook style: AI-painted pictures (made free on Hugging Face,
Z-Image Turbo) brought to life with gentle movement: Chombe and Bubu breathe and bounce
with the voice, the camera drifts slowly, the letter is written in chalk on the board,
soft dissolves between pictures. Voice from kids/samples/voices/<voice>.

usage: python kids/pipeline/storybook.py <voice> [--out file.mp4] [--draft]
"""
import argparse, json, math, os, subprocess, sys
import numpy as np, cv2, cairo, soundfile as sf

sys.path.insert(0, os.path.dirname(__file__))
import art

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FPS = 25
SR = 48000

# boxes in the 1280x720 pictures: (x0, y0, x1, y1), feet on y1
SHOTS = [
    dict(img="greet", cues=["hello"], chars=[(530, 115, 1050, 640, "chombe"), (270, 415, 490, 652, "bubu")],
         zoom=(1.00, 1.07), focus=(780, 380), pre=0.5, post=0.7),
    dict(img="board", cues=["today", "le"], chars=[(200, 215, 655, 662, "chombe")],
         zoom=(1.04, 1.00), focus=(640, 360), pre=0.3, post=1.2, board=(645, 150, 1120, 470)),
    dict(img="cow", cues=["cow"], chars=[(665, 110, 1140, 648, "chombe"), (110, 285, 570, 642, "cow")],
         zoom=(1.00, 1.06), focus=(620, 380), pre=0.3, post=0.8),
    dict(img="bye", cues=["bye"], chars=[(515, 165, 985, 642, "chombe"), (330, 385, 550, 650, "bubu")],
         zoom=(1.03, 1.09), focus=(700, 400), pre=0.3, post=1.6),
]
XF = 0.6  # dissolve


def load_voice(vdir):
    d = json.load(open(os.path.join(vdir, "durations.json")))
    out = {}
    for cid, v in d.items():
        a, sr = sf.read(os.path.join(vdir, "audio", v["file"]), dtype="float32")
        if a.ndim > 1:
            a = a.mean(1)
        if sr != SR:
            idx = np.arange(0, len(a), sr / SR)
            a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
        out[cid] = a
    return out


def plan(voice):
    t = 0.0
    shots = []
    for i, s in enumerate(SHOTS):
        s = dict(s)
        s["t0"] = t
        ct = t + s["pre"]
        s["cue_t"] = {}
        for c in s["cues"]:
            s["cue_t"][c] = ct
            ct += len(voice[c]) / SR + (0.45 if c == "today" else 0.15)
        s["t1"] = ct + s["post"]
        shots.append(s)
        t = s["t1"] - XF
    return shots, shots[-1]["t1"]


def envelope(track, T):
    hop = SR // FPS
    n = int(T * FPS) + 2
    env = np.zeros(n)
    for i in range(n):
        seg = track[i * hop:(i + 1) * hop]
        env[i] = np.sqrt((seg ** 2).mean()) if len(seg) else 0
    env = env / (env.max() or 1)
    k = np.array([0.25, 0.5, 0.25])
    return np.convolve(env, k, "same")


def breathe(img, box, t, talk, phase):
    """Squash/stretch one character in place: feet stay planted."""
    x0, y0, x1, y1, _ = box
    h, w = img.shape[:2]
    pad = 40
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad * 2), min(w, x1 + pad), min(h, y1 + 6)
    cx = (x0 + x1) / 2
    sy = 1 + 0.012 * math.sin(2 * math.pi * 0.55 * t + phase) + 0.035 * talk
    sx = 1 / math.sqrt(sy)
    tilt = 0.015 * math.sin(2 * math.pi * 0.27 * t + phase) * (1 + talk)
    ys, xs = np.mgrid[Y0:Y1, X0:X1].astype(np.float32)
    # inverse map: where each output pixel samples from
    dy = (ys - y1) / sy + y1
    dx = (xs - cx) / sx + cx + tilt * (ys - y1)
    patch = cv2.remap(img, dx.astype(np.float32), dy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # soft elliptical mask around the character
    ex, ey = (x1 - x0) / 2 + pad * 0.6, (y1 - y0) / 2 + pad
    ecx, ecy = cx, (y0 + y1) / 2 - pad * 0.3
    r = ((xs - ecx) / ex) ** 2 + ((ys - ecy) / ey) ** 2
    m = np.clip((1.15 - r) / 0.3, 0, 1)[..., None]
    out = img.copy()
    out[Y0:Y1, X0:X1] = (patch * m + img[Y0:Y1, X0:X1] * (1 - m)).astype(img.dtype)
    return out


def chalk_letter(W, H, box, letter, prog, t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf)
    if prog <= 0:
        return surf
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    size = (y1 - y0) * 0.78
    # reveal left-to-right like chalk being written
    cr.rectangle(x0, y0, (x1 - x0) * min(1, prog), y1 - y0)
    cr.clip()
    cr.select_font_face(art.AM_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size)
    ext = cr.text_extents(letter)
    rng = np.random.default_rng(3)
    for k in range(5):  # chalky layered strokes
        dx, dy = rng.normal(0, 1.6, 2)
        cr.move_to(cx - ext.width / 2 - ext.x_bearing + dx, cy + ext.height / 2 + dy)
        cr.text_path(letter)
        cr.set_source_rgba(0.97, 0.97, 0.92, 0.5 if k < 4 else 0.85)
        cr.set_line_width(5 - k * 0.6)
        cr.stroke_preserve()
        cr.fill()
        cr.new_path()
    cr.reset_clip()
    if prog >= 1:
        a = max(0, 1 - (t - 0) * 0)  # sparkles while shown
        for i in range(6):
            ang = t * 1.7 + i * 1.05
            sx = cx + math.cos(ang) * (x1 - x0) * 0.38
            sy = cy + math.sin(ang * 1.3) * (y1 - y0) * 0.36
            s = 6 + 4 * math.sin(t * 6 + i)
            cr.set_source_rgba(1, 0.92, 0.5, 0.85)
            cr.move_to(sx, sy - s); cr.line_to(sx + s * 0.3, sy - s * 0.3); cr.line_to(sx + s, sy)
            cr.line_to(sx + s * 0.3, sy + s * 0.3); cr.line_to(sx, sy + s); cr.line_to(sx - s * 0.3, sy + s * 0.3)
            cr.line_to(sx - s, sy); cr.line_to(sx - s * 0.3, sy - s * 0.3); cr.close_path(); cr.fill()
    return surf


def surf_to_np(surf):
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(surf.get_height(), surf.get_width(), 4)
    return buf


def over(base, rgba):
    a = rgba[..., 3:4].astype(np.float32) / 255
    rgb = rgba[..., :3].astype(np.float32)  # premultiplied BGRA from cairo
    return (base.astype(np.float32) * (1 - a) + rgb).clip(0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice")
    ap.add_argument("--out", default=None)
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args()
    W, H = (960, 540) if a.draft else (1920, 1080)
    vdir = os.path.join(ROOT, "samples", "voices", a.voice)
    lines = json.load(open(os.path.join(ROOT, "samples", "lines.json")))
    voice = load_voice(vdir)
    shots, T = plan(voice)
    out = a.out or os.path.join(ROOT, "out", "samples", f"storybook_{a.voice}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    # audio: voice + music bed ducked under speech
    n = int((T + 0.5) * SR)
    vo = np.zeros(n, np.float32)
    for s in shots:
        for c, ct in s["cue_t"].items():
            i = int(ct * SR); seg = voice[c]; vo[i:i + len(seg)] += seg[: n - i]
    bed, bsr = sf.read(os.path.join(ROOT, "assets", "music", "bed.wav"), dtype="float32")
    if bed.ndim > 1: bed = bed.mean(1)
    if bsr != SR:
        bed = np.interp(np.arange(0, len(bed), bsr / SR), np.arange(len(bed)), bed).astype(np.float32)
    mus = np.tile(bed, n // len(bed) + 1)[:n]
    env = np.convolve(np.abs(vo), np.ones(SR // 5) / (SR // 5), "same")
    duck = 1 - 0.65 * np.clip(env / (env.max() * 0.25 or 1), 0, 1)
    fade = np.minimum(1, np.minimum(np.arange(n) / SR / 1.0, (n - np.arange(n)) / SR / 1.5))
    mix = vo * 0.95 + mus * 0.16 * duck * fade
    mix = mix / (np.abs(mix).max() or 1) * 0.9
    wav_path = out[:-4] + ".wav"
    sf.write(wav_path, mix, SR)
    talk_env = envelope(vo, T)

    imgs = {s["img"]: cv2.imread(os.path.join(ROOT, "samples", "storybook", "img", s["img"] + ".png")) for s in shots}
    IW, IH = 1280, 720
    sub_times = []
    for s in shots:
        for c, ct in s["cue_t"].items():
            sub_times.append((ct - 0.1, ct + len(voice[c]) / SR + 0.35, c))

    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav_path,
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    nf = int(T * FPS)
    for f in range(nf):
        t = f / FPS
        talk = talk_env[min(f, len(talk_env) - 1)]
        layers = []
        for s in shots:
            if s["t0"] - 1e-6 <= t <= s["t1"]:
                w = 1.0
                if t < s["t0"] + XF and s is not shots[0]:
                    w = (t - s["t0"]) / XF
                layers.append((s, w))
        frame = None
        for s, w in layers:
            img = imgs[s["img"]]
            lt = t - s["t0"]
            for k, box in enumerate(s["chars"]):
                tk = talk if box[4] == "chombe" else 0.0
                img = breathe(img, box, t, tk, k * 1.7)
            if "board" in s:
                le_t = s["cue_t"]["le"] - 0.15
                prog = (t - le_t) / 0.6
                ov = surf_to_np(chalk_letter(IW, IH, s["board"], "ለ", prog, t))
                img = over(img, ov)
            u = min(1, lt / (s["t1"] - s["t0"]))
            u = u * u * (3 - 2 * u)
            z = s["zoom"][0] + (s["zoom"][1] - s["zoom"][0]) * u
            cw, ch = IW / z, IH / z
            fx, fy = s["focus"]
            x0 = min(max(0, fx - cw / 2 + (IW / 2 - fx) * (1 - (z - 1) * 4)), IW - cw)
            y0 = min(max(0, fy - ch / 2), IH - ch)
            M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
            view = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
            frame = view if frame is None else (frame * (1 - w) + view * w).astype(np.uint8)
        # subtitles
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        cr = cairo.Context(surf)
        cr.scale(W / 1920, H / 1080)
        for (a0, a1, c) in sub_times:
            if a0 <= t <= a1 and c != "le":
                al = min(1, (t - a0) / 0.2, (a1 - t) / 0.2)
                art.subtitle(cr, 1920, 1080, lines[c]["sub"], lines[c]["en"], alpha=al)
        frame = over(frame, surf_to_np(surf))
        if t < 0.4:
            frame = (frame * (t / 0.4)).astype(np.uint8)
        if t > T - 0.8:
            frame = (frame * max(0, (T - t) / 0.8)).astype(np.uint8)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait()
    os.remove(wav_path)
    print(f"storybook sample: {out} ({T:.1f}s)")


if __name__ == "__main__":
    main()
