"""2017 Physics Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q2" tag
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
QNO, YEAR, TOPIC = 3, "2017", "apparent weight / buoyant force"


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


C_W, C_FB, C_RD = "#FB923C", "#38BDF8", "#FACC15"
WATER = "#2563EB"


def mini_rig(reading="?", s=1.0):
    """spring balance (display shows `reading`, never the answer) holding a stone half-way into a beaker of water,
    with a big blue up-arrow on the stone."""
    tube = RoundedRectangle(corner_radius=0.15, width=0.7, height=2.3, fill_color="#334155", fill_opacity=1,
                            stroke_color=BLK, stroke_width=7)
    ring = Circle(radius=0.17, stroke_color=BLK, stroke_width=8).next_to(tube, UP, buff=0)
    rod = Line(tube.get_bottom(), tube.get_bottom() + DOWN * 0.9, stroke_color=WHITE, stroke_width=10)
    rod_o = rod.copy().set_stroke(BLK, 18)
    disp = RoundedRectangle(corner_radius=0.18, width=2.5, height=1.25, fill_color=BLK, fill_opacity=1,
                            stroke_color=C_RD, stroke_width=8).next_to(tube, LEFT, buff=0.25)
    dt = bold(f"{reading} N", 84, C_RD, stroke=0).move_to(disp)
    if dt.width > disp.width - 0.3:
        dt.scale_to_fit_width(disp.width - 0.3)
    st = Polygon(*[np.array([x * 1.6, y * 1.2, 0]) for x, y in
                   ((-0.5, -0.2), (-0.36, -0.5), (0.05, -0.5), (0.42, -0.42), (0.5, -0.05), (0.38, 0.38), (0.02, 0.5),
                    (-0.34, 0.44), (-0.5, 0.15))], fill_color="#9CA3AF", fill_opacity=1, stroke_color=BLK,
                 stroke_width=7).round_corners(0.12)
    st.next_to(rod, DOWN, buff=0)
    beaker_w, beaker_h = 3.2, 2.4
    wl = st.get_center()[1] + 0.05
    bottom = wl - 1.75
    water = Rectangle(width=beaker_w, height=wl - bottom, fill_color=WATER, fill_opacity=0.55, stroke_width=0)
    water.move_to([st.get_x(), (wl + bottom) / 2, 0])
    glass = VMobject(stroke_color=WHITE, stroke_width=10).set_points_as_corners(
        [[st.get_x() - beaker_w / 2, bottom + beaker_h, 0], [st.get_x() - beaker_w / 2, bottom, 0],
         [st.get_x() + beaker_w / 2, bottom, 0], [st.get_x() + beaker_w / 2, bottom + beaker_h, 0]])
    glass_o = glass.copy().set_stroke(BLK, 18)
    up = Arrow(st.get_center() + DOWN * 0.1, st.get_center() + UP * 1.5, buff=0, color=C_FB, stroke_width=16,
               max_tip_length_to_length_ratio=0.3).shift(RIGHT * 1.1)
    up_o = up.copy().set_stroke(BLK, 26).set_fill(BLK)
    g = VGroup(water, st, glass_o, glass, rod_o, rod, tube, ring, disp, dt, up_o, up)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: what does the scale read?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ውሃ ውስጥ", 100)
        h2 = amb("ስንት ያሳያል?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("10 N  →  ? N", 64, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = mini_rig("?").scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=1.25)
        m.align_to(UP * (top - 0.3), UP)   # bottom-right corner stays empty for the duration stamp
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: W in air vs apparent weight
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        a = bold("10 N", 150, WHITE, stroke=14)
        vs = amb("ወይስ", 80, YEL)
        b = bold("? N", 150, YEL, stroke=14)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.5).scale_to_fit_width(7.6).to_edge(LEFT, buff=0.6)
        row.set_y(top - 0.4 - row.height / 2)
        sub = amb("ውሃ ውስጥ ሲገባ", 64, WHITE).next_to(row, DOWN, buff=0.4, aligned_edge=LEFT)
        m = mini_rig("?").scale_to_fit_height(top - 0.35 + 2.85)
        m.align_to(UP * (top - 0.35), UP).set_x(3.6)
        if m.get_right()[0] > 5.4:
            m.shift(LEFT * (m.get_right()[0] - 5.4))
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
        topic = bold("APPARENT WEIGHT", 40, C_FB, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("ውሃ ውስጥ", 112)
        h2 = amb("ስንት ያሳያል?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_rig("?")
        fit_w(m, 5.8)
        if m.height > 5.0:
            m.scale_to_fit_height(5.0)
        m.next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("10 N  →  ? N", 64, WHITE, stroke=8).next_to(m, DOWN, buff=0.4).set_x(-0.3)
        self.add(m, head, topic, band)
