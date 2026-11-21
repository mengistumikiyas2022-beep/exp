"""2017 History Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (Red Sea map, Egyptian ship, cargo, papyrus, source icons).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the Egyptian papyrus names someone in a cartouche we cannot read; the answer is NOT shown
  * series identity in the same place every episode: yellow exam band, red "Q3" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, C_VX  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 3, "2017", "punt egyptian sources"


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
    l2 = Text("ታሪክ · HISTORY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- shared drawings (also used by scenes.py)
C_EGY = "#FACC15"       # Egypt / Egyptian records / Punt (the answer's idea)
C_ADU = "#60A5FA"       # Adulis / Greek-Roman sources
C_DAM = "#FB923C"       # Damat / its own inscriptions
C_ZAG = "#C084FC"       # Zagwe / later Ethiopian sources
C_NILE = "#38BDF8"
SEA = "#174A7C"
SAND = "#6B5634"
SAND_EDGE = "#B89A62"
WALL = "#D9B77E"
CARVE = "#6B4A22"
INCENSE = "#22C55E"
MYRRH = "#E0862B"
EBONY = "#3F3A36"
PAPY = "#EBDCAE"

# simplified coastlines (lon, lat), clipped to the window lon 26–52, lat 2–32
WIN = (26.0, 52.0, 2.0, 32.0)
AFRICA = [(26, 31.3), (29.0, 30.9), (30.5, 31.45), (32.3, 31.3), (32.4, 30.3), (32.55, 29.95), (32.7, 29.6),
          (33.2, 28.6), (33.8, 27.3), (34.3, 26.3), (34.9, 25.1), (35.6, 23.9), (35.8, 23.0), (36.6, 22.2),
          (37.1, 21.0), (37.25, 19.6), (37.6, 18.7), (38.5, 18.0), (39.0, 16.8), (39.45, 15.6), (39.75, 15.2),
          (40.3, 14.7), (41.2, 13.8), (42.0, 13.2), (42.7, 12.8), (43.3, 12.4), (43.2, 11.6), (43.5, 11.2),
          (44.2, 10.4), (45.0, 10.45), (46.5, 10.8), (48.0, 11.2), (49.5, 11.4), (51.25, 11.8), (51.1, 10.5),
          (50.8, 9.3), (49.8, 7.5), (48.6, 5.5), (47.5, 4.0), (46.2, 2.6), (45.5, 2.0), (26, 2.0)]
ARABIA = [(32.6, 31.1), (34.2, 31.3), (34.9, 32.0), (52, 32.0), (52, 16.6), (50.0, 15.1), (48.5, 14.1),
          (46.5, 13.4), (45.0, 12.8), (43.9, 12.6), (43.45, 12.7), (43.2, 13.3), (42.95, 14.8), (42.7, 16.3),
          (42.0, 17.5), (41.2, 18.6), (40.2, 20.1), (39.15, 21.5), (38.9, 22.8), (38.1, 24.0), (37.4, 25.0),
          (36.6, 26.0), (35.8, 27.3), (35.0, 28.1), (34.9, 29.5), (34.55, 28.2), (34.25, 27.75), (33.6, 28.3),
          (33.2, 28.9), (32.75, 29.6), (32.6, 30.0)]
NILE = [(31.2, 30.6), (31.25, 30.0), (30.9, 28.5), (31.3, 27.2), (32.65, 25.7), (32.9, 24.1), (31.6, 22.0),
        (30.6, 20.0), (31.9, 18.2), (32.5, 15.6)]
BLUE_NILE = [(32.5, 15.6), (33.6, 13.6), (35.0, 12.5), (37.3, 12.0)]
ROUTE = [(34.25, 26.6), (35.6, 24.5), (37.0, 22.0), (38.3, 19.5), (39.5, 17.3), (40.4, 15.6), (40.95, 14.65)]
PLACES = {"thebes": (32.65, 25.7), "port": (34.15, 26.6), "punt": (40.4, 13.3), "adulis": (39.65, 15.27),
          "giza": (31.1, 29.9)}
ROUTE_KM = 1450      # ≈ length of ROUTE on the sphere (Mersa Gawasis → Eritrean coast), rounded


class RedSeaMap(VGroup):
    """Egypt (north) – Red Sea – Horn of Africa (south). ll(lon, lat) → scene point (equirectangular)."""

    def __init__(self, w=4.8):
        super().__init__()
        lo0, lo1, la0, la1 = WIN
        self.k = w / (lo1 - lo0)
        self.c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self.sea = Rectangle(width=w, height=(la1 - la0) * self.k, fill_color=SEA, fill_opacity=1,
                             stroke_color=SAND_EDGE, stroke_width=3)
        self.africa = Polygon(*[self.raw(*p) for p in AFRICA], fill_color=SAND, fill_opacity=1,
                              stroke_color=SAND_EDGE, stroke_width=3)
        self.arabia = Polygon(*[self.raw(*p) for p in ARABIA], fill_color="#54452E", fill_opacity=1,
                              stroke_color=SAND_EDGE, stroke_width=2.5)
        self.land = VGroup(self.africa, self.arabia)
        self.add(self.sea, self.land)

    def raw(self, lo, la):
        return (np.array([lo, la, 0]) - self.c0) * self.k

    def ll(self, lo, la):
        s = self.sea.width / (WIN[1] - WIN[0])
        return self.sea.get_center() + (np.array([lo, la, 0]) - self.c0) * s

    def line(self, pts, color, width=4, smooth=True):
        m = VMobject(stroke_color=color, stroke_width=width)
        if smooth:
            m.set_points_smoothly([self.ll(*p) for p in pts])
        else:
            m.set_points_as_corners([self.ll(*p) for p in pts])
        return m

    def nile(self, width=4):
        return VGroup(self.line(NILE, C_NILE, width), self.line(BLUE_NILE, C_NILE, width * 0.8))

    def route(self):
        return self.line(ROUTE, WHITE, 3)


def ship(s=1.0, hull="#B45309", sail="#F5ECD7", carved=False):
    """Egyptian sailing ship in profile (bow to the right): curved hull with upturned ends, wide square sail."""
    if carved:
        hull, sail = WALL, WALL
    ink = CARVE if carved else "#1F1A14"
    xs = np.linspace(-1, 1, 15)
    bottom = [np.array([x, -0.2 * (1 - x * x), 0]) for x in xs]
    top = [np.array([1.18, 0.42, 0]), np.array([0.95, 0.12, 0]), np.array([-0.95, 0.12, 0]), np.array([-1.2, 0.36, 0])]
    body = Polygon(*bottom, *top, fill_color=hull, fill_opacity=1, stroke_color=ink, stroke_width=3)
    mast = Line([0, 0.12, 0], [0, 1.25, 0], color=ink, stroke_width=4)
    sl = Rectangle(width=1.5, height=0.78, fill_color=sail, fill_opacity=1, stroke_color=ink, stroke_width=3)
    sl.move_to([0, 0.78, 0])
    yards = VGroup(Line([-0.85, 1.17, 0], [0.85, 1.17, 0]), Line([-0.85, 0.39, 0], [0.85, 0.39, 0])).set_stroke(ink, 4)
    oars = VGroup(*[Line([x, 0.0, 0], [x - 0.22, -0.42, 0], color=ink, stroke_width=2.5) for x in (-0.6, -0.3, 0.0, 0.3, 0.6)])
    rudder = Line([-0.95, 0.3, 0], [-1.25, -0.25, 0], color=ink, stroke_width=4)
    g = VGroup(oars, rudder, body, mast, sl, yards)
    g.deck_y = 0.12
    return g.scale(s)


def incense_tree(s=1.0, carved=False):
    pot = Polygon([-0.22, 0, 0], [0.22, 0, 0], [0.16, -0.28, 0], [-0.16, -0.28, 0],
                  fill_color=CARVE if carved else "#9A5B2E", fill_opacity=1, stroke_color="#1F1A14", stroke_width=2)
    trunk = Line([0, 0, 0], [0, 0.32, 0], color="#5B3A1E", stroke_width=5)
    leaves = VGroup(*[Circle(radius=r, fill_color=INCENSE, fill_opacity=1, stroke_color="#14532D", stroke_width=2)
                      .move_to([x, y, 0]) for x, y, r in ((-0.15, 0.42, 0.16), (0.15, 0.42, 0.16), (0, 0.58, 0.19))])
    return VGroup(trunk, leaves, pot).scale(s)


def myrrh(s=1.0):
    drops = VGroup()
    for x, y, r in ((-0.18, 0, 0.13), (0.18, 0, 0.13), (0, 0.18, 0.14), (0, -0.02, 0.12)):
        d = VGroup(Circle(radius=r, fill_color=MYRRH, fill_opacity=1, stroke_color="#7C2D12", stroke_width=2),
                   Triangle(fill_color=MYRRH, fill_opacity=1, stroke_width=0).scale(r * 0.7).next_to(
                       ORIGIN, UP, buff=r * 0.7)).move_to([x, y, 0])
        drops.add(d)
    shine = VGroup(*[Dot([x - 0.04, y + 0.05, 0], radius=0.025, color=WHITE) for x, y, _ in
                     ((-0.18, 0, 0), (0.18, 0, 0), (0, 0.18, 0))])
    return VGroup(drops, shine).scale(s)


def gold(s=1.0):
    rings = VGroup(*[Annulus(inner_radius=0.09, outer_radius=0.17, fill_color=C_EGY, fill_opacity=1,
                             stroke_color="#854D0E", stroke_width=2).move_to([x, y, 0])
                     for x, y in ((-0.2, 0), (0.2, 0), (0, 0.24))])
    bar = Polygon([-0.3, -0.2, 0], [0.3, -0.2, 0], [0.24, -0.06, 0], [-0.24, -0.06, 0], fill_color=C_EGY,
                  fill_opacity=1, stroke_color="#854D0E", stroke_width=2).shift(DOWN * 0.1)
    return VGroup(bar, rings).scale(s)


def ebony(s=1.0):
    logs = VGroup()
    for i, (x, y) in enumerate(((-0.0, -0.12), (0.05, 0.08), (-0.05, 0.28))):
        body = RoundedRectangle(corner_radius=0.08, width=0.8, height=0.17, fill_color=EBONY, fill_opacity=1,
                                stroke_color="#0C0A09", stroke_width=2).move_to([x, y, 0])
        end = Ellipse(width=0.12, height=0.17, fill_color="#78716C", fill_opacity=1, stroke_color="#0C0A09",
                      stroke_width=2).move_to(body.get_right())
        logs.add(VGroup(body, end))
    return logs.scale(s)


def glyph(kind, s=0.18, color=CARVE):
    """tiny hieroglyph-like signs (decorative, not a real text)."""
    w = 3
    if kind == "eye":
        g = VGroup(Ellipse(width=1.0, height=0.45, color=color, stroke_width=w), Dot(radius=0.1, color=color),
                   Line([0, -0.22, 0], [-0.1, -0.5, 0], color=color, stroke_width=w))
    elif kind == "bird":
        g = VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
            [[-0.5, 0, 0], [-0.2, 0.3, 0], [0.1, 0.25, 0], [0.45, 0.4, 0], [0.3, 0.1, 0], [0.4, -0.4, 0],
             [-0.1, -0.15, 0], [-0.5, 0, 0]])
    elif kind == "water":
        g = VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
            [[-0.5 + 0.125 * i, 0.12 * (-1) ** i, 0] for i in range(9)])
    elif kind == "ankh":
        g = VGroup(Ellipse(width=0.35, height=0.45, color=color, stroke_width=w).shift(UP * 0.3),
                   Line([0, 0.08, 0], [0, -0.5, 0], color=color, stroke_width=w),
                   Line([-0.3, 0.05, 0], [0.3, 0.05, 0], color=color, stroke_width=w))
    elif kind == "reed":
        g = VGroup(Line([0, -0.5, 0], [0, 0.4, 0], color=color, stroke_width=w),
                   Ellipse(width=0.22, height=0.4, color=color, stroke_width=w).move_to([0.1, 0.35, 0]))
    else:  # sun
        g = VGroup(Circle(radius=0.3, color=color, stroke_width=w), Dot(radius=0.07, color=color))
    return g.scale(s / 0.5)


GLYPHS = ["eye", "bird", "water", "ankh", "reed", "sun"]


def glyph_rows(width, rows=3, s=0.18, color=CARVE, seed=1):
    rng = np.random.default_rng(seed)
    n = max(2, int(width / (s * 2.2)))
    out = VGroup()
    for r in range(rows):
        row = VGroup(*[glyph(GLYPHS[rng.integers(len(GLYPHS))], s, color) for _ in range(n)]).arrange(RIGHT, buff=s * 0.7)
        out.add(row)
    return out.arrange(DOWN, buff=s * 0.8)


def cartouche(content, color=CARVE, fill=None):
    oval = RoundedRectangle(corner_radius=min(content.height, content.width) / 2 + 0.12, width=content.width + 0.45,
                            height=content.height + 0.3, stroke_color=color, stroke_width=4,
                            fill_color=fill or PAPY, fill_opacity=1 if fill else 0)
    base = Line(oval.get_corner(DL) + DOWN * 0.08, oval.get_corner(DR) + DOWN * 0.08, color=color, stroke_width=5)
    return VGroup(oval, base, content.move_to(oval))


def papyrus(w=3.2, h=2.0, rows=3, seed=1):
    sheet = Rectangle(width=w, height=h, fill_color=PAPY, fill_opacity=1, stroke_color="#A18A5A", stroke_width=3)
    fibres = VGroup(*[Line(sheet.get_left() + RIGHT * 0.05 + UP * y, sheet.get_right() + LEFT * 0.05 + UP * y,
                           color="#D6C38F", stroke_width=1.5) for y in np.linspace(-h / 2 + 0.12, h / 2 - 0.12, 9)])
    rolls = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.2, height=h + 0.16, fill_color="#D9C690",
                                      fill_opacity=1, stroke_color="#A18A5A", stroke_width=3).move_to(sheet.get_edge_center(d))
                     for d in (LEFT, RIGHT)])
    text = glyph_rows(w - 0.6, rows, s=min(0.17, h / (rows * 2.6)), seed=seed).move_to(sheet)
    g = VGroup(sheet, fibres, rolls, text)
    g.sheet, g.text = sheet, text
    return g


def column_icon(s=1.0, color=C_ADU):
    """Greek column = Greek/Roman writers."""
    cap = VGroup(Rectangle(width=0.8, height=0.1), RoundedRectangle(corner_radius=0.05, width=0.62, height=0.12)
                 ).arrange(DOWN, buff=0)
    shaft = VGroup(*[Line(UP * 0.45, DOWN * 0.45).shift(RIGHT * x) for x in (-0.18, -0.06, 0.06, 0.18)])
    outline = Rectangle(width=0.48, height=0.9)
    base = VGroup(RoundedRectangle(corner_radius=0.05, width=0.62, height=0.12), Rectangle(width=0.8, height=0.1)
                  ).arrange(DOWN, buff=0)
    g = VGroup(cap, VGroup(outline, shaft), base).arrange(DOWN, buff=0)
    g.set_stroke(color, 3).set_fill(color, 0.25)
    shaft.set_stroke(color, 2)
    return g.scale(s * 0.9)


def stone_icon(s=1.0, color=C_DAM):
    """inscribed stone slab = its own (South-Arabian-style) inscriptions."""
    top = Arc(radius=0.4, start_angle=0, angle=PI)
    slab = VMobject().set_points_as_corners([[-0.4, 0, 0], [-0.4, -0.75, 0], [0.4, -0.75, 0], [0.4, 0, 0]])
    body = VGroup(slab, top).set_stroke(color, 3)
    fill = Polygon(*[top.point_from_proportion(t) for t in np.linspace(0, 1, 12)], [-0.4, -0.75, 0], [0.4, -0.75, 0],
                   stroke_width=0, fill_color="#57534E", fill_opacity=1)
    letters = VGroup()
    for j, y in enumerate((0.05, -0.2, -0.45)):
        row = VGroup()
        for i in range(4):
            x = -0.27 + i * 0.18
            k = (i + j) % 3
            if k == 0:
                row.add(Rectangle(width=0.09, height=0.14).move_to([x, y, 0]))
            elif k == 1:
                row.add(VMobject().set_points_as_corners([[x - 0.05, y - 0.07, 0], [x, y + 0.07, 0], [x + 0.05, y - 0.07, 0]]))
            else:
                row.add(VGroup(Line([x, y - 0.07, 0], [x, y + 0.07, 0]), Circle(radius=0.035).move_to([x, y + 0.03, 0])))
        letters.add(row)
    letters.set_stroke(color, 2.5).set_fill(opacity=0)
    return VGroup(fill, body, letters).scale(s)


def book_icon(s=1.0, color=C_ZAG):
    """Ethiopian manuscript = later Ethiopian sources (chronicles, hagiographies)."""
    cover = RoundedRectangle(corner_radius=0.06, width=0.8, height=0.95, fill_color=color, fill_opacity=0.35,
                             stroke_color=color, stroke_width=3)
    spine = Line(cover.get_corner(UL) + RIGHT * 0.12, cover.get_corner(DL) + RIGHT * 0.12, color=color, stroke_width=3)
    cross = VGroup(Line(UP * 0.2, DOWN * 0.2), Line(LEFT * 0.14, RIGHT * 0.14).shift(UP * 0.05)).set_stroke(color, 4)
    cross.move_to(cover.get_center() + RIGHT * 0.06 + UP * 0.12)
    lines = VGroup(*[Line(LEFT * 0.2, RIGHT * 0.2).shift(DOWN * (0.18 + 0.1 * i) + RIGHT * 0.06) for i in range(2)]).set_stroke(color, 2)
    lines.shift(cover.get_center())
    return VGroup(cover, spine, cross, lines).scale(s)


def papyrus_icon(s=1.0):
    p = papyrus(1.0, 0.7, rows=2, seed=4)
    return p.scale(s)


def pyramid(s=1.0):
    return VGroup(Polygon([-0.5, 0, 0], [0.5, 0, 0], [0, 0.5, 0], fill_color="#E9C46A", fill_opacity=1,
                          stroke_color="#1F1A14", stroke_width=2),
                  Polygon([0, 0, 0], [0.5, 0, 0], [0, 0.5, 0], fill_color="#B8893B", fill_opacity=1, stroke_width=0)).scale(s)


# ---------------------------------------------------------------- variant A: who did Egypt write about?
def map_with_ship(w):
    m = RedSeaMap(w)
    m.sea.set_stroke(BLK, 8).set_fill("#1D4ED8")
    m.africa.set_fill("#E9C98B").set_stroke(BLK, 4)
    m.arabia.set_fill("#C9A86C").set_stroke(BLK, 3)
    route = DashedVMobject(m.route().set_stroke(WHITE, 6), num_dashes=22)
    sh = ship(0.55).move_to(m.ll(38.0, 21.0))
    q = bold("?", 120, YEL, stroke=12).move_to(m.ll(41.0, 11.5))
    pyr = pyramid(0.6).move_to(m.ll(30.0, 28.5))
    return VGroup(m, route, pyr, sh, q)


class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ግብፅ", 120, YEL)
        h2 = amb("ማንን", 110)
        h3 = amb("ጻፈች?", 110)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, top + config.frame_height / 2 - 0.8))
        head.to_edge(LEFT, buff=0.6).set_y(mid)
        g = map_with_ship(4.0)
        g.scale_to_fit_height(top + config.frame_height / 2 - 0.5).move_to([1.0, mid, 0])
        p = papyrus(2.6, 1.7, rows=2, seed=2)
        cq = cartouche(bold("?", 64, C_BAD, stroke=0), fill=PAPY)
        p.add(cq.move_to(p.sheet.get_center()))
        p.rotate(-0.08).move_to([4.6, mid + 0.7, 0])
        self.add(g, glow(g[-1], YEL, w=24), p, head, band)


# ---------------------------------------------------------------- variant B: Egypt or Greece?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("EGYPT", 120, C_EGY, stroke=12)
        vs = amb("ወይስ", 70, YEL)
        right = bold("GREEK", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(10.0).set_x(-0.9)
        row.set_y(top - 0.5 - row.height / 2)
        p = papyrus(2.6, 1.6, rows=3, seed=3)
        col = column_icon(2.0, WHITE).set_stroke(BLK, 10, background=True)
        sh = ship(0.9)
        pics = VGroup(p, sh, col).arrange(RIGHT, buff=0.9).set_x(-0.9)
        pics.to_edge(DOWN, buff=0.6)
        q = bold("?", 200, YEL, stroke=14).next_to(row, RIGHT, buff=0.35).shift(DOWN * 0.1)
        self.add(pics, q, row, band)


# ---------------------------------------------------------------- variant C: which state? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("መንግሥት?", 120, YEL)
        sh = ship(0.9)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(5.6)
        block = VGroup(head, sh).arrange(DOWN, buff=0.4)
        block.scale_to_fit_height(min(block.height, top + config.frame_height / 2 - 0.7))
        block.to_edge(LEFT, buff=0.7).set_y((top - config.frame_height / 2) / 2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, block, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ግብፅ", 130, YEL)
        h2 = amb("ማንን ጻፈች?", 110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        g = map_with_ship(4.6).next_to(head, DOWN, buff=0.4).set_x(-0.3)
        topic = bold("EGYPTIAN SOURCES · HORN OF AFRICA", 44, C_EGY, stroke=8).scale_to_fit_width(6.0).next_to(
            g, DOWN, buff=0.35).set_x(-0.3)
        self.add(g, glow(g[-1], YEL, w=24), head, topic, band)
