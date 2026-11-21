"""2017 Maths (Natural) Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q4" tag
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
QNO, YEAR, TOPIC = 4, "2017", "coefficient of mean deviation about the median"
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


C_MD, C_MED = "#4ADE80", "#FACC15"
DATA = [1, 3, 7, 9, 11, 13, 18, 28]
PAL = ["#38BDF8", "#60A5FA", "#818CF8", "#C084FC", "#F472B6", "#FB7185", "#FB923C", "#F97316"]


def bigfrac(num, den, cn=WHITE, cd=WHITE, size=150):
    n = bold(num, size, cn, stroke=14)
    d = bold(den, size, cd, stroke=14)
    w = max(n.width, d.width) + 0.4
    bar = VGroup(Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=34, color=BLK),
                 Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=18, color=WHITE))
    n.next_to(bar, UP, buff=0.18)
    d.next_to(bar, DOWN, buff=0.18)
    return VGroup(n, bar, d)


def swap_arrows(f, color=C_BAD):
    """two curved arrows on the right of a fraction: numerator <-> denominator."""
    r = f.get_right()[0] + 0.25
    a = CurvedArrow([r, f[0].get_y(), 0], [r, f[2].get_y(), 0], angle=-PI * 0.75, color=color, stroke_width=14, tip_length=0.4)
    b = CurvedArrow([r - 2 * f.width - 0.5, f[2].get_y(), 0], [r - 2 * f.width - 0.5, f[0].get_y(), 0], angle=-PI * 0.75,
                    color=color, stroke_width=14, tip_length=0.4)
    b.move_to([f.get_left()[0] - 0.25 - b.width / 2, f.get_y(), 0])
    return VGroup(a.copy().set_stroke(BLK, 24), a, b.copy().set_stroke(BLK, 24), b)


def dots_line(width=6.0):
    u = width / 30
    ln = Line(LEFT * (width / 2 + 0.2), RIGHT * (width / 2 + 0.2), stroke_width=10, color=WHITE)
    ln = VGroup(ln.copy().set_stroke(BLK, 18), ln)
    dots = VGroup(*[Dot([-width / 2 + u * v, 0, 0], radius=0.17, color=PAL[i]).set_stroke(BLK, 5) for i, v in enumerate(DATA)])
    return VGroup(ln, dots)


# ---------------------------------------------------------------- variant A: which way up?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወደ ላይ", 118, WHITE)
        h2 = amb("ወይስ ታች?", 118, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("MEAN DEVIATION", 46, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        f = bigfrac("?", "?", C_MD, YEL, 150).move_to([3.7, (top - 3.6) / 2 - 0.1, 0])
        arr = swap_arrows(f)
        self.add(glow(f[1][1], WHITE, w=24), arr, f, head, sub, band)


# ---------------------------------------------------------------- variant B: 5/8 ? 8/5
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        a = bigfrac("5", "8", WHITE, WHITE, 150)
        b = bigfrac("8", "5", WHITE, WHITE, 150)
        q = bold("?", 170, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.9).move_to([-1.2, (top - 2.5) / 2 + 0.1, 0])
        dl = dots_line(9.0).move_to([-1.2, -2.85, 0])
        self.add(dl, row, band)


# ---------------------------------------------------------------- variant C: which one? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 100, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("MEAN DEVIATION", 46, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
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
        background(self, "#064E3B", "#10B981")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ወደ ላይ", 124, WHITE)
        h2 = amb("ወይስ ታች?", 124, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        f = bigfrac("?", "?", C_MD, YEL, 150).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        arr = swap_arrows(f)
        topic = bold("MEAN DEVIATION", 56, WHITE, stroke=8)
        topic.scale_to_fit_width(6.2).next_to(f, DOWN, buff=0.6).set_x(-0.3)
        self.add(glow(f[1][1], WHITE, w=24), arr, f, topic, head, band)
