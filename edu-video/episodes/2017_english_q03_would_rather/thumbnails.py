"""2017 English Q3 ("I would rather report otherwise") YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a LEVEL balance — wish (thought bubble) vs report (notebook) — under a big '?';
    the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q3" tag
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
QNO, YEAR, TOPIC = 3, "2017", "I would rather report otherwise"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · እንግሊዝኛ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("እንግሊዝኛ · ENGLISH", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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



C_WISH, C_FACT = "#F472B6", "#2DD4BF"


def cloud(w, h, color=C_WISH):
    blobs = [Ellipse(width=w * 0.86, height=h * 0.78)]
    for k in range(10):
        t = TAU * k / 10 + 0.2
        r = 0.26 * min(w, h) * (1.0 if k % 2 else 0.86)
        blobs.append(Circle(radius=r).move_to([0.4 * w * np.cos(t), 0.37 * h * np.sin(t), 0]))
    return Union(*blobs).set_fill(WHITE, 1).set_stroke(BLK, 8).set_stroke(color, 5, background=False)


def wish_icon(s=1.0, text="?"):
    c = cloud(2.4, 1.6)
    dots = VGroup(*[Circle(radius=r, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=6)
                    .move_to(c.get_center() + np.array([1.2, -0.8, 0]) * f) for r, f in ((0.16, 1.05), (0.1, 1.3))])
    t = bold(text, 80, C_WISH, stroke=8).move_to(c)
    return VGroup(dots, c, t).scale(s)


def note_icon(s=1.0):
    page = RoundedRectangle(corner_radius=0.12, width=1.7, height=2.0, fill_color="#F8FAFC", fill_opacity=1,
                            stroke_color=BLK, stroke_width=8)
    rules = VGroup(*[Line(LEFT * 0.6, RIGHT * 0.6, color=C_FACT, stroke_width=7) for _ in range(4)]).arrange(DOWN, buff=0.3).move_to(page).shift(DOWN * 0.1)
    rings = VGroup(*[Circle(radius=0.09, stroke_color=BLK, stroke_width=6) for _ in range(5)]).arrange(RIGHT, buff=0.17).move_to(page.get_top())
    return VGroup(page, rules, rings).scale(s)


def balance(a=2.4, s=1.0):
    """level beam balance: wish on the left pan, report on the right (which side wins is NOT shown)."""
    beam = Line(LEFT * a, RIGHT * a, color=BLK, stroke_width=26)
    beam_in = Line(LEFT * a, RIGHT * a, color=YEL, stroke_width=14)
    post = Line(ORIGIN, DOWN * 3.2, color=BLK, stroke_width=22)
    foot = Polygon([-0.9, -3.2, 0], [0.9, -3.2, 0], [0.35, -2.85, 0], [-0.35, -2.85, 0], fill_color=BLK, fill_opacity=1)
    g = VGroup(post, foot, beam, beam_in)
    for side in (-1, 1):
        e = np.array([side * a, 0, 0])
        p = e + DOWN * 2.3
        l, r = p + LEFT * 1.1, p + RIGHT * 1.1
        bowl = ArcBetweenPoints(l, r, angle=PI * 0.55)
        bowl.add_line_to(l)
        bowl.set_fill(YEL, 1).set_stroke(BLK, 7)
        g.add(Line(e, l, color=BLK, stroke_width=6), Line(e, r, color=BLK, stroke_width=6), bowl)
    w = wish_icon(0.8, "")
    w.move_to(np.array([-a, -2.3, 0]) + UP * (w.height / 2 + 0.05))
    n = note_icon(0.8)
    n.move_to(np.array([a, -2.3, 0]) + UP * (n.height / 2 + 0.05))
    hub = Dot(radius=0.2, color=BLK)
    g.add(w, n, hub)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: wish or truth?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#500724", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ምኞት", 120, C_WISH)
        h2 = amb("ወይስ እውነት?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("“I WOULD RATHER…”", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        b = balance(2.1, 0.78).to_edge(RIGHT, buff=0.6)
        b.set_y((top - config.frame_height / 2) / 2 - 0.15)
        q = bold("?", 140, YEL, stroke=14).next_to(b[2], UP, buff=0.25)
        self.add(b, glow(q, YEL, w=26), q, head, sub, band)


# ---------------------------------------------------------------- variant B: wish or report?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#042F2E", "#0D9488")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("WISH", 120, C_WISH, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("REPORT", 120, C_FACT, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(11.6).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        icons = VGroup(wish_icon(0.95, "?"), bold("≠", 110, WHITE, stroke=12), note_icon(0.95)).arrange(RIGHT, buff=0.6)
        icons.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05).set_x(-1.0)
        self.add(icons, row, band)


# ---------------------------------------------------------------- variant C: what does it mean? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("WOULD", 104, WHITE, stroke=12)
        h2 = bold("RATHER?", 112, YEL, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PASSAGE I · ¶3", 34, "#38BDF8", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#500724", "#DB2777")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ምኞት", 128, C_WISH)
        h2 = amb("ወይስ እውነት?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        b = balance(2.0, 0.82).next_to(head, DOWN, buff=2.0).set_x(-0.3)
        q = bold("?", 140, YEL, stroke=14).next_to(b[2], UP, buff=0.25)
        topic = bold("“I WOULD RATHER…”", 50, WHITE, stroke=9).scale_to_fit_width(5.6).next_to(b, DOWN, buff=0.45).set_x(-0.3)
        self.add(b, glow(q, YEL, w=26), q, topic, head, band)
