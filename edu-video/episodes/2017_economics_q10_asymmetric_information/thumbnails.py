"""2017 Economics Q10 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (person bust, used car, engine with a hidden crack, thought bubble,
warranty shield, heart, insurer building, info block, butterfly).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a seller and a buyer on either side of a used car, BOTH with a "?" thought bubble — who knows
    more? No option is marked and no verdict is shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q10" tag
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
QNO, YEAR, TOPIC = 10, "2017", "asymmetric information"
INKC = "#E5E7EB"
NEU = "#F1F5F9"
SELL = "#FB923C"       # seller — orange
BUY = "#38BDF8"        # buyer — sky
DEFECT = "#F472B6"     # the hidden defect — pink
CAR = "#94A3B8"        # the used car — slate
WARR = "#FBBF24"       # warranty — amber
HEALTH = "#A3E635"     # health / the insured person — lime
INSURER = "#818CF8"    # insurance company — indigo
INFO = "#2DD4BF"       # information blocks — teal


# =============================================================== drawings (shared with scenes.py)
def person(s=1.0, color=BUY, kind="plain"):
    """a simple bust: head + shoulders, bottom centre at the origin.
    kind: "plain" · "seller" (a cap) · "buyer" (a small bag strap)."""
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.8, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, 0.4, 0])
    head = Circle(radius=0.27, fill_color="#C08A5B", fill_opacity=1, stroke_color=INKC, stroke_width=3
                  ).move_to([0, 1.1, 0])
    g = VGroup(body, head)
    if kind == "seller":
        cap = VGroup(Arc(radius=0.28, start_angle=0, angle=PI, fill_color=color, fill_opacity=1, stroke_color=INKC,
                         stroke_width=2).move_to([0, 1.3, 0]),
                     RoundedRectangle(corner_radius=0.04, width=0.68, height=0.08, fill_color=color, fill_opacity=1,
                                      stroke_color=INKC, stroke_width=2).move_to([0.08, 1.2, 0]))
        g.add(cap)
    elif kind == "buyer":
        strap = Line([-0.3, 0.75, 0], [0.25, 0.1, 0], stroke_color="#1E293B", stroke_width=6)
        g.add(strap)
    return g.scale(s, about_point=ORIGIN)


def car(s=1.0, color=CAR):
    """a side-view car, wheels on y = 0 (bottom centre at the origin); g.hood = engine spot (under the bonnet)."""
    body = Polygon([-1.5, 0.25, 0], [1.55, 0.25, 0], [1.6, 0.62, 0], [1.35, 0.8, 0], [0.75, 0.84, 0],
                   [0.35, 1.3, 0], [-0.75, 1.3, 0], [-1.15, 0.84, 0], [-1.5, 0.8, 0], fill_color=color,
                   fill_opacity=1, stroke_color=INKC, stroke_width=3).round_corners(0.08)
    w1 = Polygon([-0.65, 0.88, 0], [-0.1, 0.88, 0], [-0.1, 1.2, 0], [-0.55, 1.2, 0], fill_color="#BAE6FD",
                 fill_opacity=0.9, stroke_width=0)
    w2 = Polygon([0.0, 0.88, 0], [0.62, 0.88, 0], [0.3, 1.2, 0], [0.0, 1.2, 0], fill_color="#BAE6FD",
                 fill_opacity=0.9, stroke_width=0)
    lamp = Circle(radius=0.07, fill_color="#FEF08A", fill_opacity=1, stroke_width=0).move_to([1.48, 0.6, 0])
    wheels = VGroup(*[VGroup(Circle(radius=0.27, fill_color="#111827", fill_opacity=1, stroke_color=INKC,
                                    stroke_width=3),
                             Circle(radius=0.11, fill_color="#9CA3AF", fill_opacity=1, stroke_width=0)
                             ).move_to([x, 0.27, 0]) for x in (-0.9, 0.95)])
    g = VGroup(body, w1, w2, lamp, wheels).scale(s, about_point=ORIGIN)
    g.hood = np.array([1.1, 0.6, 0]) * s
    return g


def engine(s=1.0, cracked=True, color="#64748B"):
    """an engine block (three cylinders on top); cracked=True adds a pink zigzag crack and a drip."""
    block = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.62, fill_color=color, fill_opacity=1,
                             stroke_color=INKC, stroke_width=3)
    cyl = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.22, height=0.24, fill_color="#475569",
                                    fill_opacity=1, stroke_color=INKC, stroke_width=2)
                   .move_to([x, 0.42, 0]) for x in (-0.33, 0.0, 0.33)])
    fan = VGroup(Circle(radius=0.16, stroke_color=INKC, stroke_width=2).move_to([-0.73, 0.0, 0]),
                 Line([-0.89, 0, 0], [-0.57, 0, 0], stroke_color=INKC, stroke_width=2),
                 Line([-0.73, -0.16, 0], [-0.73, 0.16, 0], stroke_color=INKC, stroke_width=2))
    g = VGroup(fan, block, cyl)
    if cracked:
        crack = VMobject(stroke_color=DEFECT, stroke_width=6).set_points_as_corners(
            [[-0.15, 0.28, 0], [0.02, 0.1, 0], [-0.08, -0.02, 0], [0.12, -0.16, 0], [0.04, -0.3, 0]])
        drip = VGroup(*[Circle(radius=0.045, fill_color=DEFECT, fill_opacity=1, stroke_width=0)
                        .move_to([0.07, -0.4 - 0.12 * k, 0]) for k in range(2)])
        g.add(crack, drip)
        g.crack = VGroup(crack, drip)
    return g.scale(s)


def bubble(w=1.6, h=1.1, tail=DL, color=INKC, fill="#0F172A"):
    """a thought bubble centred at the origin; three small circles trail towards `tail` (DL / DR)."""
    main = Ellipse(width=w, height=h, fill_color=fill, fill_opacity=0.95, stroke_color=color, stroke_width=4)
    d = np.array(tail, dtype=float)
    d = d / np.linalg.norm(d)
    dots = VGroup(*[Circle(radius=r, fill_color=fill, fill_opacity=0.95, stroke_color=color, stroke_width=3)
                    .move_to(d * np.array([w / 2 * k, h / 2 * k, 0])) for r, k in ((0.1, 1.05), (0.065, 1.3))])
    g = VGroup(dots, main)
    g.main = main
    return g


def shield(s=1.0, color=WARR):
    """a warranty shield with a tick."""
    pts = [[-0.32, 0.4, 0], [0.32, 0.4, 0], [0.32, 0.0, 0], [0.0, -0.45, 0], [-0.32, 0.0, 0]]
    body = Polygon(*pts, fill_color="#78350F", fill_opacity=1, stroke_color=color, stroke_width=5).round_corners(0.06)
    tick = VMobject(stroke_color=color, stroke_width=7).set_points_as_corners(
        [[-0.15, 0.03, 0], [-0.03, -0.1, 0], [0.17, 0.17, 0]])
    return VGroup(body, tick).scale(s)


def heart(s=1.0, color=HEALTH):
    lobe = Circle(radius=0.2, fill_color=color, fill_opacity=1, stroke_width=0)
    g = VGroup(lobe.copy().move_to([-0.17, 0.08, 0]), lobe.copy().move_to([0.17, 0.08, 0]),
               Polygon([-0.36, 0.02, 0], [0.36, 0.02, 0], [0, -0.42, 0], fill_color=color, fill_opacity=1,
                       stroke_width=0))
    return g.scale(s)


def insurer(s=1.0, color=INSURER):
    """an insurance company: a small office building with an umbrella sign."""
    bld = Rectangle(width=1.0, height=1.1, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                    stroke_width=3).move_to([0, 0.55, 0])
    wins = VGroup(*[Square(0.18, fill_color="#C7D2FE", fill_opacity=0.9, stroke_width=0).move_to([x, y, 0])
                    for x in (-0.25, 0.25) for y in (0.35, 0.75)])
    umb = VGroup(Arc(radius=0.3, start_angle=0, angle=PI, fill_color=color, fill_opacity=1, stroke_width=0),
                 Line([0, 0, 0], [0, -0.22, 0], stroke_color=color, stroke_width=4)).move_to([0, 1.4, 0])
    return VGroup(bld, wins, umb).scale(s, about_point=ORIGIN)


def info_block(s=1.0, color=INFO):
    """one unit of information: a small card with an 'i'."""
    box = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.32, fill_color=color, fill_opacity=1,
                           stroke_color=BLK, stroke_width=2)
    i = Text("i", font=LAT, font_size=20, color=BLK, weight=HEAVY).move_to(box)
    return VGroup(box, i).scale(s)


def butterfly(s=1.0, color="#C4B5FD"):
    """two mirror wings either side of a body; g.left / g.right are the wing groups."""
    up = Ellipse(width=0.9, height=0.75, fill_color=color, fill_opacity=0.85, stroke_color=INKC, stroke_width=3
                 ).rotate(0.5).move_to([-0.48, 0.28, 0])
    lo = Ellipse(width=0.62, height=0.5, fill_color=color, fill_opacity=0.85, stroke_color=INKC, stroke_width=3
                 ).rotate(-0.5).move_to([-0.36, -0.3, 0])
    left = VGroup(up, lo)
    right = left.copy().flip(UP, about_point=ORIGIN)
    body = RoundedRectangle(corner_radius=0.06, width=0.14, height=1.05, fill_color="#1F2937", fill_opacity=1,
                            stroke_color=INKC, stroke_width=2)
    g = VGroup(left, right, body).scale(s)
    g.left, g.right = left, right
    return g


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


def car_deal(w=5.6):
    """seller · used car · buyer on a dark plate, each person with a '?' thought bubble (who knows more?)."""
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.4, height=w * 0.62, fill_color=BLK, fill_opacity=0.6,
                             stroke_color=WHITE, stroke_width=5)
    road = Line(LEFT * 3.4, RIGHT * 3.4, stroke_color="#64748B", stroke_width=6)
    cr = car(1.0).move_to([0, 0, 0], aligned_edge=DOWN)
    sl = person(1.05, SELL, "seller").move_to([-2.75, 0, 0], aligned_edge=DOWN)
    by = person(1.05, BUY, "buyer").move_to([2.75, 0, 0], aligned_edge=DOWN)
    bs = bubble(1.25, 1.0, tail=DR).move_to(sl.get_top() + UP * 0.95 + RIGHT * 0.35)
    bb = bubble(1.25, 1.0, tail=DL).move_to(by.get_top() + UP * 0.95 + LEFT * 0.35)
    qs = VGroup(*[Text("?", font=LAT, font_size=96, color=YEL, weight=HEAVY).set_stroke(BLK, 8, background=True)
                  .move_to(b.main) for b in (bs, bb)])
    scene = VGroup(road, cr, sl, by, bs, bb, qs)
    scene.scale_to_fit_width(w - 0.3)
    g = VGroup(plate, scene.move_to(plate))
    g.qs = qs
    return g


# ---------------------------------------------------------------- variant A: who knows more?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ማን የበለጠ", 96, WHITE, stroke=12)
        h2 = amb("ያውቃል?", 112, YEL, stroke=13)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        head.scale_to_fit_width(min(head.width, 5.6)).to_edge(LEFT, buff=0.5)
        head.set_y(top - 0.45 - head.height / 2)
        sub = VGroup(bold("ASYMMETRIC", 46, NEU, stroke=8), bold("INFORMATION", 46, NEU, stroke=8)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = car_deal(6.0).to_edge(RIGHT, buff=0.4)
        m.align_to(UP * (top - 0.3), UP)
        self.add(m, glow(m.qs, YEL, w=22), head, sub, band)


# ---------------------------------------------------------------- variant B: symmetric or asymmetric?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("SAME", 120, "#E0F2FE", stroke=12)
        mid = amb("ወይስ", 70, YEL)
        w2 = bold("DIFFERENT?", 104, "#FFEDD5", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.12)
        col.scale_to_fit_width(min(col.width, 5.6)).to_edge(LEFT, buff=0.6)
        col.set_y((top - config.frame_height / 2) / 2 + 0.15)
        m = car_deal(6.0).to_edge(RIGHT, buff=0.4)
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
        topic = VGroup(bold("ASYMMETRIC", 44, NEU, stroke=8), bold("INFORMATION", 44, NEU, stroke=8)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h = VGroup(bold("ASYMMETRIC", 100, YEL, stroke=12), bold("INFORMATION", 88, YEL, stroke=12),
                   amb("ማን ያውቃል?", 104)).arrange(DOWN, buff=0.12)
        h.scale_to_fit_width(min(h.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = car_deal(5.8).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        self.add(m, glow(m.qs, YEL, w=22), h, band)
