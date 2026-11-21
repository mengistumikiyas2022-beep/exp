"""2017 Chemistry Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q4" tag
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
QNO, YEAR, TOPIC = 4, "2017", "industrial catalysts"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ኬሚስትሪ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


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





BLUE, AMBER, VIOL = "#60A5FA", "#F59E0B", "#C084FC"


def ftex(s, size, color=WHITE, stroke=8):
    import re
    s = re.sub(r"\$(.+?)\$", lambda m: "$\\mathsf{" + m.group(1) + "}$", s)
    t = Tex(r"\sffamily\bfseries\boldmath " + s, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True)


def tank(h=1.0, color=BLUE):
    body = RoundedRectangle(corner_radius=0.3 * h, width=0.8 * h, height=1.5 * h, fill_color="#1E293B",
                            fill_opacity=1, stroke_color=BLK, stroke_width=8)
    band = Rectangle(width=0.8 * h, height=0.28 * h, fill_color=color, fill_opacity=1, stroke_width=0).move_to(body)
    valve = Rectangle(width=0.22 * h, height=0.16 * h, fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK,
                      stroke_width=4).next_to(body, UP, buff=0)
    return VGroup(body, band, valve)


def flask(h=1.0, color=AMBER):
    P = [(-0.12, 0.5), (0.12, 0.5), (0.12, 0.2), (0.45, -0.5), (-0.45, -0.5), (-0.12, 0.2)]
    glass = Polygon(*[np.array([x, y, 0]) * 1.5 * h for x, y in P], fill_color="#1E293B", fill_opacity=0.7,
                    stroke_color=BLK, stroke_width=8)
    xe = 0.12 + (0.32) / 0.7 * 0.33
    liq = Polygon(*[np.array(p) * 1.5 * h for p in ([-0.43, -0.47, 0], [0.43, -0.47, 0], [xe, -0.12, 0], [-xe, -0.12, 0])],
                  fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(liq, glass)


def mystery_plant(w=6.0):
    """NH3 tank → glowing '?' reactor → HNO3 flask, joined by thick pipes."""
    t = tank(1.0)
    box = RoundedRectangle(corner_radius=0.25, width=1.9, height=1.9, fill_color="#0F172A", fill_opacity=1,
                           stroke_color=BLK, stroke_width=10)
    f = flask(1.0)
    row = VGroup(t, box, f).arrange(RIGHT, buff=1.0)
    p1 = Line(t.get_right(), box.get_left(), stroke_width=26, color="#475569").set_stroke(BLK, 38, background=True)
    p2 = Line(box.get_right(), f.get_left() + RIGHT * 0.2, stroke_width=26, color="#475569"
              ).set_stroke(BLK, 38, background=True)
    q = bold("?", 150, YEL, stroke=14).move_to(box)
    l1 = ftex(r"$NH_3$", 70, BLUE).next_to(t, DOWN, buff=0.25)
    l2 = ftex(r"$HNO_3$", 70, AMBER).next_to(f, DOWN, buff=0.25)
    g = VGroup(p1, p2, row, glow(q, YEL, w=30), q, l1, l2)
    return g.scale_to_fit_width(w)


def iron_block(h=1.6):
    face = Square(h, fill_color="#64748B", fill_opacity=1, stroke_color=BLK, stroke_width=8)
    top = Polygon(face.get_corner(UL), face.get_corner(UR), face.get_corner(UR) + np.array([0.35, 0.3, 0]) * h,
                  face.get_corner(UL) + np.array([0.35, 0.3, 0]) * h, fill_color="#94A3B8", fill_opacity=1,
                  stroke_color=BLK, stroke_width=8)
    side = Polygon(face.get_corner(UR), face.get_corner(DR), face.get_corner(DR) + np.array([0.35, 0.3, 0]) * h,
                   face.get_corner(UR) + np.array([0.35, 0.3, 0]) * h, fill_color="#475569", fill_opacity=1,
                   stroke_color=BLK, stroke_width=8)
    lab = ftex("Fe", int(90 * h), WHITE).move_to(face)
    return VGroup(side, top, face, lab)


def gauze(h=1.6, color="#E2E8F0"):
    sq = Square(h, fill_color="#334155", fill_opacity=1, stroke_color=BLK, stroke_width=8)
    lines = VGroup(*[Line([-h / 2 + h * k / 8, -h / 2, 0], [-h / 2 + h * k / 8, h / 2, 0]) for k in range(1, 8)],
                   *[Line([-h / 2, -h / 2 + h * k / 8, 0], [h / 2, -h / 2 + h * k / 8, 0]) for k in range(1, 8)])
    lines.set_stroke(color, 4)
    lab = ftex("Pt", int(90 * h), WHITE, stroke=12).move_to(sq)
    return VGroup(sq, lines, lab)


# ---------------------------------------------------------------- variant A: what is inside the HNO3 plant?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 120, WHITE, 14)
        h2 = bold("CATALYST?", 100, YEL, stroke=14)
        sub = VGroup(ftex(r"$HNO_3$", 64, WHITE, 10), amb("ፋብሪካ", 52, WHITE, 9)).arrange(RIGHT, buff=0.25)
        head = VGroup(h1, h2, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.0))
        head.set_y((top - config.frame_height / 2) / 2 + 0.1)
        art = mystery_plant(5.9)
        art.move_to(np.array([6.4 - art.width / 2, (top - config.frame_height / 2) / 2 + 0.45, 0]))
        self.add(art, head, band)


# ---------------------------------------------------------------- variant B: iron vs platinum (the trap)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        q = VGroup(ftex(r"$HNO_3$", 96, YEL, 12), amb("ለመስራት?", 88, YEL)).arrange(RIGHT, buff=0.3)
        q.set_y(top - 0.35 - q.height / 2).to_edge(LEFT, buff=0.55)
        l = VGroup(iron_block(1.7), amb("ብረት", 54, WHITE, 9)).arrange(DOWN, buff=0.35)
        r = VGroup(gauze(1.9), amb("ፕላቲነም", 54, WHITE, 9)).arrange(DOWN, buff=0.35)
        vs = bold("VS", 96, YEL, stroke=12)
        row = VGroup(l, vs, r).arrange(RIGHT, buff=0.9)
        row.scale_to_fit_height(min(row.height, q.get_bottom()[1] + config.frame_height / 2 - 0.6))
        row.set_x(-0.8).set_y((q.get_bottom()[1] - config.frame_height / 2) / 2 + 0.05)
        l[1].set_y(r[1].get_y())
        self.add(row, q, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#713F12", "#EA580C")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("OSTWALD", 104, WHITE, stroke=14)
        h2 = bold("CATALYST?", 96, YEL, stroke=14)
        eq = ftex(r"$NH_3 \to HNO_3$", 70, WHITE, 10)
        head = VGroup(h1, h2, eq).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.3))
        head.set_y((top - config.frame_height / 2) / 2 + 0.2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(amb("የትኛው", 120, WHITE, 14), bold("CATALYST?", 96, YEL, stroke=14)).arrange(DOWN, buff=0.2)
        h1.scale_to_fit_width(min(h1.width, 6.2)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        art = mystery_plant(6.0).next_to(h1, DOWN, buff=0.6).set_x(-0.3)
        vs = VGroup(iron_block(1.0), bold("VS", 70, YEL, stroke=10), gauze(1.1)).arrange(RIGHT, buff=0.5)
        vs.next_to(art, DOWN, buff=0.5).set_x(-0.3)
        self.add(art, h1, vs, band)
