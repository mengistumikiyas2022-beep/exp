"""2017 History Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (Horn map with the Zeila trade route, camel, coin, ivory tusk,
crossed swords, cross, crescent, shields, weak bars).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a trade caravan and crossed swords side by side, each with a "?" — which one describes the
    sultanates' relations? Neither is marked, the answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q10" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes; the map is a simplified outline.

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
C_SULT = "#2DD4BF"     # the Muslim sultanates
C_IFAT = "#38BDF8"     # Ifat (absorbs Shewa)
C_ROUTE = "#FBBF24"    # the Zeila trade route / trade goods
C_GOLD = "#FCD34D"     # gold coins
C_CHR = "#C084FC"      # the Christian kingdom
C_WAR = "#FB923C"      # competition and conflict (swords, wars)
C_KEY = "#FDBA74"      # option key words
C_INK = "#F8FAFC"
DARK = "#1E293B"
SEA = "#174A7C"
SAND = "#6B5634"
SAND_EDGE = "#B89A62"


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


# ---------------------------------------------------------------- map: the Horn, Gulf of Aden coast (lon, lat)
WIN = (36.0, 45.5, 6.2, 13.6)
LAND = [(36.0, 13.6), (41.47, 13.6), (42.0, 13.2), (42.7, 12.8), (43.3, 12.4), (43.2, 11.6), (43.5, 11.2),
        (44.2, 10.4), (45.0, 10.45), (45.5, 10.52), (45.5, 6.2), (36.0, 6.2)]
AWASH = [(38.1, 9.05), (38.45, 8.8), (38.9, 8.45), (39.3, 8.45), (39.8, 8.8), (40.2, 9.05), (40.4, 9.6),
         (40.55, 10.2), (40.75, 10.8), (41.1, 11.3), (41.45, 11.65), (41.75, 11.3)]
# the Christian kingdom's highland core (schematic)
CHRISTIAN = [(36.5, 13.45), (38.4, 13.45), (39.6, 13.3), (39.9, 12.3), (39.8, 11.1), (39.5, 10.5), (38.9, 9.95),
             (37.8, 10.1), (36.9, 10.7), (36.3, 12.0)]
ZEILA = (43.35, 11.2)
SULT = {"shewa": (39.55, 9.35), "ifat": (40.25, 10.25), "dawaro": (40.95, 8.3), "bali": (40.05, 6.9),
        "hadiya": (37.95, 7.65), "adal": (42.15, 9.3)}
SULT_NAMES = {"shewa": ("ሸዋ", "Shewa"), "ifat": ("ይፋት", "Ifat"), "dawaro": ("ደዋሮ", "Dawaro"),
              "bali": ("ባሌ", "Bali"), "hadiya": ("ሐድያ", "Hadiya"), "adal": ("አዳል", "Adal")}
ROUTE_MAIN = [ZEILA, (42.75, 10.25), SULT["adal"], (41.2, 9.55), SULT["ifat"], (39.85, 9.75), SULT["shewa"],
              (38.8, 8.55), SULT["hadiya"]]
ROUTE_SOUTH = [SULT["adal"], (41.6, 8.75), SULT["dawaro"], (40.5, 7.6), SULT["bali"]]


class HornMap(VGroup):
    """the Horn of Africa between lon 36–45.5 and lat 6.2–13.6 (Gulf of Aden in the north-east). ll(lon, lat) → point."""

    def __init__(self, w=6.6, awash=True):
        super().__init__()
        lo0, lo1, la0, la1 = WIN
        k = w / (lo1 - lo0)
        self.sea = Rectangle(width=w, height=(la1 - la0) * k, fill_color=SEA, fill_opacity=1, stroke_color=SAND_EDGE,
                             stroke_width=3)
        self._c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self._k = k
        self.land = Polygon(*[self._raw(*p) for p in LAND], fill_color=SAND, fill_opacity=1, stroke_color=SAND_EDGE,
                            stroke_width=2.5)
        self.add(self.sea, self.land)
        if awash:
            self.awash = self.line(AWASH, "#38BDF8", 3).set_stroke(opacity=0.7)
            self.add(self.awash)

    def _raw(self, lo, la):
        return (np.array([lo, la, 0]) - self._c0) * self._k

    def ll(self, lo, la):
        s = self.sea.width / (WIN[1] - WIN[0])
        return self.sea.get_center() + (np.array([lo, la, 0]) - self._c0) * s

    def line(self, pts, color, width=4):
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly([self.ll(*p) for p in pts])
        return m

    def region(self, pts, color, opacity=0.3, width=3):
        return Polygon(*[self.ll(*p) for p in pts], fill_color=color, fill_opacity=opacity, stroke_color=color,
                       stroke_width=width)


# ---------------------------------------------------------------- drawings (around ORIGIN, about 1 unit tall)
def camel(s=1.0, color="#C8935A", dark=DARK, load=C_ROUTE):
    """a loaded caravan camel facing right."""
    legs = VGroup(*[Line([x, 0.02, 0], [x + dx, -0.5, 0], color=color, stroke_width=7)
                    for x, dx in ((-0.32, -0.04), (-0.2, 0.04), (0.2, -0.03), (0.32, 0.05))])
    body = Ellipse(width=0.95, height=0.42, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                   ).move_to([0, 0.12, 0])
    hump = Ellipse(width=0.5, height=0.42, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                   ).move_to([-0.05, 0.32, 0])
    neck = Polygon([0.3, 0.26, 0], [0.45, 0.08, 0], [0.66, 0.5, 0], [0.56, 0.6, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    head = Ellipse(width=0.3, height=0.15, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                   ).move_to([0.7, 0.6, 0])
    eye = Dot([0.7, 0.63, 0], radius=0.022, color=dark)
    tail = Line([-0.46, 0.18, 0], [-0.56, -0.05, 0], color=dark, stroke_width=4)
    bags = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.2, height=0.22, fill_color=load, fill_opacity=1,
                                     stroke_color=dark, stroke_width=2.5).move_to([x, 0.16, 0]) for x in (-0.3, 0.18)])
    return VGroup(legs, tail, body, hump, neck, head, eye, bags).move_to(ORIGIN).scale(s)


def coin(s=1.0, color=C_GOLD, dark="#854D0E"):
    c = Circle(radius=0.25, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    r = Circle(radius=0.16, stroke_color=dark, stroke_width=2.5)
    return VGroup(c, r).scale(s)


def tusk(s=1.0, color="#F5F0E1", dark=DARK):
    """an ivory tusk (trade good): a tapering curved horn."""
    ts = np.linspace(0, 1, 20)
    mid = [np.array([-0.5 + t, 0.32 * np.sin(PI * 0.85 * t) - 0.1, 0]) for t in ts]
    up, lo = [], []
    for k, t in enumerate(ts):
        a, b = mid[max(0, k - 1)], mid[min(len(ts) - 1, k + 1)]
        d = (b - a) / (np.linalg.norm(b - a) + 1e-9)
        nrm = np.array([-d[1], d[0], 0])
        w = 0.13 * (1 - t) + 0.012
        up.append(mid[k] + nrm * w)
        lo.append(mid[k] - nrm * w)
    return Polygon(*up, *reversed(lo), fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                   ).move_to(ORIGIN).scale(s)


def swords(s=1.0, color=C_WAR):
    """two crossed swords (rivalry and war)."""
    def sword(angle):
        blade = Polygon([-0.04, -0.3, 0], [0.04, -0.3, 0], [0.04, 0.42, 0], [0, 0.52, 0], [-0.04, 0.42, 0],
                        fill_color="#E7E5E4", fill_opacity=1, stroke_color=DARK, stroke_width=2)
        guard = Line(LEFT * 0.16, RIGHT * 0.16, stroke_width=8, color=color).move_to(DOWN * 0.3)
        grip = Line(DOWN * 0.3, DOWN * 0.5, stroke_width=9, color="#78350F")
        return VGroup(blade, guard, grip).rotate(angle, about_point=ORIGIN)
    return VGroup(sword(0.62), sword(-0.62)).move_to(ORIGIN).scale(s)


def cross_icon(s=1.0, color=C_CHR, dark=DARK):
    """the Christian kingdom: a plain cross."""
    v = Rectangle(width=0.16, height=0.7, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5)
    h = Rectangle(width=0.5, height=0.16, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5
                  ).shift(UP * 0.12)
    return VGroup(v, h, v.copy().set_stroke(width=0)).scale(s)


def crescent(s=1.0, color=C_SULT):
    """a crescent: the sultanates."""
    r = 0.3
    outer = [np.array([np.cos(a), np.sin(a), 0]) * r for a in np.linspace(PI * 0.32, PI * 1.68, 28)]
    c2 = np.array([0.12, 0, 0])
    inner = [c2 + np.array([np.cos(a), np.sin(a), 0]) * r * 0.82 for a in np.linspace(PI * 1.55, PI * 0.45, 28)]
    return Polygon(*outer, *inner, fill_color=color, fill_opacity=1, stroke_color=color, stroke_width=1).scale(s)


def shield(s=1.0, color="#94A3B8", dark=DARK):
    pts = [[-0.28, 0.34, 0], [0.28, 0.34, 0], [0.28, 0.0, 0], [0.0, -0.38, 0], [-0.28, 0.0, 0]]
    sh = Polygon(*pts, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    band = Line([0, 0.34, 0], [0, -0.36, 0], color=dark, stroke_width=3)
    return VGroup(sh, band).scale(s)


def alliance(s=1.0, color="#94A3B8"):
    """military alliance: two shields joined by a link."""
    a, b = shield(1.0, color), shield(1.0, color)
    VGroup(a, b).arrange(RIGHT, buff=0.25)
    link = VGroup(Ellipse(width=0.26, height=0.14, stroke_color=C_INK, stroke_width=4).move_to(VGroup(a, b).get_center()
                                                                                              + LEFT * 0.07),
                  Ellipse(width=0.26, height=0.14, stroke_color=C_INK, stroke_width=4).move_to(VGroup(a, b).get_center()
                                                                                              + RIGHT * 0.07))
    return VGroup(a, b, link).move_to(ORIGIN).scale(s)


def weak_bars(s=1.0, color="#94A3B8"):
    """weak and insignificant: three short bars going down."""
    bars = VGroup(*[Rectangle(width=0.18, height=h, fill_color=color, fill_opacity=0.9, stroke_color=DARK,
                              stroke_width=2) for h in (0.5, 0.32, 0.16)]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
    arr = Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=color, stroke_width=6, tip_length=0.15).next_to(bars, RIGHT,
                                                                                                 buff=0.1)
    return VGroup(bars, arr).move_to(ORIGIN).scale(s)


# ---------------------------------------------------------------- thumbnail pictures
def map_panel(w=4.6):
    """the Horn with the Zeila route, sultanate dots and a camel (nothing decided)."""
    m = HornMap(w, awash=False)
    m.land.set_stroke(BLK, 5)
    king = m.region(CHRISTIAN, C_CHR, 0.35, 4)
    route = VGroup(DashedVMobject(m.line(ROUTE_MAIN, C_ROUTE, 10), num_dashes=40),
                   DashedVMobject(m.line(ROUTE_SOUTH, C_ROUTE, 10), num_dashes=18))
    dots = VGroup(*[crescent(0.62 * w / 4.6).move_to(m.ll(*p)) for p in SULT.values()])
    port = Dot(m.ll(*ZEILA), radius=0.13 * w / 4.6, color=WHITE).set_stroke(BLK, 3)
    cm = camel(0.75 * w / 4.6).move_to(m.ll(41.6, 10.5))
    frame = SurroundingRectangle(m.sea, buff=0, color=BLK, stroke_width=8)
    return VGroup(m, king, route, dots, port, cm, frame)


def caravan_panel(s=1.0):
    """trade: a camel on a dashed route with coins and a tusk."""
    plate = RoundedRectangle(corner_radius=0.3, width=3.2, height=2.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=6)
    c0 = plate.get_center()
    rd = DashedLine(c0 + LEFT * 1.3 + DOWN * 0.85, c0 + RIGHT * 1.3 + DOWN * 0.85, color=C_ROUTE, stroke_width=6,
                    dash_length=0.14)
    cm = camel(1.2).move_to(c0 + RIGHT * 0.3 + DOWN * 0.2)
    goods = VGroup(coin(0.85), coin(0.7), tusk(0.8)).arrange(RIGHT, buff=0.1).move_to(c0 + UP * 0.85 + LEFT * 0.55)
    return VGroup(plate, rd, cm, goods).scale(s)


def swords_panel(s=1.0):
    """conflict: crossed swords over a crescent and a cross."""
    plate = RoundedRectangle(corner_radius=0.3, width=3.2, height=2.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=6)
    c0 = plate.get_center()
    sw = swords(1.7).move_to(c0 + UP * 0.1)
    cr = crescent(1.2).move_to(c0 + LEFT * 1.05 + DOWN * 0.75)
    cx = cross_icon(1.1).move_to(c0 + RIGHT * 1.05 + DOWN * 0.75)
    return VGroup(plate, sw, cr, cx).scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons (none highlighted): swords · camel and coin · weak bars · two shields."""
    tiles = VGroup()
    icons = {"A": lambda: swords(1.0),
             "B": lambda: VGroup(camel(0.8), coin(0.8)).arrange(RIGHT, buff=0.1),
             "C": lambda: weak_bars(1.2),
             "D": lambda: alliance(1.0)}
    for L_ in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = icons[L_]()
        ic.scale_to_fit_width(side * 0.62)
        if ic.height > side * 0.55:
            ic.scale_to_fit_height(side * 0.55)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L_, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def duel(s=1.0, gap=0.9):
    """the two contenders side by side with a big '?' between them, neither marked."""
    a, b = caravan_panel(1.0), swords_panel(1.0)
    VGroup(a, b).arrange(RIGHT, buff=gap)
    q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b))
    return VGroup(a, b, glow(q, YEL, w=26), q).scale(s)


# ---------------------------------------------------------------- variant A: only trade?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = bold("SULTANATES", 84, YEL, stroke=12)
        h2 = amb("ንግድ ብቻ?", 120)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if head.width > 6.2:
            head.scale_to_fit_width(6.2)
        head.to_edge(LEFT, buff=0.55).set_y(mid + 0.1)
        pic = map_panel(4.6)
        pic.scale_to_fit_height(top + config.frame_height / 2 - 1.8).move_to([3.4, 0, 0])
        pic.align_to(UP * (top - 0.3), UP)
        q = bold("?", 150, YEL, stroke=14).next_to(pic, LEFT, buff=-0.35).shift(UP * 0.7)
        self.add(pic, glow(q, YEL, w=30), q, head, band)


# ---------------------------------------------------------------- variant B: trade or conflict?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ንግድ", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ግጭት?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.55)
        row.scale_to_fit_width(min(row.width, 10.0)).set_x(-1.0)
        row.set_y(top - 0.45 - row.height / 2)
        pic = duel(1.0, gap=1.3)
        pic.scale_to_fit_height(3.25)
        pic.next_to(row, DOWN, buff=0.3).set_x(-1.2)
        self.add(pic, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("MUSLIM SULTANATES", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        # keep the bottom-right ~20 % x 16 % clear: YouTube stamps the video length there
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.75).to_edge(RIGHT, buff=1.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("SULTANATES", 84, YEL, stroke=12)
        h2 = amb("ንግድ ብቻ?", 110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.14)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        a, b = caravan_panel(1.0), swords_panel(1.0)
        pics = VGroup(a, b).arrange(DOWN, buff=0.55)
        pics.scale_to_fit_height(min(pics.height, 5.4)).next_to(head, DOWN, buff=0.5).set_x(-0.75)
        q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b)).set_x(pics.get_right()[0] + 0.35)
        tag = amb("ንግድ ወይስ ግጭት?", 50, WHITE, stroke=9).next_to(pics, DOWN, buff=0.5).set_x(-0.3)
        self.add(pics, glow(q, YEL, w=26), q, head, tag, band)
