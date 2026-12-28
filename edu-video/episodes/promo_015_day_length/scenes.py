"""Daily promo 15 — day length: near the equator it barely changes, far from it the change is large (tilted axis)
Render (portrait only): ASPECT=9:16 manim -r 1080,1920 --fps 30 --media_dir media scenes.py TikTok
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("promo9_scenes", HERE.parent / "promo_009_addis_cool" / "scenes.py")
P9 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P9)

CX = L["cx"]


def at(x, y):
    return RIGHT * (CX + x) + UP * y

C_DAY = "#FACC15"
C_NIGHT = "#334155"
C_ADD = "#22C55E"
C_LON = "#60A5FA"


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "DAYLIGHT"
    EASY = "አዲስ አበባ · 12 ሰዓት ገደማ"
    OOPS = "ለንደን ግን…?"

    def bar(self, hours, col, label, y):
        w = hours / 17 * 3.9
        b = Rectangle(width=w, height=0.42, fill_color=col, fill_opacity=0.9, stroke_width=0)
        b.move_to(at(-2.2 + w / 2, y))
        t = lat(label, 26, color=INK, weight=BOLD).next_to(b, RIGHT, buff=0.12)
        return b, t

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.06))
        ha = am("አዲስ አበባ", 30, color=C_ADD, weight=BOLD).move_to(at(-1.6, 5.0))
        bars = [self.bar(11.5, C_ADD, "Dec 11.5 h", 4.4), self.bar(12.7, C_ADD, "Jun 12.7 h", 3.85)]
        self.play(FadeIn(ha), *[GrowFromEdge(b, LEFT) for b, _ in bars], *[FadeIn(t) for _, t in bars], run_time=c.t(0.15))
        hl = am("ለንደን", 30, color=C_LON, weight=BOLD).move_to(at(-2.0, 3.1))
        lbars = [self.bar(8, C_LON, "Dec 8 h", 2.5), self.bar(16.5, C_LON, "Jun 16.5 h", 1.95)]
        self.play(FadeIn(hl), *[GrowFromEdge(b, LEFT) for b, _ in lbars], *[FadeIn(t) for _, t in lbars], run_time=c.t(0.2))
        q = am("ለምን?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 0.7))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.08))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g = VGroup(ha, hl, *[m for p in bars + lbars for m in p])
        self.q = q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ፀሐይ ስለምትቀርብ? አይደለም!", at(0, 0.7))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        R, ctr, tilt = 1.8, at(-0.2, 2.9), 23.5 * DEGREES
        night = AnnularSector(inner_radius=0, outer_radius=R, angle=PI, start_angle=PI / 2, fill_color=C_NIGHT, fill_opacity=0.9,
                              stroke_width=0).move_arc_center_to(ctr)
        globe = Circle(radius=R, stroke_color=INK, stroke_width=4).move_to(ctr)
        sun = VGroup(*[Arrow(ctr + RIGHT * (R + 1.5) + UP * y, ctr + RIGHT * (R + 0.35) + UP * y, buff=0, color=C_DAY, stroke_width=5,
                             tip_length=0.18) for y in (-1.0, 0, 1.0)])
        sl = am("ፀሐይ", 26, color=C_DAY, weight=BOLD).next_to(sun, UP, buff=0.1)
        self.play(FadeIn(night), Create(globe), FadeIn(sun), FadeIn(sl), run_time=c.t(0.1))
        ax_dir = rotate_vector(UP, -tilt)                      # north pole leans toward the sun (June)
        axis = DashedLine(ctr - ax_dir * (R + 0.45), ctr + ax_dir * (R + 0.45), color=INK, stroke_width=3)
        tl = lat("23.5°", 26, color=INK, weight=BOLD).next_to(axis.get_end(), RIGHT, buff=0.1)
        self.play(Create(axis), FadeIn(tl), run_time=c.t(0.08))
        perp = rotate_vector(RIGHT, -tilt)

        def lat_line(phi, col, name):
            m = ctr + ax_dir * R * np.sin(phi)
            half = R * np.cos(phi)
            a, b = m - perp * half, m + perp * half
            t = (ctr[0] - a[0]) / (b[0] - a[0])                # where the line crosses the day/night edge
            cut = a + (b - a) * t
            night_part = Line(a, cut, color=C_NIGHT, stroke_width=9)
            day_part = Line(cut, b, color=col, stroke_width=9)
            lab = am(name, 24, color=col, weight=BOLD).next_to(b, RIGHT, buff=0.1)
            frac = np.linalg.norm(b - cut) / np.linalg.norm(b - a)
            return VGroup(night_part, day_part, lab), frac

        eq, fe = lat_line(0.0, C_ADD, "ኢኳተር")
        lo, fl = lat_line(51.5 * DEGREES, C_LON, "ለንደን")
        self.play(Create(eq[0]), Create(eq[1]), FadeIn(eq[2]), run_time=c.t(0.1))
        self.play(Create(lo[0]), Create(lo[1]), FadeIn(lo[2]), run_time=c.t(0.1))
        r1 = am("ኢኳተር: ቀን ≈ 12 ሰዓት (ሁሌም)", 30, color=C_ADD, weight=BOLD).move_to(at(0, 0.45))
        r2 = am("ለንደን (ሰኔ): ቀን ≈ 16.5 ሰዓት", 30, color=C_LON, weight=BOLD).next_to(r1, DOWN, buff=0.2)
        fit(r1, 6.4), fit(r2, 6.4)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=c.t(0.08))
        self.play(FadeIn(r2, shift=UP * 0.2), Indicate(lo[1], color=C_LON), run_time=c.t(0.1))
        self.finish_see(c, "ዘንበል ማለቷ ነው ምክንያቱ", at(0, -1.3))
