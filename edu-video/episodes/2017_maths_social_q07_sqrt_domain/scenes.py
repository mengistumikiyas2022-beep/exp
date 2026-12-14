"""2017 E.C. Maths (Social) · Question 7 — domain of f(x) = √(3 − x²).
The radicand must not be negative: 3 − x² ≥ 0 → x² ≤ 3 → −√3 ≤ x ≤ √3   (answer B, [−√3, √3])

What the animation shows:
    * hook: a number line with two neutral brackets, [−√3, √3] and [−3, 3], each with a "?" — neither singled out.
    * trap: option C, chip "x² ≤ 3 ⇒ x ≤ 3 ?" (the forgotten square root).
    * rule: √(−1) ✗; under √(3 − x²) a brace on the radicand "≥ 0".
    * slider: on equal-unit axes a vertical bar of height 3 − x² rides along x = 0 → 1 → 2 with live readouts
      x and 3 − x²; it is teal while ≥ 0 and turns red (√ ✗) at x = 2 (3 − 4 = −1).
    * parabola: y = 3 − x² drawn teal between the roots, red outside; the part above the x-axis is shaded teal, the
      half-plane below tinted red.
    * roots: pink dots at x = ±√3 (≈ ±1.73) and the domain segment [−√3, √3] lit thick teal on the x-axis.
    * algebra: 3 − x² ≥ 0 → x² ≤ 3 (the trap "x ≤ 3" struck red) → −√3 ≤ x ≤ √3 boxed.
    * semicircle: f itself, y = √(3 − x²), is the upper half of x² + y² = 3 (radius √3, drawn violet); nothing of
      it exists outside [−√3, √3].
Colour code: radicand 3 − x² yellow · allowed / domain teal · negative / not allowed red · roots ±√3 pink ·
f(x) semicircle violet-blue.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_IN = C_ACC          # the radicand 3 − x²
C_DOM = "#2DD4BF"     # allowed values / domain
C_NEG = C_BAD         # negative inside the root: not allowed
C_RT = "#F472B6"      # roots ±√3
C_F = "#818CF8"       # f(x) = √(3 − x²), the semicircle
C_TRAP = C_BAD

_vs.SUB_COLOURS += [(r"3 − x²", C_IN), (r"negative", C_NEG)]   # no colour on any interval: B must not stand out

VERDICT = {"A": False, "B": True, "C": False, "D": False}
R3 = float(np.sqrt(3))
XL, XR, YB, YT = -2.8, 2.8, -3.3, 3.5     # data window (equal units on both axes: the semicircle stays round)


def f(x):
    return 3 - x * x


if PORTRAIT:
    G = dict(u=0.78, ax=(L["cx"] + 0.15, 1.95), nfs=22, head=(L["cx"], 5.05), head_size=30,
             panel=(L["cx"], -1.6), pfs=40, tag=24)
else:
    G = dict(u=0.82, ax=(-3.3, -0.12), nfs=28, head=(0.0, 3.3), head_size=40,
             panel=(1.85, -0.1), pfs=50, tag=28)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def header(self, mob, rt=0.4):
        mob.move_to([*G["head"], 0])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def at_seq(self, c, words, early=0.08):
        """times of `words` said one after another (a repeated word gets its own, later time)."""
        tts = self.script["cues"][c.id]["tts"]
        i, out = 0, []
        for w in words:
            j = tts.find(w, i)
            j = i if j < 0 else j
            t = c.dur * j / max(1, len(tts))
            if c.onsets:
                near = min(c.onsets, key=lambda o: abs(o - t))
                if abs(near - t) < 0.8:
                    t = near
            out.append(max(0.0, t - early))
            i = j + len(w)
        return out

    def panel_pos(self, mob, top=None):
        if PORTRAIT:
            mob.move_to([*G["panel"], 0])
            fit(mob, L["max_w"] - 0.3)
            if mob.height > 1.6:
                mob.scale_to_fit_height(1.6)
        else:
            mob.move_to([G["panel"][0], G["panel"][1], 0])
            if top is not None:
                mob.align_to(UP * top, UP)
            fit(mob, 5.6)
        return mob

    def on_stage(self, *groups):
        out = []
        for g in groups:
            if g is None:
                continue
            out += [g] if g in self.mobjects else [m for m in g if m in self.mobjects]
        return out

    def radicand(self, m):
        """the glyphs under the root sign of a single MathTex('\\sqrt{...}')."""
        gl = m[0]
        surd = gl[0]
        return VGroup(*[g for g in gl[1:] if g.width < 0.6 * m.width and g.get_x() > surd.get_right()[0] - 0.02])

    # ------------------------------------------------------------------ axes, parabola, semicircle
    def build_axes(self):
        u = G["u"]
        ax = Axes(x_range=[XL, XR, 1], y_range=[YB, YT, 1], x_length=(XR - XL) * u, y_length=(YT - YB) * u,
                  tips=True, axis_config=dict(color=DIM, stroke_width=3, include_numbers=False, tip_length=0.18))
        ax.shift(np.array([*G["ax"], 0]) - ax.c2p((XL + XR) / 2, (YB + YT) / 2))
        grid = VGroup()
        for x in (-2, -1, 1, 2):
            grid.add(Line(ax.c2p(x, YB), ax.c2p(x, YT - 0.2), stroke_width=1, color=DIM, stroke_opacity=0.22))
        for y in (-3, -2, -1, 1, 2, 3):
            grid.add(Line(ax.c2p(XL, y), ax.c2p(XR - 0.2, y), stroke_width=1, color=DIM, stroke_opacity=0.22))
        grid.set_z_index(-5)
        self.xnums = VGroup(*[mtx(str(x), DIM, G["nfs"]).next_to(ax.c2p(x, 0), DOWN, buff=0.1)
                              for x in (-2, -1, 1, 2)])
        ynums = VGroup(*[mtx(str(y), DIM, G["nfs"]).next_to(ax.c2p(0, y), LEFT, buff=0.1) for y in (3, -2)])
        labs = VGroup(mtx("x", DIM, G["nfs"] + 6).next_to(ax.x_axis.get_end(), DOWN, buff=0.12),
                      mtx("y", DIM, G["nfs"] + 6).next_to(ax.y_axis.get_end(), LEFT, buff=0.12))
        self.ax = ax
        self.axes_grp = VGroup(grid, ax, self.xnums, ynums, labs)
        return self.axes_grp

    def parabola(self):
        ax = self.ax
        xe = float(np.sqrt(3 - YB)) - 0.02        # where the parabola leaves the window at the bottom
        ok = ax.plot(f, x_range=[-R3, R3], color=C_DOM, stroke_width=6)
        lft = ax.plot(f, x_range=[-xe, -R3], color=C_NEG, stroke_width=6)
        rgt = ax.plot(f, x_range=[R3, xe], color=C_NEG, stroke_width=6)
        for m in (ok, lft, rgt):
            m.set_z_index(3)
        area = ax.get_area(ok, x_range=[-R3, R3], color=C_DOM, opacity=0.32).set_z_index(-1)
        below = Polygon(ax.c2p(XL, 0), ax.c2p(XR - 0.15, 0), ax.c2p(XR - 0.15, YB), ax.c2p(XL, YB), stroke_width=0,
                        fill_color=C_NEG, fill_opacity=0.10).set_z_index(-4)
        lab = VGroup(mtx("<0", C_NEG, G["nfs"] + 6), x_mark(r=0.13 if PORTRAIT else 0.15)).arrange(RIGHT, buff=0.1)
        lab.move_to(ax.c2p(-1.45, -2.6)).set_z_index(4)
        self.par = VGroup(lft, ok, rgt)
        self.par_area, self.par_below, self.par_neglab = area, below, lab
        return self.par

    def domain_seg(self):
        ax = self.ax
        seg = Line(ax.c2p(-R3, 0), ax.c2p(R3, 0), color=C_DOM, stroke_width=12).set_z_index(5)
        ends = VGroup(*[Dot(ax.c2p(s * R3, 0), radius=0.1, color=C_DOM).set_stroke(BG, 2) for s in (-1, 1)])
        ends.set_z_index(6)
        return VGroup(seg, ends)

    # ------------------------------------------------------------------ hook: [−√3, √3] or [−3, 3]?
    def beat_hook(self, c):
        w = L["max_w"] - (0.6 if PORTRAIT else 2.0)
        u = w / 7.0
        ox = L["cx"]
        y0 = 0.2 if PORTRAIT else -1.2
        P = lambda x, y=0.0: np.array([ox + x * u, y0 + y, 0])  # noqa: E731
        line = NumberLine(x_range=[-3.5, 3.5, 1], length=7 * u, color=INK, include_tip=True, tip_length=0.2,
                          stroke_width=4, include_numbers=False).move_to(P(0))
        ticks = VGroup()
        for x, t in ((-3, "-3"), (-R3, r"-\sqrt{3}"), (0, "0"), (R3, r"\sqrt{3}"), (3, "3")):
            ticks.add(VGroup(Line(P(x, -0.12), P(x, 0.12), color=INK, stroke_width=3),
                             mtx(t, INK, 34 if PORTRAIT else 44).next_to(P(x), DOWN, buff=0.22)))
        s = 36 if PORTRAIT else 46
        bars = VGroup()
        for k, (a, b, t) in enumerate(((-R3, R3, r"[-\sqrt{3},\ \sqrt{3}]"), (-3, 3, r"[-3,\ 3]"))):
            hy = 0.95 + 1.35 * k
            br = VGroup(Line(P(a, hy), P(b, hy), color=INK, stroke_width=7),
                        Line(P(a, hy - 0.2), P(a, hy + 0.2), color=INK, stroke_width=7),
                        Line(P(b, hy - 0.2), P(b, hy + 0.2), color=INK, stroke_width=7),
                        DashedLine(P(a, hy - 0.2), P(a, 0.12), color=INK, stroke_width=2, stroke_opacity=0.5),
                        DashedLine(P(b, hy - 0.2), P(b, 0.12), color=INK, stroke_width=2, stroke_opacity=0.5))
            lab = VGroup(mtx(t, INK, s), lat("?", s * 1.15, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.12)
            lab.add_background_rectangle(color=BG, opacity=0.9, buff=0.06)
            lab.move_to(P(0, hy + 0.42))
            bars.add(VGroup(br, lab))
        head = VGroup(mtx(r"f(x) = \sqrt{3 - x^2}", INK, G["head_size"] + 16),
                      VGroup(lat("domain", G["head_size"] + 6, color=INK, weight=BOLD),
                             lat("= ?", G["head_size"] + 6, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15))
        head.arrange(DOWN if PORTRAIT else RIGHT, buff=0.3 if PORTRAIT else 0.6)
        head.move_to([L["cx"], (4.3 if PORTRAIT else 2.95), 0])
        fit(head, L["max_w"] - 0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(line), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in ticks], lag_ratio=0.15), run_time=0.6)
        c.until(self.at(c, "ከአሉታዊ ሩት"))
        self.sfx("pop", -12)
        self.play(FadeIn(bars[0], shift=UP * 0.15), run_time=0.45)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -12)
        self.play(FadeIn(bars[1], shift=UP * 0.15), run_time=0.45)
        while c.left() > 1.6:
            self.play(Indicate(bars[0][1], color=INK, scale_factor=1.06), run_time=0.5)
            self.play(Indicate(bars[1][1], color=INK, scale_factor=1.06), run_time=0.5)
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(head, line, ticks, bars)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.2), run_time=0.4)
        self.tail(c)

    def reset_card(self):
        for row in self.opts:
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        cc = self.opts[2]
        self.opts[3][0].set_stroke(DIM, width=2.5)
        others = [self.opts[k] for k in (0, 1, 3)]
        self.play(*[o.animate.set_opacity(0.4) for o in others], cc[0].animate.set_stroke(C_BAD, width=4),
                  run_time=min(0.5, c.t(0.08)))
        chip = self.row_chip(2, [mtx(r"x^2 \le 3 \;\Rightarrow\; x \le 3", C_BAD, 42),
                                 lat("?", 36, color=C_BAD, weight=BOLD)])
        c.until(self.at(c, "ኤክስ ስኩዌር"))
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(cc[1], color=C_BAD, scale_factor=1.2), run_time=0.6)
        c.until(self.at(c, "ሩቱን"))
        self.play(Wiggle(chip, scale_value=1.04), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the rule: radicand ≥ 0
    def beat_rule(self, c):
        s = 64 if PORTRAIT else 80
        bad = VGroup(mtx(r"\sqrt{-1}", C_NEG, s), x_mark(r=0.24 if PORTRAIT else 0.3)).arrange(RIGHT, buff=0.3)
        root = mtx(r"\sqrt{3 - x^2}", INK, s + 16)
        rad = self.radicand(root)
        brace = Brace(rad, DOWN, buff=0.12, color=C_IN)
        cond = mtx(r"3 - x^2 \ge 0", C_IN, s - 6).next_to(brace, DOWN, buff=0.2)
        grp = VGroup(root, brace, cond)
        if PORTRAIT:
            VGroup(bad, grp).arrange(DOWN, buff=0.8).move_to([L["cx"], 1.6, 0])
        else:
            VGroup(bad, grp).arrange(RIGHT, buff=1.6).move_to([0, 0.1, 0])
        self.play(Write(root), run_time=0.7)
        c.until(self.at(c, "አሉታዊ"))
        self.sfx("wrong", -16)
        self.play(FadeIn(bad[0], shift=UP * 0.2), FadeIn(bad[1], scale=0.5), run_time=0.5)
        c.until(self.at(c, "ስለዚህ"))
        self.play(rad.animate.set_color(C_IN), GrowFromCenter(brace), run_time=0.5)
        self.sfx("pop", -10)
        self.play(FadeIn(cond, shift=UP * 0.15), run_time=0.45)
        self.play(Circumscribe(cond, color=C_IN), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ slider: the height 3 − x² along x
    def setup_slider(self):
        ax = self.ax
        self.X = ValueTracker(0.0)
        X = self.X

        def bar():
            x = X.get_value()
            y = f(x)
            col = C_DOM if y >= -1e-6 else C_NEG
            if abs(y) < 0.03:
                return VMobject()
            return Line(ax.c2p(x, 0), ax.c2p(x, y), color=col, stroke_width=9).set_z_index(4)

        def tip():
            x = X.get_value()
            y = f(x)
            return Dot(ax.c2p(x, y), radius=0.09, color=C_DOM if y >= -1e-6 else C_NEG).set_z_index(6)

        def foot():
            return Triangle(color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.09) \
                .move_to(ax.c2p(X.get_value(), 0) + DOWN * 0.2).set_z_index(6)

        self.bar, self.tipd, self.foot = always_redraw(bar), always_redraw(tip), always_redraw(foot)
        size = G["pfs"]
        rx = self.readout("x", X, "", decimals=1, color=INK, size=size)
        lab = mtx("3 - x^2 =", C_IN, size)
        num = DecimalNumber(f(0), num_decimal_places=1, font_size=size, color=C_DOM, include_sign=False)

        def nupd(m):
            v = f(X.get_value())
            m.set_value(v)
            m.set_color(C_DOM if v >= -1e-6 else C_NEG)
            m.next_to(lab, RIGHT, buff=0.15)
            for sub in m.get_family():
                sub.set_z_index(20)
        num.add_updater(nupd)
        ry = VGroup(lab, num)

        def verdict():
            v = f(X.get_value())
            m = check_mark(r=0.2) if v >= -1e-6 else x_mark(r=0.2)
            return m.next_to(lab, RIGHT, buff=1.55).set_z_index(20)

        ver = always_redraw(verdict)
        panel = VGroup(rx, ry).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        self.panel_pos(panel, top=1.9)
        num.next_to(lab, RIGHT, buff=0.15)
        self.rx, self.ry, self.ver = rx, ry, ver
        return panel

    def beat_slider(self, c, times, t_neg, short=False):
        """times: when x reaches 0, 1, 2 (0 is shown at once)."""
        panel = self.setup_slider()
        self.add(self.bar, self.tipd, self.foot)
        self.play(FadeIn(panel), FadeIn(self.ver), run_time=0.4)
        self.sfx("tick", -12)
        self.play(Flash(self.tipd.get_center(), color=C_DOM, line_length=0.2, flash_radius=0.3), run_time=0.4)
        for x, t in zip((1, 2), times[1:]):
            c.until(t)
            self.sfx("whoosh", -16)
            self.play(self.X.animate.set_value(x), run_time=0.8 if not short else 0.6, rate_func=smooth)
        c.until(t_neg)
        self.sfx("wrong", -14)
        neg = VGroup(mtx(r"\sqrt{-1}", C_NEG, G["pfs"]), x_mark(r=0.16 if PORTRAIT else 0.2)).arrange(RIGHT, buff=0.15)
        neg.add_background_rectangle(color=BG, opacity=0.85, buff=0.06)
        neg.next_to(self.ax.c2p(2, -1), RIGHT, buff=0.15)
        if neg.get_right()[0] > self.ax.c2p(XR, 0)[0] + 0.4:
            neg.next_to(self.ax.c2p(2, -1), DOWN, buff=0.2)
        neg.set_z_index(9)
        self.play(FadeIn(neg, scale=0.7), Flash(self.tipd.get_center(), color=C_NEG, line_length=0.22,
                                                 flash_radius=0.3), run_time=0.5)
        self.neg_tag = neg
        self.slider_panel = panel

    def drop_slider(self):
        self.rx[1].clear_updaters()
        self.ry[1].clear_updaters()
        self.drop(*self.on_stage(self.bar, self.tipd, self.foot, self.ver, self.slider_panel,
                                 getattr(self, "neg_tag", None)), rt=0.3)

    # ------------------------------------------------------------------ parabola
    def beat_parabola(self, c, t_shade, short=False):
        self.drop_slider()
        self.parabola()
        eq = mtx("y = 3 - x^2", C_IN, G["pfs"] + 4)
        self.panel_pos(eq, top=1.9)
        self.par_eq = eq
        self.sfx("whoosh", -14)
        rt = 1.4 if short else 2.0
        self.play(FadeIn(eq, shift=LEFT * 0.2), run_time=0.35)
        self.play(Succession(*[Create(p, rate_func=linear) for p in self.par], run_time=rt))
        c.until(t_shade)
        self.sfx("sparkle", -12)
        self.play(FadeIn(self.par_area), FadeIn(self.par_below), FadeIn(self.par_neglab, scale=0.6),
                  run_time=0.6 if short else 0.8)
        self.play(Indicate(self.par[1], color=C_DOM, scale_factor=1.0), run_time=max(0.3, min(0.8, c.left(0.5))))

    # ------------------------------------------------------------------ roots ±√3 and the domain segment
    def beat_roots(self, c):
        ax = self.ax
        s = G["pfs"]
        rows = VGroup(mtx(r"3 - x^2 = 0", C_IN, s), mtx(r"x^2 = 3", INK, s),
                      MathTex(r"x = \pm\sqrt{3}", r"\approx \pm 1.73", font_size=s, color=C_RT))
        rows[2][1].set_color(DIM)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self.panel_pos(rows, top=1.9)
        old = self.on_stage(getattr(self, "par_eq", None))
        dots = VGroup(*[Dot(ax.c2p(sg * R3, 0), radius=0.11, color=C_RT).set_z_index(7) for sg in (-1, 1)])
        tl = VGroup(*[mtx(t, C_RT, G["nfs"] + 6) for t in (r"-\sqrt{3}", r"\sqrt{3}")])
        for t, d in zip(tl, dots):
            t.next_to(d, DOWN, buff=0.14)
            t.add_background_rectangle(color=BG, opacity=0.85, buff=0.04)
            t.set_z_index(8)
        hide = [n for n in self.xnums if abs(n.get_x() - dots[1].get_x()) < 0.7 or abs(n.get_x() - dots[0].get_x()) < 0.7]
        self.play(*[FadeOut(m) for m in old], FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ኤክስ ስኩዌር"))
        self.play(FadeIn(rows[1], shift=LEFT * 0.2), run_time=0.35)
        c.until(self.at(c, "ማለትም"))
        self.sfx("pop", -12)
        self.play(FadeIn(rows[2], shift=LEFT * 0.2), *[FadeOut(n) for n in hide],
                  LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tl], lag_ratio=0.3), run_time=0.6)
        seg = self.domain_seg()
        self.sfx("sparkle", -10)
        self.play(Create(seg[0]), FadeIn(seg[1], scale=0.5), run_time=max(0.4, min(0.9, c.left(0.5))))
        self.rdots, self.rlabs, self.rrows, self.dseg = dots, tl, rows, seg
        self.tail(c)

    # ------------------------------------------------------------------ algebra
    def beat_algebra(self, c):
        self.drop(*self.on_stage(self.rrows), rt=0.25)
        s = G["pfs"]
        r0 = mtx(r"3 - x^2 \ge 0", C_IN, s)
        r1 = mtx(r"x^2 \le 3", INK, s)
        trap = mtx(r"x \le 3", C_TRAP, s - 6)
        strike = Line(trap.get_left() + LEFT * 0.05, trap.get_right() + RIGHT * 0.05, color=C_TRAP, stroke_width=4)
        tr = VGroup(trap, strike)
        r2 = MathTex(r"-\sqrt{3}", r"\le x \le", r"\sqrt{3}", font_size=s + 4, color=C_DOM)
        r2[0].set_color(C_RT)
        r2[2].set_color(C_RT)
        rows = VGroup(r0, r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        tr.next_to(r1, RIGHT, buff=0.6)
        box = SurroundingRectangle(r2, color=C_DOM, buff=0.14, corner_radius=0.1)
        blk = VGroup(rows, tr, box)
        self.alg = [r0, r1, r2, trap, strike, box]
        self.panel_pos(blk, top=1.9)
        self.play(FadeIn(r0, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ኤክስ ስኩዌር"))
        self.play(FadeIn(r1, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(trap), Create(strike), run_time=0.45)
        c.until(self.at(c, "ስለዚህ"))
        self.sfx("pop", -10)
        self.play(FadeIn(r2, shift=LEFT * 0.2), run_time=0.45)
        self.play(Create(box), Indicate(self.dseg, color=C_DOM, scale_factor=1.0), run_time=0.6)
        self.tail(c)

    # ------------------------------------------------------------------ the function itself: a semicircle
    def beat_semicircle(self, c):
        ax = self.ax
        self.drop(*[m for m in self.alg if m in self.mobjects], rt=0.25)
        self.play(self.par.animate.set_stroke(opacity=0.25), self.par_area.animate.set_fill(opacity=0.12),
                  FadeOut(self.par_neglab), FadeOut(self.par_below), run_time=0.35)
        arc = ParametricFunction(lambda t: ax.c2p(-R3 * np.cos(t), R3 * np.sin(t)), t_range=[0, PI],
                                 color=C_F, stroke_width=7).set_z_index(5)
        ang = 55 * DEGREES
        rad = Line(ax.c2p(0, 0), ax.c2p(R3 * np.cos(ang), R3 * np.sin(ang)), color=C_F, stroke_width=4).set_z_index(5)
        rlab = mtx(r"\sqrt{3}", C_F, G["nfs"] + 6).next_to(rad.get_center(), UL, buff=0.06)
        rlab.add_background_rectangle(color=BG, opacity=0.85, buff=0.03)
        rlab.set_z_index(8)
        s = G["pfs"]
        rows = VGroup(mtx(r"y = \sqrt{3 - x^2}", C_F, s), mtx(r"x^2 + y^2 = 3", C_F, s),
                      VGroup(lat("r =", s * 0.72, color=C_F, weight=BOLD), mtx(r"\sqrt{3}", C_F, s)).arrange(RIGHT, buff=0.12)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        self.panel_pos(rows, top=1.9)
        self.sfx("whoosh", -12)
        self.play(Create(arc), FadeIn(rows[0], shift=LEFT * 0.2), run_time=1.1)
        self.play(FadeIn(rows[1], shift=LEFT * 0.2), Create(rad), FadeIn(rlab), run_time=0.6)
        self.play(FadeIn(rows[2], shift=LEFT * 0.2), run_time=0.35)
        c.until(self.at(c, "ከዚህ"))
        xs = VGroup(*[x_mark(r=0.13 if PORTRAIT else 0.15).move_to(ax.c2p(x, 0.55)).set_z_index(9) for x in (-2.35, 2.35)])
        self.sfx("wrong", -16)
        self.play(FadeIn(xs, scale=0.5), Indicate(self.dseg, color=C_DOM, scale_factor=1.0), run_time=0.5)
        self.play(Wiggle(self.dseg, scale_value=1.05), run_time=max(0.3, min(0.9, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c):
        l1 = am("ጥርጣሬ ካለ፣ አንድ ቁጥር አስገብታችሁ ፈትሹ", 36, color=INK)
        l2 = VGroup(mtx(r"x = 2:\ \ \sqrt{3 - 4} = \sqrt{-1}", C_NEG, 46), x_mark(r=0.22)).arrange(RIGHT, buff=0.25)
        l3 = VGroup(lat("A · C · D", 40, color=C_NEG, weight=BOLD), am("ይወድቃሉ", 36, color=INK)).arrange(RIGHT, buff=0.25)
        g = self.card("የፈተና ምክር", [l1, l2, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for b, mk in zip(content[1:], ("ጥርጣሬ", "ሁለትን", "ሶስት ምርጫዎች")):
            c.until(self.at(c, mk))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=min(0.5, max(0.2, c.left(0.4))))
        self.tail(c)


def why_chips():
    s = 26 if PORTRAIT else 30
    return {"A": [mtx(r"x = 0", INK, s + 14), am("ይጎድላል", s, color=INK)],
            "C": [mtx(r"x = 3 \to \sqrt{-6}", INK, s + 14)],
            "D": [mtx(r"x = 2 \to \sqrt{-1}", INK, s + 14)]}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("domain",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            if len(self.q_hl):
                self.play(Circumscribe(self.q_hl, color=C_ACC), run_time=max(0.4, c.left(0.6)))
        with self.cue("opts1") as c:
            self.beat_opts(c, [0, 1], ["ኤ፣", "ቢ፣"])
        with self.cue("opts2") as c:
            self.beat_opts(c, [2, 3], ["ሲ፣", "ዲ፣"])
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("rule") as c:
            self.clear(c.t(0.04))
            self.header(am("ህጉ፦ √ ውስጥ negative አይፈቀድም", G["head_size"], weight=BOLD), rt=0.35)
            self.beat_rule(c)
        with self.cue("slider") as c:
            self.clear(c.t(0.04))
            self.hdr = None
            self.header(VGroup(mtx(r"3 - x^2 \ge 0", C_IN, G["head_size"] + 10),
                               am("? እንሞክር", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.3)
            axes = self.build_axes()
            self.play(FadeIn(axes[0]), Create(axes[1]), FadeIn(axes[2:]), run_time=0.6)
            ts = self.at_seq(c, ["ዜሮ", "አንድ", "ሁለት ሲሆን", "አሉታዊ"])
            self.beat_slider(c, ts[:3], ts[3])
            self.tail(c)
        with self.cue("parabola") as c:
            self.header(VGroup(mtx("y = 3 - x^2", C_IN, G["head_size"] + 10),
                               am("ግራፍ", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.3)
            self.beat_parabola(c, self.at(c, "ከዘንጉ"))
            self.tail(c)
        with self.cue("roots") as c:
            self.header(am("ዘንጉን የሚያቋርጠው የት ነው?", G["head_size"], weight=BOLD), rt=0.3)
            self.beat_roots(c)
        with self.cue("algebra") as c:
            self.header(VGroup(lat("Algebra", G["head_size"], color=INK, weight=BOLD),
                               am("እናረጋግጥ", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.3)
            self.beat_algebra(c)
        with self.cue("semicircle") as c:
            self.header(VGroup(mtx(r"f(x)", C_F, G["head_size"] + 10),
                               am("ራሱ = ግማሽ ክብ", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.3)
            self.beat_semicircle(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.hdr = None
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["√ ውስጥ ያለው ≥ 0",
                                "3 − x² ≥ 0 → x² ≤ 3",
                                "domain = [−√3, √3]"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "Mantissa of log 0.00471")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("domain",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.08))
            if len(self.q_hl):
                self.play(Circumscribe(self.q_hl, color=C_ACC), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_rule") as c:
            self.clear(0.25)
            self.hdr = None
            self.header(VGroup(mtx(r"3 - x^2 \ge 0", C_IN, G["head_size"] + 10),
                               am("?", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.3)
            axes = self.build_axes()
            self.play(FadeIn(axes[0]), Create(axes[1]), FadeIn(axes[2:]), run_time=0.45)
            t2 = self.at(c, "ኤክስ ሁለት")
            self.beat_slider(c, [0.0, max(0.9, t2 - 0.9), t2], self.at(c, "አሉታዊ አንድ"), short=True)
            self.tail(c)
        with self.cue("tt_graph") as c:
            self.header(VGroup(mtx("y = 3 - x^2", C_IN, G["head_size"] + 10),
                               am("ግራፍ", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.25)
            self.beat_parabola(c, self.at(c, "በሁለቱ"), short=True)
            self.tail(c)
        with self.cue("roots") as c:
            self.beat_roots(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.hdr = None
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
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
