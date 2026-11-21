"""2017 History Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (North-China map with the Yellow River and the Yangtze, a world map of the
river-valley civilizations, millet, Neolithic house, Shang bronze vessel, oracle bone).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "river or valley?" — two labels point at the same river; the answer is NOT shown
  * series identity in the same place every episode: yellow exam band, red "Q4" tag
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
CJK = "WenQuanYi Zen Hei"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 4, "2017", "origin of ancient chinese civilization"


def bold(text, size, color=WHITE, font=LAT, stroke=10):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY if font == LAT else BOLD)
    return t.set_stroke(BLK, stroke, background=True)


def amb(text, size, color=WHITE, stroke=10):
    return bold(text, size, color, font=AM_FONT, stroke=stroke)


def han(text, size, color=WHITE, stroke=0):
    t = Text(text, font=CJK, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True) if stroke else t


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
C_HH = "#FACC15"        # Hwang Ho = Yellow River (its water, its name, its valley)
C_LOESS = "#D9A441"     # loess soil / Loess Plateau
C_FARM = "#4ADE80"      # fertile valley fields / millet
C_YZ = "#60A5FA"        # Yangtze
C_EU = "#FB923C"        # Euphrates / Mesopotamia
C_NILE = "#C084FC"      # Nile / Egypt (world map)
C_INDUS = "#2DD4BF"     # Indus
C_WATER = "#7DD3FC"     # clear upper-course water
C_BRONZE = "#C27C3A"
BONE = "#EADFC4"
SEA = "#163E66"
LAND = "#2F3B2C"
LAND_EDGE = "#7C8B5E"

# ---- North China window (lon 92–124 °E, lat 20–43 °N), equirectangular
CN_WIN = (92.0, 124.0, 20.0, 43.0)
CN_SEA = [(124, 39.8), (122.8, 39.5), (121.2, 38.8), (121.9, 40.0), (122.3, 40.6), (121.0, 40.9), (119.5, 39.9),
          (118.0, 39.1), (117.7, 38.6), (118.4, 38.1), (119.1, 37.75), (119.4, 37.15), (120.7, 37.8), (122.6, 37.4),
          (122.4, 36.9), (120.3, 36.0), (119.3, 35.0), (120.3, 34.3), (120.9, 32.6), (121.9, 31.6), (121.9, 30.9),
          (121.6, 30.2), (122.0, 29.8), (121.4, 28.5), (120.6, 27.5), (119.6, 26.3), (119.5, 25.4), (118.6, 24.6),
          (117.6, 23.8), (116.5, 23.0), (115.0, 22.7), (114.2, 22.3), (113.5, 22.2), (112.0, 21.7), (110.4, 21.2),
          (110.2, 20.3), (109.7, 21.5), (108.5, 21.6), (107.5, 21.5), (106.7, 20.7), (106.0, 20.0), (124, 20.0)]
TAIWAN = [(121.0, 25.0), (121.9, 25.1), (121.5, 23.0), (120.8, 22.0), (120.1, 23.0), (120.2, 24.0)]
YELLOW = [(95.9, 34.9), (97.5, 34.6), (99.0, 34.3), (100.5, 34.2), (101.5, 35.6), (102.6, 35.9), (103.8, 36.1),
          (104.6, 37.0), (105.2, 37.6), (106.3, 38.5), (106.8, 39.6), (107.8, 40.6), (109.5, 40.6), (110.8, 40.5),
          (111.2, 40.0), (110.9, 39.0), (110.5, 37.8), (110.4, 36.5), (110.3, 35.2), (110.4, 34.6), (111.5, 34.8),
          (112.4, 34.85), (113.6, 34.95), (114.4, 34.9), (115.4, 35.4), (116.2, 36.0), (117.0, 36.7), (118.0, 37.4),
          (119.1, 37.75)]
YELLOW_SPLIT = 14       # the river turns yellow where it starts cutting through the Loess Plateau (≈ Hekou)
YANGTZE = [(92.0, 33.4), (94.0, 33.4), (96.5, 33.0), (97.6, 32.0), (98.9, 29.5), (99.3, 27.5), (100.2, 26.7),
           (101.3, 26.3), (102.6, 26.4), (103.6, 27.6), (104.6, 28.8), (105.6, 28.9), (106.5, 29.6), (108.0, 30.5),
           (109.6, 31.0), (110.6, 30.9), (111.3, 30.7), (112.3, 30.3), (113.2, 29.6), (114.3, 30.6), (115.5, 29.9),
           (116.4, 30.0), (117.4, 30.9), (118.8, 32.1), (120.0, 32.2), (121.2, 31.8), (121.8, 31.5)]
LOESS = [(101.5, 35.5), (103.0, 37.5), (105.5, 38.0), (107.0, 39.2), (110.0, 39.8), (112.5, 39.0), (113.5, 37.0),
         (112.5, 35.4), (111.0, 34.6), (108.0, 34.4), (104.5, 34.4), (102.5, 34.8)]
VALLEY = [(108.3, 34.0), (110.5, 34.1), (113.0, 34.25), (115.6, 34.5), (117.6, 35.7), (119.3, 37.2), (118.4, 38.3),
          (116.6, 37.4), (114.6, 36.6), (112.6, 35.6), (110.6, 35.6), (108.4, 35.0)]
SITES = {"banpo": (108.98, 34.27), "yangshao": (111.78, 34.77), "zhengzhou": (113.65, 34.75), "anyang": (114.35, 36.1),
         "gobi": (104.0, 41.8)}
YR_KM = 5464            # length of the Yellow River (textbook figure ≈ 5,464 km)

# ---- world window (lon 10–130 °E, lat 0–50 °N): land everywhere, seas drawn on top (stylised)
W_WIN = (10.0, 130.0, 0.0, 50.0)
W_SEAS = {
    "med": [(10, 44.0), (13, 41.5), (16, 38.5), (18.5, 40.2), (20, 39.5), (22, 37), (23.5, 38), (24, 40.5),
            (26, 40.8), (26.5, 40), (26.3, 38.5), (27.3, 37), (29, 36.6), (32, 36.2), (36, 36.6), (35.8, 35),
            (35, 33), (34.3, 31.4), (32.3, 31.3), (30, 31.4), (25, 31.7), (20, 32.2), (19.5, 30.4), (15.5, 32.5),
            (12.5, 33), (11, 33.7), (10.2, 34.2), (10.5, 36.8), (10, 37.3)],
    "black": [(28, 41.2), (29, 41.2), (31.5, 41.3), (36, 41.6), (41.5, 41.5), (41.7, 42.6), (39, 44.5), (37.5, 45),
              (36.5, 45.4), (33.5, 44.5), (32.5, 45.5), (30.7, 46.5), (29.6, 45), (28.6, 44), (28, 42.7)],
    "caspian": [(49, 46.5), (51.5, 47), (53.2, 46.8), (53, 45), (51, 44.4), (52.7, 42), (53, 40), (54, 37.4),
                (51, 36.8), (49, 37.6), (48.9, 38.5), (49.5, 40.3), (48.6, 41.8), (47.5, 43), (47, 44.5)],
    "red": [(32.5, 29.9), (33.2, 28.6), (34.3, 26.3), (35.6, 23.9), (37.25, 19.6), (39.45, 15.6), (43.3, 12.4),
            (43.45, 12.7), (42.7, 16.3), (41.2, 18.6), (39.15, 21.5), (38.1, 24), (36.6, 26), (34.9, 29.5),
            (34.25, 27.75), (33.2, 28.9)],
    "gulf": [(48, 30), (50.3, 30), (51.5, 27.9), (54, 26.6), (56.4, 27.1), (56.3, 26.2), (54, 24.1), (51.5, 24.2),
             (51.6, 25.9), (50, 26.5), (49.6, 27.3)],
    "indian": [(43.3, 12.4), (45, 12.8), (52, 15.6), (55, 17), (57, 18.9), (59.8, 22.5), (57.3, 25.8), (61.5, 25.2),
               (66.5, 25.4), (68.5, 23.5), (72.5, 21), (73, 17), (76, 10), (77.5, 8), (80, 10), (80, 15.5),
               (86, 20), (87, 21.5), (90, 22), (92.3, 21), (94.5, 16), (98, 16.5), (98.5, 8), (101, 3),
               (103.5, 1.5), (104, 0), (42.5, 0), (46, 2.6), (48.6, 5.5), (49.8, 7.5), (50.8, 9.3), (51.1, 10.5),
               (51.25, 11.8), (49.5, 11.4), (46.5, 10.8), (44.2, 10.4), (43.5, 11.2)],
    "pacific": [(104, 0), (104, 1.3), (103.4, 4.0), (102.3, 6.1), (100.4, 7.0), (99.2, 9.2), (99.9, 12.0),
                (100.5, 13.5), (102.3, 12.2), (105.0, 8.6), (106.5, 10.3), (109.2, 11.6), (109.2, 13.8),
                (108.8, 15.4), (106.5, 17.6), (105.7, 19.0), (106.7, 20.7), (108.0, 21.5), (109.7, 21.5),
                (110.3, 21.0), (112.0, 21.7), (114.0, 22.3), (116.5, 23.3), (118.0, 24.4), (119.5, 25.4),
                (120.0, 26.5), (121.4, 28.5), (122.0, 30.0), (121.9, 31.0), (120.8, 32.6), (119.3, 35.0),
                (120.3, 36.0), (122.5, 37.4), (120.7, 37.8), (119.5, 37.1), (118.9, 37.8), (118.0, 39.1),
                (119.5, 39.9), (121.0, 40.9), (122.3, 40.5), (121.2, 38.8), (123.0, 39.7), (124.3, 39.9),
                (125.2, 39.6), (125.5, 38.0), (126.6, 37.4), (126.3, 34.6), (127.5, 34.6), (129.3, 35.3),
                (129.5, 36.5), (128.5, 38.5), (127.5, 39.8), (129.7, 40.9), (130, 42.4), (130, 0)],
}
W_RIVERS = {
    "nile": [(31.2, 30.6), (31.25, 30.0), (30.9, 28.5), (31.3, 27.2), (32.65, 25.7), (32.9, 24.1), (31.6, 22.0),
             (30.6, 20.0), (31.9, 18.2), (32.5, 15.6), (32.6, 12.0), (31.5, 9.5), (31.6, 5.0), (32.5, 3.0)],
    "euphrates": [(38.5, 39.0), (38.3, 37.5), (38.0, 36.8), (39.5, 35.9), (40.5, 35.0), (41.5, 34.4), (43.3, 33.0),
                  (44.3, 32.0), (45.5, 31.2), (47.0, 30.9), (48.0, 30.3)],
    "tigris": [(40.5, 38.3), (42.5, 37.2), (43.1, 36.3), (43.6, 35.0), (44.4, 33.3), (45.7, 32.3), (47.0, 31.1)],
    "indus": [(81.3, 31.0), (79.0, 32.8), (77.6, 34.2), (75.0, 35.6), (73.0, 34.5), (72.2, 33.5), (71.5, 32.0),
              (70.5, 29.0), (68.5, 26.5), (68.0, 24.5), (67.5, 24.0)],
}
W_CIVS = {"nile": (31.4, 27.0), "meso": (44.6, 32.6), "indus": (69.6, 27.6), "hh": (112.5, 35.4)}
BABYLON, ZHENGZHOU = (44.42, 32.54), (113.65, 34.76)
EU_KM = 6280            # great-circle Babylon → Zhengzhou ≈ 6,280 km


class GeoMap(VGroup):
    """Equirectangular map window. ll(lon, lat) → scene point."""

    def __init__(self, win, w, seas, land=LAND, sea=SEA, islands=()):
        super().__init__()
        lo0, lo1, la0, la1 = win
        self.win = win
        self.k = w / (lo1 - lo0)
        self.c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self.frame = Rectangle(width=w, height=(la1 - la0) * self.k, fill_color=land, fill_opacity=1,
                               stroke_color=LAND_EDGE, stroke_width=3)
        self.seas = VGroup(*[Polygon(*[self.raw(*p) for p in pts], fill_color=sea, fill_opacity=1,
                                     stroke_color=LAND_EDGE, stroke_width=1.5) for pts in seas])
        self.isl = VGroup(*[Polygon(*[self.raw(*p) for p in pts], fill_color=land, fill_opacity=1,
                                    stroke_color=LAND_EDGE, stroke_width=1.5) for pts in islands])
        self.add(self.frame, self.seas, self.isl)

    def raw(self, lo, la):
        return (np.array([lo, la, 0]) - self.c0) * self.k

    def ll(self, lo, la):
        s = self.frame.width / (self.win[1] - self.win[0])
        return self.frame.get_center() + (np.array([lo, la, 0]) - self.c0) * s

    def line(self, pts, color, width=4, smooth=True):
        m = VMobject(stroke_color=color, stroke_width=width)
        pp = [self.ll(*p) for p in pts]
        m.set_points_smoothly(pp) if smooth else m.set_points_as_corners(pp)
        return m

    def region(self, pts, color, opacity=0.4, stroke=2):
        pp = [self.ll(*p) for p in pts]
        m = VMobject(fill_color=color, fill_opacity=opacity, stroke_color=color, stroke_width=stroke)
        m.set_points_smoothly(pp + [pp[0]])
        return m


def china_map(w=6.0, center=ORIGIN):
    """rivers are built from ll() AFTER the map is placed (they are not part of the group)."""
    m = GeoMap(CN_WIN, w, [CN_SEA], islands=[TAIWAN]).move_to(center)
    m.yr_up = m.line(YELLOW[:YELLOW_SPLIT + 1], C_WATER, 5)
    m.yr_down = m.line(YELLOW[YELLOW_SPLIT:], C_HH, 7)
    m.yz = m.line(YANGTZE, C_YZ, 6)
    return m


def world_map(w=12.0, center=ORIGIN):
    m = GeoMap(W_WIN, w, list(W_SEAS.values())).move_to(center)
    m.rivers = {k: m.line(v, "#93C5FD", 3) for k, v in W_RIVERS.items()}
    return m


def millet(s=1.0, color="#E9C46A"):
    """foxtail millet stalk: a stem, two leaves and a drooping seed head."""
    stem = VMobject(stroke_color="#65A30D", stroke_width=4).set_points_smoothly(
        [[0, -0.6, 0], [0.02, -0.1, 0], [0.08, 0.35, 0], [0.25, 0.55, 0]])
    lf1 = VMobject(stroke_color="#65A30D", stroke_width=3).set_points_smoothly([[0.01, -0.3, 0], [-0.2, -0.1, 0], [-0.35, -0.15, 0]])
    lf2 = VMobject(stroke_color="#65A30D", stroke_width=3).set_points_smoothly([[0.03, 0.0, 0], [0.22, 0.12, 0], [0.33, 0.05, 0]])
    head = VGroup(*[Ellipse(width=0.13, height=0.09, fill_color=color, fill_opacity=1, stroke_color="#92400E",
                            stroke_width=1).move_to([0.25 + 0.05 * i, 0.55 - 0.11 * i, 0]).rotate(-0.9)
                    for i in range(5)])
    return VGroup(stem, lf1, lf2, head).scale(s)


def hut(s=1.0):
    """round half-sunken Neolithic house (Banpo style): mud wall + thatched cone roof + doorway."""
    wall = Rectangle(width=0.8, height=0.3, fill_color="#9A6B3F", fill_opacity=1, stroke_color="#3F2A16", stroke_width=2)
    roof = Polygon([-0.55, 0.15, 0], [0.55, 0.15, 0], [0, 0.75, 0], fill_color="#C9A15B", fill_opacity=1,
                   stroke_color="#3F2A16", stroke_width=2)
    door = Rectangle(width=0.18, height=0.22, fill_color="#1F1A14", fill_opacity=1, stroke_width=0).move_to([0.05, -0.04, 0])
    smoke = VMobject(stroke_color="#D6D3D1", stroke_width=2, stroke_opacity=0.7).set_points_smoothly(
        [[0, 0.78, 0], [0.08, 0.92, 0], [-0.04, 1.05, 0], [0.06, 1.18, 0]])
    return VGroup(wall, roof, door, smoke).scale(s)


def ding(s=1.0, color=C_BRONZE):
    """Shang bronze ding (tripod cauldron) with two upright handles and a band of 'taotie' decoration."""
    ink = "#3B2410"
    bowl = VMobject(fill_color=color, fill_opacity=1, stroke_color=ink, stroke_width=3)
    bowl.set_points_smoothly([[-0.6, 0.25, 0], [-0.58, -0.1, 0], [-0.35, -0.42, 0], [0, -0.5, 0], [0.35, -0.42, 0],
                              [0.58, -0.1, 0], [0.6, 0.25, 0]])
    bowl.add_line_to(np.array([-0.6, 0.25, 0]))
    rim = RoundedRectangle(corner_radius=0.04, width=1.3, height=0.1, fill_color=color, fill_opacity=1,
                           stroke_color=ink, stroke_width=3).move_to([0, 0.28, 0])
    handles = VGroup(*[VGroup(Line([x - 0.1, 0.3, 0], [x - 0.1, 0.6, 0]), Line([x + 0.1, 0.3, 0], [x + 0.1, 0.6, 0]),
                              Line([x - 0.1, 0.6, 0], [x + 0.1, 0.6, 0])).set_stroke(ink, 4) for x in (-0.38, 0.38)])
    legs = VGroup(*[Polygon([x - 0.07, -0.35, 0], [x + 0.07, -0.35, 0], [x + 0.04, -0.85, 0], [x - 0.04, -0.85, 0],
                            fill_color=color, fill_opacity=1, stroke_color=ink, stroke_width=2.5) for x in (-0.38, 0.0, 0.38)])
    band = VGroup(*[VGroup(Circle(radius=0.05), Arc(radius=0.12, start_angle=PI * 1.1, angle=PI * 0.8))
                    .move_to([x, 0.03, 0]) for x in (-0.28, 0.0, 0.28)]).set_stroke("#4D9078", 3)
    return VGroup(legs, bowl, rim, handles, band).scale(s)


def oracle_bone(s=1.0):
    """an ox shoulder-blade with heat cracks (卜) and incised early Chinese characters."""
    ink = "#5C4A2E"
    body = VMobject(fill_color=BONE, fill_opacity=1, stroke_color=ink, stroke_width=3)
    body.set_points_smoothly([[-0.25, 0.75, 0], [0.25, 0.75, 0], [0.4, 0.2, 0], [0.55, -0.5, 0], [0.2, -0.8, 0],
                              [-0.3, -0.75, 0], [-0.5, -0.3, 0], [-0.35, 0.3, 0], [-0.25, 0.75, 0]])
    cracks = VGroup(*[VGroup(Line([x, y + 0.12, 0], [x, y - 0.12, 0]), Line([x, y, 0], [x + 0.12, y + 0.06, 0]))
                      for x, y in ((-0.15, 0.25, ), (0.15, -0.15), (-0.2, -0.45))]).set_stroke("#1F1A14", 3)
    chars = VGroup(*[Text(ch, font=CJK, font_size=16, color="#7C2D12").move_to([x, y, 0])
                     for ch, x, y in (("王", 0.12, 0.42), ("貞", 0.25, 0.1), ("雨", -0.05, -0.05), ("卜", 0.3, -0.45))])
    return VGroup(body, cracks, chars).scale(s)


def char_card(ch, s=1.0, color=C_HH):
    sq = RoundedRectangle(corner_radius=0.15, width=1.3, height=1.3, fill_color="#1B2130", fill_opacity=1,
                          stroke_color=color, stroke_width=4)
    return VGroup(sq, han(ch, 96, color).move_to(sq)).scale(s)


# ---------------------------------------------------------------- variant A: river or valley?
def map_two_labels(w, label_size=46):
    m = china_map(w)
    m.frame.set_stroke(BLK, 8).set_fill("#5B7F3A")
    m.seas.set_fill("#1D4ED8").set_stroke(BLK, 3)
    m.isl.set_fill("#5B7F3A")
    loess = m.region(LOESS, C_LOESS, 0.55, 0)
    up = m.yr_up.copy().set_stroke(WHITE, 9)
    down = m.yr_down.copy().set_stroke(YEL, 14)
    yz = m.yz.copy().set_stroke("#93C5FD", 7)
    t1 = bold("Hwang Ho Valley", label_size, WHITE, stroke=9)
    t2 = bold("Yellow River", label_size, WHITE, stroke=9)
    t1.move_to(m.ll(103.0, 41.6))
    t2.move_to(m.ll(114.5, 27.5))
    a1 = Arrow(t1.get_bottom() + RIGHT * 0.6, m.ll(111.0, 37.6), buff=0.08, color=WHITE, stroke_width=8)
    a2 = Arrow(t2.get_top(), m.ll(114.6, 34.9), buff=0.08, color=WHITE, stroke_width=8)
    return VGroup(m, loess, yz, up, down, a1, a2, t1, t2)


class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ወንዝ", 120, YEL)
        h2 = amb("ወይስ", 90)
        h3 = amb("ሸለቆ?", 120, YEL)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, top + config.frame_height / 2 - 0.8))
        head.to_edge(LEFT, buff=0.6).set_y(mid)
        g = map_two_labels(7.6)
        g.scale_to_fit_height(top + config.frame_height / 2 - 1.15)
        g.move_to([2.2, top - 0.2 - g.height / 2, 0])      # bottom-right stays free for the duration stamp
        self.add(g, head, band)


# ---------------------------------------------------------------- variant B: same river?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("HWANG HO", 110, YEL, stroke=12)
        eq = bold("=?", 130, WHITE, stroke=12)
        right = bold("YELLOW RIVER", 110, YEL, stroke=12)
        row = VGroup(left, eq, right).arrange(RIGHT, buff=0.35).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        chars = VGroup(char_card("黄", 2.0), char_card("河", 2.0)).arrange(RIGHT, buff=0.4)
        q = amb("አንድ ናቸው?", 110, WHITE)
        pics = VGroup(chars, q).arrange(RIGHT, buff=0.7)
        pics.scale_to_fit_width(min(pics.width, 10.6)).set_x(-0.8)
        pics.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.15)
        self.add(pics, row, band)


# ---------------------------------------------------------------- variant C: where was China born? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ቻይና", 110, YEL)
        h2 = amb("የት ተወለደች?", 100)
        d = ding(1.3)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(5.8)
        block = VGroup(head, d).arrange(DOWN, buff=0.4)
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
        h1 = amb("ወንዝ ወይስ", 110, WHITE)
        h2 = amb("ሸለቆ?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        g = map_two_labels(6.2, 40).next_to(head, DOWN, buff=0.4).set_x(-0.3)
        topic = bold("ANCIENT CHINA · WHERE DID IT BEGIN?", 44, YEL, stroke=8).scale_to_fit_width(6.0).next_to(
            g, DOWN, buff=0.35).set_x(-0.3)
        self.add(g, head, topic, band)
