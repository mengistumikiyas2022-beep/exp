"""2017 SAT Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (laugh meter, faces, joke jar, plate, glass; scenes.py imports them).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the laugh meter's needle points at a big yellow ?, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "synonym: humorous"
ROSE = "#FB7185"       # HUMOROUS / laughter
INKC = "#E5E7EB"


# =============================================================== drawings (shared with scenes.py)
def gauge(R=2.0, n=18, lo="#475569", hi=ROSE):
    """a half-dial 'laugh meter': coloured band (grey → rose), 5 ticks, a pivot (g.pivot). The needle is drawn by
    the caller (needle(g, v)) so it can follow a ValueTracker. v = 0 … 100 maps to 180° … 0°."""
    band = VGroup()
    for i in range(n):
        a0 = PI - (i + 1) * PI / n
        band.add(AnnularSector(inner_radius=R * 0.74, outer_radius=R, angle=PI / n, start_angle=a0,
                               fill_color=interpolate_color(ManimColor(lo), ManimColor(hi), i / (n - 1)),
                               fill_opacity=1, stroke_width=0))
    rim = Arc(radius=R, start_angle=0, angle=PI, stroke_color=INKC, stroke_width=3)
    ticks = VGroup(*[Line(rotate_vector(RIGHT * R * 0.62, PI * (1 - k / 4)),
                          rotate_vector(RIGHT * R * 0.72, PI * (1 - k / 4)), stroke_color=INKC, stroke_width=3)
                     for k in range(5)])
    base = Line(LEFT * R * 1.04, RIGHT * R * 1.04, stroke_color=INKC, stroke_width=3)
    pivot = Dot(ORIGIN, radius=R * 0.07, color=INKC)
    g = VGroup(band, rim, ticks, base, pivot)
    g.pivot, g.R, g.band = pivot, R, band
    return g


def needle_angle(v):
    return PI * (1 - max(0.0, min(100.0, v)) / 100.0)


def needle(g, v, color=YEL, w=7):
    c = g.pivot.get_center()
    tip = c + rotate_vector(RIGHT * g.R * 0.86 * (g.width / (2.08 * g.R)), needle_angle(v))
    return Line(c, tip, stroke_color=color, stroke_width=w)


def gauge_point(g, v, frac=1.0):
    k = g.width / (2.08 * g.R)
    return g.pivot.get_center() + rotate_vector(RIGHT * g.R * frac * k, needle_angle(v))


def face(kind, s=1.0, color=INKC, fill="#1E293B"):
    """kind: 'laugh' (closed happy eyes, open mouth), 'think' (one raised brow, flat mouth), 'calm' (content smile,
    closed eyes) or 'blank'."""
    head = Circle(radius=1.0, stroke_color=color, stroke_width=5, fill_color=fill, fill_opacity=1)
    parts = VGroup(head)
    if kind == "laugh":
        parts.add(*[ArcBetweenPoints([ex - 0.2, 0.22, 0], [ex + 0.2, 0.22, 0], angle=-PI * 0.8).set_stroke(INKC, 5)
                    for ex in (-0.36, 0.36)])
        parts.add(Sector(radius=0.48, start_angle=PI, angle=PI, fill_color="#7F1D1D", fill_opacity=1,
                         stroke_color=INKC, stroke_width=5).move_to([0, -0.38, 0]))
        parts.add(Sector(radius=0.2, start_angle=0, angle=PI, fill_color="#FDA4AF", fill_opacity=1,
                         stroke_width=0).move_to([0, -0.55, 0]))
    elif kind == "think":
        for ex in (-0.36, 0.36):
            parts.add(Dot([ex, 0.15, 0], radius=0.09, color=INKC))
        parts.add(Line([-0.55, 0.45, 0], [-0.18, 0.4, 0], stroke_color=INKC, stroke_width=5),
                  Line([0.18, 0.5, 0], [0.55, 0.62, 0], stroke_color=INKC, stroke_width=5),
                  Line([-0.3, -0.45, 0], [0.3, -0.4, 0], stroke_color=INKC, stroke_width=5))
    elif kind == "calm":
        parts.add(*[ArcBetweenPoints([ex - 0.2, 0.18, 0], [ex + 0.2, 0.18, 0], angle=PI * 0.6).set_stroke(INKC, 5)
                    for ex in (-0.36, 0.36)])
        parts.add(ArcBetweenPoints([-0.35, -0.35, 0], [0.35, -0.35, 0], angle=PI * 0.5).set_stroke(INKC, 5))
    else:
        for ex in (-0.36, 0.36):
            parts.add(Dot([ex, 0.15, 0], radius=0.09, color=INKC))
        parts.add(Line([-0.3, -0.4, 0], [0.3, -0.4, 0], stroke_color=INKC, stroke_width=5))
    return parts.scale(s)


def speech_bubble(text, s=1.0, color=ROSE, size=30):
    t = Text(text, font=LAT, font_size=size, color=color, weight=BOLD)
    body = RoundedRectangle(corner_radius=0.3, width=t.width + 0.6, height=t.height + 0.5, stroke_color=color,
                            stroke_width=4, fill_color="#1F1020", fill_opacity=1)
    tail = Polygon(body.get_bottom() + LEFT * 0.35, body.get_bottom() + LEFT * 0.05,
                   body.get_bottom() + LEFT * 0.55 + DOWN * 0.35, stroke_color=color, stroke_width=4,
                   fill_color="#1F1020", fill_opacity=1)
    cover = Line(body.get_bottom() + LEFT * 0.33, body.get_bottom() + LEFT * 0.07, stroke_color="#1F1020",
                 stroke_width=6)
    g = VGroup(body, tail, cover, t.move_to(body)).scale(s)
    g.body, g.text = body, t
    return g


def thought_bubble(s=1.0, color="#38BDF8", mark="?"):
    body = Ellipse(width=1.6, height=1.1, stroke_color=color, stroke_width=4, fill_color="#0B2233", fill_opacity=1)
    d1 = Circle(radius=0.12, stroke_color=color, stroke_width=3, fill_color="#0B2233", fill_opacity=1)
    d2 = Circle(radius=0.07, stroke_color=color, stroke_width=3, fill_color="#0B2233", fill_opacity=1)
    d1.move_to(body.get_corner(DL) + RIGHT * 0.15 + DOWN * 0.02)
    d2.next_to(d1, DL, buff=0.05)
    q = Text(mark, font=LAT, font_size=54, color=color, weight=HEAVY).move_to(body)
    g = VGroup(body, d1, d2, q).scale(s)
    g.body = body
    return g


def jar(s=1.0, color=ROSE, fill_frac=0.0):
    """a glass jar (outline, lid). g.inner is the interior rectangle; g.level(frac) returns the liquid rectangle."""
    W, H = 1.5, 1.9
    glass = RoundedRectangle(corner_radius=0.25, width=W, height=H, stroke_color=INKC, stroke_width=4)
    lid = RoundedRectangle(corner_radius=0.08, width=W * 0.82, height=0.26, fill_color="#94A3B8", fill_opacity=1,
                           stroke_color=INKC, stroke_width=3).next_to(glass, UP, buff=0.02)
    g = VGroup(glass, lid).scale(s)
    g.glass, g.color = glass, color

    def level(frac):
        h = max(0.01, (glass.height - 0.16) * frac)
        r = Rectangle(width=glass.width - 0.16, height=h, fill_color=color, fill_opacity=0.35, stroke_width=0)
        return r.align_to(glass.get_bottom() + UP * 0.08, DOWN).set_x(glass.get_x())
    g.level = level
    return g


def plate(s=1.0, color="#2DD4BF"):
    """a plate with a heaped meal (bread dome + steam): food that fills the stomach."""
    dish = Ellipse(width=2.0, height=0.45, fill_color="#E2E8F0", fill_opacity=1, stroke_color="#94A3B8",
                   stroke_width=3)
    food = Sector(radius=0.62, start_angle=0, angle=PI, fill_color="#D97706", fill_opacity=1,
                  stroke_color="#92400E", stroke_width=3).move_to(dish.get_center() + UP * 0.28)
    dots = VGroup(*[Dot(food.get_center() + d, radius=0.04, color="#92400E")
                    for d in (LEFT * 0.25 + UP * 0.05, RIGHT * 0.2 + UP * 0.12, UP * 0.2)])
    steam = VGroup(*[ParametricFunction(lambda t, x=x: np.array([x + 0.06 * np.sin(6 * t), t, 0]),
                                        t_range=[0, 0.5], stroke_color=color, stroke_width=3)
                     .move_to(food.get_top() + UP * 0.32 + RIGHT * x) for x in (-0.25, 0.0, 0.25)])
    return VGroup(dish, food, dots, steam).scale(s)


def glass_full(s=1.0, color="#2DD4BF"):
    """a drinking glass filled to the brim with a check: 'enough / satisfied'."""
    cup = Polygon([-0.45, 0.7, 0], [0.45, 0.7, 0], [0.33, -0.7, 0], [-0.33, -0.7, 0], stroke_color=INKC,
                  stroke_width=4)
    liquid = Polygon([-0.42, 0.55, 0], [0.42, 0.55, 0], [0.33, -0.66, 0], [-0.33, -0.66, 0], fill_color=color,
                     fill_opacity=0.45, stroke_width=0)
    line = Line([-0.42, 0.55, 0], [0.42, 0.55, 0], stroke_color=color, stroke_width=3)
    return VGroup(liquid, line, cup).scale(s)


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


def meter_mystery(s=1.0):
    """the laugh meter with its needle pointing at a big yellow ? (no option shown, no verdict)."""
    g = outlined(gauge(2.0), 4)
    nd = needle(g, 62, YEL, 12)
    hub = Dot(g.pivot.get_center(), radius=0.16, color=YEL)
    q = bold("?", 140, YEL, stroke=12).move_to(gauge_point(g, 62, 1.42))
    cap = bold("HA HA?", 40, WHITE, stroke=8).next_to(g, DOWN, buff=0.15)
    grp = VGroup(g, nd, hub, q, cap).scale(s)
    grp.q = q
    return grp


# ---------------------------------------------------------------- variant A: what does HUMOROUS mean?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#881337", "#F43F5E")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("HUMOROUS", 118, YEL, stroke=13)
        h2 = amb("ማለት ምን?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("SYNONYM · closest in meaning", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35,
                                                                               aligned_edge=LEFT)
        a = meter_mystery(1.25).to_edge(RIGHT, buff=0.45)
        a.set_y(top - 0.25 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: amusing or satisfying?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("AMUSING", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("SATISFYING?", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.0)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = meter_mystery(0.9).to_edge(LEFT, buff=0.7)
        a.set_y(-config.frame_height / 2 + 0.3 + a.height / 2)
        word = bold("HUMOROUS = ?", 84, YEL, stroke=11).next_to(a, RIGHT, buff=0.5)
        word.set_y(a.get_y() + 0.7)
        self.add(a, glow(word, YEL, w=26), word, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("HUMOROUS = ?  (synonym)", 34, ROSE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 170, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#881337", "#F43F5E")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("HUMOROUS", 120, YEL, stroke=12)
        h2 = amb("ማለት ምን?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.4))
        a = meter_mystery(1.15).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("SYNONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
