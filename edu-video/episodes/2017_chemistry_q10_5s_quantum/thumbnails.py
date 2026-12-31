"""2017 Chemistry Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: which four numbers belong to the 5s orbital? — the answer is NOT shown (l and m_l stay "?",
    or two options sit side by side, neither marked)
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q10" tag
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
QNO, YEAR, TOPIC = 10, "2017", "quantum numbers of a 5s orbital"
C_N, C_L, C_ML, C_MS = "#93C5FD", "#FDBA74", "#5EEAD4", "#F9A8D4"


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
    l2 = Text("ኬሚስትሪ · CHEMISTRY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def ftex(s, size, color=WHITE, stroke=8):
    t = MathTex(s, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True)


def cloud(r=1.6, color="#FDBA74"):
    """a glowing s-orbital sphere with '5s' on it."""
    g = VGroup(*[Circle(radius=r * k / 7, stroke_width=0, fill_color=color, fill_opacity=0.16) for k in range(7, 0, -1)])
    g.add(Circle(radius=r, stroke_color=BLK, stroke_width=8, stroke_opacity=0.9),
          Circle(radius=r, stroke_color=color, stroke_width=5))
    lab = VGroup(bold("5", 150, C_N, stroke=14), bold("s", 150, C_L, stroke=14)).arrange(RIGHT, buff=0.04,
                                                                                         aligned_edge=DOWN)
    return VGroup(g, lab.move_to(g))


def slots(vals, w=1.45, h=1.15, size=78):
    """four quantum-number slots: vals = (n, l, m_l, m_s) as TeX strings ('?' allowed)."""
    out = VGroup()
    for tex, v, col in zip(("n", "l", "m_l", "m_s"), vals, (C_N, C_L, C_ML, C_MS)):
        box = RoundedRectangle(corner_radius=0.16, width=w, height=h, fill_color="#111827", fill_opacity=0.92,
                               stroke_color=col, stroke_width=7)
        val = ftex(v, size, YEL if v == "?" else col, 8).move_to(box)
        if val.width > w - 0.15:
            val.scale_to_fit_width(w - 0.15)
        lab = ftex(tex, size * 0.7, col, 7).next_to(box, UP, buff=0.1)
        out.add(VGroup(box, val, lab))
    out.arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    return out


# ---------------------------------------------------------------- variant A: which four numbers?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ቁጥሮቹ", 116, WHITE, 12)
        h2 = amb("የትኞቹ ናቸው?", 92, YEL, 12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.6)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.6)
        head.set_y(top - 0.4 - head.height / 2)
        sl = slots(("5", "?", "?", r"\pm\tfrac12"), w=1.5, h=1.2, size=84)
        sl.next_to(head, DOWN, buff=0.55, aligned_edge=LEFT)
        cl = cloud(1.75).move_to([4.25, (top + bot) / 2 + 0.55, 0])
        self.add(glow(cl[0][-1], "#FDBA74", w=34), cl, head, sl, band)


# ---------------------------------------------------------------- variant B: A vs D (same l, different m_l)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#134E4A", "#14B8A6")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2

        def side(letter, ml):
            g = VGroup(ftex(r"l=0", 96, C_L, 10), ftex(r"m_l=" + ml, 96, C_ML, 10)).arrange(DOWN, buff=0.3)
            lt = bold(letter, 120, WHITE, stroke=12).next_to(g, UP, buff=0.25)
            return VGroup(lt, g)
        a, d = side("A", "0"), side("D", "-1")
        vs = bold("VS", 120, YEL, stroke=14)
        row = VGroup(a, vs, d).arrange(RIGHT, buff=0.7)
        row.scale_to_fit_height(min(row.height, top - bot - 1.0)).move_to([-1.7, (top + bot) / 2 - 0.1, 0])
        q = bold("?", 230, YEL, stroke=18).move_to([5.0, (top + bot) / 2 + 0.6, 0])
        self.add(row, glow(q, YEL, w=30), q, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("5s · QUANTUM NUMBERS", 44, C_ML, stroke=6)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        head = VGroup(amb("ቁጥሮቹ", 116, WHITE, 12), amb("የትኞቹ ናቸው?", 92, YEL, 12)).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        cl = cloud(1.5)
        cl.next_to(head, DOWN, buff=0.5).set_x(-0.3)
        sl = slots(("5", "?", "?", r"\pm\tfrac12"), w=1.25, h=1.0, size=66)
        sl.next_to(cl, DOWN, buff=0.55).set_x(-0.3)
        self.add(glow(cl[0][-1], "#FDBA74", w=34), cl, head, sl, band)
