"""2017 Chemistry Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: energy goes in — does the orbit grow or shrink? — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "absorbing energy · electron orbit radius"
VIOL, ORNG, PINK = "#C084FC", "#FB923C", "#F472B6"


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
    l2 = Text("ኬሚስትሪ · CHEMISTRY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def ftex(s, size, color=WHITE, stroke=8):
    t = MathTex(s, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True)


C_EL, C_ORB, C_PH, C_NUC = "#22D3EE", "#93C5FD", "#FDE047", "#F87171"


def photon(length=2.0, amp=0.2, wl=0.42, sw=14, color=C_PH):
    """a fat wavy arrow pointing RIGHT, tip at the origin."""
    w = ParametricFunction(lambda t: np.array([t - length, amp * np.sin(TAU * t / wl), 0]), t_range=[0, length - 0.3, 0.01],
                           color=color, stroke_width=sw)
    w.set_stroke(BLK, sw + 10, background=True)
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5).scale(0.26).rotate(-PI / 2)
    tip.move_to([-0.2, 0, 0])
    return VGroup(w, tip)


def atom_card(r1=0.75, r2=1.95, arrow=None):
    """nucleus, two orbits, electron on the inner one; arrow: None | 'q' (⇅ with ?) | 'in' | 'out'."""
    nuc = VGroup(Circle(radius=0.24, fill_color=C_NUC, fill_opacity=1, stroke_color=BLK, stroke_width=6),
                 ftex(r"\mathbf{+}", 52, WHITE, 6))
    o1 = Circle(radius=r1, color=C_ORB, stroke_width=10).set_stroke(BLK, 18, background=True)
    o2 = DashedVMobject(Circle(radius=r2, color=C_ORB, stroke_width=10), num_dashes=34).set_stroke(BLK, 18, background=True)
    g = VGroup(o2, o1, nuc)
    d = np.array([np.cos(40 * DEGREES), np.sin(40 * DEGREES), 0])
    if arrow in ("in", "out"):
        a, b = (r1, r2) if arrow == "out" else (r2, r1)
        e = Dot(d * a, radius=0.22, color=C_EL).set_stroke(BLK, 6, background=True)
        ar = Arrow(d * (a + (0.25 if arrow == "out" else -0.25)), d * b, buff=0, color=YEL, stroke_width=16,
                   max_tip_length_to_length_ratio=0.35).set_stroke(BLK, 22, background=True)
        g.add(ar, e)
    else:
        e = Dot(d * r1, radius=0.24, color=C_EL).set_stroke(BLK, 6, background=True)
        g.add(glow(e, C_EL, w=30), e)
        if arrow == "q":
            ar = DoubleArrow(d * (r1 + 0.38), d * (r2 - 0.12), buff=0, color=YEL, stroke_width=16, tip_length=0.32,
                             max_tip_length_to_length_ratio=0.5).set_stroke(BLK, 22, background=True)
            perp = np.array([-d[1], d[0], 0])
            q = bold("?", 110, YEL, stroke=12).move_to(d * (r1 + r2) / 2 + perp * 0.75)
            g.add(ar, q)
    return g


# ---------------------------------------------------------------- variant A: energy in — bigger or smaller orbit?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ይሰፋል", 120, WHITE, 12)
        h2 = amb("ወይስ ያንሳል?", 96, YEL, 12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.6)
        if head.width > 6.6:
            head.scale_to_fit_width(6.6).to_edge(LEFT, buff=0.6)
        head.set_y(top - 0.45 - head.height / 2)
        e_in = VGroup(photon(2.2), bold("+E", 96, C_PH, stroke=12)).arrange(RIGHT, buff=0.25)
        e_in.next_to(head, DOWN, buff=0.45, aligned_edge=LEFT)
        at = atom_card(arrow="q").move_to([3.9, (top + bot) / 2 + 0.35, 0])
        self.add(at, head, e_in, band)


# ---------------------------------------------------------------- variant B: C vs D (inward vs outward)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        left = atom_card(0.6, 1.5, arrow="in")
        right = atom_card(0.6, 1.5, arrow="out")
        vs = bold("VS", 120, YEL, stroke=14)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.6)
        row.scale_to_fit_width(min(row.width, 8.6)).move_to([-1.6, (top + bot) / 2 - 0.15, 0])
        lc = bold("C", 110, WHITE, stroke=12).next_to(left, UP, buff=0.1)
        rc = bold("D", 110, WHITE, stroke=12).next_to(right, UP, buff=0.1)
        q = bold("?", 230, YEL, stroke=18).move_to([4.9, (top + bot) / 2 + 0.6, 0])
        self.add(row, lc, rc, glow(q, YEL, w=30), q, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("ABSORB · ORBIT", 44, C_EL, stroke=6)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        head = VGroup(amb("ይሰፋል", 120, WHITE, 12), amb("ወይስ ያንሳል?", 96, YEL, 12)).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        at = atom_card(arrow="q")
        at.next_to(head, DOWN, buff=0.6).set_x(-0.3)
        e_in = VGroup(photon(2.2), bold("+E", 96, C_PH, stroke=12)).arrange(RIGHT, buff=0.25)
        e_in.next_to(at, DOWN, buff=0.55).set_x(-0.3)
        self.add(at, head, e_in, band)
