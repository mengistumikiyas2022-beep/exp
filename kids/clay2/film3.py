"""'The Race', third cut: the same story beats as kids/clay/film_race.json, played by the new one-piece
skinned puppets (puppet.py) in the new meadow (set3.py). Legs are solved so feet stay planted, the body
bobs and sways over the stance foot, arms and ears follow through a beat late.

  blender-python film3.py list  <film.json>
  blender-python film3.py still <film.json> <global_frame> <out.png> [--res WxH] [--samples N]
  blender-python film3.py frames <film.json> <g1,g2,...> <outdir> [--res WxH] [--samples N]
"""
import json
import math
import os
import random
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa: E402
from mathutils import Euler, Quaternion, Vector  # noqa: E402

import puppet as pp  # noqa: E402
import set3  # noqa: E402

cl, fm = pp.cl, pp.fm
keyed, held, FPS = fm.keyed, fm.held, fm.FPS
R2D = math.pi / 180.0


# ---------------------------------------------------------------- bone posing in armature space
class Rig:
    """Wraps a puppet: rest data, and helpers to rotate bones in the armature's rest frame
    (character faces -y; x+ tips an upright bone forward and swings a hanging limb back)."""

    def __init__(self, R, name):
        self.R, self.name = R, name
        self.arm = R['arm']
        self.pb = self.arm.pose.bones
        for p in self.pb:
            p.rotation_mode = 'QUATERNION'
        self.Mr = {b.name: b.matrix_local.to_quaternion() for b in self.arm.data.bones}
        self.has = set(self.Mr)
        bl = self.arm.data.bones
        self.leg = {}
        for sd in ('L', 'R'):
            t, s = bl[f'thigh.{sd}'], bl[f'shin.{sd}']
            self.leg[sd] = ((t.tail_local - t.head_local).length, (s.tail_local - s.head_local).length)
        # rotations that bring the A-pose arms to hanging straight down, forearm in line
        self.arm_down, self.fore_line = {}, {}
        for sd in ('L', 'R'):
            a, f_ = bl[f'arm.{sd}'], bl[f'fore.{sd}']
            da = (a.tail_local - a.head_local).normalized()
            df = (f_.tail_local - f_.head_local).normalized()
            self.arm_down[sd] = da.rotation_difference(Vector((0, 0, -1)))
            self.fore_line[sd] = df.rotation_difference(da)
        self.objs = [o for o in bpy.data.objects if self._owned(o)]

    def _owned(self, o):
        p = o
        while p is not None:
            if p == self.arm:
                return o.type in ('MESH', 'CURVE', 'META', 'FONT')
            p = p.parent
        return False

    def reset(self):
        for p in self.pb:
            p.rotation_quaternion = Quaternion()
            p.location = (0, 0, 0)
            p.scale = (1, 1, 1)

    def rot(self, bone, q):
        """q: a rotation in the armature's rest frame, relative to the parent's motion."""
        if bone not in self.has:
            return
        m = self.Mr[bone]
        self.pb[bone].rotation_quaternion = m.inverted() @ q @ m

    @staticmethod
    def e(x=0.0, y=0.0, z=0.0):
        return Euler((x * R2D, y * R2D, z * R2D), 'XYZ').to_quaternion()


def solve_leg(L1, L2, fw, ext):
    """Two-bone leg in the walking plane: foot fw forward of the hip and ext below it.
    Returns (thigh forward swing, knee bend) in degrees."""
    d = min(math.hypot(fw, ext), (L1 + L2) * 0.999)
    d = max(d, abs(L1 - L2) + 1e-4)
    knee = math.pi - math.acos(max(-1, min(1, (L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2))))
    a = math.atan2(fw, ext) + math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    return a / R2D, knee / R2D


def gait_feet(gait, c, f, stride):
    """(forward, lift) for the left and right foot, and the body dip, for a gait at cycle phase c."""
    feet = [[0.0, 0.0], [0.0, 0.0]]
    dip, lean_f, stretch, roll_k = 0.0, 0.0, 1.0, 0.0
    if gait in ('walk', 'tiptoe'):
        lift_h = 0.011 if gait == 'walk' else 0.022
        for k in range(2):
            u = (c + 0.5 * k) % 1.0
            if u < 0.5:                           # stance: the foot moves back exactly as the body moves on
                fw, lift = stride * (1 - 4 * u), 0.0
            else:                                 # swing: lift, pass, reach
                v = (u - 0.5) * 2
                fw = -stride + 2 * stride * (v * v * (3 - 2 * v))
                lift = lift_h * math.sin(math.pi * v) ** 1.2
            feet[k] = [fw * 0.5, lift]
        dip = 0.0035 * (1 - abs(math.sin(2 * math.pi * c)))      # lowest as the foot lands
        lean_f = 5.0 if gait == 'walk' else -3.0
        roll_k = 1.0
    elif gait == 'zip':
        ph = (f // 2) % 2
        feet = [[stride * (0.8 if ph else -0.9), 0.016 if ph else 0.003], [stride * (-0.9 if ph else 0.8), 0.003 if ph else 0.016]]
        dip = -0.008 - 0.004 * ph
        lean_f, stretch = 26.0, 1.10
    elif gait == 'run':
        for k in range(2):
            uu = (c + 0.5 * k) % 1.0
            feet[k] = [stride * 0.8 * math.cos(2 * math.pi * uu), max(0.0, 0.018 * math.sin(2 * math.pi * uu))]
        dip = -0.008 * abs(math.sin(2 * math.pi * c))
        lean_f, roll_k = 14.0, 0.5
    return feet, dip, lean_f, stretch, roll_k


def apply_pose(rig, P, f, shot):
    tr, R = P.tr, rig.R
    t = f / FPS
    vis = float(held(tr.get('visible'), f, [1])[0]) > 0.5
    for o in rig.objs:
        o.hide_render = not vis
    if not vis:
        return 'hidden'
    rig.reset()
    pos = keyed(tr.get('pos'), f, [0, 0])
    yaw = keyed(tr.get('yaw'), f, [0])[0]
    rotw = keyed(tr.get('rot'), f, [0, 0])
    z0 = keyed(tr.get('z'), f, [0])[0]
    gait = P.gait(f)
    stride = R['stride']
    c = P.dist[f] / (2 * stride)
    feet, dip, lean_f, stretch, roll_k = gait_feet(gait, c, f, stride)
    hop = 0.0
    for h in tr.get('hops', []):
        if h[0] <= f <= h[1]:
            u = (f - h[0]) / max(1, h[1] - h[0])
            hop += h[2] * 4 * u * (1 - u)
    # whole puppet on the ground
    gz = set3.ground_z(pos[0], pos[1]) + (0.0012 if abs(pos[1]) < 0.105 else 0.0)
    pre = 0.0025                                  # knees always a touch bent, so they never snap straight
    rig.arm.location = (pos[0], pos[1], gz + z0 + hop - pre - dip + (0.0 if gait != 'zip' else 0.0))
    rig.arm.rotation_euler = (rotw[0] * R2D, rotw[1] * R2D, yaw * R2D)
    # breathing, squash and stretch through the hips (the whole body follows)
    sq = keyed(tr.get('squash'), f, [1.0])[0] * stretch * (1.0 + 0.010 * math.sin(t * 2.4 + len(rig.name)))
    if hop > 0:
        sq *= 1.0 + 0.6 * hop / max(1e-4, max(h[2] for h in tr.get('hops', [[0, 0, 1e-4]])))  * 0.08
    rig.pb['hips'].scale = (1 / math.sqrt(sq), sq, 1 / math.sqrt(sq))
    # weight shifts over the stance foot; chest twists against the hips
    sway = math.sin(2 * math.pi * c) * roll_k
    ln = keyed(tr.get('lean'), f, [0, 0, 0])
    waddle = R.get('waddle', 4.0)
    rig.rot('hips', rig.e(0, waddle * sway, 6.0 * sway * roll_k))
    rig.rot('chest', rig.e(ln[0] + lean_f, ln[1] - 0.5 * waddle * sway, ln[2] - 9.0 * sway * roll_k))
    # head: keeps level against the body's lean and bob (Bubu); Chombe's head is his chest
    hd = keyed(tr.get('head'), f, [0, 0, 0])
    if 'head' in rig.has:
        rig.rot('neck', rig.e(-lean_f * 0.35 + hd[0] * 0.4, 0, hd[2] * 0.4))
        rig.rot('head', rig.e(-lean_f * 0.3 + hd[0] * 0.6 + 2.0 * math.sin(2 * math.pi * c * 2) * roll_k,
                              hd[1] + 0.4 * waddle * sway, hd[2] * 0.6 + 4.0 * sway * roll_k))
    else:
        q = rig.e(ln[0] + lean_f + hd[0], ln[1] - 0.5 * waddle * sway + hd[1], ln[2] - 9.0 * sway * roll_k + hd[2])
        rig.rot('chest', q)
    # legs: planted feet by solving each leg (sit swings both forward, straight)
    sit = keyed(tr.get('sit'), f, [0])[0]
    for k, sd in enumerate(('L', 'R')):
        L1, L2 = rig.leg[sd]
        fw, lift = feet[k]
        if abs(sit) > 1:
            rig.rot(f'thigh.{sd}', rig.e(sit, 0, 0))
            rig.rot(f'shin.{sd}', rig.e(min(0.0, -sit * 0.1), 0, 0))
            continue
        ext = L1 + L2 - lift - pre - dip * 0.6 - (0.0 if hop == 0 else -0.0)
        a, kn = solve_leg(L1, L2, fw, ext)
        rig.rot(f'thigh.{sd}', rig.e(-a, 0, 0))
        rig.rot(f'shin.{sd}', rig.e(kn, 0, 0))
    # arms: from hanging straight, old-style euler (swing, raise-out, twist); swing lags the legs a little
    for sd, s in (('L', 1), ('R', -1)):
        a = keyed(tr.get('arm_l' if s > 0 else 'arm_r'), f, [0, 8, 0])
        wave = 0.0
        for w0, w1 in tr.get('wave_l' if s > 0 else 'wave_r', []):
            if w0 <= f <= w1:
                wave = 20.0 * math.sin((f - w0) * 0.85)
        swing = 0.0
        if gait in ('walk', 'run'):
            swing = (16.0 if gait == 'walk' else 34.0) * math.sin(2 * math.pi * (c - 0.06) + (0 if s > 0 else math.pi))
        elif gait == 'tiptoe':
            swing = 6.0 * math.sin(2 * math.pi * c + (0 if s > 0 else math.pi))
        elif gait == 'zip':
            swing = 55.0 * (1 if ((f // 2) % 2 == (s > 0)) else -1)
        idle = 2.0 * math.sin(t * 2.0 + s)
        q = rig.e(a[0] + swing, -s * (a[1] + wave + idle), s * a[2]) @ rig.arm_down[sd]
        rig.rot(f'arm.{sd}', q)
        bend = 14.0 + (18.0 if gait in ('run', 'zip') else 0.0) + max(0.0, -a[0]) * 0.12
        rig.rot(f'fore.{sd}', rig.e(-bend, 0, 0) @ rig.fore_line[sd])
    # ears and tail: overlapping action
    if 'ear.L' in rig.has:
        e = keyed(tr.get('ears'), f, [0])[0]
        flop = 7.0 * math.sin(2 * math.pi * c * 2 - 0.9) if gait in ('walk', 'tiptoe', 'run') else 2.0 * math.sin(t * 1.7)
        back = 60.0 if gait == 'zip' else 0.0
        if hop > 0:
            flop -= 25.0 * hop / 0.035
        for sd, s in (('L', 1), ('R', -1)):
            d = 18.0 - e + flop
            rig.rot(f'ear.{sd}', rig.e(0, s * d, s * back))
    if 'tail' in rig.has:
        rig.rot('tail', rig.e(-20 + 8 * math.sin(t * 9.0), 0, 18 * math.sin(t * 6.0)))
    # eyes, lids, brows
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
    for e in R['eyes']:
        s = e['side']
        e['gaze'].rotation_euler = (-g[1] * R2D, 0, g[0] * R2D)
        rest = R.get('lid_rest', 64.0) - 10.0 * smile
        close = min(1.0, max(lids, blink))
        e['lid'].rotation_euler = (-(rest - close * (rest + 70.0)) * R2D, 0, 0)
        e['brow'].delta_location = (0, 0, 0.0025 * brw[0] + 0.0012 * smile - 0.0008 * close)
        e['brow'].rotation_euler = (0, -s * (8.0 * brw[0] - 4.0 * smile - 14.0 * brw[1]) * R2D, 0)
    key = mo[0] if mo[0] in R['mouths'] else 'X'
    for k_, objs in R['mouths'].items():
        for o in objs:
            o.hide_render = (k_ != key) or not vis
    return gait


# ---------------------------------------------------------------- shot set-up
def build_shot(shot, tufts=9000):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cl.BOIL_MATS.clear()
    sc = bpy.context.scene
    set3.TREE = (1.25, 0.27)
    S = set3.build(tufts=tufts, sun_elev=shot.get('sun_elev', 34.0), sun_rot=shot.get('sun_rot', 60.0))
    P = fm.build_props(random.Random(11), shot)
    P['ribbon'] = S['ribbon']
    rigs = {}
    for name, tr in shot.get('chars', {}).items():
        keys = sorted({m[1] for m in tr.get('mouth', [[0, 'X']])} | {'X'})
        if name == 'chombe':
            R = pp.build_chombe(mouth_keys=keys)
            R['waddle'], R['lid_rest'] = 6.0, 62.0
        else:
            R = pp.build_bubu(mouth_keys=keys)
            R['waddle'], R['lid_rest'] = 3.0, 72.0
        rigs[name] = Rig(R, name)
    # a soft bounce card on the camera side, much weaker now that the sky lights the set
    for nm, loc, tgt, pw, sz, col in shot.get('lamps', []):
        ld = bpy.data.lights.new(nm, 'AREA')
        ld.energy = pw * 0.45; ld.size = sz; ld.color = col
        o = cl.link(bpy.data.objects.new(nm, ld))
        o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cd = bpy.data.cameras.new('Cam')
    cam = cl.link(bpy.data.objects.new('Cam', cd))
    sc.camera = cam
    cd.sensor_width = 36
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = shot.get('fstop', 4.0) * 0.8
    cd.clip_start = 0.01
    cd.clip_end = 60
    focus = fm.empty('Focus')
    cd.dof.focus_object = focus
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 5
    sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Punchy'
    sc.view_settings.exposure = shot.get('exposure3', -0.25)
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '16'
    perfs = {name: fm.Perf(rigs[name].R, tr, shot['frames']) for name, tr in shot.get('chars', {}).items()}
    return dict(rigs=rigs, perfs=perfs, P=P, cam=cam, focus=focus)


def set_frame(B, shot, f):
    for name, rig in B['rigs'].items():
        apply_pose(rig, B['perfs'][name], f, shot)
    fm.apply_props(B['P'], shot, f, B['perfs'], {n: r.R for n, r in B['rigs'].items()}, 0)
    for m in cl.BOIL_MATS:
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
    bpy.context.view_layer.update()
    if shot.get('focus_on') and shot['focus_on'] in B['rigs']:
        rig = B['rigs'][shot['focus_on']]
        p = rig.arm.matrix_world.translation
        B['focus'].location = (p.x, p.y - 0.03, p.z + 0.13)
    else:
        B['focus'].location = Vector(keyed(shot.get('focus'), f, [0, 0, 0.1]))


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    mode, path = argv[0], argv[1]
    film = fm.load_film(path)
    if mode == 'list':
        print(','.join(str(g) for g in range(0, film['total'], 2)))
        return
    res, samples, tufts = '1280x720', 48, 9000
    if '--res' in argv:
        res = argv[argv.index('--res') + 1]
    if '--samples' in argv:
        samples = int(argv[argv.index('--samples') + 1])
    if '--tufts' in argv:
        tufts = int(argv[argv.index('--tufts') + 1])
    W, H = (int(x) for x in res.split('x'))
    if mode == 'still':
        g0 = int(argv[2])
        outs = {g0 - g0 % 2: argv[3]}
    else:
        gl = [int(x) for x in argv[2].split(',') if x.strip()]
        outdir = argv[3]
        os.makedirs(outdir, exist_ok=True)
        outs = {g - g % 2: os.path.join(outdir, f'f{g - g % 2:05d}.png') for g in gl}
    by_shot = {}
    for g in sorted(outs):
        s, lf = fm.shot_of(film, g)
        by_shot.setdefault(s['name'], (s, []))[1].append((g, lf))
    for name, (s, items) in by_shot.items():
        B = build_shot(s, tufts)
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
