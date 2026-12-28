"""Soundtrack for "The Race" v3: real recorded sound (CC0) under an Amharic narrator.

Layers, quietest first:
  1. a meadow bed: birdsong and a light breeze, recorded, looped with crossfades
  2. the small score from kids/clay/film_audio.py, ducked by about 9 dB under every narration line
  3. sound effects from recordings in ./sfx (steps on dirt, cloth, breaths, whooshes, applause ...);
     footsteps land on the puppets' actual footfalls
  4. the narrator: voice/<shot>.wav at each shot's narr frame, when the clip exists

  python film3_audio.py <film3_race.json> <out.wav>
"""
import json, math, os, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'clay'))
import film_audio as FA        # noqa: E402

SR, FPS = FA.SR, FA.FPS
SFX = os.path.join(HERE, 'sfx')
VOICE = os.path.join(HERE, 'voice')
rng = np.random.default_rng(11)
_cache = {}


def load(name):
    if name not in _cache:
        d, sr = sf.read(os.path.join(SFX, name + '.wav'))
        if d.ndim > 1:
            d = d.mean(1)
        _cache[name] = d.astype(np.float64)
    return _cache[name].copy()


def speed(x, k):
    """Play at k times the speed (k < 1 is slower and lower)."""
    idx = np.arange(0, len(x) - 1, k)
    return np.interp(idx, np.arange(len(x)), x)


def norm(x, peak=1.0):
    return x * (peak / max(np.abs(x).max(), 1e-9))


def fade(x, a=0.005, b=0.03):
    n = len(x)
    ea, eb = max(1, int(a * SR)), max(1, int(b * SR))
    e = np.ones(n)
    e[:ea] = np.linspace(0, 1, ea)[:n]
    e[-eb:] = np.linspace(1, 0, eb)[-n:] if n >= eb else np.linspace(1, 0, n)
    return x * e


def grains(name, n_max=12, win=0.22, thresh=0.35):
    """Cut a recording of several steps into single footfalls at its loud onsets."""
    x = load(name)
    env = np.convolve(np.abs(x), np.ones(240) / 240, 'same')
    env /= env.max()
    out, i = [], 0
    while i < len(x) and len(out) < n_max:
        if env[i] > thresh:
            s = max(0, i - int(0.01 * SR))
            g = x[s:s + int(win * SR)]
            out.append(norm(fade(g, 0.002, 0.08)))
            i = s + int(win * SR)
        else:
            i += 64
    return out


STEPS = None


def step(kind='walk'):
    global STEPS
    if STEPS is None:
        STEPS = grains('steps_walk') + grains('steps_far')
    g = STEPS[rng.integers(len(STEPS))]
    if kind == 'tiptoe':
        g = FA.bp_fast(speed(g, 1.25), 900, 9000) * 0.5
    elif kind == 'heavy':
        g = speed(g, 0.85)
    return g * rng.uniform(0.8, 1.0)


def fx(name):
    """Each old effect name mapped to a recording (or a light blend with the old synth where no recording fits)."""
    if name == 'ding':
        return load('ding')
    if name == 'dingup':
        return load('ding_high')
    if name == 'sparkle':
        return load('sparkle') * 0.7
    if name == 'boing':                       # Bubu's warm-up hop: a landing on dirt plus a cloth flick
        t, c = step('heavy') * 0.9, load('cloth')[:int(0.22 * SR)] * 0.25
        n = max(len(t), len(c))
        return np.pad(t, (0, n - len(t))) + np.pad(c, (0, n - len(c)))
    if name == 'pop':
        return load('pop') * 0.6
    if name == 'whoosh':
        return load('whoosh')
    if name == 'zip':
        a, b = load('whoosh_fast'), load('zip')
        n = max(len(a), len(b))
        return np.pad(a, (0, n - len(a))) * 0.9 + np.pad(b, (0, n - len(b))) * 0.5
    if name == 'skid':
        x = load('slide_whoosh')[:int(0.7 * SR)]
        return fade(FA.bp_fast(x, 300, 6000), 0.005, 0.25) * 0.9
    if name == 'bleat':
        return FA.fx('bleat')
    if name == 'tick':
        return FA.fx('tick') * 0.5
    if name == 'yawn':                        # a long, lazy breath out
        return fade(speed(load('sigh'), 0.82), 0.05, 0.3)
    if name == 'flop':
        t = step('heavy')
        c = load('cloth')
        n = max(len(t), len(c))
        return np.pad(t, (0, n - len(t))) + np.pad(c, (0, n - len(c))) * 0.6
    if name == 'snore':                       # a slowed, darkened breath in, a soft breath out
        b = load('breath')
        inh = FA.lp_fast(speed(b, 0.45), 700)
        exh = FA.lp_fast(speed(load('sigh'), 0.9), 1200) * 0.5
        syn = FA.fx('snore') * 0.25
        n = max(len(inh) + len(exh), len(syn))
        out = np.zeros(n)
        out[:len(inh)] += norm(inh) * 0.8
        out[len(inh):len(inh) + len(exh)] += norm(exh) * 0.45
        out[:len(syn)] += syn
        return out
    if name == 'shh':
        return FA.fx('shh') * 0.8
    if name == 'slide':
        return FA.fx('slide') * 0.6
    if name == 'slidedown':
        return FA.fx('slidedown') * 0.6
    if name == 'snap':                        # the ribbon breaking
        x = load('popper')
        return x * 0.8
    if name == 'cheer':
        a, b = load('applause_big'), load('crowd_clap')
        n = max(len(a), len(b))
        return fade(np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b))) * 0.5, 0.05, 1.2)
    if name == 'clap':
        return fade(load('applause_small'), 0.02, 0.6)
    return FA.fx(name)


def bed(n):
    """Birds and breeze for the whole film, looped with long crossfades so it never repeats audibly."""
    out = np.zeros(n)
    for name, vol, hp in (('amb_birds', 0.10, 400), ('amb_wind', 0.05, 120)):
        src = FA.bp_fast(load(name), hp, 12000)
        L, xf = len(src), int(2.0 * SR)
        pos = 0
        while pos < n:
            off = rng.integers(0, max(1, L // 3))
            seg = src[off:].copy()
            seg[:xf] *= np.linspace(0, 1, xf)
            seg[-xf:] *= np.linspace(1, 0, xf)
            e = min(n, pos + len(seg))
            out[pos:e] += seg[:e - pos] * vol
            pos += len(seg) - xf
    return out


def footsteps(S, film):
    """A real footfall on every planted step of a walking puppet, from the same walk cycle the render uses."""
    import film as F
    for shot in film['shots']:
        want = [e for e in shot.get('sfx', []) if e[0] in ('steps', 'tiptoe')]
        if not want:
            continue
        for name, tr in shot.get('chars', {}).items():
            stride = 0.028 if name == 'chombe' else 0.034
            pf = F.Perf(dict(name=name, stride=stride), tr, shot['frames'])
            last = None
            for f in range(shot['frames']):
                g = pf.gait(f)
                if g not in ('walk', 'tiptoe'):
                    last = None
                    continue
                k = int(pf.dist[f] / stride)
                if last is not None and k != last:
                    for e in want:
                        if e[1] <= f <= e[2]:
                            t = (shot['start'] + f) / FPS
                            pan = -0.25 if name == 'chombe' else 0.25
                            if g == 'tiptoe' and e[0] == 'tiptoe':
                                S.add(t, step('tiptoe'), e[3] * 0.35, pan)
                            elif e[0] == 'steps':
                                S.add(t, step('heavy' if name == 'chombe' else 'walk'),
                                      e[3] * (0.55 if name == 'chombe' else 0.4), pan)
                last = k


def main():
    film = json.load(open(sys.argv[1]))
    start = 0
    for s in film['shots']:
        s['start'] = start
        start += s['frames']
    n = int(SR * start / FPS) + SR
    music = FA.Score(n)
    FA.section_music(music, film)
    sfx = FA.Score(n)
    footsteps(sfx, film)
    for shot in film['shots']:
        for e in shot.get('sfx', []):
            if e[0] in ('steps', 'tiptoe'):
                continue
            name, f, vol = e
            sfx.add((shot['start'] + f) / FPS, fx(name), vol * 0.7, 0.0)
    # narration and the duck it puts on the music
    voice = np.zeros(n)
    duck = np.ones(n)
    have = 0
    for shot in film['shots']:
        for f0, text, sec in shot.get('narr', []):
            t0 = (shot['start'] + f0) / FPS
            p = os.path.join(VOICE, shot['name'] + '.wav')
            if os.path.exists(p):
                d, sr = sf.read(p)
                if d.ndim > 1:
                    d = d.mean(1)
                if sr != SR:
                    d = np.interp(np.arange(0, len(d), sr / SR), np.arange(len(d)), d)
                d = norm(d, 0.9)
                s0 = int(t0 * SR)
                e = min(n, s0 + len(d))
                voice[s0:e] += d[:e - s0]
                sec = len(d) / SR
                have += 1
            a, b = int((t0 - 0.25) * SR), int((t0 + sec + 0.35) * SR)
            duck[max(0, a):min(n, b)] = 0.35
    k = int(0.18 * SR)
    duck = np.convolve(duck, np.ones(k) / k, 'same')     # smooth the duck in and out
    mL, mR = music.L * duck, music.R * duck
    amb = bed(n)
    L = amb + mL * 0.55 + sfx.L + voice * 0.95
    R = amb + mR * 0.55 + sfx.R + voice * 0.95
    fo = int(SR * 1.5)
    for ch in (L, R):
        ch[-fo:] *= np.linspace(1, 0, fo)
    st = np.stack([L, R], 1)[:int(SR * start / FPS)]
    st = np.tanh(st * 1.1) / np.tanh(1.1)              # gentle limiter
    st *= 0.89 / max(np.abs(st).max(), 1e-6)
    sf.write(sys.argv[2], st.astype(np.float32), SR)
    print('wrote', sys.argv[2], f'{start / FPS:.2f}s', 'narration clips:', have)


if __name__ == '__main__':
    main()
