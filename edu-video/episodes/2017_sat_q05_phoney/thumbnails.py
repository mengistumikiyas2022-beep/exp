"""2017 SAT Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the banknote / lamp / stamp drawings shared with scenes.py (scenes.py imports them from here).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the banknote's watermark window holds a big yellow ?, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q5" tag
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
QNO, YEAR, TOPIC = 5, "2017", "synonym: phoney"
FUCHSIA = "#E879F9"
NOTE_FILL, NOTE_INK, NOTE_WIN = "#9FD8B4", "#14532D", "#ECFDF5"


# =============================================================== drawings
def banknote(s=1.0, watermark=True):
    """a generic paper note (~4.2 x 2.0): corner numbers, a round guilloche seal, a clear window on the left
    (g.window) holding a watermark star (g.wm, invisible until held to the light). watermark=False: no star."""
    W, H = 4.2, 2.0
    paper = RoundedRectangle(corner_radius=0.14, width=W, height=H, fill_color=NOTE_FILL, fill_opacity=1,
                             stroke_color=NOTE_INK, stroke_width=4)
    inner = RoundedRectangle(corner_radius=0.08, width=W - 0.26, height=H - 0.26, stroke_color=NOTE_INK,
                             stroke_width=2).set_fill(opacity=0)
    window = Ellipse(width=1.05, height=1.3, fill_color=NOTE_WIN, fill_opacity=1, stroke_color=NOTE_INK,
                     stroke_width=2).move_to([-1.15, 0, 0])
    wm = Star(5, outer_radius=0.38, inner_radius=0.16, fill_color=NOTE_INK, fill_opacity=0,
              stroke_width=0).move_to(window)
    seal = VGroup(*[Circle(radius=r, stroke_color=NOTE_INK, stroke_width=2) for r in (0.55, 0.42, 0.29)])
    seal.add(*[Line(ORIGIN, rotate_vector(RIGHT * 0.55, a), stroke_color=NOTE_INK, stroke_width=1.5)
               for a in np.linspace(0, TAU, 16, endpoint=False)])
    seal.move_to([0.75, 0, 0])
    n1 = Text("100", font=LAT, font_size=34, color=NOTE_INK, weight=HEAVY).move_to([1.6, 0.6, 0])
    n2 = Text("100", font=LAT, font_size=34, color=NOTE_INK, weight=HEAVY).move_to([-0.15, -0.62, 0])
    bars = VGroup(*[Line([1.25 + 0.1 * i, -0.75, 0], [1.25 + 0.1 * i, -0.45, 0], stroke_color=NOTE_INK,
                         stroke_width=2) for i in range(6)])
    g = VGroup(paper, inner, window, seal, n1, n2, bars)
    if watermark:
        g.add(wm)
    g.scale(s)
    g.window, g.wm, g.paper = window, wm, paper
    return g


def lamp(s=1.0):
    """an inspection lamp hanging from above: arm, shade (g.shade), bulb (g.bulb). Bottom-centre at the origin."""
    shade = Polygon([-0.75, 0, 0], [0.75, 0, 0], [0.32, 0.6, 0], [-0.32, 0.6, 0], fill_color="#475569",
                    fill_opacity=1, stroke_color="#1E293B", stroke_width=3)
    arm = Line([0, 0.6, 0], [0, 1.2, 0], stroke_color="#94A3B8", stroke_width=6)
    bulb = Ellipse(width=0.5, height=0.22, fill_color="#FEF9C3", fill_opacity=1, stroke_width=0).move_to([0, 0, 0])
    g = VGroup(arm, shade, bulb).scale(s, about_point=ORIGIN)
    g.shade, g.bulb = shade, bulb
    return g


def light_cone(lmp, target, color=YEL, opacity=0.16):
    """a soft cone from the lamp shade down over `target`."""
    a, b = lmp.shade.get_corner(DL), lmp.shade.get_corner(DR)
    c, d = target.get_corner(UR) + RIGHT * 0.25, target.get_corner(UL) + LEFT * 0.25
    c[1] = d[1] = target.get_bottom()[1] - 0.1
    return Polygon(a, b, c, d, fill_color=color, fill_opacity=opacity, stroke_width=0)


def stamp(text, color=FUCHSIA, size=46, font=LAT, angle=0.2):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.5, height=t.height + 0.36, stroke_color=color,
                           stroke_width=7, fill_color=color, fill_opacity=0.12)
    return VGroup(box, t.move_to(box)).rotate(angle)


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


def note_under_lamp(s=1.0):
    """banknote under a glowing lamp with a big yellow ? in its watermark window (no verdict shown)."""
    n = outlined(banknote(1.0, watermark=False), 4)
    lp = lamp(1.0)
    lp.next_to(n, UP, buff=0.55)
    cone = light_cone(lp, n, YEL, 0.3)
    q = bold("?", 120, YEL, stroke=12).move_to(n.window)
    g = VGroup(cone, lp, n, q).scale(s)
    g.q = q
    return g


# ---------------------------------------------------------------- variant A: what does PHONEY mean?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#4A044E", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("PHONEY", 132, YEL, stroke=13)
        h2 = amb("ማለት ምን?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("SYNONYM · closest in meaning", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35,
                                                                               aligned_edge=LEFT)
        a = note_under_lamp(1.0).to_edge(RIGHT, buff=0.6)
        a.set_y(top - 0.3 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: funny or fake?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("FUNNY", 116, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("FAKE?", 116, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.2)).set_x(0)
        row.set_y(top - 0.5 - row.height / 2)
        a = note_under_lamp(0.78).to_edge(LEFT, buff=0.7)
        a.set_y(-config.frame_height / 2 + 0.25 + a.height / 2)
        word = bold("PHONEY = ?", 84, YEL, stroke=11).next_to(a, RIGHT, buff=0.6)
        word.set_y(a.get_y() + 0.35)
        self.add(a, glow(word, YEL, w=26), word, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("PHONEY = ?  (synonym)", 34, FUCHSIA, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#4A044E", "#C026D3")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("PHONEY", 130, YEL, stroke=12)
        h2 = amb("ማለት ምን?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        a = note_under_lamp(1.25).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("SYNONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
