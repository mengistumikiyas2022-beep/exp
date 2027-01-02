"""The world for option B, "The Rainbow Tower": an obstacle course of floating blocks above the clouds.

The course runs north (+y) and climbs. Floor 1 red stepping pads, floor 2 an orange moving platform,
floor 3 yellow vanishing pads over a soft cloud, floor 4 a green trampoline, floor 5 a blue spinning bar,
then purple steps to the top, where a golden star waits under a block rainbow.
All numbers here are shared with film_b.py.
"""
import math

import numpy as np

import blocks as B
import world as W

X0, Y0, Z0 = -34, -18, -8

ISLAND = dict(x=(-6, 6), y=(-12, 4), top=1)
RED_PADS = [(5.0, 2), (8.0, 3), (11.0, 4), (14.0, 5)]        # (centre y, top z); 4 wide, 2 deep
L1 = dict(x=(-3, 3), y=(16, 22), top=5)
PLAT = dict(near=24.5, far=29.5, top=5, w=4, d=3)            # moving platform
L2 = dict(x=(-3, 3), y=(32, 38), top=6)
YEL_PADS = [(40.0, 7), (43.0, 8), (46.0, 9)]
CLOUD = dict(x=(-4, 4), y=(38, 48), top=3)
L3 = dict(x=(-3, 3), y=(48, 55), top=9)
TRAMP = dict(y=52.0, top=10)
L4 = dict(x=(-4, 4), y=(56, 66), top=14)
PIVOT = (0.0, 61.0)
STAIRS = [(66.5, 15), (67.5, 16)]
TOP = dict(x=(-4, 4), y=(68, 77), top=17)
STAR = (0.0, 72.0, 19.6)


def island(w, xs, ys, top, depth=4, seed=0, grass=True, surface=None):
    """A floating island: grass (or a surface block) on top, dirt, then stone that tapers underneath."""
    r = np.random.default_rng(seed)
    x0, x1 = xs
    y0, y1 = ys
    for k in range(depth):
        z = top - 1 - k
        shrink = k if k > 0 else 0
        for x in range(x0 + shrink, x1 - shrink):
            for y in range(y0 + shrink, y1 - shrink):
                if k >= 2 and r.random() < 0.18:
                    continue
                if k == 0:
                    b = surface if surface is not None else (B.GRASS if grass else B.STONE)
                elif k == 1:
                    b = B.DIRT
                else:
                    b = B.STONE
                w.set(x + 0.5, y + 0.5, z + 0.5, b)


def pad(w, yc, top, block, wid=4, dep=2):
    for x in range(-wid // 2, wid // 2):
        for y in range(int(yc - dep / 2), int(yc + dep / 2)):
            w.set(x + 0.5, y + 0.5, top - 0.5, block)


def rainbow_arch(name, yc=76.5, zc=17, r_in=4.6, cell=0.5):
    """A block rainbow standing on the top platform, as its own mesh of half-size blocks: six bands, red outside."""
    n = int((r_in + 6 * cell) / cell) + 1
    v = np.zeros((2 * n, 1, n), np.int16)
    for ix in range(2 * n):
        for iz in range(n):
            px, pz = (ix - n + 0.5) * cell, (iz + 0.5) * cell
            rr = math.hypot(px, pz)
            band = 5 - int((rr - r_in) / cell)
            if 0 <= band < 6 and rr >= r_in:
                v[ix, 0, iz] = B.RAINBOW[band]
    ob = B.mesh_voxels(name, v, origin=(-n * cell, yc - cell / 2, zc), size=cell)
    ob.data.materials.append(B.atlas_material('glossy'))
    return ob


def build(seed=4):
    w = W.World(68, 104, 40, (X0, Y0, Z0))
    island(w, ISLAND['x'], ISLAND['y'], ISLAND['top'], depth=5, seed=1)
    for (yc, top) in RED_PADS:
        pad(w, yc, top, B.RED)
    island(w, L1['x'], L1['y'], L1['top'], depth=3, seed=2, surface=B.RED)
    island(w, L2['x'], L2['y'], L2['top'], depth=3, seed=3, surface=B.ORANGE)
    # the soft cloud under the vanishing pads
    for x in range(CLOUD['x'][0], CLOUD['x'][1]):
        for y in range(CLOUD['y'][0], CLOUD['y'][1]):
            d = ((x + 0.5) / 4.6) ** 2 + ((y + 0.5 - 43) / 5.6) ** 2
            if d < 1.0:
                w.set(x + 0.5, y + 0.5, CLOUD['top'] - 0.5, B.CLOUD)
                if d < 0.45:
                    w.set(x + 0.5, y + 0.5, CLOUD['top'] - 1.5, B.CLOUD)
    island(w, L3['x'], L3['y'], L3['top'], depth=3, seed=4, surface=B.YELLOW)
    island(w, L4['x'], L4['y'], L4['top'], depth=4, seed=5, surface=B.GREEN)
    # the spinning bar's post
    w.set(PIVOT[0] + 0.5 - 0.5, PIVOT[1] + 0.5 - 0.5, L4['top'] + 0.5, B.BLUE)
    for (yc, top) in STAIRS:
        for x in range(-2, 2):
            w.set(x + 0.5, yc, top - 0.5, B.PURPLE)
    island(w, TOP['x'], TOP['y'], TOP['top'], depth=4, seed=6, surface=B.WHITE)
    for x in range(TOP['x'][0], TOP['x'][1]):            # purple trim around the top
        w.set(x + 0.5, TOP['y'][0] + 0.5, TOP['top'] - 0.5, B.PURPLE)
        w.set(x + 0.5, TOP['y'][1] - 0.5, TOP['top'] - 0.5, B.PURPLE)
    for y in range(TOP['y'][0], TOP['y'][1]):
        w.set(TOP['x'][0] + 0.5, y + 0.5, TOP['top'] - 0.5, B.PURPLE)
        w.set(TOP['x'][1] - 0.5, y + 0.5, TOP['top'] - 0.5, B.PURPLE)
    # floating islands around the course, for depth
    for k, (xs, ys, top) in enumerate([((-22, -14), (2, 10), 3), ((14, 22), (22, 30), 7), ((-24, -15), (44, 52), 11),
                                       ((15, 24), (60, 68), 16), ((-20, -12), (72, 80), 20), ((18, 26), (-6, 2), 0)]):
        island(w, xs, ys, top, depth=4, seed=20 + k)
        W.round_tree(w, (xs[0] + xs[1]) / 2, (ys[0] + ys[1]) / 2, seed=30 + k)
    # a tree and a little sign-post on the start island
    W.round_tree(w, -3.5, -8.5, seed=40)
    return w


def decorate(w, seed=6):
    def avoid(x, y):
        return abs(x) < 3.2 and y > -9
    return W.flowers(w, 160, (X0 + 2, X0 + w.X - 2, Y0 + 2, Y0 + w.Y - 2), seed=seed, avoid=avoid)


def plat_centre(t, t_ref=24.0, period=8.0):
    """y of the moving platform's centre: rests near 1.6 s, glides far 2.4 s, rests 1.6 s, glides back 2.4 s."""
    u = ((t - t_ref) % period) / period
    n, f = PLAT['near'], PLAT['far']

    def sm(e):
        return e * e * (3 - 2 * e)
    if u < 0.2:
        return n
    if u < 0.5:
        return n + (f - n) * sm((u - 0.2) / 0.3)
    if u < 0.7:
        return f
    return f + (n - f) * sm((u - 0.7) / 0.3)
