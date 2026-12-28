"""2017 Geography Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (basic-needs icons, the basket, a resource mountain, a phone).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "what does poverty mean?" — the resource mountain (the trap) and a basket are shown as equals,
    both plain white, never marked. The answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q8" tag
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
QNO, YEAR = 8, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_NEED = "#2DD4BF"     # basic human needs met (the full basket)
C_GAP = "#FB923C"      # deficiency: a need that is missing
C_RES = "#FBBF24"      # natural resources (option B)
C_TECH = "#60A5FA"     # technology (option C)
C_LINE = "#F472B6"     # absolute poverty: the minimum line (cost of the basket)
C_REL = "#C084FC"      # relative poverty: compared with the society's average
C_CAUSE = "#94A3B8"    # "a cause" (why it happens) as opposed to the meaning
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
def food(s=1.0, color=C_INK, accent=C_NEED, dark=DARK):
    """a bowl of food with steam."""
    bowl = Polygon(*[np.array([0.62 * np.cos(a), 0.55 * np.sin(a) - 0.05, 0]) for a in np.linspace(PI, TAU, 24)],
                   fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    rim = Ellipse(width=1.3, height=0.22, fill_color=accent, fill_opacity=1, stroke_color=dark, stroke_width=3
                  ).move_to(UP * -0.05)
    foot = Rectangle(width=0.5, height=0.1, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2
                     ).move_to(DOWN * 0.64)
    steam = VGroup(*[FunctionGraph(lambda t, k=k: 0.06 * np.sin(9 * t + k), x_range=[0, 0.42], color=color,
                                   stroke_width=4).rotate(PI / 2, about_point=ORIGIN).move_to([x, 0.38, 0])
                     for k, x in ((0, -0.25), (1.5, 0.0), (3.0, 0.25))])
    return VGroup(steam, foot, bowl, rim).scale(s)


def water(s=1.0, color=C_INK, dark=DARK):
    """a water drop."""
    circ = [np.array([0.4 * np.cos(a), 0.4 * np.sin(a) - 0.18, 0]) for a in np.linspace(PI / 6, PI * 5 / 6 - TAU, 40)]
    drop = Polygon(np.array([0, 0.62, 0]), *circ, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    shine = Arc(radius=0.24, start_angle=PI * 0.95, angle=PI * 0.4, color=dark, stroke_width=4).move_to([-0.17, -0.12, 0])
    return VGroup(drop, shine).scale(s)


def house(s=1.0, color=C_INK, dark=DARK):
    wall = Rectangle(width=0.95, height=0.65, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to(DOWN * 0.27)
    roof = Polygon([-0.65, 0.06, 0], [0.65, 0.06, 0], [0, 0.6, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    door = Rectangle(width=0.24, height=0.36, fill_color=dark, fill_opacity=1, stroke_width=0).move_to([0, -0.42, 0])
    return VGroup(roof, wall, door).scale(s)


def shirt(s=1.0, color=C_INK, dark=DARK):
    pts = [[-0.2, 0.5], [-0.62, 0.3], [-0.78, -0.02], [-0.52, -0.12], [-0.42, 0.06], [-0.42, -0.6], [0.42, -0.6],
           [0.42, 0.06], [0.52, -0.12], [0.78, -0.02], [0.62, 0.3], [0.2, 0.5], [0, 0.34]]
    body = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1, stroke_color=dark,
                   stroke_width=3)
    return VGroup(body).scale(s)


def health(s=1.0, color=C_INK, cross=C_BAD, dark=DARK):
    box = RoundedRectangle(corner_radius=0.16, width=1.05, height=0.95, fill_color=color, fill_opacity=1,
                           stroke_color=dark, stroke_width=3)
    cr = VGroup(Rectangle(width=0.2, height=0.6, fill_color=cross, fill_opacity=1, stroke_width=0),
                Rectangle(width=0.6, height=0.2, fill_color=cross, fill_opacity=1, stroke_width=0))
    return VGroup(box, cr).scale(s)


def book(s=1.0, color=C_INK, dark=DARK):
    left = Polygon([-0.6, -0.35, 0], [0, -0.45, 0], [0, 0.4, 0], [-0.6, 0.5, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    right = left.copy().flip(UP, about_point=ORIGIN)
    lines = VGroup(*[Line([-0.48, y, 0], [-0.1, y - 0.04, 0], color=dark, stroke_width=2) for y in (0.25, 0.08, -0.09)])
    lines2 = lines.copy().flip(UP, about_point=ORIGIN)
    return VGroup(left, right, lines, lines2).scale(s)


def mountain(s=1.0, color="#A8A29E", gold=C_RES, dark=DARK, nuggets=3):
    """natural resources: a mountain with gold nuggets in it."""
    m1 = Polygon([-0.85, -0.5, 0], [-0.15, 0.55, 0], [0.55, -0.5, 0], fill_color=color, fill_opacity=1,
                 stroke_color=dark, stroke_width=3)
    m2 = Polygon([-0.05, -0.5, 0], [0.45, 0.2, 0], [0.9, -0.5, 0], fill_color=color, fill_opacity=1,
                 stroke_color=dark, stroke_width=3)
    snow = Polygon([-0.38, 0.2, 0], [-0.15, 0.55, 0], [0.08, 0.2, 0], [-0.08, 0.27, 0], [-0.22, 0.17, 0],
                   fill_color=WHITE, fill_opacity=1, stroke_width=0)
    nug = VGroup(*[RegularPolygon(6, fill_color=gold, fill_opacity=1, stroke_color=dark, stroke_width=2).scale(0.11)
                   .move_to(p) for p in [(-0.35, -0.25, 0), (0.05, -0.05, 0), (0.42, -0.3, 0), (-0.05, -0.35, 0)][:nuggets]])
    return VGroup(m1, m2, snow, nug).scale(s)


def phone(s=1.0, color=C_INK, screen=C_TECH, dark=DARK):
    body = RoundedRectangle(corner_radius=0.1, width=0.6, height=1.05, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3)
    scr = Rectangle(width=0.46, height=0.75, fill_color=screen, fill_opacity=1, stroke_width=0).shift(UP * 0.05)
    btn = Dot(DOWN * 0.42, radius=0.04, color=dark)
    return VGroup(body, scr, btn).scale(s)


def smile_house(s=1.0, color=C_INK, dark=DARK):
    """a house with a sun: a decent life (option D)."""
    h = house(0.9, color, dark)
    sun = VGroup(Circle(radius=0.16, fill_color=C_RES, fill_opacity=1, stroke_color=dark, stroke_width=2),
                 *[Line(ORIGIN, RIGHT * 0.1, color=C_RES, stroke_width=3).shift(RIGHT * 0.22).rotate(a, about_point=ORIGIN)
                   for a in np.linspace(0, TAU, 8, endpoint=False)]).move_to([0.55, 0.55, 0])
    return VGroup(h, sun).scale(s)


def basket(s=1.0, color="#D6A15E", dark="#5B3A1A"):
    """a woven basket (empty)."""
    body = Polygon([-0.9, 0.15, 0], [0.9, 0.15, 0], [0.65, -0.6, 0], [-0.65, -0.6, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=3)
    rows = VGroup(Line([-0.83, -0.08, 0], [0.83, -0.08, 0], color=dark, stroke_width=2),
                  Line([-0.75, -0.33, 0], [0.75, -0.33, 0], color=dark, stroke_width=2))
    rim = RoundedRectangle(corner_radius=0.06, width=1.95, height=0.16, fill_color=color, fill_opacity=1,
                           stroke_color=dark, stroke_width=3).move_to(UP * 0.17)
    handle = Arc(radius=0.75, start_angle=0.15, angle=PI - 0.3, color=dark, stroke_width=7).move_to(UP * 0.6)
    return VGroup(handle, body, rows, rim).scale(s)


NEEDS = [("food", "ምግብ", "food"), ("water", "ንጹሕ ውሃ", "clean water"), ("house", "መጠለያ", "shelter"),
         ("shirt", "ልብስ", "clothing"), ("health", "ጤና", "health"), ("book", "ትምህርት", "education")]
MAKERS = {"food": food, "water": water, "house": house, "shirt": shirt, "health": health, "book": book}


def need_icon(key, s=1.0, **kw):
    return MAKERS[key](s, **kw)


def full_basket(s=1.0, white=True):
    """a basket with the six needs standing in it."""
    b = basket(1.6)
    items = VGroup(*[need_icon(k, 0.42) for k, _, _ in NEEDS]).arrange_in_grid(2, 3, buff=(0.1, 0.05))
    items.move_to(b[1].get_top() + UP * 0.25)
    return VGroup(b[0], items, *b[1:]).scale(s)


def option_tiles(side=1.7):
    """neutral A–D icons: basket · mountain · phone · house with a sun (none highlighted)."""
    tiles = VGroup()
    icons = {"A": lambda: basket(0.9), "B": lambda: mountain(1.0), "C": lambda: phone(1.0), "D": lambda: smile_house(1.0)}
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = icons[L]()
        ic.scale_to_fit_width(side * 0.58)
        if ic.height > side * 0.58:
            ic.scale_to_fit_height(side * 0.58)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


# ---------------------------------------------------------------- variant A: poverty means … ?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ድህነት", 140, YEL, stroke=12)
        h2 = amb("ማለት ምን?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        head.to_edge(LEFT, buff=0.6).set_y(mid + 0.1)
        m = mountain(2.3).move_to([3.0, mid + 0.55, 0])
        q = bold("?", 190, YEL, stroke=16).next_to(m, LEFT, buff=0.15).shift(UP * 0.25)
        tag = bold("POVERTY = ?", 50, WHITE, stroke=8).next_to(m, DOWN, buff=0.35)
        self.add(m, glow(q, YEL, w=26), q, head, tag, band)


# ---------------------------------------------------------------- variant B: resources or needs?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ሀብት", 130, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ፍላጎት?", 130, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.55)
        row.scale_to_fit_width(min(row.width, 10.0)).set_x(-0.9)
        row.set_y(top - 0.45 - row.height / 2)
        m = mountain(1.85)
        b = full_basket(1.05)
        m.next_to(row, DOWN, buff=0.45).set_x(left.get_x())
        b.move_to([right.get_x() - 0.5, m.get_y(), 0])
        tag = bold("POVERTY = ?", 46, YEL, stroke=8).next_to(VGroup(m, b), DOWN, buff=0.3).set_x(-2.6)
        self.add(m, b, row, tag, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ድህነት", 120)
        h2 = amb("ምንድን ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.55 - head.height / 2)
        sub = bold("POVERTY = ?", 50, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.75).to_edge(RIGHT, buff=1.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ድህነት", 140, YEL, stroke=12)
        h2 = amb("ማለት ምን?", 100)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.12).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        if head.width > 6.2:
            head.scale_to_fit_width(6.2)
        m = mountain(1.6)
        b = full_basket(0.85)
        pic = VGroup(m, b).arrange(RIGHT, buff=1.4).next_to(head, DOWN, buff=0.9).set_x(-0.3)
        vs = amb("ወይስ", 52, YEL).move_to([(m.get_right()[0] + b.get_left()[0]) / 2, pic.get_y(), 0])
        tag = bold("POVERTY = ?", 60, WHITE, stroke=9).next_to(pic, DOWN, buff=0.8).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=12).next_to(tag, DOWN, buff=0.5)
        self.add(pic, vs, head, tag, glow(q, YEL, w=30), q, band)
