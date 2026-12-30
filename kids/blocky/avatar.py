"""Blocky Chombe, Bubu and friends: original box characters for Chombe's Block World.

Each part is a box with its own pixel-fur texture, hung on a pivot (an empty) so limbs swing from the
shoulder or hip. Faces are real geometry (eyes, pupils, lids, brows, mouth) so they read at any size.
Characters face -Y. One unit is one block.
"""
import math

import bpy
import numpy as np
from mathutils import Euler, Vector

from blocks import T

_TEX = {}


def fur_image(name, color, var=0.035, seed=0, spots=None):
    key = (name, color)
    if key in _TEX:
        return _TEX[key]
    r = np.random.default_rng(seed)
    n = r.normal(0, 1, (T, T, 1)).astype(np.float32)
    blk = n.reshape(T // 2, 2, T // 2, 2, 1).mean(axis=(1, 3)).repeat(2, 0).repeat(2, 1)
    n = 0.5 * n + 0.5 * blk
    img = np.clip(np.array(color, np.float32)[None, None] * (1 + var * n), 0, 1)
    if spots is not None:
        m = r.random((T, T)) < spots[1]
        img[m] = spots[0]
    rgba = np.ones((T, T, 4), np.float32)
    rgba[..., :3] = img
    im = bpy.data.images.new(name, T, T)
    im.pixels.foreach_set(rgba[::-1].ravel())
    im.pack()
    _TEX[key] = im
    return im


_MAT = {}


def part_material(name, color, rough=0.62, sheen=0.35, emit=0.0, gloss=False, flat=False):
    key = (name, color, gloss, flat)
    if key in _MAT:
        return _MAT[key]
    m = bpy.data.materials.new('Av_' + name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']
    if flat:
        b.inputs['Base Color'].default_value = (*color, 1)
    else:
        tex = N.new('ShaderNodeTexImage')
        tex.image = fur_image(name, color, seed=abs(hash(name)) % 997)
        tex.interpolation = 'Closest'
        L.new(tex.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.18 if gloss else rough
    b.inputs['Sheen Weight'].default_value = 0.0 if gloss else sheen
    if gloss:
        b.inputs['Coat Weight'].default_value = 0.6
        b.inputs['Coat Roughness'].default_value = 0.05
    if emit:
        b.inputs['Emission Color'].default_value = (*color, 1)
        b.inputs['Emission Strength'].default_value = emit
    _MAT[key] = m
    return m


def box_mesh(name, sx, sy, sz, bevel=0.0):
    """Box centred at the origin with every face mapped to the whole texture."""
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    v = [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz),
         (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]
    f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    uv = me.uv_layers.new(name='UV')
    coords = [(0, 0), (1, 0), (1, 1), (0, 1)] * 6
    uv.data.foreach_set('uv', [c for p in coords for c in p])
    me.update()
    return me


class Char:
    def __init__(self, name):
        self.name = name
        self.root = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(self.root)
        self.piv = {'root': self.root}
        self.box = {}
        self.rest = {}

    def pivot(self, name, parent, at):
        e = bpy.data.objects.new(f'{self.name}.{name}', None)
        bpy.context.scene.collection.objects.link(e)
        e.parent = self.piv[parent]
        e.location = at
        e.rotation_mode = 'XYZ'
        self.piv[name] = e
        self.rest[name] = Vector(at)
        return e

    def add(self, name, parent, size, at, mat, bevel=None):
        if bevel is None:
            bevel = 0.022 if min(size) > 0.09 else 0.0
        me = box_mesh(f'{self.name}.{name}', *size)
        ob = bpy.data.objects.new(f'{self.name}.{name}', me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.piv[parent]
        ob.location = at
        ob.data.materials.append(mat)
        if bevel:
            md = ob.modifiers.new('bev', 'BEVEL')
            md.width = bevel
            md.segments = 2
            md.harden_normals = False
            md.limit_method = 'NONE'
        self.box[name] = ob
        return ob

    # --- posing
    def set(self, pivot, rx=0.0, ry=0.0, rz=0.0):
        self.piv[pivot].rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))

    def place(self, x, y, z, yaw):
        self.root.location = (x, y, z)
        self.root.rotation_euler = (0, 0, math.radians(yaw))


EYE_W = (0.98, 0.98, 0.96)
PUPIL = (0.05, 0.04, 0.05)
MOUTH = (0.22, 0.05, 0.06)


def face(c, head, w, z, x_sep, eye=(0.22, 0.26), front=None, skin=None, brow_col=None, mouth_z=None,
         mouth_w=0.30):
    """Eyes with lids and pupils, brows and a mouth on the front (-y) of the head box."""
    mw = part_material('eyewhite', EYE_W, rough=0.25, flat=True, gloss=True)
    mp = part_material('pupil', PUPIL, rough=0.2, flat=True, gloss=True)
    mm = part_material('mouth', MOUTH, flat=True)
    ml = part_material(c.name + '_lid', skin, sheen=0.3)
    mb = part_material(c.name + '_brow', brow_col or (0.10, 0.07, 0.06), flat=True)
    ex, ez = eye
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'eye.{sd}', head, (s * x_sep, front - 0.005, z))
        c.add(f'white.{sd}', f'eye.{sd}', (ex, 0.05, ez), (0, 0, 0), mw)
        c.pivot(f'pupil.{sd}', f'eye.{sd}', (0, -0.03, 0))
        c.add(f'pupilbox.{sd}', f'pupil.{sd}', (ex * 0.56, 0.03, ez * 0.60), (0, 0, -ez * 0.04), mp)
        c.add(f'shine.{sd}', f'pupil.{sd}', (ex * 0.16, 0.02, ez * 0.16), (ex * 0.11, -0.02, ez * 0.10),
              part_material('shine', (1, 1, 1), flat=True, emit=0.6))
        # upper lid: a skin box above the eye that slides down to blink
        c.pivot(f'lid.{sd}', f'eye.{sd}', (0, -0.035, ez / 2))
        c.add(f'lidbox.{sd}', f'lid.{sd}', (ex * 1.08, 0.04, ez), (0, 0, ez / 2), ml)
        c.pivot(f'brow.{sd}', f'eye.{sd}', (0, -0.04, ez / 2 + 0.10))
        c.add(f'browbox.{sd}', f'brow.{sd}', (ex * 0.80, 0.035, 0.035), (0, 0, 0), mb)
    c.pivot('mouth', head, (0, front - 0.012, mouth_z))
    c.add('mouthbox', 'mouth', (mouth_w, 0.03, 0.07), (0, 0, 0), mm)
    c.add('tongue', 'mouth', (mouth_w * 0.55, 0.02, 0.05), (0, -0.012, -0.012),
          part_material('tongue', (0.92, 0.36, 0.40), flat=True))
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'mc.{sd}', 'mouth', (s * (mouth_w / 2 + 0.025), 0, 0))
        c.add(f'mcbox.{sd}', f'mc.{sd}', (0.06, 0.03, 0.06), (0, 0, 0), mm)
    c.mouth_w = mouth_w
    c.eye = ex, ez


def build_chombe():
    c = Char('Chombe')
    blue = (0.20, 0.42, 0.92)
    belly = (0.58, 0.74, 0.98)
    horn = (0.98, 0.56, 0.16)
    mb = part_material('ch_blue', blue)
    mbl = part_material('ch_belly', belly)
    mh = part_material('ch_horn', horn, sheen=0.1)
    c.pivot('hips', 'root', (0, 0, 0.62))
    c.add('pelvis', 'hips', (0.78, 0.52, 0.22), (0, 0, 0.0), mb)
    c.pivot('body', 'hips', (0, 0, 0.05))
    c.add('torso', 'body', (0.82, 0.56, 0.58), (0, 0, 0.29), mb)
    c.add('belly', 'body', (0.52, 0.02, 0.44), (0, -0.285, 0.26), mbl)
    c.pivot('head', 'body', (0, 0, 0.58))
    c.add('skull', 'head', (1.0, 0.80, 0.78), (0, 0, 0.39), mb)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'horn.{sd}', 'head', (s * 0.40, 0.05, 0.78))
        c.add(f'horn1.{sd}', f'horn.{sd}', (0.20, 0.20, 0.18), (0, 0, 0.09), mh)
        c.add(f'horn2.{sd}', f'horn.{sd}', (0.14, 0.14, 0.14), (s * 0.04, 0, 0.24), mh)
        c.set(f'horn.{sd}', 0, s * 18, 0)
    face(c, 'head', 1.0, 0.47, 0.23, eye=(0.30, 0.34), front=-0.40, skin=blue, mouth_z=0.18, mouth_w=0.34)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'arm.{sd}', 'body', (s * 0.52, 0, 0.50))
        c.add(f'armbox.{sd}', f'arm.{sd}', (0.22, 0.24, 0.50), (0, 0, -0.23), mb)
        c.add(f'hand.{sd}', f'arm.{sd}', (0.24, 0.26, 0.10), (0, 0, -0.50), mbl)
        c.pivot(f'leg.{sd}', 'hips', (s * 0.22, 0, -0.06))
        c.add(f'legbox.{sd}', f'leg.{sd}', (0.30, 0.32, 0.50), (0, 0, -0.25), mb)
        c.add(f'foot.{sd}', f'leg.{sd}', (0.32, 0.38, 0.10), (0, -0.03, -0.51), mbl)
    c.height = 2.0
    c.hip_h = 0.62
    c.leg_len = 0.56
    return c


def build_bubu():
    c = Char('Bubu')
    org = (0.93, 0.50, 0.18)
    cream = (0.98, 0.88, 0.70)
    hoof = (0.30, 0.18, 0.12)
    hornc = (0.96, 0.93, 0.84)
    mo = part_material('bu_orange', org)
    mc = part_material('bu_cream', cream)
    mh = part_material('bu_hoof', hoof, sheen=0.05)
    mhr = part_material('bu_horn', hornc, sheen=0.05)
    c.pivot('hips', 'root', (0, 0, 0.66))
    c.add('pelvis', 'hips', (0.56, 0.44, 0.20), (0, 0, 0), mo)
    c.pivot('body', 'hips', (0, 0, 0.05))
    c.add('torso', 'body', (0.60, 0.46, 0.62), (0, 0, 0.31), mo)
    c.add('belly', 'body', (0.36, 0.02, 0.46), (0, -0.235, 0.28), mc)
    c.add('tail', 'body', (0.12, 0.14, 0.14), (0, 0.27, 0.08), mc)
    c.pivot('head', 'body', (0, -0.02, 0.62))
    c.add('skull', 'head', (0.64, 0.62, 0.60), (0, 0, 0.32), mo)
    c.add('snout', 'head', (0.40, 0.26, 0.28), (0, -0.40, 0.16), mc)
    c.add('nose', 'head', (0.18, 0.03, 0.07), (0, -0.535, 0.22), part_material('bu_nose', (0.35, 0.18, 0.15), flat=True))
    c.add('beard', 'head', (0.12, 0.10, 0.16), (0, -0.40, -0.02), mc)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'ear.{sd}', 'head', (s * 0.32, 0.02, 0.44))
        c.add(f'earbox.{sd}', f'ear.{sd}', (0.32, 0.10, 0.14), (s * 0.16, 0, 0), mo)
        c.set(f'ear.{sd}', 0, s * -28, 0)
        c.pivot(f'horn.{sd}', 'head', (s * 0.16, 0.08, 0.62))
        c.add(f'horn1.{sd}', f'horn.{sd}', (0.12, 0.12, 0.16), (0, 0, 0.08), mhr)
        c.add(f'horn2.{sd}', f'horn.{sd}', (0.10, 0.10, 0.14), (0, 0.06, 0.20), mhr)
        c.add(f'horn3.{sd}', f'horn.{sd}', (0.08, 0.08, 0.10), (0, 0.13, 0.28), mhr)
    face(c, 'head', 0.64, 0.43, 0.155, eye=(0.22, 0.26), front=-0.31, skin=org, mouth_z=0.09, mouth_w=0.20)
    # Bubu's mouth sits on the snout
    c.piv['mouth'].location = (0, -0.535, 0.08)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'arm.{sd}', 'body', (s * 0.38, 0, 0.52))
        c.add(f'armbox.{sd}', f'arm.{sd}', (0.16, 0.18, 0.48), (0, 0, -0.22), mo)
        c.add(f'hand.{sd}', f'arm.{sd}', (0.18, 0.20, 0.10), (0, 0, -0.49), mh)
        c.pivot(f'leg.{sd}', 'hips', (s * 0.16, 0, -0.05))
        c.add(f'legbox.{sd}', f'leg.{sd}', (0.20, 0.22, 0.52), (0, 0, -0.24), mo)
        c.add(f'foot.{sd}', f'leg.{sd}', (0.22, 0.26, 0.12), (0, -0.01, -0.55), mh)
    c.height = 1.95
    c.hip_h = 0.66
    c.leg_len = 0.61
    return c


def build_grandma():
    """Ayat, the boys' grandmother: a white goat in a netela shawl with a woven border."""
    c = Char('Ayat')
    wh = (0.92, 0.90, 0.86)
    shawl = (0.99, 0.98, 0.95)
    mwh = part_material('ay_white', wh)
    msh = part_material('ay_shawl', shawl, sheen=0.5)
    mtb = part_material('ay_tibeb', (0.10, 0.55, 0.40), flat=True)
    mty = part_material('ay_tibeb2', (0.95, 0.75, 0.15), flat=True)
    mh = part_material('ay_hoof', (0.36, 0.26, 0.20), sheen=0.05)
    c.pivot('hips', 'root', (0, 0, 0.60))
    c.add('pelvis', 'hips', (0.62, 0.48, 0.20), (0, 0, 0), mwh)
    c.pivot('body', 'hips', (0, 0, 0.05))
    c.add('torso', 'body', (0.66, 0.50, 0.60), (0, 0, 0.30), msh)
    c.add('tib1', 'body', (0.68, 0.52, 0.05), (0, 0, 0.04), mtb)
    c.add('tib2', 'body', (0.685, 0.525, 0.025), (0, 0, 0.085), mty)
    c.pivot('head', 'body', (0, -0.02, 0.60))
    c.add('skull', 'head', (0.62, 0.60, 0.58), (0, 0, 0.31), mwh)
    c.add('hood', 'head', (0.70, 0.56, 0.40), (0, 0.06, 0.48), msh)
    c.add('hoodtib', 'head', (0.71, 0.03, 0.05), (0, -0.215, 0.33), mtb)
    c.add('snout', 'head', (0.38, 0.24, 0.26), (0, -0.39, 0.14), part_material('ay_snout', (0.97, 0.93, 0.88)))
    c.add('nose', 'head', (0.16, 0.03, 0.06), (0, -0.515, 0.20), part_material('bu_nose', (0.35, 0.18, 0.15), flat=True))
    c.add('beard', 'head', (0.14, 0.10, 0.22), (0, -0.39, -0.05), mwh)
    face(c, 'head', 0.62, 0.40, 0.15, eye=(0.18, 0.20), front=-0.30, skin=wh, brow_col=(0.75, 0.73, 0.70),
         mouth_z=0.08, mouth_w=0.18)
    c.piv['mouth'].location = (0, -0.515, 0.07)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'arm.{sd}', 'body', (s * 0.40, 0, 0.50))
        c.add(f'armbox.{sd}', f'arm.{sd}', (0.17, 0.19, 0.46), (0, 0, -0.21), msh)
        c.add(f'hand.{sd}', f'arm.{sd}', (0.18, 0.20, 0.10), (0, 0, -0.47), mh)
        c.pivot(f'leg.{sd}', 'hips', (s * 0.17, 0, -0.05))
        c.add(f'legbox.{sd}', f'leg.{sd}', (0.20, 0.22, 0.48), (0, 0, -0.22), mwh)
        c.add(f'foot.{sd}', f'leg.{sd}', (0.22, 0.26, 0.10), (0, -0.01, -0.50), mh)
    c.height = 1.85
    c.hip_h = 0.60
    c.leg_len = 0.55
    return c


def build_lion(scale=1.3):
    """Anbesa, the lion: golden fur, a big blocky mane in two shades, a tufted tail. Built at Chombe's size,
    then scaled up."""
    c = Char('Anbesa')
    gold = (0.92, 0.66, 0.26)
    cream = (0.99, 0.88, 0.64)
    mane = (0.62, 0.30, 0.10)
    mane2 = (0.78, 0.42, 0.14)
    mg = part_material('li_gold', gold)
    mc = part_material('li_cream', cream)
    mm = part_material('li_mane', mane, sheen=0.5)
    mm2 = part_material('li_mane2', mane2, sheen=0.5)
    c.pivot('hips', 'root', (0, 0, 0.62))
    c.add('pelvis', 'hips', (0.80, 0.56, 0.24), (0, 0, 0), mg)
    c.pivot('body', 'hips', (0, 0, 0.05))
    c.add('torso', 'body', (0.86, 0.60, 0.62), (0, 0, 0.31), mg)
    c.add('belly', 'body', (0.54, 0.02, 0.46), (0, -0.305, 0.27), mc)
    c.pivot('tail', 'body', (0, 0.30, 0.10))
    c.add('tailbox', 'tail', (0.10, 0.62, 0.10), (0, 0.31, 0), mg)
    c.add('tuft', 'tail', (0.20, 0.20, 0.20), (0, 0.64, 0), mm)
    c.set('tail', 30, 0, 0)
    c.pivot('head', 'body', (0, -0.02, 0.62))
    c.add('mane', 'head', (1.30, 0.40, 1.20), (0, 0.24, 0.40), mm)
    c.add('mane_top', 'head', (1.04, 0.62, 0.26), (0, 0.06, 0.92), mm2)
    c.add('mane_chin', 'head', (0.96, 0.50, 0.24), (0, -0.04, -0.06), mm2)
    for sd, s in (('L', 1), ('R', -1)):
        c.add(f'mane_side.{sd}', 'head', (0.24, 0.62, 0.98), (s * 0.55, 0.02, 0.40), mm2)
        c.pivot(f'ear.{sd}', 'head', (s * 0.40, 0.10, 1.02))
        c.add(f'earbox.{sd}', f'ear.{sd}', (0.24, 0.12, 0.20), (0, 0, 0.08), mg)
        c.add(f'earin.{sd}', f'ear.{sd}', (0.13, 0.02, 0.11), (0, -0.065, 0.07),
              part_material('li_earin', (0.86, 0.50, 0.40), flat=True))
    c.add('skull', 'head', (0.86, 0.72, 0.74), (0, 0, 0.40), mg)
    c.add('snout', 'head', (0.48, 0.24, 0.30), (0, -0.46, 0.17), mc)
    c.add('nose', 'head', (0.22, 0.04, 0.10), (0, -0.585, 0.27), part_material('li_nose', (0.30, 0.14, 0.12), flat=True))
    face(c, 'head', 0.86, 0.50, 0.21, eye=(0.24, 0.27), front=-0.36, skin=gold, brow_col=(0.45, 0.20, 0.06),
         mouth_z=0.10, mouth_w=0.30)
    c.piv['mouth'].location = (0, -0.585, 0.09)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'arm.{sd}', 'body', (s * 0.54, 0, 0.52))
        c.add(f'armbox.{sd}', f'arm.{sd}', (0.26, 0.28, 0.50), (0, 0, -0.23), mg)
        c.add(f'hand.{sd}', f'arm.{sd}', (0.30, 0.32, 0.14), (0, -0.01, -0.52), mc)
        c.pivot(f'leg.{sd}', 'hips', (s * 0.22, 0, -0.06))
        c.add(f'legbox.{sd}', f'leg.{sd}', (0.32, 0.34, 0.50), (0, 0, -0.25), mg)
        c.add(f'foot.{sd}', f'leg.{sd}', (0.34, 0.42, 0.12), (0, -0.04, -0.51), mc)
    c.root.scale = (scale, scale, scale)
    c.height = 2.3 * scale
    c.hip_h = 0.62
    c.leg_len = 0.56
    return c


def build_mouse(scale=0.42):
    """Ayit, the little mouse: grey fur, big round pink-lined ears, a long tail, whiskers. Built at Bubu's size,
    then scaled down."""
    c = Char('Ayit')
    grey = (0.60, 0.60, 0.66)
    light = (0.90, 0.88, 0.88)
    pink = (0.96, 0.62, 0.68)
    mg = part_material('mo_grey', grey)
    ml = part_material('mo_light', light)
    mp = part_material('mo_pink', pink, sheen=0.1)
    c.pivot('hips', 'root', (0, 0, 0.62))
    c.add('pelvis', 'hips', (0.56, 0.46, 0.20), (0, 0, 0), mg)
    c.pivot('body', 'hips', (0, 0, 0.05))
    c.add('torso', 'body', (0.58, 0.48, 0.58), (0, 0, 0.29), mg)
    c.add('belly', 'body', (0.36, 0.02, 0.42), (0, -0.245, 0.26), ml)
    c.pivot('tail', 'body', (0, 0.25, 0.04))
    c.add('tail1', 'tail', (0.08, 0.60, 0.08), (0, 0.30, 0), mp)
    c.add('tail2', 'tail', (0.07, 0.07, 0.40), (0, 0.58, 0.18), mp)
    c.set('tail', 10, 0, 0)
    c.pivot('head', 'body', (0, -0.02, 0.58))
    c.add('skull', 'head', (0.70, 0.64, 0.62), (0, 0, 0.33), mg)
    c.add('snout', 'head', (0.34, 0.26, 0.24), (0, -0.40, 0.16), ml)
    c.add('nose', 'head', (0.12, 0.05, 0.10), (0, -0.54, 0.22), mp)
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'ear.{sd}', 'head', (s * 0.34, 0.04, 0.62))
        c.add(f'earbox.{sd}', f'ear.{sd}', (0.46, 0.08, 0.46), (s * 0.08, 0, 0.20), mg)
        c.add(f'earin.{sd}', f'ear.{sd}', (0.30, 0.02, 0.30), (s * 0.08, -0.05, 0.20), mp)
        c.set(f'ear.{sd}', 0, s * -12, 0)
        for k, dz in enumerate((0.02, -0.04)):
            c.add(f'whisk{k}.{sd}', 'head', (0.34, 0.012, 0.012), (s * 0.30, -0.45, 0.18 + dz),
                  part_material('mo_whisk', (0.20, 0.18, 0.20), flat=True), bevel=0.0)
    face(c, 'head', 0.70, 0.43, 0.165, eye=(0.22, 0.27), front=-0.33, skin=grey, mouth_z=0.08, mouth_w=0.16)
    c.piv['mouth'].location = (0, -0.53, 0.07)
    # two front teeth under the mouth
    c.add('teeth', 'mouth', (0.10, 0.02, 0.07), (0, -0.01, -0.05), part_material('mo_teeth', (0.99, 0.99, 0.95), flat=True))
    for sd, s in (('L', 1), ('R', -1)):
        c.pivot(f'arm.{sd}', 'body', (s * 0.36, 0, 0.48))
        c.add(f'armbox.{sd}', f'arm.{sd}', (0.15, 0.17, 0.44), (0, 0, -0.20), mg)
        c.add(f'hand.{sd}', f'arm.{sd}', (0.16, 0.18, 0.09), (0, 0, -0.45), mp)
        c.pivot(f'leg.{sd}', 'hips', (s * 0.16, 0, -0.05))
        c.add(f'legbox.{sd}', f'leg.{sd}', (0.19, 0.21, 0.50), (0, 0, -0.24), mg)
        c.add(f'foot.{sd}', f'leg.{sd}', (0.21, 0.30, 0.10), (0, -0.04, -0.53), mp)
    c.root.scale = (scale, scale, scale)
    c.height = 2.0 * scale
    c.hip_h = 0.62
    c.leg_len = 0.58
    return c


# ---------------------------------------------------------------- acting
def pose(c, t, walk=0.0, phase=0.0, arms=None, look=(0, 0), blink=0.0, mouth=0.0, smile=0.0,
         brows=0.0, head=(0, 0, 0), lean=0.0, jump=0.0, bob=True):
    """Set a pose. walk: 0..1 stride amount, phase in cycles. arms: dict side->(rx,ry,rz) override.
    look: pupil offset (-1..1, -1..1). mouth 0..1 open. smile -1..1. brows -1 (worried) .. 1 (cross)."""
    sw = math.sin(phase * 2 * math.pi)
    amp = 34 * walk
    for sd, s in (('L', 1), ('R', -1)):
        c.set(f'leg.{sd}', s * sw * amp - jump * 18, 0, 0)
    a_default = {'L': (-sw * amp * 0.8, 0, 6), 'R': (sw * amp * 0.8, 0, -6)}
    for sd in ('L', 'R'):
        rx, ry, rz = (arms or {}).get(sd, a_default[sd])
        c.set(f'arm.{sd}', rx, ry, rz)
    lift = abs(math.cos(phase * 2 * math.pi)) * 0.05 * walk if bob else 0.0
    c.piv['hips'].location = (0, 0, c.hip_h + lift)
    c.set('body', lean + 4 * walk, 0, sw * 4 * walk)
    c.set('head', head[0] - 2 * walk, head[1], head[2])
    ex, ez = c.eye
    for sd in ('L', 'R'):
        c.piv[f'pupil.{sd}'].location = (look[0] * ex * 0.22, -0.03, look[1] * ez * 0.20)
        # lid: 0 open (sits above the eye) .. 1 shut
        c.piv[f'lid.{sd}'].location = (0, -0.035, ez / 2 - blink * ez * 0.98)
        s = 1 if sd == 'L' else -1
        c.piv[f'brow.{sd}'].location = (0, -0.04, ez / 2 + 0.10 - abs(brows) * 0.03 + 0.03 * max(-brows, 0) * 0)
        c.set(f'brow.{sd}', 0, -s * brows * 22, 0)
    # mouth: open grows down; smile widens and lifts
    mbox = c.box['mouthbox']
    mbox.scale = (1 + 0.25 * max(smile, 0), 1, 1 + 3.2 * mouth)
    mbox.location = (0, 0, -0.035 * 3.2 * mouth / 2 * 0.0)
    c.box['tongue'].scale = (1, 1, 0.2 + 1.2 * mouth)
    c.box['tongue'].location = (0, -0.012, -0.012 - 0.08 * mouth)
    c.box['tongue'].hide_render = mouth < 0.25
    for sd, s in (('L', 1), ('R', -1)):
        c.piv[f'mc.{sd}'].location = (s * (c.mouth_w / 2 * (1 + 0.25 * max(smile, 0)) + 0.02), 0,
                                      0.035 * smile + 0.02 * mouth)
