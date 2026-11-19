"""2017 English Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "reading: find the evidence"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · እንግሊዝኛ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("እንግሊዝኛ · ENGLISH", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_KEY, C_PAR = YEL, "#38BDF8"


def snippet(width=6.0, portrait=False):
    """exam-paper look: a line of paragraph 4 above option D; the tiny word 'Not' circled in red.
    Shows the trap (same words, one word different) but NOT which option is the answer."""
    tag = Text("Paragraph 4", font=LAT, font_size=26, color="#1D4ED8", weight=HEAVY)
    p1 = Text("Not", font=LAT, font_size=40, color="#111", weight=BOLD)
    p2 = Text("everyone who finds", font=LAT, font_size=40, color="#111", weight=BOLD)
    p3 = Text("himself out of a job \u2026", font=LAT, font_size=40, color="#111", weight=BOLD)
    l1 = VGroup(p1, p2).arrange(RIGHT, buff=0.42, aligned_edge=DOWN)
    para = VGroup(tag, l1, p3).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    paper = RoundedRectangle(corner_radius=0.12, width=para.width + 0.7, height=para.height + 0.55,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    para.move_to(paper)
    ring = Ellipse(width=p1.width + 0.36, height=p1.height + 0.34, color=C_BAD, stroke_width=10).move_to(p1).rotate(-8 * DEGREES)
    d_head = Text("D", font=LAT, font_size=40, color="#5B21B6", weight=HEAVY)
    d1 = Text("Everyone who finds", font=LAT, font_size=36, color="#111", weight=BOLD)
    d2 = Text("themselves out of a job \u2026", font=LAT, font_size=36, color="#111", weight=BOLD)
    drow = VGroup(d_head, VGroup(d1, d2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)).arrange(RIGHT, buff=0.3)
    opt = RoundedRectangle(corner_radius=0.12, width=drow.width + 0.6, height=drow.height + 0.45,
                           fill_color="#EDE9FE", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    drow.move_to(opt)
    g = VGroup(VGroup(paper, para, ring), VGroup(opt, drow)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    g[1].shift(RIGHT * 0.5)
    return g.scale_to_fit_width(width)


# ---------------------------------------------------------------- variant A: same words, true?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ቃሉ አንድ፣", 100)
        h2 = amb("ትርጉሙ?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("READING · FIND THE EVIDENCE", 30, C_PAR, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        s = snippet(5.6).to_edge(RIGHT, buff=0.5)
        s.set_y((top - config.frame_height / 2) / 2 + 0.35)
        self.add(s, head, sub, band)


# ---------------------------------------------------------------- variant B: everyone or not everyone?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("EVERYONE", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = VGroup(bold("NOT", 96, C_BAD, stroke=12), bold("EVERYONE", 96, WHITE, stroke=12)).arrange(RIGHT, buff=0.3)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        q = bold("?", 220, YEL, stroke=14)
        tag = bold("PARAGRAPH 4", 70, C_PAR, stroke=10)
        sub = amb("አንድ ቃል ይቀይረዋል", 52, YEL, stroke=8)
        txt = VGroup(tag, sub).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        grp = VGroup(q, txt).arrange(RIGHT, buff=0.7).set_x(-0.8)
        grp.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.1)
        self.add(grp, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("እውነት ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PARAGRAPH 4", 36, C_PAR, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("ቃሉ አንድ፣", 110)
        h2 = amb("ትርጉሙ?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        s = snippet(5.8).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("READING · FIND THE EVIDENCE", 44, C_PAR, stroke=8).scale_to_fit_width(6.2).next_to(s, DOWN, buff=0.4).set_x(-0.3)
        self.add(s, head, topic, band)
