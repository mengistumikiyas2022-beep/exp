"""2017 Maths (Natural) Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "favorable outcomes"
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



C_FAV, C_EQ = "#FB923C", "#F472B6"
_PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
         5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1)]}


def die(n, s=1.0, tilt=0.0):
    box = RoundedRectangle(corner_radius=0.17 * s, width=s, height=s, fill_color=WHITE, fill_opacity=1,
                           stroke_color=BLK, stroke_width=8)
    pips = VGroup(*[Dot([0.27 * s * x, 0.27 * s * y, 0], radius=0.09 * s, color=BLK) for x, y in _PIPS[n]])
    return VGroup(box, pips).rotate(tilt)


def dice_pair(s=1.6):
    a = die(4, s, 0.25)
    b = die(3, s, -0.3).next_to(a, RIGHT, buff=0.35).shift(UP * 0.35)
    return VGroup(a, b)


def exam_card(width=6.2):
    """white exam-paper snippet with the exact option D text; 'equal chance' (the trap) circled in red."""
    head = Text("D", font=LAT, font_size=44, color="#5B21B6", weight=HEAVY)
    l1 = Text("The outcomes that have", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2a = Text("equal chance", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2b = Text("of being chosen.", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2 = VGroup(l2a, l2b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
    body = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
    row = VGroup(head, body).arrange(RIGHT, buff=0.35)
    paper = RoundedRectangle(corner_radius=0.12, width=row.width + 0.7, height=row.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    row.move_to(paper)
    ring = Ellipse(width=l2a.width + 0.45, height=l2a.height + 0.32, color=C_BAD, stroke_width=9).move_to(l2a)
    ring.rotate(-3 * DEGREES)
    card = VGroup(paper, row, ring)
    return card.scale_to_fit_width(width)


# ---------------------------------------------------------------- variant A: what does favorable mean? (trap circled)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ተስማሚ ውጤት", 104, WHITE)
        h2 = amb("ማለት ምን?", 112, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("FAVORABLE OUTCOMES", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        card = exam_card(5.6).move_to([3.55, (top - 3.6) / 2 + 0.55, 0])
        dp = dice_pair(1.15).next_to(card, DOWN, buff=0.35).align_to(card, LEFT).shift(RIGHT * 0.3)
        q = bold("?", 150, YEL, stroke=16).next_to(dp, RIGHT, buff=0.35)
        self.add(glow(card[0], WHITE, w=24), card, dp, q, head, sub, band)


# ---------------------------------------------------------------- variant B: equal chance ? ensure
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(txt, color):
            t = bold(txt, 84, color, stroke=12)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.7, height=t.height + 0.6, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a = tile("EQUAL CHANCE", WHITE)
        b = tile("ENSURE", WHITE)
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.4)
        if row.width > 12.4:
            row.scale_to_fit_width(12.4)
        row.move_to([0, (top - 3.6) / 2 + 0.55, 0])
        sub = VGroup(bold("FAVORABLE", 60, YEL, stroke=8), bold("= ?", 60, WHITE, stroke=8)).arrange(RIGHT, buff=0.3)
        sub.next_to(row, DOWN, buff=0.5).align_to(row, LEFT).shift(RIGHT * 0.3)
        dp = dice_pair(1.0).next_to(sub, RIGHT, buff=0.6)
        self.add(row, sub, dp, band)


# ---------------------------------------------------------------- variant C: which definition? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትርጉም ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("FAVORABLE OUTCOMES", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        bottom = -config.frame_height / 2
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ተስማሚ ውጤት", 116, WHITE)
        h2 = amb("ማለት ምን?", 124, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        card = exam_card(6.4).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        dp = dice_pair(1.3).next_to(card, DOWN, buff=0.5).set_x(-0.9)
        q = bold("?", 160, YEL, stroke=16).next_to(dp, RIGHT, buff=0.4)
        topic = bold("FAVORABLE OUTCOMES", 60, WHITE, stroke=8)
        topic.scale_to_fit_width(min(topic.width, 6.2)).next_to(dp, DOWN, buff=0.5).set_x(-0.3)
        self.add(card, dp, q, topic, head, band)
