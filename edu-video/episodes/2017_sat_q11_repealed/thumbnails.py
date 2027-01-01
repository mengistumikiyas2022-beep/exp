"""2017 SAT Q11 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (a law document with a seal, pen, approval stamp, renew arrow,
"call back" U-turn arrow, a shout bubble, facility doors with person signs, a person).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: REPEALED ≈ ? beside a law document with a renew arrow AND a cross, both white, and a big
    yellow ? — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q11" tag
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
QNO, YEAR, TOPIC = 11, "2017", "synonym: repealed"
FUCH = "#E879F9"       # REPEALED
PAPER = "#F8FAFC"
INKC = "#E5E7EB"
SEAL = "#DC2626"
WOOD = "#92400E"


# =============================================================== drawings (shared with scenes.py)
def law_doc(s=1.0, title="LAW", seal=SEAL):
    """a sheet of paper with a title, text lines and a round seal. .paper / .seal / .head for later recolouring."""
    paper = RoundedRectangle(corner_radius=0.08, width=1.3, height=1.7, fill_color=PAPER, fill_opacity=1,
                             stroke_color="#334155", stroke_width=3)
    head = Text(title, font=LAT, font_size=26, color="#1E293B", weight=HEAVY).move_to(paper.get_top() + DOWN * 0.27)
    lines = VGroup(*[Line([-0.42, 0, 0], [0.42 - 0.18 * (k == 3), 0, 0], stroke_color="#94A3B8", stroke_width=4)
                     for k in range(4)]).arrange(DOWN, buff=0.17, aligned_edge=LEFT).move_to(paper.get_center()
                                                                                             + DOWN * 0.05)
    ring = Circle(radius=0.17, fill_color=seal, fill_opacity=1, stroke_color="#7F1D1D", stroke_width=2)
    star = Star(5, outer_radius=0.1, inner_radius=0.045, fill_color=YEL, fill_opacity=1, stroke_width=0)
    sl = VGroup(ring, star).move_to(paper.get_corner(DR) + UL * 0.3)
    g = VGroup(paper, head, lines, sl).scale(s)
    g.paper, g.head, g.lines, g.seal = paper, head, lines, sl
    return g


def pen_icon(s=1.0, color="#60A5FA"):
    body = RoundedRectangle(corner_radius=0.05, width=0.2, height=0.9, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=2)
    nib = Polygon([-0.1, -0.45, 0], [0.1, -0.45, 0], [0, -0.68, 0], fill_color=INKC, fill_opacity=1,
                  stroke_color=INKC, stroke_width=2)
    cap = Rectangle(width=0.2, height=0.14, fill_color="#1E293B", fill_opacity=1, stroke_width=0).move_to([0, 0.38, 0])
    squig = VMobject(stroke_color=color, stroke_width=4).set_points_smoothly(
        [[0.1, -0.78, 0], [0.32, -0.66, 0], [0.5, -0.8, 0], [0.7, -0.66, 0]])
    return VGroup(VGroup(body, cap, nib).rotate(-0.5), squig.shift(LEFT * 0.05)).scale(s)


def stamp_icon(s=1.0, color="#FBBF24"):
    knob = Circle(radius=0.16, fill_color=color, fill_opacity=1, stroke_color=INKC, stroke_width=2).move_to([0, 0.42, 0])
    stem = Rectangle(width=0.14, height=0.3, fill_color=color, fill_opacity=1, stroke_color=INKC,
                     stroke_width=2).move_to([0, 0.14, 0])
    base = RoundedRectangle(corner_radius=0.05, width=0.7, height=0.18, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=2).move_to([0, -0.06, 0])
    tick = VMobject(stroke_color=color, stroke_width=6).set_points_as_corners(
        [[-0.2, -0.38, 0], [-0.05, -0.52, 0], [0.24, -0.26, 0]])
    return VGroup(knob, stem, base, tick).scale(s)


def renew_icon(s=1.0, color="#34D399"):
    """a circular 'again' arrow."""
    arc = Arc(radius=0.42, start_angle=PI * 0.6, angle=-PI * 1.65, stroke_color=color, stroke_width=7)
    arc.add_tip(tip_length=0.2, tip_width=0.22)
    arc.get_tip().set_fill(color, 1).set_stroke(color, 1)
    return VGroup(arc).scale(s)


def back_icon(s=1.0, color="#38BDF8"):
    """a U-turn arrow: go forward, come back (RE = back)."""
    top = Line([-0.55, 0.3, 0], [0.35, 0.3, 0], stroke_color=color, stroke_width=7)
    turn = Arc(radius=0.3, start_angle=PI / 2, angle=-PI, stroke_color=color, stroke_width=7).move_arc_center_to(
        [0.35, 0.0, 0])
    bot = Arrow([0.38, -0.3, 0], [-0.62, -0.3, 0], buff=0, color=color, stroke_width=7,
                max_tip_length_to_length_ratio=0.3)
    return VGroup(top, turn, bot).scale(s)


def call_icon(s=1.0, color="#FBBF24"):
    """a speech bubble with sound waves: PEAL = call (as in appeal)."""
    box = RoundedRectangle(corner_radius=0.2, width=0.9, height=0.62, fill_color=color, fill_opacity=0.25,
                           stroke_color=color, stroke_width=5)
    tail = Polygon([-0.25, -0.3, 0], [-0.02, -0.3, 0], [-0.32, -0.55, 0], fill_color=color, fill_opacity=0.25,
                   stroke_color=color, stroke_width=5)
    dots = VGroup(*[Dot(radius=0.06, color=color) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to(box)
    waves = VGroup(*[Arc(radius=0.18 + 0.15 * k, start_angle=-PI / 4, angle=PI / 2, stroke_color=color,
                         stroke_width=5).move_arc_center_to([0.42, 0, 0]) for k in range(3)]).shift(RIGHT * 0.05)
    return VGroup(box, tail, dots, waves).scale(s)


def person_sign(color, s=1.0):
    head = Circle(radius=0.11, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 0.2, 0])
    body = RoundedRectangle(corner_radius=0.08, width=0.26, height=0.3, fill_color=color, fill_opacity=1,
                            stroke_width=0).move_to([0, -0.08, 0])
    return VGroup(head, body).scale(s)


def door(s=1.0, signs=("#FB923C",), w=1.0):
    """a facility door with a sign plate above it showing who may enter (coloured person icons)."""
    frame = Rectangle(width=w, height=1.7, fill_color="#7C4A1E", fill_opacity=1, stroke_color=INKC, stroke_width=3)
    panel = Rectangle(width=w - 0.3, height=0.6, stroke_color="#A16207", stroke_width=2).move_to(
        frame.get_center() + UP * 0.35)
    knob = Dot(frame.get_right() + LEFT * 0.16 + DOWN * 0.1, radius=0.05, color=YEL)
    icons = VGroup(*[person_sign(c, 0.9) for c in signs]).arrange(RIGHT, buff=0.08)
    plate = RoundedRectangle(corner_radius=0.06, width=max(0.6, icons.width + 0.25), height=0.5, fill_color="#F1F5F9",
                             fill_opacity=1, stroke_color=INKC, stroke_width=2).next_to(frame, UP, buff=0.1)
    icons.move_to(plate)
    g = VGroup(frame, panel, knob, plate, icons).scale(s)
    g.frame = frame
    return g


def person(s=1.0, color="#93C5FD"):
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.8, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, -0.35, 0])
    head = Circle(radius=0.27, fill_color="#C08A5B", fill_opacity=1, stroke_color=INKC, stroke_width=3).move_to([0, 0.35, 0])
    return VGroup(body, head).scale(s)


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


def law_mystery(s=1.0):
    """a law document on a dark plate between a white renew arrow and a white cross, and a big yellow ? —
    kept or ended? (no option, no verdict)."""
    plate = Circle(radius=1.45, fill_color=BLK, fill_opacity=0.55, stroke_color=WHITE, stroke_width=6)
    doc = outlined(law_doc(0.95), 3).move_to(plate.get_center())
    ren = renew_icon(0.75, WHITE).next_to(doc, LEFT, buff=0.12).shift(UP * 0.35)
    cross = VGroup(Line(UL * 0.24, DR * 0.24, stroke_width=11, color=WHITE),
                   Line(UR * 0.24, DL * 0.24, stroke_width=11, color=WHITE)).next_to(doc, RIGHT, buff=0.18
                                                                                      ).shift(DOWN * 0.35)
    q = bold("?", 150, YEL, stroke=12).move_to(plate.get_corner(UR) + LEFT * 0.1 + DOWN * 0.05)
    grp = VGroup(plate, doc, ren, cross, q).scale(s)
    grp.q = q
    return grp


# ---------------------------------------------------------------- variant A: REPEALED — the synonym?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("REPEALED", 124, YEL, stroke=13)
        h1.scale_to_fit_width(min(h1.width, 7.6))
        h2 = amb("ተመሳሳዩ?", 150)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.5 - head.height / 2)
        sub = bold("SYNONYM · closest in meaning", 38, WHITE, stroke=8).next_to(head, DOWN, buff=0.4,
                                                                               aligned_edge=LEFT)
        a = law_mystery(1.3).to_edge(RIGHT, buff=0.5)
        a.set_y(top - 0.35 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: cancelled or renewed?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("CANCELLED", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("RENEWED?", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.0)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = law_mystery(0.85).to_edge(LEFT, buff=0.8)
        a.set_y(-config.frame_height / 2 + 0.35 + a.height / 2)
        word = bold("REPEALED ≈ ?", 80, YEL, stroke=11).next_to(a, RIGHT, buff=0.5)
        word.set_y(a.get_y() + 0.65)
        self.add(a, glow(word, YEL, w=26), word, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#134E4A", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("REPEALED ≈ ?  (synonym)", 36, "#FDE68A", stroke=8).next_to(head, DOWN, buff=0.35,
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
        background(self, "#7C2D12", "#DB2777")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("REPEALED", 120, YEL, stroke=12)
        h2 = amb("ተመሳሳዩ?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = law_mystery(1.25).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("SYNONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
