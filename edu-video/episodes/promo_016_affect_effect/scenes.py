"""Daily promo 16 — affect (verb) vs effect (noun): The rain will affect the match.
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

C_V = "#34D399"
C_N = "#F472B6"


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "ENGLISH"
    EASY = "affect ወይስ effect?"
    OOPS = "ብዙዎች ይሳሳታሉ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        sent = lat("The rain will ____ the match.", 36, color=INK, weight=BOLD).move_to(at(0, 4.2))
        fit(sent, 6.4)
        self.play(Write(sent), run_time=c.t(0.2))
        a = lat("affect", 36, color=C_V, weight=BOLD)
        e = lat("effect", 36, color=C_N, weight=BOLD)
        chips = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.2, width=2.4, height=0.9, stroke_color=m.get_color(), stroke_width=4), m)
                         for m in (a, e)]).arrange(RIGHT, buff=0.5).move_to(at(0, 2.9))
        for ch in chips:
            ch[1].move_to(ch[0])
        self.play(FadeIn(chips, shift=UP * 0.2), run_time=c.t(0.15))
        q = am("የትኛው?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 1.4))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.sent, self.chips, self.q = sent, chips, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "effect? ልክ አይደለም!", at(0, 1.4))

    def beat_see(self, c):
        self.drop(self.chips, self.wrong_g, rt=c.t(0.05))
        ca = VGroup(lat("affect", 38, color=C_V, weight=BOLD), am("ግስ · ይነካል", 30, color=INK, weight=BOLD)).arrange(DOWN, buff=0.15)
        ce = VGroup(lat("effect", 38, color=C_N, weight=BOLD), am("ስም · ውጤት", 30, color=INK, weight=BOLD)).arrange(DOWN, buff=0.15)
        cards = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.2, width=2.8, height=1.6, fill_color=C_CARD, fill_opacity=1,
                                                 stroke_color=g[0].get_color(), stroke_width=4), g) for g in (ca, ce)]).arrange(RIGHT, buff=0.4)
        for cd in cards:
            cd[1].move_to(cd[0])
        cards.move_to(at(0, 2.6))
        self.play(FadeIn(cards[0], shift=UP * 0.2), run_time=c.t(0.12))
        self.play(FadeIn(cards[1], shift=UP * 0.2), run_time=c.t(0.12))
        rule = am("will + ግስ", 40, color=C_ACC, weight=BOLD).move_to(at(0, 0.9))
        self.play(Write(rule), Indicate(cards[0], color=C_V, scale_factor=1.06), run_time=c.t(0.12))
        good = lat("The rain will affect the match.", 36, color=C_GOOD, weight=BOLD).move_to(self.sent)
        fit(good, 6.4)
        self.sfx("pop", -12)
        self.play(TransformMatchingShapes(self.sent, good), run_time=c.t(0.12))
        self.finish_see(c, "መልሱ: affect", at(0, -0.6))
