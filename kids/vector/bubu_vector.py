"""Chombe Kids vector-cartoon test: the opening of "Bubu and the kite", drawn entirely with code (pycairo).
Every character is a rig of vector shapes, so Bubu, Abeba, Dawit and Yonas look identical in every shot.
Usage: bubu_vector.py <out.mp4> [voice dir]   (renders 1920x1080, 24 fps; Amharic captions and voice added by ffmpeg)"""
import cairo, math, subprocess, sys, json, os, time
W, H, FPS = 1920, 1080, 24
GROUND = 860
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def C(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
INK = C('3B2314')
def paint(ctx, col, lw=4.0, stroke=True):
    ctx.set_source_rgba(*(C(col) if isinstance(col, str) else col))
    if stroke:
        ctx.fill_preserve(); ctx.set_source_rgba(*INK); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()
def ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2); ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def limb(ctx, pts, col, w):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, lw in ((INK, w + 8), (C(col), w)):
        ctx.move_to(*pts[0])
        if len(pts) == 3: ctx.curve_to(pts[1][0], pts[1][1], pts[1][0], pts[1][1], pts[2][0], pts[2][1])
        else:
            for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgba(*c); ctx.set_line_width(lw); ctx.stroke()
def shadow(ctx, x, y, rx):
    ell(ctx, x, y, rx, rx * 0.16); ctx.set_source_rgba(0.2, 0.12, 0.05, 0.18); ctx.fill()
def blink_at(t, seed):  # natural blinks every ~3 s
    p = (t + seed * 1.37) % 3.1
    return 1.0 - abs(p - 0.08) / 0.08 if p < 0.16 else 0.0

# ---------------------------------------------------------------- characters
def eye(ctx, x, y, rx, ry, blink, look, lw):
    e = max(0.08, 1 - blink)
    ell(ctx, x, y, rx, ry * e); paint(ctx, 'FFFFFF', lw)
    if e > 0.3:
        ctx.save(); ell(ctx, x, y, rx, ry * e); ctx.clip()
        px, py = x + look[0] * rx * 0.35, y + look[1] * ry * 0.3
        ell(ctx, px, py, rx * 0.62, ry * 0.62); paint(ctx, '2A1A10', 0, False)
        ell(ctx, px + rx * 0.22, py - ry * 0.25, rx * 0.2, ry * 0.2); paint(ctx, 'FFFFFF', 0, False)
        ctx.restore()

def goat(ctx, x, y, s, t, facing=1, phase=None, blink=0.0, look=(0.4, 0), mouth='smile', tilt=0.0, hop=0.0,
         brow=0.0, string_in_mouth=False, eyes=1.0, stride=0.5, tongue=False):
    """Bubu: a caramel goat with a red-and-green scarf. Origin at his feet. Returns his mouth point."""
    shadow(ctx, x, y, 95 * s * max(0.6, 1 - hop / 200))
    ctx.save(); ctx.translate(x, y - hop); ctx.scale(s * facing, s)
    CA, LI, DK, HO = 'C98A4B', 'F0CC9C', 'A2662F', '4A2E1A'
    lw = 4.0
    ph = phase if phase is not None else 0.0
    amp = stride if phase is not None else 0.0
    def leg(px, p, far):
        ctx.save(); ctx.translate(px, -78); ctx.rotate(math.sin(p) * amp)
        rrect(ctx, -10, 0, 20, 66, 10); paint(ctx, DK if far else CA, lw)
        rrect(ctx, -11, 56, 22, 16, 6); paint(ctx, HO, lw)
        ctx.restore()
    # tail
    ctx.save(); ctx.translate(-82, -132); ctx.rotate(-0.7 + math.sin(t * 14) * 0.35)
    ell(ctx, 0, -14, 10, 20); paint(ctx, LI, lw); ctx.restore()
    leg(-55, ph + math.pi, True); leg(50, ph, True)
    ell(ctx, 0, -108, 90, 52); paint(ctx, CA, lw)
    ell(ctx, 8, -84, 62, 24); paint(ctx, LI, 0, False)
    ell(ctx, -30, -128, 30, 12, -0.2); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    leg(-38, ph, False); leg(64, ph + math.pi, False)
    # neck
    ctx.save(); ctx.translate(60, -132); ctx.rotate(-0.45 + tilt * 0.3)
    rrect(ctx, -24, -70, 48, 82, 24); paint(ctx, CA, lw); ctx.restore()
    # head group
    hx, hy = 88, -205
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
    # horns
    for dx, a in ((-18, -0.5), (6, -0.25)):
        ctx.save(); ctx.translate(dx, -34); ctx.rotate(a)
        ctx.move_to(-7, 0); ctx.curve_to(-10, -30, 5, -46, 18, -44); ctx.curve_to(6, -36, 4, -18, 7, 0); ctx.close_path()
        paint(ctx, 'F3E3C2', 3.5); ctx.restore()
    # far ear
    ell(ctx, -40, -10, 30, 13, 0.55 + math.sin(t * 3) * 0.05); paint(ctx, DK, lw)
    # head and snout
    ell(ctx, 0, 0, 50, 44); paint(ctx, CA, lw)
    ell(ctx, 40, 16, 32, 26, 0.15); paint(ctx, LI, lw)
    ell(ctx, 60, 8, 5, 4); paint(ctx, HO, 0, False)
    # tuft
    for i, (dx, r) in enumerate(((-14, 12), (-2, 14), (10, 11))):
        ell(ctx, dx, -42 - (i % 2) * 4, r, r * 0.9); paint(ctx, LI, 3)
    # eyes
    eye(ctx, 2 - (eyes - 1) * 6, -8 - (eyes - 1) * 10, 13 * eyes, 17 * eyes, blink, look, 3.5)
    eye(ctx, 24 + (eyes - 1) * 8, -6 - (eyes - 1) * 10, 11 * eyes, 15 * eyes, blink, look, 3.5)
    if brow:
        ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-10, -30 - brow * 4); ctx.line_to(12, -26 + brow * 6); ctx.stroke()
        ctx.move_to(16, -24 + brow * 6); ctx.line_to(34, -30 - brow * 2); ctx.stroke()
    # mouth
    ctx.set_source_rgba(*INK); ctx.set_line_width(4)
    if mouth == 'open':
        ell(ctx, 44, 30, 11, 9); paint(ctx, '7A2E22', 3.5); ell(ctx, 44, 35, 6, 3); paint(ctx, 'E06A6A', 0, False)
    elif mouth == 'grin':
        ctx.move_to(24, 24); ctx.curve_to(34, 44, 56, 42, 66, 22); ctx.close_path(); paint(ctx, '7A2E22', 3.5)
        ctx.move_to(30, 28); ctx.line_to(60, 26); ctx.line_to(56, 32); ctx.line_to(33, 33); ctx.close_path(); paint(ctx, 'FFFFFF', 0, False)
    else:
        ctx.move_to(30, 28); ctx.curve_to(38, 38, 52, 38, 60, 26); ctx.stroke()
    if tongue:
        ell(ctx, 58, 34, 12, 7, 0.5); paint(ctx, 'E06A6A', 3)
    # near ear (floppy, flaps with hops)
    ell(ctx, -30, 2, 32, 14, 0.9 + math.sin(t * 9) * 0.08 * (1 if hop else 0.3)); paint(ctx, CA, lw)
    ell(ctx, -30, 2, 22, 7, 0.9); paint(ctx, 'E8A48C', 0, False)
    ctx.restore()
    # scarf: red band with a green stripe, the loose end flutters
    ctx.save(); ctx.translate(64, -150); ctx.rotate(-0.45)
    rrect(ctx, -30, -12, 60, 26, 12); paint(ctx, 'D8342E', lw)
    rrect(ctx, -30, -2, 60, 7, 3); paint(ctx, '2E9B4A', 0, False)
    ctx.restore()
    ctx.move_to(44, -142)
    pts = []
    for i in range(7):
        u = i / 6; pts.append((44 - 70 * u, -142 + 20 * u + math.sin(t * 11 - u * 5) * 9 * u))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    for p in reversed(pts): ctx.line_to(p[0] + 4, p[1] + 18)
    ctx.close_path(); paint(ctx, 'D8342E', lw)
    ctx.restore()
    mx, my = hx + 44, hy + 30
    return (x + mx * s * facing, y - hop + my * s)

KIDS = {
    'abeba': dict(skin='7A4A2A', hair='puffs', top='FFFFFF', dress=True, trim=('2E9B4A', 'F2C230', 'D8342E'), shoe='D8342E'),
    'dawit': dict(skin='6A3C1E', hair='curly', top='F07A2A', dress=False, shorts='3E6FB8', shoe='FFFFFF'),
    'yonas': dict(skin='8C5630', hair='short', top='3FA55A', stripe='FFFFFF', dress=False, shorts='C9A46A', shoe='3E6FB8'),
}
def kid(ctx, who, x, y, s, t, phase=None, arms=(0.15, 0.15), blink=0.0, look=(0, 0), mouth='smile'):
    """A child in flat vector style, front view. arms: angle of (left, right) arm from straight down (radians,
    outward positive). Returns (left hand, right hand) points."""
    k = KIDS[who]; lw = 4.0
    bob = abs(math.sin(phase)) * 7 if phase is not None else 0.0
    shadow(ctx, x, y, 70 * s)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ph = phase if phase is not None else 0.0
    liftL = max(0.0, math.sin(ph)) * 22 if phase is not None else 0
    liftR = max(0.0, -math.sin(ph)) * 22 if phase is not None else 0
    for dx, lift in ((-20, liftL), (20, liftR)):
        limb(ctx, [(dx, -112 - bob), (dx, -14 - lift)], k['skin'], 18)
        ell(ctx, dx + (4 if dx > 0 else -4), -8 - lift, 20, 11); paint(ctx, k['shoe'], lw)
    ctx.translate(0, -bob)
    shL, shR = (-40, -208), (40, -208)
    def arm(sh, a, side):
        L = 86; hx, hy = sh[0] + side * math.sin(a) * L, sh[1] + math.cos(a) * L
        ex, ey = sh[0] + side * math.sin(a * 0.7) * L * 0.5, sh[1] + math.cos(a * 0.7) * L * 0.5
        limb(ctx, [sh, (ex, ey), (hx, hy)], k['skin'], 17)
        ell(ctx, hx, hy, 12, 12); paint(ctx, k['skin'], 3.5)
        return hx, hy
    # arms behind body when hanging, drawn first
    if k['dress']:
        ctx.move_to(-38, -220); ctx.line_to(38, -220); ctx.line_to(64, -96); ctx.line_to(-64, -96); ctx.close_path(); paint(ctx, k['top'], lw)
        for i, c in enumerate(k['trim']):
            ctx.move_to(-60 + i * 1.2, -122 + i * 8); ctx.line_to(60 - i * 1.2, -122 + i * 8); ctx.line_to(61, -116 + i * 8); ctx.line_to(-61, -116 + i * 8); ctx.close_path(); paint(ctx, c, 0, False)
        for i, c in enumerate(k['trim']):
            rrect(ctx, -4 + (i - 1) * 7, -218, 6, 60, 3); paint(ctx, c, 0, False)
    else:
        rrect(ctx, -30, -150, 60, 48, 10); paint(ctx, k['shorts'], lw)
        rrect(ctx, -40, -222, 80, 86, 18); paint(ctx, k['top'], lw)
        if k.get('stripe'):
            for yy in (-196, -172, -150):
                rrect(ctx, -39, yy, 78, 8, 3); paint(ctx, k['stripe'], 0, False)
    hands = (arm(shL, arms[0], -1), arm(shR, arms[1], 1))
    # head
    hx, hy = 0, -284
    if k['hair'] == 'puffs':
        for dx in (-60, 60):
            ell(ctx, dx, hy - 30, 34, 34); paint(ctx, '24160E', lw)
            ell(ctx, dx * 0.82, hy - 52, 13, 9, 0.4 if dx > 0 else -0.4); paint(ctx, 'F2C230', 3)
    ell(ctx, -60, hy + 6, 11, 14); paint(ctx, k['skin'], lw); ell(ctx, 60, hy + 6, 11, 14); paint(ctx, k['skin'], lw)
    ell(ctx, hx, hy, 62, 60); paint(ctx, k['skin'], lw)
    if k['hair'] == 'puffs':
        ctx.move_to(-60, hy - 8); ctx.curve_to(-58, hy - 78, 58, hy - 78, 60, hy - 8); ctx.curve_to(30, hy - 40, -30, hy - 40, -60, hy - 8); paint(ctx, '24160E', lw)
    elif k['hair'] == 'curly':
        for i in range(11):
            a = math.pi + i * math.pi / 10; ell(ctx, 56 * math.cos(a), hy - 10 + 52 * math.sin(a), 17, 16); paint(ctx, '1E120A', 3)
    else:
        ctx.move_to(-61, hy - 4); ctx.curve_to(-60, hy - 74, 60, hy - 74, 61, hy - 4); ctx.curve_to(36, hy - 36, -36, hy - 30, -61, hy - 4); paint(ctx, '1E120A', lw)
    eye(ctx, -22, hy + 4, 12, 15, blink, look, 3.5); eye(ctx, 22, hy + 4, 12, 15, blink, look, 3.5)
    for dx in (-36, 36):
        ell(ctx, dx, hy + 28, 10, 6); ctx.set_source_rgba(0.95, 0.45, 0.45, 0.45); ctx.fill()
    ctx.set_source_rgba(*INK); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if mouth == 'open':
        ell(ctx, 0, hy + 34, 10, 12); paint(ctx, '7A2E22', 3.5)
    elif mouth == 'big':
        ctx.move_to(-20, hy + 26); ctx.curve_to(-12, hy + 50, 12, hy + 50, 20, hy + 26); ctx.close_path(); paint(ctx, '7A2E22', 3.5)
    else:
        ctx.move_to(-15, hy + 28); ctx.curve_to(-6, hy + 40, 6, hy + 40, 15, hy + 28); ctx.stroke()
    ctx.restore()
    return [(x + hx_ * s, y + (hy_ - bob) * s) for hx_, hy_ in hands]

def kite(ctx, x, y, s, t, tail_from=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2.3) * 0.15); ctx.scale(s, s)
    top, rt, bot, lf = (0, -62), (46, 0), (0, 84), (-46, 0)
    for a, b, c in ((top, lf, 'D8342E'), (top, rt, 'F2C230'), (bot, lf, '2E9B4A'), (bot, rt, 'D8342E')):
        ctx.move_to(0, 0); ctx.line_to(*a); ctx.line_to(*b); ctx.close_path(); paint(ctx, c, 0, False)
    ctx.move_to(*top); ctx.line_to(*rt); ctx.line_to(*bot); ctx.line_to(*lf); ctx.close_path()
    ctx.set_source_rgba(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(*top); ctx.line_to(*bot); ctx.move_to(*lf); ctx.line_to(*rt); ctx.set_line_width(3); ctx.stroke()
    # tail with bows
    pts = [(math.sin(t * 5 - i * 0.7) * 14 * (i / 8), 84 + i * 18) for i in range(9)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.set_line_width(3); ctx.stroke()
    for i in (3, 6, 8):
        px, py = pts[i]
        for sgn, col in ((-1, 'F2C230'), (1, 'D8342E')):
            ctx.move_to(px, py); ctx.line_to(px + sgn * 14, py - 7); ctx.line_to(px + sgn * 14, py + 7); ctx.close_path(); paint(ctx, col, 2.5)
    ctx.restore()
    return (x, y + 84 * s)
def string(ctx, a, b, sag=60):
    ctx.move_to(*a); mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    ctx.curve_to(mx, my, mx, my, *b); ctx.set_source_rgba(0.25, 0.18, 0.12, 0.9); ctx.set_line_width(2.5); ctx.stroke()

# ---------------------------------------------------------------- scenery
def tukul(ctx, x, y, s, wall, door):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -95, -150, 190, 150, 14); paint(ctx, wall)
    ctx.move_to(-28, 0); ctx.line_to(-28, -70); ctx.arc(0, -70, 28, math.pi, 0); ctx.line_to(28, 0); ctx.close_path(); paint(ctx, door)
    rrect(ctx, 45, -110, 30, 30, 5); paint(ctx, 'FFFFFF'); rrect(ctx, 49, -106, 22, 22, 3); paint(ctx, door, 2)
    ctx.move_to(-130, -140); ctx.curve_to(-60, -220, -20, -290, 0, -300); ctx.curve_to(20, -290, 60, -220, 130, -140)
    ctx.curve_to(60, -125, -60, -125, -130, -140); ctx.close_path(); paint(ctx, 'D9A441')
    ctx.set_source_rgba(0.55, 0.38, 0.12, 0.55); ctx.set_line_width(3)
    for i in range(-5, 6):
        ctx.move_to(i * 22, -135); ctx.line_to(i * 5, -270); ctx.stroke()
    ctx.move_to(-5, -300); ctx.line_to(0, -330); ctx.line_to(5, -300); ctx.close_path(); paint(ctx, '8A5A22', 3)
    ctx.restore()
def tree(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-18, 0); ctx.curve_to(-12, -120, -30, -180, -60, -230); ctx.line_to(-40, -236); ctx.curve_to(-10, -200, 0, -170, 4, -150)
    ctx.curve_to(20, -190, 40, -220, 70, -240); ctx.line_to(84, -228); ctx.curve_to(40, -190, 20, -120, 18, 0); ctx.close_path(); paint(ctx, '7A4A2A')
    sway = math.sin(t * 1.3) * 4
    for (dx, dy, r, c) in ((-90, -250, 70, '8E62CC'), (0, -300, 90, 'A77BE0'), (90, -250, 72, '8E62CC'), (-40, -220, 60, 'B48CEB'),
                           (50, -215, 62, 'B48CEB'), (0, -240, 70, '9C6FD6'), (-110, -200, 45, 'A77BE0'), (115, -200, 48, '9C6FD6')):
        ell(ctx, dx + sway, dy, r, r * 0.85); paint(ctx, c, 3.5)
    ctx.restore()
def flower(ctx, x, y, s, t, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2 + x * 0.05) * 0.12); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.set_source_rgba(*C('3C8A3A')); ctx.set_line_width(4); ctx.stroke()
    for i in range(5):
        a = i * 2 * math.pi / 5; ell(ctx, 10 * math.cos(a), -44 + 10 * math.sin(a), 8, 8); paint(ctx, col, 2)
    ell(ctx, 0, -44, 6, 6); paint(ctx, 'F2C230', 0, False)
    ctx.restore()
def cloud(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, dy, r in ((-60, 0, 40), (-15, -25, 55), (40, -10, 45), (80, 8, 32), (0, 10, 45)):
        ell(ctx, dx, dy, r, r); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.restore()

class Cam:
    def __init__(self, cx, cy, z): self.cx, self.cy, self.z = cx, cy, z
    def apply(self, ctx, p=1.0):
        ctx.identity_matrix(); ctx.translate(W / 2, H / 2); z = 1 + (self.z - 1) * p; ctx.scale(z, z)
        ctx.translate(-(W / 2 + (self.cx - W / 2) * p), -(H / 2 + (self.cy - H / 2) * p))

FLOWERS = [(i * 97 % 3400 - 300, GROUND + 40 + (i * 53 % 120), ['F46FA0', 'F2C230', 'FFFFFF', 'F0813C'][i % 4]) for i in range(70)]
def world(ctx, cam, t, sun_y=None):
    ctx.identity_matrix()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C('5DB8F0')[:3]); g.add_color_stop_rgb(0.7, *C('C9EEFF')[:3])
    ctx.set_source(g); ctx.paint()
    cam.apply(ctx, 0.05)
    sy = 230 if sun_y is None else sun_y
    ctx.save(); ctx.translate(1500, sy); ctx.rotate(t * 0.2)
    for i in range(12):
        ctx.rotate(math.pi / 6); ctx.move_to(0, 95); ctx.line_to(14, 150); ctx.line_to(-14, 150); ctx.close_path(); ctx.set_source_rgba(1, 0.82, 0.25, 1.0); ctx.fill()
    ctx.restore(); ell(ctx, 1500, sy, 85, 85); paint(ctx, 'FFD84A', 0, False); ell(ctx, 1500, sy, 70, 70); paint(ctx, 'FFE67A', 0, False)
    cam.apply(ctx, 0.15)
    for i, (x0, y0, s) in enumerate(((200, 180, 1.0), (900, 120, 1.3), (1700, 200, 0.9), (2500, 140, 1.1), (-500, 150, 1.0))):
        cloud(ctx, (x0 + t * (12 + i * 4)) % 3600 - 400, y0, s)
    cam.apply(ctx, 0.3)
    for col, base, amp, ph in (('A9DB84', 640, 80, 0.0), ('8CCB68', 690, 60, 1.7)):
        ctx.move_to(-800, H + 400)
        for xx in range(-800, 4100, 40): ctx.line_to(xx, base - amp * (0.6 + 0.4 * math.sin(xx / 260 + ph)))
        ctx.line_to(4100, H + 400); ctx.close_path(); paint(ctx, col, 0, False)
    cam.apply(ctx, 0.7)
    ctx.rectangle(-900, 760, 5200, 900); paint(ctx, '7CC35C', 0, False)
    tree(ctx, 160, 770, 0.9, t); tree(ctx, 2350, 770, 1.0, t + 1)
    for x0, s, wall, door in ((520, 0.8, 'F4A6B8', '2FA59A'), (1050, 0.65, '8FDCCB', 'C0572E'), (1700, 0.85, 'F4A6B8', '2FA59A'), (2800, 0.75, 'F7D27A', '2FA59A')):
        tukul(ctx, x0, 770, s, wall, door)
    tree(ctx, 3150, 770, 0.8, t + 2)
    cam.apply(ctx, 1.0)
    ctx.rectangle(-900, 800, 5200, 900); paint(ctx, '6DB64E', 0, False)
    ctx.move_to(-900, 860); ctx.curve_to(600, 820, 1800, 900, 4300, 840); ctx.line_to(4300, 930); ctx.curve_to(1800, 990, 600, 910, -900, 950); ctx.close_path(); paint(ctx, 'E9D3A6', 0, False)
    for i in range(60):
        x0 = i * 71 % 4800 - 800; y0 = 870 + (i * 37 % 60)
        ell(ctx, x0, y0, 16, 7); ctx.set_source_rgba(0.75, 0.62, 0.45, 0.6); ctx.fill()
def foreground(ctx, cam, t):
    cam.apply(ctx, 1.15)
    for x0, y0, col in FLOWERS:
        if y0 > GROUND + 100: flower(ctx, x0, y0 + 40, 1.1, t, col)
    cam.apply(ctx, 1.0)

# ---------------------------------------------------------------- shots
LINES = json.load(open('/mnt/project-files/chombe-kids/narration/kite_lines.json'))['lines']
SHOTS = [5.0, 5.0, 4.0, 5.8, 4.8, 5.4]
STARTS = [sum(SHOTS[:i]) for i in range(len(SHOTS))]
TOTAL = sum(SHOTS)
def frame(ctx, T):
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= T + 1e-9); t = T - STARTS[i]; u = t / SHOTS[i]
    if i == 0:   # sunrise over the flower village, slow push in
        cam = Cam(lerp(1000, 1060, ease(u)), lerp(540, 560, ease(u)), lerp(1.0, 1.12, ease(u)))
        world(ctx, cam, T, sun_y=lerp(560, 230, ease(u * 1.2))); cam.apply(ctx)
        foreground(ctx, cam, T)
    elif i == 1:  # the three kids run in and wave
        cam = Cam(1050, 560, 1.05); world(ctx, cam, T); cam.apply(ctx)
        for who, x1, d, sd in (('yonas', 1300, 0.0, 3), ('dawit', 1060, 0.15, 2), ('abeba', 820, 0.3, 1)):
            w = clamp((t - d) / 3.0); x = lerp(x1 - 900, x1, ease(w)); walking = w < 1
            wave = ease((t - d - 3.0) / 0.5)
            ar = lerp(0.15, 2.5 + math.sin(T * 9) * 0.25, wave)
            kid(ctx, who, x, GROUND + 40, 0.95, T, phase=(T * 11 if walking else None), arms=(0.15, ar),
                blink=blink_at(T, sd), look=(0.3, 0), mouth='big' if wave > 0.5 else 'smile')
        foreground(ctx, cam, T)
    elif i == 2:  # Bubu bounces in
        cam = Cam(1300, 580, 1.15); world(ctx, cam, T); cam.apply(ctx)
        for who, x, sd in (('abeba', 820, 1), ('dawit', 1060, 2)):
            kid(ctx, who, x, GROUND + 40, 0.95, T, blink=blink_at(T, sd), look=(1, 0), mouth='big' if t > 2 else 'smile')
        w = clamp(t / 2.4); x = lerp(2100, 1480, ease(w))
        hop = abs(math.sin(t * 7.5)) * 55 * (1 - ease((w - 0.8) / 0.2)) if w < 1 else 0
        goat(ctx, x, GROUND + 50, 1.05, T, facing=-1, phase=T * 14 if w < 1 else None, hop=hop,
             blink=blink_at(T, 4), look=(0.6, 0), mouth='grin' if t > 2.6 else 'smile')
        foreground(ctx, cam, T)
    elif i == 3:  # Abeba flies her kite, the others cheer
        cam = Cam(1150, lerp(540, 470, ease(u)), 1.0); world(ctx, cam, T); cam.apply(ctx)
        goat(ctx, 1560, GROUND + 50, 1.0, T, facing=-1, blink=blink_at(T, 4), look=(-0.2, -0.8), tilt=0.15)
        for who, x, sd in (('dawit', 700, 2), ('yonas', 520, 3)):
            kid(ctx, who, x, GROUND + 40, 0.95, T, arms=(2.4 + math.sin(T * 8 + sd) * 0.3, 2.4 + math.sin(T * 8) * 0.3),
                blink=blink_at(T, sd), look=(0.6, -1), mouth='big')
        w = clamp(t / 2.5); ax = lerp(900, 1120, ease(w))
        hands = kid(ctx, 'abeba', ax, GROUND + 40, 0.95, T, phase=T * 11 if w < 1 else None, arms=(0.3, 2.2),
                    blink=blink_at(T, 1), look=(0.6, -1), mouth='big')
        rise = ease(clamp(t / 4.0)); kx = lerp(ax + 120, 1420, rise) + math.sin(T * 1.8) * 25; ky = lerp(GROUND - 250, 230, rise)
        string(ctx, hands[1], (kx, ky + 84), sag=40 * (1 - rise) + 30)
        kite(ctx, kx, ky, lerp(0.7, 1.0, rise), T)
        foreground(ctx, cam, T)
    elif i == 4:  # close-up: Bubu watches the kite, then a cheeky grin
        cam = Cam(lerp(1600, 1640, ease(u)), 660, lerp(2.1, 2.35, ease(u))); world(ctx, cam, T); cam.apply(ctx)
        kite(ctx, 1690 + math.sin(T * 1.8) * 20, 440 + math.sin(T * 1.2) * 8, 0.75, T)
        sly = ease((t - 1.8) / 0.6)
        goat(ctx, 1560, GROUND + 50, 1.0, T, facing=-1, blink=blink_at(T, 4) if t < 1.5 else 0,
             look=(lerp(-0.2, 0.9, sly), lerp(-0.9, 0.1, sly)), tilt=lerp(0.25, -0.05, sly), mouth='grin' if sly > 0.5 else 'smile', brow=sly)
    else:        # "It's mine!" Bubu grabs the string and runs
        w = ease(clamp((t - 0.6) / 4.2)); gx = lerp(1560, 2700, w)
        cam = Cam(lerp(1400, 2350, ease(clamp((t - 0.4) / 4.6))), 520, 1.0); world(ctx, cam, T); cam.apply(ctx)
        kid(ctx, 'abeba', 1140, GROUND + 40, 0.95, T, arms=(2.0, 2.0), blink=0, look=(1, 0), mouth='open')
        kid(ctx, 'dawit', 920, GROUND + 40, 0.95, T, arms=(0.6, 0.6), blink=blink_at(T, 2), look=(1, 0), mouth='open')
        mouth_pt = goat(ctx, gx, GROUND + 50, 1.0, T, facing=1, phase=T * 16 if 0.6 < t < 4.8 else None,
                        hop=abs(math.sin(T * 8)) * 18 if 0.6 < t < 4.8 else 0, blink=blink_at(T, 4), look=(0.8, 0), mouth='grin')
        kx = gx - 260 + math.sin(T * 2.2) * 30; ky = 250 + math.sin(T * 1.3) * 20
        string(ctx, mouth_pt, (kx, ky + 84), sag=50)
        kite(ctx, kx, ky, 1.0, T)
        foreground(ctx, cam, T)
        if t > SHOTS[5] - 1.7:   # soft fade to the title
            a = ease((t - (SHOTS[5] - 1.7)) / 0.7) * 0.55; ctx.identity_matrix(); ctx.set_source_rgba(0.1, 0.07, 0.2, a); ctx.paint()

def main():
    out = sys.argv[1]; voice = sys.argv[2] if len(sys.argv) > 2 else None
    tmp = out + '.pic.mp4'; t0 = time.time()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n = int(round(TOTAL * FPS))
    for f in range(n):
        ctx.identity_matrix(); ctx.set_operator(cairo.OPERATOR_SOURCE); ctx.set_source_rgb(0, 0, 0); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        frame(ctx, f / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); draw_sec = round(time.time() - t0)
    # captions (Amharic, lines 0-5 of the kite story), title, voice and music
    FONT, FRED = 'kids/assets/fonts/NotoSansEthiopic.ttf', 'kids/assets/fonts/NotoSansEthiopic.ttf'
    d = os.path.dirname(os.path.abspath(out)); vf = []
    for i, st in enumerate(STARTS):
        tf = f'{out}.cap{i}.txt'; open(tf, 'w').write(LINES[i]['text'])
        vf.append(f"drawtext=fontfile={FONT}:textfile={tf}:fontsize=62:fontcolor=white:borderw=6:bordercolor=0x1a1a40:"
                  f"x=(w-tw)/2:y=h-140:enable='between(t,{st + 0.3:.2f},{st + SHOTS[i] - 0.1:.2f})'")
    tt = f'{out}.title.txt'; open(tt, 'w').write('ቡቡና ካይቱ'); ts = TOTAL - 1.2
    vf.append(f"drawtext=fontfile={FONT}:textfile={tt}:fontsize=140:fontcolor=0xFFD84A:borderw=10:bordercolor=0x3B2314:"
              f"x=(w-tw)/2:y=(h-th)/2-60:alpha='min(1,(t-{ts:.2f})/0.4)':enable='gte(t,{ts:.2f})'")
    ins = ['-i', tmp, '-stream_loop', '-1', '-i', 'kids/assets/music/bed.wav']; flt = []; k = 2
    if voice:
        for i, st in enumerate(STARTS):
            p = f'{voice}/{i:02d}.wav'
            if os.path.exists(p):
                ms = int((st + 0.4) * 1000); ins += ['-i', p]
                flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[v{k}]'); k += 1
    mus = f'[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL},volume=0.35,afade=t=out:st={TOTAL - 2}:d=2[m]'
    if k > 2:
        mix = ''.join(f'[v{j}]' for j in range(2, k))
        afc = ';'.join([mus] + flt) + f';{mix}amix=inputs={k - 2}:normalize=0,apad,atrim=0:{TOTAL}[vo];[vo]asplit[a1][a2];' \
              f'[m][a1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];[md][a2]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[ao]'
    else:
        afc = mus.replace('[m]', '[ao]')
    fc = f"[0:v]{','.join(vf)}[vo_]" + ';' + afc
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[vo_]', '-map', '[ao]', '-t', str(TOTAL),
                    '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', out], check=True)
    for f_ in os.listdir(d):
        if f_.startswith(os.path.basename(out) + '.'): os.remove(os.path.join(d, f_))
    print(json.dumps({'frames': n, 'draw_and_encode_sec': draw_sec, 'total_sec': round(time.time() - t0), 'length_sec': TOTAL}))
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--still':
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        for T in map(float, sys.argv[3:]):
            ctx.identity_matrix(); frame(ctx, T); surf.write_to_png(f'{sys.argv[2]}/s_{T:05.2f}.png')
    else:
        main()
