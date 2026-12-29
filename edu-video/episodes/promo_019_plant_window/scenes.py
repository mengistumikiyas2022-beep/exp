"""Daily promo 19 — why a houseplant leans toward the window: positive phototropism of the shoot.
With light from one side, auxin moves to the shaded side; there the cells elongate more, so the stem curves
toward the light. Nothing pulls the plant: the bend is uneven growth (hours to days).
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


C_STEM = "#22C55E"
C_LEAF = "#16A34A"
C_POT = "#C2410C"
C_SUNL = "#FDE047"
C_AUX = "#FB923C"
C_SHADE = "#64748B"


def chip(text, color, maker=lat):
    t = maker(text, 30, color=BG, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=0.62, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def window(w=1.5, h=2.1):
    frame = Rectangle(width=w, height=h, fill_color="#1E3A8A", fill_opacity=0.6, stroke_color="#E2E8F0", stroke_width=6)
    bars = VGroup(Line(frame.get_top(), frame.get_bottom()), Line(frame.get_left(), frame.get_right())).set_stroke("#E2E8F0", 4)
    sun = Circle(radius=0.28, fill_color=C_SUNL, fill_opacity=1, stroke_width=0).move_to(frame.get_corner(UR) + DL * 0.42)
    return VGroup(frame, sun, bars)


def potted(bend):
    """Pot + stem + two leaves; `bend` (0 → 1) curves the stem toward the right (the window)."""
    pot = Polygon(LEFT * 0.55 + UP * 0.6, RIGHT * 0.55 + UP * 0.6, RIGHT * 0.4, LEFT * 0.4, fill_color=C_POT, fill_opacity=1,
                  stroke_width=0)
    rim = Rectangle(width=1.3, height=0.18, fill_color="#9A3412", fill_opacity=1, stroke_width=0).move_to(UP * 0.66)
    p0 = UP * 0.72
    p3 = p0 + UP * (2.0 - 0.35 * bend) + RIGHT * 1.15 * bend
    stem = CubicBezier(p0, p0 + UP * 0.8, p0 + UP * 1.5 + RIGHT * 0.35 * bend, p3).set_stroke(C_STEM, 9)
    leaves = VGroup()
    for t, side in ((0.45, -1), (0.7, 1)):
        p = stem.point_from_proportion(t)
        leaf = Ellipse(width=0.75, height=0.32, fill_color=C_LEAF, fill_opacity=1, stroke_width=0)
        leaf.rotate(side * 0.5 + (0.5 * bend if side > 0 else 0.3 * bend)).move_to(p + RIGHT * side * 0.36 + UP * 0.08)
        leaves.add(leaf)
    tip = Dot(p3, radius=0.11, color=C_LEAF)
    return VGroup(pot, rim, stem, leaves, tip)


def eye():
    white = Ellipse(width=0.9, height=0.5, fill_color=WHITE, fill_opacity=1, stroke_color=INK, stroke_width=3)
    iris = Circle(radius=0.17, fill_color="#0EA5E9", fill_opacity=1, stroke_width=0)
    pupil = Circle(radius=0.08, fill_color=BG, fill_opacity=1, stroke_width=0)
    return VGroup(white, iris, pupil)


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "WINDOW"
    EASY = "ወደ መስኮቱ…"
    OOPS = "ዘንበል አለ!"

    def beat_hook(self, c):
        self.bend = ValueTracker(0.0)
        base = at(-1.3, 2.0)
        plant = always_redraw(lambda: potted(self.bend.get_value()).shift(base))
        win = window().move_to(at(1.9, 3.7))
        rays = VGroup(*[Arrow(at(1.1, y), at(0.2, y - 0.25), buff=0, color=C_SUNL, stroke_width=5, tip_length=0.16)
                        for y in (3.3, 3.8, 4.3)])
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 0.3))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        easy = am(self.EASY, 44, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(plant), FadeIn(win), FadeIn(card, shift=UP * 0.6), FadeIn(head), FadeIn(easy), run_time=c.t(0.14))
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.2), run_time=c.t(0.12))
        days = am("ቀናት ሲያልፉ…", 26, color=DIM, weight=BOLD).move_to(at(-1.9, 5.0))
        self.add(days)
        self.play(self.bend.animate.set_value(1.0), run_time=c.run_until(c.dur * 0.55), rate_func=smooth)
        oops = am(self.OOPS, 44, color=C_ACC, weight=BOLD).move_to(easy)
        self.sfx("boing", -10)
        self.play(Transform(easy, oops), Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU), run_time=c.t(0.18))
        self.play(Indicate(easy, color=C_ACC), run_time=c.left(0.6))
        self.remove(days)
        self.card = VGroup(card, head, easy)
        self.plant, self.win, self.rays = plant, win, rays

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.07))
        e = eye()
        cross = x_mark(r=0.2)
        lab = am("ዓይን የለውም", 32, color=INK, weight=BOLD)
        row = VGroup(e, lab).arrange(RIGHT, buff=0.35).move_to(at(0, 1.25))
        cross.move_to(e.get_corner(DR) + LEFT * 0.05)
        self.play(FadeIn(e, scale=0.6), run_time=c.t(0.1))
        self.sfx("wrong", -14)
        self.play(Create(cross), FadeIn(lab, shift=LEFT * 0.2), run_time=c.t(0.12))
        c.until(c.onset(1, 0.45) - 0.05)
        q = am("እንዴት አወቀ?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 0.0))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(e, cross, lab), q

    def beat_wrong(self, c):
        self.drop(self.q, self.ask_g, rt=c.t(0.06))
        sun = self.win[1]
        tip = self.plant[4].get_center()
        pull = DashedLine(sun.get_center() + DL * 0.25, tip + UR * 0.12, color=C_BAD, stroke_width=5, dash_length=0.12)
        pull.add_tip(tip_length=0.18)
        self.play(Create(pull), run_time=c.t(0.12))
        self.wrong_g = self.show_wrong(c, "ፀሐይ ትጎትተዋለች? አይደለም!", at(0, 0.9))
        self.wrong_g.add(pull)

    def stem_cells(self, g, n=5, w=1.6, h0=0.45, h1=0.78, base=None):
        """Stem cut-away: left column = shaded side, right column = lit side. g (0 → 1): shaded cells stretch to h1,
        lit cells barely grow, so the stem curves toward the light. Returns (cells, tip, left-cell centres)."""
        hL = h0 + g * (h1 - h0)
        hR = h0 + g * 0.12 * (h1 - h0)
        SL, SR = n * hL, n * hR
        theta = (SL - SR) / w
        cells, centres = VGroup(), []
        if theta < 1e-3:
            def P(r_off, s):   # straight: r_off ∈ [-w/2, w/2] (left negative), s = distance up the stem
                return base + RIGHT * r_off + UP * s
            top_l, top_r = P(-w / 2, SL), P(w / 2, SR)
            for i in range(n):
                for side in (-1, 1):
                    hh = hL if side < 0 else hR
                    x0, x1 = (-w / 2, 0) if side < 0 else (0, w / 2)
                    pts = [P(x0, i * hh), P(x1, i * hh), P(x1, (i + 1) * hh), P(x0, (i + 1) * hh)]
                    cells.add(self._cell(pts, side))
                    if side < 0:
                        d = pts[1] - pts[0]
                        centres.append((np.mean(pts, axis=0), d / np.linalg.norm(d)))
        else:
            R = (SL + SR) / 2 / theta
            C = base + RIGHT * R

            def Q(r, phi):
                return C + r * np.array([-np.cos(phi), np.sin(phi), 0])
            for i in range(n):
                a0, a1 = theta * i / n, theta * (i + 1) / n
                for side in (-1, 1):
                    r0, r1 = (R, R + w / 2) if side < 0 else (R - w / 2, R)
                    pts = [Q(r1 if side < 0 else r0, a0), Q(r0 if side < 0 else r1, a0),
                           Q(r0 if side < 0 else r1, a1), Q(r1 if side < 0 else r0, a1)]
                    cells.add(self._cell(pts, side))
                    if side < 0:
                        d = pts[1] - pts[0]
                        centres.append((np.mean(pts, axis=0), d / np.linalg.norm(d)))
            top_l, top_r = Q(R + w / 2, theta), Q(R - w / 2, theta)
        tip = ArcBetweenPoints(top_l, top_r, angle=-PI, fill_color=C_STEM, fill_opacity=0.6, stroke_color=C_STEM, stroke_width=4)
        return cells, tip, centres

    def _cell(self, pts, side):
        return Polygon(*pts, fill_color=C_STEM if side > 0 else "#15803D", fill_opacity=0.35, stroke_color=C_STEM, stroke_width=4)

    def beat_see(self, c):
        self.drop(self.plant, self.win, self.rays, self.wrong_g, rt=c.t(0.05))
        title = chip("Phototropism", C_ACCENT).move_to(at(0, 5.0))
        base = at(-1.0, 0.6)
        g = ValueTracker(0.0)
        cells, tip, cent = self.stem_cells(0.0, base=base)
        light = VGroup(*[Arrow(at(3.1, y), at(2.15, y), buff=0, color=C_SUNL, stroke_width=6, tip_length=0.2) for y in (1.4, 2.4, 3.4)])
        llab = am("ብርሃን", 28, color=C_SUNL, weight=BOLD).next_to(light, UP, buff=0.15)
        slab = am("ጥላ", 28, color=C_SHADE, weight=BOLD).move_to(at(-2.55, 1.6))
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(cells), FadeIn(tip), run_time=c.t(0.07))
        self.play(LaggedStart(*[GrowArrow(a) for a in light], lag_ratio=0.15), FadeIn(llab), FadeIn(slab), run_time=c.t(0.07))
        c.until(c.onset(1, 0.2) - 0.1)
        # auxin is made in the tip and moves to the shaded side, then down it
        rng = np.random.default_rng(4)
        tc = tip.get_center()
        aux = VGroup(*[Dot(tc + np.array([rng.uniform(-0.5, 0.5), rng.uniform(-0.05, 0.25), 0]), radius=0.08, color=C_AUX) for _ in range(10)])
        alab = lat("Auxin", 30, color=C_AUX, weight=BOLD).next_to(tip, UP, buff=0.12)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in aux], lag_ratio=0.08), FadeIn(alab), run_time=c.t(0.07))
        self.play(*[d.animate.shift(LEFT * (d.get_x() - (base[0] - 0.4)) + DOWN * 0.15) for d in aux], run_time=c.t(0.07))
        slots = [cent[i % 5][0] + cent[i % 5][1] * (-0.17 if (i // 5) == 0 else 0.17) for i in range(10)]
        self.play(*[d.animate.move_to(slots[i]) for i, d in enumerate(aux)], run_time=c.t(0.08))
        c.until(c.onset(2, 0.55) - 0.1)
        # the shaded cells stretch, the lit ones barely grow: the stem curves toward the light
        self.remove(cells, tip, aux, *aux)

        def live():
            cl, tp, ce = self.stem_cells(g.get_value(), base=base)
            dots = VGroup(*[Dot(ce[i % 5][0] + ce[i % 5][1] * (-0.17 if (i // 5) == 0 else 0.17), radius=0.08, color=C_AUX)
                            for i in range(10)])
            return VGroup(cl, tp, dots)
        stem = always_redraw(live)
        self.add(stem)
        alab.add_updater(lambda m: m.next_to(stem[1], UP, buff=0.1))
        grow = am("ሴሎቹ\nይረዝማሉ", 28, color=C_AUX, weight=BOLD).move_to(at(-2.65, 3.3))
        fit(grow, 1.2)
        self.sfx("whoosh", -12)
        self.play(g.animate.set_value(1.0), FadeIn(grow), run_time=max(1.5, min(c.t(0.25), c.dur - c.elapsed - 2.4)))
        stem.clear_updaters()
        alab.clear_updaters()
        self.finish_see(c, "ጥላው ጎን ይረዝማል\n→ ወደ ብርሃን ይታጠፋል", at(0, -0.65))
