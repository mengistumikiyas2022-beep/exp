"""2017 SAT Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (eye, trophy, fort, shield, cracked vase, debate bubbles, no-sign).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: INVINCIBLE ↔ ? beside an eye with a big yellow ? (is it about SEEING?) — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "antonym: invincible"
FUCH = "#E879F9"       # INVINCIBLE
TEAL = "#2DD4BF"       # VIS = see
GOLD = "#FBBF24"       # VINC = conquer
INKC = "#E5E7EB"


# =============================================================== drawings (shared with scenes.py)
def eye(s=1.0, color=TEAL, slashed=False, fill="#0B2A2A"):
    """an almond eye (iris + pupil); slashed=True draws a bar across it (in-VIS-ible: cannot be seen)."""
    top = ArcBetweenPoints(LEFT * 1.0, RIGHT * 1.0, angle=-PI * 0.55)
    bot = ArcBetweenPoints(RIGHT * 1.0, LEFT * 1.0, angle=-PI * 0.55)
    lid = VMobject(stroke_color=color, stroke_width=6, fill_color=fill, fill_opacity=1)
    lid.set_points(np.concatenate([top.points, bot.points]))
    iris = Circle(radius=0.36, stroke_width=0, fill_color=color, fill_opacity=1)
    pupil = Circle(radius=0.16, stroke_width=0, fill_color=BLK, fill_opacity=1)
    shine = Circle(radius=0.06, stroke_width=0, fill_color=WHITE, fill_opacity=1).move_to([0.1, 0.1, 0])
    g = VGroup(lid, iris, pupil, shine)
    if slashed:
        g.add(Line([-1.0, -0.7, 0], [1.0, 0.7, 0], stroke_color=INKC, stroke_width=9))
        for m in (iris, pupil, shine):
            m.set_opacity(0.35)
    return g.scale(s)


def trophy(s=1.0, color=GOLD):
    cup = Polygon([-0.55, 0.6, 0], [0.55, 0.6, 0], [0.35, -0.15, 0], [-0.35, -0.15, 0], fill_color=color,
                  fill_opacity=1, stroke_color=INKC, stroke_width=3)
    hl = Arc(radius=0.24, start_angle=PI / 2, angle=PI, stroke_color=color, stroke_width=7).move_to([-0.6, 0.3, 0])
    hr = Arc(radius=0.24, start_angle=-PI / 2, angle=PI, stroke_color=color, stroke_width=7).move_to([0.6, 0.3, 0])
    stem = Rectangle(width=0.16, height=0.35, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, -0.32, 0])
    base = RoundedRectangle(corner_radius=0.05, width=0.75, height=0.18, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, -0.58, 0])
    star = Star(5, outer_radius=0.17, inner_radius=0.07, fill_color=BLK, fill_opacity=0.55, stroke_width=0).move_to([0, 0.28, 0])
    return VGroup(hl, hr, cup, stem, base, star).scale(s)


def medal(s=1.0, color=GOLD):
    rib = VGroup(Polygon([-0.35, 0.9, 0], [-0.08, 0.9, 0], [0.12, 0.2, 0], [-0.12, 0.2, 0], fill_color="#3B82F6",
                         fill_opacity=1, stroke_width=0),
                 Polygon([0.35, 0.9, 0], [0.08, 0.9, 0], [-0.12, 0.2, 0], [0.12, 0.2, 0], fill_color="#EF4444",
                         fill_opacity=1, stroke_width=0))
    disc = Circle(radius=0.42, fill_color=color, fill_opacity=1, stroke_color=INKC, stroke_width=3).move_to([0, -0.15, 0])
    one = Text("1", font=LAT, font_size=40, color=BLK, weight=HEAVY).move_to(disc)
    return VGroup(rib, disc, one).scale(s)


def no_sign(s=1.0, color="#FB7185"):
    ring = Circle(radius=0.5, stroke_color=color, stroke_width=10)
    bar = Line(rotate_vector(LEFT * 0.36, -PI / 4), rotate_vector(RIGHT * 0.36, -PI / 4), stroke_color=color,
               stroke_width=10)
    return VGroup(ring, bar).scale(s)


def can_sign(s=1.0, color="#38BDF8"):
    ring = Circle(radius=0.5, stroke_color=color, stroke_width=8, fill_color=color, fill_opacity=0.15)
    tick = VMobject(stroke_color=color, stroke_width=10).set_points_as_corners(
        [[-0.24, 0.0, 0], [-0.06, -0.2, 0], [0.26, 0.22, 0]])
    return VGroup(ring, tick).scale(s)


def fort(s=1.0, color=FUCH):
    """a small castle tower with a flag (f.flag rotates about f.pole_base when it falls)."""
    body = Rectangle(width=1.5, height=1.5, fill_color="#3B1D45", fill_opacity=1, stroke_color=color, stroke_width=4)
    merl = VGroup(*[Square(0.26, fill_color="#3B1D45", fill_opacity=1, stroke_color=color, stroke_width=4)
                    .move_to([-0.62 + 0.413 * k, 0.88, 0]) for k in range(4)])
    door = VGroup(Rectangle(width=0.44, height=0.4, fill_color=BLK, fill_opacity=1, stroke_width=0).move_to([0, -0.55, 0]),
                  Circle(radius=0.22, fill_color=BLK, fill_opacity=1, stroke_width=0).move_to([0, -0.35, 0]))
    win = Rectangle(width=0.18, height=0.3, fill_color=YEL, fill_opacity=0.9, stroke_width=0).move_to([0, 0.3, 0])
    pole = Line([0, 1.0, 0], [0, 1.85, 0], stroke_color=INKC, stroke_width=4)
    flag = Polygon([0, 1.85, 0], [0.62, 1.66, 0], [0, 1.47, 0], fill_color=color, fill_opacity=1, stroke_color=INKC,
                   stroke_width=2)
    g = VGroup(pole, flag, merl, body, door, win).scale(s)
    g.flag, g.pole, g.body = flag, pole, body
    return g


def shield(s=1.0, color="#FB7185", label="IN", size=40):
    pts = [[-0.55, 0.75, 0], [0.55, 0.75, 0], [0.55, 0.05, 0], [0.0, -0.8, 0], [-0.55, 0.05, 0]]
    body = Polygon(*pts, fill_color="#3A1018", fill_opacity=1, stroke_color=color, stroke_width=6)
    body.round_corners(0.12)
    t = Text(label, font=LAT, font_size=size, color=color, weight=HEAVY).move_to([0, 0.12, 0])
    return VGroup(body, t).scale(s)


def vase(s=1.0, color="#FB923C", cracked=True):
    pts = [[-0.2, 0.9, 0], [0.2, 0.9, 0], [0.15, 0.62, 0], [0.55, 0.15, 0], [0.45, -0.6, 0], [-0.45, -0.6, 0],
           [-0.55, 0.15, 0], [-0.15, 0.62, 0]]
    v = Polygon(*pts, fill_color="#3A1E0A", fill_opacity=1, stroke_color=color, stroke_width=5).round_corners(0.08)
    g = VGroup(v)
    if cracked:
        g.add(VMobject(stroke_color=INKC, stroke_width=4).set_points_as_corners(
            [[0.05, 0.62, 0], [-0.12, 0.3, 0], [0.12, 0.05, 0], [-0.1, -0.25, 0], [0.08, -0.5, 0]]))
    return g.scale(s)


def debate(s=1.0, color="#C4B5FD"):
    def bub(sign, flip):
        body = RoundedRectangle(corner_radius=0.25, width=1.0, height=0.7, stroke_color=color, stroke_width=4,
                                fill_color="#1E1638", fill_opacity=1)
        tail = Polygon(body.get_bottom() + LEFT * 0.25 * flip, body.get_bottom() + LEFT * 0.02 * flip,
                       body.get_bottom() + LEFT * 0.4 * flip + DOWN * 0.3, stroke_color=color, stroke_width=4,
                       fill_color="#1E1638", fill_opacity=1)
        t = Text(sign, font=LAT, font_size=40, color=color, weight=HEAVY).move_to(body)
        return VGroup(tail, body, t)
    a = bub("!", 1).move_to([-0.55, 0.25, 0])
    b = bub("?", -1).move_to([0.55, -0.25, 0])
    return VGroup(a, b).scale(s)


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


def eye_mystery(s=1.0):
    """an eye on a dark plate with a big yellow ? — 'is INVINCIBLE about seeing?' (no option, no verdict)."""
    e = outlined(eye(1.0, TEAL), 4)
    plate = Circle(radius=1.45, fill_color=BLK, fill_opacity=0.55, stroke_color=WHITE, stroke_width=6)
    q = bold("?", 150, YEL, stroke=12).move_to(plate.get_corner(UR) + LEFT * 0.15 + DOWN * 0.1)
    grp = VGroup(plate, e.move_to(plate), q).scale(s)
    grp.q = q
    return grp


# ---------------------------------------------------------------- variant A: INVINCIBLE — the opposite?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#4A044E", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("INVINCIBLE", 112, YEL, stroke=13)
        h2 = amb("ተቃራኒው?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 8.2)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("ANTONYM · opposite in meaning", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35,
                                                                                aligned_edge=LEFT)
        a = eye_mystery(1.05).to_edge(RIGHT, buff=0.6)
        a.set_y(top - 0.4 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: visible or conquerable?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("VISIBLE", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("CONQUERABLE?", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.0)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = eye_mystery(0.85).to_edge(LEFT, buff=0.8)
        a.set_y(-config.frame_height / 2 + 0.35 + a.height / 2)
        word = bold("INVINCIBLE ↔ ?", 80, YEL, stroke=11).next_to(a, RIGHT, buff=0.5)
        word.set_y(a.get_y() + 0.65)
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
        topic = bold("INVINCIBLE ↔ ?  (antonym)", 34, FUCH, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#4A044E", "#C026D3")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("INVINCIBLE", 120, YEL, stroke=12)
        h2 = amb("ተቃራኒው?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.4)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = eye_mystery(1.25).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("ANTONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
