"""EP01 — "ኳሷ ከላይ ትቆማለች?"  Projectile: acceleration at the highest point (UEE 2004 E.C.)

Render (see pipeline/build.sh):
    manim -r 1920,1080 --fps 30 scenes.py YouTube            # 16:9
    ASPECT=9:16 manim -r 1080,1920 --fps 30 scenes.py TikTok  # 9:16
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from manim import *  # noqa: E402,F401,F403

PORTRAIT = os.environ.get("ASPECT") == "9:16"
if PORTRAIT:
    config.pixel_width, config.pixel_height = 1080, 1920
    config.frame_height, config.frame_width = 14.222, 8.0

from voicesync import (AM_FONT, BG, C_ACC, C_ACCENT, C_BAD, C_GOOD, C_VEL, C_VX, C_VY,  # noqa: E402
                       DIM, INK, VoiceScene, am)

# ------------------------------------------------------------------ physics
V0, THETA, G = 20.0, np.radians(60), 10.0
VX, VY0 = V0 * np.cos(THETA), V0 * np.sin(THETA)
T_TOP = VY0 / G
T_END = 2 * T_TOP


def pos(t):
    return np.array([VX * t, VY0 * t - 0.5 * G * t * t])


def vy(t):
    return VY0 - G * t


def arrow(start, vec, color, op=1.0, width=6):
    if op < 0.01 or np.linalg.norm(vec) < 0.05:
        return VectorizedPoint(start)
    a = Arrow(start, start + vec, buff=0, color=color, stroke_width=width,
              max_tip_length_to_length_ratio=0.32, max_stroke_width_to_length_ratio=14)
    return a.set_opacity(op)


# safe-zone aware layout ------------------------------------------------------
if PORTRAIT:  # TikTok/Shorts: keep inside x∈[-3.5, 2.9], y∈[-3.5, 5.3]
    L = dict(cx=-0.3, header=UP * 4.55 + LEFT * 0.3, stage=UP * 1.45 + LEFT * 0.3,
             ax_w=5.9, ax_h=3.4, panel=DOWN * 1.95 + LEFT * 0.3, graph=DOWN * 1.35 + LEFT * 0.3,
             gr_w=5.2, gr_h=2.4, K=0.07, KA=0.12, title=60, body=36, opt_w=2.95, opt_h=0.95,
             max_w=6.2)
else:         # YouTube 16:9
    L = dict(cx=0, header=UP * 3.4, stage=LEFT * 2.2 + UP * 0.05,
             ax_w=8.6, ax_h=4.5, panel=RIGHT * 4.75 + UP * 1.05, graph=RIGHT * 4.0 + UP * 0.1,
             gr_w=4.0, gr_h=3.6, K=0.095, KA=0.15, title=66, body=42, opt_w=4.6, opt_h=1.05,
             max_w=12.4)


def fit(m, w=None):
    w = w or L["max_w"]
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


class Ep01(VoiceScene):
    EPISODE = Path(__file__).resolve().parent
    PORTRAIT = PORTRAIT
    SUB_SIZE = 34 if PORTRAIT else 30

    # ======================================================== builders
    def build_brand(self):
        logo_ring = Circle(radius=0.55, color=C_ACCENT, stroke_width=6)
        arc = ParametricFunction(lambda s: np.array([s - 0.35, 1.6 * (0.25 - (s - 0.0) ** 2) * 1.0 - 0.15, 0]),
                                 t_range=[-0.45, 0.45], color=C_ACC, stroke_width=5)
        ball = Dot(arc.get_end(), radius=0.07, color=WHITE)
        logo = VGroup(logo_ring, arc.move_to(logo_ring), ball.move_to(arc.get_end()))
        name = am("ፊዚክስ በዓይን", 70 if not PORTRAIT else 64, weight=BOLD)
        tag = Text("Physics you can SEE · EUEE / ESSLCE prep", font_size=26, color=DIM)
        g = VGroup(logo.scale(1.3), VGroup(name, tag).arrange(DOWN, buff=0.18)).arrange(
            DOWN if PORTRAIT else RIGHT, buff=0.45)
        return g.move_to(L["cx"] * RIGHT)

    def build_question(self):
        badge_t = Text("UEE 2004 E.C. · Physics", font_size=24, color=BG, weight=BOLD)
        badge = VGroup(RoundedRectangle(corner_radius=0.18, width=badge_t.width + 0.5, height=0.5,
                                        fill_color=C_ACCENT, fill_opacity=1, stroke_width=0), badge_t)
        if PORTRAIT:
            l1 = VGroup(am("አንድ projectile ከአግድም መስመር", L["body"]), am("60° ዘንበል ብሎ ይተኮሳል።", L["body"])).arrange(DOWN, buff=0.15)
            l2 = VGroup(am("highest point ላይ ሲደርስ", L["body"]), am("acceleration-ኑ ስንት ነው?", L["body"], color=C_ACC)).arrange(DOWN, buff=0.15)
        else:
            l1 = fit(am("አንድ projectile ከአግድም መስመር 60° ዘንበል ብሎ ይተኮሳል።", L["body"]))
            l2 = fit(am("highest point ላይ ሲደርስ acceleration-ኑ ስንት ነው?", L["body"]))
        gchip = MathTex(r"(g = 10\ \mathrm{m/s^2})", font_size=36, color=C_ACC)
        opts = VGroup()
        for letter, val in zip("ABCD", ["20", "10", "5", "0"]):
            box = RoundedRectangle(corner_radius=0.16, width=L["opt_w"], height=L["opt_h"],
                                   stroke_color=DIM, stroke_width=3, fill_color="#1B2130", fill_opacity=1)
            lt = Text(letter, font_size=36, weight=BOLD, color=C_ACCENT)
            vt = MathTex(val + (r"\ \mathrm{m/s^2}" if val != "0" else ""), font_size=42, color=INK)
            lt.move_to(box.get_left() + RIGHT * 0.45)
            vt.move_to(box).shift(RIGHT * 0.25)
            opts.add(VGroup(box, lt, vt))
        opts.arrange_in_grid(2, 2, buff=(0.35, 0.3))
        stem = VGroup(l1, VGroup(l2, gchip).arrange(DOWN, buff=0.22)).arrange(DOWN, buff=0.3)
        card = VGroup(badge, stem, opts).arrange(DOWN, buff=0.45)
        self.qcard = card
        card.move_to(L["cx"] * RIGHT + (UP * 1.6 if PORTRAIT else UP * 0.15))
        self.q_badge, self.q_l1, self.q_l2, self.q_g, self.opts = badge, l1, l2, gchip, opts
        return card

    def build_stage(self):
        ax = Axes(x_range=[0, 40, 10], y_range=[0, 20, 5], x_length=L["ax_w"], y_length=L["ax_h"],
                  tips=False, axis_config={"color": DIM, "stroke_width": 2, "include_ticks": False})
        ax.move_to(L["stage"])
        ground = Line(ax.c2p(-2, 0), ax.c2p(40, 0), color=DIM, stroke_width=3)
        hatch = VGroup(*[Line(ax.c2p(x, 0), ax.c2p(x - 0.9, 0) + DOWN * 0.14, color=DIM, stroke_width=2)
                         for x in np.arange(-1, 40, 1.6)])
        self.ax = ax
        self.t = ValueTracker(0)
        self.op = {k: ValueTracker(0) for k in ("v", "c", "a", "trail", "ball")}
        t, op, K, KA = self.t, self.op, L["K"], L["KA"]

        def P():
            return ax.c2p(*pos(t.get_value()))

        self.P = P
        self.trail = always_redraw(lambda: ax.plot_parametric_curve(
            lambda s: pos(s), t_range=[0, max(t.get_value(), 0.02)], color=WHITE)
            .set_stroke(width=3, opacity=0.55 * op["trail"].get_value()))
        self.v_arrow = always_redraw(lambda: arrow(P(), K * np.array([VX, vy(t.get_value()), 0]), C_VEL, op["v"].get_value(), 7))
        self.vx_arrow = always_redraw(lambda: arrow(P(), K * np.array([VX, 0, 0]), C_VX, op["c"].get_value()))
        self.vy_arrow = always_redraw(lambda: arrow(P(), K * np.array([0, vy(t.get_value()), 0]), C_VY, op["c"].get_value()))
        self.a_arrow = always_redraw(lambda: arrow(P(), KA * np.array([0, -G, 0]), C_ACC, op["a"].get_value(), 8))
        self.a_label = always_redraw(lambda: MathTex(r"\vec a = \vec g", font_size=32, color=C_ACC)
                                     .next_to(P() + KA * DOWN * G, RIGHT, buff=0.1)
                                     .set_opacity(op["a"].get_value()))
        self.ball = always_redraw(lambda: VGroup(
            Dot(P(), radius=0.24, color=WHITE, fill_opacity=0.12),
            Dot(P(), radius=0.13, color=WHITE)).set_opacity(op["ball"].get_value()))
        self.stage = VGroup(ax, ground, hatch)
        return self.stage

    def build_panel(self):
        t = self.t
        rows = VGroup()

        def row(tex, color, fn, unit, places=1):
            lab = MathTex(tex, font_size=40, color=color)
            num = DecimalNumber(fn(), num_decimal_places=places, font_size=40, color=color, include_sign=False)
            un = MathTex(unit, font_size=36, color=color)
            r = VGroup(lab, num, un).arrange(RIGHT, buff=0.15)
            num.add_updater(lambda m: m.set_value(fn()).next_to(lab, RIGHT, buff=0.15))
            un.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.15))
            return r

        rows.add(row(r"t =", INK, lambda: t.get_value(), r"\mathrm{s}", 2))
        rows.add(row(r"v_x =", C_VX, lambda: VX, r"\mathrm{m/s}"))
        rows.add(row(r"v_y =", C_VY, lambda: vy(t.get_value()) + 0.0, r"\mathrm{m/s}"))
        rows.add(row(r"|a| =", C_ACC, lambda: G, r"\mathrm{m/s^2}\ \downarrow", 0))
        for r in rows:
            r.align_to(rows[0], LEFT)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        box = SurroundingRectangle(rows, buff=0.3, corner_radius=0.15, color=DIM, stroke_width=2,
                                   fill_color="#151A24", fill_opacity=0.9)
        panel = VGroup(box, rows).move_to(L["panel"])
        if PORTRAIT:
            rows.arrange_in_grid(2, 2, buff=(0.5, 0.2), cell_alignment=LEFT)
            box.become(SurroundingRectangle(rows, buff=0.25, corner_radius=0.15, color=DIM, stroke_width=2,
                                            fill_color="#151A24", fill_opacity=0.9))
            panel.move_to(L["panel"])
        self.panel_rows = rows
        return panel

    def stamp_a(self, tval, op=0.55):
        p = self.ax.c2p(*pos(tval))
        return arrow(p, L["KA"] * np.array([0, -G, 0]), C_ACC, op, 8)

    def clear(self, rt=0.5, keep=()):
        mobs = [m for m in self.mobjects if m not in keep and m is not self._sub]
        for m in mobs:
            m.suspend_updating()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)

    def frozen(self, mob, *anims, **kw):
        """play animations on a mobject with live updaters (counters) safely."""
        mob.suspend_updating()
        self.play(*anims, **kw)
        mob.resume_updating()

    def set_t(self, val, rt):
        self.play(self.t.animate.set_value(val), run_time=rt, rate_func=linear)

    # ======================================================== shared beats
    def beat_hook(self, c, f=1.0):
        title = am("ኳሷ ከላይ ትቆማለች?", L["title"], weight=BOLD).to_edge(UP, buff=1.2 if PORTRAIT else 0.7)
        title.set_x(L["cx"])
        arc = ParametricFunction(lambda s: np.array([s, 2.2 * (1 - s * s / 4.0), 0]), t_range=[-2, 2],
                                 color=DIM, stroke_width=4)
        arc.move_to(L["cx"] * RIGHT + DOWN * (0.2 if PORTRAIT else 0.6))
        half = VMobject().pointwise_become_partial(arc, 0, 0.5)
        ball = Dot(arc.get_start(), radius=0.18, color=WHITE)
        arc = DashedVMobject(arc, num_dashes=40)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(arc), run_time=c.t(0.3 * f))
        self.play(MoveAlongPath(ball, half), run_time=c.t(0.35 * f), rate_func=rate_functions.ease_out_quad)
        self.hook = VGroup(title, arc, ball)
        return ball

    def beat_hook_q(self, c, ball, f=1.0):
        q = MathTex(r"a = 0\ ?", font_size=96, color=C_ACC).next_to(ball, UP, buff=0.35)
        marks = VGroup(*[Text("?", font_size=60, color=C_ACCENT, weight=BOLD) for _ in range(3)])
        for m, d in zip(marks, [LEFT * 2.6 + UP * 0.6, RIGHT * 2.6 + UP * 0.9, RIGHT * 2.2 + DOWN * 0.8]):
            m.move_to(ball.get_center() + d)
        self.sfx("pop")
        self.play(GrowFromCenter(q), Flash(ball, color=C_ACC, line_length=0.35), run_time=c.t(0.25 * f))
        self.sfx("pop", -12, 0.1)
        self.play(LaggedStart(*[FadeIn(m, scale=0.3) for m in marks], lag_ratio=0.3), run_time=c.t(0.3 * f))
        self.play(Wiggle(q, scale_value=1.15), run_time=c.left(0.8))
        self.hook.add(q, marks)

    def beat_options(self, c):
        for i, o in enumerate(self.opts):
            c.until(c.onset(i + 1, (i + 1) / 5) - 0.05)
            self.sfx("pop", -14)
            self.play(FadeIn(o, scale=0.8), run_time=0.3)
        self.play(*[o[0].animate.set_stroke(C_ACCENT, opacity=0.9) for o in self.opts], run_time=c.left(0.4))

    def beat_countdown(self, c):
        ring = Circle(radius=0.75, color=C_ACCENT, stroke_width=8)
        corner = self.opts.get_bottom() + DOWN * 1.25 if PORTRAIT else self.opts.get_right() + RIGHT * 1.25
        ring.move_to(corner)
        icon = MathTex(r"\|", font_size=60, color=C_ACCENT).move_to(ring)
        self.play(Create(ring), FadeIn(icon), run_time=0.4)
        k = len(c.onsets)
        starts = [c.onsets[k - 3 + i] if k >= 3 else c.dur * (0.55 + 0.15 * i) for i in range(3)]
        prev = icon
        for n, st in zip(("3", "2", "1"), starts):
            c.until(st)
            num = Text(n, font_size=72, weight=BOLD, color=INK).move_to(ring)
            self.sfx("tick", -6)
            self.play(FadeOut(prev, scale=1.4), FadeIn(num, scale=0.6), run_time=0.25)
            prev = num
        self.play(FadeOut(VGroup(ring, prev)), run_time=c.left(0.6))

    def beat_trap1(self, c):
        D = self.opts[3]
        bubble_t = am("ከላይ ትቆማለች… ስለዚህ a = 0 ?", 32 if PORTRAIT else 38, color=INK)
        bubble = VGroup(RoundedRectangle(corner_radius=0.3, width=bubble_t.width + 0.6, height=bubble_t.height + 0.5,
                                         fill_color="#2A1F3D", fill_opacity=1, stroke_color=C_ACCENT), bubble_t)
        dots = VGroup(*[Circle(radius=r, color=C_ACCENT, fill_color="#2A1F3D", fill_opacity=1) for r in (0.12, 0.08)])
        bubble.next_to(self.opts, DOWN, buff=0.6).align_to(D, RIGHT)
        fit(bubble)
        dots.arrange(DOWN, buff=0.06).next_to(bubble, UP, buff=0.06).align_to(D, RIGHT).shift(LEFT * 0.6)
        if True:  # make room for the bubble above the subtitle band
            self.play(self.qcard.animate.scale(0.8, about_edge=UP), run_time=0.3)
            bubble.scale(0.9).next_to(self.opts, DOWN, buff=0.4).align_to(D, RIGHT)
            dots.next_to(bubble, UP, buff=0.04).align_to(D, RIGHT).shift(LEFT * 0.6)
        self.play(D[0].animate.set_stroke(C_BAD, width=6), D.animate.scale(1.08), run_time=c.t(0.15))
        self.play(FadeIn(dots, lag_ratio=0.5), FadeIn(bubble, shift=UP * 0.2), run_time=c.t(0.25))
        self.play(Wiggle(D), run_time=c.left(0.6))
        self.bubble = VGroup(bubble, dots)

    def beat_launch_flight(self, c, start_frac=0.25):
        ax, t, op = self.ax, self.t, self.op
        origin = ax.c2p(0, 0)
        cannon = VGroup(RoundedRectangle(corner_radius=0.08, width=0.9, height=0.32, fill_color="#334155",
                                         fill_opacity=1, stroke_color=DIM).rotate(THETA, about_point=ORIGIN)
                        .move_to(origin + 0.38 * np.array([np.cos(THETA), np.sin(THETA), 0])),
                        Circle(radius=0.2, fill_color="#475569", fill_opacity=1, stroke_color=DIM).move_to(origin))
        ang = Arc(radius=0.9, start_angle=0, angle=THETA, color=INK, stroke_width=3).move_arc_center_to(origin)
        ang_l = MathTex(r"60^\circ", font_size=34).move_to(origin + 1.25 * np.array([np.cos(THETA / 2), np.sin(THETA / 2), 0]))
        v0_l = always_redraw(lambda: MathTex(r"v_0 = 20\ \mathrm{m/s}", font_size=32, color=C_VEL)
                             .next_to(self.P() + L["K"] * np.array([VX, vy(t.get_value()), 0]), UP, buff=0.1)
                             .set_opacity(op["v"].get_value() if t.get_value() < 0.05 else 0))
        self.add(self.trail, self.v_arrow, self.vx_arrow, self.vy_arrow, self.a_arrow, self.a_label, self.ball, v0_l)
        self.play(FadeIn(cannon), Create(ang), Write(ang_l), op["ball"].animate.set_value(1), run_time=c.t(0.18))
        self.play(op["v"].animate.set_value(1), run_time=c.t(0.12))
        self.cannon = VGroup(cannon, ang, ang_l, v0_l)
        c.until(c.dur * start_frac)
        op["trail"].set_value(1)
        self.sfx("whoosh", -8)
        self.play(t.animate.set_value(T_END), run_time=c.left(0.85), rate_func=linear)
        self.sfx("thud", -6)

    def beat_top1(self, c):
        self.set_t(T_TOP, c.t(0.18))
        self.sfx("pop", -8)
        vy0_lbl = MathTex(r"v_y = 0", font_size=40, color=C_VY).next_to(self.P(), UP, buff=0.45)
        self.play(Flash(self.P(), color=C_VY, line_length=0.3, num_lines=12), FadeIn(vy0_lbl, shift=DOWN * 0.2),
                  run_time=c.t(0.18))
        if hasattr(self, "panel_rows"):
            self.frozen(self.panel_rows, Indicate(self.panel_rows[2], color=C_VY), run_time=c.t(0.15))
        c.until(c.onset(2, 0.6))
        vx_lbl = MathTex(r"v_x = 10\ \mathrm{m/s}", font_size=36, color=C_VX).next_to(self.P() + L["K"] * VX * RIGHT, RIGHT, buff=0.12)
        self.play(FadeIn(vx_lbl, shift=LEFT * 0.2), Indicate(self.vx_arrow, color=C_VX, scale_factor=1.3), run_time=c.left(0.6))
        self.top_labels = VGroup(vy0_lbl, vx_lbl)

    def beat_top2(self, c):
        msg = am("አትቆምም!", 46, color=C_VX, weight=BOLD).next_to(self.top_labels, UP, buff=0.25)
        self.sfx("pop", -12)
        self.play(FadeOut(self.top_labels), FadeIn(msg, scale=0.6), run_time=c.t(0.2))
        self.set_t(T_TOP + 0.55, c.left(0.75))
        self.play(FadeOut(msg), run_time=c.left(0.9))

    def beat_acc2(self, c):
        self.op["trail"].set_value(0)
        self.set_t(0, 0.35)
        self.op["trail"].set_value(1)
        stamps = VGroup()
        plan = [(0.65, 0), (T_TOP, 1), (T_TOP + 1.05, 2)]
        for tv, k in plan:
            target = c.onset(k, 0.12 + 0.25 * k) + 0.35
            self.set_t(tv, max(0.2, target - c.elapsed))
            s = self.stamp_a(tv)
            stamps.add(s)
            self.sfx("tick", -10)
            self.play(FadeIn(s), Flash(self.P(), color=C_ACC, line_length=0.2), run_time=0.25)
        self.set_t(T_END, c.left(0.35))
        eq = MathTex(r"=", r"=", font_size=56, color=C_ACC)
        signs = VGroup(eq[0].move_to((stamps[0].get_center() + stamps[1].get_center()) / 2),
                       eq[1].move_to((stamps[1].get_center() + stamps[2].get_center()) / 2))
        self.play(*[Indicate(s, color=C_ACC) for s in stamps], FadeIn(signs), run_time=c.left(0.8))
        self.stamps = VGroup(stamps, signs)

    def beat_key(self, c, title_size=40):
        badge = am("ቁልፍ ሃሳብ", title_size, color=BG, weight=BOLD)
        badge = VGroup(RoundedRectangle(corner_radius=0.2, width=badge.width + 0.6, height=badge.height + 0.35,
                                        fill_color=C_ACC, fill_opacity=1, stroke_width=0), badge)
        l1 = MathTex(r"v_y = 0", font_size=84, color=C_VY)
        imp = MathTex(r"\not\Longrightarrow", font_size=84, color=INK)
        l2 = MathTex(r"a = 0", font_size=84, color=C_ACC)
        row = VGroup(l1, imp, l2).arrange(DOWN if PORTRAIT else RIGHT, buff=0.45)
        real = MathTex(r"a = g = 10\ \mathrm{m/s^2}\ \downarrow", font_size=56, color=C_ACC)
        card = VGroup(badge, row, real).arrange(DOWN, buff=0.55).move_to(L["cx"] * RIGHT + (UP * 1.2 if PORTRAIT else UP * 0.3))
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=c.t(0.1))
        self.play(Write(l1), run_time=c.t(0.18))
        self.play(Write(imp), Write(l2), run_time=c.t(0.2))
        self.sfx("wrong", -12)
        cross = Cross(l2, stroke_color=C_BAD, stroke_width=8)
        self.play(Create(cross), run_time=c.t(0.12))
        self.play(FadeIn(real, shift=UP * 0.2), run_time=c.left(0.6))
        self.key_card = VGroup(card, cross)

    def beat_answer(self, c):
        self.opts.move_to(L["cx"] * RIGHT + (UP * 1.2 if PORTRAIT else UP * 0.4))
        for o in self.opts:
            o[0].set_stroke(DIM, width=3)
            o.set_opacity(1)
        head = am("ትክክለኛው መልስ", 44, weight=BOLD).next_to(self.opts, UP, buff=0.6)
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(o, scale=0.9) for o in self.opts], lag_ratio=0.12),
                  run_time=c.t(0.22))
        B = self.opts[1]
        disc = Circle(radius=0.32, fill_color=C_GOOD, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
        tick = VMobject(stroke_color=WHITE, stroke_width=8).set_points_as_corners(
            [LEFT * 0.15 + UP * 0.01, DOWN * 0.13, RIGHT * 0.2 + UP * 0.2]).move_to(disc)
        check = VGroup(disc, tick).move_to(B[0].get_corner(UR) + LEFT * 0.1 + DOWN * 0.05)
        if PORTRAIT:
            check.scale(0.8).move_to(B[0].get_corner(UR) + UP * 0.12 + RIGHT * 0.05)
        check.set_z_index(5)
        self.sfx("sparkle", -6)
        self.sfx("ding", -10, 0.1)
        self.play(B[0].animate.set_fill(C_GOOD, opacity=0.85).set_stroke(C_GOOD, width=6), B.animate.scale(1.1),
                  run_time=c.t(0.15))
        self.play(Create(check), Flash(B, color=C_GOOD, line_length=0.4, num_lines=16), run_time=c.t(0.15))
        down = Arrow(UP * 0.5, DOWN * 0.5, color=C_ACC, stroke_width=8).next_to(B, RIGHT if not PORTRAIT else DOWN, buff=0.25)
        if PORTRAIT:
            down.next_to(self.opts, DOWN, buff=0.35)
        self.play(GrowArrow(down), self.opts[3].animate.set_opacity(0.35), run_time=c.left(0.5))
        self.answer_grp = VGroup(head, check, down)

    def beat_tip(self, c):
        bulb = VGroup(Circle(radius=0.38, fill_color=C_ACC, fill_opacity=1, stroke_width=0),
                      RoundedRectangle(corner_radius=0.05, width=0.32, height=0.26, fill_color=DIM, fill_opacity=1,
                                       stroke_width=0).shift(DOWN * 0.45))
        rays = VGroup(*[Line(ORIGIN, UP * 0.18, color=C_ACC, stroke_width=4).shift(UP * 0.55).rotate(a, about_point=ORIGIN)
                        for a in np.linspace(-1.2, 1.2, 5)])
        icon = VGroup(bulb, rays)
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        rule = MathTex(r"\text{Projectile:}\quad \vec a = \vec g\ \ \text{always}", font_size=50)
        rule2 = MathTex(r"|\vec a| = 10\ \mathrm{m/s^2},\ \text{pointing down}", font_size=44, color=C_ACC)
        txt = VGroup(head, rule, rule2).arrange(DOWN, buff=0.35)
        card = VGroup(icon, txt).arrange(DOWN if PORTRAIT else RIGHT, buff=0.6)
        fit(card)
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        grp = VGroup(box, card).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.2))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.9), FadeIn(icon, scale=0.5), run_time=c.t(0.15))
        self.play(Write(head), run_time=c.t(0.12))
        self.play(Write(rule), run_time=c.t(0.25))
        self.play(FadeIn(rule2, shift=UP * 0.2), run_time=c.t(0.18))
        self.play(Indicate(rays, color=WHITE), run_time=c.left(0.7))
        self.tip_card = grp

    def cta_icons(self):
        bubble = VGroup(RoundedRectangle(corner_radius=0.2, width=1.2, height=0.8, color=INK, stroke_width=5),
                        Polygon([-0.25, -0.4, 0], [0.05, -0.4, 0], [-0.3, -0.7, 0], color=INK, stroke_width=5,
                                fill_color=BG, fill_opacity=1))
        bubble.add(VGroup(*[Dot(radius=0.07, color=INK) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(bubble[0]))
        sub = VGroup(RoundedRectangle(corner_radius=0.18, width=1.4, height=0.8, fill_color=C_BAD, fill_opacity=1,
                                      stroke_width=0), Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0)
                     .scale(0.22).rotate(-PI / 2))
        share = VGroup(Arrow(LEFT * 0.5 + DOWN * 0.3, RIGHT * 0.5 + UP * 0.3, color=INK, stroke_width=7, buff=0),
                       Line(LEFT * 0.55 + DOWN * 0.45, RIGHT * 0.55 + DOWN * 0.45, color=INK, stroke_width=5))
        labels = [Text(s, font_size=22, color=DIM) for s in ("comment", "subscribe" if not PORTRAIT else "follow", "share")]
        icons = VGroup(*[VGroup(i, l).arrange(DOWN, buff=0.25) for i, l in zip((bubble, sub, share), labels)])
        return icons.arrange(RIGHT, buff=0.9 if not PORTRAIT else 0.6)


# =============================================================== YouTube 16:9
class YouTube(Ep01):
    def construct(self):
        # ---- HOOK
        with self.cue("hook1") as c:
            ball = self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_q(c, ball)
        with self.cue("intro") as c:
            brand = self.build_brand()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.12))
            self.sfx("sparkle", -12)
            self.play(DrawBorderThenFill(brand[0]), Write(brand[1][0]), run_time=c.t(0.4))
            self.play(FadeIn(brand[1][1], shift=UP * 0.2), run_time=c.t(0.15))
        # ---- QUESTION
        card = self.build_question()
        with self.cue("q1", subtitle=False) as c:
            self.play(FadeOut(brand, shift=UP * 0.3), run_time=c.t(0.1))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.1))
            c.until(c.onset(1, 0.2))
            self.play(Write(self.q_l1), run_time=c.left(0.8))
        with self.cue("q2", subtitle=False) as c:
            self.play(Write(self.q_l2), run_time=c.t(0.55))
            self.play(FadeIn(self.q_g, scale=0.8), run_time=c.left(0.6))
        with self.cue("options", subtitle=False) as c:
            self.beat_options(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap1") as c:
            self.beat_trap1(c)
        # ---- EXPERIMENT
        stage = self.build_stage()
        header = am("highest point ላይ  a = ?", 32, color=DIM).to_corner(UL, buff=0.45)
        with self.cue("trap2") as c:
            self.play(FadeOut(VGroup(card, self.bubble), shift=UP * 0.5), run_time=c.t(0.25))
            self.play(Create(stage), FadeIn(header), run_time=c.left(0.7))
        with self.cue("launch") as c:
            self.beat_launch_flight(c)
        panel = self.build_panel()
        with self.cue("split") as c:
            self.play(self.op["trail"].animate.set_value(0), self.cannon[0].animate.set_opacity(0.4), run_time=c.t(0.12))
            self.t.set_value(0)
            c.until(c.onset(1, 0.35))
            self.play(self.op["c"].animate.set_value(1), self.op["v"].animate.set_value(0.35), run_time=c.t(0.25))
            self.frozen(panel, FadeIn(panel, shift=LEFT * 0.3), run_time=c.left(0.6))
        eq_vx = MathTex(r"v_x = 20\cos 60^\circ = 10\ \mathrm{m/s}", font_size=36, color=C_VX).next_to(panel, DOWN, buff=0.45)
        with self.cue("vx") as c:
            self.op["trail"].set_value(1)
            self.play(Write(eq_vx), run_time=c.t(0.35))
            self.frozen(self.panel_rows, Indicate(self.panel_rows[1], color=C_VX), run_time=c.t(0.15))
            self.set_t(0.9, c.left(0.85))
        eq_vy = MathTex(r"v_y = 17.3 - 10\,t", font_size=40, color=C_VY).next_to(eq_vx, DOWN, buff=0.35)
        with self.cue("vy") as c:
            self.play(Write(eq_vy), run_time=c.t(0.3))
            self.set_t(1.45, c.left(0.85))
        with self.cue("top1") as c:
            self.beat_top1(c)
        with self.cue("top2") as c:
            self.beat_top2(c)
        with self.cue("acc1") as c:
            self.set_t(T_TOP, c.t(0.2))
            self.sfx("pop", -8)
            self.play(self.op["a"].animate.set_value(1), run_time=c.t(0.25))
            self.frozen(self.panel_rows, Indicate(self.a_arrow, color=WHITE, scale_factor=1.3),
                        Indicate(self.panel_rows[3], color=C_ACC), run_time=c.left(0.8))
        with self.cue("acc2") as c:
            self.beat_acc2(c)
        # ---- WHAT IF
        with self.cue("whatif1") as c:
            self.play(FadeOut(self.stamps), run_time=c.t(0.15))
            self.op["trail"].set_value(0)
            self.set_t(T_TOP, c.t(0.2))
            self.op["trail"].set_value(1)
            ifa = MathTex(r"a = 0\ ?", font_size=56, color=C_ACC).next_to(self.P(), UP, buff=0.5)
            self.play(FadeIn(ifa, scale=0.5), self.op["a"].animate.set_value(0.25), run_time=c.t(0.25))
            self.play(Wiggle(ifa), run_time=c.left(0.8))
        with self.cue("whatif2") as c:
            start = self.P()
            ghost = Dot(start, radius=0.13, color=C_ACCENT)
            end = np.array([self.ax.c2p(40, 0)[0] + 0.2, start[1], 0])
            path = DashedLine(start, end, color=C_ACCENT, dash_length=0.15)
            inf = MathTex(r"\infty", font_size=90, color=C_ACCENT).next_to(end, UP, buff=0.3)
            self.sfx("boing", -8)
            self.play(Create(path), ghost.animate.move_to(end), run_time=c.t(0.55), rate_func=linear)
            self.play(FadeIn(inf, scale=0.4), Wiggle(inf), run_time=c.left(0.7))
            self.ghost = VGroup(ghost, path, inf, ifa)
        with self.cue("whatif3") as c:
            self.play(FadeOut(self.ghost), self.op["a"].animate.set_value(1), run_time=c.t(0.25))
            self.set_t(T_END, c.t(0.4))
            self.sfx("thud", -6)
            self.play(Indicate(self.a_arrow, color=WHITE), run_time=c.left(0.7))
        # ---- GRAPH
        gax = Axes(x_range=[0, 3.6, 1], y_range=[-20, 20, 10], x_length=L["gr_w"], y_length=L["gr_h"], tips=False,
                   axis_config={"color": DIM, "include_numbers": True, "font_size": 22}).move_to(L["graph"])
        glabels = VGroup(MathTex("t\\,(\\mathrm{s})", font_size=28).next_to(gax.x_axis.get_right(), DOWN, buff=0.35),
                         MathTex("v_y\\,(\\mathrm{m/s})", font_size=28, color=C_VY).next_to(gax.y_axis, UP, buff=0.1))
        line = gax.plot(lambda x: VY0 - G * x, x_range=[0, T_END], color=C_VY, stroke_width=5)
        gdot = always_redraw(lambda: Dot(gax.c2p(self.t.get_value(), vy(self.t.get_value())), color=WHITE, radius=0.09))
        with self.cue("graph1") as c:
            self.frozen(panel, FadeOut(VGroup(panel, eq_vx, eq_vy)), run_time=c.t(0.15))
            self.remove(panel)
            self.play(Create(gax), FadeIn(glabels), run_time=c.t(0.3))
            self.op["trail"].set_value(0)
            self.t.set_value(0)
            self.op["trail"].set_value(1)
            self.add(gdot)
            self.play(Create(line), self.t.animate.set_value(T_END), run_time=c.left(0.85), rate_func=linear)
        with self.cue("graph2") as c:
            t1, t2 = 1.2, 2.2
            p1, p2, p3 = gax.c2p(t1, vy(t1)), gax.c2p(t2, vy(t1)), gax.c2p(t2, vy(t2))
            tri = VGroup(DashedLine(p1, p2, color=INK), DashedLine(p2, p3, color=C_ACC))
            run_l = MathTex(r"1\,\mathrm{s}", font_size=26).next_to(tri[0], UP, buff=0.08)
            rise_l = MathTex(r"-10", font_size=26, color=C_ACC).next_to(tri[1], RIGHT, buff=0.08)
            slope = MathTex(r"\text{slope} = a = -10\ \mathrm{m/s^2}", font_size=32, color=C_ACC).next_to(gax, DOWN, buff=0.45)
            zero = Circle(radius=0.16, color=C_VY, stroke_width=5).move_to(gax.c2p(T_TOP, 0))
            self.play(Create(tri), FadeIn(run_l), FadeIn(rise_l), run_time=c.t(0.25))
            self.play(Write(slope), run_time=c.t(0.25))
            c.until(c.onset(3, 0.7))
            self.sfx("pop", -10)
            self.play(Create(zero), Indicate(slope, color=C_ACC), run_time=c.left(0.7))
        # ---- KEY + ANSWER
        with self.cue("key") as c:
            self.clear(c.t(0.12))
            self.beat_key(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.1))
            self.beat_answer(c)
        with self.cue("whynot") as c:
            A, C = self.opts[0], self.opts[2]
            self.play(VGroup(self.opts, self.answer_grp).animate.scale(0.85).to_edge(LEFT, buff=0.8), run_time=c.t(0.12))
            self.sfx("wrong", -14)
            self.play(Create(Cross(A[0], stroke_color=C_BAD, stroke_width=6)), Create(Cross(C[0], stroke_color=C_BAD, stroke_width=6)),
                      A.animate.set_opacity(0.35), C.animate.set_opacity(0.35), run_time=c.t(0.18))
            mini = Axes(x_range=[0, 42, 10], y_range=[0, 16, 5], x_length=3.6, y_length=1.8, tips=False,
                        axis_config={"color": DIM, "include_ticks": False}).scale(1.25).to_edge(RIGHT, buff=0.8).shift(UP * 0.3)
            curves = VGroup()
            for ang, col in ((30, C_VX), (60, C_VEL)):
                th = np.radians(ang)
                f = lambda s, th=th: np.array([V0 * np.cos(th) * s, V0 * np.sin(th) * s - 5 * s * s])
                curves.add(mini.plot_parametric_curve(f, t_range=[0, 2 * V0 * np.sin(th) / G], color=col))
                tp = V0 * np.sin(th) / G
                curves.add(Arrow(mini.c2p(*f(tp)), mini.c2p(*f(tp)) + DOWN * 0.7, buff=0, color=C_ACC, stroke_width=6))
                curves.add(MathTex(rf"{ang}^\circ", font_size=24, color=col).next_to(mini.c2p(*f(tp)), UP, buff=0.12))
            self.play(Create(mini), Create(curves), run_time=c.t(0.35))
            self.play(Indicate(VGroup(curves[1], curves[4]), color=WHITE), run_time=c.left(0.7))
        with self.cue("tip") as c:
            self.clear(c.t(0.1))
            self.beat_tip(c)
        with self.cue("outro") as c:
            self.clear(c.t(0.1))
            brand = self.build_brand().shift(UP * 1.2)
            icons = self.cta_icons().next_to(brand, DOWN, buff=0.8)
            self.play(FadeIn(brand, scale=0.9), run_time=c.t(0.15))
            for i, ic in enumerate(icons):
                c.until(c.onset(i, 0.2 + 0.2 * i))
                self.sfx("pop", -12)
                self.play(FadeIn(ic, scale=0.5, shift=UP * 0.2), run_time=0.35)
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.6)


# =============================================================== Thumbnail 1280x720
class Thumbnail(Scene):
    """Big Amharic hook + the visual trap. 3-4 words max, readable at phone size."""
    def construct(self):
        self.camera.background_color = BG
        arc = ParametricFunction(lambda s: np.array([s, 3.0 * (1 - s * s / 9.0), 0]), t_range=[-3, 3],
                                 color=WHITE, stroke_width=6).move_to(RIGHT * 3.2 + DOWN * 0.9)
        trail = DashedVMobject(arc, num_dashes=36)
        top = arc.point_from_proportion(0.5)
        ball = VGroup(Dot(top, radius=0.42, color=WHITE, fill_opacity=0.15), Dot(top, radius=0.24, color=WHITE))
        a = Arrow(top, top + DOWN * 2.0, buff=0, color=C_ACC, stroke_width=14, max_tip_length_to_length_ratio=0.3)
        vx = Arrow(top, top + RIGHT * 1.6, buff=0, color=C_VX, stroke_width=12, max_tip_length_to_length_ratio=0.3)
        q = MathTex(r"a = 0\,?", font_size=120, color=C_ACC).next_to(top, UP, buff=0.35)
        title = VGroup(am("ኳሷ ከላይ", 96, weight=BOLD), am("ትቆማለች?", 110, weight=BOLD, color=C_ACC)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(LEFT, buff=0.6).shift(UP * 0.6)
        tag_t = Text("EUEE PHYSICS", font_size=34, weight=BOLD, color=BG)
        tag = VGroup(RoundedRectangle(corner_radius=0.15, width=tag_t.width + 0.5, height=0.7, fill_color=C_ACCENT,
                                      fill_opacity=1, stroke_width=0), tag_t).next_to(title, DOWN, aligned_edge=LEFT, buff=0.5)
        pct = am("ብዙዎች ይሳሳታሉ!", 44, color=C_BAD, weight=BOLD).next_to(tag, RIGHT, buff=0.4)
        self.add(trail, a, vx, ball, q, title, tag, pct)


# =============================================================== TikTok 9:16
class TikTok(Ep01):
    def construct(self):
        with self.cue("hook2") as c:
            ball = self.beat_hook(c, f=0.5)
            self.beat_hook_q(c, ball, f=0.5)
        card = self.build_question()
        with self.cue("tt_q", subtitle=False) as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.1))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), Write(self.q_l1), run_time=c.t(0.45))
            self.play(Write(self.q_l2), FadeIn(self.q_g), run_time=c.left(0.85))
        with self.cue("options", subtitle=False) as c:
            self.beat_options(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("trap1") as c:
            self.beat_trap1(c)
        stage = self.build_stage()
        panel = self.build_panel()
        header = fit(am("highest point ላይ  a = ?", 34, color=DIM)).move_to(L["header"])
        with self.cue("tt_launch") as c:
            self.play(FadeOut(VGroup(card, self.bubble), shift=UP * 0.5), run_time=c.t(0.15))
            self.frozen(panel, Create(stage), FadeIn(header), FadeIn(panel), run_time=c.t(0.3))
            self.op["c"].set_value(1)
            self.op["a"].set_value(1)
            self.beat_launch_flight(c, start_frac=0.55)
        with self.cue("top1") as c:
            self.op["trail"].set_value(0)
            self.t.set_value(0)
            self.op["trail"].set_value(1)
            self.beat_top1(c)
        with self.cue("acc2") as c:
            self.play(FadeOut(self.top_labels), run_time=0.25)
            self.beat_acc2(c)
        with self.cue("key") as c:
            self.clear(c.t(0.1))
            self.beat_key(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.1))
            self.beat_answer(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            brand = self.build_brand().shift(UP * 2.2)
            icons = self.cta_icons().next_to(brand, DOWN, buff=0.9)
            self.play(FadeIn(brand, scale=0.9), run_time=c.t(0.2))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.35))
            self.play(Indicate(icons[0], color=C_ACC), run_time=c.left(0.6))
        self.wait(0.5)
