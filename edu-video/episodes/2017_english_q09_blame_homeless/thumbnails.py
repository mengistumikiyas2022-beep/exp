"""2017 English Q9 (who the passage blames for the life of a homeless person) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: 'BLAME ማነው?' with a ring of finger-pointing arrows round a blank card holding a '?'; the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "blame"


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


def q_card(s=1.0, color="#EF4444"):
    """a blank card with a big white '?' (the one who is to blame)."""
    box = RoundedRectangle(corner_radius=0.3, width=2.4, height=2.4, fill_color=color, fill_opacity=1, stroke_color=BLK,
                           stroke_width=10)
    q = bold("?", 170, WHITE, stroke=12).move_to(box)
    g = VGroup(box, q)
    g.box = box
    return g.scale(s)


def blame_ring(center, r=1.9, n=4, w=15, color=YEL):
    """the blame game: n fat arrows chasing each other round a circle (everyone points at someone else)."""
    arcs = VGroup()
    for i in range(n):
        a0 = PI / 2 + i * TAU / n + 0.22
        a = Arc(radius=r, start_angle=a0, angle=TAU / n - 0.5, color=color, stroke_width=w).add_tip(tip_length=0.42)
        a.set_stroke(BLK, w + 10, background=True)
        arcs.add(a)
    return arcs.move_to(center)


# ---------------------------------------------------------------- variant A: BLAME ማነው?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("BLAME", 170, YEL, stroke=16)
        h2 = amb("ማነው?", 110, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        head.scale_to_fit_width(min(head.width, 5.6)).to_edge(RIGHT, buff=0.9)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("READING · PASSAGE I · ¶2", 30, "#E0F2FE", stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        ctr = np.array([-3.4, (top - config.frame_height / 2) / 2, 0])
        card = q_card(1.0).move_to(ctr)
        ring = blame_ring(ctr, r=2.0)
        self.add(glow(card.box, YEL, w=26), card, ring, head, sub, band)


# ---------------------------------------------------------------- variant B: government or the homeless?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#4A044E", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("GOVERNMENT", 84, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("THE HOMELESS?", 84, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.35).scale_to_fit_width(11.8).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        w = bold("BLAME", 150, YEL, stroke=16)
        q = bold("= ?", 130, WHITE, stroke=14)
        mid = VGroup(w, q).arrange(RIGHT, buff=0.4)
        mid.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05).set_x(-1.6)
        self.add(mid, row, band)


# ---------------------------------------------------------------- variant C: BLAME = ? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#7C2D12", "#EA580C")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = bold("BLAME", 150, YEL, stroke=14)
        h2 = bold("= ?", 120, WHITE, stroke=12)
        head = VGroup(h1, h2).arrange(RIGHT, buff=0.3)
        head.scale_to_fit_width(min(head.width, 6.2)).to_edge(LEFT, buff=0.7)
        head.set_y(top - 0.55 - head.height / 2)
        topic = bold("READING · PASSAGE I · ¶2", 34, "#FFEDD5", stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.0)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 170, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("BLAME", 180, YEL, stroke=16)
        h2 = amb("ማነው?", 110, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 5.6)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        ctr = head.get_bottom() + DOWN * 2.6
        ctr[0] = -0.3
        card = q_card(1.0).move_to(ctr)
        ring = blame_ring(ctr, r=2.0)
        topic = bold("WHO IS TO BLAME?", 50, "#E0F2FE", stroke=9).scale_to_fit_width(5.2).next_to(ring, DOWN, buff=0.5).set_x(-0.3)
        self.add(glow(card.box, YEL, w=26), card, ring, topic, head, band)
