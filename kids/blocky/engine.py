"""A tiny animation engine for Chombe's Block World films.

Characters move along timed keys (walk cycles come from the distance travelled), acts layer poses on top
(talk, wave, jump, place, cheer...), props are single blocks with timed motion segments, particle bursts
make sparkles, splashes and dust, and the camera is a list of shots with eased keys.
Every frame is computed from time alone, so any frame can render on any machine.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Euler, Quaternion, Vector

import avatar as A
import blocks as B

FPS = 24
STRIDE = {'Chombe': 0.95, 'Bubu': 1.05, 'Ayat': 0.85, 'Anbesa': 1.35, 'Ayit': 0.40}


def ss(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def env(t, t0, t1, fade=0.2):
    if t < t0 - 1e-6 or t > t1 + 1e-6:
        return 0.0
    a = ss((t - t0) / fade) if fade > 0 else 1.0
    b = ss((t1 - t) / fade) if fade > 0 else 1.0
    return min(a, b)


def lerp(a, b, u):
    return a + (b - a) * u


def angdiff(a, b):
    return (b - a + 180) % 360 - 180


# ---------------------------------------------------------------- characters
class Track:
    def __init__(self, char, ground, blink_seed=0):
        self.c = char
        self.ground = ground          # fn(x, y, t) -> z
        self.keys = []                # (t, x, y, yaw|None)
        self.acts = []
        self.blink_seed = blink_seed
        self._pre = None

    def at(self, t, x, y, yaw=None):
        self.keys.append((t, x, y, yaw))
        self._pre = None
        return self

    def act(self, t0, t1, kind, **p):
        self.acts.append((t0, t1, kind, p))
        return self

    # path sampled once: position, cumulative distance, smoothed yaw
    def _prepare(self, T_end):
        ks = sorted(self.keys, key=lambda k: k[0])
        self.keys = ks
        dt = 1.0 / 48
        n = int(T_end / dt) + 2
        ts = np.arange(n) * dt
        xs, ys = np.zeros(n), np.zeros(n)
        for i, t in enumerate(ts):
            xs[i], ys[i] = self._raw(t)
        d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
        sp = np.concatenate([[0], np.hypot(np.diff(xs), np.diff(ys)) / dt])
        yaw = np.zeros(n)
        cur = ks[0][3] if ks[0][3] is not None else 0.0
        for i, t in enumerate(ts):
            want = cur
            if sp[i] > 0.25:
                vx, vy = xs[min(i + 1, n - 1)] - xs[max(i - 1, 0)], ys[min(i + 1, n - 1)] - ys[max(i - 1, 0)]
                # characters face -Y at yaw 0
                want = math.degrees(math.atan2(vx, -vy))
            else:
                k = self._key_at(t)
                if k[3] is not None:
                    want = k[3]
            cur = cur + angdiff(cur, want) * min(1.0, dt * 7.0)
            yaw[i] = cur
        # walk amount eases in/out with speed
        walk = np.clip(sp / 1.2, 0, 1)
        k = 9
        wk = np.convolve(np.pad(walk, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), mode='same')[k:-k]
        self._pre = (ts, xs, ys, d, yaw, wk, dt)

    def _key_at(self, t):
        last = self.keys[0]
        for k in self.keys:
            if k[0] <= t:
                last = k
        return last

    def _raw(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1], ks[0][2]
        for a, b in zip(ks, ks[1:]):
            if a[0] <= t <= b[0]:
                u = (t - a[0]) / max(b[0] - a[0], 1e-6)
                # ease only at the ends of a run of moving keys
                u = ss(u) * 0.35 + u * 0.65
                return lerp(a[1], b[1], u), lerp(a[2], b[2], u)
        return ks[-1][1], ks[-1][2]

    def state(self, t, T_end):
        if self._pre is None:
            self._prepare(T_end)
        ts, xs, ys, d, yaw, wk, dt = self._pre
        i = min(int(t / dt), len(ts) - 2)
        f = t / dt - i
        x = lerp(xs[i], xs[i + 1], f)
        y = lerp(ys[i], ys[i + 1], f)
        dist = lerp(d[i], d[i + 1], f)
        yw = yaw[i] + angdiff(yaw[i], yaw[i + 1]) * f
        w = lerp(wk[i], wk[i + 1], f)
        carry = getattr(self, 'carry', None)
        if carry:                     # standing on something that moves (a platform): offset without walking
            dx, dy = carry(t)
            x += dx
            y += dy
        return x, y, dist, yw, w

    def footfalls(self, T_end):
        """Times when a foot lands (for footstep sounds)."""
        if self._pre is None:
            self._prepare(T_end)
        ts, xs, ys, d, yaw, wk, dt = self._pre
        st = STRIDE.get(self.c.name, 1.0)
        out = []
        prev = 0
        for i, t in enumerate(ts):
            n = int(d[i] / (st / 2))
            air = getattr(self, 'air', None)
            if n != prev and wk[i] > 0.3 and not (air and air(t)):
                out.append(round(float(t), 3))
            prev = n
        return out

    def apply(self, t, T_end, look_at=None):
        c = self.c
        x, y, dist, yaw, walk = self.state(t, T_end)
        phase = dist / STRIDE.get(c.name, 1.0)
        P = dict(walk=walk, phase=phase, arms=None, look=(0, 0), blink=0.0, mouth=0.0, smile=0.25, brows=0.0,
                 head=[0, 0, 0], lean=0.0, jump=0.0)
        zoff, yaw_off, body_rz = 0.0, 0.0, 0.0
        sit_e = 0.0
        arms = {}
        target = None
        for (t0, t1, kind, p) in self.acts:
            e = env(t, t0, t1, p.get('fade', 0.2))
            if e <= 0:
                continue
            u = (t - t0) / max(t1 - t0, 1e-6)
            if kind == 'talk':
                s = p.get('seed', 1)
                m = 0.5 + 0.5 * math.sin(t * 17.0 + s) * math.sin(t * 6.3 + 2 * s)
                P['mouth'] = max(P['mouth'], e * (0.25 + 0.6 * abs(m)))
            elif kind == 'smile':
                P['smile'] = lerp(P['smile'], p.get('v', 1.0), e)
            elif kind == 'brows':
                P['brows'] = lerp(P['brows'], p.get('v', -1.0), e)
            elif kind == 'mouth':
                P['mouth'] = max(P['mouth'], e * p.get('v', 0.8))
            elif kind == 'wave':
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                arms[sd] = (lerp(0, -165, e), 0, s * (20 + 25 * math.sin(t * 9.0)) * e)
                P['smile'] = max(P['smile'], e)
            elif kind == 'cheer':
                b = abs(math.sin((t - t0) * math.pi * p.get('rate', 2.2)))
                zoff += e * b * p.get('h', 0.45)
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (lerp(0, -170, e), 0, s * 25 * e)
                P['smile'] = max(P['smile'], e)
                P['mouth'] = max(P['mouth'], 0.7 * e)
                P['jump'] = max(P['jump'], b * e)
            elif kind == 'jump':
                h = p.get('h', 1.0)
                zoff += 4 * h * u * (1 - u)
                P['jump'] = max(P['jump'], math.sin(u * math.pi))
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-60 * math.sin(u * math.pi), 0, s * 30 * math.sin(u * math.pi))
            elif kind == 'hop':           # little happy hops in place
                b = abs(math.sin((t - t0) * math.pi * p.get('rate', 2.5)))
                zoff += e * b * p.get('h', 0.25)
            elif kind == 'shock':
                P['brows'] = lerp(P['brows'], -0.9, e)
                P['mouth'] = max(P['mouth'], 0.9 * e)
                P['smile'] = lerp(P['smile'], -0.6, e)
                P['lean'] -= 10 * e
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-40 * e, 0, s * 55 * e)
                zoff += 0.15 * e * math.sin(min(u * 3, 1) * math.pi)
            elif kind == 'sad':
                P['brows'] = lerp(P['brows'], -0.8, e)
                P['smile'] = lerp(P['smile'], -0.8, e)
                P['head'][0] += 14 * e
            elif kind == 'think':
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                arms[sd] = (-115 * e, 0, s * -35 * e)
                P['head'][0] -= 10 * e
                P['head'][2] += 8 * e * s
                P['look'] = (0.4 * s * e, 0.8 * e)
                P['brows'] = lerp(P['brows'], 0.3, e)
                P['smile'] = lerp(P['smile'], 0.0, e)
            elif kind == 'idea':
                P['brows'] = lerp(P['brows'], -0.4, e)
                P['mouth'] = max(P['mouth'], 0.6 * e)
                P['smile'] = max(P['smile'], e)
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                arms[sd] = (-170 * e, 0, s * 10 * e)
                zoff += 0.25 * e * abs(math.sin(min(u * 2, 1) * math.pi))
            elif kind == 'place':
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                sw = math.sin(u * math.pi)
                arms[sd] = (-95 * sw - 10, 0, s * 8)
                P['lean'] += 14 * sw
                P['head'][0] += 10 * sw
            elif kind == 'carry':
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-70 * e, 0, s * -8 * e)
            elif kind == 'point':
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                arms[sd] = (-88 * e, 0, s * p.get('spread', 10) * e)
            elif kind == 'hug':
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-80 * e, 0, s * lerp(50, 5, ss(u * 2)) * e)
                P['smile'] = max(P['smile'], e)
                P['blink'] = max(P['blink'], 0.85 * e * ss(u * 3 - 0.5))
            elif kind == 'shake':
                body_rz += e * 22 * math.sin(t * 38)
                P['head'][2] += e * 30 * math.sin(t * 38 + 0.6)
                P['blink'] = max(P['blink'], 0.9 * e)
            elif kind == 'wobble':      # arms flailing for balance
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-30 * e + 25 * e * math.sin(t * 14 + s), 0, s * (70 + 20 * math.sin(t * 11)) * e)
                P['lean'] += 8 * e * math.sin(t * 7)
                P['brows'] = lerp(P['brows'], -0.9, e)
                P['mouth'] = max(P['mouth'], 0.6 * e)
            elif kind == 'look':
                target = (p['target'], e)
            elif kind == 'sit':
                zoff -= p.get('drop', 0.45) * e
                sit_e = max(sit_e, e)
            elif kind == 'yaw':
                yaw_off += angdiff(0, p['v']) * e
            elif kind == 'nod':
                P['head'][0] += e * 14 * math.sin((t - t0) * 9)
            elif kind == 'headshake':
                P['head'][2] += e * 22 * math.sin((t - t0) * 9)
            elif kind == 'asleep':      # eyes shut, head drooped, slow breathing
                P['blink'] = max(P['blink'], e)
                P['head'][0] += e * (14 + 3 * math.sin(t * 1.6))
                P['lean'] += e * (4 + 2 * math.sin(t * 1.6))
                P['smile'] = lerp(P['smile'], 0.2, e)
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-10 * e, 0, s * 12 * e)
            elif kind == 'yawn':
                sw = math.sin(min(u, 1) * math.pi)
                P['mouth'] = max(P['mouth'], e * sw)
                P['blink'] = max(P['blink'], 0.9 * sw * e)
                P['head'][0] -= 14 * sw * e
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-160 * sw * e, 0, s * 30 * sw * e)
            elif kind == 'roar':
                sw = math.sin(min(u * 1.6, 1) * math.pi * 0.5)
                P['mouth'] = max(P['mouth'], e * (0.85 + 0.15 * math.sin(t * 30)))
                P['brows'] = lerp(P['brows'], p.get('brows', 0.9), e)
                P['smile'] = lerp(P['smile'], -0.2, e)
                P['head'][0] -= 16 * e * sw
                P['lean'] -= 6 * e
                if p.get('arms', True):
                    for sd, s in (('L', 1), ('R', -1)):
                        arms[sd] = (-110 * e, 0, s * 40 * e)
            elif kind == 'chew':        # fast nibbling
                P['mouth'] = max(P['mouth'], e * (0.35 + 0.35 * abs(math.sin(t * 22))))
                P['head'][0] += e * (10 + 6 * math.sin(t * 22))
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-75 * e, 0, s * -10 * e)
                P['brows'] = lerp(P['brows'], 0.5, e)
            elif kind == 'plead':
                P['brows'] = lerp(P['brows'], -0.9, e)
                P['smile'] = lerp(P['smile'], -0.3, e)
                P['head'][2] += 10 * e
                for sd, s in (('L', 1), ('R', -1)):
                    arms[sd] = (-80 * e, 0, s * -25 * e)
            elif kind == 'laugh':
                P['mouth'] = max(P['mouth'], e * (0.5 + 0.4 * abs(math.sin(t * 12))))
                P['smile'] = max(P['smile'], e)
                P['head'][0] -= e * (10 + 5 * math.sin(t * 12))
                P['blink'] = max(P['blink'], 0.7 * e)
                arms['L'] = (-30 * e, 0, 20 * e)
                arms['R'] = (-30 * e, 0, -20 * e)
            elif kind == 'reach':      # one paw forward at chest height (holding something)
                sd = p.get('side', 'R')
                s = 1 if sd == 'L' else -1
                rx = p['rxfn'](t) if 'rxfn' in p else p.get('rx', 85)
                arms[sd] = (-rx * e, 0, s * p.get('rz', -18) * e)
            elif kind == 'sleepy':
                P['blink'] = max(P['blink'], 0.6 * e)
            elif kind == 'eyes':
                P['look'] = (lerp(P['look'][0], p.get('x', 0), e), lerp(P['look'][1], p.get('y', 0), e))
            elif kind == 'z':          # stand on something else (a bridge block, a platform)
                zoff += p['v'] * e if 'v' in p else 0.0
            elif kind == 'zfn':
                zoff += p['fn'](t) * e
        # blinks
        r = (t * 0.29 + self.blink_seed * 0.37) % 1.0
        bk = max(0.0, 1 - abs(r - 0.5) * 22) if (int(t * 0.29 + self.blink_seed * 0.37) % 3 != 1 or True) else 0
        P['blink'] = max(P['blink'], bk)
        yaw += yaw_off
        if target is not None:
            (tx, ty, tz), e = target
            dx, dy = tx - x, ty - y
            want = math.degrees(math.atan2(dx, -dy))
            rel = angdiff(yaw, want)
            hz = max(-55, min(55, rel)) * e
            P['head'][2] += hz
            dz = tz - (self.ground(x, y, t) + c.height * 0.85)
            hx = math.degrees(math.atan2(dz, max(math.hypot(dx, dy), 0.3)))
            P['head'][0] -= max(-30, min(30, hx)) * 0.6 * e
            P['look'] = (lerp(P['look'][0], max(-1, min(1, (rel - hz) / 25)) * -1, e),
                         lerp(P['look'][1], max(-1, min(1, hx / 30)), e))
        P['arms'] = None
        A.pose(c, t, walk=P['walk'], phase=P['phase'], arms=None, look=P['look'], blink=P['blink'],
               mouth=P['mouth'], smile=P['smile'], brows=P['brows'], head=tuple(P['head']), lean=P['lean'],
               jump=P['jump'])
        # arm overrides blend over the walk swing
        if arms:
            for sd, (rx, ry, rz) in arms.items():
                c.set(f'arm.{sd}', rx, ry, rz)
        if sit_e:
            for sd, s in (('L', 1), ('R', -1)):
                c.set(f'leg.{sd}', -82 * sit_e, 0, s * 8 * sit_e)
        if body_rz:
            e0 = c.piv['body'].rotation_euler
            c.piv['body'].rotation_euler = (e0[0], e0[1], e0[2] + math.radians(body_rz))
        z = self.ground(x, y, t) + zoff
        c.place(x, y, z, yaw)
        return x, y, z, yaw


class ZPath:
    """Height over time for a character that jumps between platforms: segments (t0, t1, z0, z1, arc)."""

    def __init__(self, z0):
        self.z0 = z0
        self.segs = []

    def seg(self, t0, t1, z0, z1, h=0.0, ease=False):
        self.segs.append((t0, t1, z0, z1, h, ease))
        self.segs.sort(key=lambda s: s[0])
        return self

    def __call__(self, t):
        z = self.z0
        for (t0, t1, z0, z1, h, ease) in self.segs:
            if t < t0:
                break
            if t < t1:
                u = (t - t0) / max(t1 - t0, 1e-6)
                if ease == 'fall':
                    return lerp(z0, z1, u * u)
                return lerp(z0, z1, ss(u) if ease else u) + 4 * h * u * (1 - u)
            z = z1
        return z

    def air(self, t):
        return any(t0 <= t < t1 for (t0, t1, *_r) in self.segs)


# ---------------------------------------------------------------- props
class Prop:
    """A single block whose motion is a list of segments (t0, t1, fn(u, t) -> (loc, rot_xyz_deg, scale))."""

    def __init__(self, name, block=None, size=1.0, mat='solid', ob=None):
        self.ob = ob if ob is not None else B.single_block(name, block, size, mat)
        self.segs = []
        self.ob.hide_render = True

    def seg(self, t0, t1, fn):
        self.segs.append((t0, t1, fn))
        return self

    def apply(self, t):
        if not self.segs or t < self.segs[0][0]:
            self.ob.hide_render = True
            return
        cur = None
        for (t0, t1, fn) in self.segs:
            if t0 <= t:
                cur = (t0, t1, fn)
        t0, t1, fn = cur
        u = min(1.0, (t - t0) / max(t1 - t0, 1e-6))
        res = fn(u, t)
        if res is None:
            self.ob.hide_render = True
            return
        loc, rot, sc = res
        self.ob.hide_render = False
        self.ob.location = loc
        self.ob.rotation_euler = tuple(math.radians(a) for a in rot)
        self.ob.scale = (sc, sc, sc) if not isinstance(sc, tuple) else sc


def pop(pos):
    def f(u, t):
        s = 1.0 + 0.35 * math.sin(u * math.pi) * (1 - u) * 2 if u < 1 else 1.0
        s = ss(u * 2.5) * s if u < 0.4 else s
        return pos, (0, 0, 0), max(0.001, s)
    return f


def still(pos, rot=(0, 0, 0), sc=1.0):
    return lambda u, t: (pos, rot, sc)


def hide():
    return lambda u, t: None


def arc(p0, p1, h=1.0, spin=0.0):
    def f(u, t):
        e = ss(u)
        x = lerp(p0[0], p1[0], e); y = lerp(p0[1], p1[1], e)
        z = lerp(p0[2], p1[2], e) + 4 * h * e * (1 - e)
        return (x, y, z), (0, 0, spin * e), 1.0 + 0.12 * math.sin(u * math.pi)
    return f


def held(char, side='R', off=(0, -0.35, -0.15), size=0.5):
    def f(u, t):
        hand = char.box[f'hand.{side}']
        m = hand.matrix_world
        p = m @ Vector(off)
        yaw = math.degrees(char.root.rotation_euler[2])
        return tuple(p), (0, 0, yaw), size
    return f


def held_both(char, off=(0, -0.55, 0.95), size=0.55):
    def f(u, t):
        p = char.root.matrix_world @ Vector(off)
        yaw = math.degrees(char.root.rotation_euler[2])
        return tuple(p), (0, 0, yaw), size
    return f


def fall(p0, v0=(0, 0, 0), spin=(0, 0, 0), floor=-99.0, g=9.8, sink_at=None):
    def f(u, t):
        return None
    f.p0 = p0
    def g_(u, t, _t0=[None]):
        return None
    return f


def ballistic(t0, p0, v0, spin=(0, 0, 0), floor=-99.0, g=9.8, sink=0.0):
    """Free fall from p0 with velocity v0 starting at t0; stops at floor and sinks by `sink`."""
    def f(u, t):
        dt = t - t0
        z = p0[2] + v0[2] * dt - 0.5 * g * dt * dt
        x = p0[0] + v0[0] * dt
        y = p0[1] + v0[1] * dt
        rot = tuple(s * dt for s in spin)
        if z < floor:
            # under water: slow drift down
            tf = (v0[2] + math.sqrt(max(v0[2] ** 2 + 2 * g * (p0[2] - floor), 0))) / g
            under = dt - tf
            z = floor - min(sink, under * 1.2)
            x = p0[0] + v0[0] * tf
            y = p0[1] + v0[1] * tf
            rot = tuple(s * (tf + under * 0.2) for s in spin)
        return (x, y, z), rot, 1.0
    return f


# ---------------------------------------------------------------- particles
_PMAT = {}


def _pmat(col, emit=0.0):
    k = (col, emit)
    if k not in _PMAT:
        _PMAT[k] = B.flat_material(f'P{len(_PMAT)}', col, rough=0.4, emit=emit)
    return _PMAT[k]


class Burst:
    KINDS = {
        'sparkle': dict(cols=[(1.0, 0.86, 0.25), (1, 1, 1), (1.0, 0.6, 0.85)], emit=4.0, n=14, speed=2.2, g=-0.5,
                        life=0.9, size=0.07, up=0.6),
        'splash': dict(cols=[(0.85, 0.95, 1.0), (0.45, 0.75, 0.98), (1, 1, 1)], emit=0.0, n=26, speed=3.2, g=9.0,
                       life=1.1, size=0.12, up=2.4),
        'dust': dict(cols=[(0.78, 0.60, 0.44), (0.86, 0.72, 0.56)], emit=0.0, n=10, speed=1.0, g=-0.3, life=0.8,
                     size=0.10, up=0.3),
        'confetti': dict(cols=[(0.95, 0.25, 0.3), (1.0, 0.82, 0.2), (0.3, 0.75, 0.4), (0.25, 0.55, 0.95),
                               (0.7, 0.4, 0.92)], emit=0.6, n=60, speed=3.5, g=2.5, life=2.6, size=0.09, up=3.0),
        'hearts': dict(cols=[(0.98, 0.35, 0.50)], emit=2.0, n=6, speed=0.5, g=-0.8, life=1.6, size=0.12, up=0.4),
        'puff': dict(cols=[(1, 1, 1), (0.93, 0.95, 1.0)], emit=0.0, n=16, speed=1.6, g=-0.2, life=1.0,
                     size=0.22, up=0.5),
        'drips': dict(cols=[(0.55, 0.80, 1.0), (0.85, 0.95, 1.0)], emit=0.0, n=18, speed=2.6, g=8.0, life=0.6,
                      size=0.07, up=0.6),
    }

    def __init__(self, t0, pos, kind, seed=0, n=None, scale=1.0):
        k = self.KINDS[kind]
        self.t0, self.pos, self.k = t0, Vector(pos), k
        r = np.random.default_rng(seed)
        self.parts = []
        for i in range(n or k['n']):
            d = Vector((r.normal(), r.normal(), abs(r.normal()) + k['up'])).normalized() * k['speed'] * r.uniform(0.5, 1.2)
            col = k['cols'][i % len(k['cols'])]
            me = A.box_mesh(f'part', k['size'] * scale, k['size'] * scale, k['size'] * scale)
            ob = bpy.data.objects.new(f'Part{t0:.2f}_{i}', me)
            ob.data.materials.append(_pmat(col, k['emit']))
            bpy.context.scene.collection.objects.link(ob)
            ob.hide_render = True
            spin = Vector((r.normal(), r.normal(), r.normal())) * 6
            self.parts.append((ob, d, spin, r.uniform(0.7, 1.0) * k['life']))

    def apply(self, t):
        dt = t - self.t0
        for ob, d, spin, life in self.parts:
            if dt < 0 or dt > life:
                ob.hide_render = True
                continue
            ob.hide_render = False
            p = self.pos + d * dt + Vector((0, 0, -0.5 * self.k['g'] * dt * dt))
            ob.location = p
            ob.rotation_euler = tuple(spin * dt)
            s = 1.0 - ss((dt / life - 0.6) / 0.4)
            ob.scale = (s, s, s)


# ---------------------------------------------------------------- camera
class Shot:
    def __init__(self, name, t0, t1, keys, lens=35, fstop=5.6, focus=None, shake=0.0):
        """keys: list of (u_seconds_from_t0, (x,y,z) cam, (x,y,z) target[, lens])"""
        self.name, self.t0, self.t1, self.keys = name, t0, t1, keys
        self.lens, self.fstop, self.focus, self.shake = lens, fstop, focus, shake

    def eval(self, t):
        s = t - self.t0
        ks = self.keys
        def get(k, i, dflt):
            return k[i] if len(k) > i else dflt
        if s <= ks[0][0]:
            k = ks[0]
            return Vector(k[1]), Vector(k[2]), get(k, 3, self.lens)
        for a, b in zip(ks, ks[1:]):
            if a[0] <= s <= b[0]:
                u = ss((s - a[0]) / max(b[0] - a[0], 1e-6))
                return (Vector(a[1]).lerp(Vector(b[1]), u), Vector(a[2]).lerp(Vector(b[2]), u),
                        lerp(get(a, 3, self.lens), get(b, 3, self.lens), u))
        k = ks[-1]
        return Vector(k[1]), Vector(k[2]), get(k, 3, self.lens)


class Film:
    def __init__(self, title, T_end):
        self.title, self.T = title, T_end
        self.tracks, self.props, self.bursts, self.shots = [], [], [], []
        self.hooks = []       # fn(t) called each frame (water, world changes)
        self.sfx = []         # (t, name, gain)
        self.narr = []        # (t, text)
        self.cards = []       # (t0, t1, kind, text)
        self.cam = None
        self.music = []       # (t0, t1, mood)

    def setup_camera(self):
        cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam'))
        bpy.context.scene.collection.objects.link(cam)
        bpy.context.scene.camera = cam
        cam.data.sensor_width = 36
        self.cam = cam

    def shot_at(self, t):
        cur = self.shots[0]
        for s in self.shots:
            if s.t0 <= t:
                cur = s
        return cur

    def apply(self, t):
        for tr in self.tracks:
            tr.apply(t, self.T, None)
        bpy.context.view_layer.update()
        for p in self.props:
            p.apply(t)
        for b in self.bursts:
            b.apply(t)
        for h in self.hooks:
            h(t)
        sh = self.shot_at(t)
        pos, tgt, lens = sh.eval(t)
        if sh.shake:
            pos = pos + Vector((math.sin(t * 1.3) * 0.6 + math.sin(t * 2.9) * 0.4,
                                math.sin(t * 1.7 + 1) * 0.5, math.sin(t * 2.1 + 2) * 0.5)) * sh.shake
        self.cam.location = pos
        self.cam.rotation_euler = (tgt - pos).to_track_quat('-Z', 'Y').to_euler()
        self.cam.data.lens = lens
        self.cam.data.dof.use_dof = sh.fstop < 50
        self.cam.data.dof.aperture_fstop = sh.fstop
        self.cam.data.dof.focus_distance = (Vector(sh.focus) - pos).length if sh.focus else (tgt - pos).length

    def meta(self):
        steps = []
        for tr in self.tracks:
            for t in tr.footfalls(self.T):
                steps.append((t, tr.c.name))
        talk = []
        for tr in self.tracks:
            for (t0, t1, kind, p) in tr.acts:
                if kind == 'talk':
                    talk.append((round(t0, 3), round(t1, 3), tr.c.name, p.get('seed', 0)))
                elif kind in ('cheer', 'shock', 'idea', 'hug', 'wobble'):
                    talk.append((round(t0, 3), round(min(t1, t0 + 0.6), 3), tr.c.name, 'x_' + kind))
        return dict(title=self.title, seconds=self.T, fps=FPS, frames=int(round(self.T * FPS)), talk=sorted(talk),
                    sfx=sorted(self.sfx), narr=sorted(self.narr), cards=self.cards, music=self.music,
                    steps=sorted(steps), ambient=getattr(self, 'ambient', 'meadow'), river=getattr(self, 'river', True),
                    shots=[dict(name=s.name, t0=s.t0, t1=s.t1) for s in self.shots])


def main(build_fn):
    """CLI: meta <out.json> | frames <f1,f2,..> <outdir> [--res WxH] [--samples N] | still <f> <out.png>"""
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    res, samples = (1920, 1080), 24
    if '--res' in argv:
        i = argv.index('--res'); w, h = argv[i + 1].split('x'); res = (int(w), int(h)); del argv[i:i + 2]
    if '--samples' in argv:
        i = argv.index('--samples'); samples = int(argv[i + 1]); del argv[i:i + 2]
    B.reset()
    film = build_fn()
    cmd = argv[0]
    if cmd == 'meta':
        json.dump(film.meta(), open(argv[1], 'w'), ensure_ascii=False, indent=1)
        print('frames', film.meta()['frames'])
        return
    B.render_setup(res, samples)
    sc = bpy.context.scene
    if cmd == 'frames':
        frames = [int(x) for x in argv[1].split(',') if x]
        out = argv[2]
        os.makedirs(out, exist_ok=True)
        for f in frames:
            t = f / FPS
            film.apply(t)
            sc.render.filepath = os.path.join(out, f'f{f:05d}.png')
            bpy.ops.render.render(write_still=True)
            print('frame', f, flush=True)
    elif cmd == 'still':
        f = int(argv[1])
        film.apply(f / FPS)
        sc.render.filepath = argv[2]
        bpy.ops.render.render(write_still=True)
