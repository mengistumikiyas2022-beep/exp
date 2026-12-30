"""Option A: "ቀስተ ደመና ድልድይ / The Rainbow Bridge" (2 minutes).

Chombe and Bubu set off to visit Grandma Ayat, find the river has washed the bridge away, collect rainbow
blocks in the flower field, rush a flat bridge that tips Bubu into the water, then try again wisely:
pillars first, then a rainbow arch. Lesson: when we fall, we try again, wisely.

  blender -b -P film_a.py -- meta out.json
  python3 film_a.py -- frames 0,24,48 outdir --res 960x540 --samples 16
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
import scene_a as S  # noqa
import world as W  # noqa
from engine import Shot, Track, Prop, Burst, ss, lerp  # noqa

T_END = 120.0
ARCH = [0, 1, 2, 2, 1, 0]                 # extra height of each arch row (rows y=8..13)
ROW_COL = [B.RED, B.ORANGE, B.YELLOW, B.GREEN, B.BLUE, B.PURPLE]
FAIL_T = [70.6 + 0.62 * k for k in range(6)]    # Bubu's rushed flat bridge, row k lands at FAIL_T[k] + 0.55
FALL_T = 77.4
ARCH_T = [95.4 + 1.25 * k for k in range(6)]    # rainbow arch, row k lands at ARCH_T[k] + 0.6
PILLAR_T = 92.6
COLOUR_T = [49.2 + 1.8 * k for k in range(6)]   # colour blocks pop in the field


def row_mesh(name, block, w=3):
    v = np.full((w, 1, 1), block, np.int16)
    ob = B.mesh_voxels(name, v, origin=(-w / 2, -0.5, -0.5), size=1.0)
    ob.data.materials.append(B.atlas_material('glossy' if block in B.RAINBOW else 'solid'))
    return ob


def pillar_mesh(name):
    v = np.full((3, 2, 5), B.COBBLE, np.int16)
    ob = B.mesh_voxels(name, v, origin=(-1.5, -1.0, -2.5), size=1.0)
    ob.data.materials.append(B.atlas_material('solid'))
    return ob


def bang_mark():
    cu = bpy.data.curves.new('Bang', 'FONT')
    cu.body = '!'
    cu.extrude = 0.06
    cu.bevel_depth = 0.02
    cu.align_x = 'CENTER'
    cu.size = 0.9
    ob = bpy.data.objects.new('Bang', cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(B.flat_material('BangMat', (1.0, 0.80, 0.15), rough=0.3, emit=2.5))
    ob.rotation_euler = (math.radians(90), 0, 0)
    return ob


def arch_height(y):
    """Deck top height above 1.0 along the arch, smoothed with a little hop at each step."""
    if y < 8.0 or y >= 14.0:
        return 0.0
    yc = [8.5 + k for k in range(6)]
    if y <= yc[0]:
        a, b, u = 0.0, ARCH[0], (y - 8.0) / 0.5
    elif y >= yc[-1]:
        a, b, u = ARCH[-1], 0.0, (y - yc[-1]) / 0.5
    else:
        k = int(y - 8.5)
        a, b, u = ARCH[k], ARCH[k + 1], y - yc[k]
    # stay flat on a block, hop up or down near its edge
    hop = ss((u - 0.35) / 0.3)
    return lerp(a, b, hop) + (0.22 * math.sin(math.pi * min(max((u - 0.25) / 0.5, 0), 1)) if a != b else 0.0)


def build():
    film = E.Film('ቀስተ ደመና ድልድይ', T_END)
    w = S.build()
    w.build_mesh()
    S.decorate(w)
    W.block_clouds(12, (-70, 70, 25, 90), 26, seed=2)
    B.sky_world(sun_elev=40, sun_rot=35)
    film.hooks.append(W.set_water_time)
    film.setup_camera()

    ch, bu, ay = A.build_chombe(), A.build_bubu(), A.build_grandma()

    def on_bridge(x, y):
        return 8.0 <= y < 14.0 and -1.2 < x < 2.2

    def ground(x, y, t):
        if on_bridge(x, y):
            k = min(5, int(y - 8.0))
            if t >= ARCH_T[k] + 0.6:
                return 1.0 + arch_height(y)
            if FAIL_T[k] + 0.55 <= t < FALL_T:
                return 1.0
            return -1.5
        if -12.0 < x < -5.0 and -7.0 < y < -1.0:      # inside the house
            return 1.0
        return float(w.top(x, y))

    def bubu_ground(x, y, t):
        if FALL_T <= t < 78.0:
            u = (t - FALL_T) / 0.6
            return lerp(1.0, -1.55, u * u)
        if 78.0 <= t < 82.0:
            return -1.55 + 0.08 * math.sin((t - 78) * 5.0)
        if 82.0 <= t < 82.8:
            u = (t - 82.0) / 0.8
            return lerp(-1.55, 1.0, u) + 4 * 1.2 * u * (1 - u)
        return ground(x, y, t)

    tc = Track(ch, ground, 1)
    tb = Track(bu, bubu_ground, 2)
    ta = Track(ay, ground, 3)
    film.tracks += [tc, tb, ta]

    # ---------------------------------------------------------------- blocking
    # inside the house, then out of the door (door gap x -10..-8 at y -7)
    tc.at(0, -9.0, -4.5, 180).at(8.0, -9.0, -4.5, 0).at(10.0, -9.0, -9.4, 0)
    tb.at(0, -9.6, -3.8, 180).at(8.9, -9.6, -3.8, 0).at(10.9, -9.4, -9.0, 0)
    # stretch, hop, then off they go: east along the house, onto the path, north to the river
    tc.at(13.4, -9.0, -9.4, 0).at(16.4, -3.4, -8.8).at(18.6, -0.3, -5.2).at(22.6, -0.3, 2.6).at(24.2, -0.3, 5.9, 180)
    tb.at(14.0, -9.4, -9.0, 0).at(17.0, -2.6, -9.4).at(19.3, 1.2, -4.6).at(23.2, 1.2, 3.0).at(24.8, 1.2, 5.6, 180)
    # look at Grandma, think, idea, point east
    tc.at(40.6, -0.3, 5.9, 180).at(41.4, -0.3, 5.9, 120).at(44.0, -0.3, 5.9, 100)
    tb.at(41.6, 1.2, 5.6, 180).at(44.3, 1.2, 5.6, 110)
    # run to the field
    tc.at(48.5, 13.6, -0.6, 0)
    tb.at(48.9, 16.4, -1.6, 0)
    # small moves between picks (face the camera, -y)
    tc.at(50.4, 13.6, -0.6, 0).at(51.2, 12.8, 0.4, 0).at(53.8, 12.8, 0.4, 0).at(54.6, 13.9, 1.0, 0) \
      .at(57.4, 13.9, 1.0, 0).at(58.2, 13.0, -0.2, 0)
    tb.at(50.6, 16.4, -1.6, 0).at(51.5, 17.3, -0.6, 0).at(54.1, 17.3, -0.6, 0).at(55.0, 16.3, 0.4, 0) \
      .at(57.8, 16.3, 0.4, 0).at(58.6, 17.0, -0.9, 0)
    # back to the river
    tc.at(60.2, 13.0, -0.2).at(64.4, -0.9, 5.4, 300)
    tb.at(60.5, 17.0, -0.9).at(64.8, 1.6, 5.3, 180)
    # Chombe at the pile, Bubu at the bank ready to throw
    tc.at(67.0, -0.9, 5.4, 300).at(68.0, -0.6, 5.6, 180)
    tb.at(69.6, 1.6, 5.3, 180).at(70.2, 0.9, 6.2, 180)
    # Bubu runs onto his flat bridge, it tips, he falls in
    tb.at(74.6, 0.9, 6.3, 180).at(75.6, 0.9, 8.6).at(76.6, 0.9, 10.2, 180).at(FALL_T, 0.9, 10.4, 180)
    tb.at(80.0, 0.8, 10.0, 180).at(81.6, 0.6, 9.2, 0).at(82.0, 0.6, 9.2, 0).at(82.8, 0.9, 6.6, 0)
    tb.at(85.0, 1.1, 6.4, 0).at(86.0, 1.1, 6.4, 200)
    # Chombe steps onto the remaining first row to help
    tc.at(72.0, -0.6, 5.6, 180).at(78.6, -0.6, 5.8, 180).at(79.6, -0.1, 7.9, 180).at(82.4, -0.1, 7.9, 180) \
      .at(83.4, -0.5, 6.4, 0).at(86.0, -0.5, 6.4, 160)
    # try again: turn to the river, build, cross the arch
    tc.at(91.0, -0.5, 6.4, 160).at(92.2, -0.5, 6.6, 180).at(104.0, -0.5, 6.6, 180)
    tb.at(91.0, 1.1, 6.4, 200).at(92.4, 1.2, 6.6, 180).at(104.6, 1.2, 6.6, 180)
    tc.at(105.4, -0.3, 7.4, 180).at(109.6, -0.3, 15.6, 180).at(111.8, -0.2, 16.0, 180)
    tb.at(106.0, 1.2, 7.0, 180).at(110.2, 1.2, 15.2, 180).at(112.2, 1.2, 15.8, 180)
    tc.at(116.0, -0.2, 16.0, 180).at(116.8, -0.2, 16.0, 0)
    tb.at(116.0, 1.2, 15.8, 180).at(116.8, 1.2, 15.8, 0)
    # Grandma waits by her tukul, comes to meet them, hugs, turns to wave
    ta.at(0, 0.5, 18.2, 0).at(110.0, 0.5, 18.2, 0).at(112.0, 0.5, 17.1, 0).at(116.0, 0.5, 17.1, 0)

    # ---------------------------------------------------------------- acting
    tc.act(11.0, 12.6, 'cheer', h=0.25, rate=2.0).act(10.2, 13.0, 'talk', seed=1)
    tb.act(11.3, 13.2, 'hop', h=0.3).act(11.0, 13.2, 'smile', v=1)
    for a, b, s in [(15.0, 16.6, 1), (19.6, 21.0, 3), (22.0, 23.2, 5)]:
        tc.act(a, b, 'talk', seed=s).act(a, b, 'smile', v=0.8)
    for a, b, s in [(17.0, 18.6, 2), (21.0, 22.0, 4)]:
        tb.act(a, b, 'talk', seed=s).act(a, b, 'smile', v=1)
    # the bridge is gone
    tc.act(25.4, 29.6, 'shock', fade=0.15).act(25.5, 29.0, 'mouth', v=0.9)
    tb.act(25.6, 29.8, 'shock', fade=0.15).act(27.0, 28.8, 'talk', seed=7)
    tc.act(25.0, 30.0, 'look', target=(0.5, 11.0, 0.0))
    tb.act(25.0, 30.0, 'look', target=(0.5, 11.0, 0.0))
    # Grandma waves from across the river
    ta.act(30.4, 34.8, 'wave', side='R').act(31.0, 33.6, 'talk', seed=3)
    ta.act(0, 112.0, 'look', target=(0.5, 6.0, 1.5), fade=0.5)
    tc.act(32.2, 35.0, 'wave', side='L')
    tb.act(32.6, 35.0, 'wave', side='R')
    tc.act(30.0, 36.5, 'look', target=(0.5, 18.2, 1.6))
    tb.act(30.0, 36.0, 'look', target=(0.5, 18.2, 1.6))
    # sad Bubu, thinking Chombe, the idea
    tb.act(36.0, 40.6, 'sad').act(36.4, 38.6, 'talk', seed=9)
    tc.act(36.6, 39.6, 'think', side='R')
    tc.act(39.6, 41.4, 'idea', side='R').act(39.8, 41.6, 'talk', seed=11)
    tc.act(41.4, 44.0, 'point', side='R', spread=4).act(41.6, 43.6, 'talk', seed=13)
    tb.act(41.0, 44.0, 'look', target=(14.0, -1.0, 1.0)).act(41.2, 43.8, 'smile', v=1)
    # picking colours
    for k, ct in enumerate(COLOUR_T):
        for tr in (tc, tb):
            tr.act(ct + 0.35, ct + 1.25, 'place', side='R', fade=0.15)
        (tc if k % 2 == 0 else tb).act(ct + 1.2, ct + 1.8, 'smile', v=1)
    tc.act(58.2, 59.8, 'cheer', h=0.25).act(58.0, 59.6, 'talk', seed=15)
    tb.act(58.4, 60.0, 'hop', h=0.3).act(58.4, 60.0, 'smile', v=1)
    # the pile pops out on the bank
    for k in range(12):
        tr = tc if k % 2 == 0 else tb
        t0 = 64.8 + 0.2 * k
        tr.act(t0, t0 + 0.35, 'place', side='R' if k % 4 < 2 else 'L', fade=0.1)
    tb.act(67.2, 69.4, 'hop', h=0.22).act(67.4, 69.4, 'talk', seed=17).act(67.0, 69.6, 'smile', v=1)
    # Bubu hurries
    for k, ft in enumerate(FAIL_T):
        tb.act(ft - 0.05, ft + 0.45, 'place', side='R' if k % 2 else 'L', fade=0.1)
    tb.act(70.2, 74.6, 'smile', v=1)
    tc.act(71.6, 74.4, 'headshake').act(71.6, 74.6, 'talk', seed=19).act(71.4, 74.6, 'brows', v=-0.8)
    tc.act(72.4, 74.6, 'point', side='L', spread=-6)
    tb.act(76.0, FALL_T, 'wobble', fade=0.15)
    tb.act(FALL_T, 79.0, 'shock', fade=0.1)
    tb.act(78.4, 81.8, 'wobble').act(78.6, 81.4, 'talk', seed=21)
    tc.act(77.4, 78.6, 'shock', fade=0.1)
    tc.act(79.8, 82.4, 'place', side='R').act(79.8, 82.4, 'brows', v=-0.6)
    tb.act(83.2, 84.6, 'shake', fade=0.1)
    tc.act(84.4, 86.0, 'cheer', h=0.12, rate=3).act(84.4, 86.0, 'mouth', v=0.7)
    tb.act(84.6, 86.0, 'cheer', h=0.12, rate=3).act(84.6, 86.0, 'mouth', v=0.7)
    # try again, wisely
    tc.act(86.6, 88.4, 'idea', side='R').act(86.4, 89.6, 'talk', seed=23)
    tc.act(88.6, 91.0, 'point', side='R', spread=-10)
    tb.act(87.4, 90.6, 'nod').act(89.0, 90.8, 'smile', v=1)
    tb.act(86.0, 91.0, 'look', target=(-0.5, 6.4, 1.8))
    # building
    tc.act(PILLAR_T - 0.3, PILLAR_T + 0.6, 'place', side='R')
    tb.act(PILLAR_T - 0.2, PILLAR_T + 0.7, 'place', side='L')
    for k, at in enumerate(ARCH_T):
        (tc if k % 2 == 0 else tb).act(at - 0.05, at + 0.5, 'place', side='R' if k % 2 == 0 else 'L', fade=0.12)
    tc.act(103.4, 104.6, 'cheer', h=0.2).act(103.4, 104.6, 'mouth', v=0.7)
    tb.act(103.6, 104.8, 'cheer', h=0.2).act(103.6, 104.8, 'mouth', v=0.7)
    # crossing: Chombe tests the first block
    tc.act(104.6, 105.3, 'jump', h=0.35, fade=0.05)
    for tr, s in ((tc, 25), (tb, 27)):
        tr.act(106.0, 109.0, 'smile', v=1).act(106.4, 107.6, 'talk', seed=s)
    # hugs and goodbye
    for tr in (tc, tb):
        tr.act(112.2, 115.8, 'hug', fade=0.3)
    ta.act(112.0, 116.0, 'hug', fade=0.3).act(112.4, 114.0, 'talk', seed=29)
    for tr, sd in ((tc, 'L'), (tb, 'R'), (ta, 'R')):
        tr.act(116.8, 120.2, 'wave', side=sd)
    tc.act(117.0, 118.6, 'talk', seed=31)

    # ---------------------------------------------------------------- props
    # colour blocks in the field: two per colour, collected into the kids
    for k, ct in enumerate(COLOUR_T):
        for j, (tr, ch_) in enumerate(((tc, ch), (tb, bu))):
            x, y, *_ = tr.state(ct + 0.4, T_END)
            spot = (x + (0.15 if j else -0.15), y - 0.95, float(w.top(x, y - 0.95)) + 0.25)
            p = Prop(f'col{k}{j}', ROW_COL[k], 0.5, 'glossy')

            def collect(u, t, _c=ch_, _s=spot, _t0=ct + 1.0):
                if t < _t0:
                    return _s, (0, 0, 25 * math.sin(t * 2)), 1.0
                v = min(1.0, (t - _t0) / 0.4)
                tgt = _c.root.matrix_world @ Vector((0, 0, 1.2))
                pos = Vector(_s).lerp(tgt, ss(v)) + Vector((0, 0, 0.5 * math.sin(v * math.pi)))
                return tuple(pos), (0, 0, 360 * v), max(0.001, 1 - v)
            p.seg(ct, ct + 1.4, E.pop(spot)).seg(ct + 0.4, ct + 1.4, collect).seg(ct + 1.4, T_END, E.hide())
            film.props.append(p)
            film.bursts.append(Burst(ct, spot, 'sparkle', seed=k * 2 + j, n=8))
            film.bursts.append(Burst(ct + 1.35, (spot[0], spot[1] + 0.9, spot[2] + 0.9), 'sparkle', seed=50 + k * 2 + j, n=6))
            film.sfx.append((round(ct, 2), 'pop', 0.7))
        film.sfx.append((round(ct + 1.3, 2), f'collect{k}', 0.6))

    # the pile on the bank: 12 small blocks, two layers
    pile = []
    for k in range(12):
        col = ROW_COL[k % 6]
        lay = k // 6
        i = k % 6
        pos = (-3.3 + 0.55 * (i % 3) + 0.27 * lay, 4.7 + 0.55 * (i // 3) + 0.2 * lay, 1.25 + 0.5 * lay)
        p = Prop(f'pile{k}', col, 0.5, 'glossy')
        t0 = 64.8 + 0.2 * k
        p.seg(t0, t0 + 0.4, E.pop(pos))
        pile.append((p, pos, t0))
        film.props.append(p)
        film.sfx.append((round(t0, 2), 'pop', 0.5))

    def take(idx, t_use):
        p, pos, t0 = pile[idx]
        p.seg(t0 + 0.4, t_use, E.still(pos)).seg(t_use, T_END, E.hide())
        return pos

    # Bubu's rushed flat bridge
    fail_rows = []
    for k, ft in enumerate(FAIL_T):
        src = take(6 + k, ft)
        dst = (0.5, 8.5 + k, 0.5)
        ob = row_mesh(f'fail{k}', ROW_COL[k])
        p = Prop(f'fail{k}', ob=ob)

        def throw(u, t, _s=src, _d=dst):
            e = ss(u)
            pos = Vector(_s).lerp(Vector(_d), e) + Vector((0, 0, 1.6 * math.sin(e * math.pi)))
            return tuple(pos), (0, 0, 0), lerp(0.25, 1.0, e)
        p.seg(ft, ft + 0.55, throw).seg(ft + 0.55, 76.0, E.still(dst))
        film.sfx.append((round(ft + 0.55, 2), 'thunk', 0.6))
        if 2 <= k <= 3:
            # the middle wobbles, then everything from row 1 to 4 drops into the river
            def wob(u, t, _d=dst, _k=k):
                a = (t - 76.0) * 1.0
                return (_d[0], _d[1], _d[2] - 0.05 * a), (6 * a * math.sin(t * 24 + _k), 3 * math.sin(t * 19), 0), 1.0
            p.seg(76.0, FALL_T, wob)
        else:
            p.seg(76.0, FALL_T, E.still(dst))
        if 1 <= k <= 4:
            spin = ((-1) ** k * 70, 40 * (k - 2.5), 30)
            p.seg(FALL_T + 0.05 * abs(k - 2.5), T_END,
                  E.ballistic(FALL_T + 0.05 * abs(k - 2.5), dst, (0, (k - 2.5) * 0.4, 0.6), spin=spin, floor=-0.6,
                              sink=2.0))
            film.bursts.append(Burst(FALL_T + 0.3 + 0.05 * abs(k - 2.5), (0.5, dst[1], 0.05), 'splash', seed=70 + k, n=14))
        else:
            # the end rows stay until the pillars come, then pop away
            p.seg(FALL_T, 91.6, E.still(dst)).seg(91.6, 91.9, lambda u, t, _d=dst: (_d, (0, 0, 0), max(0.001, 1 - u))) \
             .seg(91.9, T_END, E.hide())
        fail_rows.append(p)
        film.props.append(p)
    film.bursts.append(Burst(77.9, (0.9, 10.4, 0.05), 'splash', seed=91))
    film.bursts.append(Burst(78.0, (0.9, 10.4, 0.05), 'splash', seed=92, n=20))
    film.sfx += [(76.1, 'creak', 0.7), (76.9, 'creak', 0.7), (77.5, 'whoosh', 0.6), (77.95, 'splash_big', 1.0),
                 (78.1, 'splash', 0.6)]
    # drips when Bubu shakes off
    for k, tt in enumerate((83.3, 83.7, 84.1)):
        film.bursts.append(Burst(tt, (1.1, 6.4, 1.3), 'drips', seed=100 + k))
    film.bursts.append(Burst(82.8, (0.9, 6.8, 1.0), 'drips', seed=105))
    film.sfx += [(82.0, 'splash', 0.5), (83.25, 'shake', 0.8)]

    # pillars rise out of the river under the top of the arch
    pil = Prop('pillar', ob=pillar_mesh('pillar'))
    top = Vector((0.5, 11.0, -0.5))       # final centre (z from -3 to 2)

    def rise(u, t):
        e = ss(u)
        return (top.x, top.y, lerp(-5.6, top.z, e) + 0.06 * math.sin(u * 30) * (1 - u)), (0, 0, 0), 1.0
    pil.seg(PILLAR_T, PILLAR_T + 1.6, rise).seg(PILLAR_T + 1.6, T_END, E.still(tuple(top)))
    film.props.append(pil)
    film.bursts.append(Burst(PILLAR_T + 0.9, (0.5, 11.0, 0.05), 'splash', seed=120))
    film.sfx += [(PILLAR_T + 0.2, 'rumble', 0.7), (PILLAR_T + 0.9, 'splash', 0.6), (PILLAR_T + 1.6, 'thunk', 0.8)]

    # the rainbow arch, row by row
    for k, at in enumerate(ARCH_T):
        src = take(k, at)
        dst = (0.5, 8.5 + k, 0.5 + ARCH[k])
        p = Prop(f'arch{k}', ob=row_mesh(f'arch{k}', ROW_COL[k]))

        def place(u, t, _s=src, _d=dst):
            e = ss(u)
            pos = Vector(_s).lerp(Vector(_d), e) + Vector((0, 0, 1.8 * math.sin(e * math.pi)))
            s = lerp(0.25, 1.0, e)
            if u >= 1:
                s = 1.0
            return tuple(pos), (0, 0, 0), s

        def settle(u, t, _d=dst):
            return _d, (0, 0, 0), 1.0 + 0.12 * math.sin(u * math.pi * 3) * (1 - u)
        p.seg(at, at + 0.6, place).seg(at + 0.6, at + 1.0, settle).seg(at + 1.0, T_END, E.still(dst))
        film.props.append(p)
        film.bursts.append(Burst(at + 0.6, dst, 'sparkle', seed=130 + k, n=12))
        film.sfx.append((round(at + 0.6, 2), f'ding{k}', 0.7))
    for k in range(6):
        film.bursts.append(Burst(103.2 + 0.08 * k, (0.5, 8.5 + k, 1.2 + ARCH[k]), 'sparkle', seed=140 + k, n=10))
    film.sfx.append((103.2, 'sparkle', 0.8))

    # the idea "!" over Chombe
    bang = bang_mark()
    bp = Prop('bang', ob=bang)

    def bang_fn(t0):
        def f(u, t):
            hd = ch.root.matrix_world @ Vector((0, 0, 2.5))
            s = ss(min(1, (t - t0) / 0.25)) * (1 + 0.3 * math.sin(min(1, (t - t0) / 0.4) * math.pi))
            return tuple(hd + Vector((0, 0, 0.08 * math.sin(t * 8)))), (90, 0, math.degrees(ch.root.rotation_euler[2])), max(0.001, s)
        return f
    bp.seg(39.6, 41.6, bang_fn(39.6)).seg(41.6, 86.6, E.hide()).seg(86.6, 88.4, bang_fn(86.6)).seg(88.4, T_END, E.hide())
    film.props.append(bp)
    film.sfx += [(39.6, 'idea', 0.8), (86.6, 'idea', 0.8)]

    film.bursts.append(Burst(113.0, (0.5, 16.6, 2.4), 'hearts', seed=150, n=8))
    film.bursts.append(Burst(116.8, (0.5, 15.5, 1.0), 'confetti', seed=151))
    film.sfx += [(113.0, 'aww', 0.6), (116.8, 'popper', 0.7), (116.9, 'applause_small', 0.5)]

    # ---------------------------------------------------------------- camera
    H = 1.5
    film.shots = [
        Shot('open', 0.0, 7.0, [(0, (-34, -34, 24), (-6, -2, 2), 30), (7.0, (-16, -20, 8.5), (-8, -6, 1.8), 30)],
             fstop=99),
        Shot('door', 7.0, 13.4, [(0, (-6.6, -17.5, 2.0), (-9.2, -7.8, 1.1), 36), (6.4, (-7.0, -16.4, 1.9), (-9.2, -8.6, 1.0), 36)],
             fstop=6.0),
        Shot('walk1', 13.4, 18.8, [(0, (-3.0, -15.5, 1.6), (-7.2, -9.0, 0.9), 32),
                                   (5.4, (4.4, -12.0, 1.8), (-0.6, -6.0, 0.9), 32)], fstop=6.0),
        Shot('walk2', 18.8, 24.8, [(0, (0.5, 7.4, 1.4), (0.4, -2.0, 1.0), 40), (6.0, (0.5, 9.8, 1.5), (0.4, 3.0, 1.0), 40)],
             fstop=4.5),
        Shot('gone', 24.8, 27.2, [(0, (0.5, -0.4, 3.0), (0.5, 11.0, 0.4), 28), (2.4, (0.5, 0.6, 2.8), (0.5, 11.0, 0.4), 28)],
             fstop=99),
        Shot('faces', 27.2, 30.2, [(0, (0.5, 10.6, 1.8), (0.4, 5.8, 1.5), 40), (3.0, (0.5, 10.1, 1.8), (0.4, 5.8, 1.55), 44)],
             fstop=4.0, focus=(0.4, 5.9, 1.6)),
        Shot('grandma', 30.2, 36.0, [(0, (-5.4, 1.4, 2.0), (1.2, 18.0, 0.6), 50), (5.8, (-5.2, 1.9, 2.0), (1.2, 18.0, 0.6), 54)],
             fstop=5.6, focus=(0.5, 18.2, 1.3)),
        Shot('idea', 36.0, 44.2, [(0, (0.5, 11.6, 1.8), (0.4, 5.8, 1.55), 36), (8.2, (0.6, 11.0, 1.9), (0.5, 5.8, 1.65), 38)],
             fstop=4.5, focus=(0.3, 5.8, 1.6)),
        Shot('run', 44.2, 48.6, [(0, (3.0, 11.0, 4.0), (1.5, 4.0, 1.0), 30), (4.4, (9.0, 8.0, 4.5), (13.0, -0.5, 1.0), 30)],
             fstop=99),
        Shot('field', 48.6, 60.0, [(0, (15.2, -9.6, 2.2), (15.0, -0.6, 0.6), 34), (11.4, (15.0, -8.6, 2.0), (15.0, -0.2, 0.6), 36)],
             fstop=5.0, focus=(15.0, -0.4, 1.0)),
        Shot('back', 60.0, 64.6, [(0, (5.0, -6.0, 3.0), (12.0, -0.5, 1.0), 30), (4.6, (3.0, -3.0, 2.6), (0.4, 5.4, 1.0), 30)],
             fstop=99),
        Shot('pile', 64.6, 70.2, [(0, (1.6, -1.8, 2.0), (-1.4, 5.2, 0.5), 32), (5.6, (2.0, -1.2, 1.9), (-0.8, 5.4, 0.5), 34)],
             fstop=5.6, focus=(-1.6, 5.2, 1.0)),
        Shot('hurry', 70.2, 77.9, [(0, (11.0, 7.0, 3.0), (0.5, 8.8, 0.4), 28), (7.4, (10.4, 8.4, 2.6), (0.5, 9.6, 0.2), 30)],
             fstop=99),
        Shot('splash', 77.9, 80.0, [(0, (8.0, 7.4, 1.4), (0.8, 10.4, -0.8), 32), (2.1, (7.8, 7.8, 1.4), (0.8, 10.2, -0.9), 32)],
             fstop=6.0, shake=0.06),
        Shot('rescue', 80.0, 83.0, [(0, (7.4, 10.4, 2.2), (0.4, 8.6, -0.3), 30), (3.0, (7.2, 9.6, 2.2), (0.5, 8.0, 0.0), 30)],
             fstop=6.0),
        Shot('shake', 83.0, 86.2, [(0, (3.6, 2.6, 1.4), (0.5, 6.5, 0.7), 36), (3.2, (3.4, 2.9, 1.4), (0.4, 6.5, 0.8), 38)],
             fstop=4.0, focus=(0.9, 6.4, 1.3)),
        Shot('again', 86.2, 92.2, [(0, (0.5, 11.8, 1.6), (0.3, 6.4, 1.2), 38), (6.0, (0.5, 11.2, 1.6), (0.3, 6.4, 1.3), 40)],
             fstop=4.5, focus=(0.3, 6.4, 1.6)),
        Shot('build', 92.2, 104.6, [(0, (12.5, 12.4, 3.4), (0.5, 9.8, 0.2), 28), (12.4, (12.0, 9.4, 2.8), (0.5, 10.4, 0.6), 30)],
             fstop=99),
        Shot('cross', 104.6, 110.6, [(0, (11.0, 9.0, 2.4), (0.5, 9.8, 1.4), 32), (6.0, (11.0, 13.0, 2.4), (0.5, 12.6, 1.4), 32)],
             fstop=99),
        Shot('hug', 110.6, 116.6, [(0, (7.4, 19.6, 3.4), (0.4, 16.2, 0.8), 32), (6.0, (7.0, 19.2, 3.3), (0.4, 16.2, 0.8), 36)],
             fstop=5.0, focus=(0.6, 16.4, 1.4)),
        Shot('bye', 116.6, 120.1, [(0, (0.5, 12.0, 3.6), (0.5, 16.4, 0.8), 34), (3.5, (0.5, 6.4, 5.4), (0.5, 15.6, 0.8), 30)],
             fstop=99),
    ]

    for s in film.shots:          # the ground surface is z=1: lift every camera key and focus by one
        s.keys = [(k[0], (k[1][0], k[1][1], k[1][2] + 1.0), (k[2][0], k[2][1], k[2][2] + 1.0)) + tuple(k[3:])
                  for k in s.keys]
        if s.focus:
            s.focus = (s.focus[0], s.focus[1], s.focus[2] + 1.0)

    # ---------------------------------------------------------------- sound and words
    film.music = [(0, 13.4, 'open'), (13.4, 24.8, 'walk'), (24.8, 30.2, 'oops'), (30.2, 44.2, 'tender'),
                  (44.2, 64.6, 'play'), (64.6, 76.0, 'busy'), (76.0, 86.2, 'comic'), (86.2, 104.6, 'build'),
                  (104.6, 120.0, 'happy')]
    film.sfx += [(8.2, 'door', 0.6), (25.4, 'gasp', 0.7), (110.0, 'grandma_hi', 0.5)]
    film.narr = [
        (1.0, 'ጮምቤና ቡቡ የቅርብ ጓደኛሞች ናቸው።'),
        (8.6, 'ዛሬ አያት አያትን ሊጠይቁ ወንዙን ተሻግረው ይሄዳሉ።'),
        (15.4, 'በመንገዳቸው እየተጫወቱ፣ እየሳቁ ሄዱ።'),
        (25.6, 'ወይኔ! ትላንት የጣለው ዝናብ ድልድዩን ወስዶታል።'),
        (30.6, 'አያት ከወንዙ ማዶ እጇን እያወዛወዘች ትጠብቃቸዋለች።'),
        (36.4, 'ቡቡ አዘነ። ጮምቤ ግን አሰበ... ሃሳብ መጣለት!'),
        (44.4, 'የቀስተ ደመና ጡቦችን ለመሰብሰብ ወደ አበባው ሜዳ ሮጡ።'),
        (COLOUR_T[0] + 1.0, 'ቀይ!'), (COLOUR_T[1] + 1.0, 'ብርቱካናማ!'), (COLOUR_T[2] + 1.0, 'ቢጫ!'),
        (COLOUR_T[3] + 1.0, 'አረንጓዴ!'), (COLOUR_T[4] + 1.0, 'ሰማያዊ!'), (COLOUR_T[5] + 1.0, 'ሐምራዊ!'),
        (64.8, 'ብዙ ጡቦች ሰበሰቡ።'),
        (70.4, 'ቡቡ ግን ቸኮለ። መሠረት ሳይሠራ ድልድዩን በፍጥነት ዘረጋው።'),
        (77.8, 'ቁፍ! ቡቡ ውሃው ውስጥ ወደቀ!'),
        (80.4, 'ጮምቤ እጁን ዘረጋለት።'),
        (86.6, '"እንደገና እንሞክር፤ በዚህ ጊዜ በጥበብ!"'),
        (92.4, 'መጀመሪያ ጠንካራ ምሰሶ፣ ከዚያ ቀለም በቀለም...'),
        (104.8, 'ቀስተ ደመና ድልድይ! ጠንካራ ነው!'),
        (112.4, 'አያት በደስታ አቀፈቻቸው።'),
        (116.9, 'ብንወድቅም፣ በጥበብ እንደገና እንሞክራለን!'),
    ]
    film.cards = [(1.2, 6.4, 'title', 'ቀስተ ደመና ድልድይ'), (117.2, 120.0, 'end', 'ጮምቤ ልጆች')]
    return film


if __name__ == '__main__':
    E.main(build)
