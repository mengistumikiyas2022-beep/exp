"""Daily promo 13 — why cutting onions makes you cry: broken cells, an enzyme, an irritating gas, tears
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

C_ONION = "#C084FC"
C_GAS = "#FDE047"
C_TEAR = "#38BDF8"


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "KITCHEN"
    EASY = "ሽንኩርት መክተፍ…"
    OOPS = "እንባ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        onion = VGroup(*[Ellipse(width=2.4 - 0.45 * i, height=2.0 - 0.35 * i, stroke_color=C_ONION, stroke_width=5) for i in range(4)]).move_to(at(0, 3.6))
        self.play(LaggedStart(*[Create(o) for o in onion], lag_ratio=0.15), run_time=c.t(0.25))
        q = am("ምን አደረገን?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 1.3))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = onion, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.05))
        self.wrong_g = self.show_wrong(c, "ጭማቂው ተረጨ? ዋናው ጋዝ ነው!", at(0, 1.3))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        cells = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.75, height=0.55, stroke_color=C_ONION, stroke_width=3,
                                          fill_color=C_ONION, fill_opacity=0.12) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.06)
        cells.move_to(at(-1.4, 2.4))
        cl = am("ሴሎች", 26, color=C_ONION, weight=BOLD).next_to(cells, DOWN, buff=0.15)
        self.play(FadeIn(cells), FadeIn(cl), run_time=c.t(0.08))
        knife = Line(cells.get_corner(UR) + UP * 0.5 + RIGHT * 0.2, cells.get_corner(DL) + DOWN * 0.3 + LEFT * 0.2, color=INK, stroke_width=6)
        self.sfx("whoosh", -10)
        self.play(Create(knife), run_time=c.t(0.06))
        hit = [cells[i] for i in (3, 2, 6, 5, 9, 8)]
        self.play(*[h.animate.set_stroke(C_BAD, width=4).set_fill(C_BAD, 0.25).rotate(0.25) for h in hit], FadeOut(knife), run_time=c.t(0.08))
        s1 = am("ሴል ይፈርሳል → ኢንዛይም → ጋዝ", 30, color=C_ACC, weight=BOLD).move_to(at(0, 0.4))
        fit(s1, 6.4)
        self.play(Write(s1), run_time=c.t(0.12))
        eye = VGroup(Ellipse(width=1.6, height=0.85, stroke_color=INK, stroke_width=5),
                     Circle(radius=0.28, fill_color="#7C3AED", fill_opacity=1, stroke_width=0)).move_to(at(1.7, 4.4))
        el = am("ዓይን", 26, color=INK, weight=BOLD).next_to(eye, RIGHT, buff=0.15)
        self.play(FadeIn(eye), FadeIn(el), run_time=c.t(0.06))
        rng = np.random.default_rng(13)
        gas = VGroup(*[Dot(h.get_center() + np.array([rng.uniform(-0.2, 0.2), rng.uniform(-0.15, 0.15), 0]), radius=0.06, color=C_GAS)
                       for h in hit for _ in range(3)])
        self.play(FadeIn(gas), run_time=c.t(0.04))
        self.play(*[g.animate.move_to(eye.get_center() + np.array([rng.uniform(-0.6, 0.6), rng.uniform(-0.6, -0.25), 0])) for g in gas],
                  run_time=c.t(0.14), rate_func=smooth)
        tears = VGroup(*[Dot(eye.get_bottom() + LEFT * 0.3 + RIGHT * 0.3 * i, radius=0.09, color=C_TEAR) for i in range(3)])
        self.sfx("pop", -12)
        self.play(FadeIn(tears), run_time=c.t(0.04))
        self.play(*[t.animate.shift(DOWN * 1.2) for t in tears], FadeOut(gas, shift=DOWN * 0.8), run_time=c.t(0.08))
        self.drop(tears, rt=c.t(0.03))
        self.finish_see(c, "እንባ ጋዙን ያጥባል", at(0, -1.2))
