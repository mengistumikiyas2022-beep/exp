"""2017 Physics Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: cut-in or breakdown? — the answer is NOT shown (both steep parts get equal weight)
  * series identity in the same place every episode: yellow exam band on top, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "diode I-V curve / forward vs reverse bias"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ፊዚክስ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ፊዚክስ · PHYSICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


N_F = 0.22 / np.log(25)


def iv_plot(w=5.2, h=3.6, color=WHITE, sw=12, rings=True):
    """A diode I-V sketch: steep forward rise (right) and breakdown plunge (lower left), both in the SAME colour,
    each steep part circled with an equal yellow ring and '?' (no answer shown)."""
    wr, wl, hu, hd = w * 0.42, w * 0.58, h * 0.55, h * 0.45
    A = 0.04 * hu / (np.exp(0.7 / N_F) - 1)

    def pf(v):
        return np.array([v * wr, A * (np.exp(v / N_F) - 1), 0])

    def pr(v):
        y = -0.12 * (1 - np.exp(v / 3)) - (0.03 * (np.exp((-40 - v) / 0.7) - 1) if v < -40 else 0)
        return np.array([v / 50 * wl, max(y, -hd), 0])
    ax = VGroup(Arrow([-wl - 0.2, 0, 0], [wr + 0.45, 0, 0], buff=0, color=BLK, stroke_width=10, tip_length=0.3),
                Arrow([0, -hd - 0.15, 0], [0, hu + 0.4, 0], buff=0, color=BLK, stroke_width=10, tip_length=0.3))
    lv = Text("V", font=LAT, font_size=48, color=BLK, weight=HEAVY).next_to(ax[0].get_end(), DOWN, buff=0.08)
    li = Text("I", font=LAT, font_size=48, color=BLK, weight=HEAVY).next_to(ax[1].get_end(), LEFT, buff=0.12)
    v_end_f = 0.7 + N_F * np.log(hu / (0.04 * hu))
    fwd = ParametricFunction(pf, t_range=[0, v_end_f, v_end_f / 200], color=color, stroke_width=sw, use_smoothing=False)
    rev = ParametricFunction(pr, t_range=[-43.5, 0, 43.5 / 300], color=color, stroke_width=sw, use_smoothing=False)
    for cv in (fwd, rev):
        cv.set_stroke(BLK, sw + 10, background=True)
    g = VGroup(ax, lv, li, rev, fwd)
    if rings:
        for p in (pf(0.8), pr(-42.0)):
            ring = Circle(radius=0.55, stroke_color=YEL, stroke_width=12).move_to(p)
            ring.set_stroke(BLK, 20, background=True)
            q = bold("?", 70, YEL, stroke=10).next_to(ring, UR, buff=-0.15)
            g.add(ring, q)
    return g


def knee(s=1.0, color=WHITE):
    ax = VGroup(Line(LEFT * 0.2, RIGHT * 1.6, color=BLK, stroke_width=10), Line(DOWN * 0.2, UP * 1.4, color=BLK, stroke_width=10))
    cv = VMobject(stroke_color=color, stroke_width=16).set_points_smoothly(
        [ORIGIN, RIGHT * 0.8 + UP * 0.05, RIGHT * 1.05 + UP * 0.25, RIGHT * 1.2 + UP * 1.3])
    cv.set_stroke(BLK, 26, background=True)
    return VGroup(ax, cv).scale(s)


def plunge(s=1.0, color=WHITE):
    ax = VGroup(Line(LEFT * 1.6, RIGHT * 0.2, color=BLK, stroke_width=10), Line(DOWN * 1.4, UP * 0.2, color=BLK, stroke_width=10))
    cv = VMobject(stroke_color=color, stroke_width=16).set_points_smoothly(
        [ORIGIN, LEFT * 0.8 + DOWN * 0.08, LEFT * 1.05 + DOWN * 0.3, LEFT * 1.2 + DOWN * 1.3])
    cv.set_stroke(BLK, 26, background=True)
    return VGroup(ax, cv).scale(s)


# ---------------------------------------------------------------- variant A: which steep part is forward?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#22D3EE")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("DIODE", 130, WHITE)
        h2 = amb("ወጥመድ!", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        if head.width > 5.6:
            head.scale_to_fit_width(5.6).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("I-V CURVE", 54, "#FDE68A", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = iv_plot()
        m.scale_to_fit_height(top + config.frame_height / 2 - 1.6)
        m.move_to([3.2, (top - config.frame_height / 2) / 2 + 0.55, 0])
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: cut-in or breakdown?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#FB923C")
        band = exam_band()
        top = band.get_bottom()[1]
        a = bold("CUT-IN", 104, WHITE)
        vs = amb("ወይስ", 70, YEL)
        b = bold("BREAKDOWN?", 92, WHITE)
        col = VGroup(a, vs, b).arrange(DOWN, buff=0.2).to_edge(LEFT, buff=0.6)
        if col.width > 6.6:
            col.scale_to_fit_width(6.6).to_edge(LEFT, buff=0.6)
        col.set_y(top - 0.35 - col.height / 2)
        k, p = knee(1.35), plunge(1.35)
        pair = VGroup(k, p).arrange(RIGHT, buff=0.7)
        pair.move_to([3.7, (top - config.frame_height / 2) / 2 + 0.75, 0])
        q = bold("?", 150, YEL, stroke=14).next_to(pair, UP, buff=-0.2)
        self.add(pair, q, col, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("DIODE · I-V CURVE", 44, "#A5F3FC", stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#22D3EE")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        head = VGroup(bold("DIODE", 130, WHITE), amb("ወጥመድ!", 110, YEL)).arrange(DOWN, buff=0.15)
        fit_w(head, 6.0)
        head.next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = iv_plot()
        m.scale_to_fit_width(6.8)
        m.next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = fit_w(amb("CUT-IN ወይስ BREAKDOWN?", 80, "#FDE68A", stroke=10), 6.6).next_to(m, DOWN, buff=0.45).set_x(-0.3)
        self.add(m, head, topic, band)
