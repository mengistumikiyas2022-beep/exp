"""Daily promo 11 — dispersion: where the rainbow colours come from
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

SPEC = ["#EF4444", "#F97316", "#FACC15", "#22C55E", "#3B82F6", "#4F46E5", "#A855F7"]


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "SKY"
    EASY = "ዝናብ አቆመ…"
    OOPS = "ቀስተ ደመና!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        beam = Line(at(-3.0, 3.6), at(-0.2, 3.6), color=WHITE, stroke_width=10)
        wl = am("ነጭ ብርሃን", 30, color=INK, weight=BOLD).next_to(beam, UP, buff=0.15)
        self.play(Create(beam), FadeIn(wl), run_time=c.t(0.15))
        bars = VGroup(*[Rectangle(width=0.32, height=1.2, fill_color=col, fill_opacity=1, stroke_width=0) for col in SPEC]).arrange(RIGHT, buff=0.06).move_to(at(1.6, 3.6))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), run_time=c.t(0.2))
        q = am("ከየት መጡ?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 1.6))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(beam, wl, bars), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ደመናው ቀለም አለው? አይደለም!", at(0, 1.6))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        drop = Circle(radius=1.3, stroke_color="#7DD3FC", stroke_width=5, fill_color="#0EA5E9", fill_opacity=0.15).move_to(at(0.4, 3.2))
        dl = am("ጠብታ", 26, color="#7DD3FC", weight=BOLD).next_to(drop, RIGHT, buff=0.12).shift(UP * 0.7)
        self.play(GrowFromCenter(drop), FadeIn(dl), run_time=c.t(0.08))
        entry = drop.point_at_angle(PI * 0.9)
        beam = Line(entry + LEFT * 2.2 + UP * 0.35, entry, color=WHITE, stroke_width=8)
        wl = am("ነጭ = የቀለማት ድብልቅ", 30, color=INK, weight=BOLD).move_to(at(0, 5.15))
        fit(wl, 6.4)
        self.play(Create(beam), FadeIn(wl), run_time=c.t(0.1))
        # inside the drop each colour bends a different amount, then fans out
        rays, outs = VGroup(), VGroup()
        for i, col in enumerate(SPEC):
            ang = PI * (1.62 + 0.035 * i)            # back-wall reflection point: violet bends most
            back = drop.point_at_angle(ang)
            exitp = drop.point_at_angle(PI * (1.25 + 0.02 * i))
            rays.add(VMobject(stroke_color=col, stroke_width=3).set_points_as_corners([entry, back, exitp]))
            d = normalize(exitp - drop.get_center()) + DOWN * 0.15 * i
            outs.add(Line(exitp, exitp + normalize(d) * 1.5, color=col, stroke_width=6))
        self.sfx("sparkle", -10)
        self.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.12), run_time=c.t(0.18))
        self.play(LaggedStart(*[Create(o) for o in outs], lag_ratio=0.1), run_time=c.t(0.12))
        rule = am("ቫዮሌት ብዙ · ቀይ ትንሽ ይታጠፋል", 30, color=C_ACC, weight=BOLD).move_to(at(0, 0.0))
        fit(rule, 6.4)
        dis = lat("Dispersion", 40, color=C_GOOD, weight=BOLD).next_to(rule, DOWN, buff=0.25)
        self.play(Write(rule), run_time=c.t(0.1))
        self.play(FadeIn(dis, shift=UP * 0.2), run_time=c.t(0.06))
        self.finish_see(c, "ቀለሙ ከብርሃኑ ነው", at(0, -1.3))
