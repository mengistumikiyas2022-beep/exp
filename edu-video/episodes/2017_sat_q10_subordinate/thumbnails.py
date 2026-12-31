"""2017 SAT Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (person, boss, retainer with a banner, rank ladder, stairs, "under" icon).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: SUBORDINATE ≈ ? beside a rank ladder with a big yellow ? — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q10" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 10, "2017", "synonym: subordinate"
FUCH = "#E879F9"       # SUBORDINATE
SKY = "#38BDF8"        # SUB = under / the low end
AMB = "#FBBF24"        # ORDIN = order / rank
INKC = "#E5E7EB"
WOOD = "#B45309"


# =============================================================== drawings (shared with scenes.py)
def person(s=1.0, color="#93C5FD", kind="plain"):
    """a simple bust: head + shoulders.
    kind: "plain" · "boss" (a tie and a small star badge) · "retainer" (holds a lord's banner on a pole)."""
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.8, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, -0.35, 0])
    head = Circle(radius=0.27, fill_color="#C08A5B", fill_opacity=1, stroke_color=INKC, stroke_width=3).move_to([0, 0.35, 0])
    g = VGroup(body, head)
    if kind == "boss":
        tie = Polygon([0, 0.02, 0], [0.09, -0.12, 0], [0.0, -0.6, 0], [-0.09, -0.12, 0], fill_color="#DC2626",
                      fill_opacity=1, stroke_color=INKC, stroke_width=1.5)
        star = Star(5, outer_radius=0.12, inner_radius=0.05, fill_color=YEL, fill_opacity=1, stroke_width=0
                    ).move_to([-0.26, -0.3, 0])
        g.add(tie, star)
    elif kind == "retainer":
        pole = Line([0.6, 0.95, 0], [0.6, -0.75, 0], stroke_color=WOOD, stroke_width=6)
        flag = Polygon([0.6, 0.95, 0], [1.15, 0.8, 0], [0.6, 0.6, 0], fill_color="#C4B5FD", fill_opacity=1,
                       stroke_color=INKC, stroke_width=2)
        crest = Circle(radius=0.06, fill_color=YEL, fill_opacity=1, stroke_width=0).move_to([0.78, 0.78, 0])
        hand = Circle(radius=0.09, fill_color="#C08A5B", fill_opacity=1, stroke_color=INKC, stroke_width=2
                      ).move_to([0.6, -0.25, 0])
        g.add(pole, flag, crest, hand)
    return g.scale(s)


def ladder(h=4.0, w=1.1, n=5, color=WOOD, rung_w=5):
    """a wooden ladder, rungs numbered bottom (1) → top (n). Returns the group with .rungs and .ys (rung heights)."""
    left = Line([-w / 2, -h / 2 - 0.25, 0], [-w / 2, h / 2 + 0.25, 0], stroke_color=color, stroke_width=8)
    right = Line([w / 2, -h / 2 - 0.25, 0], [w / 2, h / 2 + 0.25, 0], stroke_color=color, stroke_width=8)
    ys = [-h / 2 + h * k / (n - 1) for k in range(n)]
    rungs = VGroup(*[Line([-w / 2, y, 0], [w / 2, y, 0], stroke_color="#F59E0B", stroke_width=rung_w) for y in ys])
    g = VGroup(left, right, rungs)
    g.rungs = rungs
    return g


def stairs(s=1.0, color=AMB, n=3):
    """three steps with the numbers 1-2-3: order · rank."""
    g = VGroup()
    for k in range(n):
        blk = Rectangle(width=0.55, height=0.32 * (k + 1), fill_color=color, fill_opacity=0.25 + 0.25 * k,
                        stroke_color=color, stroke_width=3)
        blk.move_to([k * 0.55, 0.16 * (k + 1), 0])
        num = Text(str(k + 1), font=LAT, font_size=22, color=WHITE, weight=BOLD).move_to(blk.get_top() + DOWN * 0.18)
        g.add(VGroup(blk, num))
    return g.move_to(ORIGIN).scale(s)


def under_icon(s=1.0, color=SKY):
    """'under / below': a level line with a dot sitting under it and a down arrow."""
    lvl = Line([-0.8, 0.35, 0], [0.8, 0.35, 0], stroke_color=INKC, stroke_width=5)
    dot = Dot([0.0, -0.45, 0], radius=0.17, color=color)
    arr = Arrow([0, 0.3, 0], [0, -0.22, 0], buff=0, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.45)
    return VGroup(lvl, arr, dot).scale(s)


def outlined(m, w=5):
    for x in m.family_members_with_points():
        if x.get_fill_opacity() > 0.5 and not isinstance(x, Line):
            x.set_stroke(BLK, w)
    return m


# =============================================================== thumbnails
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
    l2 = Text("SAT · SCHOLASTIC APTITUDE", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def ladder_mystery(s=1.0):
    """a rank ladder on a dark plate, one figure on a middle rung, a big yellow ? — which way? (no option, no verdict)."""
    plate = Circle(radius=1.45, fill_color=BLK, fill_opacity=0.55, stroke_color=WHITE, stroke_width=6)
    lad = ladder(1.9, 0.75, 5, rung_w=6).move_to(plate.get_center() + LEFT * 0.25)
    who = outlined(person(0.55, "#93C5FD"), 3).move_to([lad.rungs[2].get_center()[0], lad.rungs[2].get_center()[1] + 0.3, 0])
    up = Arrow(ORIGIN, UP * 0.7, buff=0, color=WHITE, stroke_width=7).next_to(lad, RIGHT, buff=0.15).shift(UP * 0.45)
    dn = Arrow(ORIGIN, DOWN * 0.7, buff=0, color=WHITE, stroke_width=7).next_to(lad, RIGHT, buff=0.15).shift(DOWN * 0.45)
    q = bold("?", 150, YEL, stroke=12).move_to(plate.get_corner(UR) + LEFT * 0.15 + DOWN * 0.1)
    grp = VGroup(plate, lad, up, dn, who, q).scale(s)
    grp.q = q
    return grp


# ---------------------------------------------------------------- variant A: SUBORDINATE — the synonym?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("SUBORDINATE", 116, YEL, stroke=13)
        h1.scale_to_fit_width(min(h1.width, 7.9))
        h2 = amb("ተመሳሳዩ?", 150)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.5 - head.height / 2)
        sub = bold("SYNONYM · closest in meaning", 38, WHITE, stroke=8).next_to(head, DOWN, buff=0.4,
                                                                               aligned_edge=LEFT)
        a = ladder_mystery(1.3).to_edge(RIGHT, buff=0.5)
        a.set_y(top - 0.35 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: inferior or superior?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("INFERIOR", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("SUPERIOR?", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.0)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = ladder_mystery(0.85).to_edge(LEFT, buff=0.8)
        a.set_y(-config.frame_height / 2 + 0.35 + a.height / 2)
        word = bold("SUBORDINATE ≈ ?", 72, YEL, stroke=11).next_to(a, RIGHT, buff=0.5)
        word.set_y(a.get_y() + 0.65)
        self.add(a, glow(word, YEL, w=26), word, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#134E4A", "#2563EB")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("SUBORDINATE ≈ ?  (synonym)", 34, "#FDE68A", stroke=8).next_to(head, DOWN, buff=0.35,
                                                                                   aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.2)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 170, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("SUBORDINATE", 120, YEL, stroke=12)
        h2 = amb("ተመሳሳዩ?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = ladder_mystery(1.25).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("SYNONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
