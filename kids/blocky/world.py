"""World builders for Chombe's Block World: highland meadow with a river, acacia trees, round tukul huts,
flowers and drifting block clouds."""
import math

import bpy
import numpy as np

import blocks as B


def smooth_noise(shape, scale, seed, octaves=3):
    r = np.random.default_rng(seed)
    out = np.zeros(shape, np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        g = r.random((shape[0] // s + 3, shape[1] // s + 3)).astype(np.float32)
        yy = np.arange(shape[0]) / s
        xx = np.arange(shape[1]) / s
        y0, x0 = yy.astype(int), xx.astype(int)
        fy, fx = (yy - y0)[:, None], (xx - x0)[None, :]
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        a = g[y0][:, x0]; b = g[y0][:, x0 + 1]; c = g[y0 + 1][:, x0]; d = g[y0 + 1][:, x0 + 1]
        out += amp * ((a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy)
        tot += amp
        amp *= 0.5
    return out / tot


class World:
    """vox[x, y, z]; world coords: block (i,j,k) spans [i+ox, i+ox+1] etc."""

    def __init__(self, X, Y, Z, origin):
        self.vox = np.zeros((X, Y, Z), np.int16)
        self.ox, self.oy, self.oz = origin
        self.X, self.Y, self.Z = X, Y, Z
        self.flowers = []

    def idx(self, x, y):
        return int(math.floor(x - self.ox)), int(math.floor(y - self.oy))

    def top(self, x, y):
        """Height (world z) of the walkable surface at world (x, y)."""
        i, j = self.idx(x, y)
        i = min(max(i, 0), self.X - 1); j = min(max(j, 0), self.Y - 1)
        col = self.vox[i, j]
        nz = np.nonzero((col != B.AIR) & (col != B.WATER) & (col != B.LEAF))[0]
        return (nz.max() + 1 + self.oz) if len(nz) else self.oz

    def set(self, x, y, z, b):
        i, j = self.idx(x, y)
        k = int(math.floor(z - self.oz))
        if 0 <= i < self.X and 0 <= j < self.Y and 0 <= k < self.Z:
            self.vox[i, j, k] = b

    def fill(self, x0, x1, y0, y1, z0, z1, b):
        for x in range(int(x0), int(x1)):
            for y in range(int(y0), int(y1)):
                for z in range(int(z0), int(z1)):
                    self.set(x + 0.5, y + 0.5, z + 0.5, b)

    def build_mesh(self, name='World'):
        ob = B.mesh_voxels(name, self.vox, (self.ox, self.oy, self.oz))
        ob.data.materials.append(B.atlas_material('solid'))
        # lamps glow
        if (self.vox == B.LAMP).any():
            v = np.where(self.vox == B.LAMP, B.LAMP, 0).astype(np.int16)
            lo = B.mesh_voxels(name + '_lamps', v, (self.ox, self.oy, self.oz))
            lo.data.materials.append(B.atlas_material('lamp'))
        if (self.vox == B.WATER).any():
            wo = B.mesh_voxels(name + '_water', self.vox, (self.ox, self.oy, self.oz), water=True)
            wo.data.materials.append(water_material())
            self.water_obj = wo
        return ob


_WM = {}


def water_material():
    if 'w' in _WM:
        return _WM['w']
    m = bpy.data.materials.new('Water')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.30, 0.66, 0.92, 1)
    b.inputs['Roughness'].default_value = 0.05
    b.inputs['Transmission Weight'].default_value = 0.9
    b.inputs['IOR'].default_value = 1.33
    out = N['Material Output']
    # small moving ripples (W is animated per frame via the node's 'W' input)
    tc = N.new('ShaderNodeTexCoord')
    nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.name = 'Ripple'
    nz.inputs['Scale'].default_value = 1.6
    nz.inputs['Detail'].default_value = 2.0
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25; bp.inputs['Distance'].default_value = 0.05
    L.new(nz.outputs['Fac'], bp.inputs['Height'])
    L.new(bp.outputs['Normal'], b.inputs['Normal'])
    # absorb a little blue with depth
    vol = N.new('ShaderNodeVolumeAbsorption')
    vol.inputs['Color'].default_value = (0.35, 0.75, 0.95, 1)
    vol.inputs['Density'].default_value = 0.25
    L.new(vol.outputs[0], out.inputs['Volume'])
    _WM['w'] = m
    return m


def set_water_time(t):
    m = _WM.get('w')
    if m:
        m.node_tree.nodes['Ripple'].inputs['W'].default_value = t * 0.35


# ---------------------------------------------------------------- features
def acacia(w, x, y, s=1.0, seed=0):
    """Flat-topped acacia: a leaning trunk that forks, under a wide thin canopy."""
    r = np.random.default_rng(seed)
    z0 = w.top(x, y)
    h = int(4 + 2 * s)
    cx, cy = x, y
    for k in range(h):
        w.set(cx, cy, z0 + k + 0.5, B.LOG)
        if k == h // 2:
            cx += 1
    for dx in (-1, 1):
        w.set(cx + dx, cy, z0 + h + 0.5, B.LOG)
    R = int(3 + 1.5 * s)
    top = z0 + h + 1
    for i in range(-R - 1, R + 2):
        for j in range(-R, R + 1):
            d = (i / (R + 0.8)) ** 2 + (j / (R * 0.8 + 0.5)) ** 2
            if d <= 1.0 and r.random() > 0.05:
                w.set(cx + i, cy + j, top + 0.5, B.LEAF)
            if d <= 0.45:
                w.set(cx + i, cy + j, top + 1.5, B.LEAF)


def round_tree(w, x, y, seed=0):
    r = np.random.default_rng(seed)
    z0 = w.top(x, y)
    for k in range(4):
        w.set(x, y, z0 + k + 0.5, B.LOG)
    for i in range(-2, 3):
        for j in range(-2, 3):
            for k in range(3, 6):
                if abs(i) + abs(j) + max(0, k - 4) * 2 <= 3 and r.random() > 0.08:
                    w.set(x + i, y + j, z0 + k + 0.5, B.LEAF)


def tukul(w, x, y, r=3, door_dir=(0, -1)):
    """A round hut: mud walls in a ring, a stepped thatch cone, a plank door gap facing door_dir."""
    z0 = w.top(x, y)
    for i in range(-r - 1, r + 2):
        for j in range(-r - 1, r + 2):
            d = math.hypot(i, j)
            if r - 0.6 <= d <= r + 0.4:
                door = (i * door_dir[0] + j * door_dir[1]) > r - 0.9 and abs(i * door_dir[1] - j * door_dir[0]) < 1.0
                for k in range(3):
                    if door and k < 2:
                        continue
                    w.set(x + i, y + j, z0 + k + 0.5, B.MUD)
            if d <= r:
                w.set(x + i, y + j, z0 - 0.5, B.PLANK)
    # thatch cone
    for k in range(r + 2):
        rr = r + 1.2 - k * 1.0
        for i in range(-r - 2, r + 3):
            for j in range(-r - 2, r + 3):
                d = math.hypot(i, j)
                if rr - 1.0 <= d <= rr + 0.3 or (k == r + 1 and d <= 0.6):
                    w.set(x + i, y + j, z0 + 3 + k + 0.5, B.THATCH)
    # a little finial on top
    w.set(x, y, z0 + 3 + r + 2.5, B.LOG)


def flower_material(name, petal, center=(0.98, 0.82, 0.25)):
    from PIL import Image  # noqa
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']
    T = B.T
    img = np.zeros((T, T, 4), np.float32)
    # stem
    img[0:9, 7:9] = (0.20, 0.55, 0.20, 1)
    img[4:6, 9:11] = (0.25, 0.62, 0.24, 1)
    img[5:7, 5:7] = (0.25, 0.62, 0.24, 1)
    # petals (rows counted from the bottom)
    for (yy, xx) in [(12, 6), (12, 9), (10, 5), (10, 10), (14, 7), (14, 8), (13, 5), (13, 10), (11, 6), (11, 9),
                     (9, 7), (9, 8), (12, 4), (12, 11)]:
        img[yy, xx] = (*petal, 1)
    img[11:13, 7:9] = (*center, 1)
    im = bpy.data.images.new(name, T, T, alpha=True)
    im.pixels.foreach_set(img.ravel())
    im.pack()
    tex = N.new('ShaderNodeTexImage'); tex.image = im; tex.interpolation = 'Closest'
    L.new(tex.outputs['Color'], b.inputs['Base Color'])
    L.new(tex.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.7
    m.blend_method = 'CLIP' if hasattr(m, 'blend_method') else None
    return m


def flowers(w, n, region, seed=0, avoid=None):
    """Cross-plane flowers scattered on grass. One joined mesh per colour."""
    r = np.random.default_rng(seed)
    cols = [('Fl_red', (0.95, 0.25, 0.28)), ('Fl_yel', (0.99, 0.85, 0.22)), ('Fl_wht', (0.98, 0.97, 0.94)),
            ('Fl_pur', (0.66, 0.40, 0.92)), ('Fl_blu', (0.35, 0.60, 0.98))]
    per = {c[0]: [] for c in cols}
    x0, x1, y0, y1 = region
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        i, j = w.idx(x, y)
        if not (0 <= i < w.X and 0 <= j < w.Y):
            continue
        k = int(w.top(x, y) - w.oz) - 1
        if k < 0 or w.vox[i, j, k] != B.GRASS or (k + 1 < w.Z and w.vox[i, j, k + 1] != B.AIR):
            continue
        if avoid and avoid(x, y):
            continue
        cx, cy = math.floor(x) + 0.5, math.floor(y) + 0.5
        per[cols[r.integers(len(cols))][0]].append((cx, cy, w.top(x, y), r.uniform(0.55, 0.8)))
    obs = []
    for name, col in cols:
        pts = per[name]
        if not pts:
            continue
        verts, faces, uvs = [], [], []
        for cx, cy, z, s in pts:
            for a in (math.pi / 4, -math.pi / 4):
                dx, dy = math.cos(a) * 0.5 * s, math.sin(a) * 0.5 * s
                b0 = len(verts)
                verts += [(cx - dx, cy - dy, z), (cx + dx, cy + dy, z), (cx + dx, cy + dy, z + s), (cx - dx, cy - dy, z + s)]
                faces.append((b0, b0 + 1, b0 + 2, b0 + 3))
                uvs += [(0, 0), (1, 0), (1, 1), (0, 1)]
        me = bpy.data.meshes.new(name)
        me.from_pydata(verts, [], faces)
        uv = me.uv_layers.new(name='UV')
        uv.data.foreach_set('uv', [c for p in uvs for c in p])
        me.update()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        ob.data.materials.append(flower_material(name, col))
        obs.append(ob)
    return obs


def block_clouds(n, area, z, seed=0):
    r = np.random.default_rng(seed)
    m = B.flat_material('CloudMat', (1.0, 1.0, 1.0), rough=0.9)
    obs = []
    for c in range(n):
        v = np.zeros((14, 9, 2), np.int16)
        for i in range(14):
            for j in range(9):
                d = ((i - 6.5) / 7) ** 2 + ((j - 4) / 4.5) ** 2 + r.uniform(-0.15, 0.15)
                if d < 1:
                    v[i, j, 0] = B.CLOUD
                if d < 0.4:
                    v[i, j, 1] = B.CLOUD
        x, y = r.uniform(area[0], area[1]), r.uniform(area[2], area[3])
        ob = B.mesh_voxels(f'Cloud{c}', v, (0, 0, 0), size=1.6)
        ob.data.materials.append(m)
        ob.location = (x, y, z + r.uniform(-3, 3))
        obs.append(ob)
    return obs
