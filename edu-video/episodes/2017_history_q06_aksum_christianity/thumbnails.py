"""2017 History Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (Red Sea / Horn map up to the Levant, Ezana-style coin, crown, stele,
figures, monastery on an amba, shield, mitre).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a coin whose symbol is a "?"; the answer is NOT shown
  * series identity in the same place every episode: yellow exam band, red "Q6" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes (no copied artwork).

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
QNO, YEAR, TOPIC = 6, "2017", "christianity in aksum"

# one colour per idea (scenes + thumbnails)
C_KING = "#FACC15"      # the throne / state / royal power
C_FAITH = "#7DD3FC"     # Christianity spreading
C_FRU = "#FB923C"       # Frumentius, the Syrian Christian / his route
C_EGY = "#C084FC"       # Egypt / Alexandria
C_SAINT = "#2DD4BF"     # Nine Saints / monasteries
GOLD = "#E8B931"
GOLD_D = "#8A6212"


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


# ---------------------------------------------------------------- map: Levant → Red Sea → Horn of Africa
SEA = "#174A7C"
SAND = "#6B5634"
SAND_EDGE = "#B89A62"
WIN = (26.0, 52.0, 2.0, 36.0)          # lon 26–52, lat 2–36 (simplified coastlines)
AFRICA = [(26, 31.3), (29.0, 30.9), (30.5, 31.45), (32.3, 31.3), (32.4, 30.3), (32.55, 29.95), (32.7, 29.6),
          (33.2, 28.6), (33.8, 27.3), (34.3, 26.3), (34.9, 25.1), (35.6, 23.9), (35.8, 23.0), (36.6, 22.2),
          (37.1, 21.0), (37.25, 19.6), (37.6, 18.7), (38.5, 18.0), (39.0, 16.8), (39.45, 15.6), (39.75, 15.2),
          (40.3, 14.7), (41.2, 13.8), (42.0, 13.2), (42.7, 12.8), (43.3, 12.4), (43.2, 11.6), (43.5, 11.2),
          (44.2, 10.4), (45.0, 10.45), (46.5, 10.8), (48.0, 11.2), (49.5, 11.4), (51.25, 11.8), (51.1, 10.5),
          (50.8, 9.3), (49.8, 7.5), (48.6, 5.5), (47.5, 4.0), (46.2, 2.6), (45.5, 2.0), (26, 2.0)]
ASIA = [(32.6, 31.1), (34.2, 31.3), (34.6, 31.9), (34.95, 32.8), (35.2, 33.3), (35.5, 34.0), (35.9, 35.0),
        (35.95, 35.6), (36.2, 36.0), (52, 36.0), (52, 16.6), (50.0, 15.1), (48.5, 14.1),
        (46.5, 13.4), (45.0, 12.8), (43.9, 12.6), (43.45, 12.7), (43.2, 13.3), (42.95, 14.8), (42.7, 16.3),
        (42.0, 17.5), (41.2, 18.6), (40.2, 20.1), (39.15, 21.5), (38.9, 22.8), (38.1, 24.0), (37.4, 25.0),
        (36.6, 26.0), (35.8, 27.3), (35.0, 28.1), (34.9, 29.5), (34.55, 28.2), (34.25, 27.75), (33.6, 28.3),
        (33.2, 28.9), (32.75, 29.6), (32.6, 30.0)]
NILE = [(31.2, 30.6), (31.25, 30.0), (30.9, 28.5), (31.3, 27.2), (32.65, 25.7), (32.9, 24.1), (31.6, 22.0),
        (30.6, 20.0), (31.9, 18.2), (32.5, 15.6)]
PLACES = {"tyre": (35.2, 33.27), "aqaba": (34.95, 29.45), "adulis": (39.65, 15.27), "aksum": (38.72, 14.12),
          "alex": (29.92, 31.2)}
LAND_LEG = [(35.2, 33.27), (35.05, 31.6), (34.95, 29.45)]                       # Tyre → head of the Gulf (overland)
SEA_LEG = [(34.95, 29.3), (34.75, 28.2), (34.8, 27.0), (36.2, 24.5), (38.0, 21.5), (39.3, 18.5), (39.9, 16.4),
           (39.7, 15.4)]                                                       # down the Red Sea to Adulis
INLAND = [(39.65, 15.27), (39.2, 14.7), (38.72, 14.12)]                         # Adulis → Aksum
ALEX_LEG = [(38.72, 14.12), (36.0, 19.5), (33.0, 25.5), (30.6, 30.4), (29.92, 31.2)]


class HornMap(VGroup):
    """Levant (north) – Red Sea – Horn of Africa (south). ll(lon, lat) → scene point (equirectangular)."""

    def __init__(self, w=4.6):
        super().__init__()
        lo0, lo1, la0, la1 = WIN
        self.k = w / (lo1 - lo0)
        self.c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self.sea = Rectangle(width=w, height=(la1 - la0) * self.k, fill_color=SEA, fill_opacity=1,
                             stroke_color=SAND_EDGE, stroke_width=3)
        self.africa = Polygon(*[self.raw(*p) for p in AFRICA], fill_color=SAND, fill_opacity=1,
                              stroke_color=SAND_EDGE, stroke_width=3)
        self.asia = Polygon(*[self.raw(*p) for p in ASIA], fill_color="#54452E", fill_opacity=1,
                            stroke_color=SAND_EDGE, stroke_width=2.5)
        self.land = VGroup(self.africa, self.asia)
        self.add(self.sea, self.land)

    def raw(self, lo, la):
        return (np.array([lo, la, 0]) - self.c0) * self.k

    def ll(self, lo, la):
        s = self.sea.width / (WIN[1] - WIN[0])
        return self.sea.get_center() + (np.array([lo, la, 0]) - self.c0) * s

    def line(self, pts, color, width=4):
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly([self.ll(*p) for p in pts])
        return m

    def nile(self, width=3):
        return self.line(NILE, "#38BDF8", width)


# ---------------------------------------------------------------- drawings
def crescent_disc(r=0.5, color=GOLD_D):
    """the pre-Christian crescent-and-disc symbol (simplified): a horns-up crescent with a small disc above it."""
    outer = [np.array([np.cos(a), np.sin(a), 0]) * r for a in np.linspace(PI - 0.45, TAU + 0.45, 30)]
    c2 = np.array([0, 0.38 * r, 0])
    inner = [c2 + np.array([np.cos(a), np.sin(a), 0]) * r * 0.78 for a in np.linspace(TAU + 0.05, PI - 0.05, 30)]
    cres = Polygon(*outer, *inner, fill_color=color, fill_opacity=1, stroke_color=color, stroke_width=1)
    disc = Circle(radius=r * 0.36, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 0.38 * r, 0])
    return VGroup(cres, disc).move_to(ORIGIN)


def cross_sign(r=0.5, color=GOLD_D):
    """an equal-armed cross with slightly flared ends (simplified)."""
    a, t = r * 0.95, r * 0.24
    pts = [(-t, a), (t, a), (t * 0.75, t), (a, t), (a, -t), (t * 0.75, -t * 0.9), (t, -a), (-t, -a), (-t * 0.75, -t * 0.9),
           (-a, -t), (-a, t), (-t * 0.75, t)]
    return Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1, stroke_color=color,
                   stroke_width=1)


def coin(r=1.0, motif="crescent"):
    """gold coin: rim, a ring of dots, and a central symbol (crescent-and-disc, cross or '?')."""
    body = Circle(radius=r, fill_color=GOLD, fill_opacity=1, stroke_color=GOLD_D, stroke_width=6)
    inner = Circle(radius=r * 0.86, stroke_color=GOLD_D, stroke_width=2.5)
    dots = VGroup(*[Dot(np.array([np.cos(a), np.sin(a), 0]) * r * 0.76, radius=r * 0.03, color=GOLD_D)
                    for a in np.linspace(0, TAU, 28, endpoint=False)])
    shine = Arc(radius=r * 0.62, start_angle=PI * 0.6, angle=PI * 0.35, stroke_color=WHITE, stroke_width=5,
                stroke_opacity=0.45)
    if motif == "cross":
        m = cross_sign(r * 0.5)
    elif motif == "?":
        m = Text("?", font=LAT, font_size=int(110 * r), color=GOLD_D, weight=HEAVY)
    else:
        m = crescent_disc(r * 0.5)
    g = VGroup(body, inner, dots, shine, m)
    g.motif = m
    return g


def crown(s=1.0, color=C_KING):
    pts = [(-0.5, -0.25), (0.5, -0.25), (0.55, 0.3), (0.28, 0.05), (0.0, 0.42), (-0.28, 0.05), (-0.55, 0.3)]
    body = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1, stroke_color="#78350F",
                   stroke_width=3)
    band = Rectangle(width=1.0, height=0.12, fill_color="#B45309", fill_opacity=1, stroke_width=0).move_to([0, -0.19, 0])
    jewels = VGroup(*[Dot([x, y, 0], radius=0.05, color=c) for x, y, c in
                      ((-0.55, 0.3, C_BAD), (0.0, 0.42, "#60A5FA"), (0.55, 0.3, C_BAD))])
    return VGroup(body, band, jewels).scale(s)


def stele(s=1.0, color="#A8A29E"):
    """an Aksum-style stone stele: tall shaft, rounded top, carved 'storeys' with false windows."""
    w, h = 0.5, 2.2
    top = Arc(radius=w / 2, start_angle=PI, angle=-PI).move_to([0, h + w / 4, 0])
    outline = Polygon(*[np.array([-w / 2, 0, 0]), np.array([-w / 2, h, 0])],
                      *[top.point_from_proportion(t) for t in np.linspace(0, 1, 12)],
                      np.array([w / 2, h, 0]), np.array([w / 2, 0, 0]),
                      fill_color=color, fill_opacity=1, stroke_color="#57534E", stroke_width=3)
    floors = VGroup(*[Line([-w / 2, y, 0], [w / 2, y, 0], color="#57534E", stroke_width=2) for y in np.arange(0.45, h, 0.4)])
    wins = VGroup(*[Rectangle(width=0.12, height=0.14, fill_color="#57534E", fill_opacity=1, stroke_width=0)
                    .move_to([x, y + 0.2, 0]) for y in np.arange(0.45, h - 0.3, 0.4) for x in (-0.1, 0.1)])
    door = Rectangle(width=0.16, height=0.28, fill_color="#57534E", fill_opacity=1, stroke_width=0).move_to([0, 0.16, 0])
    base = Rectangle(width=0.9, height=0.12, fill_color="#78716C", fill_opacity=1, stroke_width=0).move_to([0, -0.06, 0])
    return VGroup(base, outline, floors, wins, door).move_to(ORIGIN).scale(s)


def person(s=1.0, color=C_FRU, robe=None, hood=False):
    head = Circle(radius=0.17, fill_color="#B7794A", fill_opacity=1, stroke_color="#1F1A14", stroke_width=2)
    body = Polygon([-0.33, -0.7, 0], [0.33, -0.7, 0], [0.2, -0.12, 0], [-0.2, -0.12, 0], fill_color=robe or color,
                   fill_opacity=1, stroke_color="#1F1A14", stroke_width=2)
    head.move_to([0, 0.08, 0])
    g = VGroup(body, head)
    if hood:
        h = Arc(radius=0.23, start_angle=-0.2, angle=PI + 0.4, stroke_color=robe or color, stroke_width=9).move_to([0, 0.14, 0])
        g.add(h)
    return g.move_to(ORIGIN).scale(s)


def church(s=1.0, color=C_FAITH):
    wall = Rectangle(width=0.6, height=0.42, fill_color="#E7E5E4", fill_opacity=1, stroke_color="#44403C", stroke_width=2)
    roof = Polygon([-0.38, 0.21, 0], [0.38, 0.21, 0], [0, 0.5, 0], fill_color="#B45309", fill_opacity=1,
                   stroke_color="#44403C", stroke_width=2)
    door = Rectangle(width=0.14, height=0.22, fill_color="#44403C", fill_opacity=1, stroke_width=0).move_to([0, -0.1, 0])
    cr = VGroup(Line([0, 0.5, 0], [0, 0.78, 0]), Line([-0.08, 0.68, 0], [0.08, 0.68, 0])).set_stroke(color, 4)
    return VGroup(wall, roof, door, cr).move_to(ORIGIN).scale(s)


def monastery(s=1.0, color=C_SAINT):
    """a small church on top of a flat-topped mountain (amba)."""
    amba = Polygon([-0.75, -0.45, 0], [0.75, -0.45, 0], [0.45, 0.05, 0], [-0.42, 0.05, 0], fill_color="#57534E",
                   fill_opacity=1, stroke_color="#292524", stroke_width=2)
    ch = church(0.55, color).next_to(amba, UP, buff=-0.02)
    return VGroup(amba, ch).move_to(ORIGIN).scale(s)


def shield(s=1.0, color=C_KING):
    pts = [(-0.45, 0.5), (0.45, 0.5), (0.45, 0.0), (0.0, -0.6), (-0.45, 0.0)]
    sh = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color="#1F2937", fill_opacity=1, stroke_color=color,
                 stroke_width=6)
    sh.round_corners(0.08)
    cr = crown(0.5, color).move_to([0, 0.08, 0])
    return VGroup(sh, cr).scale(s)


def mitre(s=1.0, color=C_EGY):
    """bishop's mitre = consecration as bishop."""
    body = Polygon([-0.32, -0.35, 0], [0.32, -0.35, 0], [0.32, 0.15, 0], [0, 0.5, 0], [-0.32, 0.15, 0],
                   fill_color=color, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2.5)
    cr = VGroup(Line([0, -0.25, 0], [0, 0.2, 0]), Line([-0.14, 0.02, 0], [0.14, 0.02, 0])).set_stroke(WHITE, 4)
    return VGroup(body, cr).scale(s)


def book(s=1.0, color=C_SAINT, label="ግዕዝ"):
    """closed book; label=None draws a small cross on the cover instead of a word."""
    cover = RoundedRectangle(corner_radius=0.06, width=0.9, height=1.05, fill_color="#3F2A1A", fill_opacity=1,
                             stroke_color=color, stroke_width=3)
    spine = Line(cover.get_corner(UL) + RIGHT * 0.12, cover.get_corner(DL) + RIGHT * 0.12, color=color, stroke_width=3)
    if label is None:
        t = cross_sign(0.28, color).move_to(cover).shift(RIGHT * 0.05)
    else:
        t = Text(label, font=AM_FONT, font_size=26, color=color, weight=BOLD).move_to(cover).shift(RIGHT * 0.05)
    if t.width > 0.66:
        t.scale_to_fit_width(0.66)
    return VGroup(cover, spine, t).scale(s)


def ship(s=1.0, hull="#B45309", sail="#F5ECD7"):
    """sailing ship in profile (bow to the right)."""
    ink = "#1F1A14"
    xs = np.linspace(-1, 1, 15)
    bottom = [np.array([x, -0.2 * (1 - x * x), 0]) for x in xs]
    top = [np.array([1.18, 0.42, 0]), np.array([0.95, 0.12, 0]), np.array([-0.95, 0.12, 0]), np.array([-1.1, 0.3, 0])]
    body = Polygon(*bottom, *top, fill_color=hull, fill_opacity=1, stroke_color=ink, stroke_width=3)
    mast = Line([0, 0.12, 0], [0, 1.25, 0], color=ink, stroke_width=4)
    sl = Polygon([0.05, 1.2, 0], [0.05, 0.3, 0], [0.85, 0.35, 0], fill_color=sail, fill_opacity=1, stroke_color=ink,
                 stroke_width=3)
    sl2 = Polygon([-0.05, 1.1, 0], [-0.05, 0.3, 0], [-0.7, 0.35, 0], fill_color=sail, fill_opacity=1, stroke_color=ink,
                  stroke_width=3)
    return VGroup(body, mast, sl, sl2).scale(s)


# ---------------------------------------------------------------- variant A: the coin with a "?"
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ክርስትና", 120, YEL)
        h2 = amb("በአክሱም", 110)
        h3 = amb("እውነቱ?", 110)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, top + config.frame_height / 2 - 0.8))
        head.to_edge(LEFT, buff=0.6).set_y(mid)
        cn = coin(1.6, "?").move_to([2.2, mid + 0.1, 0])
        st = stele(1.15).move_to([5.3, mid + 0.3, 0])
        self.add(glow(cn[0], YEL, w=30), st, cn, head, band)


# ---------------------------------------------------------------- variant B: Egypt or the throne?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("EGYPT", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 70, YEL)
        right = bold("THRONE", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(10.0).set_x(-0.9)
        row.set_y(top - 0.5 - row.height / 2)
        sh = ship(0.9)
        cn = coin(0.95, "?")
        cw = crown(1.5)
        pics = VGroup(sh, cn, cw).arrange(RIGHT, buff=1.0).scale(1.3).set_x(-1.2)
        pics.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.15)
        q = bold("?", 200, YEL, stroke=14).next_to(row, RIGHT, buff=0.35).shift(DOWN * 0.1)
        self.add(pics, q, row, band)


# ---------------------------------------------------------------- variant C: which is true? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("እውነት?", 120, YEL)
        cn = coin(0.8, "?")
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(5.2)
        block = VGroup(head, cn).arrange(DOWN, buff=0.4)
        block.scale_to_fit_height(min(block.height, top + config.frame_height / 2 - 0.7))
        block.to_edge(LEFT, buff=0.7).set_y((top - config.frame_height / 2) / 2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # keep the bottom-right ~20 % x 16 % clear: YouTube stamps the video length there
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, block, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ክርስትና", 130, YEL)
        h2 = amb("በአክሱም፦ እውነቱ?", 100)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        cn = coin(1.5, "?")
        st = stele(1.2)
        pic = VGroup(st, cn).arrange(RIGHT, buff=0.5).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("AKSUM · 4TH CENTURY", 50, C_KING, stroke=8).scale_to_fit_width(5.6).next_to(
            pic, DOWN, buff=0.5).set_x(-0.3)
        self.add(glow(cn[0], YEL, w=30), pic, head, topic, band)


def hut(s=1.0):
    wall = Rectangle(width=0.36, height=0.26, fill_color="#57534E", fill_opacity=1, stroke_color="#A8A29E", stroke_width=2)
    roof = Polygon([-0.25, 0.13, 0], [0.25, 0.13, 0], [0, 0.36, 0], fill_color="#78716C", fill_opacity=1,
                   stroke_color="#A8A29E", stroke_width=2)
    return VGroup(wall, roof).move_to(ORIGIN).scale(s)
