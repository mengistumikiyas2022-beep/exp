"""2017 Maths (Social) Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "x ≠ ?" next to the matrix (both x entries yellow) — no value is singled out, so the answer is
    not shown; variant B puts the trap and another option side by side in identical tiles
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · SOCIAL" on top, red "Q10" tag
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
QNO, YEAR, TOPIC = 10, "2017", "when is a 3×3 matrix invertible (det ≠ 0)"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"
X_INK = "#CA8A04"   # x on the white card (yellow that reads on paper)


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


def x_neq_q(size=150):
    """'x ≠ ?' with x yellow and a white question mark."""
    m = MathTex("x", r"\neq", r"\,?", font_size=size)
    for i, col in ((0, YEL), (1, WHITE), (2, WHITE)):
        m[i].set_color(col).set_stroke(col, 5)
    return m.set_stroke(BLK, 14, background=True)


def inv_q(size=130):
    """'A⁻¹ = ?'"""
    m = MathTex("A^{-1}", r"=", r"\,?", font_size=size)
    for i, col in ((0, WHITE), (1, WHITE), (2, YEL)):
        m[i].set_color(col).set_stroke(col, 4)
    return m.set_stroke(BLK, 14, background=True)


def matrix_card(width=5.6):
    """white exam-paper snippet: the 3×3 matrix, both x entries in yellow (no value of x is shown)."""
    ink = "#111"
    m = MathTex(r"\begin{pmatrix} 1 & 0 & 1 \\ 2", "x", r"+1 & 3 & 0 \\ 1 & -1 &", "x", r"\end{pmatrix}",
                font_size=78, color=ink)
    m.set_stroke(ink, 1.6)
    for i in (1, 3):
        m[i].set_color(X_INK).set_stroke(X_INK, 2.2)
    paper = RoundedRectangle(corner_radius=0.14, width=m.width + 0.9, height=m.height + 0.7,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    m.move_to(paper)
    return VGroup(paper, m).scale_to_fit_width(width)


# ---------------------------------------------------------------- variant A: x ≠ ?  (next to the matrix)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        r = x_neq_q(170).to_edge(LEFT, buff=0.8)
        r.set_y(top - 0.45 - r.height / 2)
        h = amb("inverse መቼ?", 78, YEL).next_to(r, DOWN, buff=0.4, aligned_edge=LEFT)
        card = matrix_card(5.2).move_to([3.75, top - 0.45 - 1.5, 0])
        self.add(glow(card[0], WHITE, w=24), card, r, h, band)


# ---------------------------------------------------------------- variant B: x ≠ 0 ? x ≠ 4
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(tex):
            t = MathTex(tex, font_size=130, color=WHITE).set_stroke(WHITE, 5).set_stroke(BLK, 14, background=True)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.9, height=t.height + 0.7, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a, b = tile(r"x\neq 0"), tile(r"x\neq 4")
        q = bold("?", 190, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.45)
        if row.width > 10.4:
            row.scale_to_fit_width(10.4)
        row.move_to([-0.9, top - 0.45 - row.height / 2, 0])
        sub = amb("det = 0 መቼ?", 84, WHITE).next_to(row, DOWN, buff=0.45).align_to(row, LEFT)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = inv_q(140)
        r.to_edge(LEFT, buff=0.6).set_y(top - 0.4 - r.height / 2)
        h = amb("የትኛው ትክክል?", 84, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        sub = bold("MATRIX", 60, WHITE, stroke=8).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = x_neq_q(170).next_to(band, DOWN, buff=0.55).set_x(-0.3)
        h = amb("inverse መቼ?", 110, YEL).next_to(r, DOWN, buff=0.35).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.4))
        card = matrix_card(5.6).next_to(h, DOWN, buff=0.55).set_x(-0.3)
        self.add(card, r, h, band)
