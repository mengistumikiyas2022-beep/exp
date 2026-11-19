"""Channel art for "ማትሪክ በዓይን · Matric Q&A".

    manim -s -r 2560,1440 branding.py Banner      # YouTube banner; text inside the 1546x423 safe area
    ASPECT=1:1 manim -s -r 800,800 branding.py Avatar
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_VX  # noqa: E402

if os.environ.get("ASPECT") == "1:1":
    config.frame_width = config.frame_height = 8.0

NAME_AM, NAME_EN = "ማትሪክ በዓይን", "Matric Q&A"
YEL, BLK, LAT = "#FFD60A", "#05040A", "Noto Sans"


def bg(scene, c1="#1E0B5C", c2="#7C2BEA"):
    w, h = config.frame_width, config.frame_height
    r = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0).set_fill(color=[c1, c2], opacity=1).set_sheen_direction(UR)
    scene.add(r)


def eye_logo(s=1.0):
    """an eye (በዓይን = 'with the eyes') whose pupil is a question mark."""
    top = ArcBetweenPoints(LEFT * 1.6, RIGHT * 1.6, angle=-1.6)
    bot = ArcBetweenPoints(RIGHT * 1.6, LEFT * 1.6, angle=-1.6)
    lens = VMobject().append_points(top.points).append_points(bot.points)
    lens.set_fill(WHITE, 1).set_stroke(BLK, 10)
    iris = Circle(radius=0.72, fill_color=YEL, fill_opacity=1, stroke_color=BLK, stroke_width=8)
    q = Text("?", font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(iris).shift(DOWN * 0.02)
    return VGroup(lens, iris, q).scale(s)


class Avatar(Scene):
    def construct(self):
        bg(self)
        logo = eye_logo(1.7)
        self.add(Circle(radius=3.55, stroke_color=YEL, stroke_width=14), logo)


class Banner(Scene):
    def construct(self):
        bg(self)
        # decorative exam-world motifs outside the safe area (seen only on TV / desktop)
        deco = VGroup(
            MathTex(r"a=\frac{\Delta v}{\Delta t}", font_size=64), MathTex(r"v=u+at", font_size=64),
            MathTex(r"s=ut+\tfrac12at^2", font_size=56), MathTex(r"F=ma", font_size=72),
            MathTex(r"E=mc^2", font_size=60), MathTex(r"V=IR", font_size=64),
        ).set_color(WHITE).set_opacity(0.12)
        spots = [LEFT * 5.6 + UP * 2.6, RIGHT * 5.4 + UP * 2.7, LEFT * 5.9 + DOWN * 2.6,
                 RIGHT * 5.7 + DOWN * 2.5, LEFT * 2.0 + UP * 3.2, RIGHT * 1.8 + DOWN * 3.2]
        for m, p in zip(deco, spots):
            m.move_to(p)
        # safe area 1546x423 px of 2560x1440 -> 8.59 x 2.35 units, centred
        logo = eye_logo(0.62)
        t1 = Text(NAME_AM, font=AM_FONT, font_size=92, color=WHITE, weight=BOLD).set_stroke(BLK, 9, background=True)
        t2 = Text(NAME_EN, font=LAT, font_size=40, color=YEL, weight=HEAVY).set_stroke(BLK, 6, background=True)
        sub = Text("የመግቢያ ፈተና ጥያቄ በጥያቄ · በአኒሜሽን · በአማርኛ", font=AM_FONT, font_size=30, color=WHITE, weight=BOLD)
        chips = VGroup(*[self.chip(s) for s in ("EUEE · Grade 12", "ፊዚክስ", "ያለፉ ፈተናዎች")]).arrange(RIGHT, buff=0.15)
        head = VGroup(t1, t2).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        text = VGroup(head, sub, chips).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        block = VGroup(logo, text).arrange(RIGHT, buff=0.4)
        block.scale_to_fit_width(min(block.width, 8.3))
        if block.height > 2.25:
            block.scale_to_fit_height(2.25)
        self.add(deco, block)

    @staticmethod
    def chip(s):
        t = Text(s, font=AM_FONT, font_size=24, color=BLK, weight=BOLD)
        box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.32, height=t.height + 0.2, fill_color=YEL, fill_opacity=1, stroke_width=0)
        return VGroup(box, t.move_to(box))
