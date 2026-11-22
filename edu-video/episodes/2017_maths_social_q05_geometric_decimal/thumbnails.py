"""2017 Maths (Social) Q5 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: 0.2525… split into coloured "25" blocks with a hop arrow and "r = ?" / "0.1 or 0.01?" /
    four option tiles; the answer (A: 0.25 and 0.01) is NOT shown or singled out
  * series identity in the same place every episode: yellow exam band on top, red "Q5" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 5, "2017", "geometric series"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"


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


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2s = Text(SUBJ, font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    l2t = pill(SUBJ_TAG, 20, fg=WHITE, bgc="#5B21B6", font=LAT)
    l2 = VGroup(l2s, l2t).arrange(RIGHT, buff=0.15)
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




BCOL = ["#FACC15", "#FB923C", "#F472B6", "#A78BFA"]


def blocks(s=1.0, n=3, hop=True):
    """'0.' + n coloured "25" tiles (2 digits each) + '…', thumbnail weight; optional hop arrow with a '?'."""
    fs = 96 * s
    zero = MathTex("0.", font_size=fs, color=WHITE).set_stroke(BLK, 10, background=True)
    tiles = VGroup()
    for b in range(n):
        dg = VGroup(*[MathTex(ch, font_size=fs, color=BLK) for ch in "25"]).arrange(RIGHT, buff=0.08 * s)
        box = RoundedRectangle(corner_radius=0.14 * s, width=dg.width + 0.4 * s, height=dg.height + 0.45 * s,
                               fill_color=BCOL[b], fill_opacity=1, stroke_color=BLK, stroke_width=7)
        tiles.add(VGroup(box, dg.move_to(box)))
    tiles.arrange(RIGHT, buff=0.12 * s)
    dots = MathTex(r"\ldots", font_size=fs, color=WHITE).set_stroke(BLK, 10, background=True)
    row = VGroup(zero, tiles, dots).arrange(RIGHT, buff=0.14 * s)
    dots.align_to(zero, DOWN)
    out = VGroup(row)
    if hop:
        arr = CurvedArrow(tiles[0].get_top() + UP * 0.1, tiles[1].get_top() + UP * 0.1, angle=-PI * 0.6,
                          color=WHITE, stroke_width=9, tip_length=0.32)
        q = bold("?", int(110 * s), YEL, stroke=12).next_to(arr, UP, buff=0.05)
        out.add(arr, q)
    out.tiles = tiles
    return out


# ---------------------------------------------------------------- variant A: what is the ratio?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = VGroup(MathTex("r", font_size=180, color=YEL).set_stroke(BLK, 12, background=True),
                    bold("= ?", 150, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = amb("ስንት ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(LEFT, buff=0.55).set_y(mid + 0.1)
        b = blocks(1.0).move_to([3.0, mid - 0.25, 0])
        if b.get_right()[0] > config.frame_width / 2 - 0.3:
            b.scale_to_fit_width(b.width - (b.get_right()[0] - config.frame_width / 2 + 0.3)).shift(LEFT * 0.0)
            b.set_x(config.frame_width / 2 - 0.3 - b.width / 2)
        self.add(b, head, band)


# ---------------------------------------------------------------- variant B: 0.1 or 0.01?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        a = MathTex("0.1", font_size=220, color=WHITE).set_stroke(BLK, 14, background=True)
        b = MathTex("0.01", font_size=220, color=WHITE).set_stroke(BLK, 14, background=True)
        vs = amb("ወይስ", 84, YEL)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.5).move_to([-0.3, mid + 0.6, 0])
        sub = VGroup(bold("RATIO", 70, WHITE, stroke=10), blocks(0.55, n=2, hop=False)).arrange(RIGHT, buff=0.45)
        sub.next_to(row, DOWN, buff=0.45).set_x(-0.8)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam tiles)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        m = blocks(0.62, n=2, hop=False).next_to(head, DOWN, buff=0.45, aligned_edge=LEFT)
        tiles = VGroup()
        for Lt, (x, y) in zip("ABCD", (("0.25", "0.01"), ("25", "0.01"), ("0.25", "0.1"), ("2.5", "0.1"))):
            sq = RoundedRectangle(corner_radius=0.22, width=3.3, height=1.9, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            mm = MathTex(x + r",\ " + y, font_size=70, color=BLK)
            t = VGroup(Text(Lt, font=LAT, font_size=50, color="#5B21B6", weight=HEAVY), mm).arrange(DOWN, buff=0.12)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9)
        if tiles.width > 6.4:
            tiles.scale_to_fit_width(6.4)
        tiles.to_edge(RIGHT, buff=0.5)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, m, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(MathTex("r", font_size=200, color=YEL).set_stroke(BLK, 12, background=True),
                    bold("= ?", 160, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = amb("ስንት ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.2).next_to(band, DOWN, buff=0.6).set_x(-0.3)
        b = blocks(0.78).next_to(head, DOWN, buff=0.9)
        b.scale_to_fit_width(min(b.width, 6.6)).set_x(-0.3)
        self.add(b, head, band)
