"""Chombe Kids, made with code: a path-traced 3D Chombe (Blender bpy + Cycles), the "Still Water" way.

Everything is procedural: the character (fur, eyes, lids, mouth, horns), the meadow set, the lights,
the camera, the animation and the lip sync (driven by the Mekdes voice track). No AI video models.

  python kids/pixar3d/chombe3d.py still <shot.json> <frame> <out.png> [--res 1280x720] [--samples 64]
  python kids/pixar3d/chombe3d.py render <shot.json> <first> <last> <outdir> [--res ...] [--samples ...]

Then kids/pixar3d/lens.py applies the camera/lens pass and kids/pixar3d/cut.py muxes the audio.
"""
import json, math, os, random, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FPS = 24

import bpy
import bmesh
from mathutils import Vector, Euler, Matrix


# ---------------------------------------------------------------- helpers
def lin(c):
    """sRGB 0-1 tuple -> linear (Blender colour inputs are linear)."""
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def principled(name, color, rough=0.5, sss=0.0, sss_radius=(0.3, 0.15, 0.08), sheen=0.0, sheen_tint=None,
               coat=0.0, coat_rough=0.05, spec=0.5):
    m, nt, out = new_mat(name)
    p = nt.nodes.new('ShaderNodeBsdfPrincipled')
    p.inputs['Base Color'].default_value = (*lin(color), 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Specular IOR Level'].default_value = spec
    if sss:
        p.inputs['Subsurface Weight'].default_value = sss
        p.inputs['Subsurface Radius'].default_value = sss_radius
        p.inputs['Subsurface Scale'].default_value = 0.05
    if sheen:
        p.inputs['Sheen Weight'].default_value = sheen
        p.inputs['Sheen Roughness'].default_value = 0.4
        if sheen_tint:
            p.inputs['Sheen Tint'].default_value = (*lin(sheen_tint), 1)
    if coat:
        p.inputs['Coat Weight'].default_value = coat
        p.inputs['Coat Roughness'].default_value = coat_rough
    nt.links.new(p.outputs[0], out.inputs['Surface'])
    return m, nt, p


def add_obj(name, mesh, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    ob = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(ob)
    ob.location, ob.rotation_euler, ob.scale = loc, rot, scale
    if parent:
        ob.parent = parent
    return ob


def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    ob = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(ob)
    ob.location, ob.rotation_euler = loc, rot
    if parent:
        ob.parent = parent
    return ob


def uv_sphere(name, seg=64, rings=32, r=1.0, keep=None):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    if keep is not None:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not keep(v.co)], context='VERTS')
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def dir_vec(az, el):
    """Direction on the body: az right(+)/left, el up(+); front is -Y."""
    return Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))


def look_rot(fwd):
    """Euler that turns local -Y to point along fwd, keeping +Z up."""
    fwd = fwd.normalized()
    q = fwd.to_track_quat('-Y', 'Z')
    return q.to_euler()


def smoothstep(e0, e1, x):
    t = min(1, max(0, (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- character
EYE_AZ, EYE_EL, EYE_R = 0.34, 0.20, 0.30
MOUTH_EL = -0.24
FUR_LEN = 0.24


def fur_settings(name, count, length, children, mat_slot, clump=0.18, rough=0.035, radius=0.006):
    s = bpy.data.particles.new(name)
    s.type = 'HAIR'
    s.count = count
    s.hair_length = length
    s.hair_step = 5
    s.render_step = 4
    s.display_step = 2
    s.use_advanced_hair = True
    s.emit_from = 'FACE'
    s.use_even_distribution = True
    s.distribution = 'JIT'
    s.normal_factor = length      # with advanced hair the length comes from the emit velocity
    s.factor_random = 0.12 * length
    s.hair_length = length        # set last: changing normal_factor rescales it
    s.child_type = 'INTERPOLATED'
    s.child_percent = 4
    s.rendered_child_count = children
    s.child_length = 1.0
    s.child_length_threshold = 0.25
    s.clump_factor = clump
    s.clump_shape = 0.2
    s.roughness_1 = rough
    s.roughness_1_size = 1.2
    s.roughness_endpoint = rough * 0.9
    s.roughness_end_shape = 1.0
    s.roughness_2 = rough * 0.6
    s.roughness_2_size = 3.0
    s.roughness_2_threshold = 0.6
    s.root_radius = 1.0
    s.tip_radius = 0.0
    s.radius_scale = radius
    s.shape = -0.2
    s.use_close_tip = True
    s.material = mat_slot
    return s


def fur_material(name, tip, root, rough=0.32):
    m, nt, out = new_mat(name)
    h = nt.nodes.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization = 'COLOR'
    h.model = 'CHIANG'
    info = nt.nodes.new('ShaderNodeHairInfo')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*lin(root), 1)
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = (*lin(tip), 1)
    nt.links.new(info.outputs['Intercept'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], h.inputs['Color'])
    for k, v in (('Roughness', rough), ('Radial Roughness', 0.55), ('Coat', 0.25), ('Random Color', 0.12), ('Random Roughness', 0.2)):
        for inp in h.inputs:
            if inp.name == k:
                inp.default_value = v
    nt.links.new(h.outputs[0], out.inputs['Surface'])
    return m


def eye_material(name, iris_in, iris_out):
    m, nt, out = new_mat(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'], sep.inputs[0])

    def math(op, a, b=None, v=None):
        n = nt.nodes.new('ShaderNodeMath')
        n.operation = op
        for i, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = x
            else:
                nt.links.new(x, n.inputs[i])
        return n.outputs[0]

    x, y, z = sep.outputs['X'], sep.outputs['Y'], sep.outputs['Z']
    r = math('SQRT', math('ADD', math('MULTIPLY', x, x), math('MULTIPLY', z, z)))
    front = math('LESS_THAN', y, 0.0)
    ang = math('ARCTAN2', z, x)
    # iris / pupil masks (soft edges)
    iris = math('MULTIPLY', math('SUBTRACT', 1.0, math('SMOOTH_MIN', 1.0, math('MULTIPLY', math('MAXIMUM', math('SUBTRACT', r, 0.50), 0.0), 40.0), 0.1)), front)
    pupil = math('MULTIPLY', math('SUBTRACT', 1.0, math('SMOOTH_MIN', 1.0, math('MULTIPLY', math('MAXIMUM', math('SUBTRACT', r, 0.20), 0.0), 60.0), 0.1)), front)
    # iris colour: radial ramp + striations
    rn = math('DIVIDE', r, 0.52)
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.elements[0].position, cr.elements[0].color = 0.35, (*lin(iris_in), 1)
    cr.elements[1].position, cr.elements[1].color = 0.80, (*lin(iris_out), 1)
    e = cr.elements.new(0.97)
    e.color = (*lin(tuple(c * 0.35 for c in iris_out)), 1)
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.noise_dimensions = '2D'
    noise.inputs['Scale'].default_value = 1.0
    noise.inputs['Detail'].default_value = 4
    comb = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(math('MULTIPLY', ang, 9.0), comb.inputs['X'])
    nt.links.new(math('MULTIPLY', rn, 2.5), comb.inputs['Y'])
    nt.links.new(comb.outputs[0], noise.inputs['Vector'])
    strf = math('ADD', math('MULTIPLY', rn, 1.0), math('MULTIPLY', math('SUBTRACT', noise.outputs['Fac'], 0.5), 0.35))
    nt.links.new(strf, ramp.inputs['Fac'])
    sclera = nt.nodes.new('ShaderNodeRGB')
    sclera.outputs[0].default_value = (*lin((0.95, 0.94, 0.92)), 1)
    mix1 = nt.nodes.new('ShaderNodeMix')
    mix1.data_type = 'RGBA'
    nt.links.new(iris, mix1.inputs['Factor'])
    nt.links.new(sclera.outputs[0], mix1.inputs['A'])
    nt.links.new(ramp.outputs['Color'], mix1.inputs['B'])
    mix2 = nt.nodes.new('ShaderNodeMix')
    mix2.data_type = 'RGBA'
    nt.links.new(pupil, mix2.inputs['Factor'])
    nt.links.new(mix1.outputs['Result'], mix2.inputs['A'])
    mix2.inputs['B'].default_value = (0.004, 0.003, 0.003, 1)
    p = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(mix2.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.35
    p.inputs['Subsurface Weight'].default_value = 0.15
    p.inputs['Subsurface Radius'].default_value = (0.4, 0.2, 0.15)
    p.inputs['Subsurface Scale'].default_value = 0.02
    p.inputs['Coat Weight'].default_value = 1.0
    p.inputs['Coat Roughness'].default_value = 0.015
    p.inputs['Coat IOR'].default_value = 1.38
    nt.links.new(p.outputs[0], out.inputs['Surface'])
    return m


def mouth_material():
    """Mouth cavity: dark throat, pink tongue at the bottom, two front teeth under the top lip.
    Uses the undeformed (generated) coordinates, so the teeth band always hugs the top lip and the
    tongue the bottom, at any opening. 'OpenAmt' is keyed per frame so the teeth fade in as it opens."""
    m, nt, out = new_mat('Mouth')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    gx, gz = sep.outputs['X'], sep.outputs['Z']

    def mth(op, a, b=None, clamp=False):
        n = nt.nodes.new('ShaderNodeMath')
        n.operation = op
        n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = x
            else:
                nt.links.new(x, n.inputs[i])
        return n.outputs[0]

    def sstep(lo, hi, x):
        n = nt.nodes.new('ShaderNodeMapRange')
        n.interpolation_type = 'SMOOTHSTEP'
        n.inputs['From Min'].default_value = lo
        n.inputs['From Max'].default_value = hi
        nt.links.new(x, n.inputs['Value'])
        return n.outputs[0]

    openv = nt.nodes.new('ShaderNodeValue')
    openv.name = 'OpenAmt'
    openv.outputs[0].default_value = 0.0
    dx = mth('ABSOLUTE', mth('SUBTRACT', gx, 0.5))
    teeth = mth('MULTIPLY', sstep(0.74, 0.80, gz),
                mth('MULTIPLY', sstep(0.012, 0.022, dx), mth('SUBTRACT', 1.0, sstep(0.14, 0.16, dx))))
    teeth = mth('MULTIPLY', teeth, 0.0)
    tongue = mth('MULTIPLY', mth('SUBTRACT', 1.0, sstep(0.0, 0.5, gz)), 0.25)
    throat = nt.nodes.new('ShaderNodeRGB'); throat.outputs[0].default_value = (*lin((0.10, 0.01, 0.03)), 1)
    tng = nt.nodes.new('ShaderNodeRGB'); tng.outputs[0].default_value = (*lin((0.86, 0.36, 0.42)), 1)
    tth = nt.nodes.new('ShaderNodeRGB'); tth.outputs[0].default_value = (*lin((0.97, 0.95, 0.90)), 1)
    m1 = nt.nodes.new('ShaderNodeMix'); m1.data_type = 'RGBA'
    nt.links.new(tongue, m1.inputs['Factor']); nt.links.new(throat.outputs[0], m1.inputs['A']); nt.links.new(tng.outputs[0], m1.inputs['B'])
    m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'
    nt.links.new(teeth, m2.inputs['Factor']); nt.links.new(m1.outputs['Result'], m2.inputs['A']); nt.links.new(tth.outputs[0], m2.inputs['B'])
    p = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(m2.outputs['Result'], p.inputs['Base Color'])
    nt.links.new(mth('SUBTRACT', 0.5, mth('MULTIPLY', teeth, 0.25)), p.inputs['Roughness'])
    p.inputs['Subsurface Weight'].default_value = 0.2
    p.inputs['Subsurface Scale'].default_value = 0.02
    nt.links.new(p.outputs[0], out.inputs['Surface'])
    return m


def build_character(rig):
    """Chombe: a sky-blue pom-pom of fur, big glossy eyes, cream nub horns, stubby arms, tiny feet."""
    C = {}
    body_me = uv_sphere('Body', 128, 64, 1.0)
    body = add_obj('Body', body_me, rig)
    C['body'] = body
    skin = principled('Skin', (0.14, 0.46, 0.88), rough=0.8, sheen=0.5, sheen_tint=(0.55, 0.8, 1.0))[0]
    fur_m = fur_material('Fur', tip=(0.28, 0.67, 1.0), root=(0.06, 0.32, 0.88))
    body.data.materials.append(skin)
    body.data.materials.append(fur_m)

    # fur density / length maps: bare sockets for eyes and mouth, slightly shorter fur round the face
    eye_dirs = [dir_vec(-EYE_AZ, EYE_EL), dir_vec(EYE_AZ, EYE_EL)]
    mouth_dir = dir_vec(0, MOUTH_EL)
    horn_dirs = [dir_vec(-0.42, 0.95), dir_vec(0.42, 0.95)]
    vg_d = body.vertex_groups.new(name='density')
    vg_l = body.vertex_groups.new(name='len')
    for v in body.data.vertices:
        n = v.co.normalized()
        dens, ln = 1.0, 1.0
        for ed in eye_dirs:
            a = n.angle(ed)
            dens = min(dens, smoothstep(0.30, 0.37, a))
            ln = min(ln, 0.45 + 0.55 * smoothstep(0.30, 0.55, a))
        # mouth: an elliptical patch, wider than tall
        rel = n - mouth_dir * n.dot(mouth_dir)
        mx = rel.x / 0.30
        mz = (n.z - mouth_dir.z) / 0.15
        md = math.sqrt(mx * mx + mz * mz) if n.dot(mouth_dir) > 0 else 9
        dens = min(dens, smoothstep(0.95, 1.25, md))
        ln = min(ln, 0.5 + 0.5 * smoothstep(1.0, 1.9, md))
        for hd_ in horn_dirs:
            a = n.angle(hd_)
            dens = min(dens, smoothstep(0.10, 0.16, a))
            ln = min(ln, 0.4 + 0.6 * smoothstep(0.10, 0.30, a))
        vg_d.add([v.index], dens, 'REPLACE')
        vg_l.add([v.index], ln, 'REPLACE')

    mod = body.modifiers.new('FurSys', 'PARTICLE_SYSTEM')
    psys = body.particle_systems[0]
    psys.settings = fur_settings('FurBody', 16000, FUR_LEN, 80, 2, clump=0.08, rough=0.022, radius=0.0045)
    psys.vertex_group_density = 'density'
    psys.vertex_group_length = 'len'
    psys.seed = 3

    # eyes: pivots stay put (lids live there), eyeballs rotate for gaze
    eye_m = eye_material('Eye', iris_in=(0.95, 0.62, 0.18), iris_out=(0.42, 0.20, 0.06))
    lid_m = principled('Lid', (0.13, 0.44, 0.86), rough=0.75, sheen=0.5, sheen_tint=(0.6, 0.85, 1.0))[0]
    C['eyes'], C['lids_up'], C['lids_lo'], C['eye_piv'] = [], [], [], []
    for i, ed in enumerate(eye_dirs):
        piv = empty(f'EyePivot{i}', body, loc=ed * 0.93, rot=look_rot(Vector((ed.x * 0.55, -1, ed.z * 0.4))))
        eye = add_obj(f'Eye{i}', uv_sphere(f'Eye{i}', 64, 32, 1.0), piv, scale=(EYE_R,) * 3)
        eye.data.materials.append(eye_m)
        up = add_obj(f'LidUp{i}', uv_sphere(f'LidUp{i}', 64, 32, 1.0, keep=lambda c: c.z >= -0.02), piv, scale=(EYE_R * 1.07,) * 3)
        lo = add_obj(f'LidLo{i}', uv_sphere(f'LidLo{i}', 64, 32, 1.0, keep=lambda c: c.z <= 0.02), piv, scale=(EYE_R * 1.06,) * 3)
        for l in (up, lo):
            l.data.materials.append(lid_m)
            sol = l.modifiers.new('Solid', 'SOLIDIFY')
            sol.thickness = 0.05
        C['eyes'].append(eye); C['lids_up'].append(up); C['lids_lo'].append(lo); C['eye_piv'].append(piv)

    # mouth: shape-keyed crescent sitting in its fur-free patch
    mpiv = empty('MouthPivot', body, loc=mouth_dir * 0.985, rot=look_rot(mouth_dir))
    mme = uv_sphere('Mouth', 64, 32, 1.0)
    mouth = add_obj('Mouth', mme, mpiv, scale=(0.31, 0.06, 0.19))
    mouth.data.materials.append(mouth_material())
    base = [v.co.copy() for v in mme.vertices]

    def shape(open_, wide, smile, oo):
        pts = []
        for c in base:
            x = c.x * wide * (1 - 0.45 * oo)
            h = 0.10 + 0.9 * open_
            zz = c.z * h
            # crescent: corners up for smile, lower lip rounder when open
            zz += smile * 0.55 * (x * x) - smile * 0.18
            if c.z < 0:
                zz *= 1.0 + 0.6 * open_
            pts.append(Vector((x, c.y, zz)))
        return pts

    mouth.shape_key_add(name='Basis')
    for v, p in zip(mme.vertices, shape(0.0, 1.0, 1.0, 0.0)):
        v.co = p
    mouth.data.shape_keys.key_blocks['Basis'].data.foreach_set('co', [c for p in shape(0.0, 1.0, 1.0, 0.0) for c in p])
    for kname, args in (('open', (1.0, 1.0, 0.5, 0.0)), ('wide', (0.0, 1.25, 1.3, 0.0)), ('oo', (0.55, 1.0, 0.2, 1.0))):
        kb = mouth.shape_key_add(name=kname)
        kb.data.foreach_set('co', [c for p in shape(*args) for c in p])
    C['mouth'] = mouth
    C['mouth_piv'] = mpiv
    # real teeth and tongue, keyed to the lip-sync shape (see animate)
    tooth_m = principled('Tooth', (0.98, 0.96, 0.91), rough=0.28, sss=0.15, coat=0.5)[0]
    tongue_m = principled('Tongue', (0.88, 0.38, 0.45), rough=0.35, sss=0.5, sss_radius=(0.6, 0.2, 0.15), coat=0.3)[0]
    C['teeth'] = []
    for sx in (-0.036, 0.036):
        tme = uv_sphere('Tooth', 24, 12, 1.0)
        for v in tme.vertices:   # rounded-square incisor
            v.co.x = math.copysign(abs(v.co.x) ** 0.6, v.co.x)
            v.co.z = math.copysign(abs(v.co.z) ** 0.7, v.co.z)
        t = add_obj('Tooth', tme, mpiv, loc=(sx, -0.045, 0.0), scale=(0.030, 0.012, 0.032))
        t.data.materials.append(tooth_m)
        C['teeth'].append(t)
    tg = add_obj('Tongue', uv_sphere('Tongue', 32, 16, 1.0), mpiv, loc=(0, -0.04, -0.05), scale=(0.11, 0.025, 0.045))
    tg.data.materials.append(tongue_m)
    C['tongue'] = tg

    # horns: cream nubs, slightly curved outward
    horn_m = principled('Horn', (0.97, 0.88, 0.70), rough=0.42, sss=0.35, sss_radius=(0.5, 0.35, 0.2), coat=0.15)[0]
    for i, s in enumerate((-1, 1)):
        hme = uv_sphere(f'Horn{i}', 32, 16, 1.0)
        for v in hme.vertices:
            t = (v.co.z + 1) / 2
            k = 1.0 - 0.72 * t ** 1.4
            v.co.x *= k; v.co.y *= k
            v.co.x += s * 0.25 * t * t
        hd = dir_vec(s * 0.42, 0.95)
        h = add_obj(f'Horn{i}', hme, body, loc=hd * 1.10, rot=(0, s * -0.42, 0), scale=(0.14, 0.14, 0.30))
        h.data.materials.append(horn_m)

    # arms: furry stubs on shoulder pivots
    C['arms'] = []
    paw_m = principled('Paw', (0.10, 0.40, 0.84), rough=0.7, sheen=0.6, sheen_tint=(0.6, 0.85, 1.0))[0]
    arm_fur = fur_settings('FurArm', 2500, 0.10, 30, 2, clump=0.15, rough=0.03, radius=0.005)
    for i, s in enumerate((-1, 1)):
        sh = empty(f'Shoulder{i}', body, loc=(s * 0.90, -0.34, -0.02), rot=(0, -s * 0.75, 0))
        ame = uv_sphere(f'Arm{i}', 48, 24, 1.0)
        arm = add_obj(f'Arm{i}', ame, sh, loc=(0, 0, -0.40), scale=(0.17, 0.17, 0.42))
        arm.data.materials.append(skin)
        arm.data.materials.append(fur_m)
        arm.modifiers.new('FurSys', 'PARTICLE_SYSTEM')
        arm.particle_systems[0].settings = arm_fur
        # a soft paw with three finger nubs so the arm reads as an arm
        paw = add_obj(f'Paw{i}', uv_sphere(f'Paw{i}', 32, 16, 1.0), sh, loc=(0, -0.02, -0.80), scale=(0.13, 0.10, 0.12))
        paw.data.materials.append(paw_m)
        for j, a in enumerate((-0.55, 0.0, 0.55)):
            fn = add_obj(f'Finger{i}{j}', uv_sphere('Fn', 20, 10, 1.0), sh,
                         loc=(math.sin(a) * 0.09, -0.03, -0.90 - 0.02 * math.cos(a)), scale=(0.045, 0.045, 0.055))
            fn.data.materials.append(paw_m)
        C['arms'].append(sh)

    # feet: soft velvet ovals peeking out under the fur
    foot_m = principled('Foot', (0.13, 0.33, 0.70), rough=0.7, sheen=0.8, sheen_tint=(0.5, 0.75, 1.0))[0]
    pad_m = principled('Pad', (0.96, 0.78, 0.66), rough=0.6, sss=0.2)[0]
    C['feet'] = []
    for i, s in enumerate((-1, 1)):
        f = add_obj(f'Foot{i}', uv_sphere(f'Foot{i}', 48, 24, 1.0), rig, loc=(s * 0.42, -0.30, -1.02), scale=(0.27, 0.36, 0.15))
        f.data.materials.append(foot_m)
        C['feet'].append(f)
    return C


# ---------------------------------------------------------------- set
def build_meadow(rng):
    sc = bpy.context.scene
    # sky
    w = bpy.data.worlds.new('Sky')
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg = nt.nodes.new('ShaderNodeBackground')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.elements[0].position, cr.elements[0].color = 0.0, (*lin((1.0, 0.92, 0.80)), 1)
    cr.elements[1].position, cr.elements[1].color = 0.40, (*lin((0.30, 0.60, 0.98)), 1)
    e = cr.elements.new(0.10)
    e.color = (*lin((0.72, 0.84, 0.98)), 1)
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = 0.0
    mr.inputs['From Max'].default_value = 1.0
    nt.links.new(sep.outputs['Z'], mr.inputs['Value'])
    nt.links.new(mr.outputs[0], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 0.9
    nt.links.new(bg.outputs[0], out.inputs['Surface'])

    # ground: gently rolling, colour-varied
    gm, gnt, gout = new_mat('Ground')
    p = gnt.nodes.new('ShaderNodeBsdfPrincipled')
    noise = gnt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 0.6
    noise.inputs['Detail'].default_value = 6
    gr = gnt.nodes.new('ShaderNodeValToRGB')
    gr.color_ramp.elements[0].color = (*lin((0.20, 0.42, 0.10)), 1)
    gr.color_ramp.elements[1].color = (*lin((0.44, 0.62, 0.18)), 1)
    gnt.links.new(noise.outputs['Fac'], gr.inputs['Fac'])
    gnt.links.new(gr.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.9
    gnt.links.new(p.outputs[0], gout.inputs['Surface'])

    me = bpy.data.meshes.new('Ground')
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=160, y_segments=160, size=40)
    for v in bm.verts:
        x, y = v.co.x, v.co.y
        far = max(0.0, y - 3) / 37
        v.co.z = 0.6 * far * math.sin(x * 0.18 + 1.3) * math.cos(y * 0.11) + 1.2 * far * far * (0.6 + 0.4 * math.sin(x * 0.07))
        v.co.y += 25
    bm.to_mesh(me)
    bm.free()
    for poly in me.polygons:
        poly.use_smooth = True
    ground = add_obj('Ground', me)
    ground.data.materials.append(gm)

    # grass patch with real blades round the character
    gpm, gpnt, gpout = new_mat('Grass')
    hb = gpnt.nodes.new('ShaderNodeBsdfPrincipled')
    info = gpnt.nodes.new('ShaderNodeHairInfo')
    rr = gpnt.nodes.new('ShaderNodeValToRGB')
    rr.color_ramp.elements[0].color = (*lin((0.10, 0.28, 0.05)), 1)
    rr.color_ramp.elements[1].color = (*lin((0.55, 0.78, 0.22)), 1)
    gpnt.links.new(info.outputs['Intercept'], rr.inputs['Fac'])
    gpnt.links.new(rr.outputs['Color'], hb.inputs['Base Color'])
    hb.inputs['Roughness'].default_value = 0.55
    hb.inputs['Transmission Weight'].default_value = 0.0
    hb.inputs['Subsurface Weight'].default_value = 0.3
    hb.inputs['Subsurface Scale'].default_value = 0.01
    gpnt.links.new(hb.outputs[0], gpout.inputs['Surface'])
    pme = bpy.data.meshes.new('GrassPatch')
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=48, y_segments=48, size=1)
    for v in bm.verts:
        v.co.x *= 8; v.co.y = v.co.y * 7.5 + 1.0; v.co.z = 0.005
    bm.to_mesh(me := pme)
    bm.free()
    patch = add_obj('GrassPatch', pme)
    patch.data.materials.append(gm)
    patch.data.materials.append(gpm)
    patch.modifiers.new('Grass', 'PARTICLE_SYSTEM')
    gs = bpy.data.particles.new('GrassBlades')
    gs.type = 'HAIR'; gs.count = 16000; gs.hair_length = 0.13; gs.hair_step = 3; gs.render_step = 3
    gs.use_advanced_hair = True; gs.normal_factor = 0.13; gs.factor_random = 0.05; gs.hair_length = 0.13
    gs.child_type = 'INTERPOLATED'; gs.child_percent = 2; gs.rendered_child_count = 22
    gs.clump_factor = 0.3; gs.roughness_1 = 0.03; gs.roughness_endpoint = 0.06; gs.child_length_threshold = 0.4
    gs.root_radius = 1.0; gs.tip_radius = 0.0; gs.radius_scale = 0.012; gs.material = 2
    patch.particle_systems[0].settings = gs

    # flowers
    fl_cols = [(1.0, 0.95, 0.9), (1.0, 0.82, 0.25), (1.0, 0.55, 0.65), (0.75, 0.6, 1.0)]
    fl_mats = [principled(f'Flower{i}', c, rough=0.5, sss=0.4)[0] for i, c in enumerate(fl_cols)]
    centre = principled('FlowerCentre', (1.0, 0.75, 0.1), rough=0.6)[0]
    for k in range(110):
        x = rng.uniform(-7, 7); y = rng.uniform(-0.5, 9)
        if abs(x) < 1.4 and y < 2.0:
            continue
        fm = rng.choice(fl_mats)
        f = add_obj('Flower', uv_sphere('Fl', 16, 8, 1.0), None, loc=(x, y, 0.12 + rng.uniform(0, 0.06)), scale=(0.055, 0.055, 0.02))
        f.data.materials.append(fm)
        c = add_obj('FlC', uv_sphere('FlC', 12, 6, 1.0), f, loc=(0, 0, 0.6), scale=(0.35, 0.35, 0.9))
        c.data.materials.append(centre)

    # soft clouds far behind (DOF keeps them dreamy)
    cloud = principled('Cloud', (1.0, 0.99, 0.97), rough=1.0, sss=0.6, sss_radius=(1.0, 1.0, 1.0))[0]
    for (cx, cy, cz, cs) in [(-24, 80, 15, 3.0), (8, 95, 19, 3.6), (32, 85, 14, 3.2), (-50, 100, 21, 4.0)]:
        for j in range(9):
            o = add_obj('Cloud', uv_sphere('Cl', 32, 16, 1.0), None,
                        loc=(cx + rng.uniform(-1.6, 1.6) * cs, cy + rng.uniform(-1, 1) * cs, cz + rng.uniform(-0.2, 0.5) * cs),
                        scale=(cs * rng.uniform(0.6, 1.1),) * 2 + (cs * rng.uniform(0.55, 0.85),))
            o.data.materials.append(cloud)

    # lollipop trees and soft hills in the distance
    leaf = principled('Leaf', (0.25, 0.55, 0.16), rough=0.75, sss=0.25, sss_radius=(0.3, 0.6, 0.1))[0]
    bark = principled('Bark', (0.42, 0.27, 0.15), rough=0.8)[0]
    for (x, y, s) in [(-5.5, 9, 1.4), (6.5, 12, 1.8), (-10, 18, 2.4), (11, 22, 2.6), (2.5, 26, 2.2), (-3, 30, 3.0)]:
        trunk = bpy.data.meshes.new('Trunk')
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.12 * s, radius2=0.08 * s, depth=1.6 * s)
        bm.to_mesh(trunk); bm.free()
        tz = ground_z(x, y)
        t = add_obj('Trunk', trunk, None, loc=(x, y, tz + 0.8 * s))
        t.data.materials.append(bark)
        cme = uv_sphere('Canopy', 48, 24, 1.0)
        for v in cme.vertices:
            n = v.co.normalized()
            v.co *= 1 + 0.12 * math.sin(7 * n.x + 3) * math.sin(6 * n.y + 1) * math.sin(5 * n.z)
        c = add_obj('Canopy', cme, None, loc=(x, y, tz + 2.1 * s), scale=(1.1 * s, 1.1 * s, 1.0 * s))
        c.data.materials.append(leaf)
    return ground


def ground_z(x, y):
    yy = y - 25
    far = max(0.0, (yy + 25) - 3) / 37
    return 0.6 * far * math.sin(x * 0.18 + 1.3) * math.cos(yy * 0.11) + 1.2 * far * far * (0.6 + 0.4 * math.sin(x * 0.07))


# ---------------------------------------------------------------- lights, camera
def build_lights_camera(shot):
    sc = bpy.context.scene
    sun = bpy.data.lights.new('Sun', 'SUN')
    sun.energy = 5.5
    sun.angle = math.radians(3.5)
    sun.color = lin((1.0, 0.90, 0.76))
    s = add_obj('Sun', sun, None, rot=(math.radians(50), 0, math.radians(-28)))
    rim = bpy.data.lights.new('Rim', 'AREA')
    rim.energy = 900
    rim.size = 2.5
    rim.color = lin((1.0, 0.93, 0.85))
    r = add_obj('Rim', rim, None, loc=(2.6, 3.4, 3.2))
    r.rotation_euler = look_rot_light(Vector((2.6, 3.4, 3.2)), Vector((0, 0, 1.1)))
    kick = bpy.data.lights.new('Kick', 'AREA')
    kick.energy = 350
    kick.size = 2.0
    kick.color = lin((0.75, 0.85, 1.0))
    k = add_obj('Kick', kick, None, loc=(-3.2, 2.6, 2.4))
    k.rotation_euler = look_rot_light(Vector((-3.2, 2.6, 2.4)), Vector((0, 0, 1.1)))
    # small light by the lens: the catchlight in the eyes
    cl = bpy.data.lights.new('Catch', 'AREA')
    cl.energy = 70
    cl.size = 0.35
    cl.color = lin((1.0, 0.97, 0.92))
    cpos = Vector(shot.get('cam', [0.25, -5.3, 1.35])) + Vector((-0.6, 0.3, 0.5))
    c = add_obj('Catch', cl, None, loc=cpos)
    c.rotation_euler = look_rot_light(cpos, Vector((0, 0, 1.25)))

    cam = bpy.data.cameras.new('Cam')
    cam.lens = shot.get('lens', 50)
    cam.sensor_width = 36
    cam.dof.use_dof = True
    cam.dof.aperture_fstop = shot.get('fstop', 2.4)
    co = add_obj('Cam', cam, None, loc=shot.get('cam', [0.25, -5.3, 1.35]))
    sc.camera = co
    return co


def look_rot_light(pos, target):
    d = (target - pos).normalized()
    return d.to_track_quat('-Z', 'Y').to_euler()


# ---------------------------------------------------------------- animation
def voice_track(shot):
    """Per-frame mouth targets from the voice lines: (open, wide, oo)."""
    import soundfile as sf
    n = shot['frames']
    op = np.zeros(n); wd = np.zeros(n); oo = np.zeros(n); talk = np.zeros(n)
    for ln in shot.get('lines', []):
        wav, sr = sf.read(os.path.join(ROOT, 'samples', 'voices', shot.get('voice', 'edge_mekdes_child'), 'audio', ln['line'] + '.wav'))
        if wav.ndim > 1:
            wav = wav.mean(1)
        hop = sr // FPS
        f0 = int(round(ln['at'] * FPS))
        for i in range(len(wav) // hop):
            seg = wav[i * hop:(i + 1) * hop]
            rms = math.sqrt(float((seg ** 2).mean()) + 1e-12)
            db = 20 * math.log10(rms + 1e-9)
            o = min(1.0, max(0.0, (db + 42) / 26))
            spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
            fr = np.fft.rfftfreq(len(seg), 1 / sr)
            cen = float((spec * fr).sum() / (spec.sum() + 1e-9))
            k = f0 + i
            if 0 <= k < n:
                op[k] = max(op[k], o)
                wd[k] = smoothstep(1800, 3200, cen) * o
                oo[k] = (1 - smoothstep(900, 1600, cen)) * o
                talk[k] = 1
    # smooth (mouths lead the sound by ~1 frame, and never chatter)
    def sm(a, k=2):
        a = np.convolve(a, np.ones(k * 2 + 1) / (k * 2 + 1), 'same')
        return np.roll(a, -1)
    return sm(op, 1) * 0.95, sm(wd, 2), sm(oo, 2), talk


def key(ob, path, frame, val, idx=None):
    if idx is None:
        setattr(ob, path, val)
        ob.keyframe_insert(path, frame=frame)
    else:
        getattr(ob, path)[idx] = val
        ob.keyframe_insert(path, index=idx, frame=frame)


def animate(C, rig, cam, shot, rng):
    n = shot['frames']
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 0, n - 1
    body = C['body']
    beats = shot.get('beats', {})

    # body: breathing + hop with anticipation, squash and stretch
    hop = beats.get('hop')  # [start_frame]
    for f in range(0, n, 2):
        z = 1.08 + 0.012 * math.sin(f / FPS * 2 * math.pi * 0.6)
        sx = sz = 1.0
        if hop is not None:
            t = f - hop
            if 0 <= t < 6:          # anticipation squash
                k = math.sin(t / 6 * math.pi / 2)
                sz, sx = 1 - 0.10 * k, 1 + 0.06 * k
                z -= 0.08 * k
            elif 6 <= t < 20:       # airborne arc, stretch on the way up
                u = (t - 6) / 14
                z += 0.55 * 4 * u * (1 - u)
                st = 0.08 * (1 - u) if u < 0.5 else 0.03
                sz, sx = 1 + st, 1 - st * 0.6
            elif 20 <= t < 28:      # land squash and settle
                u = (t - 20) / 8
                k = math.sin(u * math.pi) * (1 - u * 0.4)
                sz, sx = 1 - 0.13 * k, 1 + 0.08 * k
                z -= 0.10 * k
        key(rig, 'location', f, z, 2)
        key(rig, 'scale', f, sx, 0); key(rig, 'scale', f, sx, 1); key(rig, 'scale', f, sz, 2)
    # head tilt / turn beats
    for (f, tilt, turn) in beats.get('tilt', [[0, 0, 0]]):
        key(rig, 'rotation_euler', f, math.radians(tilt), 1)
        key(rig, 'rotation_euler', f, math.radians(turn), 2)

    # arms: rest sway, and a wave on the character's right (screen left) arm
    wave = beats.get('wave')  # [start, end]
    for i, sh in enumerate(C['arms']):
        s = -1 if i == 0 else 1
        for f in range(0, n, 2):
            ry = -s * 0.75 - s * 0.06 * math.sin(f / FPS * 2 * math.pi * 0.6 + i)
            rx = 0.0
            if wave and i == 0 and wave[0] - 6 <= f <= wave[1] + 6:
                up = smoothstep(wave[0] - 6, wave[0] + 2, f) * (1 - smoothstep(wave[1], wave[1] + 6, f))
                ry = (1 - up) * ry + up * (2.35 + 0.42 * math.sin((f - wave[0]) / FPS * 2 * math.pi * 2.1))
                rx = up * -0.25
            key(sh, 'rotation_euler', f, ry, 1)
            key(sh, 'rotation_euler', f, rx, 0)

    # eyes: gaze at the lens with small saccades
    for f, (gx, gz) in beats.get('gaze', [[0, [0, 0]]]):
        for e in C['eyes']:
            key(e, 'rotation_euler', f, math.radians(gz), 0)
            key(e, 'rotation_euler', f, math.radians(gx), 2)
    # lids: open pose, blinks, smile squint
    blinks = beats.get('blinks', [])
    squint = beats.get('squint', [])
    for f in range(n):
        cl = 0.0
        for b in blinks:
            t = f - b
            if 0 <= t <= 6:
                cl = max(cl, [0.35, 0.9, 1.0, 0.85, 0.55, 0.25, 0.08][t])
        sq = 0.0
        for a, b in squint:
            sq = max(sq, smoothstep(a - 4, a + 4, f) * (1 - smoothstep(b - 4, b + 4, f)))
        up_open, up_closed = math.radians(-48), math.radians(96)
        ang_up = up_open + (up_closed - up_open) * cl + math.radians(10) * sq
        ang_lo = math.radians(58) - math.radians(22) * sq - math.radians(8) * cl
        for l in C['lids_up']:
            key(l, 'rotation_euler', f, ang_up, 0)
        for l in C['lids_lo']:
            key(l, 'rotation_euler', f, ang_lo, 0)

    # mouth: lip sync from the voice, smile at rest
    op, wd, oo, talk = voice_track(shot)
    kb = C['mouth'].data.shape_keys.key_blocks
    smile = beats.get('smile', [])
    for f in range(n):
        sm = 0.0
        for a, b in smile:
            sm = max(sm, smoothstep(a - 5, a + 5, f) * (1 - smoothstep(b - 5, b + 5, f)))
        kb['open'].value = float(op[f]); kb['open'].keyframe_insert('value', frame=f)
        # teeth hang from the top lip, tongue rests on the bottom lip (mouth local -> pivot space)
        w_ = min(1, wd[f] + 0.6 * sm)
        msz = C['mouth'].scale.z
        top = (-0.08 + 0.99 * op[f] - 0.054 * w_ + 0.639 * oo[f]) * msz
        bot = (-0.28 - 1.41 * op[f] - 0.054 * w_ - 0.547 * oo[f]) * msz
        vis = smoothstep(0.10, 0.32, op[f] + 0.5 * oo[f])
        for t in C['teeth']:
            t.location.z = top - 0.026
            t.scale = (0.030 * vis + 1e-4, 0.012, 0.032 * vis + 1e-4)
            t.keyframe_insert('location', index=2, frame=f); t.keyframe_insert('scale', frame=f)
        tg = C['tongue']
        tg.location.z = bot + 0.055
        tg.scale = ((0.11 * (1 + 0.25 * w_) * (1 - 0.4 * oo[f])) * vis + 1e-4, 0.025, 0.045 * vis + 1e-4)
        tg.keyframe_insert('location', index=2, frame=f); tg.keyframe_insert('scale', frame=f)
        kb['wide'].value = float(min(1, wd[f] + 0.6 * sm)); kb['wide'].keyframe_insert('value', frame=f)
        kb['oo'].value = float(oo[f]); kb['oo'].keyframe_insert('value', frame=f)

    # camera: slow push-in with a little handheld drift (the lens pass adds the rest)
    c0 = Vector(shot.get('cam', [0.25, -5.3, 1.35]))
    c1 = Vector(shot.get('cam_end', list(c0)))
    tgt = Vector(shot.get('target', [0, 0, 1.2]))
    for f in range(0, n, 1):
        u = smoothstep(0, n - 1, f)
        p = c0.lerp(c1, u)
        p += Vector((0.010 * math.sin(f * 0.11 + 0.3) + 0.006 * math.sin(f * 0.27),
                     0.0, 0.008 * math.sin(f * 0.13 + 1.1) + 0.004 * math.sin(f * 0.31)))
        cam.location = p
        cam.keyframe_insert('location', frame=f)
        d = (tgt + Vector((0, 0, rig.location.z - 1.08)) - p)
        cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        cam.keyframe_insert('rotation_euler', frame=f)
        cam.data.dof.focus_distance = (Vector((0, -0.95, 1.30)) - p).length
        cam.data.dof.keyframe_insert('focus_distance', frame=f)


# ---------------------------------------------------------------- scene + render
def build(shot, res, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    prefs = bpy.context.preferences.edit
    prefs.keyframe_new_interpolation_type = 'BEZIER'
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 8
    sc.cycles.diffuse_bounces = 3
    sc.cycles.glossy_bounces = 3
    sc.cycles.transmission_bounces = 4
    sc.cycles.transparent_max_bounces = 8
    sc.cycles.sample_clamp_indirect = 6.0
    sc.cycles.blur_glossy = 0.6
    sc.cycles_curves.shape = shot.get('curve_shape', 'THICK')
    sc.render.use_persistent_data = True
    sc.render.use_motion_blur = shot.get('motion_blur', True)
    sc.render.motion_blur_shutter = 0.5
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.view_settings.exposure = shot.get('exposure', 0.0)
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '16'
    sc.render.film_transparent = False
    rng = random.Random(shot.get('seed', 7))
    rig = empty('ChombeRig', loc=(0, 0, 1.08))
    C = build_character(rig)
    build_meadow(rng)
    cam = build_lights_camera(shot)
    animate(C, rig, cam, shot, rng)
    return sc


def parse_opts(argv):
    o = {'res': (1280, 720), 'samples': 64}
    i = 0
    rest = []
    while i < len(argv):
        if argv[i] == '--res':
            o['res'] = tuple(int(x) for x in argv[i + 1].split('x')); i += 2
        elif argv[i] == '--samples':
            o['samples'] = int(argv[i + 1]); i += 2
        else:
            rest.append(argv[i]); i += 1
    return o, rest


def main():
    o, a = parse_opts(sys.argv[1:])
    cmd = a[0]
    shot = json.load(open(a[1]))
    sc = build(shot, o['res'], o['samples'])
    if cmd == 'still':
        sc.frame_set(int(a[2]))
        sc.render.filepath = a[3]
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print(f'rendered {a[3]} in {time.time() - t:.1f}s', flush=True)
    elif cmd == 'render':
        first, last, outdir = int(a[2]), int(a[3]), a[4]
        os.makedirs(outdir, exist_ok=True)
        for f in range(first, min(last, shot['frames'] - 1) + 1):
            sc.frame_set(f)
            sc.render.filepath = os.path.join(outdir, f'f{f:05d}.png')
            t = time.time()
            bpy.ops.render.render(write_still=True)
            print(f'frame {f} {time.time() - t:.1f}s', flush=True)
    elif cmd == 'frames':
        outdir = a[3]
        os.makedirs(outdir, exist_ok=True)
        for f in [int(x) for x in a[2].split(',') if x != '']:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(outdir, f'f{f:05d}.png')
            t = time.time()
            bpy.ops.render.render(write_still=True)
            print(f'frame {f} {time.time() - t:.1f}s', flush=True)
    elif cmd == 'blend':
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[2]))


if __name__ == '__main__':
    main()
