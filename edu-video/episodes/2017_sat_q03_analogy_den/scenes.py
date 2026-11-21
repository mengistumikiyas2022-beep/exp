"""2017 E.C. SAT · Question 3 — analogy NEST : BIRD ; ____ : Lion  (answer D, Den).

Method (builds on Q1/Q2's bridge sentence): here the bridge is "a NEST is the home a BIRD builds and lives in", and
the second pair needs the PROPER NAME of a lion's home, not just any place a lion can be found.
  * a bird gathers twigs and builds its nest (the home and its name belong to that one animal)
  * a gallery of "animal -> its home's proper name" cards: bird NEST, bee HIVE, rabbit BURROW, dog KENNEL, lion ?
  * the lion tries each option on for size: the hive is a real home name but a bee's (and far too small), the backyard
    is a fenced PLACE behind a house, the cave fits the lion but also a bat, a bear and a person (anyone's shelter),
    and the den is the lion's own home: it lies down, the cubs come out -> DEN.
Colour code: animals = orange · home names = blue · a place = grey · "anyone's shelter" (generic) = purple ·
fits = green · fails = red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]
C_ANIMAL = "#FB923C"    # bird, lion, bee … — orange
C_HOME = C_VX           # home names: NEST, HIVE, DEN … — blue
C_PLACE = "#94A3B8"     # backyard: a place — grey
C_ANY = "#C084FC"       # cave: anyone's shelter — purple
C_MATCH = C_VEL         # fits — green
FUR, MANE = "#F59E0B", "#B45309"
SKIN = "#B7794A"
WORDS = {"A": "Hive", "B": "Cave", "C": "Backyard", "D": "Den"}

_vs.SUB_COLOURS += [(r"NEST|HIVE|DEN|Den|Hive|BURROW|KENNEL", C_HOME), (r"BIRD|Lion|LION", C_ANIMAL),
                    (r"Cave", C_ANY), (r"Backyard|place", C_PLACE)]

if PORTRAIT:
    M = dict(ls=0.8, lx=-2.1, hx=1.2, ground=-1.15, own=(-0.3, 1.3), banner=4.9, banner2=4.42, font=22,
             tw=1.5, tray_y=-1.95, hs=0.75)
else:
    M = dict(ls=1.35, lx=-4.6, hx=0.9, ground=-1.72, own=(4.8, 1.65), banner=3.4, banner2=2.85, font=30,
             tw=2.3, tray_y=-2.42, hs=1.3)


# ------------------------------------------------------------------ drawings (each roughly centred on the origin)
def on_ground(m, x, y):
    m.move_to([x, 0, 0])
    m.shift(UP * (y - m.get_bottom()[1]))
    return m


def bird(s=1.0):
    body = Ellipse(width=0.72, height=0.5, fill_color="#60A5FA", fill_opacity=1, stroke_width=0)
    tail = Polygon([-0.3, 0.05, 0], [-0.62, 0.2, 0], [-0.58, -0.08, 0], fill_color="#2563EB", fill_opacity=1,
                   stroke_width=0)
    wing = Ellipse(width=0.42, height=0.22, fill_color="#2563EB", fill_opacity=1, stroke_width=0).rotate(-0.35)
    wing.move_to(LEFT * 0.05 + UP * 0.02)
    head = Circle(radius=0.19, fill_color="#60A5FA", fill_opacity=1, stroke_width=0).move_to(RIGHT * 0.3 + UP * 0.22)
    beak = Polygon([0.45, 0.27, 0], [0.62, 0.21, 0], [0.45, 0.15, 0], fill_color=FUR, fill_opacity=1, stroke_width=0)
    eye = Dot(RIGHT * 0.36 + UP * 0.27, radius=0.035, color="#0F172A")
    g = VGroup(tail, body, wing, head, beak, eye).scale(s)
    g.wing = wing
    return g


def nest(s=1.0, eggs=True, seed=3):
    rng = np.random.default_rng(seed)
    pts = [[0.7 * np.cos(a), 0.32 * np.sin(a), 0] for a in np.linspace(PI, TAU, 24)]
    bowl = Polygon(*pts, fill_color="#92400E", fill_opacity=1, stroke_color="#78350F", stroke_width=3)
    rim = Ellipse(width=1.45, height=0.24, fill_color="#B45309", fill_opacity=1, stroke_color="#78350F", stroke_width=3)
    twigs = VGroup()
    for _ in range(16):
        x = rng.uniform(-0.6, 0.6)
        y = rng.uniform(-0.22, 0.05) * (1 - abs(x) / 0.9)
        a = rng.uniform(-0.5, 0.5)
        twigs.add(Line(LEFT * 0.22, RIGHT * 0.22, stroke_color=rng.choice(["#D97706", "#FBBF24", "#78350F"]),
                       stroke_width=4).rotate(a).move_to([x, y, 0]))
    egg = VGroup(*[Ellipse(width=0.2, height=0.26, fill_color="#E0F2FE", fill_opacity=1, stroke_width=0).move_to([dx, 0.1, 0])
                   for dx in (-0.15, 0.12)]) if eggs else VGroup()
    g = VGroup(egg, rim, bowl, twigs).scale(s)
    g.bowl, g.rim, g.twigs, g.eggs = bowl, rim, twigs, egg
    return g


def bee(s=1.0):
    wings = VGroup(*[Ellipse(width=0.22, height=0.3, fill_color=WHITE, fill_opacity=0.7, stroke_width=0)
                     .rotate(r).move_to([dx, 0.2, 0]) for dx, r in ((-0.06, 0.4), (0.08, -0.3))])
    body = Ellipse(width=0.52, height=0.34, fill_color="#FACC15", fill_opacity=1, stroke_width=0)
    stripes = VGroup(*[Rectangle(width=0.07, height=0.3 - 0.06 * abs(dx) * 4, fill_color="#111827", fill_opacity=1,
                                 stroke_width=0).move_to([dx, 0, 0]) for dx in (-0.08, 0.06)])
    sting = Polygon([-0.25, 0.03, 0], [-0.36, 0, 0], [-0.25, -0.03, 0], fill_color="#111827", fill_opacity=1, stroke_width=0)
    eye = Dot([0.18, 0.04, 0], radius=0.035, color="#111827")
    return VGroup(wings, sting, body, stripes, eye).scale(s)


def hive(s=1.0):
    rings = VGroup(*[RoundedRectangle(corner_radius=0.09, width=w, height=0.2, fill_color="#F59E0B", fill_opacity=1,
                                      stroke_color="#92400E", stroke_width=3) for w in (0.3, 0.58, 0.78, 0.9, 0.96)])
    rings.arrange(DOWN, buff=-0.03)
    hole = Ellipse(width=0.22, height=0.14, fill_color="#1C1917", fill_opacity=1, stroke_width=0)
    hole.move_to(rings[-1].get_center() + DOWN * 0.02)
    plank = Rectangle(width=1.15, height=0.07, fill_color="#78350F", fill_opacity=1, stroke_width=0)
    plank.next_to(rings, DOWN, buff=0)
    g = VGroup(rings, hole, plank).scale(s)
    g.hole = hole
    return g


def rabbit(s=1.0):
    ears = VGroup()
    for dx, r in ((-0.11, 0.12), (0.11, -0.12)):
        e = Ellipse(width=0.15, height=0.52, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0)
        e.add(Ellipse(width=0.07, height=0.38, fill_color="#F9A8D4", fill_opacity=1, stroke_width=0))
        ears.add(e.rotate(r).move_to([dx, 0.42, 0]))
    face = Circle(radius=0.27, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0)
    eyes = VGroup(*[Dot([dx, 0.05, 0], radius=0.035, color="#111827") for dx in (-0.1, 0.1)])
    nose = Dot([0, -0.06, 0], radius=0.04, color="#F472B6")
    return VGroup(ears, face, eyes, nose).scale(s)


def burrow(s=1.0):
    pts = [[0.75 * np.cos(a), 0.45 * np.sin(a), 0] for a in np.linspace(0, PI, 24)]
    mound = Polygon(*pts, fill_color="#78350F", fill_opacity=1, stroke_color="#451A03", stroke_width=3)
    hole_pts = [[0.26 * np.cos(a), 0.26 * np.sin(a) * 1.1, 0] for a in np.linspace(0, PI, 16)]
    hole = Polygon(*hole_pts, fill_color="#0C0A09", fill_opacity=1, stroke_width=0)
    grass = VGroup(*[VGroup(Line(ORIGIN, UP * 0.16 + LEFT * 0.05), Line(ORIGIN, UP * 0.2), Line(ORIGIN, UP * 0.16 + RIGHT * 0.05))
                     .set_stroke("#65A30D", 3).move_to([x, 0.08, 0]) for x in (-0.68, 0.66)])
    return VGroup(mound, hole, grass).scale(s)


def dog(s=1.0):
    ears = VGroup(*[Ellipse(width=0.17, height=0.38, fill_color="#92400E", fill_opacity=1, stroke_width=0)
                    .rotate(r).move_to([dx, 0.0, 0]) for dx, r in ((-0.27, -0.35), (0.27, 0.35))])
    face = Circle(radius=0.27, fill_color="#D97706", fill_opacity=1, stroke_width=0)
    snout = Ellipse(width=0.26, height=0.18, fill_color="#FDE68A", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.1)
    nose = Ellipse(width=0.1, height=0.07, fill_color="#111827", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.05)
    eyes = VGroup(*[Dot([dx, 0.08, 0], radius=0.035, color="#111827") for dx in (-0.1, 0.1)])
    return VGroup(face, ears, snout, nose, eyes).scale(s)


def kennel(s=1.0):
    body = Rectangle(width=0.95, height=0.6, fill_color="#B91C1C", fill_opacity=1, stroke_color="#450A0A", stroke_width=3)
    roof = Polygon(body.get_corner(UL) + LEFT * 0.1, body.get_corner(UR) + RIGHT * 0.1, body.get_top() + UP * 0.38,
                   fill_color="#7F1D1D", fill_opacity=1, stroke_color="#450A0A", stroke_width=3)
    arch = [[0.18 * np.cos(a), 0.18 * np.sin(a), 0] for a in np.linspace(0, PI, 14)]
    door = Polygon([0.18, -0.2, 0], *arch, [-0.18, -0.2, 0], fill_color="#0C0A09", fill_opacity=1, stroke_width=0)
    door.align_to(body, DOWN)
    return VGroup(body, roof, door).scale(s)


def lion_head(s=1.0, mane=True, sleepy=False):
    g = VGroup()
    if mane:
        petals = VGroup(*[Circle(radius=0.16, fill_color=MANE, fill_opacity=1, stroke_width=0)
                          .move_to(0.36 * np.array([np.cos(a), np.sin(a), 0])) for a in np.linspace(0, TAU, 12, endpoint=False)])
        g.add(petals, Circle(radius=0.38, fill_color=MANE, fill_opacity=1, stroke_width=0))
    ears = VGroup(*[Circle(radius=0.08, fill_color=FUR, fill_opacity=1, stroke_color=MANE, stroke_width=3)
                    .move_to([dx, 0.24, 0]) for dx in (-0.19, 0.19)])
    face = Circle(radius=0.28, fill_color=FUR, fill_opacity=1, stroke_width=0)
    muzzle = Ellipse(width=0.28, height=0.17, fill_color="#FDE68A", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.1)
    nose = Polygon([-0.05, -0.02, 0], [0.05, -0.02, 0], [0, -0.07, 0], fill_color="#7C2D12", fill_opacity=1, stroke_width=0)
    eyes = VGroup(*[Ellipse(width=0.07, height=0.02 if sleepy else 0.08, fill_color="#1F2937", fill_opacity=1, stroke_width=0)
                    .move_to([dx, 0.07, 0]) for dx in (-0.1, 0.1)])
    g.add(ears, face, muzzle, nose, eyes)
    g.scale(s)
    g.eyes = eyes
    return g


def lion(s=1.0, cub=False):
    """side-view lion facing right, ~2.0 x 1.35 at s=1 (cub: no mane, small)."""
    body = Ellipse(width=1.3, height=0.62, fill_color=FUR, fill_opacity=1, stroke_width=0).move_to(LEFT * 0.35 + DOWN * 0.2)
    legs = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.17, height=0.4, fill_color="#D97706", fill_opacity=1,
                                     stroke_width=0).move_to([-0.35 + dx, -0.55, 0]) for dx in (-0.48, -0.24, 0.2, 0.42)])
    tail = CubicBezier(body.get_left() + RIGHT * 0.05, body.get_left() + LEFT * 0.35 + DOWN * 0.1,
                       body.get_left() + LEFT * 0.35 + UP * 0.35, body.get_left() + LEFT * 0.15 + UP * 0.45)
    tail.set_stroke(FUR, 6)
    tuft = Circle(radius=0.08, fill_color=MANE, fill_opacity=1, stroke_width=0).move_to(tail.get_end())
    head = lion_head(1.0, mane=not cub).move_to(RIGHT * 0.45 + UP * 0.12)
    g = VGroup(tail, tuft, legs, body, head)
    g.head, g.body_ = head, body
    if cub:
        g.scale(0.5)
    g.scale(s)
    return g


def heart(s=1.0, color="#F472B6"):
    return VGroup(Circle(radius=0.1).move_to([-0.085, 0.05, 0]), Circle(radius=0.1).move_to([0.085, 0.05, 0]),
                  Polygon([-0.18, 0.02, 0], [0.18, 0.02, 0], [0, -0.2, 0])).set_fill(color, 1).set_stroke(width=0).scale(s)


def cave(s=1.0):
    rock = Polygon([-1.6, -0.9, 0], [-1.35, 0.2, 0], [-0.8, 0.95, 0], [0.05, 1.25, 0], [0.85, 0.9, 0], [1.4, 0.15, 0],
                   [1.65, -0.9, 0], fill_color="#64748B", fill_opacity=1, stroke_color="#334155", stroke_width=4)
    arch = [[0.62 * np.cos(a), -0.3 + 0.62 * np.sin(a), 0] for a in np.linspace(0, PI, 20)]
    mouth = Polygon([0.62, -0.9, 0], *arch, [-0.62, -0.9, 0], fill_color="#0B0F14", fill_opacity=1, stroke_width=0)
    drips = VGroup(*[Polygon([x - 0.06, y, 0], [x + 0.06, y, 0], [x, y - 0.18, 0], fill_color="#94A3B8", fill_opacity=1,
                             stroke_width=0) for x, y in ((-0.3, 0.22), (0.0, 0.3), (0.28, 0.22))])
    cracks = VGroup(Line([-1.0, 0.4, 0], [-0.7, 0.1, 0]), Line([0.9, 0.5, 0], [1.15, 0.0, 0]),
                    Line([-0.3, 0.95, 0], [0.0, 0.75, 0])).set_stroke("#94A3B8", 3)
    g = VGroup(rock, cracks, mouth, drips).scale(s)
    g.mouth = mouth
    return g


def acacia(s=1.0):
    trunk = VGroup(Line(ORIGIN, UP * 0.9 + RIGHT * 0.1), Line(UP * 0.55 + RIGHT * 0.06, UP * 0.95 + RIGHT * 0.45))
    trunk.set_stroke("#57534E", 7)
    crown = VGroup(Ellipse(width=1.6, height=0.32).move_to(UP * 1.0 + RIGHT * 0.1),
                   Ellipse(width=0.9, height=0.24).move_to(UP * 1.12 + RIGHT * 0.45)).set_fill("#4D7C0F", 1).set_stroke(width=0)
    return VGroup(trunk, crown).scale(s)


def den(s=1.0):
    mound = Polygon([-1.5, -0.9, 0], [-1.25, -0.15, 0], [-0.6, 0.35, 0], [0.3, 0.45, 0], [1.05, 0.15, 0], [1.5, -0.9, 0],
                    fill_color="#A16207", fill_opacity=1, stroke_color="#713F12", stroke_width=4)
    arch = [[0.62 * np.cos(a), -0.9 + 0.95 * np.sin(a), 0] for a in np.linspace(0, PI, 20)]
    hollow = Polygon(*arch, fill_color="#1C1917", fill_opacity=1, stroke_width=0).shift(LEFT * 0.05)
    straw = VGroup(*[Line([x - 0.12, -0.84, 0], [x + 0.12, -0.78 + 0.04 * ((i % 3) - 1), 0]) for i, x in
                     enumerate(np.linspace(-0.45, 0.4, 8))]).set_stroke("#FDE68A", 4)
    grass = VGroup(*[VGroup(Line(ORIGIN, UP * 0.2 + LEFT * 0.07), Line(ORIGIN, UP * 0.26), Line(ORIGIN, UP * 0.2 + RIGHT * 0.07))
                     .set_stroke("#84CC16", 4).move_to([x, -0.8, 0]) for x in (-1.3, -0.85, 0.85, 1.3)])
    tree = acacia(1.0).move_to([0.7, 0.85, 0])
    g = VGroup(tree, mound, hollow, straw, grass).scale(s)
    g.mouth = hollow
    return g


def backyard(s=1.0):
    grass = Rectangle(width=3.3, height=0.3, fill_color="#3F6212", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.75)
    wall = Rectangle(width=1.15, height=1.2, fill_color="#334155", fill_opacity=1, stroke_color="#1E293B", stroke_width=3)
    wall.move_to(LEFT * 1.05 + DOWN * 0.0)
    roof = Polygon(wall.get_corner(UL) + LEFT * 0.12, wall.get_corner(UR) + RIGHT * 0.12, wall.get_top() + UP * 0.45,
                   fill_color="#7F1D1D", fill_opacity=1, stroke_width=0)
    win = Square(0.32, fill_color="#FDE68A", fill_opacity=0.8, stroke_width=0).move_to(wall.get_center() + UP * 0.15)
    door = Rectangle(width=0.3, height=0.5, fill_color="#0B1220", fill_opacity=1, stroke_width=0).align_to(wall, DOWN)
    door.shift(RIGHT * 0.2)
    posts = VGroup(Line([0.1, -0.6, 0], [0.1, 0.55, 0]), Line([1.4, -0.6, 0], [1.4, 0.55, 0])).set_stroke("#A8A29E", 4)
    rope = Line([0.1, 0.5, 0], [1.4, 0.5, 0], stroke_color="#E7E5E4", stroke_width=2)
    shirts = VGroup(*[Polygon([-0.14, 0, 0], [0.14, 0, 0], [0.1, -0.3, 0], [-0.1, -0.3, 0], fill_color=col, fill_opacity=1,
                              stroke_width=0).move_to([x, 0.33, 0]) for x, col in ((0.45, "#38BDF8"), (1.0, "#F472B6"))])
    pickets = VGroup(*[Polygon([-0.07, 0, 0], [0.07, 0, 0], [0.07, 0.5, 0], [0, 0.6, 0], [-0.07, 0.5, 0],
                               fill_color="#F5F5F4", fill_opacity=1, stroke_color="#A8A29E", stroke_width=2)
                       for _ in range(14)]).arrange(RIGHT, buff=0.09)
    pickets.move_to([0.0, -0.6 + 0.3, 0]).align_to(grass, DOWN)
    rails = VGroup(*[Line(pickets.get_left() + UP * dy, pickets.get_right() + UP * dy) for dy in (-0.05, 0.25)]
                   ).set_stroke("#D6D3D1", 4)
    rails.shift(UP * (pickets.get_bottom()[1] + 0.15 - rails[0].get_y()))
    g = VGroup(grass, wall, roof, win, door, posts, rope, shirts, rails, pickets).scale(s)
    g.fence = VGroup(rails, pickets)
    return g


def bat(s=1.0):
    wingL = Polygon([0, 0, 0], [-0.45, 0.15, 0], [-0.35, -0.02, 0], [-0.25, 0.02, 0], [-0.15, -0.08, 0])
    wingR = wingL.copy().flip(UP).shift(RIGHT * 0.0)
    body = Ellipse(width=0.18, height=0.24)
    ears = VGroup(Polygon([-0.07, 0.08, 0], [-0.03, 0.08, 0], [-0.06, 0.17, 0]), Polygon([0.07, 0.08, 0], [0.03, 0.08, 0], [0.06, 0.17, 0]))
    g = VGroup(wingL, wingR, body, ears).set_fill("#1E1B4B", 1).set_stroke("#A5B4FC", 1.5)
    g.add(*[Dot([dx, 0.03, 0], radius=0.018, color="#FDE047") for dx in (-0.04, 0.04)])
    return g.scale(s)


def bear(s=1.0):
    ears = VGroup(*[Circle(radius=0.1).move_to([dx, 0.22, 0]) for dx in (-0.2, 0.2)]).set_fill("#78350F", 1).set_stroke(width=0)
    face = Circle(radius=0.28, fill_color="#92400E", fill_opacity=1, stroke_width=0)
    muzzle = Ellipse(width=0.24, height=0.16, fill_color="#D6D3D1", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.09)
    nose = Dot(DOWN * 0.05, radius=0.04, color="#111827")
    eyes = VGroup(*[Dot([dx, 0.06, 0], radius=0.03, color="#111827") for dx in (-0.1, 0.1)])
    return VGroup(ears, face, muzzle, nose, eyes).scale(s)


def human(s=1.0):
    head = Circle(radius=0.15, fill_color=SKIN, fill_opacity=1, stroke_width=0).move_to(UP * 0.32)
    body = RoundedRectangle(corner_radius=0.15, width=0.44, height=0.46, fill_color="#16A34A", fill_opacity=1,
                            stroke_width=0).move_to(DOWN * 0.1)
    legs = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.12, height=0.2, fill_color="#334155", fill_opacity=1,
                                     stroke_width=0).move_to([dx, -0.4, 0]) for dx in (-0.1, 0.1)])
    torch = VGroup(Line([0.25, -0.05, 0], [0.38, 0.12, 0], stroke_color="#78350F", stroke_width=5),
                   Circle(radius=0.07, fill_color=C_ACC, fill_opacity=1, stroke_width=0).move_to([0.4, 0.17, 0]))
    return VGroup(legs, body, head, torch).scale(s)


def paw(s=1.0, color=C_ANIMAL):
    pad = Ellipse(width=0.3, height=0.24).move_to(DOWN * 0.06)
    toes = VGroup(*[Circle(radius=0.07).move_to([0.17 * np.cos(a), 0.12 + 0.07 * np.sin(a), 0])
                    for a in np.linspace(PI * 0.85, PI * 0.15, 4)])
    return VGroup(pad, toes).set_fill(color, 1).set_stroke(width=0).scale(s)


def word_tile(letter, word, w=2.0):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=0.56, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=DIM, stroke_width=2.5)
    t = VGroup(lat(letter, 22, color=C_ACCENT, weight=BOLD), lat(word, 22, weight=BOLD)).arrange(RIGHT, buff=0.14)
    if t.width > w - 0.18:
        t.scale_to_fit_width(w - 0.18)
    g = VGroup(box, t.move_to(box))
    g.box, g.word = box, t[1]
    return g


def tagbox(content, color, fill=BG):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + 0.34, height=content.height + 0.22,
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box))


def fit_in(m, w, h):
    if m.width > w:
        m.scale_to_fit_width(w)
    if m.height > h:
        m.scale_to_fit_height(h)
    return m


def home_card(animal, home, name, w=2.3, h=3.0, size=30):
    """gallery card: animal on top, arrow, its home, the home's proper name (blue)."""
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h, fill_color=C_CARD, fill_opacity=1, stroke_color=DIM,
                           stroke_width=2.5).set_z_index(-1)
    a = fit_in(animal, w - 0.6, h * 0.25).move_to(box.get_top() + DOWN * h * 0.2)
    arr = Arrow(UP * 0.18, DOWN * 0.18, buff=0, color=DIM, stroke_width=5, max_tip_length_to_length_ratio=0.45)
    arr.move_to(box.get_top() + DOWN * h * 0.395)
    hm = fit_in(home, w - 0.4, h * 0.27).move_to(box.get_top() + DOWN * h * 0.6)
    lbl = lat(name, size, color=C_HOME, weight=BOLD).move_to(box.get_bottom() + UP * h * 0.13)
    g = VGroup(box, a, arr, hm, lbl)
    g.box, g.animal, g.arr, g.home, g.lbl = box, a, arr, hm, lbl
    return g


def walk_path(start, end, hops=None, h=0.1):
    d = np.linalg.norm(end - start)
    n = hops or max(2, int(d / 0.5))
    pts = [start + (end - start) * t + UP * h * abs(np.sin(PI * n * t)) for t in np.linspace(0, 1, 12 * n + 1)]
    return VMobject().set_points_as_corners(pts)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def walk(self, mob, target, **kw):
        return MoveAlongPath(mob, walk_path(mob.get_center(), np.array(target, dtype=float), **kw), rate_func=linear)

    def stage_lion_pos(self):
        lio = self.lion
        return np.array([M["lx"], M["ground"] + (lio.get_center()[1] - lio.get_bottom()[1]), 0])

    def lion_to(self, x):
        """centre of the lion so that its nose reaches x."""
        lio = self.lion
        return np.array([x - (lio.get_right()[0] - lio.get_center()[0]), self.stage_lion_pos()[1], 0])

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        if PORTRAIT:
            y1, y2, xs, cand_y, cx = 3.0, 0.9, (-2.2, -0.65, 1.0), -1.75, (-1.75, 1.45)
            ls, ns, bs, cs, size = 0.72, 1.05, 1.25, 0.52, 30
        else:
            y1, y2, xs, cand_y, cx = 1.15, -1.0, (-5.2, -3.7, -2.0), -1.95, (2.35, 5.25)
            ls, ns, bs, cs, size = 0.9, 1.3, 1.5, 0.82, 46
        title = lat("NEST : BIRD  =  ? : LION", size, weight=BOLD,
                    t2c={"NEST": C_HOME, "BIRD": C_ANIMAL, "LION": C_ANIMAL, "?": C_HOME})
        fit(title)
        title.move_to(L["cx"] * RIGHT + UP * (4.85 if PORTRAIT else 3.25))
        ne = nest(ns, eggs=True).move_to([xs[0], y1 - 0.15, 0])
        bi = bird(bs).move_to([xs[2], y1, 0])
        q = lat("?", 96 if not PORTRAIT else 80, color=C_HOME, weight=BOLD).move_to([xs[0], y2, 0])
        li = lion(ls).move_to([xs[2], y2, 0])
        cols = VGroup(*[lat(":", 72, weight=BOLD).move_to([xs[1], y, 0]) for y in (y1, y2)])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(ne, shift=UP * 0.2), FadeIn(bi, shift=LEFT * 0.3), FadeIn(cols),
                  run_time=c.t(0.14 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.4), FadeIn(li, shift=RIGHT * 0.4), run_time=c.t(0.1 * f))
        cv = on_ground(cave(cs), cx[0], cand_y)
        dn = on_ground(den(cs), cx[1], cv.get_bottom()[1])
        lc = lat("Cave?", 26 if PORTRAIT else 30, color=C_ANY, weight=BOLD)
        ld = lat("Den?", 26 if PORTRAIT else 30, color=C_HOME, weight=BOLD)
        lc.next_to(cv, UP, buff=0.12)
        ld.next_to(dn, UP, buff=0.05)
        self.hook = VGroup(title, ne, bi, q, li, cols)
        self.hook_parts = dict(li=li, cv=cv, dn=dn, q=q)
        if f < 1.0:
            self.play(FadeIn(cv, shift=UP * 0.2), FadeIn(lc), FadeIn(dn, shift=UP * 0.2), FadeIn(ld), run_time=0.4)
        else:
            c.until(self.at(c, "ኬቭ"))
            self.sfx("pop", -10)
            self.play(FadeIn(cv, shift=UP * 0.3), FadeIn(lc), run_time=0.4)
            c.until(self.at(c, "ዴን"))
            self.sfx("pop", -10)
            self.play(FadeIn(dn, shift=UP * 0.3), FadeIn(ld), run_time=0.4)
            self.play(Wiggle(q, scale_value=1.3), run_time=c.left(0.6))
        self.hook.add(cv, dn, lc, ld)
        self.hook_parts.update(lc=lc, ld=ld)

    def beat_hook2(self, c, quick=False):
        """the lion strolls over and rests at the cave mouth: it really does rest there — that is the trap."""
        P = self.hook_parts
        li, cv = P["li"], P["cv"]
        tgt = cv.mouth.get_center() + DOWN * (cv.mouth.height / 2 - li.height / 2) + RIGHT * 0.1
        self.bring_to_front(li)
        rt = 0.9 if quick else c.t(0.28)
        self.play(self.walk(li, tgt), Indicate(P["lc"], color=C_ANY), run_time=rt)
        self.play(li.animate.stretch(0.85, 1, about_edge=DOWN), li.head.eyes.animate.stretch(0.2, 1), run_time=0.35)
        zz = lat("z z", 26, color=INK, weight=BOLD).next_to(li, UP, buff=0.05).shift(RIGHT * 0.3)
        ok = check_mark(r=0.15).next_to(li, UR, buff=0.0)
        self.sfx("pop", -12)
        self.play(FadeIn(zz, shift=UP * 0.2), FadeIn(ok, scale=0.5), run_time=0.35)
        c.until(self.at(c, "ወጥመዱ"))
        ring = SurroundingRectangle(VGroup(li, P["lc"], ok), color=C_BAD, buff=0.12, corner_radius=0.15, stroke_width=5)
        stamp = am("ወጥመድ!", 40 if PORTRAIT else 48, color=C_BAD, weight=BOLD).rotate(0.1)
        stamp.next_to(ring, DOWN if PORTRAIT else UP, buff=0.12)
        if not PORTRAIT:
            stamp.next_to(ring, LEFT, buff=0.25)
        self.sfx("boing", -10)
        self.play(Create(ring), FadeIn(stamp, scale=1.6), FadeOut(zz), run_time=0.45)
        self.play(Wiggle(stamp), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(ok, ring, stamp)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        B = self.opts[1]
        self.play(B[0].animate.set_stroke(C_ACC, width=5), B[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "አንበሳ፣"))
        chip = self.row_chip(1, [lion_head(0.42), lat("rests in", 22, color=INK, weight=BOLD), cave(0.2),
                                 check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = lat("?", 46, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), chip[1][-1].animate.set_opacity(0.25), run_time=0.4)
        self.play(Wiggle(q), Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=max(0.3, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not WHERE a lion can be — the NAME of its own home", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the nest and the bridge sentence
    def build_lines(self):
        f = M["font"]
        if PORTRAIT:
            t1, self.t2 = "A NEST is a BIRD's own home", "A ____ is a LION's own home"
        else:
            t1, self.t2 = "A NEST is the home a BIRD builds and lives in", "A ____ is the proper name of a LION's home"
        self.line1 = fit(lat(t1, f, weight=BOLD, t2c={"NEST": C_HOME, "BIRD": C_ANIMAL})).move_to(
            L["cx"] * RIGHT + UP * M["banner"])
        self.line2 = self.l2()

    def l2(self, word=None, color=C_HOME):
        t = self.t2.replace("____", word) if word else self.t2
        cmap = {"LION": C_ANIMAL, "____": C_HOME}
        if word:
            cmap[word] = color
        return fit(lat(t, M["font"], weight=BOLD, t2c=cmap)).move_to(L["cx"] * RIGHT + UP * M["banner2"])

    def set_l2(self, word=None, color=C_HOME, rt=0.45, src=None):
        new = self.l2(word, color)
        anims = [FadeTransform(self.line2, new)]
        ghost = None
        if src is not None and word:
            ghost = src.copy()
            tgt = find_word(new, word)
            self.add(ghost)
            anims.append(ghost.animate.move_to(tgt if tgt is not None else new).set_opacity(0))
        self.play(*anims, run_time=rt)
        if ghost is not None:
            self.remove(ghost)
        self.line2 = new
        return new

    def beat_nest(self, c):
        self.build_lines()
        s = 1.6
        ne = nest(s).move_to(L["cx"] * RIGHT + DOWN * 0.7)
        bi = bird(1.3)
        bi.move_to(L["cx"] * RIGHT + LEFT * 6 + UP * 2.5)
        self.add(bi)
        flap = ArcBetweenPoints(bi.get_center(), L["cx"] * RIGHT + LEFT * 2.6 + UP * 0.9, angle=-0.6)
        self.play(MoveAlongPath(bi, flap), run_time=c.t(0.18))
        c.until(self.at(c, "ቅርንጫፍ"))
        # twigs fly in from all around and weave the bowl; then the rim, then the eggs
        rng = np.random.default_rng(5)
        starts = [ne.twigs[k].copy().shift(np.array([rng.uniform(-5, 5), rng.uniform(1.5, 3.0), 0]))
                  .rotate(rng.uniform(-1.5, 1.5)) for k in range(len(ne.twigs))]
        for st, tw in zip(starts, ne.twigs):
            tw.save_state()
            tw.become(st)
        self.add(ne.twigs)
        self.play(LaggedStart(*[Restore(tw) for tw in ne.twigs], lag_ratio=0.08), FadeIn(ne.bowl), run_time=c.t(0.3))
        self.play(FadeIn(ne.rim), FadeIn(ne.eggs, scale=0.5), run_time=0.3)
        self.bring_to_front(ne.twigs)
        seat = ne.rim.get_top() + UP * 0.32
        self.play(bi.animate.move_to(seat), run_time=0.5)
        self.sfx("pop", -10)
        tn = lat("NEST", 40, color=C_HOME, weight=BOLD).next_to(ne, DOWN, buff=0.25)
        tb = lat("BIRD", 34, color=C_ANIMAL, weight=BOLD).next_to(bi, UP, buff=0.15)
        hrt = heart(1.2).next_to(bi, RIGHT, buff=0.15).shift(UP * 0.3)
        self.play(FadeIn(tn, shift=UP * 0.2), FadeIn(tb, shift=DOWN * 0.2), FadeIn(hrt, scale=0.3), run_time=0.4)
        self.play(Wiggle(bi, scale_value=1.1), hrt.animate.shift(UP * 0.3).set_opacity(0), run_time=max(0.3, c.left(0.6)))
        self.remove(hrt)
        self.nest_big = VGroup(ne, bi, tn, tb)

    def beat_bridge(self, c):
        c.until(self.at(c, "ኔስት"))
        self.sfx("whoosh", -12)
        self.play(Write(self.line1), run_time=c.t(0.3))
        ne, bi, tn, tb = self.nest_big
        tie = DashedLine(tb.get_bottom() + DOWN * 0.05, bi.get_top(), color=C_ANIMAL)
        own = tagbox(lat("one animal  ·  its own home", 24, color=INK, weight=BOLD), C_MATCH)
        own.next_to(ne, RIGHT, buff=0.6).shift(UP * 0.2)
        self.play(FadeIn(own, shift=LEFT * 0.2), Indicate(tn, color=C_HOME, scale_factor=1.2),
                  Indicate(tb, color=C_ANIMAL, scale_factor=1.2), run_time=0.7)
        self.own_tag = own
        self.play(Indicate(self.line1, color=C_MATCH, scale_factor=1.04), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ gallery of animal homes
    def build_gallery(self, w=2.3, h=3.0, buff=0.22, y=0.3, size=30):
        specs = [(bird(1.0), nest(1.0), "NEST"), (bee(1.4), hive(1.0), "HIVE"), (rabbit(1.0), burrow(1.0), "BURROW"),
                 (dog(1.0), kennel(1.0), "KENNEL")]
        cards = [home_card(a, hm, n, w, h, size) for a, hm, n in specs]
        qbox = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=0.9, height=0.75), num_dashes=24).set_stroke(C_HOME, 3)
        qm = VGroup(qbox, lat("?", 44, color=C_HOME, weight=BOLD))
        cards.append(home_card(lion_head(1.0), qm, "?", w, h, size))
        g = VGroup(*cards).arrange(RIGHT, buff=buff).move_to(L["cx"] * RIGHT + UP * y)
        return g

    def pop_card(self, card, rt=0.8):
        self.sfx("pop", -12)
        self.play(FadeIn(card.box, scale=0.85), FadeIn(card.animal, shift=DOWN * 0.2), run_time=rt * 0.35)
        self.play(GrowArrow(card.arr), FadeIn(card.home, shift=UP * 0.2), run_time=rt * 0.35)
        self.play(Write(card.lbl), run_time=rt * 0.3)

    def beat_gallery(self, c):
        self.gal = self.build_gallery()
        c0 = self.gal[0]
        ne, bi, tn, tb = self.nest_big
        self.play(FadeOut(self.own_tag), FadeIn(c0.box), FadeOut(tb), ReplacementTransform(bi, c0.animal),
                  ReplacementTransform(ne, c0.home), ReplacementTransform(tn, c0.lbl), GrowArrow(c0.arr), run_time=c.t(0.12))
        for k, mk in ((1, "ንብ"), (2, "ጥንቸል"), (3, "ውሻ")):
            c.until(self.at(c, mk))
            self.pop_card(self.gal[k], rt=0.75)
        rule = lat("each animal  →  its home's own NAME", 28, color=C_MATCH, weight=BOLD)
        rule.next_to(self.gal, DOWN, buff=0.3).set_x(self.gal[:4].get_x())
        self.play(LaggedStart(*[Indicate(cd.lbl, color=C_HOME, scale_factor=1.25) for cd in self.gal[:4]], lag_ratio=0.2),
                  FadeIn(rule, shift=UP * 0.2), run_time=max(0.4, c.left(0.6)))
        self.rule = rule

    def beat_lion(self, c):
        lc = self.gal[4]
        self.pop_card(lc, rt=min(1.0, c.t(0.18)))
        self.play(Wiggle(lc.home, scale_value=1.3), run_time=0.5)
        c.until(self.at(c, "እስኪ"))
        self.lion = lion(M["ls"])
        self.lion.move_to(self.stage_lion_pos())
        parts = [p for cd in self.gal for p in (cd.box, cd.animal, cd.arr, cd.home, cd.lbl) if p is not lc.animal]
        parts.append(self.rule)
        self.play(*[FadeOut(p) for p in parts], ReplacementTransform(lc.animal, self.lion), run_time=0.8)
        self.remove(*parts)
        self.build_tray()
        self.play(Write(self.line2), run_time=c.t(0.18))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.2), run_time=0.7)
        self.play(Wiggle(self.lion, scale_value=1.08), run_time=max(1 / 30, c.left(0.6)))

    def build_tray(self):
        self.tray = VGroup(*[word_tile(L_, w, M["tw"]) for L_, w in WORDS.items()]).arrange(RIGHT, buff=0.1 if PORTRAIT else 0.2)
        fit(self.tray)
        self.tray.move_to(L["cx"] * RIGHT + UP * M["tray_y"])

    # ------------------------------------------------------------------ trying the options on
    def pick(self, letter, rt=0.4):
        """tile lights up and its word flies into the blank of the second bridge line."""
        i = "ABCD".index(letter)
        t = self.tray[i]
        self.sfx("pop", -12)
        self.play(t.box.animate.set_stroke(C_ACC, width=4), run_time=0.2)
        self.set_l2(WORDS[letter].upper(), C_ACC, rt=rt, src=t.word)

    def own_tag_at(self, content, color):
        tag = tagbox(content, color)
        fit_in(tag, 3.3 if not PORTRAIT else 5.6, 2.0)
        return tag.move_to([M["own"][0], M["own"][1], 0])

    def fail(self, letter, rt=0.35):
        i = "ABCD".index(letter)
        new = self.l2(WORDS[letter].upper(), C_BAD)
        x = x_mark(r=0.16 if not PORTRAIT else 0.13).next_to(new, RIGHT, buff=0.15)
        self.sfx("boing", -10)
        self.play(FadeTransform(self.line2, new), FadeIn(x, scale=0.5), run_time=rt)
        self.line2 = new
        self.play(Wiggle(new), run_time=0.3)
        xt = x_mark(r=0.14 if PORTRAIT else 0.17).move_to(self.tray[i].get_corner(UR) + LEFT * 0.12)
        self.play(self.tray[i].animate.set_opacity(0.45), self.tray[i].box.animate.set_stroke(DIM, width=2.5),
                  FadeIn(xt, scale=0.5), FadeOut(x), run_time=0.3)
        self.set_l2(None, rt=0.3)

    def lion_home(self, rt=0.6):
        self.play(self.walk(self.lion, self.stage_lion_pos()), run_time=rt)

    def beat_tryA(self, c, quick=False):
        self.pick("A", rt=0.3)
        hv = on_ground(hive(0.6 * M["hs"]), M["hx"], M["ground"])
        plate = lat("HIVE", 26 if not PORTRAIT else 22, color=C_HOME, weight=BOLD).next_to(hv, RIGHT, buff=0.2)
        ok = check_mark(r=0.12).next_to(plate, RIGHT, buff=0.1)
        self.play(FadeIn(hv, scale=0.6), FadeIn(plate), run_time=0.3)
        self.bring_to_front(self.lion)
        self.sfx("pop", -12)
        self.play(FadeIn(ok, scale=0.5), run_time=0.25)   # a real home name ✓
        if not quick:
            c.until(self.at(c, "ግን"))
        # its owner: bees pour out of the entrance
        head = self.lion.head
        bees = VGroup(*[bee(0.38 * M["hs"]).move_to(hv.hole) for _ in range(3)])
        tag = self.own_tag_at(VGroup(lat("HIVE", 26, color=C_HOME, weight=BOLD), lat("→", 28, color=INK),
                                     bee(0.7), am("የንብ ቤት", 24, color=INK)).arrange(RIGHT, buff=0.15), C_HOME)
        self.sfx("whoosh", -12)
        # the lion tries it on for size (walks up while the bees pour out): nose to the door — far too small
        self.play(LaggedStart(*[b.animate.shift(np.array([dx, 0.6 + 0.2 * k, 0])) for k, (b, dx) in
                                enumerate(zip(bees, (-0.4, 0.0, 0.4)))], lag_ratio=0.25), FadeIn(tag, shift=LEFT * 0.2),
                  self.walk(self.lion, self.lion_to(hv.get_left()[0] + 0.15), hops=3), run_time=0.75)
        if not quick:
            c.until(self.at(c, "ለአንበሳ"))
        k_ = min(1.0, max(0.12, c.left(0.9) / 2.9))   # fit the fixed 1.75 s tail into what is left of the voice
        tiny = am("በጣም ትንሽ!", 28 if not PORTRAIT else 24, color=C_BAD, weight=BOLD).next_to(hv, UP, buff=0.3)
        if PORTRAIT:
            tiny.next_to(hv, DOWN, buff=0.08)
        self.sfx("boing", -10)
        self.play(Wiggle(hv, scale_value=1.15), self.lion.animate.shift(RIGHT * 0.1), FadeIn(tiny, scale=1.4),
                  *[MoveAlongPath(b, Circle(radius=0.45 * M["hs"] + 0.1 * k).rotate(k * 2).move_to(head.get_center()))
                    for k, b in enumerate(bees)], run_time=0.7 * k_)
        self.play(self.walk(self.lion, self.lion_to(hv.get_left()[0] - 1.0 * M["hs"]), hops=2),
                  *[MoveAlongPath(b, Circle(radius=0.5 * M["hs"] + 0.1 * k).rotate(-k * 2).move_to(head.get_center() + LEFT * 0.8))
                    for k, b in enumerate(bees)], run_time=0.4 * k_)
        self.fail("A", rt=0.35 * k_)
        self.drop(hv, plate, ok, bees, tiny, tag, rt=0.3 * k_)
        if not quick and c.left(1.0) > 0.8:
            self.lion_home(rt=min(0.6, c.left(0.8)))

    def beat_tryC(self, c, quick=False):
        self.pick("C", rt=0.35 if quick else c.t(0.06))
        by = on_ground(backyard(0.95 * M["hs"]), M["hx"] + 0.2 * M["hs"], M["ground"])
        self.play(FadeIn(by, shift=UP * 0.2), run_time=0.45)
        self.bring_to_front(self.lion)
        pin = self.own_tag_at(VGroup(am("ከቤት ጀርባ", 24, color=INK), lat("= a PLACE", 26, color=C_PLACE, weight=BOLD)
                                     ).arrange(RIGHT, buff=0.15), C_PLACE)
        if not quick:
            c.until(self.at(c, "ከቤት"))
        arrow = Arrow(by.fence.get_top() + UP * 0.9 + RIGHT * 0.6, by.fence.get_top() + UP * 0.1 + RIGHT * 0.6, buff=0,
                      color=C_PLACE, stroke_width=6)
        self.play(FadeIn(pin, shift=LEFT * 0.2), GrowArrow(arrow), run_time=0.5)
        # the lion walks up and bumps into the fence
        self.play(self.walk(self.lion, self.lion_to(by.fence.get_left()[0]), hops=3), run_time=0.8)
        q = lat("?", 44, color=C_PLACE, weight=BOLD).next_to(self.lion.head, UP, buff=0.05)
        self.sfx("boing", -10)
        self.play(self.lion.animate.shift(LEFT * 0.25), Wiggle(by.fence, scale_value=1.05), FadeIn(q, scale=0.4),
                  run_time=0.45)
        if not quick:
            c.until(self.at(c, "ቦታ እንጂ"))
        self.fail("C", rt=0.35)
        self.drop(by, pin, arrow, q, rt=0.3)
        if not quick and c.left(1.0) > 0.8:
            self.lion_home(rt=min(0.6, c.left(0.8)))

    def beat_tryB(self, c, quick=False):
        self.pick("B", rt=0.35 if quick else c.t(0.06))
        cv = on_ground(cave(0.95 * M["hs"]), M["hx"], M["ground"])
        self.play(FadeIn(cv, shift=UP * 0.2), run_time=0.45)
        self.bring_to_front(self.lion)
        # the lion fits — no doubt about it
        tgt = self.lion_to(cv.mouth.get_right()[0] - 0.05)
        self.play(self.walk(self.lion, tgt, hops=3), run_time=0.9 if not quick else 0.6)
        ok = check_mark(r=0.14).next_to(self.lion, UP, buff=0.05)
        self.sfx("pop", -12)
        self.play(FadeIn(ok, scale=0.5), run_time=0.3)
        if not quick:
            c.until(self.at(c, "ማንም"))
        # … but so does everybody else
        m = cv.mouth
        hs = M["hs"]
        bt = bat(1.3 * hs).move_to(m.get_center() + UP * 0.25)
        br = bear(1.2 * hs).move_to(m.get_center())
        hu = human(0.95 * hs)
        on_ground(hu, cv.get_right()[0] - 0.35 * hs, M["ground"])
        self.sfx("whoosh", -12)
        self.play(bt.animate.shift(UP * 1.1 * hs + RIGHT * 0.9 * hs).scale(1.2), run_time=0.5)
        self.play(br.animate.shift(RIGHT * 0.55 * hs + UP * 0.05), run_time=0.4)
        if not quick:
            c.until(self.at(c, "ሰውም"))
        self.sfx("pop", -12)
        self.play(FadeIn(hu, shift=LEFT * 0.4), run_time=0.4)
        tag = self.own_tag_at(VGroup(lat("CAVE", 26, color=C_ANY, weight=BOLD), lat("→", 28, color=INK),
                                     lion_head(0.38), bat(0.7), bear(0.6), human(0.5), am("ማንም", 24, color=INK)
                                     ).arrange(RIGHT, buff=0.12), C_ANY)
        self.play(FadeIn(tag, shift=LEFT * 0.2), ok.animate.set_opacity(0.25), run_time=0.45)
        self.cave_bits = VGroup(cv, bt, br, hu, ok)
        self.cave_tag = tag
        if not quick:
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_caveno(self, c, quick=False):
        self.fail("B", rt=0.35)
        if quick:
            self.drop(self.cave_bits, self.cave_tag, rt=0.3)
            return
        c.until(self.at(c, "ኔስት ግን"))
        # side by side: NEST → bird only (one arrow)  vs  CAVE → anyone (many arrows)
        one = tagbox(VGroup(lat("NEST", 26, color=C_HOME, weight=BOLD), lat("→", 28, color=INK), bird(0.6),
                            am("ብቻ", 24, color=INK)).arrange(RIGHT, buff=0.15), C_MATCH)
        one.next_to(self.cave_tag, DOWN, buff=0.25).align_to(self.cave_tag, RIGHT)
        self.sfx("ding", -12)
        self.play(FadeIn(one, shift=UP * 0.2), self.cave_tag[0].animate.set_stroke(C_BAD), run_time=0.5)
        self.play(Indicate(one, color=C_MATCH, scale_factor=1.08), run_time=max(0.3, c.left(0.75)))
        self.drop(self.cave_bits, self.cave_tag, one, rt=0.3)
        self.lion_home(rt=max(0.3, min(0.5, c.left(0.9))))

    def beat_tryD(self, c, quick=False):
        self.pick("D", rt=0.35 if quick else c.t(0.05))
        dn = on_ground(den(0.95 * M["hs"]), M["hx"], M["ground"])
        plate = VGroup(lat("DEN", 26 if not PORTRAIT else 22, color=BG, weight=BOLD), paw(0.7, BG)).arrange(RIGHT, buff=0.1)
        board = RoundedRectangle(corner_radius=0.08, width=plate.width + 0.25, height=plate.height + 0.16, fill_color="#FDE68A",
                                 fill_opacity=1, stroke_color="#78350F", stroke_width=3)
        sign = VGroup(board, plate.move_to(board))
        if PORTRAIT:
            sign.scale(0.8)
        sign.next_to(dn, RIGHT, buff=0.08).align_to(dn, DOWN).shift(UP * 0.1)
        self.play(FadeIn(dn, shift=UP * 0.2), FadeIn(sign, shift=DOWN * 0.2), run_time=0.45)
        self.bring_to_front(self.lion)
        # the lion walks in and settles happily
        tgt = self.lion_to(dn.mouth.get_right()[0] - 0.05)
        self.play(self.walk(self.lion, tgt, hops=3), run_time=0.9 if not quick else 0.6)
        self.play(self.lion.animate.stretch(0.85, 1, about_edge=DOWN), self.lion.head.eyes.animate.stretch(0.2, 1),
                  run_time=0.35)
        hrt = heart(1.1).next_to(self.lion, UP, buff=0.05)
        self.sfx("sparkle", -12)
        self.play(FadeIn(hrt, scale=0.3), Flash(self.lion, color=C_MATCH, line_length=0.25), run_time=0.45)
        tag = self.own_tag_at(VGroup(lat("DEN", 26, color=C_HOME, weight=BOLD), lat("→", 28, color=INK), lion_head(0.45),
                                     am("የአንበሳ ቤት", 24, color=INK)).arrange(RIGHT, buff=0.15), C_MATCH)
        self.play(FadeIn(tag, shift=LEFT * 0.2), run_time=0.4)
        if not quick:
            c.until(self.at(c, "አንበሳዋ"))
            cubs = VGroup(*[lion(M["ls"], cub=True) for _ in range(2)])
            for k, cb in enumerate(cubs):
                on_ground(cb, self.lion.get_x() + (-0.55 + 0.9 * k) * M["hs"], M["ground"] - 0.05)
            self.sfx("pop", -10)
            self.play(LaggedStart(*[FadeIn(cb, shift=UP * 0.3, scale=0.5) for cb in cubs], lag_ratio=0.4), run_time=0.7)
            self.play(*[Wiggle(cb, scale_value=1.15) for cb in cubs], run_time=0.5)
            c.until(self.at(c, "ገጠመ"))
            self.den_bits = VGroup(dn, sign, hrt, tag, cubs)
        else:
            self.den_bits = VGroup(dn, sign, hrt, tag)
        new = self.l2("DEN", C_MATCH)
        chk = check_mark(r=0.17 if not PORTRAIT else 0.13).next_to(new, RIGHT, buff=0.15)
        tchk = check_mark(r=0.14 if PORTRAIT else 0.17).move_to(self.tray[3].get_corner(UR) + LEFT * 0.12)
        self.sfx("ding", -8)
        self.play(FadeTransform(self.line2, new), FadeIn(chk, scale=0.5), FadeIn(tchk, scale=0.5),
                  self.tray[3].box.animate.set_stroke(C_MATCH, width=5), run_time=0.5)
        self.line2 = new
        self.play(Indicate(VGroup(self.line1, new), color=C_MATCH, scale_factor=1.04),
                  Flash(self.den_bits[1], color=C_MATCH, line_length=0.2), run_time=max(1 / 30, c.left(0.7)))

    def quick_fail(self, letter):
        i = "ABCD".index(letter)
        xt = x_mark(r=0.13).move_to(self.tray[i].get_corner(UR) + LEFT * 0.12)
        self.sfx("boing", -10)
        self.play(self.tray[i].animate.set_opacity(0.45), FadeIn(xt, scale=0.5), run_time=0.3)

    def beat_tt_test(self, c):
        """TikTok: three fast try-ons — the fence stops the lion, the cave is shared by everyone, the den fits."""
        hs, g = M["hs"], M["ground"]
        by = on_ground(backyard(0.95 * hs), M["hx"] + 0.15, g)
        self.play(FadeIn(by, shift=UP * 0.2), self.tray[2].box.animate.set_stroke(C_ACC, width=4), run_time=0.35)
        self.bring_to_front(self.lion)
        home = self.lion.get_center()
        self.play(self.walk(self.lion, self.lion_to(by.fence.get_left()[0]), hops=2), run_time=0.5)
        q = lat("?", 40, color=C_PLACE, weight=BOLD).next_to(self.lion.head, UP, buff=0.05)
        self.play(self.lion.animate.shift(LEFT * 0.2), Wiggle(by.fence, scale_value=1.05), FadeIn(q, scale=0.4), run_time=0.35)
        self.quick_fail("C")
        self.play(FadeOut(by), FadeOut(q), self.lion.animate.move_to(home), run_time=0.3)
        self.remove(by, q)
        c.until(self.at(c, "ኬቭ") - 0.1)
        cv = on_ground(cave(0.95 * hs), M["hx"], g)
        self.play(FadeIn(cv, shift=UP * 0.2), self.tray[1].box.animate.set_stroke(C_ACC, width=4), run_time=0.3)
        self.bring_to_front(self.lion)
        m = cv.mouth
        bt = bat(1.3 * hs).move_to(m.get_center() + UP * 0.2)
        br = bear(1.2 * hs).move_to(m.get_center())
        hu = on_ground(human(0.95 * hs), cv.get_right()[0] - 0.3 * hs, g)
        self.play(self.walk(self.lion, self.lion_to(m.get_right()[0] - 0.05), hops=2), run_time=0.5)
        self.sfx("whoosh", -12)
        self.play(bt.animate.shift(UP * 1.0 * hs + RIGHT * 0.8 * hs), br.animate.shift(RIGHT * 0.5 * hs), FadeIn(hu, shift=LEFT * 0.3),
                  run_time=0.5)
        tag = self.own_tag_at(VGroup(lat("CAVE", 24, color=C_ANY, weight=BOLD), lat("→", 26, color=INK), am("ማንም", 24, color=INK)
                                     ).arrange(RIGHT, buff=0.12), C_ANY)
        self.play(FadeIn(tag, shift=LEFT * 0.2), run_time=0.3)
        self.quick_fail("B")
        self.play(FadeOut(VGroup(cv, bt, br, hu, tag)), self.lion.animate.move_to(home), run_time=0.3)
        self.remove(cv, bt, br, hu, tag)
        c.until(self.at(c, "ዴን") - 0.1)
        dn = on_ground(den(0.9 * hs), M["hx"], g)
        self.play(FadeIn(dn, shift=UP * 0.2), self.tray[3].box.animate.set_stroke(C_ACC, width=4), run_time=0.3)
        self.bring_to_front(self.lion)
        self.play(self.walk(self.lion, self.lion_to(dn.mouth.get_right()[0] - 0.05), hops=2), run_time=0.5)
        self.play(self.lion.animate.stretch(0.85, 1, about_edge=DOWN), self.lion.head.eyes.animate.stretch(0.2, 1),
                  run_time=0.3)
        hrt = heart(1.0).next_to(self.lion, UP, buff=0.05)
        new = self.l2("DEN", C_MATCH)
        chk = check_mark(r=0.13).next_to(new, RIGHT, buff=0.15)
        tchk = check_mark(r=0.13).move_to(self.tray[3].get_corner(UR) + LEFT * 0.12)
        self.sfx("ding", -8)
        self.play(FadeIn(hrt, scale=0.3), FadeTransform(self.line2, new), FadeIn(chk, scale=0.5), FadeIn(tchk, scale=0.5),
                  self.tray[3].box.animate.set_stroke(C_MATCH, width=5), run_time=0.45)
        self.line2 = new
        self.play(Indicate(VGroup(self.line1, new), color=C_MATCH, scale_factor=1.04), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.beat_why_wrong(c, {
            "A": [bee(0.75), am("የንብ ቤት · bee's home", 22, color=INK)],
            "B": [am("የማንም መጠለያ · anyone's shelter", 22, color=INK)],
            "C": [am("ቦታ ነው · a place", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 36
        body = [am("① የወል ስም (cave, place) አትምረጡ", f, weight=BOLD),
                am("② የዚያን እንስሳ ልዩ የቤት ስም ፈልጉ", f, weight=BOLD),
                lat("BIRD → NEST  ·  BEE → HIVE  ·  LION → DEN", f - 6, weight=BOLD,
                    t2c={"BIRD": C_ANIMAL, "BEE": C_ANIMAL, "LION": C_ANIMAL, "NEST": C_HOME, "HIVE": C_HOME, "DEN": C_HOME})]
        g = self.card("የፈተና ምክር · analogy", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, b in zip(("የወል", "የዚያን", "ልዩ"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}
RECAP = ["NEST = የ BIRD ቤት ስም", "DEN = የ LION ቤት ስም", "CAVE = የማንም መጠለያ"]


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("________",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(self.at(c, "ኔስት"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "ባዶውን"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("nest") as c:
            self.beat_nest(c)
        with self.cue("bridge") as c:
            self.beat_bridge(c)
        with self.cue("gallery") as c:
            self.beat_gallery(c)
        with self.cue("lion") as c:
            self.beat_lion(c)
        with self.cue("tryA") as c:
            self.beat_tryA(c)
        with self.cue("tryC") as c:
            self.beat_tryC(c)
        with self.cue("tryB") as c:
            self.beat_tryB(c)
        with self.cue("caveno") as c:
            self.beat_caveno(c)
        with self.cue("tryD") as c:
            self.beat_tryD(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[1][2].set_color(INK)
            self.opts[1][0].set_stroke(DIM, width=2.5)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "AUTOMOBILE : GARAGE — ሌላ analogy")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, quick=True)
        self.build_question(Q, highlight=("________",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bridge") as c:
            self.clear(0.3)
            self.build_lines()
            gal = self.build_gallery(w=1.95, h=2.25, buff=0.15, y=2.9, size=22)
            self.gal = gal
            show = VGroup(gal[0], gal[1], gal[4]).arrange(RIGHT, buff=0.18).move_to(L["cx"] * RIGHT + UP * 2.9)
            c.until(self.at(c, "ኔስት"))
            self.play(Write(self.line1), run_time=0.7)
            self.pop_card(gal[0], rt=0.8)
            c.until(self.at(c, "ሃይቭ"))
            self.pop_card(gal[1], rt=0.8)
            self.pop_card(gal[4], rt=0.6)
            self.lion = lion(M["ls"])
            self.lion.move_to(self.stage_lion_pos())
            self.build_tray()
            self.play(FadeIn(self.lion, shift=RIGHT * 0.5), Write(self.line2),
                      LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.15), run_time=0.8)
            xt = x_mark(r=0.13).move_to(self.tray[0].get_corner(UR) + LEFT * 0.12)
            self.play(self.tray[0].animate.set_opacity(0.45), FadeIn(xt, scale=0.5), Indicate(show[1].lbl, color=C_BAD),
                      run_time=0.4)
            self.wait(max(1 / 30, c.left(0.3)))
        with self.cue("tt_test") as c:
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 4", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
