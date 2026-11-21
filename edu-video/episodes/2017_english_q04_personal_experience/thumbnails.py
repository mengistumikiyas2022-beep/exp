"""2017 English Q4 (purpose of the personal experience in ¶3) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a tilted CLAIM card over a pillar with a missing '?' block — describe or prove?;
    the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q4" tag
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
QNO, YEAR, TOPIC = 4, "2017", "personal experience"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · እንግሊዝኛ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("እንግሊዝኛ · ENGLISH", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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



C_CLAIM, C_EVI, C_UGLY = "#A78BFA", "#38BDF8", "#94A3B8"


def claim_icon(s=1.0):
    box = RoundedRectangle(corner_radius=0.18, width=4.2, height=1.3, fill_color=WHITE, fill_opacity=1,
                           stroke_color=BLK, stroke_width=8)
    t = bold("CLAIM", 70, C_CLAIM, stroke=8).move_to(box)
    return VGroup(box, t).scale(s)


def block(w, h, color=C_EVI, mark=None):
    b = RoundedRectangle(corner_radius=0.08, width=w, height=h, fill_color=color, fill_opacity=1,
                         stroke_color=BLK, stroke_width=7)
    g = VGroup(b)
    if mark:
        b.set_fill(WHITE, 0.15).set_stroke(YEL, 7)
        b.set_stroke(opacity=1)
        g.add(bold(mark, 90, YEL, stroke=10).move_to(b))
    return g


def builder(s=1.0):
    """a CLAIM card tilting on top of a pillar whose middle block is a '?' gap."""
    base = RoundedRectangle(corner_radius=0.06, width=3.6, height=0.4, fill_color="#334155", fill_opacity=1,
                            stroke_color=BLK, stroke_width=7)
    b1 = block(3.0, 0.85)
    b2 = block(3.0, 0.85, mark="?")
    b3 = block(3.0, 0.85)
    col = VGroup(base, b1, b2, b3).arrange(UP, buff=0.06)
    cl = claim_icon(0.85).next_to(col, UP, buff=0.3).rotate(-9 * DEGREES)
    return VGroup(col, cl).scale(s)


def camera_icon(s=1.0, color=C_UGLY):
    body = RoundedRectangle(corner_radius=0.16, width=2.2, height=1.5, fill_color=WHITE, fill_opacity=1,
                            stroke_color=BLK, stroke_width=8)
    bump = RoundedRectangle(corner_radius=0.08, width=0.7, height=0.35, fill_color=WHITE, fill_opacity=1,
                            stroke_color=BLK, stroke_width=8).next_to(body, UP, buff=-0.05).shift(LEFT * 0.45)
    lens = Circle(radius=0.45, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=8).move_to(body)
    return VGroup(bump, body, lens).scale(s)


def column_icon(s=1.0, color=C_EVI):
    cap = Rectangle(width=2.0, height=0.3, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=7)
    shaft = Rectangle(width=1.3, height=1.9, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=7)
    fl = VGroup(*[Line(UP * 0.8, DOWN * 0.8, color=color, stroke_width=8).shift(RIGHT * x) for x in (-0.33, 0, 0.33)])
    foot = cap.copy()
    g = VGroup(cap, shaft, foot).arrange(DOWN, buff=0)
    fl.move_to(shaft)
    return VGroup(g, fl).scale(s)


# ---------------------------------------------------------------- variant A: why his own story?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#2E1065", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የራሱ ታሪክ", 104, WHITE)
        h2 = amb("ለምን?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("PERSONAL EXPERIENCE · ¶3", 34, "#7DD3FC", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        b = builder(0.85).to_edge(RIGHT, buff=1.5)
        b.set_y((top - config.frame_height / 2) / 2 + 0.25)
        self.add(b, head, sub, band)


# ---------------------------------------------------------------- variant B: describe or prove?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#082F49", "#0284C7")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("DESCRIBE", 110, "#E2E8F0", stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("PROVE?", 110, YEL, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(11.6).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        icons = VGroup(camera_icon(1.25), bold("≠", 130, WHITE, stroke=12), column_icon(1.1)).arrange(RIGHT, buff=0.8)
        icons.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05).set_x(-1.0)
        self.add(icons, row, band)


# ---------------------------------------------------------------- variant C: what purpose? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("WHAT", 104, WHITE, stroke=12)
        h2 = bold("PURPOSE?", 112, YEL, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 5.9)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PASSAGE I · ¶3", 34, "#38BDF8", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#2E1065", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("የራሱ ታሪክ", 110, WHITE)
        h2 = amb("ለምን?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        b = builder(1.0).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("PERSONAL EXPERIENCE", 50, "#7DD3FC", stroke=9).scale_to_fit_width(5.6).next_to(b, DOWN, buff=0.45).set_x(-0.3)
        self.add(b, topic, head, band)
