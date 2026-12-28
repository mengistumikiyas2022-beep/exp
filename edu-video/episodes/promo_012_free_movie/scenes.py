"""Daily promo 12 — opportunity cost: a free film still costs the study time you give up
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

C_FILM = "#F472B6"
C_STUDY = "#38BDF8"


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "TONIGHT"
    EASY = "2 ሰዓት ነፃ ጊዜ…"
    OOPS = "ፊልም ወይስ ጥናት?"

    def choice(self, text, col, pos):
        box = RoundedRectangle(corner_radius=0.2, width=2.8, height=1.7, fill_color=C_CARD, fill_opacity=1,
                               stroke_color=col, stroke_width=5).move_to(pos)
        t = am(text, 32, color=col, weight=BOLD).move_to(box)
        fit(t, 2.5)
        return VGroup(box, t)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        film = self.choice("ፊልም", C_FILM, at(0, 3.8))
        tag = am("0 ብር", 40, color=C_GOOD, weight=BOLD).next_to(film, DOWN, buff=0.3)
        self.play(FadeIn(film, shift=UP * 0.3), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(FadeIn(tag, scale=0.6), run_time=c.t(0.12))
        q = am("በእርግጥ ነፃ?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 1.2))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(film, tag), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ገንዘብ ካልከፈልኩ ዋጋ የለውም? ተሳስተዋል!", at(0, 1.2))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        clock = am("2 ሰዓት ብቻ", 38, color=INK, weight=BOLD).move_to(at(0, 5.0))
        film = self.choice("ፊልም", C_FILM, at(-1.65, 3.4))
        study = self.choice("ጥናት", C_STUDY, at(1.65, 3.4))
        self.play(FadeIn(clock), FadeIn(film), FadeIn(study), run_time=c.t(0.12))
        pick = check_mark(r=0.3).next_to(film, DOWN, buff=0.2)
        self.sfx("ding", -12)
        self.play(Create(pick), film[0].animate.set_stroke(width=9), run_time=c.t(0.08))
        cross = x_mark(r=0.3).next_to(study, DOWN, buff=0.2)
        self.sfx("wrong", -12)
        self.play(Create(cross), study.animate.set_opacity(0.45), run_time=c.t(0.08))
        cost = am("የተዋችሁት = ዋጋው", 38, color=C_ACC, weight=BOLD).move_to(at(0, 1.25))
        arr = Arrow(cost.get_top() + RIGHT * 1.2, study.get_bottom() + DOWN * 0.55, buff=0.05, color=C_ACC, stroke_width=6)
        self.play(Write(cost), GrowArrow(arr), run_time=c.t(0.15))
        oc = lat("Opportunity Cost", 40, color=C_GOOD, weight=BOLD).next_to(cost, DOWN, buff=0.3)
        self.play(FadeIn(oc, shift=UP * 0.2), run_time=c.t(0.08))
        self.finish_see(c, "ዋጋው = 2 ሰዓት ጥናት", at(0, -1.2))
