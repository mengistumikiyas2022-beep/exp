"""Daily promo 10 — diffusion: why the smell of roasting coffee fills the house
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

C_SMELL = "#F59E0B"
C_WALL = "#64748B"


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "KITCHEN"
    EASY = "ቡና ሲቆላ…"
    OOPS = "ሽታው ሳሎን ደረሰ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        k = RoundedRectangle(corner_radius=0.15, width=2.4, height=1.6, stroke_color=C_SMELL, stroke_width=4).move_to(at(-1.75, 3.6))
        s = RoundedRectangle(corner_radius=0.15, width=2.4, height=1.6, stroke_color=C_WALL, stroke_width=4).move_to(at(1.75, 3.6))
        kl = am("ኩሽና ☕", 32, color=C_SMELL, weight=BOLD).move_to(k)
        sl = am("ሳሎን", 32, color=INK, weight=BOLD).move_to(s)
        self.play(FadeIn(k), FadeIn(kl), run_time=c.t(0.12))
        arr = Arrow(k.get_right(), s.get_left(), buff=0.1, color=C_SMELL, stroke_width=6)
        self.play(GrowArrow(arr), FadeIn(s), FadeIn(sl), run_time=c.t(0.15))
        q = am("እንዴት?", 60, color=C_ACC, weight=BOLD).move_to(at(0, 1.4))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(k, s, kl, sl, arr), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ንፋስ? መስኮቱ ተዘግቷል!", at(0, 1.4))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        room = Rectangle(width=6.4, height=3.6, stroke_color=C_WALL, stroke_width=5).move_to(at(0, 3.0))
        wall_top = Line(room.get_top(), room.get_top() + DOWN * 1.2, color=C_WALL, stroke_width=5)
        wall_bot = Line(room.get_bottom(), room.get_bottom() + UP * 1.2, color=C_WALL, stroke_width=5)
        kl = am("ኩሽና", 26, color=C_SMELL, weight=BOLD).next_to(room.get_corner(UL), DR, buff=0.12)
        sl = am("ሳሎን", 26, color=INK, weight=BOLD).next_to(room.get_corner(UR), DL, buff=0.12)
        self.play(Create(room), Create(wall_top), Create(wall_bot), FadeIn(kl), FadeIn(sl), run_time=c.t(0.08))
        rng = np.random.default_rng(10)
        x0, y0 = room.get_left()[0], room.get_center()[1]
        dots = VGroup(*[Dot(np.array([x0 + 0.4 + rng.uniform(0, 1.2), y0 + rng.uniform(-1.3, 1.3), 0]), radius=0.07, color=C_SMELL) for _ in range(40)])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.02), run_time=c.t(0.08))
        lbl = am("ብዙ → ጥቂት", 34, color=C_ACC, weight=BOLD).move_to(at(0, 0.6))
        # random walk that slowly spreads into the living room (through the door gap in the middle wall)
        for step in range(4):
            spread = 1.4 + step * 1.25
            targets = []
            for d in dots:
                p = d.get_center()
                nx = np.clip(p[0] + rng.uniform(-0.7, 1.4), x0 + 0.2, x0 + min(6.2, 0.4 + spread))
                ny = np.clip(p[1] + rng.uniform(-0.9, 0.9), y0 - 1.6, y0 + 1.6)
                wx = room.get_center()[0]
                if abs(nx - wx) < 0.15 and abs(ny - y0) > 0.55:   # can't pass through the wall, only the door
                    ny = y0 + rng.uniform(-0.5, 0.5)
                targets.append(d.animate.move_to([nx, ny, 0]))
            anims = targets + ([Write(lbl)] if step == 1 else [])
            self.play(*anims, run_time=c.t(0.09), rate_func=linear)
        dif = lat("Diffusion", 40, color=C_GOOD, weight=BOLD).next_to(lbl, DOWN, buff=0.25)
        self.play(FadeIn(dif, shift=UP * 0.2), run_time=c.t(0.08))
        hot = am("ሙቀት ↑ → ፍጥነት ↑", 32, color=C_BAD, weight=BOLD).next_to(dif, DOWN, buff=0.25)
        fit(hot, 6.4)
        self.play(FadeIn(hot), *[d.animate.move_to([np.clip(d.get_x() + rng.uniform(-0.3, 0.4), x0 + 0.2, x0 + 6.2), np.clip(d.get_y() + rng.uniform(-0.3, 0.3), y0 - 1.6, y0 + 1.6), 0]) for d in dots],
                  run_time=c.t(0.08), rate_func=linear)
        self.drop(lbl, rt=c.t(0.04))
        self.finish_see(c, "ንፋስ ሳያስፈልግ ይሰራጫል", at(0, -1.3))
