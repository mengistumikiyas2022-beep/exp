"""The world for option C, "አንበሳውና አይጧ / The Lion and the Mouse": a green highland savanna with flat-topped
acacias, rocks and wildflowers. Grandma Ayat's tukul sits at the south-west corner, where she tells the
story to Chombe and Bubu. The lion sleeps under the big acacia (LION_TREE); days later he is caught by a
net hanging in the second acacia (TRAP_TREE). All numbers here are shared with film_c.py.
"""
import math

import numpy as np

import blocks as B
import world as W

X0, Y0, Z0 = -44, -34, -8

HOME = (-22.0, -20.0)           # Grandma's stool; the tukul is behind her
TUKUL = (-22, -14)
LION_TREE = (1, 13)             # trunk of the big acacia (it leans one block east halfway up)
LION_SEAT = (0.0, 10.0)         # where the lion sleeps, facing -y
TRAP_TREE = (13, 33)
TRAP_SPOT = (13.5, 30.6)        # where the lion is caught


def ground_h(x, y, hn):
    i, j = int(x - X0), int(y - Y0)
    base = 1.4 * (hn[i, j] - 0.5) * 4
    flat = max(math.exp(-((x - 0) ** 2 + (y - 12) ** 2) / 260.0),
               math.exp(-((x - 12) ** 2 + (y - 30) ** 2) / 200.0),
               math.exp(-((x + 22) ** 2 + (y + 18) ** 2) / 120.0),
               math.exp(-((x - 4) ** 2) / 120.0) * (1 if -6 < y < 44 else 0))
    base *= (1 - 0.95 * flat)
    base += max(0.0, (y - 48) * 0.6) + max(0.0, (abs(x) - 32) * 0.5)
    return int(round(base))


def build(seed=7):
    w = W.World(88, 96, 40, (X0, Y0, Z0))
    hn = W.smooth_noise((88, 96), 16, seed)
    for i in range(w.X):
        for j in range(w.Y):
            x, y = i + X0 + 0.5, j + Y0 + 0.5
            h = ground_h(x, y, hn)
            for z in range(Z0, h + 1):
                k = z - Z0
                w.vox[i, j, k] = B.GRASS if z == h else (B.DIRT if z >= h - 2 else B.STONE)
    # level the story places at top z = 1
    def level(x0, x1, y0, y1):
        for x in range(x0, x1):
            for y in range(y0, y1):
                i, j = x - X0, y - Y0
                col = w.vox[i, j]
                col[0 - Z0 + 1:] = B.AIR
                col[0 - Z0] = B.GRASS
                col[0 - Z0 - 2:0 - Z0] = B.DIRT
    level(-12, 12, 0, 22)
    level(4, 22, 22, 40)
    level(-30, -14, -26, -8)
    level(-14, 6, -14, 0)
    # a dusty path from the big acacia to the trap tree
    for k in range(40):
        u = k / 39
        px, py = lerp(1, 13, u), lerp(8, 29, u)
        for dx in (-1, 0):
            i, j = int(math.floor(px + dx - X0)), int(math.floor(py - Y0))
            if w.vox[i, j, 0 - Z0] == B.GRASS:
                w.vox[i, j, 0 - Z0] = B.SAND
    # trees
    W.acacia(w, *LION_TREE, s=1.6, seed=1)
    W.acacia(w, *TRAP_TREE, s=1.2, seed=2)
    for k, (x, y, s) in enumerate([(-18, 8, 1.0), (24, 6, 1.3), (-30, 26, 1.4), (30, 40, 1.1), (-8, 38, 1.0),
                                   (26, -18, 1.2), (-36, -2, 1.0), (8, -24, 0.9)]):
        W.acacia(w, x, y, s, seed=10 + k)
    for k, (x, y) in enumerate([(-28, -22), (-14, -24), (18, 18), (-10, 24)]):
        W.round_tree(w, x, y, seed=20 + k)
    # rocks
    r = np.random.default_rng(seed)
    for (x, y, n) in [(-5, 3, 4), (-8, 15, 3), (18, 26, 3), (8, 38, 4), (-16, -4, 3), (20, 12, 2)]:
        z0 = w.top(x, y)
        for _ in range(n):
            dx, dy = r.integers(-1, 2), r.integers(-1, 2)
            zz = w.top(x + dx, y + dy)
            if zz - z0 < 2:
                w.set(x + dx + 0.5, y + dy + 0.5, zz + 0.5, B.COBBLE if r.random() < 0.5 else B.STONE)
    W.tukul(w, *TUKUL, r=3, door_dir=(0, -1))
    # a low fence of logs around Grandma's yard
    for x in range(-30, -14):
        if x % 2 == 0:
            w.set(x + 0.5, -26.5, 1.5, B.LOG)
    return w


def lerp(a, b, u):
    return a + (b - a) * u


def decorate(w, seed=8):
    def avoid(x, y):
        return (math.hypot(x - LION_SEAT[0], y - LION_SEAT[1]) < 4.5 or math.hypot(x - TRAP_SPOT[0], y - TRAP_SPOT[1]) < 4
                or (-27 < x < -17 and -24 < y < -16) or math.hypot(x + 5, y - 19) < 2.6 or math.hypot(x - 5.6, y - 2.6) < 2.2)
    return W.flowers(w, 1100, (X0 + 2, X0 + w.X - 2, Y0 + 2, Y0 + w.Y - 2), seed=seed, avoid=avoid)
