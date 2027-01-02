"""Soundtrack for a clay film: a small synthesized score that follows the action, plus sound effects.
No words, so music and sound carry the story: a bouncy theme, a gallop for the zip, a music-box
lullaby for the nap, sneaky plucks for the tiptoe, a stinger for the double take, a fanfare at the
finish and a warm reprise for the ending. Everything is made here with numpy (no samples needed,
except the few existing effects in kids/assets/sfx).

  python film_audio.py <film.json> <out.wav>
"""
import json, math, os, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
KIDS = os.path.dirname(HERE)
SR = 48000
FPS = 24
rng = np.random.default_rng(3)


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * np.exp(-t / d)
    return e


# ---------------------------------------------------------------- instruments
def pluck(m, dur, vel=0.5, bright=0.5):
    f = mtof(m)
    n = int(SR * dur)
    p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p) * vel
    out = np.zeros(n)
    k = 0.5 + 0.49 * (1 - bright * 0.2)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = k * (buf[i % p] + buf[(i + 1) % p])
    return out * np.minimum(1, np.arange(n) / 40)


def pluck_fast(m, dur, vel=0.5):
    """Karplus-Strong done a period at a time (fast enough for long scores)."""
    f = mtof(m)
    n = int(SR * dur)
    p = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, p) * vel
    chunks = []
    total = 0
    decay = 0.996 ** (440 / max(f, 60))
    while total < n:
        chunks.append(buf.copy())
        total += p
        buf = decay * 0.5 * (buf + np.roll(buf, -1))
    out = np.concatenate(chunks)[:n]
    return out * np.minimum(1, np.arange(n) / 30)


def marimba(m, dur, vel=0.5):
    f = mtof(m)
    n = int(SR * max(dur, 0.6))
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.45) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.08)
         + 0.12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.03))
    return vel * s * np.minimum(1, t / 0.002)


def glock(m, dur, vel=0.5):
    f = mtof(m)
    n = int(SR * max(dur, 1.4))
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.35)
         + 0.2 * np.sin(2 * np.pi * f * 5.40 * t) * np.exp(-t / 0.12))
    return vel * s * np.minimum(1, t / 0.001)


def bass(m, dur, vel=0.5):
    f = mtof(m)
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) + 0.08 * np.sin(6 * np.pi * f * t)
    return vel * s * np.minimum(1, t / 0.004) * np.exp(-t / 0.35)


def brass(m, dur, vel=0.5):
    f = mtof(m)
    n = int(SR * dur)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.3)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    s = sum((0.9 ** k) / k * np.sin(k * ph) for k in range(1, 9))
    a = np.minimum(1, t / 0.04) * np.minimum(1, (dur - t) / 0.08)
    return vel * 0.5 * s * a


def kazoo_slide(f0, f1, dur, vel=0.5):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sign(np.sin(ph)) * 0.3 + np.sin(ph) * 0.7
    return vel * s * np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05)


def noise(n):
    return rng.uniform(-1, 1, n)


def lowpass(x, a):
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc)
        y[i] = acc
    return y


def lp_fast(x, cutoff):
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (fr / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def bp_fast(x, lo, hi):
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= ((fr > lo) & (fr < hi)).astype(float)
    return np.fft.irfft(X, len(x))


# ---------------------------------------------------------------- effects
def fx(name):
    t = lambda d: np.arange(int(SR * d)) / SR
    if name == 'step':
        tt = t(0.12)
        return (np.sin(2 * np.pi * (90 - 200 * tt) * tt) * np.exp(-tt / 0.03) * 0.8
                + lp_fast(noise(len(tt)), 900) * np.exp(-tt / 0.02) * 0.6)
    if name == 'tiptoe_step':
        return pluck_fast(rng.choice([55, 59, 62]), 0.25, 0.6) * 0.6
    if name == 'whoosh':
        tt = t(0.45)
        x = bp_fast(noise(len(tt)), 300, 3000)
        return x * np.sin(np.pi * tt / 0.45) ** 2 * 0.9
    if name == 'zip':
        tt = t(0.5)
        f = 300 * (1 + 10 * (tt / 0.5) ** 0.6)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.25) * 0.5
        x = bp_fast(noise(len(tt)), 800, 6000) * np.exp(-tt / 0.18) * 0.6
        return s + x
    if name == 'skid':
        tt = t(0.6)
        x = bp_fast(noise(len(tt)), 1500, 5000) * (1 - tt / 0.6) * 0.5
        sq = np.sin(2 * np.pi * np.cumsum(1800 - 900 * tt) / SR) * 0.15 * (1 - tt / 0.6)
        return x + sq
    if name == 'yawn':
        return kazoo_slide(330, 180, 1.1, 0.35) * np.hanning(int(SR * 1.1)) ** 0.3
    if name == 'flop':
        tt = t(0.3)
        return np.sin(2 * np.pi * (70 - 60 * tt) * tt) * np.exp(-tt / 0.08) + lp_fast(noise(len(tt)), 500) * np.exp(-tt / 0.05) * 0.5
    if name == 'snore':
        tt = t(1.6)
        inhale = (tt < 0.9) * np.sin(np.pi * np.minimum(tt, 0.9) / 0.9)
        exhale = (tt >= 0.9) * np.sin(np.pi * np.clip((tt - 0.9) / 0.7, 0, 1))
        rasp = np.sign(np.sin(2 * np.pi * 38 * tt)) * 0.6 + lp_fast(noise(len(tt)), 400) * 0.6
        whistle = np.sin(2 * np.pi * (900 + 200 * tt) * tt) * 0.12
        return lp_fast(rasp, 600) * inhale * 0.9 + (bp_fast(noise(len(tt)), 300, 1500) * 0.3 + whistle) * exhale
    if name == 'shh':
        tt = t(0.8)
        return bp_fast(noise(len(tt)), 2500, 7000) * np.sin(np.pi * tt / 0.8) ** 0.6 * 0.5
    if name == 'slide':
        tt = t(0.6)
        f = 500 * 4 ** (tt / 0.6)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, tt / 0.02) * 0.5
    if name == 'slidedown':
        return kazoo_slide(392, 196, 0.9, 0.35)
    if name == 'snap':
        tt = t(0.4)
        return noise(len(tt)) * np.exp(-tt / 0.006) + np.sin(2 * np.pi * 220 * tt) * np.exp(-tt / 0.12) * 0.5
    if name == 'clap':
        out = np.zeros(int(SR * 1.2))
        for k in range(6):
            s0 = int(SR * (0.18 * k + rng.uniform(0, 0.03)))
            tt = t(0.08)
            out[s0:s0 + len(tt)] += bp_fast(noise(len(tt)), 800, 4000) * np.exp(-tt / 0.012)
        return out
    if name == 'tick':
        tt = t(0.12)
        return np.sin(2 * np.pi * 1200 * tt) * np.exp(-tt / 0.015) * 0.7
    if name == 'dingup':
        return glock(96, 1.2, 0.6) + glock(91, 1.2, 0.3)
    p = os.path.join(KIDS, 'assets', 'sfx', name + '.wav')
    if os.path.exists(p):
        d, sr = sf.read(p)
        if d.ndim > 1:
            d = d.mean(1)
        idx = np.arange(0, len(d), sr / SR)
        return np.interp(idx, np.arange(len(d)), d)
    raise KeyError(name)


# ---------------------------------------------------------------- score
C_MAJ = [0, 2, 4, 5, 7, 9, 11]


def deg(d, base=60):
    o, k = divmod(d, 7)
    return base + 12 * o + C_MAJ[k]


THEME = [(0, 0, .5), (.5, 2, .5), (1, 4, .5), (1.5, 2, .5), (2, 3, .5), (2.5, 5, .5), (3, 4, 1),
         (4, 2, .5), (4.5, 4, .5), (5, 7, .5), (5.5, 4, .5), (6, 1, .5), (6.5, 3, .5), (7, 2, 1)]
CHORDS = [0, 3, 0, 4]      # bass roots per 2 beats... per bar of 2 beats


class Score:
    def __init__(self, n):
        self.L = np.zeros(n)
        self.R = np.zeros(n)

    def add(self, t, sig, vol=1.0, pan=0.0):
        s0 = int(t * SR)
        if s0 >= len(self.L) or s0 + len(sig) <= 0:
            return
        if s0 < 0:
            sig = sig[-s0:]
            s0 = 0
        e = min(len(self.L), s0 + len(sig))
        g = sig[:e - s0] * vol
        self.L[s0:e] += g * math.sqrt(0.5 * (1 - pan))
        self.R[s0:e] += g * math.sqrt(0.5 * (1 + pan))


def theme(S, t0, bpm, inst='marimba', vol=0.30, base=72, bars=1, bassvol=0.22, pan=0.15):
    b = 60.0 / bpm
    for rep in range(bars):
        tt = t0 + rep * 8 * b
        for (bt, d, du) in THEME:
            m = deg(d, base)
            sig = marimba(m, du * b, 0.8) if inst == 'marimba' else (glock(m, du * b, 0.7) if inst == 'glock'
                                                                      else pluck_fast(m, du * b * 1.5, 0.8))
            S.add(tt + bt * b, sig, vol, pan)
        for k, root in enumerate([0, 3, 0, 4, 0, 3, 4, 0]):
            S.add(tt + k * b, bass(deg(root, 36), b * 0.9, 0.9), bassvol, -0.1)


def section_music(S, film):
    st = {s['name']: s['start'] / FPS for s in film['shots']}
    ln = {s['name']: s['frames'] / FPS for s in film['shots']}
    # S01: a little marimba pickup and the theme
    theme(S, st['S01'] + 0.3, 120, 'marimba', 0.26, 72, 1)
    # S02 + S03: bouncy theme with pizzicato counter line
    t = st['S02']
    bpm = 120
    b = 60 / bpm
    nb = int((ln['S02'] + ln['S03']) / b)
    for k in range(0, nb, 8):
        theme(S, t + k * b, bpm, 'marimba' if (k // 8) % 2 == 0 else 'pluck', 0.22, 72, 1, 0.20)
    for k in range(nb):
        if k % 2 == 1:
            S.add(t + k * b, pluck_fast(deg([4, 2, 4, 6][(k // 2) % 4], 60), 0.3, 0.6), 0.10, -0.3)
    # S04: hush; a held low note and a soft tick on each beat, rising chord on 'go'
    t = st['S04']
    for k in range(6):
        S.add(t + k * 0.5, fx('tick'), 0.12)
    go = t + 72 / FPS
    for i, d in enumerate([0, 2, 4, 7, 9, 11, 14]):
        S.add(go + i * 0.035, marimba(deg(d, 72), 0.3, 0.8), 0.22, 0.2)
    # Chombe's steady walking motif (slow pluck bass) S04 'go' to S05 end
    b = 60 / 96
    k = 0
    tt = go + 0.4
    while tt < st['S06']:
        S.add(tt, pluck_fast(deg([0, 4, 2, 4][k % 4], 48), 0.6, 0.7), 0.14, -0.2)
        k += 1
        tt += b
    # S05: gallop while Bubu zips (first 1.8 s), then a laughing trill
    t = st['S05']
    for k in range(12):
        S.add(t + k * 0.15, marimba(deg([7, 9, 11, 9][k % 4], 72), 0.2, 0.8), 0.18, 0.3)
    S.add(t + 100 / FPS, marimba(deg(11, 72), 0.2), 0.16)
    # the smug look back at slow Chombe: two lazy, cocky bass notes and a little kazoo shrug
    S.add(t + 50 / FPS, bass(deg(4, 36), 0.5), 0.30)
    S.add(t + 62 / FPS, bass(deg(0, 36), 0.7), 0.30)
    S.add(t + 72 / FPS, kazoo_slide(mtof(deg(4, 60)), mtof(deg(0, 60)), 0.5), 0.10, 0.2)
    S.add(t + 104 / FPS, marimba(deg(9, 72), 0.2), 0.16)
    # S06: music-box lullaby (glockenspiel, slow), continues under the first part of S07
    t = st['S06'] + 0.2
    lull = [(0, 4), (1, 2), (2, 4), (3, 1), (4, 2), (5, 0), (6, 2), (8, 4), (9, 2), (10, 4), (11, 5), (12, 4), (14, 2)]
    for rep in range(2):
        for bt, d in lull:
            S.add(t + rep * 8 + bt * 0.5, glock(deg(d, 79), 1.0, 0.6), 0.12, 0.2)
    # S07: sneaky pizzicato for the tiptoe
    t = st['S07'] + 96 / FPS
    sneak = [0, 2, 3, 2, 0, -1, 0, 4]
    for k in range(16):
        S.add(t + k * 0.25, pluck_fast(deg(sneak[k % 8], 48), 0.3, 0.7), 0.14 if k % 2 == 0 else 0.08, -0.2)
    # S08: lullaby again for the waking; stinger on the double take; frantic run at the end
    t = st['S08']
    for bt, d in lull[:6]:
        S.add(t + 0.2 + bt * 0.5, glock(deg(d, 79), 1.0, 0.5), 0.10)
    dt = t + 84 / FPS
    for m in (60, 63, 66, 69):
        S.add(dt, brass(m, 0.5, 0.6), 0.10)
    # S09: building tension: fast ostinato, rising every bar
    t = st['S09']
    for k in range(int(ln['S09'] / 0.125)):
        bar = k // 8
        S.add(t + k * 0.125, marimba(deg([0, 4, 7, 4][k % 4] + bar, 60), 0.12, 0.7), 0.13, 0.2)
        if k % 4 == 0:
            S.add(t + k * 0.125, bass(deg(bar, 36), 0.4), 0.18)
    # S10: fanfare as the ribbon breaks
    t = st['S10'] + 22 / FPS
    for (bt, ms, du) in [(0, (72, 76, 79), 0.25), (0.25, (72, 76, 79), 0.25), (0.5, (72, 76, 79), 0.25),
                         (0.75, (76, 79, 84), 1.4)]:
        for m in ms:
            S.add(t + bt, brass(m, du, 0.6), 0.09)
    S.add(t, glock(96, 1.5, 0.6), 0.12)
    theme(S, t + 2.0, 132, 'marimba', 0.20, 72, 1, 0.16)
    # S11: the warm reprise, slower, ending on a chord as we fade
    t = st['S11'] + 0.5
    theme(S, t, 100, 'pluck', 0.22, 72, 1, 0.18)
    theme(S, t + 8 * 0.6, 100, 'marimba', 0.22, 72, 1, 0.18)
    end = st['S11'] + ln['S11'] - 2.2
    for m in (60, 64, 67, 72):
        S.add(end, glock(m + 12, 2.0, 0.5), 0.10)
        S.add(end, marimba(m, 1.5, 0.6), 0.12)


def footsteps(S, film):
    """A soft clay squish on every footfall of a walking puppet, worked out from the walk cycle."""
    sys.path.insert(0, HERE)
    import film as F
    for shot in film['shots']:
        want = [e for e in shot.get('sfx', []) if e[0] in ('steps', 'tiptoe')]
        if not want:
            continue
        for name, tr in shot.get('chars', {}).items():
            stride = 0.030 if name == 'chombe' else 0.034
            pf = F.Perf(dict(name=name), tr, shot['frames'])
            last = None
            for f in range(shot['frames']):
                g = pf.gait(f)
                if g not in ('walk', 'tiptoe'):
                    last = None
                    continue
                k = int(2 * pf.dist[f] / (2 * stride))
                if last is not None and k != last:
                    for e in want:
                        if e[1] <= f <= e[2]:
                            t = (shot['start'] + f) / FPS
                            if g == 'tiptoe' and e[0] == 'tiptoe':
                                S.add(t, fx('tiptoe_step'), e[3] * 0.5, 0.2)
                            elif e[0] == 'steps':
                                S.add(t, fx('step'), e[3] * (0.5 if name == 'chombe' else 0.35), -0.2 if name == 'chombe' else 0.2)
                last = k


def main():
    film = json.load(open(sys.argv[1]))
    start = 0
    for s in film['shots']:
        s['start'] = start
        start += s['frames']
    n = int(SR * start / FPS)
    S = Score(n)
    section_music(S, film)
    footsteps(S, film)
    for shot in film['shots']:
        for e in shot.get('sfx', []):
            if e[0] in ('steps', 'tiptoe'):
                continue
            name, f, vol = e
            S.add((shot['start'] + f) / FPS, fx(name), vol * 0.6, 0.0)
    # fade the very end
    fo = int(SR * 1.2)
    ramp = np.linspace(1, 0, fo)
    S.L[-fo:] *= ramp
    S.R[-fo:] *= ramp
    st = np.stack([S.L, S.R], 1)
    peak = np.abs(st).max()
    st *= 0.89 / max(peak, 1e-6)
    sf.write(sys.argv[2], st.astype(np.float32), SR)
    print('wrote', sys.argv[2], f'{start / FPS:.2f}s', 'peak', peak)


if __name__ == '__main__':
    main()
