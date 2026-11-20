"""2017 History Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ታሪክ" pill top-left, "Q2" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, C_VX  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 2, "2017", "genus homo sites"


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
    vign = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0).set_fill(BLK, 0)
    scene.add(bg, rays, vign)


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def series_tag():
    return VGroup(pill(f"{YEAR} ማትሪክ · ታሪክ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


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
BONE = "#EADFC4"
C_AWASH = "#38BDF8"     # Awash river / valley
C_OMO = "#2DD4BF"       # Omo river / valley
C_AKSUM = "#C084FC"     # Aksum (kingdom, recent)
C_AFAR = "#FB923C"      # Afar region
C_LUCY = "#94A3B8"      # Australopithecus (not Homo)
C_HOMO = "#FACC15"      # Genus Homo
DIRT = "#8B5E34"

# simplified Ethiopia outline (lon, lat) — same outline as History Q1 / Geography Q2
ETH = [(36.5, 14.3), (37.4, 14.5), (38.4, 14.4), (39.1, 14.7), (40.0, 14.5), (40.8, 13.9), (41.6, 13.3),
       (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (42.9, 10.9), (43.6, 9.4), (44.5, 8.9), (46.0, 8.0),
       (47.9, 8.0), (45.0, 5.0), (44.0, 4.9), (42.8, 4.3), (42.0, 4.0), (41.0, 3.9), (40.0, 3.9),
       (39.5, 3.5), (38.7, 3.6), (38.0, 3.6), (37.0, 4.4), (36.0, 4.5), (35.3, 5.4), (35.0, 6.0),
       (34.6, 6.5), (34.0, 7.2), (33.0, 7.8), (33.3, 8.4), (34.1, 8.6), (34.1, 9.5), (34.4, 10.6),
       (35.0, 11.0), (35.3, 12.0), (36.1, 12.7)]
# Afar region (approximate administrative outline)
AFAR = [(39.75, 14.5), (40.8, 13.9), (41.6, 13.3), (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (41.4, 10.4),
        (40.9, 9.5), (40.3, 9.1), (39.9, 9.6), (40.0, 10.6), (39.7, 11.7), (39.75, 12.8), (39.55, 13.7)]
# Awash: source west of Addis → Melka Kunture → Koka → Awash town → Middle Awash → Lake Abbe
AWASH = [(38.1, 9.05), (38.45, 8.8), (38.9, 8.45), (39.3, 8.45), (39.8, 8.8), (40.2, 9.05), (40.4, 9.6),
         (40.55, 10.2), (40.75, 10.8), (41.1, 11.3), (41.45, 11.65), (41.75, 11.3)]
# Omo (Gibe): highlands SW of Addis → south → Lake Turkana
OMO = [(37.6, 8.7), (37.4, 8.2), (37.15, 7.6), (36.85, 7.1), (36.5, 6.6), (36.2, 6.1), (35.95, 5.6),
       (35.9, 5.1), (36.0, 4.7), (36.05, 4.5)]
SITES = {"herto": (40.53, 10.28), "kibish": (35.95, 5.35), "aksum": (38.72, 14.13), "hadar": (40.6, 11.1),
         "melka": (38.6, 8.72), "abbe": (41.8, 11.2)}


class EthMap(VGroup):
    """Ethiopia outline at width w, with ll(lon, lat) → scene point."""

    def __init__(self, w=4.0, fill="#14532D", stroke="#4ADE80"):
        super().__init__()
        self.k = 1.0
        self.ref = np.array([40.5, 9.0, 0])
        pts = [self._raw(lo, la) for lo, la in ETH]
        self.poly = Polygon(*pts, fill_color=fill, fill_opacity=1, stroke_color=stroke, stroke_width=4)
        self.add(self.poly)
        self.scale(w / self.poly.width)

    def _raw(self, lo, la):
        return np.array([lo, la, 0]) - self.ref

    def ll(self, lo, la):
        # map the raw coordinate through the polygon's current transform (uniform scale + shift)
        p0 = self._raw(*ETH[0][:2])
        p1 = self._raw(*ETH[7][:2])
        a, b = self.poly.get_vertices()[0], self.poly.get_vertices()[7]
        s = np.linalg.norm(b - a) / np.linalg.norm(p1 - p0)
        return a + (self._raw(lo, la) - p0) * s

    def river(self, pts, color, width=6):
        r = VMobject(stroke_color=color, stroke_width=width)
        r.set_points_smoothly([self.ll(*p) for p in pts])
        return r

    def region(self, pts, color, opacity=0.35):
        return Polygon(*[self.ll(*p) for p in pts], fill_color=color, fill_opacity=opacity, stroke_color=color,
                       stroke_width=3)


def skull(s=1.0, bone=BONE, ink="#1F1A14", outline=False):
    """front-view skull. outline=True: stroke-only (a fossil 'ghost')."""
    fo = 0 if outline else 1
    cran = Ellipse(width=1.0, height=1.0, fill_color=bone, fill_opacity=fo, stroke_color=ink if not outline else bone,
                   stroke_width=5).shift(UP * 0.12)
    cheek = RoundedRectangle(corner_radius=0.18, width=0.86, height=0.5, fill_color=bone, fill_opacity=fo,
                             stroke_width=0).shift(DOWN * 0.22)
    jaw = RoundedRectangle(corner_radius=0.12, width=0.52, height=0.3, fill_color=bone, fill_opacity=fo,
                           stroke_color=ink if not outline else bone, stroke_width=5).shift(DOWN * 0.5)
    eyes = VGroup(*[Ellipse(width=0.28, height=0.24, fill_color=ink, fill_opacity=1 if not outline else 0,
                            stroke_color=ink if not outline else bone, stroke_width=4).shift(RIGHT * x + DOWN * 0.08)
                    for x in (-0.19, 0.19)])
    nose = Polygon([-0.06, -0.24, 0], [0.06, -0.24, 0], [0, -0.12, 0], fill_color=ink, fill_opacity=1 if not outline else 0,
                   stroke_color=ink if not outline else bone, stroke_width=3)
    teeth = VGroup(*[Line([x, -0.6, 0], [x, -0.42, 0], stroke_color=ink if not outline else bone, stroke_width=3)
                     for x in (-0.13, 0, 0.13)])
    g = VGroup(cran, cheek, jaw, eyes, nose, teeth) if not outline else VGroup(cran, jaw, eyes, nose, teeth)
    return g.scale(s)


def stele(s=1.0, color="#A8A29E"):
    """Aksum obelisk (stele) with false windows and a round top."""
    body = Polygon([-0.17, -0.75, 0], [0.17, -0.75, 0], [0.14, 0.62, 0], [0, 0.78, 0], [-0.14, 0.62, 0],
                   fill_color=color, fill_opacity=1, stroke_color="#1F1A14", stroke_width=4)
    wins = VGroup(*[Rectangle(width=0.12, height=0.08, fill_color="#44403C", fill_opacity=1, stroke_width=0)
                    .move_to([0, y, 0]) for y in (-0.45, -0.2, 0.05, 0.3)])
    base = Rectangle(width=0.5, height=0.1, fill_color="#78716C", fill_opacity=1, stroke_width=0).move_to([0, -0.8, 0])
    return VGroup(body, wins, base).scale(s)


def brush(s=1.0):
    handle = RoundedRectangle(corner_radius=0.06, width=0.16, height=0.9, fill_color="#B45309", fill_opacity=1,
                              stroke_color="#1F1A14", stroke_width=3).shift(UP * 0.55)
    ferrule = Rectangle(width=0.26, height=0.14, fill_color="#D4D4D8", fill_opacity=1, stroke_color="#1F1A14",
                        stroke_width=3)
    bristles = Polygon([-0.14, -0.07, 0], [0.14, -0.07, 0], [0.2, -0.45, 0], [-0.2, -0.45, 0], fill_color="#FDE68A",
                       fill_opacity=1, stroke_color="#1F1A14", stroke_width=3)
    return VGroup(handle, ferrule, bristles).rotate(-0.5).scale(s)


def pin(color, s=1.0):
    head = Circle(radius=0.16, fill_color=color, fill_opacity=1, stroke_color="#0B0B0F", stroke_width=3)
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.11).rotate(PI).next_to(head, DOWN, buff=-0.04)
    dot = Dot(head.get_center(), radius=0.05, color="#0B0B0F")
    g = VGroup(tip, head, dot).scale(s)
    g.tip_point = lambda: tip.get_bottom()
    return g


def map_scene(w=4.6, rivers=False):
    m = EthMap(w)
    m.poly.set_fill("#166534").set_stroke(BLK, 8)
    g = VGroup(m)
    if rivers:
        g.add(m.river(AWASH, C_AWASH, 8), m.river(OMO, C_OMO, 8))
    st = stele(0.5).move_to(m.ll(*SITES["aksum"]) + UP * 0.1)
    sk = skull(0.55).move_to(m.ll(39.2, 8.0))
    g.add(st, sk)
    g.map = m
    return g


# ---------------------------------------------------------------- variant A: where was Homo found?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("HOMO", 120, YEL, stroke=12)
        h2 = amb("የት", 110)
        h3 = amb("ተገኘ?", 110)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, top + config.frame_height / 2 - 0.8))
        head.to_edge(LEFT, buff=0.6).set_y((top - config.frame_height / 2) / 2)
        g = map_scene(6.6)
        g.to_edge(RIGHT, buff=0.4).set_y((top - config.frame_height / 2) / 2 + 0.05)
        sk = g[-1]
        sk.scale(1.9)
        q = bold("?", 150, YEL, stroke=14).next_to(sk, UR, buff=-0.15)
        br = brush(1.2).next_to(sk, LEFT, buff=-0.2).shift(UP * 0.3)
        self.add(g, glow(sk[0], YEL, w=24), q, br, head, band)


# ---------------------------------------------------------------- variant B: Afar or Awash?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("AFAR", 120, C_AFAR, stroke=12)
        vs = amb("ወይስ", 70, YEL)
        right = bold("AWASH", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(10.0).set_x(-0.9)
        row.set_y(top - 0.5 - row.height / 2)
        blob = Polygon(*[np.array([lo - 40.8, (la - 12.0) * 1.0, 0]) for lo, la in AFAR], fill_color=C_AFAR,
                       fill_opacity=1, stroke_color=BLK, stroke_width=8).scale(0.62)
        river = VMobject(stroke_color=C_AWASH, stroke_width=22).set_points_smoothly(
            [np.array([lo - 40.0, la - 10.0, 0]) * 0.8 for lo, la in AWASH])
        river_bg = river.copy().set_stroke(BLK, 34)
        sk = skull(1.35)
        pics = VGroup(blob, sk, VGroup(river_bg, river)).arrange(RIGHT, buff=1.0).set_x(-0.9)
        pics.to_edge(DOWN, buff=0.55)
        q = bold("?", 200, YEL, stroke=14).next_to(row, RIGHT, buff=0.35).shift(DOWN * 0.1)
        self.add(pics, q, row, band)


# ---------------------------------------------------------------- variant C: which pair? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ጥንድ?", 120, YEL)
        sk = skull(1.3)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(5.6)
        block = VGroup(head, sk).arrange(DOWN, buff=0.4)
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
        h1 = bold("HOMO", 130, YEL, stroke=12)
        h2 = amb("የት ተገኘ?", 110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        g = map_scene(5.6).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        sk = g[-1]
        sk.scale(1.8)
        q = bold("?", 140, YEL, stroke=14).next_to(sk, UR, buff=-0.15)
        br = brush(1.1).next_to(sk, LEFT, buff=-0.2).shift(UP * 0.3)
        topic = bold("GENUS HOMO · ETHIOPIA", 44, C_HOMO, stroke=8).scale_to_fit_width(5.8).next_to(g, DOWN, buff=0.4).set_x(-0.3)
        self.add(g, glow(sk[0], YEL, w=24), q, br, head, topic, band)
