"""2017 Economics Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (street lamp, people, coin, government building, lighthouse, defence shield).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a street lamp lighting a crowd of identical walkers and one coin with a "?" — who pays? no
    option and no verdict is shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "public goods: the free rider problem"
NEU = "#F1F5F9"
LIGHT = "#FDE68A"      # lamp light
INKC = "#E5E7EB"


# =============================================================== drawings (shared with scenes.py)
def street_lamp(s=1.0, h=3.0, light=LIGHT):
    """a lamp post: pole, arm, lamp head; g.bulb (glows), g.cone (light on the street, set its opacity), g.head."""
    pole = Line([0, 0, 0], [0, h, 0], stroke_color="#94A3B8", stroke_width=8)
    arm = Line([0, h, 0], [0.75, h, 0], stroke_color="#94A3B8", stroke_width=7)
    head = Polygon([0.45, h + 0.02, 0], [1.05, h + 0.02, 0], [0.95, h - 0.2, 0], [0.55, h - 0.2, 0],
                   fill_color="#475569", fill_opacity=1, stroke_color="#CBD5E1", stroke_width=2)
    bulb = Ellipse(width=0.38, height=0.14, fill_color=light, fill_opacity=1, stroke_width=0).move_to([0.75, h - 0.22, 0])
    cone = Polygon([0.6, h - 0.24, 0], [0.9, h - 0.24, 0], [2.55, 0, 0], [-1.05, 0, 0], stroke_width=0,
                   fill_color=light, fill_opacity=0.28)
    base = Rectangle(width=0.3, height=0.16, fill_color="#64748B", fill_opacity=1, stroke_width=0).move_to([0, 0.08, 0])
    g = VGroup(cone, pole, arm, base, head, bulb).scale(s, about_point=ORIGIN)
    g.cone, g.bulb, g.head, g.pole = cone, bulb, head, pole
    return g


def person(s=1.0, color=INKC, walking=False):
    head = Circle(radius=0.13, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.42, color=color, stroke_width=7)
    head.next_to(body, UP, buff=0.03)
    spread = 0.16 if walking else 0.1
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * 0.3 + LEFT * spread, color=color, stroke_width=7),
                  Line(body.get_end(), body.get_end() + DOWN * 0.3 + RIGHT * spread, color=color, stroke_width=7))
    arms = VGroup(Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + LEFT * 0.17, color=color, stroke_width=6),
                  Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + RIGHT * 0.17, color=color, stroke_width=6))
    g = VGroup(head, body, legs, arms)
    g.shift(-np.array([0, g.get_bottom()[1], 0]))   # feet on y = 0
    return g.scale(s, about_point=ORIGIN)


def coin(s=1.0, color="#FBBF24", mark="ብር"):
    d = Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_color="#92400E", stroke_width=3)
    t = Text(mark, font=AM_FONT if any(ord(ch) > 0x1200 for ch in mark) else LAT, font_size=16, color="#78350F",
             weight=BOLD).move_to(d)
    if t.width > 0.34:
        t.scale_to_fit_width(0.34)
    return VGroup(d, t).scale(s)


def gov_building(s=1.0, color="#818CF8"):
    roof = Polygon([-1.0, 0.55, 0], [1.0, 0.55, 0], [0, 1.05, 0], fill_color="#312E81", fill_opacity=1,
                   stroke_color=color, stroke_width=4)
    beam = Rectangle(width=2.0, height=0.16, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                     stroke_width=3).move_to([0, 0.47, 0])
    cols = VGroup(*[Rectangle(width=0.16, height=0.8, fill_color="#C7D2FE", fill_opacity=1, stroke_width=0)
                    .move_to([x, 0.0, 0]) for x in (-0.7, -0.35, 0.0, 0.35, 0.7)])
    base = Rectangle(width=2.1, height=0.18, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                     stroke_width=3).move_to([0, -0.48, 0])
    return VGroup(roof, beam, cols, base).scale(s)


def lighthouse(s=1.0, light=LIGHT):
    tower = Polygon([-0.32, -0.9, 0], [0.32, -0.9, 0], [0.2, 0.55, 0], [-0.2, 0.55, 0], fill_color=WHITE,
                    fill_opacity=1, stroke_color=INKC, stroke_width=2)
    stripes = VGroup(*[Polygon([-0.32 + 0.04 * k, y, 0], [0.32 - 0.04 * k, y, 0], [0.3 - 0.04 * k, y + 0.22, 0],
                               [-0.3 + 0.04 * k, y + 0.22, 0], fill_color="#EF4444", fill_opacity=1, stroke_width=0)
                       for k, y in ((0, -0.75), (2, -0.25), (4, 0.2))])
    room = Rectangle(width=0.5, height=0.3, fill_color=light, fill_opacity=1, stroke_color=INKC, stroke_width=2).move_to([0, 0.72, 0])
    cap = Polygon([-0.32, 0.87, 0], [0.32, 0.87, 0], [0, 1.15, 0], fill_color="#334155", fill_opacity=1, stroke_width=0)
    beams = VGroup(Polygon([0.25, 0.72, 0], [1.3, 0.95, 0], [1.3, 0.5, 0], fill_color=light, fill_opacity=0.35, stroke_width=0),
                   Polygon([-0.25, 0.72, 0], [-1.3, 0.95, 0], [-1.3, 0.5, 0], fill_color=light, fill_opacity=0.35, stroke_width=0))
    waves = VGroup(*[Arc(radius=0.2, start_angle=PI * 0.1, angle=PI * 0.8, stroke_color="#38BDF8", stroke_width=3)
                     .move_to([x, -1.0, 0]) for x in (-0.9, -0.5, 0.5, 0.9)])
    return VGroup(beams, tower, stripes, room, cap, waves).scale(s)


def defence(s=1.0, color="#34D399"):
    pts = [[-0.6, 0.75, 0], [0.6, 0.75, 0], [0.6, 0.0, 0], [0.0, -0.85, 0], [-0.6, 0.0, 0]]
    body = Polygon(*pts, fill_color="#064E3B", fill_opacity=1, stroke_color=color, stroke_width=6).round_corners(0.12)
    star = Star(5, outer_radius=0.3, inner_radius=0.13, fill_color=YEL, fill_opacity=1, stroke_width=0).move_to([0, 0.05, 0])
    return VGroup(body, star).scale(s)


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
    l2 = Text("ኢኮኖሚክስ · ECONOMICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def mini_street(w=4.6):
    """night street: a lit lamp, six identical walkers in its light and one coin with a '?' (who pays?)."""
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.4, height=w * 0.78, fill_color=BLK, fill_opacity=0.6,
                             stroke_color=WHITE, stroke_width=5)
    road = Line(LEFT * (w / 2), RIGHT * (w / 2), stroke_color="#64748B", stroke_width=6)
    lamp = street_lamp(1.0, 2.6)
    lamp.cone.set_fill(opacity=0.4)
    lamp.shift(LEFT * 0.4)
    ppl = VGroup(*[person(0.75, NEU, walking=(k % 2 == 0)).move_to([-1.6 + 0.62 * k, 0, 0], aligned_edge=DOWN)
                   for k in range(6)])
    cn = coin(1.8, mark="?").move_to([1.55, 2.0, 0])
    scene = VGroup(lamp, road, ppl, cn)
    scene.scale_to_fit_width(w - 0.3)
    g = VGroup(plate, scene.move_to(plate).shift(DOWN * 0.05))
    g.coin = cn
    return g


# ---------------------------------------------------------------- variant A: what is a free rider?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C1445", "#4338CA")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("FREE RIDER", 112, YEL, stroke=13)
        h2 = amb("ምንድን ነው?", 100)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(min(head.width, 6.4)).to_edge(LEFT, buff=0.5)
        head.set_y(top - 0.45 - head.height / 2)
        m = mini_street(5.3).to_edge(RIGHT, buff=0.45)
        m.align_to(UP * (top - 0.3), UP)
        sub = bold("PUBLIC GOODS", 40, NEU, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        self.add(m, glow(m.coin, YEL, w=24), head, sub, band)


# ---------------------------------------------------------------- variant B: excludable or not?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = amb("ከፍሎ?", 130, "#6EE7B7", stroke=12)
        mid = amb("ወይስ", 70, YEL)
        w2 = amb("በነጻ?", 130, "#F9A8D4", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.12)
        col.scale_to_fit_height(min(col.height, 4.6)).to_edge(LEFT, buff=0.9)
        col.set_y((top - config.frame_height / 2) / 2 + 0.1)
        m = mini_street(5.4).to_edge(RIGHT, buff=0.5)
        m.align_to(UP * (top - 0.3), UP)
        self.add(m, col, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("የትኛው", 110)
        h2 = amb("ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("FREE RIDER PROBLEM", 40, NEU, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.2)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C1445", "#4338CA")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h = VGroup(bold("FREE RIDER", 110, YEL, stroke=12), amb("ምንድን ነው?", 110)).arrange(DOWN, buff=0.1)
        h.scale_to_fit_width(min(h.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = mini_street(5.4).next_to(h, DOWN, buff=0.45).set_x(-0.3)
        tp = bold("PUBLIC GOODS", 54, NEU, stroke=8)
        tp.scale_to_fit_width(min(tp.width, 5.8)).next_to(m, DOWN, buff=0.4).set_x(-0.3)
        self.add(m, glow(m.coin, YEL, w=24), h, tp, band)
