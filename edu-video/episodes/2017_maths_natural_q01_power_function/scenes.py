"""2017 E.C. Maths (Natural Science) · Question 1 — which function is NOT a power function?

Idea: power function f(x) = k·x^a (variable x in the BASE, constant exponent a; a may be negative or a fraction)
vs exponential b^x (constant base, variable x in the EXPONENT). Option D = (√3)^x is exponential.
Graph (demo): x^(3/2) vs (√3)^x on 0 ≤ x ≤ 6; they meet near x ≈ 2.48 and exactly at x = 3 (both 3^(3/2) ≈ 5.20),
after that the exponential multiplies by √3 ≈ 1.73 each step and runs away ((√3)^6 = 27 vs 6^1.5 ≈ 14.7).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_X = C_VX            # the variable x — blue, everywhere
C_K = C_ACC           # constant exponent / constant base — yellow
C_COEF = C_ACCENT     # coefficient k — violet
C_POW = C_GOOD        # power function — green
C_EXP = "#FB923C"     # exponential — orange

# option formulas split so x / exponent / constants can be coloured and boxed
PARTS = {
    "A": (["f(x)", "=", "x", r"^{-\frac{3}{5}}"], dict(x=2, e=3)),
    "B": (["f(x)", "=", r"\sqrt{2}", r"\,", "x", r"^{\frac{3}{2}}"], dict(k=2, x=4, e=5)),
    "C": (["f(x)", "=", r"\pi", "x", "^{5}"], dict(k=2, x=3, e=4)),
    "D": (["f(x)", "=", r"(\sqrt{3})", "^{x}"], dict(b=2, xe=3)),
}


def opt_formula(letter, size):
    parts, ix = PARTS[letter]
    m = MathTex(*parts, font_size=size)
    if "x" in ix:
        m[ix["x"]].set_color(C_X)
        m[ix["e"]].set_color(C_K)
    if "k" in ix:
        m[ix["k"]].set_color(C_COEF)
    if "b" in ix:
        m[ix["b"]].set_color(C_K)
        m[ix["xe"]].set_color(C_X)
    m.ix = ix
    return m


def tag(text, color, size=28):
    t = lat(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.22, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
    return VGroup(box, t.move_to(box))


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ---------------------------------------------------------------- question card with LaTeX options
    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        f_body, f_opt = round(L["body"] * k), round(L["opt"] * k)
        badge = self.badge(self.BADGE)
        stem = wrap(q["stem"], W, f_body, weight=BOLD)
        self.q_hl = VGroup()
        for line in stem:
            for h in highlight:
                g = find_word(line, h)
                if g is not None:
                    g.set_color(C_BAD)
                    self.q_hl.add(g)
        rows = VGroup()
        for letter, text in q["options"].items():
            lt = lat(letter, f_opt + 6, color=C_ACCENT, weight=BOLD)
            body = VGroup(MathTex(text.strip("$"), font_size=f_opt * 1.9))
            h = max(body.height + 0.36, 0.86)
            box = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.32 if PORTRAIT else 0.42).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        rows.arrange(DOWN, buff=0.12 if PORTRAIT else 0.16)
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        return card

    def beat_countdown(self, c):
        """kit countdown, but in 9:16 the ring sits in the (silent-subtitle) caption band, clear of the card."""
        if not PORTRAIT:
            return super().beat_countdown(c)
        ring = Circle(radius=0.6, color=C_ACCENT, stroke_width=8, fill_color=BG, fill_opacity=0.9)
        ring.move_to(L["cx"] * RIGHT + DOWN * 2.85).set_z_index(20)
        icon = MathTex(r"\|", font_size=56, color=C_ACCENT).move_to(ring).set_z_index(21)
        self.play(GrowFromCenter(ring), FadeIn(icon), run_time=0.3)
        k = len(c.onsets)
        starts = [c.onsets[k - 3 + i] if k >= 3 else c.dur * (0.2 + 0.25 * i) for i in range(3)]
        prev = icon
        for n, st in zip(("3", "2", "1"), starts):
            c.until(st)
            num = lat(n, 60, weight=BOLD).move_to(ring).set_z_index(21)
            self.sfx("tick", -6)
            self.play(FadeOut(prev, scale=1.4), FadeIn(num, scale=0.6), run_time=0.22)
            prev = num
        self.play(FadeOut(VGroup(ring, prev)), run_time=c.left(0.6))

    # ---------------------------------------------------------------- hook: x³ vs 3ˣ
    def beat_hook(self, c):
        fs = 150 if not PORTRAIT else 130
        left = MathTex("x", "^{3}", font_size=fs)
        right = MathTex("3", "^{x}", font_size=fs)
        left[0].set_color(C_X); left[1].set_color(C_K)
        right[0].set_color(C_K); right[1].set_color(C_X)
        if PORTRAIT:
            left.move_to(L["cx"] * RIGHT + UP * 2.6)
            right.move_to(L["cx"] * RIGHT + DOWN * 0.4)
        else:
            left.move_to(LEFT * 3.2 + DOWN * 0.1)
            right.move_to(RIGHT * 3.2 + DOWN * 0.1)
        vs = am("ወይስ", 44, color=DIM).move_to((left.get_center() + right.get_center()) / 2)
        title = am("x የት ነው ያለው?", L["title"] - 6, weight=BOLD)
        title.to_edge(UP, buff=1.95 if PORTRAIT else 0.6).set_x(L["cx"])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Write(left), run_time=c.t(0.25))
        self.play(FadeIn(vs), TransformFromCopy(left[0], right[1], path_arc=-PI / 2),
                  TransformFromCopy(left[1], right[0], path_arc=-PI / 2), run_time=c.t(0.3))
        c.until(c.onset(1, 0.6) - 0.1)
        b1 = SurroundingRectangle(left[0], color=C_X, buff=0.1)
        b2 = SurroundingRectangle(right[1], color=C_X, buff=0.1)
        self.play(Create(b1), Create(b2), run_time=c.t(0.15))
        self.play(Wiggle(title), run_time=c.left(0.7))
        self.hook = VGroup(title, left, right, vs, b1, b2)

    # ---------------------------------------------------------------- trap: option A's exponent
    def beat_trap(self, c):
        A = self.opts[0]
        f = A[2][0]
        u = Underline(f, color=C_ACC, stroke_width=5, buff=0.06)
        q = lat("negative? fraction?", 26, color=C_ACC, weight=BOLD).next_to(f, RIGHT, buff=0.5)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), Create(u), run_time=c.t(0.2))
        self.play(FadeIn(q, shift=LEFT * 0.2), run_time=c.t(0.2))
        c.until(c.onset(2, 0.75) - 0.1)
        big = lat("?", 60, color=C_ACC, weight=BOLD).move_to(A[0].get_right() + LEFT * 0.5)
        self.play(FadeIn(big, scale=0.4), Wiggle(q), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("where does x sit?", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ---------------------------------------------------------------- definition
    def build_def(self, fs=None):
        fs = fs or (110 if not PORTRAIT else 92)
        eq = MathTex("f(x)", "=", "k", r"\cdot", "x", "^{a}", font_size=fs)
        eq[2].set_color(C_COEF); eq[4].set_color(C_X); eq[5].set_color(C_K)
        eq.move_to(L["cx"] * RIGHT + UP * (1.75 if not PORTRAIT else 2.9))
        title = lat("power function", 40, color=C_POW, weight=BOLD).next_to(eq, UP, buff=0.4 if not PORTRAIT else 1.25)
        return eq, title

    def beat_def1(self, c, quick=False):
        eq, title = self.build_def()
        self.play(FadeIn(title, shift=DOWN * 0.2), Write(eq), run_time=c.t(0.3 if not quick else 0.2))
        c.until(c.onset(1, 0.55 if not quick else 0.2) - 0.1)
        lk = am("k ቋሚ", 30, color=C_COEF, weight=BOLD).next_to(eq[2], DOWN, buff=0.7).shift(LEFT * 0.7)
        ak = Arrow(lk.get_top(), eq[2].get_bottom(), buff=0.08, color=C_COEF, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        if PORTRAIT:
            la = am("a ቋሚ", 30, color=C_K, weight=BOLD).next_to(eq[5], UP, buff=0.55).shift(RIGHT * 0.5)
            aa = Arrow(la.get_bottom(), eq[5].get_top(), buff=0.08, color=C_K, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        else:
            la = am("a ቋሚ", 30, color=C_K, weight=BOLD).next_to(eq[5], RIGHT, buff=0.7).shift(UP * 0.35)
            aa = Arrow(la.get_left(), eq[5].get_right(), buff=0.08, color=C_K, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        self.play(FadeIn(lk), GrowArrow(ak), run_time=c.t(0.12))
        self.play(FadeIn(la), GrowArrow(aa), run_time=c.t(0.12))
        self.defn = VGroup(eq, title, lk, ak, la, aa)
        self.def_eq = eq

    def beat_def2(self, c, quick=False):
        eq = self.def_eq
        box = SurroundingRectangle(eq[4], color=C_X, buff=0.1, stroke_width=5)
        lx = am("x = base (ተለዋዋጭ)", 30, color=C_X, weight=BOLD).next_to(eq[4], DOWN, buff=0.7).shift(RIGHT * 0.9)
        ax = Arrow(lx.get_top(), box.get_bottom(), buff=0.05, color=C_X, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        self.play(Create(box), FadeIn(lx), GrowArrow(ax), run_time=c.t(0.2))
        c.until(c.onset(2, 0.45) - 0.1)
        ex = VGroup()
        for e in ("2", "-1", r"\frac{1}{2}", r"-\frac{3}{5}"):
            m = MathTex("x", "^{" + e + "}", font_size=72 if not PORTRAIT else 62)
            m[0].set_color(C_X); m[1].set_color(C_K)
            ex.add(m)
        ex.arrange(RIGHT, buff=0.9 if not PORTRAIT else 0.6, aligned_edge=DOWN)
        ex.move_to(L["cx"] * RIGHT + DOWN * (1.1 if not PORTRAIT else -0.35))
        cap = am("a = negative፣ fraction… ሁሉም power function ናቸው", 28, color=C_K).next_to(ex, DOWN, buff=0.35)
        fit(cap)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in ex], lag_ratio=0.3), run_time=c.t(0.25))
        self.play(FadeIn(cap), Indicate(ex[3], color=C_K), run_time=c.left(0.7))
        self.defn.add(box, lx, ax, ex, cap)

    # ---------------------------------------------------------------- scan the four options
    def build_scan(self):
        fs = 58 if not PORTRAIT else 56
        rows = VGroup()
        for letter in "ABCD":
            lt = lat(letter, 40, color=C_ACCENT, weight=BOLD)
            f = opt_formula(letter, fs)
            row = VGroup(lt, f).arrange(RIGHT, buff=0.4)
            rows.add(row)
        if PORTRAIT:
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(L["cx"] * RIGHT + LEFT * 0.9 + UP * 1.0)
        else:
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(LEFT * 1.6 + DOWN * 0.35)
        self.scan = rows

    def scan_mark(self, i, power=True):
        row = self.scan[i]
        f = row[1]
        if power:
            b = SurroundingRectangle(f[f.ix["x"]], color=C_X, buff=0.07, stroke_width=4)
            t = tag("power ✓", C_POW, 26)
        else:
            b = SurroundingRectangle(f[f.ix["xe"]], color=C_EXP, buff=0.07, stroke_width=5)
            t = tag("exponential", C_EXP, 26)
        t.next_to(f, RIGHT, buff=0.35)
        return b, t

    def beat_scanABC(self, c, quick=False):
        self.build_scan()
        top = self.def_eq
        self.play(FadeOut(VGroup(*[m for m in self.defn if m is not top])),
                  top.animate.scale(0.55).to_edge(UP, buff=0.35 if not PORTRAIT else 1.3).set_x(L["cx"]),
                  run_time=c.t(0.12 if not quick else 0.08))
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in self.scan], lag_ratio=0.2),
                  run_time=c.t(0.18 if not quick else 0.12))
        self.scan_marks = VGroup()
        for i in range(3):
            if not quick:
                c.until(c.t(0.3 + 0.14 * i))
            b, t = self.scan_mark(i, True)
            self.sfx("pop", -14)
            self.play(Create(b), Indicate(self.scan[i][1][self.scan[i][1].ix["e"]], color=C_K), FadeIn(t, scale=0.7),
                      run_time=c.t(0.1 if not quick else 0.06))
            self.scan_marks.add(b, t)
        if not quick:
            self.wait(max(0, c.left(0.3)))

    def beat_scanD(self, c, quick=False):
        if quick:
            self.beat_scanABC(c, quick=True)
        f = self.scan[3][1]
        xe, base = f[f.ix["xe"]], f[f.ix["b"]]
        # x "jumps" up: a ghost x sits on the base line, then flies into the exponent
        ghost = MathTex("x", font_size=f.font_size if hasattr(f, "font_size") else 64, color=C_X).set_opacity(0.6)
        ghost.scale_to_fit_height(xe.height * 1.45).next_to(base, RIGHT, buff=0.08).align_to(base, DOWN)
        self.play(self.scan[3].animate.set_opacity(1), FadeIn(ghost), run_time=c.t(0.08))
        self.play(ghost.animate.move_to(xe).scale(0.7).set_opacity(0), Indicate(xe, color=C_X, scale_factor=1.6),
                  run_time=c.t(0.18))
        b, t = self.scan_mark(3, False)
        bb = SurroundingRectangle(base, color=C_K, buff=0.07, stroke_width=3)
        up = Arrow(b.get_top() + UP * 0.6 + RIGHT * 0.2, b.get_top(), buff=0.05, color=C_EXP, stroke_width=4,
                   max_tip_length_to_length_ratio=0.3)
        c.until(c.onset(2, 0.5) - 0.1)
        self.play(Create(b), GrowArrow(up), Create(bb), run_time=c.t(0.12))
        c.until(c.onset(3, 0.72) - 0.1)
        self.sfx("ding", -12)
        self.play(FadeIn(t, scale=0.6), run_time=c.t(0.1))
        self.play(Circumscribe(self.scan[3], color=C_EXP), run_time=c.left(0.7))
        self.remove(ghost)

    # ---------------------------------------------------------------- graph: x^(3/2) vs (√3)^x
    def beat_graph1(self, c):
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 28, 4], x_length=7.6, y_length=5.0,
                  axis_config=dict(color=DIM, include_tip=False, font_size=24),
                  x_axis_config=dict(numbers_to_include=range(1, 7)),
                  y_axis_config=dict(numbers_to_include=range(4, 29, 8))).move_to(LEFT * 2.6 + UP * 0.35)
        xl = MathTex("x", font_size=34, color=C_X).next_to(ax.x_axis.get_end(), RIGHT, buff=0.15)
        pw = ax.plot(lambda x: x ** 1.5, x_range=[0, 6], color=C_POW, stroke_width=6)
        ex = ax.plot(lambda x: 3 ** (x / 2), x_range=[0, 6], color=C_EXP, stroke_width=6)
        lp = MathTex("x^{3/2}", font_size=40, color=C_POW).next_to(ax.c2p(6, 6 ** 1.5), RIGHT, buff=0.15)
        le = MathTex(r"(\sqrt{3})^{x}", font_size=40, color=C_EXP).next_to(ax.c2p(6, 27), RIGHT, buff=0.15)
        self.play(Create(ax), FadeIn(xl), run_time=c.t(0.2))
        c.until(c.onset(1, 0.35) - 0.1)
        self.play(Create(pw), FadeIn(lp), run_time=c.t(0.25))
        c.until(c.onset(2, 0.65) - 0.1)
        self.play(Create(ex), FadeIn(le), run_time=c.left(0.8))
        self.ax, self.pw, self.ex = ax, pw, ex
        self.graph = VGroup(ax, xl, pw, ex, lp, le)

    def beat_graph2(self, c):
        ax = self.ax
        t = ValueTracker(0.0)
        dp = always_redraw(lambda: Dot(ax.c2p(t.get_value(), t.get_value() ** 1.5), radius=0.09, color=C_POW))
        de = always_redraw(lambda: Dot(ax.c2p(t.get_value(), 3 ** (t.get_value() / 2)), radius=0.09, color=C_EXP))
        vl = always_redraw(lambda: DashedLine(ax.c2p(t.get_value(), 0), ax.c2p(t.get_value(), max(3 ** (t.get_value() / 2), t.get_value() ** 1.5)),
                                              color=DIM, stroke_width=2))

        def readout(lbl_tex, color, fn):
            lbl = MathTex(lbl_tex, font_size=38, color=color)
            num = DecimalNumber(fn(), num_decimal_places=2, font_size=38, color=color)
            num.add_updater(lambda m: m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15))
            num.update()
            return VGroup(lbl, num)
        rx = readout("x =", C_X, lambda: t.get_value())
        rp = readout("x^{3/2} =", C_POW, lambda: t.get_value() ** 1.5)
        re_ = readout(r"(\sqrt{3})^{x} =", C_EXP, lambda: 3 ** (t.get_value() / 2))
        panel = VGroup(rx, rp, re_).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.6 + UP * 1.4)
        for g in (rx, rp, re_):
            g[1].update()
        self.add(vl, dp, de)
        self.play(FadeIn(panel), run_time=c.t(0.08))
        self.play(t.animate.set_value(3), run_time=c.t(0.25), rate_func=smooth)
        meet = Circle(radius=0.22, color=WHITE, stroke_width=3).move_to(ax.c2p(3, 3 ** 1.5))
        self.sfx("ding", -12)
        self.play(Create(meet), run_time=c.t(0.08))
        c.until(c.onset(1, 0.42) - 0.1)
        steps = VGroup()
        self.play(t.animate.set_value(6), run_time=c.t(0.3), rate_func=linear)
        for k in (3, 4, 5):
            a, b = ax.c2p(k, 3 ** (k / 2)), ax.c2p(k + 1, 3 ** ((k + 1) / 2))
            s = MathTex(r"\times\sqrt{3}", font_size=26, color=C_EXP).next_to((a + b) / 2, LEFT, buff=0.3)
            steps.add(s)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in steps], lag_ratio=0.35), run_time=c.left(0.75))
        self.graph.add(panel, meet, steps, dp, de, vl)

    # ---------------------------------------------------------------- what if: x^√3
    def beat_whatif(self, c):
        fs = 120
        l = MathTex("x", r"^{\sqrt{3}}", font_size=fs)
        r = MathTex(r"(\sqrt{3})", "^{x}", font_size=fs)
        l[0].set_color(C_X); l[1].set_color(C_K); r[0].set_color(C_K); r[1].set_color(C_X)
        l.move_to(LEFT * 3.2 + UP * 0.6); r.move_to(RIGHT * 3.2 + UP * 0.6)
        head = am("እስኪ አስቡ…", 44, color=C_ACCENT, weight=BOLD).to_edge(UP, buff=0.6)
        self.play(FadeIn(head), Write(r), run_time=c.t(0.18))
        self.play(TransformFromCopy(r[0], l[1], path_arc=PI / 2), TransformFromCopy(r[1], l[0], path_arc=PI / 2),
                  run_time=c.t(0.25))
        c.until(c.onset(2, 0.55) - 0.1)
        bl = SurroundingRectangle(l[0], color=C_X, buff=0.1)
        tl = tag("power ✓", C_POW, 32).next_to(l, DOWN, buff=0.55)
        tr = tag("exponential", C_EXP, 32).next_to(r, DOWN, buff=0.55)
        self.sfx("sparkle", -10)
        self.play(Create(bl), FadeIn(tl, shift=UP * 0.2), FadeIn(tr, shift=UP * 0.2), run_time=c.left(0.6))


VERDICT = {"A": True, "B": True, "C": True, "D": False}     # True = is a power function


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("NOT",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            box = SurroundingRectangle(self.q_hl, color=C_BAD, buff=0.08, corner_radius=0.08)
            self.play(Create(box), Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.7))
        with self.cue("opts") as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.03 + 0.24 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
                for j in range(i):
                    self.opts[j][0].set_stroke(DIM, width=2.5)
            self.wait(max(0, c.left(0.2)))
            self.opts[3][0].set_stroke(DIM, width=2.5)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("def1") as c:
            self.beat_def1(c)
        with self.cue("def2") as c:
            self.beat_def2(c)
        with self.cue("scanABC") as c:
            self.beat_scanABC(c)
        with self.cue("scanD") as c:
            self.beat_scanD(c)
        with self.cue("graph1") as c:
            self.clear(c.t(0.08))
            self.beat_graph1(c)
        with self.cue("graph2") as c:
            self.beat_graph2(c)
        with self.cue("whatif") as c:
            self.clear(c.t(0.08))
            self.beat_whatif(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            for k in range(3):
                c.until(c.t(0.05 + 0.12 * k))
                self.play(Indicate(marks[k], scale_factor=1.4), self.opts[k][2].animate.set_color(C_POW), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                am("x ታች (base)  →  power function", 38, color=C_POW, weight=BOLD),
                am("x ላይ (exponent)  →  exponential", 38, color=C_EXP, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ጥያቄ 2 · derivative")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("NOT",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=c.t(0.12))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.3), run_time=c.left(0.8))
        with self.cue("tt_pause", subtitle=False) as c:
            self.beat_countdown(c)
        with self.cue("tt_def") as c:
            self.clear(0.3)
            self.beat_def1(c, quick=True)
            box = SurroundingRectangle(self.def_eq[4], color=C_X, buff=0.1, stroke_width=5)
            lx = am("x = base", 30, color=C_X, weight=BOLD).next_to(self.def_eq[4], DOWN, buff=0.7).shift(RIGHT * 0.7)
            self.play(Create(box), FadeIn(lx), run_time=c.t(0.12))
            ex = MathTex("x", r"^{-\frac{3}{5}}", font_size=80).move_to(L["cx"] * RIGHT + UP * 0.2)
            ex[0].set_color(C_X); ex[1].set_color(C_K)
            ok = tag("power ✓", C_POW, 28).next_to(ex, RIGHT, buff=0.4)
            c.until(c.onset(3, 0.7) - 0.1)
            self.play(FadeIn(ex), FadeIn(ok), run_time=c.left(0.6))
            self.defn.add(box, lx, ex, ok)
        with self.cue("tt_scanD") as c:
            self.beat_scanD(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT)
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
