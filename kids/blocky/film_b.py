"""Option B: "ቀስተ ደመና ግንብ / The Rainbow Tower" (2 minutes).

Chombe and Bubu climb a floating obstacle course above the clouds, one colour per floor, to reach a
golden star at the top. Floor 1 red stepping pads (counting jumps), floor 2 an orange moving platform
(wait your turn), floor 3 yellow pads that vanish: Bubu rushes, drops onto a soft cloud and bounces back,
then Chombe spots the pattern. Floor 4 a green trampoline, floor 5 a blue spinning bar, then purple steps
to the star. Lesson: look first, then jump.

  python3 film_b.py -- meta out.json
  python3 film_b.py -- frames 1,240 outdir --res 960x540 --samples 12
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
import scene_b as S  # noqa
import world as W  # noqa
from engine import Shot, Track, Prop, Burst, ss, lerp  # noqa

T_END = 120.0
XC, XB = -0.8, 0.8                     # Chombe's and Bubu's lanes
PLAT_ON, PLAT_OFF = 32.1, 36.3         # boarding and leaving the moving platform
RIDE_Y = 24.6
WAVE_T0, WAVE_T1 = 40.0, 64.0          # yellow pads blink and vanish in a wave, 3 s period


def voxel_prop(name, vox, origin, size=1.0, mat='solid'):
    ob = B.mesh_voxels(name, np.asarray(vox, np.int16), origin=origin, size=size)
    ob.data.materials.append(B.atlas_material(mat))
    return ob


def flag_mesh(name, block):
    v = np.zeros((4, 1, 8), np.int16)
    v[0, 0, :] = B.WHITE
    v[1:4, 0, 5:8] = block
    return voxel_prop(name, v, (-0.125, -0.125, 0.0), size=0.25, mat='glossy')


def star_mesh(name):
    verts, faces = [], []
    n = 5
    pts = []
    for i in range(2 * n):
        r = 0.95 if i % 2 == 0 else 0.42
        a = math.pi / 2 + i * math.pi / n
        pts.append((r * math.cos(a), r * math.sin(a)))
    for side, y in ((0, -0.16), (1, 0.16)):
        verts.append((0.0, y * 1.6, 0.0))
        for (px, pz) in pts:
            verts.append((px, y, pz))
    m = 2 * n
    for i in range(m):
        a, b = 1 + i, 1 + (i + 1) % m
        faces.append((0, b, a))
        faces.append((m + 1, m + 1 + a, m + 1 + b))
        faces.append((a, b, m + 1 + b, m + 1 + a))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(B.flat_material('StarMat', (1.0, 0.70, 0.10), rough=0.25, emit=1.3, coat=0.6))
    for p in ob.data.polygons:
        p.use_smooth = False
    return ob


def pad_gone(i, t):
    """Is yellow pad i gone at time t, and how far into its 0.6 s blink is it (0 = not blinking)."""
    if t < WAVE_T0 - 0.6 or t >= WAVE_T1:
        return False, 0.0
    ph = (t - (WAVE_T0 + i)) % 3.0
    if t >= WAVE_T0 + i and ph < 1.0:
        return True, 0.0
    if ph >= 2.4:
        return False, (ph - 2.4) / 0.6
    return False, 0.0


def build():
    film = E.Film('ቀስተ ደመና ግንብ', T_END)
    film.ambient = 'sky'
    w = S.build()
    w.build_mesh()
    S.decorate(w)
    W.block_clouds(16, (-80, 80, -40, 110), -7, seed=3)
    W.block_clouds(8, (-90, 90, 60, 140), 34, seed=5)
    B.sky_world(sun_elev=38, sun_rot=60)
    film.setup_camera()
    S.rainbow_arch('Arch')

    ch, bu = A.build_chombe(), A.build_bubu()
    zc, zb = E.ZPath(1.0), E.ZPath(1.0)

    def ride(t):
        if t < PLAT_ON + 0.6:
            return 0.0, 0.0
        if t < PLAT_OFF:
            return 0.0, S.plat_centre(t) - S.PLAT['near']
        return 0.0, S.PLAT['far'] - S.PLAT['near']

    tc = Track(ch, lambda x, y, t: zc(t), 1)
    tb = Track(bu, lambda x, y, t: zb(t), 2)
    for tr, zp in ((tc, zc), (tb, zb)):
        tr.air = zp.air
        tr.carry = ride
        film.tracks.append(tr)

    def at(tr, t, x, y, yaw=None):
        """Key a position in world coordinates (taking the platform ride into account)."""
        dx, dy = ride(t + 1e-4) if t >= PLAT_OFF else ride(t)
        tr.at(t, x - dx, y - dy, yaw)

    def hop(tr, zp, t, dur, p0, p1, h=0.6, sfx=True):
        at(tr, t, p0[0], p0[1])
        at(tr, t + dur, p1[0], p1[1])
        zp.seg(t, t + dur, p0[2], p1[2], h)
        tr.act(t, t + dur, 'jump', h=0.0, fade=0.05)
        if sfx:
            film.sfx.append((round(t, 2), 'jump', 0.5))
            film.sfx.append((round(t + dur, 2), 'land', 0.6))

    # ---------------------------------------------------------------- start island
    at(tc, 0, XC, -9.0, 180)
    at(tb, 0, XB, -9.6, 180)
    at(tc, 3.0, XC, -9.0, 180)
    at(tb, 3.3, XB, -9.6, 180)
    at(tc, 7.6, XC, -1.0, 180)
    at(tb, 7.9, XB, -1.3, 180)
    at(tc, 15.0, XC, -1.0, 180)
    at(tb, 15.2, XB, -1.3, 180)
    at(tc, 16.4, XC, 2.9, 180)
    at(tb, 16.8, XB, 2.9, 180)
    tc.act(8.0, 11.2, 'look', target=(0, 40, 13)).act(8.0, 11.2, 'mouth', v=0.6)
    tb.act(8.2, 11.2, 'look', target=(0, 40, 13)).act(9.4, 11.0, 'hop', h=0.22)
    tc.act(10.0, 12.0, 'point', side='R', spread=-2)
    tc.act(11.3, 13.2, 'talk', seed=1).act(11.0, 14.0, 'smile', v=1)
    tb.act(13.0, 14.6, 'cheer', h=0.22, rate=2.4).act(13.0, 14.6, 'talk', seed=2)

    # ---------------------------------------------------------------- floor 1: red pads, count the jumps
    J1 = [16.9, 18.4, 19.9, 21.4, 22.9]
    spots = [(2.9, 1)] + [(y, z) for (y, z) in S.RED_PADS] + [(17.8, 5)]
    for k, t in enumerate(J1):
        (y0, z0), (y1, z1) = spots[k], spots[k + 1]
        hop(tc, zc, t, 0.65, (XC, y0, z0), (XC, y1, z1), h=0.75)
        hop(tb, zb, t + 0.4, 0.65, (XB, y0, z0), (XB, y1, z1), h=0.75)
        film.bursts.append(Burst(t + 0.65, (XC, y1, z1 + 0.05), 'dust', seed=10 + k, n=6))
    at(tc, 24.6, XC, 21.2, 180)
    at(tb, 24.9, XB, 21.2, 180)
    tc.act(23.8, 25.0, 'cheer', h=0.18).act(23.8, 25.0, 'mouth', v=0.7)
    tb.act(24.0, 25.2, 'cheer', h=0.18).act(24.0, 25.2, 'mouth', v=0.7)

    # ---------------------------------------------------------------- floor 2: the moving platform
    at(tc, 31.6, XC, 21.2, 180)
    at(tb, 31.8, XB, 21.2, 180)
    for tr in (tc, tb):
        tr.act(25.4, 31.8, 'look', target=(0, 27.0, 5.2), fade=0.4)
    tb.act(25.8, 27.4, 'point', side='R', spread=4).act(26.0, 27.4, 'talk', seed=3)
    tc.act(27.6, 30.0, 'nod').act(27.6, 29.6, 'talk', seed=4).act(28.0, 31.0, 'think', side='R')
    hop(tc, zc, PLAT_ON, 0.6, (XC, 21.2, 5), (XC, RIDE_Y, 5), h=0.6)
    hop(tb, zb, PLAT_ON + 0.25, 0.6, (XB, 21.2, 5), (XB, RIDE_Y - 0.2, 5), h=0.6)
    at(tc, PLAT_OFF - 0.02, XC, RIDE_Y + 5.0, 180)
    at(tb, PLAT_OFF + 0.23, XB, RIDE_Y - 0.2 + 5.0, 180)
    tc.act(33.4, 35.6, 'wave', side='L').act(33.6, 35.0, 'smile', v=1)
    tb.act(33.6, 35.8, 'wave', side='R').act(33.8, 35.2, 'talk', seed=5)
    hop(tc, zc, PLAT_OFF, 0.65, (XC, RIDE_Y + 5.0, 5), (XC, 33.6, 6), h=0.7)
    hop(tb, zb, PLAT_OFF + 0.25, 0.65, (XB, RIDE_Y - 0.2 + 5.0, 5), (XB, 33.4, 6), h=0.7)
    tc.act(37.2, 38.4, 'cheer', h=0.18).act(37.2, 38.4, 'mouth', v=0.7)
    tb.act(37.4, 38.6, 'cheer', h=0.18).act(37.4, 38.6, 'mouth', v=0.7)
    at(tc, 39.4, XC, 37.3, 180)
    at(tb, 39.6, XB, 37.3, 180)

    # ---------------------------------------------------------------- floor 3: vanishing pads
    for tr in (tc, tb):
        tr.act(39.6, 45.2, 'look', target=(0, 43.0, 8.0), fade=0.4)
    tc.act(41.0, 43.4, 'talk', seed=6).act(41.0, 43.6, 'think', side='R')
    tb.act(43.6, 45.2, 'hop', h=0.15).act(43.6, 45.2, 'smile', v=1)
    tc.act(44.8, 46.2, 'point', side='L', spread=-8).act(44.8, 46.0, 'talk', seed=7).act(44.8, 46.4, 'brows', v=-0.7)
    # Bubu rushes while pad 0 blinks, lands as it vanishes, hangs a beat, falls onto the soft cloud
    at(tb, 45.0, XB, 37.3, 180)
    hop(tb, zb, 45.4, 0.6, (XB, 37.3, 6), (XB, 40.0, 7), h=0.6)
    zb.seg(46.3, 47.0, 7, 3, ease='fall')
    tb.act(46.0, 47.6, 'shock', fade=0.08).act(46.0, 46.3, 'look', target=(XB, 40.0, 0), fade=0.05)
    tc.act(46.0, 47.6, 'shock', fade=0.1).act(46.0, 49.8, 'look', target=(XB, 40.0, 3.5), fade=0.3)
    film.sfx += [(46.0, 'vanish', 0.7), (46.3, 'whoosh', 0.6), (47.0, 'boing', 0.7)]
    film.bursts.append(Burst(47.0, (XB, 40.0, 3.1), 'puff', seed=30))
    # a bounce on the cloud towards the near edge, a dizzy moment, then a big bounce back up
    at(tb, 47.0, XB, 40.0)
    at(tb, 47.7, XB, 38.5, 180)
    zb.seg(47.0, 47.7, 3, 3, 0.9)
    tb.act(47.7, 49.8, 'wobble').act(48.0, 49.6, 'talk', seed=8).act(47.7, 49.8, 'brows', v=-0.6)
    at(tb, 50.0, XB, 38.5)
    at(tb, 50.7, XB, 37.7)
    at(tb, 51.4, XB, 36.3, 180)
    zb.seg(50.0, 50.7, 3, 9.4, ease=True)
    zb.seg(50.7, 51.4, 9.4, 6, ease='fall')
    tb.act(50.0, 51.4, 'jump', h=0.0, fade=0.05).act(50.0, 51.4, 'cheer', h=0.0)
    film.sfx += [(47.7, 'land', 0.3), (50.0, 'boing', 0.8), (51.4, 'land', 0.7)]
    film.bursts.append(Burst(50.05, (XB, 38.5, 3.1), 'puff', seed=31))
    tb.act(51.4, 52.6, 'headshake').act(51.4, 52.8, 'eyes', x=0.6, y=0.3)
    tc.act(51.6, 53.0, 'look', target=(XB, 36.3, 7.4)).act(52.0, 53.2, 'smile', v=1)
    tb.act(52.6, 53.4, 'smile', v=1)
    # look first: Chombe watches the wave and counts
    at(tb, 53.6, XB, 37.3, 180)
    tc.act(53.4, 55.0, 'talk', seed=9).act(53.4, 55.0, 'idea', side='R')
    tc.act(55.0, 56.0, 'point', side='R', spread=-4)
    tb.act(54.0, 55.6, 'nod')
    for tr in (tc, tb):
        tr.act(55.0, 56.1, 'look', target=(0, 40.0, 7.0), fade=0.2)
    J3 = [56.1, 57.1, 58.1, 59.1]
    spots3 = [(37.3, 6)] + [(y, z) for (y, z) in S.YEL_PADS] + [(49.8, 9)]
    for k, t in enumerate(J3):
        (y0, z0), (y1, z1) = spots3[k], spots3[k + 1]
        d = 0.55 if k < 3 else 0.65
        hop(tc, zc, t, d, (XC, y0, z0), (XC, y1, z1), h=0.6)
        hop(tb, zb, t, d, (XB, y0, z0), (XB, y1, z1), h=0.6)
    for tr in (tc, tb):
        tr.act(59.9, 61.2, 'cheer', h=0.2).act(59.9, 61.2, 'mouth', v=0.7)

    # ---------------------------------------------------------------- floor 4: the trampoline
    at(tc, 61.4, XC, 49.8, 180)
    at(tb, 61.4, XB, 49.8, 180)
    at(tc, 62.6, XC, 51.0, 180)
    at(tb, 63.8, XB, 51.0, 180)
    TC, TB = 62.8, 64.3
    for tr, zp, t0, x in ((tc, zc, TC, XC * 0.5), (tb, zb, TB, XB * 0.5)):
        hop(tr, zp, t0, 0.45, (x * 2, 51.0, 9), (x, S.TRAMP['y'], 9.55), h=0.5)
        zp.seg(t0 + 0.45, t0 + 1.05, 9.55, 9.55, 1.1)
        tr.act(t0 + 0.45, t0 + 1.05, 'jump', h=0.0, fade=0.05)
        at(tr, t0 + 1.05, x, S.TRAMP['y'])
        at(tr, t0 + 2.45, x * 2, 57.6, 180)
        zp.seg(t0 + 1.05, t0 + 2.45, 9.55, 14, 3.0)
        tr.act(t0 + 1.05, t0 + 2.45, 'jump', h=0.0, fade=0.05).act(t0 + 1.2, t0 + 2.3, 'cheer', h=0.0)
        film.sfx += [(round(t0 + 0.45, 2), 'boing', 0.55), (round(t0 + 1.05, 2), 'boing', 0.85),
                     (round(t0 + 2.45, 2), 'land', 0.7)]
        film.bursts.append(Burst(t0 + 2.45, (x * 2, 57.6, 14.05), 'dust', seed=int(t0 * 10), n=8))
    tramp_hits = [TC + 0.45, TC + 1.05, TB + 0.45, TB + 1.05]
    tb.act(62.8, 64.2, 'look', target=(XC * 0.5, 54, 12)).act(63.0, 64.0, 'mouth', v=0.8)
    tc.act(65.4, 67.0, 'look', target=(XB * 0.5, 53, 11.5)).act(65.6, 66.8, 'talk', seed=10)
    for tr in (tc, tb):
        tr.act(67.0, 68.2, 'cheer', h=0.18).act(67.0, 68.2, 'mouth', v=0.7)

    # ---------------------------------------------------------------- floor 5: the spinning bar
    LC, LB = -2.6, -1.4
    at(tc, 68.4, LC, 57.8, 180)
    at(tb, 68.4, LB, 57.8, 180)
    at(tc, 76.4, LC, 65.0, 180)
    at(tb, 76.6, LB, 65.0, 180)
    bar_period = 4.0

    def bar_angle(t):
        return 2 * math.pi * t / bar_period

    bar_jumps = []
    for tr, zp, who in ((tc, zc, 'c'), (tb, zb, 'b')):
        tr._prepare(T_END)
        last = None
        prev = None
        for i in range(int(68.4 * 100), int(76.6 * 100)):
            t = i / 100
            x, y, *_ = tr.state(t, T_END)
            phi = math.atan2(y - S.PIVOT[1], x - S.PIVOT[0])
            dd = ((bar_angle(t) - phi + math.pi / 2) % math.pi) - math.pi / 2
            if prev is not None and prev < 0 <= dd and math.hypot(x, y - S.PIVOT[1]) < 3.7:
                if last is None or t - last > 0.75:
                    zp.seg(t - 0.32, t + 0.32, 14, 14, 0.85)
                    tr.act(t - 0.32, t + 0.32, 'jump', h=0.0, fade=0.05)
                    film.sfx.append((round(t - 0.32, 2), 'jump', 0.5))
                    film.sfx.append((round(t + 0.32, 2), 'land', 0.5))
                    bar_jumps.append((round(t, 2), who))
                    last = t
            prev = dd
    for t, who in bar_jumps:
        film.sfx.append((round(t - 0.1, 2), 'whoosh', 0.35))
    tc.act(68.6, 70.4, 'talk', seed=11).act(68.4, 76.6, 'smile', v=0.9)
    tb.act(70.6, 72.0, 'talk', seed=12).act(68.4, 76.6, 'smile', v=1)
    for tr in (tc, tb):
        tr.act(68.4, 76.4, 'look', target=(S.PIVOT[0], S.PIVOT[1], 14.6), fade=0.5)

    # ---------------------------------------------------------------- the purple steps and the top
    at(tc, 77.2, -1.0, 65.4, 180)
    at(tb, 77.4, 0.6, 65.4, 180)
    st = [(65.4, 14), (66.5, 15), (67.5, 16), (69.4, 17)]
    for k in range(3):
        (y0, z0), (y1, z1) = st[k], st[k + 1]
        d = 0.45 if k < 2 else 0.6
        hop(tc, zc, 77.5 + 0.6 * k, d, (-1.0, y0, z0), (-1.0, y1, z1), h=0.45)
        hop(tb, zb, 77.75 + 0.6 * k, d, (0.6, y0, z0), (0.6, y1, z1), h=0.45)
    at(tc, 81.2, -1.0, 70.4, 180)
    at(tb, 81.4, 1.0, 70.4, 180)
    for tr in (tc, tb):
        tr.act(80.6, 86.0, 'look', target=(0, 71.8, 19.8), fade=0.4).act(81.4, 84.0, 'mouth', v=0.8)
    tb.act(82.4, 83.8, 'talk', seed=13)
    # they reach up together and touch the star
    for tr, sd in ((tc, 'R'), (tb, 'L')):
        tr.act(84.6, 86.4, 'place', side=sd, fade=0.3)
    for tr in (tc, tb):
        tr.act(86.0, 89.6, 'cheer', h=0.35, rate=2.2).act(86.0, 89.6, 'mouth', v=0.8)
    # turn to face us, Bubu thanks Chombe with a hug
    at(tc, 89.8, -1.0, 70.4, 180)
    at(tb, 89.8, 1.0, 70.4, 180)
    at(tc, 90.6, -0.6, 70.0, 0)
    at(tb, 90.6, 0.6, 70.0, 0)
    tb.act(90.6, 92.0, 'talk', seed=14).act(90.6, 93.6, 'smile', v=1)
    at(tc, 91.4, -0.45, 70.0, 90)
    at(tb, 91.4, 0.45, 70.0, 270)
    for tr in (tc, tb):
        tr.act(91.6, 93.4, 'hug', fade=0.3)
    at(tc, 93.4, -0.45, 70.0, 90)
    at(tb, 93.4, 0.45, 70.0, 270)
    at(tc, 94.4, -0.9, 70.0, 0)
    at(tb, 94.4, 0.9, 70.0, 0)
    tc.act(93.6, 95.0, 'talk', seed=15).act(93.4, 96.0, 'smile', v=1)
    # dance, the star goes up and bursts, goodbye
    at(tc, 100.6, -0.9, 70.0, 0)
    at(tb, 100.6, 0.9, 70.0, 0)
    tc.act(101.0, 105.6, 'hop', h=0.28, rate=2.0).act(101.0, 105.6, 'smile', v=1)
    tb.act(101.25, 105.6, 'hop', h=0.28, rate=2.0).act(101.0, 105.6, 'smile', v=1)
    tc.act(101.0, 103.2, 'wave', side='L')
    tb.act(103.2, 105.6, 'wave', side='R')
    for tr in (tc, tb):
        tr.act(106.2, 110.6, 'look', target=(0, 76, 26), fade=0.4).act(107.6, 110.4, 'mouth', v=0.7)
    for tr, sd in ((tc, 'L'), (tb, 'R')):
        tr.act(111.6, 120.2, 'wave', side=sd)
    tc.act(112.0, 113.8, 'talk', seed=16)
    tb.act(114.0, 115.6, 'talk', seed=17)

    # ---------------------------------------------------------------- props
    # checkpoint flags that pop up when the kids reach each landing
    for k, (pos, t, blk) in enumerate([((2.6, 1.8, 1.0), 15.4, B.WHITE), ((2.4, 17.2, 5.0), 23.6, B.RED),
                                       ((2.4, 33.0, 6.0), 37.0, B.ORANGE), ((2.4, 49.2, 9.0), 59.9, B.YELLOW),
                                       ((3.0, 57.2, 14.0), 66.9, B.GREEN), ((3.0, 69.0, 17.0), 79.0, B.BLUE)]):
        p = Prop(f'flag{k}', ob=flag_mesh(f'flag{k}', blk))

        def wave_fn(u, t, _p=pos):
            return _p, (0, 0, 8 * math.sin(t * 3.0)), 1.0
        p.seg(t, t + 0.5, E.pop(pos)).seg(t + 0.5, T_END, wave_fn)
        film.props.append(p)
        film.bursts.append(Burst(t, (pos[0] + 0.3, pos[1], pos[2] + 1.6), 'sparkle', seed=40 + k, n=10))
        film.sfx.append((round(t, 2), 'checkpoint', 0.6))

    # the moving platform
    plat = Prop('plat', ob=voxel_prop('plat', np.full((4, 3, 1), B.ORANGE), (-2, -1.5, -1), mat='glossy'))
    plat.seg(0, T_END, lambda u, t: ((0, S.plat_centre(t), S.PLAT['top']), (0, 0, 0), 1.0))
    film.props.append(plat)

    # the yellow pads
    for i, (yc, top) in enumerate(S.YEL_PADS):
        p = Prop(f'ypad{i}', ob=voxel_prop(f'ypad{i}', np.full((4, 2, 1), B.YELLOW), (-2, -1, -1), mat='glossy'))

        def pad_fn(u, t, _i=i, _p=(0, yc, top)):
            gone, bl = pad_gone(_i, t)
            if gone:
                ph = (t - (WAVE_T0 + _i)) % 3.0
                if ph < 0.12:                         # shrink away
                    return _p, (0, 0, 0), max(0.001, 1 - ph / 0.12)
                return None
            ph = (t - (WAVE_T0 + _i)) % 3.0 if t >= WAVE_T0 + _i else 9
            if 1.0 <= ph < 1.25:                      # pop back
                s = 1.0 + 0.25 * math.sin((ph - 1.0) / 0.25 * math.pi)
                return _p, (0, 0, 0), s
            if bl > 0 and int(bl * 0.6 * 16) % 2 == 1:
                return None
            return _p, (0, 0, 0), 1.0
        p.seg(0, T_END, pad_fn)
        film.props.append(p)
        k = 0
        while WAVE_T0 + i + 3 * k < WAVE_T1:
            tg = WAVE_T0 + i + 3 * k
            film.sfx.append((round(tg - 0.6, 2), 'blink', 0.25))
            film.sfx.append((round(tg, 2), 'vanish', 0.35))
            k += 1

    # the trampoline: squashes on every landing
    tr_ob = voxel_prop('tramp', np.full((3, 2, 1), B.GREEN), (-1.5, -1, -1), mat='glossy')
    tp = Prop('tramp', ob=tr_ob)

    def tramp_fn(u, t):
        sq = 0.0
        for th in tramp_hits:
            if th <= t < th + 0.5:
                sq = max(sq, math.sin((t - th) / 0.5 * math.pi) * math.exp(-(t - th) * 3) * 0.55)
        return (0, S.TRAMP['y'], 9.55 - 0.0), (0, 0, 0), (1.0 + 0.15 * sq, 1.0 + 0.15 * sq, 0.55 * (1 - sq))
    tp.seg(0, T_END, tramp_fn)
    film.props.append(tp)

    # the spinning bar
    v = np.full((16, 1, 1), B.BLUE)
    bar = Prop('bar', ob=voxel_prop('bar', v, (-3.6, -0.225, -0.225), size=0.45, mat='glossy'))
    bar.seg(0, T_END, lambda u, t: ((S.PIVOT[0], S.PIVOT[1], 14.45), (0, 0, math.degrees(bar_angle(t))), 1.0))
    film.props.append(bar)
    hub = Prop('hub', ob=voxel_prop('hub', np.full((1, 1, 1), B.WHITE), (-0.35, -0.35, -0.35), size=0.7, mat='glossy'))
    hub.seg(0, T_END, lambda u, t: ((S.PIVOT[0], S.PIVOT[1], 15.15), (0, 0, math.degrees(bar_angle(t))), 1.0))
    film.props.append(hub)

    # the golden star
    star = Prop('star', ob=star_mesh('Star'))
    sx, sy, sz = S.STAR
    low = (0.0, 71.4, 19.25)

    def star_fn(u, t):
        spin = t * 70
        if t < 84.0:
            return (sx, sy, sz + 0.15 * math.sin(t * 2.0)), (0, 0, spin), 1.0
        if t < 85.6:
            e = ss((t - 84.0) / 1.6)
            p = Vector((sx, sy, sz)).lerp(Vector(low), e)
            return tuple(p), (0, 0, spin), 1.0
        if t < 86.4:
            s = 1.0 + 0.5 * math.sin((t - 85.6) / 0.8 * math.pi)
            return low, (0, 0, spin * 2), s
        if t < 106.2:
            e = ss(min(1.0, (t - 86.4) / 1.5))
            p = Vector(low).lerp(Vector((sx, 72.4, 21.2)), e)
            return tuple(p + Vector((0, 0, 0.15 * math.sin(t * 2)))), (0, 0, spin), 1.0 + 0.2 * e
        if t < 107.6:
            e = ss((t - 106.2) / 1.4)
            p = Vector((sx, 72.4, 21.2)).lerp(Vector((0, 74.0, 24.6)), e)
            return tuple(p), (0, 0, spin * 3), 1.2 * (1 - 0.6 * e)
        return None
    star.seg(0, T_END, star_fn)
    film.props.append(star)
    film.bursts.append(Burst(85.6, low, 'sparkle', seed=60, n=24))
    film.bursts.append(Burst(85.7, (low[0], low[1], low[2] + 0.3), 'confetti', seed=61))
    film.sfx += [(84.0, 'sparkle', 0.5), (85.6, 'star', 0.9), (85.7, 'popper', 0.6), (86.2, 'applause_small', 0.5)]
    # sparkles run along the rainbow arch
    for k in range(9):
        a = math.pi * k / 8
        film.bursts.append(Burst(86.2 + 0.12 * k, (6.1 * math.cos(a), 76.2, 17 + 6.1 * math.sin(a)), 'sparkle',
                                 seed=70 + k, n=10))
    film.bursts.append(Burst(92.2, (0, 70.0, 19.6), 'hearts', seed=80, n=8))
    film.sfx.append((92.0, 'aww', 0.6))
    # the recap: each checkpoint flag sparkles as its colour is named
    for k, (pos, tt) in enumerate([((2.4, 17.2, 6.6), 94.2), ((2.4, 33.0, 7.6), 95.2), ((2.4, 49.2, 10.6), 96.2),
                                   ((3.0, 57.2, 15.6), 97.2), ((3.0, 69.0, 18.6), 98.2)]):
        film.bursts.append(Burst(tt, pos, 'sparkle', seed=90 + k, n=16, scale=1.6))
        film.sfx.append((round(tt, 2), f'ding{k}', 0.6))
    # fireworks from the star
    for k, (dx, dz, tt) in enumerate([(0, 0, 107.6), (-4, 1.5, 108.3), (4, 1.0, 108.8), (-2.2, 3.4, 109.4), (2.6, 3.8, 109.9)]):
        p = (dx, 74.0 + 0.3 * k, 24.6 + dz)
        film.bursts.append(Burst(tt, p, 'confetti', seed=100 + k, n=80, scale=3.2))
        film.bursts.append(Burst(tt, p, 'sparkle', seed=110 + k, n=24, scale=3.6))
        film.sfx.append((round(tt, 2), 'popper', 0.7))
    film.sfx += [(106.2, 'whoosh', 0.6), (110.2, 'applause_small', 0.6)]

    # ---------------------------------------------------------------- camera
    film.shots = [
        Shot('open', 0.0, 8.0, [(0, (30, -26, 26), (0, 34, 10), 24), (8.0, (14, -20, 8.0), (0, -3, 3.0), 28)], fstop=99),
        Shot('tower', 8.0, 11.0, [(0, (0.3, -6.8, 3.4), (0, 30, 9), 22), (3.0, (0.3, -6.3, 3.3), (0, 30, 10), 22)],
             fstop=99),
        Shot('faces', 11.0, 15.2, [(0, (0.4, 4.4, 3.0), (0.0, -1.2, 2.2), 34), (4.2, (0.4, 3.9, 2.9), (0.0, -1.2, 2.25), 36)],
             fstop=4.0, focus=(0.0, -1.1, 2.4)),
        Shot('floor1', 15.2, 23.6, [(0, (9, 2.6, 4.6), (0, 4.0, 2.7), 30), (3.0, (9, 7.4, 5.6), (0, 8.0, 3.7), 30),
                                    (6.0, (9, 12.2, 7.0), (0, 12.6, 5.0), 30), (8.4, (9, 16.6, 7.8), (0, 17.0, 6.0), 30)],
             fstop=99),
        Shot('landing1', 23.6, 25.6, [(0, (5.2, 25.0, 7.6), (0, 19.0, 6.2), 30), (2.0, (5.0, 24.6, 7.5), (0, 19.4, 6.3), 32)],
             fstop=5.6, focus=(0, 19.6, 6.4)),
        Shot('wait', 25.6, 32.0, [(0, (9.5, 21.6, 8.2), (0, 24.6, 5.8), 26), (6.4, (9.2, 22.4, 8.0), (0, 24.8, 5.8), 26)],
             fstop=99),
        Shot('ride', 32.0, 37.9, [(0, (8.5, 22.2, 7.6), (0, 23.0, 5.9), 32), (1.6, (8.2, 24.2, 7.4), (0, 24.6, 5.9), 32),
                                  (4.0, (8.2, 29.2, 7.4), (0, 29.6, 6.1), 32), (5.9, (8.4, 32.4, 8.0), (0, 32.8, 6.8), 32)],
             fstop=99),
        Shot('pads', 37.9, 45.2, [(0, (3.6, 32.4, 9.6), (0, 42.4, 6.6), 28), (7.3, (3.4, 33.4, 9.4), (0, 43.0, 6.6), 30)],
             fstop=99),
        Shot('fall', 45.2, 51.8, [(0, (9.6, 39.6, 7.8), (0, 39.4, 6.2), 22), (4.6, (9.5, 39.0, 7.8), (0, 39.0, 6.2), 22),
                                  (5.4, (9.6, 38.8, 9.0), (0, 38.6, 7.8), 22), (6.6, (9.4, 38.4, 8.6), (0, 38.2, 7.2), 22)],
             fstop=99),
        Shot('lesson', 51.8, 55.9, [(0, (0.4, 41.4, 8.8), (0, 36.8, 7.1), 34), (4.1, (0.4, 40.9, 8.7), (0, 36.8, 7.15), 36)],
             fstop=4.5, focus=(0, 37.1, 7.4)),
        Shot('cross', 55.9, 61.3, [(0, (9, 40.6, 10.0), (0, 41.2, 7.9), 30), (2.6, (9, 43.6, 10.8), (0, 44.0, 8.6), 30),
                                   (5.4, (9, 48.0, 11.8), (0, 48.6, 9.6), 30)], fstop=99),
        Shot('tramp', 61.3, 68.2, [(0, (11, 52.6, 12.6), (0, 52.8, 11.2), 26), (2.8, (11.5, 54.4, 14.4), (0, 54.8, 13.0), 26),
                                   (6.9, (11, 56.6, 16.2), (0, 57.2, 14.8), 28)], fstop=99),
        Shot('bar_wide', 68.2, 72.4, [(0, (11, 54.0, 20.5), (-1.5, 61.0, 14.2), 26), (4.2, (11.5, 55.0, 20.0), (-1.5, 61.5, 14.2), 26)],
             fstop=99),
        Shot('bar_low', 72.4, 77.3, [(0, (6.0, 58.6, 16.8), (-2.0, 62.0, 15.0), 28), (4.9, (6.0, 61.6, 17.0), (-1.8, 65.0, 15.2), 28)],
             fstop=99),
        Shot('steps', 77.3, 81.2, [(0, (10, 66.0, 18.2), (0, 67.0, 16.4), 30), (3.9, (9.5, 69.4, 19.6), (0, 69.8, 18.0), 30)],
             fstop=99),
        Shot('awe', 81.2, 84.0, [(0, (0.4, 66.2, 18.0), (0, 72.4, 21.0), 24), (2.8, (0.4, 66.7, 18.1), (0, 72.4, 21.2), 24)],
             fstop=99),
        Shot('star', 84.0, 90.2, [(0, (7.0, 66.2, 20.6), (0, 71.0, 20.2), 26), (6.2, (6.6, 66.6, 20.5), (0, 71.0, 20.2), 27)],
             fstop=5.0, focus=(0, 71.0, 19.2)),
        Shot('hug', 90.2, 93.6, [(0, (0.4, 63.8, 20.0), (0, 70.2, 19.4), 30), (3.4, (0.4, 64.3, 19.9), (0, 70.2, 19.4), 32)],
             fstop=4.5, focus=(0, 70.1, 19.2)),
        Shot('recap', 93.6, 101.0, [(0, (8, 63.0, 25), (0, 67, 16), 26), (7.4, (34, 36, 44), (0, 34, 6), 22)], fstop=99),
        Shot('dance', 101.0, 106.2, [(0, (0.4, 63.6, 20.0), (0, 71.0, 20.0), 28), (5.2, (0.4, 64.1, 19.9), (0, 71.0, 20.0), 28)],
             fstop=99),
        Shot('fireworks', 106.2, 111.4, [(0, (0.6, 61.8, 19.4), (0, 74.0, 22.4), 20), (5.2, (0.6, 62.2, 19.4), (0, 74.5, 23.0), 20)],
             fstop=99),
        Shot('bye', 111.4, 120.1, [(0, (0.4, 65.0, 19.4), (0, 70.6, 19.1), 32), (8.7, (0.4, 62.6, 20.6), (0, 70.6, 19.6), 28)],
             fstop=99),
    ]

    # ---------------------------------------------------------------- sound and words
    film.music = [(0, 15.2, 'open'), (15.2, 25.6, 'play'), (25.6, 32.0, 'tender'), (32.0, 39.6, 'walk'),
                  (39.6, 45.4, 'busy'), (45.4, 52.8, 'comic'), (52.8, 56.0, 'tender'), (56.0, 68.2, 'play'),
                  (68.2, 81.2, 'build'), (81.2, 90.2, 'tender'), (90.2, 120.0, 'happy')]
    film.narr = [
        (1.0, 'ጮምቤና ቡቡ ዛሬ ትልቅ ጀብዱ አላቸው።'),
        (8.2, 'ከደመናዎች በላይ፣ ቀስተ ደመና ግንብ! ከጫፉ ወርቃማ ኮከብ ይጠብቃቸዋል።'),
        (15.6, 'ፎቅ አንድ፣ ቀዩ። እንቁጠር!'),
        (J1[0] + 0.65, 'አንድ!'), (J1[1] + 0.65, 'ሁለት!'), (J1[2] + 0.65, 'ሦስት!'), (J1[3] + 0.65, 'አራት!'),
        (25.8, 'ፎቅ ሁለት፣ ብርቱካናማው ደረጃ ይንቀሳቀሳል። ተራቸውን ጠበቁ።'),
        (33.8, 'ተሳፈሩ!'),
        (39.8, 'ፎቅ ሦስት፣ ቢጫዎቹ ጡቦች ይጠፋሉ፣ ደግሞም ይመለሳሉ!'),
        (45.6, 'ቡቡ ግን ቸኮለ...'),
        (47.2, 'ቡፍ! ለስላሳው ደመና ያዘው።'),
        (50.0, 'ቦይንግ!'),
        (53.6, 'ጮምቤ ተመለከተ፡ "መጀመሪያ ተመልከት፣ ከዚያ ዝለል!"'),
        (55.2, 'አንድ፣ ሁለት... አሁን!'),
        (60.2, 'ጎበዞች! ተመልክተው ዘለሉ።'),
        (61.8, 'ፎቅ አራት፣ አረንጓዴው ዝላይ!'),
        (68.6, 'ፎቅ አምስት፣ ሰማያዊው በትር ይዞራል። በትክክለኛው ጊዜ ዝለሉ!'),
        (77.6, 'ሐምራዊ ደረጃዎች... ወደ ላይ!'),
        (81.6, 'ደረሱ! ወርቃማው ኮከብ!'),
        (86.0, 'አብረው ደረሱ!'),
        (90.8, '"አመሰግናለሁ ጮምቤ!" ቡቡ ተማረ፡ ስንቸኩል እንወድቃለን፣ ተመልክተን ስንዘል እንደርሳለን።'),
        (94.0, 'ቀይ፣ ብርቱካናማ፣ ቢጫ፣ አረንጓዴ፣ ሰማያዊ፣ ሐምራዊ!'),
        (99.4, 'ቀስተ ደመና ግንብ!'),
        (106.4, 'ኮከቡ ወደ ሰማይ በረረ...'),
        (111.8, 'መጀመሪያ ተመልከት፣ ከዚያ ዝለል! ደህና ሁኑ ልጆች!'),
    ]
    film.cards = [(1.2, 6.6, 'title', 'ቀስተ ደመና ግንብ'),
                  (15.6, 19.6, 'badge0', 'ፎቅ ፩ · ቀይ'), (25.8, 29.8, 'badge1', 'ፎቅ ፪ · ብርቱካናማ'),
                  (39.8, 43.8, 'badge2', 'ፎቅ ፫ · ቢጫ'), (61.8, 65.8, 'badge3', 'ፎቅ ፬ · አረንጓዴ'),
                  (68.6, 72.6, 'badge4', 'ፎቅ ፭ · ሰማያዊ'), (77.4, 81.0, 'badge5', 'ፎቅ ፮ · ሐምራዊ'),
                  (117.2, 120.0, 'end', 'ጮምቤ ልጆች')]
    film.river = False
    film.bar_jumps = bar_jumps
    return film


if __name__ == '__main__':
    E.main(build)
