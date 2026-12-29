"""Daily promo 21 — the fourth glass of water: diminishing marginal utility (MU falls, TU still rises, more slowly)
Illustrative units only: MU 10, 7, 4, 1 utils -> TU 10, 17, 21, 22.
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

C_WATER = "#38BDF8"
C_MU = "#34D399"
C_TU = "#FACC15"
C_SKIN = "#F59E0B"

MU = [10, 7, 4, 1]
TU = list(np.cumsum(MU))          # 10, 17, 21, 22
GX = [-1.65, -0.55, 0.55, 1.65]   # glass / bar columns
GY = 3.95                         # glass centre
BASE = 1.2                        # MU bar baseline
UNIT = 0.16                       # bar height per util


def glass(level=0.78):
    top, bot, h = 0.8, 0.58, 1.0
    cup = Polygon(at(0, 0) + LEFT * top / 2 + UP * h / 2, at(0, 0) + RIGHT * top / 2 + UP * h / 2,
                  at(0, 0) + RIGHT * bot / 2 + DOWN * h / 2, at(0, 0) + LEFT * bot / 2 + DOWN * h / 2,
                  stroke_color=INK, stroke_width=4).move_to(ORIGIN)
    wl = bot + (top - bot) * level
    water = Polygon(LEFT * bot / 2 + DOWN * h / 2, RIGHT * bot / 2 + DOWN * h / 2,
                    RIGHT * wl / 2 + DOWN * h / 2 + UP * h * level, LEFT * wl / 2 + DOWN * h / 2 + UP * h * level,
                    fill_color=C_WATER, fill_opacity=0.65, stroke_width=0)
    return VGroup(water, cup)


def player():
    """Stick figure kicking a ball."""
    head = Circle(radius=0.27, fill_color=C_SKIN, fill_opacity=1, stroke_width=0)
    hip = DOWN * 1.15
    body = Line(DOWN * 0.27, hip, color=INK, stroke_width=7)
    arms = VGroup(Line(DOWN * 0.55, DOWN * 0.55 + LEFT * 0.55 + UP * 0.2, color=INK, stroke_width=7),
                  Line(DOWN * 0.55, DOWN * 0.55 + RIGHT * 0.5 + DOWN * 0.35, color=INK, stroke_width=7))
    legs = VGroup(Line(hip, hip + LEFT * 0.3 + DOWN * 0.85, color=INK, stroke_width=7),
                  Line(hip, hip + RIGHT * 0.65 + DOWN * 0.6, color=INK, stroke_width=7))
    drop = VGroup(Circle(radius=0.09, fill_color=C_WATER, fill_opacity=1, stroke_width=0),
                  Triangle(fill_color=C_WATER, fill_opacity=1, stroke_width=0).scale(0.1).shift(UP * 0.1))
    drop.next_to(head, RIGHT, buff=0.08).shift(UP * 0.12)
    return VGroup(head, body, arms, legs, drop)


def football(r=0.3):
    ball = Circle(radius=r, fill_color=INK, fill_opacity=1, stroke_color=BG, stroke_width=2)
    patch = RegularPolygon(5, fill_color=BG, fill_opacity=1, stroke_width=0).scale(r * 0.38)
    return VGroup(ball, patch)


def sun(r=0.35):
    core = Circle(radius=r, fill_color=C_TU, fill_opacity=1, stroke_width=0)
    rays = VGroup(*[Line(UP * (r + 0.12), UP * (r + 0.36), color=C_TU, stroke_width=5).rotate(a, about_point=ORIGIN)
                    for a in np.arange(0, TAU, TAU / 10)])
    return VGroup(core, rays)


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "ECONOMICS"
    EASY = "ኳስ ጨዋታ…"
    OOPS = "ተጠማችሁ!"

    def beat_hook(self, c):
        man = player().move_to(at(-1.4, 4.1))
        ball = football().move_to(at(1.6, 3.3))
        sn = sun().move_to(at(2.0, 4.55))
        self.sfx("whoosh", -12)
        ball.move_to(man[3][1].get_end() + RIGHT * 0.3)
        self.play(FadeIn(man[:4], shift=UP * 0.3), FadeIn(sn, scale=0.6), FadeIn(ball), run_time=c.t(0.12))
        self.sfx("thud", -12)
        self.play(ball.animate.move_to(at(1.6, 3.3)).rotate(-PI), Rotate(sn[1], TAU / 10, about_point=sn.get_center()),
                  run_time=c.t(0.16), rate_func=rush_from)
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 1.05))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        easy = am(self.EASY, 40, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.play(FadeIn(card, shift=UP * 0.6), FadeIn(head), FadeIn(easy), run_time=c.t(0.12))
        c.until(c.dur * 0.55)
        oops = am(self.OOPS, 44, color=C_WATER, weight=BOLD).move_to(easy)
        self.sfx("boing", -10)
        self.play(Transform(easy, oops), FadeIn(man[4], scale=0.3), Wiggle(card, scale_value=1.05, rotation_angle=0.04 * TAU),
                  run_time=c.t(0.18))
        self.play(man[4].animate.shift(DOWN * 0.25).set_opacity(0.5), Indicate(easy, color=C_WATER), run_time=c.left(0.6))
        self.card = VGroup(card, head, easy, man, ball, sn)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.06))
        gl = VGroup(*[glass().move_to(at(x, GY)) for x in GX])
        self.sfx("pop", -14)
        self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.3) for g in gl], lag_ratio=0.2), run_time=c.t(0.18))
        # the first glass gets drunk: water level sinks, satisfaction pops
        g0 = gl[0]
        empty = glass(0.06).move_to(g0, aligned_edge=DOWN)
        yum = am("ያረካል!", 34, color=C_GOOD, weight=BOLD).next_to(g0, DOWN, buff=0.3)
        self.play(Transform(g0[0], empty[0]), run_time=c.t(0.14))
        self.sfx("ding", -12)
        self.play(FadeIn(yum, scale=0.5), Indicate(g0[1], color=C_GOOD, scale_factor=1.1), run_time=c.t(0.1))
        c.until(c.onset(1, 0.55) - 0.1)
        q = am("አራተኛውስ?", 54, color=C_ACC, weight=BOLD).move_to(at(0, 1.25))
        arr = Arrow(q.get_right() + LEFT * 0.4 + UP * 0.25, gl[3].get_bottom() + DOWN * 0.08, buff=0.1, color=C_ACC,
                    stroke_width=6, max_tip_length_to_length_ratio=0.25)
        self.play(FadeIn(q, scale=0.6), GrowArrow(arr), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.12), Indicate(gl[3], color=C_ACC), run_time=c.left(0.6))
        self.gl, self.yum, self.q = gl, yum, VGroup(q, arr)

    def beat_wrong(self, c):
        self.drop(self.q, self.yum, rt=c.t(0.06))
        bars = VGroup(*[Rectangle(width=0.62, height=1.6, fill_color=DIM, fill_opacity=0.8, stroke_width=0)
                        .move_to(at(x, BASE + 0.8)) for x in GX])
        eq = VGroup(*[am("=", 34, color=DIM, weight=BOLD).move_to(at((GX[i] + GX[i + 1]) / 2, BASE + 0.8)) for i in range(3)])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), FadeIn(eq), run_time=c.t(0.14))
        self.wrong_g = self.show_wrong(c, "ያው እርካታ? አይደለም!", at(0, 0.15))
        self.sfx("boing", -12)
        self.play(*[Wiggle(b, scale_value=1.08, rotation_angle=0.06 * TAU) for b in bars], FadeOut(eq), run_time=c.left(0.85))
        self.remove(eq)
        self.bars = bars

    def beat_see(self, c):
        self.drop(self.wrong_g, rt=c.t(0.04))
        chip_t = lat("Diminishing Marginal Utility", 26, color=BG, weight=BOLD)
        chip = VGroup(RoundedRectangle(corner_radius=0.18, width=chip_t.width + 0.5, height=0.55, fill_color=C_MU, fill_opacity=1,
                                       stroke_width=0), chip_t).move_to(at(0, 5.04))
        fit(chip, 6.4)
        axis = Line(at(-2.25, BASE), at(2.25, BASE), color=DIM, stroke_width=3)
        mu_l = lat("MU", 28, color=C_MU, weight=BOLD).move_to(at(-2.8, BASE + 0.35))
        util = am("ቁጥሮቹ ምሳሌ ናቸው (utils)", 22, color=DIM).next_to(axis, DOWN, buff=0.18)
        self.play(FadeIn(chip, shift=DOWN * 0.2), Create(axis), FadeIn(mu_l), FadeIn(util), run_time=c.t(0.07))
        # glass by glass: drink it, its extra satisfaction (MU) shows as a shrinking bar
        nums = VGroup()
        for i, (x, m) in enumerate(zip(GX, MU)):
            g = self.gl[i]
            if i > 0:
                empty = glass(0.06).move_to(g, aligned_edge=DOWN)
                self.play(Transform(g[0], empty[0]), run_time=c.t(0.025))
            target = Rectangle(width=0.62, height=m * UNIT, fill_color=C_MU, fill_opacity=0.9, stroke_width=0
                               ).move_to(at(x, BASE + m * UNIT / 2))
            n = lat(f"+{m}", 28, color=C_MU, weight=BOLD).next_to(target, UP, buff=0.1)
            self.sfx("pop", -14 - 2 * i)
            self.play(Transform(self.bars[i], target), FadeIn(n, shift=DOWN * 0.15), run_time=c.t(0.055))
            nums.add(n)
        c.until(c.dur * 0.42)
        # total satisfaction: still rising, but flattening (drawn where the glasses were)
        self.play(FadeOut(self.gl, shift=UP * 0.3), run_time=c.t(0.04))
        self.remove(self.gl)
        y0, k = 3.42, 0.85 / 22
        pts = [at(x, y0 + t * k) for x, t in zip(GX, TU)]
        tu_l = lat("TU", 28, color=C_TU, weight=BOLD).move_to(at(-2.8, y0 + 0.9))
        dots = VGroup(*[Dot(p, radius=0.09, color=C_TU) for p in pts])
        curve = VMobject(color=C_TU, stroke_width=6).set_points_smoothly([at(-2.2, y0)] + pts)
        vals = VGroup(*[lat(str(t), 22, color=C_TU, weight=BOLD).next_to(d, UP, buff=0.08) for t, d in zip(TU, dots)])
        self.play(FadeIn(tu_l), Create(curve), LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.25), run_time=c.t(0.16))
        flat = am("TU ይጨምራል፤ ግን በዝግታ", 28, color=C_TU, weight=BOLD).move_to(at(0, 0.35))
        fit(flat, 5.6)
        self.play(FadeIn(flat, shift=UP * 0.15), Indicate(nums[3], color=C_BAD, scale_factor=1.4), run_time=c.t(0.08))
        self.finish_see(c, "ተጨማሪው እርካታ ይቀንሳል", at(0, -0.85))
