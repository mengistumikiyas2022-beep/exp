"""2017 Chemistry Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q5" tag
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
QNO, YEAR, TOPIC = 5, "2017", "reaction rate"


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




MARB = "#E2E8F0"


def chip(seed, s=0.3):
    rng = np.random.default_rng(seed)
    ang = np.sort(rng.uniform(0, TAU, 7))
    rad = s * rng.uniform(0.7, 1.05, 7)
    return Polygon(*[np.array([r * np.cos(a), 0.7 * r * np.sin(a), 0]) for a, r in zip(ang, rad)],
                   fill_color=MARB, fill_opacity=1, stroke_color=BLK, stroke_width=5)


def piston_box(w=4.0):
    """a reaction vessel of marble chips with a piston and a ↔ arrow (bigger / smaller vessel)."""
    box = Rectangle(width=2.6, height=1.9, fill_color="#0F172A", fill_opacity=0.9, stroke_color=BLUE, stroke_width=10)
    box.set_stroke(BLK, 18, background=True)
    chips = VGroup(*[chip(s, 0.32) for s in (1, 2, 3)]).arrange(RIGHT, buff=0.06)
    chips.next_to(box.get_corner(DL), UR, buff=0.12)
    bar = Rectangle(width=0.2, height=1.8, fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK, stroke_width=5)
    bar.move_to(box.get_right() + LEFT * 0.12)
    rod = Line(bar.get_right(), bar.get_right() + RIGHT * 0.9, stroke_width=16, color="#94A3B8"
               ).set_stroke(BLK, 26, background=True)
    arr = DoubleArrow(box.get_left() + DOWN * 1.25, box.get_right() + DOWN * 1.25 + RIGHT * 0.9, buff=0, color=YEL,
                      stroke_width=12, tip_length=0.35, max_tip_length_to_length_ratio=0.3)
    g = VGroup(rod, box, chips, bar, arr)
    return g.scale_to_fit_width(w)


def acid_beaker(h=3.0):
    w = 2.2
    pts = [(-w / 2 - 0.15, 1.35), (-w / 2, 1.25), (-w / 2, -1.2), (w / 2, -1.2), (w / 2, 1.25), (w / 2 + 0.15, 1.35)]
    glass = VMobject(stroke_color=WHITE, stroke_width=10).set_points_as_corners([np.array([x, y, 0]) for x, y in pts])
    glass.set_stroke(BLK, 18, background=True)
    liq = Rectangle(width=w, height=1.8, fill_color=VIOL, fill_opacity=0.85, stroke_width=0).align_to(glass, DOWN)
    chips = VGroup(*[chip(s, 0.28) for s in (5, 6, 7)]).arrange(RIGHT, buff=0.05).next_to(liq.get_bottom(), UP, 0.08)
    rng = np.random.default_rng(2)
    bub = VGroup(*[Circle(radius=rng.uniform(0.06, 0.13), stroke_color=WHITE, stroke_width=4).move_to(
        [rng.uniform(-0.8, 0.8), rng.uniform(-0.6, 0.5), 0]) for _ in range(9)])
    g = VGroup(liq, chips, bub, glass)
    return g.scale_to_fit_height(h)


def duo(h=3.0, gap=1.0, vs=True):
    l, r = piston_box(h * 1.45), acid_beaker(h)
    mid = bold("VS", int(70 * h / 3), YEL, stroke=12) if vs else bold("?", int(130 * h / 3), YEL, stroke=14)
    return VGroup(l, mid, r).arrange(RIGHT, buff=gap * 0.6)


# ---------------------------------------------------------------- variant A: which one does NOT change the rate?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የማይነካው", 110, WHITE, 14)
        h2 = bold("RATE?", 120, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 5.0))
        head.set_y((top - config.frame_height / 2) / 2 + 0.1)
        art = duo(2.6, 0.8, vs=False)
        art.scale_to_fit_width(6.5)
        art.move_to(np.array([6.7 - art.width / 2, (top - config.frame_height / 2) / 2 + 0.35, 0]))
        self.add(art, head, band)


# ---------------------------------------------------------------- variant B: bigger box vs stronger acid
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0E7490", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        q = VGroup(bold("RATE", 100, YEL, stroke=12), amb("ን የማይቀይረው?", 80, WHITE)).arrange(RIGHT, buff=0.25)
        q.scale_to_fit_width(min(q.width, 11.5))
        q.set_y(top - 0.35 - q.height / 2).to_edge(LEFT, buff=0.55)
        l = VGroup(piston_box(4.0), amb("ሳጥን", 54, WHITE, 9)).arrange(DOWN, buff=0.3)
        r = VGroup(acid_beaker(2.8), amb("አሲድ", 54, WHITE, 9)).arrange(DOWN, buff=0.3)
        vs = bold("VS", 96, YEL, stroke=12)
        row = VGroup(l, vs, r).arrange(RIGHT, buff=0.8)
        row.scale_to_fit_height(min(row.height, q.get_bottom()[1] + config.frame_height / 2 - 0.5))
        row.set_x(-1.0).set_y((q.get_bottom()[1] - config.frame_height / 2) / 2 + 0.05)
        self.add(row, q, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#4C1D95", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("REACTION", 96, WHITE, stroke=14)
        h2 = bold("RATE", 120, YEL, stroke=14)
        h3 = VGroup(bold("NOT", 84, "#FF4D4D", stroke=12), bold("?", 84, YEL, stroke=12)).arrange(RIGHT, buff=0.15)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.0))
        head.set_y((top - config.frame_height / 2) / 2 + 0.2)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(amb("የማይነካው", 110, WHITE, 14), bold("RATE?", 110, YEL, stroke=14)).arrange(DOWN, buff=0.2)
        h1.scale_to_fit_width(min(h1.width, 5.6)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        art = duo(2.6, 0.6, vs=True).scale_to_fit_width(6.3).next_to(h1, DOWN, buff=0.9).set_x(-0.3)
        self.add(art, h1, band)
