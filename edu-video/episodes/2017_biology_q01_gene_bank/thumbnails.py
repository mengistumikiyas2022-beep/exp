"""2017 Biology Q1 (gene bank) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: four look-alike institutes and a locked seed vault; the answer is NOT shown
  * series identity in the same place every episode: yellow "2018 ማትሪክ · ፊዚክስ" pill top-left, "Q1" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 1, "2017", "gene bank"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ባዮሎጂ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ባዮሎጂ · BIOLOGY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_COLD = "#7DD3FC"
CROPS = [("ጤፍ", "#F5E6C4", 0.05), ("ገብስ", "#E9C46A", 0.09), ("ማሽላ", "#E76F51", 0.085)]


def tjar(name, col, r, s=1.0):
    glass = RoundedRectangle(corner_radius=0.16, width=1.15, height=1.35, fill_color="#0B3A5C", fill_opacity=1,
                             stroke_color=BLK, stroke_width=6)
    lid = RoundedRectangle(corner_radius=0.06, width=1.25, height=0.22, fill_color="#CBD5E1", fill_opacity=1,
                           stroke_color=BLK, stroke_width=5).next_to(glass, UP, buff=-0.02)
    rng = np.random.default_rng(int(r * 1000))
    seeds = VGroup(*[Ellipse(width=2 * r, height=2.6 * r, fill_color=col, fill_opacity=1, stroke_width=0)
                     .move_to(glass.get_center() + RIGHT * rng.uniform(-0.42 + r, 0.42 - r) + UP * rng.uniform(-0.5 + r, 0.25))
                     for _ in range(int(0.5 / r ** 1.2))])
    tag = amb(name, 34, stroke=7).next_to(glass, DOWN, buff=0.1)
    return VGroup(glass, lid, seeds, tag).scale(s)


def flake(r=0.5, color=C_COLD, w=8):
    g = VGroup()
    for k in range(6):
        d = rotate_vector(UP, k * PI / 3)
        b = d * r * 0.6
        g.add(Line(ORIGIN, d * r, color=color, stroke_width=w),
              Line(b, b + rotate_vector(d, PI / 4) * r * 0.32, color=color, stroke_width=w),
              Line(b, b + rotate_vector(d, -PI / 4) * r * 0.32, color=color, stroke_width=w))
    return g


def mini_vault(s=1.0):
    box = RoundedRectangle(corner_radius=0.3, width=5.0, height=3.4, fill_color="#082F49", fill_opacity=1,
                           stroke_color=BLK, stroke_width=10)
    rim = box.copy().set_fill(opacity=0).set_stroke(C_COLD, 5).scale(0.96)
    jars = VGroup(*[tjar(n, c, r) for n, c, r in CROPS]).arrange(RIGHT, buff=0.3).move_to(box).shift(DOWN * 0.25)
    shelf = Line(box.get_left() + RIGHT * 0.3, box.get_right() + LEFT * 0.3, color=C_COLD, stroke_width=6).next_to(jars[0][0], DOWN, buff=0.02).set_x(box.get_x())
    f = flake(0.42).move_to(box.get_corner(UL) + RIGHT * 0.6 + DOWN * 0.55)
    f2 = flake(0.42).move_to(box.get_corner(UR) + LEFT * 0.6 + DOWN * 0.55)
    return VGroup(box, rim, shelf, jars, f, f2).scale(s)


def inst(letter, s=1.0):
    base = Rectangle(width=1.5, height=0.2, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    cols = VGroup(*[Rectangle(width=0.18, height=0.75, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=4)
                    for _ in range(4)]).arrange(RIGHT, buff=0.18).next_to(base, UP, buff=0)
    roof = Triangle(fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=5).stretch_to_fit_width(1.7).stretch_to_fit_height(0.5).next_to(cols, UP, buff=0)
    t = bold(letter, 60, YEL, stroke=9).next_to(base, DOWN, buff=0.15)
    return VGroup(base, cols, roof, t).scale(s)


# ---------------------------------------------------------------- variant A: where are the seeds kept?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ዘሮቹ", 112)
        h2 = amb("የት ናቸው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.02).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("GENE BANK", 46, C_COLD, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        v = mini_vault(1.3).to_edge(RIGHT, buff=0.45)
        v.set_y((top - config.frame_height / 2) / 2 - 0.05)
        q = bold("?", 150, YEL, stroke=14).move_to(v.get_top() + DOWN * 0.1 + LEFT * 0.2)
        self.add(v, q, head, sub, band)


# ---------------------------------------------------------------- variant B: whose gene bank?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band()
        top = band.get_bottom()[1]
        row = VGroup(bold("GENE BANK", 100, C_COLD, stroke=12), amb("የማን ነው?", 84, YEL)).arrange(RIGHT, buff=0.45)
        row.scale_to_fit_width(12.4).set_x(0).set_y(top - 0.4 - row.height / 2)
        insts = VGroup(*[inst(k) for k in "ABCD"]).arrange(RIGHT, buff=0.6).scale(1.35)
        insts.next_to(row, DOWN, buff=0.55).to_edge(LEFT, buff=0.7)
        q = bold("?", 190, YEL, stroke=14).next_to(insts, RIGHT, buff=0.6).shift(UP * 0.2)
        self.add(insts, q, row, band)


# ---------------------------------------------------------------- variant C: which institute? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ተቋም?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("GENE BANK", 46, C_COLD, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("GENE BANK", 110, C_COLD, stroke=12)
        h2 = amb("የማን ነው?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.1).scale_to_fit_width(6.2).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        v = mini_vault(1.2).next_to(head, DOWN, buff=1.0).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).move_to(v.get_top() + DOWN * 0.05)
        insts = VGroup(*[inst(k, 0.8) for k in "ABCD"]).arrange(RIGHT, buff=0.3).scale_to_fit_width(5.6).next_to(v, DOWN, buff=0.35).set_x(-0.3)
        self.add(v, q, insts, head, band)
