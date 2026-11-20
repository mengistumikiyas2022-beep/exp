"""2017 Physics Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "transverse vs longitudinal waves"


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


C_TR, C_LG, C_WAVE = "#38BDF8", "#FB923C", "#4ADE80"


def mini_wave(s=1.0, lam=3.3, A=0.95, width=6.6, n=15):
    """a rope of beads carrying a wave to the right; the yellow bead has BOTH a ↕ and a ↔ arrow and a big '?'.
    (never the answer: which arrow is right is the question.)"""
    x0 = -width / 2
    f = lambda x: A * np.sin(TAU * (x - x0) / lam + 0.9)
    rope = FunctionGraph(f, x_range=[x0, -x0], color=BLK, stroke_width=18)
    rope_in = FunctionGraph(f, x_range=[x0, -x0], color="#E2E8F0", stroke_width=9)
    xs = np.linspace(x0, -x0, n)
    m = n // 2 - 2
    beads = VGroup(*[Dot([x, f(x), 0], radius=0.17, color=WHITE).set_stroke(BLK, 5, background=True)
                     for i, x in enumerate(xs) if i != m])
    bx = xs[m]
    bead = Dot([bx, f(bx), 0], radius=0.36, color=YEL).set_stroke(BLK, 6, background=True)
    c = bead.get_center()
    v = DoubleArrow(c + DOWN * 1.3, c + UP * 1.3, buff=0, color=WHITE, stroke_width=12, tip_length=0.34,
                    max_tip_length_to_length_ratio=0.3)
    h = DoubleArrow(c + LEFT * 1.3, c + RIGHT * 1.3, buff=0, color=WHITE, stroke_width=12, tip_length=0.34,
                    max_tip_length_to_length_ratio=0.3)
    outl = VGroup(v.copy().set_stroke(BLK, 22).set_fill(BLK), h.copy().set_stroke(BLK, 22).set_fill(BLK))
    q = bold("?", 130, YEL, stroke=12).move_to(c + np.array([0.8, 0.85, 0]))
    wave = Arrow(LEFT * 1.4, RIGHT * 1.4, buff=0, color=C_WAVE, stroke_width=18, max_tip_length_to_length_ratio=0.3)
    wave.move_to([1.2, A + 1.1, 0])
    wave_o = wave.copy().set_stroke(BLK, 28).set_fill(BLK)
    wl = bold("WAVE", 40, C_WAVE, stroke=6).next_to(wave, LEFT, buff=0.2)
    g = VGroup(rope, rope_in, beads, outl, v, h, bead, q, wave_o, wave, wl)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: where does the particle go?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ቅንጣቱ", 110)
        h2 = amb("ወዴት ይሄዳል?", 84, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("TRANSVERSE · LONGITUDINAL", 30, C_TR, stroke=5).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = mini_wave(1.0).scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.45)
        m.set_y((top - config.frame_height / 2) / 2 - 0.35)
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: ⊥ or ∥ ?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        perp = MathTex(r"\perp", font_size=230, color=WHITE).set_stroke(WHITE, 7)
        perp = VGroup(perp.copy().set_stroke(BLK, 26), perp)
        vs = amb("ወይስ", 80, YEL)
        par = MathTex(r"\parallel", font_size=230, color=C_LG).set_stroke(C_LG, 7)
        par = VGroup(par.copy().set_stroke(BLK, 26), par)
        q = bold("?", 200, YEL, stroke=14)
        row = VGroup(perp, vs, par, q).arrange(RIGHT, buff=0.55)
        row.scale_to_fit_height(2.3).to_edge(LEFT, buff=0.8).set_y(top - 0.4 - 1.15)
        sub = bold("WAVES", 72, WHITE, stroke=8).next_to(row, RIGHT, buff=0.6)
        m = mini_wave(1.0).scale_to_fit_width(4.9).set_x(-1.2).to_edge(DOWN, buff=0.25)   # bottom-right stays empty
        self.add(m, row, sub, band)


# ---------------------------------------------------------------- variant C: which statement is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("TRANSVERSE vs LONGITUDINAL", 34, C_TR, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self)
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ቅንጣቱ", 120)
        h2 = amb("ወዴት ይሄዳል?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_wave(1.0)
        fit_w(m, 6.0).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        topic = bold("TRANSVERSE · LONGITUDINAL", 40, C_TR, stroke=5).scale_to_fit_width(6.0).next_to(m, DOWN, buff=0.5).set_x(-0.3)
        self.add(m, head, topic, band)
