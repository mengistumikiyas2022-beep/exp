"""2017 Biology Q10 (not enough red blood cells: which mineral-rich food corrects it?) YouTube thumbnails
(3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a pale red blood cell with "?" and the four mineral tiles Fe · Ca · I · Na in one identical
    style — no tile is singled out, so the answer is NOT shown. The versus variant puts Fe and Ca at the same size,
    weight and colour.
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q10"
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

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 10, "2017", "iron · red blood cells"
C_RBC, C_RBC_D, C_PALE = "#E11D48", "#881337", "#F9A8B8"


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


# ---------------------------------------------------------------- art (no answer shown)
def cell(w=3.0, col=C_PALE):
    outer = Ellipse(width=w, height=w * 0.64, fill_color=col, fill_opacity=1, stroke_color=BLK, stroke_width=8)
    inner = Ellipse(width=w * 0.5, height=w * 0.25, fill_color="#E77A90", fill_opacity=1, stroke_width=0)
    q = bold("?", int(110 * w / 3.0), WHITE, stroke=12).move_to(outer)
    return VGroup(outer, inner, q)


def tile(sym, s=1.3):
    sq = RoundedRectangle(corner_radius=0.16 * s, width=s, height=s, fill_color=WHITE, fill_opacity=0.96,
                          stroke_color=BLK, stroke_width=7)
    t = Text(sym, font=LAT, font_size=int(56 * s), color=BLK, weight=HEAVY)
    if t.width > 0.78 * s:
        t.scale_to_fit_width(0.78 * s)
    return VGroup(sq, t.move_to(sq))


def four_tiles(s=1.3, buff=0.25, grid=False):
    t = VGroup(*[tile(x, s) for x in ("Fe", "Ca", "I", "Na")])
    return t.arrange_in_grid(2, 2, buff=buff) if grid else t.arrange(RIGHT, buff=buff)


# ---------------------------------------------------------------- variant A: which mineral?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F43F5E")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ደም ሲያንስ", 104, WHITE, stroke=14)
        h2 = amb("ምን ይበላ?", 104, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        if head.width > 5.4:
            head.scale_to_fit_width(5.4)
        head.scale_to_fit_height(min(head.height, top - bot - 1.6))
        head.to_edge(LEFT, buff=0.55).set_y((top + bot) / 2 + 0.25)
        c = cell(3.3)
        tiles = four_tiles(1.05, 0.2)
        art = VGroup(c, tiles).arrange(DOWN, buff=0.35)
        art.scale_to_fit_height(min(art.height, top - bot - 1.75))
        if art.width > 5.6:
            art.scale_to_fit_width(5.6)
        art.next_to(head, RIGHT, buff=0.6).align_to(UP * (top - 0.3), UP)
        self.add(glow(c[0], C_RBC, w=30), art, head, band)


# ---------------------------------------------------------------- variant B: iron or calcium?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        w1 = amb("አይረን?", 100, WHITE, stroke=14)
        orr = amb("ወይስ", 56, YEL, stroke=10)
        w2 = amb("ካልሲየም?", 100, WHITE, stroke=14)
        col = VGroup(w1, orr, w2).arrange(DOWN, buff=0.15)
        col.scale_to_fit_height(min(col.height, top - bot - 0.7))
        if col.width > 4.6:
            col.scale_to_fit_width(4.6)
        col.to_edge(LEFT, buff=0.6).set_y((top + bot) / 2)
        c = cell(2.4)
        pair = VGroup(tile("Fe", 1.9), tile("Ca", 1.9)).arrange(RIGHT, buff=0.45)
        grp = VGroup(c, pair).arrange(DOWN, buff=0.3)
        grp.scale_to_fit_height(min(grp.height, top - bot - 1.75))
        if grp.width > 6.2:
            grp.scale_to_fit_width(6.2)
        grp.next_to(col, RIGHT, buff=0.6).align_to(UP * (top - 0.25), UP)
        self.add(grp, col, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("የትኛው", 96)
        h2 = amb("ማዕድን?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        row = VGroup(cell(1.5), four_tiles(0.95, 0.16)).arrange(RIGHT, buff=0.3)
        row.next_to(head, DOWN, buff=0.4).align_to(head, LEFT)
        if row.width > 6.2:
            row.scale_to_fit_width(6.2).next_to(head, DOWN, buff=0.4).align_to(head, LEFT)
        if row.get_bottom()[1] < bot + 0.3:
            row.scale_to_fit_height(row.height - (bot + 0.3 - row.get_bottom()[1])).next_to(head, DOWN, buff=0.4
                                                                                           ).align_to(head, LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bot - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, row, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F43F5E")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        c = cell(4.6)
        tiles = four_tiles(1.25, 0.25, grid=False)
        g = VGroup(c, tiles).arrange(DOWN, buff=0.45)
        g.scale_to_fit_width(min(g.width, 6.2))
        g.next_to(band, DOWN, buff=0.55).set_x(-0.3)
        self.add(glow(c[0], C_RBC, w=30))
        words = VGroup(amb("ደም ሲያንስ", 100, WHITE, stroke=14), amb("ምን ይበላ?", 100, YEL, stroke=14)
                       ).arrange(DOWN, buff=0.15)
        words.scale_to_fit_width(min(words.width, 6.2))
        avail = g.get_bottom()[1] - 0.4 - (-5.6)
        if words.height > avail:
            words.scale_to_fit_height(avail)
        words.next_to(g, DOWN, buff=0.45).set_x(-0.3)
        self.add(g, words, band)
