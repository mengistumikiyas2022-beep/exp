"""2017 History Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (crown, king, people, a gult scroll, a church, a tukul hut, a rist field,
a wheat sheaf, coins, a salary bag, the growing kingdom shape).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "why gult?" — a crown handing out a scroll over a kingdom shape; production (wheat) and tribute
    (coins) shown as equals, never marked. The answer is NOT shown.
  * series identity in the same place every episode: yellow exam band, red "Q9" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes (no copied artwork).

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, DIM  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR = 9, "2017"

# one colour per idea (scenes + thumbnails)
C_KING = "#FACC15"      # the king / crown (royal power)
C_LAND = "#2DD4BF"      # the kingdom's territory (growing map)
C_GULT = "#FB923C"      # gult: the right to collect tribute (scrolls, gult holders, tribute coins)
C_RIST = "#84CC16"      # rist: the peasant's hereditary land (fields, farmers)
C_SERV = "#60A5FA"      # service back to the king: governing, troops, loyalty / control lines
C_CHURCH = "#C084FC"    # church / monastery as gult holder
C_PROD = "#F472B6"      # "more production" (option C, the trap)
C_COIN = "#FDE047"      # tribute coins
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
    l2 = Text("ታሪክ · HISTORY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- drawings (around ORIGIN, about 1 unit tall)
def crown(s=1.0, color=C_KING, dark=DARK, gem=C_BAD):
    pts = [(-0.6, -0.3), (-0.6, 0.25), (-0.33, 0.0), (0, 0.42), (0.33, 0.0), (0.6, 0.25), (0.6, -0.3)]
    body = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1, stroke_color=dark,
                   stroke_width=3)
    band = Rectangle(width=1.2, height=0.16, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to(DOWN * 0.3)
    tips = VGroup(*[Circle(radius=0.06, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2)
                    .move_to([x, y + 0.06, 0]) for x, y in ((-0.6, 0.25), (0, 0.42), (0.6, 0.25))])
    gems = VGroup(*[Circle(radius=0.05, fill_color=gem, fill_opacity=1, stroke_width=0).move_to([x, -0.3, 0])
                    for x in (-0.3, 0, 0.3)])
    return VGroup(body, band, tips, gems).scale(s)


def person(s=1.0, color="#E2E8F0", dark=DARK, stroke=0):
    head = Circle(radius=0.17, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=stroke).move_to(UP * 0.28)
    body = RoundedRectangle(corner_radius=0.16, width=0.5, height=0.48, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=stroke).move_to(DOWN * 0.15)
    return VGroup(body, head).scale(s)


def royal(s=1.0, color=C_KING):
    p = person(1.0, color)
    cr = crown(0.32).next_to(p[1], UP, buff=-0.04)
    p.add(cr)
    return p.scale(s)


def soldier(s=1.0, color=C_GULT, dark=DARK):
    """a person with a spear and a round shield."""
    p = person(1.0, color)
    spear = VGroup(Line([0.38, -0.45, 0], [0.38, 0.62, 0], color="#CBD5E1", stroke_width=4),
                   Triangle(fill_color="#CBD5E1", fill_opacity=1, stroke_width=0).scale(0.07).move_to([0.38, 0.66, 0]))
    shield = Circle(radius=0.17, fill_color="#92400E", fill_opacity=1, stroke_color=dark, stroke_width=2
                    ).move_to([-0.27, -0.12, 0])
    return VGroup(spear, p, shield).scale(s)


def scroll(s=1.0, color="#FFEDD5", edge=C_GULT, dark=DARK, text="ጉልት"):
    """the gult grant: a rolled-out document with a seal."""
    paper = Rectangle(width=1.0, height=1.2, fill_color=color, fill_opacity=1, stroke_color=edge, stroke_width=4)
    rolls = VGroup(*[RoundedRectangle(corner_radius=0.08, width=1.2, height=0.16, fill_color=edge, fill_opacity=1,
                                      stroke_color=dark, stroke_width=2).move_to([0, y, 0]) for y in (0.62, -0.62)])
    parts = [paper]
    if text:
        t = Text(text, font=AM_FONT, font_size=30, color="#7C2D12", weight=BOLD)
        t.scale_to_fit_width(min(t.width, 0.8)).move_to(UP * 0.16)
        parts.append(t)
    seal = Circle(radius=0.12, fill_color=C_BAD, fill_opacity=1, stroke_color=dark, stroke_width=2).move_to(DOWN * 0.3)
    parts += [seal, rolls]
    return VGroup(*parts).scale(s)


def church(s=1.0, color=C_CHURCH, dark=DARK):
    """a small church: square body, dome roof, cross on top."""
    body = Rectangle(width=0.8, height=0.55, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to(DOWN * 0.22)
    door = RoundedRectangle(corner_radius=0.08, width=0.2, height=0.3, fill_color=DARK, fill_opacity=1,
                            stroke_width=0).align_to(body, DOWN)
    roof = Polygon([-0.5, 0.05, 0], [0.0, 0.42, 0], [0.5, 0.05, 0], fill_color=color, fill_opacity=1, stroke_color=dark,
                   stroke_width=3)
    cross = VGroup(Line([0, 0.42, 0], [0, 0.66, 0], color=color, stroke_width=5),
                   Line([-0.08, 0.57, 0], [0.08, 0.57, 0], color=color, stroke_width=5))
    return VGroup(body, door, roof, cross).scale(s)


def hut(s=1.0, wall="#D6B48A", roof="#8B5E34", dark="#3B2414"):
    """a round tukul: wall with a door, conical thatched roof."""
    w = Rectangle(width=0.7, height=0.42, fill_color=wall, fill_opacity=1, stroke_color=dark, stroke_width=2
                  ).move_to(DOWN * 0.24)
    door = Rectangle(width=0.16, height=0.26, fill_color=dark, fill_opacity=1, stroke_width=0).align_to(w, DOWN)
    r = Polygon([-0.46, -0.03, 0], [0, 0.45, 0], [0.46, -0.03, 0], fill_color=roof, fill_opacity=1, stroke_color=dark,
                stroke_width=2)
    tip = Line([0, 0.45, 0], [0, 0.56, 0], color=dark, stroke_width=3)
    return VGroup(w, door, r, tip).scale(s)


def field(s=1.0, color=C_RIST, w=2.0, h=0.8):
    """a ploughed field (rist land) seen at an angle: a parallelogram with furrows."""
    pts = [(-w / 2, -h / 2), (w / 2 - 0.25, -h / 2), (w / 2, h / 2), (-w / 2 + 0.25, h / 2)]
    base = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color="#3F6212", fill_opacity=1, stroke_color=color,
                   stroke_width=3)
    rows = VGroup()
    for k in range(1, 5):
        y = -h / 2 + k * h / 5
        x0 = -w / 2 + 0.25 * (k / 5)
        x1 = w / 2 - 0.25 + 0.25 * (k / 5)
        rows.add(Line([x0 + 0.05, y, 0], [x1 - 0.05, y, 0], color=color, stroke_width=3))
    return VGroup(base, rows).scale(s)


def wheat(s=1.0, color="#FBBF24", dark="#92400E"):
    """a sheaf of grain (production)."""
    stalks = VGroup(*[Line([0, -0.5, 0], [x, 0.2, 0], color=dark, stroke_width=4) for x in (-0.22, 0, 0.22)])
    heads = VGroup(*[Ellipse(width=0.16, height=0.38, fill_color=color, fill_opacity=1, stroke_color=dark,
                             stroke_width=2).move_to([x, 0.34, 0]).rotate(-x * 1.2) for x in (-0.24, 0, 0.24)])
    tie = Rectangle(width=0.22, height=0.08, fill_color=dark, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.2)
    return VGroup(stalks, heads, tie).scale(s)


def coin(s=1.0, color=C_COIN, dark="#854D0E"):
    c = Circle(radius=0.2, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    inner = Circle(radius=0.12, stroke_color=dark, stroke_width=2)
    return VGroup(c, inner).scale(s)


def coins(s=1.0):
    """a small stack of coins (tribute)."""
    st = VGroup(*[Ellipse(width=0.5, height=0.16, fill_color=C_COIN, fill_opacity=1, stroke_color="#854D0E",
                          stroke_width=2).move_to([0, -0.3 + 0.1 * k, 0]) for k in range(4)])
    top = coin(0.8).move_to([0.32, 0.18, 0])
    return VGroup(st, top).scale(s)


def salary_bag(s=1.0, color="#A16207", dark="#3B2414"):
    """a money bag (salaries the kingdom could not pay)."""
    bag = Circle(radius=0.38, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3).move_to(DOWN * 0.1)
    neck = Polygon([-0.14, 0.24, 0], [0.14, 0.24, 0], [0.22, 0.44, 0], [-0.22, 0.44, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=3)
    tie = Line([-0.16, 0.27, 0], [0.16, 0.27, 0], color=dark, stroke_width=4)
    sign = Text("ብር", font=AM_FONT, font_size=24, color=C_COIN, weight=BOLD).move_to(bag).shift(DOWN * 0.02)
    return VGroup(bag, neck, tie, sign).scale(s)


# the kingdom outline: an original, schematic shape (not a historical map), unit size about 2 wide
_KR = [1.0, 0.92, 1.05, 0.88, 0.97, 1.1, 0.9, 1.0, 0.86, 1.04, 0.95, 0.9]


def kingdom_shape(s=1.0, color=C_LAND, fill_op=0.28, sw=4):
    n = len(_KR)
    pts = []
    for k in range(n):
        a = TAU * k / n
        pts.append(np.array([_KR[k] * 1.15 * np.cos(a), _KR[k] * 0.9 * np.sin(a), 0]))
    m = VMobject(stroke_color=color, stroke_width=sw, fill_color=color, fill_opacity=fill_op)
    m.set_points_smoothly(pts + [pts[0]])
    return m.scale(s)


def gult_emblem(s=1.0, deep=False):
    """the hook / thumbnail picture: the king's crown above a gult scroll over the kingdom shape."""
    k = kingdom_shape(1.25, fill_op=0.35)
    if deep:   # thumbnails: a solid dark-teal land so it reads on a bright background
        k.set_fill("#134E4A", opacity=0.9).set_stroke(BLK, width=7)
    sc = scroll(0.9).move_to(k).shift(DOWN * 0.05)
    cr = crown(0.85).next_to(sc, UP, buff=0.12)
    return VGroup(k, sc, cr).scale(s)


# ---------------------------------------------------------------- variant A: why gult?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ጉልት", 140, YEL, stroke=12)
        h2 = amb("ለምን?", 110)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0)
        head.to_edge(LEFT, buff=0.7).set_y(mid + 0.1)
        em = gult_emblem(1.0, deep=True)
        em.scale_to_fit_height(top - (-config.frame_height / 2) - 1.15).move_to([2.3, mid + 0.25, 0])
        q = bold("?", 170, YEL, stroke=14).next_to(em, LEFT, buff=0.0).shift(UP * 0.5)
        self.add(em, glow(q, YEL, w=26), q, head, band)


# ---------------------------------------------------------------- variant B: production or tribute?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ምርት", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ግብር?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.55)
        row.scale_to_fit_width(min(row.width, 10.0)).set_x(-0.9)
        row.set_y(top - 0.45 - row.height / 2)
        a = wheat(2.7)
        b = coins(2.9)
        a.next_to(row, DOWN, buff=0.4).set_x(left.get_x())
        b.move_to([right.get_x() - 0.3, a.get_y(), 0])
        tag = bold("GULT · 1270+", 46, YEL, stroke=8).next_to(VGroup(a, b), DOWN, buff=0.3).set_x(-2.6)
        self.add(a, b, row, tag, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ጉልት", 120)
        h2 = amb("ለምን?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(min(head.width, 5.0))
        sub = bold("GULT", 64, WHITE, stroke=8)
        sc = scroll(1.0)
        block = VGroup(head, VGroup(sub, sc).arrange(RIGHT, buff=0.35)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        block.scale_to_fit_height(min(block.height, top + config.frame_height / 2 - 0.8))
        block.to_edge(LEFT, buff=0.7).set_y((top - config.frame_height / 2) / 2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # keep the bottom-right ~20 % x 16 % clear: YouTube stamps the video length there
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, block, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ጉልት", 150, YEL, stroke=12)
        h2 = amb("ለምን?", 110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.1)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        em = gult_emblem(1.75, deep=True).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=12).next_to(em, RIGHT, buff=-0.1).shift(UP * 0.6)
        tag = bold("GULT · RIST", 52, WHITE, stroke=8).scale_to_fit_width(4.6).next_to(em, DOWN, buff=0.45).set_x(-0.3)
        self.add(em, glow(q, YEL, w=30), q, head, tag, band)
