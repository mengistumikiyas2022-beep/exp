"""2017 Biology Q5 (balanced diet: vegetables, beans, banana and orange — which nutrient is missing?) YouTube
thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a plate of vegetables, beans, banana and orange beside a crossed-out drumstick, and the two
    candidates "PROTEIN?" and "LIPID?" drawn the same size and weight — the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q5"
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
from food import C_LIP, C_PRO, banana, beans, drumstick, no_sign, oil_drop, orange_fruit, plate, vegetables  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 5, "2017", "balanced diet"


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


def full_plate(r=1.6):
    """the man's plate: vegetables, orange, beans and banana (thick black rim so it reads on bright backgrounds)."""
    pl = plate(r)
    pl[0].set_stroke(BLK, 8).set_fill("#F8FAFC", 1)
    pl[1].set_stroke("#94A3B8", 3, opacity=0.8)
    k = r / 2.2
    f = VGroup(vegetables(1.08 * k).shift(np.array([-0.85, 0.72, 0]) * k),
               orange_fruit(0.58 * k).shift(np.array([0.9, 0.75, 0]) * k),
               beans(1.15 * k).shift(np.array([-0.78, -0.8, 0]) * k),
               banana(0.82 * k).shift(np.array([0.8, -0.7, 0]) * k))
    return VGroup(pl, f)


def no_meat(s=1.0):
    m = drumstick(s)
    ns = no_sign(m, color=C_BAD, w=10)
    return VGroup(m, ns)


def pair_words(size=88):
    """PROTEIN? and LIPID? — equal size, equal weight, same white fill (neither one is singled out)."""
    w1 = bold("PROTEIN?", size, WHITE, stroke=14)
    orr = amb("ወይስ", size * 0.5, YEL, stroke=10)
    w2 = bold("LIPID?", size, WHITE, stroke=14)
    return VGroup(w1, orr, w2).arrange(DOWN, buff=0.12)


# ---------------------------------------------------------------- variant A: protein or lipid?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#14532D", "#22C55E")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        words = pair_words(92)
        words.scale_to_fit_height(min(words.height, top - bot - 1.0))
        if words.width > 5.6:
            words.scale_to_fit_width(5.6)
        words.to_edge(LEFT, buff=0.55).set_y((top + bot) / 2)
        pl = full_plate(1.75).move_to([2.6, (top + bot) / 2 - 0.1, 0])
        nm = no_meat(0.8).move_to(pl.get_corner(UR) + LEFT * 0.0 + DOWN * 0.15).shift(RIGHT * 0.9)
        self.add(pl, nm, words, band)


# ---------------------------------------------------------------- variant B: what is missing?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ምን", 120, WHITE, stroke=14)
        h2 = amb("ይጎድላል?", 110, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_height(min(head.height, top - bot - 1.1))
        if head.width > 5.4:
            head.scale_to_fit_width(5.4)
        head.to_edge(LEFT, buff=0.6).set_y((top + bot) / 2)
        pl = full_plate(1.8).move_to([2.9, (top + bot) / 2, 0])
        q = bold("?", 150, YEL, stroke=14).move_to(pl.get_corner(UR) + DL * 0.1)
        self.add(pl, glow(q, YEL, w=30), q, head, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ስጋ የለም", 96)
        h2 = amb("ምን ይጎድላል?", 84, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.3:
            head.scale_to_fit_width(6.3).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        pl = full_plate(1.15).to_edge(DOWN, buff=0.3).to_edge(LEFT, buff=1.3)
        nm = no_meat(0.55).next_to(pl, RIGHT, buff=0.35)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, pl, nm, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#14532D", "#22C55E")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        pl = full_plate(1.9).next_to(band, DOWN, buff=0.55).set_x(-0.3)
        nm = no_meat(0.75).move_to(pl.get_corner(UR) + DOWN * 0.2 + RIGHT * 0.1)
        words = VGroup(bold("PROTEIN?", 100, WHITE, stroke=14), amb("ወይስ", 54, YEL, stroke=10),
                       bold("LIPID?", 100, WHITE, stroke=14)).arrange(DOWN, buff=0.12)
        words.scale_to_fit_width(min(words.width, 6.0)).next_to(pl, DOWN, buff=0.5).set_x(-0.3)
        self.add(pl, nm, words, band)
