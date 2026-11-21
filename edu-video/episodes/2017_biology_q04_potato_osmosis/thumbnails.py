"""2017 Biology Q4 (potato slice in hypertonic / hypotonic solution) YouTube thumbnails (3 variants for Studio
"Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a potato slice above a beaker of salty water, and two possible endings — a firm strip and a
    limp strip, each with a "?" — the answer (which ending belongs to which solution) is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q4"
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
sys.path.insert(0, str(HERE))
from voicesync import AM_FONT, C_BAD  # noqa: E402
from osmo import C_HPO, C_HYP, C_SOL, TINT_HYP, TINT_HPO, beaker, clamp, scatter, slice_side, strip  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 4, "2017", "osmosis"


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
    l2 = Text("ባዮሎጂ · BIOLOGY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def salty_beaker(h=3.0, tint=TINT_HYP, n=26, seed=5):
    """a beaker of liquid with solute grains and a potato slice falling into it."""
    b = beaker(h * 1.1, h, tint)
    rim = b[-1].copy().set_stroke(BLK, 16)
    liq = b.liq
    salt = scatter(liq.get_center(), liq.width, liq.height, n, C_SOL, 0.07 * h / 3, seed)
    sl = slice_side(1.6 * h / 3, 0.36 * h / 3).rotate(-0.25).move_to(b.get_top() + UP * 0.5 * h / 3 + RIGHT * 0.15)
    sl[0].set_stroke(BLK, 5)
    return VGroup(rim, b, salt, sl)


def ending(beta, col, h=1.5):
    """a clamped potato strip (firm or limp) with a big '?' — one possible ending."""
    s = VGroup(clamp(0, 0, 1.0), strip(0, 0, 2.2, beta, 1.3))
    q = bold("?", 120, col, stroke=12).next_to(s, RIGHT, buff=0.15)
    g = VGroup(s, q)
    return g.scale_to_fit_height(h)


# ---------------------------------------------------------------- variant A: firm or limp?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ይጠነክራል", 96, YEL)
        h2 = amb("ወይስ ይልፈሰፈሳል?", 70)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(LEFT, buff=0.5)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.5)
        head.set_y((top - config.frame_height / 2) / 2 + 1.05)
        head.align_to(UP * (top - 0.35), UP)
        bk = salty_beaker(2.2).to_edge(DOWN, buff=0.3).to_edge(LEFT, buff=1.4)
        e1 = ending(0.0, YEL, 1.7)
        e2 = ending(1.15, "#FB923C", 2.3)
        ends = VGroup(e1, e2).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        ends.scale_to_fit_height(min(ends.height, top + config.frame_height / 2 - 1.3))
        ends.move_to([3.0, (top - config.frame_height / 2) / 2 + 0.3, 0])
        self.add(bk, ends, head, band)


# ---------------------------------------------------------------- variant B: HYPER vs HYPO
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("HYPER", 104, "#FED7AA", stroke=14)
        vs = bold("vs", 64, WHITE, stroke=10)
        w2 = bold("HYPO", 104, "#99F6E4", stroke=14)
        words = VGroup(w1, vs, w2).arrange(DOWN, buff=0.1)
        words.scale_to_fit_height(top + config.frame_height / 2 - 1.2)
        if words.width > 5.2:
            words.scale_to_fit_width(5.2)
        words.to_edge(LEFT, buff=0.6).set_y((top - config.frame_height / 2) / 2)
        b1 = salty_beaker(2.4, TINT_HYP, 30, 6)
        b2 = salty_beaker(2.4, TINT_HPO, 3, 7)
        pair = VGroup(b1, b2).arrange(RIGHT, buff=0.5).next_to(words, RIGHT, buff=0.6).set_y(words.get_y() + 0.35)
        q = bold("?", 150, YEL, stroke=14).move_to(pair).shift(UP * 1.2)
        self.add(pair, glow(q, YEL, w=30), q, words, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ድንቹ", 110)
        h2 = amb("ምን ይሆናል?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        bk = salty_beaker(1.8).to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=1.2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, bk, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ይጠነክራል", 110, YEL)
        h2 = amb("ወይስ ይልፈሰፈሳል?", 80)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.12)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        bk = salty_beaker(2.6).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        ends = VGroup(ending(0.0, YEL, 1.2), ending(1.15, "#FB923C", 1.5)).arrange(RIGHT, buff=0.5)
        ends.scale_to_fit_width(min(ends.width, 6.0)).next_to(bk, DOWN, buff=0.5).set_x(-0.3)
        self.add(bk, ends, head, band)
