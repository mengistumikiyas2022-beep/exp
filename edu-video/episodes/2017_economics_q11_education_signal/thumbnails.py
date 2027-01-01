"""2017 Economics Q11 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (person bust with graduation cap / tie, desk, diploma, frosted wall,
thought bubble, magnifier, test sheet, signal waves, book, coin, small house).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a graduate holding a diploma on one side of a frosted wall, an employer with a "?" bubble on the
    other — what does the degree tell the employer? No option is marked and no verdict is shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q11" tag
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
QNO, YEAR = 11, "2017"
INKC = "#E5E7EB"
NEU = "#F1F5F9"
WORK = "#38BDF8"       # the job seeker / worker — sky
EMPL = "#FB923C"       # the employer — orange
SIGC = "#FBBF24"       # signal · diploma — amber
SCRC = "#818CF8"       # screening — indigo
SKIL = "#2DD4BF"       # skill · productivity — teal
EXTC = "#F472B6"       # externality · society — pink
SKIN = "#C08A5B"


# =============================================================== drawings (shared with scenes.py)
def person(s=1.0, color=WORK, kind="plain"):
    """a simple bust: head + shoulders, bottom centre at the origin.
    kind: "plain" · "grad" (a graduation cap with a tassel) · "boss" (a tie)."""
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.8, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, 0.4, 0])
    head = Circle(radius=0.27, fill_color=SKIN, fill_opacity=1, stroke_color=INKC, stroke_width=3
                  ).move_to([0, 1.1, 0])
    g = VGroup(body, head)
    if kind == "grad":
        board = Polygon([-0.42, 1.38, 0], [0.0, 1.52, 0], [0.42, 1.38, 0], [0.0, 1.24, 0], fill_color="#111827",
                        fill_opacity=1, stroke_color=INKC, stroke_width=2)
        crown = Rectangle(width=0.36, height=0.1, fill_color="#111827", fill_opacity=1, stroke_width=0
                          ).move_to([0, 1.27, 0])
        tassel = VGroup(Line([0.0, 1.38, 0], [0.34, 1.34, 0], stroke_color=SIGC, stroke_width=3),
                        Line([0.34, 1.34, 0], [0.34, 1.12, 0], stroke_color=SIGC, stroke_width=4))
        g.add(crown, board, tassel)
    elif kind == "boss":
        collar = Polygon([-0.16, 0.8, 0], [0.16, 0.8, 0], [0, 0.62, 0], fill_color=WHITE, fill_opacity=1,
                         stroke_width=0)
        tie = Polygon([0, 0.66, 0], [0.08, 0.5, 0], [0.0, 0.18, 0], [-0.08, 0.5, 0], fill_color="#1E3A8A",
                      fill_opacity=1, stroke_width=0)
        g.add(collar, tie)
    return g.scale(s, about_point=ORIGIN)


def desk(w=1.8, h=0.55):
    """an office desk, top edge at y = h (bottom centre at the origin)."""
    top = RoundedRectangle(corner_radius=0.05, width=w, height=0.14, fill_color="#A16207", fill_opacity=1,
                           stroke_color=INKC, stroke_width=2).move_to([0, h - 0.07, 0])
    front = Rectangle(width=w * 0.9, height=h - 0.14, fill_color="#713F12", fill_opacity=1, stroke_color=INKC,
                      stroke_width=2).move_to([0, (h - 0.14) / 2, 0])
    return VGroup(front, top)


def diploma(s=1.0, color=SIGC):
    """a certificate: cream sheet, three text lines, a ribbon seal; g.seal = the seal."""
    sheet = RoundedRectangle(corner_radius=0.05, width=1.0, height=0.72, fill_color="#FEF3C7", fill_opacity=1,
                             stroke_color=color, stroke_width=4)
    lines = VGroup(*[Line([-0.32, y, 0], [0.32 - (0.14 if k == 2 else 0), y, 0], stroke_color="#92400E",
                          stroke_width=3) for k, y in enumerate((0.18, 0.04, -0.1))])
    seal = VGroup(Circle(radius=0.11, fill_color="#DC2626", fill_opacity=1, stroke_color=color, stroke_width=2),
                  Polygon([-0.07, -0.06, 0], [-0.02, -0.06, 0], [-0.09, -0.24, 0], fill_color="#DC2626",
                          fill_opacity=1, stroke_width=0),
                  Polygon([0.02, -0.06, 0], [0.07, -0.06, 0], [0.09, -0.24, 0], fill_color="#DC2626",
                          fill_opacity=1, stroke_width=0)).move_to([0.3, -0.2, 0])
    g = VGroup(sheet, lines, seal).scale(s)
    g.seal = seal
    return g


def wall(w=0.55, h=2.6, color="#CBD5E1"):
    """a frosted glass wall: the employer cannot see the worker's real ability through it (centred at the origin)."""
    pane = RoundedRectangle(corner_radius=0.08, width=w, height=h, fill_color=color, fill_opacity=0.32,
                            stroke_color=INKC, stroke_width=3)
    hatch = VGroup(*[Line([-w / 2 + 0.06, y, 0], [w / 2 - 0.06, y + 0.3, 0], stroke_color=WHITE, stroke_width=2,
                          stroke_opacity=0.45) for y in np.arange(-h / 2 + 0.1, h / 2 - 0.35, 0.28)])
    return VGroup(pane, hatch)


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


def magnifier(s=1.0, color=SCRC):
    """a magnifying glass (the employer's screening tool), lens centre at the origin."""
    lens = Circle(radius=0.3, fill_color="#E0E7FF", fill_opacity=0.35, stroke_color=color, stroke_width=7)
    handle = Line([0.21, -0.21, 0], [0.5, -0.5, 0], stroke_color="#4338CA", stroke_width=12)
    glint = Arc(radius=0.2, start_angle=1.9, angle=0.9, stroke_color=WHITE, stroke_width=3)
    return VGroup(handle, lens, glint).scale(s)


def test_sheet(s=1.0, color=SCRC):
    """an entry test: a sheet with tick boxes."""
    sheet = RoundedRectangle(corner_radius=0.04, width=0.7, height=0.9, fill_color=WHITE, fill_opacity=1,
                             stroke_color=color, stroke_width=4)
    rows = VGroup()
    for y in (0.24, 0.0, -0.24):
        rows.add(VGroup(Square(0.12, stroke_color="#1E293B", stroke_width=2).move_to([-0.2, y, 0]),
                        Line([-0.08, y, 0], [0.24, y, 0], stroke_color="#64748B", stroke_width=3)))
    return VGroup(sheet, rows).scale(s)


def waves(s=1.0, color=SIGC, direction=RIGHT):
    """three broadcast arcs opening towards `direction` (centred at the origin)."""
    ang = np.arctan2(direction[1], direction[0])
    arcs = VGroup(*[Arc(radius=r, start_angle=ang - 0.6, angle=1.2, stroke_color=color, stroke_width=6)
                    for r in (0.25, 0.45, 0.65)])
    return arcs.scale(s, about_point=ORIGIN)


def book(s=1.0, color="#A78BFA"):
    cover = RoundedRectangle(corner_radius=0.04, width=0.9, height=0.22, fill_color=color, fill_opacity=1,
                             stroke_color=INKC, stroke_width=2)
    pages = Rectangle(width=0.78, height=0.08, fill_color="#F8FAFC", fill_opacity=1, stroke_width=0
                      ).move_to(cover).shift(RIGHT * 0.04)
    return VGroup(cover, pages).scale(s)


def coin(s=1.0):
    disc = Circle(radius=0.2, fill_color="#EAB308", fill_opacity=1, stroke_color="#854D0E", stroke_width=3)
    t = Text("ብር", font=AM_FONT, font_size=14, color="#713F12", weight=BOLD).move_to(disc)
    return VGroup(disc, t).scale(s)


def house(s=1.0, color=EXTC):
    """a small house (society / a third party outside the deal), bottom centre at the origin."""
    base = Rectangle(width=0.6, height=0.45, fill_color="#1F2937", fill_opacity=1, stroke_color=color,
                     stroke_width=3).move_to([0, 0.225, 0])
    roof = Polygon([-0.4, 0.45, 0], [0.4, 0.45, 0], [0, 0.78, 0], fill_color=color, fill_opacity=1,
                   stroke_color=INKC, stroke_width=2)
    door = Rectangle(width=0.14, height=0.22, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 0.11, 0])
    return VGroup(base, roof, door).scale(s, about_point=ORIGIN)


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


def office_pic(w=5.6):
    """a graduate holding a diploma · frosted wall · employer at a desk with a '?' bubble, on a dark plate."""
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.4, height=w * 0.66, fill_color=BLK, fill_opacity=0.6,
                             stroke_color=WHITE, stroke_width=5)
    floor = Line(LEFT * 3.4, RIGHT * 3.4, stroke_color="#64748B", stroke_width=6)
    gr = person(1.15, WORK, "grad").move_to([-2.5, 0, 0], aligned_edge=DOWN)
    dp = diploma(0.85).rotate(0.12).move_to(gr.get_right() + RIGHT * 0.35 + UP * 0.05)
    wl = wall(0.5, 2.1).move_to([-0.15, 1.05, 0])
    dk = desk(1.7, 0.6).move_to([2.35, 0, 0], aligned_edge=DOWN)
    em = person(1.05, EMPL, "boss").move_to([2.35, 0.28, 0], aligned_edge=DOWN)
    bb = bubble(1.25, 1.0, tail=DL).move_to(em.get_top() + UP * 0.8 + LEFT * 0.35)
    q = Text("?", font=LAT, font_size=96, color=YEL, weight=HEAVY).set_stroke(BLK, 8, background=True).move_to(bb.main)
    scene = VGroup(floor, em, dk, gr, dp, wl, bb, q)
    scene.scale_to_fit_width(w - 0.3)
    g = VGroup(plate, scene.move_to(plate))
    g.q, g.dp = q, dp
    return g


# ---------------------------------------------------------------- variant A: what does the degree say?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ዲግሪያችሁ", 96, WHITE, stroke=12)
        h2 = amb("ምን ይላል?", 110, YEL, stroke=13)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        head.scale_to_fit_width(min(head.width, 5.6)).to_edge(LEFT, buff=0.5)
        head.set_y(top - 0.45 - head.height / 2)
        sub = VGroup(bold("EDUCATION", 46, NEU, stroke=8), bold("& THE EMPLOYER", 40, NEU, stroke=8)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = office_pic(6.0).to_edge(RIGHT, buff=0.4)
        m.align_to(UP * (top - 0.3), UP)
        self.add(m, glow(m.q, YEL, w=22), head, sub, band)


# ---------------------------------------------------------------- variant B: signal or screen?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("SIGNAL", 118, "#FEF3C7", stroke=12)
        mid = amb("ወይስ", 70, YEL)
        w2 = bold("SCREEN?", 118, "#E0E7FF", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.12)
        col.scale_to_fit_width(min(col.width, 5.4)).to_edge(LEFT, buff=0.6)
        col.set_y((top - config.frame_height / 2) / 2 + 0.15)
        m = office_pic(6.0).to_edge(RIGHT, buff=0.4)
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
        topic = VGroup(bold("EDUCATION", 44, NEU, stroke=8), bold("& THE EMPLOYER", 40, NEU, stroke=8)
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
        h = VGroup(amb("ዲግሪያችሁ", 100, YEL, stroke=12), amb("ለአሠሪው", 96, WHITE, stroke=12),
                   amb("ምን ይላል?", 104, YEL, stroke=12)).arrange(DOWN, buff=0.12)
        h.scale_to_fit_width(min(h.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = office_pic(5.8).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        self.add(m, glow(m.q, YEL, w=22), h, band)
