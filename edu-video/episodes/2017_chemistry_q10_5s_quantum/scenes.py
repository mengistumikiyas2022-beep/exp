"""2017 E.C. Chemistry · Question 10 — the quantum numbers of a 5s orbital: n = 5, l = 0, m_l = 0, m_s = ±½ (answer A).

Rules: n is the shell number written in front of the letter (5s → n = 5); the subshell letter fixes l
(s 0 · p 1 · d 2 · f 3); m_l runs over the whole numbers −l … +l, so l = 0 allows only m_l = 0 (one spherical
s orbital); m_s = +½ or −½ is the electron's spin and is the same in all four options.
B: l = 2 is a d subshell (5d) · C: l = 1 allows m_l = −1, 0, +1 only (−2 impossible) · D (the trap): l = 0 is right,
but m_l = −1 cannot go with l = 0.

What the animation shows:
    * hook: a fuzzy 5s sphere and a four-slot "quantum number panel" (n, l, m_l, m_s). n = 5 and m_s = ±½ sit
      ready; the l reel and the m_l reel spin and stop on "0 / 2" and "0 / −1" (both choices equal yellow) + "?".
    * trap: in D, l = 0 is boxed (it looks right), m_l = −1 gets a red box and a bouncing "?".
    * n: five shells round a nucleus; an electron hops out shell by shell with a live "n =" readout; the "5" of
      the 5s tag flies into the n slot.
    * l: a letter → shape → l table (s sphere, p dumbbell, d clover, f six lobes); the s column's 0 flies into l.
    * m_l: number-line "ladders" for l = 0, 1, 2 grow outward from 0 (1, 3, 5 rungs); D's red "−1" token drops on the
      l = 0 ladder, finds no rung and falls through (✗); the single 0 flies into m_l.
    * sphere: the rungs turn into orbital boxes (1 s, 3 p, 5 d) with their shapes; one box = one spherical s orbital.
    * m_s: the 5s box grows, ↑ +½ and ↓ −½ spins appear, ±½ fills the last slot.
    * answer A; why B, C, D fail (the offending numbers boxed in each row + chips); tip; recap; next: Question 11.
Colour code: n / shell → blue · l / subshell → orange · m_l → teal · m_s / spin → pink · nucleus → red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_N = "#60A5FA"      # n / shells
C_L = "#FB923C"      # l / subshell letter + shape
C_ML = "#2DD4BF"     # m_l
C_MS = "#F472B6"     # m_s / spin
C_NUC = "#F87171"    # nucleus
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"m_l", C_ML), (r"m_s|spin", C_MS), (r"subshell", C_L), (r"principal quantum number", C_N)]

# glyph slices inside an option's maths line (n=5, l=…, m_l=…, m_s=±½); A has no minus sign in m_l
GL = {0: dict(n=(0, 3), l=(4, 7), ml=(8, 12), ms=(13, 20)),
      1: dict(n=(0, 3), l=(4, 7), ml=(8, 13), ms=(14, 21))}


def mt(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def fs(x):
    return round(x * (0.85 if PORTRAIT else 1.0))


def unit(deg):
    a = deg * DEGREES
    return np.array([np.cos(a), np.sin(a), 0.0])


def fuzzy(r=0.5, color=C_L, nuc=True):
    """a soft sphere (electron cloud of an s orbital)."""
    g = VGroup(*[Circle(radius=r * k / 6, stroke_width=0, fill_color=color, fill_opacity=0.13) for k in range(6, 0, -1)])
    g.add(Circle(radius=r, stroke_color=color, stroke_width=2, stroke_opacity=0.7))
    if nuc:
        g.add(Dot(radius=max(0.03, r * 0.07), color=WHITE))
    return g


def lobes(n, r=0.5, color=C_L, start=0):
    """n lobes (p: 2, d: 4, f: 6) as ellipses round the centre."""
    g = VGroup()
    for k in range(n):
        a = start + k * TAU / n
        e = Ellipse(width=r, height=r * 0.56, fill_color=color, fill_opacity=0.5, stroke_color=color, stroke_width=2)
        e.move_to(RIGHT * r * 0.5).rotate(a, about_point=ORIGIN)
        g.add(e)
    g.add(Dot(radius=max(0.03, r * 0.07), color=WHITE))
    return g


def shape(letter, r=0.5):
    if letter == "s":
        return fuzzy(r)
    if letter == "p":
        return lobes(2, r * 1.0)
    if letter == "d":
        return lobes(4, r * 0.95, start=PI / 4)
    return lobes(6, r * 0.9, start=PI / 6)


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q10"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ quantum-number panel
    def panel(self, y=None, big=False, tag=True):
        """5s tag + four slots (n, l, m_l, m_s). Values live in self.pv (top-level mobjects, swapped in place)."""
        if PORTRAIT:
            sw, sh, vs, ls = (1.3, 0.95, 46, 40) if big else (1.15, 0.82, 40, 34)
            buff = 0.16
            y = 4.05 if y is None else y
        else:
            sw, sh, vs, ls = (1.7, 1.1, 58, 48) if big else (1.55, 0.92, 50, 42)
            buff = 0.32
            y = 2.7 if y is None else y
        self.pv_size = vs
        items = VGroup()
        if tag:
            t5 = lat("5", vs - 4, weight=BOLD, color=C_N)
            ts = lat("s", vs - 4, weight=BOLD, color=C_L)
            tt = VGroup(t5, ts).arrange(RIGHT, buff=0.03, aligned_edge=DOWN)
            tb = SurroundingRectangle(tt, buff=0.14, corner_radius=0.12, color=INK, stroke_width=2.5)
            self.tag5, self.tags = t5, ts
            items.add(VGroup(tb, tt))
        self.slot = {}
        for k, tex, col in (("n", "n", C_N), ("l", "l", C_L), ("ml", "m_l", C_ML), ("ms", "m_s", C_MS)):
            box = RoundedRectangle(corner_radius=0.14, width=sw, height=sh, stroke_color=col, stroke_width=4,
                                   fill_color=C_CARD, fill_opacity=1)
            items.add(box)
            self.slot[k] = (box, tex, col)
        items.arrange(RIGHT, buff=buff)
        items.move_to([L["cx"], y, 0])
        labs = VGroup()
        for k in ("n", "l", "ml", "ms"):
            box, tex, col = self.slot[k]
            lab = mt(tex, ls, col)
            lab.move_to([box.get_x(), box.get_top()[1] + 0.12 + 0.22, 0])
            labs.add(lab)
        self.pv = {k: mt("?", vs, DIM).move_to(self.slot[k][0]).set_z_index(5) for k in self.slot}
        self.pgrp = VGroup(items, labs)
        return self.pgrp

    def pval(self, k, tex, color):
        return mt(tex, self.pv_size, color).move_to(self.slot[k][0]).set_z_index(5)

    def panel_in(self, rt, pre=()):
        g = self.panel()
        for k in pre:
            self.pv[k] = self.pval(k, *{"n": ("5", C_N), "ms": (r"\pm\tfrac{1}{2}", C_MS)}[k])
        self.play(FadeIn(g, shift=DOWN * 0.2), *[FadeIn(v) for v in self.pv.values()], run_time=rt)

    def fill(self, k, tex, color, src=None, rt=0.6):
        """put a value in slot k; with src, a copy of src flies in and becomes the value."""
        new = self.pval(k, tex, color)
        old = self.pv[k]
        if src is not None:
            fly = src.copy().set_z_index(9)
            self.play(ReplacementTransform(fly, new), FadeOut(old, scale=0.5), run_time=rt)
        else:
            self.play(ReplacementTransform(old, new), run_time=rt)
        self.pv[k] = new
        self.play(Flash(self.slot[k][0], color=color, line_length=0.18, num_lines=10, flash_radius=0.55),
                  run_time=0.3)

    def spin_reel(self, k, seq, final, color, tick=0.06):
        v = self.pv[k]
        for s in seq:
            v.become(self.pval(k, s, INK))
            self.wait(tick)
        self.sfx("tick", -10)
        v.become(self.pval(k, final, color))

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            sp = fuzzy(1.35).move_to([L["cx"], 2.45, 0])
            lab = lat("5s", 64, weight=BOLD).move_to(sp).shift(DOWN * 0.05)
            py = -0.75
        else:
            sp = fuzzy(1.75).move_to([-4.4, -0.25, 0])
            lab = lat("5s", 80, weight=BOLD).move_to(sp)
            py = 0.15
        lab[0].set_color(C_N)
        lab[1].set_color(C_L)
        lab.set_stroke(BG, 6, background=True).set_z_index(3)
        cap = am("orbital", fs(30), color=DIM).next_to(sp, DOWN, buff=0.15)
        if PORTRAIT:
            g = self.panel(y=py, big=True, tag=False)
        else:
            g = self.panel(y=py, big=True, tag=False)
            g.shift(RIGHT * 2.0)
            for k in self.pv:
                self.pv[k].move_to(self.slot[k][0])
        self.pv["n"] = self.pval("n", "5", C_N)
        self.pv["ms"] = self.pval("ms", r"\pm\tfrac{1}{2}", C_MS)
        self.play(GrowFromCenter(sp), FadeIn(lab, scale=0.6), run_time=c.t(0.1))
        self.play(FadeIn(g, shift=LEFT * 0.3), FadeIn(cap), *[FadeIn(v) for v in self.pv.values()], run_time=c.t(0.07))
        c.until(self.at(c, "የኤልና", early=0.55))
        self.play(Circumscribe(self.slot["l"][0], color=C_L), run_time=0.3)
        self.spin_reel("l", ["0", "1", "2", "3", "1", "0", "2"], r"0\,/\,2", C_ACC)
        c.until(self.at(c, "የኤም ኤል", early=0.45))
        self.play(Circumscribe(self.slot["ml"][0], color=C_ML), run_time=0.3)
        self.spin_reel("ml", ["0", "-1", "+1", "-2", "0", "+2", "-1"], r"0\,/\,{-1}", C_ACC)
        q = lat("?", fs(96), weight=BOLD, color=C_ACC)
        mid = (self.slot["l"][0].get_center() + self.slot["ml"][0].get_center()) / 2
        q.move_to(mid + DOWN * (1.15 if PORTRAIT else 1.3))
        self.sfx("pop", -10)
        self.play(FadeIn(q, scale=0.5), run_time=0.3)
        self.play(Wiggle(q), Wiggle(VGroup(self.pv["l"], self.pv["ml"]), scale_value=1.0),
                  run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.3))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if len(boxes):
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.6))))
            self.play(FadeOut(boxes), run_time=max(FPS, min(0.2, c.left(0.5))))
        self.tail(c)

    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def glyphs(self, i, part):
        a, b = GL[0 if i == 0 else 1][part]
        return VGroup(*self.opts[i][2][0][0][a:b])

    def gbox(self, i, part, color, sw=4):
        return SurroundingRectangle(self.glyphs(i, part), color=color, buff=0.07, corner_radius=0.06,
                                    stroke_width=sw).set_z_index(9)

    def beat_trap(self, c):
        o = self.opts
        self.play(*[o[j].animate.set_opacity(0.35) for j in (0, 1, 2)], o[3][0].animate.set_stroke(C_ACC, width=5),
                  run_time=c.t(0.08))
        c.until(self.at(c, "ኤል ዜሮ ብሎ", early=0.3))
        b1 = self.gbox(3, "l", C_ACC)
        self.sfx("pop", -12)
        self.play(Create(b1), run_time=0.45)
        self.play(Indicate(b1, color=WHITE, scale_factor=1), run_time=0.6)
        c.until(self.at(c, "ግን", early=0.3))
        b2 = self.gbox(3, "ml", C_BAD, 5)
        q = lat("?", fs(70), weight=BOLD, color=C_BAD).next_to(b2, UP, buff=0.08).set_z_index(9)
        self.sfx("pop", -10)
        self.play(Create(b2), FadeIn(q, shift=DOWN * 0.3), run_time=0.5)
        self.play(Wiggle(b2), q.animate.shift(UP * 0.12), rate_func=there_and_back,
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ n: the shell
    def beat_n(self, c):
        self.clear(c.t(0.05))
        self.panel_in(c.t(0.07))
        if PORTRAIT:
            ctr, st = np.array([L["cx"], 0.85, 0]), 0.36
        else:
            ctr, st = np.array([-3.3, -0.55, 0]), 0.42
        shells = VGroup(*[Circle(radius=st * k, color=C_N, stroke_width=2.5, stroke_opacity=0.5).move_to(ctr)
                          for k in range(1, 6)])
        nuc = VGroup(Circle(radius=0.13, fill_color=C_NUC, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5),
                     mt("+", 22, WHITE)).move_to(ctr).set_z_index(6)
        nums = VGroup(*[mt(str(k), fs(24), C_N).move_to(ctr + (st * k - st * 0.5) * unit(215)) for k in range(1, 6)])
        self.play(GrowFromCenter(nuc), LaggedStart(*[Create(s) for s in shells], lag_ratio=0.25), FadeIn(nums),
                  run_time=c.t(0.14))
        # meaning (right / below)
        t1 = VGroup(mt("n", fs(60), C_N), lat("principal quantum number", fs(28), color=C_N, weight=BOLD)
                    ).arrange(RIGHT, buff=0.25)
        t2 = am("= የ shell ደረጃ (1, 2, 3 …)", fs(32))
        info = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if PORTRAIT:
            info.scale_to_fit_width(min(info.width, 6.2)).move_to([L["cx"], -1.55, 0])
        else:
            info.move_to([2.85, 0.6, 0])
        self.play(FadeIn(info, shift=LEFT * 0.2), run_time=c.t(0.08))
        K = ValueTracker(1)
        el = always_redraw(lambda: VGroup(Dot(ctr + st * K.get_value() * unit(40), radius=0.19, color=C_N,
                                              fill_opacity=0.3),
                                          Dot(ctr + st * K.get_value() * unit(40), radius=0.1, color=WHITE))
                           .set_z_index(8))
        hi = always_redraw(lambda: Circle(radius=st * round(K.get_value()), color=C_N, stroke_width=7)
                           .move_to(ctr).set_z_index(4))
        ro = self.readout("n", K, "", decimals=0, color=C_N, size=fs(56))
        if PORTRAIT:
            ro.move_to(ctr + RIGHT * 2.45 + UP * 1.4)
        else:
            ro.next_to(info, DOWN, buff=0.6).align_to(info, LEFT)
        c.until(self.at(c, "የሼሉን", early=0.5))
        self.add(hi, el)
        self.frozen(ro, FadeIn(ro, shift=DOWN * 0.15), run_time=0.3)
        self.sfx("whoosh", -14)
        self.play(K.animate.set_value(5), run_time=1.8, rate_func=smooth)
        c.until(self.at(c, "አምስት ኤስ ማለት", early=0.3))
        self.play(Circumscribe(self.tag5, color=C_N), run_time=0.5)
        self.fill("n", "5", C_N, src=self.tag5, rt=0.7)
        self.tail(c)
        self.n_grp = VGroup(shells, nuc, nums, info, el, hi, ro)

    # ------------------------------------------------------------------ l: the letter
    def beat_l(self, c, tt=False):
        if tt:
            self.clear(c.t(0.04))
            self.panel_in(c.t(0.06), pre=("n", "ms"))
        else:
            self.drop(self.n_grp, rt=c.t(0.05))
        head = VGroup(mt("l", fs(58), C_L), am("= subshell (ቅርጽ)", fs(34))).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            xs = [L["cx"] + d for d in (-2.4, -0.8, 0.8, 2.4)]
            yl, yi, yv, r = 2.15, 0.65, -0.85, 0.6
            head.move_to([L["cx"], 2.95, 0])
        else:
            xs = [-4.8, -1.6, 1.6, 4.8]
            yl, yi, yv, r = 0.9, -0.45, -1.85, 0.62
            head.move_to([0, 1.75, 0])
        cols = VGroup()
        for x, letter, v in zip(xs, "spdf", range(4)):
            le = lat(letter, fs(64), weight=BOLD, color=INK).move_to([x, yl, 0])
            ic = shape(letter, r).move_to([x, yi, 0])
            va = mt(f"l={v}", fs(44), C_L).move_to([x, yv, 0])
            cols.add(VGroup(le, ic, va))
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=c.t(0.07))
        self.play(LaggedStart(*[FadeIn(col[0], shift=DOWN * 0.2) for col in cols], lag_ratio=0.2), run_time=c.t(0.1))
        for i, mk in enumerate(("ኤስ ዜሮ", "ፒ አንድ", "ዲ ሁለት", "ኤፍ ሶስት")):
            c.until(self.at(c, mk, early=0.25))
            self.sfx("pop", -14)
            self.play(Indicate(cols[i][0], color=C_L, scale_factor=1), GrowFromCenter(cols[i][1]),
                      FadeIn(cols[i][2], scale=0.6), run_time=0.4)
            if i == 0:
                box = SurroundingRectangle(cols[0], color=C_L, buff=0.2, corner_radius=0.12)
                self.play(Create(box), Indicate(self.tags, color=C_ACC, scale_factor=1), run_time=0.4)
                self.fill("l", "0", C_L, src=cols[0][2][0][-1], rt=0.6)
        self.tail(c)
        self.l_grp = VGroup(head, cols, box)

    # ------------------------------------------------------------------ m_l: the ladder
    def ml_geom(self):
        if PORTRAIT:
            return dict(x0=L["cx"] + 0.45, dx=0.95, ys=(1.65, 0.2, -1.25), yt=2.5, xl=L["cx"] - 2.75, yh=3.2,
                        dr=0.18, s=0.45)
        return dict(x0=0.6, dx=1.3, ys=(0.45, -0.75, -1.95), yt=1.15, xl=-4.6, yh=1.75, dr=0.19, s=0.62)

    def beat_ml(self, c):
        self.drop(self.l_grp, rt=c.t(0.04))
        g = self.G = self.ml_geom()
        X = lambda m: g["x0"] + m * g["dx"]  # noqa: E731
        head = mt(r"m_l:\ \ -l\ \ \dots\ \ 0\ \ \dots\ \ +l", fs(50), C_ML).move_to([L["cx"] if PORTRAIT else 0.0,
                                                                                    g["yh"], 0])
        ticks = VGroup(*[mt(("+" if m > 0 else "") + str(m), fs(30), DIM).move_to([X(m), g["yt"], 0])
                         for m in range(-2, 3)])
        rows = []
        for l, y in zip((0, 1, 2), g["ys"]):
            lab = mt(f"l={l}", fs(40), C_L).move_to([g["xl"], y, 0])
            base = Line([X(-2.5), y, 0], [X(2.5), y, 0], color=DIM, stroke_width=2, stroke_opacity=0.6)
            holes = VGroup(*[Circle(radius=g["dr"] * 0.6, color=DIM, stroke_width=2, fill_color=BG, fill_opacity=1)
                             .move_to([X(m), y, 0]) for m in range(-2, 3)])
            order = [0] + [s * k for k in range(1, l + 1) for s in (-1, 1)]
            dots = VGroup(*[Dot([X(m), y, 0], radius=g["dr"], color=C_ML).set_z_index(4) for m in order])
            rows.append(dict(lab=lab, base=base, holes=holes, dots=dots, order=order, y=y, l=l))
        self.play(Write(head), run_time=c.t(0.1))
        self.play(FadeIn(ticks), *[FadeIn(VGroup(r["lab"], r["base"], r["holes"])) for r in rows], run_time=c.t(0.07))
        for r in rows:
            self.play(LaggedStart(*[GrowFromCenter(d) for d in r["dots"]], lag_ratio=0.35),
                      run_time=0.35 + 0.18 * r["l"])
        c.until(self.at(c, "ኤል ዜሮ ሲሆን", early=0.35))
        r0 = rows[0]
        others = VGroup(*[VGroup(r["lab"], r["base"], r["holes"], r["dots"]) for r in rows[1:]])
        self.play(others.animate.set_opacity(0.25), Circumscribe(VGroup(r0["lab"], r0["base"]), color=C_ML),
                  run_time=0.5)
        tok = VGroup(Circle(radius=0.27, fill_color=C_BAD, fill_opacity=1, stroke_color=WHITE, stroke_width=2),
                     mt("-1", fs(28), WHITE)).set_z_index(10)
        tok[1].move_to(tok[0])
        tl = lat("D", fs(24), weight=BOLD, color=C_BAD).set_z_index(10)
        tok.move_to([X(-1), r0["y"] + 0.95, 0])
        tl.next_to(tok, LEFT, buff=0.1)
        self.play(FadeIn(tok, shift=DOWN * 0.2), FadeIn(tl), run_time=0.3)
        self.play(tok.animate.move_to([X(-1), r0["y"], 0]), FadeOut(tl), run_time=0.35, rate_func=rush_into)
        xm = x_mark(r=0.22).move_to([X(-1), r0["y"] + 0.55, 0]).set_z_index(11)
        self.sfx("pop", -10)
        self.play(tok.animate.shift(DOWN * 0.9).set_opacity(0), FadeIn(xm, scale=0.5), run_time=0.45,
                  rate_func=rush_into)
        self.remove(tok)
        c.until(self.at(c, "ዜሮ ብቻ", early=0.35))
        self.fill("ml", "0", C_ML, src=r0["dots"][0], rt=min(0.6, max(0.3, c.left(0.6))))
        self.tail(c)
        self.rows, self.ml_head, self.ml_ticks, self.ml_x = rows, head, ticks, xm
        self.others = others

    # ------------------------------------------------------------------ rungs → orbital boxes
    def beat_sphere(self, c):
        g = self.G
        X = lambda m: g["x0"] + m * g["dx"]  # noqa: E731
        rows = self.rows
        self.play(self.others.animate.set_opacity(1), FadeOut(self.ml_x), FadeOut(self.ml_ticks),
                  *[FadeOut(VGroup(r["holes"], r["base"])) for r in rows], run_time=c.t(0.06))
        anims, self.boxrows = [], []
        s = g["s"]
        for r, letter in zip(rows, "spd"):
            n = 2 * r["l"] + 1
            sq = VGroup(*[Square(side_length=s, stroke_color=INK, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
                          for _ in range(n)]).arrange(RIGHT, buff=0).move_to([X(0), r["y"], 0])
            # dot order is 0, −1, +1, −2, +2: map each dot onto its own box
            tgt = VGroup(*[sq[m + r["l"]] for m in r["order"]])
            le = lat(letter, fs(46), weight=BOLD, color=C_L).move_to(r["lab"])
            anims += [ReplacementTransform(r["dots"], tgt), ReplacementTransform(r["lab"], le)]
            r["sq"], r["le"] = sq, le
        self.play(*anims, run_time=c.t(0.14))
        for r in rows:   # the transform left reordered wrapper groups on stage: keep the boxes in their own groups
            self.remove(*[m for m in self.mobjects if isinstance(m, VGroup) and set(m.submobjects) <= set(r["sq"].submobjects)])
            self.add(r["sq"])
        xc = X(2.5) + (0.55 if PORTRAIT else 0.85)
        counts, shapes = VGroup(), VGroup()
        for r, letter in zip(rows, "spd"):
            n = 2 * r["l"] + 1
            cnt = mt(str(n), fs(46), C_ML).move_to([xc, r["y"], 0])
            counts.add(cnt)
            sh = shape(letter, 0.34 if PORTRAIT else 0.42).move_to([xc + (0.75 if PORTRAIT else 1.1), r["y"], 0])
            shapes.add(sh)
        word = am("orbitals", fs(26), color=DIM).next_to(counts, UP, buff=0.2)
        self.play(LaggedStart(*[FadeIn(k, shift=LEFT * 0.2) for k in counts], lag_ratio=0.3), FadeIn(word),
                  run_time=0.6)
        c.until(self.at(c, "ክብ", early=0.3))
        self.play(LaggedStart(*[GrowFromCenter(sh) for sh in shapes], lag_ratio=0.25), run_time=0.7)
        c.until(self.at(c, "አንድ ኦርቢታል", early=0.3))
        self.sfx("ding", -12)
        self.play(Circumscribe(VGroup(rows[0]["sq"], counts[0], shapes[0]), color=C_ACC),
                  VGroup(*[VGroup(r["sq"], r["le"], counts[i + 1], shapes[i + 1]) for i, r in enumerate(rows[1:])])
                  .animate.set_opacity(0.3), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)
        self.sp_rest = [self.ml_head, counts, shapes, word, rows[0]["le"]] + [m for r in rows[1:] for m in (r["sq"], r["le"])]
        self.s_box, self.s_shape, self.s_count = rows[0]["sq"], shapes[0], counts[0]

    # ------------------------------------------------------------------ m_s: spin
    def beat_ms(self, c):
        self.drop(*self.sp_rest, rt=c.t(0.05))
        ctr = np.array([L["cx"], 0.75, 0]) if PORTRAIT else np.array([-1.2, -0.45, 0])
        side = 1.6 if PORTRAIT else 2.0
        self.play(self.s_box.animate.scale_to_fit_width(side).move_to(ctr), run_time=c.t(0.08))
        lab = lat("5s", fs(46), weight=BOLD).next_to(self.s_box, DOWN, buff=0.25)
        lab[0].set_color(C_N)
        lab[1].set_color(C_L)
        sph = fuzzy(0.55 if PORTRAIT else 0.7).next_to(self.s_box, LEFT, buff=0.5)
        self.play(FadeIn(lab), GrowFromCenter(sph), run_time=c.t(0.06))
        b = self.s_box
        up = Arrow(b.get_bottom() + UP * side * 0.18 + LEFT * side * 0.2, b.get_top() + DOWN * side * 0.12 + LEFT * side * 0.2,
                   buff=0, color=C_MS, stroke_width=8, max_tip_length_to_length_ratio=0.25).set_z_index(6)
        dn = Arrow(b.get_top() + DOWN * side * 0.18 + RIGHT * side * 0.2, b.get_bottom() + UP * side * 0.12 + RIGHT * side * 0.2,
                   buff=0, color=C_MS, stroke_width=8, max_tip_length_to_length_ratio=0.25).set_z_index(6)
        lu = mt(r"+\tfrac{1}{2}", fs(46), C_MS)
        ld = mt(r"-\tfrac{1}{2}", fs(46), C_MS)
        lu.next_to(b, RIGHT, buff=0.3).align_to(b, UP)
        ld.next_to(b, RIGHT, buff=0.3).align_to(b, DOWN)
        spin = lat("spin", fs(32), weight=BOLD, color=C_MS)
        if PORTRAIT:
            spin.next_to(lab, DOWN, buff=0.2)
        else:
            spin.next_to(VGroup(lu, ld), RIGHT, buff=0.5)
        c.until(self.at(c, "ስፒን", early=0.4))
        self.sfx("whoosh", -14)
        self.play(GrowArrow(up), FadeIn(lu, shift=LEFT * 0.15), FadeIn(spin), run_time=0.5)
        c.until(self.at(c, "አሉታዊ ግማሽ", early=0.45))
        self.play(GrowArrow(dn), FadeIn(ld, shift=LEFT * 0.15), run_time=0.5)
        self.fill("ms", r"\pm\tfrac{1}{2}", C_MS, src=VGroup(lu, ld), rt=min(0.6, max(0.3, c.left(0.5))))
        self.play(Circumscribe(self.pgrp, color=C_ACC), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = self.opts[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        sz = 22 if PORTRAIT else 26
        items = [
            (1, "l", "ኤል ሁለት", [mt("l=2", sz + 6, C_L), am("→ d subshell (5d)", sz)]),
            (2, "ml", "ኤል አንድ", [mt(r"l=1:\ m_l=-1,0,+1", sz + 6, C_ML)]),
            (3, "ml", "ኤል ዜሮ", [mt(r"l=0:\ m_l=0", sz + 6, C_ML), am("ብቻ", sz)]),
        ]
        for i, part, mk, content in items:
            c.until(self.at(c, mk, early=0.2))
            chip = self.row_chip(i, content, C_BAD, cover=0.3 if PORTRAIT else 0.42)
            bx = self.gbox(i, part, C_BAD, 4)
            self.sfx("pop", -12)
            self.play(self.opts[i].animate.set_opacity(0.85), Create(bx), FadeIn(chip, shift=LEFT * 0.2), run_time=0.5)
            self.glyphs(i, "ms").set_opacity(0.08)   # m_s (same in every option) sits under the chip
        self.play(Indicate(self.opts[self.answer_k][0], color=C_ACC, scale_factor=1),
                  run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        if short:
            r1 = VGroup(lat("s", 54, weight=BOLD, color=C_L), mt(r"\Rightarrow", 50), mt("l=0", 54, C_L)
                        ).arrange(RIGHT, buff=0.3)
            r2 = VGroup(mt("l=0", 54, C_L), mt(r"\Rightarrow", 50), mt("m_l=0", 54, C_ML)).arrange(RIGHT, buff=0.3)
            return [r1, r2]
        r1 = VGroup(am("ፊደሉ → l", 36, weight=BOLD),
                    mt(r"s\to0\quad p\to1\quad d\to2\quad f\to3", 48, C_L)).arrange(RIGHT, buff=0.45)
        r2 = VGroup(mt(r"|m_l|\le l", 56, C_ML), am("(l = 0 → mₗ = 0 ብቻ)", 32)).arrange(RIGHT, buff=0.45)
        return [r1, r2]


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("5s",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts1", subtitle=False) as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("n_shell") as c:
            self.beat_n(c)
        with self.cue("l_shape") as c:
            self.beat_l(c)
        with self.cue("ml_range") as c:
            self.beat_ml(c)
        with self.cue("sphere") as c:
            self.beat_sphere(c)
        with self.cue("ms_spin") as c:
            self.beat_ms(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["s ማለት l = 0",
                                "l = 0 ሲሆን mₗ = 0 ብቻ",
                                "መልሱ A"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 11, "helium · የሁለቱ electrons quantum numbers")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("5s",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            b2 = self.gbox(3, "ml", C_BAD, 5)
            self.play(Create(b2), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("l_shape") as c:
            self.beat_l(c, tt=True)
        with self.cue("ml_range") as c:
            self.beat_ml(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 11", 60, weight=BOLD, color=C_ACCENT)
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
