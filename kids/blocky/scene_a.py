"""The world for option A, "The Rainbow Bridge": Chombe and Bubu's meadow, the river that washed the
old bridge away, the rainbow-flower field where they find coloured blocks, and Grandma Ayat's tukul."""
import math

import numpy as np

import blocks as B
import world as W

X0, Y0, Z0 = -48, -24, -8
RIVER = (8.0, 14.0)        # y range of the river (water), banks at y=7 and y=15
BANK_N = RIVER[1]
BANK_S = RIVER[0]
WATER_TOP = -0.9


def ground_h(x, y, hn):
    i, j = int(x - X0), int(y - Y0)
    base = 1.2 * (hn[i, j] - 0.5) * 4
    # flatter where the story happens
    near = math.exp(-((x - 0) ** 2) / 260.0) * math.exp(-((y - 11) ** 2) / 300.0)
    base *= (1 - 0.85 * near)
    # rise toward the far hills
    base += max(0.0, (y - 32) * 0.35) + max(0.0, (-y - 14) * 0.3) + max(0.0, abs(x) - 30) * 0.3
    return int(round(base))


def build(seed=3):
    w = W.World(96, 76, 30, (X0, Y0, Z0))
    hn = W.smooth_noise((96, 76), 18, seed)
    for i in range(w.X):
        for j in range(w.Y):
            x, y = i + X0 + 0.5, j + Y0 + 0.5
            h = ground_h(x, y, hn)
            in_river = RIVER[0] <= y < RIVER[1]
            if in_river:
                bed = -3 if RIVER[0] + 1 <= y < RIVER[1] - 1 else -2
                for z in range(Z0, bed):
                    w.vox[i, j, z - Z0] = B.STONE if z < bed - 2 else B.SAND
                for z in range(bed, 0 - 1 + 1):
                    w.vox[i, j, z - Z0] = B.WATER
                continue
            for z in range(Z0, h + 1):
                k = z - Z0
                if z == h:
                    w.vox[i, j, k] = B.GRASS
                elif z >= h - 2:
                    w.vox[i, j, k] = B.DIRT
                else:
                    w.vox[i, j, k] = B.STONE
            # sandy lip along the banks
            if (RIVER[0] - 1 <= y < RIVER[0]) or (RIVER[1] <= y < RIVER[1] + 1):
                w.vox[i, j, h - Z0] = B.SAND
    # water surface level: fill up to z=-1 (top face at 0 minus a lip)
    # the broken old bridge: two plank stubs on each bank
    for x in (-1, 0, 1):
        w.set(x + 0.5, RIVER[0] - 1.5, 0.5, B.PLANK)
        w.set(x + 0.5, RIVER[0] - 0.5, 0.5, B.PLANK)
        w.set(x + 0.5, RIVER[1] + 0.5, 0.5, B.PLANK)
        w.set(x + 0.5, RIVER[1] + 1.5, 0.5, B.PLANK)
    # level ground around the house, the path and the flower field (top surface at z=1)
    for i in range(w.X):
        for j in range(w.Y):
            x, y = i + X0 + 0.5, j + Y0 + 0.5
            if (-15 < x < 5 and -23 < y < RIVER[0] - 1) or (8 < x < 22 and -9 < y < 5):
                col = w.vox[i, j]
                col[0 - Z0 + 1:] = B.AIR
                col[0 - Z0] = B.GRASS
                col[0 - Z0 - 2:0 - Z0] = B.DIRT
    # make sure the path area is level grass at z=0 top (surface 1.0)
    for i in range(w.X):
        for j in range(w.Y):
            x, y = i + X0 + 0.5, j + Y0 + 0.5
            if abs(x) < 3.5 and (-6 < y < RIVER[0] - 2 or RIVER[1] + 2 < y < 30):
                col = w.vox[i, j]
                col[0 - Z0 + 1:] = np.where(np.isin(col[0 - Z0 + 1:], [B.GRASS, B.DIRT, B.STONE]), B.AIR, col[0 - Z0 + 1:])
                col[0 - Z0] = B.GRASS
                col[0 - Z0 - 1] = B.DIRT
    # a dirt path
    for y in list(range(-6, int(RIVER[0]) - 1)) + list(range(int(RIVER[1]) + 2, 27)):
        for x in (-1, 0):
            if w.vox[x - X0, y - Y0, 0 - Z0] == B.GRASS:
                w.vox[x - X0, y - Y0, 0 - Z0] = B.DIRT
    # home side: Chombe's little house (plank walls, lamp) on the left
    hx, hy = -9, -4
    w.fill(hx - 3, hx + 4, hy - 3, hy + 3, 1, 4, B.PLANK)
    w.fill(hx - 2, hx + 3, hy - 2, hy + 2, 1, 4, B.AIR)
    w.fill(hx - 1, hx + 1, hy - 3, hy - 2, 1, 4, B.AIR)          # door
    for k in range(3):
        w.fill(hx - 4 + k, hx + 5 - k, hy - 4, hy + 4, 4 + k, 5 + k, B.RED if k % 2 == 0 else B.ORANGE)
    w.set(hx + 2.5, hy - 2.5, 2.5, B.LAMP)
    # Grandma's tukul across the river
    W.tukul(w, 2, 24, r=3, door_dir=(0, -1))
    # trees
    for k, (x, y, s) in enumerate([(-16, 2, 1.2), (27, -15, 1.0), (-22, 22, 1.4), (16, 26, 1.1), (24, 4, 0.9),
                                   (-28, -10, 1.0), (30, 30, 1.3), (-34, 30, 1.2)]):
        W.acacia(w, x, y, s, seed=k)
    for k, (x, y) in enumerate([(9, 22), (-7, 28), (-30, 4)]):
        W.round_tree(w, x, y, seed=10 + k)
    # the rainbow flower field (east, home side): a patch of coloured blocks among flowers
    return w


FIELD = (12.0, 22.0, -6.0, 3.0)   # x0, x1, y0, y1 on the home side


def decorate(w, seed=5):
    def avoid(x, y):
        return (abs(x) < 4 and y < 30) or (-15 < x < 5 and y < -10.5) or (8 < x < 22 and y < -2.5) \
            or (-4 < x < 6 and 6 < y < 17)
    obs = W.flowers(w, 900, (X0 + 2, X0 + w.X - 2, Y0 + 2, Y0 + w.Y - 2), seed=seed, avoid=avoid)
    return obs
