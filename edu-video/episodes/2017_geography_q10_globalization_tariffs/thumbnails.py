"""2017 Geography Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (brick tariff wall, factory, city, village, crate, coin, chip, globe,
T-shirt, map pin).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a tariff wall and a factory arrow side by side, each with a "?" — which one is
    globalization? Neither is marked, the answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q10" tag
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
QNO, YEAR = 10, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_RICH = "#60A5FA"     # developed countries
C_DEV = "#FBBF24"      # developing countries (the market we watch)
C_WALL = "#F97316"     # tariff / the wall
C_FDI = "#C084FC"      # factories / multinational companies (FDI)
C_GOODS = "#A3E635"    # goods / trade flows
C_CASH = "#FCD34D"     # investment / capital
C_TECH = "#22D3EE"     # technology
C_GLOB = "#F472B6"     # globalization / the links
C_KEY = "#FDBA74"      # option key words
C_INK = "#F8FAFC"
DARK = "#1E293B"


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
def brick_wall(rows=4, cols=4, bw=0.42, bh=0.2, color=C_WALL, edge=DARK):
    """a brick wall, built bottom → top. .rows is a list of VGroups (bottom row first)."""
    rws = []
    for r in range(rows):
        off = (bw / 2) if r % 2 else 0.0
        n = cols if r % 2 == 0 else cols - 1
        row = VGroup(*[Rectangle(width=bw, height=bh, fill_color=color, fill_opacity=1, stroke_color=edge,
                                 stroke_width=2.5).move_to([off + (k - (cols - 1) / 2) * bw, r * bh, 0])
                       for k in range(n)])
        rws.append(row)
    g = VGroup(*rws)
    g.move_to(ORIGIN)
    g.rows = rws
    return g


def factory(s=1.0, color=C_FDI, dark=DARK):
    """a factory: saw-tooth roof, a chimney and windows."""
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
    return VGroup(chim, smoke, teeth, body, wins).move_to(ORIGIN).scale(s)


def city(s=1.0, color=C_RICH, dark=DARK):
    """developed: three tall towers with windows."""
    g = VGroup()
    for x, h in ((-0.42, 0.9), (0.0, 1.25), (0.42, 0.75)):
        t = Rectangle(width=0.36, height=h, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
        t.move_to([x, h / 2, 0])
        w = VGroup(*[Rectangle(width=0.08, height=0.08, fill_color="#E0F2FE", fill_opacity=0.9, stroke_width=0)
                     .move_to([x + dx, y, 0]) for dx in (-0.08, 0.08) for y in np.arange(0.18, h - 0.1, 0.22)])
        g.add(VGroup(t, w))
    return g.move_to(ORIGIN).scale(s)


def village(s=1.0, color=C_DEV, dark=DARK):
    """developing: two round huts with cone roofs and a green field."""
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


def crate(s=1.0, color=C_GOODS, dark=DARK):
    """goods: a box with a cross strap."""
    b = Square(side_length=0.5, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    st = VGroup(Line(b.get_corner(UL), b.get_corner(DR), color=dark, stroke_width=3),
                Line(b.get_corner(DL), b.get_corner(UR), color=dark, stroke_width=3))
    return VGroup(b, st).scale(s)


def coin(s=1.0, color=C_CASH, dark=DARK):
    c = Circle(radius=0.25, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    t = Text("$", font=LAT, font_size=26, color=dark, weight=BOLD).move_to(c)
    return VGroup(c, t).scale(s)


def chip(s=1.0, color=C_TECH, dark=DARK):
    """technology: a microchip with pins."""
    core = Square(side_length=0.36, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    pins = VGroup()
    for k in (-0.1, 0.0, 0.1):
        for d in (UP, DOWN, LEFT, RIGHT):
            a = d * 0.18 + (RIGHT if d[1] != 0 else UP) * k
            pins.add(Line(a, a + d * 0.1, color=color, stroke_width=3))
    return VGroup(pins, core).scale(s)


def globe(s=1.0, color=C_GLOB):
    c = Circle(radius=0.5, stroke_color=color, stroke_width=5, fill_color=color, fill_opacity=0.12)
    eq = Line(LEFT * 0.5, RIGHT * 0.5, color=color, stroke_width=3)
    lats = VGroup(*[Ellipse(width=1.0, height=0.36, stroke_color=color, stroke_width=2.5).shift(UP * y * 0)
                    for y in (0,)])
    mer = VGroup(*[Ellipse(width=w, height=1.0, stroke_color=color, stroke_width=2.5) for w in (0.36, 0.72)])
    return VGroup(c, eq, lats, mer).scale(s)


def tshirt(s=1.0, color="#F8FAFC", dark=DARK):
    pts = [[-0.18, 0.3, 0], [-0.42, 0.18, 0], [-0.5, -0.02, 0], [-0.32, -0.08, 0], [-0.28, -0.35, 0],
           [0.28, -0.35, 0], [0.32, -0.08, 0], [0.5, -0.02, 0], [0.42, 0.18, 0], [0.18, 0.3, 0], [0.0, 0.2, 0]]
    return Polygon(*pts, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5).scale(s)


def pin(s=1.0, color=C_BAD):
    head = Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_color=DARK, stroke_width=3).move_to(UP * 0.2)
    tip = Polygon([-0.17, 0.08, 0], [0.17, 0.08, 0], [0, -0.32, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    dot = Circle(radius=0.08, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(head)
    return VGroup(tip, head, dot).scale(s)


# ---------------------------------------------------------------- thumbnail pictures
def wall_panel(s=1.0):
    """goods from abroad, a tariff wall, a developing-country market behind it (nothing decided)."""
    plate = RoundedRectangle(corner_radius=0.3, width=3.4, height=2.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=6)
    c0 = plate.get_center()
    w = brick_wall(5, 3, 0.36, 0.22).move_to(c0 + LEFT * 0.42 + DOWN * 0.42)
    vil = village(0.85).move_to(c0 + RIGHT * 0.95)
    vil.align_to(w, DOWN)
    bx = crate(0.85).move_to(c0 + LEFT * 1.28).align_to(w, DOWN)
    lab = Text("TARIFF %", font=LAT, font_size=26, color=WHITE, weight=HEAVY).next_to(w, UP, buff=0.12)
    lab.set_stroke(BLK, 4, background=True)
    return VGroup(plate, vil, w, bx, lab).scale(s)


def factory_panel(s=1.0):
    """a factory over a village and a city with a two-way arrow — which way? (no direction marked)."""
    plate = RoundedRectangle(corner_radius=0.3, width=3.4, height=2.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=6)
    c0 = plate.get_center()
    vil = village(0.75).move_to(c0 + LEFT * 1.0)
    vil.align_to(c0 + DOWN * 1.05, DOWN)
    cty = city(0.8).move_to(c0 + RIGHT * 1.0)
    cty.align_to(c0 + DOWN * 1.05, DOWN)
    da = DoubleArrow(vil.get_top() + UP * 0.15, cty.get_top() + UP * 0.12 + LEFT * 0.3, buff=0,
                     color=WHITE, stroke_width=7, tip_length=0.22)
    fac = factory(0.7).move_to(c0 + UP * 0.72)
    return VGroup(plate, vil, cty, da, fac).scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons (none highlighted): factory → city · wall with a down arrow · old clock · wall going up."""
    tiles = VGroup()

    def fac_to_city():
        return VGroup(factory(0.6), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=C_INK, stroke_width=7),
                      city(0.55)).arrange(RIGHT, buff=0.08)

    def wall_down():
        return VGroup(brick_wall(3, 3, 0.3, 0.18),
                      Arrow(UP * 0.4, DOWN * 0.4, buff=0, color=C_INK, stroke_width=8)).arrange(RIGHT, buff=0.15)

    def clock():
        c = Circle(radius=0.45, stroke_color=C_INK, stroke_width=6)
        return VGroup(c, Line(ORIGIN, UP * 0.3, color=C_INK, stroke_width=6),
                      Line(ORIGIN, LEFT * 0.22, color=C_INK, stroke_width=6),
                      Arrow(RIGHT * 0.6 + UP * 0.45, RIGHT * 0.6 + DOWN * 0.05, buff=0, color=C_INK, stroke_width=5,
                            path_arc=-1.2))

    def wall_up():
        return VGroup(brick_wall(3, 3, 0.3, 0.18),
                      Arrow(DOWN * 0.4, UP * 0.4, buff=0, color=C_INK, stroke_width=8)).arrange(RIGHT, buff=0.15)

    icons = {"A": fac_to_city, "B": wall_down, "C": clock, "D": wall_up}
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
    a, b = wall_panel(1.0), factory_panel(1.0)
    VGroup(a, b).arrange(RIGHT, buff=gap)
    q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b))
    return VGroup(a, b, glow(q, YEL, w=26), q).scale(s)


# ---------------------------------------------------------------- variant A: what does globalization do?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0E7490", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = bold("GLOBALIZATION", 92, YEL, stroke=12)
        h2 = amb("ምን ያመጣል?", 96)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        head.to_edge(LEFT, buff=0.5).set_y(mid + 0.35)
        pic = wall_panel(1.55)
        pic.move_to([3.45, mid + 0.2, 0])
        q = bold("?", 150, YEL, stroke=14)
        q.move_to(pic.get_corner(UR) + LEFT * 0.05).align_to(UP * (top - 0.15), UP)
        self.add(pic, glow(q, YEL, w=30), q, head, band)


# ---------------------------------------------------------------- variant B: tariff or factory?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("TARIFF", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("FACTORY?", 96, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, 10.6)).set_x(-0.6)
        row.set_y(top - 0.45 - row.height / 2)
        pic = duel(1.1, gap=1.4).next_to(row, DOWN, buff=0.35).set_x(-1.6)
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
        sub = bold("GLOBALIZATION", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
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
        h1 = bold("GLOBALIZATION", 92, YEL, stroke=12)
        h2 = amb("ምን ያመጣል?", 96)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.14)
        head.scale_to_fit_width(min(head.width, 6.4)).next_to(band, DOWN, buff=0.55).set_x(-0.3)
        a, b = wall_panel(1.0), factory_panel(1.0)
        pics = VGroup(a, b).arrange(DOWN, buff=0.55)
        pics.scale_to_fit_height(min(pics.height, 5.6)).next_to(head, DOWN, buff=0.55).set_x(-0.75)
        q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b)).set_x(pics.get_right()[0] + 0.35)
        tag = bold("TARIFF OR FACTORY?", 44, WHITE, stroke=9).next_to(pics, DOWN, buff=0.55).set_x(-0.3)
        self.add(pics, glow(q, YEL, w=26), q, head, tag, band)
