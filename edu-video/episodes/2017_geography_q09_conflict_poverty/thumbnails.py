"""2017 Geography Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (conflict / poverty nodes and the small "what it does" icons).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: conflict and poverty side by side with a "?" link — one arrow or two? Neither is marked,
    the answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q9" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes.

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR = 9, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_CON = "#F87171"      # conflict (and the arrow conflict → poverty)
C_POV = "#FBBF24"      # poverty (and the arrow poverty → conflict)
C_LOOP = "#C084FC"     # the vicious cycle / "inseparable"
C_ONE = "#94A3B8"      # the one-way trap (option C)
C_KEY = "#FDBA74"      # option key words
C_INK = "#F8FAFC"
DARK = "#1E293B"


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
    l2 = Text("ጂኦግራፊ · GEOGRAPHY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- icons (drawn around ORIGIN, about 1 unit tall)
def clash(s=1.0, color=C_CON, core=YEL, dark=DARK):
    """conflict: a jagged clash burst."""
    pts = []
    for k in range(20):
        r = 0.55 if k % 2 == 0 else 0.28
        a = PI / 2 + k * TAU / 20
        pts.append(np.array([r * np.cos(a), r * np.sin(a), 0]))
    burst = Polygon(*pts, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    inner = Polygon(*[p * 0.5 for p in pts], fill_color=core, fill_opacity=1, stroke_width=0)
    return VGroup(burst, inner).scale(s)


def empty_bowl(s=1.0, color=C_INK, accent=C_POV, dark=DARK):
    """poverty: an empty bowl with a crack."""
    bowl = Polygon(*[np.array([0.62 * np.cos(a), 0.55 * np.sin(a) + 0.05, 0]) for a in np.linspace(PI, TAU, 24)],
                   fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    rim = Ellipse(width=1.3, height=0.22, fill_color=DARK, fill_opacity=1, stroke_color=accent, stroke_width=4
                  ).move_to(UP * 0.05)
    foot = Rectangle(width=0.5, height=0.1, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2
                     ).move_to(DOWN * 0.54)
    crack = VMobject(stroke_color=dark, stroke_width=3).set_points_as_corners(
        [[0.12, -0.02, 0], [0.04, -0.17, 0], [0.16, -0.27, 0], [0.07, -0.42, 0]])
    return VGroup(foot, bowl, rim, crack).scale(s)


def flame(s=1.0, outer="#F97316", inner=YEL):
    def shape(k, col):
        pts = [np.array([0, 0.55 * k, 0]), np.array([0.18 * k, 0.2 * k, 0]), np.array([0.32 * k, -0.05 * k, 0]),
               np.array([0.25 * k, -0.35 * k, 0]), np.array([0, -0.45 * k, 0]), np.array([-0.25 * k, -0.35 * k, 0]),
               np.array([-0.32 * k, -0.05 * k, 0]), np.array([-0.12 * k, 0.12 * k, 0])]
        return Polygon(*pts, fill_color=col, fill_opacity=1, stroke_width=0).round_corners(0.06 * k)
    return VGroup(shape(1.0, outer), shape(0.55, inner).shift(DOWN * 0.15)).scale(s)


def farm(s=1.0, crop="#4ADE80", soil="#92400E"):
    """a field: soil rows with sprouts."""
    field = Polygon([-0.75, -0.45, 0], [0.75, -0.45, 0], [0.5, 0.05, 0], [-0.5, 0.05, 0], fill_color=soil,
                    fill_opacity=1, stroke_color=DARK, stroke_width=3)
    sprouts = VGroup()
    for row, (y, half) in enumerate(((-0.33, 0.6), (-0.12, 0.45))):
        for x in np.linspace(-half, half, 5 - row):
            stem = Line([x, y, 0], [x, y + 0.28, 0], color=crop, stroke_width=4)
            leaf = Ellipse(width=0.16, height=0.08, fill_color=crop, fill_opacity=1, stroke_width=0
                           ).rotate(0.5).move_to([x + 0.07, y + 0.2, 0])
            sprouts.add(VGroup(stem, leaf))
    g = VGroup(field, sprouts)
    g.sprouts = sprouts
    return g.scale(s)


def road(s=1.0, color="#64748B"):
    body = Polygon([-0.25, 0.55, 0], [0.25, 0.55, 0], [0.7, -0.55, 0], [-0.7, -0.55, 0], fill_color=color,
                   fill_opacity=1, stroke_color=DARK, stroke_width=3)
    dashes = VGroup(*[Line([0, y, 0], [0, y - 0.13, 0], color=YEL, stroke_width=5) for y in (0.45, 0.15, -0.15)])
    return VGroup(body, dashes).scale(s)


def crack(s=1.0, color=BLK):
    return VMobject(stroke_color=color, stroke_width=7).set_points_as_corners(
        [[-0.55, 0.05, 0], [-0.2, -0.1, 0], [0.0, 0.12, 0], [0.25, -0.08, 0], [0.55, 0.06, 0]]).scale(s)


def school(s=1.0, wall="#334155", roof="#2563EB", edge="#CBD5E1"):
    body = Rectangle(width=1.4, height=0.7, fill_color=wall, fill_opacity=1, stroke_color=edge, stroke_width=3
                     ).move_to([0, -0.2, 0])
    top = Polygon([-0.85, 0.15, 0], [0.85, 0.15, 0], [0, 0.55, 0], fill_color=roof, fill_opacity=1, stroke_color=edge,
                  stroke_width=3)
    door = Rectangle(width=0.26, height=0.4, fill_color="#0F172A", fill_opacity=1, stroke_width=0).move_to([0, -0.35, 0])
    wins = VGroup(*[Square(0.2, fill_color="#FDE68A", fill_opacity=0.85, stroke_color=edge, stroke_width=2
                           ).move_to([x, -0.15, 0]) for x in (-0.42, 0.42)])
    pole = Line([0, 0.55, 0], [0, 0.95, 0], color=edge, stroke_width=3)
    flag = Polygon([0, 0.95, 0], [0.3, 0.86, 0], [0, 0.77, 0], fill_color=C_BAD, fill_opacity=1, stroke_width=0)
    return VGroup(pole, flag, body, top, door, wins).move_to(ORIGIN).scale(s)


def person(s=1.0, color=C_INK, walking=False):
    head = Circle(radius=0.13, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.42, color=color, stroke_width=7)
    head.next_to(body, UP, buff=0.03)
    spread = 0.16 if walking else 0.1
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * 0.3 + LEFT * spread, color=color, stroke_width=7),
                  Line(body.get_end(), body.get_end() + DOWN * 0.3 + RIGHT * spread, color=color, stroke_width=7))
    arms = VGroup(Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + LEFT * 0.17, color=color,
                       stroke_width=6),
                  Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + RIGHT * 0.17, color=color,
                       stroke_width=6))
    g = VGroup(head, body, legs, arms)
    g.shift(-np.array([0, g.get_bottom()[1], 0]))   # feet on y = 0
    return g.scale(s, about_point=ORIGIN)


def displaced(s=1.0, color=C_INK):
    """people walking away with a bundle."""
    a = person(0.95, color, walking=True)
    b = person(0.7, color, walking=True).next_to(a, LEFT, buff=0.12, aligned_edge=DOWN)
    bundle = Circle(radius=0.12, fill_color="#D6A15E", fill_opacity=1, stroke_color=DARK, stroke_width=2
                    ).move_to(a[0].get_center() + UP * 0.05 + RIGHT * 0.22)
    arr = Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.4
                ).next_to(a, RIGHT, buff=0.08).shift(UP * 0.15)
    return VGroup(b, a, bundle, arr).move_to(ORIGIN).scale(s)


def coin(s=1.0, color="#FBBF24", mark="ብር"):
    d = Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_color="#92400E", stroke_width=3)
    t = Text(mark, font=AM_FONT if any(ord(ch) > 0x1200 for ch in mark) else LAT, font_size=16, color="#78350F",
             weight=BOLD).move_to(d)
    if t.width > 0.34:
        t.scale_to_fit_width(0.34)
    return VGroup(d, t).scale(s)


def helmet(s=1.0, color="#65A30D", dark=DARK):
    """a soldier's helmet: where the budget goes."""
    dome = Arc(radius=0.5, start_angle=0, angle=PI)
    dome = Polygon(*dome.get_points()[::4], fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    brim = RoundedRectangle(corner_radius=0.05, width=1.3, height=0.14, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3).move_to(DOWN * 0.02)
    band = Line([-0.45, 0.14, 0], [0.45, 0.14, 0], color=dark, stroke_width=3)
    return VGroup(dome, band, brim).move_to(ORIGIN).scale(s)


def briefcase(s=1.0, color="#A16207", dark=DARK):
    body = RoundedRectangle(corner_radius=0.06, width=0.8, height=0.55, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3)
    handle = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.18, stroke_color=dark, stroke_width=4
                              ).next_to(body, UP, buff=-0.04)
    return VGroup(handle, body).move_to(ORIGIN).scale(s)


def jobless(s=1.0, color=C_INK):
    """an idle young person and a crossed-out job (briefcase)."""
    p = person(1.0, color)
    bc = briefcase(0.55).next_to(p, RIGHT, buff=0.15, aligned_edge=DOWN)
    xs = VGroup(Line(bc.get_corner(UL), bc.get_corner(DR), color=C_BAD, stroke_width=6),
                Line(bc.get_corner(UR), bc.get_corner(DL), color=C_BAD, stroke_width=6))
    return VGroup(p, bc, xs).move_to(ORIGIN).scale(s)


def water_point(s=1.0, k=1.0, color="#38BDF8", dark=DARK):
    """a pond of relative size k (1 = full) between two herders."""
    pond = Ellipse(width=1.1 * k + 0.05, height=0.32 * k + 0.02, fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    return pond.scale(s)


def herders(s=1.0, color=C_INK, k=1.0):
    pond = water_point(1.0, k).move_to(DOWN * 0.05)
    a = person(0.85, color).move_to([-0.85, -0.2, 0], aligned_edge=DOWN)
    b = person(0.85, color).move_to([0.85, -0.2, 0], aligned_edge=DOWN)
    g = VGroup(pond, a, b)
    g.pond = pond
    return g.move_to(ORIGIN).scale(s)


def grievance(s=1.0, color=C_INK, dark=DARK):
    """an unhappy face with an angry speech bubble."""
    face = Circle(radius=0.38, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    eyes = VGroup(*[Dot([x, 0.08, 0], radius=0.045, color=dark) for x in (-0.13, 0.13)])
    brows = VGroup(Line([-0.22, 0.22, 0], [-0.06, 0.16, 0], color=dark, stroke_width=4),
                   Line([0.06, 0.16, 0], [0.22, 0.22, 0], color=dark, stroke_width=4))
    mouth = Arc(radius=0.16, start_angle=PI * 0.2, angle=PI * 0.6, color=dark, stroke_width=4).move_to([0, -0.17, 0])
    bub = VGroup(RoundedRectangle(corner_radius=0.1, width=0.42, height=0.36, fill_color=C_BAD, fill_opacity=1,
                                  stroke_color=dark, stroke_width=2),
                 Text("!", font=LAT, font_size=26, color=WHITE, weight=HEAVY)).move_to([0.55, 0.38, 0])
    return VGroup(face, eyes, brows, mouth, bub).move_to(ORIGIN).scale(s)


def chain(s=1.0, color=C_INK):
    """two linked rings."""
    a = Ellipse(width=0.85, height=0.5, stroke_color=color, stroke_width=9).shift(LEFT * 0.28)
    b = Ellipse(width=0.85, height=0.5, stroke_color=color, stroke_width=9).shift(RIGHT * 0.28)
    return VGroup(a, b).scale(s)


def node(kind, s=1.0, r=0.75, ring=None):
    """a conflict or poverty disc: icon inside, coloured ring. g.disc, g.icon."""
    col = C_CON if kind == "conflict" else C_POV
    disc = Circle(radius=r, stroke_color=ring or col, stroke_width=6, fill_color="#1B2130", fill_opacity=1)
    ic = clash(1.0) if kind == "conflict" else empty_bowl(1.0)
    ic.scale_to_fit_height(r * 1.05).move_to(disc)
    g = VGroup(disc, ic)
    g.disc, g.icon = disc, ic
    return g.scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons (none highlighted): shield over a bowl · falling arrow · one arrow · linked rings."""
    tiles = VGroup()

    def shield():
        sh = Polygon([0, 0.5, 0], [0.42, 0.32, 0], [0.36, -0.15, 0], [0, -0.5, 0], [-0.36, -0.15, 0], [-0.42, 0.32, 0],
                     fill_color="#60A5FA", fill_opacity=1, stroke_color=DARK, stroke_width=3)
        return VGroup(empty_bowl(0.8).shift(LEFT * 0.35 + DOWN * 0.15), sh.scale(0.75).shift(RIGHT * 0.45 + UP * 0.15))

    def falling():
        return VGroup(empty_bowl(0.75).shift(LEFT * 0.35),
                      Arrow(UP * 0.5, DOWN * 0.5, buff=0, color=C_INK, stroke_width=9).shift(RIGHT * 0.5))

    def one_way():
        return Arrow(LEFT * 0.7, RIGHT * 0.7, buff=0, color=C_INK, stroke_width=12, max_tip_length_to_length_ratio=0.35)

    icons = {"A": shield, "B": falling, "C": one_way, "D": lambda: chain(1.2)}
    for L_ in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = icons[L_]()
        ic.scale_to_fit_width(side * 0.58)
        if ic.height > side * 0.58:
            ic.scale_to_fit_height(side * 0.58)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L_, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def pair(s=1.0, gap=3.2):
    """conflict and poverty discs with labels, a neutral '?' between them (no arrow: the question)."""
    a = node("conflict", 1.0, r=0.85)
    b = node("poverty", 1.0, r=0.85)
    VGroup(a, b).arrange(RIGHT, buff=gap)
    la = amb("ግጭት", 54, C_CON).next_to(a, DOWN, buff=0.15)
    lb = amb("ድህነት", 54, C_POV).next_to(b, DOWN, buff=0.15)
    q = bold("?", 150, YEL, stroke=14).move_to(VGroup(a, b))
    return VGroup(a, b, la, lb, glow(q, YEL, w=26), q).scale(s)


# ---------------------------------------------------------------- variant A: what links them?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ግጭትና ድህነት", 96, YEL, stroke=12)
        h2 = amb("ምን ያገናኛቸዋል?", 78)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        if head.width > 6.6:
            head.scale_to_fit_width(6.6)
        head.to_edge(LEFT, buff=0.55).set_y(mid + 0.15)
        pic = pair(1.2, gap=1.3)
        pic.move_to([3.75, mid + 0.2, 0])
        self.add(pic, head, band)


# ---------------------------------------------------------------- variant B: one arrow or two?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("አንድ ቀስት", 92, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = amb("ሁለት?", 92, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45)
        row.scale_to_fit_width(min(row.width, 10.2)).set_x(-0.9)
        row.set_y(top - 0.45 - row.height / 2)

        def mini(two):
            a = node("conflict", 1.0, r=0.72)
            b = node("poverty", 1.0, r=0.72)
            VGroup(a, b).arrange(RIGHT, buff=1.6)
            arrs = VGroup(Arrow(a.get_right(), b.get_left(), buff=0.1, color=WHITE, stroke_width=10).shift(
                UP * (0.18 if two else 0)))
            if two:
                arrs.add(Arrow(b.get_left(), a.get_right(), buff=0.1, color=WHITE, stroke_width=10).shift(DOWN * 0.18))
            return VGroup(a, b, arrs)
        m1, m2 = mini(False), mini(True)
        m1.next_to(row, DOWN, buff=0.75).set_x(-4.0)
        m2.move_to([2.6, m1.get_y(), 0])
        q = bold("?", 120, YEL, stroke=12).move_to([(m1.get_right()[0] + m2.get_left()[0]) / 2, m1.get_y(), 0])
        self.add(m1, m2, glow(q, YEL, w=22), q, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ግጭትና ድህነት", 84)
        h2 = amb("ትስስሩ ምንድን ነው?", 70, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(LEFT, buff=0.55)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.6 - head.height / 2)
        sub = bold("CONFLICT & POVERTY", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.75).to_edge(RIGHT, buff=1.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ግጭትና ድህነት", 92, YEL, stroke=12)
        h2 = amb("ምን ያገናኛቸዋል?", 76)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.14).next_to(band, DOWN, buff=0.55).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        pic = pair(1.05, gap=1.2).next_to(head, DOWN, buff=0.9).set_x(-0.3)
        tag = bold("ONE ARROW OR TWO?", 46, WHITE, stroke=9).next_to(pic, DOWN, buff=0.8).set_x(-0.3)
        self.add(pic, head, tag, band)
