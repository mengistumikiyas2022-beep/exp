"""Daily promo 14 — independent events: after 5 heads, tails is still 1/2 (the gambler's fallacy)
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

C_H = "#FBBF24"
C_T = "#38BDF8"


def coin(letter, col, r=0.42):
    d = Circle(radius=r, fill_color=col, fill_opacity=0.25, stroke_color=col, stroke_width=5)
    return VGroup(d, lat(letter, int(r * 70), color=col, weight=BOLD).move_to(d))


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "COIN"
    EASY = "5 ጊዜ ተወረወረ…"
    OOPS = "5ቱም ጭንቅላት!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        row = VGroup(*[coin("H", C_H) for _ in range(5)], coin("?", INK)).arrange(RIGHT, buff=0.15).move_to(at(0, 4.0))
        fit(row, 6.4)
        leg = am("H = ጭንቅላት · T = ጅራት", 26, color=DIM).next_to(row, DOWN, buff=0.25)
        self.play(LaggedStart(*[FadeIn(cn, scale=0.5) for cn in row[:5]], lag_ratio=0.15), FadeIn(leg), run_time=c.t(0.3))
        self.play(FadeIn(row[5], scale=0.5), run_time=c.t(0.08))
        q = am("6ኛው ጅራት · ዕድሉ?", 50, color=C_ACC, weight=BOLD).move_to(at(0, 1.4))
        fit(q, 6.4)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(row[5], scale_factor=1.25), run_time=c.left(0.6))
        self.row, self.leg, self.q = row, leg, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "አሁንማ ጅራት ይወጣል? አይደለም!", at(0, 1.4))

    def beat_see(self, c):
        self.drop(self.wrong_g, rt=c.t(0.05))
        memo = am("ሳንቲሙ ያለፈውን አያስታውስም", 32, color=INK, weight=BOLD).move_to(at(0, 2.7))
        fit(memo, 6.4)
        self.play(self.row[:5].animate.set_opacity(0.3), self.leg.animate.set_opacity(0.3), Write(memo), run_time=c.t(0.14))
        big = coin("?", INK, r=0.6).move_to(at(0, 1.1))
        self.play(ReplacementTransform(self.row[5], big), run_time=c.t(0.08))
        h = coin("H", C_H, r=0.45).move_to(at(-1.7, -0.4))
        t = coin("T", C_T, r=0.45).move_to(at(1.7, -0.4))
        lh = Line(big.get_bottom(), h.get_top(), color=C_H, stroke_width=4)
        lt = Line(big.get_bottom(), t.get_top(), color=C_T, stroke_width=4)
        ph = lat("1/2", 34, color=C_H, weight=BOLD).next_to(lh.get_center(), LEFT, buff=0.15)
        pt = lat("1/2", 34, color=C_T, weight=BOLD).next_to(lt.get_center(), RIGHT, buff=0.15)
        self.sfx("pop", -12)
        self.play(Create(lh), Create(lt), FadeIn(h), FadeIn(t), FadeIn(ph), FadeIn(pt), run_time=c.t(0.15))
        self.play(Indicate(pt, color=C_T, scale_factor=1.3), run_time=c.t(0.08))
        self.finish_see(c, "ዕድሉ አሁንም 1/2", at(0, -1.3))
