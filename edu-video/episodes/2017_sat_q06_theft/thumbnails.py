"""2017 SAT Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the night-scene drawings shared with scenes.py (house, moon, person, bag, bubbles, two-faced mask).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a night house, a figure walking off with a bag, a big yellow ? — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q6" tag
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
QNO, YEAR, TOPIC = 6, "2017", "synonym: theft"
ORANGE = "#FB923C"
INKC = "#ECEFF4"


# =============================================================== drawings
def house(s=1.0, lit=True):
    """a small house, bottom-centre at the origin: walls, roof, door (g.door), lit window (g.win)."""
    walls = Rectangle(width=2.4, height=1.55, fill_color="#334155", fill_opacity=1, stroke_color="#0F172A",
                      stroke_width=3).move_to([0, 0.775, 0])
    roof = Polygon([-1.45, 1.55, 0], [1.45, 1.55, 0], [0, 2.55, 0], fill_color="#9A3412", fill_opacity=1,
                   stroke_color="#0F172A", stroke_width=3)
    door = Rectangle(width=0.55, height=0.95, fill_color="#78350F", fill_opacity=1, stroke_color="#0F172A",
                     stroke_width=3).move_to([-0.55, 0.475, 0])
    knob = Dot([-0.37, 0.45, 0], radius=0.04, color=YEL)
    win = Rectangle(width=0.7, height=0.6, fill_color="#FDE68A" if lit else "#1E293B", fill_opacity=1,
                    stroke_color="#0F172A", stroke_width=3).move_to([0.6, 0.85, 0])
    bars = VGroup(Line(win.get_top(), win.get_bottom()), Line(win.get_left(), win.get_right())).set_stroke("#0F172A", 2)
    g = VGroup(walls, roof, door, knob, win, bars).scale(s, about_point=ORIGIN)
    g.door, g.win, g.walls = door, win, walls
    return g


def moon(s=1.0, color="#FEF3C7"):
    m = Difference(Circle(radius=0.45), Circle(radius=0.4).shift(RIGHT * 0.22 + UP * 0.1),
                   fill_color=color, fill_opacity=1, stroke_width=0)
    return m.scale(s)


def person(s=1.0, body="#1E293B", skin="#A16207", cap=None, outline="#94A3B8"):
    """a simple standing figure, feet at the origin. g.hand = where a carried thing hangs (right hand)."""
    head = Circle(radius=0.26, fill_color=skin, fill_opacity=1, stroke_color=outline, stroke_width=2).move_to([0, 1.62, 0])
    torso = RoundedRectangle(corner_radius=0.18, width=0.62, height=0.82, fill_color=body, fill_opacity=1,
                             stroke_color=outline, stroke_width=2).move_to([0, 0.98, 0])
    legs = VGroup(Line([-0.15, 0.6, 0], [-0.2, 0.0, 0]), Line([0.15, 0.6, 0], [0.2, 0.0, 0])).set_stroke(outline, 7)
    arms = VGroup(Line([-0.3, 1.3, 0], [-0.45, 0.75, 0]), Line([0.3, 1.3, 0], [0.48, 0.78, 0])).set_stroke(outline, 6)
    parts = [legs, arms, torso, head]
    if cap:
        parts.append(Sector(radius=0.28, start_angle=0, angle=PI, fill_color=cap, fill_opacity=1, stroke_width=0)
                     .move_to([0, 1.76, 0]))
        parts.append(Line([0.05, 1.7, 0], [0.42, 1.7, 0], stroke_color=cap, stroke_width=6))
    g = VGroup(*parts).scale(s, about_point=ORIGIN)
    g.head = head
    g.hand_pt = lambda: arms[1].get_end()
    return g


def bag(s=1.0, tag=True):
    """a sack with a tie and an owner's tag (g.tag) — a little house on it: it belongs to that house."""
    sack = RoundedRectangle(corner_radius=0.22, width=0.8, height=0.75, fill_color="#B45309", fill_opacity=1,
                            stroke_color="#451A03", stroke_width=3)
    neck = Polygon([-0.18, 0.37, 0], [0.18, 0.37, 0], [0.26, 0.58, 0], [-0.26, 0.58, 0], fill_color="#B45309",
                   fill_opacity=1, stroke_color="#451A03", stroke_width=3)
    tie = Line([-0.2, 0.42, 0], [0.2, 0.42, 0], stroke_color=YEL, stroke_width=5)
    g = VGroup(sack, neck, tie)
    if tag:
        card = RoundedRectangle(corner_radius=0.05, width=0.42, height=0.32, fill_color="#F8FAFC", fill_opacity=1,
                                stroke_color="#451A03", stroke_width=2).move_to([0.5, 0.15, 0])
        ic = VGroup(Polygon([-0.1, 0, 0], [0.1, 0, 0], [0, 0.09, 0]), Square(0.13).move_to([0, -0.06, 0]))
        ic.set_fill("#9A3412", 1).set_stroke(width=0).move_to(card)
        string = Line([0.2, 0.42, 0], card.get_top(), stroke_color="#451A03", stroke_width=2)
        g.tag = VGroup(string, card, ic)
        g.add(g.tag)
    g.scale(s)
    return g


def thought_bubble(s=1.0, color=INKC):
    body = Ellipse(width=1.7, height=1.1, fill_color="#0F172A", fill_opacity=1, stroke_color=color, stroke_width=4)
    d1 = Circle(radius=0.12, fill_color="#0F172A", fill_opacity=1, stroke_color=color, stroke_width=3).move_to([-0.55, -0.7, 0])
    d2 = Circle(radius=0.07, fill_color="#0F172A", fill_opacity=1, stroke_color=color, stroke_width=3).move_to([-0.75, -0.92, 0])
    g = VGroup(d2, d1, body).scale(s)
    g.body = body
    return g


def speech_bubble(s=1.0, color=INKC, flip=False):
    body = RoundedRectangle(corner_radius=0.25, width=1.5, height=0.85, fill_color="#0F172A", fill_opacity=1,
                            stroke_color=color, stroke_width=4)
    tail = Polygon([-0.35, -0.4, 0], [-0.05, -0.4, 0], [-0.5, -0.75, 0], fill_color="#0F172A", fill_opacity=1,
                   stroke_color=color, stroke_width=4)
    cover = Line([-0.33, -0.42, 0], [-0.07, -0.42, 0], stroke_color="#0F172A", stroke_width=6)
    g = VGroup(tail, body, cover)
    if flip:
        g.flip(UP)
    g.scale(s)
    g.body = body
    return g


def two_face(s=1.0, color="#F472B6"):
    """a two-faced mask: the left half smiles, the right half frowns (says one thing, does another)."""
    left = Sector(radius=1.0, start_angle=PI / 2, angle=PI, fill_color="#FDE68A", fill_opacity=1, stroke_width=0)
    right = Sector(radius=1.0, start_angle=-PI / 2, angle=PI, fill_color="#475569", fill_opacity=1, stroke_width=0)
    rim = Circle(radius=1.0, stroke_color=color, stroke_width=5)
    split = Line(UP, DOWN, stroke_color=color, stroke_width=3)
    eyes = VGroup(Dot([-0.4, 0.25, 0], radius=0.09, color=BLK), Dot([0.4, 0.25, 0], radius=0.09, color=INKC))
    smile = ArcBetweenPoints([-0.62, -0.25, 0], [-0.08, -0.4, 0], angle=PI / 3).set_stroke(BLK, 5)
    frown = ArcBetweenPoints([0.08, -0.48, 0], [0.62, -0.38, 0], angle=-PI / 3).set_stroke(INKC, 5)
    return VGroup(left, right, rim, split, eyes, smile, frown).scale(s)


def night_scene(s=1.0, thief=True, with_bag=True):
    """house + moon + stars, and a figure walking off with the house's bag (for the thumbnails)."""
    h = house(1.0)
    mn = moon(0.9).move_to([1.7, 2.7, 0])
    stars = VGroup(*[Star(5, outer_radius=0.07, inner_radius=0.03, fill_color="#FEF9C3", fill_opacity=1,
                          stroke_width=0).move_to(p) for p in ([-1.9, 2.5, 0], [-0.9, 3.0, 0], [0.6, 3.1, 0],
                                                               [2.6, 1.8, 0])])
    ground = Line([-2.4, 0, 0], [3.6, 0, 0], stroke_color="#64748B", stroke_width=4)
    g = VGroup(ground, stars, mn, h)
    if thief:
        p = person(1.0, body="#111827", cap="#111827").move_to([2.5, 0.95, 0])
        g.add(p)
        g.thief = p
        if with_bag:
            b = bag(0.75).next_to(p.hand_pt(), DOWN, buff=-0.05).shift(RIGHT * 0.1)
            g.add(b)
            g.bag = b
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


def scene_with_q(s=1.0):
    """the night scene with a big yellow ? over the bag (no verdict shown)."""
    sc = night_scene(1.0)
    outlined(sc.house if hasattr(sc, "house") else sc[3], 4)
    q = bold("?", 130, YEL, stroke=12).next_to(sc.thief, UP, buff=0.05).shift(RIGHT * 0.1)
    g = VGroup(sc, q).scale(s)
    g.q = q
    return g


# ---------------------------------------------------------------- variant A: what does THEFT mean?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("THEFT", 140, YEL, stroke=13)
        h2 = amb("ማለት ምን?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("SYNONYM · closest in meaning", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35,
                                                                               aligned_edge=LEFT)
        a = scene_with_q(1.0)
        a.scale_to_fit_width(5.2).to_edge(RIGHT, buff=0.5)
        a.set_y(top - 0.3 - a.height / 2)
        self.add(a, glow(a.q, YEL, w=30), head, sub, band)


# ---------------------------------------------------------------- variant B: suspicion or burglary?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E1B4B", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        l1 = bold("SUSPICION", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        l2 = bold("BURGLARY?", 100, WHITE, stroke=12)
        col = VGroup(l1, vs, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(LEFT, buff=0.55)
        col.set_y(top - 0.4 - col.height / 2)
        a = scene_with_q(1.0)
        a.scale_to_fit_height(3.4).to_edge(RIGHT, buff=0.6)
        a.set_y(top - 0.3 - a.height / 2)
        word = bold("THEFT = ?", 70, YEL, stroke=10).next_to(a, DOWN, buff=0.25)
        self.add(a, glow(a.q, YEL, w=26), glow(word, YEL, w=22), word, col, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#431407", "#EA580C")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("THEFT = ?  (synonym)", 34, YEL, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("THEFT", 140, YEL, stroke=12)
        h2 = amb("ማለት ምን?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        a = scene_with_q(1.0)
        a.scale_to_fit_width(5.6).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("SYNONYM · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(a, glow(a.q, YEL, w=30), head, topic, band)
