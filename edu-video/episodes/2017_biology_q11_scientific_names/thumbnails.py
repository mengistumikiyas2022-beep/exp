"""2017 Biology Q11 (how to write the scientific names of human being, dog and housefly) YouTube thumbnails
(3 variants for Studio "Test & Compare") + Shorts/TikTok cover. Also holds the organism icons the video uses.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: "Homo Sapiens" and "Homo sapiens" on two identical plates (same size, colour and weight), or a
    capital "S" and a small "s" on two identical tiles — neither is chosen, so the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q11"
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
sys.path.insert(0, str(HERE))
from voicesync import AM_FONT, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 11, "2017", "scientific names"

# organism colours (shared with scenes.py)
C_HUM = "#F9A8D4"     # human being
C_DOG = "#D6A86C"     # dog
C_FLY = "#94A3B8"     # housefly
C_WING = "#BAE6FD"


# ---------------------------------------------------------------- organism icons (video + thumbnails)
def _blob(w, h, col, r=None):
    return RoundedRectangle(corner_radius=r if r is not None else min(w, h) / 2 * 0.95, width=w, height=h,
                            fill_color=col, fill_opacity=1, stroke_width=0)


def human_icon(h=1.0, col=C_HUM, outline=None):
    """a person pictogram, about h tall."""
    head = Circle(radius=0.15, fill_color=col, fill_opacity=1, stroke_width=0).move_to([0, 0.38, 0])
    torso = _blob(0.36, 0.44, col, 0.1).move_to([0, 0.0, 0])
    arms = VGroup(_blob(0.1, 0.38, col).move_to([-0.25, 0.0, 0]).rotate(-0.12),
                  _blob(0.1, 0.38, col).move_to([0.25, 0.0, 0]).rotate(0.12))
    legs = VGroup(_blob(0.13, 0.4, col).move_to([-0.09, -0.36, 0]), _blob(0.13, 0.4, col).move_to([0.09, -0.36, 0]))
    g = VGroup(legs, arms, torso, head)
    if outline:
        g.set_stroke(outline, 6, background=True)
    return g.scale_to_fit_height(h)


def dog_icon(h=1.0, col=C_DOG, dark="#5B3A1A", outline=None):
    """a dog seen from the side, facing right, about h tall."""
    body = _blob(0.95, 0.36, col, 0.16).move_to([0, 0.06, 0])
    legs = VGroup(*[_blob(0.11, 0.36, col, 0.05).move_to([x, -0.22, 0]) for x in (-0.37, -0.22, 0.2, 0.35)])
    neck = _blob(0.22, 0.3, col, 0.1).move_to([0.42, 0.24, 0]).rotate(-0.5)
    head = Circle(radius=0.19, fill_color=col, fill_opacity=1, stroke_width=0).move_to([0.56, 0.36, 0])
    snout = _blob(0.24, 0.15, col, 0.07).move_to([0.74, 0.29, 0])
    nose = Circle(radius=0.045, fill_color=dark, fill_opacity=1, stroke_width=0).move_to([0.86, 0.32, 0])
    eye = Circle(radius=0.03, fill_color=dark, fill_opacity=1, stroke_width=0).move_to([0.6, 0.41, 0])
    ear = Polygon([0.44, 0.5, 0], [0.56, 0.54, 0], [0.44, 0.24, 0], fill_color=dark, fill_opacity=1, stroke_width=0)
    tail = ArcBetweenPoints([-0.44, 0.16, 0], [-0.6, 0.46, 0], angle=-1.0, color=col, stroke_width=9)
    g = VGroup(tail, legs, body, neck, head, snout, ear, nose, eye)
    if outline:
        g.set_stroke(outline, 6, background=True)
        tail.set_stroke(col, 9)
    return g.scale_to_fit_height(h)


def fly_icon(h=1.0, col=C_FLY, outline=None):
    """a housefly from above: dark body, two glassy wings, red eyes, six legs; about h tall."""
    legs = VGroup()
    for sy, ln in ((0.12, 0.34), (-0.02, 0.36), (-0.16, 0.32)):
        for sx in (-1, 1):
            a = np.array([sx * 0.1, sy, 0])
            b = a + np.array([sx * ln, -0.08 + 0.5 * sy, 0])
            legs.add(Line(a, b, color="#475569", stroke_width=4))
    wings = VGroup(*[Ellipse(width=0.3, height=0.66, fill_color=C_WING, fill_opacity=0.55, stroke_color=WHITE,
                             stroke_width=2).rotate(-sx * 0.45).move_to([sx * 0.22, -0.08, 0]) for sx in (-1, 1)])
    thorax = Ellipse(width=0.32, height=0.3, fill_color="#334155", fill_opacity=1, stroke_width=0).move_to([0, 0.14, 0])
    abdomen = Ellipse(width=0.3, height=0.46, fill_color=col, fill_opacity=1, stroke_width=0).move_to([0, -0.18, 0])
    stripes = VGroup(*[Line([-0.12, y, 0], [0.12, y, 0], color="#334155", stroke_width=4) for y in (-0.1, -0.22)])
    head = Circle(radius=0.13, fill_color="#334155", fill_opacity=1, stroke_width=0).move_to([0, 0.36, 0])
    eyes = VGroup(*[Circle(radius=0.075, fill_color="#DC2626", fill_opacity=1, stroke_width=0).move_to([sx * 0.085, 0.39, 0])
                    for sx in (-1, 1)])
    g = VGroup(legs, abdomen, stripes, thorax, wings, head, eyes)
    if outline:
        VGroup(abdomen, thorax, head).set_stroke(outline, 5, background=True)
    return g.scale_to_fit_height(h)


def organisms(h=1.0, buff=0.35, outline=None):
    return VGroup(human_icon(h, outline=outline), dog_icon(h * 0.8, outline=outline),
                  fly_icon(h * 0.85, outline=outline)).arrange(RIGHT, buff=buff)


# ---------------------------------------------------------------- thumbnail helpers
def bold(text, size, color=WHITE, font=LAT, stroke=10, slant=NORMAL):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY if font == LAT else BOLD, slant=slant)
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
    l2 = Text("ባዮሎጂ · BIOLOGY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- art (no answer shown)
def name_plate(second, size=70, w=None):
    """'Homo ' + second word (italic, as in print) on a dark plate. Both plates of a pair look exactly alike."""
    t = bold("Homo " + second, size, WHITE, stroke=9, slant=ITALIC)     # one Text: one shared baseline
    pl =RoundedRectangle(corner_radius=0.22, width=w or t.width + 0.8, height=t.height + 0.6, fill_color="#111827",
                          fill_opacity=0.9, stroke_color=BLK, stroke_width=7)
    q = bold("?", int(size * 0.9), YEL, stroke=9)
    return VGroup(pl, t.move_to(pl)), q


def plate_pair(size=70, buff=0.35):
    """'Homo Sapiens ?' over 'Homo sapiens ?' — identical plates, identical question marks."""
    a, qa = name_plate("Sapiens", size)
    b, qb = name_plate("sapiens", size, w=a[0].width)
    qa.next_to(a, RIGHT, buff=0.18)
    qb.next_to(b, RIGHT, buff=0.18)
    return VGroup(VGroup(a, qa), VGroup(b, qb)).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def letter_tile(ch, s=1.6):
    sq = RoundedRectangle(corner_radius=0.18 * s, width=s, height=s, fill_color=WHITE, fill_opacity=0.96,
                          stroke_color=BLK, stroke_width=8)
    t = Text(ch, font=LAT, font_size=int(80 * s), color=BLK, weight=HEAVY, slant=ITALIC)
    ref = Text(ch.upper(), font=LAT, font_size=int(80 * s), weight=HEAVY, slant=ITALIC)
    t.scale(0.66 * s / ref.height)       # same factor for 'S' and 's': the small letter stays visibly small
    t.move_to(sq)
    if ch.islower():                     # sit it on the capital's baseline
        t.align_to(ref.scale(0.66 * s / ref.height).move_to(sq), DOWN)
    return VGroup(sq, t)


# ---------------------------------------------------------------- variant A: capital or small?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ትልቅ ወይስ", 100, WHITE, stroke=14)
        h2 = amb("ትንሽ ፊደል?", 100, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        if head.width > 5.4:
            head.scale_to_fit_width(5.4)
        head.scale_to_fit_height(min(head.height, top - bot - 1.9))
        head.to_edge(LEFT, buff=0.55).set_y((top + bot) / 2 + 0.2)
        pair = plate_pair(66)
        art = VGroup(organisms(1.05, 0.4, outline=BLK), pair).arrange(DOWN, buff=0.35)
        art.scale_to_fit_height(min(art.height, top - bot - 1.75))
        if art.width > 6.0:
            art.scale_to_fit_width(6.0)
        art.next_to(head, RIGHT, buff=0.5).align_to(UP * (top - 0.3), UP)
        self.add(art, head, band)


# ---------------------------------------------------------------- variant B: S or s?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        w1 = amb("ሳይንሳዊ ስም", 96, WHITE, stroke=14)
        w2 = amb("እንዴት ይጻፋል?", 96, YEL, stroke=14)
        col = VGroup(w1, w2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        col.scale_to_fit_height(min(col.height, top - bot - 1.9))
        if col.width > 5.2:
            col.scale_to_fit_width(5.2)
        col.to_edge(LEFT, buff=0.55).set_y((top + bot) / 2 + 0.2)
        orr = amb("ወይስ", 60, YEL, stroke=10)
        pair = VGroup(letter_tile("S", 1.9), orr, letter_tile("s", 1.9)).arrange(RIGHT, buff=0.3)
        homo = bold("Homo ?apiens", 60, WHITE, stroke=9, slant=ITALIC)
        grp = VGroup(pair, homo).arrange(DOWN, buff=0.35)
        grp.scale_to_fit_height(min(grp.height, top - bot - 1.75))
        if grp.width > 6.0:
            grp.scale_to_fit_width(6.0)
        grp.next_to(col, RIGHT, buff=0.55).align_to(UP * (top - 0.3), UP)
        self.add(glow(pair[0][0], YEL, w=28), glow(pair[2][0], YEL, w=28), grp, col, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("የትኛው", 96)
        h2 = amb("ትክክል ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        row = organisms(1.2, 0.45, outline=BLK)
        row.next_to(head, DOWN, buff=0.45).align_to(head, LEFT)
        if row.width > 6.0:
            row.scale_to_fit_width(6.0).next_to(head, DOWN, buff=0.45).align_to(head, LEFT)
        if row.get_bottom()[1] < bot + 0.3:
            row.scale_to_fit_height(row.height - (bot + 0.3 - row.get_bottom()[1])).next_to(head, DOWN, buff=0.45
                                                                                           ).align_to(head, LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bot - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, row, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0F766E", "#22D3EE")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        g = VGroup(organisms(1.3, 0.45, outline=BLK), plate_pair(70, 0.4)).arrange(DOWN, buff=0.5)
        g.scale_to_fit_width(min(g.width, 6.2))
        g.next_to(band, DOWN, buff=0.55).set_x(-0.3)
        words = VGroup(amb("ትልቅ ወይስ", 100, WHITE, stroke=14), amb("ትንሽ ፊደል?", 100, YEL, stroke=14)
                       ).arrange(DOWN, buff=0.15)
        words.scale_to_fit_width(min(words.width, 6.2))
        avail = g.get_bottom()[1] - 0.4 - (-5.6)
        if words.height > avail:
            words.scale_to_fit_height(avail)
        words.next_to(g, DOWN, buff=0.45).set_x(-0.3)
        self.add(g, words, band)
