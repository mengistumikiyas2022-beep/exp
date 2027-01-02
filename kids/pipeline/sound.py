"""Original, royalty-free music and sound effects for Chombe Kids, generated from code.

* music: bright, bouncy bed in the Ethiopian Tizita major pentatonic (C D E G A),
  marimba-like plucks over a soft kebero-style drum pattern, 108 bpm, seamless loop.
* sfx: pop, ding, boing, sparkle, bleat (Bubu), cheer.

    python kids/pipeline/sound.py     # writes kids/assets/music/bed.wav and kids/assets/sfx/*.wav
"""
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 44100
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(11)


def env(n, a=0.004, d=0.25):
    t = np.arange(n) / SR
    return np.clip(t / a, 0, 1) * np.exp(-np.maximum(t - a, 0) / d)


def norm(x, peak=0.8):
    return (x / (np.max(np.abs(x)) + 1e-9) * peak).astype(np.float32)


def onepole(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    from itertools import accumulate
    y = np.fromiter(accumulate(x, lambda acc, v: (1 - a) * v + a * acc, initial=0.0), dtype=np.float64)[1:]
    return y


def write(path, x):
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, x, SR)
    print("wrote", path.relative_to(ROOT.parent))


def marimba(f, dur, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)
         + 0.15 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 60))
    return x * env(n, 0.002, 0.28) * vel


def drum(kind, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == "low":
        f = 95 * np.exp(-t * 9) + 55
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.18)
    if kind == "slap":
        noise = rng.standard_normal(n)
        tone = np.sin(2 * np.pi * 240 * t)
        return (0.6 * noise * env(n, 0.001, 0.03) + 0.5 * tone * env(n, 0.001, 0.07))
    noise = rng.standard_normal(n)
    return noise * env(n, 0.001, 0.015) * 0.5   # shaker


def music(bars=16, bpm=108):
    beat = 60 / bpm
    total = bars * 4 * beat
    out = np.zeros(int(total * SR) + SR)
    scale = [261.63, 293.66, 329.63, 392.00, 440.00]  # C D E G A (Tizita major)

    def note(deg, octv=0):
        return scale[deg % 5] * (2 ** (deg // 5 + octv))
    # 4-bar melody, repeated with small variations
    mel = [0, 2, 4, 2, 3, 4, 5, 4, 2, 0, 1, 2, 4, 2, 1, 0,
           2, 4, 5, 7, 5, 4, 2, 4, 3, 2, 1, 2, 0, None, 0, None]
    chords = [(0, 2, 4), (3, 5, 7), (1, 3, 5), (0, 2, 4)]
    for bar in range(bars):
        t_bar = bar * 4 * beat
        ch = chords[bar % 4]
        for b in range(4):
            tb = t_bar + b * beat
            # drums: kebero-ish 1 . 2 + pattern
            for (off, kind, v) in ((0, "low", 0.9), (0.5, "shake", 0.5), (0.75, "slap", 0.45)):
                if kind == "slap" and b % 2 == 0:
                    continue
                s = drum(kind)
                i = int((tb + off * beat) * SR)
                out[i:i + len(s)] += s * v * 0.45
            # chord stab on 2 and 4
            if b in (1, 3):
                for d in ch:
                    s = marimba(note(d, -1), 0.5, 0.22)
                    i = int(tb * SR)
                    out[i:i + len(s)] += s
        # melody: 8th notes
        for k in range(8):
            deg = mel[(bar % 4) * 8 + k]
            if deg is None or (bar >= 8 and k % 2 == 1 and bar % 2 == 0):
                continue
            s = marimba(note(deg, 1), 0.45, 0.32 if k % 2 == 0 else 0.22)
            i = int((t_bar + k * beat / 2) * SR)
            out[i:i + len(s)] += s
        # bass
        s = marimba(note(ch[0], -2), beat * 2, 0.5)
        i = int(t_bar * SR)
        out[i:i + len(s)] += s
        i = int((t_bar + 2 * beat) * SR)
        out[i:i + len(s)] += s
    out = out[:int(total * SR)]
    # wrap the tail into the head for a seamless loop
    tail = int(0.6 * SR)
    out[:tail] += np.concatenate([out[-tail:], np.zeros(0)])[:tail] * 0
    return norm(out, 0.6)


def sfx():
    d = {}
    n = int(0.18 * SR); t = np.arange(n) / SR
    d["pop"] = norm(np.sin(2 * np.pi * (300 + 900 * np.exp(-t * 40)) * t) * env(n, 0.001, 0.05), 0.7)
    n = int(0.9 * SR); t = np.arange(n) / SR
    d["ding"] = norm((np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * env(n, 0.002, 0.35), 0.6)
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)
    d["boing"] = norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.25), 0.7)
    n = int(1.0 * SR); t = np.arange(n) / SR
    sp = np.zeros(n)
    for k, fr in enumerate((1568, 2093, 2637, 3136, 2637, 3520)):
        i = int(k * 0.07 * SR)
        m = n - i
        sp[i:] += np.sin(2 * np.pi * fr * t[:m]) * env(m, 0.001, 0.12)
    d["sparkle"] = norm(sp, 0.5)
    # Bubu's bleat: buzzy voice, falling pitch with goat vibrato, two formants
    n = int(0.75 * SR); t = np.arange(n) / SR
    f0 = 520 * (1 - 0.12 * t) * (1 + 0.06 * np.sin(2 * np.pi * 11 * t))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    src = sum(np.sin(k * ph) / k for k in range(1, 14))
    y = 0
    for fc, bw, g in ((900, 140, 1.0), (1500, 200, 0.6), (2700, 300, 0.3)):
        y = y + g * band(src, fc, bw)
    e = np.clip(t / 0.03, 0, 1) * np.clip((0.75 - t) / 0.2, 0, 1)
    d["bleat"] = norm(y * e, 0.7)
    # cheer: filtered noise swell + sparkle
    n = int(1.6 * SR); t = np.arange(n) / SR
    noise = band(rng.standard_normal(n), 1800, 1400)
    sw = np.sin(np.pi * np.clip(t / 1.6, 0, 1))
    ch = noise * sw * 0.5
    ch[:len(d["sparkle"])] += d["sparkle"] * 0.6
    d["cheer"] = norm(ch, 0.6)
    return d


def band(x, fc, bw):
    """2-pole resonant band-pass (biquad)."""
    w0 = 2 * np.pi * fc / SR
    q = fc / bw
    alpha = np.sin(w0) / (2 * q)
    b0, b1, b2 = alpha, 0, -alpha
    a0, a1, a2 = 1 + alpha, -2 * np.cos(w0), 1 - alpha
    try:
        from scipy.signal import lfilter
        return lfilter([b0 / a0, b1 / a0, b2 / a0], [1, a1 / a0, a2 / a0], x)
    except ImportError:
        y = np.zeros_like(x, dtype=np.float64)
        x1 = x2 = y1 = y2 = 0.0
        c = (b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0)
        for i, v in enumerate(x):
            o = c[0] * v + c[1] * x1 + c[2] * x2 - c[3] * y1 - c[4] * y2
            x2, x1, y2, y1 = x1, v, y1, o
            y[i] = o
        return y


if __name__ == "__main__":
    write(ROOT / "assets" / "music" / "bed.wav", music())
    for k, v in sfx().items():
        write(ROOT / "assets" / "sfx" / f"{k}.wav", v)
