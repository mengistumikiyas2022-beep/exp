"""Chombe Kids sample, 3D style: Chombe as a soft plush 3D character in Blender (free),
rendered with Cycles. Same lines and timing as the storybook sample.

Build + render a frame range:   python kids/pipeline/blender3d.py render <voice> <first> <last> <outdir> [--res 1920x1080] [--samples 24]
Mux frames with the voice/music: python kids/pipeline/blender3d.py mux <voice> <framesdir> <out.mp4>
"""
import math, os, sys, json, random, subprocess
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import storybook as sb

ROOT = sb.ROOT
FPS = sb.FPS
FONT = os.path.join(ROOT, "assets", "fonts", "NotoSansEthiopic.ttf")


def timeline(voice_name):
    voice = sb.load_voice(os.path.join(ROOT, "samples", "voices", voice_name))
    shots, T = sb.plan(voice)
    n = int((T + 0.5) * sb.SR)
    vo = np.zeros(n, np.float32)
    for s in shots:
        for c, ct in s["cue_t"].items():
            i = int(ct * sb.SR); seg = voice[c]; vo[i:i + len(seg)] += seg[: n - i]
    return voice, shots, T, vo


# ---------------------------------------------------------------- scene building
def build(voice_name, res, samples):
    import bpy
    from mathutils import Vector, Euler
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'BEZIER'
    sc = bpy.context.scene
    voice, shots, T, vo = timeline(voice_name)
    env = sb.envelope(vo, T)
    nf = int(T * FPS)
    sc.frame_start, sc.frame_end = 0, nf - 1
    sc.render.fps = FPS
    W, H = res
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 1
    sc.render.film_transparent = False
    try:
        sc.view_settings.view_transform = 'Standard'
    except Exception:
        pass
    sc.render.image_settings.file_format = 'PNG'

    rnd = random.Random(7)

    def mat(name, color, rough=0.6, sheen=0.0, sss=0.0, emit=None, bump=None, spec=0.3):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        p = nt.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = (*color, 1)
        p.inputs["Roughness"].default_value = rough
        p.inputs["Sheen Weight"].default_value = sheen
        p.inputs["Sheen Roughness"].default_value = 0.4
        if sss:
            p.inputs["Subsurface Weight"].default_value = sss
            p.inputs["Subsurface Radius"].default_value = (0.3, 0.2, 0.2)
        p.inputs["Specular IOR Level"].default_value = spec
        if emit:
            p.inputs["Emission Color"].default_value = (*emit[0], 1)
            p.inputs["Emission Strength"].default_value = emit[1]
        if bump:
            tex = nt.nodes.new("ShaderNodeTexNoise")
            tex.inputs["Scale"].default_value = bump[0]
            tex.inputs["Detail"].default_value = 8
            b = nt.nodes.new("ShaderNodeBump")
            b.inputs["Strength"].default_value = bump[1]
            nt.links.new(tex.outputs["Fac"], b.inputs["Height"])
            nt.links.new(b.outputs["Normal"], p.inputs["Normal"])
        return m

    def obj_of(o, m=None, smooth=True, parent=None):
        if m:
            o.data.materials.append(m)
        if smooth and o.type == 'MESH':
            for poly in o.data.polygons:
                poly.use_smooth = True
        if parent:
            setp(o, parent)
        return o

    def setp(o, parent):
        bpy.context.view_layer.update()
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()

    def sphere(loc, scale, m, parent=None, seg=48, ring=24, name=None):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, location=loc)
        o = bpy.context.object
        o.scale = scale
        if name: o.name = name
        return obj_of(o, m, parent=parent)

    def cyl(loc, r, d, m, rot=(0, 0, 0), parent=None, verts=32):
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot)
        return obj_of(bpy.context.object, m, parent=parent)

    def cone(loc, r1, r2, d, m, rot=(0, 0, 0), parent=None, verts=32):
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d, location=loc, rotation=rot)
        return obj_of(bpy.context.object, m, parent=parent)

    def empty(loc, parent=None, name="e"):
        bpy.ops.object.empty_add(location=loc)
        e = bpy.context.object
        e.name = name
        if parent: setp(e, parent)
        return e

    def key(o, path, f, v):
        setattr(o, path, v) if not isinstance(path, tuple) else None
        o.keyframe_insert(data_path=path, frame=f)

    # ---------- materials
    M = dict(
        fur=mat("fur", (0.05, 0.38, 0.95), rough=0.85, sheen=1.0, sss=0.08, bump=(220, 0.18)),
        fur_dark=mat("furd", (0.03, 0.22, 0.65), rough=0.9, sheen=0.8, bump=(140, 0.3)),
        horn=mat("horn", (0.96, 0.90, 0.74), rough=0.35, sss=0.1),
        eye=mat("eye", (0.95, 0.95, 0.95), rough=0.08, spec=0.6),
        pupil=mat("pupil", (0.01, 0.01, 0.015), rough=0.05, spec=0.8),
        glint=mat("glint", (1, 1, 1), emit=((1, 1, 1), 6)),
        mouth=mat("mouth", (0.25, 0.03, 0.06), rough=0.5),
        tongue=mat("tongue", (0.95, 0.40, 0.45), rough=0.4, sss=0.2),
        cheek=mat("cheek", (1.0, 0.45, 0.50), rough=0.7),
        wool=mat("wool", (0.95, 0.93, 0.88), rough=0.95, sheen=1.0, bump=(60, 0.6)),
        skin=mat("skin", (0.98, 0.84, 0.78), rough=0.6, sss=0.15),
        hoof=mat("hoof", (0.30, 0.22, 0.18), rough=0.6),
        collar=mat("collar", (0.85, 0.08, 0.08), rough=0.4),
        gold=mat("gold", (1.0, 0.75, 0.25), rough=0.25),
        grass=mat("grass", (0.20, 0.55, 0.08), rough=0.9, bump=(30, 0.4)),
        blade=mat("blade", (0.25, 0.62, 0.08), rough=0.7, sss=0.1),
        trunk=mat("trunk", (0.35, 0.22, 0.12), rough=0.9, bump=(20, 0.5)),
        leaf=mat("leaf", (0.28, 0.55, 0.15), rough=0.85, bump=(25, 0.5)),
        straw=mat("straw", (0.82, 0.66, 0.36), rough=0.95, bump=(80, 0.8)),
        mud=mat("mud", (0.62, 0.42, 0.26), rough=0.95, bump=(15, 0.3)),
        wood=mat("wood", (0.55, 0.36, 0.18), rough=0.6, bump=(40, 0.2)),
        board=mat("board", (0.10, 0.25, 0.17), rough=0.9, bump=(50, 0.1)),
        chalk=mat("chalk", (0.95, 0.95, 0.90), rough=1.0, emit=((1, 1, 0.95), 0.6)),
        cowb=mat("cowb", (0.55, 0.28, 0.12), rough=0.8, sheen=0.5),
        cream=mat("cream", (0.95, 0.88, 0.75), rough=0.8, sheen=0.5),
        nose=mat("nose", (0.92, 0.65, 0.60), rough=0.5),
        clay=mat("clay", (0.70, 0.35, 0.18), rough=0.7),
        hill=mat("hill", (0.38, 0.60, 0.25), rough=1.0),
        hill2=mat("hill2", (0.45, 0.62, 0.42), rough=1.0),
        petal_y=mat("py", (1.0, 0.82, 0.15), rough=0.6),
        petal_w=mat("pw", (1.0, 1.0, 0.97), rough=0.6),
        petal_p=mat("pp", (0.95, 0.55, 0.80), rough=0.6),
        star=mat("star", (1, 0.9, 0.4), emit=((1, 0.85, 0.35), 8)),
    )

    # ---------- world: soft sky
    world = bpy.data.worlds.new("w"); sc.world = world
    world.use_nodes = True
    wn = world.node_tree
    bg = wn.nodes["Background"]
    sky_col = wn.nodes.new("ShaderNodeRGB")
    sky_col.outputs[0].default_value = (0.35, 0.62, 1.0, 1)
    wn.links.new(sky_col.outputs[0], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 0.7

    # ---------- ground, hills
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, 0))
    ground = obj_of(bpy.context.object, M["grass"])
    for i, (x, y, sx, sz, m) in enumerate([(-30, 45, 28, 7, "hill"), (10, 55, 35, 9, "hill2"), (40, 42, 25, 6, "hill"),
                                            (-55, 60, 30, 10, "hill2"), (70, 65, 30, 11, "hill2")]):
        sphere((x, y, -sz * 0.2), (sx, sx * 0.6, sz), M[m], seg=32, ring=16)

    # grass blades + flowers, instanced
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.035, radius2=0.0, depth=0.32, location=(0, 0, -50))
    blade = obj_of(bpy.context.object, M["blade"], smooth=False)
    flowers = []
    for pm in ("petal_y", "petal_w", "petal_p"):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.06, location=(0, 0, -50))
        f = obj_of(bpy.context.object, M[pm]); f.scale = (1, 1, 0.45); flowers.append(f)
    col = bpy.data.collections.new("scatter"); sc.collection.children.link(col)
    for i in range(2600):
        x = rnd.uniform(-9, 9); y = rnd.uniform(-5, 14)
        if (x * x + (y - 1) ** 2) < 1.0: continue
        o = blade.copy(); o.location = (x, y, 0.12); col.objects.link(o)
        o.rotation_euler = (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.25), rnd.uniform(0, 6.3))
        s = rnd.uniform(0.6, 1.4); o.scale = (s, s, s)
    for i in range(260):
        f = flowers[rnd.randrange(3)].copy(); f.location = (rnd.uniform(-9, 9), rnd.uniform(-4, 14), 0.2 + rnd.uniform(0, 0.08))
        col.objects.link(f)

    # acacia trees
    def acacia(x, y, s):
        root = empty((x, y, 0), name="tree")
        cyl((x, y, 1.6 * s), 0.16 * s, 3.2 * s, M["trunk"], parent=root)
        cyl((x + 0.4 * s, y, 2.8 * s), 0.08 * s, 1.4 * s, M["trunk"], rot=(0, 0.6, 0), parent=root)
        for dx, dz, r in [(0, 3.4, 1.8), (1.2, 3.2, 1.3), (-1.1, 3.3, 1.2)]:
            sphere((x + dx * s, y, dz * s), (r * s, r * s * 0.8, 0.45 * s), M["leaf"], seg=24, ring=12, parent=root)
    acacia(5.5, 9, 1.2); acacia(-12, 18, 1.4); acacia(14, 20, 1.3); acacia(-5, 25, 1.0)

    # tukul
    tx, ty = -6.5, 7.5
    cyl((tx, ty, 0.9), 1.6, 1.8, M["mud"])
    cone((tx, ty, 2.5), 2.1, 0.05, 1.6, M["straw"])
    bpy.ops.mesh.primitive_cube_add(location=(tx + 0.4, ty - 1.58, 0.65)); d = bpy.context.object
    d.scale = (0.35, 0.05, 0.6); obj_of(d, M["wood"], smooth=False)

    # chalkboard
    bx, by = 3.2, 2.2
    board_root = empty((bx, by, 0), name="board")
    bpy.ops.mesh.primitive_cube_add(location=(bx, by, 1.75)); bd = obj_of(bpy.context.object, M["board"], smooth=False, parent=board_root)
    bd.scale = (1.25, 0.04, 0.85)
    for (x, z, sx, sz) in [(0, 2.62, 1.35, 0.07), (0, 0.88, 1.35, 0.07), (-1.3, 1.75, 0.07, 0.8), (1.3, 1.75, 0.07, 0.8)]:
        bpy.ops.mesh.primitive_cube_add(location=(bx + x, by - 0.02, z)); o = obj_of(bpy.context.object, M["wood"], smooth=False, parent=board_root)
        o.scale = (sx, 0.07, sz)
    for x in (-1.0, 1.0):
        cyl((bx + x, by + 0.15, 0.6), 0.05, 1.5, M["wood"], rot=(0.25, 0, 0), parent=board_root)
    bpy.ops.object.text_add(location=(bx - 0.05, by - 0.07, 1.25), rotation=(math.pi / 2, 0, 0))
    letter = bpy.context.object
    try:
        letter.data.font = bpy.data.fonts.load(FONT)
    except Exception as e:
        print("font load failed", e)
    letter.data.body = "ለ"
    letter.data.size = 1.25
    letter.data.align_x = 'CENTER'
    letter.data.extrude = 0.01
    obj_of(letter, M["chalk"], smooth=False)
    stars = []
    for i in range(6):
        st = sphere((bx, by - 0.1, 1.75), (0.0, 0.0, 0.0), M["star"], seg=8, ring=6)
        stars.append(st)

    # cow
    cx, cy = -2.6, 4.0
    cow = empty((cx, cy, 0), name="cow"); cow.rotation_euler = (0, 0, 0.5)
    sphere((cx, cy, 1.05), (0.95, 0.55, 0.55), M["cowb"], parent=cow)
    sphere((cx + 0.3, cy - 0.3, 1.25), (0.35, 0.3, 0.3), M["cream"], parent=cow)
    sphere((cx - 0.4, cy + 0.25, 1.1), (0.3, 0.3, 0.3), M["cream"], parent=cow)
    for lx in (-0.55, 0.55):
        for ly in (-0.25, 0.25):
            cyl((cx + lx, cy + ly, 0.35), 0.11, 0.7, M["cowb"], parent=cow)
            cyl((cx + lx, cy + ly, 0.04), 0.12, 0.08, M["hoof"], parent=cow)
    cowhead = empty((cx + 1.0, cy, 1.35), parent=cow, name="cowhead")
    sphere((cx + 1.15, cy, 1.45), (0.36, 0.33, 0.36), M["cowb"], parent=cowhead)
    sphere((cx + 1.42, cy, 1.33), (0.2, 0.25, 0.17), M["nose"], parent=cowhead)
    for s in (-1, 1):
        sphere((cx + 1.25, cy + s * 0.22, 1.6), (0.06, 0.06, 0.06), M["pupil"], parent=cowhead)
        cone((cx + 1.05, cy + s * 0.3, 1.82), 0.05, 0.01, 0.35, M["horn"], rot=(-s * 0.6, 0, 0), parent=cowhead)
        sphere((cx + 1.0, cy + s * 0.42, 1.55), (0.08, 0.16, 0.05), M["cowb"], parent=cowhead)
    tail = empty((cx - 0.95, cy, 1.25), parent=cow, name="tail")
    cyl((cx - 1.0, cy, 0.9), 0.03, 0.7, M["cowb"], parent=tail)
    jug = cyl((cx + 1.9, cy - 0.8, 0.3), 0.25, 0.6, M["clay"])
    sphere((cx + 1.9, cy - 0.8, 0.35), (0.32, 0.32, 0.3), M["clay"])

    # ---------- Bubu (lamb)
    ux, uy = -1.7, 0.6
    bubu = empty((ux, uy, 0), name="bubu")
    bubu_body = empty((ux, uy, 0.0), parent=bubu, name="bubu_body")
    for (dx, dy, dz, r) in [(0, 0, 0.55, 0.32), (0.18, 0.1, 0.62, 0.22), (-0.18, -0.08, 0.6, 0.22), (0.05, -0.18, 0.66, 0.2),
                            (-0.1, 0.18, 0.66, 0.2), (0, 0, 0.78, 0.2)]:
        sphere((ux + dx, uy + dy, dz), (r, r, r * 0.9), M["wool"], seg=24, ring=12, parent=bubu_body)
    bh = empty((ux + 0.3, uy - 0.1, 0.85), parent=bubu_body, name="bubu_head")
    sphere((ux + 0.35, uy - 0.12, 0.92), (0.19, 0.17, 0.19), M["skin"], parent=bh)
    sphere((ux + 0.3, uy - 0.1, 1.07), (0.15, 0.15, 0.1), M["wool"], seg=24, ring=12, parent=bh)
    for s in (-1, 1):
        sphere((ux + 0.42, uy - 0.12 + s * 0.08, 0.97), (0.035, 0.035, 0.045), M["pupil"], parent=bh)
        sphere((ux + 0.28, uy - 0.12 + s * 0.2, 0.98), (0.04, 0.12, 0.03), M["skin"], parent=bh)
        cone((ux + 0.28, uy - 0.12 + s * 0.08, 1.14), 0.03, 0.005, 0.14, M["horn"], rot=(-s * 0.4, -0.3, 0), parent=bh)
    cyl((ux + 0.25, uy - 0.1, 0.8), 0.13, 0.05, M["collar"], rot=(0, 0.3, 0), parent=bubu_body)
    sphere((ux + 0.34, uy - 0.1, 0.72), (0.04, 0.04, 0.04), M["gold"], parent=bubu_body)
    for lx in (-0.15, 0.15):
        for ly in (-0.12, 0.12):
            cyl((ux + lx, uy + ly, 0.2), 0.045, 0.4, M["skin"], parent=bubu_body)

    # ---------- Chombe
    chx, chy = 0.5, 0.8
    ch = empty((chx, chy, 0), name="chombe")
    body = empty((chx, chy, 0), parent=ch, name="body")  # pivot at feet: squash here
    torso = sphere((chx, chy, 0.95), (0.9, 0.85, 0.92), M["fur"], seg=64, ring=32, parent=body, name="torso")
    tm = torso.modifiers.new("sub", 'SUBSURF'); tm.levels = 1; tm.render_levels = 2
    tex = bpy.data.textures.new("furnoise", 'CLOUDS'); tex.noise_scale = 0.08
    dm = torso.modifiers.new("fluff", 'DISPLACE'); dm.texture = tex; dm.strength = 0.03
    face_z = 1.15
    for s in (-1, 1):
        sphere((chx + s * 0.27, chy - 0.72, face_z + 0.05), (0.17, 0.1, 0.2), M["eye"], parent=body, name=f"eye{s}")
        sphere((chx + s * 0.25, chy - 0.81, face_z + 0.03), (0.09, 0.05, 0.11), M["pupil"], parent=body)
        sphere((chx + s * 0.22, chy - 0.85, face_z + 0.09), (0.03, 0.02, 0.035), M["glint"], parent=body)
        sphere((chx + s * 0.5, chy - 0.66, face_z - 0.18), (0.13, 0.05, 0.09), M["cheek"], parent=body)
        horn = cone((chx + s * 0.45, chy - 0.05, 1.82), 0.13, 0.03, 0.42, M["horn"], rot=(0, s * 0.5, 0), parent=body)
        sphere((chx + s * 0.25, chy - 0.25, 0.08), (0.2, 0.25, 0.1), M["fur_dark"], parent=ch)
    lids = []
    for s in (-1, 1):  # eyelids: fur-coloured caps that drop to blink
        lid = sphere((chx + s * 0.27, chy - 0.74, face_z + 0.32), (0.19, 0.11, 0.0), M["fur"], parent=body, name=f"lid{s}")
        lids.append(lid)
    mouth_p = empty((chx, chy - 0.8, face_z - 0.22), parent=body, name="mouthp")
    mouth = sphere((chx, chy - 0.8, face_z - 0.22), (0.25, 0.08, 0.12), M["mouth"], parent=mouth_p)
    tongue = sphere((chx, chy - 0.83, face_z - 0.27), (0.09, 0.04, 0.025), M["tongue"], parent=mouth_p)
    arms = {}
    for s in (-1, 1):
        sh = empty((chx + s * 0.7, chy - 0.15, 1.0), parent=body, name=f"shoulder{s}")
        arm = sphere((chx + s * 0.9, chy - 0.15, 0.82), (0.17, 0.17, 0.34), M["fur"], parent=sh)
        arm.rotation_euler = (0, s * 0.5, 0)
        sphere((chx + s * 1.0, chy - 0.17, 0.55), (0.16, 0.15, 0.14), M["fur_dark"], parent=sh)
        arms[s] = sh

    # ---------- lights
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-35)))
    sun = bpy.context.object; sun.data.energy = 2.6; sun.data.angle = math.radians(8)
    sun.data.color = (1.0, 0.96, 0.88)
    bpy.ops.object.light_add(type='AREA', location=(-3, -6, 4))
    fill = bpy.context.object; fill.data.energy = 600; fill.data.size = 6
    fill.rotation_euler = (math.radians(60), 0, math.radians(-30)); fill.data.color = (0.85, 0.92, 1.0)

    # ---------- camera
    bpy.ops.object.camera_add(location=(0, -8, 1.6))
    cam = bpy.context.object; sc.camera = cam
    cam.data.lens = 40
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = 4.0
    tgt = empty((0, 0, 1), name="camtarget")
    con = cam.constraints.new('TRACK_TO'); con.target = tgt; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    cam.data.dof.focus_object = tgt

    # ---------- animation
    def F(t): return int(round(t * FPS))
    sh = {s["img"]: s for s in shots}
    # camera per shot: (start pos, end pos, target start, target end, lens)
    camplan = [
        ("greet", (0.8, -6.6, 1.5), (0.2, -5.6, 1.35), (-0.2, 0.8, 0.95), (-0.1, 0.8, 0.95), 38),
        ("board", (2.6, -5.0, 1.6), (2.2, -4.3, 1.6), (2.0, 1.6, 1.4), (2.3, 1.8, 1.55), 40),
        ("cow", (-1.0, -5.4, 1.4), (-0.6, -5.0, 1.45), (-0.8, 2.4, 1.0), (-0.6, 2.4, 1.05), 38),
        ("bye", (0.0, -5.0, 1.0), (-0.3, -6.8, 1.6), (-0.4, 0.8, 1.0), (-0.4, 0.8, 1.15), 36),
    ]
    chplan = {"greet": (0.5, 0.8, 0.0), "board": (1.6, 1.4, 0.35), "cow": (1.4, 2.6, -0.3), "bye": (0.5, 0.8, 0.0)}
    bubu_plan = {"greet": (-1.7, 0.6, 0.6), "board": (-1.7, 0.6, 0.6), "cow": (0.1, 1.4, 1.2), "bye": (-1.5, 0.4, 0.8)}
    cammap = {c[0]: c[1:] for c in camplan}

    # per-frame procedural acting (keyed every frame, linear)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    blink_frames = set()
    t = 0.8
    while t < T:
        blink_frames.add(F(t)); t += rnd.uniform(2.2, 3.8)

    def shot_at(t):
        cur = shots[0]
        for s in shots:
            if t >= s["t0"] + (sb.XF / 2 if s is not shots[0] else 0): cur = s
        return cur

    le_t = sh["board"]["cue_t"]["le"] - 0.1
    for f in range(nf):
        t = f / FPS
        s = shot_at(t); name = s["img"]
        a0 = s["t0"] + (sb.XF / 2 if s is not shots[0] else 0)
        u = max(0.0, min(1.0, (t - a0) / (s["t1"] - a0)))
        u = u * u * (3 - 2 * u)
        p0, p1, q0, q1, lens = cammap[name]
        cam.location = tuple(p0[i] + (p1[i] - p0[i]) * u for i in range(3))
        tgt.location = tuple(q0[i] + (q1[i] - q0[i]) * u for i in range(3))
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
        x, y, rz = chplan[name]
        ch.location = (x, y, 0); ch.rotation_euler = (0, 0, rz)
        ch.keyframe_insert("location", frame=f); ch.keyframe_insert("rotation_euler", frame=f)
        x, y, rz = bubu_plan[name]
        bubu.location = (x, y, 0); bubu.rotation_euler = (0, 0, rz - 0.6)
        bubu.keyframe_insert("location", frame=f); bubu.keyframe_insert("rotation_euler", frame=f)
        talk = float(env[min(f, len(env) - 1)])
        # breathing + talk squash (feet planted, pivot at body origin z=0)
        sy = 1 + 0.02 * math.sin(2 * math.pi * 0.6 * t) + 0.06 * talk
        hop = 0.0
        if name == "bye":
            lt = t - s["t0"]
            hop = max(0, math.sin(2 * math.pi * 1.4 * lt)) * 0.18 if lt > 0.4 else 0
            sy += 0.08 * max(0, -math.sin(2 * math.pi * 1.4 * lt)) * 0 
        body.scale = (1 / math.sqrt(sy), 1 / math.sqrt(sy), sy)
        body.location = (chx, chy, hop)
        body.rotation_euler = (0, 0.04 * math.sin(2 * math.pi * 0.3 * t) * (1 + 2 * talk), 0.05 * math.sin(2 * math.pi * 0.21 * t))
        body.keyframe_insert("scale", frame=f); body.keyframe_insert("location", frame=f); body.keyframe_insert("rotation_euler", frame=f)
        # mouth follows the voice
        mo = 0.35 + 1.6 * talk
        mouth_p.scale = (1 + 0.15 * talk, 1, mo + 0.35 * talk * math.sin(t * 31))
        mouth_p.keyframe_insert("scale", frame=f)
        # blink
        bl = min([abs(f - b) for b in blink_frames] or [99])
        lidz = 0.2 if bl == 0 else (0.12 if bl == 1 else 0.0)
        for lid in lids:
            lid.scale = (0.19, 0.11, lidz); lid.keyframe_insert("scale", frame=f)
        # arms
        R, L = arms[-1], arms[1]
        if name == "greet":
            lt = t - s["t0"]
            L.rotation_euler = (0, -1.9 - 0.35 * math.sin(2 * math.pi * 1.6 * lt), 0) if lt > 0.3 else (0, 0, 0)
            R.rotation_euler = (0, 0.15 * math.sin(2 * math.pi * 0.5 * t), 0)
        elif name == "board":
            L.rotation_euler = (0, -1.25 - 0.08 * math.sin(2 * math.pi * 1.0 * t), -0.3)
            R.rotation_euler = (0, 0.2 + 0.3 * talk, 0)
        elif name == "cow":
            L.rotation_euler = (0, 0.1, 0)
            R.rotation_euler = (0, 1.3 + 0.15 * math.sin(2 * math.pi * 1.2 * t), 0.3)
        else:
            lt = t - s["t0"]
            L.rotation_euler = (0, -2.2 - 0.4 * math.sin(2 * math.pi * 1.6 * lt), 0)
            R.rotation_euler = (0, 2.2 + 0.4 * math.sin(2 * math.pi * 1.6 * lt + 1), 0)
        L.keyframe_insert("rotation_euler", frame=f); R.keyframe_insert("rotation_euler", frame=f)
        # Bubu hops and looks around
        bh_amp = 0.22 if name in ("greet", "bye") else 0.06
        ph = max(0, math.sin(2 * math.pi * 1.8 * t))
        bubu_body.location = (ux, uy, bh_amp * ph)
        bubu_body.rotation_euler = (0, -0.15 * ph, 0)
        bh.rotation_euler = (0.2 * math.sin(2 * math.pi * 0.4 * t), 0, 0.3 * math.sin(2 * math.pi * 0.25 * t))
        bubu_body.keyframe_insert("location", frame=f); bubu_body.keyframe_insert("rotation_euler", frame=f)
        bh.keyframe_insert("rotation_euler", frame=f)
        # cow nods, tail swishes
        cowhead.rotation_euler = (0, 0.12 * math.sin(2 * math.pi * 0.5 * t), 0.1 * math.sin(2 * math.pi * 0.3 * t))
        tail.rotation_euler = (0.5 * math.sin(2 * math.pi * 0.9 * t), 0, 0)
        cowhead.keyframe_insert("rotation_euler", frame=f); tail.keyframe_insert("rotation_euler", frame=f)
        # chalk letter pops in, stars orbit
        p = max(0.0, min(1.0, (t - le_t) / 0.35))
        e = 1 + 0.25 * math.sin(p * math.pi) if p < 1 else 1
        sc_ = (p * e) if p > 0 else 0.001
        letter.scale = (sc_, sc_, sc_); letter.keyframe_insert("scale", frame=f)
        for i, st in enumerate(stars):
            if p >= 1:
                a = t * 1.8 + i * 1.05
                st.location = (bx + math.cos(a) * 0.75, by - 0.12, 1.75 + math.sin(a * 1.3) * 0.55)
                r = 0.03 + 0.015 * math.sin(t * 7 + i)
                st.scale = (r, r, r)
            else:
                st.scale = (0, 0, 0)
            st.keyframe_insert("location", frame=f); st.keyframe_insert("scale", frame=f)
        # sunset for goodbye
        k = max(0.0, min(1.0, (t - sh["bye"]["t0"]) / 1.0))
        sun.data.color = (1.0, 0.96 - 0.25 * k, 0.88 - 0.45 * k); sun.data.keyframe_insert("color", frame=f)
        sun.data.energy = 2.6 - 0.6 * k; sun.data.keyframe_insert("energy", frame=f)
        sky_col.outputs[0].default_value = (0.35 + 0.6 * k, 0.62 - 0.1 * k, 1.0 - 0.5 * k, 1)
        sky_col.outputs[0].keyframe_insert("default_value", frame=f)
    return sc, nf


def render(voice, first, last, outdir, res, samples):
    import bpy
    sc, nf = build(voice, res, samples)
    os.makedirs(outdir, exist_ok=True)
    last = min(last, nf - 1)
    step = int(os.environ.get('STEP', '1'))
    for f in range(first, last + 1, step):
        sc.frame_set(f)
        sc.render.filepath = os.path.join(outdir, f"f{f:05d}.png")
        bpy.ops.render.render(write_still=True)
        print("frame", f, flush=True)


def mux(voice_name, framesdir, out):
    import soundfile as sf
    voice, shots, T, vo = timeline(voice_name)
    n = len(vo)
    bed, bsr = sf.read(os.path.join(ROOT, "assets", "music", "bed.wav"), dtype="float32")
    if bed.ndim > 1: bed = bed.mean(1)
    if bsr != sb.SR:
        bed = np.interp(np.arange(0, len(bed), bsr / sb.SR), np.arange(len(bed)), bed).astype(np.float32)
    mus = np.tile(bed, n // len(bed) + 1)[:n]
    env = np.convolve(np.abs(vo), np.ones(sb.SR // 5) / (sb.SR // 5), "same")
    duck = 1 - 0.65 * np.clip(env / (env.max() * 0.25 or 1), 0, 1)
    fade = np.minimum(1, np.minimum(np.arange(n) / sb.SR / 1.0, (n - np.arange(n)) / sb.SR / 1.5))
    mix = vo * 0.95 + mus * 0.16 * duck * fade
    mix = mix / (np.abs(mix).max() or 1) * 0.9
    wav = out[:-4] + ".wav"
    sf.write(wav, mix, sb.SR)
    lines = json.load(open(os.path.join(ROOT, "samples", "lines.json")))
    # subtitles burned in with the same cairo style, rendered as an overlay video
    import cairo
    sys.path.insert(0, os.path.dirname(__file__))
    import art
    subs = []
    for s in shots:
        for c, ct in s["cue_t"].items():
            if c != "le":
                subs.append((ct - 0.1, ct + len(voice[c]) / sb.SR + 0.35, c))
    frames = sorted(f for f in os.listdir(framesdir) if f.endswith(".png"))
    import cv2
    first = cv2.imread(os.path.join(framesdir, frames[0])); H, W = first.shape[:2]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    nf = len(frames)
    for i, fn in enumerate(frames):
        t = i / FPS
        img = cv2.imread(os.path.join(framesdir, fn))
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        cr.scale(W / 1920, H / 1080)
        for a0, a1, c in subs:
            if a0 <= t <= a1:
                al = min(1, (t - a0) / 0.2, (a1 - t) / 0.2)
                art.subtitle(cr, 1920, 1080, lines[c]["sub"], lines[c]["en"], alpha=al)
        img = sb.over(img, sb.surf_to_np(surf))
        if t < 0.4: img = (img * (t / 0.4)).astype(np.uint8)
        if t > T - 0.8: img = (img * max(0, (T - t) / 0.8)).astype(np.uint8)
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav)
    print("3D sample:", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":
        voice, first, last, outdir = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        res = (1920, 1080); samples = 24
        if "--res" in sys.argv:
            w, h = sys.argv[sys.argv.index("--res") + 1].split("x"); res = (int(w), int(h))
        if "--samples" in sys.argv:
            samples = int(sys.argv[sys.argv.index("--samples") + 1])
        render(voice, first, last, outdir, res, samples)
    elif cmd == "mux":
        mux(sys.argv[2], sys.argv[3], sys.argv[4])
