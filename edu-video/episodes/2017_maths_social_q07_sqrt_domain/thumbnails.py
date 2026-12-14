"""2017 Maths (Social) Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: f(x) = √(3 − x²) with "DOMAIN = ?", two neutral brackets [−√3, √3] / [−3, 3] on a number
    line, "√3 or 3?" and four option tiles; the answer (B: [−√3, √3]) is NOT shown or singled out
  * series identity in the same place every episode: yellow exam band on top, red "Q7" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 7, "2017", "domain of a square root"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"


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


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2s = Text(SUBJ, font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    l2t = pill(SUBJ_TAG, 20, fg=WHITE, bgc="#5B21B6", font=LAT)
    l2 = VGroup(l2s, l2t).arrange(RIGHT, buff=0.15)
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





R3 = float(np.sqrt(3))


def formula(size=110):
    return MathTex(r"f(x) = \sqrt{3 - x^2}", font_size=size, color=WHITE).set_stroke(BLK, 10, background=True)


def number_line_q(w=6.0, fs=54):
    """number line −3 … 3 with ticks −3, −√3, 0, √3, 3 and two neutral white brackets, each with a yellow '?':
    [−√3, √3] and [−3, 3]. Neither is marked."""
    u = w / 7.4
    P = lambda x, y=0.0: np.array([x * u, y, 0])  # noqa: E731
    line = Arrow(P(-3.7), P(3.7), buff=0, color=WHITE, stroke_width=7, tip_length=0.25)
    line.set_stroke(BLK, 12, background=True)
    ticks = VGroup()
    for x, t in ((-3, "-3"), (-R3, r"-\sqrt{3}"), (0, "0"), (R3, r"\sqrt{3}"), (3, "3")):
        ticks.add(Line(P(x, -0.16), P(x, 0.16), color=WHITE, stroke_width=6).set_stroke(BLK, 10, background=True))
        ticks.add(MathTex(t, font_size=fs, color=WHITE).set_stroke(BLK, 8, background=True)
                  .next_to(P(x), DOWN, buff=0.22))
    bars = VGroup()
    for k, (a, b) in enumerate(((-R3, R3), (-3, 3))):
        hy = 0.75 + 0.95 * k
        br = VGroup(Line(P(a, hy), P(b, hy)), Line(P(a, hy - 0.22), P(a, hy + 0.22)),
                    Line(P(b, hy - 0.22), P(b, hy + 0.22)))
        br.set_stroke(WHITE, 10).set_stroke(BLK, 16, background=True)
        q = bold("?", 64, YEL, stroke=10).next_to(P(b, hy), RIGHT, buff=0.15)
        bars.add(VGroup(br, q))
    return VGroup(line, ticks, bars).move_to(ORIGIN)


def parabola_q(w=4.0):
    """plain white y = 3 − x² on light axes, '?' on both x-intercepts (no colouring: the answer stays hidden)."""
    sx = w / 6.0
    P = lambda x, y: np.array([x * sx, y * sx, 0])  # noqa: E731
    axes = VGroup(Arrow(P(-3, 0), P(3, 0), buff=0, color=WHITE, stroke_width=6, tip_length=0.2),
                  Arrow(P(0, -3.2), P(0, 3.8), buff=0, color=WHITE, stroke_width=6, tip_length=0.2))
    axes.set_stroke(opacity=0.85)
    par = ParametricFunction(lambda t: P(t, 3 - t * t), t_range=[-2.45, 2.45], color=WHITE, stroke_width=10)
    par.set_stroke(BLK, 16, background=True)
    qs = VGroup(*[bold("?", 70, YEL, stroke=10).next_to(P(s * R3, 0), DOWN + RIGHT * s * 0.4, buff=0.1)
                  for s in (-1, 1)])
    dots = VGroup(*[Dot(P(s * R3, 0), radius=0.13, color=YEL).set_stroke(BLK, 4, background=True) for s in (-1, 1)])
    return VGroup(axes, par, dots, qs).move_to(ORIGIN)


# ---------------------------------------------------------------- variant A: DOMAIN = ?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0B3B3B", "#0D9488")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = VGroup(bold("DOMAIN", 120, YEL, stroke=14), bold("= ?", 120, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = formula(100)
        head = VGroup(h1, h2).arrange(RIGHT, buff=0.7)
        head.scale_to_fit_width(min(head.width, config.frame_width - 1.0))
        head.next_to(band, DOWN, buff=0.35)
        nl = number_line_q(8.6)
        nl.next_to(head, DOWN, buff=0.35).set_x(-0.9)
        if nl.get_bottom()[1] < -config.frame_height / 2 + 0.25:
            nl.scale((nl.get_top()[1] - (-config.frame_height / 2 + 0.25)) / nl.height, about_edge=UP)
        self.add(nl, head, band)


# ---------------------------------------------------------------- variant B: √3 or 3?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        a = MathTex(r"\sqrt{3}", font_size=230, color=WHITE).set_stroke(BLK, 14, background=True)
        b = MathTex("3", font_size=230, color=WHITE).set_stroke(BLK, 14, background=True)
        vs = amb("ወይስ", 90, YEL)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.5).move_to([-2.4, mid + 0.6, 0])
        sub = bold("DOMAIN?", 100, YEL, stroke=12).next_to(row, DOWN, buff=0.3)
        g = parabola_q(3.4).move_to([4.0, mid + 0.05, 0])
        if g.get_top()[1] > top - 0.15:
            g.scale_to_fit_height(top - 0.15 - (-config.frame_height / 2 + 0.25)).move_to([4.2, (top - 0.15 + (-config.frame_height / 2 + 0.25)) / 2, 0])
        self.add(g, row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam tiles)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        m = formula(64).next_to(head, DOWN, buff=0.45, aligned_edge=LEFT)
        tiles = VGroup()
        opts = (r"[\sqrt{3},\ \infty)", r"[-\sqrt{3},\ \sqrt{3}]", r"[-3,\ 3]",
                r"(-\infty, \sqrt{3}] \cup [\sqrt{3}, \infty)")
        for Lt, tx in zip("ABCD", opts):
            sq = RoundedRectangle(corner_radius=0.22, width=3.3, height=1.9, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            mm = MathTex(tx, font_size=58, color=BLK)
            if mm.width > 2.7:
                mm.scale_to_fit_width(2.7)
            t = VGroup(Text(Lt, font=LAT, font_size=50, color="#5B21B6", weight=HEAVY), mm).arrange(DOWN, buff=0.12)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top - bottom - 1.75)
        if tiles.width > 6.4:
            tiles.scale_to_fit_width(6.4)
        tiles.to_edge(RIGHT, buff=0.5)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 150, YEL, stroke=14).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, m, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0B3B3B", "#0D9488")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(bold("DOMAIN", 130, YEL, stroke=14), bold("= ?", 130, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = formula(110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.35)
        head.scale_to_fit_width(min(head.width, 6.4)).next_to(band, DOWN, buff=0.6).set_x(-0.3)
        nl = number_line_q(6.3, fs=46).next_to(head, DOWN, buff=0.8).set_x(-0.2)
        self.add(nl, head, band)
