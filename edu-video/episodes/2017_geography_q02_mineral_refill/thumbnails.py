"""2017 Geography Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ጂኦግራፊ" pill top-left, "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "non-renewable resources"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ጂኦግራፊ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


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




# ---------------------------------------------------------------- resource icons (also used by scenes.py)
C_WATER, C_AIR, C_SOIL, C_MIN = "#38BDF8", "#5EEAD4", "#C08457", "#FBBF24"


def drop_icon(s=1.0, color=C_WATER, stroke=None):
    pts = [np.array([0.62 * np.sin(t) * np.sin(t / 2), 0.9 * np.cos(t), 0]) for t in np.linspace(0, TAU, 60)]
    d = Polygon(*pts, fill_color=color, fill_opacity=1, stroke_width=0 if stroke is None else stroke,
                stroke_color=BLK)
    shine = Arc(radius=0.28, start_angle=PI * 0.95, angle=PI * 0.35, color=WHITE, stroke_width=5).move_to(
        d.get_center() + LEFT * 0.17 + DOWN * 0.12)
    return VGroup(d, shine).scale(s)


def air_icon(s=1.0, color=C_AIR, stroke=None):
    g = VGroup()
    for i, (w, y) in enumerate(((1.5, 0.45), (1.9, 0.0), (1.2, -0.45))):
        f = ParametricFunction(lambda t, w=w: np.array([t, 0.08 * np.sin(5 * t), 0]), t_range=[-w / 2, w / 2],
                               color=color, stroke_width=9)
        curl = Arc(radius=0.17, start_angle=-PI / 2, angle=1.4 * PI, color=color, stroke_width=9)
        curl.move_to(f.get_end() + UP * 0.12 + RIGHT * 0.05)
        line = VGroup(f, curl).shift(UP * y + RIGHT * (0.15 * (i - 1)))
        if stroke:
            line = VGroup(*[m.copy().set_stroke(BLK, 9 + stroke) for m in line], line)
        g.add(line)
    return g.scale(s)


def soil_icon(s=1.0, stroke=None):
    cols = ["#4A2C17", "#8B5A2B", "#A8A29E"]
    layers = VGroup(*[RoundedRectangle(corner_radius=0.08, width=1.7, height=h, fill_color=c, fill_opacity=1,
                                       stroke_width=0 if stroke is None else stroke, stroke_color=BLK)
                      for c, h in zip(cols, (0.4, 0.5, 0.45))]).arrange(DOWN, buff=0.04)
    grass = VGroup(*[Line(ORIGIN, UP * 0.25 + RIGHT * 0.06 * ((i % 3) - 1), color="#4ADE80", stroke_width=6)
                     .move_to(layers[0].get_top() + RIGHT * (-0.65 + 0.26 * i) + UP * 0.1) for i in range(6)])
    pebbles = VGroup(*[Circle(radius=0.06, fill_color="#D6D3D1", fill_opacity=1, stroke_width=0)
                       .move_to(layers[2].get_center() + RIGHT * x + UP * y)
                       for x, y in ((-0.5, 0.05), (0.1, -0.08), (0.55, 0.06))])
    return VGroup(layers, grass, pebbles).move_to(ORIGIN).scale(s)


def mineral_icon(s=1.0, color=C_MIN, stroke=None):
    outer = [(-0.75, 0.25), (-0.4, 0.62), (0.4, 0.62), (0.75, 0.25), (0, -0.75)]
    gem = Polygon(*[np.array([x, y, 0]) for x, y in outer], fill_color=color, fill_opacity=1,
                  stroke_color=BLK if stroke else "#B45309", stroke_width=stroke or 3)
    facets = VGroup(Line([-0.75, 0.25, 0], [0.75, 0.25, 0]), Line([-0.4, 0.62, 0], [-0.2, 0.25, 0]),
                    Line([0.4, 0.62, 0], [0.2, 0.25, 0]), Line([-0.2, 0.25, 0], [0, -0.75, 0]),
                    Line([0.2, 0.25, 0], [0, -0.75, 0])).set_stroke("#B45309", 3)
    sp = Star(n=4, outer_radius=0.16, inner_radius=0.05, fill_color=WHITE, fill_opacity=1, stroke_width=0
              ).move_to([-0.35, 0.42, 0])
    return VGroup(gem, facets, sp).scale(s)


def res_icon(kind, s=1.0, stroke=None):
    return {"soil": lambda: soil_icon(s, stroke), "minerals": lambda: mineral_icon(s, stroke=stroke),
            "air": lambda: air_icon(s, stroke=stroke), "water": lambda: drop_icon(s, stroke=stroke)}[kind]()


KINDS = ("soil", "minerals", "air", "water")   # option order A–D


def icon_tiles(side=1.7, labels=True):
    """the four options as white tiles, each with its icon and a '?', none highlighted (never the answer)."""
    tiles = VGroup()
    for L, k in zip("ABCD", KINDS):
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = res_icon(k, 0.55 * side / 1.7).move_to(sq).shift(DOWN * 0.08 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.25 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def clock_ring(r=1.0, frac=0.2, color=C_BAD):
    track = Circle(radius=r, stroke_color=BLK, stroke_width=16)
    inner = Circle(radius=r, stroke_color="#1F2937", stroke_width=10)
    arc = Arc(radius=r, start_angle=PI / 2, angle=-TAU * frac, color=color, stroke_width=12)
    return VGroup(track, inner, arc)


# ---------------------------------------------------------------- variant A: which one never comes back?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የቱ ነው", 130)
        h2 = amb("የማይመለሰው?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.5)
        if head.width > 5.6:   # keep clear of the trap circle on the right
            head.scale_to_fit_width(5.6)
        head.to_edge(LEFT, buff=0.5).set_y(top - 0.5 - head.height / 2)
        sub = bold("RENEWABLE?", 60, WHITE, stroke=9).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = icon_tiles(1.75).arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        trap = Circle(radius=tiles[0].width * 0.62, color=C_BAD, stroke_width=14).move_to(tiles[0])
        q = bold("?", 150, YEL, stroke=12).move_to(tiles[0].get_center() + DOWN * 0.05)
        self.add(tiles, trap, q, head, sub, band)


# ---------------------------------------------------------------- variant B: slow or never?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("SLOW", 120, "#FDBA74", stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("NEVER?", 120, C_BAD, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.5).scale_to_fit_width(10.8).set_x(-0.4)
        row.set_y(top - 0.45 - row.height / 2)
        soil = soil_icon(1.6, stroke=6)
        r1 = clock_ring(1.55, 0.35, "#FDBA74").move_to(soil)
        g1 = VGroup(r1, soil).next_to(row, DOWN, buff=0.45).set_x(left.get_x())
        box = Circle(radius=1.45, stroke_color=BLK, stroke_width=8, fill_color="#0F172A", fill_opacity=0.9)
        r2 = clock_ring(1.55, 0.03, C_BAD).move_to(box)
        qm = bold("?", 180, YEL, stroke=12).move_to(box)
        g2 = VGroup(r2, qm).next_to(row, DOWN, buff=0.45).set_x(right.get_x())
        self.add(g1, g2, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የማይታደስ", 100)
        h2 = amb("ሀብት?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("NON-RENEWABLE", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = icon_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("የቱ ነው", 120)
        h2 = amb("የማይመለሰው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        tiles = icon_tiles(2.0).arrange_in_grid(2, 2, buff=0.3).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        trap = Circle(radius=1.3, color=C_BAD, stroke_width=12).move_to(tiles[0])
        q = bold("?", 130, YEL, stroke=12).move_to(tiles[0].get_center() + DOWN * 0.05)
        topic = bold("RENEWABLE?", 60, WHITE, stroke=8).scale_to_fit_width(5.0).next_to(tiles, DOWN, buff=0.4).set_x(-0.3)
        self.add(tiles, trap, q, head, topic, band)
