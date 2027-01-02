"""Soundtrack for a Chombe's Block World film, built from the film's meta JSON.

Layers: an outdoor bed (recorded birds and breeze, plus a synthesized river where there is water),
an original score in sections (marimba, glockenspiel, plucked bass, shaker), recorded and synthesized
sound effects at their cues, footfalls on every step, cute wordless babble for the characters, and,
when the clips exist, the Amharic narrator (voice/<film>/NN.wav for narration line NN) with the score
ducked underneath.

  python film_audio.py <meta.json> <out.wav> [voice_dir]
"""
import json
import math
import os
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'clay'))
sys.path.insert(0, os.path.join(HERE, '..', 'clay2'))
import film_audio as FA        # noqa: E402  (kids/clay/film_audio.py: instruments, filters, Score)
import film3_audio as F3       # noqa: E402  (recorded sfx loader)

SR = FA.SR
rng = np.random.default_rng(7)


def semis(x, k):
    return F3.speed(x, 2 ** (k / 12))


def splash(big=True):
    n = int(SR * (1.6 if big else 0.9))
    t = np.arange(n) / SR
    body = FA.lp_fast(FA.noise(n), 2400 if big else 3200) * np.exp(-t * (3.2 if big else 5.0))
    hiss = FA.bp_fast(FA.noise(n), 2500, 9000) * np.exp(-t * 6) * 0.5
    out = body + hiss
    # bubbles and droplets: short rising sine chirps
    for _ in range(14 if big else 7):
        t0 = rng.uniform(0.05, 1.2 if big else 0.6)
        f0 = rng.uniform(500, 1400)
        m = int(SR * rng.uniform(0.03, 0.07))
        tt = np.arange(m) / SR
        ch = np.sin(2 * np.pi * (f0 * tt + 0.5 * f0 * 6 * tt * tt)) * np.exp(-tt * 60)
        s = int(t0 * SR)
        out[s:s + m] += ch[:max(0, min(m, n - s))] * rng.uniform(0.2, 0.45)
    return F3.norm(out, 0.9 if big else 0.6)


def creak():
    n = int(SR * 0.7)
    t = np.arange(n) / SR
    f = 95 + 40 * np.sin(t * 9) + 30 * t
    ph = np.cumsum(f) / SR
    pulses = (np.sin(2 * np.pi * ph) > 0.97).astype(float)
    out = FA.bp_fast(np.convolve(pulses, np.exp(-np.arange(200) / 30), 'same'), 300, 3000)
    return F3.fade(F3.norm(out, 0.6), 0.03, 0.2)


def rumble(dur=1.6):
    n = int(SR * dur)
    t = np.arange(n) / SR
    out = FA.lp_fast(FA.noise(n), 160) * np.sin(np.pi * t / dur) ** 1.5
    return F3.norm(out, 0.8)


def thunk():
    s = F3.load('step_hard')
    return F3.fade(semis(s, -5)[:int(0.35 * SR)], 0.002, 0.1) * 0.9


def river(n):
    x = FA.lp_fast(np.cumsum(FA.noise(n)) * 0.002, 900)
    x = x - FA.lp_fast(x, 60)
    x += FA.bp_fast(FA.noise(n), 800, 4000) * 0.08
    # babbling plinks
    for _ in range(int(n / SR * 7)):
        s = rng.integers(0, n - 4000)
        m = int(SR * rng.uniform(0.02, 0.05))
        tt = np.arange(m) / SR
        f0 = rng.uniform(700, 1800)
        x[s:s + m] += np.sin(2 * np.pi * (f0 * tt + 3 * f0 * tt * tt)) * np.exp(-tt * 80) * rng.uniform(0.05, 0.15)
    return F3.norm(x, 0.5)


def growl(f0, dur, glide=0.0, grit=0.6):
    """A big friendly cartoon roar: a low buzzy voice with noisy breath, pitch gliding by `glide` octaves."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    u = t / dur
    f = f0 * 2 ** (glide * u) * (1 + 0.04 * np.sin(2 * np.pi * 9 * t)) * (1 + 0.12 * np.sin(np.pi * u))
    ph = np.cumsum(f) / SR
    saw = 2 * (ph % 1.0) - 1
    v = FA.bp_fast(saw, 180, 900) + 0.5 * FA.bp_fast(saw, 1100, 2400)
    br = FA.bp_fast(FA.noise(n), 300, 2500) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    env = np.minimum(1, t / 0.08) * np.clip((dur - t) / (0.45 * dur), 0, 1) ** 0.8
    return F3.norm((v + grit * br) * env, 0.75)


def squeak(f0=2200, dur=0.16, up=0.45):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = f0 * (1 + up * np.sin(np.pi * t / dur))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return F3.fade(s, 0.008, 0.04) * 0.25


def nibble():
    out = np.zeros(int(SR * 0.3))
    for k in range(3):
        m = int(SR * 0.025)
        c = FA.bp_fast(FA.noise(m), 2500, 7000) * np.exp(-np.arange(m) / SR * 160)
        i = int(SR * 0.09 * k)
        out[i:i + m] += c * (1 - 0.2 * k)
    return F3.norm(out, 0.35)


def snap():
    m = int(SR * 0.25)
    t = np.arange(m) / SR
    crack = FA.bp_fast(FA.noise(m), 1200, 6000) * np.exp(-t * 55)
    twang = np.sin(2 * np.pi * (240 - 120 * t) * t) * np.exp(-t * 14)
    return F3.norm(crack + 0.35 * twang, 0.6)


def snore():
    n = int(SR * 1.9)
    t = np.arange(n) / SR
    inh = np.clip(np.sin(np.pi * t / 1.1), 0, 1) * (t < 1.1)
    exh = np.clip(np.sin(np.pi * (t - 1.2) / 0.7), 0, 1) * (t > 1.2)
    f = 62 * (1 + 0.1 * np.sin(2 * np.pi * 3 * t))
    buzz = FA.bp_fast(2 * ((np.cumsum(f) / SR) % 1.0) - 1, 80, 700) * (np.sin(2 * np.pi * 31 * t) > -0.3)
    air = FA.bp_fast(FA.noise(n), 400, 1800)
    return F3.norm(inh * (buzz + 0.4 * air) + exh * 0.5 * air, 0.4)


def rustle(dur=0.9):
    n = int(SR * dur)
    t = np.arange(n) / SR
    am = np.abs(np.convolve(rng.standard_normal(n), np.ones(600) / 600, 'same'))
    x = FA.bp_fast(FA.noise(n), 900, 5000) * am / (am.max() + 1e-6)
    return F3.norm(F3.fade(x * np.minimum(1, (dur - t) / 0.3), 0.02, 0.1), 0.4)


def ha_laugh(f0=150, n=5):
    out = []
    for k in range(n):
        out.append(np.concatenate([syllable(f0 * (1.05 - 0.04 * k), 0.13, (700, 1150), -0.15), np.zeros(int(SR * 0.07))]))
    return F3.norm(np.concatenate(out), 0.55)


def fx(name):
    if name == 'pop':
        return F3.load('pop') * 0.7
    if name.startswith('collect'):
        k = int(name[7:])
        return semis(F3.load('ding'), [0, 2, 4, 5, 7, 9][k] + 2) * 0.6
    if name.startswith('ding'):
        k = int(name[4:])
        d = semis(F3.load('ding_high'), [0, 2, 4, 5, 7, 12][k])
        g = FA.glock(FA.deg([0, 1, 2, 3, 4, 7][k], 84), 0.6, 0.5)
        n = max(len(d), len(g))
        return np.pad(d, (0, n - len(d))) * 0.7 + np.pad(g, (0, n - len(g))) * 0.5
    if name == 'thunk':
        return thunk()
    if name == 'creak':
        return creak()
    if name == 'whoosh':
        return F3.load('whoosh')
    if name == 'splash_big':
        return splash(True)
    if name == 'splash':
        return splash(False)
    if name == 'shake':
        c = F3.speed(F3.load('cloth_swish'), 1.4)
        return np.concatenate([c, c * 0.8, c * 0.6]) * 0.8
    if name == 'rumble':
        return rumble()
    if name == 'sparkle':
        return F3.load('sparkle') * 0.8
    if name == 'idea':
        out = np.zeros(int(SR * 0.8))
        for k, d in enumerate((0, 2, 4, 7)):
            g = FA.glock(FA.deg(d, 84), 0.5, 0.55)
            s = int(k * 0.07 * SR)
            out[s:s + len(g)] += g[:len(out) - s]
        return F3.norm(out, 0.4)
    if name == 'aww':
        out = np.zeros(int(SR * 1.6))
        for d in (0, 2, 4):
            g = FA.glock(FA.deg(d, 79), 1.5, 0.35)
            out[:len(g)] += g[:len(out)]
        return F3.norm(out, 0.4)
    if name == 'popper':
        return F3.load('popper') * 0.8
    if name == 'applause_small':
        return F3.fade(F3.load('applause_small'), 0.05, 0.8) * 0.7
    if name == 'door':
        return creak() * 0.6
    if name == 'boing':
        n = int(SR * 0.7)
        tt = np.arange(n) / SR
        f = 180 + 260 * np.exp(-tt * 5) * (1 + 0.35 * np.sin(tt * 2 * np.pi * 11))
        ph = np.cumsum(2 * np.pi * f / SR)
        s = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-tt * 4.5)
        return F3.fade(s, 0.003, 0.1) * 0.55
    if name == 'jump':
        w = F3.speed(F3.load('whoosh_fast'), 1.6)[:int(0.35 * SR)]
        return F3.norm(F3.fade(w, 0.005, 0.12), 0.3)
    if name == 'land':
        s = F3.load('step_hard')
        k = int(np.argmax(np.abs(s) > 0.3 * np.abs(s).max()))
        s = F3.fade(s[max(0, k - 200):k + int(0.25 * SR)], 0.002, 0.08)
        th = thunk()[:len(s)]
        s[:len(th)] += F3.norm(th, 1.0)[:len(s)] * 0.5
        return F3.norm(s, 0.45)
    if name == 'checkpoint':
        out = np.zeros(int(SR * 0.9))
        for k, d in enumerate((0, 4, 7, 12)):
            g = FA.glock(FA.deg([0, 2, 4, 7][k], 79), 0.6, 0.5)
            s = int(k * 0.08 * SR)
            out[s:s + len(g)] += g[:len(out) - s]
        return F3.norm(out, 0.4)
    if name == 'star':
        out = np.zeros(int(SR * 2.4))
        for k, d in enumerate((0, 2, 4, 7, 9, 11, 14)):
            g = FA.glock(FA.deg(d, 79), 1.4, 0.45)
            s = int(k * 0.09 * SR)
            out[s:s + len(g)] += g[:len(out) - s]
        sp = F3.load('sparkle')
        out[:len(sp)] += sp[:len(out)] * 0.6
        return F3.norm(out, 0.5)
    if name == 'blink':
        n = int(SR * 0.6)
        tt = np.arange(n) / SR
        s = np.sin(2 * np.pi * 1320 * tt) * (np.sin(2 * np.pi * 8 * tt) > 0) * np.exp(-tt * 2)
        return F3.fade(s, 0.003, 0.05) * 0.12
    if name == 'vanish':
        s = F3.speed(F3.load('zip'), 1.3)
        return F3.norm(F3.fade(s[:int(0.4 * SR)], 0.005, 0.15), 0.35)
    if name == 'slide':
        return F3.norm(F3.load('slide_whoosh'), 0.4)
    if name == 'gasp':
        b = F3.load('breath')
        return F3.fade(F3.speed(b, 1.5)[:int(0.4 * SR)], 0.01, 0.15) * 0.8
    if name == 'roar':
        return growl(120, 1.5, 0.15)
    if name == 'roar_sad':
        return growl(105, 1.6, -0.45, 0.4) * 0.85
    if name == 'roar_happy':
        return growl(130, 1.1, 0.5, 0.4)
    if name == 'squeak':
        return np.concatenate([squeak(2300, 0.12), np.zeros(int(SR * 0.04)), squeak(2700, 0.15)])
    if name == 'squeak2':
        return squeak(2500, 0.2, 0.6)
    if name == 'nibble':
        return nibble()
    if name == 'snap':
        return snap()
    if name == 'snore':
        return snore()
    if name == 'yawn':
        return F3.norm(syllable(170, 1.3, (650, 1100), -0.45), 0.45)
    if name == 'rustle':
        return rustle()
    if name == 'laugh':
        return ha_laugh()
    return np.zeros(10)


# ---------------------------------------------------------------- babble
VOICE = {'Chombe': (340, 1.0), 'Bubu': (265, 0.85), 'Ayat': (230, 0.7), 'Anbesa': (140, 0.9), 'Ayit': (700, 0.8)}
VOWELS = [(800, 1200), (400, 2000), (300, 2300), (500, 900), (350, 800)]


def syllable(f0, dur, vowel, up):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = f0 * (1 + up * t / dur) * (1 + 0.015 * np.sin(2 * np.pi * 6 * t))
    ph = np.cumsum(f) / SR
    saw = 2 * (ph % 1.0) - 1
    a, b = vowel
    v = FA.bp_fast(saw, a * 0.7, a * 1.3) + 0.6 * FA.bp_fast(saw, b * 0.8, b * 1.2) + 0.15 * saw
    env = np.minimum(1, t / 0.012) * np.minimum(1, (dur - t) / 0.04)
    return v * np.clip(env, 0, 1)


def babble(t0, t1, who, seed):
    f0, _ = VOICE.get(who, (300, 1))
    r = np.random.default_rng(abs(hash((who, str(seed), round(t0, 2)))) % (2 ** 32))
    if isinstance(seed, str):           # a reaction: one exclamation
        kind = seed[2:]
        dur = {'shock': 0.32, 'cheer': 0.45, 'idea': 0.28, 'hug': 0.5, 'wobble': 0.4}.get(kind, 0.3)
        up = {'shock': 0.5, 'cheer': 0.35, 'idea': 0.6, 'hug': -0.2, 'wobble': -0.3}.get(kind, 0.2)
        s = syllable(f0 * (1.25 if kind in ('shock', 'idea') else 1.1), dur, VOWELS[0 if kind != 'hug' else 4], up)
        return [(t0, F3.norm(s, 0.5))]
    out, t = [], t0 + 0.05
    while t < t1 - 0.1:
        d = r.uniform(0.09, 0.17)
        s = syllable(f0 * r.uniform(0.9, 1.2), d, VOWELS[r.integers(len(VOWELS))], r.uniform(-0.25, 0.3))
        out.append((t, F3.norm(s, r.uniform(0.32, 0.45))))
        t += d + r.uniform(0.01, 0.05)
        if r.random() < 0.15:
            t += 0.15
    return out


# ---------------------------------------------------------------- score
def shaker(S, t0, t1, bpm, vol=0.05):
    b = 60 / bpm / 2
    t = t0
    k = 0
    while t < t1:
        n = int(SR * 0.06)
        x = FA.bp_fast(FA.noise(n), 5000, 12000) * np.exp(-np.arange(n) / SR * 60)
        S.add(t, x, vol * (1.0 if k % 2 else 0.6), 0.3)
        t += b
        k += 1


PROG = [0, 5, 3, 4]       # I vi IV V (scale degrees, C major)


def chords(S, t0, t1, bpm, inst, vol, base=60, bass=True):
    b = 60 / bpm
    t, k = t0, 0
    while t < t1 - 0.05:
        root = PROG[(k // 4) % 4]
        if bass:
            S.add(t, FA.bass(FA.deg(root, 36), b * 0.9, 0.9), vol * 0.9, -0.1)
        if k % 2 == 1:
            for d in (root, root + 2, root + 4):
                sig = FA.pluck_fast(FA.deg(d, base), b * 0.8, 0.6) if inst == 'pluck' else FA.marimba(FA.deg(d, base), b, 0.5)
                S.add(t, sig, vol * 0.45, 0.2)
        t += b
        k += 1


def melody(S, t0, t1, bpm, inst, vol, base=72):
    b = 60 / bpm
    t = t0
    while t < t1 - 0.05:
        for (bt, d, du) in FA.THEME:
            tt = t + bt * b
            if tt >= t1 - 0.05:
                break
            m = FA.deg(d, base)
            sig = {'marimba': lambda: FA.marimba(m, du * b, 0.8), 'glock': lambda: FA.glock(m, du * b, 0.7),
                   'pluck': lambda: FA.pluck_fast(m, du * b * 1.5, 0.8), 'brass': lambda: FA.brass(m, du * b, 0.6)}[inst]()
            S.add(tt, sig, vol, 0.15)
        t += 8 * b


def section(S, t0, t1, mood):
    if mood == 'open':
        S.add(t0 + 0.2, FA.glock(FA.deg(7, 72), 1.0, 0.6), 0.25)
        melody(S, t0 + 0.6, t1, 112, 'marimba', 0.22)
        chords(S, t0 + 0.6, t1, 112, 'marimba', 0.16)
        melody(S, t0 + 0.6 + 60 / 112 * 4, t1, 112, 'glock', 0.07, 84)
    elif mood == 'walk':
        melody(S, t0, t1, 120, 'marimba', 0.20)
        chords(S, t0, t1, 120, 'pluck', 0.16)
        shaker(S, t0, t1, 120)
    elif mood == 'oops':
        S.add(t0 + 0.6, FA.kazoo_slide(392, 330, 0.35, 0.5), 0.18)
        S.add(t0 + 1.0, FA.kazoo_slide(370, 311, 0.35, 0.5), 0.18)
        S.add(t0 + 1.4, FA.kazoo_slide(349, 262, 0.9, 0.5), 0.18)
    elif mood == 'tender':
        melody(S, t0 + 0.5, t1, 84, 'glock', 0.10, 79)
        chords(S, t0 + 0.5, t1, 84, 'marimba', 0.12, bass=False)
    elif mood == 'play':
        melody(S, t0, t1, 132, 'pluck', 0.18)
        melody(S, t0 + 60 / 132 * 8, t1, 132, 'marimba', 0.12, 84)
        chords(S, t0, t1, 132, 'marimba', 0.15)
        shaker(S, t0, t1, 132, 0.06)
    elif mood == 'busy':
        chords(S, t0, t1, 140, 'pluck', 0.18)
        melody(S, t0, t1, 140, 'pluck', 0.14, 79)
        shaker(S, t0, t1, 140, 0.07)
    elif mood == 'comic':
        b = 60 / 96
        t = t0 + 0.4
        for k in range(int((t1 - t0 - 0.4) / b)):
            S.add(t + k * b, FA.bass(FA.deg([0, 4, 0, 4, 3, 2, 1, 4][k % 8], 36), b * 0.6, 0.9), 0.26, 0)
            if k % 2 == 1:
                S.add(t + k * b, FA.brass(FA.deg([4, 2, 3, 1][(k // 2) % 4], 60), b * 0.4, 0.5), 0.10, 0.2)
    elif mood == 'tense':
        b = 60 / 88
        t, k = t0 + 0.2, 0
        while t < t1 - 0.1:
            d = [5, 5, 4, 4, 5, 5, 3, 4][k % 8]
            S.add(t, FA.bass(FA.deg(d, 36), b * 0.8, 0.9), 0.24, 0)
            if k % 4 == 2:
                S.add(t, FA.pluck_fast(FA.deg(d + 2, 60), b * 1.6, 0.6), 0.10, 0.2)
            if k % 8 == 7:
                S.add(t + b / 2, FA.glock(FA.deg(d + 4, 79), b, 0.4), 0.05, -0.2)
            t += b
            k += 1
    elif mood == 'build':
        melody(S, t0 + 0.5, t1, 116, 'marimba', 0.18)
        chords(S, t0 + 0.5, t1, 116, 'marimba', 0.15)
        b = 60 / 116 / 2
        t, k = t0 + 0.5, 0
        while t < t1:
            if t > t0 + 4:
                S.add(t, FA.glock(FA.deg([0, 2, 4, 7, 9, 7, 4, 2][k % 8], 84), b, 0.4), 0.06, 0.3)
            t += b
            k += 1
    elif mood == 'happy':
        melody(S, t0, t1 - 1.5, 124, 'marimba', 0.22)
        melody(S, t0, t1 - 1.5, 124, 'brass', 0.06, 60)
        melody(S, t0 + 60 / 124 * 8, t1 - 1.5, 124, 'glock', 0.08, 84)
        chords(S, t0, t1 - 1.5, 124, 'marimba', 0.17)
        shaker(S, t0, t1 - 1.5, 124, 0.06)
        for d in (0, 2, 4, 7):
            S.add(t1 - 1.6, FA.marimba(FA.deg(d, 60), 1.6, 0.6), 0.14)
            S.add(t1 - 1.6, FA.glock(FA.deg(d, 84), 1.6, 0.4), 0.06)


def main():
    meta = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    vdir = sys.argv[3] if len(sys.argv) > 3 else None
    T = meta['seconds'] + 0.5
    n = int(SR * T)

    bed = FA.Score(n)
    b = F3.bed(n)
    if meta.get('ambient') == 'sky':
        bed.add(0, b, 0.35, -0.1)
        wnd = FA.bp_fast(F3.load('amb_wind'), 90, 6000)
        reps = int(np.ceil(n / len(wnd))) + 1
        wl = np.concatenate([wnd, wnd[::-1]] * reps)[:n]
        bed.add(0, wl, 0.16, 0.0)
    else:
        bed.add(0, b, 0.9, -0.1)
        bed.add(0, b[::-1].copy(), 0.6, 0.2)
    if meta.get('river', True):
        r = river(n)
        bed.add(0, r, 0.10, 0.25)

    mus = FA.Score(n)
    for t0, t1, mood in meta['music']:
        section(mus, t0, t1, mood)

    fxs = FA.Score(n)
    for t, name, g in meta['sfx']:
        fxs.add(t, fx(name), g, rng.uniform(-0.3, 0.3))
    for t, who in meta['steps']:
        g = F3.step('heavy' if who == 'Bubu' else 'walk')
        fxs.add(t, g, 0.32 if who != 'Ayat' else 0.22, -0.2 if who == 'Chombe' else 0.2)

    vox = FA.Score(n)
    for t0, t1, who, seed in meta['talk']:
        for (t, s) in babble(t0, t1, who, seed):
            vox.add(t, s, 0.55, {'Chombe': -0.2, 'Bubu': 0.2}.get(who, 0.0))

    nar = FA.Score(n)
    duck = np.ones(n)
    have = 0
    if vdir and os.path.isdir(vdir):
        for i, (t, text) in enumerate(meta['narr']):
            p = os.path.join(vdir, f'{i:02d}.wav')
            if not os.path.exists(p):
                continue
            d, sr = sf.read(p)
            if d.ndim > 1:
                d = d.mean(1)
            if sr != SR:
                d = np.interp(np.arange(0, len(d), sr / SR), np.arange(len(d)), d)
            nar.add(t, F3.norm(d, 0.9), 1.0, 0.0)
            s0, s1 = int(t * SR), min(n, int((t + len(d) / SR) * SR))
            duck[max(0, s0 - int(0.25 * SR)):s1 + int(0.3 * SR)] = 0.28
            have += 1
    k = int(0.25 * SR)
    duck = np.convolve(duck, np.ones(k) / k, 'same')
    # babble steps back under a narrator line too
    L = bed.L * (0.4 + 0.6 * duck) + mus.L * duck + fxs.L * (0.55 + 0.45 * duck) + vox.L * (0.4 + 0.6 * duck) + nar.L * 1.15
    R = bed.R * (0.4 + 0.6 * duck) + mus.R * duck + fxs.R * (0.55 + 0.45 * duck) + vox.R * (0.4 + 0.6 * duck) + nar.R * 1.15
    st = np.stack([L, R], 1)
    ref = np.percentile(np.abs(st), 99.95)
    st = np.tanh(st / max(ref, 1e-9) * 0.7) * 0.92
    fade = int(1.2 * SR)
    st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    sf.write(out, st.astype(np.float32), SR)
    print('wrote', out, 'narration clips', have)


if __name__ == '__main__':
    main()
