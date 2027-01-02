"""The meadow for "The Race", rebuilt: a real sky and sun, rolling clay grass with tufts, a rutted dirt track,
far hills that fade into the haze, flat-topped acacias and the big shade tree. Same miniature scale as the
puppets (they stand about 0.2 tall), track along +x from the start line (x = 0) to the finish (x = XF)."""
import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Vector

import puppet as pp

cl, fm = pp.cl, pp.fm
lin, link, mesh_obj, smooth_shade, assign = cl.lin, cl.link, cl.mesh_obj, cl.smooth_shade, cl.assign
clay, metaball, to_mesh, remesh, sausage, ball = cl.clay, cl.metaball, cl.to_mesh, cl.remesh, cl.sausage, cl.ball

XF = 2.6
TREE = (1.25, 0.30)
HAZE = (0.70, 0.80, 0.90)


# ---------------------------------------------------------------- terrain height, used by everything that stands on it
def ground_z(x, y):
    k = min(1.0, max(0.0, (abs(y) - 0.22) / 0.7))
    z = k * (0.022 * math.sin(x * 2.1 + 1.0) * math.cos(y * 1.6) + 0.010 * math.sin(x * 4.7 - y * 3.1))
    z += 0.16 * max(0.0, y - 1.1) ** 1.25 + 0.08 * max(0.0, -y - 1.2) ** 1.3
    return z


# ---------------------------------------------------------------- materials
def _nodes(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']


def haze(m, N, L, shader_out, start, depth, color=HAZE, strength=0.85, amount=0.75):
    """Mix a surface toward the sky colour with distance from the camera: aerial perspective."""
    cam = N.new('ShaderNodeCameraData')
    mr = N.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = start
    mr.inputs['From Max'].default_value = start + depth
    mr.inputs['To Max'].default_value = amount
    L.new(cam.outputs['View Distance'], mr.inputs['Value'])
    em = N.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = (*lin(color), 1)
    em.inputs['Strength'].default_value = strength
    mx = N.new('ShaderNodeMixShader')
    L.new(mr.outputs['Result'], mx.inputs['Fac'])
    L.new(shader_out, mx.inputs[1])
    L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N['Material Output'].inputs['Surface'])


def grass_material(name='ClayGrass', c0=(0.16, 0.36, 0.06), c1=(0.36, 0.56, 0.10), dry=(0.58, 0.56, 0.22),
                   haze_start=3.0, haze_depth=14.0):
    """Hand-pressed clay grass: thumb-stroke bumps, patchy colour, sun-dried yellow where the ground rises."""
    m, N, L, p = _nodes(name)
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 3.0; n1.inputs['Detail'].default_value = 4
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (*lin(c0), 1)
    ramp.color_ramp.elements[1].position = 0.70
    ramp.color_ramp.elements[1].color = (*lin(c1), 1)
    L.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 0.8; n2.inputs['Detail'].default_value = 2
    L.new(tc.outputs['Object'], n2.inputs['Vector'])
    dm = N.new('ShaderNodeMapRange'); dm.inputs['From Min'].default_value = 0.52; dm.inputs['From Max'].default_value = 0.70
    L.new(n2.outputs['Fac'], dm.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(dm.outputs['Result'], mix.inputs['Factor'])
    L.new(ramp.outputs['Color'], mix.inputs['A'])
    mix.inputs['B'].default_value = (*lin(dry), 1)
    # strokes: stretched noise, like a modelling tool dragged through the clay
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 5.0, 1.0)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    st = N.new('ShaderNodeTexNoise'); st.inputs['Scale'].default_value = 140.0; st.inputs['Detail'].default_value = 3
    st.inputs['Distortion'].default_value = 0.6
    L.new(mp.outputs['Vector'], st.inputs['Vector'])
    fine = N.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 900.0; fine.inputs['Detail'].default_value = 2
    L.new(tc.outputs['Object'], fine.inputs['Vector'])
    occ = N.new('ShaderNodeMix'); occ.data_type = 'RGBA'; occ.blend_type = 'MULTIPLY'
    occ.inputs['Factor'].default_value = 0.35
    L.new(mix.outputs['Result'], occ.inputs['A'])
    L.new(st.outputs['Fac'], occ.inputs['B'])
    L.new(occ.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.88
    p.inputs['Subsurface Weight'].default_value = 0.05
    p.inputs['Sheen Weight'].default_value = 0.25
    p.inputs['Sheen Tint'].default_value = (*lin((0.85, 0.95, 0.6)), 1)
    b1 = N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value = 0.55; b1.inputs['Distance'].default_value = 0.004
    L.new(st.outputs['Fac'], b1.inputs['Height'])
    b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = 0.3; b2.inputs['Distance'].default_value = 0.0008
    L.new(fine.outputs['Fac'], b2.inputs['Height'])
    L.new(b1.outputs['Normal'], b2.inputs['Normal'])
    L.new(b2.outputs['Normal'], p.inputs['Normal'])
    haze(m, N, L, p.outputs[0], haze_start, haze_depth)
    return m


def dirt_material():
    m, N, L, p = _nodes('ClayDirt')
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 9.0; n1.inputs['Detail'].default_value = 5
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*lin((0.42, 0.27, 0.15)), 1)
    ramp.color_ramp.elements[1].color = (*lin((0.66, 0.48, 0.30)), 1)
    L.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    vor = N.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 300.0
    L.new(tc.outputs['Object'], vor.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value = 0.3
    L.new(vor.outputs['Distance'], mr.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs['Factor'].default_value = 0.3
    L.new(ramp.outputs['Color'], mix.inputs['A']); L.new(mr.outputs['Result'], mix.inputs['B'])
    L.new(mix.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.97
    b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 0.8; b.inputs['Distance'].default_value = 0.0015
    L.new(vor.outputs['Distance'], b.inputs['Height'])
    L.new(b.outputs['Normal'], p.inputs['Normal'])
    haze(m, N, L, p.outputs[0], 3.0, 14.0)
    return m


def far_material(name, color, start, depth):
    """Far hills and trees: plain clay that sinks into the haze."""
    m, N, L, p = _nodes(name)
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 1.4; n1.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    c = Vector(color)
    ramp.color_ramp.elements[0].color = (*lin(tuple(c * 0.80)), 1)
    ramp.color_ramp.elements[1].color = (*lin(tuple(c * 1.10)), 1)
    L.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    L.new(ramp.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.9
    st = N.new('ShaderNodeTexNoise'); st.inputs['Scale'].default_value = 40.0; st.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], st.inputs['Vector'])
    b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 0.4; b.inputs['Distance'].default_value = 0.02
    L.new(st.outputs['Fac'], b.inputs['Height'])
    L.new(b.outputs['Normal'], p.inputs['Normal'])
    haze(m, N, L, p.outputs[0], start, depth)
    return m


# ---------------------------------------------------------------- pieces
def terrain():
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=300, y_segments=220, size=1.0)
    for v in bm.verts:
        # denser near the track: warp the grid so rows bunch round y = 0
        u = v.co.y
        y = 0.3 + 4.2 * u + 1.6 * u ** 3 if u > 0 else 0.3 + 2.6 * u + 0.8 * u ** 3
        x = XF / 2 + v.co.x * 6.0
        v.co = Vector((x, y, ground_z(x, y)))
    g = mesh_obj('Ground', bm)
    smooth_shade(g)
    assign(g, grass_material())
    return g


def track():
    bm = bmesh.new()
    nx, ny = 320, 10
    rows = []
    for i in range(nx + 1):
        x = -1.2 + (XF + 2.4) * i / nx
        w = 0.110 + 0.008 * math.sin(x * 19.0) + 0.005 * math.sin(x * 47.0 + 1.3)
        yc = 0.006 * math.sin(x * 7.0)
        row = []
        for j in range(ny + 1):
            u = -1 + 2 * j / ny
            y = yc + u * w
            rut = -0.0016 * math.exp(-((abs(u) - 0.45) / 0.12) ** 2)       # two wheel ruts
            edge = 0.0022 * max(0.0, abs(u) - 0.85) / 0.15                   # the grass edge lips over
            row.append(bm.verts.new((x, y, ground_z(x, y) + 0.0012 + rut + edge + 0.0006 * math.sin(x * 90 + u * 7))))
        rows.append(row)
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    t = mesh_obj('Track', bm)
    smooth_shade(t)
    assign(t, dirt_material())
    return t


def tuft_protos(rnd, n=6):
    """A handful of clay grass tufts: tapered rolled blades fanned out from one root."""
    greens = [clay('Tuft0', (0.20, 0.42, 0.07), marks=0.6), clay('Tuft1', (0.30, 0.52, 0.10), marks=0.6),
              clay('Tuft2', (0.46, 0.55, 0.16), marks=0.6)]
    protos = []
    for k in range(n):
        blades = []
        nb = rnd.randint(9, 15)
        h0 = rnd.uniform(0.012, 0.024)
        for b in range(nb):
            a = 2 * math.pi * b / nb + rnd.uniform(-0.3, 0.3)
            lean = rnd.uniform(0.25, 0.6)
            h = h0 * rnd.uniform(0.7, 1.1)
            pts = []
            for i in range(5):
                u = i / 4
                r = lean * h * u * u
                pts.append((r * math.cos(a), r * math.sin(a), h * u))
            s = sausage(f'Blade{k}_{b}', pts, 0.0011, taper=[1.0, 0.9, 0.7, 0.45, 0.15], res=6)
            blades.append(s)
        bpy.ops.object.select_all(action='DESELECT')
        for s in blades:
            s.select_set(True)
        bpy.context.view_layer.objects.active = blades[0]
        bpy.ops.object.convert(target='MESH')
        bpy.ops.object.join()
        t = bpy.context.view_layer.objects.active
        t.name = f'TuftProto{k}'
        smooth_shade(t)
        assign(t, greens[k % 3])
        t.location = (0, 0, -50)
        protos.append(t)
    return protos


def scatter(protos, rnd, n, region, avoid=None, scale=(0.7, 1.4), name='Tuft'):
    """Linked copies (one mesh, many objects) so thousands cost almost nothing."""
    out = []
    x0, x1, y0, y1 = region
    tries = 0
    while len(out) < n and tries < n * 6:
        tries += 1
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if avoid and avoid(x, y):
            continue
        p = rnd.choice(protos)
        o = bpy.data.objects.new(f'{name}{len(out)}', p.data)
        link(o)
        s = rnd.uniform(*scale)
        o.scale = (s, s, s * rnd.uniform(0.8, 1.2))
        o.rotation_euler = (rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), rnd.uniform(0, 6.28))
        o.location = (x, y, ground_z(x, y) - 0.001)
        out.append(o)
    return out


def hills(rnd):
    """Three bands of rolling ridges behind the meadow and one in front-left, fading with distance."""
    bands = [(3.2, 0.55, (0.28, 0.46, 0.14), 4.0, 16.0), (5.5, 1.10, (0.26, 0.40, 0.18), 4.0, 16.0),
             (9.5, 2.20, (0.30, 0.38, 0.30), 4.0, 16.0)]
    out = []
    for bi, (dist, height, col, hs, hd) in enumerate(bands):
        bm = bmesh.new()
        nx, ny = 240, 24
        rows = []
        ph = rnd.uniform(0, 6)
        for i in range(nx + 1):
            x = XF / 2 - 14 + 28 * i / nx
            ridge = height * (0.55 + 0.30 * math.sin(x * 0.45 / (bi + 1) + ph) + 0.15 * math.sin(x * 1.3 / (bi + 1) + 2 * ph))
            row = []
            for j in range(ny + 1):
                u = j / ny                              # 0 at the front foot, 1 behind the crest
                z = ridge * math.sin(math.pi * min(1.0, u * 1.25)) ** 0.8
                y = dist + 1.6 * (bi + 1) * u
                row.append(bm.verts.new((x, y, z - 0.05)))
            rows.append(row)
        for i in range(nx):
            for j in range(ny):
                bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
        h = mesh_obj(f'Ridge{bi}', bm)
        smooth_shade(h)
        assign(h, far_material(f'RidgeClay{bi}', col, hs, hd))
        out.append(h)
    return out


def acacia(name, x, y, s, rnd, bark, leaf):
    """A flat-topped highland acacia: a leaning trunk that forks, and a wide flat crown."""
    z0 = ground_z(x, y)
    lean = rnd.uniform(-0.04, 0.04) * s
    trunk = sausage(f'{name}Trunk', [(x, y, z0), (x + lean, y, z0 + 0.10 * s), (x + 2 * lean, y, z0 + 0.20 * s)],
                    0.010 * s, taper=[1.4, 1.0, 0.8])
    assign(trunk, bark)
    top = (x + 2 * lean, y, z0 + 0.20 * s)
    branches = [trunk]
    for k in range(3):
        a = k * 2.1 + rnd.uniform(-0.4, 0.4)
        e = (top[0] + 0.07 * s * math.cos(a), top[1] + 0.05 * s * math.sin(a), top[2] + 0.08 * s)
        br = sausage(f'{name}Br{k}', [top, ((top[0] + e[0]) / 2, (top[1] + e[1]) / 2, top[2] + 0.05 * s), e], 0.0055 * s,
                     taper=[1.0, 0.8, 0.6])
        assign(br, bark)
        branches.append(br)
    els = []
    for k in range(9):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 0.10) * s
        els.append(dict(co=(top[0] + r * math.cos(a), top[1] + r * math.sin(a) * 0.8, top[2] + 0.085 * s + rnd.uniform(-0.01, 0.01) * s),
                        r=0.06 * s * rnd.uniform(0.8, 1.1), size=(1.4, 1.2, 0.38)))
    cr = to_mesh(metaball(f'{name}CrownMB', els, res=0.004 * s), f'{name}Crown')
    remesh(cr, 0.0035 * s, smooth_iter=3, lumps=0.003 * s, seed=rnd.randint(0, 99))
    assign(cr, leaf)
    return [cr] + branches


def shade_tree(rnd, bark, leaf):
    """The big round shade tree where Bubu naps: thick trunk, roots, a heavy crown."""
    tx, ty = TREE
    z0 = ground_z(tx, ty)
    trunk = sausage('BigTrunk', [(tx, ty, z0 - 0.01), (tx + 0.006, ty, z0 + 0.12), (tx - 0.006, ty + 0.004, z0 + 0.24),
                                 (tx, ty, z0 + 0.32)], 0.030, taper=[1.5, 1.0, 0.9, 0.8])
    assign(trunk, bark)
    parts = [trunk]
    for k in range(5):
        a = k * 1.256 + rnd.uniform(-0.2, 0.2)
        r = sausage(f'Root{k}', [(tx, ty, z0 + 0.03), (tx + 0.04 * math.cos(a), ty + 0.04 * math.sin(a), z0 + 0.006),
                                 (tx + 0.07 * math.cos(a), ty + 0.07 * math.sin(a), z0 - 0.004)], 0.010, taper=[1.0, 0.7, 0.3])
        assign(r, bark)
        parts.append(r)
    els = [dict(co=(tx + rnd.uniform(-0.10, 0.10), ty + rnd.uniform(-0.07, 0.07), z0 + 0.40 + rnd.uniform(-0.05, 0.06)),
                r=0.10 * rnd.uniform(0.8, 1.1)) for _ in range(10)]
    cr = to_mesh(metaball('BigCrownMB', els, res=0.006), 'BigCrown')
    remesh(cr, 0.005, smooth_iter=3, lumps=0.005, seed=21)
    assign(cr, leaf)
    parts.append(cr)
    return parts


def banner_material():
    """Square black and white checks, about 22 along the banner and 4 down it."""
    m = bpy.data.materials.new('Banner3')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    sep = N.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Object'], sep.inputs[0])     # banner verts are in world units: y runs along it, z down it
    def cells(out, n):
        mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = n
        L.new(out, mul.inputs[0])
        fl = N.new('ShaderNodeMath'); fl.operation = 'FLOOR'
        L.new(mul.outputs[0], fl.inputs[0])
        return fl.outputs[0]
    add = N.new('ShaderNodeMath'); add.operation = 'ADD'
    L.new(cells(sep.outputs['Y'], 66), add.inputs[0]); L.new(cells(sep.outputs['Z'], 66), add.inputs[1])
    md = N.new('ShaderNodeMath'); md.operation = 'FLOORED_MODULO'; md.inputs[1].default_value = 2.0
    L.new(add.outputs[0], md.inputs[0])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(md.outputs[0], mix.inputs['Factor'])
    mix.inputs['A'].default_value = (*lin((0.95, 0.94, 0.90)), 1)
    mix.inputs['B'].default_value = (*lin((0.05, 0.05, 0.06)), 1)
    L.new(mix.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.85
    p.inputs['Sheen Weight'].default_value = 0.4
    return m


def finish_line():
    """Red posts, a checked banner, a ribbon in two halves on pivots that swing apart when broken."""
    S = {}
    red = clay('PostRed', (0.80, 0.14, 0.10), marks=0.9)
    yel = clay('KnobY', (0.98, 0.78, 0.10))
    for s in (1, -1):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.010, radius2=0.008, depth=0.30)
        p = mesh_obj(f'FinishPost{s}', bm)
        p.location = (XF, 0.17 * s, ground_z(XF, 0.17 * s) + 0.15)
        smooth_shade(p); assign(p, red)
        b = ball(f'FinishKnob{s}', 0.012, (XF, 0.17 * s, p.location.z + 0.155), seg=16)
        assign(b, yel)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=30, y_segments=4, size=1.0, calc_uvs=True)
    for v in bm.verts:
        v.co = Vector((XF + 0.004 * math.sin(v.co.x * 6), v.co.x * 0.165, 0.262 + v.co.y * 0.030 - 0.008 * (1 - v.co.x ** 2)))
    ban = mesh_obj('Banner', bm)
    smooth_shade(ban)
    ban.modifiers.new('Sol', 'SOLIDIFY').thickness = 0.002
    assign(ban, banner_material())
    rib = clay('Ribbon', (0.92, 0.10, 0.18), marks=0.5, rough=0.5)
    S['ribbon'] = []
    for s in (1, -1):
        pv = fm.empty(f'RibbonPivot{s}', (XF, 0.17 * s, 0.085))
        bm = bmesh.new()
        n = 24
        prev = None
        for i in range(n + 1):
            u = i / n
            y = 0.17 * s * (1 - u)
            z = 0.085 - 0.010 * math.sin(math.pi * u * 0.5)
            a = bm.verts.new((XF - 0.0012, y, z + 0.006)); b = bm.verts.new((XF - 0.0012, y, z - 0.006))
            if prev:
                bm.faces.new((prev[0], prev[1], b, a))
            prev = (a, b)
        r = mesh_obj(f'Ribbon{s}', bm)
        r.modifiers.new('Sol', 'SOLIDIFY').thickness = 0.0016
        smooth_shade(r); assign(r, rib)
        fm.attach(r, pv)
        S['ribbon'].append(dict(piv=pv, side=s))
    # chalk start and finish lines across the track
    chalk = clay('Chalk', (0.96, 0.95, 0.92), marks=0.6, rough=0.9)
    for nm, x in (('Start', 0.0), ('Finish', XF)):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        ln = mesh_obj(nm + 'Line', bm)
        ln.scale = (0.022, 0.40, 0.0010)
        ln.location = (x, 0.0, ground_z(x, 0) + 0.0021)
        bv = ln.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.3; bv.segments = 2
        assign(ln, chalk)
    return S


def stones_and_flowers(rnd):
    rock = clay('Rock', (0.56, 0.52, 0.46), marks=1.2, rough=0.8)
    for i in range(40):
        x, y = rnd.uniform(-1.0, XF + 1.0), rnd.uniform(-0.9, 1.2)
        if abs(y) < 0.16:
            continue
        r = rnd.uniform(0.006, 0.020)
        b = ball(f'Rock{i}', r, (x, y, ground_z(x, y) + r * 0.3), seg=12)
        b.scale = (1.3, 1.0, 0.65)
        b.rotation_euler = (0, 0, rnd.uniform(0, 6.28))
        assign(b, rock)
    peb = clay('Pebble', (0.55, 0.46, 0.36), marks=0.6)
    for i in range(90):
        x, y = rnd.uniform(-1.0, XF + 1.0), rnd.uniform(-0.10, 0.10)
        b = ball(f'Pebble{i}', rnd.uniform(0.0015, 0.0030), (x, y, ground_z(x, y) + 0.0022), seg=8)
        b.scale = (1.2, 1.0, 0.6)
        assign(b, peb)
    # meskel daisies: small yellow highland flowers, in clumps
    yel = clay('Meskel', (0.98, 0.78, 0.10), marks=0.5)
    ctr = clay('MeskelC', (0.55, 0.30, 0.05), marks=0.5)
    stem = clay('Stem', (0.20, 0.45, 0.10), marks=0.5)
    for c in range(26):
        cx, cy = rnd.uniform(-0.9, XF + 0.9), rnd.choice([rnd.uniform(-0.8, -0.2), rnd.uniform(0.2, 1.0)])
        for i in range(rnd.randint(3, 7)):
            x, y = cx + rnd.uniform(-0.04, 0.04), cy + rnd.uniform(-0.04, 0.04)
            z0 = ground_z(x, y)
            h = rnd.uniform(0.020, 0.036)
            st = sausage(f'Stem{c}_{i}', [(x, y, z0), (x + 0.002, y, z0 + h)], 0.0011, res=6)
            assign(st, stem)
            ce = ball(f'FlC{c}_{i}', 0.0026, (x + 0.002, y, z0 + h + 0.001), seg=10)
            assign(ce, ctr)
            for k in range(8):
                a = k * math.pi / 4
                pt = ball(f'Pet{c}_{i}_{k}', 0.0024, (x + 0.002 + 0.0042 * math.cos(a), y + 0.0042 * math.sin(a), z0 + h + 0.0004),
                          seg=8)
                pt.scale = (1.5, 0.7, 0.35)
                pt.rotation_euler = (0, 0, a)
                assign(pt, yel)


def fence(rnd):
    wood = clay('Balsa', (0.62, 0.48, 0.32), marks=1.0, rough=0.85)
    y0 = 0.62
    for i in range(30):
        x = -1.0 + i * 0.16
        z = ground_z(x, y0)
        bm = bmesh.new(); bmesh.ops.create_cylinder(bm, cap_ends=True, segments=8, radius1=0.006, radius2=0.005, depth=0.08) \
            if hasattr(bmesh.ops, 'create_cylinder') else bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.006,
                                                                                 radius2=0.005, depth=0.08)
        p = mesh_obj(f'Post{i}', bm)
        p.location = (x, y0 + 0.01 * math.sin(i * 1.7), z + 0.035)
        p.rotation_euler = (rnd.uniform(-0.06, 0.06), rnd.uniform(-0.06, 0.06), 0)
        assign(p, wood)
    for zr in (0.028, 0.058):
        pts = [(-1.0 + i * 0.16, y0 + 0.01 * math.sin(i * 1.7) - 0.004, ground_z(-1.0 + i * 0.16, y0) + zr + 0.003 * math.sin(i))
               for i in range(30)]
        r = sausage(f'Rail{zr}', pts, 0.0035)
        assign(r, wood)


def sky_world(sun_elev=32.0, sun_rot=60.0, strength=0.55):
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
    sky.altitude = 2400.0          # the highlands sit high: clearer, bluer air
    sky.aerosol_density = 1.4
    L.new(sky.outputs[0], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength
    # the sun lamp lines up with the sky's sun
    sd = bpy.data.lights.new('Sun', 'SUN')
    sd.energy = 4.2
    sd.angle = math.radians(2.5)
    sd.color = (1.0, 0.93, 0.82)
    sun = link(bpy.data.objects.new('Sun', sd))
    el, ro = math.radians(sun_elev), math.radians(sun_rot)
    d = Vector((math.sin(ro) * math.cos(el), -math.cos(ro) * math.cos(el), math.sin(el)))   # towards the sun
    sun.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    return sun


def clouds(rnd):
    """A few soft cotton clouds far off, lit by the sun, sinking into the haze."""
    m = far_material('Cloud', (0.98, 0.98, 1.0), 6.0, 30.0)
    out = []
    for i in range(6):
        x, y, z = XF / 2 + rnd.uniform(-9, 9), rnd.uniform(14, 20), rnd.uniform(2.6, 4.2)
        els = [dict(co=(rnd.uniform(-0.9, 0.9), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 0.4)), r=rnd.uniform(0.35, 0.6))
               for _ in range(7)]
        c = to_mesh(metaball(f'CloudMB{i}', els, res=0.06), f'Cloud{i}')
        c.location = (x, y, z); c.scale = (1.4, 0.7, 0.55)
        smooth_shade(c)
        assign(c, m)
        out.append(c)
    return out


def flock_grass(ground, count=350000, length=0.007):
    """Short clay-green fibres over the meadow, like the flocked grass mats on a model set; dense near the track."""
    vg = ground.vertex_groups.new(name='flock')
    for v in ground.data.vertices:
        x, y = v.co.x, v.co.y
        w = max(0.0, 1.0 - max(0.0, abs(y) - 1.2) / 0.6) * max(0.0, 1.0 - max(0.0, -1.2 - x, x - XF - 1.2) / 0.6)
        if w > 0:
            vg.add([v.index], w, 'REPLACE')
    md = ground.modifiers.new('Flock', 'PARTICLE_SYSTEM')
    ps = md.particle_system
    st = ps.settings
    st.type = 'HAIR'
    st.count = count
    st.hair_length = length
    st.emit_from = 'FACE'
    st.use_emit_random = True
    st.hair_step = 3
    st.display_step = 2
    st.render_step = 2
    st.root_radius = 0.0012
    st.tip_radius = 0.0002
    st.radius_scale = 0.6
    st.brownian_factor = 0.0
    st.factor_random = 0.002
    st.use_advanced_hair = True
    st.normal_factor = 1.0
    st.length_random = 0.6 if hasattr(st, 'length_random') else 0.0
    ps.vertex_group_density = 'flock'
    st.material_slot = ground.data.materials[0].name if hasattr(st, 'material_slot') else None
    hm = clay('Flock', (0.26, 0.48, 0.09), marks=0.3, rough=0.85)
    ground.data.materials.append(hm)
    st.material = 2
    return ps


def build(seed=7, tufts=9000, sun_elev=32.0, sun_rot=60.0, flock=False):
    rnd = random.Random(seed)
    S = {}
    S['ground'] = terrain()
    S['track'] = track()
    S['sun'] = sky_world(sun_elev, sun_rot)
    hills(rnd)
    clouds(rnd)
    bark = clay('Bark', (0.36, 0.24, 0.15), marks=1.6)
    leaf_a = clay('AcaciaLeaf', (0.24, 0.42, 0.12), marks=1.6)
    leaf_b = clay('BigLeaf', (0.20, 0.44, 0.12), marks=1.8)
    shade_tree(rnd, bark, leaf_b)
    spots = [(-0.6, 0.95, 1.5), (0.4, 1.25, 1.8), (2.1, 1.05, 1.6), (3.3, 0.85, 1.4), (-0.2, -1.1, 1.6),
             (1.6, -1.25, 1.9), (3.0, -1.0, 1.5), (4.2, 1.6, 2.2), (-1.4, 1.7, 2.3)]
    for i, (x, y, s) in enumerate(spots):
        acacia(f'Acacia{i}', x, y, s, rnd, bark, leaf_a)
    S.update(finish_line())
    fence(rnd)
    stones_and_flowers(rnd)
    protos = tuft_protos(rnd, n=9)
    if flock:
        flock_grass(S['ground'])
    on_track = lambda x, y: abs(y - 0.006 * math.sin(x * 7.0)) < 0.105 or (abs(x - TREE[0]) < 0.08 and abs(y - TREE[1]) < 0.08)
    scatter(protos, rnd, int(tufts * 0.45), (-1.0, XF + 1.0, -0.24, 0.24), avoid=on_track, scale=(0.8, 1.5))   # lining the track
    scatter(protos, rnd, int(tufts * 0.55), (-1.4, XF + 1.4, -1.3, 1.6), avoid=on_track, scale=(0.6, 1.3))
    return S
