"""2017 Maths (Social) Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the tempting option D (324,000) is circled on the exam card, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · SOCIAL" on top, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "salary arithmetic series"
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


C_MO, C_D = "#38BDF8", "#FB923C"


def salary(size=96):
    """'30,000 / ወር  +3,000 / ዓመት' — the two numbers of the question."""
    a = MathTex(r"30{,}000", font_size=size, color=WHITE).set_stroke(WHITE, 3).set_stroke(BLK, 12, background=True)
    b = amb("/ ወር", int(size * 0.62), C_MO, stroke=8)
    c = MathTex(r"+3{,}000", font_size=size, color=YEL).set_stroke(YEL, 3).set_stroke(BLK, 12, background=True)
    d = amb("/ ዓመት", int(size * 0.62), "#FDBA74", stroke=8)
    return VGroup(VGroup(a, b).arrange(RIGHT, buff=0.18), VGroup(c, d).arrange(RIGHT, buff=0.18)).arrange(
        DOWN, aligned_edge=LEFT, buff=0.15)


def exam_card(width=5.4):
    """white exam-paper snippet: the four options as printed; the tempting D (324,000) circled in red."""
    rows = VGroup()
    for L_, t in (("A", "2,964,000"), ("B", "3,888,000"), ("C", "2,976,000"), ("D", "324,000")):
        lt = Text(L_, font=LAT, font_size=40, color="#5B21B6", weight=HEAVY)
        m = Text(t, font=LAT, font_size=44, color="#111", weight=BOLD)
        rows.add(VGroup(lt, m).arrange(RIGHT, buff=0.3))
    rows.arrange_in_grid(2, 2, buff=(0.8, 0.3), col_alignments="ll")
    paper = RoundedRectangle(corner_radius=0.12, width=rows.width + 0.8, height=rows.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    rows.move_to(paper)
    ring = Ellipse(width=rows[3][1].width + 0.6, height=rows[3][1].height + 0.5, color=C_BAD, stroke_width=9)
    ring.move_to(rows[3][1]).rotate(-4 * DEGREES)
    return VGroup(paper, rows, ring).scale_to_fit_width(width)


def stairs(w=4.2, h=1.6, q=True):
    """8 rising bars (one per year) with orange raise caps and a big '?' over them."""
    n, gap = 8, 0.1
    bw = (w - gap * (n - 1)) / n
    bars = VGroup()
    for i in range(n):
        v = 30 + 3 * i
        bh = h * v / 51
        cap = h * 3 / 51
        body = Rectangle(width=bw, height=bh - (cap if i else 0), fill_color=C_MO, fill_opacity=1, stroke_color=BLK,
                         stroke_width=4)
        grp = VGroup(body)
        if i:
            grp.add(Rectangle(width=bw, height=cap, fill_color=C_D, fill_opacity=1, stroke_color=BLK,
                              stroke_width=4).next_to(body, UP, buff=0))
        bars.add(grp)
    bars.arrange(RIGHT, buff=gap, aligned_edge=DOWN)
    out = VGroup(bars)
    if q:
        out.add(bold("?", 120, YEL, stroke=14).move_to(bars.get_corner(UL) + RIGHT * w * 0.28 + DOWN * h * 0.1))
    return out


# ---------------------------------------------------------------- variant A: total in 8 years? (D circled)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        r = salary(84).to_edge(LEFT, buff=0.55)
        r.set_y(top - 0.3 - r.height / 2)
        h = amb("8 ዓመት", 104, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        h2 = amb("ስንት?", 104, WHITE).next_to(h, DOWN, buff=0.1, aligned_edge=LEFT)
        card = exam_card(5.6).move_to([3.75, top - 0.5 - 1.0, 0])
        st = stairs(3.9, 1.3, q=False).next_to(card, DOWN, buff=0.4).align_to(card, LEFT).shift(RIGHT * 0.1)
        self.add(glow(card[0], WHITE, w=24), card, st, r, h, h2, band)


# ---------------------------------------------------------------- variant B: month ? year
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(word, color):
            t = amb(word, 130, color, stroke=12)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.8, height=t.height + 0.6, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a, b = tile("ወር", WHITE), tile("ዓመት", WHITE)
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.45)
        if row.width > 10.0:
            row.scale_to_fit_width(10.0)
        row.move_to([-0.6, top - 0.35 - row.height / 2, 0])
        sub = salary(70).next_to(row, DOWN, buff=0.45).align_to(row, LEFT).shift(RIGHT * 0.2)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which tile? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = salary(80).to_edge(LEFT, buff=0.55)
        r.set_y(top - 0.35 - r.height / 2)
        h = amb("8 ዓመት ስንት?", 92, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        st = stairs(3.6, 1.0, q=False).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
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
        self.add(glow(mark, YEL, w=30), tiles, mark, st, r, h, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = salary(84).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        r.scale_to_fit_width(min(r.width, 6.2))
        h = amb("8 ዓመት ስንት?", 104, YEL).next_to(r, DOWN, buff=0.35).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.6))
        card = exam_card(6.0).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        st = stairs(4.6, 1.4).next_to(card, DOWN, buff=0.5).set_x(-0.3)
        self.add(card, st, r, h, band)
