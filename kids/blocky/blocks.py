"""Chombe's Block World: an original voxel look made with code.

Our own pixel textures (warm Ethiopian red earth, teal-green grass with tiny flowers, acacia blocks,
rainbow blocks), a face-culled voxel mesher, a soft sky and sun. No assets from any game.
"""
import math
import os

import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
T = 16                       # texels per tile
GRID = 8                     # tiles per atlas row
ATLAS_PX = T * GRID

# ---------------------------------------------------------------- block ids
AIR, GRASS, DIRT, STONE, SAND, LOG, PLANK, LEAF, WATER, COBBLE = range(10)
RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, WHITE, LAMP, THATCH, MUD, PINK, CLOUD = range(10, 22)
RAINBOW = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
TRANSPARENT = {AIR, WATER}

# tile index per block face: (top, side, bottom)
TILES = {}


def _rng(seed):
    return np.random.default_rng(seed)


def _tile_noise(base, var, seed, speck=None, speck_p=0.0):
    r = _rng(seed)
    base = np.array(base, np.float32)
    n = r.normal(0, 1, (T, T, 1)).astype(np.float32)
    # soften: blend each texel with a 2x2 block for a hand-painted feel
    blk = n.reshape(T // 2, 2, T // 2, 2, 1).mean(axis=(1, 3)).repeat(2, 0).repeat(2, 1)
    n = 0.55 * n + 0.45 * blk
    img = np.clip(base[None, None, :] * (1 + var * n), 0, 1)
    if speck is not None:
        m = r.random((T, T)) < speck_p
        img[m] = np.array(speck, np.float32)
    return img


def _border(img, k=0.82):
    img = img.copy()
    img[0, :] *= 1.06
    img[:, 0] *= 1.04
    img[-1, :] *= k
    img[:, -1] *= k
    return np.clip(img, 0, 1)


def build_tiles():
    tiles = {}
    tiles['grass_top'] = _tile_noise((0.33, 0.66, 0.30), 0.06, 1, (0.40, 0.72, 0.34), 0.05)
    gt = tiles['grass_top']
    # a few white/pink daisy texels
    r = _rng(11)
    for _ in range(3):
        x, y = r.integers(1, T - 1, 2)
        gt[y, x] = (1.0, 0.97, 0.95) if r.random() < 0.6 else (1.0, 0.62, 0.78)
    dirt = _tile_noise((0.64, 0.33, 0.20), 0.08, 2, (0.55, 0.27, 0.17), 0.06)   # red earth
    tiles['dirt'] = dirt
    side = dirt.copy()
    r = _rng(3)
    edge = 7 + (r.random(T) * 3).astype(int)
    for x in range(T):
        side[:edge[x], x] = gt[:edge[x], x] * 0.92
    tiles['grass_side'] = side
    tiles['stone'] = _border(_tile_noise((0.56, 0.56, 0.58), 0.09, 4, (0.44, 0.44, 0.47), 0.08), 0.9)
    tiles['sand'] = _tile_noise((0.92, 0.80, 0.56), 0.05, 5, (0.84, 0.70, 0.46), 0.05)
    # acacia log: bark with vertical grooves; top rings
    bark = _tile_noise((0.42, 0.29, 0.20), 0.10, 6)
    for x in range(0, T, 4):
        bark[:, x] *= 0.75
    tiles['log_side'] = bark
    top = np.zeros((T, T, 3), np.float32)
    yy, xx = np.mgrid[0:T, 0:T]
    rr = np.sqrt((xx - 7.5) ** 2 + (yy - 7.5) ** 2)
    top[:] = (0.78, 0.60, 0.40)
    top[(rr.astype(int) % 3) == 0] = (0.62, 0.45, 0.28)
    top[rr > 6.8] = (0.42, 0.29, 0.20)
    tiles['log_top'] = top
    pl = _tile_noise((0.80, 0.60, 0.38), 0.07, 7)
    for y in (0, 4, 8, 12):
        pl[y, :] *= 0.72
    for y, x in ((1, 5), (5, 11), (9, 3), (13, 9)):
        pl[y:y + 3, x] *= 0.8
    tiles['plank'] = pl
    lf = _tile_noise((0.26, 0.55, 0.22), 0.16, 8, (0.18, 0.40, 0.16), 0.14)
    tiles['leaf'] = lf
    tiles['water'] = _tile_noise((0.22, 0.55, 0.85), 0.05, 9, (0.55, 0.82, 1.0), 0.03)
    cb = _tile_noise((0.60, 0.58, 0.55), 0.06, 10)
    for y in range(0, T, 5):
        cb[y, :] *= 0.7
    for y0 in range(0, T, 5):
        off = (y0 // 5) * 5 % 8
        for x in range(off, T, 8):
            cb[y0:y0 + 5, x] *= 0.7
    tiles['cobble'] = cb
    cols = {
        'red': (0.92, 0.22, 0.24), 'orange': (0.98, 0.55, 0.16), 'yellow': (0.99, 0.84, 0.20),
        'green': (0.30, 0.78, 0.34), 'blue': (0.20, 0.52, 0.95), 'purple': (0.62, 0.36, 0.90),
        'white': (0.95, 0.95, 0.93), 'pink': (0.98, 0.58, 0.75), 'cloud': (1.0, 1.0, 1.0),
    }
    for k, c in cols.items():
        t = _border(_tile_noise(c, 0.035, hash(k) % 1000), 0.86)
        # a soft inner bevel highlight, so a coloured block reads like a toy brick
        t[1:3, 1:-1] = np.clip(t[1:3, 1:-1] * 1.10, 0, 1)
        tiles[k] = t
    lamp = np.ones((T, T, 3), np.float32) * np.array((1.0, 0.86, 0.50), np.float32)
    lamp[0, :] = lamp[-1, :] = lamp[:, 0] = lamp[:, -1] = (0.42, 0.29, 0.20)
    lamp[7:9, :] = lamp[:, 7:9] = (0.42, 0.29, 0.20)
    tiles['lamp'] = lamp
    th = _tile_noise((0.80, 0.66, 0.34), 0.10, 12)
    for x in range(T):
        th[:, x] *= 0.86 + 0.14 * ((x * 7) % 3 == 0)
    for y in range(3, T, 4):
        th[y, :] *= 0.8
    tiles['thatch'] = th
    tiles['mud'] = _tile_noise((0.74, 0.52, 0.34), 0.08, 13, (0.62, 0.42, 0.26), 0.07)
    return tiles


ORDER = ['grass_top', 'grass_side', 'dirt', 'stone', 'sand', 'log_side', 'log_top', 'plank', 'leaf', 'water',
         'cobble', 'red', 'orange', 'yellow', 'green', 'blue', 'purple', 'white', 'lamp', 'thatch', 'mud',
         'pink', 'cloud']
FACE = {
    GRASS: ('grass_top', 'grass_side', 'dirt'), DIRT: ('dirt',) * 3, STONE: ('stone',) * 3, SAND: ('sand',) * 3,
    LOG: ('log_top', 'log_side', 'log_top'), PLANK: ('plank',) * 3, LEAF: ('leaf',) * 3, WATER: ('water',) * 3,
    COBBLE: ('cobble',) * 3, RED: ('red',) * 3, ORANGE: ('orange',) * 3, YELLOW: ('yellow',) * 3,
    GREEN: ('green',) * 3, BLUE: ('blue',) * 3, PURPLE: ('purple',) * 3, WHITE: ('white',) * 3,
    LAMP: ('lamp',) * 3, THATCH: ('thatch',) * 3, MUD: ('mud',) * 3, PINK: ('pink',) * 3, CLOUD: ('cloud',) * 3,
}


def atlas_path():
    p = os.path.join(HERE, '_atlas.png')
    tiles = build_tiles()
    img = np.zeros((ATLAS_PX, ATLAS_PX, 4), np.float32)
    img[..., 3] = 1
    for i, k in enumerate(ORDER):
        gx, gy = i % GRID, i // GRID
        img[gy * T:(gy + 1) * T, gx * T:(gx + 1) * T, :3] = tiles[k]
    from PIL import Image
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(p)
    return p


def tile_uv(name):
    i = ORDER.index(name)
    gx, gy = i % GRID, i // GRID
    pad = 0.02 / GRID
    u0, u1 = gx / GRID + pad, (gx + 1) / GRID - pad
    v1, v0 = 1 - gy / GRID - pad, 1 - (gy + 1) / GRID + pad      # image rows run down
    return u0, v0, u1, v1


# ---------------------------------------------------------------- materials
_MATS = {}


def atlas_material(kind='solid'):
    if kind in _MATS:
        return _MATS[kind]
    m = bpy.data.materials.new('Blocks_' + kind)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']
    tex = N.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(atlas_path(), check_existing=True)
    tex.interpolation = 'Closest'
    L.new(tex.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.78
    b.inputs['Specular IOR Level'].default_value = 0.35
    if kind == 'water':
        b.inputs['Transmission Weight'].default_value = 0.85
        b.inputs['Roughness'].default_value = 0.06
        b.inputs['IOR'].default_value = 1.33
        b.inputs['Alpha'].default_value = 0.92
    if kind == 'lamp':
        L.new(tex.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = 3.0
    if kind == 'glossy':           # obstacle-course toy plastic
        b.inputs['Roughness'].default_value = 0.28
        b.inputs['Specular IOR Level'].default_value = 0.6
        b.inputs['Coat Weight'].default_value = 0.35
    _MATS[kind] = m
    return m


def flat_material(name, color, rough=0.5, emit=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    if coat:
        b.inputs['Coat Weight'].default_value = coat
    if emit:
        b.inputs['Emission Color'].default_value = (*color, 1)
        b.inputs['Emission Strength'].default_value = emit
    return m


# ---------------------------------------------------------------- mesher
_DIRS = [  # normal, 4 corners (unit cube), face kind (0 top, 1 side, 2 bottom)
    ((0, 0, 1), [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 0),
    ((0, 0, -1), [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)], 2),
    ((1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 1),
    ((-1, 0, 0), [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], 1),
    ((0, 1, 0), [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], 1),
    ((0, -1, 0), [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], 1),
]


def mesh_voxels(name, vox, origin=(0, 0, 0), size=1.0, kinds=None, water=False, link=True):
    """vox: int array [X,Y,Z] of block ids. Faces between solid blocks are skipped. Returns the object."""
    X, Y, Z = vox.shape
    pad = np.zeros((X + 2, Y + 2, Z + 2), vox.dtype)
    pad[1:-1, 1:-1, 1:-1] = vox
    verts, faces, uvs, mats = [], [], [], []
    for (nx, ny, nz), corners, fk in _DIRS:
        cur = pad[1:-1, 1:-1, 1:-1]
        nb = pad[1 + nx:X + 1 + nx, 1 + ny:Y + 1 + ny, 1 + nz:Z + 1 + nz]
        if water:
            show = (cur == WATER) & (nb == AIR)
        else:
            show = (cur != AIR) & (cur != WATER) & ((nb == AIR) | (nb == WATER))
            if kinds is not None:
                show &= np.isin(cur, list(kinds))
        idx = np.argwhere(show)
        for x, y, z in idx:
            b = int(cur[x, y, z])
            tn = FACE[b][fk]
            u0, v0, u1, v1 = tile_uv(tn)
            base = len(verts)
            for cx, cy, cz in corners:
                verts.append(((x + cx) * size + origin[0], (y + cy) * size + origin[1],
                              (z + cz - (0.12 if water and nz == 1 else 0)) * size + origin[2]))
            faces.append((base, base + 1, base + 2, base + 3))
            uvs.append(((u0, v0), (u1, v0), (u1, v1), (u0, v1)))
            mats.append(0)
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new(name='UV')
    flat = [c for f in uvs for c in f]
    if flat:
        uvl.data.foreach_set('uv', [v for c in flat for v in c])
    me.update()
    ob = bpy.data.objects.new(name, me)
    if link:
        bpy.context.scene.collection.objects.link(ob)
    return ob


def place_mesh(name, vox, origin, size=1.0, mat='solid'):
    ob = mesh_voxels(name, vox, origin, size)
    ob.data.materials.append(atlas_material(mat))
    return ob


def single_block(name, block, size=1.0, mat='solid'):
    """One block as its own object, origin at its centre (for blocks that pop in, fall or get carried)."""
    v = np.zeros((1, 1, 1), np.int16)
    v[0, 0, 0] = block
    ob = mesh_voxels(name, v, origin=(-size / 2, -size / 2, -size / 2), size=size)
    ob.data.materials.append(atlas_material('lamp' if block == LAMP else mat))
    return ob


# ---------------------------------------------------------------- sky
def sky_world(sun_elev=38.0, sun_rot=40.0, strength=0.7, energy=3.6):
    sc = bpy.context.scene
    w = bpy.data.worlds.new('Sky'); sc.world = w
    w.use_nodes = True
    N, L = w.node_tree.nodes, w.node_tree.links
    bg = N['Background']
    sky = N.new('ShaderNodeTexSky')
    sky.sky_type = 'MULTIPLE_SCATTERING'
    sky.sun_elevation = math.radians(sun_elev)
    sky.sun_rotation = math.radians(sun_rot)
    sky.sun_disc = False
    sky.altitude = 2400.0
    sky.aerosol_density = 1.0
    # a little more saturated blue up top, for a cheerful cartoon sky
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    mix.inputs['Factor'].default_value = 0.35
    mix.inputs['B'].default_value = (0.70, 0.86, 1.0, 1)
    L.new(sky.outputs[0], mix.inputs['A'])
    L.new(mix.outputs['Result'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength
    sd = bpy.data.lights.new('Sun', 'SUN')
    sd.energy = energy
    sd.angle = math.radians(3.0)
    sd.color = (1.0, 0.95, 0.86)
    sun = bpy.data.objects.new('Sun', sd)
    sc.collection.objects.link(sun)
    el, ro = math.radians(sun_elev), math.radians(sun_rot)
    d = Vector((math.sin(ro) * math.cos(el), -math.cos(ro) * math.cos(el), math.sin(el)))
    sun.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    return sun


def render_setup(res=(1920, 1080), samples=32):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 6
    sc.cycles.transmission_bounces = 6
    sc.cycles.transparent_max_bounces = 8
    sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.cycles.blur_glossy = 1.0
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'AgX'
    try:
        sc.view_settings.look = 'AgX - Punchy'
    except TypeError:
        pass
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '8'


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _MATS.clear()
