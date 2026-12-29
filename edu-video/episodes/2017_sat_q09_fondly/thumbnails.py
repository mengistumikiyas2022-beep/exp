"""2017 SAT Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (heart, broken heart, snowflake, sun, person, grandmother).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: FONDLY ↔ ? beside a warm heart with a big yellow ? — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "antonym: fondly"
FUCH = "#E879F9"       # FONDLY
ROSE = "#FB7185"       # FOND = love / warm
ICE = "#60A5FA"        # cold end of the scale
INKC = "#E5E7EB"


# =============================================================== drawings (shared with scenes.py)
def _heart_pts(n=72):
    ts = np.linspace(0, TAU, n, endpoint=False)
    xs = 16 * np.sin(ts) ** 3
    ys = 13 * np.cos(ts) - 5 * np.cos(2 * ts) - 2 * np.cos(3 * ts) - np.cos(4 * ts)
    return [np.array([x / 17.0, y / 17.0 + 0.1, 0.0]) for x, y in zip(xs, ys)]


def heart(s=1.0, color=ROSE, fill=None):
    """a filled heart about 2 units wide (scaled by s)."""
    h = Polygon(*_heart_pts(), fill_color=fill or color, fill_opacity=1, stroke_color=INKC, stroke_width=3)
    shine = Ellipse(width=0.28, height=0.16, stroke_width=0, fill_color=WHITE, fill_opacity=0.45).rotate(0.6)
    shine.move_to([-0.45, 0.42, 0])
    return VGroup(h, shine).scale(s)


def broken_heart(s=1.0, color=ICE):
    """a heart split by a zigzag crack, the two halves pulled apart (dislike / hatred)."""
    pts = _heart_pts(96)
    crack = [[0.0, 0.72, 0], [-0.12, 0.45, 0], [0.1, 0.15, 0], [-0.1, -0.15, 0], [0.06, -0.45, 0], [0.0, -0.9, 0]]
    left = [p for p in pts if p[0] <= 0] + [np.array(q) for q in reversed(crack)]
    right = [p for p in pts if p[0] >= 0] + [np.array(q) for q in crack]
    lh = Polygon(*left, fill_color=color, fill_opacity=1, stroke_color=INKC, stroke_width=3).shift(LEFT * 0.1 + DOWN * 0.04)
    rh = Polygon(*right, fill_color=color, fill_opacity=1, stroke_color=INKC, stroke_width=3).shift(RIGHT * 0.1)
    rh.rotate(-0.12, about_point=[0.0, -0.9, 0])
    return VGroup(lh, rh).scale(s)


def snowflake(s=1.0, color=ICE):
    arms = VGroup()
    for k in range(6):
        a = k * PI / 3
        d = np.array([np.cos(a), np.sin(a), 0])
        arm = VGroup(Line(ORIGIN, d * 0.6, stroke_color=color, stroke_width=6))
        for f in (0.32, 0.48):
            b = d * f
            for sgn in (1, -1):
                v = rotate_vector(d, sgn * PI / 4) * 0.16
                arm.add(Line(b, b + v, stroke_color=color, stroke_width=5))
        arms.add(arm)
    return arms.scale(s)


def sun(s=1.0, color="#FB923C"):
    disc = Circle(radius=0.32, fill_color=color, fill_opacity=1, stroke_color=INKC, stroke_width=3)
    rays = VGroup(*[Line(rotate_vector(RIGHT * 0.42, a), rotate_vector(RIGHT * 0.6, a), stroke_color=color,
                         stroke_width=6) for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(rays, disc).scale(s)


def person(s=1.0, color="#93C5FD", elder=False):
    """a simple bust: head + shoulders; elder=True adds a grey bun and a walking stick (grandmother)."""
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.8, fill_color=color, fill_opacity=1,
                            stroke_color=INKC, stroke_width=3).move_to([0, -0.35, 0])
    head = Circle(radius=0.27, fill_color="#C08A5B", fill_opacity=1, stroke_color=INKC, stroke_width=3).move_to([0, 0.35, 0])
    g = VGroup(body, head)
    if elder:
        hair = VGroup(Circle(radius=0.15, fill_color="#D1D5DB", fill_opacity=1, stroke_color=INKC, stroke_width=2)
                      .move_to([0, 0.68, 0]),
                      Arc(radius=0.29, start_angle=PI * 0.1, angle=PI * 0.8, stroke_color="#D1D5DB", stroke_width=8)
                      .move_to([0, 0.5, 0]))
        cane = VGroup(Line([0.62, 0.0, 0], [0.62, -0.78, 0], stroke_color="#A16207", stroke_width=6),
                      Arc(radius=0.1, start_angle=0, angle=PI, stroke_color="#A16207", stroke_width=6)
                      .move_to([0.52, 0.04, 0]))
        g.add(hair, cane)
    return g.scale(s)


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


def heart_mystery(s=1.0):
    """a warm heart on a dark plate with a big yellow ? — 'what is the opposite of love?' (no option, no verdict)."""
    h = outlined(heart(0.78, ROSE), 4)
    plate = Circle(radius=1.45, fill_color=BLK, fill_opacity=0.55, stroke_color=WHITE, stroke_width=6)
    q = bold("?", 150, YEL, stroke=12).move_to(plate.get_corner(UR) + LEFT * 0.15 + DOWN * 0.1)
    grp = VGroup(plate, h.move_to(plate), q).scale(s)
    grp.q = q
    return grp


# ---------------------------------------------------------------- variant A: FONDLY — the opposite?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#F43F5E")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("FONDLY", 132, YEL, stroke=13)
        h2 = amb("ተቃራኒው?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 7.6)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("ANTONYM · opposite in meaning", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35,
                                                                                aligned_edge=LEFT)
        a = heart_mystery(1.05).to_edge(RIGHT, buff=0.6)
        a.set_y(top - 0.4 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: hatred or affectionate?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("HATRED", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("AFFECTIONATE?", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.0)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = heart_mystery(0.85).to_edge(LEFT, buff=0.8)
        a.set_y(-config.frame_height / 2 + 0.35 + a.height / 2)
        word = bold("FONDLY ↔ ?", 84, YEL, stroke=11).next_to(a, RIGHT, buff=0.5)
        word.set_y(a.get_y() + 0.65)
        self.add(a, glow(word, YEL, w=26), word, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#7C2D12", "#E11D48")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("FONDLY ↔ ?  (antonym)", 36, "#FDE68A", stroke=8).next_to(head, DOWN, buff=0.35,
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
        background(self, "#831843", "#F43F5E")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("FONDLY", 130, YEL, stroke=12)
        h2 = amb("ተቃራኒው?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = heart_mystery(1.25).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("ANTONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
