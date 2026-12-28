"""2017 Maths (Social) Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the tempting option A (−3) is circled on the exam card, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · SOCIAL" on top, red "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "mantissa of a logarithm"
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


C_CH, C_MA = "#38BDF8", "#FB923C"


def logx(size=130, color=WHITE):
    m = MathTex(r"\log 0.00471", font_size=size, color=color).set_stroke(color, 4)
    return m.set_stroke(BLK, 14, background=True)


def exam_card(width=5.4):
    """white exam-paper snippet: options A and D as printed; the tempting A (−3) circled in red."""
    rows = VGroup()
    for L_, tex in (("A", "-3"), ("B", "3"), ("C", r"\log 4.71"), ("D", r"\log 0.471")):
        lt = Text(L_, font=LAT, font_size=40, color="#5B21B6", weight=HEAVY)
        m = MathTex(tex, font_size=54, color="#111").set_stroke("#111", 1.6)
        rows.add(VGroup(lt, m).arrange(RIGHT, buff=0.35))
    rows.arrange_in_grid(2, 2, buff=(0.9, 0.3), col_alignments="ll")
    paper = RoundedRectangle(corner_radius=0.12, width=rows.width + 0.8, height=rows.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    rows.move_to(paper)
    ring = Ellipse(width=rows[0][1].width + 0.6, height=rows[0][1].height + 0.45, color=C_BAD, stroke_width=9)
    ring.move_to(rows[0][1]).rotate(-4 * DEGREES)
    return VGroup(paper, rows, ring).scale_to_fit_width(width)


def split_q(w=4.6, h=1.0):
    a = RoundedRectangle(corner_radius=0.16, width=w / 2, height=h, fill_color="#111827", fill_opacity=0.92,
                         stroke_color=WHITE, stroke_width=7)
    b = a.copy().next_to(a, RIGHT, buff=0.15)
    qa = bold("?", 80, WHITE, stroke=10).move_to(a)
    qb = bold("?", 80, YEL, stroke=10).move_to(b)
    return VGroup(a, b, qa, qb)


# ---------------------------------------------------------------- variant A: which part is the mantissa? (A circled)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        r = logx(120).to_edge(LEFT, buff=0.55)
        r.set_y(top - 0.35 - r.height / 2)
        h = amb("ማንቲሳው", 110, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        h2 = amb("የቱ?", 110, WHITE).next_to(h, DOWN, buff=0.15, aligned_edge=LEFT)
        h = VGroup(h, h2)
        sub = bold("MANTISSA", 52, WHITE, stroke=8).next_to(h, DOWN, buff=0.3, aligned_edge=LEFT)
        card = exam_card(5.6).move_to([3.75, top - 0.5 - 1.0, 0])
        sq = split_q(4.0, 1.0).next_to(card, DOWN, buff=0.45).align_to(card, LEFT).shift(RIGHT * 0.1)
        self.add(glow(card[0], WHITE, w=24), card, sq, r, h, sub, band)


# ---------------------------------------------------------------- variant B: −3 ? log 4.71
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(tex):
            t = MathTex(tex, font_size=120, color=WHITE).set_stroke(WHITE, 5).set_stroke(BLK, 12, background=True)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.8, height=t.height + 0.6, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a, b = tile("-3"), tile(r"\log 4.71")
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.45)
        if row.width > 11.0:
            row.scale_to_fit_width(11.0)
        row.move_to([0, top - 0.35 - row.height / 2, 0])
        sub = VGroup(bold("MANTISSA", 70, YEL, stroke=10), bold("= ?", 70, WHITE, stroke=10)).arrange(RIGHT, buff=0.3)
        sub.next_to(row, DOWN, buff=0.45).align_to(row, LEFT).shift(RIGHT * 0.2)
        r = logx(110).next_to(sub, DOWN, buff=0.35).align_to(sub, LEFT)
        self.add(row, sub, r, band)


# ---------------------------------------------------------------- variant C: mantissa? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = logx(110).to_edge(LEFT, buff=0.55)
        r.set_y(top - 0.4 - r.height / 2)
        h = amb("ማንቲሳው የቱ?", 96, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        sq = split_q(4.2, 0.95).next_to(h, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sqr = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                   fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sqr, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sqr)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        bottom = -config.frame_height / 2
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sq, r, h, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = logx(120).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        r.scale_to_fit_width(min(r.width, 6.4))
        h = amb("ማንቲሳው የቱ?", 112, YEL).next_to(r, DOWN, buff=0.3).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.6))
        card = exam_card(6.0).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        sq = split_q(4.6, 1.0).next_to(card, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("MANTISSA", 64, WHITE, stroke=8).next_to(sq, DOWN, buff=0.45).set_x(-0.3)
        self.add(card, sq, topic, r, h, band)
