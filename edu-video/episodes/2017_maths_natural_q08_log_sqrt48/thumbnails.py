"""2017 Maths (Natural) Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the decoy log 6.84 is circled on the exam card, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "square root from a log table"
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


C_HALF, C_TEN, C_DEC = "#F472B6", "#38BDF8", "#F87171"


def root48(size=150, color=WHITE):
    m = MathTex(r"\sqrt{48}", r"=\,?", font_size=size)
    m[0].set_color(color).set_stroke(color, 5)
    m[1].set_color(YEL).set_stroke(YEL, 5)
    return m.set_stroke(BLK, 14, background=True)


def calc_x(s=1.0):
    body = RoundedRectangle(corner_radius=0.16, width=1.4, height=1.95, fill_color="#1F2937", fill_opacity=1,
                            stroke_color=BLK, stroke_width=8)
    scr = RoundedRectangle(corner_radius=0.05, width=1.05, height=0.4, fill_color="#A7F3D0", fill_opacity=1,
                           stroke_width=0).move_to(body.get_top() + DOWN * 0.36)
    keys = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.22, height=0.2, fill_color="#94A3B8", fill_opacity=1,
                                     stroke_width=0) for _ in range(12)]).arrange_in_grid(4, 3, buff=(0.12, 0.1))
    keys.next_to(scr, DOWN, buff=0.16)
    d = 0.85
    x = VGroup(Line(UL * d, DR * d, stroke_width=22, color=C_BAD), Line(UR * d, DL * d, stroke_width=22, color=C_BAD))
    xo = x.copy().set_stroke(BLK, 32)
    return VGroup(body, scr, keys, xo.move_to(body), x.move_to(body)).scale(s)


def exam_card(width=6.2):
    """white exam-paper snippet with the three given logs; the decoy 'log 6.84 = 0.8351' circled in red."""
    rows = [r"\log 4.8 = 0.6812", r"\log 6.93 = 0.8406", r"\log 6.84 = 0.8351"]
    lines = VGroup(*[MathTex(r, font_size=46, color="#111").set_stroke("#111", 1.6) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
    paper = RoundedRectangle(corner_radius=0.12, width=lines.width + 0.8, height=lines.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    lines.move_to(paper)
    ring = Ellipse(width=lines[2].width + 0.5, height=lines[2].height + 0.42, color=C_BAD, stroke_width=9).move_to(lines[2])
    ring.rotate(-3 * DEGREES)
    return VGroup(paper, lines, ring).scale_to_fit_width(width)


# ---------------------------------------------------------------- variant A: √48 with logs only? (decoy circled)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]
        r = root48(170).to_edge(LEFT, buff=0.6)
        r.set_y(top - 0.35 - r.height / 2)
        h = amb("በሎግ ብቻ!", 100, YEL).next_to(r, DOWN, buff=0.35, aligned_edge=LEFT)
        card = exam_card(5.3).move_to([3.7, top - 0.45 - 1.2, 0])
        calc = calc_x(0.95).next_to(card, DOWN, buff=0.4).align_to(card, LEFT).shift(RIGHT * 0.4)
        self.add(glow(card[0], WHITE, w=24), card, calc, r, h, band)


# ---------------------------------------------------------------- variant B: 6.84 ? 6.93
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(txt):
            t = bold(txt, 120, WHITE, stroke=12)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.8, height=t.height + 0.6, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a, b = tile("6.84"), tile("6.93")
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.45)
        if row.width > 11.0:
            row.scale_to_fit_width(11.0)
        row.move_to([0, top - 0.35 - row.height / 2, 0])
        sub = root48(150).next_to(row, DOWN, buff=0.45).align_to(row, LEFT).shift(RIGHT * 0.2)
        calc = calc_x(0.85).next_to(sub, RIGHT, buff=0.7)
        self.add(row, sub, calc, band)


# ---------------------------------------------------------------- variant C: √48 = ? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = root48(150).to_edge(LEFT, buff=0.6)
        r.set_y(top - 0.4 - r.height / 2)
        h = amb("ስንት ነው?", 96, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        sub = bold("LOG TABLE", 52, WHITE, stroke=8).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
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
        self.add(glow(mark, YEL, w=30), tiles, mark, sub, r, h, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = root48(160).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        h = amb("በሎግ ብቻ!", 112, YEL).next_to(r, DOWN, buff=0.25).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.4))
        card = exam_card(5.4).next_to(h, DOWN, buff=0.45).set_x(-0.3)
        calc = calc_x(0.9).next_to(card, DOWN, buff=0.4).set_x(-0.3)
        self.add(card, calc, r, h, band)
