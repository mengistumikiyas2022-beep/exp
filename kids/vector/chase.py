"""Chombe Kids classic slapstick test: "Bubu and the chick" (30 s, no dialogue, music timed to the action).
Original characters only. Painted backgrounds (soft shapes, brush strokes, paper grain) under outlined cel characters,
squash and stretch, smears, speed lines, dust, a wall-splat gag and an iris-out.
Usage: chase.py <out.mp4>          |  chase.py --still <dir> t1 t2 ..."""
import cairo, math, random, subprocess, sys, os, time, json, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bubu_vector import (W, H, FPS, C, INK, paint, ell, rrect, limb, goat, clamp, ease, lerp, Cam)

FLOOR = 900
TREE_X = 6300
BASKET_X = 1520
TOTAL = 30.0

# ------------------------------------------------------------------ painted backgrounds
X0, XW = -1500, 9200
def soft_blob(ctx, x, y, r, col, a=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    c = C(col); g.add_color_stop_rgba(0, c[0], c[1], c[2], a); g.add_color_stop_rgba(0.7, c[0], c[1], c[2], a * 0.8)
    g.add_color_stop_rgba(1, c[0], c[1], c[2], 0); ctx.set_source(g); ell(ctx, x, y, r, r); ctx.fill()
def strokes(ctx, rng, x0, x1, y0, y1, col, n, a=0.18, ln=(20, 60), lw=(2, 6), ang=(-0.3, 0.3)):
    c = C(col)
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); L = rng.uniform(*ln); an = rng.uniform(*ang)
        ctx.move_to(x, y); ctx.curve_to(x + L * 0.3 * math.cos(an), y + L * 0.3 * math.sin(an) - 4,
                                        x + L * 0.7 * math.cos(an), y + L * 0.7 * math.sin(an) + 4, x + L * math.cos(an), y + L * math.sin(an))
        ctx.set_source_rgba(c[0], c[1], c[2], a); ctx.set_line_width(rng.uniform(*lw)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
def grain(surf, amt=10, seed=0):
    surf.flush(); a = np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, surf.get_data())
    rng = np.random.default_rng(seed)
    n = rng.integers(-amt // 2, amt // 2 + 1, size=a.shape[:2], dtype=np.int16)
    # low-frequency wash so it reads as watercolour, not noise
    from PIL import Image
    small = rng.uniform(-amt, amt, size=(a.shape[0] // 60 + 2, a.shape[1] // 60 + 2)).astype(np.float32)
    wash = np.asarray(Image.fromarray(small, mode='F').resize((a.shape[1], a.shape[0]), Image.BICUBIC)).astype(np.int16)
    alpha = a[..., 3].astype(np.int16)
    for ch in range(3):
        v = a[..., ch].astype(np.int16) + ((n + wash) * alpha) // 255
        a[..., ch] = np.clip(v, 0, alpha).astype(np.uint8)
    surf.mark_dirty()
def layer():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, XW, H); c = cairo.Context(s); c.translate(-X0, 0); return s, c
def painted_tukul(ctx, rng, x, y, s, wall, door):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.LinearGradient(-95, 0, 95, 0); cw = C(wall)
    g.add_color_stop_rgb(0, cw[0] * 0.82, cw[1] * 0.82, cw[2] * 0.82); g.add_color_stop_rgb(0.45, *cw[:3]); g.add_color_stop_rgb(1, cw[0] * 0.7, cw[1] * 0.7, cw[2] * 0.72)
    rrect(ctx, -95, -150, 190, 150, 16); ctx.set_source(g); ctx.fill()
    strokes(ctx, rng, -90, 90, -140, -5, 'FFFFFF', 18, 0.10, (15, 40))
    ctx.move_to(-28, 0); ctx.line_to(-28, -70); ctx.arc(0, -70, 28, math.pi, 0); ctx.line_to(28, 0); ctx.close_path(); ctx.set_source_rgba(*C(door)); ctx.fill()
    ctx.move_to(-130, -140); ctx.curve_to(-60, -220, -20, -290, 0, -300); ctx.curve_to(20, -290, 60, -220, 130, -140)
    ctx.curve_to(60, -122, -60, -122, -130, -140); ctx.close_path()
    g = cairo.LinearGradient(-130, 0, 130, 0); g.add_color_stop_rgb(0, *C('C98F32')[:3]); g.add_color_stop_rgb(0.4, *C('E8B959')[:3]); g.add_color_stop_rgb(1, *C('A9742A')[:3])
    ctx.set_source(g); ctx.fill_preserve(); ctx.save(); ctx.clip()
    strokes(ctx, rng, -130, 130, -290, -130, '7A5214', 60, 0.35, (30, 80), (1.5, 3), (1.2, 1.9))
    ctx.restore()
    ctx.set_source_rgba(0.35, 0.22, 0.08, 0.35); ctx.set_line_width(3); ctx.new_path()
    ctx.move_to(-130, -140); ctx.curve_to(60 - 120, -122, 60, -122, 130, -140); ctx.stroke()
    ctx.restore()
def painted_tree(seed=3):
    """Big acacia with a thick trunk, painted, returned as its own surface so characters can pass behind it."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 900); c = cairo.Context(s); rng = random.Random(seed)
    c.translate(450, 880)
    c.move_to(-48, 0); c.curve_to(-40, -200, -60, -330, -150, -430); c.line_to(-120, -445); c.curve_to(-40, -370, -10, -330, 0, -300)
    c.curve_to(20, -360, 80, -420, 170, -450); c.line_to(185, -430); c.curve_to(80, -360, 45, -200, 48, 0); c.close_path()
    g = cairo.LinearGradient(-50, 0, 50, 0); g.add_color_stop_rgb(0, *C('5A3418')[:3]); g.add_color_stop_rgb(0.4, *C('8A5A30')[:3]); g.add_color_stop_rgb(1, *C('4A2A12')[:3])
    c.set_source(g); c.fill_preserve(); c.save(); c.clip(); strokes(c, rng, -60, 60, -440, 0, '2E1808', 40, 0.4, (20, 60), (2, 4), (-1.7, -1.4)); c.restore()
    c.set_source_rgba(0.18, 0.1, 0.04, 0.6); c.set_line_width(3); c.stroke()
    for dx, dy, r in ((-220, -470, 120), (-60, -540, 150), (120, -520, 140), (250, -460, 110), (0, -460, 130), (-300, -430, 80), (320, -420, 80)):
        soft_blob(c, dx, dy, r * 1.15, '3E7E2E', 0.95)
    for _ in range(140):
        x, y = rng.uniform(-360, 360), rng.uniform(-620, -400); soft_blob(c, x, y, rng.uniform(18, 40), rng.choice(['5AA23A', '6DB84A', '4A8E34', '8FCB5A']), 0.8)
    s.flush(); grain(s, 8, seed); return s
def build_layers():
    rng = random.Random(7); t0 = time.time(); L = []
    s, c = layer()   # sky
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C('6FB6E8')[:3]); g.add_color_stop_rgb(0.55, *C('BFE3F5')[:3]); g.add_color_stop_rgb(1, *C('FBE7C6')[:3])
    c.set_source(g); c.rectangle(X0, 0, XW, H); c.fill()
    soft_blob(c, 1550, 210, 260, 'FFF3C4', 0.9); soft_blob(c, 1550, 210, 90, 'FFE27A', 1)
    for cx_, cy_ in ((300, 170), (1000, 110), (2100, 200), (2900, 130), (3900, 190), (5000, 120), (6100, 180), (7100, 140), (-700, 160)):
        for _ in range(14): soft_blob(c, cx_ + rng.uniform(-140, 140), cy_ + rng.uniform(-30, 40), rng.uniform(40, 90), 'FFFFFF', 0.55)
    grain(s, 6, 1); L.append((s, 0.08))
    s, c = layer()   # far mountains and hills
    for col, base, amp, f, ph in (('9BB7C9', 560, 170, 700, 0.4), ('86B27C', 640, 90, 380, 1.3)):
        c.move_to(X0, H)
        for xx in range(X0, X0 + XW + 40, 30): c.line_to(xx, base - amp * (0.55 + 0.45 * math.sin(xx / f + ph)) - 20 * math.sin(xx / 97))
        c.line_to(X0 + XW, H); c.close_path(); c.set_source_rgba(*C(col)); c.fill()
    strokes(c, rng, X0, X0 + XW, 520, 700, '5E8A52', 700, 0.15, (30, 90))
    grain(s, 8, 2); L.append((s, 0.3))
    s, c = layer()   # mid: village hills with far huts and trees
    c.move_to(X0, H)
    for xx in range(X0, X0 + XW + 40, 30): c.line_to(xx, 700 - 40 * math.sin(xx / 300 + 0.5))
    c.line_to(X0 + XW, H); c.close_path(); c.set_source_rgba(*C('7DBF5E')); c.fill()
    strokes(c, rng, X0, X0 + XW, 680, 800, '4E8E3A', 900, 0.18, (20, 50))
    for x_ in range(-800, 8000, 520):
        painted_tukul(c, rng, x_ + rng.uniform(-80, 80), 712 - 40 * math.sin(x_ / 300 + 0.5), 0.42, rng.choice(['F4A6B8', '8FDCCB', 'F7D27A']), '2FA59A')
        for _ in range(3): soft_blob(c, x_ + 260 + rng.uniform(-40, 40), 650 + rng.uniform(-20, 20), rng.uniform(30, 50), '4E8E34', 0.9)
    grain(s, 8, 3); L.append((s, 0.6))
    s, c = layer()   # near: yard, path, huts, fences, flowers
    c.rectangle(X0, 760, XW, H); c.set_source_rgba(*C('6BB34C')); c.fill()
    for x_, sc, wall, door in ((1150, 0.95, 'F4A6B8', '2FA59A'), (2500, 0.8, '8FDCCB', 'C0572E'), (3900, 0.9, 'F7D27A', '2FA59A'), (5200, 0.85, 'F4A6B8', '2FA59A'), (7200, 0.9, '8FDCCB', 'C0572E')):
        painted_tukul(c, rng, x_, 800, sc, wall, door)
    for fx in range(X0, X0 + XW, 900):     # wooden fences
        for i in range(8):
            px = fx + 1700 + i * 34; rrect(c, px, 720, 14, 95, 4); c.set_source_rgba(*C('A8763E')); c.fill()
        c.rectangle(fx + 1690, 740, 8 * 34, 10); c.rectangle(fx + 1690, 780, 8 * 34, 10); c.set_source_rgba(*C('8E5E2C')); c.fill()
    g = cairo.LinearGradient(0, 820, 0, 1000); g.add_color_stop_rgb(0, *C('E2C48E')[:3]); g.add_color_stop_rgb(1, *C('D2AE72')[:3])
    c.move_to(X0, 830)
    for xx in range(X0, X0 + XW + 40, 40): c.line_to(xx, 835 + 12 * math.sin(xx / 400))
    c.line_to(X0 + XW, 985); c.line_to(X0, 985); c.close_path(); c.set_source(g); c.fill()
    strokes(c, rng, X0, X0 + XW, 840, 980, '9A7440', 1600, 0.2, (10, 40), (1.5, 4), (-0.1, 0.1))
    strokes(c, rng, X0, X0 + XW, 770, 830, '3E8A2E', 2500, 0.35, (10, 26), (2, 3), (-1.9, -1.2))
    strokes(c, rng, X0, X0 + XW, 990, 1080, '3E8A2E', 2500, 0.35, (12, 30), (2, 4), (-1.9, -1.2))
    for _ in range(420):
        x_, y_ = rng.uniform(X0, X0 + XW), rng.choice([rng.uniform(780, 820), rng.uniform(1000, 1075)])
        soft_blob(c, x_, y_, rng.uniform(6, 10), rng.choice(['F46FA0', 'F2C230', 'FFFFFF', 'F0813C', 'B48CEB']), 0.95)
    grain(s, 10, 4); L.append((s, 1.0))
    print('layers built in', round(time.time() - t0, 1), 's', file=sys.stderr)
    return L

# ------------------------------------------------------------------ characters and effects
def chick(ctx, x, y, s, t, facing=1, phase=None, blink=0.0, look=(0.5, 0), mouth='closed', wing=0.0, sleep=False, eyes=1.0, sx=1.0, sy=1.0):
    """Chichi: a tiny round yellow chick with a green-yellow-red feather tuft. Origin at the feet."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * facing * sx, s * sy)
    ell(ctx, 0, 0, 40, 7); ctx.set_source_rgba(0.2, 0.12, 0.05, 0.18); ctx.fill()
    YE, YL, OR = 'F7CF3A', 'FCE690', 'F08A24'
    sw = math.sin(phase) * 0.7 if phase is not None else 0.0
    for dx, a in ((-10, sw), (12, -sw)):
        ctx.save(); ctx.translate(dx, -30); ctx.rotate(a)
        limb(ctx, [(0, 0), (0, 28)], OR, 5)
        for ta in (-0.6, 0, 0.6):
            ctx.move_to(0, 28); ctx.line_to(12 * math.sin(ta + 0.9), 28 + 6 * math.cos(ta + 0.9)); ctx.set_source_rgba(*C(OR)); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    ell(ctx, 0, -62, 42, 38); paint(ctx, YE, 4)
    ell(ctx, 8, -52, 24, 20); paint(ctx, YL, 0, False)
    # tuft
    for i, (dx, col, a) in enumerate(((-4, '2E9B4A', -0.5), (8, 'F2C230', 0), (20, 'D8342E', 0.5))):
        ctx.save(); ctx.translate(10 + dx * 0.6, -146); ctx.rotate(a + math.sin(t * 6 + i) * 0.12)
        ctx.move_to(0, 0); ctx.curve_to(-9, -12, -4, -26, 0, -30); ctx.curve_to(4, -26, 9, -12, 0, 0); paint(ctx, col, 3); ctx.restore()
    ell(ctx, 10, -116, 34, 32); paint(ctx, YE, 4)
    # eyes
    for ex, er in ((20, 10), (40, 9)):
        if sleep or blink > 0.9:
            ctx.move_to(ex - er, -122); ctx.curve_to(ex - er / 2, -116, ex + er / 2, -116, ex + er, -122); ctx.set_source_rgba(*INK); ctx.set_line_width(3.5); ctx.stroke()
        else:
            e = max(0.1, 1 - blink)
            ell(ctx, ex, -124, er * eyes, er * 1.3 * eyes * e); paint(ctx, 'FFFFFF', 3)
            ell(ctx, ex + look[0] * 3, -124 + look[1] * 3, er * 0.6 * eyes, er * 0.75 * eyes * e); paint(ctx, '2A1A10', 0, False)
            ell(ctx, ex + look[0] * 3 + 2, -128, 2.5, 2.5); paint(ctx, 'FFFFFF', 0, False)
    ell(ctx, 10, -104, 7, 4.5); ctx.set_source_rgba(0.95, 0.45, 0.45, 0.5); ctx.fill()
    # beak
    if mouth in ('open', 'tongue', 'laugh'):
        ctx.move_to(40, -112); ctx.line_to(66, -114); ctx.line_to(42, -104); ctx.close_path(); paint(ctx, OR, 3)
        ctx.move_to(40, -102); ctx.line_to(62, -94); ctx.line_to(40, -96); ctx.close_path(); paint(ctx, OR, 3)
        if mouth == 'tongue': ell(ctx, 66, -100, 12, 6, 0.3); paint(ctx, 'E06A6A', 2.5)
    else:
        ctx.move_to(40, -112); ctx.line_to(64, -106); ctx.line_to(40, -98); ctx.close_path(); paint(ctx, OR, 3)
    # wing
    ctx.save(); ctx.translate(-8, -70); ctx.rotate(-wing)
    ctx.move_to(0, 0); ctx.curve_to(-30, -4, -42, 18, -30, 26); ctx.curve_to(-18, 30, -4, 16, 0, 0); paint(ctx, 'E9B72A', 3.5)
    ctx.restore()
    ctx.restore()
    return (x + 64 * s * facing * sx, y - 106 * s * sy)

def squashed(ctx, ax, ay, sx, sy, rot=0.0):
    ctx.translate(ax, ay); ctx.rotate(rot); ctx.scale(sx, sy); ctx.translate(-ax, -ay)
def star(ctx, x, y, r1, r2, n, rot=0.0):
    ctx.new_path()
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2; a = rot + i * math.pi / n
        (ctx.move_to if i == 0 else ctx.line_to)(x + r * math.sin(a), y - r * math.cos(a))
    ctx.close_path()
def burst(ctx, x, y, k):
    star(ctx, x, y, 150 * k, 70 * k, 12, 0.2); paint(ctx, 'FFE14A', 5)
    star(ctx, x, y, 85 * k, 42 * k, 10, 0.5); paint(ctx, 'FF8A2A', 0, False)
def dizzy(ctx, x, y, t, s=1.0):
    for i in range(5):
        a = t * 5 + i * 2 * math.pi / 5; px, py = x + 75 * s * math.cos(a), y + 20 * s * math.sin(a)
        k = 0.7 + 0.3 * math.sin(a)
        if i % 2: star(ctx, px, py, 16 * s * k, 7 * s * k, 5, a); paint(ctx, 'FFE14A', 3)
        else:   # little bird
            ell(ctx, px, py, 11 * s * k, 9 * s * k); paint(ctx, '7EC8F0', 3)
            ctx.move_to(px + 9 * s * k, py - 2); ctx.line_to(px + 18 * s * k, py); ctx.line_to(px + 9 * s * k, py + 3); ctx.close_path(); paint(ctx, 'F08A24', 2)
def puff(ctx, x, y, r, a, col=(0.93, 0.86, 0.72)):
    for dx, dy, k in ((-0.6, 0.1, 0.7), (0, -0.2, 1.0), (0.6, 0.1, 0.75)):
        ell(ctx, x + dx * r, y + dy * r, r * k, r * k * 0.85); ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.fill()
def speedlines(ctx, x, y, h, facing, frame, n=7):
    rng = random.Random(frame)
    for _ in range(n):
        yy = y - rng.uniform(0, h); L = rng.uniform(80, 260); xx = x - facing * rng.uniform(60, 160)
        ctx.move_to(xx, yy); ctx.line_to(xx - facing * L, yy); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(rng.uniform(3, 6)); ctx.stroke()
def zzz(ctx, x, y, t):
    for i in range(3):
        u = ((t * 0.6) + i / 3) % 1; s = 10 + 14 * u; px, py = x + 30 * u + 10 * math.sin(u * 6), y - 110 * u
        ctx.move_to(px - s, py - s); ctx.line_to(px + s, py - s); ctx.line_to(px - s, py + s); ctx.line_to(px + s, py + s)
        ctx.set_source_rgba(0.24, 0.16, 0.4, 1 - u); ctx.set_line_width(4); ctx.stroke()
def basket_back(ctx, x):
    y = FLOOR
    for dx in (-70, 70): rrect(ctx, x + dx - 9, y - 80, 18, 80, 5); paint(ctx, '8A5A2A', 3.5)
    rrect(ctx, x - 100, y - 92, 200, 18, 6); paint(ctx, 'A8763E', 3.5)
    ell(ctx, x, y - 160, 100, 22); paint(ctx, '6A4220', 3.5)
def basket_front(ctx, x, oranges=True):
    y = FLOOR
    if oranges:
        for dx, dy in ((-60, -166), (-20, -172), (55, -168), (78, -160), (-82, -160)):
            ell(ctx, x + dx, y + dy, 22, 21); paint(ctx, 'F39A2A', 3)
            ell(ctx, x + dx - 6, y + dy - 7, 6, 4); paint(ctx, 'FFD08A', 0, False)
    ctx.move_to(x - 100, y - 160); ctx.curve_to(x - 96, y - 110, x - 70, y - 92, x, y - 92); ctx.curve_to(x + 70, y - 92, x + 96, y - 110, x + 100, y - 160)
    ctx.curve_to(x + 60, y - 146, x - 60, y - 146, x - 100, y - 160); ctx.close_path(); paint(ctx, 'C99A52', 3.5)
    ctx.set_source_rgba(0.45, 0.28, 0.1, 0.55); ctx.set_line_width(3)
    for i in range(-4, 5):
        ctx.move_to(x + i * 20, y - 150); ctx.line_to(x + i * 16, y - 95); ctx.stroke()
    for yy in (-135, -115):
        ctx.move_to(x - 95, y + yy); ctx.curve_to(x - 40, y + yy + 12, x + 40, y + yy + 12, x + 95, y + yy); ctx.stroke()

# ------------------------------------------------------------------ the film
SHOTS = [('A', 0.0, 4.0), ('B', 4.0, 8.0), ('C', 8.0, 10.0), ('D', 10.0, 20.2), ('E', 20.2, 24.5), ('F', 24.5, 30.0)]
def bubu_x_D(T):
    if T < 13.8: return 1300 + 500 * (T - 10.3)
    if T < 14.4: u = (T - 13.8) / 0.6; return 3050 + 150 * (1 - (1 - u) ** 2)
    if T < 16.5: return 3200 - 30 * ease((T - 16.2) / 0.3)          # lean back before launch
    return 3170 + 780 * (T - 16.5)
def chick_x_D(T):
    if T < 13.6: return 1700 + 480 * (T - 10)
    if T < 15.5: return 3428
    if T < 16.0: return 3428 + 1400 * (T - 15.5)
    return 4128 + 520 * (T - 16)
HIT = 16.5 + (TREE_X - 170 - 3170) / 780      # when Bubu's nose meets the trunk

def draw_bg(ctx, L, cam):
    for s, p in L:
        cam.apply(ctx, p); ctx.set_source_surface(s, X0, 0); ctx.paint()
    cam.apply(ctx, 1.0)
def ghosts(ctx, fn, T, n=3, dt=0.03, a=0.28):
    for k in range(n, 0, -1):
        ctx.push_group(); fn(T - k * dt); ctx.pop_group_to_source(); ctx.paint_with_alpha(a * (1 - k / (n + 1)))
    fn(T)

def frame(ctx, L, TREE, T, f):
    shot = [s for s in SHOTS if s[1] <= T + 1e-9][-1]; name, t0, t1 = shot; t = T - t0
    ctx.identity_matrix()
    def blink(seed): p = (T + seed) % 3.3; return 1 - abs(p - 0.07) / 0.07 if p < 0.14 else 0.0
    if name == 'A':   # sneaking up on the basket
        cam = Cam(lerp(950, 1150, ease(t / 4)), 560, 1.05); draw_bg(ctx, L, cam)
        basket_back(ctx, BASKET_X)
        chick(ctx, BASKET_X + 5, FLOOR - 132 + math.sin(T * 2.2) * 2, 0.55, T, facing=-1, sleep=True)
        basket_front(ctx, BASKET_X); zzz(ctx, BASKET_X - 20, FLOOR - 200, T)
        x = lerp(150, 1190, t / 4.0); step = (t * 2) % 1
        hop = abs(math.sin(t * math.pi * 2)) * 30
        ctx.save(); squashed(ctx, x, FLOOR, 1 + 0.06 * math.cos(t * 4 * math.pi), 0.88 - 0.06 * math.cos(t * 4 * math.pi))
        goat(ctx, x, FLOOR, 0.95, T, facing=1, phase=t * math.pi * 2, stride=0.9, hop=hop, blink=blink(1),
             look=(math.sin(t * 2.6) * 0.9, 0.2), mouth='smile', brow=-0.6, tilt=0.12)
        ctx.restore()
    elif name == 'B':   # the "orange" is a chick; peck; the take
        cam = Cam(1420, 730, 1.9); draw_bg(ctx, L, cam)
        basket_back(ctx, BASKET_X)
        lunge = 24 * ease(clamp((T - 6.15) / 0.06)) * (1 - ease(clamp((T - 6.5) / 0.3)))
        laugh = 6.9 < T < 7.7
        chick(ctx, BASKET_X + 5 - lunge, FLOOR - 132 - (abs(math.sin(T * 14)) * 10 if laugh else 0), 0.55, T, facing=-1,
              sleep=T < 5.8, blink=clamp(1 - (T - 5.8) / 0.12) if T < 5.95 else blink(2), eyes=1.25 if 5.9 < T < 6.2 else 1.0,
              look=(1, 0), mouth='laugh' if laugh else ('open' if 6.12 < T < 6.3 else 'closed'), wing=0.9 if laugh else 0)
        basket_front(ctx, BASKET_X)
        if T < 6.25:
            lean = ease(clamp((T - 5.2) / 0.6)); x = lerp(1250, 1322, lean)
            goat(ctx, x, FLOOR, 1.0, T, facing=1, blink=blink(1), look=(1, 0.2), tilt=0.18 * lean,
                 mouth='open' if T > 5.3 else 'smile', tongue=4.3 < T < 5.1, brow=-0.5)
        elif T < 6.9:   # take: stretch tall, eyes pop, then zip up and out
            u = clamp((T - 6.25) / 0.18); up = ease(clamp((T - 6.45) / 0.35)) * 1500
            ctx.save(); squashed(ctx, 1322, FLOOR - up, 1 - 0.25 * u, 1 + 0.75 * u)
            goat(ctx, 1322, FLOOR - up, 1.0, T, facing=1, eyes=1 + 1.3 * u, look=(0.2, 0), mouth='open')
            ctx.restore()
            if T > 6.45:
                for i in range(6):
                    xx = 1240 + i * 40; ctx.move_to(xx, FLOOR - up + 60); ctx.line_to(xx, FLOOR - up + 360)
                    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
        elif T > 7.55:  # falls back down and lands squashed
            fall = clamp((T - 7.55) / 0.22); y = lerp(FLOOR - 1100, FLOOR, fall ** 2)
            land = clamp((T - 7.77) / 0.23); sq = math.sin(land * math.pi) * (1 - land) if T > 7.77 else 0
            ctx.save(); squashed(ctx, 1250, y, 1 + 0.5 * sq, 1 - 0.45 * sq + (0.2 if fall < 1 else 0))
            goat(ctx, 1250, y, 1.0, T, facing=1, eyes=1.2, look=(0, -0.5), mouth='open')
            ctx.restore()
            if T > 7.77: puff(ctx, 1170, FLOOR - 10, 40 + 60 * land, 0.8 * (1 - land)); puff(ctx, 1360, FLOOR - 10, 40 + 60 * land, 0.8 * (1 - land))
    elif name == 'C':   # steaming mad; raspberry; chick zips off
        cam = Cam(1400, 640, 1.45); draw_bg(ctx, L, cam)
        basket_back(ctx, BASKET_X)
        stand = ease(clamp((T - 8.4) / 0.2)); cxp = BASKET_X + 5 + (0 if T < 9.5 else (T - 9.5) * 3200)
        cy = lerp(FLOOR - 132, FLOOR - 160, stand)
        def ch(TT):
            xx = BASKET_X + 5 + (0 if TT < 9.5 else (TT - 9.5) * 3200)
            chick(ctx, xx, cy, 0.55, TT, facing=-1 if TT < 9.45 else 1, mouth='tongue' if 8.8 < TT < 9.35 else 'closed',
                  wing=0.5 + 0.4 * math.sin(TT * 30) if 8.8 < TT < 9.35 else 0, look=(1, 0), blink=blink(2),
                  sx=1.4 if TT > 9.45 else 1.0, sy=0.8 if TT > 9.45 else 1.0, phase=TT * 30 if TT > 9.45 else None)
        if T < 9.45: ch(T)
        elif T < 9.9: ghosts(ctx, ch, T, 4, 0.02, 0.35)
        basket_front(ctx, BASKET_X)
        if T > 9.5: u = clamp((T - 9.5) / 0.4); puff(ctx, BASKET_X + 5, FLOOR - 190, 30 + 40 * u, 0.9 * (1 - u), (1, 1, 1))
        jit = math.sin(T * 60) * 4; stomp = max(0, math.sin(clamp((T - 8.55) / 0.3) * math.pi)) * 40
        gx = 1250 + jit
        mp = goat(ctx, gx, FLOOR, 1.0, T, facing=1, brow=1.0, mouth='grin', look=(1, 0), hop=stomp, tilt=-0.05)
        for i in range(3):
            u = ((T * 1.6) + i / 3) % 1; ex, ey = gx + 20, FLOOR - 230 - stomp
            puff(ctx, ex - 60 * u, ey - 90 * u, 14 + 26 * u, 0.9 * (1 - u), (1, 1, 1))
        if T > 8.55 and T < 8.95: puff(ctx, gx - 40, FLOOR - 5, 30 + 80 * clamp((T - 8.85) / 0.1), 0.6)
    elif name == 'D':   # the chase
        bx, cx_ = bubu_x_D(T), chick_x_D(T)
        camx = lerp(bx, cx_, 0.45) + 60 if T < 16.5 else lerp(bx, cx_, 0.35) + 100
        cam = Cam(camx, 580, 1.0); draw_bg(ctx, L, cam)
        ctx.save(); ctx.translate(TREE_X - 450, FLOOR - 860 + 20); ctx.set_source_surface(TREE, 0, 0); ctx.paint(); ctx.restore()
        running_c = T < 13.6 or T > 15.5
        def ch(TT):
            xx = chick_x_D(TT); r = TT < 13.6 or TT > 15.5
            chick(ctx, xx, FLOOR + 10, 0.62, TT, facing=-1 if 13.7 < TT < 15.45 else 1, phase=TT * 30 if r else None,
                  mouth='laugh' if r else ('open' if 14.9 < TT < 15.3 else 'closed'), look=(1, 0) if r else (-1, 0), blink=blink(2),
                  wing=(1.8 if 14.9 < TT < 15.45 else 0.6 + 0.5 * math.sin(TT * 25)) if True else 0,
                  sx=1.15 if r else 1.0, sy=0.92 if r else 1.0)
        if running_c and T < 20.35 and cx_ < TREE_X - 20: ghosts(ctx, ch, T, 3, 0.03, 0.3)
        elif not running_c: ch(T)
        if running_c and cx_ < TREE_X - 20: speedlines(ctx, cx_ - 30, FLOOR - 20, 100, 1, f, 4)
        running_b = (10.3 < T < 13.8) or T > 16.5
        def bu(TT):
            xx = bubu_x_D(TT); r = (10.3 < TT < 13.8) or TT > 16.5
            turned = 15.2 < TT < 15.9; take = 16.0 < TT < 16.5
            sk = 13.8 < TT < 14.4
            ctx.save()
            if r: squashed(ctx, xx, FLOOR + 20, 1.12, 0.92, 0.0)
            if sk: squashed(ctx, xx, FLOOR + 20, 1.0, 1.0, -0.22 * math.sin(clamp((TT - 13.8) / 0.6) * math.pi))
            if 16.2 < TT < 16.5: squashed(ctx, xx, FLOOR + 20, 1.1, 0.85, -0.2)
            goat(ctx, xx, FLOOR + 20, 0.95, TT, facing=-1 if turned else 1, phase=TT * 24 if r else None, stride=1.0,
                 hop=abs(math.sin(TT * 12)) * 14 if r else (50 * math.sin(clamp((TT - 16.0) / 0.3) * math.pi) if take else 0),
                 eyes=2.0 if take else 1.0, brow=1.0 if r else (0 if take else 0.3), mouth='grin' if (r or 14.4 < TT < 14.9) else 'open',
                 look=(1, 0) if not turned else (1, 0), blink=blink(1) if not take else 0)
            ctx.restore()
        if T > 10.3:
            if running_b: ghosts(ctx, bu, T, 3, 0.03, 0.3); speedlines(ctx, bx - 60, FLOOR - 20, 220, 1, f + 999, 6)
            else: bu(T)
        # dust from running feet
        for who, xf, active, foot in (('b', bubu_x_D, lambda q: (10.3 < q < 13.8) or q > 16.5, -40), ('c', chick_x_D, lambda q: q < 13.6 or q > 15.5, -10)):
            for k in range(8):
                q = T - k * 0.07
                if q < 10.3 or not active(q): continue
                u = k / 8; puff(ctx, xf(q) + foot - 40 * u, FLOOR + 5 - 20 * u, 14 + 30 * u, 0.5 * (1 - u))
        if 13.8 < T < 14.5:   # skid marks and dust
            u = clamp((T - 13.8) / 0.6)
            for i in range(3): puff(ctx, bx - 30 - i * 35, FLOOR + 10, 20 + 25 * u + i * 6, 0.7 * (1 - u * 0.7))
        if T > 20.0: pass
    elif name == 'E':   # splat into the tree, peel off, dizzy; chick peeks and laughs
        cam = Cam(6080, 640, 1.35); draw_bg(ctx, L, cam)
        shake = math.sin(T * 70) * 6 * clamp(1 - (T - HIT) / 0.8) if T > HIT else 0
        tree_drawn_late = T < 21.9
        cxp = TREE_X + 40 if T < 21.9 else TREE_X + 40 + 260 * ease(clamp((T - 22.6) / 0.6))
        def tree():
            ctx.save(); ctx.translate(TREE_X - 450 + shake, FLOOR - 860 + 20); ctx.set_source_surface(TREE, 0, 0); ctx.paint(); ctx.restore()
        if T < 20.35:   # chick behind the trunk
            chick(ctx, TREE_X + 10, FLOOR + 10, 0.62, T, facing=1, phase=T * 30, mouth='laugh', wing=0.8)
        tree()
        if 21.7 < T < 22.6:   # peeks out from behind the trunk
            pk = ease(clamp((T - 21.7) / 0.25)); chick(ctx, TREE_X + 10 + 45 * pk, FLOOR + 10, 0.62, T, facing=-1, look=(1, 0.3), mouth='closed', blink=blink(2))
            tree()
        elif T >= 22.6:
            lau = T > 23.2
            chick(ctx, cxp, FLOOR + 10 - (abs(math.sin(T * 12)) * 12 if lau else 0), 0.62, T, facing=-1, phase=T * 20 if T < 23.2 else None,
                  mouth='laugh' if lau else 'closed', wing=0.6 + 0.5 * math.sin(T * 20) if lau else 0, look=(1, 0))
        gx = TREE_X - 170
        # leaves falling after the hit
        if T > HIT:
            rng = random.Random(5)
            for i in range(14):
                d = rng.uniform(0, 0.6); q = T - HIT - d
                if q < 0: continue
                lx = TREE_X + rng.uniform(-300, 300) + math.sin(q * 3 + i) * 40; ly = FLOOR - 560 + q * 160
                if ly < FLOOR: ell(ctx, lx, ly, 12, 6, q * 3 + i); paint(ctx, rng.choice(['5AA23A', '8FCB5A', 'D9A441']), 2.5)
        if T < HIT:
            x = gx - 780 * (HIT - T)
            def bu(TT): goat(ctx, gx - 780 * (HIT - TT), FLOOR + 20, 0.95, TT, facing=1, phase=TT * 24, stride=1.0, brow=1.0, mouth='grin', look=(1, 0))
            ghosts(ctx, bu, T, 3, 0.03, 0.3); speedlines(ctx, x - 60, FLOOR - 20, 220, 1, f, 6)
        elif T < 21.0:   # flattened against the trunk
            u = clamp((T - HIT) / 0.05); ctx.save(); squashed(ctx, TREE_X - 48, FLOOR + 20, 1 - 0.62 * u, 1 + 0.25 * u)
            goat(ctx, gx, FLOOR + 20, 0.95, T, facing=1, eyes=1.6, look=(0, 0), mouth='open', brow=0)
            ctx.restore()
            if T < HIT + 0.3: burst(ctx, TREE_X - 60, FLOOR - 180, 0.8 + 0.6 * clamp((T - HIT) / 0.1))
        else:
            fallu = ease(clamp((T - 21.0) / 0.6)); rot = -1.5 * fallu ** 1.6
            pop = clamp((T - 22.1) / 0.35); sxv = lerp(0.38, 1.0, pop) + 0.18 * math.sin(pop * math.pi * 3) * (1 - pop)
            up = ease(clamp((T - 22.4) / 0.4)); rot = rot * (1 - up)
            ctx.save(); squashed(ctx, gx - 40, FLOOR + 20, sxv if T > 22.1 else 0.38, 1.25 - 0.25 * pop, rot)
            sway = math.sin(T * 3) * 0.12 * up
            goat(ctx, gx - 40 - 110 * up, FLOOR + 20, 0.95, T, facing=1, tilt=sway, eyes=1.0, blink=0.5 if up > 0.5 else 0.2,
                 look=(math.cos(T * 6) * 0.8, math.sin(T * 6) * 0.6), mouth='smile')
            ctx.restore()
            if 21.55 < T < 21.9: u = (T - 21.55) / 0.35; puff(ctx, gx - 200, FLOOR + 10, 40 + 80 * u, 0.7 * (1 - u)); puff(ctx, gx + 40, FLOOR + 10, 40 + 80 * u, 0.7 * (1 - u))
            if T > 22.5: dizzy(ctx, gx - 70, FLOOR - 260, T, 1.0)
    else:   # F: chick hops onto Bubu's head and waves; iris out
        gx = TREE_X - 320; cam = Cam(lerp(6100, 6040, ease(t / 5)), 650, lerp(1.6, 1.9, ease(t / 5))); draw_bg(ctx, L, cam)
        ctx.save(); ctx.translate(TREE_X - 450, FLOOR - 860 + 20); ctx.set_source_surface(TREE, 0, 0); ctx.paint(); ctx.restore()
        sway = math.sin(T * 3) * 0.12
        goat(ctx, gx, FLOOR + 20, 0.95, T, facing=1, tilt=sway, blink=0.5, look=(math.cos(T * 6) * 0.8, math.sin(T * 6) * 0.6), mouth='smile')
        headx, heady = gx + 88 * 0.95, FLOOR + 20 - 252 * 0.95
        start = (TREE_X + 300, FLOOR + 10); hopu = clamp((T - 25.0) / 0.55)
        if T < 25.0: px, py = start; facing = -1
        elif hopu < 1:
            px = lerp(start[0], headx, hopu); py = lerp(start[1], heady, hopu) - math.sin(hopu * math.pi) * 220; facing = -1
        else: px, py = headx, heady; facing = 1
        land = clamp((T - 25.55) / 0.2); sq = math.sin(land * math.pi) * 0.3 if T > 25.55 else 0
        wave_ = 25.9 < T < 27.6
        chick(ctx, px, py, 0.62, T, facing=facing, sx=1 + sq, sy=1 - sq, mouth='laugh' if wave_ else 'closed',
              wing=2.2 + 0.5 * math.sin(T * 14) if wave_ else 0.2, look=(0.2, 0.3), blink=1.0 if 26.6 < T < 26.9 else 0.0)
        dizzy(ctx, gx + 80, FLOOR - 330, T, 0.9)
        if T > 27.0:   # iris out onto the chick
            ctx.identity_matrix(); cam.apply(ctx)
            ux, uy = ctx.user_to_device(px + 10, py - 80); ctx.identity_matrix()
            r = lerp(1300, 0, ease(clamp((T - 27.0) / 1.6)) ** 0.9)
            ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.rectangle(0, 0, W, H); ctx.arc(ux, uy, max(r, 0.1), 0, 2 * math.pi)
            ctx.set_source_rgb(0.04, 0.03, 0.08); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    ctx.identity_matrix()

# ------------------------------------------------------------------ music and sound effects (synthesised, no samples)
SR = 48000
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, harm=((1, 1),), a=0.005, d=0.3, vib=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * f * t + (vib * np.sin(2 * np.pi * 5.5 * t) if vib else 0)
    return sum(w * np.sin(k * ph) for k, w in harm) * env(n, a, d)
def xylo(f, dur=0.35): return tone(f, dur, ((1, 1), (4, 0.25), (10, 0.06)), 0.002, 0.12)
def pluck(f, dur=0.4):
    n = int(dur * SR); p = max(2, int(SR / f)); buf = np.random.default_rng(int(f)).uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n): out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * env(n, 0.001, 0.25)
def brass(f, dur, d=0.6): return tone(f, dur, tuple((k, 1 / k ** 1.3) for k in range(1, 9)), 0.025, d, vib=0.15)
def glide(f0, f1, dur, vib=0.0, harm=((1, 1), (2, 0.2))):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 * (f1 / f0) ** (t / dur) * (1 + vib * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR; return sum(w * np.sin(k * ph) for k, w in harm) * np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05)
def noise(dur, d=0.2, hp=True, seed=0):
    n = int(dur * SR); x = np.random.default_rng(seed).uniform(-1, 1, n)
    if hp: x = np.diff(x, prepend=0)
    return x * env(n, 0.001, d)
def boing(dur=0.6, f=240):
    n = int(dur * SR); t = np.arange(n) / SR; fr = f * (1 + 0.35 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 3))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, 0.002, 0.35)
def padsum(*xs):
    n = max(len(x) for x in xs); out = np.zeros(n)
    for x in xs: out[:len(x)] += x
    return out
def bonk():
    return padsum(glide(160, 45, 0.35, harm=((1, 1), (3, 0.3))) * env(int(0.35 * SR), 0.001, 0.15) * 1.4, tone(900, 0.12, ((1, 1), (2.7, 0.5)), 0.001, 0.03))
def thud(): return padsum(glide(110, 38, 0.3) * env(int(0.3 * SR), 0.001, 0.12) * 1.5, noise(0.2, 0.05, False, 3) * 0.3)
def wood(f=1300): return tone(f, 0.1, ((1, 1), (2.4, 0.4)), 0.0005, 0.025)
def zip_(up=True, dur=0.3): return glide(500 if up else 2600, 2600 if up else 500, dur, harm=((1, 0.6),)) * 0.6 + noise(dur, 0.1, True, 9) * 0.25
def chirp(): return glide(2600, 3800, 0.08) * 0.4
def raspberry(dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR; sq = np.sign(np.sin(2 * np.pi * (70 + 20 * np.sin(2 * np.pi * 9 * t)) * t))
    return (sq * 0.5 + noise(dur, 1, True, 4) * 0.3) * np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05) * 0.5
def snore(dur=4.0):
    n = int(dur * SR); t = np.arange(n) / SR; amp = np.clip(np.sin(2 * np.pi * 0.45 * t), 0, 1) ** 2
    return (np.random.default_rng(1).uniform(-1, 1, n) * 0.25 + np.sin(2 * np.pi * 90 * t) * 0.5) * amp * 0.35
N = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def nf(name, octv): return N[name] * 2 ** (octv - 4)
def score():
    mix = np.zeros(int(TOTAL * SR) + SR)
    def at(t, x, g=1.0):
        i = int(t * SR); j = min(len(mix), i + len(x)); mix[i:j] += x[:j - i] * g
    # A: sneaky tiptoe (pizzicato on every step, xylophone plinks), snoring
    at(0.0, snore(4.0), 0.6)
    seq = [('C', 3), ('G', 2), ('D#', 3), ('G', 2), ('C', 3), ('G', 2), ('F', 3), ('D#', 3)]
    for i in range(8):
        tt = 0.05 + i * 0.5; at(tt, pluck(nf(*seq[i])), 0.9); at(tt + 0.25, xylo(nf(seq[i][0], 5)), 0.25)
    # B: suspense, tongue lick, the reveal, peck, take, whistle up, fall, land
    for i, (nn, o) in enumerate((('C', 3), ('C#', 3), ('D', 3), ('D#', 3))): at(4.0 + i * 0.5, brass(nf(nn, o), 0.5, 0.3), 0.35)
    at(5.2, tone(nf('G', 2), 0.65, ((1, 1), (2, 0.5)), 0.05, 0.6, vib=2.0), 0.5)   # tremolo creep
    at(5.82, xylo(nf('A', 6)), 0.5); at(5.95, xylo(nf('A', 6)), 0.4)
    at(6.18, wood(1500), 1.0)
    for nn in ('C', 'D#', 'F#', 'A'): at(6.25, brass(nf(nn, 4), 0.5, 0.25), 0.35)
    at(6.45, glide(500, 2400, 0.45, vib=0.03), 0.6)
    for k, nn in enumerate(('C', 'E', 'G', 'C')): at(6.95 + k * 0.14, xylo(nf(nn, 5 + (k == 3))), 0.45)   # chick giggles
    for k in range(4): at(7.0 + k * 0.17, chirp(), 0.8)
    at(7.5, glide(2400, 400, 0.28), 0.5); at(7.77, thud(), 1.0); at(7.79, boing(0.5, 180), 0.5)
    # C: angry stomps, steam hiss, raspberry, zip
    for k, nn in enumerate(('C', 'C', 'D#', 'C')): at(8.05 + k * 0.22, brass(nf(nn, 2), 0.2, 0.12), 0.7)
    at(8.0, noise(1.4, 0.8, True, 7) * 0.15, 1.0)
    at(8.75, thud(), 0.8); at(8.82, raspberry(0.5), 0.9); at(9.48, zip_(True, 0.28), 0.9)
    # D: galop chase, 168 bpm
    beat = 60 / 168
    prog = [('C', 'G'), ('G', 'D'), ('C', 'G'), ('G', 'D'), ('F', 'C'), ('C', 'G'), ('G', 'D'), ('C', 'G')]
    mel = ['E', 'G', 'C', 'E', 'D', 'F', 'B', 'D', 'E', 'G', 'C', 'G', 'F', 'D', 'B', 'G']
    def galop(t0, t1, seed=0, faster=1.0):
        b = beat / faster; i = 0; tt = t0
        while tt < t1 - 0.05:
            root, fifth = prog[(i // 4) % len(prog)]
            at(tt, pluck(nf(root if i % 2 == 0 else fifth, 2), 0.3), 0.9)
            at(tt + b / 2, noise(0.1, 0.05, True, i + seed) * 0.6, 0.7)             # snare on the "and"
            for h in range(2):
                m = mel[(2 * i + h) % len(mel)]; at(tt + h * b / 2, xylo(nf(m, 5), 0.2), 0.4)
                at(tt + h * b / 2, brass(nf(m, 4), b / 2, 0.08), 0.18)
            i += 1; tt += b
    at(10.0, brass(nf('C', 4), 0.3, 0.2), 0.5); at(10.0, noise(0.5, 0.3, True, 30) * 0.5, 0.6)   # cymbal to launch
    galop(10.15, 13.75)
    at(13.8, noise(0.65, 0.4, False, 11) * 0.4, 1.0); at(13.8, glide(2200, 1800, 0.6, harm=((1, 0.3),)), 0.5)   # skid
    at(14.42, thud(), 0.5)
    at(14.5, xylo(nf('G', 5)), 0.4); at(14.62, xylo(nf('E', 5)), 0.4)
    at(14.9, wood(1100), 0.8); at(15.2, glide(900, 1400, 0.25), 0.4); at(15.5, zip_(True, 0.25), 0.9)
    at(15.9, glide(1300, 900, 0.2), 0.4); at(16.0, boing(0.5, 300), 0.7); at(16.02, noise(0.2, 0.08, True, 12), 0.6)
    for nn in ('G', 'B', 'D'): at(16.0, brass(nf(nn, 4), 0.35, 0.2), 0.3)
    at(16.2, glide(700, 300, 0.3, harm=((1, 0.5),)), 0.3)
    at(16.5, noise(0.5, 0.3, True, 31) * 0.5, 0.6)
    galop(16.5, HIT, seed=50, faster=1.15)
    # E: bonk, crash, trunk twang, fall whistle, thud, pop, birdies, wah-wah
    at(HIT, bonk(), 1.3); at(HIT, noise(1.3, 0.6, True, 13) * 0.6, 0.9)
    at(HIT + 0.05, boing(0.7, 110), 0.6)
    at(21.0, glide(1800, 300, 0.6, vib=0.02), 0.5); at(21.58, thud(), 1.1)
    at(22.1, boing(0.45, 420), 0.7); at(22.45, glide(300, 900, 0.3), 0.3)
    for k in range(20): at(22.5 + k * 0.32, chirp(), 0.5)
    for k, nn in enumerate((('G', 3), ('F#', 3), ('F', 3), ('E', 3))):
        at(22.7 + k * 0.42, brass(nf(*nn), 0.42 if k < 3 else 1.0, 0.5 if k < 3 else 0.9) * (1 + 0.5 * np.sin(2 * np.pi * 7 * np.arange(int((0.42 if k < 3 else 1.0) * SR)) / SR)), 0.5)
    at(23.2, xylo(nf('C', 6)), 0.3); at(23.35, xylo(nf('E', 6)), 0.3); at(23.5, xylo(nf('G', 6)), 0.3)
    # F: hop, wave tune, iris, fanfare
    at(25.0, glide(600, 1600, 0.5), 0.4); at(25.55, wood(900), 0.6)
    tune = [('C', 5), ('E', 5), ('G', 5), ('E', 5), ('F', 5), ('A', 5), ('G', 5), ('E', 5), ('D', 5), ('G', 5), ('C', 6)]
    for k, nn in enumerate(tune):
        at(25.8 + k * 0.2, xylo(nf(*nn), 0.3), 0.5); at(25.8 + k * 0.2, pluck(nf(nn[0], 3), 0.3), 0.4 if k % 2 == 0 else 0)
    at(26.65, tone(2200, 0.15, ((1, 1),), 0.001, 0.05), 0.3)      # wink "ting"
    at(27.0, glide(1800, 500, 1.5, harm=((1, 0.5),)), 0.25)
    for nn, o in (('C', 4), ('E', 4), ('G', 4), ('C', 5)): at(28.6, brass(nf(nn, o), 1.4, 1.0), 0.35)
    at(28.6, noise(1.2, 0.6, True, 40) * 0.4, 0.7); at(28.6, pluck(nf('C', 2), 1.0), 1.0)
    mix = mix[:int(TOTAL * SR)]; mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.9
    return mix
def write_wav(path, x):
    y = (np.clip(x, -1, 1) * 32767).astype(np.int16); st = np.stack([y, y], 1)
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

def main():
    out = sys.argv[1]; t0 = time.time()
    L = build_layers(); TREE = painted_tree()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    pic, aud = out + '.pic.mp4', out + '.aud.wav'
    write_wav(aud, score()); t_audio = round(time.time() - t0)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', pic], stdin=subprocess.PIPE)
    n = int(TOTAL * FPS)
    for f in range(n):
        ctx.identity_matrix(); ctx.set_source_rgb(0, 0, 0); ctx.paint()
        frame(ctx, L, TREE, f / FPS, f); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    font = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'NotoSansEthiopic.ttf')
    tt = out + '.title.txt'; open(tt, 'w').write('ጮምቤ ልጆች')
    vf = (f"drawtext=fontfile={font}:textfile={tt}:fontsize=150:fontcolor=0xFFD84A:borderw=10:bordercolor=0x3B2314:"
          f"x=(w-tw)/2:y=(h-th)/2:alpha='min(1,(t-28.7)/0.3)':enable='gte(t,28.7)'")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', pic, '-i', aud, '-vf', vf, '-af', 'loudnorm=I=-16:TP=-1.5',
                    '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    for p in (pic, aud, tt): os.remove(p)
    print(json.dumps({'frames': n, 'audio_sec': t_audio, 'total_sec': round(time.time() - t0), 'length_sec': TOTAL}))

if __name__ == '__main__':
    if sys.argv[1] == '--still':
        L = build_layers(); TREE = painted_tree(); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        for T in map(float, sys.argv[3:]):
            ctx.identity_matrix(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, L, TREE, T, int(T * FPS)); surf.write_to_png(f'{sys.argv[2]}/c_{T:05.2f}.png')
    else:
        main()
