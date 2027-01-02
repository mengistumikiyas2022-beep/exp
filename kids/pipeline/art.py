"""Chombe Kids drawing kit: every character and prop is drawn from code with cairo.

Nothing here is traced or copied from anyone else's art. Coordinates are in a
1920x1080 design space; render.py scales for 9:16 Shorts.
"""
import math
import cairo

TAU = math.tau

# palette
SKY_TOP = (0.40, 0.74, 0.98)
SKY_BOT = (0.82, 0.94, 1.00)
HILL_BACK = (0.55, 0.80, 0.38)
HILL_FRONT = (0.38, 0.70, 0.27)
GROUND = (0.33, 0.62, 0.22)
SUN = (1.00, 0.85, 0.25)
CHOMBE = (0.35, 0.62, 0.95)
CHOMBE_DARK = (0.22, 0.45, 0.80)
CHOMBE_BELLY = (0.62, 0.82, 1.00)
INK = (0.13, 0.12, 0.18)
WHITE = (1, 1, 1)
CREAM = (1.0, 0.96, 0.86)
BOARD = (0.13, 0.42, 0.30)
BOARD_EDGE = (0.62, 0.40, 0.22)
TILE_COLORS = [(0.95, 0.33, 0.33), (1.0, 0.60, 0.15), (0.98, 0.80, 0.15), (0.35, 0.75, 0.35),
               (0.25, 0.65, 0.95), (0.50, 0.42, 0.90), (0.90, 0.40, 0.75)]

AM_FONT = "Noto Sans Ethiopic"
EN_FONT = "Fredoka"


def ease_out_back(x, s=1.70158):
    x = min(max(x, 0.0), 1.0) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def ease_in_out(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def rgb(cr, c, a=1.0):
    cr.set_source_rgba(c[0], c[1], c[2], a)


def shade(c, k):
    return tuple(min(1, max(0, v * k)) for v in c)


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -TAU / 4, 0)
    cr.arc(x + w - r, y + h - r, r, 0, TAU / 4)
    cr.arc(x + r, y + h - r, r, TAU / 4, TAU / 2)
    cr.arc(x + r, y + r, r, TAU / 2, 3 * TAU / 4)
    cr.close_path()


def outlined(cr, fill, line=INK, width=6):
    rgb(cr, fill)
    cr.fill_preserve()
    rgb(cr, line)
    cr.set_line_width(width)
    cr.stroke()


# ---------------------------------------------------------------- text
def text(cr, s, x, y, size, color=WHITE, font=AM_FONT, outline=INK, ow=None, anchor="c", bold=True, alpha=1.0):
    """Big friendly text: filled, with a thick rounded outline. anchor c|l|r at baseline-centre."""
    cr.save()
    if font == EN_FONT and has_ethiopic(s):
        font = AM_FONT
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)
    xb, yb, w, h, xa, ya = cr.text_extents(s)
    if anchor == "c":
        tx = x - (xb + w / 2)
    elif anchor == "r":
        tx = x - (xb + w)
    else:
        tx = x - xb
    ty = y - (yb + h / 2)
    cr.move_to(tx, ty)
    cr.text_path(s)
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if outline is not None:
        rgb(cr, outline, alpha)
        cr.set_line_width(ow if ow is not None else max(4, size * 0.09))
        cr.stroke_preserve()
    rgb(cr, color, alpha)
    cr.fill()
    cr.restore()
    return w


def has_ethiopic(s):
    return any(0x1200 <= ord(ch) <= 0x139F or 0x2D80 <= ord(ch) <= 0x2DDF for ch in s)


def text_width(cr, s, size, font=AM_FONT):
    cr.save()
    if font == EN_FONT and has_ethiopic(s):
        font = AM_FONT
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size)
    w = cr.text_extents(s)[2]
    cr.restore()
    return w


# ---------------------------------------------------------------- scenery
def sky(cr, W, H):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *SKY_TOP)
    g.add_color_stop_rgb(0.75, *SKY_BOT)
    cr.set_source(g)
    cr.paint()


def sun(cr, x, y, r, t):
    cr.save()
    cr.translate(x, y)
    cr.rotate(t * 0.25)
    rgb(cr, SUN, 0.55)
    for i in range(12):
        a = i * TAU / 12
        cr.move_to(math.cos(a - 0.12) * r * 1.15, math.sin(a - 0.12) * r * 1.15)
        cr.line_to(math.cos(a) * r * 1.75, math.sin(a) * r * 1.75)
        cr.line_to(math.cos(a + 0.12) * r * 1.15, math.sin(a + 0.12) * r * 1.15)
        cr.close_path()
    cr.fill()
    cr.restore()
    cr.arc(x, y, r, 0, TAU)
    outlined(cr, SUN, (0.95, 0.62, 0.10), 5)
    # smile
    cr.set_line_width(5)
    rgb(cr, (0.85, 0.45, 0.05))
    cr.arc(x, y + r * 0.05, r * 0.45, 0.2 * math.pi, 0.8 * math.pi)
    cr.stroke()
    for dx in (-0.3, 0.3):
        cr.arc(x + dx * r, y - r * 0.15, r * 0.08, 0, TAU)
        cr.fill()


def cloud(cr, x, y, s):
    cr.save()
    cr.translate(x, y)
    cr.scale(s, s)
    for cx, cy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (60, 18, 50)):
        cr.new_sub_path()
        cr.arc(cx, cy, r, 0, TAU)
    rgb(cr, WHITE, 0.95)
    cr.fill()
    cr.restore()


def hill(cr, W, H, base, amp, phase, color):
    cr.move_to(0, H)
    cr.line_to(0, base)
    n = 6
    for i in range(n):
        x0 = W * i / n
        x1 = W * (i + 1) / n
        y1 = base - amp * math.sin(phase + i * 1.7)
        cr.curve_to(x0 + (x1 - x0) * 0.4, base - amp * math.sin(phase + i * 1.7 - 0.8),
                    x0 + (x1 - x0) * 0.6, y1, x1, y1 if i < n - 1 else base)
    cr.line_to(W, H)
    cr.close_path()
    rgb(cr, color)
    cr.fill()


def acacia(cr, x, y, s, sway=0.0):
    cr.save()
    cr.translate(x, y)
    cr.scale(s, s)
    trunk = (0.45, 0.30, 0.18)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    rgb(cr, trunk)
    cr.set_line_width(18)
    cr.move_to(0, 0)
    cr.curve_to(-5, -80, 10, -140, 0, -200)
    cr.stroke()
    cr.set_line_width(10)
    for dx in (-70, 75):
        cr.move_to(0, -150)
        cr.curve_to(dx * 0.3, -180, dx * 0.7, -200, dx, -215)
        cr.stroke()
    cr.translate(sway * 6, 0)
    canopy = (0.30, 0.58, 0.20)
    cr.save()
    cr.translate(0, -235)
    cr.scale(1.0, 0.32)
    cr.arc(0, 0, 160, 0, TAU)
    cr.restore()
    rgb(cr, canopy)
    cr.fill()
    cr.save()
    cr.translate(0, -255)
    cr.scale(1.0, 0.26)
    cr.arc(10, 0, 130, 0, TAU)
    cr.restore()
    rgb(cr, shade(canopy, 1.2))
    cr.fill()
    cr.restore()


def tukul(cr, x, y, s):
    cr.save()
    cr.translate(x, y)
    cr.scale(s, s)
    wall = (0.85, 0.66, 0.45)
    rrect(cr, -90, -120, 180, 120, 14)
    outlined(cr, wall, shade(wall, 0.6), 5)
    rrect(cr, -28, -85, 56, 85, 26)
    outlined(cr, (0.42, 0.26, 0.14), shade(wall, 0.5), 4)
    roof = (0.80, 0.62, 0.25)
    cr.move_to(-125, -105)
    cr.line_to(0, -230)
    cr.line_to(125, -105)
    cr.curve_to(60, -95, -60, -95, -125, -105)
    outlined(cr, roof, shade(roof, 0.6), 5)
    rgb(cr, shade(roof, 0.75))
    cr.set_line_width(3)
    for i in range(-3, 4):
        cr.move_to(0, -225)
        cr.line_to(i * 32, -102)
        cr.stroke()
    cr.restore()


def landscape(cr, W, H, t, ground_y=None):
    """Ethiopian highland morning: sun, drifting clouds, hills, acacias, a tukul."""
    gy = ground_y if ground_y is not None else H * 0.80
    sky(cr, W, H)
    sun(cr, W * 0.86, H * 0.17, H * 0.075, t)
    for i, (x0, y, s, v) in enumerate(((200, 150, 0.9, 14), (900, 110, 1.1, 9), (1500, 230, 0.7, 18))):
        x = (x0 + t * v) % (W + 400) - 200
        cloud(cr, x * W / 1920, y * H / 1080, s * H / 1080)
    hill(cr, W, H, gy - H * 0.17, H * 0.05, 0.3, HILL_BACK)
    acacia(cr, W * 0.10, gy - H * 0.06, 0.9 * H / 1080, math.sin(t * 1.3))
    tukul(cr, W * 0.80, gy - H * 0.03, 0.75 * H / 1080)
    acacia(cr, W * 0.93, gy + H * 0.01, 0.75 * H / 1080, math.sin(t * 1.1 + 1))
    hill(cr, W, H, gy, H * 0.025, 1.4, HILL_FRONT)
    # flowers
    for i in range(14):
        fx = (i * 137.5) % W
        fy = gy + 30 + (i * 53) % int(H - gy - 40 if H - gy > 60 else 20)
        col = TILE_COLORS[i % 7]
        for k in range(5):
            a = k * TAU / 5
            cr.arc(fx + math.cos(a) * 7, fy + math.sin(a) * 7, 6, 0, TAU)
            rgb(cr, col)
            cr.fill()
        cr.arc(fx, fy, 5, 0, TAU)
        rgb(cr, SUN)
        cr.fill()


# ---------------------------------------------------------------- Chombe
def chombe(cr, x, y, s, t, talk=0.0, wave=0.0, blink=False, look=0.0, squash=0.0):
    """Chombe: a round, fluffy, sky-blue monster with two cream horns and a big smile.
    (x, y) = feet centre. talk 0..1 opens the mouth. wave 0..1 raises the right arm."""
    cr.save()
    cr.translate(x, y)
    cr.scale(s * (1 + squash * 0.08), s * (1 - squash * 0.08))
    R = 150
    cy = -R - 40
    # shadow
    cr.save()
    cr.scale(1, 0.18)
    cr.arc(0, 0, R * 0.9, 0, TAU)
    cr.restore()
    rgb(cr, (0, 0, 0), 0.15)
    cr.fill()
    # feet
    for fx in (-60, 60):
        cr.save()
        cr.translate(fx, -18)
        cr.scale(1.0, 0.6)
        cr.arc(0, 0, 42, 0, TAU)
        cr.restore()
        outlined(cr, CHOMBE_DARK, INK, 6)
    # left arm (static)
    cr.save()
    cr.translate(-R * 0.92, cy + 30)
    cr.rotate(0.5 + math.sin(t * 2.0) * 0.06)
    rrect(cr, -26, -10, 52, 110, 26)
    outlined(cr, CHOMBE_DARK, INK, 6)
    cr.restore()
    # right arm (waves)
    cr.save()
    cr.translate(R * 0.92, cy + 30)
    ang = -0.5 - wave * (2.2 + 0.35 * math.sin(t * 12))
    cr.rotate(ang)
    rrect(cr, -26, -10, 52, 110, 26)
    outlined(cr, CHOMBE_DARK, INK, 6)
    cr.restore()
    # horns
    for sx in (-1, 1):
        cr.move_to(sx * 55, cy - R * 0.80)
        cr.curve_to(sx * 70, cy - R * 1.15, sx * 95, cy - R * 1.25, sx * 105, cy - R * 1.22)
        cr.curve_to(sx * 100, cy - R * 1.05, sx * 100, cy - R * 0.85, sx * 92, cy - R * 0.70)
        cr.close_path()
        outlined(cr, CREAM, INK, 6)
    # fluffy body: circle with fur bumps
    n = 30
    cr.new_path()
    for i in range(n + 1):
        a = i * TAU / n
        wob = 1 + 0.035 * math.sin(a * 3 + t * 2)
        r1 = R * wob
        px, py = math.cos(a) * r1, cy + math.sin(a) * r1
        if i == 0:
            cr.move_to(px, py)
        else:
            am = (i - 0.5) * TAU / n
            r2 = R * 1.08 * wob
            cr.curve_to(math.cos(am - 0.05) * r2, cy + math.sin(am - 0.05) * r2,
                        math.cos(am + 0.05) * r2, cy + math.sin(am + 0.05) * r2, px, py)
    cr.close_path()
    g = cairo.RadialGradient(-50, cy - 60, 20, 0, cy, R * 1.1)
    g.add_color_stop_rgb(0, *shade(CHOMBE, 1.18))
    g.add_color_stop_rgb(1, *CHOMBE)
    cr.set_source(g)
    cr.fill_preserve()
    rgb(cr, INK)
    cr.set_line_width(7)
    cr.stroke()
    # belly
    cr.save()
    cr.translate(0, cy + R * 0.42)
    cr.scale(1.0, 0.72)
    cr.arc(0, 0, R * 0.55, 0, TAU)
    cr.restore()
    rgb(cr, CHOMBE_BELLY, 0.9)
    cr.fill()
    # cheeks
    for sx in (-1, 1):
        cr.arc(sx * 95, cy + 25, 22, 0, TAU)
        rgb(cr, (1.0, 0.55, 0.65), 0.55)
        cr.fill()
    # eyes
    for sx in (-1, 1):
        ex, ey = sx * 52, cy - 35
        if blink:
            cr.set_line_width(7)
            rgb(cr, INK)
            cr.arc(ex, ey + 5, 26, 0.15 * math.pi, 0.85 * math.pi)
            cr.stroke()
            continue
        cr.save()
        cr.translate(ex, ey)
        cr.scale(1, 1.15)
        cr.arc(0, 0, 36, 0, TAU)
        cr.restore()
        outlined(cr, WHITE, INK, 6)
        px = ex + look * 12
        cr.arc(px, ey + 4, 20, 0, TAU)
        rgb(cr, (0.40, 0.24, 0.12))
        cr.fill()
        cr.arc(px, ey + 4, 11, 0, TAU)
        rgb(cr, INK)
        cr.fill()
        cr.arc(px - 7, ey - 5, 7, 0, TAU)
        rgb(cr, WHITE)
        cr.fill()
    # mouth
    mo = 8 + 40 * talk
    my = cy + 45
    cr.move_to(-58, my)
    cr.curve_to(-30, my + 10 + mo * 0.3, 30, my + 10 + mo * 0.3, 58, my)
    cr.curve_to(40, my + mo + 25, -40, my + mo + 25, -58, my)
    cr.close_path()
    outlined(cr, (0.45, 0.08, 0.15), INK, 6)
    # tongue
    if mo > 14:
        cr.save()
        cr.translate(0, my + mo + 6)
        cr.scale(1, 0.55)
        cr.arc(0, 0, 26, math.pi, TAU)
        cr.restore()
        rgb(cr, (1.0, 0.45, 0.50))
        cr.fill()
    # teeth
    for tx in (-22, 22):
        rrect(cr, tx - 11, my + 3, 22, 18, 5)
        rgb(cr, WHITE)
        cr.fill()
    cr.restore()


# ---------------------------------------------------------------- Bubu
def bubu(cr, x, y, s, t, hop=0.0, bleat=0.0, flip=False, blink=False):
    """Bubu: a small white kid goat with brown ears, tiny horns and a red collar with a bell."""
    cr.save()
    cr.translate(x, y)
    if flip:
        cr.scale(-1, 1)
    lift = abs(math.sin(hop * math.pi)) * 70
    cr.save()
    cr.scale(1, 0.18)
    cr.arc(0, 0, 90 * s * (1 - lift / 200), 0, TAU)
    cr.restore()
    rgb(cr, (0, 0, 0), 0.13)
    cr.fill()
    cr.translate(0, -lift * s)
    cr.scale(s, s)
    body = (0.98, 0.98, 0.96)
    brown = (0.55, 0.36, 0.22)
    # legs
    leg_k = math.sin(hop * TAU) * 0.25
    for lx, ph in ((-55, 0), (-25, 1), (35, 1), (62, 0)):
        cr.save()
        cr.translate(lx, -70)
        cr.rotate(leg_k * (1 if ph else -1))
        rrect(cr, -11, 0, 22, 70, 10)
        outlined(cr, body, INK, 5)
        rrect(cr, -12, 56, 24, 16, 6)
        rgb(cr, (0.30, 0.22, 0.18))
        cr.fill()
        cr.restore()
    # tail
    cr.move_to(-95, -125)
    cr.curve_to(-125, -150 + math.sin(t * 9) * 8, -120, -170, -105, -165)
    cr.close_path()
    outlined(cr, body, INK, 5)
    # body
    cr.save()
    cr.translate(0, -110)
    cr.scale(1.0, 0.62)
    cr.arc(0, 0, 100, 0, TAU)
    cr.restore()
    outlined(cr, body, INK, 6)
    # brown patch
    cr.save()
    cr.translate(-30, -125)
    cr.scale(1.0, 0.6)
    cr.arc(0, 0, 30, 0, TAU)
    cr.restore()
    rgb(cr, brown, 0.85)
    cr.fill()
    # head
    hx, hy = 85, -185
    # neck, collar + bell (under the head)
    cr.save()
    cr.translate(62, -140)
    cr.rotate(-0.75)
    rrect(cr, -26, -34, 52, 68, 22)
    outlined(cr, body, INK, 5)
    rrect(cr, -30, -2, 60, 18, 9)
    outlined(cr, (0.88, 0.15, 0.18), INK, 4)
    cr.restore()
    cr.arc(50, -112, 12, 0, TAU)
    outlined(cr, (1.0, 0.80, 0.15), INK, 4)
    cr.save()
    cr.translate(hx, hy)
    cr.rotate(-0.12 + 0.18 * bleat)
    # ears
    for sx, rot in ((-1, -0.7), (1, 0.7)):
        cr.save()
        cr.translate(sx * 42, -10)
        cr.rotate(rot + math.sin(t * 3 + sx) * 0.08)
        cr.scale(1.0, 0.45)
        cr.arc(sx * 25, 0, 30, 0, TAU)
        cr.restore()
        outlined(cr, brown, INK, 5)
    # horns
    for sx in (-1, 1):
        cr.move_to(sx * 14, -48)
        cr.curve_to(sx * 18, -78, sx * 30, -82, sx * 34, -76)
        cr.curve_to(sx * 30, -62, sx * 28, -52, sx * 26, -44)
        cr.close_path()
        outlined(cr, (0.85, 0.78, 0.62), INK, 4)
    cr.save()
    cr.scale(1.0, 1.05)
    cr.arc(0, 0, 52, 0, TAU)
    cr.restore()
    outlined(cr, body, INK, 6)
    # snout
    cr.save()
    cr.translate(0, 26)
    cr.scale(1.0, 0.7)
    cr.arc(0, 0, 32, 0, TAU)
    cr.restore()
    outlined(cr, (1.0, 0.86, 0.84), INK, 4)
    rgb(cr, INK)
    for nx in (-10, 10):
        cr.arc(nx, 20, 4, 0, TAU)
        cr.fill()
    mo = 4 + 22 * bleat
    cr.save()
    cr.translate(0, 38)
    cr.scale(1.0, max(mo, 3) / 12)
    cr.arc(0, 0, 10, 0, TAU)
    cr.restore()
    rgb(cr, (0.45, 0.08, 0.15))
    cr.fill()
    # eyes
    for sx in (-1, 1):
        if blink:
            rgb(cr, INK)
            cr.set_line_width(5)
            cr.arc(sx * 22, -10, 12, 0.15 * math.pi, 0.85 * math.pi)
            cr.stroke()
            continue
        cr.arc(sx * 22, -12, 16, 0, TAU)
        outlined(cr, WHITE, INK, 4)
        cr.arc(sx * 22 + 3, -10, 9, 0, TAU)
        rgb(cr, INK)
        cr.fill()
        cr.arc(sx * 22, -14, 3.5, 0, TAU)
        rgb(cr, WHITE)
        cr.fill()
    cr.restore()
    cr.restore()


# ---------------------------------------------------------------- props
def board(cr, x, y, w, h):
    rrect(cr, x - 16, y - 16, w + 32, h + 32, 28)
    outlined(cr, BOARD_EDGE, INK, 7)
    rrect(cr, x, y, w, h, 18)
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0, *shade(BOARD, 1.15))
    g.add_color_stop_rgb(1, BOARD[0], BOARD[1], BOARD[2])
    cr.set_source(g)
    cr.fill()


def tile(cr, cx, cy, size, letter, color, scale=1.0, lit=False, alpha=1.0):
    cr.save()
    cr.translate(cx, cy)
    cr.scale(scale, scale)
    half = size / 2
    if lit:
        cr.arc(0, 0, size * 0.85, 0, TAU)
        rgb(cr, (1, 1, 0.6), 0.45 * alpha)
        cr.fill()
    rrect(cr, -half, -half + 8, size, size, size * 0.2)
    rgb(cr, shade(color, 0.6), alpha)
    cr.fill()
    rrect(cr, -half, -half, size, size, size * 0.2)
    rgb(cr, color, alpha)
    cr.fill_preserve()
    rgb(cr, INK, alpha)
    cr.set_line_width(5)
    cr.stroke()
    text(cr, letter, 0, 0, size * 0.66, WHITE, outline=INK, ow=size * 0.06, alpha=alpha)
    cr.restore()


def cow(cr, x, y, s, t):
    cr.save()
    cr.translate(x, y)
    cr.scale(s, s)
    body = (0.99, 0.99, 0.97)
    for lx in (-80, -45, 45, 80):
        rrect(cr, lx - 13, -80, 26, 80, 10)
        outlined(cr, body, INK, 5)
        rrect(cr, lx - 14, -14, 28, 16, 6)
        rgb(cr, INK)
        cr.fill()
    cr.move_to(-120, -150)
    cr.curve_to(-150, -120 + math.sin(t * 4) * 10, -150, -90, -140, -80)
    cr.set_line_width(7)
    rgb(cr, INK)
    cr.stroke()
    rrect(cr, -130, -200, 250, 135, 60)
    outlined(cr, body, INK, 6)
    for px, py, r in ((-60, -160, 28), (20, -120, 22), (70, -170, 18)):
        cr.save()
        cr.translate(px, py)
        cr.scale(1.2, 0.9)
        cr.arc(0, 0, r, 0, TAU)
        cr.restore()
        rgb(cr, INK)
        cr.fill()
    # udder
    cr.arc(10, -66, 18, 0, math.pi)
    rgb(cr, (1.0, 0.72, 0.75))
    cr.fill()
    # head
    cr.save()
    cr.translate(135, -205 + math.sin(t * 2) * 4)
    for sx in (-1, 1):
        cr.move_to(sx * 25, -45)
        cr.curve_to(sx * 40, -75, sx * 55, -70, sx * 50, -60)
        cr.close_path()
        outlined(cr, CREAM, INK, 4)
        cr.save()
        cr.translate(sx * 58, -25)
        cr.scale(1, 0.5)
        cr.arc(0, 0, 24, 0, TAU)
        cr.restore()
        outlined(cr, body, INK, 4)
    rrect(cr, -45, -55, 90, 110, 40)
    outlined(cr, body, INK, 6)
    rrect(cr, -42, 10, 84, 50, 24)
    outlined(cr, (1.0, 0.75, 0.78), INK, 5)
    rgb(cr, INK)
    for nx in (-14, 14):
        cr.arc(nx, 34, 5, 0, TAU)
        cr.fill()
    for ex in (-18, 18):
        cr.arc(ex, -18, 9, 0, TAU)
        cr.fill()
        cr.arc(ex - 3, -21, 3, 0, TAU)
        rgb(cr, WHITE)
        cr.fill()
        rgb(cr, INK)
    cr.restore()
    cr.restore()


def lemon(cr, x, y, s, t):
    cr.save()
    cr.translate(x, y - 110 * s)
    cr.scale(s, s)
    cr.rotate(math.sin(t * 2) * 0.08)
    cr.move_to(-120, 0)
    cr.curve_to(-110, -95, 110, -95, 120, 0)
    cr.curve_to(110, 95, -110, 95, -120, 0)
    cr.close_path()
    g = cairo.RadialGradient(-40, -40, 10, 0, 0, 130)
    g.add_color_stop_rgb(0, 1.0, 0.97, 0.55)
    g.add_color_stop_rgb(1, 0.98, 0.82, 0.10)
    cr.set_source(g)
    cr.fill_preserve()
    rgb(cr, INK)
    cr.set_line_width(6)
    cr.stroke()
    cr.arc(132, 0, 10, 0, TAU)
    outlined(cr, (0.98, 0.82, 0.10), INK, 4)
    # leaf
    cr.move_to(-100, -50)
    cr.curve_to(-140, -120, -60, -130, -60, -70)
    cr.close_path()
    outlined(cr, (0.35, 0.70, 0.25), INK, 4)
    # face
    rgb(cr, INK)
    for ex in (-30, 30):
        cr.arc(ex, -10, 8, 0, TAU)
        cr.fill()
    cr.set_line_width(5)
    cr.arc(0, 10, 25, 0.2 * math.pi, 0.8 * math.pi)
    cr.stroke()
    cr.restore()


def child(cr, x, y, s, t):
    """A smiling Ethiopian child with an afro, in a green t-shirt (generic, not a real person)."""
    cr.save()
    cr.translate(x, y)
    cr.scale(s, s)
    skin = (0.55, 0.36, 0.24)
    shirt = (0.20, 0.65, 0.35)
    for lx in (-28, 28):
        rrect(cr, lx - 16, -110, 32, 110, 12)
        outlined(cr, (0.25, 0.30, 0.55), INK, 5)
        rrect(cr, lx - 20, -14, 40, 18, 8)
        outlined(cr, (0.95, 0.30, 0.25), INK, 4)
    wave = math.sin(t * 6) * 0.3
    for sx in (-1, 1):
        cr.save()
        cr.translate(sx * 62, -215)
        cr.rotate(sx * (0.35 if sx < 0 else -2.4 + wave))
        rrect(cr, -14, -6, 28, 95, 14)
        outlined(cr, skin, INK, 5)
        cr.restore()
    rrect(cr, -70, -240, 140, 140, 40)
    outlined(cr, shirt, INK, 6)
    # neck + head
    cr.arc(0, -320, 72, 0, TAU)
    outlined(cr, skin, INK, 6)
    # afro
    cr.new_path()
    for i in range(14):
        a = math.pi + i * math.pi / 13
        cr.new_sub_path()
        cr.arc(math.cos(a) * 78, -345 + math.sin(a) * 70, 32, 0, TAU)
    rgb(cr, (0.12, 0.08, 0.06))
    cr.fill()
    rgb(cr, INK)
    for ex in (-25, 25):
        cr.arc(ex, -318, 9, 0, TAU)
        cr.fill()
        cr.arc(ex - 3, -321, 3, 0, TAU)
        rgb(cr, WHITE)
        cr.fill()
        rgb(cr, INK)
    cr.move_to(-28, -290)
    cr.curve_to(-15, -268, 15, -268, 28, -290)
    cr.close_path()
    outlined(cr, (0.45, 0.08, 0.15), INK, 4)
    cr.restore()


def confetti(cr, W, H, t, t0):
    k = t - t0
    if k < 0 or k > 3.5:
        return
    for i in range(70):
        x = (i * 97.3) % W
        y = -40 + (k * (220 + (i * 37) % 160)) + math.sin(k * 4 + i) * 20
        if y > H:
            continue
        cr.save()
        cr.translate(x + math.sin(k * 2 + i) * 30, y)
        cr.rotate(k * 5 + i)
        rgb(cr, TILE_COLORS[i % 7], max(0, 1 - max(0, k - 2.5)))
        cr.rectangle(-9, -5, 18, 10)
        cr.fill()
        cr.restore()


def subtitle(cr, W, H, am, en, alpha=1.0):
    if not am:
        return
    size = 52 * H / 1080
    w = max(text_width(cr, am, size), text_width(cr, en or "", size * 0.55, EN_FONT) if en else 0)
    bw = w + 80 * H / 1080
    bh = (118 if en else 86) * H / 1080
    x = W / 2 - bw / 2
    y = H - bh - 26 * H / 1080
    rrect(cr, x, y, bw, bh, 26 * H / 1080)
    rgb(cr, (0.10, 0.10, 0.18), 0.72 * alpha)
    cr.fill()
    text(cr, am, W / 2, y + 46 * H / 1080, size, WHITE, outline=None, alpha=alpha)
    if en:
        text(cr, en, W / 2, y + 92 * H / 1080, size * 0.55, (1.0, 0.92, 0.55), font=EN_FONT,
             outline=None, alpha=alpha)
