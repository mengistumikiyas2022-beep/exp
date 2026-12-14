"""2017 History Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover,
plus the shared drawings scenes.py imports (Arabia map, the Kaaba, stone idols, tribal tents, a calendar page,
a crescent moon, figures).

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "what did it inherit?" — the Kaaba and the calendar are shown as equals, never marked
  * series identity in the same place every episode: yellow exam band, red "Q7" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

All drawings are simple original vector shapes (no copied artwork).

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, C_VX  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 7, "2017", "islam and pre-islamic arabia"

# one colour per idea (scenes + thumbnails)
C_KAABA = "#FACC15"     # the Kaaba / what continued (respect, pilgrimage, prayer direction)
C_IDOL = "#A8A29E"      # stone idols (removed)
C_TRIBE = "#FB923C"     # the tribes, their feuds and raids
C_HIJRI = "#60A5FA"     # time: the Hijri count
C_STATE = "#C084FC"     # religion + state
C_UMMAH = "#2DD4BF"     # brotherhood of believers (ummah)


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
    l2 = Text("ታሪክ · HISTORY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- map: Red Sea – Arabia – Gulf (simplified coasts)
SEA = "#174A7C"
SAND = "#6B5634"
SAND_ARABIA = "#7A6440"
SAND_EDGE = "#B89A62"
WIN = (30.0, 60.0, 10.0, 34.0)          # lon 30–60, lat 10–34
AFRICA = [(30, 31.3), (30.5, 31.45), (32.3, 31.3), (32.4, 30.3), (32.55, 29.95), (32.7, 29.6), (33.2, 28.6),
          (33.8, 27.3), (34.3, 26.3), (34.9, 25.1), (35.6, 23.9), (35.8, 23.0), (36.6, 22.2), (37.1, 21.0),
          (37.25, 19.6), (37.6, 18.7), (38.5, 18.0), (39.0, 16.8), (39.45, 15.6), (39.75, 15.2), (40.3, 14.7),
          (41.2, 13.8), (42.0, 13.2), (42.7, 12.8), (43.3, 12.4), (43.2, 11.6), (43.5, 11.2), (44.2, 10.4),
          (44.6, 10.0), (30, 10.0)]
ASIA = [(32.6, 31.1), (34.2, 31.3), (34.6, 31.9), (34.95, 32.8), (35.2, 33.3), (35.4, 34.0), (60, 34.0), (60, 25.3),
        (57.3, 25.8), (56.5, 27.1), (54.0, 26.6), (51.5, 27.8), (50.5, 29.5), (48.8, 30.0), (48.0, 29.4),
        (48.5, 28.3), (49.5, 27.0), (50.2, 26.0), (50.8, 24.8), (51.3, 26.1), (51.6, 25.0), (52.5, 24.2),
        (54.5, 24.2), (55.5, 25.4), (56.3, 26.2), (56.4, 24.9), (57.0, 23.9), (58.8, 23.6), (59.8, 22.5),
        (58.6, 21.0), (57.8, 19.8), (56.8, 18.5), (55.0, 17.5), (52.2, 16.0), (51.0, 15.2), (48.5, 14.1),
        (46.5, 13.4), (45.0, 12.8), (43.9, 12.6), (43.45, 12.7), (43.2, 13.3), (42.95, 14.8), (42.7, 16.3),
        (42.0, 17.5), (41.2, 18.6), (40.2, 20.1), (39.15, 21.5), (38.9, 22.8), (38.1, 24.0), (37.4, 25.0),
        (36.6, 26.0), (35.8, 27.3), (35.0, 28.1), (34.9, 29.5), (34.55, 28.2), (34.25, 27.75), (33.6, 28.3),
        (33.2, 28.9), (32.75, 29.6), (32.6, 30.0)]
PLACES = {"mecca": (39.83, 21.42), "medina": (39.61, 24.47)}
TRIBES = [(43.6, 26.6), (46.8, 23.2), (44.8, 18.8), (49.8, 20.4), (41.6, 29.2), (37.6, 28.2), (42.6, 22.4),
          (53.2, 21.4)]
HIJRA = [(39.83, 21.42), (40.25, 22.6), (39.95, 23.7), (39.61, 24.47)]     # Mecca → Medina (the Hijra)


class ArabiaMap(VGroup):
    """Red Sea (west) – Arabian Peninsula – the Gulf (east). ll(lon, lat) → scene point (equirectangular)."""

    def __init__(self, w=5.4):
        super().__init__()
        lo0, lo1, la0, la1 = WIN
        self.k = w / (lo1 - lo0)
        self.c0 = np.array([(lo0 + lo1) / 2, (la0 + la1) / 2, 0])
        self.sea = Rectangle(width=w, height=(la1 - la0) * self.k, fill_color=SEA, fill_opacity=1,
                             stroke_color=SAND_EDGE, stroke_width=3)
        self.africa = Polygon(*[self.raw(*p) for p in AFRICA], fill_color=SAND, fill_opacity=1,
                              stroke_color=SAND_EDGE, stroke_width=2.5)
        self.asia = Polygon(*[self.raw(*p) for p in ASIA], fill_color=SAND_ARABIA, fill_opacity=1,
                            stroke_color=SAND_EDGE, stroke_width=2.5)
        self.land = VGroup(self.africa, self.asia)
        self.add(self.sea, self.land)

    def raw(self, lo, la):
        return (np.array([lo, la, 0]) - self.c0) * self.k

    def ll(self, lo, la):
        s = self.sea.width / (WIN[1] - WIN[0])
        return self.sea.get_center() + (np.array([lo, la, 0]) - self.c0) * s

    def line(self, pts, color, width=4):
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly([self.ll(*p) for p in pts])
        return m


# ---------------------------------------------------------------- drawings
def kaaba(s=1.0, band=C_KAABA):
    """the Kaaba in a 3/4 view: a dark stone cube with a gold band and a gold door."""
    ink = "#57534E"
    front = Polygon([-0.55, -0.45, 0], [0.25, -0.45, 0], [0.25, 0.45, 0], [-0.55, 0.45, 0], fill_color="#1C1917",
                    fill_opacity=1, stroke_color=ink, stroke_width=2.5)
    side = Polygon([0.25, -0.45, 0], [0.6, -0.3, 0], [0.6, 0.6, 0], [0.25, 0.45, 0], fill_color="#0C0A09",
                   fill_opacity=1, stroke_color=ink, stroke_width=2.5)
    top = Polygon([-0.55, 0.45, 0], [0.25, 0.45, 0], [0.6, 0.6, 0], [-0.2, 0.6, 0], fill_color="#44403C",
                  fill_opacity=1, stroke_color=ink, stroke_width=2.5)
    b1 = Polygon([-0.55, 0.2, 0], [0.25, 0.2, 0], [0.25, 0.29, 0], [-0.55, 0.29, 0], fill_color=band, fill_opacity=1,
                 stroke_width=0)
    b2 = Polygon([0.25, 0.2, 0], [0.6, 0.35, 0], [0.6, 0.44, 0], [0.25, 0.29, 0], fill_color=band, fill_opacity=0.8,
                 stroke_width=0)
    door = Rectangle(width=0.16, height=0.3, fill_color=band, fill_opacity=1, stroke_width=0).move_to([0.05, -0.22, 0])
    g = VGroup(side, front, top, b1, b2, door).move_to(ORIGIN).scale(s)
    g.band = VGroup(b1, b2, door)
    return g


def idol(s=1.0, color=C_IDOL):
    """a small stone idol: a pillar body with a round head on a plinth."""
    ink = "#57534E"
    body = RoundedRectangle(corner_radius=0.06, width=0.22, height=0.42, fill_color=color, fill_opacity=1,
                            stroke_color=ink, stroke_width=2).move_to([0, 0.02, 0])
    head = Circle(radius=0.1, fill_color=color, fill_opacity=1, stroke_color=ink, stroke_width=2).move_to([0, 0.32, 0])
    base = Rectangle(width=0.32, height=0.07, fill_color="#78716C", fill_opacity=1, stroke_width=0).move_to([0, -0.22, 0])
    return VGroup(base, body, head).move_to(ORIGIN).scale(s)


def tent(s=1.0, color=C_TRIBE):
    """a low Bedouin tent."""
    ink = "#1F1A14"
    body = Polygon([-0.42, 0, 0], [0.42, 0, 0], [0.3, 0.26, 0], [0, 0.34, 0], [-0.3, 0.26, 0], fill_color="#7C2D12",
                   fill_opacity=1, stroke_color=color, stroke_width=2.5)
    door = Polygon([-0.07, 0, 0], [0.07, 0, 0], [0, 0.18, 0], fill_color=ink, fill_opacity=1, stroke_width=0)
    stripe = Line([-0.3, 0.17, 0], [0.3, 0.17, 0], color=color, stroke_width=2)
    return VGroup(body, stripe, door).move_to(ORIGIN).scale(s)


def crescent(r=0.5, color="#FDE68A"):
    """a thin crescent moon (lunar months)."""
    m = Difference(Circle(radius=r), Circle(radius=r * 0.86).shift(RIGHT * 0.38 * r), fill_color=color,
                   fill_opacity=1, stroke_color=color, stroke_width=1)
    return m.move_to(ORIGIN)


def calendar_page(s=1.0, text="1", color=C_HIJRI, sub=None):
    """a wall-calendar page: coloured header with two rings, a big number (or '?')."""
    page = RoundedRectangle(corner_radius=0.08, width=1.0, height=1.1, fill_color="#F5F5F4", fill_opacity=1,
                            stroke_color="#1F1A14", stroke_width=3)
    head = Rectangle(width=1.0, height=0.28, fill_color=color, fill_opacity=1, stroke_width=0).align_to(page, UP)
    rings = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.07, height=0.2, fill_color="#44403C",
                                      fill_opacity=1, stroke_width=0).move_to(head.get_top() + RIGHT * dx)
                     for dx in (-0.25, 0.25)])
    num = Text(text, font=LAT, font_size=60, color="#1F1A14", weight=HEAVY)
    if num.width > 0.8:
        num.scale_to_fit_width(0.8)
    num.move_to(page.get_center() + DOWN * 0.13)
    g = VGroup(page, head, rings, num)
    if sub:
        t = Text(sub, font=LAT, font_size=16, color="#1F1A14", weight=BOLD).move_to(head)
        if t.width > 0.9:
            t.scale_to_fit_width(0.9)
        g.add(t)
    g.num = num
    return g.scale(s)


def person(s=1.0, color=C_TRIBE, robe=None):
    head = Circle(radius=0.17, fill_color="#B7794A", fill_opacity=1, stroke_color="#1F1A14", stroke_width=2)
    body = Polygon([-0.33, -0.7, 0], [0.33, -0.7, 0], [0.2, -0.12, 0], [-0.2, -0.12, 0], fill_color=robe or color,
                   fill_opacity=1, stroke_color="#1F1A14", stroke_width=2)
    head.move_to([0, 0.08, 0])
    return VGroup(body, head).move_to(ORIGIN).scale(s)


def swords(s=1.0, color=C_BAD):
    """two crossed swords (feud / raid)."""
    def sword(angle):
        blade = Line(DOWN * 0.45, UP * 0.5, stroke_width=7, color="#E7E5E4")
        guard = Line(LEFT * 0.14, RIGHT * 0.14, stroke_width=7, color=color).move_to(DOWN * 0.3)
        grip = Line(DOWN * 0.3, DOWN * 0.5, stroke_width=8, color="#78350F")
        return VGroup(blade, guard, grip).rotate(angle, about_point=ORIGIN)
    return VGroup(sword(0.6), sword(-0.6)).scale(s)


def trap_pair():
    """the hook's two equal choices (no colour on either): the Kaaba and a calendar page."""
    k = kaaba(1.8)
    cal = VGroup(calendar_page(1.5, "?", color="#94A3B8"), crescent(0.42).shift(RIGHT * 0.95 + UP * 0.7))
    return k, cal


# ---------------------------------------------------------------- variant A: what did it inherit?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("እስልምና", 120, YEL)
        h2 = amb("ምን", 110)
        h3 = amb("ወረሰ?", 120)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_height(min(head.height, top + config.frame_height / 2 - 0.8))
        head.to_edge(LEFT, buff=0.6).set_y(mid)
        k, cal = trap_pair()
        pics = VGroup(k, cal).arrange(RIGHT, buff=1.5).scale(1.15).move_to([2.9, mid + 0.45, 0])
        q = bold("?", 170, YEL, stroke=14).move_to(pics).shift(LEFT * 0.15 + UP * 0.05)
        self.add(pics, q, head, band)


# ---------------------------------------------------------------- variant B: Kaaba or calendar?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("KAABA", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 70, YEL)
        right = bold("CALENDAR", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(10.4).set_x(-0.8)
        row.set_y(top - 0.5 - row.height / 2)
        k, cal = trap_pair()
        pics = VGroup(k, cal).arrange(RIGHT, buff=2.4).scale(1.45).set_x(-1.4)
        pics.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.1)
        q = bold("?", 200, YEL, stroke=14).move_to(pics).shift(RIGHT * 0.05)
        self.add(pics, q, row, band)


# ---------------------------------------------------------------- variant C: which one was inherited? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ተወረሰ?", 120, YEL)
        cn = crescent(0.6)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(5.2)
        block = VGroup(head, cn).arrange(DOWN, buff=0.4)
        block.scale_to_fit_height(min(block.height, top + config.frame_height / 2 - 0.7))
        block.to_edge(LEFT, buff=0.7).set_y((top - config.frame_height / 2) / 2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # keep the bottom-right ~20 % x 16 % clear: YouTube stamps the video length there
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, block, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("እስልምና", 130, YEL)
        h2 = amb("ምን ወረሰ?", 120)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        k, cal = trap_pair()
        k.scale(0.85)
        cal.scale(0.85)
        pic = VGroup(k, cal).arrange(RIGHT, buff=2.0).next_to(head, DOWN, buff=0.9).set_x(-0.3)
        vs = amb("ወይስ", 52, YEL).move_to([(k.get_right()[0] + cal.get_left()[0]) / 2, pic.get_y(), 0])
        topic = bold("KAABA · CALENDAR?", 50, YEL, stroke=8).scale_to_fit_width(5.6).next_to(
            pic, DOWN, buff=0.6).set_x(-0.3)
        self.add(pic, vs, head, topic, band)
