"""2017 Biology Q3 (organelles common to animal and plant cells) YouTube thumbnails (3 variants for Studio
"Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a round animal cell and a boxy plant cell overlap with a "?" in the shared part — the answer
    (mitochondria + ER) is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q3"
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
sys.path.insert(0, str(HERE))
from voicesync import AM_FONT, C_BAD  # noqa: E402
from cells import animal_cell, plant_cell  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
PINK = "#F472B6"
LIME = "#A3E635"
QNO, YEAR, TOPIC = 3, "2017", "cell organelles"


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


def cell_pair(h=3.4, gap=1.3):
    """animal (round) and plant (boxy) cell side by side, a big glowing '?' between them (what do they share?)."""
    a, p = animal_cell(), plant_cell()
    for c, col in ((a, PINK), (p, LIME)):
        c.scale_to_fit_height(h)
        ring = c[0].copy().set_fill(opacity=0).set_stroke(BLK, 18) if c is a else c[-1].copy().set_stroke(BLK, 22)
        c.add_to_back(ring)
    p.next_to(a, RIGHT, buff=gap * h / 3.4)
    q = bold("?", int(220 * h / 3.4), YEL, stroke=16)
    q.move_to((a.get_right() + p.get_left()) / 2).set_z_index(5)
    g = Group(a, p, glow(q, YEL, w=30).set_z_index(4), q)
    return g


# ---------------------------------------------------------------- variant A: which one is shared?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የጋራው", 120, YEL)
        h2 = amb("የትኛው ነው?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(LEFT, buff=0.55)
        head.set_y((top - config.frame_height / 2) / 2 + 0.25)
        pair = cell_pair(3.0).next_to(head, RIGHT, buff=0.5)
        if pair.get_right()[0] > config.frame_width / 2 - 0.3:
            pair.scale_to_fit_width(config.frame_width / 2 - 0.3 - head.get_right()[0] - 0.5).next_to(head, RIGHT, buff=0.5)
        pair.set_y((top - config.frame_height / 2) / 2 + 0.35)
        self.add(pair, head, band)


# ---------------------------------------------------------------- variant B: animal vs plant
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("ANIMAL", 110, PINK, stroke=14)
        vs = bold("vs", 70, WHITE, stroke=10)
        w2 = bold("PLANT", 110, LIME, stroke=14)
        words = VGroup(w1, vs, w2).arrange(DOWN, buff=0.12)
        words.scale_to_fit_height(top + config.frame_height / 2 - 1.1)
        if words.width > 5.6:
            words.scale_to_fit_width(5.6)
        words.to_edge(LEFT, buff=0.6).set_y((top - config.frame_height / 2) / 2)
        pair = cell_pair(2.7).next_to(words, RIGHT, buff=0.5).set_y(words.get_y() + 0.4)
        if pair.get_right()[0] > config.frame_width / 2 - 0.3:
            pair.scale_to_fit_width(config.frame_width / 2 - 0.3 - words.get_right()[0] - 0.5).next_to(words, RIGHT, buff=0.5)
        self.add(words, pair, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ሁለቱም", 110)
        h2 = amb("ያላቸው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        pair = cell_pair(1.7).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, pair, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("የጋራው", 130, YEL)
        h2 = amb("የትኛው ነው?", 100)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.12)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        pair = cell_pair(2.6)
        pair.scale_to_fit_width(min(pair.width, 6.2)).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        words = VGroup(bold("ANIMAL", 60, PINK, stroke=9), bold("+", 60, WHITE, stroke=9), bold("PLANT", 60, LIME, stroke=9)
                       ).arrange(RIGHT, buff=0.25).scale_to_fit_width(5.4).next_to(pair, DOWN, buff=0.45).set_x(-0.3)
        self.add(pair, words, head, band)
