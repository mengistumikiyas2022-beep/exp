"""A realistic, friendly human presenter for Chombe Kids, made entirely with code.

Body: MakeHuman's open human model (via MPFB2, GPL code, CC0 data), a ~10-year-old Ethiopian girl.
Face: MakeHuman's FACS-style expression units as shape keys, driven by the voice track
(Rhubarb Lip Sync cues + the audio's loudness and brightness), with blinks, brow lifts, smiles,
eye darts and head motion layered on top. Skin, hair, brows, lashes and clothes are procedural
(Cycles, subsurface skin, Chiang hair). Nothing is AI-generated.

  python kids/human/human.py still  <shot.json> <out.png> [--frame F] [--res WxH] [--samples N]
  python kids/human/human.py frames <shot.json> <csv frames> <outdir> [--res WxH] [--samples N]

Needs: MPFB2 source (env MPFB_SRC, default /tmp/hum/mpfb2/src) and the MakeHuman eyes
(env MH_EYES, default /tmp/hum/mh/makehuman/data/eyes).
"""
import glob
import json
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector
import bmesh

HERE = os.path.dirname(os.path.abspath(__file__))
KIDS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(KIDS, 'pixar3d'))
import groom  # noqa: E402

FPS = 24
MPFB_SRC = os.environ.get('MPFB_SRC', '/tmp/hum/mpfb2/src')
MH_EYES = os.environ.get('MH_EYES', '/tmp/hum/mh/makehuman/data/eyes')


# ----------------------------------------------------------------------------- MPFB under pip bpy
def load_mpfb():
    home = os.environ.get('MPFB_HOME', '/tmp/mpfb_home')
    os.makedirs(home, exist_ok=True)

    def ext_path_user(package, path='', create=False):
        p = os.path.join(home, path)
        if create:
            os.makedirs(p, exist_ok=True)
        return p

    bpy.utils.extension_path_user = ext_path_user
    sys.path.insert(0, MPFB_SRC)
    import mpfb
    if 'mpfb' not in bpy.context.preferences.addons:
        bpy.context.preferences.addons.new().module = 'mpfb'
    try:
        mpfb.register()
    except Exception as e:  # some UI parts can't register headless; the services work
        print('mpfb register warning:', repr(e)[:200])


def lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


# ----------------------------------------------------------------------------- materials
def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    return m, nt, p


def skin_material(name, base, *, nails=False):
    """Subsurface skin: melanin base with mottling, warm flush, pores and micro-roughness breakup.
    MPFB's UV masks (CC0) place the lips, eyelids, ears and the inside of the mouth."""
    m, nt, p = new_mat(name)
    N, L = nt.nodes, nt.links
    uv = N.new('ShaderNodeTexCoord').outputs['UV']
    texdir = os.path.join(MPFB_SRC, 'mpfb', 'data', 'textures')
    # procedural detail runs on the rest-pose position (no seam down the middle like the mirrored UVs)
    ra = N.new('ShaderNodeAttribute')
    ra.attribute_name = 'rest'
    rs = N.new('ShaderNodeVectorMath')
    rs.operation = 'SCALE'
    rs.inputs['Scale'].default_value = 2.5
    L.new(ra.outputs['Vector'], rs.inputs[0])
    pos = rs.outputs['Vector']

    def mask(fname):
        im = N.new('ShaderNodeTexImage')
        im.image = bpy.data.images.load(os.path.join(texdir, fname), check_existing=True)
        im.image.colorspace_settings.name = 'Non-Color'
        L.new(uv, im.inputs['Vector'])
        return im.outputs['Color']

    def noise(scale, detail=3.0, rough=0.55):
        n = N.new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value = scale
        n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough
        L.new(pos, n.inputs['Vector'])
        return n.outputs['Fac']

    def mr(v, a, b, c, d):
        n = N.new('ShaderNodeMapRange')
        L.new(v, n.inputs['Value'])
        n.inputs['From Min'].default_value, n.inputs['From Max'].default_value = a, b
        n.inputs['To Min'].default_value, n.inputs['To Max'].default_value = c, d
        return n.outputs['Result']

    def mix(fac, a, b, mode='MIX', dtype='RGBA'):
        n = N.new('ShaderNodeMix')
        n.data_type = dtype
        n.blend_type = mode
        if isinstance(fac, float):
            n.inputs['Factor'].default_value = fac
        else:
            L.new(fac, n.inputs['Factor'])
        ia, ib = (n.inputs['A'], n.inputs['B']) if dtype == 'RGBA' else (n.inputs[2], n.inputs[3])
        for sock, v in ((ia, a), (ib, b)):
            if isinstance(v, tuple):
                sock.default_value = (*v, 1.0)
            elif isinstance(v, float):
                sock.default_value = v
            else:
                L.new(v, sock)
        return n.outputs['Result'] if dtype == 'RGBA' else n.outputs[0]

    col = mix(mr(noise(18.0, 4.0), 0.3, 0.7, 0.0, 1.0), tuple(c * 0.88 for c in base), tuple(c * 1.08 for c in base))
    flush = mr(noise(6.0, 2.0), 0.45, 0.75, 0.0, 0.22)
    col = mix(flush, col, (base[0] * 1.10, base[1] * 0.86, base[2] * 0.80))
    dark = mr(noise(260.0, 2.0), 0.55, 0.80, 0.0, 0.16)
    col = mix(dark, col, tuple(c * 0.72 for c in base))
    rough = mr(noise(90.0, 3.0), 0.3, 0.7, 0.46, 0.60)
    if not nails:
        lipm = mask('mpfb_lips.jpg')
        lipc = (base[0] * 0.86, base[1] * 0.70, base[2] * 0.70)
        col = mix(lipm, col, lipc)
        lids = mask('mpfb_eyelids.jpg')
        col = mix(mr(lids, 0, 1, 0, 0.5), col, tuple(c * 0.78 for c in base))
        mouth = mask('mpfb_inside-mouth.jpg')
        col = mix(mouth, col, (0.16, 0.055, 0.05))
        rough = mix(lipm, rough, 0.38, dtype='FLOAT')
    else:
        rough = 0.22
    L.new(col, p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value = 1.0
    p.inputs['Subsurface Radius'].default_value = (0.65, 0.32, 0.20)
    p.inputs['Subsurface Scale'].default_value = 0.0020
    p.inputs['Subsurface Anisotropy'].default_value = 0.8
    p.inputs['IOR'].default_value = 1.4
    p.inputs['Specular IOR Level'].default_value = 0.30
    if isinstance(rough, float):
        p.inputs['Roughness'].default_value = rough
    else:
        L.new(rough, p.inputs['Roughness'])
    # pores + fine wrinkles as bump
    pores = N.new('ShaderNodeTexVoronoi')
    pores.feature = 'DISTANCE_TO_EDGE'
    pores.inputs['Scale'].default_value = 1800.0
    L.new(pos, pores.inputs['Vector'])
    bmix = N.new('ShaderNodeMath')
    bmix.operation = 'ADD'
    L.new(pores.outputs['Distance'], bmix.inputs[0])
    L.new(mr(noise(900.0, 2.0), 0.0, 1.0, 0.0, 0.4), bmix.inputs[1])
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.45
    bump.inputs['Distance'].default_value = 0.0003
    L.new(bmix.outputs[0], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


def plain(name, color, rough=0.5, sss=0.0, **kw):
    m, nt, p = new_mat(name)
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Subsurface Weight'].default_value = sss
    for k, v in kw.items():
        p.inputs[k].default_value = v
    return m


def hair_material(name, melanin=0.92, rough=0.38):
    m, nt, _ = new_mat(name)
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    h = nt.nodes.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization = 'MELANIN'
    h.model = 'CHIANG'
    for k, v in (('Melanin', melanin), ('Melanin Redness', 0.35), ('Roughness', rough), ('Radial Roughness', 0.6),
                 ('Coat', 0.1), ('Random Color', 0.10), ('Random Roughness', 0.25)):
        for inp in h.inputs:
            if inp.name == k:
                inp.default_value = v
    nt.links.new(h.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    return m


def kemis_material(name, neck_attr='tibeb'):
    """White cotton habesha kemis with a woven tibeb border (bands of small diamonds) at the neckline."""
    m, nt, p = new_mat(name)
    N, L = nt.nodes, nt.links
    uv = N.new('ShaderNodeTexCoord').outputs['UV']
    att = N.new('ShaderNodeAttribute')
    att.attribute_name = neck_attr
    # weave: two fine sine waves -> bump and slight colour
    wv = N.new('ShaderNodeTexWave')
    wv.inputs['Scale'].default_value = 900.0
    wv.inputs['Distortion'].default_value = 1.5
    L.new(uv, wv.inputs['Vector'])
    wv2 = N.new('ShaderNodeTexWave')
    wv2.bands_direction = 'Y'
    wv2.inputs['Scale'].default_value = 900.0
    L.new(uv, wv2.inputs['Vector'])
    weave = N.new('ShaderNodeMath')
    weave.operation = 'MULTIPLY'
    L.new(wv.outputs['Fac'], weave.inputs[0])
    L.new(wv2.outputs['Fac'], weave.inputs[1])
    # tibeb band: attribute (0 at the neck edge .. 1 far away) -> stripes + diamond motif
    band = N.new('ShaderNodeMapRange')
    L.new(att.outputs['Fac'], band.inputs['Value'])
    band.inputs['From Min'].default_value, band.inputs['From Max'].default_value = 0.0, 1.0
    band.inputs['To Min'].default_value, band.inputs['To Max'].default_value = 0.0, 7.0
    band.clamp = False
    frac = N.new('ShaderNodeMath')
    frac.operation = 'FRACT'
    L.new(band.outputs['Result'], frac.inputs[0])
    inside = N.new('ShaderNodeMath')
    inside.operation = 'LESS_THAN'
    L.new(att.outputs['Fac'], inside.inputs[0])
    inside.inputs[1].default_value = 0.92
    # diamonds along the band from UV x (around the neck)
    sep = N.new('ShaderNodeSeparateXYZ')
    L.new(uv, sep.inputs[0])
    dm = N.new('ShaderNodeMath')
    dm.operation = 'PINGPONG'
    xs = N.new('ShaderNodeMath')
    xs.operation = 'MULTIPLY'
    L.new(sep.outputs['X'], xs.inputs[0])
    xs.inputs[1].default_value = 260.0
    L.new(xs.outputs[0], dm.inputs[0])
    dm.inputs[1].default_value = 0.5
    dd = N.new('ShaderNodeMath')
    dd.operation = 'ADD'
    L.new(dm.outputs[0], dd.inputs[0])
    pp = N.new('ShaderNodeMath')
    pp.operation = 'PINGPONG'
    L.new(frac.outputs[0], pp.inputs[0])
    pp.inputs[1].default_value = 0.5
    L.new(pp.outputs[0], dd.inputs[1])
    motif = N.new('ShaderNodeMath')
    motif.operation = 'LESS_THAN'
    L.new(dd.outputs[0], motif.inputs[0])
    motif.inputs[1].default_value = 0.42
    ramp = N.new('ShaderNodeValToRGB')
    L.new(band.outputs['Result'], ramp.inputs['Fac'])
    ramp.color_ramp.interpolation = 'CONSTANT'
    cr = ramp.color_ramp
    cols = [(0.0, (0.05, 0.28, 0.12)), (1 / 7, (0.85, 0.62, 0.08)), (2 / 7, (0.62, 0.06, 0.05)),
            (3 / 7, (0.85, 0.62, 0.08)), (4 / 7, (0.05, 0.28, 0.12)), (5 / 7, (0.92, 0.90, 0.85)), (6 / 7, (0.92, 0.90, 0.85))]
    cr.elements[0].position, cr.elements[0].color = cols[0][0], (*lin(cols[0][1]), 1)
    cr.elements[1].position, cr.elements[1].color = cols[1][0], (*lin(cols[1][1]), 1)
    for pos, c in cols[2:]:
        e = cr.elements.new(pos)
        e.color = (*lin(c), 1)
    # motif colour inside the middle red stripe
    mot = N.new('ShaderNodeMix')
    mot.data_type = 'RGBA'
    L.new(motif.outputs[0], mot.inputs['Factor'])
    L.new(ramp.outputs['Color'], mot.inputs['A'])
    mot.inputs['B'].default_value = (*lin((0.90, 0.70, 0.12)), 1)
    cotton = (*lin((0.90, 0.88, 0.83)), 1)
    final = N.new('ShaderNodeMix')
    final.data_type = 'RGBA'
    L.new(inside.outputs[0], final.inputs['Factor'])
    final.inputs['A'].default_value = cotton
    L.new(mot.outputs['Result'], final.inputs['B'])
    shade = N.new('ShaderNodeMix')
    shade.data_type = 'RGBA'
    shade.blend_type = 'MULTIPLY'
    shade.inputs['Factor'].default_value = 0.12
    L.new(final.outputs['Result'], shade.inputs['A'])
    L.new(weave.outputs[0], shade.inputs['B'])
    L.new(shade.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.85
    p.inputs['Sheen Weight'].default_value = 0.6
    p.inputs['Sheen Roughness'].default_value = 0.5
    p.inputs['Subsurface Weight'].default_value = 0.15
    p.inputs['Subsurface Radius'].default_value = (0.3, 0.3, 0.3)
    p.inputs['Subsurface Scale'].default_value = 0.002
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.25
    bump.inputs['Distance'].default_value = 0.0004
    L.new(weave.outputs[0], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m


# ----------------------------------------------------------------------------- the character
FACE_SHAPE = (('eyes/l-eye-scale-incr', 0.30), ('eyes/r-eye-scale-incr', 0.30),
              ('cheek/l-cheek-volume-incr', 0.35), ('cheek/r-cheek-volume-incr', 0.35),
              ('mouth/mouth-lowerlip-volume-incr', 0.30), ('mouth/mouth-upperlip-volume-incr', 0.20),
              ('nose/nose-scale-horiz-decr', 0.12), ('chin/chin-width-decr', 0.15))


def build_character():
    load_mpfb()
    from mpfb.services.humanservice import HumanService
    from mpfb.services.targetservice import TargetService
    T = os.path.join(MPFB_SRC, 'mpfb', 'data', 'targets')
    macro = TargetService.get_default_macro_info_dict()
    macro.update(gender=0.0, age=0.17, muscle=0.5, weight=0.55, proportions=0.6)
    macro['race'] = {'african': 0.9, 'asian': 0.0, 'caucasian': 0.1}
    body = HumanService.create_human(macro_detail_dict=macro)
    for f, w in FACE_SHAPE:
        TargetService.load_target(body, f'{T}/{f}.target.gz', weight=w, name=f.split('/')[-1])
    TargetService.bake_targets(body)
    for u in sorted(glob.glob(f'{T}/expression/units/african/*.target.gz')):
        TargetService.load_target(body, u, weight=0.0, name=os.path.basename(u).replace('.target.gz', ''))
    rig = HumanService.add_builtin_rig(body, 'default', import_weights=True)
    eyes = HumanService.add_mhclo_asset(os.path.join(MH_EYES, 'high-poly', 'high-poly.mhclo'), body,
                                        asset_type='Eyes', material_type='PROCEDURAL_EYES')
    C = {'body': body, 'rig': rig, 'eyes': eyes}

    me = body.data
    vg = body.vertex_groups

    def combine(name, parts):
        g = vg.new(name=name)
        idx = {vg[p].index for p in parts}
        for v in me.vertices:
            w = max((x.weight for x in v.groups if x.group in idx), default=0.0)
            if w > 0.5:
                g.add([v.index], 1.0, 'REPLACE')
        return g

    combine('teeth', ['helper-upper-teeth', 'helper-lower-teeth'])
    combine('lashes', ['helper-l-eyelashes-1', 'helper-l-eyelashes-2', 'helper-r-eyelashes-1', 'helper-r-eyelashes-2'])

    def helper(name, group, mat):
        ob = body.copy()          # shares the mesh, so the expression keys drive it too
        ob.name = name
        bpy.context.scene.collection.objects.link(ob)
        for mod in ob.modifiers:
            if mod.type == 'MASK':
                mod.vertex_group = group
        ob.parent = body.parent
        for s in ob.material_slots:
            s.link = 'OBJECT'
            s.material = mat
        return ob

    # skin on the body slots
    tone = lin((0.36, 0.235, 0.175))
    skin = skin_material('Skin', tone)
    nails = skin_material('Nails', tuple(min(1, c * 1.5) for c in tone), nails=True)
    me.materials.clear()
    for m in (skin, skin, nails):
        me.materials.append(m)
    lip_i, nail_i = vg['lips'].index, {vg[g].index for g in ('fingernails', 'toenails') if g in vg}
    vin = {}
    for v in me.vertices:
        for g in v.groups:
            if g.weight > 0.5:
                if g.group == lip_i:
                    vin[v.index] = 1
                elif g.group in nail_i:
                    vin[v.index] = 2
    for poly in me.polygons:
        mats = [vin.get(i, 0) for i in poly.vertices]
        poly.material_index = 1 if all(m == 1 for m in mats) else 2 if all(m == 2 for m in mats) else 0
    # MakeHuman's teeth helpers are plain strips; they stay as invisible carriers that the expression
    # keys and the rig move, and real-looking procedural teeth ride on them (Surface Deform).
    tm = plain('TeethHelper', (0.5, 0.5, 0.5), 0.5)
    C['teeth'] = helper('Teeth', 'helper-upper-teeth', tm)
    C['teeth_lo'] = helper('TeethLo', 'helper-lower-teeth', tm)
    for ob in (C['teeth'], C['teeth_lo']):
        for mod in list(ob.modifiers):
            if mod.type == 'SUBSURF':          # same topology in viewport and render, for the binding
                ob.modifiers.remove(mod)
        for a in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter', 'visible_shadow'):
            setattr(ob, a, False)
    C['tongue'] = helper('Tongue', 'helper-tongue', plain('Tongue', lin((0.40, 0.15, 0.15)), 0.35, 0.5))
    build_teeth(C)

    # eyes: dark brown iris, slightly smaller pupil
    for nd in eyes.data.materials[0].node_tree.nodes:
        if nd.type == 'GROUP':
            ins = {i.name: i for i in nd.inputs}
            for k, c in (('IrisMajorColor', (0.30, 0.15, 0.055)), ('IrisMinorColor', (0.13, 0.065, 0.025)),
                         ('IrisSection4Color', (0.06, 0.035, 0.015)), ('EyeWhiteColor', (0.80, 0.74, 0.68))):
                if k in ins:
                    ins[k].default_value = (*lin(c), 1)
            if 'PupilSize' in ins:
                ins['PupilSize'].default_value = 0.27
    for ob in (body, C['tongue']):
        sub = ob.modifiers.new('Subdiv', 'SUBSURF')
        sub.levels, sub.render_levels = 1, 2
    pose_rest(C)
    add_grooms(C)
    add_kemis(C)
    return C


def bone_head(C, name):
    rig = C['rig']
    bpy.context.view_layer.update()
    return rig.matrix_world @ rig.pose.bones[name].head


def pose_rest(C):
    pb = C['rig'].pose.bones
    for b in pb:
        b.rotation_mode = 'XYZ'
    pb['upperarm01.L'].rotation_euler = (0, math.radians(64), 0)
    pb['upperarm01.R'].rotation_euler = (0, math.radians(-64), 0)
    pb['lowerarm01.L'].rotation_euler = (math.radians(-12), 0, 0)
    pb['lowerarm01.R'].rotation_euler = (math.radians(-12), 0, 0)
    for s in 'LR':
        pb['clavicle.' + s].rotation_euler = (0, 0, 0)


def tooth_material():
    m, nt, p = new_mat('Enamel')
    p.inputs['Base Color'].default_value = (*lin((0.86, 0.82, 0.74)), 1)
    p.inputs['Roughness'].default_value = 0.18
    p.inputs['Subsurface Weight'].default_value = 0.35
    p.inputs['Subsurface Radius'].default_value = (0.9, 0.8, 0.6)
    p.inputs['Subsurface Scale'].default_value = 0.0006
    p.inputs['Coat Weight'].default_value = 0.5
    p.inputs['Coat Roughness'].default_value = 0.08
    return m


def build_teeth(C):
    """Child's upper and lower front teeth plus gums, shaped from code, riding on MakeHuman's teeth strips."""
    body = C['body']
    me = body.data
    vg = body.vertex_groups
    co = rest_coords(C)
    enamel = tooth_material()
    gum = plain('Gum', lin((0.62, 0.30, 0.30)), 0.35, 0.6)
    lips_i = vg['lips'].index
    lip_pts = [c for v, c in zip(me.vertices, co) if abs(c.x) < 0.004 and any(g.group == lips_i and g.weight > 0.5 for g in v.groups)]
    mouth_z = 0.5 * (min(c.z for c in lip_pts) + max(c.z for c in lip_pts))
    lip_front = min(c.y for c in lip_pts)
    for key, grp, upper in (('teeth', 'helper-upper-teeth', True), ('teeth_lo', 'helper-lower-teeth', False)):
        gi = vg[grp].index
        pts = [c for v, c in zip(me.vertices, co) if any(g.group == gi and g.weight > 0.5 for g in v.groups)]
        # front arc of the strip: y = y0 + k x^2 (least squares on its frontmost points per x slice)
        front = {}
        for c in pts:
            b = round(c.x / 0.002)
            if b not in front or c.y < front[b].y:
                front[b] = c
        xs = [c.x for c in front.values()]
        ys = [c.y for c in front.values()]
        import numpy as np
        A = np.vstack([np.ones(len(xs)), np.array(xs) ** 2]).T
        y0, k = np.linalg.lstsq(A, np.array(ys), rcond=None)[0]
        k = 44.0 if upper else 50.0      # a child's dental arch: canines ~1 cm behind the incisors
        y0 = min(y0, lip_front + (0.0090 if upper else 0.0125))      # sit just behind the lips
        bm = bmesh.new()
        # tooth widths from the midline out (central incisor, lateral, canine, premolar), child-sized
        widths = [0.0069, 0.0055, 0.0061] if upper else [0.0045, 0.0049, 0.0055]
        heights = [0.0085, 0.0074, 0.0080] if upper else [0.0070, 0.0072, 0.0076]
        edge_z = mouth_z + (-0.0004 if upper else -0.0010)
        rnd = random.Random(3 if upper else 4)
        for side in (1, -1):
            s_acc = 0.0
            for i, (w, h) in enumerate(zip(widths, heights)):
                sc = s_acc + w / 2
                s_acc += w + 0.00012
                # walk along the parabola by arc length
                x, d = 0.0, 0.0
                while d < sc:
                    dx = 0.0002
                    d += math.hypot(dx, 2 * k * x * dx)
                    x += dx
                x *= side
                y = y0 + k * x * x
                ang = math.atan2(2 * k * x, 1.0)
                depth = 0.0050 if i < 2 else 0.0060
                res = bmesh.ops.create_cube(bm, size=1.0)
                vs = res['verts']
                for v in vs:
                    vx, vy, vz = v.co
                    zz = vz + 0.5                       # 0 at the biting edge, 1 at the root
                    taper = 1.0 - 0.10 * zz
                    tx = vx * w * taper * (0.92 if i >= 2 else 1.0)
                    ty = (vy + 0.5) * depth * (0.55 + 0.45 * zz)    # thin biting edge, thicker root
                    tz = zz * h
                    v.co = Vector((tx, ty, tz))
                rot = Matrix.Rotation(-ang, 4, 'Z')
                tilt = Matrix.Rotation(math.radians((-8 if upper else 6) + rnd.uniform(-2, 2)), 4, 'X')
                flip = Matrix.Identity(4) if upper else Matrix.Scale(-1, 4, Vector((0, 0, 1)))
                ez = edge_z + (0.0 if i < 2 else (0.0006 if upper else -0.0006)) + rnd.uniform(-0.0002, 0.0002)
                M = Matrix.Translation((x, y, ez)) @ rot @ tilt @ flip
                bmesh.ops.transform(bm, matrix=M, verts=vs)
                if not upper:
                    bmesh.ops.reverse_faces(bm, faces=list({f for v in vs for f in v.link_faces}))
        tme = bpy.data.meshes.new(key + '_mesh')
        bm.to_mesh(tme)
        bm.free()
        ob = bpy.data.objects.new('Teeth_' + ('up' if upper else 'lo'), tme)
        bpy.context.scene.collection.objects.link(ob)
        ob.data.materials.append(enamel)
        for poly in ob.data.polygons:
            poly.use_smooth = True
        bev = ob.modifiers.new('Round', 'BEVEL')
        bev.width = 0.0011
        bev.segments = 3
        sub = ob.modifiers.new('Sub', 'SUBSURF')
        sub.levels = sub.render_levels = 1
        # gums: a soft tube along the same arc, over the tooth roots
        cu = bpy.data.curves.new(key + '_gum', 'CURVE')
        cu.dimensions = '3D'
        cu.bevel_depth = 0.0032
        cu.bevel_resolution = 3
        sp = cu.splines.new('POLY')
        n = 15
        sp.points.add(n - 1)
        span = 0.016
        gz = edge_z + (1 if upper else -1) * (max(heights) - 0.0012)
        for j in range(n):
            x = -span + 2 * span * j / (n - 1)
            sp.points[j].co = (x, y0 + k * x * x + 0.0028, gz + (1 if upper else -1) * 0.0012 * (x / span) ** 2, 1)
        gob = bpy.data.objects.new('Gum_' + ('up' if upper else 'lo'), cu)
        bpy.context.scene.collection.objects.link(gob)
        cu.materials.append(gum)
        bpy.context.view_layer.update()
        gmesh = bpy.data.meshes.new_from_object(gob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(gob)
        gob = bpy.data.objects.new('Gum_' + ('up' if upper else 'lo'), gmesh)
        bpy.context.scene.collection.objects.link(gob)
        for o in (ob, gob):
            sd = o.modifiers.new('Ride', 'SURFACE_DEFORM')
            sd.target = C[key]
            sd.falloff = 2.0
        C[key + '_obj'] = (ob, gob)
    # bind at rest (all keys at 0 now)
    bpy.context.view_layer.update()
    for key in ('teeth', 'teeth_lo'):
        for o in C[key + '_obj']:
            bpy.context.view_layer.objects.active = o
            with bpy.context.temp_override(object=o, active_object=o):
                bpy.ops.object.surfacedeform_bind(modifier='Ride')
            print('bound', o.name, o.modifiers['Ride'].is_bound, flush=True)


def rest_coords(C):
    """Undeformed, macro-shaped vertex positions in world space (rig rest pose)."""
    body = C['body']
    return [body.matrix_world @ v.co for v in body.data.vertices]


def add_rest_attr(obj):
    me = obj.data
    if 'rest' not in me.attributes:
        at = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT')
        at.data.foreach_set('vector', [x for v in me.vertices for x in v.co])


def add_brow_masks(body, el, er):
    """A Geometry Nodes modifier (last on the body) that stores brow_L / brow_R masks computed from 'rest'."""
    ng = bpy.data.node_groups.new('BrowMasks', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    g = groom.G(ng)
    gin, gout = g.node('NodeGroupInput'), g.node('NodeGroupOutput')
    geo = gin.outputs[0]
    rest = g.attr('rest', vec=True)
    sep = g.node('ShaderNodeSeparateXYZ')
    g.link(rest, sep.inputs[0])
    X, Y, Z = sep.outputs['X'], sep.outputs['Y'], sep.outputs['Z']

    def smooth(e0, e1, x):
        nd = g.node('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP')
        g.put(nd.inputs['Value'], x)
        nd.inputs['From Min'].default_value, nd.inputs['From Max'].default_value = e0, e1
        return nd.outputs['Result']

    nz = g.node('ShaderNodeTexNoise')
    g.link(rest, nz.inputs['Vector'])
    nz.inputs['Scale'].default_value = 420.0
    jitter = g.math('MULTIPLY', g.math('SUBTRACT', nz.outputs['Fac'], 0.5), 0.0016)
    for side, ec, sx in (('L', el, 1.0), ('R', er, -1.0)):
        dx = g.math('SUBTRACT', g.math('MULTIPLY', X, sx), abs(ec.x))
        q = g.math('DIVIDE', dx, 0.021)
        arc = g.math('ADD', ec.z + 0.0175, g.math('MULTIPLY', 0.0035, g.math('SUBTRACT', 1.0, g.math('MULTIPLY', q, q))))
        half = g.math('ADD', 0.0007, g.math('MULTIPLY', 0.0029, g.math('SUBTRACT', 1.0, g.math('DIVIDE', g.math('MAXIMUM', dx, 0.0), 0.028))))
        dz = g.math('ADD', g.math('ABSOLUTE', g.math('SUBTRACT', Z, arc)), jitter)
        across = g.math('SUBTRACT', 1.0, smooth(0.0, 1.0, g.math('DIVIDE', dz, half)))
        inner = smooth(-0.0175, -0.0125, dx)
        outer = g.math('SUBTRACT', 1.0, smooth(0.019, 0.025, dx))
        front = g.math('LESS_THAN', Y, ec.y + 0.004)
        sidem = g.math('GREATER_THAN', g.math('MULTIPLY', X, sx), 0.0)
        m = g.math('MULTIPLY', g.math('MULTIPLY', across, inner), g.math('MULTIPLY', outer, g.math('MULTIPLY', front, sidem)))
        geo = g.store(geo, 'brow_' + side, m)
    g.link(geo, gout.inputs[0])
    mod = body.modifiers.new('BrowMasks', 'NODES')
    mod.node_group = ng


def add_grooms(C):
    body = C['body']
    me = body.data
    vg = body.vertex_groups
    co = rest_coords(C)
    eye_pts = [C['eyes'].matrix_world @ v.co for v in C['eyes'].data.vertices]
    el = sum((p for p in eye_pts if p.x > 0), Vector()) / max(1, len([p for p in eye_pts if p.x > 0]))
    er = sum((p for p in eye_pts if p.x < 0), Vector()) / max(1, len([p for p in eye_pts if p.x < 0]))
    C['eye_l'], C['eye_r'] = el, er
    body_idx = vg['body'].index
    in_body = [any(g.group == body_idx and g.weight > 0.5 for g in v.groups) for v in me.vertices]

    # hair: the scalp group, with a soft rounded hairline on the forehead and temples
    scalp = vg['scalp']
    hair = vg.new(name='hairmask')
    top = max(c.z for c, b in zip(co, in_body) if b)
    for v, c, b in zip(me.vertices, co, in_body):
        if not b:
            continue
        w = 0.0
        for g in v.groups:
            if g.group == scalp.index:
                w = g.weight
        # hairline: everything above a curve that dips at the temples, plus the back of the head
        hl = el.z + 0.058 - 0.030 * min(1.0, (abs(c.x) / 0.06) ** 2)
        if c.z > hl and c.y > el.y - 0.03 and (c.z > el.z - 0.01 or c.y > el.y + 0.06):
            w = max(w, min(1.0, (c.z - hl) / 0.010))
        if c.y > el.y + 0.075 and c.z > el.z - 0.075 and abs(c.x) < 0.07:      # nape
            w = max(w, min(1.0, (c.z - (el.z - 0.075)) / 0.015))
        if w > 0.0:
            hair.add([v.index], w, 'REPLACE')
    hm = hair_material('Hair', 0.95, 0.40)
    C.setdefault('hair', []).append(groom.add_groom(
        body, hm, density=1_400_000, length=0.050, comb=0.12, sweep_back=0.15, clump=0.45,
        clump_density=40_000, frizz=0.30, wave=0.05, radius=0.00011, points=12, seed=3,
        length_attr='hairlen', density_attr='hairmask', curl=0.0032, curl_turns=6.0))
    # longer at the crown so the afro is rounded, not a helmet
    hl_g = vg.new(name='hairlen')
    for v, c, b in zip(me.vertices, co, in_body):
        if b:
            hl_g.add([v.index], max(0.35, min(1.25, 0.55 + (c.z - el.z) / 0.11)), 'REPLACE')

    # brows: an analytic arc above each eye, evaluated on the rest-pose position of every subdivided
    # point (so the edge is smooth even where the base mesh is coarse) and riding the skin when she
    # raises them. Hair flows outward.
    add_rest_attr(body)
    add_brow_masks(body, el, er)
    bm = hair_material('Brow', 0.93, 0.45)
    for side, sx in (('L', 1.0), ('R', -1.0)):
        C['hair'].append(groom.add_groom(
            body, bm, density=6_500_000, length=0.0075, comb=0.97, flow_vec=(sx, -0.1, 0.22), clump=0.2,
            frizz=0.07, wave=0.02, radius=0.00005, points=5, seed=11 if side == 'L' else 12, density_attr='brow_' + side))
    # lashes: roots on the lid margins, found from MakeHuman's lash helper strips (their row nearest the
    # eyeball sits on the margin). Grown from the skin so they ride the lids when she blinks.
    lash_groups = {vg[g].index: (1 if g.endswith('-1') else 2) for g in
                   ('helper-l-eyelashes-1', 'helper-l-eyelashes-2', 'helper-r-eyelashes-1', 'helper-r-eyelashes-2')}
    roots = []
    for v, c in zip(me.vertices, co):
        for g in v.groups:
            if g.group in lash_groups and g.weight > 0.5:
                ec = el if c.x > 0 else er
                roots.append((c, (c - ec).length, ec))
    # per eye, keep the half of the strip closest to the eyeball centre
    rim_pts = []
    for ec in (el, er):
        mine = sorted([r for r in roots if r[2] is ec], key=lambda r: r[1])
        rim_pts += [r[0] for r in mine[:max(1, len(mine) // 2)]]
    from mathutils.kdtree import KDTree
    kd = KDTree(len(rim_pts))
    for i, c in enumerate(rim_pts):
        kd.insert(c, i)
    kd.balance()
    rim = set()
    for i, (c, b) in enumerate(zip(co, in_body)):
        if b and kd.find(c)[2] < 0.0016:
            rim.add(i)
    up, lo = vg.new(name='lash_up'), vg.new(name='lash_lo')
    for i in rim:
        c = co[i]
        ec = el if c.x > 0 else er
        dx = abs(c.x - ec.x)
        taper = max(0.0, 1.0 - (dx / 0.016) ** 2)
        (up if c.z > ec.z - 0.001 else lo).add([i], 0.25 + 0.75 * taper, 'REPLACE')
    C['lash_rim'] = len(rim)
    print('lash rim verts', len(rim), 'up', sum(1 for i in rim if co[i].z > (el.z - 0.001)), flush=True)
    lm = hair_material('Lash', 1.0, 0.35)
    C['hair'].append(groom.add_groom(
        body, lm, density=6_000_000, length=0.0085, comb=0.55, flow_vec=(0.0, -0.4, 1.0), clump=0.45,
        clump_density=2_000_000, frizz=0.03, wave=0.0, radius=0.000055, points=5, seed=21, density_attr='lash_up'))
    C['hair'].append(groom.add_groom(
        body, lm, density=3_000_000, length=0.0040, comb=0.55, flow_vec=(0.0, -0.4, -1.0), clump=0.3,
        frizz=0.03, wave=0.0, radius=0.00004, points=4, seed=22, density_attr='lash_lo'))


def add_kemis(C):
    """A white habesha kemis top: the body surface offset outward, cut at the neckline and short sleeves."""
    body = C['body']
    me = body.data
    vg = body.vertex_groups
    co = rest_coords(C)
    body_idx = vg['body'].index
    in_body = [any(g.group == body_idx and g.weight > 0.5 for g in v.groups) for v in me.vertices]
    neck = bone_head(C, 'neck01')
    sh_l, el_l = bone_head(C, 'upperarm01.L'), bone_head(C, 'lowerarm01.L')
    hip_z = bone_head(C, 'pelvis.L').z
    g = vg.new(name='kemis')
    tib = vg.new(name='tibeb_w')
    neck_z = neck.z - 0.012
    for v, c, b in zip(me.vertices, co, in_body):
        if not b:
            continue
        ax = abs(c.x)
        # arm segment test (mirror to left)
        p = Vector((ax, c.y, c.z))
        seg = el_l - sh_l
        t = (p - sh_l).dot(seg) / seg.length_squared
        on_arm = ax > sh_l.x - 0.01 and t > -0.2
        if on_arm:
            ok = t < 0.42
        else:
            # scooped round neckline, a little lower at the front
            nl = neck_z - (0.022 if c.y < neck.y else 0.004) * max(0.0, 1.0 - (ax / 0.055) ** 2)
            ok = hip_z - 0.08 < c.z < nl
            dist_neck = max(0.0, nl - c.z)
        if ok:
            g.add([v.index], 1.0, 'REPLACE')
            if not on_arm:
                tib.add([v.index], min(1.0, dist_neck / 0.05), 'REPLACE')
            else:
                tib.add([v.index], 1.0, 'REPLACE')
    # torso area that the loose cloth irons flat (chest, belly), fading out toward neckline, armpits and hem
    iron = vg.new(name='iron')
    for v, c, b in zip(me.vertices, co, in_body):
        if not b or abs(c.x) > sh_l.x - 0.012:
            continue
        top = neck_z - 0.045
        if hip_z - 0.06 < c.z < top:
            wz = min(1.0, (top - c.z) / 0.04, (c.z - (hip_z - 0.06)) / 0.04)
            wx = min(1.0, (sh_l.x - 0.012 - abs(c.x)) / 0.03)
            iron.add([v.index], max(0.0, wz * wx), 'REPLACE')
    # iron the body itself (it is hidden under the cloth there), so the copy the cloth is made from is smooth too
    sm = body.modifiers.new('Iron', 'SMOOTH')
    sm.factor = 1.0
    sm.iterations = 40
    sm.vertex_group = 'iron'
    names = [m.name for m in body.modifiers]
    body.modifiers.move(len(names) - 1, names.index([m.name for m in body.modifiers if m.type == 'ARMATURE'][0]) + 1)
    k = body.copy()
    k.name = 'Kemis'
    bpy.context.scene.collection.objects.link(k)
    k.parent = body.parent
    for mod in k.modifiers:
        if mod.type == 'MASK':
            mod.vertex_group = 'kemis'
        if mod.type in ('SUBSURF', 'NODES'):
            k.modifiers.remove(mod)
    # the cloth hangs loose from the shoulders: iron out every body contour under it
    km = kemis_material('Kemis', 'tibeb_w')
    for s in k.material_slots:
        s.link = 'OBJECT'
        s.material = km
    disp = k.modifiers.new('Offset', 'DISPLACE')
    disp.strength = 0.0045
    disp.mid_level = 0.0
    sol = k.modifiers.new('Thick', 'SOLIDIFY')
    sol.thickness = 0.0025
    sol.offset = 1.0
    sub = k.modifiers.new('Subdiv', 'SUBSURF')
    sub.levels, sub.render_levels = 1, 2
    # soft folds that hang from the shoulders
    tex = bpy.data.textures.new('Folds', 'CLOUDS')
    tex.noise_scale = 0.06
    folds = k.modifiers.new('Folds', 'DISPLACE')
    folds.texture = tex
    folds.texture_coords = 'OBJECT'
    folds.strength = 0.0035
    folds.mid_level = 0.5
    k.modifiers.move(len(k.modifiers) - 1, len(k.modifiers) - 3)
    C['kemis'] = k


# ----------------------------------------------------------------------------- set, light, camera
def build_set(shot):
    sc = bpy.context.scene
    w = bpy.data.worlds.new('Sky')
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    sky = nt.nodes.new('ShaderNodeTexSky')
    for attr, v in (('sky_type', 'NISHITA'), ('sun_elevation', math.radians(32)), ('sun_rotation', math.radians(200)),
                    ('air_density', 1.0), ('dust_density', 2.0)):
        try:
            setattr(sky, attr, v)
        except Exception:
            pass
    bg = nt.nodes['Background']
    nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = shot.get('sky', 0.07)
    # ground
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 10, 0))
    gnd = bpy.context.object
    gm, gnt, gp = new_mat('Ground')
    n = gnt.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = 3.0
    r = gnt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (*lin((0.18, 0.32, 0.08)), 1)
    r.color_ramp.elements[1].color = (*lin((0.40, 0.52, 0.16)), 1)
    gnt.links.new(n.outputs['Fac'], r.inputs['Fac'])
    gnt.links.new(r.outputs['Color'], gp.inputs['Base Color'])
    gp.inputs['Roughness'].default_value = 0.9
    gnd.data.materials.append(gm)
    # a line of trees and bushes far behind her: blobs that the shallow focus turns into foliage bokeh
    rnd = random.Random(5)
    fm, fnt, fp = new_mat('Foliage')
    fn = fnt.nodes.new('ShaderNodeTexNoise')
    fn.inputs['Scale'].default_value = 9.0
    fn.inputs['Detail'].default_value = 6.0
    fr = fnt.nodes.new('ShaderNodeValToRGB')
    fr.color_ramp.elements[0].color = (*lin((0.05, 0.14, 0.03)), 1)
    fr.color_ramp.elements[1].color = (*lin((0.36, 0.55, 0.12)), 1)
    fnt.links.new(fn.outputs['Fac'], fr.inputs['Fac'])
    fnt.links.new(fr.outputs['Color'], fp.inputs['Base Color'])
    fp.inputs['Roughness'].default_value = 0.8
    fp.inputs['Subsurface Weight'].default_value = 0.0
    for i in range(26):
        x = rnd.uniform(-9, 9)
        y = rnd.uniform(7, 14)
        s = rnd.uniform(0.9, 2.4)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=s, location=(x, y, s * rnd.uniform(0.5, 1.1)))
        o = bpy.context.object
        o.scale = (1, 0.8, rnd.uniform(0.8, 1.3))
        o.data.materials.append(fm)
        dm = o.modifiers.new('d', 'DISPLACE')
        t = bpy.data.textures.new(f'leaf{i}', 'CLOUDS')
        t.noise_scale = 0.5
        dm.texture = t
        dm.strength = 0.6
    # flowers in the grass (dots of colour in the bokeh)
    for i, col in enumerate([(0.9, 0.75, 0.1), (0.95, 0.95, 0.9), (0.85, 0.3, 0.4)] * 10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(rnd.uniform(-4, 4), rnd.uniform(2.5, 7), 0.03))
        bpy.context.object.data.materials.append(plain(f'fl{i}', lin(col), 0.6))

    def area(name, loc, size, energy, col, tgt):
        l = bpy.data.lights.new(name, 'AREA')
        l.size = size
        l.energy = energy
        l.color = col
        o = bpy.data.objects.new(name, l)
        sc.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        return o

    sun = bpy.data.lights.new('Sun', 'SUN')
    sun.energy = shot.get('sun', 2.2)
    sun.angle = math.radians(4.0)
    sun.color = (1.0, 0.90, 0.78)
    so = bpy.data.objects.new('Sun', sun)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(58), 0, math.radians(-145))   # from behind-left: warm rim on hair and cheek
    head = (0, -0.02, 1.13)
    area('Key', (-0.75, -1.25, 1.55), 0.7, shot.get('key', 45), (1.0, 0.94, 0.86), head)     # key (its small reflection is the eye catchlight)
    # fill and bounce light the skin but stay out of reflections, so the eyes keep clear dark irises
    area('Fill', (1.1, -1.0, 1.15), 2.0, shot.get('fill', 22), (0.88, 0.93, 1.0), head).visible_glossy = False
    area('Bounce', (0.0, -0.9, 0.55), 1.6, 12, (0.95, 1.0, 0.85), head).visible_glossy = False


def build_camera(shot):
    sc = bpy.context.scene
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam'))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.lens = shot.get('lens', 70)
    cam.data.sensor_width = 36
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = shot.get('fstop', 2.2)
    cam.data.dof.aperture_blades = 7
    return cam


# ----------------------------------------------------------------------------- performance
VISEMES = {  # Rhubarb mouth shapes -> expression units
    'X': {},
    'A': {'mouth-compression': 0.45},
    'B': {'mouth-open': 0.07, 'mouth-retraction': 0.30, 'mouth-elevation': 0.25},
    'C': {'mouth-open': 0.20, 'mouth-retraction': 0.35, 'mouth-elevation': 0.28},
    'D': {'mouth-open': 0.38, 'mouth-retraction': 0.18, 'mouth-elevation': 0.30},
    'E': {'mouth-open': 0.22, 'mouth-pursing': 0.25, 'mouth-protusion': 0.12},
    'F': {'mouth-protusion': 0.45, 'mouth-pursing': 0.30, 'mouth-open': 0.05},
    'G': {'mouth-compression': 0.20, 'mouth-elevation': 0.15, 'mouth-depression': 0.25},
    'H': {'mouth-open': 0.22, 'mouth-retraction': 0.22, 'mouth-elevation': 0.22},
}
MOUTH_KEYS = sorted({k for v in VISEMES.values() for k in v})


def audio_features(path):
    import numpy as np
    import soundfile as sf
    x, sr = sf.read(path)
    if x.ndim > 1:
        x = x.mean(1)
    hop = sr // 100
    rms, cen = [], []
    win = np.hanning(hop * 4)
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


def smooth(vals, a_up=0.55, a_down=0.35):
    out, y = [], (float(vals[0]) if len(vals) else 0.0)
    for v in vals:
        a = a_up if v > y else a_down
        y += (v - y) * a
        out.append(y)
    return out


def performance(shot):
    """Per-frame face key values, bone rotations and eye targets for the whole shot."""
    import numpy as np
    n = shot['frames']
    voice = os.path.join(KIDS, 'samples', 'voices', shot.get('voice', 'edge_mekdes_child'), 'audio')
    keys = {k: np.zeros(n) for k in MOUTH_KEYS}
    openv = np.zeros(n)
    talking = np.zeros(n)
    lead = 0.045  # the mouth shape leads the sound a little
    for ln in shot['lines']:
        cues = json.load(open(os.path.join(HERE, 'cues', ln['line'] + '.json')))['mouthCues']
        rms, cen = audio_features(os.path.join(voice, ln['line'] + '.wav'))
        for f in range(n):
            t = f / FPS - ln['at'] + lead
            if t < 0 or t > cues[-1]['end'] + 0.1:
                continue
            i = min(len(rms) - 1, max(0, int(t * 100)))
            lo = -38.0
            o = max(0.0, min(1.0, (rms[i] - lo) / (-12.0 - lo)))
            vis = 'X'
            for c in cues:
                if c['start'] <= t < c['end']:
                    vis = c['value']
            shape = VISEMES[vis]
            for k in MOUTH_KEYS:
                keys[k][f] += shape.get(k, 0.0) * (0.55 + 0.45 * o)
            openv[f] += o
            # brightness: high centroid spreads the lips (ee/eh), low rounds them (oo/o)
            if o > 0.15:
                c = cen[i]
                keys['mouth-retraction'][f] += 0.18 * max(0.0, min(1.0, (c - 1700) / 900)) * o
                keys['mouth-pursing'][f] += 0.16 * max(0.0, min(1.0, (1300 - c) / 500)) * o
            talking[f] = 1.0
    keys['mouth-open'] += 0.30 * np.array(smooth(openv, 0.7, 0.45))
    # syllable beats: loudness peaks above its slow average open the jaw a little more, so long
    # Rhubarb shapes still move with each syllable
    slow = np.array(smooth(list(openv), 0.18, 0.18))
    keys['mouth-open'] += 0.40 * np.clip(openv - slow, 0.0, 1.0)
    for k in MOUTH_KEYS:
        keys[k] = np.array(smooth(list(keys[k]), 0.65, 0.42))

    rnd = random.Random(shot.get('seed', 7))
    beats = shot.get('beats', {})
    smile = np.full(n, beats.get('smile_base', 0.22))
    for a, b, v in beats.get('smile', []):
        for f in range(n):
            # ease in over 8 frames, hold, ease out over 8
            e_in = 1.0 if a <= 0 else min(1.0, max(0.0, (f - a) / 8.0))
            e_out = 1.0 if b >= n else min(1.0, max(0.0, (b - f) / 8.0))
            e = e_in * e_out
            e = e * e * (3 - 2 * e)
            smile[f] = max(smile[f], smile[f] * (1 - e) + v * e)
    # smiling while talking is softer so the mouth can still shape the words
    smile_talk = smile * (1.0 - 0.25 * talking)
    face = {
        'mouth-corner-puller': np.clip(1.45 * np.array(smooth(list(smile_talk), 0.3, 0.2)), 0, 1),
        'eye-left-slit': 0.45 * np.array(smooth(list(smile), 0.3, 0.2)),
        'eye-right-slit': 0.45 * np.array(smooth(list(smile), 0.3, 0.2)),
    }
    brow = np.zeros(n)
    for a, b, v in beats.get('brows', []):
        for f in range(n):
            e = min(1.0, max(0.0, (f - a) / 5.0)) * min(1.0, max(0.0, (b - f) / 9.0))
            brow[f] = max(brow[f], v * e * e * (3 - 2 * e))
    for s in ('left', 'right'):
        face[f'eyebrows-{s}-up'] = brow * 0.6
        face[f'eyebrows-{s}-inner-up'] = brow * 0.5
    blink = np.zeros(n)
    for b in beats.get('blinks', []):
        for f, v in zip(range(b, b + 6), (0.45, 1.0, 1.0, 0.7, 0.35, 0.1)):
            if 0 <= f < n:
                blink[f] = max(blink[f], v)
    face['eye-left-closure'] = np.maximum(blink, 0.08)
    face['eye-right-closure'] = np.maximum(blink, 0.08)
    for k, v in face.items():
        keys[k] = keys.get(k, np.zeros(n)) + v

    # head: slow drift + a nod on each loud onset + keyed tilts from the shot
    env = np.array(smooth(list(openv), 0.4, 0.08))
    head = np.zeros((n, 3))
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    for f in range(n):
        t = f / FPS
        head[f] = (math.radians(1.6) * math.sin(t * 1.1 + ph[0]) + math.radians(1.0) * math.sin(t * 2.3 + ph[1]),
                   math.radians(1.4) * math.sin(t * 0.8 + ph[2]),
                   math.radians(1.8) * math.sin(t * 0.6 + ph[3]))
    head[:, 0] += np.radians(4.0) * (env - np.roll(env, 6)).clip(0, None) * 3.0      # small nods on stresses
    for key in beats.get('tilt', []):
        pass
    tl = beats.get('tilt', [])
    if tl:
        for f in range(n):
            for (f0, *a0), (f1, *a1) in zip(tl, tl[1:]):
                if f0 <= f <= f1:
                    u = (f - f0) / max(1, f1 - f0)
                    u = u * u * (3 - 2 * u)
                    head[f] += np.radians([a0[0] + (a1[0] - a0[0]) * u, a0[1] + (a1[1] - a0[1]) * u, a0[2] + (a1[2] - a0[2]) * u])
    # eyes: on camera with small darts
    gaze = np.zeros((n, 2))
    for f0, (gx, gy) in beats.get('gaze', []):
        gaze[f0:] = (gx, gy)
    gaze += np.array([[0.4 * math.sin(f * 0.9), 0.3 * math.sin(f * 1.3)] for f in range(n)]) * 0.6
    breath = np.array([math.sin(f / FPS * 2 * math.pi / 3.4) for f in range(n)])
    return keys, head, gaze, breath


def animate(C, shot, cam):
    import numpy as np
    keys, head, gaze, breath = performance(shot)
    n = shot['frames']
    kb = C['body'].data.shape_keys.key_blocks
    pb = C['rig'].pose.bones
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 0, n - 1
    rest = {b: tuple(pb[b].rotation_euler) for b in ('neck02', 'head', 'spine03', 'eye.L', 'eye.R')}
    camA, camB = Vector(shot['cam']), Vector(shot.get('cam_end', shot['cam']))
    tgt = Vector(shot['target'])
    if os.environ.get('CAMOVR'):   # test override: x,y,z,tx,ty,tz,lens
        v = [float(x) for x in os.environ['CAMOVR'].split(',')]
        camA = camB = Vector(v[:3])
        tgt = Vector(v[3:6])
        cam.data.lens = v[6]
    for f in range(n):
        for k, arr in keys.items():
            if k in kb:
                kb[k].value = float(min(1.0, max(0.0, arr[f])))
                kb[k].keyframe_insert('value', frame=f)
        hx, hy, hz = head[f]
        pb['neck02'].rotation_euler = (rest['neck02'][0] + hx * 0.4, rest['neck02'][1] + hy * 0.4, rest['neck02'][2] + hz * 0.4)
        pb['head'].rotation_euler = (rest['head'][0] + hx * 0.6, rest['head'][1] + hy * 0.6, rest['head'][2] + hz * 0.6)
        pb['spine03'].rotation_euler = (rest['spine03'][0] + math.radians(0.8) * breath[f], 0, 0)
        gx, gy = np.radians(gaze[f])
        for s in ('eye.L', 'eye.R'):
            pb[s].rotation_euler = (rest[s][0] + gy, rest[s][1], rest[s][2] - gx)
        for b in ('neck02', 'head', 'spine03', 'eye.L', 'eye.R'):
            pb[b].keyframe_insert('rotation_euler', frame=f)
        u = f / max(1, n - 1)
        u = u * u * (3 - 2 * u)
        cam.location = camA.lerp(camB, u)
        cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
        cam.data.dof.focus_distance = (C['eye_l'] + C['eye_r']).length * 0 + (cam.location - (C['eye_l'] + C['eye_r']) / 2).length
        cam.keyframe_insert('location', frame=f)
        cam.keyframe_insert('rotation_euler', frame=f)
        cam.data.dof.keyframe_insert('focus_distance', frame=f)


# ----------------------------------------------------------------------------- render
def setup_render(res, samples):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 8
    sc.cycles.transparent_max_bounces = 16
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Base Contrast'
    sc.view_settings.exposure = 0.0
    sc.render.use_motion_blur = True
    sc.render.motion_blur_shutter = 0.4
    sc.render.film_transparent = False
    sc.render.image_settings.file_format = 'PNG'


def build(shot):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    C = build_character()
    build_set(shot)
    cam = build_camera(shot)
    animate(C, shot, cam)
    return C


def main():
    a = sys.argv[1:]
    mode = a[0]
    shot = json.load(open(a[1]))
    opts = {a[i]: a[i + 1] for i in range(len(a)) if a[i].startswith('--')}
    res = tuple(int(x) for x in opts.get('--res', '1920x1080').split('x'))
    samples = int(opts.get('--samples', '64'))
    build(shot)
    setup_render(res, samples)
    sc = bpy.context.scene
    if mode == 'still':
        sc.frame_set(int(opts.get('--frame', '30')))
        sc.render.filepath = a[2]
        bpy.ops.render.render(write_still=True)
    elif mode == 'frames':
        out = a[3]
        os.makedirs(out, exist_ok=True)
        for f in [int(x) for x in a[2].split(',') if x]:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(out, f'f{f:05d}.png')
            bpy.ops.render.render(write_still=True)
            print('frame', f, flush=True)
    elif mode == 'blend':
        bpy.ops.wm.save_as_mainfile(filepath=a[2])


if __name__ == '__main__':
    main()
