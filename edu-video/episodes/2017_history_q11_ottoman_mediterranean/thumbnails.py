"""2017 History Q11 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (a simplified Mediterranean map, Ottoman regions, galleys, swords,
gates, coin, cross, crescent, speech bubble).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: crossed swords and a closed trade gate side by side, each with a "?" — which one weakened
    Europe in the Mediterranean? Neither is marked, the answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q11" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes; the map is a hand-simplified outline (lon/lat points).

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
C_OTT = "#FB923C"      # the Ottoman state: its territory, fleet, conquests
C_EUR = "#60A5FA"      # the European powers (Venice, Genoa, Spain) and their sea lanes
C_BYZ = "#C084FC"      # the Byzantine Empire
C_ROUTE = "#FBBF24"    # the trade routes to Asia / trade goods
C_GOLD = "#FCD34D"     # coins (trade, tax)
C_KEY = "#F9A8D4"      # option key words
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


# ---------------------------------------------------------------- map: the Mediterranean (lon, lat), simplified
WIN = (-9.5, 37.5, 29.5, 47.0)
KX = float(np.cos(38 * DEGREES))      # equirectangular, squeezed at the map's middle latitude
# the sea: Atlantic strip + Mediterranean + Aegean + Marmara + Black Sea, traced once around (Italy, the Balkans,
# Anatolia and North Africa are the land left outside it)
SEA_PTS = [
    (-9.5, 47.0), (-2.2, 47.0), (-1.3, 45.5), (-1.5, 44.0), (-1.8, 43.4), (-3.8, 43.45), (-5.8, 43.6), (-8.0, 43.7),
    (-9.3, 43.0), (-8.9, 42.0), (-8.7, 40.6), (-9.35, 38.75), (-8.9, 38.5), (-8.8, 37.9), (-8.95, 37.05), (-7.9, 37.0),
    (-7.4, 37.15), (-6.4, 36.8), (-6.2, 36.4), (-5.6, 36.02), (-5.3, 36.15), (-4.4, 36.7), (-2.2, 36.75), (-1.0, 37.55),
    (-0.5, 38.3), (0.2, 38.75), (-0.3, 39.5), (0.5, 40.6), (2.2, 41.4), (3.2, 42.0), (3.1, 43.0), (4.2, 43.5),
    (5.4, 43.3), (6.9, 43.4), (7.7, 43.8), (8.9, 44.4), (9.8, 44.1), (10.3, 43.5), (11.1, 42.4), (12.3, 41.7),
    (13.0, 41.25), (14.3, 40.8), (14.9, 40.2), (15.7, 40.0), (16.0, 38.9), (15.65, 38.0), (16.1, 38.0), (16.6, 38.6),
    (17.15, 39.05), (17.1, 39.4), (16.5, 39.7), (17.2, 40.45), (18.0, 40.1), (18.4, 39.8), (18.5, 40.15),
    (17.9, 40.65), (16.9, 41.15), (15.9, 41.55), (16.2, 41.9), (15.2, 41.95), (14.1, 42.5), (13.6, 43.55),
    (12.6, 44.1), (12.3, 44.9), (12.33, 45.44), (13.1, 45.75), (13.75, 45.65), (13.6, 45.1), (13.9, 44.8),
    (14.3, 45.2), (14.9, 45.0), (15.2, 44.2), (15.9, 43.6), (16.4, 43.5), (17.4, 43.0), (18.1, 42.65), (18.7, 42.3),
    (19.4, 41.85), (19.45, 41.3), (19.45, 40.5), (20.0, 39.7), (20.7, 39.0), (21.1, 38.3), (21.3, 37.6),
    (21.7, 36.8), (22.1, 36.9), (22.5, 36.4), (23.0, 36.5), (23.2, 36.45), (23.1, 37.3), (23.7, 37.9), (24.0, 37.65),
    (24.3, 38.3), (23.2, 39.0), (22.9, 39.4), (22.6, 40.0), (22.9, 40.6), (23.5, 40.2), (23.9, 40.3), (24.4, 40.9),
    (25.4, 40.95), (26.0, 40.75), (26.2, 40.05), (26.55, 40.35), (26.75, 40.5), (27.5, 40.97), (28.6, 41.0),
    (28.98, 41.0), (29.0, 41.08), (29.1, 41.22), (28.3, 41.5), (28.0, 41.98), (27.6, 42.5), (27.9, 43.2),
    (28.6, 43.8), (28.65, 44.3), (29.6, 44.9), (29.7, 45.3), (30.2, 45.9), (30.7, 46.45), (31.2, 46.6),
    (32.0, 46.55), (32.6, 46.1), (32.5, 45.35), (33.5, 44.6), (34.4, 44.5), (35.2, 44.8), (35.5, 45.1),
    (36.5, 45.3), (37.5, 44.75), (37.5, 41.05), (36.3, 41.35), (35.1, 42.0), (33.3, 41.95), (32.3, 41.7),
    (31.4, 41.25), (30.2, 41.2), (29.22, 41.2), (29.12, 41.05), (29.05, 40.97), (29.9, 40.75), (29.0, 40.45),
    (28.0, 40.38), (27.2, 40.42), (26.62, 40.22), (26.35, 39.98), (26.1, 39.5), (26.9, 39.3), (26.75, 38.7),
    (27.1, 38.4), (26.3, 38.3), (27.2, 37.9), (27.3, 37.0), (28.0, 36.8), (28.6, 36.7), (29.4, 36.2), (30.5, 36.3),
    (30.7, 36.85), (31.9, 36.6), (32.8, 36.0), (34.0, 36.25), (34.7, 36.8), (35.6, 36.6), (36.2, 36.65),
    (35.8, 36.1), (35.9, 35.4), (35.85, 34.4), (35.5, 33.9), (35.1, 33.1), (34.95, 32.8), (34.6, 31.9),
    (34.3, 31.35), (33.0, 31.1), (32.3, 31.25), (31.0, 31.6), (30.3, 31.45), (29.9, 31.2), (29.0, 30.9),
    (27.2, 31.35), (25.15, 31.6), (23.9, 32.0), (22.6, 32.8), (21.6, 32.9), (20.1, 32.1), (19.6, 30.6),
    (18.6, 30.3), (16.6, 31.2), (15.3, 31.9), (14.2, 32.6), (13.2, 32.9), (11.5, 33.15), (10.9, 33.6), (10.1, 33.9),
    (10.75, 34.75), (11.05, 35.6), (10.5, 36.1), (10.9, 36.6), (11.05, 37.05), (10.3, 36.8), (10.2, 37.2),
    (9.85, 37.3), (8.8, 37.0), (7.75, 36.95), (6.6, 37.05), (5.1, 36.75), (3.05, 36.77), (1.5, 36.55), (0.1, 35.9),
    (-0.65, 35.75), (-1.9, 35.1), (-2.9, 35.25), (-4.3, 35.2), (-5.3, 35.9), (-5.8, 35.8), (-6.0, 35.5),
    (-6.8, 34.1), (-7.6, 33.6), (-8.5, 33.25), (-9.2, 32.4), (-9.5, 31.9)]
ISLANDS = {
    "sicily": [(12.4, 38.1), (13.4, 38.2), (15.6, 38.3), (15.1, 36.7), (14.3, 36.8), (12.5, 37.6)],
    "sardinia": [(8.2, 40.9), (9.2, 41.25), (9.8, 40.9), (9.6, 39.1), (8.5, 38.9), (8.4, 39.9)],
    "corsica": [(8.6, 42.0), (9.4, 43.0), (9.55, 42.1), (9.2, 41.4), (8.8, 41.6)],
    "mallorca": [(2.35, 39.55), (3.05, 39.95), (3.45, 39.7), (3.1, 39.3), (2.6, 39.4)],
    "crete": [(23.5, 35.3), (23.55, 35.6), (24.5, 35.55), (26.3, 35.3), (26.2, 35.0), (25.0, 34.95), (24.0, 35.2)],
    "cyprus": [(32.3, 34.8), (32.5, 35.15), (33.0, 35.35), (34.6, 35.7), (34.0, 35.0), (32.6, 34.6)],
    "rhodes": [(27.75, 36.1), (28.15, 36.5), (28.3, 36.35), (28.0, 35.9)],
}
# Ottoman territory in stages (schematic; drawn under the sea, so edges that run into the water are hidden)
ANATOLIA = [(25.9, 39.4), (26.3, 40.2), (27.3, 40.6), (29.4, 41.35), (31.5, 41.5), (33.5, 42.1), (35.5, 41.9),
            (36.6, 41.4), (36.8, 39.5), (35.6, 37.8), (34.0, 36.9), (32.8, 35.8), (30.0, 36.0), (27.0, 36.5),
            (26.0, 38.0)]
BALKANS = [(26.0, 40.6), (25.0, 40.8), (23.8, 40.4), (22.6, 39.9), (22.9, 39.0), (21.4, 39.0), (20.8, 40.2),
           (20.6, 41.5), (20.7, 42.7), (21.6, 43.5), (22.6, 44.2), (25.0, 43.8), (27.5, 44.1), (28.8, 43.9),
           (28.3, 42.0), (28.5, 41.35), (27.6, 41.05)]
CONST_AREA = [(28.3, 41.5), (28.5, 41.32), (27.6, 41.02), (28.6, 40.9), (29.25, 41.05), (29.3, 41.35)]
SYRIA = [(35.6, 37.3), (37.5, 37.3), (37.5, 32.0), (36.2, 31.0), (34.7, 31.2), (35.5, 33.6), (35.8, 35.6),
         (34.8, 36.9)]
EGYPT = [(25.0, 32.0), (29.0, 31.4), (32.3, 31.6), (34.4, 31.5), (35.0, 30.5), (34.9, 29.5), (25.0, 29.5)]
ALGIERS = [(-1.6, 35.8), (3.0, 37.2), (8.4, 37.4), (8.3, 33.2), (-1.6, 33.6)]
TUNIS = [(8.3, 37.5), (11.4, 37.4), (11.5, 33.2), (8.3, 33.2)]
TRIPOLI = [(11.5, 33.6), (15.0, 33.0), (19.0, 31.0), (20.5, 33.2), (25.0, 32.3), (25.0, 30.4), (11.5, 30.4)]
# places (lon, lat)
CONST = (28.98, 41.01)
BURSA = (29.06, 40.18)
DAMASCUS = (36.3, 33.5)
ALEPPO = (37.15, 36.2)
CAIRO = (31.24, 30.04)
ALEX = (29.92, 31.2)
ALG = (3.06, 36.75)
TUN = (10.18, 36.8)
TRP = (13.19, 32.89)
RHODES = (28.02, 36.22)
PREVEZA = (20.75, 38.96)
VENICE = (12.33, 45.44)
GENOA = (8.93, 44.41)
GIB = (-5.45, 36.0)
# European sea lanes before the Ottoman rise (through the water)
LANE_VEN_ALEX = [VENICE, (13.6, 44.3), (15.6, 42.6), (18.6, 40.0), (20.0, 37.6), (22.8, 35.9), (26.5, 33.5), ALEX]
LANE_VEN_CONST = [VENICE, (13.6, 44.3), (15.6, 42.6), (18.6, 40.0), (20.3, 37.5), (22.6, 36.1), (24.8, 37.2),
                  (25.3, 39.2), (26.2, 40.15), (27.4, 40.7), CONST]
LANE_GEN = [GENOA, (9.8, 43.2), (10.6, 41.0), (12.4, 39.1), (15.6, 38.35), (18.4, 37.0), (22.6, 35.95),
            (24.6, 37.0), (25.2, 39.2), (26.15, 40.1), (27.3, 40.65), CONST]
# overland trade routes from Asia (off the map to the east) into the Mediterranean ports
ROUTE_SILK = [(37.5, 39.9), (35.0, 40.1), (32.5, 40.0), BURSA, CONST]
ROUTE_ALEPPO = [(37.5, 36.5), ALEPPO, (35.9, 35.55)]
ROUTE_RED = [(33.9, 29.5), (32.4, 29.9), CAIRO, ALEX]


class MedMap(VGroup):
    """the Mediterranean between lon −9.5…37.5 and lat 29.5…47 (land = sand, sea on top). ll(lon, lat) → point.
    Layers (z): land 0 · Ottoman regions 1 · sea 2 · sea overlays 3 · islands 4."""

    def __init__(self, w=8.6):
        super().__init__()
        lo0, lo1, la0, la1 = WIN
        k = w / ((lo1 - lo0) * KX)
        self._k = k
        self._c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self.land = Rectangle(width=w, height=(la1 - la0) * k, fill_color=SAND, fill_opacity=1, stroke_width=0)
        self.sea = Polygon(*[self._raw(*p) for p in SEA_PTS], fill_color=SEA, fill_opacity=1, stroke_color=SAND_EDGE,
                           stroke_width=2).set_z_index(2)
        self.isl = VGroup(*[Polygon(*[self._raw(*p) for p in pts], fill_color=SAND, fill_opacity=1,
                                    stroke_color=SAND_EDGE, stroke_width=1.5) for pts in ISLANDS.values()]
                          ).set_z_index(4)
        self.islands = dict(zip(ISLANDS, self.isl))
        self.frame = Rectangle(width=w, height=(la1 - la0) * k, stroke_color=SAND_EDGE, stroke_width=3).set_z_index(4)
        self.add(self.land, self.sea, self.isl, self.frame)

    def _raw(self, lo, la):
        return np.array([(lo - self._c0[0]) * KX, la - self._c0[1], 0]) * self._k

    def ll(self, lo, la):
        s = self.land.width / ((WIN[1] - WIN[0]) * KX)
        return self.land.get_center() + np.array([(lo - self._c0[0]) * KX, la - self._c0[1], 0]) * s

    def line(self, pts, color, width=4):
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly([self.ll(*p) for p in pts])
        return m

    def region(self, pts, color=C_OTT, opacity=0.6, width=0):
        return Polygon(*[self.ll(*p) for p in pts], fill_color=color, fill_opacity=opacity, stroke_color=color,
                       stroke_width=width).set_z_index(1)

    def sea_part(self, lo_min, lo_max, color=C_OTT, opacity=0.32):
        """the sea east of lo_min (and west of lo_max), as an overlay: sea ∩ box."""
        lo0, lo1, la0, la1 = WIN
        box = Polygon(self.ll(lo_min, la0), self.ll(lo_max, la0), self.ll(lo_max, la1), self.ll(lo_min, la1))
        try:
            part = Intersection(self.sea.copy(), box, fill_color=color, fill_opacity=opacity, stroke_width=0)
        except Exception:
            part = box.set_fill(color, opacity).set_stroke(width=0)
        return part.set_z_index(3)


# ---------------------------------------------------------------- drawings (around ORIGIN, about 1 unit tall)
def coin(s=1.0, color=C_GOLD, dark="#854D0E"):
    c = Circle(radius=0.25, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    r = Circle(radius=0.16, stroke_color=dark, stroke_width=2.5)
    return VGroup(c, r).scale(s)


def swords(s=1.0, color=C_OTT):
    """two crossed swords (conquest, war)."""
    def sword(angle):
        blade = Polygon([-0.04, -0.3, 0], [0.04, -0.3, 0], [0.04, 0.42, 0], [0, 0.52, 0], [-0.04, 0.42, 0],
                        fill_color="#E7E5E4", fill_opacity=1, stroke_color=DARK, stroke_width=2)
        guard = Line(LEFT * 0.16, RIGHT * 0.16, stroke_width=8, color=color).move_to(DOWN * 0.3)
        grip = Line(DOWN * 0.3, DOWN * 0.5, stroke_width=9, color="#78350F")
        return VGroup(blade, guard, grip).rotate(angle, about_point=ORIGIN)
    return VGroup(sword(0.62), sword(-0.62)).move_to(ORIGIN).scale(s)


def cross_icon(s=1.0, color="#E5E7EB", dark=DARK):
    """Christianity: a plain cross."""
    v = Rectangle(width=0.16, height=0.7, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5)
    h = Rectangle(width=0.5, height=0.16, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5
                  ).shift(UP * 0.12)
    return VGroup(v, h, v.copy().set_stroke(width=0)).scale(s)


def crescent(s=1.0, color=C_OTT, star=True):
    """a crescent (and star): the Ottoman state."""
    r = 0.3
    outer = [np.array([np.cos(a), np.sin(a), 0]) * r for a in np.linspace(PI * 0.32, PI * 1.68, 28)]
    c2 = np.array([0.12, 0, 0])
    inner = [c2 + np.array([np.cos(a), np.sin(a), 0]) * r * 0.82 for a in np.linspace(PI * 1.55, PI * 0.45, 28)]
    g = VGroup(Polygon(*outer, *inner, fill_color=color, fill_opacity=1, stroke_color=color, stroke_width=1))
    if star:
        g.add(Star(5, outer_radius=0.09, inner_radius=0.04, fill_color=color, fill_opacity=1, stroke_width=0
                   ).move_to([0.2, 0, 0]))
    return g.scale(s)


def ship(s=1.0, color=C_OTT, sail="#F1F5F9", dark=DARK, facing=1):
    """a galley: hull, oars, a lateen sail and a flag in the fleet's colour; facing=1 sails right, −1 left."""
    hull = Polygon([-0.55, 0.0, 0], [0.62, 0.0, 0], [0.42, -0.2, 0], [-0.45, -0.2, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=2.5)
    oars = VGroup(*[Line([x, -0.12, 0], [x - 0.09, -0.34, 0], color=dark, stroke_width=2.5)
                    for x in np.linspace(-0.35, 0.35, 5)])
    mast = Line([0.0, 0.0, 0], [0.0, 0.72, 0], color=dark, stroke_width=3)
    sl = Polygon([-0.02, 0.7, 0], [0.42, 0.08, 0], [-0.02, 0.1, 0], fill_color=sail, fill_opacity=1,
                 stroke_color=dark, stroke_width=2)
    flag = Polygon([0.0, 0.72, 0], [0.2, 0.66, 0], [0.0, 0.6, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=1.5)
    g = VGroup(oars, hull, mast, sl, flag).move_to(ORIGIN)
    if facing < 0:
        g.flip(UP)
    return g.scale(s)


def gate(s=1.0, closed=True, color="#CBD5E1", dark=DARK):
    """a town gate: two towers and an arch; closed = a portcullis (bars) down, open = bars pulled up."""
    tl = Rectangle(width=0.22, height=0.9, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2.5
                   ).move_to([-0.36, 0, 0])
    tr = tl.copy().move_to([0.36, 0, 0])
    lintel = Rectangle(width=0.94, height=0.18, fill_color=color, fill_opacity=1, stroke_color=dark,
                       stroke_width=2.5).move_to([0, 0.36, 0])
    crn = VGroup(*[Square(0.1, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2).move_to([x, 0.5, 0])
                   for x in (-0.4, -0.2, 0.0, 0.2, 0.4)])
    top, bot = 0.27, (-0.45 if closed else 0.08)
    bars = VGroup(*[Line([x, top, 0], [x, bot, 0], color="#475569", stroke_width=5) for x in (-0.18, -0.06, 0.06, 0.18)])
    if closed:
        bars.add(Line([-0.25, -0.1, 0], [0.25, -0.1, 0], color="#475569", stroke_width=5))
    return VGroup(tl, tr, bars, lintel, crn).move_to(ORIGIN).scale(s)


def bubble(s=1.0, color="#E5E7EB", text="Aa"):
    """language: a speech bubble with letters."""
    b = RoundedRectangle(corner_radius=0.16, width=1.0, height=0.66, fill_color=color, fill_opacity=1,
                         stroke_color=DARK, stroke_width=3)
    tail = Polygon([-0.22, -0.31, 0], [0.02, -0.31, 0], [-0.3, -0.56, 0], fill_color=color, fill_opacity=1,
                   stroke_color=DARK, stroke_width=3)
    cover = Line([-0.2, -0.31, 0], [0.0, -0.31, 0], color=color, stroke_width=5)
    t = Text(text, font=LAT, font_size=30, color=DARK, weight=HEAVY).move_to(b)
    return VGroup(b, tail, cover, t).move_to(ORIGIN).scale(s)


# ---------------------------------------------------------------- thumbnail pictures
def map_panel(w=5.6):
    """the Mediterranean with gold routes from the east, a closed gate at the straits and a galley (nothing decided)."""
    m = MedMap(w)
    m.sea.set_stroke(BLK, 3)
    routes = VGroup(*[DashedVMobject(m.line(r, C_ROUTE, 9), num_dashes=n)
                      for r, n in ((ROUTE_SILK, 16), (ROUTE_ALEPPO, 6), (ROUTE_RED, 8))]).set_z_index(5)
    lanes = VGroup(*[DashedVMobject(m.line(l, C_EUR, 7), num_dashes=n)
                     for l, n in ((LANE_VEN_ALEX, 26), (LANE_VEN_CONST, 30))]).set_z_index(5)
    g = gate(0.62 * w / 5.6).move_to(m.ll(27.6, 42.9)).set_z_index(7)
    sh = ship(0.55 * w / 5.6, C_EUR).move_to(m.ll(16.5, 35.5)).set_z_index(7)
    frame = SurroundingRectangle(m.land, buff=0, color=BLK, stroke_width=8).set_z_index(8)
    return VGroup(m, routes, lanes, g, sh, frame)


def plate_panel(kind, s=1.0):
    plate = RoundedRectangle(corner_radius=0.3, width=3.2, height=2.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=6)
    c0 = plate.get_center()
    if kind == "war":       # conquest: crossed swords over a galley
        pic = VGroup(swords(1.55).move_to(c0 + UP * 0.2), ship(0.9, C_OTT).move_to(c0 + DOWN * 0.78 + LEFT * 0.75),
                     crescent(0.9).move_to(c0 + DOWN * 0.78 + RIGHT * 0.9))
    else:                   # refusing trade: a closed gate and coins
        pic = VGroup(gate(1.45).move_to(c0 + UP * 0.1 + LEFT * 0.35),
                     VGroup(coin(0.8), coin(0.65)).arrange(DOWN, buff=0.05).move_to(c0 + RIGHT * 1.0 + DOWN * 0.3))
    return VGroup(plate, pic).scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons (none highlighted): swords · cross · closed gate · speech bubble."""
    tiles = VGroup()
    icons = {"A": lambda: swords(1.0),
             "B": lambda: cross_icon(1.1),
             "C": lambda: gate(1.0),
             "D": lambda: bubble(1.0)}
    for L_ in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = icons[L_]()
        ic.scale_to_fit_width(side * 0.55)
        if ic.height > side * 0.55:
            ic.scale_to_fit_height(side * 0.55)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L_, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def duel(s=1.0, gap=0.9):
    """the two contenders side by side with a big '?' between them, neither marked."""
    a, b = plate_panel("war"), plate_panel("gate")
    VGroup(a, b).arrange(RIGHT, buff=gap)
    q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b))
    return VGroup(a, b, glow(q, YEL, w=26), q).scale(s)


# ---------------------------------------------------------------- variant A: did they close trade?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = bold("OTTOMANS", 100, YEL, stroke=12)
        h2 = amb("ንግድ ዘጉ?", 140)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if head.width > 5.0:
            head.scale_to_fit_width(5.0)
        head.to_edge(LEFT, buff=0.45).set_y(mid + 0.1)
        pic = map_panel(6.4)
        pic.scale_to_fit_width(7.6).to_edge(RIGHT, buff=0.35)
        pic.align_to(UP * (top - 0.35), UP)
        q = bold("?", 130, YEL, stroke=14).next_to(pic[3], DOWN, buff=0.15).shift(RIGHT * 0.35).set_z_index(12)
        self.add(pic, glow(q, YEL, w=30).set_z_index(11), q, head, band)


# ---------------------------------------------------------------- variant B: conquest or no trade?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ወረራ", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ንግድ?", 120, WHITE, stroke=12)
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
        sub = bold("OTTOMAN TURKEY", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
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
        h1 = bold("OTTOMANS", 84, YEL, stroke=12)
        h2 = amb("ንግድ ዘጉ?", 110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.14)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        a, b = plate_panel("war"), plate_panel("gate")
        pics = VGroup(a, b).arrange(DOWN, buff=0.55)
        pics.scale_to_fit_height(min(pics.height, 5.4)).next_to(head, DOWN, buff=0.5).set_x(-0.75)
        q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b)).set_x(pics.get_right()[0] + 0.35)
        tag = amb("ወረራ ወይስ ንግድ?", 50, WHITE, stroke=9).next_to(pics, DOWN, buff=0.5).set_x(-0.3)
        self.add(pics, glow(q, YEL, w=26), q, head, tag, band)
