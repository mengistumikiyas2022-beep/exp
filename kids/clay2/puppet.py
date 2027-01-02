"""Chombe Kids clay v3: seamless clay puppets on a real armature.

Each character is ONE fused clay body (torso, limbs, ears, snout) sculpted with metaballs and voxel-remeshed,
then skinned to a Blender armature with smooth distance weights, so limbs bend like plasticine over a wire
armature and nothing ever separates. Colour regions (hooves, snout, belly) are face material slots on the same
mesh, like two clays pressed together. Eyes, horns and mouths are rigid pieces pinned to the head bone.
"""
import math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'clay'))
import clay as cl                                                      # noqa: E402
from clay import bpy, bmesh, Vector, lin, link, to_mesh, remesh, metaball, sausage, ball, clay, assign  # noqa: E402
import film as fm                                                      # noqa: E402

BONE_COLS = {}


# ---------------------------------------------------------------- armature
def make_armature(name, bones):
    """bones: list of (name, head, tail, parent)."""
    ad = bpy.data.armatures.new(name)
    ao = link(bpy.data.objects.new(name, ad))
    ao.show_in_front = True
    bpy.context.view_layer.objects.active = ao
    bpy.ops.object.mode_set(mode='EDIT')
    eb = {}
    for bn, h, t, par in bones:
        b = ad.edit_bones.new(bn)
        b.head, b.tail = h, t
        if par:
            b.parent = eb[par]
            b.use_connect = False
        eb[bn] = b
    bpy.ops.object.mode_set(mode='OBJECT')
    return ao


def seg_dist(P, a, b):
    a, b = np.asarray(a), np.asarray(b)
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)


def skin(mesh, arm, bones, power=7.0, only=None, top=3, smooth=8):
    """Smooth distance weights from each vertex to each bone segment. only: {bone: mask_fn(P)->bool} limits a
    bone to part of the body (e.g. ears only on the outer head)."""
    P = np.array([mesh.matrix_world @ v.co for v in mesh.data.vertices])
    names = [b[0] for b in bones if b[0] not in ('root',)]
    D = []
    for bn, h, t, par in bones:
        if bn not in names:
            continue
        d = seg_dist(P, h, t) + 1e-4
        w = d ** -power
        if only and bn in only:
            w = w * only[bn](P)
        D.append(w)
    W = np.stack(D, 1)
    W = W / W.sum(1, keepdims=True)
    # diffuse the weights over the surface so neighbouring vertices never jump between bones (no tears)
    if smooth:
        E = np.array([e.vertices[:] for e in mesh.data.edges])
        deg = np.bincount(E.ravel(), minlength=len(P)).astype(float)[:, None]
        for _ in range(smooth):
            acc = W.copy()
            np.add.at(acc, E[:, 0], W[E[:, 1]])
            np.add.at(acc, E[:, 1], W[E[:, 0]])
            W = acc / (1.0 + deg)
    # keep the top few influences per vertex, normalised
    idx = np.argsort(-W, 1)[:, :top]
    for bn in names:
        mesh.vertex_groups.new(name=bn)
    Wt = np.take_along_axis(W, idx, 1)
    Wt = Wt / Wt.sum(1, keepdims=True)
    for vi in range(len(P)):
        for k in range(top):
            if Wt[vi, k] > 0.01:
                mesh.vertex_groups[names[idx[vi, k]]].add([vi], float(Wt[vi, k]), 'REPLACE')
    md = mesh.modifiers.new('Armature', 'ARMATURE')
    md.object = arm
    mesh.parent = arm


def pin(obj, arm, bone):
    """Rigidly pin an object to a bone, keeping where it is now."""
    bpy.context.view_layer.update()
    mw = obj.matrix_world.copy()
    obj.parent = arm
    obj.parent_type = 'BONE'
    obj.parent_bone = bone
    bpy.context.view_layer.update()
    obj.matrix_world = mw


def regions(mesh, slots, rules):
    """rules: list of (slot_index, fn(center)->bool), first match wins; default slot 0."""
    mesh.data.materials.clear()
    for m in slots:
        mesh.data.materials.append(m)
    for p in mesh.data.polygons:
        c = np.array(mesh.matrix_world @ p.center)
        for si, fn in rules:
            if fn(c):
                p.material_index = si
                break


def chain(a, b, r0, r1, n=8, size=None):
    out = []
    for u in np.linspace(0, 1, n):
        e = dict(co=tuple(np.asarray(a) * (1 - u) + np.asarray(b) * u), r=r0 * (1 - u) + r1 * u)
        if size:
            e['size'] = size
        out.append(e)
    return out


def near(c, p, r):
    return np.linalg.norm(c - np.asarray(p)) < r


# ---------------------------------------------------------------- Bubu, the boastful kid goat
def build_bubu(mouth_keys=None):
    car, cream, dark = (0.78, 0.40, 0.14), (0.96, 0.88, 0.72), (0.22, 0.12, 0.07)
    R = {}
    # rest pose: arms out in an A, legs slightly apart, so weights stay clean
    sh, el, ha = (0.022, -0.004, 0.098), (0.043, -0.006, 0.084), (0.059, -0.010, 0.069)
    hp, kn, an = (0.017, 0.000, 0.052), (0.019, -0.002, 0.032), (0.020, -0.003, 0.014)
    els = [
        dict(co=(0, 0.002, 0.082), r=0.036, size=(1.06, 0.92, 1.18)),     # chest
        dict(co=(0, -0.002, 0.060), r=0.036, size=(1.08, 0.98, 0.90)),     # belly / hips
        dict(co=(0, -0.004, 0.108), r=0.021),                              # neck
        dict(co=(0, -0.004, 0.140), r=0.036, size=(1.0, 0.96, 0.94)),      # head
        dict(co=(0, 0.004, 0.156), r=0.025, size=(1.05, 0.9, 0.8)),        # crown
        dict(co=(0, -0.034, 0.128), r=0.019, size=(0.92, 1.25, 0.86)),     # snout
        dict(co=(0, -0.046, 0.122), r=0.016, size=(1.18, 0.86, 0.92)),     # muzzle tip
        dict(co=(0, 0.036, 0.078), r=0.009), dict(co=(0, 0.043, 0.088), r=0.007),   # tail
    ]
    for s in (1, -1):
        m = lambda p: (p[0] * s, p[1], p[2])
        els += chain(m(sh), m(el), 0.0120, 0.0098, 7)
        els += chain(m(el), m(ha), 0.0095, 0.0090, 6)
        els.append(dict(co=m((0.063, -0.012, 0.064)), r=0.0115, size=(1.0, 1.0, 0.9)))       # hoof hand
        els += chain(m(hp), m(kn), 0.0125, 0.0112, 6)
        els += chain(m(kn), m(an), 0.0112, 0.0105, 6)
        els.append(dict(co=m((0.020, -0.008, 0.008)), r=0.0135, size=(1.0, 1.25, 0.66)))     # hoof
        els += chain(m((0.024, 0.004, 0.152)), m((0.057, 0.008, 0.143)), 0.0108, 0.0092, 9, size=(1.0, 0.55, 1.0))  # ear
    body = to_mesh(metaball('BubuMB', els, res=0.0014, threshold=0.32), 'Bubu')
    remesh(body, 0.0011, smooth_iter=5, lumps=0.0005, seed=7)
    m_car = clay('BubuCaramel', car, patch=(cream, (0.0, 0.085, 0.022, 0.026)))
    m_cream = clay('BubuCream', cream, marks=0.9)
    m_dark = clay('BubuHoof', dark, rough=0.5, marks=0.8)
    hooves = [(s * 0.063, -0.012, 0.064) for s in (1, -1)] + [(s * 0.020, -0.008, 0.008) for s in (1, -1)]
    regions(body, [m_car, m_cream, m_dark], [
        (2, lambda c: any(near(c, h, 0.0135) for h in hooves[:2]) or (c[2] < 0.0125)),
        (1, lambda c: (c[1] < -0.036 and c[2] < 0.144 and c[2] > 0.106 and abs(c[0]) < 0.026) or c[1] > 0.034 and c[2] > 0.07),
    ])
    bones = [('root', (0, 0, 0), (0, 0.03, 0), None),
             ('hips', (0, 0, 0.050), (0, 0, 0.074), 'root'),
             ('chest', (0, 0, 0.074), (0, -0.002, 0.100), 'hips'),
             ('neck', (0, -0.003, 0.100), (0, -0.004, 0.118), 'chest'),
             ('head', (0, -0.004, 0.118), (0, -0.004, 0.170), 'neck'),
             ('tail', (0, 0.032, 0.076), (0, 0.046, 0.092), 'hips')]
    for s, sd in ((1, 'L'), (-1, 'R')):
        m = lambda p: (p[0] * s, p[1], p[2])
        bones += [(f'arm.{sd}', m(sh), m(el), 'chest'), (f'fore.{sd}', m(el), m((0.065, -0.012, 0.060)), f'arm.{sd}'),
                  (f'thigh.{sd}', m(hp), m(kn), 'hips'), (f'shin.{sd}', m(kn), m((0.020, -0.006, 0.002)), f'thigh.{sd}'),
                  (f'ear.{sd}', m((0.024, 0.004, 0.152)), m((0.062, 0.008, 0.141)), 'head')]
    arm = make_armature('BubuRig', bones)
    only = {}
    for s, sd in ((1, 'L'), (-1, 'R')):
        only[f'ear.{sd}'] = (lambda s: lambda P: (P[:, 0] * s > 0.026).astype(float))(s)
        only[f'arm.{sd}'] = (lambda s: lambda P: (P[:, 0] * s > 0.012).astype(float))(s)
        only[f'fore.{sd}'] = (lambda s: lambda P: (P[:, 0] * s > 0.030).astype(float))(s)
        only[f'thigh.{sd}'] = (lambda s: lambda P: ((P[:, 0] * s > 0.0) & (P[:, 2] < 0.075)).astype(float))(s)
        only[f'shin.{sd}'] = (lambda s: lambda P: ((P[:, 0] * s > 0.004) & (P[:, 2] < 0.045)).astype(float))(s)
    only['tail'] = lambda P: (P[:, 1] > 0.028).astype(float)
    skin(body, arm, bones, only=only)
    R['body'] = body
    # horns: curved, pressed into the crown
    m_horn = clay('BubuHorn', (0.90, 0.84, 0.70), marks=1.2)
    for s in (1, -1):
        h = sausage(f'BubuHorn{s}', [(0.010 * s, 0.000, 0.161), (0.013 * s, 0.006, 0.177), (0.016 * s, 0.018, 0.186), (0.019 * s, 0.030, 0.185)],
                    0.0052, taper=[1.0, 0.85, 0.6, 0.3])
        assign(h, m_horn)
        pin(h, arm, 'head')
    # eyes sit IN sockets, close together, with expressive brows
    hv = fm.verts_world(body)
    m_white = clay('BubuWhite', (0.95, 0.94, 0.89), rough=0.42, marks=0.2, var=0.03)
    m_black = clay('BubuBlack', (0.03, 0.03, 0.035), rough=0.30, marks=0.2, var=0.0)
    head_anchor = fm.empty('BubuHeadAnchor', (0, -0.004, 0.118))
    pin(head_anchor, arm, 'head')
    R['eyes'] = []
    er = 0.0128
    for s in (1, -1):
        ex, ez = 0.0150 * s, 0.147
        ey = fm.surface_y(hv, ex, ez, default=-0.03) + er * 0.42
        R['eyes'].append(fm.make_eye('Bubu', (ex, ey, ez), er, head_anchor, m_car, clay(f'BubuBrow{s}', dark, marks=0.8),
                                     m_white, m_black, pupil_scale=(1.0, 0.42, 1.05), pupil_r=0.0060, brow_len=0.0085))
    for s in (1, -1):
        y = fm.surface_y(hv, 0.0062 * s, 0.130)
        no = ball(f'BubuNostril{s}', 0.0026, (0.0062 * s, y + 0.0009, 0.130), seg=12)
        no.scale = (1.0, 0.5, 0.7)
        assign(no, m_dark)
        pin(no, arm, 'head')
    R['mouth_co'] = (0.0, fm.surface_y(hv, 0.0, 0.118, default=-0.06), 0.118)
    R['mouths'] = {}
    mats = dict(inner=clay('BubuMouth', (0.22, 0.05, 0.05), rough=0.5, marks=0.3, var=0.05),
                teeth=clay('BubuTeeth', (0.95, 0.94, 0.88), rough=0.42, marks=0.3, var=0.03),
                tongue=clay('BubuTongue', (0.86, 0.36, 0.40), rough=0.45, marks=0.6), lip=m_cream)
    face = dict(body=body, co=R['mouth_co'])
    for key, d in cl.MOUTHS.items():
        if mouth_keys and key not in mouth_keys:
            continue
        objs = cl.build_mouth('B' + key, fm.scaled_mouth(d, 0.36, 0.42), 0.25, face, mats)
        fm.prune_to_surface(objs, body)
        for o in objs:
            pin(o, arm, 'head')
            o.hide_render = True
        R['mouths'][key] = objs
    R.update(arm=arm, name='bubu', height=0.20, stride=0.030)
    return R


# ---------------------------------------------------------------- posing helpers
def pose(R, **rots):
    """rots: bone=(x,y,z) degrees; root location via loc=(x,y,z), facing via yaw=deg."""
    arm = R['arm']
    for pb in arm.pose.bones:
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler = (0, 0, 0)
    for bn, r in rots.items():
        if bn in ('loc', 'yaw'):
            continue
        arm.pose.bones[bn].rotation_euler = [math.radians(a) for a in r]
    for e in R.get('eyes', []):
        e['lid'].rotation_euler = (math.radians(-rots.get('lid', 72)), 0, 0)
    arm.location = rots.get('loc', arm.location)
    arm.rotation_euler = (0, 0, math.radians(rots.get('yaw', 0)))


def show_mouth(R, key):
    for k, objs in R['mouths'].items():
        for o in objs:
            o.hide_render = (k != key)


# ---------------------------------------------------------------- Chombe, the slow and steady blue monster
def build_chombe(mouth_keys=None):
    blue, belly, horn = (0.12, 0.38, 0.86), (0.55, 0.74, 0.95), (0.92, 0.50, 0.02)
    R = {}
    sh, el, ha = (0.050, -0.004, 0.112), (0.066, -0.008, 0.094), (0.078, -0.012, 0.079)
    hp, kn, an = (0.030, -0.004, 0.044), (0.032, -0.006, 0.030), (0.033, -0.008, 0.017)
    els = [
        dict(co=(0, -0.002, 0.080), r=0.064, size=(1.05, 0.90, 0.85)),     # lower body
        dict(co=(0, 0.000, 0.118), r=0.062, size=(1.00, 0.86, 1.00)),      # upper body
        dict(co=(0, -0.032, 0.108), r=0.033, size=(1.20, 0.45, 0.55)),     # muzzle
        dict(co=(0, -0.020, 0.152), r=0.040, size=(1.05, 0.75, 0.60)),     # brow ridge
    ]
    for s in (1, -1):
        m = lambda p: (p[0] * s, p[1], p[2])
        els += chain(m(sh), m(el), 0.0135, 0.0122, 7)
        els += chain(m(el), m(ha), 0.0122, 0.0112, 6)
        els.append(dict(co=m((0.083, -0.014, 0.072)), r=0.0165, size=(0.95, 0.8, 1.05)))     # mitten
        els.append(dict(co=m((0.076, -0.027, 0.077)), r=0.0078))                              # thumb
        els += chain(m(hp), m(kn), 0.0170, 0.0160, 6)
        els += chain(m(kn), m(an), 0.0160, 0.0150, 5)
        els.append(dict(co=m((0.033, -0.020, 0.011)), r=0.0225, size=(0.95, 1.30, 0.55)))    # foot
    body = to_mesh(metaball('ChombeMB', els, res=0.0018, threshold=0.32), 'Chombe')
    remesh(body, 0.0014, smooth_iter=5, lumps=0.0007, seed=1)
    m_blue = clay('ClayBlue', blue)
    m_body = clay('ClayBody', blue, patch=(belly, (0.0, 0.064, 0.040, 0.032)))
    regions(body, [m_body, m_blue], [(1, lambda c: abs(c[0]) > 0.046 or c[2] < 0.030)])
    bones = [('root', (0, 0, 0), (0, 0.03, 0), None),
             ('hips', (0, 0, 0.040), (0, 0, 0.090), 'root'),
             ('chest', (0, 0, 0.090), (0, -0.004, 0.180), 'hips')]
    for s, sd in ((1, 'L'), (-1, 'R')):
        m = lambda p: (p[0] * s, p[1], p[2])
        bones += [(f'arm.{sd}', m(sh), m(el), 'chest'), (f'fore.{sd}', m(el), m((0.086, -0.015, 0.064)), f'arm.{sd}'),
                  (f'thigh.{sd}', m(hp), m(kn), 'hips'), (f'shin.{sd}', m(kn), m((0.033, -0.012, 0.004)), f'thigh.{sd}')]
    arm = make_armature('ChombeRig', bones)
    only = {}
    for s, sd in ((1, 'L'), (-1, 'R')):
        only[f'arm.{sd}'] = (lambda s: lambda P: ((P[:, 0] * s > 0.046) & (P[:, 2] < 0.124)).astype(float))(s)
        only[f'fore.{sd}'] = (lambda s: lambda P: (P[:, 0] * s > 0.058).astype(float))(s)
        only[f'thigh.{sd}'] = (lambda s: lambda P: ((P[:, 0] * s > 0.006) & (P[:, 2] < 0.050)).astype(float))(s)
        only[f'shin.{sd}'] = (lambda s: lambda P: ((P[:, 0] * s > 0.010) & (P[:, 2] < 0.034)).astype(float))(s)
    skin(body, arm, bones, only=only)
    R['body'] = body
    bpy.context.view_layer.update()
    hv = fm.verts_world(body)
    zmax = max(v.z for v in hv)
    m_yel = clay('ClayYellow', horn, marks=0.9, sss=0.05)
    for s in (1, -1):
        h = to_mesh(metaball(f'HornMB{s}', [dict(co=(0, 0, 0), r=0.014), dict(co=(0.003 * s, 0, 0.009), r=0.0115),
                                             dict(co=(0.006 * s, 0, 0.016), r=0.0090), dict(co=(0.008 * s, 0, 0.021), r=0.0072)],
                              threshold=0.32), f'Horn{s}')
        remesh(h, 0.0011, smooth_iter=4)
        h.location = (0.036 * s, -0.004, zmax - 0.012)
        h.rotation_euler = (0, math.radians(-24 * s), 0)
        assign(h, m_yel)
        pin(h, arm, 'chest')
    m_white = clay('ClayWhite', (0.94, 0.93, 0.88), rough=0.42, marks=0.2, var=0.03)
    m_black = clay('ClayBlack', (0.03, 0.03, 0.035), rough=0.30, marks=0.2, var=0.0)
    anchor = fm.empty('ChombeHeadAnchor', (0, 0, 0.09))
    pin(anchor, arm, 'chest')
    R['eyes'] = []
    er = 0.0150
    for s in (1, -1):
        ex, ez = 0.0165 * s, 0.156
        ey = fm.surface_y(hv, ex, ez, default=-0.05) + er * 0.50
        R['eyes'].append(fm.make_eye('Chombe', (ex, ey, ez), er, anchor, m_blue, clay(f'ClayNavy{s}', (0.10, 0.20, 0.48), marks=0.8),
                                     m_white, m_black, pupil_scale=(1.0, 0.42, 1.05), pupil_r=0.0060, brow_len=0.0105))
    mz = 0.106
    R['mouth_co'] = (0.0, fm.surface_y(hv, 0.0, mz, default=-0.08), mz)
    mats = dict(inner=clay('ClayMouth', (0.22, 0.05, 0.05), rough=0.5, marks=0.3, var=0.05),
                teeth=clay('ClayTeeth', (0.95, 0.94, 0.88), rough=0.42, marks=0.3, var=0.03),
                tongue=clay('ClayTongue', (0.86, 0.36, 0.40), rough=0.45, marks=0.6), lip=m_blue)
    face = dict(body=body, co=R['mouth_co'])
    R['mouths'] = {}
    for key, d in cl.MOUTHS.items():
        if mouth_keys and key not in mouth_keys:
            continue
        objs = cl.build_mouth('C' + key, d, 0.35, face, mats)
        for o in objs:
            pin(o, arm, 'chest')
            o.hide_render = True
        R['mouths'][key] = objs
    R.update(arm=arm, name='chombe', height=0.21, stride=0.028)
    return R


# ---------------------------------------------------------------- aiming limbs in world terms
def aim(R, bone, d):
    """Point a bone along direction d (armature space, e.g. (0,0,-1) = straight down), parents first."""
    arm = R['arm']
    bpy.context.view_layer.update()
    pb = arm.pose.bones[bone]
    cur = pb.matrix.copy()
    y = Vector(cur.col[1][:3]).normalized()
    q = y.rotation_difference(Vector(d).normalized())
    rot = q.to_matrix().to_4x4() @ cur.to_3x3().to_4x4()
    rot.translation = cur.translation
    pb.matrix = rot
    bpy.context.view_layer.update()
