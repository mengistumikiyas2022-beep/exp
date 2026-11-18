"""Stage 0 — original, royalty-free sound design generated from code (no licences needed).

* SFX: pop, whoosh, ding, tick, boing, thud, wrong, sparkle
* Music bed: soft pad + plucked arpeggio in the Ethiopian *Tizita* (major pentatonic)
  qenet, 84 bpm, long enough for a full episode; mixed under the voice with ducking.

    python pipeline/sound_design.py            # writes assets/sfx/*.wav and assets/music/bed_tizita.wav
"""
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 44100
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(3)


def env(n, a=0.005, d=0.2, curve=4.0):
    t = np.arange(n) / SR
    att = np.clip(t / max(a, 1e-4), 0, 1)
    return att * np.exp(-curve * np.maximum(t - a, 0) / max(d, 1e-4))


def norm(x, peak=0.8):
    return (x / (np.max(np.abs(x)) + 1e-9) * peak).astype(np.float32)


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc; y[i] = acc
    return y


def write(name, x, sub="sfx"):
    p = ROOT / "assets" / sub / f"{name}.wav"
    p.parent.mkdir(parents=True, exist_ok=True)
    sf.write(p, x, SR)
    print("wrote", p.relative_to(ROOT))


def sfx():
    # pop: pitch-dropping sine blip
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-18 * t) + 300
    write("pop", norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.05)))
    # whoosh: band-swept noise
    n = int(0.55 * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    y = lowpass(noise, 2500) - lowpass(noise, 400)
    shape = np.sin(np.pi * t / t[-1]) ** 2
    write("whoosh", norm(y * shape, 0.6))
    # ding: bell partials
    n = int(1.4 * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * 1318.5 * r * t) * np.exp(-k * t)
            for a, r, k in [(1, 1, 3), (0.5, 2.0, 5), (0.3, 2.76, 7), (0.2, 5.4, 9)])
    write("ding", norm(y * env(n, 0.002, 2, 1)))
    # tick
    n = int(0.05 * SR)
    write("tick", norm(rng.standard_normal(n) * env(n, 0.0005, 0.008) + np.sin(2 * np.pi * 2200 * np.arange(n) / SR) * env(n, 0.0005, 0.01), 0.6))
    # boing: vibrato spring
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = 180 + 120 * np.exp(-3 * t) * np.sin(2 * np.pi * 14 * t) + 200 * t
    write("boing", norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.5, 2)))
    # thud: landing
    n = int(0.45 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * (70 * np.exp(-6 * t) + 40) * t) * env(n, 0.002, 0.25) + 0.3 * lowpass(rng.standard_normal(n), 600) * env(n, 0.001, 0.05)
    write("thud", norm(y))
    # wrong: two low square-ish tones
    seg = []
    for fr in (220, 185):
        n = int(0.16 * SR); t = np.arange(n) / SR
        seg.append(np.tanh(3 * np.sin(2 * np.pi * fr * t)) * env(n, 0.005, 0.2, 2))
    write("wrong", norm(np.concatenate(seg), 0.5))
    # sparkle: rising arpeggio of short bells (for the answer reveal)
    out = np.zeros(int(0.9 * SR))
    for i, fr in enumerate([1046.5, 1318.5, 1568, 2093]):
        n = int(0.5 * SR); t = np.arange(n) / SR; s = int(i * 0.08 * SR)
        out[s:s + n] += np.sin(2 * np.pi * fr * t) * np.exp(-6 * t)
    write("sparkle", norm(out, 0.6))


def music(seconds=240, bpm=84):
    """Tizita major pentatonic (C D E G A) bed: warm pad chords + soft plucked arpeggio."""
    n = int(seconds * SR); t = np.arange(n) / SR
    out = np.zeros(n)
    beat = 60 / bpm
    bar = 4 * beat
    # chord loop (2 bars each): C – Am – F – G, voiced softly
    chords = [[130.81, 164.81, 196.0], [110.0, 130.81, 164.81], [87.31, 130.81, 174.61], [98.0, 146.83, 196.0]]
    pad_len = int(2 * bar * SR)
    for k in range(int(seconds / (2 * bar)) + 1):
        s = k * pad_len
        if s >= n: break
        m = min(pad_len, n - s); tt = np.arange(m) / SR
        ch = chords[k % 4]
        voice = sum(np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) + 0.3 * np.sin(2 * np.pi * 2 * f * tt) for f in ch)
        fade = np.minimum(1, np.minimum(tt / 0.8, (m / SR - tt) / 0.8))
        out[s:s + m] += 0.12 * voice * fade
    # plucked arpeggio in Tizita (C D E G A), 8th notes
    scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]
    pattern = [0, 2, 3, 4, 3, 2, 5, 3, 1, 2, 4, 3, 2, 0, 3, 2]
    step = beat / 2
    pl = int(0.9 * SR); pt = np.arange(pl) / SR
    for i in range(int(seconds / step)):
        f = scale[pattern[i % len(pattern)]]
        s = int(i * step * SR)
        if s + pl > n: break
        vel = 0.55 if i % 4 == 0 else 0.35
        out[s:s + pl] += vel * 0.18 * (np.sin(2 * np.pi * f * pt) + 0.25 * np.sin(4 * np.pi * f * pt)) * np.exp(-5 * pt)
    # soft shaker on off-beats
    sh = int(0.06 * SR)
    for i in range(int(seconds / step)):
        if i % 2 == 1:
            s = int(i * step * SR)
            if s + sh > n: break
            out[s:s + sh] += 0.02 * rng.standard_normal(sh) * env(sh, 0.001, 0.02)
    out = lowpass(out, 5000)
    fade = np.minimum(1, np.minimum(t / 2, (seconds - t) / 3))
    write("bed_tizita", norm(out * fade, 0.5), sub="music")


if __name__ == "__main__":
    sfx()
    music()
