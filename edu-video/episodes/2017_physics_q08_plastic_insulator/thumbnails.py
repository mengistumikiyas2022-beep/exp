"""2017 Physics Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: slightly or tightly bound? — the answer is NOT shown (both words get equal weight)
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "conductors & insulators / plastic"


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


C_E, C_CU, C_PL, C_TIE = "#22D3EE", "#F59E0B", "#C084FC", "#F472B6"


def cable_end(r=2.0):
    """end-on view of a live wire: copper core with cyan electrons, lavender plastic coat with bound atoms and a '?'."""
    coat = Circle(radius=r, fill_color=C_PL, fill_opacity=1, stroke_color=BLK, stroke_width=10)
    core = Circle(radius=r * 0.55, fill_color=C_CU, fill_opacity=1, stroke_color=BLK, stroke_width=8)
    rng = np.random.default_rng(3)
    els = VGroup()
    for k in range(9):
        a, rr = rng.uniform(0, TAU), r * 0.42 * np.sqrt(rng.uniform(0.05, 1))
        els.add(Dot([rr * np.cos(a), rr * np.sin(a), 0], radius=0.11 * r / 2, color=C_E).set_stroke(BLK, 4, background=True))
    atoms = VGroup()
    for k in range(10):
        a = TAU * k / 10 + 0.3
        p = np.array([np.cos(a), np.sin(a), 0]) * r * 0.78
        at = Circle(radius=0.11 * r / 2, fill_color="#F5F3FF", fill_opacity=1, stroke_color=BLK, stroke_width=3).move_to(p)
        e = Dot(p + np.array([np.cos(a + 1.2), np.sin(a + 1.2), 0]) * 0.17 * r / 2, radius=0.06 * r / 2, color=C_E)
        atoms.add(VGroup(Line(at.get_center(), e.get_center(), stroke_color=C_TIE, stroke_width=5), at, e))
    q = bold("?", 120 * r / 2, YEL, stroke=10).move_to([r * 0.62, r * 0.62, 0])
    return VGroup(coat, core, els, atoms, q)


def bolt(s=1.0):
    return Polygon([0, 0.45, 0], [-0.22, -0.02, 0], [0.02, -0.02, 0], [-0.08, -0.45, 0], [0.24, 0.08, 0],
                   [0.0, 0.08, 0], fill_color=YEL, fill_opacity=1, stroke_color=BLK, stroke_width=6).scale(s)


def tether(tight=True, s=1.0):
    a = Circle(radius=0.42, fill_color=C_PL, fill_opacity=1, stroke_color=BLK, stroke_width=7)
    d = 0.75 if tight else 1.7
    e = Dot(RIGHT * d, radius=0.17, color=C_E).set_stroke(BLK, 5, background=True)
    t = (Line(a.get_right(), e.get_center(), stroke_color=C_TIE, stroke_width=12) if tight else
         DashedLine(a.get_right(), e.get_center(), stroke_color=C_TIE, stroke_width=9, dash_length=0.14))
    return VGroup(t, a, e).scale(s)


# ---------------------------------------------------------------- variant A: why plastic?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#3B0764", "#A855F7")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("PLASTIC", 130, WHITE)
        h2 = amb("ለምን?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        if head.width > 6.2:
            head.scale_to_fit_width(6.2).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("ELECTRONS · WIRES", 46, C_E, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = cable_end(2.0)
        m.scale_to_fit_height(top + config.frame_height / 2 - 1.5)
        m.move_to([3.6, (top - config.frame_height / 2) / 2 + 0.45, 0])
        b = bolt(1.6).next_to(m, LEFT, buff=-0.35).shift(UP * 1.2)
        self.add(m, b, head, sub, band)


# ---------------------------------------------------------------- variant B: slightly or tightly?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#F472B6")
        band = exam_band()
        top = band.get_bottom()[1]
        a = bold("SLIGHTLY", 96, WHITE)
        vs = amb("ወይስ", 70, YEL)
        b = bold("TIGHTLY?", 96, WHITE)
        col = VGroup(a, vs, b).arrange(DOWN, buff=0.22).to_edge(LEFT, buff=0.6)
        if col.width > 6.4:
            col.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.6)
        col.set_y(top - 0.35 - col.height / 2)
        t1, t2 = tether(False, 1.75), tether(True, 1.75)
        pair = VGroup(t1, t2).arrange(DOWN, buff=1.0, aligned_edge=LEFT)
        pair.move_to([3.4, (top - config.frame_height / 2) / 2 + 0.55, 0])
        q = bold("?", 150, YEL, stroke=14).next_to(pair, RIGHT, buff=0.25).shift(UP * 0.9)
        self.add(pair, q, col, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("CONDUCTOR · INSULATOR", 40, C_E, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#3B0764", "#A855F7")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        head = VGroup(bold("PLASTIC", 130, WHITE), amb("ለምን?", 120, YEL)).arrange(DOWN, buff=0.15)
        fit_w(head, 6.0)
        head.next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = cable_end(2.0)
        fit_w(m, 4.6)
        m.next_to(head, DOWN, buff=0.55).set_x(-0.3)
        b = bolt(1.4).next_to(m, LEFT, buff=-0.5).shift(UP * 1.0)
        topic = fit_w(bold("ELECTRONS · WIRES", 54, C_E, stroke=8), 6.0).next_to(m, DOWN, buff=0.45).set_x(-0.3)
        self.add(m, b, head, topic, band)
