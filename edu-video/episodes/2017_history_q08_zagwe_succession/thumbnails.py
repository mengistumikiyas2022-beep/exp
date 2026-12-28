"""2017 History Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (a rock-hewn cross church seen from above, a crown, a throne, people,
a rule scroll, a priest's cross).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "what weakened the Zagwe?" — a cracked crown over the rock church; priest's cross and crown
    shown as equals, never marked. The answer is NOT shown.
  * series identity in the same place every episode: yellow exam band, red "Q8" tag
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
QNO, YEAR = 8, "2017"

# one colour per idea (scenes + thumbnails)
C_CROWN = "#FACC15"     # the crown / throne (royal power)
C_ZAGWE = "#2DD4BF"     # the Zagwe house and its unity
C_RIVAL = "#FB923C"     # rival claimants: brothers and relatives fighting over the crown
C_RULE = "#60A5FA"      # a clear succession rule (missing)
C_CHURCH = "#C084FC"    # the church / priesthood (option C)
C_NEW = "#F472B6"       # Yekuno Amlak and the new dynasty (1270)
C_ROCK = "#D9925B"      # rock-hewn churches (Lalibela)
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
def cross_shape(a, t, **kw):
    """a Greek cross: arm half-length a, arm half-width t."""
    pts = [(-t, a), (t, a), (t, t), (a, t), (a, -t), (t, -t), (t, -a), (-t, -a), (-t, -t), (-a, -t), (-a, t), (-t, t)]
    return Polygon(*[np.array([x, y, 0]) for x, y in pts], **kw)


def rock_church(s=1.0, rock=C_ROCK, pit="#3B2414", edge="#5B3A1A"):
    """a cross-shaped church cut down into the rock, seen from above: a pit with a stepped cross roof."""
    trench = Square(side_length=1.55, fill_color=pit, fill_opacity=1, stroke_color=edge, stroke_width=3)
    c1 = cross_shape(0.66, 0.24, fill_color=rock, fill_opacity=1, stroke_color=edge, stroke_width=3)
    c2 = cross_shape(0.5, 0.16, fill_color="#E8B07E", fill_opacity=1, stroke_color=edge, stroke_width=2)
    c3 = cross_shape(0.34, 0.08, fill_color="#F3CDA6", fill_opacity=1, stroke_color=edge, stroke_width=2)
    return VGroup(trench, c1, c2, c3).scale(s)


def crown(s=1.0, color=C_CROWN, dark=DARK, gem=C_BAD):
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


def crack(s=1.0, color=BLK, width=6):
    pts = [(0.05, 0.45), (-0.08, 0.2), (0.08, 0.02), (-0.06, -0.18), (0.04, -0.38)]
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [np.array([x, y, 0]) for x, y in pts]).scale(s)


def throne(s=1.0, color=C_CROWN, dark=DARK):
    back = RoundedRectangle(corner_radius=0.08, width=0.8, height=1.0, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3).move_to(UP * 0.25)
    seat = Rectangle(width=1.0, height=0.2, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to(DOWN * 0.3)
    legs = VGroup(*[Rectangle(width=0.1, height=0.35, fill_color=color, fill_opacity=1, stroke_color=dark,
                              stroke_width=2).move_to([x, -0.58, 0]) for x in (-0.4, 0.4)])
    inner = RoundedRectangle(corner_radius=0.05, width=0.5, height=0.65, fill_color=C_BAD, fill_opacity=0.8,
                             stroke_width=0).move_to(UP * 0.3)
    return VGroup(legs, back, inner, seat).scale(s)


def person(s=1.0, color="#E2E8F0", dark=DARK, stroke=0):
    head = Circle(radius=0.17, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=stroke).move_to(UP * 0.28)
    body = RoundedRectangle(corner_radius=0.16, width=0.5, height=0.48, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=stroke).move_to(DOWN * 0.15)
    return VGroup(body, head).scale(s)


def royal(s=1.0, color="#E2E8F0", crown_on=True):
    p = person(1.0, color)
    if crown_on:
        cr = crown(0.32).next_to(p[1], UP, buff=-0.04)
        p.add(cr)
        p.crown = cr
    return p.scale(s)


def scroll(s=1.0, color="#E0F2FE", edge=C_RULE, dark=DARK):
    paper = Rectangle(width=1.0, height=1.2, fill_color=color, fill_opacity=1, stroke_color=edge, stroke_width=4)
    rolls = VGroup(*[RoundedRectangle(corner_radius=0.08, width=1.2, height=0.16, fill_color=edge, fill_opacity=1,
                                      stroke_color=dark, stroke_width=2).move_to([0, y, 0]) for y in (0.62, -0.62)])
    lines = VGroup(*[DashedLine([-0.35, y, 0], [0.35, y, 0], color=DIM, stroke_width=3, dash_length=0.06)
                     for y in (0.3, 0.1, -0.1, -0.3)])
    return VGroup(paper, lines, rolls).scale(s)


def church_cross(s=1.0, color=C_CHURCH, dark=DARK):
    """an Ethiopian-style hand cross (the priesthood)."""
    loop = Circle(radius=0.32, stroke_color=color, stroke_width=10).move_to(UP * 0.28)
    arms = VGroup(*[Circle(radius=0.1, fill_color=color, fill_opacity=1, stroke_width=0).move_to(UP * 0.28 + v * 0.42)
                    for v in (UP, LEFT, RIGHT)])
    inner = cross_shape(0.22, 0.06, fill_color=color, fill_opacity=1, stroke_width=0).move_to(UP * 0.28)
    handle = Rectangle(width=0.14, height=0.55, fill_color=color, fill_opacity=1, stroke_color=dark,
                       stroke_width=2).move_to(DOWN * 0.3)
    base = Rectangle(width=0.32, height=0.14, fill_color=color, fill_opacity=1, stroke_color=dark,
                     stroke_width=2).move_to(DOWN * 0.6)
    return VGroup(loop, arms, inner, handle, base).scale(s)


def weak_crown(s=1.0, color=WHITE):
    """the hook picture: a crown with a crack, above the rock church (all plain, nothing marked)."""
    cr = crown(1.0, color=color, gem="#94A3B8")
    ck = crack(0.75, BLK, 7).move_to(cr[0]).shift(LEFT * 0.12)
    return VGroup(cr, ck).scale(s)


# ---------------------------------------------------------------- variant A: what weakened the Zagwe?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ዛጉዌን", 120, YEL, stroke=12)
        h2 = amb("ምን አዳከመው?", 96)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        head.to_edge(LEFT, buff=0.55).set_y(mid + 0.2)
        ch = rock_church(2.0).move_to([3.1, mid - 0.45, 0])
        cr = weak_crown(1.7).next_to(ch, UP, buff=0.15)
        q = bold("?", 170, YEL, stroke=14).next_to(VGroup(ch, cr), LEFT, buff=0.25)
        self.add(ch, cr, glow(q, YEL, w=26), q, head, band)


# ---------------------------------------------------------------- variant B: priests or the throne?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ካህናት", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ዙፋን?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.55)
        row.scale_to_fit_width(min(row.width, 10.0)).set_x(-0.9)
        row.set_y(top - 0.45 - row.height / 2)
        a = church_cross(1.9, color=WHITE)
        b = throne(1.7, color=WHITE)
        b[2].set_fill("#94A3B8")
        a.next_to(row, DOWN, buff=0.45).set_x(left.get_x())
        b.move_to([right.get_x() - 0.4, a.get_y(), 0])
        tag = bold("ZAGWE · 1270?", 46, YEL, stroke=8).next_to(VGroup(a, b), DOWN, buff=0.3).set_x(-2.6)
        self.add(a, b, row, tag, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ዋናው", 120)
        h2 = amb("ችግር?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(min(head.width, 5.0))
        sub = bold("ZAGWE", 64, WHITE, stroke=8)
        cr = weak_crown(1.1)
        block = VGroup(head, VGroup(sub, cr).arrange(RIGHT, buff=0.35)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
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
        h1 = amb("ዛጉዌን", 130, YEL, stroke=12)
        h2 = amb("ምን አዳከመው?", 96)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.1)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        cr = weak_crown(2.0)
        ch = rock_church(2.3)
        pic = VGroup(cr, ch).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=12).next_to(pic, RIGHT, buff=0.25)
        tag = bold("ZAGWE · LALIBELA", 52, WHITE, stroke=8).scale_to_fit_width(5.6).next_to(pic, DOWN, buff=0.5).set_x(-0.3)
        self.add(pic, glow(q, YEL, w=30), q, head, tag, band)
