"""2017 SAT Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the vehicle / building drawings shared with scenes.py (scenes.py imports them from here).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the blank is a big yellow ?, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, red "Q4" tag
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
QNO, YEAR, TOPIC = 4, "2017", "analogy: automobile : garage"
ORANGE, BLUE = "#FB923C", "#38BDF8"
DARK = "#0B1220"


# =============================================================== drawings (side view, bottom-centre at the origin)
def _rect(w, h, fill, x=0.0, y=0.0, stroke=None, sw=0, op=1.0):
    r = Rectangle(width=w, height=h, fill_color=fill, fill_opacity=op, stroke_color=stroke or fill, stroke_width=sw)
    return r.move_to([x, y + h / 2, 0])


def wheel(r, x, y=0.0):
    return VGroup(Circle(radius=r, fill_color="#111827", fill_opacity=1, stroke_color="#374151", stroke_width=3),
                  Circle(radius=r * 0.45, fill_color="#9CA3AF", fill_opacity=1, stroke_width=0)).move_to([x, y + r, 0])


def car(s=1.0):
    """small orange sedan facing right, ~1.65 x 0.95."""
    body = RoundedRectangle(corner_radius=0.14, width=1.6, height=0.42, fill_color="#F97316", fill_opacity=1,
                            stroke_width=0).move_to([0, 0.37, 0])
    cabin = Polygon([-0.5, 0.55, 0], [-0.28, 0.92, 0], [0.32, 0.92, 0], [0.58, 0.55, 0], fill_color="#EA580C",
                    fill_opacity=1, stroke_width=0)
    w1 = Polygon([-0.41, 0.6, 0], [-0.25, 0.86, 0], [0.0, 0.86, 0], [0.0, 0.6, 0], fill_color="#BAE6FD", fill_opacity=1,
                 stroke_width=0)
    w2 = Polygon([0.06, 0.6, 0], [0.06, 0.86, 0], [0.29, 0.86, 0], [0.48, 0.6, 0], fill_color="#BAE6FD", fill_opacity=1,
                 stroke_width=0)
    light = Ellipse(width=0.1, height=0.08, fill_color="#FDE047", fill_opacity=1, stroke_width=0).move_to([0.77, 0.43, 0])
    wheels = VGroup(wheel(0.18, -0.48), wheel(0.18, 0.5))
    g = VGroup(cabin, w1, w2, body, light, wheels).scale(s, about_point=ORIGIN)
    g.wheels = wheels
    return g


def truck(s=1.0):
    """delivery truck facing right (grey box + yellow cab), ~2.3 x 1.25."""
    box = _rect(1.65, 1.0, "#CBD5E1", x=-0.42, y=0.3, stroke="#64748B", sw=3)
    stripe = _rect(1.65, 0.1, "#F97316", x=-0.42, y=0.62)
    cab = Polygon([0.45, 0.3, 0], [0.45, 1.05, 0], [0.82, 1.05, 0], [1.08, 0.68, 0], [1.08, 0.3, 0], fill_color="#EAB308",
                  fill_opacity=1, stroke_color="#A16207", stroke_width=3)
    win = Polygon([0.53, 0.66, 0], [0.53, 0.96, 0], [0.79, 0.96, 0], [0.98, 0.68, 0], fill_color="#BAE6FD", fill_opacity=1,
                  stroke_width=0)
    chassis = _rect(2.15, 0.12, "#374151", x=-0.08, y=0.2)
    light = Ellipse(width=0.08, height=0.1, fill_color="#FDE047", fill_opacity=1, stroke_width=0).move_to([1.07, 0.42, 0])
    wheels = VGroup(wheel(0.18, -1.0), wheel(0.18, -0.6), wheel(0.18, 0.78))
    g = VGroup(chassis, box, stripe, cab, win, light, wheels).scale(s, about_point=ORIGIN)
    g.wheels = wheels
    return g


def train(s=1.0):
    """purple locomotive + one carriage facing right, ~2.6 x 1.05 (wheels sit on the rail at y = 0)."""
    car_ = _rect(1.15, 0.72, "#7C3AED", x=-0.75, y=0.2, stroke="#4C1D95", sw=3)
    wins = VGroup(*[_rect(0.2, 0.2, "#FDE68A", x=-1.12 + 0.37 * k, y=0.58) for k in range(3)])
    loco = _rect(1.0, 0.68, "#A78BFA", x=0.42, y=0.2, stroke="#5B21B6", sw=3)
    cabw = _rect(0.26, 0.24, "#BAE6FD", x=0.15, y=0.55)
    nose = Polygon([0.92, 0.2, 0], [0.92, 0.88, 0], [1.02, 0.88, 0], [1.28, 0.5, 0], [1.28, 0.2, 0], fill_color="#8B5CF6",
                   fill_opacity=1, stroke_color="#5B21B6", stroke_width=3)
    chim = _rect(0.14, 0.2, "#4C1D95", x=0.65, y=0.88)
    light = Dot([1.22, 0.42, 0], radius=0.05, color="#FDE047")
    coup = Line([-0.17, 0.3, 0], [-0.08, 0.3, 0], stroke_color="#374151", stroke_width=5)
    wheels = VGroup(*[wheel(0.1, x) for x in (-1.15, -0.4, 0.1, 0.45, 0.85, 1.12)])
    g = VGroup(car_, wins, loco, cabw, nose, chim, light, coup, wheels).scale(s, about_point=ORIGIN)
    g.wheels = wheels
    return g


def airplane(s=1.0):
    """white airliner facing right with an orange tail, ~3.2 x 1.6 (wheels on the ground at y = 0)."""
    fus = RoundedRectangle(corner_radius=0.22, width=2.5, height=0.46, fill_color="#E5E7EB", fill_opacity=1,
                           stroke_width=0).move_to([-0.05, 0.75, 0])
    nose = Ellipse(width=0.7, height=0.46, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0).move_to([1.15, 0.75, 0])
    cone = Polygon([-1.25, 0.98, 0], [-1.25, 0.56, 0], [-1.62, 0.9, 0], [-1.62, 0.98, 0], fill_color="#E5E7EB",
                   fill_opacity=1, stroke_width=0)
    fin = Polygon([-0.95, 0.97, 0], [-1.38, 1.6, 0], [-1.62, 1.6, 0], [-1.55, 0.97, 0], fill_color="#F97316",
                  fill_opacity=1, stroke_width=0)
    stab = Polygon([-1.1, 0.86, 0], [-1.68, 0.8, 0], [-1.62, 0.72, 0], [-1.15, 0.76, 0], fill_color="#CBD5E1",
                   fill_opacity=1, stroke_width=0)
    stripe = _rect(2.6, 0.05, "#F97316", x=-0.1, y=0.62)
    wins = VGroup(*[Dot([x, 0.83, 0], radius=0.035, color="#1E3A8A") for x in np.linspace(-0.95, 0.85, 12)])
    cock = Polygon([1.2, 0.82, 0], [1.33, 0.82, 0], [1.42, 0.74, 0], [1.2, 0.74, 0], fill_color="#1E3A8A", fill_opacity=1,
                   stroke_width=0)
    wing = Polygon([0.3, 0.68, 0], [-0.4, 0.68, 0], [-0.85, 0.3, 0], [-0.6, 0.3, 0], fill_color="#94A3B8", fill_opacity=1,
                   stroke_width=0)
    eng = Ellipse(width=0.46, height=0.2, fill_color="#64748B", fill_opacity=1, stroke_width=0).move_to([-0.1, 0.48, 0])
    struts = VGroup(Line([0.95, 0.55, 0], [0.95, 0.18, 0]), Line([-0.35, 0.55, 0], [-0.35, 0.18, 0])).set_stroke("#475569", 4)
    gear = VGroup(wheel(0.09, 0.95), wheel(0.09, -0.35))
    g = VGroup(stab, fin, cone, fus, nose, stripe, wins, cock, struts, gear, eng, wing).scale(s, about_point=ORIGIN)
    g.gear = VGroup(struts, gear)
    return g


def ship(s=1.0):
    """navy cargo ship facing right; its wooden DECK is the floor plank on top of the hull (g.deck). ~2.5 x 1.25."""
    hull = Polygon([-1.2, 0.42, 0], [1.25, 0.42, 0], [0.95, 0, 0], [-1.0, 0, 0], fill_color="#1E3A8A", fill_opacity=1,
                   stroke_color="#0F172A", stroke_width=3)
    deck = _rect(2.45, 0.1, "#B45309", x=0.02, y=0.42, stroke="#78350F", sw=2)
    cabin = _rect(0.85, 0.36, "#F1F5F9", x=-0.45, y=0.52)
    wins = VGroup(*[Dot([x, 0.72, 0], radius=0.04, color="#1E3A8A") for x in (-0.7, -0.45, -0.2)])
    funnel = _rect(0.2, 0.3, "#FACC15", x=-0.45, y=0.88)
    mast = Line([0.6, 0.52, 0], [0.6, 1.25, 0], stroke_color="#CBD5E1", stroke_width=4)
    flag = Polygon([0.6, 1.25, 0], [0.88, 1.17, 0], [0.6, 1.09, 0], fill_color="#EF4444", fill_opacity=1, stroke_width=0)
    g = VGroup(hull, deck, cabin, wins, funnel, mast, flag).scale(s, about_point=ORIGIN)
    g.deck = deck
    return g


def plank(s=1.0):
    """a loose wooden plank: what a 'deck' is made of. ~1.5 x 0.16."""
    board = _rect(1.5, 0.16, "#B45309", y=0, stroke="#78350F", sw=3)
    grain = VGroup(Line([-0.6, 0.06, 0], [0.1, 0.06, 0]), Line([-0.2, 0.11, 0], [0.55, 0.11, 0])).set_stroke("#FBBF24", 2)
    nails = VGroup(*[Dot([x, 0.08, 0], radius=0.025, color="#1C1917") for x in (-0.66, 0.66)])
    return VGroup(board, grain, nails).scale(s, about_point=ORIGIN)


def garage(s=1.0, door_open=True):
    """grey garage with a red roof and a roll-up door (g.door; g.door_closed is the closed shape)."""
    walls = _rect(2.3, 1.25, "#475569", stroke="#1E293B", sw=3)
    roof = Polygon([-1.3, 1.25, 0], [1.3, 1.25, 0], [0, 1.8, 0], fill_color="#7F1D1D", fill_opacity=1,
                   stroke_color="#450A0A", stroke_width=3)
    hole = _rect(1.9, 1.0, DARK)
    door = VGroup(_rect(1.9, 1.0, "#CBD5E1", stroke="#64748B", sw=2),
                  *[Line([-0.93, y, 0], [0.93, y, 0], stroke_color="#94A3B8", stroke_width=2) for y in (0.2, 0.4, 0.6, 0.8)])
    g = VGroup(walls, roof, hole, door).scale(s, about_point=ORIGIN)
    g.door_closed = door.copy()
    if door_open:
        door.stretch(0.06, 1, about_edge=UP)
    g.door, g.hole = door, hole
    return g


def depot(s=1.0):
    """long train shed with roof lights and a wide opening on the right (g.hole)."""
    walls = _rect(2.6, 1.15, "#57534E", stroke="#292524", sw=3)
    roof = Polygon([-1.42, 1.15, 0], [1.42, 1.15, 0], [1.1, 1.55, 0], [-1.1, 1.55, 0], fill_color="#292524", fill_opacity=1,
                   stroke_width=0)
    lights = VGroup(*[_rect(0.16, 0.12, "#FDE68A", x=x, y=1.27) for x in np.linspace(-0.85, 0.85, 6)])
    hole = _rect(2.15, 0.95, DARK, x=0.1)
    g = VGroup(walls, roof, lights, hole).scale(s, about_point=ORIGIN)
    g.hole = hole
    return g


def rails(x0, x1, y=0.0, buffer=True, s=1.0):
    rail = Line([x0, y + 0.02 * s, 0], [x1, y + 0.02 * s, 0], stroke_color="#94A3B8", stroke_width=5)
    n = max(2, int((x1 - x0) / (0.2 * s)))
    ties = VGroup(*[Rectangle(width=0.07 * s, height=0.08 * s, fill_color="#78350F", fill_opacity=1, stroke_width=0)
                    .move_to([x, y - 0.03 * s, 0]) for x in np.linspace(x0 + 0.05, x1 - 0.05, n)])
    g = VGroup(ties, rail)
    if buffer:
        stop = VGroup(Rectangle(width=0.14 * s, height=0.34 * s, fill_color="#EF4444", fill_opacity=1, stroke_width=0),
                      Rectangle(width=0.14 * s, height=0.08 * s, fill_color=WHITE, fill_opacity=1, stroke_width=0))
        stop.move_to([x1 + 0.07 * s, y + 0.17 * s, 0])
        g.add(stop)
        g.stop = stop
    return g


def harbour(s=1.0):
    """quay + crane + a strip of water (the ship floats at x ≈ 0.3, bottom y ≈ -0.05)."""
    water = _rect(2.4, 0.32, "#0EA5E9", x=0.3, y=-0.25, op=0.85)
    waves = VGroup(*[Arc(radius=0.1, start_angle=0, angle=PI, stroke_color="#E0F2FE", stroke_width=3).move_to([x, 0.0, 0])
                     for x in np.linspace(-0.6, 1.2, 6)])
    quay = _rect(0.6, 0.5, "#78716C", x=-1.2, y=-0.25, stroke="#44403C", sw=3)
    crane = VGroup(Line([-1.25, 0.25, 0], [-1.25, 1.5, 0]), Line([-1.25, 1.5, 0], [-0.25, 1.5, 0]),
                   Line([-0.45, 1.5, 0], [-0.45, 1.15, 0])).set_stroke("#F59E0B", 5)
    g = VGroup(water, waves, quay, crane).scale(s, about_point=ORIGIN)
    g.water = water
    return g


def hangar(s=1.0):
    """big arched aircraft hangar; sliding door panels start pushed into the side pockets (g.doors),
    g.doors_closed is their closed shape; g.hole the dark opening."""
    W, H = 4.4, 2.6
    shell = Polygon(*[[W / 2 * np.cos(a), H * np.sin(a), 0] for a in np.linspace(0, PI, 48)], fill_color="#64748B",
                    fill_opacity=1, stroke_color="#1E293B", stroke_width=4)
    ribs = VGroup(*[Polygon(*[[k * W / 2 * np.cos(a), k * H * np.sin(a), 0] for a in np.linspace(0, PI, 40)])
                    for k in (0.93, 0.86)]).set_fill(opacity=0).set_stroke("#94A3B8", 2, opacity=0.6)
    hole = _rect(3.4, 1.7, DARK)
    def panel(w):
        p = VGroup(_rect(w, 1.7, "#CBD5E1", stroke="#475569", sw=2))
        p.add(*[Line([x, 0.05, 0], [x, 1.65, 0], stroke_color="#94A3B8", stroke_width=2) for x in np.linspace(-w / 2 + 0.25, w / 2 - 0.25, 4)])
        return p
    closed = VGroup(panel(1.7).shift(LEFT * 0.85), panel(1.7).shift(RIGHT * 0.85))
    doors = closed.copy()
    doors[0].stretch(0.16, 0, about_edge=LEFT)
    doors[1].stretch(0.16, 0, about_edge=RIGHT)
    plate = RoundedRectangle(corner_radius=0.08, width=1.5, height=0.34, fill_color="#0F172A", fill_opacity=1,
                             stroke_color=BLUE, stroke_width=3).move_to([0, 2.05, 0])
    sign = VGroup(plate, Text("HANGAR", font=LAT, font_size=22, color=BLUE, weight=BOLD).move_to(plate))
    g = VGroup(shell, ribs, hole, sign, doors).scale(s, about_point=ORIGIN)
    closed.scale(s, about_point=ORIGIN)
    g.doors, g.doors_closed, g.hole, g.sign = doors, closed, hole, sign
    return g


def on_ground(m, x, y):
    m.move_to([x, m.get_center()[1], 0])
    m.shift(RIGHT * (x - m.get_center()[0]) + UP * (y - m.get_bottom()[1]))
    return m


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


def analogy(s=1.0):
    """CAR + GARAGE over ? + HANGAR (the blank is a big yellow ?)."""
    c = outlined(car(1.0))
    gr = outlined(garage(0.75, door_open=True))
    c1 = bold(":", 110, WHITE, stroke=10)
    row1 = VGroup(c, c1, gr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
    q = bold("?", 150, YEL, stroke=14)
    hg = outlined(hangar(0.5))
    c2 = bold(":", 110, WHITE, stroke=10)
    row2 = VGroup(q, c2, hg).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
    row2.next_to(row1, DOWN, buff=0.45)
    c1.set_y(c.get_y()); c2.set_x(c1.get_x()); q.set_x(c.get_x()); hg.set_x(gr.get_x()); c2.set_y(q.get_y())
    g = VGroup(row1, row2).scale(s)
    g.q = q
    return g


# ---------------------------------------------------------------- variant A: who goes in the hangar?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("HANGAR", 110, YEL, stroke=12)
        h2 = amb("ውስጥ ማን?", 104)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("AUTOMOBILE : GARAGE = ? : HANGAR", 28, WHITE, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        a = analogy(0.9).to_edge(RIGHT, buff=0.6)
        a.set_y(top - 0.35 - a.height / 2)
        self.add(glow(a.q, YEL, w=30), a, head, sub, band)


# ---------------------------------------------------------------- variant B: truck or airplane?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("TRUCK", 104, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("AIRPLANE", 104, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, config.frame_width - 1.2)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        hg = outlined(hangar(1.05))
        on_ground(hg, -2.4, -config.frame_height / 2 + 0.35)
        q = bold("?", 230, YEL, stroke=14).move_to(hg.hole)
        self.add(hg, glow(q, YEL, w=30), q, row, band)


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
        topic = bold("AUTOMOBILE : GARAGE ; ____ : HANGAR", 26, ORANGE, stroke=8).next_to(head, DOWN, buff=0.35,
                                                                                         aligned_edge=LEFT)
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
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("HANGAR", 120, YEL, stroke=12)
        h2 = amb("ውስጥ ማን?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        head.scale_to_fit_width(min(head.width, 6.6))
        a = analogy(1.2).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("ANALOGY · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(glow(a.q, YEL, w=30), a, head, topic, band)
