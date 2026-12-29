"""2017 Economics Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the drawings shared with scenes.py (house, people, loudspeaker + music notes, cigarette, syringe, cow, shield
bubble, virus, coin, government building).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a house blasting music between two neighbours with "?" — good or bad for whom? No option is
    marked and no verdict is shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "positive externality"
NEU = "#F1F5F9"
INKC = "#E5E7EB"
NOTE = "#FDBA74"       # music notes — peach
SHIELD = "#38BDF8"     # vaccinated / protection — sky
VIRUS = "#F97316"      # disease — orange


# =============================================================== drawings (shared with scenes.py)
def person(s=1.0, color=INKC, walking=False):
    head = Circle(radius=0.13, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.42, color=color, stroke_width=7)
    head.next_to(body, UP, buff=0.03)
    spread = 0.16 if walking else 0.1
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * 0.3 + LEFT * spread, color=color, stroke_width=7),
                  Line(body.get_end(), body.get_end() + DOWN * 0.3 + RIGHT * spread, color=color, stroke_width=7))
    arms = VGroup(Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + LEFT * 0.17, color=color,
                       stroke_width=6),
                  Line(body.get_start() + DOWN * 0.08, body.get_start() + DOWN * 0.3 + RIGHT * 0.17, color=color,
                       stroke_width=6))
    g = VGroup(head, body, legs, arms)
    g.shift(-np.array([0, g.get_bottom()[1], 0]))   # feet on y = 0
    return g.scale(s, about_point=ORIGIN)


def house(s=1.0, wall="#334155", roof="#B45309", edge="#CBD5E1"):
    """a small house standing on y = 0 (bottom centre at the origin); g.door, g.window."""
    body = Rectangle(width=1.5, height=1.1, fill_color=wall, fill_opacity=1, stroke_color=edge, stroke_width=3
                     ).move_to([0, 0.55, 0])
    top = Polygon([-0.95, 1.1, 0], [0.95, 1.1, 0], [0, 1.85, 0], fill_color=roof, fill_opacity=1, stroke_color=edge,
                  stroke_width=3)
    door = Rectangle(width=0.34, height=0.58, fill_color="#0F172A", fill_opacity=1, stroke_width=0
                     ).move_to([-0.3, 0.29, 0])
    window = Square(0.36, fill_color="#FDE68A", fill_opacity=0.85, stroke_color=edge, stroke_width=2
                    ).move_to([0.35, 0.62, 0])
    g = VGroup(body, top, door, window).scale(s, about_point=ORIGIN)
    g.door, g.window = door, window
    return g


def music_note(s=1.0, color=NOTE):
    headn = Ellipse(width=0.24, height=0.17, fill_color=color, fill_opacity=1, stroke_width=0).rotate(0.35)
    stem = Line(headn.get_right() + LEFT * 0.02, headn.get_right() + LEFT * 0.02 + UP * 0.48, color=color,
                stroke_width=5)
    flag = Line(stem.get_end(), stem.get_end() + RIGHT * 0.16 + DOWN * 0.16, color=color, stroke_width=5)
    return VGroup(headn, stem, flag).scale(s)


def speaker(s=1.0, color="#94A3B8"):
    box = RoundedRectangle(corner_radius=0.06, width=0.62, height=0.95, fill_color="#1E293B", fill_opacity=1,
                           stroke_color=color, stroke_width=3)
    woof = Circle(radius=0.2, fill_color="#475569", fill_opacity=1, stroke_color=color, stroke_width=3
                  ).move_to(box.get_center() + DOWN * 0.15)
    tw = Circle(radius=0.08, fill_color="#475569", fill_opacity=1, stroke_color=color, stroke_width=2
                ).move_to(box.get_center() + UP * 0.27)
    g = VGroup(box, woof, tw)
    g.shift(-np.array([0, g.get_bottom()[1], 0]))
    return g.scale(s, about_point=ORIGIN)


def sound_waves(s=1.0, color=NOTE, side=RIGHT):
    arcs = VGroup(*[Arc(radius=0.18 + 0.14 * k, start_angle=-0.6, angle=1.2, stroke_color=color, stroke_width=4)
                    for k in range(3)])
    if side is LEFT or np.allclose(side, LEFT):
        arcs.rotate(PI, about_point=ORIGIN)
    return arcs.scale(s, about_point=ORIGIN)


def cigarette(s=1.0):
    stick = Rectangle(width=1.05, height=0.14, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    filt = Rectangle(width=0.3, height=0.14, fill_color="#F59E0B", fill_opacity=1, stroke_width=0
                     ).next_to(stick, LEFT, buff=0)
    ember = Rectangle(width=0.06, height=0.14, fill_color="#EF4444", fill_opacity=1, stroke_width=0
                      ).next_to(stick, RIGHT, buff=0)
    smoke = VGroup(*[ParametricFunction(lambda t, k=k: np.array([0.08 * np.sin(5 * t + k), t, 0]), t_range=[0, 0.6],
                                        stroke_color="#94A3B8", stroke_width=4).shift(RIGHT * 0.12 * k)
                     for k in range(2)]).next_to(ember, UP, buff=0.04)
    return VGroup(filt, stick, ember, smoke).scale(s)


def syringe(s=1.0, liquid=SHIELD):
    barrel = Rectangle(width=1.0, height=0.3, fill_color="#E2E8F0", fill_opacity=0.25, stroke_color=WHITE,
                       stroke_width=3)
    fluid = Rectangle(width=0.62, height=0.24, fill_color=liquid, fill_opacity=1, stroke_width=0
                      ).align_to(barrel, RIGHT).shift(LEFT * 0.03)
    plunger = Line(barrel.get_left(), barrel.get_left() + LEFT * 0.35, color=WHITE, stroke_width=6)
    knob = Line(plunger.get_end() + UP * 0.16, plunger.get_end() + DOWN * 0.16, color=WHITE, stroke_width=7)
    grip = Line(barrel.get_left() + UP * 0.25 + RIGHT * 0.04, barrel.get_left() + DOWN * 0.25 + RIGHT * 0.04,
                color=WHITE, stroke_width=5)
    needle = Line(barrel.get_right(), barrel.get_right() + RIGHT * 0.45, color=WHITE, stroke_width=3)
    return VGroup(fluid, barrel, plunger, knob, grip, needle).rotate(0.6).scale(s)


def cow(s=1.0):
    body = RoundedRectangle(corner_radius=0.16, width=1.1, height=0.55, fill_color=WHITE, fill_opacity=1,
                            stroke_width=0)
    spots = VGroup(Ellipse(width=0.3, height=0.2, fill_color="#1F2937", fill_opacity=1, stroke_width=0
                           ).move_to(body.get_center() + LEFT * 0.2 + UP * 0.08),
                   Ellipse(width=0.22, height=0.16, fill_color="#1F2937", fill_opacity=1, stroke_width=0
                           ).move_to(body.get_center() + RIGHT * 0.25 + DOWN * 0.08))
    headc = RoundedRectangle(corner_radius=0.08, width=0.34, height=0.3, fill_color=WHITE, fill_opacity=1,
                             stroke_width=0).move_to(body.get_corner(UR) + RIGHT * 0.1 + DOWN * 0.02)
    snout = RoundedRectangle(corner_radius=0.05, width=0.2, height=0.12, fill_color="#FDA4AF", fill_opacity=1,
                             stroke_width=0).next_to(headc, DOWN, buff=-0.07).shift(RIGHT * 0.06)
    horns = VGroup(Line(headc.get_corner(UL), headc.get_corner(UL) + UP * 0.12 + LEFT * 0.06, color="#FDE68A",
                        stroke_width=5),
                   Line(headc.get_corner(UR), headc.get_corner(UR) + UP * 0.12 + RIGHT * 0.06, color="#FDE68A",
                        stroke_width=5))
    legs = VGroup(*[Line(body.get_bottom() + RIGHT * dx, body.get_bottom() + RIGHT * dx + DOWN * 0.3, color=WHITE,
                         stroke_width=7) for dx in (-0.38, -0.2, 0.22, 0.4)])
    tail = Line(body.get_left() + UP * 0.15, body.get_left() + LEFT * 0.12 + DOWN * 0.12, color=WHITE, stroke_width=4)
    g = VGroup(legs, tail, body, spots, headc, snout, horns)
    g.shift(-np.array([0, g.get_bottom()[1], 0]))
    return g.scale(s, about_point=ORIGIN)


def bare_ground(w=1.6, s=1.0):
    """over-grazed soil: a brown patch with a few dry stubs."""
    soil = Ellipse(width=w, height=0.22, fill_color="#92400E", fill_opacity=1, stroke_width=0)
    stubs = VGroup(*[Line([x, 0, 0], [x + 0.03, 0.1, 0], color="#A3A3A3", stroke_width=3) for x in
                     np.linspace(-w / 3, w / 3, 4)])
    return VGroup(soil, stubs).scale(s)


def shield_icon(s=1.0, color=SHIELD):
    pts = [[-0.3, 0.38, 0], [0.3, 0.38, 0], [0.3, 0.0, 0], [0.0, -0.42, 0], [-0.3, 0.0, 0]]
    body = Polygon(*pts, fill_color="#0C4A6E", fill_opacity=1, stroke_color=color, stroke_width=4).round_corners(0.06)
    cross = VGroup(Line(UP * 0.16, DOWN * 0.16, color=WHITE, stroke_width=5),
                   Line(LEFT * 0.16, RIGHT * 0.16, color=WHITE, stroke_width=5)).move_to(body.get_center() + UP * 0.03)
    return VGroup(body, cross).scale(s)


def virus(s=1.0, color=VIRUS):
    core = Circle(radius=0.17, fill_color=color, fill_opacity=1, stroke_color="#7C2D12", stroke_width=2)
    spikes = VGroup()
    for a in np.linspace(0, TAU, 9, endpoint=False):
        d = np.array([np.cos(a), np.sin(a), 0])
        spikes.add(Line(d * 0.17, d * 0.29, color=color, stroke_width=4))
        spikes.add(Dot(d * 0.31, radius=0.04, color=color))
    return VGroup(spikes, core).scale(s)


def coin(s=1.0, color="#FBBF24", mark="ብር"):
    d = Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_color="#92400E", stroke_width=3)
    t = Text(mark, font=AM_FONT if any(ord(ch) > 0x1200 for ch in mark) else LAT, font_size=16, color="#78350F",
             weight=BOLD).move_to(d)
    if t.width > 0.34:
        t.scale_to_fit_width(0.34)
    return VGroup(d, t).scale(s)


def gov_building(s=1.0, color="#818CF8"):
    roof = Polygon([-1.0, 0.55, 0], [1.0, 0.55, 0], [0, 1.05, 0], fill_color="#312E81", fill_opacity=1,
                   stroke_color=color, stroke_width=4)
    beam = Rectangle(width=2.0, height=0.16, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                     stroke_width=3).move_to([0, 0.47, 0])
    cols = VGroup(*[Rectangle(width=0.16, height=0.8, fill_color="#C7D2FE", fill_opacity=1, stroke_width=0)
                    .move_to([x, 0.0, 0]) for x in (-0.7, -0.35, 0.0, 0.35, 0.7)])
    base = Rectangle(width=2.1, height=0.18, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                     stroke_width=3).move_to([0, -0.48, 0])
    return VGroup(roof, beam, cols, base).scale(s)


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
    l2 = Text("ኢኮኖሚክስ · ECONOMICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def mini_block(w=4.6):
    """a street of three houses: the middle one blasts music, both neighbours get a '?' (good or bad — for whom?)."""
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.4, height=w * 0.6, fill_color=BLK, fill_opacity=0.6,
                             stroke_color=WHITE, stroke_width=5)
    road = Line(LEFT * 3.2, RIGHT * 3.2, stroke_color="#64748B", stroke_width=6)
    hs = VGroup(*[house(0.8).move_to([x, 0, 0], aligned_edge=DOWN) for x in (-2.2, 0, 2.2)])
    sp = speaker(0.85).move_to([0.95, 0, 0], aligned_edge=DOWN)
    notes = VGroup(music_note(1.1).move_to([-0.9, 2.05, 0]), music_note(1.3).move_to([0.2, 2.35, 0]),
                   music_note(1.1).move_to([1.35, 1.95, 0]))
    waves = VGroup(sound_waves(1.0).next_to(sp, RIGHT, buff=0.02), sound_waves(1.0, side=LEFT).move_to([-0.95, 0.6, 0]))
    qs = VGroup(*[Text("?", font=LAT, font_size=110, color=YEL, weight=HEAVY).set_stroke(BLK, 8, background=True)
                  .next_to(hs[k], UP, buff=0.1) for k in (0, 2)])
    scene = VGroup(road, hs, sp, waves, notes, qs)
    scene.scale_to_fit_width(w - 0.3)
    g = VGroup(plate, scene.move_to(plate))
    g.qs, g.notes = qs, notes
    return g


# ---------------------------------------------------------------- variant A: the trap (loud music)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ሙዚቃው", 112, YEL, stroke=13)
        h2 = bold("POSITIVE?", 104, WHITE, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        head.scale_to_fit_width(min(head.width, 6.0)).to_edge(LEFT, buff=0.5)
        head.set_y(top - 0.45 - head.height / 2)
        m = mini_block(5.9).to_edge(RIGHT, buff=0.4)
        m.align_to(UP * (top - 0.3), UP)
        sub = bold("EXTERNALITY", 44, NEU, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        self.add(m, glow(m.qs, YEL, w=22), head, sub, band)


# ---------------------------------------------------------------- variant B: + or −?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("POSITIVE", 104, "#BBF7D0", stroke=12)
        mid = amb("ወይስ", 70, YEL)
        w2 = bold("NEGATIVE?", 104, "#FECDD3", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.12)
        col.scale_to_fit_width(min(col.width, 5.8)).to_edge(LEFT, buff=0.6)
        col.set_y((top - config.frame_height / 2) / 2 + 0.15)
        m = mini_block(5.9).to_edge(RIGHT, buff=0.4)
        m.align_to(UP * (top - 0.3), UP)
        self.add(m, col, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("የትኛው", 110)
        h2 = amb("ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = VGroup(bold("POSITIVE", 44, NEU, stroke=8), bold("EXTERNALITY", 44, NEU, stroke=8)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.2)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h = VGroup(bold("POSITIVE", 104, YEL, stroke=12), bold("EXTERNALITY", 92, YEL, stroke=12),
                   amb("የትኛው ነው?", 104)).arrange(DOWN, buff=0.12)
        h.scale_to_fit_width(min(h.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = mini_block(5.6).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        self.add(m, glow(m.qs, YEL, w=22), h, band)
