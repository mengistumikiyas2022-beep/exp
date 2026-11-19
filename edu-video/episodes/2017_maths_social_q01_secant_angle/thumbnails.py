"""2017 Maths (Social) Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2018 ማትሪክ · ፊዚክስ" pill top-left, "Q1" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, C_VX  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 1, "2017", "angle between two secants"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"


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
    vign = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0).set_fill(BLK, 0)
    scene.add(bg, rays, vign)


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def series_tag():
    return VGroup(pill(f"{YEAR} ማትሪክ · ሒሳብ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_card(width=6.2):
    """white exam-paper snippet with the exact option C text; 'uniform' circled in red."""
    head = Text("C", font=LAT, font_size=44, color="#5B21B6", weight=HEAVY)
    l1 = Text("Its acceleration stays", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2a = Text("uniform", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2b = Text("throughout its motion", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2 = VGroup(l2a, l2b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
    body = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    row = VGroup(head, body).arrange(RIGHT, buff=0.35)
    paper = RoundedRectangle(corner_radius=0.12, width=row.width + 0.7, height=row.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    row.move_to(paper)
    ring = Ellipse(width=l2a.width + 0.55, height=l2a.height + 0.5, color=C_BAD, stroke_width=9).move_to(l2a)
    ring.rotate(-6 * DEGREES)
    card = VGroup(paper, row, ring)
    return card.scale_to_fit_width(width), ring


def arrow_to(start, end, color=C_BAD):
    a = CurvedArrow(start, end, angle=-0.6, color=color, stroke_width=14, tip_length=0.42)
    return VGroup(a.copy().set_stroke(BLK, 24), a)


def car(color=C_VX, s=1.0):
    body = RoundedRectangle(corner_radius=0.12, width=1.3, height=0.4, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    cab = RoundedRectangle(corner_radius=0.12, width=0.7, height=0.32, fill_color=color, fill_opacity=1,
                           stroke_color=BLK, stroke_width=5).next_to(body, UP, buff=-0.05).shift(LEFT * 0.1)
    win = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.17, fill_color="#0B1020", fill_opacity=0.9,
                           stroke_width=0).move_to(cab).shift(DOWN * 0.02)
    wh = VGroup(*[Circle(radius=0.15, fill_color="#111", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
                  .move_to(body.get_bottom() + RIGHT * d) for d in (-0.4, 0.4)])
    return VGroup(cab, body, win, wh).scale(s)


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2s = Text(SUBJ, font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    l2t = pill(SUBJ_TAG, 20, fg=WHITE, bgc="#5B21B6", font=LAT)
    l2 = VGroup(l2s, l2t).arrange(RIGHT, buff=0.15)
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


C_SEC, C_A, C_CD, C_BE = "#38BDF8", YEL, "#F472B6", "#4ADE80"
DEG = PI / 180
ANG = dict(B=150, X=180, E=210, D=-80, C=80)


def unit(a):
    return np.array([np.cos(a * DEG), np.sin(a * DEG), 0])


def figure(r=2.0, labels=True, angles=True):
    """the exam figure: two secants from A, chord BD, unknown arc BXE glowing with a '?'."""
    b, c = unit(ANG["B"]), unit(ANG["C"])
    ax = b[0] - b[1] / ((c[1] - b[1]) / (c[0] - b[0]))
    P = {k: r * unit(a) for k, a in ANG.items()}
    P["A"] = r * np.array([ax, 0, 0])
    circ = Circle(radius=r, color=WHITE, stroke_width=9)
    circ_o = circ.copy().set_stroke(BLK, 17)
    lines = VGroup(*[Line(P[p], P[q], color=col, stroke_width=9) for p, q, col in
                     (("A", "C", C_SEC), ("A", "D", C_SEC), ("B", "D", "#C4B5FD"))])
    lines_o = VGroup(*[l.copy().set_stroke(BLK, 17) for l in lines])
    arc = Arc(radius=r, start_angle=ANG["B"] * DEG, angle=60 * DEG, color=C_BE, stroke_width=20)
    arc_o = arc.copy().set_stroke(BLK, 30)
    g = VGroup(circ_o, lines_o, circ, lines, arc_o, arc)
    g.add(*[Dot(P[k], radius=0.09, color=WHITE).set_stroke(BLK, 3) for k in "ABCDE"])
    if labels:
        off = dict(A=LEFT * 0.42, B=UL * 0.4, C=UR * 0.38, D=DR * 0.38, E=DL * 0.4)
        for k in "ABCDE":
            g.add(bold(k, 40, WHITE, stroke=8).move_to(P[k] + off[k]))
    if angles:
        aA = Angle(Line(P["A"], P["D"]), Line(P["A"], P["C"]), radius=0.25 + 0.3 * r, color=YEL, stroke_width=8)
        tA = MathTex(r"50^\circ", font_size=50, color=YEL).set_stroke(BLK, 8, background=True).move_to(P["A"] + RIGHT * (0.9 + 0.32 * r))
        g.add(aA)
        g.add(tA)
    q = bold("?", 110, C_BE, stroke=12).move_to(P["X"] + RIGHT * 0.75)
    g.add(q)
    return g


# ---------------------------------------------------------------- variant A: the hidden arc
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("arc-ው", 104)
        h2 = amb("ስንት ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("30°? 60°? 65°?", 46, C_BE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        f = figure(2.2).to_edge(RIGHT, buff=0.45)
        f.set_y((top - config.frame_height / 2) / 2 + 0.2)
        self.add(f, head, sub, band)


# ---------------------------------------------------------------- variant B: inscribed vs outside angle
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        row = VGroup(bold("½ ARC", 96, WHITE, stroke=12), amb("ወይስ", 60, YEL), bold("2 × ANGLE?", 96, C_BE, stroke=12))
        row.arrange(RIGHT, buff=0.4).scale_to_fit_width(12.2).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        f = figure(1.7, labels=True).move_to(LEFT * 0.8 + DOWN * 1.25)
        self.add(f, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("CIRCLE · SECANT ANGLES", 36, C_BE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L, v in zip("ABCD", ("65°", "20°", "60°", "30°")):
            sq = RoundedRectangle(corner_radius=0.22, width=2.4, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            t = VGroup(Text(L, font=LAT, font_size=60, color="#5B21B6", weight=HEAVY),
                       Text(v, font=LAT, font_size=70, color=BLK, weight=HEAVY)).arrange(DOWN, buff=0.08)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("arc-ው", 120)
        h2 = amb("ስንት ነው?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        f = figure(2.0).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("CIRCLE · SECANT ANGLES", 44, C_BE, stroke=8).scale_to_fit_width(6.0).next_to(f, DOWN, buff=0.4).set_x(-0.3)
        self.add(f, head, topic, band)
