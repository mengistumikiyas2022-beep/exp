"""2017 Geography Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "ANTI-NATALIST — what was the success?"; a family with an up AND a down arrow, both white.
    The answer is NOT shown.
  * series identity in the same place every episode: full-width yellow exam band with the red "Q7" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover

The drawing helpers below (people, family, clinic, book, gift, plane …) are also used by scenes.py.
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
QNO, YEAR = 7, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_ANTI = "#2DD4BF"     # anti-natalist: policies that lower births (family planning, girls' education …)
C_PRO = "#FB923C"      # pro-natalist: policies that push births up (options A and C)
C_BIRTH = "#F472B6"    # births / fertility (children per mother)
C_MIG = "#60A5FA"      # migration (option D)
C_POP = "#FBBF24"      # population size / growth
C_PPL = "#E2E8F0"      # people
C_MOM = "#F9A8D4"      # the mother in the family icon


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


# ---------------------------------------------------------------- icons (all drawn around ORIGIN, unit-ish size)
def person(color=C_PPL, s=1.0, stroke=None):
    head = Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.2)
    body = RoundedRectangle(corner_radius=0.14, width=0.42, height=0.32, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.15)
    return VGroup(body, head).scale(s)


def child(color=C_BIRTH, s=1.0, stroke=None):
    """a small person with a relatively big head."""
    head = Circle(radius=0.13, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.13)
    body = RoundedRectangle(corner_radius=0.1, width=0.3, height=0.22, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.12)
    return VGroup(body, head).scale(s)


def family(n_kids=6, s=1.0, mom=C_MOM, kid=C_BIRTH, stroke=None, cols=None):
    """a mother (tall) and n children beside her, in one or two rows."""
    m = person(mom, 1.35, stroke=stroke)
    kids = VGroup(*[child(kid, 1.0, stroke=stroke) for _ in range(n_kids)])
    cols = cols or (n_kids if n_kids <= 4 else (n_kids + 1) // 2)
    kids.arrange_in_grid(cols=cols, buff=(0.08, 0.1))
    kids.next_to(m, RIGHT, buff=0.18).align_to(m, DOWN)
    return VGroup(m, kids).scale(s)


def clinic(s=1.0, color=WHITE, cross=C_ANTI, dark="#1E293B"):
    """a small clinic: house with a cross on the front (family planning services)."""
    wall = Rectangle(width=1.1, height=0.75, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                     ).move_to(DOWN * 0.2)
    roof = Polygon([-0.7, 0.17, 0], [0.7, 0.17, 0], [0, 0.65, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    cr = VGroup(Rectangle(width=0.12, height=0.4, fill_color=cross, fill_opacity=1, stroke_width=0),
                Rectangle(width=0.4, height=0.12, fill_color=cross, fill_opacity=1, stroke_width=0)).move_to(DOWN * 0.2)
    return VGroup(roof, wall, cr).scale(s)


def book(s=1.0, color=WHITE, dark="#1E293B"):
    left = Polygon([-0.6, -0.35, 0], [0, -0.45, 0], [0, 0.4, 0], [-0.6, 0.5, 0], fill_color=color, fill_opacity=1,
                   stroke_color=dark, stroke_width=3)
    right = left.copy().flip(UP, about_point=ORIGIN)
    lines = VGroup(*[Line([-0.48, y, 0], [-0.1, y - 0.04, 0], color=dark, stroke_width=2) for y in (0.25, 0.08, -0.09)])
    lines2 = lines.copy().flip(UP, about_point=ORIGIN)
    return VGroup(left, right, lines, lines2).scale(s)


def lock(s=1.0, color=C_PRO, dark="#1E293B"):
    shackle = Arc(radius=0.22, start_angle=0, angle=PI, color=color, stroke_width=10).move_to(UP * 0.28)
    body = RoundedRectangle(corner_radius=0.06, width=0.62, height=0.48, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3).move_to(DOWN * 0.1)
    hole = Circle(radius=0.06, fill_color=dark, fill_opacity=1, stroke_width=0).move_to(DOWN * 0.08)
    return VGroup(shackle, body, hole).scale(s)


def gift(s=1.0, color=WHITE, ribbon=C_PRO, dark="#1E293B"):
    box = Rectangle(width=0.9, height=0.65, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                    ).move_to(DOWN * 0.15)
    lid = Rectangle(width=1.0, height=0.2, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                    ).move_to(UP * 0.27)
    rb = VGroup(Rectangle(width=0.14, height=0.85, fill_color=ribbon, fill_opacity=1, stroke_width=0).move_to(UP * 0.0),
                Circle(radius=0.12, color=ribbon, stroke_width=6).move_to(UP * 0.5 + LEFT * 0.12),
                Circle(radius=0.12, color=ribbon, stroke_width=6).move_to(UP * 0.5 + RIGHT * 0.12))
    return VGroup(box, lid, rb).scale(s)


def plane(s=1.0, color=WHITE, dark="#1E293B"):
    body = RoundedRectangle(corner_radius=0.09, width=1.3, height=0.2, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=2)
    wing = Polygon([-0.1, 0.05, 0], [0.25, 0.05, 0], [-0.15, 0.55, 0], [-0.35, 0.55, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=2)
    wing2 = wing.copy().flip(RIGHT, about_point=ORIGIN)
    tail = Polygon([-0.55, 0.05, 0], [-0.4, 0.05, 0], [-0.6, 0.35, 0], [-0.68, 0.35, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=2)
    return VGroup(wing2, body, wing, tail).rotate(PI / 10).scale(s)


def updown(s=1.0, color=WHITE, stroke=14):
    """an up arrow and a down arrow side by side (the open question)."""
    up = Arrow(DOWN * 0.7, UP * 0.7, color=color, stroke_width=stroke, buff=0, max_tip_length_to_length_ratio=0.35)
    dn = Arrow(UP * 0.7, DOWN * 0.7, color=color, stroke_width=stroke, buff=0, max_tip_length_to_length_ratio=0.35)
    g = VGroup(up, dn).arrange(RIGHT, buff=0.35)
    for a in g:
        a.set_stroke(BLK, stroke + 8, background=True)
    return g.scale(s)


def opt_icon(letter):
    """neutral A–D icons: A clinic + lock · B family with a level line · C gift · D plane (none highlighted)."""
    if letter == "A":
        c = clinic(1.0)
        return VGroup(c, lock(0.6, color=WHITE).move_to(c.get_corner(DR) + LEFT * 0.05))
    if letter == "B":
        return family(3, 0.9, mom=WHITE, kid=WHITE)
    if letter == "C":
        return gift(1.0)
    return plane(1.0)


def option_tiles(side=1.7):
    tiles = VGroup()
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = opt_icon(L)
        ic.scale_to_fit_width(side * 0.58)
        if ic.height > side * 0.58:
            ic.scale_to_fit_height(side * 0.58)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def family_question(n=6):
    """a big family with an up and a down arrow — births up or down?"""
    f = family(n, 1.0, mom=WHITE, kid=WHITE, stroke=4)
    ud = updown(0.9).next_to(f, RIGHT, buff=0.4)
    return VGroup(f, ud)


# ---------------------------------------------------------------- variant A: ANTI-NATALIST = ?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#F472B6")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("ANTI-NATALIST", 96, YEL, stroke=12)
        h2 = amb("ስኬቱ ምንድነው?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        if head.width > 7.4:
            head.scale_to_fit_width(7.4)
        head.to_edge(LEFT, buff=0.55).set_y(top - 0.5 - head.height / 2)
        pic = family_question()
        pic.scale_to_fit_height(2.5)
        pic.next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        q = bold("?", 200, YEL, stroke=16).move_to([head.get_right()[0] + 1.6, top - 2.2, 0])
        self.add(pic, glow(q, YEL, w=26), q, head, band)


# ---------------------------------------------------------------- variant B: many or few?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0E7490", "#22D3EE")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ብዙ", 130, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = amb("ጥቂት?", 130, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.6)
        row.scale_to_fit_width(min(row.width, 10.0)).set_x(-0.9)
        row.set_y(top - 0.45 - row.height / 2)
        f1 = family(7, 1.0, mom=WHITE, kid=WHITE, stroke=4)
        f2 = family(2, 1.0, mom=WHITE, kid=WHITE, stroke=4)
        f1.scale_to_fit_height(1.9)
        f2.scale_to_fit_height(1.9)
        f1.next_to(row, DOWN, buff=0.5).set_x(left.get_x() - 0.3)
        f2.next_to(row, DOWN, buff=0.5).set_x(right.get_x() - 0.6)
        tag = bold("ANTI-NATALIST?", 46, YEL, stroke=8).next_to(VGroup(f1, f2), DOWN, buff=0.35).set_x(-2.3)
        self.add(f1, f2, row, tag, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ፖሊሲው", 110)
        h2 = amb("ምን አሳካ?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("ANTI-NATALIST", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.75).to_edge(RIGHT, buff=1.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#831843", "#F472B6")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("ANTI-NATALIST", 80, YEL, stroke=10)
        h2 = amb("ስኬቱ ምንድነው?", 92)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.2).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        f = family(6, 1.0, mom=WHITE, kid=WHITE, stroke=4).scale_to_fit_width(5.2)
        f.next_to(head, DOWN, buff=0.8).set_x(-0.3)
        ud = updown(1.4).next_to(f, DOWN, buff=0.6).set_x(-0.3)
        q = bold("?", 130, YEL, stroke=12).next_to(ud, RIGHT, buff=0.5)
        self.add(f, ud, glow(q, YEL, w=30), q, head, band)
