"""Daily promo 23 — since (a starting point) or for (a length of time): I have been waiting for twenty minutes.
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

C_S = "#F472B6"   # since: a point
C_F = "#34D399"   # for: a length
C_SKIN = "#F59E0B"


def clock(r=0.85):
    face = Circle(radius=r, color=INK, stroke_width=5, fill_color=C_PANEL, fill_opacity=1)
    ticks = VGroup(*[Line(UP * (r - 0.14), UP * (r - 0.03), color=DIM, stroke_width=3).rotate(i * TAU / 12, about_point=ORIGIN)
                     for i in range(12)])
    hour = Line(ORIGIN, UP * r * 0.48, color=INK, stroke_width=7).rotate(-TAU * 8 / 12, about_point=ORIGIN)   # 8 o'clock
    minute = Line(ORIGIN, UP * r * 0.78, color=C_ACC, stroke_width=5)
    return VGroup(face, ticks, hour, minute, Dot(radius=0.06, color=INK))


def waiter():
    head = Circle(radius=0.27, fill_color=C_SKIN, fill_opacity=1, stroke_width=0)
    hip = DOWN * 1.15
    body = Line(DOWN * 0.27, hip, color=INK, stroke_width=7)
    arms = VGroup(Line(DOWN * 0.55, DOWN * 0.9 + LEFT * 0.35, color=INK, stroke_width=7),   # hands on hips, impatient
                  Line(DOWN * 0.9 + LEFT * 0.35, hip + LEFT * 0.08, color=INK, stroke_width=7),
                  Line(DOWN * 0.55, DOWN * 0.9 + RIGHT * 0.35, color=INK, stroke_width=7),
                  Line(DOWN * 0.9 + RIGHT * 0.35, hip + RIGHT * 0.08, color=INK, stroke_width=7))
    legs = VGroup(Line(hip, hip + LEFT * 0.3 + DOWN * 0.85, color=INK, stroke_width=7),
                  Line(hip, hip + RIGHT * 0.3 + DOWN * 0.85, color=INK, stroke_width=7))
    return VGroup(head, body, arms, legs)


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "ENGLISH"

    def beat_hook(self, c):
        man = waiter().move_to(at(-1.5, 4.0))
        clk = clock().move_to(at(1.3, 4.35))
        tlab = lat("8:00", 32, color=INK, weight=BOLD).next_to(clk, DOWN, buff=0.25)
        self.sfx("tick", -12)
        self.play(FadeIn(man, shift=UP * 0.3), FadeIn(clk, scale=0.8), FadeIn(tlab), run_time=c.t(0.12))
        ctr = clk[0].get_center()
        t = ValueTracker(0)
        tnum = always_redraw(lambda: lat(f"8:{int(t.get_value()):02d}", 32, color=C_ACC if t.get_value() > 0.5 else INK, weight=BOLD)
                             .move_to(tlab))
        self.remove(tlab)
        self.add(tnum)
        foot = man[3][1]
        self.play(Rotate(clk[3], -TAU / 3, about_point=ctr), Rotate(clk[2], -TAU / 36, about_point=ctr),
                  t.animate.set_value(20), Wiggle(foot, scale_value=1.0, rotation_angle=0.08 * TAU, n_wiggles=6),
                  run_time=c.t(0.45), rate_func=linear)
        tnum.clear_updaters()
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 1.1))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        sf = VGroup(lat("since", 40, color=C_S, weight=BOLD), am("ወይስ", 36, color=INK, weight=BOLD),
                    lat("for?", 40, color=C_F, weight=BOLD)).arrange(RIGHT, buff=0.25).move_to(card).shift(DOWN * 0.15)
        self.sfx("boing", -10)
        self.play(FadeIn(card, shift=UP * 0.5), FadeIn(head), FadeIn(sf, scale=0.8), run_time=c.t(0.15))
        self.play(Indicate(sf, color=C_ACC, scale_factor=1.08), run_time=c.left(0.7))
        self.card = VGroup(man, clk, tnum, card, head, sf)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.06))
        sent = VGroup(lat("I have been waiting", 34, color=INK, weight=BOLD),
                      lat("____ twenty minutes.", 34, color=INK, weight=BOLD)).arrange(DOWN, buff=0.18).move_to(at(0, 4.3))
        fit(sent, 6.4)
        self.play(Write(sent), run_time=c.t(0.25))
        chips = VGroup()
        for w, col in (("since", C_S), ("for", C_F)):
            t = lat(w, 36, color=col, weight=BOLD)
            chips.add(VGroup(RoundedRectangle(corner_radius=0.2, width=2.4, height=0.9, stroke_color=col, stroke_width=4), t))
        chips.arrange(RIGHT, buff=0.5).move_to(at(0, 2.9))
        for ch in chips:
            ch[1].move_to(ch[0])
        c.until(c.dur * 0.62)
        self.play(FadeIn(chips[0], shift=UP * 0.2), run_time=c.t(0.07))
        self.play(FadeIn(chips[1], shift=UP * 0.2), run_time=c.t(0.07))
        q = am("የትኛው?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 1.4))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.07))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.sent, self.chips, self.q = sent, chips, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.play(self.chips[0].animate.set_opacity(1).scale(1.08), run_time=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "since? ልክ አይደለም!", at(0, 1.4))

    def beat_see(self, c):
        self.drop(self.chips, self.wrong_g, rt=c.t(0.04))
        ttl = lat("Present Perfect", 24, color=BG, weight=BOLD)
        title = VGroup(RoundedRectangle(corner_radius=0.16, width=ttl.width + 0.45, height=0.44, fill_color=C_ACCENT, fill_opacity=1,
                                        stroke_width=0), ttl).move_to(at(0, 5.1))
        y = 2.1
        xs = {"8:00": -2.0, "8:10": 0.0, "8:20": 2.0}
        line = Arrow(at(-2.9, y), at(2.85, y), buff=0, color=DIM, stroke_width=4, max_tip_length_to_length_ratio=0.04)
        ticks = VGroup(*[Line(at(x, y - 0.12), at(x, y + 0.12), color=DIM, stroke_width=4) for x in xs.values()])
        tl = VGroup(*[lat(k, 24, color=INK, weight=BOLD).next_to(at(x, y), DOWN, buff=0.22) for k, x in xs.items()])
        now = am("አሁን", 22, color=C_ACC, weight=BOLD).next_to(tl[2], DOWN, buff=0.1)
        self.play(FadeIn(title, shift=DOWN * 0.2), GrowArrow(line), FadeIn(ticks), FadeIn(tl), FadeIn(now), run_time=c.t(0.08))
        # since: one point, where the waiting started
        dot = Dot(at(xs["8:00"], y), radius=0.15, color=C_S)
        sc = VGroup(lat("since 8:00", 30, color=C_S, weight=BOLD), am("መነሻ ነጥብ", 28, color=INK, weight=BOLD)).arrange(DOWN, buff=0.1)
        sbox = VGroup(RoundedRectangle(corner_radius=0.15, width=sc.width + 0.4, height=sc.height + 0.25, fill_color=C_CARD,
                                       fill_opacity=1, stroke_color=C_S, stroke_width=3), sc)
        sc.move_to(sbox[0])
        sbox.move_to(at(-1.2, 3.1))
        sarr = Arrow(sbox.get_bottom() + LEFT * 0.5, dot.get_top(), buff=0.06, color=C_S, stroke_width=4,
                     max_tip_length_to_length_ratio=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(dot, scale=0.3), run_time=c.t(0.05))
        self.play(FadeIn(sbox, shift=DOWN * 0.15), GrowArrow(sarr), run_time=c.t(0.08))
        self.play(Indicate(dot, color=C_S, scale_factor=1.6), run_time=c.t(0.06))
        c.until(c.dur * 0.36)
        # for: a stretch of time, from the start until now
        seg = Line(at(xs["8:00"], y), at(xs["8:20"], y), color=C_F, stroke_width=12)
        self.play(Create(seg), run_time=c.t(0.12), rate_func=linear)
        br = BraceBetweenPoints(at(xs["8:00"], 1.25), at(xs["8:20"], 1.25), direction=DOWN, color=C_F)
        fc = VGroup(lat("for 20 minutes", 30, color=C_F, weight=BOLD), am("ርዝመት", 28, color=INK, weight=BOLD)).arrange(DOWN, buff=0.1)
        fc.next_to(br, DOWN, buff=0.15)
        self.sfx("pop", -12)
        self.play(GrowFromCenter(br), FadeIn(fc, shift=UP * 0.15), run_time=c.t(0.1))
        c.until(c.dur * 0.68)
        good = VGroup(lat("I have been waiting", 34, color=C_GOOD, weight=BOLD),
                      lat("for twenty minutes.", 34, color=C_GOOD, weight=BOLD)).arrange(DOWN, buff=0.18).move_to(self.sent)
        fit(good, 6.4)
        self.sfx("ding", -12)
        self.play(TransformMatchingShapes(self.sent, good), Indicate(fc[0], color=C_F), run_time=c.t(0.1))
        self.finish_see(c, "መልሱ: for", at(0, -0.8))
