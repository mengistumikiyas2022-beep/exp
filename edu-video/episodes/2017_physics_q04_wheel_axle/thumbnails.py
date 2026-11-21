"""2017 Physics Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q4" tag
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
QNO, YEAR, TOPIC = 4, "2017", "wheel and axle / efficiency"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ፊዚክስ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ፊዚክስ · PHYSICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_EFF, C_LOAD, C_EF = "#38BDF8", "#FB923C", "#FACC15"


def mini_windlass(s=1.0, load_txt="60 N"):
    """windlass end-on: big wheel (blue) + small axle (orange) on one shaft, a hand arrow '20 N' on the rim and a
    bucket on a rope with its load label. Never shows the answer."""
    R, r = 1.6, 0.34
    o = ORIGIN
    rim_o = Circle(radius=R, stroke_color=BLK, stroke_width=22).move_to(o)
    rim = Circle(radius=R, stroke_color=C_EFF, stroke_width=12).move_to(o)
    spokes = VGroup(*[Line(o, o + R * np.array([np.cos(a), np.sin(a), 0]), stroke_color=C_EFF, stroke_width=6)
                      for a in np.arange(0, TAU, PI / 3) + 0.3])
    axle = Circle(radius=r, fill_color="#3B2412", fill_opacity=1, stroke_color=C_LOAD, stroke_width=10).move_to(o)
    post = Polygon(o + LEFT * 0.12, o + RIGHT * 0.12, o + RIGHT * 1.0 + DOWN * 2.3, o + RIGHT * 0.7 + DOWN * 2.3,
                   fill_color="#7C5A3A", fill_opacity=1, stroke_color=BLK, stroke_width=5)
    ground = Line(LEFT * 2.6 + DOWN * 2.3, RIGHT * 2.2 + DOWN * 2.3, stroke_color=BLK, stroke_width=10)
    xr = -r
    rope = Line(o + RIGHT * xr, o + RIGHT * xr + DOWN * 2.85, stroke_color="#F5E6C4", stroke_width=7)
    bk = Polygon([xr - 0.4, -2.85, 0], [xr + 0.4, -2.85, 0], [xr + 0.32, -3.55, 0], [xr - 0.32, -3.55, 0],
                 fill_color="#9A6B3F", fill_opacity=1, stroke_color=BLK, stroke_width=7)
    well = VGroup(*[Rectangle(width=0.2, height=1.5, fill_color="#64748B", fill_opacity=1, stroke_color=BLK,
                              stroke_width=4).move_to([xr + sx * 0.62, -3.05, 0]) for sx in (-1, 1)])
    kp = o + R * RIGHT
    fist = RoundedRectangle(corner_radius=0.1, width=0.45, height=0.4, fill_color="#C68642", fill_opacity=1,
                            stroke_color=BLK, stroke_width=6).move_to(kp)
    ea = Arrow(kp + RIGHT * 0.5, kp + RIGHT * 0.5 + DOWN * 1.5, buff=0, color=C_EFF, stroke_width=16,
               max_tip_length_to_length_ratio=0.3)
    ea_o = ea.copy().set_stroke(BLK, 26).set_fill(BLK)
    et = bold("20 N", 54, C_EFF, stroke=8).next_to(ea, RIGHT, buff=0.1)
    lt = bold(load_txt, 54, C_LOAD, stroke=8).next_to(bk, RIGHT, buff=0.95)
    g = VGroup(post, ground, well, rope, rim_o, rim, spokes, axle, bk, fist, ea_o, ea, et, lt)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: how efficient?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ብቃቱ", 120)
        h2 = amb("ስንት % ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("20 N  →  60 N", 64, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        if head.width > 6.2:
            head.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.55)
        m = mini_windlass().scale_to_fit_height(top - (-config.frame_height / 2) - 1.0)
        m.align_to(UP * (top - 0.25), UP)
        m.shift(RIGHT * (max(head.get_right()[0], sub.get_right()[0]) + 0.4 - m.get_left()[0]))
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: the trap, kg or N?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        a = bold("6 kg", 150, WHITE, stroke=14)
        vs = amb("ወይስ", 80, YEL)
        b = bold("60 N", 150, YEL, stroke=14)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.45).scale_to_fit_width(7.6).to_edge(LEFT, buff=0.6)
        row.set_y(top - 0.4 - row.height / 2)
        sub = amb("efficiency ስንት ነው?", 60, WHITE).next_to(row, DOWN, buff=0.4, aligned_edge=LEFT)
        m = mini_windlass(load_txt="?").scale_to_fit_height(top - 0.35 + 2.85)
        m.align_to(UP * (top - 0.35), UP).set_x(4.1)
        if m.get_right()[0] > 6.6:
            m.shift(LEFT * (m.get_right()[0] - 6.6))
        self.add(m, row, sub, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("WHEEL & AXLE · EFFICIENCY", 40, C_EFF, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ብቃቱ", 120)
        h2 = amb("ስንት % ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_windlass()
        fit_w(m, 5.8)
        if m.height > 5.2:
            m.scale_to_fit_height(5.2)
        m.next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("20 N  →  60 N", 64, WHITE, stroke=8).next_to(m, DOWN, buff=0.4).set_x(-0.3)
        self.add(m, head, topic, band)
