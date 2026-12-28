"""Chombe Kids in clay: a stop-motion plasticine look, made entirely with code (Blender bpy + Cycles).

Our own character (Chombe, the blue monster) and our own miniature set. Everything is procedural:
metaball-sculpted clay with thumb and tool marks, replacement mouths swapped in sync with the voice
(Rhubarb cues), blinks, brows, and poses held on twos (12 poses a second) like real stop-motion.

  python kids/clay/clay.py still  <shot.json> <frame> <out.png> [--res 1280x720] [--samples 64]
  python kids/clay/clay.py frames <shot.json> <f1,f2,...> <outdir> [--res ...] [--samples ...]

Each rendered pose is written for its frame and copied to the next frame (on twos). Then
kids/pixar3d/lens.py applies the lens pass and kids/pixar3d/cut.py adds the voice and caption.
"""
import json, math, os, random, shutil, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KIDS = os.path.dirname(HERE)
FPS = 24

import bpy
import bmesh
from mathutils import Vector, Matrix, Euler


# ---------------------------------------------------------------- helpers
def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def mesh_obj(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me))


def smooth_shade(o):
    for p in o.data.polygons:
        p.use_smooth = True


def apply_mods(o):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear()
    old = o.data
    o.data = me
    if old.users == 0:
        bpy.data.meshes.remove(old)


def to_mesh(o, name):
    """Evaluated geometry of any object (metaball, text, curve) as a new mesh object."""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    m = link(bpy.data.objects.new(name, me))
    m.matrix_world = o.matrix_world.copy()
    bpy.data.objects.remove(o)
    return m


def remesh(o, voxel, smooth_iter=6, lumps=0.0, seed=0):
    r = o.modifiers.new('Remesh', 'REMESH')
    r.mode = 'VOXEL'
    r.voxel_size = voxel
    r.use_smooth_shade = True
    s = o.modifiers.new('Smooth', 'SMOOTH')
    s.factor = 0.6
    s.iterations = smooth_iter
    if lumps:
        tex = bpy.data.textures.new(f'lump{seed}', 'CLOUDS')
        tex.noise_scale = 0.018
        tex.noise_depth = 2
        d = o.modifiers.new('Lumps', 'DISPLACE')
        d.texture = tex
        d.texture_coords = 'GLOBAL'
        d.strength = lumps
        d.mid_level = 0.5
    apply_mods(o)
    smooth_shade(o)


# ---------------------------------------------------------------- clay material
def clay_material(name, color, rough=0.62, marks=1.0, sss=0.12, var=0.10, seed=0, patch=None):
    """Plasticine: chalky-satin sheen, a little light bleed, colour mottling, and a bump made of
    thumbprint whorls, smoothing strokes, tool nicks and fine grit. 'Boil' shifts the hand marks a
    touch between poses, like clay that was touched between frames."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    for n in list(N):
        N.remove(n)
    out = N.new('ShaderNodeOutputMaterial')
    p = N.new('ShaderNodeBsdfPrincipled')
    L.new(p.outputs[0], out.inputs['Surface'])
    tc = N.new('ShaderNodeTexCoord')
    boil = N.new('ShaderNodeValue')
    boil.name = 'Boil'
    boil.outputs[0].default_value = 0.0
    # object-space position at ~mm scale (the puppet is about 20 cm tall)
    sc = N.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'
    sc.inputs['Scale'].default_value = 1.0
    L.new(tc.outputs['Object'], sc.inputs[0])
    pos = sc.outputs[0]

    def noise(scale, detail=2.0, rough_=0.5, w_mul=1.0, dist=0.0, four=True):
        nn = N.new('ShaderNodeTexNoise')
        nn.noise_dimensions = '4D' if four else '3D'
        nn.inputs['Scale'].default_value = scale
        nn.inputs['Detail'].default_value = detail
        nn.inputs['Roughness'].default_value = rough_
        nn.inputs['Distortion'].default_value = dist
        L.new(pos, nn.inputs['Vector'])
        if four:
            mw = N.new('ShaderNodeMath'); mw.operation = 'MULTIPLY_ADD'
            L.new(boil.outputs[0], mw.inputs[0])
            mw.inputs[1].default_value = w_mul
            mw.inputs[2].default_value = seed * 3.7
            L.new(mw.outputs[0], nn.inputs['W'])
        return nn

    # colour mottling (hand-mixed clay is never one flat colour)
    mot = noise(55.0, 3.0, 0.55, 0.0)
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.3
    ramp.color_ramp.elements[1].position = 0.7
    c0 = lin(color)
    ramp.color_ramp.elements[0].color = (*[x * (1 - var) for x in c0], 1)
    ramp.color_ramp.elements[1].color = (*[min(1, x * (1 + var * 0.6)) for x in c0], 1)
    L.new(mot.outputs['Fac'], ramp.inputs['Fac'])
    # tiny dark specks of dust/other clay
    sp = noise(900.0, 0.0, 0.5, 0.0, four=False)
    spr = N.new('ShaderNodeMapRange')
    spr.inputs['From Min'].default_value = 0.70
    spr.inputs['From Max'].default_value = 0.74
    spr.inputs['To Min'].default_value = 1.0
    spr.inputs['To Max'].default_value = 0.78
    spr.clamp = True
    L.new(sp.outputs['Fac'], spr.inputs['Value'])
    mulc = N.new('ShaderNodeMix'); mulc.data_type = 'RGBA'; mulc.blend_type = 'MULTIPLY'
    mulc.inputs['Factor'].default_value = 1.0
    L.new(ramp.outputs['Color'], mulc.inputs['A'])
    L.new(spr.outputs['Result'], mulc.inputs['B'])
    col_out = mulc.outputs['Result']
    if patch:
        # a paler oval of clay pressed onto the front, with a soft hand-smoothed edge
        pc, (cxp, czp, rx, rz) = patch
        sep = N.new('ShaderNodeSeparateXYZ'); L.new(pos, sep.inputs[0])
        def mo(op, a, b):
            n_ = N.new('ShaderNodeMath'); n_.operation = op
            for i_, v_ in enumerate((a, b)):
                if isinstance(v_, (int, float)):
                    n_.inputs[i_].default_value = v_
                else:
                    L.new(v_, n_.inputs[i_])
            return n_.outputs[0]
        wob = noise(70.0, 1.0, 0.5, 0.0, four=False)
        dx = mo('DIVIDE', mo('SUBTRACT', sep.outputs['X'], cxp), rx)
        dz = mo('DIVIDE', mo('SUBTRACT', sep.outputs['Z'], czp), rz)
        r2 = mo('ADD', mo('MULTIPLY', dx, dx), mo('MULTIPLY', dz, dz))
        r2 = mo('ADD', r2, mo('MULTIPLY', mo('SUBTRACT', wob.outputs['Fac'], 0.5), 0.12))
        front = N.new('ShaderNodeMapRange'); L.new(sep.outputs['Y'], front.inputs['Value'])
        front.inputs['From Min'].default_value = -0.015; front.inputs['From Max'].default_value = -0.035
        msk = N.new('ShaderNodeMapRange'); L.new(r2, msk.inputs['Value'])
        msk.inputs['From Min'].default_value = 1.0; msk.inputs['From Max'].default_value = 0.94
        mk = mo('MULTIPLY', msk.outputs['Result'], front.outputs['Result'])
        pm = N.new('ShaderNodeMix'); pm.data_type = 'RGBA'
        L.new(mk, pm.inputs['Factor']); L.new(col_out, pm.inputs['A'])
        pmc = N.new('ShaderNodeMix'); pmc.data_type = 'RGBA'; pmc.blend_type = 'MULTIPLY'
        pmc.inputs['Factor'].default_value = 1.0
        pmc.inputs['A'].default_value = (*lin(pc), 1)
        L.new(mot.outputs['Fac'], pmc.inputs['B'])
        bri = N.new('ShaderNodeMix'); bri.data_type = 'RGBA'
        bri.inputs['Factor'].default_value = 0.6
        L.new(pmc.outputs['Result'], bri.inputs['B']); bri.inputs['A'].default_value = (*lin(pc), 1)
        L.new(bri.outputs['Result'], pm.inputs['B'])
        col_out = pm.outputs['Result']
        PATCH_EDGE.append(msk)
    L.new(col_out, p.inputs['Base Color'])

    # ---- bump layers
    # 1. thumbprint whorls: rings around scattered centres (Voronoi distance -> sine)
    vor = N.new('ShaderNodeTexVoronoi')
    vor.voronoi_dimensions = '4D'
    vor.inputs['Scale'].default_value = 34.0
    vor.inputs['Randomness'].default_value = 1.0
    wn = noise(160.0, 1.0, 0.5, 0.6)
    warp = N.new('ShaderNodeVectorMath'); warp.operation = 'MULTIPLY_ADD'
    L.new(wn.outputs['Color'], warp.inputs[0])
    warp.inputs[1].default_value = (0.0035, 0.0035, 0.0035)
    L.new(pos, warp.inputs[2])
    L.new(warp.outputs[0], vor.inputs['Vector'])
    mw2 = N.new('ShaderNodeMath'); mw2.operation = 'MULTIPLY_ADD'
    L.new(boil.outputs[0], mw2.inputs[0]); mw2.inputs[1].default_value = 0.12; mw2.inputs[2].default_value = seed
    L.new(mw2.outputs[0], vor.inputs['W'])
    ring = N.new('ShaderNodeMath'); ring.operation = 'MULTIPLY'
    L.new(vor.outputs['Distance'], ring.inputs[0]); ring.inputs[1].default_value = 260.0
    sn = N.new('ShaderNodeMath'); sn.operation = 'SINE'
    L.new(ring.outputs[0], sn.inputs[0])
    # rings fade out away from each centre and only some cells carry a print
    fade = N.new('ShaderNodeMapRange')
    fade.inputs['From Min'].default_value = 0.45
    fade.inputs['From Max'].default_value = 0.05
    L.new(vor.outputs['Distance'], fade.inputs['Value'])
    cellm = N.new('ShaderNodeMapRange')
    cellm.inputs['From Min'].default_value = 0.55
    cellm.inputs['From Max'].default_value = 0.75
    L.new(vor.outputs['Color'], cellm.inputs['Value'])
    fp = N.new('ShaderNodeMath'); fp.operation = 'MULTIPLY'
    L.new(sn.outputs[0], fp.inputs[0]); L.new(fade.outputs['Result'], fp.inputs[1])
    fp2 = N.new('ShaderNodeMath'); fp2.operation = 'MULTIPLY'
    L.new(fp.outputs[0], fp2.inputs[0]); L.new(cellm.outputs['Result'], fp2.inputs[1])
    # 2. smoothing strokes: stretched noise bands (fingers dragged across the clay)
    st = N.new('ShaderNodeTexWave')
    st.wave_type = 'BANDS'
    st.inputs['Scale'].default_value = 90.0
    st.inputs['Distortion'].default_value = 9.0
    st.inputs['Detail'].default_value = 2.0
    st.inputs['Detail Scale'].default_value = 1.5
    L.new(pos, st.inputs['Vector'])
    stm = noise(14.0, 1.0, 0.5, 0.4)
    strk = N.new('ShaderNodeMath'); strk.operation = 'MULTIPLY'
    L.new(st.outputs['Fac'], strk.inputs[0]); L.new(stm.outputs['Fac'], strk.inputs[1])
    # 3. soft dents and lumps
    dent = noise(28.0, 2.0, 0.55, 0.3)
    # 4. tool nicks: thin Voronoi edges
    nick = N.new('ShaderNodeTexVoronoi')
    nick.feature = 'DISTANCE_TO_EDGE'
    nick.inputs['Scale'].default_value = 22.0
    L.new(pos, nick.inputs['Vector'])
    nk = N.new('ShaderNodeMapRange')
    nk.inputs['From Min'].default_value = 0.0
    nk.inputs['From Max'].default_value = 0.012
    nk.inputs['To Min'].default_value = -1.0
    nk.inputs['To Max'].default_value = 0.0
    L.new(nick.outputs['Distance'], nk.inputs['Value'])
    nkm = noise(9.0, 0.0, 0.5, 0.0, four=False)
    nkmr = N.new('ShaderNodeMapRange')
    nkmr.inputs['From Min'].default_value = 0.58
    nkmr.inputs['From Max'].default_value = 0.66
    L.new(nkm.outputs['Fac'], nkmr.inputs['Value'])
    nick2 = N.new('ShaderNodeMath'); nick2.operation = 'MULTIPLY'
    L.new(nk.outputs['Result'], nick2.inputs[0]); L.new(nkmr.outputs['Result'], nick2.inputs[1])
    # 5. fine grit
    grit = noise(1400.0, 0.0, 0.5, 0.0, four=False)

    def add(a, b, wa, wb):
        m1 = N.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'
        L.new(a, m1.inputs[0]); m1.inputs[1].default_value = wa
        m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY_ADD'
        L.new(b, m2.inputs[0]); m2.inputs[1].default_value = wb
        L.new(m1.outputs[0], m2.inputs[2])
        return m2.outputs[0]

    h = add(fp2.outputs[0], strk.outputs[0], 0.35 * marks, 0.22 * marks)
    h = add(h, dent.outputs['Fac'], 1.0, 0.9)
    h = add(h, nick2.outputs[0], 1.0, 0.5 * marks * marks)
    h = add(h, grit.outputs['Fac'], 1.0, 0.10)
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.85
    bump.inputs['Distance'].default_value = 0.0012
    L.new(h, bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    # roughness: thumb-polished spots are a touch shinier
    rr = N.new('ShaderNodeMapRange')
    rr.inputs['To Min'].default_value = rough - 0.10
    rr.inputs['To Max'].default_value = rough + 0.06
    L.new(dent.outputs['Fac'], rr.inputs['Value'])
    L.new(rr.outputs['Result'], p.inputs['Roughness'])
    p.inputs['Specular IOR Level'].default_value = 0.25
    p.inputs['Subsurface Weight'].default_value = sss
    p.inputs['Subsurface Radius'].default_value = (1.0, 0.55, 0.35)
    p.inputs['Subsurface Scale'].default_value = 0.0018
    p.inputs['Sheen Weight'].default_value = 0.18
    p.inputs['Sheen Roughness'].default_value = 0.5
    return m


BOIL_MATS = []
PATCH_EDGE = []


def clay(name, color, **kw):
    m = clay_material(name, color, seed=len(BOIL_MATS), **kw)
    BOIL_MATS.append(m)
    return m


def assign(o, m):
    o.data.materials.clear()
    o.data.materials.append(m)


# ---------------------------------------------------------------- shapes
def metaball(name, elems, res=0.0022, threshold=0.6):
    mb = bpy.data.metaballs.new(name)
    mb.resolution = res
    mb.render_resolution = res
    mb.threshold = threshold
    for e in elems:
        el = mb.elements.new()
        el.type = e.get('type', 'ELLIPSOID')
        el.co = e['co']
        el.radius = e['r']
        el.stiffness = e.get('stiff', 2.0)
        if 'size' in e:
            el.size_x, el.size_y, el.size_z = e['size']
        if 'rot' in e:
            el.rotation = Euler([math.radians(a) for a in e['rot']]).to_quaternion()
        if e.get('neg'):
            el.use_negative = True
    o = link(bpy.data.objects.new(name, mb))
    bpy.context.view_layer.update()
    return o


def sausage(name, pts, radius, taper=None, res=12):
    """A rolled clay sausage along points (brows, arms, lip rims)."""
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    cu.resolution_u = res
    sp = cu.splines.new('NURBS')
    sp.points.add(len(pts) - 1)
    for i, pt in enumerate(pts):
        sp.points[i].co = (*pt, 1)
        if taper:
            sp.points[i].radius = taper[i]
    sp.use_endpoint_u = True
    sp.order_u = min(4, len(pts))
    o = link(bpy.data.objects.new(name, cu))
    bpy.context.view_layer.update()
    return to_mesh(o, name)


def ball(name, r, co, seg=32):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    o = mesh_obj(name, bm)
    o.location = co
    smooth_shade(o)
    return o


# ---------------------------------------------------------------- mouths (replacement pieces)
# Each mouth is drawn as an outline in face space (metres, x right, z up), like the sculpted
# replacement mouths of stop-motion. w: half width, up/lo: opening above/below the centre line,
# lift: corner lift, teeth: show the upper teeth row, tongue: show the tongue, round: o-shape.
MOUTHS = {
    'X': dict(w=0.019, up=0.0, lo=0.0, closed=True),
    'A': dict(w=0.014, up=0.0, lo=0.0, closed=True, press=True),
    'B': dict(w=0.019, up=0.0030, lo=0.0042, teeth=True, teeth_lo=True),
    'C': dict(w=0.019, up=0.0045, lo=0.0085, teeth=True),
    'D': dict(w=0.020, up=0.0060, lo=0.0150, teeth=True, tongue=True),
    'E': dict(w=0.012, up=0.0055, lo=0.0090, round=0.6, tongue=True),
    'F': dict(w=0.0075, up=0.0040, lo=0.0055, round=1.0),
    'G': dict(w=0.017, up=0.0032, lo=0.0030, teeth=True, bite=True),
    'H': dict(w=0.018, up=0.0050, lo=0.0110, teeth=True, tongue_up=True),
}


def mouth_outline(d, smile, n=48):
    w, up, lo = d['w'] * 1.35, d['up'] * 1.15, d['lo'] * 1.15
    rnd = d.get('round', 0.0)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        x = w * c
        # squarer when wide, rounder for o-shapes
        sx = math.copysign(abs(c) ** (0.75 + 0.45 * rnd), c)
        x = w * sx
        hgt = up if s > 0 else lo
        z = hgt * math.copysign(abs(s) ** (0.85 - 0.25 * rnd), s)
        # smile: corners rise, lower lip curves up
        z += smile * 0.0055 * (abs(sx) ** 2.2) - smile * 0.0012 * (1 - abs(sx))
        pts.append((x, z))
    return pts


def build_mouth(key, d, smile, face, mats):
    """Returns a list of objects that make this mouth: dark opening, teeth, tongue, lip rim.
    face: (centre, normal-ish), placed and shrinkwrapped onto the muzzle."""
    objs = []
    body = face['body']
    cx, cy, cz = face['co']

    def place(o, push):
        o.location = (cx, cy - 0.02, cz)
        sw = o.modifiers.new('Wrap', 'SHRINKWRAP')
        sw.target = body
        sw.wrap_method = 'PROJECT'
        sw.use_project_y = True
        sw.use_negative_direction = True
        sw.use_positive_direction = True
        sw.offset = push
        apply_mods(o)
        smooth_shade(o)

    def fill(name, outline, mat, push, inset=0.0, grid=0.0012):
        bm = bmesh.new()
        vs = [bm.verts.new((x * (1 - inset), 0.0, z * (1 - inset))) for x, z in outline]
        f = bm.faces.new(vs)
        bmesh.ops.triangulate(bm, faces=[f])
        # subdivide so the shrinkwrap can bend it over the muzzle
        for _ in range(3):
            bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True)
        o = mesh_obj(name, bm)
        assign(o, mat)
        place(o, push)
        return o

    if d.get('closed'):
        # a pressed groove: a thin dark line with soft lips either side
        line = [(x, z) for x, z in mouth_outline(dict(w=d['w'], up=0.0006, lo=0.0006), smile)]
        objs.append(fill(f'M_{key}_line', line, mats['inner'], 0.0002))
        lp = [mouth_outline(dict(w=d['w'], up=0.0, lo=0.0), smile)[i] for i in range(0, 25)]
        rim_pts = [(x, -0.02, z + 0.0012) for x, z in lp[::3]]
        if d.get('press'):
            rim2 = [(x * 0.9, -0.02, z - 0.0016) for x, z in lp[::3]]
            for nm, pts in (('up', rim_pts), ('lo', rim2)):
                r = sausage(f'M_{key}_lip{nm}', pts, 0.0016, taper=[0.5] + [1.0] * (len(pts) - 2) + [0.5])
                r.location = (cx, cy, cz)
                assign(r, mats['lip'])
                place(r, 0.0004)
                objs.append(r)
        return objs
    ol = mouth_outline(d, smile)
    objs.append(fill(f'M_{key}_open', ol, mats['inner'], 0.0001))
    if d.get('teeth'):
        top = max(z for _, z in ol)
        tw = d['w'] * 1.35 * 0.78
        th = min(0.0034, d['up'] + 0.0012) if not d.get('bite') else 0.0040
        tz0 = top - th
        tooth = []
        for i in range(25):
            u = -1 + 2 * i / 24
            x = tw * u
            zt = top - 0.0006 + smile * 0.0055 * (abs(u) ** 2.2) * 0.9
            tooth.append((x, zt))
        for i in range(25):
            u = 1 - 2 * i / 24
            x = tw * u
            zb = tz0 + (0.0004 * math.cos(u * 9.0 * math.pi) if True else 0) + smile * 0.0045 * (abs(u) ** 2.2)
            tooth.append((x, zb))
        objs.append(fill(f'M_{key}_teeth', tooth, mats['teeth'], 0.00035))
        if d.get('teeth_lo'):
            bot = min(z for _, z in ol)
            low = [(tw * 0.85 * (-1 + 2 * i / 24), bot + 0.0004 + smile * 0.004 * (abs(-1 + 2 * i / 24) ** 2.2)) for i in range(25)]
            low += [(tw * 0.85 * (1 - 2 * i / 24), bot + 0.0028 + smile * 0.004 * (abs(1 - 2 * i / 24) ** 2.2)) for i in range(25)]
            objs.append(fill(f'M_{key}_teethlo', low, mats['teeth'], 0.0003))
    if d.get('tongue') or d.get('tongue_up'):
        bot = min(z for _, z in ol)
        tw = d['w'] * 1.35 * (0.55 if d.get('round') else 0.62)
        th = (d['lo'] + d['up']) * (0.75 if d.get('tongue_up') else 0.42)
        tg = []
        for i in range(32):
            t = math.pi + math.pi * i / 31
            tg.append((tw * math.cos(t), bot + 0.0008 + th * (1 + math.sin(t)) * 0.0 + th * 0.0))
        tg = []
        for i in range(33):
            t = 2 * math.pi * i / 33
            tg.append((tw * math.cos(t), bot + th * 0.5 + th * 0.5 * math.sin(t)))
        objs.append(fill(f'M_{key}_tongue', tg, mats['tongue'], 0.0003))
    # lip rim: a rolled sausage around the opening, thicker on the lower lip
    rim = [(x * 1.06, -0.02, z * 1.12 + (0.0006 if z > 0 else -0.0006)) for x, z in ol[::2]]
    rim.append(rim[0])
    tap = []
    for x, z in [(p[0], p[2]) for p in rim]:
        tap.append(1.15 if z < 0 else 0.9)
    r = sausage(f'M_{key}_rim', rim, 0.0015, taper=tap)
    r.location = (cx, cy, cz)
    assign(r, mats['lip'])
    place(r, 0.0006)
    objs.append(r)
    return objs


# ---------------------------------------------------------------- the puppet
def build_chombe(separate_feet=False, mouth_keys=None):
    C = {}
    blue = (0.12, 0.38, 0.86)
    puppet = link(bpy.data.objects.new('Puppet', None))
    C['puppet'] = puppet
    torso = link(bpy.data.objects.new('Torso', None))
    torso.parent = puppet
    C['torso'] = torso
    # body: a soft pear, a muzzle where the mouth sits, two feet; sculpted with metaballs and fused
    body = metaball('ChombeMB', [
        dict(co=(0, 0, 0.092), r=0.070, size=(1.0, 0.86, 1.10)),
        dict(co=(0, -0.004, 0.060), r=0.070, size=(1.05, 0.90, 0.85)),
        dict(co=(0, -0.034, 0.096), r=0.044, size=(1.30, 0.50, 0.58)),      # muzzle
        dict(co=(0, -0.016, 0.142), r=0.046, size=(1.05, 0.78, 0.62)),      # brow ridge
    ] + ([] if separate_feet else [
        dict(co=(0.032, -0.018, 0.012), r=0.026, size=(0.95, 1.30, 0.55)),  # feet
        dict(co=(-0.032, -0.018, 0.012), r=0.026, size=(0.95, 1.30, 0.55)),
        dict(co=(0.028, -0.008, 0.030), r=0.022),                           # ankles
        dict(co=(-0.028, -0.008, 0.030), r=0.022),
    ]), threshold=0.32)
    body = to_mesh(body, 'Chombe')
    remesh(body, 0.0016, smooth_iter=4, lumps=0.0008, seed=1)
    body.parent = torso
    m_blue = clay('ClayBlue', blue)
    assign(body, m_blue)
    C['body'] = body
    bpy.context.view_layer.update()
    bb = [body.matrix_world @ v.co for v in body.data.vertices]
    zmax = max(v.z for v in bb)
    # front of the muzzle at mouth height
    mz = 0.092
    front = min((v.y for v in bb if abs(v.x) < 0.004 and abs(v.z - mz) < 0.003), default=-0.08)
    C['mouth_co'] = (0.0, front, mz)
    body.data.materials.clear()
    body.data.materials.append(clay('ClayBody', blue, patch=((0.55, 0.74, 0.95), (0.0, 0.050, 0.044, 0.040))))
    # eyes: big white clay balls set close together, black pupils, blue lids that blink
    m_white = clay('ClayWhite', (0.93, 0.92, 0.87), rough=0.45, marks=0.25, var=0.04)
    m_black = clay('ClayBlack', (0.03, 0.03, 0.035), rough=0.30, marks=0.25, var=0.0)
    C['eyes'] = []
    er = 0.0215
    for s in (1, -1):
        ex, ey, ez = 0.0225 * s, -0.050, 0.150
        # sink the eye so it sits in the clay, not on it
        surf = min((v.y for v in bb if abs(v.x - ex) < 0.003 and abs(v.z - ez) < 0.003), default=-0.06)
        ey = surf + er * 0.55
        piv = link(bpy.data.objects.new(f'EyePivot{s}', None))
        piv.parent = torso
        piv.location = (ex, ey, ez)
        e = ball(f'Eye{s}', er, (0, 0, 0))
        e.parent = piv
        assign(e, m_white)
        # pupil: a flattened black ball pressed on the front; it moves over the eye for gaze
        gz = link(bpy.data.objects.new(f'Gaze{s}', None))
        gz.parent = piv
        pu = ball(f'Pupil{s}', 0.0072, (0, -er * 0.93, 0.0015), seg=24)
        pu.scale = (1.0, 0.42, 1.0)
        pu.parent = gz
        assign(pu, m_black)
        hl = ball(f'Glint{s}', 0.0016, (0.002 * s, -er * 0.93 - 0.0028, 0.0045), seg=12)
        hl.parent = gz
        assign(hl, m_white)
        # lid: a shell of blue clay over the top of the eye, rotates down to blink
        lid_p = link(bpy.data.objects.new(f'LidPivot{s}', None))
        lid_p.parent = piv
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=er * 1.10)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0),
                               plane_no=(0, 0, 1), clear_inner=True)
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.0016)
        lid = mesh_obj(f'Lid{s}', bm)
        smooth_shade(lid)
        lid.parent = lid_p
        # a rolled rim on the lid edge
        rim = sausage(f'LidRim{s}', [(er * 1.12 * math.cos(t), er * 1.12 * math.sin(t), 0.0)
                                     for t in np.linspace(math.pi * 0.0, math.pi * 2.0, 25)], 0.0011)
        rim.parent = lid_p
        assign(lid, m_blue); assign(rim, m_blue)
        C['eyes'].append(dict(piv=piv, gaze=gz, lid=lid_p, side=s))
        # brow: a little sausage that lifts and tilts
        bp = link(bpy.data.objects.new(f'BrowPivot{s}', None))
        bp.parent = torso
        bp.location = (ex, ey + 0.002, ez + er + 0.0005)
        br = sausage(f'Brow{s}', [(-0.011, 0, -0.0012), (0, -0.0012, 0.0010), (0.011, 0, -0.0008)], 0.0021,
                     taper=[0.55, 1.0, 0.65])
        br.parent = bp
        br.scale = (s, 1, 1)
        assign(br, clay('ClayNavy', (0.10, 0.20, 0.48), marks=0.8))
        C['eyes'][-1]['brow'] = bp
    # horns: two stubby, round-tipped golden nubs
    m_yel = clay('ClayYellow', (0.92, 0.50, 0.02), marks=0.9, sss=0.05)
    for s in (1, -1):
        hm = metaball(f'HornMB{s}', [dict(co=(0, 0, 0), r=0.019),
                                      dict(co=(0.003 * s, 0, 0.012), r=0.016),
                                      dict(co=(0.007 * s, 0, 0.022), r=0.013),
                                      dict(co=(0.011 * s, 0, 0.030), r=0.011)], threshold=0.32)
        h = to_mesh(hm, f'Horn{s}')
        remesh(h, 0.0011, smooth_iter=4)
        h.location = (0.034 * s, 0.016, zmax - 0.014)
        h.rotation_euler = (0, math.radians(-24 * s), 0)
        h.parent = torso
        assign(h, m_yel)
    # arms: rolled sausages with mitten hands, pivoting at the shoulder
    C['arms'] = []
    for s in (1, -1):
        sh = link(bpy.data.objects.new(f'Shoulder{s}', None))
        sh.parent = torso
        sh.location = (0.057 * s, -0.004, 0.100)
        chain = []
        for i in range(12):
            u = i / 11
            chain.append(dict(co=(s * (0.010 * u + 0.008 * u * u), -0.006 * u, -0.004 - 0.044 * u), r=0.0128 - 0.0015 * u))
        chain.append(dict(co=(s * 0.020, -0.008, -0.054), r=0.016, size=(0.95, 0.8, 1.05)))   # mitten
        chain.append(dict(co=(s * 0.012, -0.018, -0.047), r=0.0075))                          # thumb
        am = metaball(f'ArmMB{s}', chain, res=0.0014, threshold=0.32)
        a = to_mesh(am, f'Arm{s}')
        remesh(a, 0.0012, smooth_iter=4, lumps=0.0005, seed=4 + s)
        a.parent = sh
        assign(a, m_blue)
        C['arms'].append(dict(sh=sh, side=s))
    # feet as their own lumps of clay, so they can step
    C['feet'] = []
    if separate_feet:
        for s in (1, -1):
            fm = metaball(f'FootMB{s}', [dict(co=(0, -0.010, 0.0), r=0.026, size=(0.95, 1.30, 0.55)),
                                         dict(co=(-0.004 * s, 0.0, 0.018), r=0.022)], threshold=0.32)
            ft = to_mesh(fm, f'Foot{s}')
            remesh(ft, 0.0014, smooth_iter=4, lumps=0.0006, seed=40 + s)
            fp = link(bpy.data.objects.new(f'FootPivot{s}', None))
            fp.parent = puppet
            fp.location = (0.032 * s, -0.008, 0.012)
            ft.parent = fp
            assign(ft, m_blue)
            C['feet'].append(dict(piv=fp, side=s, base=tuple(fp.location)))
    # mouths
    mats = dict(inner=clay('ClayMouth', (0.20, 0.04, 0.05), rough=0.5, marks=0.3, var=0.05),
                teeth=clay('ClayTeeth', (0.95, 0.94, 0.88), rough=0.42, marks=0.3, var=0.03),
                tongue=clay('ClayTongue', (0.86, 0.36, 0.40), rough=0.45, marks=0.6),
                lip=m_blue)
    face = dict(body=body, co=C['mouth_co'])
    C['mouths'] = {}
    for key, d in MOUTHS.items():
        if mouth_keys and key not in mouth_keys:
            continue
        for sm_i, smv in enumerate((0.0, 0.85)):
            objs = build_mouth(key, d, smv, face, mats)
            for o in objs:
                o.parent = torso
                o.matrix_parent_inverse = torso.matrix_world.inverted()
            C['mouths'][(key, sm_i)] = objs
    C['head'] = torso
    C['m_main'] = m_blue
    return C


def tibeb_material():
    """White cotton clay with coloured stripes pressed in, like a woven habesha border."""
    m = clay('ClayTibeb', (0.94, 0.92, 0.84), marks=0.8, var=0.04)
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
    base = p.inputs['Base Color'].links[0].from_socket
    tc = N.new('ShaderNodeTexCoord')
    sep = N.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Object'], sep.inputs[0])
    wv = N.new('ShaderNodeTexWave')
    wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'
    wv.inputs['Scale'].default_value = 1.0
    L.new(tc.outputs['Object'], wv.inputs['Vector'])
    # stripes along the band: angle around the neck -> repeating diamonds
    ang = N.new('ShaderNodeMath'); ang.operation = 'ARCTAN2'
    L.new(sep.outputs['Y'], ang.inputs[0]); L.new(sep.outputs['X'], ang.inputs[1])
    mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    L.new(ang.outputs[0], mul.inputs[0]); mul.inputs[1].default_value = 7.0
    tri = N.new('ShaderNodeMath'); tri.operation = 'PINGPONG'
    L.new(mul.outputs[0], tri.inputs[0]); tri.inputs[1].default_value = 0.5
    zz = N.new('ShaderNodeMath'); zz.operation = 'MULTIPLY_ADD'
    L.new(sep.outputs['Z'], zz.inputs[0]); zz.inputs[1].default_value = 160.0; zz.inputs[2].default_value = -20.5
    dia = N.new('ShaderNodeMath'); dia.operation = 'ABSOLUTE'
    sub = N.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'
    L.new(zz.outputs[0], sub.inputs[0]); L.new(tri.outputs[0], sub.inputs[1])
    L.new(sub.outputs[0], dia.inputs[0])
    ramp = N.new('ShaderNodeValToRGB')
    els = ramp.color_ramp.elements
    els[0].position = 0.0; els[0].color = (*lin((0.12, 0.45, 0.25)), 1)
    els[1].position = 0.28; els[1].color = (*lin((0.12, 0.45, 0.25)), 1)
    e = els.new(0.30); e.color = (*lin((0.95, 0.75, 0.15)), 1)
    e = els.new(0.45); e.color = (*lin((0.95, 0.75, 0.15)), 1)
    e = els.new(0.47); e.color = (*lin((0.80, 0.15, 0.12)), 1)
    e = els.new(0.62); e.color = (*lin((0.80, 0.15, 0.12)), 1)
    e = els.new(0.64); e.color = (1, 1, 1, 1)
    L.new(dia.outputs[0], ramp.inputs['Fac'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    mix.inputs['Factor'].default_value = 1.0
    L.new(base, mix.inputs['A']); L.new(ramp.outputs['Color'], mix.inputs['B'])
    L.new(mix.outputs['Result'], p.inputs['Base Color'])
    return m


# ---------------------------------------------------------------- the miniature set
def felt_material():
    m = bpy.data.materials.new('Felt')
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 9.0; n1.inputs['Detail'].default_value = 4
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*lin((0.12, 0.36, 0.04)), 1)
    ramp.color_ramp.elements[1].color = (*lin((0.26, 0.52, 0.06)), 1)
    L.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    L.new(ramp.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.95
    p.inputs['Sheen Weight'].default_value = 0.3
    p.inputs['Sheen Roughness'].default_value = 0.5
    p.inputs['Sheen Tint'].default_value = (*lin((0.8, 0.95, 0.6)), 1)
    fib = N.new('ShaderNodeTexNoise'); fib.inputs['Scale'].default_value = 2200.0; fib.inputs['Detail'].default_value = 1
    L.new(tc.outputs['Object'], fib.inputs['Vector'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.6; bump.inputs['Distance'].default_value = 0.0006
    L.new(fib.outputs['Fac'], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


def backdrop_material():
    """A painted sky card: soft gradient, brush texture and a few cotton-wool clouds painted on."""
    m = bpy.data.materials.new('Sky')
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    sep = N.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Generated'], sep.inputs[0])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*lin((0.62, 0.80, 0.92)), 1)
    ramp.color_ramp.elements[1].color = (*lin((0.10, 0.36, 0.80)), 1)
    L.new(sep.outputs['Z'], ramp.inputs['Fac'])
    br = N.new('ShaderNodeTexNoise'); br.inputs['Scale'].default_value = 30; br.inputs['Distortion'].default_value = 3
    L.new(tc.outputs['Object'], br.inputs['Vector'])
    cl = N.new('ShaderNodeTexNoise'); cl.inputs['Scale'].default_value = 3.2; cl.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], cl.inputs['Vector'])
    clr = N.new('ShaderNodeMapRange'); clr.inputs['From Min'].default_value = 0.56; clr.inputs['From Max'].default_value = 0.66
    L.new(cl.outputs['Fac'], clr.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(clr.outputs['Result'], mix.inputs['Factor'])
    L.new(ramp.outputs['Color'], mix.inputs['A'])
    mix.inputs['B'].default_value = (*lin((0.97, 0.97, 0.95)), 1)
    mix2 = N.new('ShaderNodeMix'); mix2.data_type = 'RGBA'; mix2.blend_type = 'OVERLAY'
    mix2.inputs['Factor'].default_value = 0.08
    L.new(mix.outputs['Result'], mix2.inputs['A']); L.new(br.outputs['Color'], mix2.inputs['B'])
    # the camera sees the painted card at a set brightness; it lends only a faint blue to the set
    em = N.new('ShaderNodeEmission')
    L.new(mix2.outputs['Result'], em.inputs['Color'])
    em.inputs['Strength'].default_value = 1.5
    lp = N.new('ShaderNodeLightPath')
    dim = N.new('ShaderNodeEmission')
    L.new(mix2.outputs['Result'], dim.inputs['Color'])
    dim.inputs['Strength'].default_value = 0.08
    mx = N.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
    L.new(dim.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N['Material Output'].inputs['Surface'])
    return m


def build_set(rnd):
    S = {}
    # tabletop of green felt, gently rolling
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=120, y_segments=120, size=1.2)
    for v in bm.verts:
        x, y = v.co.x, v.co.y
        # flat where the puppet stands (local y = -0.6 is the world origin), rolling further out
        d = math.hypot(x, y + 0.6)
        k = min(1.0, max(0.0, (d - 0.12) / 0.25))
        v.co.z = k * 0.012 * math.sin(x * 4.0 + 1.0) * math.cos(y * 3.0) + 0.04 * max(0, y - 0.2) ** 1.5
    g = mesh_obj('Ground', bm)
    g.location = (0, 0.6, 0.0)
    smooth_shade(g)
    assign(g, felt_material())
    # rolling clay hills behind
    hill_cols = [(0.36, 0.60, 0.20), (0.42, 0.66, 0.24), (0.30, 0.52, 0.18)]
    for i, (x, y, r, sz) in enumerate([(-0.55, 0.85, 0.42, (1.6, 0.6, 0.55)), (0.45, 0.95, 0.5, (1.8, 0.6, 0.48)),
                                       (0.0, 1.25, 0.6, (2.2, 0.6, 0.45))]):
        hm = metaball(f'HillMB{i}', [dict(co=(0, 0, 0), r=r, size=sz)], res=0.02)
        h = to_mesh(hm, f'Hill{i}')
        h.location = (x, y, -r * sz[2] * 0.55)
        smooth_shade(h)
        assign(h, clay(f'ClayHill{i}', hill_cols[i], marks=2.0, rough=0.7))
    # lollipop trees made of clay: a trunk and a lumpy crown
    for i, (x, y, s) in enumerate([(-0.34, 0.42, 1.0), (0.38, 0.55, 1.2), (-0.62, 0.75, 1.4), (0.75, 0.85, 1.3)]):
        tr = sausage(f'Trunk{i}', [(0, 0, 0), (0.004, 0, 0.06 * s), (0, 0.002, 0.12 * s)], 0.009 * s)
        tr.location = (x, y, 0)
        assign(tr, clay(f'ClayTrunk{i}', (0.45, 0.29, 0.16), marks=1.5))
        cm = metaball(f'CrownMB{i}', [dict(co=(rnd.uniform(-1, 1) * 0.02 * s, rnd.uniform(-1, 1) * 0.02 * s,
                                               rnd.uniform(-1, 1) * 0.015 * s), r=0.045 * s * rnd.uniform(0.8, 1.1)) for _ in range(5)],
                       res=0.004)
        cr = to_mesh(cm, f'Crown{i}')
        remesh(cr, 0.004, smooth_iter=3, lumps=0.003, seed=10 + i)
        cr.location = (x, y, 0.15 * s)
        assign(cr, clay(f'ClayLeaf{i}', (0.18, 0.46, 0.16) if i % 2 else (0.25, 0.55, 0.18), marks=1.6))
    # little clay flowers dotted on the felt
    fcols = [(0.98, 0.85, 0.20), (0.95, 0.45, 0.60), (0.98, 0.98, 0.95), (0.95, 0.55, 0.15)]
    fm = [clay(f'ClayFlower{i}', c, marks=0.6) for i, c in enumerate(fcols)]
    for i in range(46):
        x, y = rnd.uniform(-0.5, 0.5), rnd.uniform(-0.05, 0.6)
        if abs(x) < 0.12 and y < 0.12:
            continue
        b = ball(f'Flower{i}', 0.0045, (x, y, 0.004), seg=12)
        b.scale = (1, 1, 0.7)
        assign(b, fm[i % len(fm)])
    # wooden fence posts (balsa)
    wood = clay('Balsa', (0.80, 0.66, 0.46), marks=0.5, rough=0.8)
    for i in range(9):
        x = -0.48 + i * 0.12
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        p = mesh_obj(f'Post{i}', bm)
        p.scale = (0.008, 0.008, 0.07)
        p.location = (x, 0.36 + 0.02 * math.sin(i), 0.035)
        p.rotation_euler = (0, rnd.uniform(-0.05, 0.05), 0)
        bv = p.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.15; bv.segments = 2
        assign(p, wood)
    for zrail in (0.025, 0.055):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        r = mesh_obj('Rail', bm)
        r.scale = (1.0, 0.005, 0.006)
        r.location = (0, 0.355, zrail)
        bv = r.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.2; bv.segments = 2
        assign(r, wood)
    # painted sky card, curved behind the set
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=60, y_segments=8, size=1.0)
    for v in bm.verts:
        u = v.co.x
        v.co = Vector((u * 2.6, 1.9 - 0.9 * (1 - u * u), (v.co.y + 1) * 0.75 - 0.05))
    sky = mesh_obj('SkyCard', bm)
    smooth_shade(sky)
    assign(sky, backdrop_material())
    return S


def build_letter(text, co, color):
    """A big clay letter (Ge'ez fidel) standing on a little clay base."""
    font = bpy.data.fonts.load(os.path.join(KIDS, 'assets', 'fonts', 'NotoSansEthiopic.ttf'))
    cu = bpy.data.curves.new('Letter', 'FONT')
    cu.body = text
    cu.font = font
    cu.size = 0.11
    cu.extrude = 0.016
    cu.bevel_depth = 0.004
    cu.bevel_resolution = 3
    cu.align_x = 'CENTER'
    o = link(bpy.data.objects.new('Letter', cu))
    o.rotation_euler = (math.radians(90), 0, 0)
    bpy.context.view_layer.update()
    L = to_mesh(o, 'LetterMesh')
    remesh(L, 0.0012, smooth_iter=8, lumps=0.0006, seed=30)
    # put its base on the ground
    bpy.context.view_layer.update()
    zs = [(L.matrix_world @ v.co).z for v in L.data.vertices]
    L.location = (co[0], co[1], co[2] - min(zs) + 0.008)
    assign(L, clay('ClayLetter', color, marks=1.3))
    base = metaball('BaseMB', [dict(co=(0, 0, 0), r=0.04, size=(1.4, 0.8, 0.22))], res=0.002)
    base = to_mesh(base, 'LetterBase')
    remesh(base, 0.0015, smooth_iter=3, lumps=0.0006, seed=31)
    base.location = (co[0], co[1], 0.004)
    assign(base, clay('ClayBase', (0.95, 0.55, 0.20), marks=1.2))
    return L


# ---------------------------------------------------------------- performance
def load_cues(name):
    return json.load(open(os.path.join(KIDS, 'human', 'cues', name + '.json')))['mouthCues']


def audio_features(path):
    """Loudness (dB) and brightness (spectral centroid, Hz) every 10 ms."""
    import soundfile as sf
    x, sr = sf.read(path)
    if x.ndim > 1:
        x = x.mean(1)
    hop = sr // 100
    win = np.hanning(hop * 4)
    rms, cen = [], []
    for i in range(0, len(x), hop):
        seg = x[max(0, i - hop * 2): i + hop * 2]
        if len(seg) < hop * 4:
            seg = np.pad(seg, (0, hop * 4 - len(seg)))
        rms.append(20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-6))
        sp = np.abs(np.fft.rfft(seg * win))
        f = np.fft.rfftfreq(len(seg), 1 / sr)
        band = (f > 200) & (f < 5000)
        cen.append(float((sp[band] * f[band]).sum() / (sp[band].sum() + 1e-9)))
    return np.array(rms), np.array(cen)


def performance(shot):
    """Per-frame mouth, smile and blink. Poses are held on twos (frame f uses pose f - f % 2).
    The mouth for each pose comes from the voice itself: how open from its loudness over the pose,
    rounded or spread from its brightness, with Rhubarb's consonant shapes (closed lips for m/b/p,
    teeth on lip for f/v, tongue up for l, puckered for w/oo) kept where it hears them."""
    n = shot['frames']
    beats = shot.get('beats', {})
    voice = os.path.join(KIDS, 'samples', 'voices', shot.get('voice', 'edge_mekdes_child'), 'audio')
    mouth = ['X'] * n
    talk = np.zeros(n)
    lead = 0.04
    for ln in shot['lines']:
        cues = load_cues(ln['line'])
        rms, cen = audio_features(os.path.join(voice, ln['line'] + '.wav'))
        end = cues[-1]['start'] if cues[-1]['value'] == 'X' else cues[-1]['end']
        for f in range(0, n, 2):
            t0 = f / FPS - ln['at'] + lead
            t1 = t0 + 2 / FPS
            if t1 < 0 or t0 > end:
                continue
            i0, i1 = max(0, int(t0 * 100)), min(len(rms), int(t1 * 100) + 1)
            if i1 <= i0:
                continue
            db = float(rms[i0:i1].max())
            o = max(0.0, min(1.0, (db + 40.0) / 26.0))
            c = float(np.median(cen[i0:i1]))
            tm = (t0 + t1) / 2
            cue = 'X'
            for cc in cues:
                if cc['start'] <= tm < cc['end']:
                    cue = cc['value']
            if ln['line'] == 'le' and t0 < 0.08:
                cue = 'H'          # the l in "le": tongue up behind the teeth
            if cue in ('A', 'F', 'G', 'H') and o > 0.08:
                v = cue
            elif o < 0.12:
                v = 'A' if 0 < t0 < end - 0.05 else 'X'
            elif o < 0.38:
                v = 'B'
            elif o < 0.66:
                v = 'E' if c < 620 else 'C'
            else:
                v = 'E' if c < 560 else 'D'
            mouth[f] = v
            if f + 1 < n:
                mouth[f + 1] = v
            talk[f:f + 2] = 1.0 if v != 'X' else 0.0
        # never hold the same open shape for more than 3 poses: alternate with a half-open beat
        for f in range(4, n, 2):
            if mouth[f] in ('C', 'D', 'B') and mouth[f] == mouth[f - 2] == mouth[f - 4]:
                mouth[f - 2] = {'C': 'B', 'D': 'C', 'B': 'C'}[mouth[f]]
                mouth[f - 1] = mouth[f - 2]
    print('mouths', ''.join(mouth[::2]), flush=True)
    smile = np.zeros(n)
    for a, b, v in beats.get('smile', []):
        smile[max(0, a):min(n, b)] = v
    blink = np.zeros(n)
    for b in beats.get('blinks', []):
        for f, v in zip(range(b, b + 6), (0.5, 1.0, 1.0, 0.55, 0.2, 0.0)):
            if 0 <= f < n:
                blink[f] = max(blink[f], v)
    return dict(mouth=mouth, talk=talk, smile=smile, blink=blink)


def keyed(track, f, n, default):
    """Smoothstep interpolation over [[frame, value...], ...] keys."""
    if not track:
        return default
    if f <= track[0][0]:
        return np.array(track[0][1:], float)
    for (f0, *a), (f1, *b) in zip(track, track[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / max(1, f1 - f0)
            u = u * u * (3 - 2 * u)
            return np.array(a, float) * (1 - u) + np.array(b, float) * u
    return np.array(track[-1][1:], float)


def pose(C, shot, perf, f):
    """Set the puppet for frame f (already rounded to its pose)."""
    beats = shot.get('beats', {})
    n = shot['frames']
    rnd = random.Random(1000 + f)
    t = f / FPS
    talk = perf['talk']
    # body: a slow sway, a little bounce on speech onsets, squash on each stress
    onset = max(0.0, talk[f] - (talk[f - 4] if f >= 4 else 0.0))
    sway = keyed(beats.get('lean'), f, n, np.zeros(3))
    C['puppet'].rotation_euler = (math.radians(sway[0] + 1.2 * math.sin(t * 1.7)),
                                  math.radians(sway[1] + 1.5 * math.sin(t * 1.1 + 0.7)),
                                  math.radians(sway[2]))
    sq = 1.0 + 0.025 * math.sin(t * 3.1) * (0.4 + 0.6 * talk[f]) - 0.03 * onset
    C['torso'].scale = (1.0 / math.sqrt(sq), 1.0 / math.sqrt(sq), sq)
    # arms
    for arm in C['arms']:
        s = arm['side']
        key = beats.get('arm_r' if s < 0 else 'arm_l')
        a = keyed(key, f, n, np.array([0.0, 0.0, 0.0]))
        wave = 0.0
        for w0, w1 in beats.get('wave_r' if s < 0 else 'wave_l', []):
            if w0 <= f <= w1:
                wave = 18.0 * math.sin((f - w0) * 0.9)
        arm['sh'].rotation_euler = (math.radians(a[0]), math.radians(-s * (a[1] + wave) - s * 2.0 * math.sin(t * 2.0)),
                                    math.radians(s * a[2]))
    # eyes
    g = keyed(beats.get('gaze'), f, n, np.zeros(2))
    for e in C['eyes']:
        s = e['side']
        e['gaze'].rotation_euler = (math.radians(-g[1]), 0, math.radians(g[0]))
        b = perf['blink'][f]
        sm = perf['smile'][f]
        rest = 62.0 - 10.0 * sm
        e['lid'].rotation_euler = (math.radians(-(rest + (180.0 - rest) * 0.0) - b * (176 - rest)), 0, 0)
        e['lid'].rotation_euler = (math.radians(-(rest - b * (rest + 70.0))), 0, 0)
        br = keyed(beats.get('brows'), f, n, np.array([0.0]))[0]
        e['brow'].location.z = e['brow'].location.z  # unchanged base
        e['brow'].delta_location = (0, 0, 0.0025 * br + 0.0012 * sm - 0.0008 * b)
        e['brow'].rotation_euler = (0, math.radians(-s * (8.0 * br - 4.0 * sm)), 0)
    # mouth swap
    key = perf['mouth'][f]
    smi = 1 if perf['smile'][f] > 0.4 else 0
    for (k, si), objs in C['mouths'].items():
        hide = not (k == key and si == smi)
        for o in objs:
            o.hide_render = hide
            o.hide_viewport = hide
    # boil: the hand marks shift a touch between poses
    for m in BOIL_MATS:
        m.node_tree.nodes['Boil'].outputs[0].default_value = (f // 2) * 0.031
    # a tiny random nudge of the puppet per pose, like a hand moving it between frames
    C['puppet'].location = (rnd.uniform(-1, 1) * 0.0002, rnd.uniform(-1, 1) * 0.0002, 0)


# ---------------------------------------------------------------- scene
def build(shot):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    rnd = random.Random(shot.get('seed', 3))
    build_set(rnd)
    C = build_chombe()
    C['puppet'].location = (0, 0, 0)
    C['puppet'].rotation_euler = (0, 0, math.radians(shot.get('face_yaw', 0)))
    if shot.get('letter'):
        build_letter(shot['letter'], shot.get('letter_at', (0.13, 0.04, 0.0)), (0.95, 0.42, 0.16))
    # lights: a big soft key (a diffused studio lamp), a cool fill, a warm rim kicker
    def area(name, loc, tgt, power, size, color):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = power
        ld.size = size
        ld.color = color
        o = link(bpy.data.objects.new(name, ld))
        o.location = loc
        d = Vector(tgt) - Vector(loc)
        o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        return o
    area('Key', (-0.55, -0.70, 0.75), (0, 0, 0.10), 70, 0.50, (1.0, 0.93, 0.84))
    area('Fill', (0.75, -0.55, 0.30), (0, 0, 0.10), 9, 0.9, (0.85, 0.92, 1.0))
    area('Rim', (0.30, 0.55, 0.45), (0, 0, 0.14), 55, 0.25, (1.0, 0.88, 0.70))
    area('SkyFill', (0, 1.0, 1.2), (0, 1.5, 0.3), 14, 1.6, (0.9, 0.95, 1.0))
    w = bpy.data.worlds.new('W'); sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*lin((0.70, 0.78, 0.86)), 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.06
    # camera: a real lens at miniature scale, so depth of field falls off the way it does on a stage
    cd = bpy.data.cameras.new('Cam')
    cam = link(bpy.data.objects.new('Cam', cd))
    sc.camera = cam
    cd.lens = shot.get('lens', 50)
    cd.sensor_width = 36
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = shot.get('fstop', 4.0)
    cd.clip_start = 0.01
    focus = link(bpy.data.objects.new('Focus', None))
    focus.location = shot.get('focus', (0, -0.05, 0.13))
    cd.dof.focus_object = focus
    C['cam'] = cam
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 6
    sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Punchy'
    sc.view_settings.exposure = shot.get('exposure', -0.5)
    sc.render.film_transparent = False
    sc.render.use_motion_blur = False   # stop-motion frames are still photographs
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '16'
    return C


def place_camera(C, shot, f):
    n = shot['frames']
    a, b = Vector(shot['cam']), Vector(shot.get('cam_end', shot['cam']))
    u = f / max(1, n - 1)
    u = u * u * (3 - 2 * u)
    p = a.lerp(b, u)
    if os.environ.get('CAMOVR'):
        v = [float(x) for x in os.environ['CAMOVR'].split(',')]
        p = Vector(v[:3])
        C['cam'].data.lens = v[6]
        tgt = Vector(v[3:6])
    else:
        tgt = Vector(shot['target'])
    C['cam'].location = p
    C['cam'].rotation_euler = (tgt - p).to_track_quat('-Z', 'Y').to_euler()


def main():
    mode, shot_path = sys.argv[1], sys.argv[2]
    shot = json.load(open(shot_path))
    res = '1280x720'
    samples = 64
    if '--res' in sys.argv:
        res = sys.argv[sys.argv.index('--res') + 1]
    if '--samples' in sys.argv:
        samples = int(sys.argv[sys.argv.index('--samples') + 1])
    W, H = (int(x) for x in res.split('x'))
    C = build(shot)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.cycles.samples = samples
    perf = performance(shot)
    if mode == 'still':
        f = int(sys.argv[3])
        f -= f % 2
        pose(C, shot, perf, f)
        place_camera(C, shot, f)
        sc.render.filepath = os.path.abspath(sys.argv[4])
        bpy.ops.render.render(write_still=True)
        print('wrote', sc.render.filepath)
    elif mode == 'frames':
        frames = sorted({int(x) - int(x) % 2 for x in sys.argv[3].split(',') if x.strip()})
        out = sys.argv[4]
        os.makedirs(out, exist_ok=True)
        for f in frames:
            pose(C, shot, perf, f)
            place_camera(C, shot, f)
            p = os.path.abspath(os.path.join(out, f'f{f:05d}.png'))
            sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            if f + 1 < shot['frames']:
                shutil.copy(p, os.path.join(out, f'f{f + 1:05d}.png'))
            print('frame', f, flush=True)
    elif mode == 'blend':
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[3]))


if __name__ == '__main__':
    main()
