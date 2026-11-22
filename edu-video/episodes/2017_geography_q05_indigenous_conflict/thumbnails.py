"""2017 Geography Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: two villages caught in a red revenge loop — how does it stop? The answer is NOT shown
  * series identity in the same place every episode: full-width yellow exam band with the red "Q5" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover

The drawing helpers below (huts, people, elders, the sycamore, gavel, handshake, cattle, coins …) are also used by
scenes.py.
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
QNO, YEAR = 5, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_REV = "#F43F5E"      # revenge (the loop, the blows, the counter)
C_LAW = "#A78BFA"      # formal court / state law / punishment
C_EMBER = "#FB923C"    # the grudge (ቂም) that punishment leaves behind
C_TALK = "#60A5FA"     # dialogue
C_COMP = "#FBBF24"     # compensation (ካሳ)
C_RECON = "#34D399"    # reconciliation / peace
C_FAM1 = "#F9A8D4"     # left family
C_FAM2 = "#67E8F9"     # right family
C_ELDER = "#F5F5F4"    # elders (white gabi)
C_TREE, C_TREE_D = "#22A35A", "#15803D"
C_TRUNK = "#7C4A1E"
C_WALL, C_THATCH = "#B7895B", "#D6A85C"
C_GOLD_D = "#B45309"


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
def person(color=C_FAM1, s=1.0, stroke=None):
    head = Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.2)
    body = RoundedRectangle(corner_radius=0.14, width=0.42, height=0.32, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.15)
    return VGroup(body, head).scale(s)


def elder(s=1.0, stroke=None, stick_right=True):
    """an elder: white gabi (shawl) over the shoulders and a walking stick."""
    p = person(C_ELDER, 1.0, stroke=stroke)
    body = p[0]
    shawl = Polygon(body.get_corner(UL) + DOWN * 0.02, body.get_corner(UR) + DOWN * 0.02,
                    body.get_bottom() + UP * 0.04, fill_color="#D6D3D1", fill_opacity=1, stroke_width=0)
    side = RIGHT if stick_right else LEFT
    stick = Line(body.get_corner(side + UP) + side * 0.08 + UP * 0.1, body.get_corner(side + DOWN) + side * 0.08
                 + DOWN * 0.12, color="#B45309", stroke_width=5)
    p.add(shawl, stick)
    return p.scale(s)


def family(color, n=2, s=1.0, stroke=None):
    """a parent and a child (or two adults) of one family, standing on a common baseline."""
    ppl = VGroup(*[person(color, 1.0 if k == 0 else 0.78, stroke=stroke) for k in range(n)]).arrange(RIGHT, buff=0.06,
                                                                                                    aligned_edge=DOWN)
    return ppl.scale(s)


def hut(s=1.0, band=None):
    """a round tukul: mud wall, conical thatch roof, a dark door; optional coloured band (family colour)."""
    wall = Rectangle(width=1.1, height=0.62, fill_color=C_WALL, fill_opacity=1, stroke_color="#8B5E34", stroke_width=2)
    roof = Polygon([-0.72, 0, 0], [0.72, 0, 0], [0, 0.78, 0], fill_color=C_THATCH, fill_opacity=1,
                   stroke_color="#A16207", stroke_width=2).next_to(wall, UP, buff=-0.04)
    tip = Line(roof.get_top(), roof.get_top() + UP * 0.14, color="#A16207", stroke_width=4)
    door = RoundedRectangle(corner_radius=0.08, width=0.28, height=0.42, fill_color="#3F2A16", fill_opacity=1,
                            stroke_width=0).move_to(wall.get_bottom() + UP * 0.21)
    g = VGroup(wall, roof, tip, door)
    if band:
        g.add(Rectangle(width=1.1, height=0.08, fill_color=band, fill_opacity=1, stroke_width=0
                        ).move_to(wall.get_top() + DOWN * 0.1))
    return g.scale(s)


def tree(h=1.0, color=C_TREE):
    trunk = Rectangle(width=0.12 * h, height=0.38 * h, fill_color=C_TRUNK, fill_opacity=1, stroke_width=0)
    crown = VGroup(Circle(radius=0.3 * h), Circle(radius=0.24 * h).shift(LEFT * 0.2 * h + DOWN * 0.08 * h),
                   Circle(radius=0.24 * h).shift(RIGHT * 0.2 * h + DOWN * 0.08 * h))
    crown.set_fill(color, 1).set_stroke(C_TREE_D, 2)
    crown.next_to(trunk, UP, buff=-0.08 * h)
    return VGroup(trunk, crown)


def warka(w=4.0):
    """the meeting tree (a wide, spreading sycamore): short thick trunk, broad flat-topped crown. .trunk/.crown"""
    h = w * 0.55
    trunk = Polygon([-0.16 * w, 0, 0], [0.16 * w, 0, 0], [0.06 * w, 0.42 * h, 0], [-0.06 * w, 0.42 * h, 0],
                    fill_color=C_TRUNK, fill_opacity=1, stroke_width=0)
    branches = VGroup(*[Line([0, 0.38 * h, 0], [dx * w, 0.62 * h, 0], color=C_TRUNK, stroke_width=9)
                        for dx in (-0.28, -0.1, 0.12, 0.3)])
    lobes = [(-0.32, 0.66, 0.2), (-0.14, 0.78, 0.23), (0.08, 0.8, 0.24), (0.3, 0.67, 0.2), (0.0, 0.62, 0.22),
             (-0.4, 0.58, 0.13), (0.4, 0.58, 0.13)]
    crown = VGroup(*[Ellipse(width=2 * r * w * 1.25, height=2 * r * w * 0.62).move_to([x * w, y * h, 0])
                     for x, y, r in lobes])
    crown.set_fill(C_TREE, 1).set_stroke(C_TREE_D, 2)
    g = VGroup(trunk, branches, crown)
    g.move_to(ORIGIN, aligned_edge=DOWN)
    g.trunk, g.crown = VGroup(trunk, branches), crown
    return g


def gavel(s=1.0, color=WHITE, dark="#1E293B"):
    head = RoundedRectangle(corner_radius=0.08, width=1.0, height=0.42, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3)
    rings = VGroup(*[Line(UP * 0.21, DOWN * 0.21, color=dark, stroke_width=3).shift(RIGHT * dx) for dx in (-0.3, 0.3)])
    handle = RoundedRectangle(corner_radius=0.05, width=0.14, height=1.15, fill_color=color, fill_opacity=1,
                              stroke_color=dark, stroke_width=3).next_to(head, DOWN, buff=-0.02)
    hammer = VGroup(handle, head, rings).rotate(-PI / 5, about_point=handle.get_bottom())
    block = RoundedRectangle(corner_radius=0.05, width=0.9, height=0.2, fill_color=color, fill_opacity=1,
                             stroke_color=dark, stroke_width=3).next_to(hammer, DOWN, buff=0.05).shift(LEFT * 0.35)
    return VGroup(block, hammer).scale(s)


def handshake(s=1.0, c1=WHITE, c2=WHITE, dark="#1E293B"):
    """two forearms meeting from left and right, hands clasped in the middle."""
    a1 = RoundedRectangle(corner_radius=0.1, width=1.15, height=0.34, fill_color=c1, fill_opacity=1,
                          stroke_color=dark, stroke_width=3).rotate(18 * DEGREES).move_to([-0.78, -0.18, 0])
    a2 = RoundedRectangle(corner_radius=0.1, width=1.15, height=0.34, fill_color=c2, fill_opacity=1,
                          stroke_color=dark, stroke_width=3).rotate(-18 * DEGREES).move_to([0.78, -0.18, 0])
    cuff1 = Rectangle(width=0.14, height=0.4, fill_color=dark, fill_opacity=0.35, stroke_width=0
                      ).rotate(18 * DEGREES).move_to([-0.36, -0.04, 0])
    cuff2 = cuff1.copy().rotate(-36 * DEGREES).move_to([0.36, -0.04, 0])
    h1 = RoundedRectangle(corner_radius=0.16, width=0.62, height=0.44, fill_color=c1, fill_opacity=1,
                          stroke_color=dark, stroke_width=3).move_to([-0.06, 0.02, 0])
    h2 = RoundedRectangle(corner_radius=0.16, width=0.6, height=0.4, fill_color=c2, fill_opacity=1,
                          stroke_color=dark, stroke_width=3).move_to([0.1, 0.1, 0])
    fingers = VGroup(*[Line([x, 0.22, 0], [x, -0.02, 0], color=dark, stroke_width=3) for x in (-0.06, 0.08, 0.22)])
    thumb = RoundedRectangle(corner_radius=0.07, width=0.3, height=0.13, fill_color=c1, fill_opacity=1,
                             stroke_color=dark, stroke_width=3).move_to([0.02, 0.3, 0]).rotate(10 * DEGREES)
    return VGroup(a1, a2, cuff1, cuff2, h1, h2, fingers, thumb).scale(s)


def cow(s=1.0, color=C_COMP, dark="#78350F"):
    body = RoundedRectangle(corner_radius=0.16, width=1.0, height=0.5, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3)
    hump = Ellipse(width=0.3, height=0.22, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3
                   ).move_to(body.get_corner(UR) + LEFT * 0.25 + DOWN * 0.02)
    head = RoundedRectangle(corner_radius=0.1, width=0.3, height=0.36, fill_color=color, fill_opacity=1,
                            stroke_color=dark, stroke_width=3).move_to(body.get_corner(UR) + RIGHT * 0.12 + DOWN * 0.02)
    horns = VGroup(Arc(radius=0.14, start_angle=0, angle=PI * 0.6, color=dark, stroke_width=4
                       ).move_to(head.get_corner(UR) + UP * 0.06),
                   Arc(radius=0.14, start_angle=PI * 0.4, angle=PI * 0.6, color=dark, stroke_width=4
                       ).move_to(head.get_corner(UL) + UP * 0.06))
    legs = VGroup(*[Line([x, -0.22, 0], [x, -0.5, 0], color=dark, stroke_width=6) for x in (-0.36, -0.2, 0.2, 0.36)])
    tail = Line(body.get_left() + UP * 0.1, body.get_left() + LEFT * 0.12 + DOWN * 0.2, color=dark, stroke_width=4)
    return VGroup(legs, tail, body, hump, horns, head).move_to(ORIGIN).scale(s)


def coin(r=0.2, color=C_COMP, dark=C_GOLD_D):
    return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3),
                  Circle(radius=r * 0.62, stroke_color=dark, stroke_width=2))


def coin_stack(n=3, r=0.2):
    return VGroup(*[coin(r).stretch(0.45, 1).shift(UP * k * r * 0.42) for k in range(n)])


def bubble(color=C_TALK, s=1.0, tail=LEFT):
    box = RoundedRectangle(corner_radius=0.18, width=0.9, height=0.55, fill_color="#0F172A", fill_opacity=1,
                           stroke_color=color, stroke_width=4)
    sx = -1 if np.allclose(tail, LEFT) else 1
    t = Polygon([sx * 0.12, -0.27, 0], [sx * 0.32, -0.27, 0], [sx * 0.38, -0.5, 0], fill_color="#0F172A",
                fill_opacity=1, stroke_color=color, stroke_width=4)
    cover = Line([sx * 0.13, -0.27, 0], [sx * 0.31, -0.27, 0], color="#0F172A", stroke_width=6)
    dots = VGroup(*[Dot(radius=0.06, color=color) for _ in range(3)]).arrange(RIGHT, buff=0.1).move_to(box)
    return VGroup(t, box, cover, dots).scale(s)


def ember(s=1.0):
    """the grudge: a small glowing flame."""
    outer = VMobject(fill_color=C_EMBER, fill_opacity=1, stroke_width=0).set_points_smoothly(
        [[0, 0.62, 0], [0.2, 0.28, 0], [0.26, 0.02, 0], [0.12, -0.16, 0], [-0.12, -0.16, 0], [-0.26, 0.02, 0],
         [-0.16, 0.34, 0], [0, 0.62, 0]])
    inner = outer.copy().set_fill("#FDE68A").scale(0.5).shift(DOWN * 0.08)
    return VGroup(outer, inner).scale(s)


def bowl(s=1.0):
    """a shared meal: a mesob-like basket with food, steam rising."""
    base = Polygon([-0.2, -0.32, 0], [0.2, -0.32, 0], [0.32, 0, 0], [-0.32, 0, 0], fill_color="#B45309",
                   fill_opacity=1, stroke_color="#78350F", stroke_width=3)
    dish = Ellipse(width=1.0, height=0.26, fill_color="#D6A85C", fill_opacity=1, stroke_color="#78350F",
                   stroke_width=3).move_to(UP * 0.04)
    food = VGroup(*[Circle(radius=0.08, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, 0.1, 0])
                    for x, c in ((-0.22, "#B91C1C"), (0.0, "#65A30D"), (0.22, "#CA8A04"))])
    steam = VGroup(*[ParametricFunction(lambda t, x=x: np.array([x + 0.05 * np.sin(8 * t), 0.25 + t, 0]),
                                        t_range=[0, 0.35], color="#E5E7EB", stroke_width=3, stroke_opacity=0.7)
                     for x in (-0.15, 0.05, 0.25)])
    return VGroup(base, dish, food, steam).scale(s)


def state_building(s=1.0, color=WHITE, dark="#1E293B"):
    base = Rectangle(width=1.5, height=0.16, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=3)
    cols = VGroup(*[Rectangle(width=0.14, height=0.75, fill_color=color, fill_opacity=1, stroke_color=dark,
                              stroke_width=2) for _ in range(4)]).arrange(RIGHT, buff=0.22).next_to(base, UP, buff=0)
    ped = Polygon([-0.85, 0, 0], [0.85, 0, 0], [0, 0.42, 0], fill_color=color, fill_opacity=1, stroke_color=dark,
                  stroke_width=3).next_to(cols, UP, buff=0)
    return VGroup(base, cols, ped).scale(s)


def law_book(s=1.0, color=WHITE, dark="#1E293B"):
    cover = RoundedRectangle(corner_radius=0.06, width=0.9, height=1.15, fill_color=color, fill_opacity=1,
                             stroke_color=dark, stroke_width=3)
    spine = Rectangle(width=0.12, height=1.15, fill_color=dark, fill_opacity=0.5, stroke_width=0
                      ).align_to(cover, LEFT)
    sym = Text("§", font=LAT, font_size=52, color=dark, weight=BOLD).move_to(cover).shift(RIGHT * 0.05)
    return VGroup(cover, spine, sym).scale(s)


def loop_arrows(rx=1.6, ry=0.55, color=C_REV, n=4, gap=0.35, w=9, phase=0.0, tip=0.2):
    """a static picture of the revenge loop: n arcs chasing each other round an ellipse (thumbnails)."""
    g = VGroup()
    for k in range(n):
        a0 = phase + k * TAU / n
        a1 = a0 + TAU / n - gap
        arc = ParametricFunction(lambda t: np.array([rx * np.cos(t), ry * np.sin(t), 0]), t_range=[a0, a1],
                                 color=color, stroke_width=w)
        d = np.array([-rx * np.sin(a1), ry * np.cos(a1), 0])
        ang = np.arctan2(d[1], d[0])
        head = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(tip).rotate(ang - PI / 2)
        head.move_to(arc.get_end() + d / np.linalg.norm(d) * tip * 0.35)
        g.add(VGroup(arc, head))
    return g


def villages(w=6.0, s=1.0, stroke=None):
    """two huts with their families facing each other, w apart (centre to centre)."""
    h1 = hut(1.0, band=C_FAM1)
    h2 = hut(1.0, band=C_FAM2)
    f1 = family(C_FAM1, stroke=stroke)
    f2 = family(C_FAM2, stroke=stroke)
    left = VGroup(h1, f1.next_to(h1, RIGHT, buff=0.12).align_to(h1, DOWN))
    right = VGroup(f2.next_to(h2, LEFT, buff=0.12).align_to(h2, DOWN), h2)
    left.move_to(LEFT * w / 2, aligned_edge=DOWN)
    right.move_to(RIGHT * w / 2, aligned_edge=DOWN)
    right.align_to(left, DOWN)
    return VGroup(left, right).scale(s)


def feud_picture(stroke=4):
    """two villages, a red revenge loop spinning between them, a big '?' above (no answer shown)."""
    v = villages(4.1, 1.0, stroke=stroke)
    lp = loop_arrows(1.5, 1.05, w=13, tip=0.26, gap=0.45)
    lp.move_to([v.get_x(), v.get_bottom()[1] + 0.25 + 1.05, 0])
    return VGroup(v, lp)


def opt_icon(letter):
    """neutral A–D icons: A law book · B state building · C gavel · D handshake + coin (none highlighted)."""
    if letter == "A":
        return law_book(1.0)
    if letter == "B":
        return state_building(1.0)
    if letter == "C":
        return gavel(0.9)
    return VGroup(handshake(0.8), coin(0.2).shift(DOWN * 0.55 + RIGHT * 0.6))


def option_tiles(side=1.7):
    tiles = VGroup()
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = opt_icon(L)
        ic.scale_to_fit_width(side * 0.6)
        if ic.height > side * 0.6:
            ic.scale_to_fit_height(side * 0.6)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


# ---------------------------------------------------------------- variant A: how does the revenge stop?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("በቀሉ", 120)
        h2 = amb("እንዴት ቆመ?", 112, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 5.8:
            head.scale_to_fit_width(5.8)
        head.to_edge(LEFT, buff=0.55).set_y(top - 0.45 - head.height / 2)
        sub = bold("REVENGE → PEACE?", 46, WHITE, stroke=9).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        if sub.width > 5.8:
            sub.scale_to_fit_width(5.8)
        pic = feud_picture()
        pic.scale_to_fit_width(8.2).move_to([-6.3, -config.frame_height / 2 + 0.35, 0], aligned_edge=DL)
        q = bold("?", 210, YEL, stroke=16).move_to([4.4, top - 1.6, 0])
        sub.scale_to_fit_width(min(sub.width, 4.4)).next_to(q, DOWN, buff=0.3).set_x(4.2)
        self.add(pic, glow(q, YEL, w=30), q, head, sub, band)


# ---------------------------------------------------------------- variant B: punishment or reconciliation?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ቅጣት", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = amb("እርቅ?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.6)
        row.scale_to_fit_width(min(row.width, 11.0)).set_x(-0.3)
        row.set_y(top - 0.45 - row.height / 2)
        g1 = gavel(1.25).next_to(row, DOWN, buff=0.45).set_x(left.get_x())
        g2 = handshake(1.25).next_to(row, DOWN, buff=0.55).set_x(right.get_x())
        q = bold("?", 200, YEL, stroke=14).move_to((g1.get_center() + g2.get_center()) / 2)
        self.add(g1, g2, glow(q, YEL, w=30), q, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ሰላም", 124)
        h2 = amb("በምን?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("INDIGENOUS WAYS?", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7F1D1D", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("በቀሉ", 116)
        h2 = amb("እንዴት ቆመ?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        pic = feud_picture().scale_to_fit_width(6.4).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=12).move_to(pic[1].get_center() + UP * 0.05)
        topic = bold("REVENGE → PEACE?", 60, WHITE, stroke=8).scale_to_fit_width(5.6).next_to(pic, DOWN, buff=0.7
                                                                                             ).set_x(-0.3)
        self.add(pic, glow(q, YEL, w=30), q, head, topic, band)
