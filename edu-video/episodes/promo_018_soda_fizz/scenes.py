"""Daily promo 18 — where the soda bubbles come from: CO2 is already dissolved in the drink under pressure.
Opening drops the CO2 pressure above the liquid, the gas becomes less soluble and leaves as bubbles (Henry's law,
C = k × P). Warmer drinks go flat faster (gas solubility falls as temperature rises).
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


C_DRINK = "#F59E0B"
C_GLASS = "#94A3B8"
C_CAP = "#EF4444"
C_GAS = "#E0F2FE"
C_P = "#38BDF8"


def chip(text, color, maker=lat):
    t = maker(text, 30, color=BG, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=0.62, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def bottle(h=2.6):
    """Glass bottle (outline), drink inside, red crown cap. Returns VGroup(glass, drink, cap)."""
    w = h * 0.36
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h * 0.58), (w * 0.17, h * 0.8), (w * 0.17, h * 0.95),
           (-w * 0.17, h * 0.95), (-w * 0.17, h * 0.8), (-w / 2, h * 0.58)]
    glass = Polygon(*[np.array([x, y, 0]) for x, y in pts], stroke_color=C_GLASS, stroke_width=5,
                    fill_color="#0F172A", fill_opacity=0.6)
    lvl = h * 0.74
    dpts = [(-w / 2 + 0.05, 0.05), (w / 2 - 0.05, 0.05), (w / 2 - 0.05, h * 0.58), (w * 0.17 - 0.04, h * 0.76),
            (w * 0.17 - 0.04, lvl), (-w * 0.17 + 0.04, lvl), (-w * 0.17 + 0.04, h * 0.76), (-w / 2 + 0.05, h * 0.58)]
    drink = Polygon(*[np.array([x, y, 0]) for x, y in dpts], stroke_width=0, fill_color=C_DRINK, fill_opacity=0.85)
    cap = RoundedRectangle(corner_radius=0.04, width=w * 0.46, height=h * 0.07, fill_color=C_CAP, fill_opacity=1,
                           stroke_width=0).move_to(np.array([0, h * 0.95 + h * 0.03, 0]))
    label = RoundedRectangle(corner_radius=0.06, width=w * 0.86, height=h * 0.2, fill_color=WHITE, fill_opacity=0.85,
                             stroke_width=0).move_to(np.array([0, h * 0.3, 0]))
    return VGroup(glass, drink, label, cap)


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "SODA"
    EASY = "ክዳኑ ሲከፈት…"
    OOPS = "ፏ! አረፋ!"

    def fizz(self, b, n=26, seed=1, height=2.2):
        rng = np.random.default_rng(seed)
        top = b[3].get_center()
        dots = VGroup(*[Circle(radius=rng.uniform(0.05, 0.13), stroke_color=C_GAS, stroke_width=3, fill_opacity=0)
                        .move_to(top + DOWN * 0.1) for _ in range(n)])
        anims = [d.animate.shift(np.array([rng.uniform(-0.9, 0.9), rng.uniform(0.6, height), 0])).set_stroke(opacity=0)
                 for d in dots]
        return dots, anims

    def beat_hook(self, c):
        b = bottle(2.6).move_to(at(0, 3.5))
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 0.5))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        easy = am(self.EASY, 44, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(b, shift=UP * 0.5), FadeIn(card, shift=UP * 0.6), FadeIn(head), FadeIn(easy), run_time=c.t(0.16))
        self.play(Wiggle(b, scale_value=1.04, rotation_angle=0.03 * TAU), run_time=c.t(0.15))   # a little shake first
        c.until(c.dur * 0.5)
        oops = am(self.OOPS, 44, color=C_BAD, weight=BOLD).move_to(easy)
        cap = b[3]
        self.cap_home = cap.get_center().copy()
        dots, anims = self.fizz(b, 30, seed=2)
        self.add(dots)
        self.sfx("pop", -6)
        self.play(cap.animate.shift(UP * 0.5 + RIGHT * 1.8).rotate(2.5), Transform(easy, oops),
                  Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU), *anims, run_time=c.t(0.25))
        self.play(Indicate(easy, color=C_BAD), FadeOut(cap), run_time=c.left(0.6))
        self.remove(dots)
        self.card = VGroup(card, head, easy)
        self.btl = b

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        b = self.btl
        cap = b[3]
        home = self.cap_home
        cap.rotate(-2.5).move_to(home + UP * 1.2).set_opacity(1)
        self.add(cap)
        self.sfx("tick", -10)
        self.play(cap.animate.move_to(home), run_time=c.t(0.12))
        shut = am("ተዘግቷል · አረፋ የለም", 28, color=DIM, weight=BOLD).next_to(b, DOWN, buff=0.25)
        self.play(FadeIn(shut), run_time=c.t(0.1))
        q = am("ጋዙ የት ነበር?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 0.6))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(shut), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ሲከፈት ይፈጠራል? አይደለም!", at(0, 0.6))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.04))
        # zoom: the bottle grows into a big cut-away of the neck: gas space under the cap, drink below
        title = chip("Henry's Law", C_ACCENT).move_to(at(0, 5.0))
        W, H = 4.6, 3.3
        box_c = at(0, 2.7)
        wall = VGroup(Line(box_c + LEFT * W / 2 + UP * H / 2, box_c + LEFT * W / 2 + DOWN * H / 2),
                      Line(box_c + LEFT * W / 2 + DOWN * H / 2, box_c + RIGHT * W / 2 + DOWN * H / 2),
                      Line(box_c + RIGHT * W / 2 + DOWN * H / 2, box_c + RIGHT * W / 2 + UP * H / 2)).set_stroke(C_GLASS, 6)
        lid = RoundedRectangle(corner_radius=0.06, width=W + 0.3, height=0.24, fill_color=C_CAP, fill_opacity=1,
                               stroke_width=0).move_to(box_c + UP * (H / 2 + 0.12))
        surf_y = box_c[1] + H / 2 - 1.0
        liquid = Rectangle(width=W - 0.08, height=H - 1.0 - 0.04, fill_color=C_DRINK, fill_opacity=0.45, stroke_width=0)
        liquid.move_to([box_c[0], (surf_y + box_c[1] - H / 2) / 2, 0])
        surface = Line([box_c[0] - W / 2, surf_y, 0], [box_c[0] + W / 2, surf_y, 0], color=C_DRINK, stroke_width=5)
        self.play(FadeOut(self.btl, scale=2.2), FadeIn(VGroup(wall, lid, liquid, surface), scale=0.5),
                  FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.1))
        rng = np.random.default_rng(5)
        xs = lambda: rng.uniform(box_c[0] - W / 2 + 0.25, box_c[0] + W / 2 - 0.25)
        gas_dots = VGroup(*[Dot([xs(), rng.uniform(surf_y + 0.15, surf_y + 0.85), 0], radius=0.07, color=C_GAS) for _ in range(16)])
        sol_dots = VGroup(*[Dot([xs(), rng.uniform(box_c[1] - H / 2 + 0.2, surf_y - 0.2), 0], radius=0.07, color=C_GAS)
                            for _ in range(34)])
        co2 = lat("CO₂", 28, color=C_GAS, weight=BOLD).next_to(wall[0], LEFT, buff=0.12).set_y(surf_y - 0.9)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in sol_dots], lag_ratio=0.03), FadeIn(co2), run_time=c.t(0.1))
        arrows = VGroup(*[Arrow([box_c[0] + dx, surf_y + 0.85, 0], [box_c[0] + dx, surf_y + 0.08, 0], buff=0, color=C_P,
                                stroke_width=7, max_tip_length_to_length_ratio=0.35) for dx in (-1.5, 0.0, 1.5)])
        plab = am("ግፊት", 30, color=C_P, weight=BOLD).next_to(wall[2], RIGHT, buff=0.1).set_y(surf_y + 0.45)
        fit(plab, 0.9)
        self.play(FadeIn(gas_dots), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), FadeIn(plab), run_time=c.t(0.1))
        # jiggle: under pressure the gas stays dissolved (no bubbles)
        self.play(*[d.animate.shift(np.array([rng.uniform(-0.12, 0.12), rng.uniform(-0.12, 0.12), 0])) for d in sol_dots],
                  run_time=c.t(0.06), rate_func=there_and_back)
        c.until(c.onset(2, 0.5) - 0.1)
        # the cap comes off: pressure falls, gas above escapes, dissolved gas gathers into bubbles and rises out
        self.sfx("pop", -6)
        self.play(lid.animate.shift(UP * 0.9 + RIGHT * 1.2).rotate(0.5).set_opacity(0),
                  *[a.animate.scale(0.25, about_edge=UP).set_opacity(0.3) for a in arrows],
                  *[d.animate.shift(UP * rng.uniform(1.2, 2.0)).set_opacity(0) for d in gas_dots],
                  run_time=c.t(0.08))
        groups = [sol_dots[i:i + 4] for i in range(0, len(sol_dots), 4)]
        bubbles = VGroup()
        for g in groups:
            ctr = np.mean([d.get_center() for d in g], axis=0)
            bubbles.add(Circle(radius=0.12 + 0.03 * len(g), stroke_color=C_GAS, stroke_width=4, fill_opacity=0).move_to(ctr))
        self.play(*[d.animate.move_to(bubbles[i // 4].get_center()).set_opacity(0) for i, d in enumerate(sol_dots)],
                  *[GrowFromCenter(bb) for bb in bubbles], run_time=c.t(0.08))
        self.remove(sol_dots)
        rise = []
        for bb in bubbles:
            top = box_c[1] + H / 2 + rng.uniform(0.2, 1.0)
            rise.append(bb.animate.move_to([bb.get_x() + rng.uniform(-0.2, 0.2), top, 0]).set_stroke(opacity=0))
        rule = am("ግፊት ↑ → የሚሟሟ ጋዝ ↑", 32, color=C_P, weight=BOLD).move_to(at(0, 0.45))
        fit(rule, 6.4)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*rise, lag_ratio=0.06), Write(rule), run_time=c.t(0.14))
        self.remove(bubbles)
        self.finish_see(c, "ግፊት ሲቀንስ ጋዝ ይወጣል", at(0, -0.6))
