"""Chombe Kids clay films: a multi-shot stop-motion short made entirely with code (Blender bpy + Cycles).

Builds on clay.py (plasticine shader, metaball sculpting, replacement mouths). Adds:
  - a second original character, Bubu the kid goat,
  - one race-course set shared by every shot (felt meadow, dirt track, start and finish, a big shade tree),
  - walking worked out from where a puppet travels (feet step, body bobs), tiptoes and zip-runs
    with cotton-wool dust puffs, the way stop-motion animators fake speed,
  - props: clay Zzz letters, a finish ribbon that snaps, falling confetti, title letters,
  - a camera per shot with real miniature depth of field.

Usage:
  python film.py still  <film.json> <global_frame> <out.png> [--res WxH] [--samples N]
  python film.py frames <film.json> <f1,f2,...> <outdir>  [--res WxH] [--samples N]
  python film.py list   <film.json>            (prints every even global frame)
Poses are held on twos: only even global frames are rendered; each is copied to the next odd one.
"""
import json, math, os, random, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import clay as cl                                    # noqa: E402
from clay import (bpy, bmesh, Vector, lin, link, mesh_obj, smooth_shade, to_mesh, remesh,   # noqa: E402
                  metaball, sausage, ball, clay, assign, MOUTHS, build_mouth, BOIL_MATS, apply_mods)
np = cl.np
FPS = 24
XF = 2.6          # finish line x (start line is x = 0); the track runs along +x
TREE = (1.25, 0.24)


# ---------------------------------------------------------------- helpers
def empty(name, loc=(0, 0, 0)):
    o = link(bpy.data.objects.new(name, None))
    o.location = loc
    return o


def attach(child, parent):
    """Parent keeping the world placement (everything is sculpted in world space at rest)."""
    bpy.context.view_layer.update()
    mw = child.matrix_world.copy()
    child.parent = parent
    child.matrix_parent_inverse = parent.matrix_world.inverted()
    child.matrix_world = mw


def verts_world(o):
    bpy.context.view_layer.update()
    return [o.matrix_world @ v.co for v in o.data.vertices]


def surface_y(vs, x, z, tol=0.003, default=-0.05):
    return min((v.y for v in vs if abs(v.x - x) < tol and abs(v.z - z) < tol), default=default)


def make_eye(tag, center, er, head, lid_mat, brow_mat, white, black, pupil_scale=(1.0, 0.42, 1.0), pupil_r=0.0072,
             brow_len=0.011):
    """A big clay eyeball with a pressed pupil, a lid shell that blinks and a little brow sausage."""
    s = 1 if center[0] > 0 else -1
    piv = empty(f'{tag}EyePivot{s}', center)
    e = ball(f'{tag}Eye{s}', er, center)
    assign(e, white)
    attach(e, piv)
    gz = empty(f'{tag}Gaze{s}', center)
    attach(gz, piv)
    pu = ball(f'{tag}Pupil{s}', pupil_r, (center[0], center[1] - er * 0.93, center[2] + 0.0012), seg=24)
    pu.scale = pupil_scale
    assign(pu, black)
    attach(pu, gz)
    hl = ball(f'{tag}Glint{s}', pupil_r * 0.22, (center[0] + 0.002 * s, center[1] - er * 0.93 - pupil_r * 0.40,
                                               center[2] + pupil_r * 0.62), seg=12)
    assign(hl, white)
    attach(hl, gz)
    lid_p = empty(f'{tag}LidPivot{s}', center)
    attach(lid_p, piv)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=er * 1.10)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0),
                           plane_no=(0, 0, 1), clear_inner=True)
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.0016)
    lid = mesh_obj(f'{tag}Lid{s}', bm)
    smooth_shade(lid)
    lid.location = center
    assign(lid, lid_mat)
    attach(lid, lid_p)
    rim = sausage(f'{tag}LidRim{s}', [(center[0] + er * 1.12 * math.cos(t), center[1] + er * 1.12 * math.sin(t), center[2])
                                      for t in np.linspace(0.0, math.pi * 2.0, 25)], 0.0011)
    assign(rim, lid_mat)
    attach(rim, lid_p)
    bp = empty(f'{tag}BrowPivot{s}', (center[0], center[1] + 0.002, center[2] + er + 0.0005))
    br = sausage(f'{tag}Brow{s}', [(center[0] - brow_len * s, center[1] + 0.002, center[2] + er - 0.0007),
                                   (center[0], center[1] + 0.0008, center[2] + er + 0.0015),
                                   (center[0] + brow_len * s, center[1] + 0.002, center[2] + er - 0.0003)], 0.0020,
                 taper=[0.55, 1.0, 0.65])
    assign(br, brow_mat)
    attach(br, bp)
    attach(piv, head)
    attach(bp, head)
    return dict(piv=piv, gaze=gz, lid=lid_p, brow=bp, side=s)


def prune_to_surface(objs, target, tol=0.0022):
    """Drop the bits of a replacement mouth that did not land on the face (they would float in the air)."""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    tree = BVHTree.FromObject(target, dg)
    tinv = target.matrix_world.inverted()
    for o in objs:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bad = []
        for v in bm.verts:
            p = tinv @ (o.matrix_world @ v.co)
            hit = tree.find_nearest(p)
            if hit[0] is None or hit[3] > tol:
                bad.append(v)
        if bad and len(bad) < len(bm.verts):
            bmesh.ops.delete(bm, geom=bad, context='VERTS')
            bm.to_mesh(o.data)
        bm.free()


def scaled_mouth(d, sc, wsc=None):
    d2 = dict(d)
    for k in ('w', 'up', 'lo'):
        d2[k] = d[k] * (wsc if (k == 'w' and wsc) else sc)
    return d2


# ---------------------------------------------------------------- Bubu, the kid goat (our own character)
def build_bubu(mouth_keys):
    C = {}
    car, cream, dark = (0.80, 0.40, 0.12), (0.97, 0.88, 0.70), (0.24, 0.13, 0.07)
    m_car = clay('BubuCaramel', car)
    m_body = clay('BubuBody', car, patch=(cream, (0.0, 0.078, 0.024, 0.030)))
    m_cream = clay('BubuCream', cream, marks=0.9)
    m_dark = clay('BubuHoof', dark, rough=0.5, marks=0.8)
    m_horn = clay('BubuHorn', (0.88, 0.82, 0.68), marks=1.2)
    m_white = clay('BubuWhite', (0.94, 0.93, 0.88), rough=0.45, marks=0.25, var=0.04)
    m_black = clay('BubuBlack', (0.03, 0.03, 0.035), rough=0.30, marks=0.25, var=0.0)
    puppet = empty('BubuPuppet')
    torso = empty('BubuTorso')
    attach(torso, puppet)
    body = to_mesh(metaball('BubuMB', [
        dict(co=(0, 0, 0.090), r=0.040, size=(1.0, 0.88, 1.18)),
        dict(co=(0, 0.004, 0.066), r=0.040, size=(1.06, 0.95, 0.85)),
        dict(co=(0, -0.002, 0.118), r=0.022, size=(1.0, 0.9, 1.0)),                 # neck
    ], threshold=0.32), 'Bubu')
    remesh(body, 0.0014, smooth_iter=4, lumps=0.0007, seed=7)
    assign(body, m_body)
    attach(body, torso)
    tail = to_mesh(metaball('BubuTailMB', [dict(co=(0, 0.034, 0.082), r=0.010), dict(co=(0, 0.042, 0.092), r=0.008),
                                            dict(co=(0, 0.046, 0.101), r=0.006)], threshold=0.32), 'BubuTail')
    remesh(tail, 0.0011, smooth_iter=3)
    assign(tail, m_cream)
    attach(tail, torso)
    # head on a neck pivot
    head = empty('BubuHead', (0, -0.002, 0.122))
    attach(head, torso)
    hd = to_mesh(metaball('BubuHeadMB', [dict(co=(0, -0.006, 0.152), r=0.034, size=(1.0, 0.95, 0.92)),
                                         dict(co=(0, -0.016, 0.170), r=0.024, size=(1.1, 0.8, 0.6))], threshold=0.32),
                 'BubuHeadMesh')
    remesh(hd, 0.0013, smooth_iter=4, lumps=0.0006, seed=8)
    assign(hd, m_car)
    attach(hd, head)
    sn = to_mesh(metaball('BubuSnoutMB', [dict(co=(0, -0.032, 0.140), r=0.019, size=(0.82, 1.30, 0.80)),
                                          dict(co=(0, -0.045, 0.133), r=0.0160, size=(1.22, 0.85, 0.92))], threshold=0.32),
                 'BubuSnout')
    remesh(sn, 0.0012, smooth_iter=4, lumps=0.0005, seed=9)
    assign(sn, m_cream)
    attach(sn, head)
    vs = verts_world(sn)
    mz = 0.134
    front = surface_y(vs, 0.0, mz, default=-0.06)
    C['mouth_co'] = (0.0, front, mz)
    for s in (1, -1):
        no = ball(f'BubuNostril{s}', 0.0028, (0.0065 * s, surface_y(vs, 0.0065 * s, 0.141) + 0.0008, 0.141), seg=12)
        no.scale = (1.0, 0.5, 0.7)
        assign(no, m_dark)
        attach(no, head)
    hv = verts_world(hd)
    C['eyes'] = []
    er = 0.0165
    for s in (1, -1):
        ex, ez = 0.0175 * s, 0.166
        ey = surface_y(hv, ex, ez, default=-0.03) + er * 0.22
        C['eyes'].append(make_eye('Bubu', (ex, ey, ez), er, head, m_car, clay(f'BubuBrow{s}', dark, marks=0.8),
                                  m_white, m_black, pupil_scale=(1.55, 0.42, 0.62), pupil_r=0.0060, brow_len=0.009))
    # little curved horns
    for s in (1, -1):
        h = sausage(f'BubuHorn{s}', [(0.011 * s, 0.000, 0.178), (0.014 * s, 0.008, 0.192), (0.017 * s, 0.022, 0.199), (0.019 * s, 0.034, 0.196)],
                    0.0050, taper=[1.0, 0.85, 0.6, 0.3])
        assign(h, m_horn)
        attach(h, head)
    # long floppy ears on pivots, so they can stream back when he runs
    C['ears'] = []
    for s in (1, -1):
        ep = empty(f'BubuEarPivot{s}', (0.030 * s, 0.002, 0.164))
        ear = to_mesh(metaball(f'BubuEarMB{s}', [dict(co=(0.046 * s, 0.002, 0.154), r=0.017, size=(1.45, 0.32, 0.72))],
                               threshold=0.32), f'BubuEar{s}')
        remesh(ear, 0.0011, smooth_iter=3, lumps=0.0004, seed=11 + s)
        assign(ear, m_car)
        attach(ear, ep)
        attach(ep, head)
        C['ears'].append(dict(piv=ep, side=s))
    beard = to_mesh(metaball('BubuBeardMB', [dict(co=(0, -0.044, 0.122), r=0.0060, size=(1.0, 0.9, 1.2)),
                                             dict(co=(0, -0.047, 0.115), r=0.0042, size=(1.0, 0.9, 1.3)),
                                             dict(co=(0, -0.049, 0.110), r=0.0026)], threshold=0.32), 'BubuBeard')
    remesh(beard, 0.0009, smooth_iter=3, lumps=0.0004, seed=12)
    assign(beard, m_dark)
    attach(beard, head)
    # front legs (arms) with hoof hands
    C['arms'] = []
    for s in (1, -1):
        sh = empty(f'BubuShoulder{s}', (0.034 * s, -0.004, 0.106))
        chain = [dict(co=(s * (0.034 + 0.010 * u), -0.004 - 0.003 * u, 0.106 - 0.040 * u), r=0.0090 - 0.0012 * u)
                 for u in np.linspace(0, 1, 9)]
        a = to_mesh(metaball(f'BubuArmMB{s}', chain, res=0.0012, threshold=0.32), f'BubuArm{s}')
        remesh(a, 0.0010, smooth_iter=3, lumps=0.0004, seed=13 + s)
        assign(a, m_car)
        attach(a, sh)
        hf = ball(f'BubuHand{s}', 0.0095, (s * 0.045, -0.008, 0.062), seg=20)
        hf.scale = (0.95, 0.95, 0.85)
        assign(hf, m_dark)
        attach(hf, sh)
        attach(sh, torso)
        C['arms'].append(dict(sh=sh, side=s))
    # hind legs on hip pivots, so they can stride
    C['legs'] = []
    for s in (1, -1):
        hp = empty(f'BubuHip{s}', (0.018 * s, 0.0, 0.054))
        lg = sausage(f'BubuLeg{s}', [(0.018 * s, 0.0, 0.058), (0.019 * s, -0.001, 0.036), (0.019 * s, -0.002, 0.016)],
                     0.0098, taper=[1.0, 0.9, 0.85])
        assign(lg, m_car)
        attach(lg, hp)
        hf = ball(f'BubuHoof{s}', 0.0118, (0.019 * s, -0.006, 0.010), seg=20)
        hf.scale = (1.0, 1.25, 0.72)
        assign(hf, m_dark)
        attach(hf, hp)
        attach(hp, puppet)
        C['legs'].append(dict(piv=hp, side=s, L=0.044))
    # mouths, on the front of the snout
    mats = dict(inner=clay('BubuMouth', (0.20, 0.04, 0.05), rough=0.5, marks=0.3, var=0.05),
                teeth=clay('BubuTeeth', (0.95, 0.94, 0.88), rough=0.42, marks=0.3, var=0.03),
                tongue=clay('BubuTongue', (0.86, 0.36, 0.40), rough=0.45, marks=0.6),
                lip=m_cream)
    face = dict(body=sn, co=C['mouth_co'])
    C['mouths'] = {}
    for key, d in MOUTHS.items():
        if mouth_keys and key not in mouth_keys:
            continue
        for sm_i, smv in enumerate((0.0, 0.7)):
            objs = build_mouth('B' + key + str(sm_i), scaled_mouth(d, 0.36, 0.40), smv * 0.5, face, mats)
            prune_to_surface(objs, sn)
            for o in objs:
                attach(o, head)
            C['mouths'][(key, sm_i)] = objs
    C.update(puppet=puppet, torso=torso, head=head, feet=[], m_main=m_car, stride=0.034, height=0.20)
    return C


def build_chombe2(mouth_keys):
    C = cl.build_chombe(separate_feet=True, mouth_keys=mouth_keys)
    C.setdefault('ears', [])
    C.setdefault('legs', [])
    C['stride'] = 0.030
    C['height'] = 0.21
    return C


# ---------------------------------------------------------------- the race-course set
def dirt_material():
    m = bpy.data.materials.new('Dirt')
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 14.0; n1.inputs['Detail'].default_value = 5
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*lin((0.50, 0.33, 0.18)), 1)
    ramp.color_ramp.elements[1].color = (*lin((0.70, 0.52, 0.32)), 1)
    L.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    vor = N.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 260.0
    L.new(tc.outputs['Object'], vor.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.0; mr.inputs['From Max'].default_value = 0.25
    L.new(vor.outputs['Distance'], mr.inputs['Value'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    L.new(ramp.outputs['Color'], mix.inputs['A'])
    mix.inputs['Factor'].default_value = 0.35
    L.new(mr.outputs['Result'], mix.inputs['B'])
    L.new(mix.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.96
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.7; bump.inputs['Distance'].default_value = 0.0015
    L.new(vor.outputs['Distance'], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


def sky_material():
    """The painted backdrop again, but mapped round a cylinder so every camera direction has sky."""
    m = cl.backdrop_material()
    return m


def checker_material():
    m = bpy.data.materials.new('Banner')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    ck = N.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 10.0
    ck.inputs['Color1'].default_value = (*lin((0.95, 0.94, 0.90)), 1)
    ck.inputs['Color2'].default_value = (*lin((0.06, 0.06, 0.07)), 1)
    L.new(tc.outputs['UV'], ck.inputs['Vector'])
    L.new(ck.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.9
    p.inputs['Sheen Weight'].default_value = 0.4
    return m


def cotton_material():
    m = bpy.data.materials.new('Cotton')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    p = N['Principled BSDF']
    p.inputs['Base Color'].default_value = (*lin((0.93, 0.90, 0.84)), 1)
    p.inputs['Roughness'].default_value = 1.0
    p.inputs['Subsurface Weight'].default_value = 0.5
    p.inputs['Subsurface Radius'].default_value = (1.0, 0.9, 0.8)
    p.inputs['Subsurface Scale'].default_value = 0.004
    p.inputs['Sheen Weight'].default_value = 0.8
    tc = N.new('ShaderNodeTexCoord')
    fib = N.new('ShaderNodeTexWave'); fib.inputs['Scale'].default_value = 900.0; fib.inputs['Distortion'].default_value = 25.0
    fib.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], fib.inputs['Vector'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.9; bump.inputs['Distance'].default_value = 0.0008
    L.new(fib.outputs['Fac'], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


def clay_text(name, text, font_file, size, color, marks=1.2, extrude=0.010):
    font = bpy.data.fonts.load(os.path.join(cl.KIDS, 'assets', 'fonts', font_file))
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = text
    cu.font = font
    cu.size = size
    cu.extrude = extrude
    cu.bevel_depth = size * 0.035
    cu.bevel_resolution = 3
    cu.align_x = 'CENTER'
    cu.align_y = 'CENTER'
    o = link(bpy.data.objects.new(name, cu))
    o.rotation_euler = (math.radians(90), 0, 0)
    bpy.context.view_layer.update()
    m = to_mesh(o, name + 'Mesh')
    remesh(m, max(0.0008, size * 0.010), smooth_iter=6, lumps=size * 0.005, seed=hash(name) % 100)
    assign(m, clay(name + 'Clay', color, marks=marks))
    return m


def build_course(rnd, shot):
    S = {}
    # felt meadow, flat round the track, rolling further away
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=220, y_segments=160, size=1.0)
    for v in bm.verts:
        x, y = v.co.x * 5.0 + XF / 2, v.co.y * 3.6 + 1.2
        k = min(1.0, max(0.0, (abs(y) - 0.25) / 0.6))
        z = k * (0.025 * math.sin(x * 2.3 + 1.0) * math.cos(y * 1.7) + 0.012 * math.sin(x * 5.1 - y * 3.3))
        z += 0.10 * max(0.0, y - 1.3) ** 1.3 + 0.06 * max(0.0, -y - 1.0) ** 1.3
        v.co = Vector((x, y, z))
    g = mesh_obj('Ground', bm)
    smooth_shade(g)
    assign(g, cl.felt_material())
    S['ground'] = g
    # the dirt track, with a wobbly hand-cut edge
    bm = bmesh.new()
    nx, ny = 260, 6
    vs = []
    for i in range(nx + 1):
        x = -0.9 + (XF + 1.8) * i / nx
        w = 0.105 + 0.006 * math.sin(x * 23.0) + 0.004 * math.sin(x * 57.0 + 1.3)
        row = []
        for j in range(ny + 1):
            u = -1 + 2 * j / ny
            row.append(bm.verts.new((x, u * w + 0.004 * math.sin(x * 9.0), 0.0016 * (1 - u * u) + 0.0004)))
        vs.append(row)
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
    tr = mesh_obj('Track', bm)
    smooth_shade(tr)
    assign(tr, dirt_material())
    # chalk lines at start and finish
    chalk = clay('Chalk', (0.96, 0.95, 0.92), marks=0.6, rough=0.9)
    for nm, x in (('Start', 0.0), ('Finish', XF)):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        ln = mesh_obj(nm + 'Line', bm)
        ln.scale = (0.012, 0.24, 0.0016)
        ln.location = (x, 0.0, 0.0022)
        bv = ln.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.3; bv.segments = 2
        assign(ln, chalk)
    wood = clay('Balsa', (0.80, 0.66, 0.46), marks=0.5, rough=0.8)
    red = clay('PostRed', (0.86, 0.16, 0.12), marks=0.9)

    def post(name, x, y, h, mat):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        p = mesh_obj(name, bm)
        p.scale = (0.010, 0.010, h)
        p.location = (x, y, h / 2)
        bv = p.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.15; bv.segments = 2
        assign(p, mat)
        return p
    # finish: two red-and-white posts, a checked banner on top, a ribbon across the track
    for s in (1, -1):
        post(f'FinishPost{s}', XF, 0.16 * s, 0.30, red)
        b = ball(f'FinishKnob{s}', 0.010, (XF, 0.16 * s, 0.305), seg=16)
        assign(b, clay(f'KnobY{s}', (0.98, 0.78, 0.10)))
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=30, y_segments=4, size=1.0, calc_uvs=True)
    for v in bm.verts:
        v.co = Vector((XF + 0.004 * math.sin(v.co.x * 6), v.co.x * 0.155, 0.255 + v.co.y * 0.028 - 0.006 * (1 - v.co.x ** 2)))
    ban = mesh_obj('Banner', bm)
    smooth_shade(ban)
    sol = ban.modifiers.new('Sol', 'SOLIDIFY'); sol.thickness = 0.002
    assign(ban, checker_material())
    # ribbon: two halves on pivots at the posts; before the break they meet in the middle
    rib = clay('Ribbon', (0.92, 0.10, 0.18), marks=0.5, rough=0.5)
    S['ribbon'] = []
    for s in (1, -1):
        pv = empty(f'RibbonPivot{s}', (XF, 0.16 * s, 0.085))
        bm = bmesh.new()
        n = 24
        prev = None
        for i in range(n + 1):
            u = i / n
            y = 0.16 * s * (1 - u)
            z = 0.085 - 0.010 * math.sin(math.pi * u * 0.5)
            a = bm.verts.new((XF - 0.0012, y, z + 0.006))
            b = bm.verts.new((XF - 0.0012, y, z - 0.006))
            if prev:
                bm.faces.new((prev[0], prev[1], b, a))
            prev = (a, b)
        r = mesh_obj(f'Ribbon{s}', bm)
        sol = r.modifiers.new('Sol', 'SOLIDIFY'); sol.thickness = 0.0016
        smooth_shade(r)
        assign(r, rib)
        attach(r, pv)
        S['ribbon'].append(dict(piv=pv, side=s))
    # a little start flag on the far side (a near one would stand between the camera and the actors)
    for s in (1,):
        post(f'StartPost{s}', 0.0, 0.24 * s, 0.12, wood)
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=6, y_segments=4, size=1.0)
        for v in bm.verts:
            v.co = Vector((0.0 + (v.co.x + 1) * 0.022 + 0.002, 0.24 * s + 0.002 * math.sin(v.co.x * 3), 0.105 + v.co.y * 0.014))
        fl = mesh_obj(f'StartFlag{s}', bm)
        sol = fl.modifiers.new('Sol', 'SOLIDIFY'); sol.thickness = 0.0015
        assign(fl, clay(f'Flag{s}', (0.98, 0.78, 0.10) if s > 0 else (0.20, 0.55, 0.95), marks=0.5))
    # the big shade tree by the track, where Bubu naps
    tx, ty = TREE
    trunk = sausage('BigTrunk', [(tx, ty, 0.0), (tx + 0.006, ty, 0.10), (tx - 0.004, ty + 0.004, 0.20), (tx, ty, 0.27)],
                    0.022, taper=[1.3, 1.0, 0.9, 0.8])
    assign(trunk, clay('BigTrunkClay', (0.45, 0.28, 0.15), marks=1.6))
    crown = to_mesh(metaball('BigCrownMB', [dict(co=(tx + rnd.uniform(-0.05, 0.05), ty + rnd.uniform(-0.04, 0.04),
                                                      0.31 + rnd.uniform(-0.03, 0.04)), r=0.085 * rnd.uniform(0.8, 1.1))
                                            for _ in range(7)], res=0.006), 'BigCrown')
    remesh(crown, 0.005, smooth_iter=3, lumps=0.004, seed=21)
    assign(crown, clay('BigLeaf', (0.20, 0.50, 0.16), marks=1.8))
    # rolling clay hills and lollipop trees all along the back
    hill_cols = [(0.36, 0.60, 0.20), (0.42, 0.66, 0.24), (0.30, 0.52, 0.18)]
    for i in range(7):
        x = -1.2 + i * 0.85 + rnd.uniform(-0.2, 0.2)
        y = 1.6 + rnd.uniform(0, 0.6)
        r = rnd.uniform(0.5, 0.75)
        h = to_mesh(metaball(f'HillMB{i}', [dict(co=(0, 0, 0), r=r, size=(1.7, 0.6, 0.5))], res=0.03), f'Hill{i}')
        h.location = (x, y, -r * 0.25)
        smooth_shade(h)
        assign(h, clay(f'ClayHill{i}', hill_cols[i % 3], marks=2.0, rough=0.7))
    leaf = [clay('Leaf0', (0.18, 0.46, 0.16), marks=1.6), clay('Leaf1', (0.25, 0.55, 0.18), marks=1.6)]
    bark = clay('Bark', (0.45, 0.29, 0.16), marks=1.5)
    spots = []
    for i in range(14):
        x = -0.9 + i * 0.33 + rnd.uniform(-0.1, 0.1)
        y = rnd.choice([0.65, 0.85, 1.05, -0.75, -0.95]) + rnd.uniform(-0.08, 0.08)
        if abs(x - tx) < 0.25 and y > 0:
            continue
        spots.append((x, y, rnd.uniform(0.9, 1.5)))
    for i, (x, y, s) in enumerate(spots):
        tr_ = sausage(f'Trunk{i}', [(x, y, 0), (x + 0.004, y, 0.06 * s), (x, y + 0.002, 0.12 * s)], 0.009 * s)
        assign(tr_, bark)
        cr = to_mesh(metaball(f'CrownMB{i}', [dict(co=(x + rnd.uniform(-1, 1) * 0.02 * s, y + rnd.uniform(-1, 1) * 0.02 * s,
                                                         0.15 * s + rnd.uniform(-1, 1) * 0.015 * s), r=0.045 * s * rnd.uniform(0.8, 1.1))
                                               for _ in range(5)], res=0.004), f'Crown{i}')
        remesh(cr, 0.004, smooth_iter=3, lumps=0.003, seed=10 + i)
        assign(cr, leaf[i % 2])
    # fence along the back
    for i in range(36):
        x = -0.9 + i * 0.13
        post(f'Post{i}', x, 0.55 + 0.015 * math.sin(i * 1.7), 0.07, wood).rotation_euler = (0, rnd.uniform(-0.05, 0.05), 0)
    for zrail in (0.025, 0.055):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        r = mesh_obj('Rail', bm)
        r.scale = (36 * 0.13, 0.005, 0.006)
        r.location = (-0.9 + 35 * 0.13 / 2, 0.545, zrail)
        bv = r.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.2; bv.segments = 2
        assign(r, wood)
    # clay flowers and pebbles
    fcols = [(0.98, 0.85, 0.20), (0.95, 0.45, 0.60), (0.98, 0.98, 0.95), (0.95, 0.55, 0.15), (0.65, 0.45, 0.95)]
    fm = [clay(f'ClayFlower{i}', c, marks=0.6) for i, c in enumerate(fcols)]
    stem = clay('Stem', (0.20, 0.50, 0.12), marks=0.5)
    for i in range(260):
        x, y = rnd.uniform(-0.8, XF + 0.8), rnd.uniform(-0.6, 0.5)
        if abs(y) < 0.13:
            continue
        if i % 3 == 0:
            # a flower on a stem: five petals round a centre
            h = rnd.uniform(0.012, 0.022)
            st = sausage(f'Stem{i}', [(x, y, 0), (x + 0.001, y, h)], 0.0012)
            assign(st, stem)
            c = ball(f'FlowerC{i}', 0.0028, (x + 0.001, y, h + 0.001), seg=10)
            assign(c, fm[0] if i % 2 else fm[3])
            for k in range(5):
                a = k * 2 * math.pi / 5
                pt = ball(f'Petal{i}_{k}', 0.0030, (x + 0.001 + 0.0042 * math.cos(a), y + 0.0042 * math.sin(a), h + 0.0006), seg=10)
                pt.scale = (1, 1, 0.45)
                assign(pt, fm[(i // 3) % len(fm)])
        else:
            b = ball(f'Dot{i}', 0.0040, (x, y, 0.003), seg=10)
            b.scale = (1, 1, 0.7)
            assign(b, fm[i % len(fm)])
    peb = clay('Pebble', (0.55, 0.46, 0.36), marks=0.6)
    for i in range(60):
        x, y = rnd.uniform(-0.8, XF + 0.8), rnd.uniform(-0.10, 0.10)
        b = ball(f'Pebble{i}', rnd.uniform(0.0015, 0.0026), (x, y, 0.0014), seg=8)
        b.scale = (1.2, 1.0, 0.6)
        assign(b, peb)
    # painted sky all the way round
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=False, radius=4.2, segments=96)
    ext = bmesh.ops.extrude_edge_only(bm, edges=bm.edges[:])
    for v in ext['geom']:
        if isinstance(v, bmesh.types.BMVert):
            v.co.z += 2.4
    for v in bm.verts:
        v.co.z -= 0.15
    sky = mesh_obj('SkyDome', bm)
    sky.location = (XF / 2, 0.6, 0)
    smooth_shade(sky)
    assign(sky, sky_material())
    return S


# ---------------------------------------------------------------- props
def build_props(rnd, shot):
    P = {}
    cot = cotton_material()
    P['puffs'] = []
    for i in range(int(shot.get('puff_pool', 24))):
        o = to_mesh(metaball(f'PuffMB{i}', [dict(co=(rnd.uniform(-1, 1) * 0.008, rnd.uniform(-1, 1) * 0.008,
                                                    rnd.uniform(0, 1) * 0.008), r=0.010 * rnd.uniform(0.7, 1.1)) for _ in range(6)],
                                res=0.0015), f'Puff{i}')
        remesh(o, 0.0012, smooth_iter=2, lumps=0.0018, seed=50 + i)
        assign(o, cot)
        o.hide_render = True
        P['puffs'].append(o)
    if shot.get('zzz'):
        P['zzz'] = []
        for i in range(3):
            z = clay_text(f'Zed{i}', 'Z', 'Fredoka.ttf', 0.030, (0.55, 0.70, 0.98), marks=0.8, extrude=0.006)
            z.hide_render = True
            P['zzz'].append(z)
    if shot.get('confetti'):
        cols = [(0.98, 0.80, 0.10), (0.95, 0.30, 0.45), (0.25, 0.60, 0.98), (0.40, 0.85, 0.35), (0.98, 0.55, 0.15)]
        cm = [clay(f'Conf{i}', c, marks=0.4) for i, c in enumerate(cols)]
        P['confetti'] = []
        for i in range(70):
            o = ball(f'Confetti{i}', 0.0040, (0, 0, 0), seg=10)
            o.scale = (1.0, 1.0, 0.30)
            assign(o, cm[i % len(cm)])
            o.hide_render = True
            P['confetti'].append(dict(o=o, dx=rnd.uniform(-0.12, 0.12), dy=rnd.uniform(-0.12, 0.12), sp=rnd.uniform(0.5, 1.0),
                                      ph=rnd.uniform(0, 6.28), rx=rnd.uniform(-3, 3), ry=rnd.uniform(-3, 3)))
    if shot.get('title'):
        t = shot['title']
        o = clay_text('Title', t['text'], 'NotoSansEthiopic.ttf', t.get('size', 0.10), tuple(t.get('color', (0.98, 0.45, 0.12))),
                      marks=1.3, extrude=0.016)
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ v.co).z for v in o.data.vertices]
        o.location = (t['at'][0], t['at'][1], t['at'][2] - min(zs) + 0.004)
        o.rotation_euler = (math.radians(90), 0, math.radians(t.get('yaw', 0)))
    return P


# ---------------------------------------------------------------- animation
def keyed(track, f, default):
    """[[frame, v..., ('l'|'s'|'h')?], ...]: smooth by default; a trailing 'l' makes the segment
    after that key linear, 'h' holds its value until the next key (stepped, for snaps)."""
    if not track:
        return np.array(default, float)
    def vals(k):
        return [v for v in k[1:] if not isinstance(v, str)]
    def mode(k):
        return k[-1] if isinstance(k[-1], str) else 's'
    if f <= track[0][0]:
        return np.array(vals(track[0]), float)
    for k0, k1 in zip(track, track[1:]):
        if k0[0] <= f < k1[0] or (f == k1[0] and k1 is track[-1]):
            u = (f - k0[0]) / max(1e-6, k1[0] - k0[0])
            md = mode(k0)
            if md == 'h':
                u = 0.0
            elif md == 's':
                u = u * u * (3 - 2 * u)
            elif md == 'i':          # ease in (slow start)
                u = u * u
            elif md == 'o':          # ease out (slow stop)
                u = 1 - (1 - u) * (1 - u)
            return np.array(vals(k0), float) * (1 - u) + np.array(vals(k1), float) * u
    return np.array(vals(track[-1]), float)


def held(track, f, default):
    """Discrete values ([[frame, value...]]) that hold until the next key."""
    cur = default
    for k in track or []:
        if k[0] <= f:
            cur = k[1:]
    return cur


class Perf:
    """Evaluates one puppet's tracks for a shot."""

    def __init__(self, rig, tr, n):
        self.rig, self.tr, self.n = rig, tr, n
        # distance travelled along the path, for the walk cycle
        self.dist = [0.0]
        prev = keyed(tr.get('pos'), 0, [0, 0])
        for f in range(1, n + 1):
            p = keyed(tr.get('pos'), f, [0, 0])
            self.dist.append(self.dist[-1] + float(np.hypot(*(p - prev))))
            prev = p

    def gait(self, f):
        for g in self.tr.get('gait', []):
            if g[0] <= f < g[1]:
                return g[2]
        p0, p1 = keyed(self.tr.get('pos'), max(0, f - 2), [0, 0]), keyed(self.tr.get('pos'), min(self.n, f + 2), [0, 0])
        v = float(np.hypot(*(p1 - p0))) / (4 / FPS)
        if v > 0.55:
            return 'zip'
        if v > 0.008:
            return 'walk'
        return 'stand'

    def speed(self, f):
        p0, p1 = keyed(self.tr.get('pos'), max(0, f - 2), [0, 0]), keyed(self.tr.get('pos'), min(self.n, f + 2), [0, 0])
        return float(np.hypot(*(p1 - p0))) / (4 / FPS)


def apply_pose(rig, P, f, shot):
    """Set one puppet for pose frame f of its shot."""
    tr = P.tr
    t = f / FPS
    rnd = random.Random(hash((rig['name'], f)) % 100000)
    if not float(held(tr.get('visible'), f, [1])[0]) > 0.5:
        for o in rig['all']:
            o.hide_render = True
        return
    for o in rig['all']:
        o.hide_render = False
    pos = keyed(tr.get('pos'), f, [0, 0])
    yaw = keyed(tr.get('yaw'), f, [0])[0]
    rot = keyed(tr.get('rot'), f, [0, 0])          # whole-puppet tilt (x, y) degrees, e.g. lying down
    z0 = keyed(tr.get('z'), f, [0])[0]
    gait = P.gait(f)
    stride = rig['stride']
    c = P.dist[f] / (2 * stride)
    bob, roll, lean_f, stretch = 0.0, 0.0, 0.0, 1.0
    feet = [[0.0, 0.0], [0.0, 0.0]]                # (forward, lift) for the two feet
    if gait in ('walk', 'tiptoe'):
        lift_h = 0.010 if gait == 'walk' else 0.020
        for k in range(2):
            u = (c + 0.5 * k) % 1.0
            if u < 0.5:
                fw, lift = stride * (1 - 4 * u), 0.0
            else:
                v = (u - 0.5) * 2
                fw = -stride + 2 * stride * (v * v * (3 - 2 * v))
                lift = lift_h * math.sin(math.pi * v)
            feet[k] = [fw * 0.5, lift]
        bob = 0.004 * abs(math.sin(2 * math.pi * c)) + (0.008 if gait == 'tiptoe' else 0.0)
        roll = rig.get('waddle', 5.0) * math.sin(2 * math.pi * c)
        lean_f = 4.0 if gait == 'walk' else -4.0
    elif gait == 'zip':
        ph = (f // 2) % 2
        feet = [[stride * (0.7 if ph else -0.7), 0.012 if ph else 0.004], [stride * (-0.7 if ph else 0.7), 0.004 if ph else 0.012]]
        bob = 0.010 + 0.004 * ph
        lean_f = 24.0
        stretch = 1.10
    elif gait == 'run':
        u = (c * 1.0) % 1.0
        for k in range(2):
            uu = (u + 0.5 * k) % 1.0
            feet[k] = [stride * 0.8 * math.cos(2 * math.pi * uu), max(0.0, 0.016 * math.sin(2 * math.pi * uu))]
        bob = 0.008 * abs(math.sin(2 * math.pi * u))
        lean_f = 14.0
    # hops: [[f0, f1, height]] parabolic
    for h in tr.get('hops', []):
        if h[0] <= f <= h[1]:
            u = (f - h[0]) / max(1, h[1] - h[0])
            bob += h[2] * 4 * u * (1 - u)
    rig['puppet'].location = (pos[0] + rnd.uniform(-1, 1) * 0.0002, pos[1] + rnd.uniform(-1, 1) * 0.0002, z0 + bob)
    rig['puppet'].rotation_euler = (math.radians(rot[0]), math.radians(rot[1]), math.radians(yaw))
    # torso: lean (forward, side, twist), squash and stretch
    ln = keyed(tr.get('lean'), f, [0, 0, 0])
    sq = keyed(tr.get('squash'), f, [1.0])[0] * stretch
    breathe = 1.0 + 0.012 * math.sin(t * 2.6 + len(rig['name']))
    sq *= breathe
    rig['torso'].rotation_euler = (math.radians(ln[0] + lean_f), math.radians(ln[1] + roll), math.radians(ln[2]))
    rig['torso'].scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
    # head (Bubu has a neck; for Chombe the head is the torso)
    if rig['head'] is not rig['torso']:
        hd = keyed(tr.get('head'), f, [0, 0, 0])
        rig['head'].rotation_euler = (math.radians(hd[0] - lean_f * 0.6), math.radians(hd[1]), math.radians(hd[2]))
    # feet / legs
    for k, ft in enumerate(rig['feet']):
        fw, lift = feet[0 if ft['side'] > 0 else 1]
        b = ft['base']
        ft['piv'].location = (b[0], b[1] - fw, b[2] + lift)
        ft['piv'].rotation_euler = (math.radians(-lift * 900), 0, 0)
    for lg in rig['legs']:
        fw, lift = feet[0 if lg['side'] > 0 else 1]
        L = lg['L']
        ang = math.atan2(fw, L - lift) + math.radians(keyed(tr.get('sit'), f, [0])[0])
        lg['piv'].rotation_euler = (ang, 0, 0)
        lg['piv'].scale = (1, 1, max(0.6, math.hypot(fw, L - lift) / L))
    # arms
    for arm in rig['arms']:
        s = arm['side']
        a = keyed(tr.get('arm_r' if s < 0 else 'arm_l'), f, [0, 0, 0])
        wave = 0.0
        for w0, w1 in tr.get('wave_r' if s < 0 else 'wave_l', []):
            if w0 <= f <= w1:
                wave = 18.0 * math.sin((f - w0) * 0.9)
        swing = 0.0
        if gait in ('walk', 'run'):
            swing = (14.0 if gait == 'walk' else 30.0) * math.sin(2 * math.pi * c + (0 if s > 0 else math.pi))
        if gait == 'zip':
            swing = 50.0 * (1 if ((f // 2) % 2 == (s > 0)) else -1)
        arm['sh'].rotation_euler = (math.radians(a[0] + swing), math.radians(-s * (a[1] + wave) - s * 2.0 * math.sin(t * 2.0)),
                                    math.radians(s * a[2]))
    # ears: droop, flop with the walk, stream back in a zip
    for ear in rig['ears']:
        s = ear['side']
        e = keyed(tr.get('ears'), f, [0])[0]
        flop = 6.0 * math.sin(2 * math.pi * c * 2) if gait in ('walk', 'tiptoe', 'run') else 0.0
        back = 55.0 if gait == 'zip' else 0.0
        ear['piv'].rotation_euler = (math.radians(back * 0.3), math.radians(s * (e + flop - back * 0.2)), math.radians(-s * back))
    # eyes: gaze, lids, brows
    g = keyed(tr.get('gaze'), f, [0, 0])
    lids = keyed(tr.get('lids'), f, [0])[0]
    blink = 0.0
    for b in tr.get('blinks', []):
        for ff, v in zip(range(b, b + 6), (0.5, 1.0, 1.0, 0.55, 0.2, 0.0)):
            if ff == f:
                blink = max(blink, v)
    brw = keyed(tr.get('brows'), f, [0, 0])
    mo = held(tr.get('mouth'), f, ['X', 0])
    smile = float(mo[1]) if len(mo) > 1 else 0.0
    for e in rig['eyes']:
        s = e['side']
        e['gaze'].rotation_euler = (math.radians(-g[1]), 0, math.radians(g[0]))
        rest = rig.get('lid_rest', 62.0) - 10.0 * smile
        close = min(1.0, max(lids, blink))
        e['lid'].rotation_euler = (math.radians(-(rest - close * (rest + 70.0))), 0, 0)
        e['brow'].delta_location = (0, 0, 0.0025 * brw[0] + 0.0012 * smile - 0.0008 * close)
        e['brow'].rotation_euler = (0, math.radians(-s * (8.0 * brw[0] - 4.0 * smile - 14.0 * brw[1])), 0)
    key = mo[0]
    smi = 1 if smile > 0.4 else 0
    if (key, smi) not in rig['mouths']:
        smi = 0
    for (k, si), objs in rig['mouths'].items():
        hide = not (k == key and si == smi)
        for o in objs:
            o.hide_render = hide
    return gait


def collect(rig):
    """Every render object of a puppet (for hiding it)."""
    out = []
    def walk(o):
        for ch in o.children:
            if ch.type in ('MESH', 'CURVE', 'META', 'FONT'):
                out.append(ch)
            walk(ch)
    walk(rig['puppet'])
    mouth_objs = {id(o) for objs in rig['mouths'].values() for o in objs}
    return [o for o in out if id(o) not in mouth_objs]


def apply_props(P, shot, f, perfs, rigs, rnd_seed):
    n = shot['frames']
    # cotton-wool puffs: explicit ones plus a trail behind any puppet in a zip
    spawns = [tuple(p) for p in shot.get('puffs', [])]                  # [frame, x, y, size]
    for name, pf in perfs.items():
        for g in range(0, n, 2):
            if pf.gait(g) == 'zip' and float(held(pf.tr.get('visible'), g, [1])[0]) > 0.5 and g % 4 == 0:
                p = keyed(pf.tr.get('pos'), g, [0, 0])
                spawns.append((g, p[0], p[1], 0.9))
    live = []
    for (g, x, y, size) in spawns:
        age = f - g
        life = 14
        if 0 <= age < life:
            live.append((age / life, x, y, size, g))
    live.sort(key=lambda a: a[0])
    for i, o in enumerate(P['puffs']):
        if i < len(live):
            u, x, y, size, g = live[i]
            r = random.Random(int(g * 31 + x * 1000))
            sc = size * (0.6 + 1.2 * u) * (1.0 if u < 0.6 else max(0.05, 1 - (u - 0.6) / 0.4))
            o.location = (x + r.uniform(-0.01, 0.01) - 0.01 * u, y + r.uniform(-0.01, 0.01), 0.010 + 0.025 * u)
            o.scale = (sc, sc, sc)
            o.rotation_euler = (r.uniform(0, 3), r.uniform(0, 3), u * 2)
            o.hide_render = False
        else:
            o.hide_render = True
    # Zzz rising from a sleeper: shot['zzz'] = [f0, f1, x, y, z]
    if P.get('zzz'):
        f0, f1, x, y, z = shot['zzz']
        for i, o in enumerate(P['zzz']):
            o.hide_render = True
            for k in range(-3, 40):
                s0 = f0 + k * 24 + i * 8
                age = f - s0
                if 0 <= age < 24 and f0 <= s0 < f1:
                    u = age / 24
                    o.location = (x + 0.02 * u + 0.006 * math.sin(u * 6), y, z + 0.06 * u)
                    sc = 0.5 + 0.7 * u if u < 0.75 else (0.5 + 0.7 * 0.75) * (1 - (u - 0.75) / 0.25)
                    o.scale = (sc, sc, sc)
                    o.rotation_euler = (math.radians(90), math.radians(-12 + 20 * u), math.radians(shot.get('zzz_yaw', 0)))
                    o.hide_render = False
    # confetti: shot['confetti'] = [f0, x, y, z]
    if P.get('confetti'):
        f0, x, y, z = shot['confetti']
        for c in P['confetti']:
            age = (f - f0) / FPS
            if age < 0:
                c['o'].hide_render = True
                continue
            c['o'].hide_render = False
            up = 0.25 * c['sp']
            zz = z + up * age - 0.5 * 0.9 * age * age
            zz = max(0.002, zz)
            k = min(age, 1.2)
            c['o'].location = (x + c['dx'] * k + 0.01 * math.sin(c['ph'] + age * 5), y + c['dy'] * k, zz)
            c['o'].rotation_euler = (c['rx'] * age if zz > 0.003 else 0, c['ry'] * age if zz > 0.003 else 0, c['ph'])
    # ribbon: shot['ribbon_break'] = frame
    if P.get('ribbon') is not None:
        fb = shot.get('ribbon_break')
        for r in P['ribbon']:
            if fb is None or f < fb:
                ang = 0.0
            else:
                age = (f - fb) / FPS
                ang = 80.0 * (1 - math.exp(-age * 5)) + 18.0 * math.exp(-age * 2.5) * math.sin(age * 12)
            r['piv'].rotation_euler = (math.radians(-r['side'] * ang), 0, 0)


# ---------------------------------------------------------------- shot set-up
def light_rig(shot):
    sc = bpy.context.scene
    sd = bpy.data.lights.new('Sun', 'SUN')
    sd.energy = shot.get('sun', 3.2)
    sd.angle = math.radians(9)
    sd.color = (1.0, 0.94, 0.85)
    sun = link(bpy.data.objects.new('Sun', sd))
    d = Vector(shot.get('sun_dir', (0.45, 0.75, -0.75))).normalized()
    sun.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    w = bpy.data.worlds.new('W'); sc.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*lin((0.62, 0.74, 0.90)), 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = shot.get('world', 0.55)
    # a soft bounce card near the camera side, like a white poly board on set
    for nm, loc, tgt, pw, sz, col in shot.get('lamps', []):
        ld = bpy.data.lights.new(nm, 'AREA')
        ld.energy = pw; ld.size = sz; ld.color = col
        o = link(bpy.data.objects.new(nm, ld))
        o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


def build_shot(shot):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    BOIL_MATS.clear()
    sc = bpy.context.scene
    rnd = random.Random(7)
    S = build_course(rnd, shot)
    P = build_props(random.Random(11), shot)
    P['ribbon'] = S['ribbon']
    rigs = {}
    cast = shot.get('chars', {})
    for name, tr in cast.items():
        keys = sorted({m[1] for m in tr.get('mouth', [[0, 'X']])} | {'X'})
        if name == 'chombe':
            r = build_chombe2(keys)
            r['waddle'] = 6.0
        else:
            r = build_bubu(keys)
            r['waddle'] = 3.0
            r['lid_rest'] = 80.0
        r['name'] = name
        r['all'] = collect(r)
        rigs[name] = r
    light_rig(shot)
    cd = bpy.data.cameras.new('Cam')
    cam = link(bpy.data.objects.new('Cam', cd))
    sc.camera = cam
    cd.sensor_width = 36
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = shot.get('fstop', 4.0)
    cd.clip_start = 0.01
    cd.clip_end = 20
    focus = empty('Focus')
    cd.dof.focus_object = focus
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 5
    sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Punchy'
    sc.view_settings.exposure = shot.get('exposure', -0.5)
    sc.render.use_motion_blur = False
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '16'
    perfs = {name: Perf(rigs[name], tr, shot['frames']) for name, tr in cast.items()}
    return dict(rigs=rigs, perfs=perfs, P=P, cam=cam, focus=focus)


def set_frame(B, shot, f):
    for name, rig in B['rigs'].items():
        apply_pose(rig, B['perfs'][name], f, shot)
    apply_props(B['P'], shot, f, B['perfs'], B['rigs'], 0)
    for m in BOIL_MATS:
        m.node_tree.nodes['Boil'].outputs[0].default_value = (f // 2) * 0.031
    c = keyed(shot['cam'], f, shot['cam'][0][1:8])
    cam = B['cam']
    cam.location = Vector(c[0:3])
    cam.rotation_euler = (Vector(c[3:6]) - Vector(c[0:3])).to_track_quat('-Z', 'Y').to_euler()
    shake = shot.get('shake')
    if shake and shake[0] <= f <= shake[1]:
        r = random.Random(f)
        cam.rotation_euler.x += r.uniform(-1, 1) * shake[2]
        cam.rotation_euler.z += r.uniform(-1, 1) * shake[2]
    cam.data.lens = c[6]
    if shot.get('focus_on'):
        rig = B['rigs'][shot['focus_on']]
        bpy.context.view_layer.update()
        p = rig['puppet'].matrix_world.translation
        B['focus'].location = (p.x, p.y - 0.03, p.z + 0.13)
    else:
        B['focus'].location = Vector(keyed(shot.get('focus'), f, [0, 0, 0.1]))


def load_film(path):
    film = json.load(open(path))
    start = 0
    for s in film['shots']:
        s['start'] = start
        start += s['frames']
    film['total'] = start
    return film


def shot_of(film, g):
    for s in film['shots']:
        if s['start'] <= g < s['start'] + s['frames']:
            return s, g - s['start']
    raise ValueError(g)


def main():
    mode, path = sys.argv[1], sys.argv[2]
    film = load_film(path)
    if mode == 'list':
        print(','.join(str(g) for g in range(0, film['total'], 2)))
        return
    res, samples = '1280x720', 48
    if '--res' in sys.argv:
        res = sys.argv[sys.argv.index('--res') + 1]
    if '--samples' in sys.argv:
        samples = int(sys.argv[sys.argv.index('--samples') + 1])
    W, H = (int(x) for x in res.split('x'))
    if mode == 'still':
        gl = [int(sys.argv[3])]
        outs = {gl[0] - gl[0] % 2: sys.argv[4]}
    else:
        gl = [int(x) for x in sys.argv[3].split(',') if x.strip()]
        outdir = sys.argv[4]
        os.makedirs(outdir, exist_ok=True)
        outs = {g - g % 2: os.path.join(outdir, f'f{g - g % 2:05d}.png') for g in gl}
    frames = sorted(outs)
    by_shot = {}
    for g in frames:
        s, lf = shot_of(film, g)
        by_shot.setdefault(s['name'], (s, []))[1].append((g, lf))
    for name, (s, items) in by_shot.items():
        B = build_shot(s)
        sc = bpy.context.scene
        sc.render.resolution_x, sc.render.resolution_y = W, H
        sc.cycles.samples = samples
        for g, lf in items:
            lf -= lf % 2
            set_frame(B, s, lf)
            p = os.path.abspath(outs[g])
            sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            if mode == 'frames' and g + 1 < film['total']:
                shutil.copy(p, os.path.join(os.path.dirname(p), f'f{g + 1:05d}.png'))
            print('frame', g, name, flush=True)


if __name__ == '__main__':
    main()
