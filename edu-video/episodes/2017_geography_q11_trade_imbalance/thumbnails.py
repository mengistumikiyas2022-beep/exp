"""2017 Geography Q11 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (balance scale with crate stacks, factory, worker, city, village, crate,
coin, shopping cart).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a tipped trade scale, and "jobs abroad" next to "export reliance", each with a "?" —
    neither is marked, the answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q11" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes.

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR = 11, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_EXP = "#A3E635"      # exports (goods going out)
C_IMP = "#FB923C"      # imports (goods coming in)
C_BAL = "#F472B6"      # the balance of trade / the scale readout
C_HOME = "#FBBF24"     # our country, domestic market
C_ABR = "#60A5FA"      # foreign countries
C_FAC = "#C084FC"      # factories
C_JOB = "#22D3EE"      # workers / jobs
C_CASH = "#FCD34D"     # foreign currency
C_DEBT = "#FB7185"     # external debt
C_KEY = "#FDBA74"      # option key words
C_SCALE = "#CBD5E1"    # the scale itself (neutral metal)
C_INK = "#F8FAFC"
DARK = "#1E293B"
SKIN = "#C68642"


def bold(text, size, color=WHITE, font=LAT, stroke=10):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY if font == LAT else BOLD)
    return t.set_stroke(BLK, stroke, background=True)


def amb(text, size, color=WHITE, stroke=10):
    return bold(text, size, color, font=AM_FONT, stroke=stroke)


def background(scene, c1="#1E0B5C", c2="#7C2BEA"):
    w, h = config.frame_width, config.frame_height
    bg = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0)
    bg.set_fill(color=[c1, c2], opacity=1).set_sheen_direction(UR)
    rays = VGroup(*[Line(ORIGIN, rotate_vector(RIGHT * 14, a), stroke_width=60, color=WHITE, stroke_opacity=0.035)
                    for a in np.linspace(0, TAU, 18, endpoint=False)]).move_to(RIGHT * w * 0.22)
    scene.add(bg, rays)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ጂኦግራፊ · GEOGRAPHY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    side = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    qb_t = Text(f"Q{QNO}", font=LAT, font_size=84, color=WHITE, weight=HEAVY)
    qb = VGroup(RoundedRectangle(corner_radius=0.2, width=qb_t.width + 0.5, height=qb_t.height + 0.36, fill_color=C_BAD,
                                 fill_opacity=1, stroke_color=BLK, stroke_width=6), qb_t)
    qb_t.move_to(qb[0])
    if portrait:
        row2 = VGroup(side, qb).arrange(RIGHT, buff=0.35)
        content = VGroup(big, row2).arrange(DOWN, buff=0.22)
        content.scale_to_fit_width(min(content.width, w - 1.4))
        bar = RoundedRectangle(corner_radius=0.3, width=w - 0.6, height=content.height + 0.6, fill_color=YEL,
                               fill_opacity=1, stroke_color=BLK, stroke_width=8)
        return VGroup(bar, content.move_to(bar))
    div = Line(UP * 0.6, DOWN * 0.6, color=BLK, stroke_width=6)
    content = VGroup(big, div, side, qb).arrange(RIGHT, buff=0.35)
    content.scale_to_fit_width(min(content.width, w - 0.9))
    bar = Rectangle(width=w + 0.2, height=content.height + 0.5, fill_color=YEL, fill_opacity=1, stroke_width=0)
    edge = Line(bar.get_corner(DL), bar.get_corner(DR), color=BLK, stroke_width=10)
    band = VGroup(bar, edge, content.move_to(bar))
    return band.to_edge(UP, buff=0)


# ---------------------------------------------------------------- drawings (around ORIGIN, about 1 unit tall)
def crate(s=1.0, color=C_EXP, dark=DARK):
    """goods: a box with a cross strap."""
    b = Square(side_length=0.5, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    st = VGroup(Line(b.get_corner(UL), b.get_corner(DR), color=dark, stroke_width=3),
                Line(b.get_corner(DL), b.get_corner(UR), color=dark, stroke_width=3))
    return VGroup(b, st).scale(s)


def coin(s=1.0, color=C_CASH, dark=DARK):
    c = Circle(radius=0.25, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    t = Text("$", font=LAT, font_size=26, color=dark, weight=BOLD).move_to(c)
    return VGroup(c, t).scale(s)


def factory(s=1.0, color=C_FAC, dark=DARK):
    """a factory: saw-tooth roof, a chimney with smoke and lit windows. Parts: .smoke, .wins, .body."""
    body = Rectangle(width=1.2, height=0.55, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to([0, -0.2, 0])
    teeth = VGroup(*[Polygon([x, 0.075, 0], [x + 0.4, 0.075, 0], [x + 0.4, 0.38, 0], fill_color=color,
                             fill_opacity=1, stroke_color=dark, stroke_width=3) for x in (-0.6, -0.2, 0.2)])
    chim = Rectangle(width=0.16, height=0.5, fill_color="#94A3B8", fill_opacity=1, stroke_color=dark,
                     stroke_width=3).move_to([0.45, 0.32, 0])
    smoke = VGroup(*[Circle(radius=r, fill_color="#E2E8F0", fill_opacity=0.8, stroke_width=0).move_to([0.5 + dx, 0.68 + dy, 0])
                     for r, dx, dy in ((0.08, 0, 0), (0.1, 0.12, 0.12), (0.12, 0.28, 0.24))])
    wins = VGroup(*[Rectangle(width=0.18, height=0.16, fill_color="#FEF3C7", fill_opacity=1, stroke_width=0
                              ).move_to([x, -0.22, 0]) for x in (-0.36, 0.0, 0.36)])
    g = VGroup(chim, smoke, teeth, body, wins).move_to(ORIGIN).scale(s)
    g.smoke, g.wins, g.body, g.teeth = smoke, wins, body, teeth
    return g


def worker(s=1.0, color=C_JOB, dark=DARK):
    """a worker pictogram with a hard hat, bottom centre at the origin, about 1 unit tall."""
    body = RoundedRectangle(corner_radius=0.2, width=0.56, height=0.5, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3).move_to([0, 0.25, 0])
    head = Circle(radius=0.17, fill_color=SKIN, fill_opacity=1, stroke_color=dark, stroke_width=3).move_to([0, 0.68, 0])
    hat = VGroup(ArcBetweenPoints([-0.19, 0.76, 0], [0.19, 0.76, 0], angle=-PI * 0.9, fill_color=C_HOME,
                                  fill_opacity=1, stroke_color=dark, stroke_width=2),
                 Rectangle(width=0.46, height=0.06, fill_color=C_HOME, fill_opacity=1, stroke_color=dark,
                           stroke_width=2).move_to([0, 0.76, 0]))
    return VGroup(body, head, hat).scale(s, about_point=ORIGIN)


def city(s=1.0, color=C_ABR, dark=DARK):
    """a foreign country: three tall towers with windows."""
    g = VGroup()
    for x, h in ((-0.42, 0.9), (0.0, 1.25), (0.42, 0.75)):
        t = Rectangle(width=0.36, height=h, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
        t.move_to([x, h / 2, 0])
        w = VGroup(*[Rectangle(width=0.08, height=0.08, fill_color="#E0F2FE", fill_opacity=0.9, stroke_width=0)
                     .move_to([x + dx, y, 0]) for dx in (-0.08, 0.08) for y in np.arange(0.18, h - 0.1, 0.22)])
        g.add(VGroup(t, w))
    return g.move_to(ORIGIN).scale(s)


def village(s=1.0, color=C_HOME, dark=DARK):
    """our market: two round huts with cone roofs and a green field."""
    field = Rectangle(width=1.5, height=0.16, fill_color="#4ADE80", fill_opacity=1, stroke_color=dark, stroke_width=2
                      ).move_to([0, -0.08, 0])
    g = VGroup(field)
    for x, k in ((-0.35, 1.0), (0.35, 0.82)):
        wall = Rectangle(width=0.5 * k, height=0.38 * k, fill_color="#D6A06B", fill_opacity=1, stroke_color=dark,
                         stroke_width=3).move_to([x, 0.19 * k, 0])
        roof = Polygon([x - 0.36 * k, 0.38 * k, 0], [x + 0.36 * k, 0.38 * k, 0], [x, 0.8 * k, 0], fill_color=color,
                       fill_opacity=1, stroke_color=dark, stroke_width=3)
        door = Rectangle(width=0.12 * k, height=0.2 * k, fill_color=dark, fill_opacity=1, stroke_width=0
                         ).move_to([x, 0.1 * k, 0])
        g.add(VGroup(wall, roof, door))
    return g.move_to(ORIGIN).scale(s)


def cart(s=1.0, color=C_INK):
    """a shopping cart (consumption)."""
    basket = Polygon([-0.45, 0.25, 0], [0.45, 0.25, 0], [0.33, -0.15, 0], [-0.33, -0.15, 0], stroke_color=color,
                     stroke_width=6, fill_opacity=0)
    handle = Line([-0.45, 0.25, 0], [-0.6, 0.42, 0], color=color, stroke_width=6)
    base = Line([-0.33, -0.15, 0], [0.38, -0.15, 0], color=color, stroke_width=6).shift(DOWN * 0.1)
    wheels = VGroup(*[Circle(radius=0.07, color=color, stroke_width=5).move_to([x, -0.35, 0]) for x in (-0.25, 0.28)])
    return VGroup(basket, handle, base, wheels).scale(s)


# ---------------------------------------------------------------- the trade scale
SCALE_GEOM = dict(half=1.6, post=1.55, drop=0.62, pan_w=1.5, cs=0.42)


def slot(side, k, tilt, g=SCALE_GEOM):
    """centre of the k-th crate (0-based) on the left (-1) or right (+1) pan, scale built at ORIGIN (base bottom)."""
    piv = np.array([0.0, g["post"], 0.0])
    end = piv + side * g["half"] * np.array([np.cos(tilt), np.sin(tilt), 0.0])
    pan_y = end[1] - g["drop"]
    cs = g["cs"]
    row, col = divmod(k, 3)
    x = end[0] + (col - 1) * cs * 1.02 + (cs * 0.51 if row % 2 else 0.0)
    return np.array([x, pan_y + 0.06 + cs / 2 + row * cs * 1.0, 0.0])


def balance(tilt=0.0, n_left=0, n_right=0, c_left=C_EXP, c_right=C_IMP, g=SCALE_GEOM, color=C_SCALE, dark=DARK):
    """a two-pan scale, base bottom centre at ORIGIN. tilt < 0 tips the right pan down. Crates stack on the pans
    (3 per row). Rebuilt from scratch on every call, so it can sit inside always_redraw."""
    piv = np.array([0.0, g["post"], 0.0])
    u = np.array([np.cos(tilt), np.sin(tilt), 0.0])
    base = Polygon([-0.55, 0, 0], [0.55, 0, 0], [0.3, 0.16, 0], [-0.3, 0.16, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    post = Rectangle(width=0.14, height=g["post"] - 0.1, fill_color=color, fill_opacity=1, stroke_color=dark,
                     stroke_width=3).move_to([0, (g["post"] + 0.1) / 2, 0])
    beam = Line(piv - g["half"] * u, piv + g["half"] * u, color=color, stroke_width=9)
    knob = Circle(radius=0.1, fill_color=C_BAL, fill_opacity=1, stroke_color=dark, stroke_width=3).move_to(piv)
    needle = Line(piv, piv + 0.45 * np.array([-np.sin(tilt), np.cos(tilt), 0.0]), color=C_BAL, stroke_width=6)
    parts = VGroup(base, post, beam, needle, knob)
    pans = []
    for side, n, col in ((-1, n_left, c_left), (1, n_right, c_right)):
        end = piv + side * g["half"] * u
        py = end[1] - g["drop"]
        w = g["pan_w"]
        dish = Polygon([end[0] - w / 2, py, 0], [end[0] + w / 2, py, 0], [end[0] + w / 2 - 0.15, py - 0.14, 0],
                       [end[0] - w / 2 + 0.15, py - 0.14, 0], fill_color=color, fill_opacity=1, stroke_color=dark,
                       stroke_width=3)
        strings = VGroup(Line(end, [end[0] - w / 2 + 0.05, py, 0], color=color, stroke_width=3),
                         Line(end, [end[0] + w / 2 - 0.05, py, 0], color=color, stroke_width=3))
        stack = VGroup(*[crate(g["cs"] / 0.5, col).move_to(slot(side, k, tilt, g)) for k in range(int(n))])
        parts.add(strings, dish, stack)
        pans.append(dish)
    parts.pan_l, parts.pan_r = pans
    return parts


# ---------------------------------------------------------------- thumbnail pictures
def plate(w=3.4, h=2.6):
    return RoundedRectangle(corner_radius=0.3, width=w, height=h, fill_color=BLK, fill_opacity=0.55,
                            stroke_color=WHITE, stroke_width=6)


def scale_panel(s=1.0):
    """the trade scale tipped under a heavy pan: 3 green crates vs 7 orange ones (no labels, nothing decided)."""
    pl = plate(3.6, 2.9)
    sc = balance(-0.2, 3, 7).scale(0.78)
    sc.move_to(pl).shift(DOWN * 0.05)
    return VGroup(pl, sc).scale(s)


def jobs_panel(s=1.0):
    """a factory with two workers and a dashed arrow to a foreign city (which way do the jobs go?)."""
    pl = plate()
    c0 = pl.get_center()
    fac = factory(0.8).move_to(c0 + LEFT * 0.95 + UP * 0.35)
    ws = VGroup(worker(0.55), worker(0.55)).arrange(RIGHT, buff=0.08).next_to(fac, DOWN, buff=0.1)
    cty = city(0.95).move_to(c0 + RIGHT * 1.05 + UP * 0.05)
    arr = DashedVMobject(Arrow(fac.get_right() + RIGHT * 0.05, cty.get_left() + LEFT * 0.05 + DOWN * 0.25, buff=0.05,
                               color=WHITE, stroke_width=7, tip_length=0.22), num_dashes=7)
    return VGroup(pl, fac, ws, cty, arr).scale(s)


def export_panel(s=1.0):
    """our village with green crates leaving on an arrow (reliance on export?)."""
    pl = plate()
    c0 = pl.get_center()
    vil = village(0.9).move_to(c0 + LEFT * 0.85 + DOWN * 0.6)
    arr = Arrow(c0 + LEFT * 0.2 + DOWN * 0.05, c0 + RIGHT * 1.45 + DOWN * 0.05, buff=0, color=WHITE, stroke_width=8,
                tip_length=0.24)
    cr = VGroup(*[crate(0.62, C_EXP) for _ in range(3)]).arrange(RIGHT, buff=0.08).next_to(arr, UP, buff=0.08)
    cr.shift(LEFT * 0.1)
    return VGroup(pl, vil, cr, arr).scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons (none highlighted): cart with home goods · crates going out · factory → city ·
    workers walking into a city."""
    tiles = VGroup()

    def cart_home():
        cr = VGroup(crate(0.45, C_HOME), crate(0.45, C_HOME)).arrange(RIGHT, buff=0.04)
        ct = cart(1.0)
        cr.move_to(ct[0]).shift(UP * 0.2)
        return VGroup(cr, ct)

    def crates_out():
        return VGroup(VGroup(crate(0.5), crate(0.5)).arrange(UP, buff=0.04),
                      Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=C_INK, stroke_width=8)).arrange(RIGHT, buff=0.12)

    def fac_to_city():
        return VGroup(factory(0.6), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=C_INK, stroke_width=7),
                      city(0.55)).arrange(RIGHT, buff=0.08)

    def workers_in():
        return VGroup(VGroup(worker(0.5), worker(0.5)).arrange(RIGHT, buff=0.04),
                      Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=C_INK, stroke_width=7),
                      city(0.55)).arrange(RIGHT, buff=0.08)

    icons = {"A": cart_home, "B": crates_out, "C": fac_to_city, "D": workers_in}
    for L_ in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = icons[L_]()
        ic.scale_to_fit_width(side * 0.72)
        if ic.height > side * 0.58:
            ic.scale_to_fit_height(side * 0.58)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L_, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def duel(s=1.0, gap=0.9):
    """the two contenders side by side with a big '?' between them, neither marked."""
    a, b = jobs_panel(1.0), export_panel(1.0)
    VGroup(a, b).arrange(RIGHT, buff=gap)
    q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b))
    return VGroup(a, b, glow(q, YEL, w=26), q).scale(s)


# ---------------------------------------------------------------- variant A: what does the imbalance do?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0E7490", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = VGroup(bold("TRADE", 96, YEL, stroke=12), bold("IMBALANCE", 96, YEL, stroke=12)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        h2 = amb("ምን ያስከትላል?", 96)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        head.to_edge(LEFT, buff=0.5).set_y(mid + 0.35)
        pic = scale_panel(1.45)
        pic.move_to([3.55, mid + 0.25, 0])
        q = bold("?", 150, YEL, stroke=14)
        q.move_to(pic.get_corner(UR) + LEFT * 0.05).align_to(UP * (top - 0.15), UP)
        self.add(pic, glow(q, YEL, w=30), q, head, band)


# ---------------------------------------------------------------- variant B: jobs or exports?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("JOBS", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("EXPORT?", 96, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, 10.6)).set_x(-0.6)
        row.set_y(top - 0.45 - row.height / 2)
        pic = duel(1.3, gap=1.2).next_to(row, DOWN, buff=0.3).set_x(-1.25)
        self.add(pic, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("TRADE IMBALANCE", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.75).to_edge(RIGHT, buff=1.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0E7490", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("TRADE IMBALANCE", 84, YEL, stroke=12)
        h2 = amb("ምን ያስከትላል?", 96)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.14)
        head.scale_to_fit_width(min(head.width, 6.4)).next_to(band, DOWN, buff=0.55).set_x(-0.3)
        a, b = jobs_panel(1.0), export_panel(1.0)
        pics = VGroup(a, b).arrange(DOWN, buff=0.55)
        pics.scale_to_fit_height(min(pics.height, 5.6)).next_to(head, DOWN, buff=0.55).set_x(-0.75)
        q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b)).set_x(pics.get_right()[0] + 0.35)
        tag = bold("JOBS OR EXPORT?", 48, WHITE, stroke=9).next_to(pics, DOWN, buff=0.55).set_x(-0.3)
        self.add(pics, glow(q, YEL, w=26), q, head, tag, band)
