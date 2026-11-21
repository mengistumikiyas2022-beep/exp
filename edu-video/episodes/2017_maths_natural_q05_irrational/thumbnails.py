"""2017 Maths (Natural) Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q5" tag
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
QNO, YEAR, TOPIC = 5, "2017", "irrational number"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "NATURAL"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ሒሳብ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def arrow_to(start, end, color=C_BAD):
    a = CurvedArrow(start, end, angle=-0.6, color=color, stroke_width=14, tip_length=0.42)
    return VGroup(a.copy().set_stroke(BLK, 24), a)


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


C_RAT, C_IRR = "#38BDF8", "#F472B6"


def root_card(tex, size=150, fg=WHITE):
    """a big √ expression on a white-edged dark tile (MathTex with a thick black outline)."""
    m = MathTex(tex, font_size=size, color=fg)
    m.set_stroke(BLK, 12, background=True)
    box = RoundedRectangle(corner_radius=0.3, width=m.width + 0.7, height=m.height + 0.6, fill_color="#111827",
                           fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
    return VGroup(box, m.move_to(box))


def ring(m, color=C_BAD):
    e = Ellipse(width=m.width + 0.6, height=m.height + 0.5, color=color, stroke_width=14).move_to(m)
    return VGroup(e.copy().set_stroke(BLK, 24), e)


# ---------------------------------------------------------------- variant A: is every root irrational?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ሁሉም √", 120, WHITE)
        h2 = amb("ኢራሽናል ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("IRRATIONAL?", 50, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        card = root_card(r"\sqrt{0.04}", 112).move_to([4.45, (top - 3.6) / 2 - 0.5, 0])
        q = bold("?", 150, YEL, stroke=16).next_to(card, UP, buff=0.25)
        self.add(glow(card[0], WHITE, w=24), card, ring(card), q, head, sub, band)


# ---------------------------------------------------------------- variant B: √0.04 ? √29
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        a = root_card(r"\sqrt{0.04}", 160)
        b = root_card(r"\sqrt{29}", 160)
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.5)
        if row.width > 12.4:
            row.scale_to_fit_width(12.4)
        row.move_to([0, (top - 3.6) / 2 + 0.35, 0])
        sub = bold("RATIONAL  OR  IRRATIONAL?", 54, WHITE, stroke=8).next_to(row, DOWN, buff=0.5).set_x(0)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which one? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ኢራሽናል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("IRRATIONAL NUMBER", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ሁሉም √", 124, WHITE)
        h2 = amb("ኢራሽናል ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        a = root_card(r"\sqrt{0.04}", 100)
        b = root_card(r"\sqrt{29}", 100)
        pair = VGroup(a, b).arrange(DOWN, buff=0.4).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        if pair.height > 4.2:
            pair.scale_to_fit_height(4.2).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("IRRATIONAL?", 64, WHITE, stroke=8)
        topic.scale_to_fit_width(min(topic.width, 6.0)).next_to(pair, DOWN, buff=0.45).set_x(-0.3)
        self.add(pair, topic, head, band)
