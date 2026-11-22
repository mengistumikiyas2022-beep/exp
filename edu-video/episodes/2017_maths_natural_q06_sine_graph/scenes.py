"""2017 E.C. Maths (Natural) · Question 6 — which function is this graph on −π/2 ≤ x ≤ 5π/2? (answer B, y = sin x).

The exam's figure is redrawn here with Axes: a smooth wave from (−π/2, −1) up through (0, 0), peak (π/2, 1),
(π, 0), trough (3π/2, −1), (2π, 0), up to (5π/2, 1).

What the animation shows:
    * hook: the wave draws itself; two plain white labels "y = sin x ?" and "y = cos x ?" keep swapping places above
      it — the trap (cos, also a wave) against the answer, neither coloured or singled out.
    * question card: stem (figure placeholder removed), the redrawn graph, the four options
      (16:9: graph left, options right · 9:16: graph above a 2 × 2 option grid).
    * trap: D gets a red "wave → cos ?" chip; then B and D (both waves) pulse together.
    * unit circle: a point rotates from θ = −π/2 to 5π/2; its height (yellow bar) is copied across to a graph,
      which traces the wave live (readouts θ in degrees and y = sin θ). Checkpoints π/2 → 1, π → 0, 3π/2 → −1.
      At the end the exam's graph (dashed) drops onto the trace: a perfect match.
    * x = 0 test: a probe slides along the graph to x = 0, where the graph passes through the origin.
      sin 0 = 0 ✓ · cos 0 = 1 ✗ (cos curve overlaid in pink, its point (0, 1) crossed out).
    * shift: a copy of the wave slides π/2 to the left and lands exactly on cos x (cos x = sin(x + π/2)).
    * sec / csc: on taller axes, faint cos → orange sec branches, faint sin → teal csc branches; dashed asymptotes
      where cos or sin = 0; the band −1 < y < 1 they never enter, with the exam's wave living inside it.
Colour code: the exam's graph / sin -> blue · cos -> pink · sec -> orange · csc -> teal · height y -> yellow.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_SIN = "#38BDF8"     # the exam's graph / sin x -> blue
C_COS = "#F472B6"     # cos x -> pink
C_SEC = "#FB923C"     # sec x -> orange
C_CSC = "#2DD4BF"     # csc x -> teal
C_H = C_ACC           # the height y -> yellow

X0, X1 = -PI / 2, 5 * PI / 2
VERDICT = {"A": False, "B": True, "C": False, "D": False}

TICK_TEX = {-1: r"-\frac{\pi}{2}", 1: r"\frac{\pi}{2}", 2: r"\pi", 3: r"\frac{3\pi}{2}", 4: r"2\pi",
            5: r"\frac{5\pi}{2}"}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def chip(parts, color, size=None, fill=BG):
    g = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.4, height=g.height + 0.26, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, g.move_to(box))


def wave_axes(xl, yl, ymax=1.4, fs=26, curve=True, guides=True, color=C_SIN, width=5):
    """the exam's figure: axes on −π/2 … 5π/2 with π/2 ticks, y ticks ±1 and the wave y = sin x."""
    ax = Axes(x_range=[X0 - 0.35, X1 + 0.35, 10], y_range=[-ymax, ymax, 10], x_length=xl, y_length=yl, tips=False,
              axis_config=dict(color=DIM, stroke_width=3, include_ticks=False))
    ticks, labels = VGroup(), VGroup()
    for k in range(-1, 6):
        p = ax.c2p(k * PI / 2, 0)
        ticks.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=DIM, stroke_width=3))
        if k == 0:
            labels.add(mtx("0", DIM, fs).next_to(p, DR, buff=0.08))
            continue
        lab = mtx(TICK_TEX[k], INK, fs)
        # put each label in a quadrant the curve leaves empty (it crosses the axis at 0, π, 2π)
        if k == 2:
            lab.next_to(p, DL, buff=0.06)
        elif k == 4:
            lab.next_to(p, DR, buff=0.06)
        else:
            lab.next_to(p, DOWN, buff=0.12)
        labels.add(lab)
    for v in (1, -1):
        p = ax.c2p(0, v)
        ticks.add(Line(p + LEFT * 0.08, p + RIGHT * 0.08, color=DIM, stroke_width=3))
        labels.add(mtx(str(v).replace("-", "-"), INK, fs).next_to(p, LEFT, buff=0.12))
    gl = VGroup()
    if guides:
        for v in (1, -1):
            gl.add(DashedLine(ax.c2p(X0, v), ax.c2p(X1, v), color=DIM, stroke_width=1.5, dash_length=0.08)
                   .set_stroke(opacity=0.45))
    cv = ax.plot(np.sin, x_range=[X0, X1, 0.02], color=color, stroke_width=width) if curve else VMobject()
    ends = VGroup(*[Dot(ax.c2p(x, math.sin(x)), radius=0.06, color=color) for x in (X0, X1)]) if curve else VGroup()
    g = VGroup(ax, gl, ticks, labels, cv, ends)
    g.ax, g.guides, g.ticks, g.labels, g.curve, g.ends = ax, gl, ticks, labels, cv, ends
    return g


class Fn:
    """duck-typed tracker for readout(): get_value() of a function."""
    def __init__(self, f):
        self.f = f

    def get_value(self):
        return self.f()


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def header(self, mob, rt=0.4):
        mob.move_to([L["cx"], 4.55, 0] if PORTRAIT else [0, 3.2, 0])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def draw_graph(self, g, rt):
        self.play(Create(g.ax), FadeIn(g.ticks), FadeIn(g.guides), run_time=rt * 0.3)
        self.play(FadeIn(g.labels, lag_ratio=0.1), run_time=rt * 0.2)
        self.play(Create(g.curve), run_time=rt * 0.4, rate_func=linear)
        self.play(FadeIn(g.ends, scale=0.5), run_time=rt * 0.1)

    # ------------------------------------------------------------------ hook: sin or cos? both labels plain white
    def beat_hook(self, c):
        if PORTRAIT:
            g = wave_axes(6.4, 3.4, fs=24).move_to([L["cx"], 0.6, 0])
            p1, p2, size = [L["cx"] - 1.6, 3.6, 0], [L["cx"] + 1.6, 3.6, 0], 52
        else:
            g = wave_axes(11.0, 4.0, fs=28).move_to([0, -0.75, 0])
            p1, p2, size = [-3.0, 2.55, 0], [3.0, 2.55, 0], 66
        self.sfx("whoosh", -14)
        self.play(Create(g.ax), FadeIn(g.ticks), FadeIn(g.labels), FadeIn(g.guides), run_time=0.5)
        self.play(Create(g.curve), run_time=max(0.6, min(1.6, self.at(c, "ሳይን") - c.elapsed + 0.6)), rate_func=linear)
        self.add(g.ends)
        l1 = mtx(r"y = \sin x\ ?", INK, size).move_to(p1)
        l2 = mtx(r"y = \cos x\ ?", INK, size).move_to(p2)
        self.sfx("pop", -12)
        self.play(FadeIn(l1, scale=0.6), run_time=0.35)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -12)
        self.play(FadeIn(l2, scale=0.6), run_time=0.35)
        while c.left() > 1.2:
            self.sfx("whoosh", -16)
            a, b = l1.get_center().copy(), l2.get_center().copy()
            self.play(l1.animate(path_arc=PI * 0.6).move_to(b), l2.animate(path_arc=PI * 0.6).move_to(a), run_time=0.75)
            self.wait(0.15)
        self.tail(c)
        self.hook = VGroup(g, l1, l2)

    # ------------------------------------------------------------------ question card with the redrawn graph
    def build_card(self):
        self._build_question(Q, (), 1.0)
        badge, stem, rows = self.q_badge, self.q_stem, self.opts
        if PORTRAIT:
            rw, rh = (L["max_w"] - 0.16) / 2, 0.78
        else:
            rw, rh = 6.1, 0.8
        kb = rh * 0.5 / max(r[2].height for r in rows)   # one common scale: every option at the same size
        for row in rows:
            box, lt, body = row[0], row[1], row[2]
            body.scale(kb)
            nb = RoundedRectangle(corner_radius=0.14, width=rw, height=rh, stroke_color=DIM, stroke_width=2.5,
                                  fill_color=C_CARD, fill_opacity=1).move_to(box)
            row.submobjects[0] = nb
            lt.move_to(nb.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42)).set_y(nb.get_y())
            room = rw - (lt.get_right()[0] - nb.get_left()[0]) - 0.3 - (0.6 if PORTRAIT else 0.8)
            if body.width > room:
                body.scale_to_fit_width(room)
            body.next_to(lt, RIGHT, buff=0.28).set_y(nb.get_y())
        if PORTRAIT:
            rows.arrange_in_grid(2, 2, buff=(0.16, 0.14))
            graph = wave_axes(L["max_w"] - 0.2, 2.5, fs=24)
            card = VGroup(badge, stem, graph, rows).arrange(DOWN, buff=0.28)
        else:
            rows.arrange(DOWN, buff=0.13)
            graph = wave_axes(6.0, 3.2, fs=24)
            low = VGroup(graph, rows).arrange(RIGHT, buff=0.45)
            card = VGroup(badge, stem, low).arrange(DOWN, buff=0.32)
        avail = L["top"] - L["sub_top"] - 0.05
        if card.height > avail:
            card.scale(avail / card.height)
        fit(card, L["max_w"])
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.qcard, self.q_graph = card, graph

    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.15), run_time=0.4)
        self.tail(c)

    def beat_trap(self, c):
        b, d = self.opts[1], self.opts[3]
        self.play(self.opts[0].animate.set_opacity(0.35), self.opts[2].animate.set_opacity(0.35),
                  d[0].animate.set_stroke(C_BAD, width=4), run_time=c.t(0.06))
        ch = chip([lat("wave", 30, color=C_BAD, weight=BOLD), mtx(r"\Rightarrow\ \cos x\ ?", C_BAD, 38)], C_BAD)
        ch.next_to(self.q_graph.ax, UP, buff=-0.3).align_to(self.q_graph.ax, LEFT).shift(RIGHT * 0.2).set_z_index(12)
        self.sfx("pop", -10)
        self.play(FadeIn(ch, shift=LEFT * 0.2), Indicate(d[2], color=C_BAD, scale_factor=1.2),
                  Indicate(self.q_graph.curve, color=C_BAD, scale_factor=1.0), run_time=0.8)
        c.until(self.at(c, "ግን"))
        self.sfx("whoosh", -12)
        self.play(d[0].animate.set_stroke(C_ACC, width=4), b[0].animate.set_stroke(C_ACC, width=4), run_time=0.3)
        self.play(Indicate(b[2], color=C_ACC, scale_factor=1.25), Indicate(d[2], color=C_ACC, scale_factor=1.25),
                  run_time=max(0.4, min(1.0, c.left(0.4))))
        c.until(self.at(c, "እንዴት"))
        q = lat("?", 72, color=C_ACC, weight=BOLD).next_to(self.q_graph.ax, UP, buff=-0.35)
        q.align_to(self.q_graph.ax, RIGHT)
        self.play(FadeIn(q, scale=0.4), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ the unit circle: sin = height
    def build_circle(self):
        if PORTRAIT:
            R, O = 1.0, np.array([-2.45, 1.4, 0])
            g = wave_axes(4.1, 2 * 1.35 * R, ymax=1.35, fs=22, curve=False)
            g.shift([0.8 - g.ax.get_x(), O[1] - g.ax.c2p(0, 0)[1], 0])
            rsz, rpos = 42, [L["cx"], 3.45, 0]
        else:
            R, O = 1.3, np.array([-4.75, -0.35, 0])
            g = wave_axes(8.2, 2 * 1.35 * R, ymax=1.35, fs=26, curve=False)
            g.shift([1.55 - g.ax.get_x(), O[1] - g.ax.c2p(0, 0)[1], 0])
            rsz, rpos = 44, [-4.75, 2.15, 0]
        ax = g.ax
        circ = Circle(radius=R, color=INK, stroke_width=3).move_to(O)
        cross = VGroup(Line(O + LEFT * (R + 0.25), O + RIGHT * (R + 0.25), color=DIM, stroke_width=2),
                       Line(O + DOWN * (R + 0.25), O + UP * (R + 0.25), color=DIM, stroke_width=2))
        th = ValueTracker(X0)

        def P():
            a = th.get_value()
            return O + R * np.array([math.cos(a), math.sin(a), 0])

        def G():
            a = th.get_value()
            return ax.c2p(a, math.sin(a))
        rad = always_redraw(lambda: Line(O, P(), color=INK, stroke_width=3))
        bar = always_redraw(lambda: Line([P()[0], O[1], 0], P(), color=C_H, stroke_width=7))
        dot = always_redraw(lambda: Dot(P(), radius=0.09, color=C_H).set_z_index(5))
        conn = always_redraw(lambda: DashedLine(P(), G(), color=C_H, stroke_width=2, dash_length=0.08).set_stroke(opacity=0.6))
        gbar = always_redraw(lambda: Line(ax.c2p(th.get_value(), 0), G(), color=C_H, stroke_width=7))
        trace = always_redraw(lambda: ax.plot(np.sin, x_range=[X0, max(th.get_value(), X0 + 0.02), 0.02],
                                              color=C_SIN, stroke_width=5))
        gdot = always_redraw(lambda: Dot(G(), radius=0.09, color=C_H).set_z_index(5))
        deg = Fn(lambda: math.degrees(th.get_value()))
        r1 = self.readout(r"\theta", deg, "°", decimals=0, size=rsz)
        r2 = self.readout(r"y = \sin\theta", Fn(lambda: math.sin(th.get_value())), "", decimals=2, color=C_H, size=rsz)
        ro = VGroup(r1, r2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(rpos)
        self.circ = dict(R=R, O=O, g=g, ax=ax, circ=circ, cross=cross, th=th, rad=rad, bar=bar, dot=dot, conn=conn,
                         gbar=gbar, trace=trace, gdot=gdot, ro=ro)
        return self.circ

    def show_circle(self, rt):
        k = self.circ
        g = k["g"]
        self.play(Create(k["circ"]), FadeIn(k["cross"]), Create(g.ax), FadeIn(g.ticks), FadeIn(g.guides),
                  FadeIn(g.labels), run_time=rt * 0.6)
        self.add(k["trace"], k["rad"], k["bar"], k["conn"], k["gbar"])
        self.play(FadeIn(k["dot"], scale=0.4), FadeIn(k["gdot"], scale=0.4), FadeIn(k["ro"]), run_time=rt * 0.4)

    def spin(self, to, rt):
        self.play(self.circ["th"].animate.set_value(to), run_time=max(0.3, rt), rate_func=smooth)

    def pin(self, x, tex):
        """a labelled checkpoint on the traced graph."""
        ax = self.circ["ax"]
        p = ax.c2p(x, math.sin(x))
        d = Dot(p, radius=0.07, color=INK).set_z_index(6)
        lab = mtx(tex, INK, 26 if PORTRAIT else 30)
        lab.next_to(p, UP if math.sin(x) > -0.5 else DOWN, buff=0.12).set_z_index(6)
        if abs(math.sin(x)) < 0.1:
            lab.next_to(p, UR, buff=0.06)
        self.sfx("pop", -12)
        self.play(FadeIn(d, scale=0.4), FadeIn(lab, shift=UP * 0.1), run_time=0.3)
        return VGroup(d, lab)

    def match_overlay(self, rt):
        """the exam's graph (dashed white) drops onto the trace: same wave."""
        g = self.circ["g"]
        exam = DashedVMobject(g.ax.plot(np.sin, x_range=[X0, X1, 0.02], color=WHITE, stroke_width=4), num_dashes=70)
        exam.shift(UP * 1.2).set_opacity(0)
        self.play(exam.animate.shift(DOWN * 1.2).set_opacity(1), run_time=rt * 0.6)
        self.sfx("ding", -10)
        ok = VGroup(check_mark(r=0.22), lat("match", 28, color=C_GOOD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        ok.next_to(g.ax.c2p(X1, 1), UP, buff=0.2).align_to(g.ax, RIGHT)
        self.play(FadeIn(ok, scale=1.3), Flash(g.ax.c2p(X1, 1), color=C_ACC), run_time=rt * 0.4)
        return VGroup(exam, ok)

    def beat_circle(self, c):
        self.build_circle()
        self.header(VGroup(mtx(r"\sin\theta", C_SIN, 50), am("= የነጥቡ ከፍታ", 40, color=INK, weight=BOLD)
                           ).arrange(RIGHT, buff=0.2), rt=0.4)
        self.show_circle(1.0)
        self.spin(0, max(0.6, self.at(c, "በፓይ") - c.elapsed - 1.6))
        c.until(self.at(c, "በፓይ"))
        self.spin(PI / 2, 1.2)
        self.pins = VGroup(self.pin(PI / 2, r"\left(\tfrac{\pi}{2},\ 1\right)"))
        self.tail(c)

    def beat_circle2(self, c):
        self.spin(PI, 0.8)
        self.pins.add(self.pin(PI, r"(\pi,\ 0)"))
        c.until(self.at(c, "በሶስት"))
        self.spin(3 * PI / 2, 0.8)
        self.pins.add(self.pin(3 * PI / 2, r"\left(\tfrac{3\pi}{2},\ -1\right)"))
        c.until(self.at(c, "ከፍታው"))
        self.spin(X1, max(0.8, min(1.6, c.left(0.45))))
        self.overlay = self.match_overlay(max(0.6, min(1.2, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ test point x = 0
    def test_graph(self):
        if PORTRAIT:
            g = wave_axes(L["max_w"] - 0.1, 3.3, fs=24).move_to([L["cx"], 2.1, 0])
        else:
            g = wave_axes(8.6, 4.4, fs=28).move_to([-2.0, -0.2, 0])
        return g

    def beat_test0(self, c):
        g = self.test_graph()
        self.tg = g
        self.header(VGroup(am("ፈተና፦", 40, color=C_ACC, weight=BOLD), mtx(r"x = 0", INK, 50)).arrange(RIGHT, buff=0.2),
                    rt=0.35)
        self.draw_graph(g, 1.2)
        ax = g.ax
        px = ValueTracker(X0)
        probe = always_redraw(lambda: DashedLine(ax.c2p(px.get_value(), -1.3), ax.c2p(px.get_value(), 1.3),
                                                 color=C_H, stroke_width=3, dash_length=0.1))
        pdot = always_redraw(lambda: Dot(ax.c2p(px.get_value(), math.sin(px.get_value())), radius=0.1, color=C_H)
                             .set_z_index(6))
        ro = self.readout("y", Fn(lambda: math.sin(px.get_value())), "", decimals=2, color=C_H,
                          size=44 if PORTRAIT else 48)
        if PORTRAIT:
            ro.move_to([L["cx"], 0.05, 0])
        else:
            ro.move_to([4.6, 1.6, 0])
        c.until(self.at(c, "ኤክስ"))
        self.add(probe, pdot)
        self.play(FadeIn(ro), run_time=0.3)
        self.play(px.animate.set_value(0), run_time=max(0.6, min(1.6, self.at(c, "በመነሻው") - c.elapsed)), rate_func=smooth)
        o = ax.c2p(0, 0)
        lab = mtx(r"(0,\ 0)", INK, 30 if PORTRAIT else 36).next_to(o, UL, buff=0.12).set_z_index(7)
        self.sfx("ding", -10)
        self.play(Flash(o, color=C_ACC, line_length=0.25, num_lines=12), FadeIn(lab, scale=1.3),
                  run_time=max(0.4, min(0.8, c.left(0.5))))
        self.drop(probe)
        self.t0 = VGroup(pdot, ro, lab)
        self.tail(c)

    def beat_sincos0(self, c):
        ax = self.tg.ax
        s = 44 if PORTRAIT else 48
        c1 = chip([mtx(r"\sin 0 = 0", C_SIN, s), check_mark(r=0.2)], C_SIN)
        c2 = chip([mtx(r"\cos 0 = 1", C_COS, s), x_mark(r=0.2)], C_COS)
        if PORTRAIT:
            VGroup(c1, c2).arrange(RIGHT, buff=0.3).move_to([L["cx"], -0.45, 0])
            fit(VGroup(c1, c2), L["max_w"])
            self.t0[1].suspend_updating()
            self.play(FadeOut(self.t0[1]), run_time=0.2)
        else:
            VGroup(c1, c2).arrange(DOWN, buff=0.35).move_to([4.6, -0.2, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(c1, shift=LEFT * 0.3), run_time=0.45)
        c.until(self.at(c, "ኮሳይን"))
        cosc = ax.plot(np.cos, x_range=[X0, X1, 0.02], color=C_COS, stroke_width=4)
        p1 = ax.c2p(0, 1)
        d1 = Dot(p1, radius=0.1, color=C_COS).set_z_index(6)
        self.play(Create(cosc), run_time=0.9, rate_func=linear)
        self.sfx("wrong", -12)
        xm = x_mark(r=0.16).next_to(p1, UL, buff=0.05).set_z_index(7)
        self.play(FadeIn(d1, scale=0.4), FadeIn(c2, shift=LEFT * 0.3), FadeIn(xm, scale=1.4), run_time=0.5)
        c.until(self.at(c, "ስለዚህ"))
        stamp = chip([lat("D", 36, color=C_BAD, weight=BOLD), lat("cos x", 30, color=C_BAD), x_mark(r=0.18)], C_BAD)
        if PORTRAIT:
            stamp.next_to(VGroup(c1, c2), DOWN, buff=0.3)
        else:
            stamp.next_to(c2, DOWN, buff=0.35)
        self.play(FadeIn(stamp, scale=1.3), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.cos_objs = VGroup(cosc, d1, xm)
        self.chips0 = VGroup(c1, c2, stamp)
        self.tail(c)

    def beat_shift(self, c):
        ax = self.tg.ax
        self.drop(self.chips0, self.t0, self.cos_objs[2], rt=0.3)
        hs = 44
        self.header(VGroup(mtx(r"\cos x = \sin\!\left(x + \tfrac{\pi}{2}\right)", INK, hs + 6)), rt=0.35)
        a, b = ax.c2p(PI / 2, 1), ax.c2p(0, 1)
        arr = Arrow(a + UP * 0.35, b + UP * 0.35, buff=0, color=C_ACC, stroke_width=6, max_tip_length_to_length_ratio=0.3)
        lab = mtx(r"\tfrac{\pi}{2}", C_ACC, 40).next_to(arr, UP, buff=0.08)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arr), FadeIn(lab), run_time=0.6)
        ghost = ax.plot(np.sin, x_range=[X0 + PI / 2, X1, 0.02], color=C_SIN, stroke_width=5)
        c.until(self.at(c, "ግን"))
        self.play(ghost.animate.shift(ax.c2p(0, 0) - ax.c2p(PI / 2, 0)).set_color(C_COS),
                  run_time=max(0.8, min(1.6, c.left(0.55))))
        self.sfx("ding", -12)
        self.play(Indicate(self.cos_objs[0], color=C_COS, scale_factor=1.0), Flash(b, color=C_COS),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ sec and csc: asymptotes, |y| ≥ 1
    def sc_axes(self):
        if PORTRAIT:
            g = wave_axes(L["max_w"] - 0.1, 5.4, ymax=3.0, fs=22, curve=False).move_to([L["cx"], 1.3, 0])
        else:
            g = wave_axes(10.6, 4.5, ymax=3.0, fs=24, curve=False).move_to([0.4, 0.05, 0])
        return g

    @staticmethod
    def branches(ax, f, centres, color):
        w = math.acos(1 / 3)      # |1/cos| ≤ 3 within acos(1/3) of a centre
        out = VGroup()
        for c0 in centres:
            a, b = max(X0, c0 - w), min(X1, c0 + w)
            if b - a > 0.05:
                out.add(ax.plot(f, x_range=[a, b, 0.01], color=color, stroke_width=5))
        return out

    def asymptotes(self, ax, xs, color):
        return VGroup(*[DashedLine(ax.c2p(x, -3.0), ax.c2p(x, 3.0), color=color, stroke_width=2.5, dash_length=0.12)
                        for x in xs])

    def beat_sec(self, c):
        g = self.sc_axes()
        ax = g.ax
        self.sg = g
        s = 34 if PORTRAIT else 40
        f1 = mtx(r"\sec x = \frac{1}{\cos x}", C_SEC, s)
        f2 = mtx(r"\csc x = \frac{1}{\sin x}", C_CSC, s)
        if PORTRAIT:
            VGroup(f1, f2).arrange(RIGHT, buff=0.5).move_to([L["cx"], 4.55, 0])
            fit(VGroup(f1, f2), L["max_w"])
        else:
            VGroup(f1, f2).arrange(RIGHT, buff=1.2).move_to([0.4, 3.15, 0])
        self.play(Create(ax), FadeIn(g.ticks), FadeIn(g.labels), FadeIn(g.guides), run_time=0.6)
        fc = ax.plot(np.cos, x_range=[X0, X1, 0.02], color=C_COS, stroke_width=3).set_stroke(opacity=0.45)
        fs = ax.plot(np.sin, x_range=[X0, X1, 0.02], color=C_SIN, stroke_width=3).set_stroke(opacity=0.45)
        sec = self.branches(ax, lambda x: 1 / math.cos(x), [0, PI, 2 * PI], C_SEC)
        csc = self.branches(ax, lambda x: 1 / math.sin(x), [X0, PI / 2, 3 * PI / 2, X1], C_CSC)
        self.play(Write(f1), Create(fc), run_time=0.8)
        self.play(LaggedStart(*[Create(b) for b in sec], lag_ratio=0.3), run_time=max(0.6, self.at(c, "ኮሴካንት") - c.elapsed - 0.2))
        c.until(self.at(c, "ኮሴካንት"))
        self.play(Write(f2), Create(fs), fc.animate.set_stroke(opacity=0.15), run_time=0.8)
        self.play(LaggedStart(*[Create(b) for b in csc], lag_ratio=0.25), run_time=max(0.5, min(1.4, c.left(0.6))))
        self.sc = dict(fc=fc, fs=fs, sec=sec, csc=csc, f=VGroup(f1, f2))
        self.tail(c)

    def band(self, ax):
        r = Polygon(ax.c2p(X0, -1), ax.c2p(X1, -1), ax.c2p(X1, 1), ax.c2p(X0, 1), stroke_width=0,
                    fill_color=C_SIN, fill_opacity=0.12)
        return r

    def beat_asym(self, c):
        ax = self.sg.ax
        k = self.sc
        a1 = self.asymptotes(ax, [X0, PI / 2, 3 * PI / 2, X1], C_SEC)
        a2 = self.asymptotes(ax, [0, PI, 2 * PI], C_CSC)
        self.play(k["fs"].animate.set_stroke(opacity=0.12), run_time=0.3)
        c.until(self.at(c, "ዜሮ ሲሆን") - 0.3)
        self.sfx("whoosh", -14)
        self.play(LaggedStart(*[Create(a) for a in [*a1, *a2]], lag_ratio=0.12), run_time=1.0)
        c.until(self.at(c, "ይቋረጣል"))
        self.play(Wiggle(k["sec"], scale_value=1.05), Wiggle(k["csc"], scale_value=1.05), run_time=0.7)
        c.until(self.at(c, "በኔጌቲቭ"))
        bd = self.band(ax)
        blab = mtx(r"-1 < y < 1", C_SIN, 30 if PORTRAIT else 34).set_z_index(8)
        blab.add_background_rectangle(color=BG, opacity=0.85, buff=0.06)
        blab.move_to(ax.c2p(3 * PI / 4, -0.55))
        wave = ax.plot(np.sin, x_range=[X0, X1, 0.02], color=C_SIN, stroke_width=6).set_z_index(4)
        self.play(FadeIn(bd), FadeIn(blab), run_time=0.5)
        self.play(Create(wave), run_time=1.2, rate_func=linear)
        c.until(self.at(c, "ፈጽሞ"))
        self.sfx("wrong", -14)
        nos = VGroup(*[x_mark(r=0.13).move_to(ax.c2p(x, y)) for x, y in [(0, 1.0), (PI, -1.0), (2 * PI, 1.0),
                                                                          (PI / 2, -1.0), (3 * PI / 2, 1.0)]])
        nos.set_z_index(9)
        self.play(LaggedStart(*[FadeIn(n, scale=1.5) for n in nos], lag_ratio=0.15), Indicate(bd, color=C_ACC),
                  run_time=max(0.5, min(1.2, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ answer helpers
    def reset_rows(self):
        for row in self.opts:   # undo the trap's dimming / outlines
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l0 = VGroup(am("ፈትሹ፦", 34, color=INK, weight=BOLD), mtx(r"x = 0", INK, 48)).arrange(RIGHT, buff=0.25)
        l1 = VGroup(mtx(r"y(0) = 0", INK, 48), mtx(r"\Rightarrow", INK, 44), mtx(r"\sin x", C_SIN, 50)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(mtx(r"y(0) = 1", INK, 48), mtx(r"\Rightarrow", INK, 44), mtx(r"\cos x", C_COS, 50)).arrange(RIGHT, buff=0.3)
        content = VGroup(head, l0, l1, l2).arrange(DOWN, buff=0.4)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "ኤክስ"))
        self.play(FadeIn(l0, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ዜሮ ከሆነ"))
        self.sfx("pop", -12)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "አንድ ከሆነ"))
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=max(0.3, min(0.5, c.left(0.6))))
        self.tail(c)


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"A": [lat("asymptote", s, color=C_SEC, weight=BOLD)],
            "C": [lat("asymptote", s, color=C_CSC, weight=BOLD)],
            "D": [mtx(r"\cos 0 = 1", C_COS, s + 10)]}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.draw_graph(self.q_graph, max(1.0, c.left(0.75)))
            self.tail(c)
        with self.cue("opts1") as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2") as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("circle") as c:
            self.clear(c.t(0.05))
            self.beat_circle(c)
        with self.cue("circle2") as c:
            self.beat_circle2(c)
        with self.cue("test0") as c:
            self.clear(c.t(0.05))
            self.beat_test0(c)
        with self.cue("sincos0") as c:
            self.beat_sincos0(c)
        with self.cue("shift") as c:
            self.beat_shift(c)
        with self.cue("sec") as c:
            self.clear(c.t(0.05))
            self.beat_sec(c)
        with self.cue("asym") as c:
            self.beat_asym(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["sin x → (0, 0) ላይ ያልፋል",
                                "cos x → ከ (0, 1) ይጀምራል",
                                "sec x · csc x → ይቋረጣሉ (asymptote)"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "probability · ተስማሚ ውጤቶች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            g = self.q_graph
            self.play(Create(g.ax), FadeIn(g.ticks), FadeIn(g.labels), FadeIn(g.guides), run_time=c.t(0.1))
            self.play(Create(g.curve), FadeIn(g.ends), run_time=c.t(0.18), rate_func=linear)
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_circle") as c:
            self.clear(c.t(0.04))
            self.build_circle()
            self.show_circle(0.7)
            self.spin(X1, max(1.5, self.at(c, "ከፍታው፣") - c.elapsed + 1.2))
            self.overlay = self.match_overlay(max(0.5, min(1.0, c.left(0.6))))
            self.tail(c)
        with self.cue("test0") as c:
            self.clear(c.t(0.05))
            self.beat_test0(c)
        with self.cue("sincos0") as c:
            self.beat_sincos0(c)
        with self.cue("tt_asym") as c:
            self.clear(c.t(0.04))
            g = self.sc_axes()
            ax = g.ax
            self.play(Create(ax), FadeIn(g.ticks), FadeIn(g.labels), FadeIn(g.guides), run_time=0.4)
            sec = self.branches(ax, lambda x: 1 / math.cos(x), [0, PI, 2 * PI], C_SEC)
            csc = self.branches(ax, lambda x: 1 / math.sin(x), [X0, PI / 2, 3 * PI / 2, X1], C_CSC)
            f = VGroup(mtx(r"\sec x", C_SEC, 40), mtx(r"\csc x", C_CSC, 40)).arrange(RIGHT, buff=0.8)
            f.move_to([L["cx"], 4.55, 0])
            self.play(FadeIn(f), LaggedStart(*[Create(b) for b in [*sec, *csc]], lag_ratio=0.1), run_time=1.2)
            a = self.asymptotes(ax, [X0, PI / 2, 3 * PI / 2, X1], C_SEC).add(*self.asymptotes(ax, [0, PI, 2 * PI], C_CSC))
            self.play(LaggedStart(*[Create(x) for x in a], lag_ratio=0.1), run_time=0.7)
            c.until(self.at(c, "ለስላሳ"))
            bd = self.band(ax)
            wave = ax.plot(np.sin, x_range=[X0, X1, 0.02], color=C_SIN, stroke_width=6).set_z_index(4)
            self.play(FadeIn(bd), Create(wave), run_time=max(0.6, min(1.0, c.left(0.6))), rate_func=linear)
            self.tail(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 7", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
