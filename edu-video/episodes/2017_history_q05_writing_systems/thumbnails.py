"""2017 History Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (world map of the three river-valley civilizations, pyramid, ziggurat,
Chinese royal mound tomb, crown, crossed spears, papyrus with picture signs, clay tablet + reed stylus + wedges,
oracle bone with carved strokes, Chinese character card). All drawings are simple original vector shapes.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "did all three have it?" — empty tick boxes; the answer is NOT shown
  * series identity in the same place every episode: yellow exam band, red "Q5" tag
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
QNO, YEAR, TOPIC = 5, "2017", "what egypt, mesopotamia and china had in common"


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
C_EG = "#C084FC"        # Egypt / Nile (violet)
C_ME = "#FB923C"        # Mesopotamia / Tigris–Euphrates (orange)
C_CN = "#FACC15"        # China / Hwang Ho (yellow)
CIV_COLORS = (C_EG, C_ME, C_CN)
SAND = "#E9C46A"
MUD = "#B5793F"
CLAY = "#A8754A"
CLAY_INK = "#4A2C14"
PAPYRUS = "#E8D9A8"
BONE = "#EADFC4"
SEA = "#163E66"
LAND = "#2F3B2C"
LAND_EDGE = "#7C8B5E"

# ---- world window (lon 10–130 °E, lat 0–50 °N): land everywhere, seas drawn on top (stylised; from History Q4)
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
    "hwangho": [(95.9, 34.9), (99.0, 34.3), (101.5, 35.6), (103.8, 36.1), (105.2, 37.6), (106.8, 39.6), (107.8, 40.6),
                (110.8, 40.5), (111.2, 40.0), (110.5, 37.8), (110.3, 35.2), (110.4, 34.6), (112.4, 34.85),
                (114.4, 34.9), (116.2, 36.0), (118.0, 37.4), (119.1, 37.75)],
}
CIV_LL = {"egypt": (31.4, 27.0), "meso": (44.6, 32.6), "china": (112.5, 35.4)}
CIV_RIVER = {"egypt": ("nile",), "meso": ("euphrates", "tigris"), "china": ("hwangho",)}


class GeoMap(VGroup):
    """Equirectangular map window. ll(lon, lat) → scene point. (Same helper as History Q4.)"""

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


def world_map(w=12.0, center=ORIGIN):
    """rivers are built from ll() AFTER the map is placed (they are not part of the group)."""
    m = GeoMap(W_WIN, w, list(W_SEAS.values())).move_to(center)
    m.rivers = {k: m.line(v, "#93C5FD", 3) for k, v in W_RIVERS.items()}
    return m


# ---- monuments
def pyramid(s=1.0):
    """an Egyptian pyramid: lit face, shaded face, sand line."""
    lit = Polygon([-1.0, 0, 0], [0.22, 0, 0], [0, 1.0, 0], fill_color=SAND, fill_opacity=1, stroke_color="#7A5A1E",
                  stroke_width=2.5)
    dark = Polygon([0.22, 0, 0], [1.0, 0, 0], [0, 1.0, 0], fill_color="#B8892F", fill_opacity=1, stroke_color="#7A5A1E",
                   stroke_width=2.5)
    courses = VGroup(*[Line([-1.0 + 0.2 * i, 0.2 * i, 0], [0.22 - 0.044 * i, 0.2 * i, 0]) for i in range(1, 5)]
                     ).set_stroke("#9C7A35", 1.5)
    ground = Line([-1.25, 0, 0], [1.25, 0, 0], color="#D4A857", stroke_width=4)
    return VGroup(ground, lit, dark, courses).scale(s)


def ziggurat(s=1.0):
    """a stepped mud-brick temple tower with a shrine on top and a front stairway. [-1] is the shrine."""
    tiers = VGroup()
    y = 0.0
    for w_, h_ in ((2.0, 0.42), (1.45, 0.38), (0.95, 0.34)):
        r = Rectangle(width=w_, height=h_, fill_color=MUD, fill_opacity=1, stroke_color="#5C3B1E", stroke_width=2.5)
        r.move_to([0, y + h_ / 2, 0])
        tiers.add(r)
        y += h_
    bricks = VGroup(*[Line([-w_ / 2 + 0.05, t.get_y(), 0], [w_ / 2 - 0.05, t.get_y(), 0])
                      for t, w_ in zip(tiers, (2.0, 1.45, 0.95))]).set_stroke("#8A5A2E", 1.5)
    stair = Polygon([-0.14, 0, 0], [0.14, 0, 0], [0.1, 0.8, 0], [-0.1, 0.8, 0], fill_color="#D9A066", fill_opacity=1,
                    stroke_color="#5C3B1E", stroke_width=2)
    steps = VGroup(*[Line([-0.13 + 0.005 * i, 0.08 * i, 0], [0.13 - 0.005 * i, 0.08 * i, 0]) for i in range(1, 10)]
                   ).set_stroke("#8A5A2E", 1.2)
    sh_body = Rectangle(width=0.5, height=0.3, fill_color="#E8C07A", fill_opacity=1, stroke_color="#5C3B1E",
                        stroke_width=2.5).move_to([0, y + 0.15, 0])
    sh_roof = Rectangle(width=0.62, height=0.07, fill_color="#5C3B1E", fill_opacity=1, stroke_width=0
                        ).next_to(sh_body, UP, buff=0)
    sh_door = Rectangle(width=0.12, height=0.18, fill_color="#3B2410", fill_opacity=1, stroke_width=0
                        ).align_to(sh_body, DOWN).set_x(0)
    shrine = VGroup(sh_body, sh_roof, sh_door)
    ground = Line([-1.25, 0, 0], [1.25, 0, 0], color="#D4A857", stroke_width=4)
    return VGroup(ground, tiers, bricks, stair, steps, shrine).scale(s)


def mound_tomb(s=1.0):
    """a Chinese royal tomb: a great stepped earthen mound with grass on top, two guardian pillars in front."""
    body = Polygon([-1.1, 0, 0], [1.1, 0, 0], [0.75, 0.42, 0], [0.55, 0.42, 0], [0.4, 0.72, 0], [-0.4, 0.72, 0],
                   [-0.55, 0.42, 0], [-0.75, 0.42, 0], fill_color="#8A6A3E", fill_opacity=1, stroke_color="#4A3418",
                   stroke_width=2.5)
    grass = VGroup(*[Line([x - 0.03, 0.72, 0], [x + 0.03, 0.8, 0]) for x in np.linspace(-0.35, 0.35, 8)] +
                   [Line([x - 0.03, 0.42, 0], [x + 0.03, 0.5, 0]) for x in (-0.7, -0.62, 0.62, 0.7)]
                   ).set_stroke("#65A30D", 3)
    pillars = VGroup(*[VGroup(Rectangle(width=0.1, height=0.38, fill_color="#9CA3AF", fill_opacity=1,
                                        stroke_color="#374151", stroke_width=1.5),
                              Rectangle(width=0.18, height=0.05, fill_color="#6B7280", fill_opacity=1, stroke_width=0)
                              .shift(UP * 0.21)).move_to([x, 0.19, 0]) for x in (-1.25, 1.25)])
    ground = Line([-1.45, 0, 0], [1.45, 0, 0], color="#A3A35A", stroke_width=4)
    return VGroup(ground, body, grass, pillars).scale(s)


def crown(s=1.0, color="#F5C542"):
    pts = [(-0.5, 0), (0.5, 0), (0.55, 0.5), (0.27, 0.24), (0, 0.6), (-0.27, 0.24), (-0.55, 0.5)]
    c = Polygon(*[[x, y, 0] for x, y in pts], fill_color=color, fill_opacity=1, stroke_color="#7A5A1E", stroke_width=2.5)
    band = Rectangle(width=1.0, height=0.12, fill_color="#C48F1E", fill_opacity=1, stroke_width=0).move_to([0, 0.07, 0])
    gems = VGroup(*[Dot([x, y, 0], radius=0.05, color=col) for (x, y), col in
                    (((-0.55, 0.5), "#EF4444"), ((0, 0.6), "#60A5FA"), ((0.55, 0.5), "#EF4444"))])
    return VGroup(c, band, gems).scale(s)


def temple_icon(s=1.0, color="#CBD5E1"):
    roof = Polygon([-0.55, 0.55, 0], [0.55, 0.55, 0], [0, 0.85, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    cols = VGroup(*[Rectangle(width=0.1, height=0.45, fill_color=color, fill_opacity=1, stroke_width=0)
                    .move_to([x, 0.3, 0]) for x in (-0.36, -0.12, 0.12, 0.36)])
    base = Rectangle(width=1.1, height=0.08, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 0.04, 0])
    return VGroup(roof, cols, base).scale(s)


def spears(s=1.0, color="#E5E7EB"):
    """two crossed spears behind a round shield: war."""
    out = VGroup()
    for sgn in (1, -1):
        shaft = Line([-0.7 * sgn, -0.7, 0], [0.6 * sgn, 0.6, 0], color="#A16207", stroke_width=6)
        tip = Polygon([0.6 * sgn, 0.6, 0], [0.82 * sgn, 0.82, 0], [0.52 * sgn, 0.72, 0], fill_color=color,
                      fill_opacity=1, stroke_width=0)
        tip2 = Polygon([0.6 * sgn, 0.6, 0], [0.82 * sgn, 0.82, 0], [0.72 * sgn, 0.52, 0], fill_color=color,
                       fill_opacity=1, stroke_width=0)
        out.add(VGroup(shaft, tip, tip2))
    shield = VGroup(Circle(radius=0.36, fill_color="#7F1D1D", fill_opacity=1, stroke_color=color, stroke_width=4),
                    Circle(radius=0.1, fill_color=color, fill_opacity=1, stroke_width=0))
    return VGroup(out, shield).scale(s)


# ---- writing
def _eye(ink):
    e = Ellipse(width=0.36, height=0.16, stroke_color=ink, stroke_width=3)
    return VGroup(e, Dot(radius=0.045, color=ink), Line([-0.06, -0.08, 0], [-0.1, -0.2, 0], color=ink, stroke_width=3))


def _bird(ink):
    body = Polygon([-0.16, 0.0, 0], [0.12, 0.04, 0], [0.2, -0.06, 0], [0.0, -0.1, 0], [-0.2, -0.04, 0],
                   fill_color=ink, fill_opacity=1, stroke_width=0)
    head = Dot([0.13, 0.11, 0], radius=0.055, color=ink)
    beak = Polygon([0.18, 0.12, 0], [0.26, 0.1, 0], [0.18, 0.08, 0], fill_color=ink, fill_opacity=1, stroke_width=0)
    legs = VGroup(Line([0.0, -0.1, 0], [-0.02, -0.22, 0]), Line([0.06, -0.09, 0], [0.07, -0.22, 0])).set_stroke(ink, 2.5)
    return VGroup(body, head, beak, legs)


def _water(ink):
    pts = [[-0.22 + 0.055 * i, 0.04 if i % 2 else -0.04, 0] for i in range(9)]
    return VMobject(stroke_color=ink, stroke_width=3).set_points_as_corners(pts)


def _reed(ink):
    stem = Line([0, -0.18, 0], [0, 0.12, 0], color=ink, stroke_width=3)
    leaf = VMobject(stroke_color=ink, stroke_width=3).set_points_smoothly([[0, 0.12, 0], [0.08, 0.18, 0], [0.02, 0.24, 0]])
    leaf2 = VMobject(stroke_color=ink, stroke_width=3).set_points_smoothly([[0, 0.0, 0], [-0.08, 0.08, 0], [-0.06, 0.16, 0]])
    return VGroup(stem, leaf, leaf2)


def _sun(ink):
    return VGroup(Circle(radius=0.11, stroke_color=ink, stroke_width=3), Dot(radius=0.035, color=ink))


def _snake(ink):
    return VMobject(stroke_color=ink, stroke_width=3).set_points_smoothly(
        [[-0.2, -0.02, 0], [-0.1, 0.05, 0], [0.0, -0.03, 0], [0.1, 0.04, 0], [0.18, 0.0, 0], [0.22, 0.06, 0]])


def papyrus(s=1.0, ink="#1E3A8A", red="#9A3412"):
    """a papyrus sheet with stylised picture signs in two columns. [-1] = the signs (in drawing order)."""
    sheet = Rectangle(width=1.3, height=1.9, fill_color=PAPYRUS, fill_opacity=1, stroke_color="#8C7A4A", stroke_width=2)
    fibres = VGroup(*[Line([-0.6, y, 0], [0.6, y, 0]) for y in np.linspace(-0.8, 0.8, 9)]).set_stroke("#D8C58E", 1)
    rolls = VGroup(*[RoundedRectangle(corner_radius=0.06, width=1.42, height=0.13, fill_color="#CDBB82", fill_opacity=1,
                                      stroke_color="#8C7A4A", stroke_width=2).move_to([0, y, 0]) for y in (0.98, -0.98)])
    makers = [(_eye, ink), (_bird, ink), (_water, ink), (_reed, red), (_sun, red), (_snake, ink)]
    signs = VGroup()
    for i, (mk, col) in enumerate(makers):
        g = mk(col)
        g.move_to([-0.3 if i % 2 == 0 else 0.3, 0.55 - 0.55 * (i // 2), 0])
        signs.add(g)
    return VGroup(sheet, fibres, rolls, signs).scale(s)


def wedge(direction=RIGHT, size=0.16, color=CLAY_INK):
    """one cuneiform wedge: a triangular head with a short tail, pointing along `direction`."""
    head = Polygon([0, 0.5, 0], [0, -0.5, 0], [0.55, 0, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    tail = Line([0.5, 0, 0], [1.35, 0, 0], color=color, stroke_width=3)
    g = VGroup(head, tail).scale(size, about_point=ORIGIN)
    ang = np.arctan2(direction[1], direction[0])
    return g.rotate(ang, about_point=ORIGIN)


# (dx, dy, direction) per wedge, grouped into four "signs"
_SIGNS = [
    [(0.0, 0.0, RIGHT), (0.0, -0.12, RIGHT), (0.3, 0.06, DOWN)],
    [(0.0, 0.0, DOWN), (0.12, 0.0, DOWN), (0.24, 0.0, DOWN)],
    [(0.0, 0.0, RIGHT), (0.25, 0.08, DR), (0.25, -0.1, UR)],
    [(0.0, 0.0, DR), (0.15, 0.0, DOWN), (0.0, -0.18, RIGHT)],
]


def clay_tablet(s=1.0):
    """a clay tablet with ruled lines and empty slots; .slots = positions (unscaled) for the wedges."""
    body = RoundedRectangle(corner_radius=0.22, width=1.5, height=1.9, fill_color=CLAY, fill_opacity=1,
                            stroke_color="#5C3B1E", stroke_width=3)
    rules = VGroup(*[Line([-0.62, y, 0], [0.62, y, 0]) for y in (0.42, -0.12, -0.62)]).set_stroke("#8A5A35", 1.5)
    t = VGroup(body, rules).scale(s)
    return t


def tablet_wedges(tablet, s=1.0):
    """every wedge for a tablet built with clay_tablet(s), in writing order (rows top→bottom)."""
    c = tablet.get_center()
    out = VGroup()
    origins = [(-0.47, 0.58), (0.13, 0.58), (-0.47, 0.05), (0.13, 0.05), (-0.47, -0.46), (0.13, -0.46)]
    for k, (ox, oy) in enumerate(origins):
        for dx, dy, d in _SIGNS[k % len(_SIGNS)]:
            w = wedge(d, 0.13 * s)
            w.shift(c + np.array([(ox + dx) * s, (oy + dy) * s, 0]))
            out.add(w)
    return out


def stylus(s=1.0):
    """a cut reed pen: long shaft, angled triangular tip at the ORIGIN (so move_to(tip) presses there)."""
    shaft = Polygon([0.06, 0.15, 0], [0.16, 0.12, 0], [0.62, 1.55, 0], [0.5, 1.6, 0], fill_color="#D6C08A",
                    fill_opacity=1, stroke_color="#6B5A2E", stroke_width=2)
    tip = Polygon([0, 0, 0], [0.16, 0.12, 0], [0.06, 0.15, 0], fill_color="#B39960", fill_opacity=1,
                  stroke_color="#6B5A2E", stroke_width=2)
    nodes = VGroup(*[Line([0.2 + 0.11 * i, 0.5 + 0.33 * i, 0], [0.31 + 0.11 * i, 0.47 + 0.33 * i, 0])
                     for i in range(3)]).set_stroke("#6B5A2E", 2)
    return VGroup(shaft, tip, nodes).scale(s, about_point=ORIGIN)


def oracle_bone(s=1.0, ink="#7C2D12"):
    """an ox shoulder-blade. [1] = heat cracks, [2] = carved signs (each a list of simple strokes)."""
    edge = "#5C4A2E"
    body = VMobject(fill_color=BONE, fill_opacity=1, stroke_color=edge, stroke_width=3)
    body.set_points_smoothly([[-0.25, 0.85, 0], [0.25, 0.85, 0], [0.42, 0.25, 0], [0.58, -0.55, 0], [0.22, -0.9, 0],
                              [-0.32, -0.85, 0], [-0.55, -0.35, 0], [-0.38, 0.3, 0], [-0.25, 0.85, 0]])
    cracks = VGroup(*[VGroup(Line([x, y + 0.12, 0], [x, y - 0.12, 0]), Line([x, y, 0], [x + 0.12, y + 0.06, 0]))
                      for x, y in ((-0.22, 0.45), (-0.3, -0.05), (-0.22, -0.55))]).set_stroke("#1F1A14", 3)
    # carved signs (stylised, original): sun (circle + dot), person (two strokes), tree (cross + roots), moon
    sun = VGroup(Circle(radius=0.1, stroke_color=ink, stroke_width=3), Dot(radius=0.025, color=ink)).move_to([0.12, 0.5, 0])
    person = VGroup(Line([0.12, 0.25, 0], [0.04, 0.03, 0]), Line([0.1, 0.17, 0], [0.2, 0.05, 0])).set_stroke(ink, 3)
    tree = VGroup(Line([0.2, -0.08, 0], [0.2, -0.36, 0]), Line([0.1, -0.15, 0], [0.3, -0.15, 0]),
                  Line([0.2, -0.3, 0], [0.1, -0.4, 0]), Line([0.2, -0.3, 0], [0.3, -0.4, 0])).set_stroke(ink, 3)
    moon = VMobject(stroke_color=ink, stroke_width=3).set_points_smoothly(
        [[0.02, -0.5, 0], [-0.08, -0.6, 0], [-0.04, -0.73, 0], [0.06, -0.76, 0]])
    signs = VGroup(sun, person, tree, moon)
    return VGroup(body, cracks, signs).scale(s)


def char_card(ch, s=1.0, color=C_CN):
    sq = RoundedRectangle(corner_radius=0.15, width=1.3, height=1.3, fill_color="#1B2130", fill_opacity=1,
                          stroke_color=color, stroke_width=4)
    return VGroup(sq, han(ch, 96, color).move_to(sq)).scale(s)


def tick_box(s=1.0, color=WHITE):
    return RoundedRectangle(corner_radius=0.08, width=0.5, height=0.5, stroke_color=color, stroke_width=5,
                            fill_color=BLK, fill_opacity=0.35).scale(s)


# ---------------------------------------------------------------- variant A: did all three build them?
def civ_boxes(names=("EGYPT", "MESOPOTAMIA", "CHINA"), size=40, s=1.0):
    rows = VGroup()
    for n, col in zip(names, CIV_COLORS):
        rows.add(VGroup(tick_box(1.1 * s), bold(n, size, col, stroke=8)).arrange(RIGHT, buff=0.3))
    return rows.arrange(DOWN, aligned_edge=LEFT, buff=0.28)


class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ሶስቱም", 130, YEL)
        h2 = amb("የጋሩት?", 120)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, 3.2))
        head.to_edge(LEFT, buff=0.6).set_y(top - 0.35 - head.height / 2)
        boxes = civ_boxes(size=36).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        pyr = pyramid(2.3)
        q = bold("?", 200, YEL, stroke=16)
        art = VGroup(pyr, q).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        art.scale_to_fit_height(min(art.height, top + config.frame_height / 2 - 1.6))
        art.move_to([3.3, top - 0.3 - art.height / 2, 0])     # bottom-right stays free for the duration stamp
        self.add(glow(q, YEL, w=30), art, head, boxes, band)


# ---------------------------------------------------------------- variant B: tombs or writing?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("TOMBS", 120, WHITE, stroke=12)
        vs = bold("OR", 90, YEL, stroke=12)
        right = bold("WRITING?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.0).set_x(0)
        row.set_y(top - 0.5 - row.height / 2)
        pyr = pyramid(1.6)
        tab = clay_tablet(1.25)
        tab.add(tablet_wedges(tab, 1.25))
        pics = VGroup(pyr, tab).arrange(RIGHT, buff=2.2)
        pics.scale_to_fit_height(min(pics.height, row.get_bottom()[1] + config.frame_height / 2 - 0.9))
        pics.set_x(-1.2).set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.1)
        self.add(pics, row, band)


# ---------------------------------------------------------------- variant C: the shared achievement? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የጋራ", 110, YEL)
        h2 = amb("ስኬታቸው?", 100)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        boxes = civ_boxes(size=34, s=0.9)
        block = VGroup(head, boxes).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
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
        h1 = amb("ሶስቱም", 140, YEL)
        h2 = amb("የጋሩት?", 120, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 5.6)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        pyr = pyramid(1.5)
        q = bold("?", 170, YEL, stroke=14)
        art = VGroup(pyr, q).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).next_to(head, DOWN, buff=0.4).set_x(-0.3)
        boxes = civ_boxes(size=40).scale_to_fit_width(5.0).next_to(art, DOWN, buff=0.45).set_x(-0.3)
        topic = bold("WHAT DID ALL THREE SHARE?", 44, YEL, stroke=8).scale_to_fit_width(6.0).next_to(
            boxes, DOWN, buff=0.4).set_x(-0.3)
        self.add(glow(q, YEL, w=26), art, head, boxes, topic, band)
