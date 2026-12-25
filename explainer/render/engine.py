import bpy, bmesh, sys, json, math, random, os
from math import radians, sin, cos, sqrt, atan2, pi
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT = argv[0]
RES = int(argv[1]) if len(argv) > 1 else 1080
SAMPLES = int(argv[2]) if len(argv) > 2 else 16
FSTART = int(argv[3]) if len(argv) > 3 else None
FEND = int(argv[4]) if len(argv) > 4 else None
FPS = 24
LEAD = 0.5
EP = os.environ["EP_DIR"]; OUT = os.environ.get("OUT_DIR", EP)
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
TIM = json.load(open(os.path.join(EP, "timing.json")))
R, L = 0.8, 2.6           # crank radius, rod length
HEAD_Z = 4.1
random.seed(7)

# ---------------- scene setup ----------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
FONT = bpy.data.fonts.load(os.path.join(FONTS, "NotoSansEthiopic-Bold-flat.ttf"))
sc.render.engine = 'BLENDER_EEVEE'
ee = sc.eevee
ee.taa_render_samples = SAMPLES
ee.use_bloom = True; ee.bloom_intensity = 0.06; ee.bloom_threshold = 0.9
ee.use_gtao = True; ee.use_ssr = False; ee.use_soft_shadows = False
ee.shadow_cube_size = '512'; ee.shadow_cascade_size = '1024'
sc.render.resolution_x = int(RES * 16 / 9); sc.render.resolution_y = RES
sc.render.fps = FPS
sc.render.image_settings.file_format = 'PNG'
try:
    sc.view_settings.view_transform = 'AgX'
except Exception:
    sc.view_settings.view_transform = 'Filmic'
try:
    sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.006, 0.007, 0.012, 1)

def mat(name, color, metallic=0.0, rough=0.5, emis=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = rough
    if emis:
        p.inputs["Emission Color"].default_value = (*emis, 1)
        p.inputs["Emission Strength"].default_value = estr
    return m

def emis_mat(name, color, strength, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*color, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.show_transparent_back = False
    return m, em, mx

M_BLOCK = mat("block", (0.075, 0.08, 0.09), 0.85, 0.38)
M_CUT = mat("cut", (0.32, 0.035, 0.025), 0.2, 0.5)
M_INNER = mat("inner", (0.12, 0.12, 0.13), 0.7, 0.5)
M_STEEL = mat("steel", (0.75, 0.76, 0.78), 1.0, 0.22)
M_ROD = mat("rod", (0.55, 0.56, 0.6), 1.0, 0.3)
M_VALVE = mat("valve", (0.85, 0.82, 0.7), 1.0, 0.25)
M_BRASS = mat("brass", (0.8, 0.55, 0.2), 1.0, 0.3)
M_INTAKE = mat("intakepipe", (0.12, 0.3, 0.75), 0.4, 0.35)
M_EXH = mat("exhpipe", (0.55, 0.25, 0.1), 0.9, 0.35)
M_CER = mat("ceramic", (0.92, 0.92, 0.9), 0.0, 0.3)
M_FLOOR = mat("floor", (0.02, 0.022, 0.026), 0.3, 0.25)
M_TEXT, _, _ = emis_mat("text", (1, 1, 1), 3.0)
M_LEAD, _, _ = emis_mat("lead", (1, 0.85, 0.4), 4.0)

def link(o):
    if o.name not in sc.collection.objects:
        for c in o.users_collection: c.objects.unlink(o)
        sc.collection.objects.link(o)
    return o

def cyl(name, r, z0, z1, x=0, y=0, m=None, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=z1 - z0, location=(x, y, (z0 + z1) / 2))
    o = bpy.context.object; o.name = name
    if m: o.data.materials.append(m)
    return o

def box(name, sx, sy, sz, loc, m=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(scale=True); o.name = name
    if m: o.data.materials.append(m)
    return o

def tube_between(name, a, b, r, m=None, verts=32):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.name = name
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    if m: o.data.materials.append(m)
    return o

def boolean(target, cutter, op='DIFFERENCE', transfer=True):
    md = target.modifiers.new("b_" + cutter.name, 'BOOLEAN'); md.object = cutter; md.operation = op
    md.solver = 'EXACT'
    if transfer:
        try: md.material_mode = 'TRANSFER'
        except Exception: pass
    cutter.hide_render = True; cutter.display_type = 'WIRE'; cutter.hide_viewport = True

def bevel(o, w=0.03, seg=2):
    md = o.modifiers.new("bev", 'BEVEL'); md.width = w; md.segments = seg; md.limit_method = 'ANGLE'

def key(o, path, f, idx=-1):
    o.keyframe_insert(path, frame=f, index=idx)

def pin_z(c):
    a = radians(c); return R * cos(a) + sqrt(L * L - (R * sin(a)) ** 2)

def lerp(a, b, t): return a + (b - a) * t
def lerp3(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

# ---------------- engine unit ----------------
def gas_state(c, diesel=False):
    """cycle angle 0..720 -> (rgb, strength, alpha, light_power)"""
    c = c % 720
    if c < 180:   # intake
        return (0.25, 0.55, 1.0), 1.2, 0.35, 0.0
    if c < 360:   # compression
        t = (c - 180) / 180
        if diesel:
            col = lerp3((0.3, 0.55, 1.0), (1.0, 0.25, 0.05), t ** 1.5)
            return col, lerp(1.2, 4.0, t ** 2), lerp(0.35, 0.55, t), lerp(0, 60, t ** 3)
        return lerp3((0.25, 0.55, 1.0), (0.45, 0.7, 1.0), t), lerp(1.2, 2.2, t), lerp(0.35, 0.5, t), 0.0
    if c < 540:   # power
        t = (c - 360) / 180
        k = math.exp(-t * 4.0)
        col = lerp3((1.0, 0.3, 0.05), (1.0, 0.8, 0.45), k)
        return col, lerp(3.0, 40.0, k), lerp(0.5, 0.85, k), 2500 * k + 40
    t = (c - 540) / 180   # exhaust
    return lerp3((0.45, 0.32, 0.25), (0.3, 0.28, 0.28), t), lerp(0.8, 0.3, t), lerp(0.45, 0.2, t), 0.0

def build_unit(idx, y0=0.0, offset=0.0, cut_axis='y', diesel=False, rotator=None, span=2.0, labels_side=None):
    u = {"offset": offset, "diesel": diesel, "y0": y0}
    # cutter for the cutaway
    if cut_axis == 'y':
        cut = box(f"slice{idx}", 12, 6, 14, (0, y0 - 3, 2), M_CUT)
    else:
        cut = box(f"slice{idx}", 6, span, 14, (-3, y0, 2), M_CUT)
    blk = box(f"block{idx}", 2.4, span, 2.9, (0, y0, 1.2 + 2.9 / 2), M_BLOCK)
    bore = cyl(f"bore{idx}", 0.82, 1.0, 4.2, 0, y0, M_INNER)
    boolean(blk, bore); boolean(blk, cut); bevel(blk, 0.02)
    cc = box(f"case{idx}", 3.0, span, 2.7, (0, y0, -1.5 + 2.7 / 2), M_BLOCK)
    hol = box(f"hol{idx}", 2.6, span - 0.3 if cut_axis == 'y' else span + 0.2, 2.5, (0, y0, -1.3 + 2.5 / 2 + 0.06), M_INNER)
    boolean(cc, hol); boolean(cc, cut)
    head = box(f"head{idx}", 2.4, span, 0.85, (0, y0, HEAD_Z + 0.425), M_BLOCK)
    pi_ = tube_between(f"pin_{idx}", (-0.38, y0, HEAD_Z - 0.05), (-1.6, y0, HEAD_Z + 0.75), 0.23, M_INNER)
    pe = tube_between(f"pex{idx}", (0.38, y0, HEAD_Z - 0.05), (1.6, y0, HEAD_Z + 0.75), 0.23, M_INNER)
    boolean(head, pi_); boolean(head, pe); boolean(head, cut); bevel(head, 0.02)
    tube_between(f"ipipe{idx}", (-1.15, y0, HEAD_Z + 0.5), (-2.4, y0, HEAD_Z + 1.25), 0.26, M_INTAKE)
    tube_between(f"epipe{idx}", (1.15, y0, HEAD_Z + 0.5), (2.4, y0, HEAD_Z + 1.25), 0.26, M_EXH)
    # valves
    for side, nm in ((-1, "iv"), (1, "ev")):
        d = cyl(f"{nm}{idx}", 0.27, -0.03, 0.03, 0, 0, M_VALVE)
        st = cyl(f"{nm}s{idx}", 0.05, 0.0, 1.1, 0, 0, M_VALVE, 16)
        st.select_set(True); d.select_set(True); bpy.context.view_layer.objects.active = d; bpy.ops.object.join()
        d.location = (side * 0.38, y0, HEAD_Z - 0.03); bevel(d, 0.01)
        u[nm] = d
    # spark plug / injector
    if not diesel:
        cyl(f"thr{idx}", 0.1, HEAD_Z, HEAD_Z + 0.7, 0, y0, M_STEEL, 24)
        cyl(f"hex{idx}", 0.2, HEAD_Z + 0.7, HEAD_Z + 0.95, 0, y0, M_STEEL, 6)
        cyl(f"cer{idx}", 0.13, HEAD_Z + 0.95, HEAD_Z + 1.6, 0, y0, M_CER, 24)
        cyl(f"cap{idx}", 0.07, HEAD_Z + 1.6, HEAD_Z + 1.8, 0, y0, M_STEEL, 16)
        sm, _, _ = emis_mat(f"spark{idx}", (0.6, 0.8, 1.0), 80.0)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.11, subdivisions=3, location=(0, y0, HEAD_Z - 0.06))
        sp = bpy.context.object; sp.data.materials.append(sm); u["spark"] = sp
    else:
        cyl(f"inj{idx}", 0.09, HEAD_Z - 0.05, HEAD_Z + 0.9, 0, y0, M_STEEL, 24)
        cyl(f"injb{idx}", 0.2, HEAD_Z + 0.9, HEAD_Z + 1.7, 0, y0, M_BRASS, 24)
        tube_between(f"line{idx}", (0, y0, HEAD_Z + 1.5), (0.9, y0, HEAD_Z + 1.9), 0.05, M_STEEL)
        sm, _, _ = emis_mat(f"spray{idx}", (1.0, 0.9, 0.5), 6.0, 0.7)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.0, radius2=0.55, depth=0.55, location=(0, y0, HEAD_Z - 0.32))
        sp = bpy.context.object; sp.rotation_euler = (pi, 0, 0); sp.data.materials.append(sm); u["spark"] = sp
    # piston
    p = cyl(f"piston{idx}", 0.79, -0.45, 0.45, 0, 0, M_STEEL)
    rgs = [cyl(f"ring{idx}{k}", 0.795, 0.22 - k * 0.12, 0.26 - k * 0.12, 0, 0, M_INNER) for k in range(3)]
    for rg in rgs: rg.select_set(True)
    p.select_set(True); bpy.context.view_layer.objects.active = p; bpy.ops.object.join(); bevel(p, 0.03)
    u["piston"] = p
    # gas charge (origin at bottom)
    gm, gem, gmx = emis_mat(f"gas{idx}", (0.25, 0.55, 1.0), 1.0, 0.35)
    g = cyl(f"gas{idx}", 0.77, 0, 1, 0, 0, gm)
    bpy.context.scene.cursor.location = (0, 0, 0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
    g.location = (0, y0, 3.9); u.update(gas=g, gem=gem, gmx=gmx)
    bpy.ops.object.light_add(type='POINT', location=(0, y0, 3.7)); lt = bpy.context.object
    lt.data.color = (1.0, 0.6, 0.25); lt.data.shadow_soft_size = 0.3; lt.data.use_shadow = False; lt.data.energy = 0; u["light"] = lt
    # connecting rod (origin at crank end, along +z)
    rodm = box(f"rod{idx}", 0.24, 0.2, L, (0, 0, L / 2), M_ROD)
    be = cyl(f"bigend{idx}", 0.3, -0.12, 0.12, 0, 0, M_ROD); be.rotation_euler = (pi / 2, 0, 0)
    se = cyl(f"smallend{idx}", 0.19, -0.1, 0.1, 0, 0, M_ROD); se.rotation_euler = (pi / 2, 0, 0); se.location = (0, 0, L)
    for o in (be, se): o.select_set(True)
    rodm.select_set(True); bpy.context.view_layer.objects.active = rodm; bpy.ops.object.join(); bevel(rodm, 0.02)
    bpy.context.scene.cursor.location = (0, 0, 0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
    rodm.location = (0, y0, 0); u["rod"] = rodm
    wp = cyl(f"wpin{idx}", 0.12, -0.42, 0.42, 0, 0, M_STEEL); wp.rotation_euler = (pi / 2, 0, 0); u["wpin"] = wp
    # crank web on rotator
    pr = bpy.data.objects.new(f"pinrot{idx}", None); link(pr)
    pr.parent = rotator; pr.location = (0, y0, 0); pr.rotation_euler = (0, -radians(offset), 0)
    cp = cyl(f"cpin{idx}", 0.18, -0.35, 0.35, 0, 0, M_STEEL); cp.rotation_euler = (pi / 2, 0, 0); cp.location = (0, 0, R)
    webs = []
    for s in (-1, 1):
        w = box(f"web{idx}{s}", 0.55, 0.12, 1.4, (0, s * 0.3, 0.25), M_STEEL); bevel(w, 0.04, 3); webs.append(w)
        cw = cyl(f"cw{idx}{s}", 0.75, -0.06, 0.06, 0, 0, M_STEEL); cw.rotation_euler = (pi / 2, 0, 0); cw.location = (0, s * 0.3, -0.25)
        cw.scale = (1, 0.55, 1); webs.append(cw)
    for o in [cp] + webs: o.parent = pr
    return u

def pose_unit(u, theta, f):
    c = (theta - u["offset"]) % 720
    ca = c % 360
    zp = pin_z(ca)
    y0 = u["y0"]
    p = u["piston"]; p.location = (0, y0, zp + 0.05); key(p, "location", f)
    u["wpin"].location = (0, y0, zp); key(u["wpin"], "location", f)
    cpx, cpz = R * sin(radians(ca)), R * cos(radians(ca))
    rod = u["rod"]; rod.location = (cpx, y0, cpz); rod.rotation_euler = (0, atan2(-cpx, zp - cpz), 0)
    key(rod, "location", f); key(rod, "rotation_euler", f)
    top = zp + 0.5
    g = u["gas"]; g.location = (0, y0, top); g.scale = (1, 1, max(0.001, HEAD_Z - top))
    key(g, "location", f); key(g, "scale", f)
    col, st, al, lp = gas_state(c, u["diesel"])
    u["gem"].inputs[0].default_value = (*col, 1); u["gem"].inputs[0].keyframe_insert("default_value", frame=f)
    u["gem"].inputs[1].default_value = st; u["gem"].inputs[1].keyframe_insert("default_value", frame=f)
    u["gmx"].inputs[0].default_value = al; u["gmx"].inputs[0].keyframe_insert("default_value", frame=f)
    u["light"].data.energy = lp; u["light"].data.keyframe_insert("energy", frame=f)
    u["light"].location = (0, y0, (top + HEAD_Z) / 2); key(u["light"], "location", f)
    il = 0.24 * sin(pi * c / 180) if c < 180 else 0.0
    el = 0.24 * sin(pi * (c - 540) / 180) if c >= 540 else 0.0
    u["iv"].location.z = HEAD_Z - 0.03 - il; key(u["iv"], "location", f)
    u["ev"].location.z = HEAD_Z - 0.03 - el; key(u["ev"], "location", f)
    if u["diesel"]:
        s = 1.0 if 352 <= c < 380 else 0.0
    else:
        s = 1.0 if 356 <= c < 372 else 0.0
    u["spark"].scale = (s, s, s); key(u["spark"], "scale", f)
    return c

# ---------------- helpers: lights, camera, labels ----------------
def area(loc, rot, energy, color, size):
    bpy.ops.object.light_add(type='AREA', location=loc, rotation=rot)
    l = bpy.context.object; l.data.energy = energy; l.data.color = color; l.data.size = size
    return l

def studio():
    area((-6, -6, 8), (radians(50), 0, radians(-40)), 1500, (1.0, 0.88, 0.75), 5)
    area((7, 4, 6), (radians(-60), 0, radians(130)), 900, (0.5, 0.7, 1.0), 4)
    fl = area((2, -9, 1), (radians(95), 0, radians(10)), 250, (0.9, 0.9, 1.0), 6); fl.data.use_shadow = False
    pl = box("floor", 80, 80, 0.1, (0, 0, -1.55), M_FLOOR)

CAM_T = None
def camera(lens=35):
    global CAM_T
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; cam = bpy.data.objects.new("cam", cd); link(cam); sc.camera = cam
    t = bpy.data.objects.new("camT", None); link(t); CAM_T = t
    c = cam.constraints.new('TRACK_TO'); c.target = t; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    cd.dof.use_dof = True; cd.dof.focus_object = t; cd.dof.aperture_fstop = 5.6
    return cam

def cam_key(cam, f, loc, tgt):
    cam.location = loc; key(cam, "location", f)
    CAM_T.location = tgt; key(CAM_T, "location", f)

def text(body, loc, size=0.25, align='CENTER', appear=None, m=None, face_cam=True):
    cu = bpy.data.curves.new("t_" + body[:8], 'FONT'); cu.body = body; cu.font = FONT; cu.size = size
    cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = 0.0
    o = bpy.data.objects.new("t_" + body[:8], cu); link(o); o.location = loc
    o.data.materials.append(m or M_TEXT)
    if face_cam:
        c = o.constraints.new('TRACK_TO'); c.target = sc.camera; c.track_axis = 'TRACK_Z'; c.up_axis = 'UP_Y'
    else:
        o.rotation_euler = (pi / 2, 0, 0)
    if appear is not None:
        o.scale = (0, 0, 0); key(o, "scale", appear)
        o.scale = (1.08, 1.08, 1.08); key(o, "scale", appear + 5)
        o.scale = (1, 1, 1); key(o, "scale", appear + 8)
    return o

def leader(a, b, appear):
    cu = bpy.data.curves.new("ld", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.014
    sp = cu.splines.new('POLY'); sp.points.add(1)
    sp.points[0].co = (*a, 1); sp.points[1].co = (*b, 1)
    o = bpy.data.objects.new("ld", cu); link(o); o.data.materials.append(M_LEAD)
    cu.bevel_factor_end = 0.0; cu.keyframe_insert("bevel_factor_end", frame=appear)
    cu.bevel_factor_end = 1.0; cu.keyframe_insert("bevel_factor_end", frame=appear + 9)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, location=b); d = bpy.context.object
    d.data.materials.append(M_LEAD); d.scale = (0, 0, 0); key(d, "scale", appear + 8); d.scale = (1, 1, 1); key(d, "scale", appear + 11)
    return o

def label(body, tloc, target, appear, side):
    tloc = Vector(tloc); size = 0.24
    if side == 'L':
        text(body, tloc, size, 'RIGHT', appear, face_cam=False); a = tloc + Vector((0.12, 0, 0.0))
    else:
        text(body, tloc, size, 'LEFT', appear, face_cam=False); a = tloc + Vector((-0.12, 0, 0.0))
    leader(tuple(a), target, appear + 2)

def sent_starts(name):
    t = LEAD; out = []
    for d in TIM[name]["sent_durs"]:
        out.append(t); t += d
    return out

def F(t): return int(round(t * FPS)) + 1

# ---------------- shots ----------------
events = []
dur = TIM[SHOT]["total"] + LEAD + 0.4 if SHOT in TIM else 6.0
NF = int(math.ceil(dur * FPS))
sc.frame_start = 1; sc.frame_end = NF
rot = bpy.data.objects.new("rotator", None); link(rot)
studio(); cam = camera()

def drive(units, theta_fn):
    prev = None
    for f in range(1, NF + 1):
        t = (f - 1) / FPS
        th = theta_fn(t)
        rot.rotation_euler = (0, radians(th), 0); key(rot, "rotation_euler", f)
        for u in units:
            c = pose_unit(u, th, f)
            if prev is not None:
                cprev = (prev - u["offset"]) % 720
                if cprev < 360 <= c or (cprev > c and c >= 0 and cprev < 360 + 720 and False):
                    events.append([t, u["y0"]])
        prev = th
    for fc in (rot.animation_data.action.fcurves if rot.animation_data else []):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

def single(diesel=False):
    u = build_unit(0, 0.0, 0.0, 'y', diesel, rot)
    j = cyl("journal", 0.25, -1.25, 1.25, 0, 0, M_STEEL); j.rotation_euler = (pi / 2, 0, 0)
    return [u]

S = sent_starts(SHOT) if SHOT in TIM else [0]

if SHOT == "hook":
    us = single()
    drive(us, lambda t: 200 + t * 420)
    for f, a, h, d in ((1, -128, 5.5, 14.5), (NF, -66, 3.4, 12.5)):
        cam_key(cam, f, (d * cos(radians(a)), d * sin(radians(a)), h), (0, 0, 2.2))

elif SHOT == "parts":
    us = single()
    drive(us, lambda t: 30 + t * 2.0)
    cam_key(cam, 1, (0.0, -14.0, 2.9), (0, 0, 2.5)); cam_key(cam, NF, (0.3, -12.8, 3.0), (0, 0, 2.6))
    D = TIM["parts"]["sent_durs"]
    def P(i, frac): return F(S[i] + D[i] * frac)
    label("ሲሊንደር", (-3.0, -1.2, 2.8), (-0.95, -0.02, 2.6), P(1, 0.02), 'L')
    label("ፒስተን", (2.9, -1.2, 3.3), (0.45, -0.66, 3.2), P(1, 0.30), 'R')
    label("ኮኔክቲንግ ሮድ", (2.9, -1.2, 1.9), (0.3, -0.12, 1.85), P(1, 0.62), 'R')
    label("ክራንክሻፍት", (2.9, -1.2, 0.3), (0.35, -0.38, 0.0), P(1, 0.85), 'R')
    label("የመግቢያ ቫልቭ", (-2.9, -1.2, 4.75), (-0.45, -0.12, 4.0), P(2, 0.05), 'L')
    label("የመውጫ ቫልቭ", (2.9, -1.2, 4.75), (0.45, -0.12, 4.0), P(2, 0.30), 'R')
    label("ስፓርክ ፕላግ", (-1.9, -1.2, 5.55), (-0.12, -0.13, 5.3), P(2, 0.62), 'L')

elif SHOT in ("intake", "compression", "power", "exhaust"):
    base = {"intake": 0, "compression": 180, "power": 360, "exhaust": 540}[SHOT]
    t0 = S[1]
    if SHOT == "power":
        t1 = S[2]
        def th(t):
            if t < t0: return base - 6
            if t < t1: return base - 6 + 186 * smooth((t - t0) / (t1 - t0)) ** 0.6
            return base + 180 + (t - t1) * 300
    else:
        t1 = dur - 0.6
        def th(t):
            if t < t0: return base + 1
            return base + 1 + 178 * smooth((t - t0) / (t1 - t0))
    us = single(); drive(us, th)
    cam_key(cam, 1, (1.2, -9.6, 3.6), (0, 0, 3.0)); cam_key(cam, NF, (0.5, -8.6, 3.4), (0, 0, 3.1))

elif SHOT == "crank":
    us = single(); drive(us, lambda t: t * 130)
    cam_key(cam, 1, (2.6, -7.8, 0.6), (0, 0, 1.0)); cam_key(cam, NF, (-1.8, -7.2, 1.2), (0, 0, 1.2))

elif SHOT == "multi":
    offs = [0, 540, 180, 360]   # cylinders 1..4, firing order 1-3-4-2
    us = [build_unit(i, -3.0 + i * 2.0, offs[i], 'x', False, rot) for i in range(4)]
    cyl("journal", 0.25, -4.3, 4.3, 0, 0, M_STEEL).rotation_euler = (pi / 2, 0, 0)
    drive(us, lambda t: 40 + 120 * t + 22 * t * t)
    cam_key(cam, 1, (-10.5, -9.0, 6.5), (0, 0, 1.8)); cam_key(cam, NF, (-9.0, -6.5, 4.8), (0, 0, 1.8))
    cam.data.lens = 32

elif SHOT == "addis":
    sc.camera.data.lens = 40
    M_GLASS, _, _ = emis_mat("glass", (0.6, 0.8, 1.0), 0.15, 0.12)
    M_AIR, _, _ = emis_mat("air", (0.45, 0.8, 1.0), 6.0)
    M_BAR1 = mat("bar1", (0.2, 0.6, 1.0), 0, 0.4, (0.2, 0.6, 1.0), 2.0)
    M_BAR2 = mat("bar2", (1.0, 0.55, 0.1), 0, 0.4, (1.0, 0.55, 0.1), 2.0)
    for xi, n, nm in ((-2.3, 160, "SEA LEVEL"), (2.3, 127, "ADDIS ABABA")):
        g = cyl("glass" + nm, 1.05, 0.0, 3.2, xi, 0, M_GLASS)
        cyl("base" + nm, 1.12, -0.25, 0.0, xi, 0, M_STEEL); cyl("cap" + nm, 1.12, 3.2, 3.35, xi, 0, M_STEEL)
        for k in range(n):
            bpy.ops.mesh.primitive_ico_sphere_add(radius=0.07, subdivisions=1, location=(xi, 0, 1.0))
            o = bpy.context.object; o.data.materials.append(M_AIR)
            for f in range(1, NF + 1, 14):
                a = random.uniform(0, 2 * pi); r = 0.92 * sqrt(random.random())
                o.location = (xi + r * cos(a), r * sin(a), random.uniform(0.12, 3.05)); key(o, "location", f)
    a0 = F(S[1]) + 6
    text("ባሕር ጠለል", (-2.3, 0, 4.1), 0.32, 'CENTER', 8)
    text("አዲስ አበባ", (2.3, 0, 4.1), 0.32, 'CENTER', 8)
    text("2,350 ሜትር ገደማ ከፍታ", (2.3, 0, 3.7), 0.2, 'CENTER', a0)
    text("100% አየር", (-2.3, 0, -0.75), 0.26, 'CENTER', a0 + 40)
    text("79% ገደማ አየር", (2.3, 0, -0.75), 0.26, 'CENTER', a0 + 52)
    b0 = F(S[3]) + 4
    for xi, h, m_, nm in ((-4.3, 1.0, M_BAR1, "100% ኃይል"), (4.3, 0.8, M_BAR2, "80% ገደማ\nኃይል")):
        b = box("bar" + nm, 0.8, 0.5, 1.0, (xi, 0, 0.0), m_)
        b.data.vertices.foreach_set("co", [c for v in b.data.vertices for c in (v.co.x, v.co.y, v.co.z + 0.5)])
        b.scale = (1, 1, 0.001); key(b, "scale", b0); b.scale = (1, 1, 2.9 * h); key(b, "scale", b0 + 30)
        text(nm, (xi, 0, 2.9 * h + 0.45), 0.22, 'CENTER', b0 + 30)
    cam_key(cam, 1, (0, -13.5, 2.4), (0, 0, 1.6)); cam_key(cam, F(S[3]) - 6, (0, -12.2, 2.3), (0, 0, 1.6))
    cam_key(cam, NF, (0, -12.8, 2.4), (0, 0, 1.6))

elif SHOT == "diesel":
    us = single(diesel=True)
    t2 = S[2]; t3 = dur - 0.5
    def th(t):
        if t < t2: return (t2 - t) * -230 + 180
        k = (t - t2) / (t3 - t2)
        if k < 0.72: return 180 + 180 * smooth(k / 0.72)
        return 360 + 140 * ((k - 0.72) / 0.28)
    drive(us, th)
    label("የነዳጅ መርጫ", (-2.0, -1.2, 5.6), (-0.15, -0.15, 5.3), F(S[1]) + 10, 'L')
    cam_key(cam, 1, (-2.5, -13.0, 3.2), (0, 0, 2.6)); cam_key(cam, F(t2), (0.8, -9.6, 3.6), (0, 0, 3.3))
    cam_key(cam, NF, (0.6, -8.6, 3.7), (0, 0, 3.4))

elif SHOT == "outro":
    us = single(); drive(us, lambda t: 100 + t * 360)
    for f, a, d, h in ((1, -95, 9.0, 3.4), (NF, -68, 16.0, 4.6)):
        cam_key(cam, f, (d * cos(radians(a)), d * sin(radians(a)), h), (0, 0, 2.2))

# smooth camera keys
for o in (cam, CAM_T):
    if o.animation_data:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'AUTO'

# power-stroke events for sound effects
ev = []
for u in (us if 'us' in dir() else []):
    pass
json.dump({"frames": NF, "events": events}, open(f"{OUT}/ev_{SHOT}.json", "w"))
sc.frame_start = FSTART or 1; sc.frame_end = FEND or NF
sc.render.filepath = f"{OUT}/frames/{SHOT}/f_"
import os
if os.environ.get("STILL"):
    sc.frame_set(int(os.environ["STILL"])); sc.render.filepath = f"{OUT}/still_{SHOT}.png"
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
