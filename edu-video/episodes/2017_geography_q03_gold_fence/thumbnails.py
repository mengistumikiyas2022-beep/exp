"""2017 Geography Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ጂኦግራፊ" pill top-left, "Q2" tag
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
QNO, YEAR, TOPIC = 3, "2017", "resource scarcity"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ጂኦግራፊ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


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




# ---------------------------------------------------------------- icons (also used by scenes.py)
C_GOLD, C_GOLD_D = "#FBBF24", "#B45309"
C_CROWD = "#CBD5E1"      # ordinary people
C_SUPPLY = "#FB923C"     # supply-induced: the pie shrinks
C_DEMAND = "#60A5FA"     # demand-induced: more people
C_STRUCT = "#F472B6"     # structural: the fence / the few who grab


def person(color=C_CROWD, s=1.0, crown=False, stroke=None):
    head = Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.2)
    body = RoundedRectangle(corner_radius=0.14, width=0.42, height=0.32, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.15)
    g = VGroup(body, head)
    if crown:
        cr = Polygon([-0.13, 0, 0], [-0.13, 0.12, 0], [-0.065, 0.05, 0], [0, 0.14, 0], [0.065, 0.05, 0],
                     [0.13, 0.12, 0], [0.13, 0, 0], fill_color=C_GOLD, fill_opacity=1, stroke_color=C_GOLD_D,
                     stroke_width=2).next_to(head, UP, buff=0.0)
        g.add(cr)
    return g.scale(s)


def pie_shape(r, shares, start=PI / 2, color=C_GOLD, edge=C_GOLD_D, sw=3):
    """gold pie cut into wedges by `shares` (fractions, clockwise from `start`); zero shares are skipped."""
    g = VGroup()
    a = start
    for f in shares:
        if f > 1e-4:
            g.add(Sector(radius=r, angle=-f * TAU, start_angle=a, fill_color=color, fill_opacity=1,
                         stroke_color=edge, stroke_width=sw))
        a -= f * TAU
    if len(g) == 0:
        g.add(Dot(radius=0.01, color=color))
    return g


def nuggets(r):
    """a few sparkles on the pie so it reads as gold."""
    return VGroup(*[Star(n=4, outer_radius=0.13 * r, inner_radius=0.04 * r, fill_color=WHITE, fill_opacity=0.9,
                         stroke_width=0).move_to(np.array([x, y, 0]) * r)
                    for x, y in ((-0.35, 0.4), (0.4, 0.15), (-0.05, -0.45), (0.25, -0.1))])


def fence(p0, p1, color=C_STRUCT, post=0.32, w=7):
    """a fence from p0 to p1: rail + posts."""
    p0, p1 = np.array(p0), np.array(p1)
    d = p1 - p0
    n = max(2, int(np.linalg.norm(d) / post) + 1)
    rail = Line(p0, p1, color=color, stroke_width=w)
    nrm = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
    posts = VGroup(*[Line(p0 + d * t - nrm * 0.11, p0 + d * t + nrm * 0.11, color=color, stroke_width=w)
                     for t in np.linspace(0, 1, n)])
    return VGroup(rail, posts)


def bolt(s=1.0, color=C_BAD):
    pts = [(0.05, 0.5), (-0.18, 0.02), (0.02, 0.02), (-0.08, -0.5), (0.22, 0.08), (0.02, 0.08), (0.18, 0.5)]
    return Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1, stroke_color=WHITE,
                   stroke_width=2).scale(s)


def fenced_pie(r=1.6, stroke=None):
    """thumbnail picture: a pie, two crowned people behind a fence holding most of it, a crowd squeezed outside."""
    st = 0.8 * PI
    shares = [0.4, 0.4] + [0.025] * 8
    k = r / 1.6
    ring, dr, ps = r + 0.7 * k, 0.75 * k, 0.95 * k
    pie = pie_shape(r, shares, start=st, sw=4)
    ppl = VGroup()
    for a in (0.4 * PI, -0.4 * PI):
        ppl.add(person(C_STRUCT, ps, crown=True, stroke=stroke).move_to(np.array([np.cos(a), np.sin(a), 0]) * ring))
    for row, angs in ((0, (0.86, 0.953, 1.047, 1.14)), (1, (0.845, 0.948, 1.052, 1.155))):
        for a in angs:
            rr = ring + 0.1 * k + row * dr
            ppl.add(person(C_CROWD, ps, stroke=stroke).move_to(np.array([np.cos(a * PI), np.sin(a * PI), 0]) * rr))
    out = ring + dr + 0.45 * k
    fences = VGroup(*[fence(ORIGIN, np.array([np.cos(b), np.sin(b), 0]) * out, w=9) for b in (st, st + 0.4 * PI)])
    return VGroup(pie, nuggets(r), fences, ppl)


def opt_icon(letter, s=1.0):
    """A crowd + up arrow · B hand-wanting arrows · C fence · D shrinking pie (neutral; no option highlighted)."""
    if letter == "A":
        g = VGroup(*[person(C_CROWD, 0.7) for _ in range(3)]).arrange(RIGHT, buff=0.05)
        g.add(Arrow(DOWN * 0.3, UP * 0.5, color=C_DEMAND, buff=0, stroke_width=8).next_to(g, RIGHT, buff=0.08))
    elif letter == "B":
        p = person(C_CROWD, 0.9)
        arr = VGroup(*[Arrow(ORIGIN, RIGHT * 0.55, color=C_DEMAND, buff=0, stroke_width=7) for _ in range(2)]
                     ).arrange(DOWN, buff=0.15).next_to(p, RIGHT, buff=0.1)
        coin = Circle(radius=0.22, fill_color=C_GOLD, fill_opacity=1, stroke_color=C_GOLD_D, stroke_width=3
                      ).next_to(arr, RIGHT, buff=0.08)
        g = VGroup(p, arr, coin)
    elif letter == "C":
        g = fence(LEFT * 0.75, RIGHT * 0.75, color="#E7E5E4", post=0.3, w=8)
    else:
        big = Circle(radius=0.45, stroke_color=C_GOLD, stroke_width=4).set_stroke(opacity=0.6)
        small = Circle(radius=0.26, fill_color=C_GOLD, fill_opacity=1, stroke_color=C_GOLD_D, stroke_width=3)
        g = VGroup(big, small, Arrow(UR * 0.55, UR * 0.2, color=C_SUPPLY, buff=0, stroke_width=7))
    return g.move_to(ORIGIN).scale(s)


def option_tiles(side=1.7):
    tiles = VGroup()
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = opt_icon(L, 1)
        ic.scale_to_fit_width(side * 0.62).move_to(sq).shift(DOWN * 0.1 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.25 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


# ---------------------------------------------------------------- variant A: why did they fight?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ለምን", 130)
        h2 = amb("ተጣሉ?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 5.4:
            head.scale_to_fit_width(5.4)
        head.to_edge(LEFT, buff=0.55).set_y(top - 0.45 - head.height / 2)
        sub = bold("SCARCITY?", 64, WHITE, stroke=9).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        pic = fenced_pie(1.45, stroke=4)
        pic.scale_to_fit_height(top + config.frame_height / 2 - 1.3).to_edge(RIGHT, buff=1.25)
        pic.align_to(UP * (top - 0.3), UP)
        f = pic[2]
        bolts = VGroup(bolt(0.8).move_to(f[0][0].get_end() + RIGHT * 0.45 + DOWN * 0.1).rotate(0.3),
                       bolt(0.8).move_to(f[1][0].get_end() + RIGHT * 0.45 + UP * 0.1).rotate(-0.4))
        self.add(pic, bolts, head, sub, band)


# ---------------------------------------------------------------- variant B: supply or demand?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("SUPPLY", 110, "#FDBA74", stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("DEMAND?", 110, "#93C5FD", stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(11.2).set_x(-0.3)
        row.set_y(top - 0.45 - row.height / 2)
        g1 = opt_icon("D", 2.6).next_to(row, DOWN, buff=0.5).set_x(left.get_x())
        g2 = opt_icon("A", 2.6).next_to(row, DOWN, buff=0.5).set_x(right.get_x())
        q = bold("?", 200, YEL, stroke=14).move_to((g1.get_center() + g2.get_center()) / 2)
        self.add(g1, g2, glow(q, YEL, w=30), q, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የወርቅ", 110)
        h2 = amb("ግጭት?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("WHICH SCARCITY?", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ለምን", 120)
        h2 = amb("ተጣሉ?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        pic = fenced_pie(1.45, stroke=4).scale_to_fit_height(3.7).next_to(head, DOWN, buff=0.4).set_x(-0.3)
        f = pic[2]
        bolts = VGroup(bolt(0.6).move_to(f[0][0].get_end() + RIGHT * 0.35 + DOWN * 0.1).rotate(0.3),
                       bolt(0.6).move_to(f[1][0].get_end() + RIGHT * 0.35 + UP * 0.1).rotate(-0.4))
        topic = bold("SCARCITY?", 64, WHITE, stroke=8).scale_to_fit_width(4.6).next_to(pic, DOWN, buff=0.35).set_x(-0.3)
        self.add(pic, bolts, head, topic, band)
