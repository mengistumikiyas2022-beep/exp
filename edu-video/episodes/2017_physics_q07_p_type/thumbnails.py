"""2017 Physics Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "semiconductor doping / group III"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ፊዚክስ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ፊዚክስ · PHYSICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_I, C_B = "#FB923C", "#22D3EE"


C_E, C_SIF, C_BOND = "#22D3EE", "#64748B", "#334155"


def mini_lattice(d=1.25):
    """3×3 silicon lattice (grey atoms, bonds with cyan electron pairs); the centre atom is a dashed white 'III'
    as the unknown. Its own bond slots are left empty — neither a hole nor an extra electron is shown."""
    r = 0.3 * d
    pos = lambda i, j: np.array([(j - 1) * d, (1 - i) * d, 0])
    bonds, dots = VGroup(), VGroup()
    for i in range(-1, 4):
        for j in range(-1, 4):
            for di, dj in ((0, 1), (1, 0)):
                a, b = (i, j), (i + di, j + dj)
                ra = 0 <= a[0] < 3 and 0 <= a[1] < 3
                rb = 0 <= b[0] < 3 and 0 <= b[1] < 3
                if not (ra or rb):
                    continue
                pa, pb = pos(*a), pos(*b)
                if not ra:
                    pa = pb + (pa - pb) * 0.7
                if not rb:
                    pb = pa + (pb - pa) * 0.7
                bonds.add(Line(pa, pb, stroke_color=C_BOND, stroke_width=10))
                u = (pos(*b) - pos(*a)) / d
                mid = (pos(*a) + pos(*b)) / 2
                for side, atom in ((-1, a), (1, b)):
                    if atom == (1, 1):
                        continue
                    dots.add(Dot(mid + side * 0.16 * d * u, radius=0.08 * d, color=C_E).set_stroke(BLK, 3, background=True))
    atoms = VGroup()
    for i in range(3):
        for j in range(3):
            if (i, j) == (1, 1):
                continue
            c = Circle(radius=r, fill_color=C_SIF, fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to(pos(i, j))
            atoms.add(VGroup(c, bold("Si", 34 * d, WHITE, stroke=5).move_to(c)))
    ctr = VGroup(Circle(radius=r * 1.1, fill_color=BLK, fill_opacity=0.85, stroke_width=0),
                 DashedVMobject(Circle(radius=r * 1.1, stroke_color=WHITE, stroke_width=8), num_dashes=12),
                 bold("III", 40 * d, YEL, stroke=6))
    return VGroup(bonds, dots, atoms, ctr)


def candidates(size=80):
    """'P-type ወይስ N-type' with two equal white icons (open ring, solid dot). Neither is highlighted."""
    ring = Circle(radius=0.28, stroke_color=WHITE, stroke_width=12).set_stroke(BLK, 20, background=True)
    dot = Dot(radius=0.28, color=WHITE).set_stroke(BLK, 8, background=True)
    p = VGroup(bold("P-type", size, WHITE), ring).arrange(RIGHT, buff=0.25)
    n = VGroup(bold("N-type", size, WHITE), dot).arrange(RIGHT, buff=0.25)
    return p, n


# ---------------------------------------------------------------- variant A: P or N?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = VGroup(bold("P", 140, WHITE), amb("ወይስ", 90, YEL), bold("N?", 140, WHITE)).arrange(RIGHT, buff=0.3)
        head = h1.to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.55 - head.height / 2)
        sub = bold("GROUP III · DOPING", 50, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        m = mini_lattice()
        m.scale_to_fit_height(top + config.frame_height / 2 - 1.3)
        m.move_to([3.7, (top - config.frame_height / 2) / 2 + 0.35, 0])
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: P-type or N-type?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        p, n = candidates(84)
        vs = amb("ወይስ", 70, YEL)
        col = VGroup(p, vs, n).arrange(DOWN, buff=0.25).to_edge(LEFT, buff=0.7)
        col.set_y(top - 0.4 - col.height / 2)
        m = mini_lattice()
        m.scale_to_fit_height(top + config.frame_height / 2 - 1.3)
        m.move_to([3.7, (top - config.frame_height / 2) / 2 + 0.35, 0])
        self.add(m, col, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("SEMICONDUCTOR · DOPING", 40, C_E, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        head = VGroup(bold("P", 150, WHITE), amb("ወይስ", 96, YEL), bold("N?", 150, WHITE)).arrange(RIGHT, buff=0.3)
        head.next_to(band, DOWN, buff=0.45).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_lattice()
        fit_w(m, 5.4)
        m.next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = fit_w(bold("GROUP III · DOPING", 54, WHITE, stroke=8), 6.0).next_to(m, DOWN, buff=0.45).set_x(-0.3)
        self.add(m, head, topic, band)
