"""Option C: "አንበሳውና አይጧ / The Lion and the Mouse" (2 minutes).

Aesop's fable (public domain), told by Grandma Ayat to Chombe and Bubu in her yard. A mighty lion sleeps
under an acacia; a little mouse playing climbs onto him; he wakes, roars and catches her; she begs to go,
promising to help him one day; he laughs and lets her go. Days later the lion is caught in a hunter's net.
The mouse hears him, runs to him and chews the ropes until he is free. Lesson: nobody is too small to help,
and kindness comes back.

  python3 film_c.py -- meta out.json
  python3 film_c.py -- frames 1,240 outdir --res 960x540 --samples 12
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa
import numpy as np  # noqa
from mathutils import Vector  # noqa

import avatar as A  # noqa
import blocks as B  # noqa
import engine as E  # noqa
import scene_c as S  # noqa
import world as W  # noqa
from engine import Shot, Track, Prop, Burst, ss, lerp  # noqa

T_END = 120.0
LS = 1.3                                   # lion scale
NET_C = (S.TRAP_SPOT[0], S.TRAP_SPOT[1], 1.0)
NET_R, NET_H = 1.85, 3.4
DROP_T = 58.4
CHEW = [(78.6, 80.6, -50), (81.3, 83.3, -130), (83.9, 85.9, 172), (87.8, 89.6, 8)]   # (t0, t1, angle deg)
Q_MID = [-45, -135, 135, 45]               # mid-angle of each net quarter (deg, 0 = +x, -90 = -y)
GRAB_T, HOLD_T, RELEASE_T, DOWN_T = 35.0, 35.8, 46.6, 47.4
RIDE_T0, RIDE_T1 = 99.0, 99.6


def rope_mat():
    return B.flat_material('RopeMat', (0.58, 0.40, 0.20), rough=0.8)


def seg_box(verts, faces, p0, p1, th):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    if L < 1e-6:
        return
    d /= L
    a = np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(d, a); u /= np.linalg.norm(u)
    v = np.cross(d, u)
    h = th / 2
    b = len(verts)
    for p in (p0, p1):
        for (su, sv) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            verts.append(tuple(p + su * h * u + sv * h * v))
    faces += [(b, b + 1, b + 2, b + 3), (b + 7, b + 6, b + 5, b + 4)]
    for k in range(4):
        k2 = (k + 1) % 4
        faces.append((b + k, b + 4 + k, b + 4 + k2, b + k2))


def dome_pt(a_deg, f):
    """Point on the net dome at angle a (deg) and height fraction f (0 ground .. 1 top)."""
    a = math.radians(a_deg)
    r = NET_R * math.sqrt(max(0.0, 1 - f * f))
    return (r * math.cos(a), r * math.sin(a), NET_H * f)


def net_quarter(k):
    a0 = Q_MID[k] - 45
    verts, faces = [], []
    th = 0.055
    for i in range(4):                          # longitude ropes
        a = a0 + 11.25 + 22.5 * i
        fs = np.linspace(0, 0.97, 9)
        for f0, f1 in zip(fs, fs[1:]):
            seg_box(verts, faces, dome_pt(a, f0), dome_pt(a, f1), th)
    for f in (0.04, 0.2, 0.38, 0.56, 0.72, 0.86):   # latitude rings
        as_ = np.linspace(a0, a0 + 90, 7)
        for b0, b1 in zip(as_, as_[1:]):
            seg_box(verts, faces, dome_pt(b0, f), dome_pt(b1, f), th)
    if k == 3:                                   # the knot at the top
        seg_box(verts, faces, (0, 0, NET_H * 0.95), (0, 0, NET_H * 1.04), 0.22)
    me = bpy.data.meshes.new(f'Net{k}')
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(f'Net{k}', me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(rope_mat())
    return ob


def z_letter(name):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = 'Z'
    cu.extrude = 0.05
    cu.bevel_depth = 0.015
    cu.align_x = 'CENTER'
    cu.size = 1.0
    ob = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(B.flat_material('ZMat', (0.55, 0.75, 1.0), rough=0.3, emit=1.5))
    return ob


def build():
    film = E.Film('አንበሳውና አይጧ', T_END)
    film.river = False
    w = S.build()
    w.build_mesh()
    S.decorate(w)
    W.block_clouds(10, (-90, 90, 40, 140), 30, seed=4)
    B.sky_world(sun_elev=30, sun_rot=120)
    film.setup_camera()
    # Grandma's stool
    stool = B.single_block('Stool', B.LOG, size=0.8)
    stool.location = (S.HOME[0], S.HOME[1] + 0.15, 1.4)

    lion, mouse = A.build_lion(LS), A.build_mouse(0.42)
    ch, bu, gm = A.build_chombe(), A.build_bubu(), A.build_grandma()
    zm = E.ZPath(0.0)

    def ground(x, y, t):
        return w.top(x, y)

    tl = Track(lion, ground, 3)
    tm = Track(mouse, lambda x, y, t: w.top(x, y) + zm(t), 4)
    tm.air = zm.air
    tc = Track(ch, lambda x, y, t: 1.0, 1)
    tb = Track(bu, lambda x, y, t: 1.0, 2)
    tg = Track(gm, lambda x, y, t: 1.0, 5)
    film.tracks += [tl, tm, tc, tb, tg]
    hx, hy = S.HOME

    # ---------------------------------------------------------------- Grandma's yard, the start
    tg.at(0, hx, hy, 0).act(0, 113.4, 'sit', drop=-0.38, fade=0.01)
    tg.act(0, 120, 'smile', v=0.8)
    tc.at(0, hx - 4.5, hy - 8.5).at(3.2, hx - 1.2, hy - 3.4, 180)
    tb.at(0, hx + 4.0, hy - 9.0).at(3.5, hx + 1.2, hy - 3.4, 180)
    tc.act(3.4, 113.4, 'sit', fade=0.3)
    tb.act(3.7, 113.4, 'sit', fade=0.3)
    tc.act(7.2, 8.6, 'cheer', h=0.25, rate=2.4)
    tb.act(7.3, 8.6, 'cheer', h=0.25, rate=2.2)
    tc.act(7.4, 9.0, 'talk', seed=1)
    tg.act(9.6, 13.8, 'talk', seed=5)
    tg.act(9.6, 13.8, 'nod', fade=0.4)
    for tr in (tc, tb):
        tr.act(9.0, 15.0, 'look', target=(hx, hy, 2.9))
    # back home at the end
    tc.act(106.4, 108.2, 'cheer', h=0.25, rate=2.4)
    tb.act(106.5, 108.2, 'cheer', h=0.25, rate=2.2)
    tb.act(106.6, 107.8, 'talk', seed=2)
    tg.act(108.6, 113.4, 'talk', seed=6)
    tc.act(108.4, 113.2, 'look', target=(hx, hy, 2.9))
    tb.act(108.4, 113.2, 'look', target=(hx, hy, 2.9))
    tc.act(111.0, 112.6, 'nod')
    tb.act(111.4, 113.0, 'idea')
    # everyone stands and waves goodbye
    tc.at(113.6, hx - 1.2, hy - 3.4, 180).at(114.8, hx - 2.0, hy - 1.4, 0)
    tb.at(113.8, hx + 1.2, hy - 3.4, 180).at(115.0, hx + 2.0, hy - 1.4, 0)
    tg.at(113.4, hx, hy, 0).at(114.6, hx, hy - 0.4, 0)
    tc.act(115.4, 120, 'wave', side='R')
    tb.act(115.6, 120, 'wave', side='L')
    tg.act(115.8, 120, 'wave', side='R')
    tc.act(115.2, 120, 'smile', v=1.0)
    tb.act(115.2, 120, 'smile', v=1.0)

    # ---------------------------------------------------------------- the lion falls asleep
    lx, ly = S.LION_SEAT
    tl.at(0, 10.0, 2.0).at(15.4, 10.0, 2.0).at(19.4, lx + 0.6, ly - 1.2).at(20.0, lx, ly, 0)
    tl.act(20.2, 22.4, 'yawn', fade=0.25)
    tl.act(22.0, 33.4, 'sit', drop=0.45 * LS, fade=0.5)
    tl.act(23.0, 33.2, 'asleep', fade=0.5)
    film.sfx += [(20.4, 'yawn', 0.7)] + [(round(23.6 + 2.4 * k, 2), 'snore', 0.45) for k in range(4)]
    zs = []
    for k in range(3):
        zp = Prop(f'Z{k}', ob=z_letter(f'Z{k}'))

        def zf(u, t, k=k):
            if not (23.4 <= t < 33.0):
                return None
            ph = ((t - 23.4) / 2.4 + k / 3.0) % 1.0
            return ((lx + 0.5 + 0.5 * ph, ly - 0.4, 3.0 + 1.3 * ph), (90, 0, 10 * math.sin(t * 3 + k)),
                    0.22 + 0.25 * ph if ph < 0.85 else (0.22 + 0.25 * ph) * (1 - (ph - 0.85) / 0.15))
        zp.seg(0, T_END, zf)
        film.props.append(zp)
        zs.append(zp)

    # ---------------------------------------------------------------- the mouse plays and climbs on him
    LAP = (lx - 0.36, ly - 0.55)
    LAP_Z = 0.36
    tm.at(0, 9.0, 4.0, 315).at(26.0, 9.0, 4.0).at(27.0, 5.4, 6.0).at(27.6, 4.2, 5.2).at(28.2, 3.2, 6.6)
    tm.act(28.2, 29.6, 'hop', h=0.18, rate=3.0)
    tm.act(28.2, 29.6, 'smile', v=1.0)
    film.sfx += [(28.3, 'squeak', 0.5), (29.0, 'squeak2', 0.4)]
    tm.at(29.6, 3.2, 6.6).at(30.5, LAP[0], ly - 1.35)
    zm.seg(30.6, 31.1, 0.0, LAP_Z, h=0.45)
    tm.at(30.6, LAP[0], ly - 1.35).at(31.1, LAP[0], LAP[1], 180)
    tm.act(30.6, 31.1, 'jump', h=0.0, fade=0.05)
    film.sfx += [(30.6, 'jump', 0.3), (31.1, 'land', 0.25)]
    tm.act(31.3, 32.8, 'hop', h=0.12, rate=3.2)
    tm.act(31.3, 33.2, 'look', target=(lx, ly, 3.0))

    # ---------------------------------------------------------------- he wakes, roars, catches her
    tl.act(33.3, 35.2, 'roar', fade=0.15, arms=False)
    tl.act(33.3, 47.6, 'sit', drop=0.45 * LS, fade=0.05)
    tl.act(33.2, 34.0, 'shock', fade=0.1)
    film.sfx += [(33.4, 'roar', 0.9)]
    film.bursts.append(Burst(33.6, (lx, ly - 0.4, 0.9), 'dust', seed=3, n=12, scale=1.6))
    tm.act(33.5, 35.0, 'shock', fade=0.1)
    film.sfx += [(33.6, 'squeak', 0.6)]

    def paw_rx(t):
        if t < GRAB_T + 0.6:
            return 40 * ss((t - GRAB_T) / 0.6)
        if t < 37.2:
            return lerp(40, 72, ss((t - GRAB_T - 0.6) / 1.6))
        if t < RELEASE_T:
            return 72 + 3 * math.sin(t * 2)
        if t < DOWN_T:
            return lerp(72, 22, ss((t - RELEASE_T) / (DOWN_T - RELEASE_T)))
        return 22
    tl.act(GRAB_T, 48.0, 'reach', side='R', rxfn=paw_rx, rz=55, fade=0.4)
    tl.act(36.2, 46.0, 'look', target=(lx - 1.7, ly - 1.2, 2.2))
    tl.act(36.2, 40.2, 'brows', v=0.8)
    zm.seg(DOWN_T, DOWN_T + 0.01, LAP_Z, 0.0)
    tm.at(DOWN_T, LAP[0], LAP[1], 180).at(DOWN_T + 0.1, lx - 0.85, ly - 1.35, 180)
    tm.act(40.0, 43.8, 'plead', fade=0.3)
    tm.act(40.2, 43.6, 'talk', seed=3)
    tl.act(43.8, 44.6, 'think', side='L')
    tl.act(44.4, 46.6, 'laugh', fade=0.3)
    film.sfx += [(44.6, 'laugh', 0.6)]
    tl.act(46.6, 50.0, 'smile', v=0.9)
    tm.act(47.8, 49.4, 'talk', seed=4)
    tm.act(47.8, 49.6, 'wave', side='L')
    tm.at(49.6, lx - 0.85, ly - 1.35).at(51.6, 7.0, 2.0)
    tl.act(48.0, 50.0, 'wave', side='L')

    # the hook that keeps the mouse on the lion's paw, then on his head
    hand = lion.box['hand.R']
    head = lion.piv['head']

    def mouse_hook(t):
        if GRAB_T + 0.5 <= t < DOWN_T:
            p = hand.matrix_world.translation + Vector((0, 0, 0.09 * LS))
            r = mouse.root.location.copy()
            if t < HOLD_T:
                e = ss((t - GRAB_T - 0.5) / (HOLD_T - GRAB_T - 0.5))
                p = r.lerp(p, e)
            elif t > RELEASE_T + 0.4:
                e = ss((t - RELEASE_T - 0.4) / (DOWN_T - RELEASE_T - 0.4))
                q = Vector((lx - 0.85, ly - 1.35, 1.0))
                p = p.lerp(q, e)
            mouse.root.location = p
        elif RIDE_T0 <= t:
            p = head.matrix_world @ Vector((0.0, 0.06, 1.06))
            if t < RIDE_T1:
                e = ss((t - RIDE_T0) / (RIDE_T1 - RIDE_T0))
                r = mouse.root.location.copy()
                p = r.lerp(p, e) + Vector((0, 0, 0.6 * math.sin(e * math.pi)))
            mouse.root.location = p
            mouse.root.rotation_euler = (0, 0, lion.root.rotation_euler[2])
    film.hooks.append(mouse_hook)

    # ---------------------------------------------------------------- days later: the net
    nx, ny, _ = NET_C
    tl.at(50.0, lx, ly, 0).at(54.0, 5.0, 16.0).at(57.6, nx - 0.4, ny - 0.6).at(58.2, nx, ny, 0)
    tl.act(57.8, 58.6, 'look', target=(nx, ny, 7.0))
    tl.act(58.6, 59.6, 'shock', fade=0.1)
    tl.act(59.6, 63.2, 'wobble', fade=0.3)
    tl.act(60.2, 61.4, 'shake', fade=0.2)
    tl.act(63.4, 65.2, 'roar', fade=0.2, brows=-0.9)
    tl.act(65.2, 89.6, 'sad', fade=0.5)
    film.sfx += [(DROP_T, 'rustle', 0.7), (DROP_T + 0.5, 'thunk', 0.6), (59.8, 'rustle', 0.5), (61.0, 'rustle', 0.5),
                 (62.2, 'rustle', 0.4), (63.5, 'roar_sad', 0.85)]
    film.bursts.append(Burst(DROP_T + 0.5, (nx, ny, 1.1), 'dust', seed=8, n=16, scale=2.2))

    snap = [c[1] for c in CHEW]
    for k in range(4):
        ob = net_quarter(k)
        qp = Prop(f'net{k}', ob=ob)

        def qf(u, t, k=k):
            jig = 0.0
            if 59.6 <= t < 63.2:
                jig = 3.5 * math.sin(t * 13 + k)
            elif 63.2 <= t < snap[k]:
                jig = 0.8 * math.sin(t * 3 + k)
            if t < DROP_T:
                return (nx + 0.6, ny + 1.2, 6.2), (0, 0, 20), (0.22, 0.22, 0.12)
            if t < DROP_T + 0.5:
                e = ((t - DROP_T) / 0.5) ** 2
                s = lerp(0.22, 1.0, ss((t - DROP_T) / 0.5))
                return (lerp(nx + 0.6, nx, e), lerp(ny + 1.2, ny, e), lerp(6.2, 1.0, e)), (0, 0, 20 * (1 - e)), (s, s, lerp(0.12, 1.0, ss((t - DROP_T) / 0.5)))
            if t < snap[k]:
                b = 1.0 - 0.06 * math.exp(-(t - DROP_T - 0.5) * 6) * math.sin((t - DROP_T - 0.5) * 30)
                return (nx, ny, 1.0), (jig * 0.4, jig * 0.4, jig), (1.0, 1.0, b)
            e = min(1.0, (t - snap[k]) / 1.1)
            a = math.radians(Q_MID[k])
            d = 1.5 * ss(e)
            z = 1.0 + 1.2 * 4 * e * (1 - e)
            tilt = 78 * ss(e)
            # tip outward: rotate about the axis perpendicular to the outward direction
            return (nx + d * math.cos(a), ny + d * math.sin(a), z), \
                (-tilt * math.sin(a), tilt * math.cos(a), 0), (1.0, 1.0, 1.0)
        qp.seg(0, T_END, qf)
        film.props.append(qp)
        film.sfx += [(round(snap[k], 2), 'snap', 0.7)]
        film.bursts.append(Burst(snap[k], (nx + 1.9 * math.cos(math.radians(CHEW[k][2])),
                                          ny + 1.9 * math.sin(math.radians(CHEW[k][2])), 1.3), 'sparkle', seed=40 + k, n=12))

    # ---------------------------------------------------------------- the mouse hears, runs, chews
    MS = (-5.0, 19.0)
    tm.at(51.6, 7.0, 2.0).at(52.0, MS[0], MS[1], 0).at(66.0, MS[0], MS[1], 0)
    tm.act(52.0, 66.0, 'smile', v=0.6)
    tm.act(66.2, 67.4, 'shock', fade=0.1)
    tm.act(66.4, 68.6, 'look', target=(nx, ny, 2.0))
    film.sfx += [(66.3, 'squeak', 0.5)]
    pts = [(MS[0], MS[1]), (0.0, 22.0), (5.0, 24.6), (9.6, 26.6), (nx - 0.8, ny - 2.2)]
    ts = [68.6, 70.0, 71.4, 72.7, 73.8]
    for p, t in zip(pts, ts):
        tm.at(t, p[0], p[1])
    tm.at(74.0, nx - 0.6, ny - 2.0, 160)
    tm.act(74.2, 76.6, 'talk', seed=7)
    tm.act(74.2, 76.6, 'point', side='R', spread=-10)
    tl.act(73.8, 78.0, 'look', target=(nx - 0.6, ny - 2.0, 1.4))
    tl.act(74.0, 76.0, 'brows', v=-0.5)
    tl.act(76.4, 78.4, 'smile', v=0.6)

    def ring(a_deg, r=2.05):
        a = math.radians(a_deg)
        return nx + r * math.cos(a), ny + r * math.sin(a)

    def face_in(a_deg):
        # facing the net centre: direction (-cos a, -sin a); characters face -Y at yaw 0
        a = math.radians(a_deg)
        return math.degrees(math.atan2(-math.cos(a), math.sin(a)))
    prev = 76.6
    route = {1: [-90], 2: [], 3: [-150, -90, -30]}
    for k, (c0, c1, ang) in enumerate(CHEW):
        for i, a in enumerate(route.get(k, [])):
            px, py = ring(a)
            tm.at(lerp(prev, c0 - 0.15, (i + 1) / (len(route[k]) + 1)), px, py)
        px, py = ring(ang)
        tm.at(c0 - 0.15, px, py, face_in(ang)).at(c1, px, py, face_in(ang))
        tm.act(c0, c1, 'chew', fade=0.15)
        film.sfx += [(round(c0 + 0.05 + 0.35 * j, 2), 'nibble', 0.45) for j in range(int((c1 - c0) / 0.35))]
        prev = c1
    tl.act(80.6, 81.2, 'smile', v=0.8)

    # ---------------------------------------------------------------- free! thanks and friendship
    FREE = 89.7
    fx_, fy_ = ring(-90, 1.6)
    tm.at(FREE + 0.6, fx_, fy_, 180)
    tl.act(FREE, 92.0, 'cheer', h=0.5, rate=2.0)
    film.sfx += [(FREE + 0.1, 'roar_happy', 0.7), (FREE + 0.3, 'popper', 0.5)]
    film.bursts.append(Burst(FREE + 0.3, (nx, ny, 3.6), 'confetti', seed=50, n=60, scale=1.6))
    tm.act(FREE + 0.6, 92.4, 'cheer', h=0.2, rate=3.0)
    tl.act(92.2, 99.4, 'sit', drop=0.45 * LS, fade=0.5)
    LAP2 = (nx, ny - 0.62)
    tm.at(93.0, fx_, fy_, 180)
    zm.seg(93.0, 93.5, 0.0, LAP_Z, h=0.5)
    tm.at(93.5, LAP2[0], LAP2[1], 180)
    tm.act(93.0, 93.5, 'jump', h=0.0, fade=0.05)
    film.sfx += [(93.0, 'jump', 0.3)]
    tl.act(93.6, 96.6, 'hug', fade=0.4)
    tm.act(93.6, 96.6, 'hug', fade=0.4)
    film.bursts.append(Burst(94.2, (nx + 0.9, ny - 0.8, 3.3), 'hearts', seed=60, n=8, scale=1.4))
    film.sfx += [(94.0, 'aww', 0.6)]
    tl.act(96.8, 99.0, 'talk', seed=8)
    tl.act(96.6, 99.4, 'smile', v=1.0)
    tm.act(96.6, 99.4, 'smile', v=1.0)
    tm.act(96.8, 98.8, 'look', target=(nx, ny, 3.2))
    # the walk home, the mouse riding on his head
    tl.at(99.6, nx, ny, 0).at(106.0, 4.0, 17.0)
    tl.act(99.8, 106.0, 'smile', v=1.0)
    tm.act(100.6, 104.6, 'wave', side='R')
    film.sfx += [(99.2, 'jump', 0.3), (99.6, 'land', 0.25)]

    # ---------------------------------------------------------------- camera
    film.shots = [
        Shot('open', 0.0, 7.0, [(0, (4, -46, 20), (-22, -20, 2), 26), (7.0, (-12.5, -31.5, 7.0), (-22, -21.5, 1.6), 30)],
             fstop=99),
        Shot('home', 7.0, 15.4, [(0, (-16.6, -25.4, 3.3), (-22, -21.4, 1.8), 28), (8.4, (-17.0, -25.2, 3.2), (-22, -21.3, 1.9), 30)],
             fstop=5.6, focus=(-22, -21.8, 1.9)),
        Shot('savanna', 15.4, 19.8, [(0, (-4.0, 11.0, 3.6), (8.4, 3.0, 2.4), 26), (4.4, (-4.4, 9.0, 3.4), (1.2, 8.4, 2.4), 28)], fstop=99),
        Shot('yawn', 19.8, 23.8, [(0, (1.4, 3.6, 3.0), (0.0, 10, 2.8), 30), (4.0, (1.3, 4.2, 2.9), (0.0, 10, 2.5), 32)],
             fstop=5.0, focus=(0, 9.6, 2.6)),
        Shot('sleep', 23.8, 26.4, [(0, (4.8, 4.0, 3.6), (0.3, 10, 2.5), 28), (2.6, (4.5, 4.4, 3.5), (0.3, 10, 2.5), 29)],
             fstop=99),
        Shot('mouse', 26.4, 30.4, [(0, (6.4, 1.6, 1.4), (6.0, 5.6, 1.1), 30), (2.0, (5.4, 3.0, 1.5), (3.6, 6.2, 1.1), 30),
                                   (4.0, (3.0, 4.4, 1.8), (1.0, 8.8, 1.5), 30)], fstop=4.0, focus=(3.2, 6.6, 1.2)),
        Shot('lap', 30.4, 33.3, [(0, (2.6, 4.8, 2.7), (-0.2, 9.6, 2.2), 28), (2.9, (2.4, 5.1, 2.7), (-0.2, 9.6, 2.2), 30)],
             fstop=4.5, focus=(-0.36, 9.45, 1.5)),
        Shot('roar', 33.3, 35.6, [(0, (0.0, 4.6, 2.6), (0.0, 10, 2.9), 28), (2.3, (0.0, 5.4, 2.7), (0.0, 10, 3.0), 30)],
             fstop=99, shake=0.06),
        Shot('held', 35.6, 44.0, [(0, (-3.2, 6.2, 2.9), (-0.4, 9.5, 2.5), 28), (8.4, (-3.0, 6.5, 2.9), (-0.4, 9.5, 2.5), 31)],
             fstop=4.5, focus=(-0.5, 9.2, 2.5)),
        Shot('laugh', 44.0, 49.8, [(0, (-0.4, 4.4, 2.8), (-0.2, 10, 2.4), 28), (5.8, (-0.6, 4.0, 2.6), (-0.2, 9.6, 1.8), 28)],
             fstop=99),
        Shot('later', 49.8, 54.2, [(0, (-18, -10, 14), (8, 22, 3), 22), (4.4, (-14, -4, 12), (8, 22, 3), 22)], fstop=99),
        Shot('walk2', 54.2, 58.2, [(0, (14.0, 22.0, 3.4), (5.6, 17.6, 2.3), 28), (4.0, (18.4, 25.2, 3.8), (12.8, 29.8, 2.6), 28)],
             fstop=99),
        Shot('trap', 58.2, 61.8, [(0, (19.0, 25.0, 5.0), (13.5, 31.0, 3.4), 26), (3.6, (18.6, 25.6, 4.6), (13.5, 31.0, 2.9), 27)],
             fstop=99),
        Shot('struggle', 61.8, 66.0, [(0, (13.4, 24.8, 3.0), (13.5, 30.6, 2.8), 30), (4.2, (13.4, 25.4, 3.0), (13.5, 30.6, 2.8), 32)],
             fstop=99),
        Shot('hear', 66.0, 68.8, [(0, (-3.6, 16.6, 1.5), (-5.0, 19.0, 1.0), 34), (2.8, (-3.5, 16.8, 1.5), (-5.0, 19.0, 1.0), 36)],
             fstop=4.0, focus=(-5.0, 19.0, 1.4)),
        Shot('run', 68.8, 73.9, [(0, (-2.6, 16.4, 1.8), (-4.0, 20.0, 1.0), 28), (1.4, (1.8, 18.6, 1.8), (0.4, 22.2, 1.0), 28),
                                 (2.8, (6.6, 21.4, 1.9), (5.0, 24.8, 1.0), 28), (4.0, (10.8, 23.4, 2.0), (9.6, 26.8, 1.0), 28),
                                 (5.1, (14.6, 24.4, 2.3), (12.8, 28.6, 1.2), 28)], fstop=99),
        Shot('meet', 73.9, 78.4, [(0, (10.4, 25.2, 2.7), (13.2, 29.6, 2.2), 28), (4.5, (10.6, 25.4, 2.7), (13.2, 29.6, 2.2), 29)],
             fstop=5.0, focus=(12.9, 28.6, 1.4)),
        Shot('chew', 78.4, 83.9, [(0, (18.4, 25.6, 3.4), (13.5, 30.2, 1.6), 26), (5.5, (18.0, 25.8, 3.3), (13.0, 30.2, 1.6), 26)],
             fstop=99),
        Shot('chew2', 83.9, 89.6, [(0, (8.4, 25.6, 3.4), (13.4, 30.4, 1.6), 26), (5.7, (9.6, 24.2, 3.4), (13.8, 30.2, 1.6), 26)],
             fstop=99),
        Shot('free', 89.6, 92.6, [(0, (13.5, 24.0, 3.6), (13.5, 30.6, 2.8), 28), (3.0, (13.5, 24.6, 3.5), (13.5, 30.6, 2.8), 30)],
             fstop=99),
        Shot('hug', 92.6, 99.4, [(0, (14.6, 25.0, 2.9), (13.4, 30.0, 2.4), 28), (6.8, (14.4, 25.4, 2.9), (13.4, 30.0, 2.4), 31)],
             fstop=4.5, focus=(13.5, 29.9, 2.0)),
        Shot('ride', 99.4, 104.25, [(0, (7.4, 22.0, 3.8), (12.8, 29.0, 2.8), 28), (6.8, (0.6, 12.6, 3.6), (4.4, 17.4, 2.9), 28)],
             fstop=99),
        # the ride used to end inside the big tree's trunk (a dark frame); cut home a little earlier instead
        Shot('home2a', 104.25, 106.2, [(0, (-25.3, -17.8, 3.95), (-21.6, -23.6, 1.3), 29), (1.95, (-24.8, -18.4, 3.8), (-21.6, -23.6, 1.3), 30)],
             fstop=5.6, focus=(-22, -21.8, 1.9)),
        Shot('home2', 106.2, 110.2, [(0, (-24.8, -18.4, 3.8), (-21.6, -23.6, 1.3), 30), (4.0, (-24.7, -18.6, 3.7), (-21.6, -23.6, 1.3), 31)],
             fstop=5.6, focus=(-22, -21.8, 1.9)),
        Shot('gma', 110.2, 113.8, [(0, (-22.0, -23.0, 2.3), (-22.0, -20.0, 2.5), 30), (3.6, (-22.0, -22.8, 2.3), (-22.0, -20.0, 2.5), 32)],
             fstop=4.5, focus=(-22.0, -20.3, 2.6)),
        Shot('bye', 113.8, 120.1, [(0, (-22.0, -28.4, 3.0), (-22.0, -21.4, 2.0), 30), (6.3, (-22.0, -27.6, 2.9), (-22.0, -21.4, 2.1), 30)],
             fstop=99),
    ]

    # ---------------------------------------------------------------- sound and words
    film.music = [(0, 7.0, 'open'), (7.0, 15.4, 'tender'), (15.4, 23.8, 'walk'), (23.8, 26.4, 'tender'),
                  (26.4, 33.3, 'play'), (33.3, 40.0, 'comic'), (40.0, 49.8, 'tender'), (49.8, 58.2, 'walk'),
                  (58.2, 66.0, 'tense'), (66.0, 73.9, 'busy'), (73.9, 78.4, 'tender'), (78.4, 89.6, 'build'),
                  (89.6, 106.2, 'happy'), (106.2, 113.8, 'tender'), (113.8, 120.0, 'happy')]
    film.narr = [
        (1.0, 'ጮምቤና ቡቡ ወደ አያት ቤት ሮጡ።'),
        (7.0, '"አያት፣ ተረት ንገሪን!"'),
        (9.8, '"እሺ ልጆቼ። የአንበሳውንና የአይጧን ታሪክ ልንገራችሁ።"'),
        (15.6, 'ድሮ ድሮ፣ በሰፊው ሜዳ ኃያል አንበሳ ነበር።'),
        (20.6, 'አንድ ቀን፣ በትልቁ ዛፍ ሥር ተኛ።'),
        (26.6, 'ትንሿ አይጥ እየተጫወተች መጣች...'),
        (30.0, 'ሳታውቅ በአንበሳው ላይ ወጣች!'),
        (35.8, 'አንበሳው ነቃ፤ "ማነሽ?" ብሎ ያዛት።'),
        (40.2, '"እባክህ ልቀቀኝ! አንድ ቀን እረዳሃለሁ።"'),
        (44.6, 'አንበሳው ሳቀ። "እሺ፣ ሂጂ!"'),
        (47.9, '"አመሰግናለሁ!"'),
        (50.6, 'ከጥቂት ቀናት በኋላ...'),
        (54.6, 'አንበሳው በሜዳው ሲዘዋወር...'),
        (58.8, 'ወይኔ! የአዳኞች መረብ!'),
        (61.3, 'መውጣት አልቻለም።'),
        (64.0, '"እርዱኝ!"'),
        (66.4, 'አይጧ ጩኸቱን ሰማች።'),
        (69.0, 'ፈጥና ሮጠች!'),
        (74.3, '"አትፍራ፣ እረዳሃለሁ!"'),
        (77.0, 'በትናንሽ ጥርሶቿ ገመዱን ቆረጠች።'),
        (snap[0] + 0.25, 'አንድ!'), (snap[1] + 0.25, 'ሁለት!'), (snap[2] + 0.25, 'ሦስት!'), (snap[3] + 0.25, 'አራት!'),
        (91.5, 'አንበሳው ነፃ ወጣ!'),
        (96.8, '"አመሰግናለሁ ትንሿ ጓደኛዬ!"'),
        (100.4, 'ከዚያ ቀን ጀምሮ፣ ምርጥ ጓደኛሞች ሆኑ።'),
        (106.6, '"ጎበዝ አይጥ!"'),
        (108.6, 'አያት፡ "ማንም ለመርዳት ትንሽ አይደለም። ደግነት ይመለሳል።"'),
        (114.6, 'ደግ ሁኑ ልጆች! ደህና ሁኑ!'),
    ]
    film.cards = [(1.2, 6.2, 'title', 'አንበሳውና አይጧ'), (50.8, 54.0, 'badge2', 'ከጥቂት ቀናት በኋላ...'),
                  (117.2, 120.0, 'end', 'ጮምቤ ልጆች')]
    return film


if __name__ == '__main__':
    E.main(build)
