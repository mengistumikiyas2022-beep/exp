"""2017 Chemistry Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: Kc = 0.36 and "which way?" — the answer is NOT shown (both directions get equal weight)
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "chemical equilibrium · Qc vs Kc"
VIOL, ORNG, PINK = "#C084FC", "#FB923C", "#F472B6"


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
    l2 = Text("ኬሚስትሪ · CHEMISTRY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def ftex(s, size, color=WHITE, stroke=8):
    t = MathTex(s, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True)


def kc_label(size=150, color=YEL):
    return ftex(r"\mathbf{K_c = 0.36}", size, color, 14)


def molecule(kind, k=1.0):
    if kind == "SO3":
        c, o, angs = VIOL, "#F3E8FF", (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)
    else:
        c, o, angs = ORNG, "#FFEDD5", (-PI / 2 - 0.95, -PI / 2 + 0.95)
    if kind == "O2":
        return VGroup(*[Dot(radius=0.07 * k, color=PINK, stroke_color=BLK, stroke_width=3).shift(s * 0.065 * k * RIGHT)
                        for s in (-1, 1)])
    sats = [Dot(radius=0.06 * k, color=o, stroke_color=BLK, stroke_width=3).move_to(
        0.125 * k * np.array([np.cos(a), np.sin(a), 0])) for a in angs]
    return VGroup(*sats, Dot(radius=0.09 * k, color=c, stroke_color=BLK, stroke_width=3))


def flask(seed=3, k=1.0):
    pts = [(-0.26, 1.25), (-0.26, 0.45), (-1.05, -1.05), (1.05, -1.05), (0.26, 0.45), (0.26, 1.25)]
    P = [np.array([x, y, 0]) for x, y in pts]
    body = Polygon(*P[1:5], stroke_width=0, fill_color="#0B1020", fill_opacity=0.8)
    glass = VMobject(stroke_color=WHITE, stroke_width=9).set_points_as_corners(P)
    glass.set_stroke(BLK, 17, background=True)
    rng = np.random.default_rng(seed)
    kinds = ["SO3"] * 5 + ["SO2"] * 4 + ["O2"] * 4
    rng.shuffle(kinds)
    pts_, tries = [], 0
    while len(pts_) < len(kinds) and tries < 9000:
        tries += 1
        y = rng.uniform(-0.85, 0.2)
        hw = 0.26 + (0.45 - y) / 1.5 * 0.79 - 0.2
        p = np.array([rng.uniform(-hw, hw), y, 0])
        if all(np.linalg.norm(p - q) > 0.33 for q in pts_):
            pts_.append(p)
    mols = VGroup(*[molecule(kd, 1.25).move_to(p) for kd, p in zip(kinds, pts_)])
    return VGroup(body, mols, glass).scale(k)


def big_arrow(direction, color, length=2.4, sw=26):
    a = Arrow(ORIGIN, direction * length, buff=0, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.38,
              max_stroke_width_to_length_ratio=20)
    return VGroup(a.copy().set_stroke(BLK, sw + 14).set_fill(BLK), a)


def versus(w=7.0):
    """← VS → — both directions, same size, neither chosen."""
    l = big_arrow(LEFT, VIOL)
    r = big_arrow(RIGHT, ORNG)
    vs = bold("VS", 90, YEL, stroke=12)
    g = VGroup(l, vs, r).arrange(RIGHT, buff=0.45)
    return g.scale_to_fit_width(w)


# ---------------------------------------------------------------- variant A: Kc = 0.36 … which way?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#BE185D")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = kc_label(150)
        h2 = amb("ወዴት ይሄዳል?", 96, WHITE, 14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(LEFT, buff=0.6)
        head.scale_to_fit_width(min(head.width, 6.6))
        head.set_y((top + bot) / 2 + 0.15)
        fl = flask(3).scale_to_fit_height(top - bot - 2.7)
        fl.move_to([3.2, top - 0.3 - fl.height / 2, 0])
        q = bold("?", 150, YEL, stroke=14).move_to([fl.get_x() + 1.45, fl.get_top()[1] - 0.75, 0])
        self.add(fl, glow(q, YEL, w=26), q, head, band)


# ---------------------------------------------------------------- variant B: ← VS →
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0E7490", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        q = VGroup(kc_label(120), amb("ወዴት?", 110, WHITE, 12)).arrange(RIGHT, buff=0.5)
        q.scale_to_fit_width(min(q.width, 11.5))
        q.set_y(top - 0.45 - q.height / 2).set_x(0)
        row = versus(9.0)
        row.set_y((q.get_bottom()[1] + bot) / 2 + 0.35).set_x(-1.0)
        self.add(row, q, band)


# ---------------------------------------------------------------- variant C: which prediction? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#4C1D95", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = kc_label(120)
        h2 = amb("ምን ይተነበያል?", 92, YEL, 12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.3))
        head.set_y(top - 0.6 - head.height / 2)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#BE185D")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(kc_label(150), amb("ወዴት ይሄዳል?", 96, WHITE, 14)).arrange(DOWN, buff=0.35)
        h1.scale_to_fit_width(min(h1.width, 6.0)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        fl = flask(3).scale_to_fit_height(3.1).next_to(h1, DOWN, buff=0.45).set_x(-0.3)
        row = versus(5.6).next_to(fl, DOWN, buff=0.45).set_x(-0.3)
        self.add(fl, row, h1, band)
