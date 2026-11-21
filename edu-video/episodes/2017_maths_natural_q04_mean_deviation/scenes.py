"""2017 E.C. Maths (Natural) · Question 4 — coefficient of mean deviation about the median of
1, 3, 7, 9, 11, 13, 18, 28 = MD / median = 6.25 / 10 = 5/8 (answer C).

What the animation shows:
    * hook: the 8 values pop onto a number line; a fraction keeps flipping 5/8 <-> 8/5 with a "?" (no answer shown).
    * trap: on the exam card, options B and C are the same two numbers flipped (curved swap arrows).
    * median: two "middle walkers" step in from both ends, one data point at a time (1|28, 3|18, 7|13 are crossed
      off) and meet between 9 and 11; (9 + 11) / 2 = 10 plants a yellow median flag at 10.
    * distances: each dot rises to its own lane and shoots a coloured bar to the flag, with a live length
      (9, 7, 3, 1, 1, 3, 8, 18).
    * the bars slide down and stack end-to-end into one bar; a live Σ counts up to 50.
    * "÷ 8": 7 dividers cut it into 8 equal green pieces of 6.25 = the mean deviation (MD).
    * coefficient = MD / median: green 6.25 over yellow 10; ratio bars cut into 1.25-blocks -> 5 blocks over 8 blocks,
      = 0.625 = 5/8.
    * trap B: the same fraction flipped upside down (numerator and denominator swap on arcs) -> 10 / 6.25 = 1.6 = 8/5.
Colour code: median -> yellow · distances -> one hue per data point · MD (equal share) -> green · wrong -> red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

DATA = [1, 3, 7, 9, 11, 13, 18, 28]
MED = 10
DIST = [abs(x - MED) for x in DATA]          # 9 7 3 1 1 3 8 18 -> 50
C_MED = C_ACC                                # median -> yellow
C_MD = "#4ADE80"                             # mean deviation (equal share) -> green
C_WALK = "#E2E8F0"
PAL = ["#38BDF8", "#60A5FA", "#818CF8", "#C084FC", "#F472B6", "#FB7185", "#FB923C", "#F97316"]
NUM_WORDS = ["ዘጠኝ", "ሰባት", "ሶስት", "አንድ", "አንድ", "ሶስት", "ስምንት", "አስራ ስምንት"]

_vs.SUB_COLOURS += [(r"\bmedian\b", C_MED), (r"mean deviation|\bMD\b", C_MD)]

VERDICT = {"A": False, "B": False, "C": True, "D": False}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------ layout
if PORTRAIT:
    G = dict(x0=-3.4, W=6.2, y_nl=0.25, lane0=0.75, dl=0.36, bar_h=0.16, r=0.085, lab=19, num=20,
             y_stack=-1.05, sW=6.0, sh=0.3, head=(L["cx"], 4.45), head_size=40)
else:
    G = dict(x0=-6.0, W=12.0, y_nl=-0.55, lane0=-0.1, dl=0.33, bar_h=0.17, r=0.11, lab=26, num=22,
             y_stack=-1.65, sW=12.0, sh=0.32, head=(0.0, 3.15), head_size=46)
U = G["W"] / 30.0                 # number line: 0..30
S = G["sW"] / 50.0                # stacked bar: 0..50


def P(v, y=None):
    return np.array([G["x0"] + U * v, G["y_nl"] if y is None else y, 0.0])


def lane_y(i):
    return G["lane0"] + G["dl"] * i


def number_line():
    ln = Line(P(-0.6), P(30.6), stroke_color=DIM, stroke_width=3)
    ticks = VGroup(*[Line(P(v) + DOWN * 0.07, P(v) + UP * 0.07, stroke_color=DIM, stroke_width=2) for v in range(0, 31, 5)])
    return VGroup(ln, ticks)


def data_dots():
    dots = VGroup(*[Dot(P(v), radius=G["r"], color=PAL[i]).set_z_index(6) for i, v in enumerate(DATA)])
    labs = VGroup(*[lat(str(v), G["lab"], color=INK, weight=BOLD).next_to(P(v), DOWN, buff=0.2) for v in DATA])
    return dots, labs


def frac(num, den, cn, cd, size=64):
    """a fraction as three separate mobjects (numerator, bar, denominator) so it can be flipped."""
    n = mtx(num, cn, size)
    d = mtx(den, cd, size)
    w = max(n.width, d.width) + 0.25
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=5, color=INK)
    n.next_to(bar, UP, buff=0.14)
    d.next_to(bar, DOWN, buff=0.14)
    g = VGroup(n, bar, d)
    g.n, g.bar, g.d = n, bar, d
    return g


def flip(g, path=PI * 0.9):
    """animations that swap numerator and denominator on arcs (the fraction turned upside down)."""
    pn, pd = g.n.get_center().copy(), g.d.get_center().copy()
    return [g.n.animate(path_arc=path).move_to(pd), g.d.animate(path_arc=path).move_to(pn)]


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def at_seq(self, c, words, after="", early=0.08):
        """times of `words` said one after another (repeated words such as 'አንድ … አንድ' get their own times)."""
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(after) + len(after) if after and after in tts else 0
        out = []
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

    def header(self, mob, rt=0.4):
        mob.move_to([*G["head"], 0])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        nl = number_line()
        dots, labs = data_dots()
        self.add(nl)
        self.play(Create(nl), run_time=0.4)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(d, scale=2.5), FadeIn(l, shift=UP * 0.15))
                                for d, l in zip(dots, labs)], lag_ratio=0.25), run_time=max(1.0, c.t(0.25)))
        self.sfx("pop", -12)
        f = frac("5", "8", C_MD, C_MED, 170 if not PORTRAIT else 150)
        q = lat("?", 120, color=C_BAD, weight=BOLD)
        g = VGroup(f, q).arrange(RIGHT, buff=0.5)
        g.move_to([L["cx"], 2.9, 0] if PORTRAIT else [0, 1.7, 0])
        c.until(self.at(c, "መልሱ"))
        self.play(FadeIn(f, scale=0.6), run_time=0.4)
        self.play(FadeIn(q, scale=0.4), run_time=0.3)
        k = 0
        while c.left() > 1.2:
            self.sfx("whoosh", -16)
            self.play(*flip(f), Wiggle(q, scale_value=1.2), run_time=0.7)
            self.wait(0.15)
            k += 1
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(nl, dots, labs, f, q)

    # ------------------------------------------------------------------ question
    def enlarge_opts(self):
        """inline \\frac options come out tiny: grow each option's maths to most of its row height."""
        for row in self.opts:
            b = row[2]
            left = b.get_left()
            b.scale_to_fit_height(row[0].height * 0.74)
            b.move_to(left, aligned_edge=LEFT).set_y(row[0].get_y())

    def color_stem(self):
        self.enlarge_opts()
        for g in self.q_hl:
            g.set_color(C_MED)
        for line in self.q_stem:
            g = find_word(line, "mean deviation")
            if g is not None:
                g.set_color(C_MD)

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.3), run_time=0.35)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        b, cc = self.opts[1], self.opts[2]
        self.play(self.opts[0].animate.set_opacity(0.35), self.opts[3].animate.set_opacity(0.35),
                  b[0].animate.set_stroke(C_BAD, width=4), cc[0].animate.set_stroke(C_BAD, width=4), run_time=c.t(0.08))
        arr1 = CurvedDoubleArrow(b[2].get_right() + RIGHT * 0.2, cc[2].get_right() + RIGHT * 0.2, angle=-PI * 0.85,
                                 color=C_BAD, stroke_width=5, tip_length=0.18).set_z_index(12)
        tag = self.row_chip(1, [mtx(r"B \leftrightarrow C", C_BAD, 36), am("ተገልብጠዋል", 26, color=C_BAD, weight=BOLD)])
        self.sfx("whoosh", -12)
        self.play(Create(arr1), run_time=0.5)
        self.play(FadeIn(tag, shift=LEFT * 0.2), Wiggle(VGroup(b[2], cc[2]), scale_value=1.25), run_time=0.8)
        c.until(self.at(c, "ብዙዎች"))
        self.sfx("pop", -10)
        self.play(Indicate(b, color=C_BAD, scale_factor=1.04), run_time=0.6)
        c.until(self.at(c, "ወደ ላይ"))
        q = lat("?", 54, color=C_ACC, weight=BOLD).next_to(arr1, RIGHT, buff=0.2).set_z_index(12)
        self.play(FadeIn(q, scale=0.4), Indicate(VGroup(b[2], cc[2]), color=C_ACC), run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.trap_marks = VGroup(arr1, tag, q)

    # ------------------------------------------------------------------ the number line and the median walkers
    def show_line(self, rt):
        self.nl = number_line()
        self.dots, self.labs = data_dots()
        self.play(Create(self.nl), run_time=rt * 0.3)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(d, scale=2.5), FadeIn(l, shift=UP * 0.15))
                                for d, l in zip(self.dots, self.labs)], lag_ratio=0.3), run_time=rt * 0.7)

    def beat_dots(self, c):
        self.header(am("8 ቁጥሮች — በቅደም ተከተል", G["head_size"], weight=BOLD), rt=c.t(0.08))
        self.sfx("pop", -12)
        self.show_line(max(1.5, self.at(c, "ቀድሞውኑ") - c.elapsed))
        arr = Arrow(P(0, G["y_nl"] - 0.85), P(30, G["y_nl"] - 0.85), buff=0, color=DIM, stroke_width=4,
                    max_tip_length_to_length_ratio=0.03)
        small = lat("small → large", 22, color=DIM).next_to(arr, DOWN, buff=0.08)
        self.play(GrowArrow(arr), FadeIn(small), run_time=max(0.4, c.left(0.5)))
        self.order_hint = VGroup(arr, small)
        self.wait(max(1 / 30, c.left(0.5)))

    def walkers(self):
        def walker(col):
            tri = Triangle(fill_color=col, fill_opacity=1, stroke_width=0).scale(0.16 if PORTRAIT else 0.2).rotate(PI)
            head = Dot(radius=0.09 if PORTRAIT else 0.11, color=col).next_to(tri, UP, buff=0.04)
            return VGroup(tri, head).set_z_index(8)
        wl, wr = walker(C_WALK), walker(C_WALK)
        off = UP * (0.42 if PORTRAIT else 0.5)
        wl.move_to(P(DATA[0]) + off)
        wr.move_to(P(DATA[7]) + off)
        return wl, wr, off

    def beat_walk(self, c, t_in, t_steps_end, t_meet, rt_scale=1.0):
        if hasattr(self, "order_hint"):
            self.drop(self.order_hint, rt=0.25)
        c.until(t_in)
        wl, wr, off = self.walkers()
        self.sfx("pop", -12)
        self.play(FadeIn(wl, shift=DOWN * 0.3), FadeIn(wr, shift=DOWN * 0.3), run_time=0.35)
        steps = 3
        dt = max(0.45, (t_steps_end - c.elapsed) / steps)
        crossed = VGroup()
        for k in range(1, steps + 1):
            gone = VGroup(self.dots[k - 1], self.labs[k - 1], self.dots[8 - k], self.labs[8 - k])
            self.sfx("tick", -14)
            self.play(wl.animate.move_to(P(DATA[k]) + off), wr.animate.move_to(P(DATA[7 - k]) + off),
                      gone.animate.set_opacity(0.25), run_time=dt * 0.8, rate_func=smooth)
            crossed.add(gone)
            self.wait(dt * 0.2)
        c.until(t_meet)
        br = BraceBetweenPoints(P(9, G["y_nl"] + 0.95), P(11, G["y_nl"] + 0.95), direction=UP, color=C_MED)
        self.sfx("ding", -12)
        self.play(Indicate(VGroup(self.dots[3], self.dots[4]), color=C_MED, scale_factor=1.6), FadeIn(br),
                  wl.animate.shift(RIGHT * 0.06), wr.animate.shift(LEFT * 0.06), run_time=max(0.4, min(0.8, c.left(0.6))))
        self.walk_objs = VGroup(wl, wr, br)

    def beat_median(self, c, short=False):
        wl, wr, br = self.walk_objs
        eq = mtx(r"\frac{9+11}{2} = 10", C_MED, 50 if not PORTRAIT else 44)
        eq.next_to(br, UP, buff=0.15)
        if not short:
            c.until(self.at(c, "ዘጠኝና"))
            self.play(Write(eq), run_time=1.0)
            c.until(self.at(c, "አማካያቸው"))
        top = lane_y(7) + 0.45
        pole = Line(P(MED), P(MED, top), color=C_MED, stroke_width=5).set_z_index(4)
        flagc = Polygon(P(MED, top), P(MED, top - 0.36), P(MED, top - 0.18) + RIGHT * 0.5,
                        fill_color=C_MED, fill_opacity=1, stroke_width=0).set_z_index(5)
        ftxt = VGroup(lat("median", 24, color=C_MED, weight=BOLD), mtx("= 10", C_MED, 34)).arrange(RIGHT, buff=0.1)
        ftxt.next_to(flagc, RIGHT, buff=0.12)
        self.sfx("pop", -8)
        extra = [] if short else [FadeOut(eq)]
        self.play(*extra, self.dots.animate.set_opacity(1), self.labs.animate.set_opacity(1),
                  FadeOut(wl), FadeOut(wr), FadeOut(br), run_time=0.35)
        self.play(Create(pole), run_time=0.45)
        self.play(FadeIn(flagc, scale=0.3), FadeIn(ftxt, shift=LEFT * 0.2), Flash(P(MED), color=C_MED), run_time=0.45)
        self.remove(wl, wr, br)
        self.flag = VGroup(pole, flagc, ftxt)
        if not short:
            self.header(VGroup(lat("median", G["head_size"], color=C_MED, weight=BOLD),
                               mtx("= 10", C_MED, G["head_size"] + 8)).arrange(RIGHT, buff=0.2), rt=0.4)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ distance bars
    def grow_bar(self, i, rt):
        v, d, y = DATA[i], DIST[i], lane_y(i)
        T = ValueTracker(0.0)
        sgn = 1 if v < MED else -1
        riser = DashedLine(P(v), P(v, y), color=PAL[i], stroke_width=2, dash_length=0.06, stroke_opacity=0.7)

        def bar():
            ln = max(1e-3, T.get_value()) * U
            return Rectangle(width=ln, height=G["bar_h"], fill_color=PAL[i], fill_opacity=1, stroke_width=0
                             ).move_to(P(v, y) + RIGHT * sgn * ln / 2).set_z_index(3)
        b = always_redraw(bar)
        num = self.readout("", T, "", decimals=0, color=PAL[i], size=G["num"])
        num.add_updater(lambda m: m.next_to(P(v, y) + RIGHT * sgn * T.get_value() * U / 2, UP, buff=0.04))
        num.update()
        self.add(riser, b, num)
        self.play(T.animate.set_value(d), run_time=rt, rate_func=smooth)
        b.clear_updaters()
        num.suspend_updating()
        static = Rectangle(width=d * U, height=G["bar_h"], fill_color=PAL[i], fill_opacity=1, stroke_width=0
                           ).move_to(P(v, y) + RIGHT * sgn * d * U / 2).set_z_index(3)
        lab = lat(str(d), G["num"], color=PAL[i], weight=BOLD).next_to(static, UP, buff=0.04).set_z_index(20)
        self.remove(b, num)
        self.add(static, lab)
        return riser, static, lab

    def beat_bars(self, c, times, rt=0.55):
        self.bars, self.blabs, self.risers = VGroup(), VGroup(), VGroup()
        for i, t in enumerate(times):
            c.until(t)
            self.sfx("whoosh", -18)
            r, b, l = self.grow_bar(i, rt)
            self.bars.add(b)
            self.blabs.add(l)
            self.risers.add(r)

    def beat_stack(self, c, t_sum, per=0.32):
        backdrop = VGroup(self.nl, self.dots, self.labs, self.risers, self.flag)
        self.play(backdrop.animate.set_opacity(0.3), run_time=0.3)
        Sg = ValueTracker(0.0)
        hs = G["head_size"] + 8
        sig = VGroup(mtx(r"\Sigma\,|x-10| =", INK, hs), self.readout("", Sg, "", decimals=0, color=C_ACC, size=hs)
                     ).arrange(RIGHT, buff=0.15)
        self.header(sig, rt=0.3)
        x = G["x0"]
        for i in range(8):
            d = DIST[i]
            tgt = Rectangle(width=d * S, height=G["sh"], fill_color=PAL[i], fill_opacity=1, stroke_color=BG, stroke_width=1.5
                            ).move_to([x + d * S / 2, G["y_stack"], 0]).set_z_index(3)
            side = UP if i % 2 == 0 else DOWN
            lt = lat(str(d), G["num"], color=PAL[i], weight=BOLD).next_to(tgt, side, buff=0.06).set_z_index(20)
            self.play(Transform(self.bars[i], tgt), Transform(self.blabs[i], lt), Sg.animate.increment_value(d),
                      run_time=per, rate_func=smooth)
            x += d * S
        c.until(t_sum)
        br = Brace(VGroup(*self.bars), DOWN, buff=0.32, color=INK)
        fifty = mtx("50", INK, 36).next_to(br, DOWN, buff=0.06)
        self.sfx("ding", -12)
        self.play(FadeIn(br), FadeIn(fifty, shift=UP * 0.1), Indicate(sig, color=C_ACC), run_time=0.5)
        self.sum_objs = VGroup(sig, br, fifty)

    def beat_split(self, c, t_cut, t_md, short=False):
        sig, br, fifty = self.sum_objs
        x0, y = G["x0"], G["y_stack"]
        p = 50 / 8
        sp = 0.55 if short else 1.0
        c.until(t_cut)
        div = mtx(r"\div\,8", C_MD, 44).next_to([x0 + G["sW"], y, 0], RIGHT, buff=0.2)
        if PORTRAIT:
            div.next_to(fifty, RIGHT, buff=0.4)
        self.sfx("pop", -10)
        self.play(FadeIn(div, scale=1.6), FadeOut(self.blabs), run_time=0.35 * sp)
        cuts = VGroup(*[Line([x0 + k * p * S, y + G["sh"] / 2 + 0.12, 0], [x0 + k * p * S, y - G["sh"] / 2 - 0.12, 0],
                             color=WHITE, stroke_width=4).set_z_index(6) for k in range(1, 8)])
        self.sfx("tick", -10)
        self.play(LaggedStart(*[GrowFromEdge(l, UP) for l in cuts], lag_ratio=0.15), run_time=0.8 * sp)
        pieces = VGroup(*[Rectangle(width=p * S, height=G["sh"], fill_color=C_MD if k % 2 == 0 else "#16A34A", fill_opacity=1,
                                    stroke_width=0).move_to([x0 + (k + 0.5) * p * S, y, 0]).set_z_index(4) for k in range(8)])
        plabs = VGroup(*[mtx("6.25", C_MD, 32 if not PORTRAIT else 21).next_to(pc, UP, buff=0.08) for pc in pieces])
        self.play(LaggedStart(*[FadeIn(pc) for pc in pieces], lag_ratio=0.12), run_time=0.8 * sp)
        self.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.1) for l in plabs], lag_ratio=0.1), run_time=0.6 * sp)
        c.until(t_md)
        md = VGroup(mtx(r"50 \div 8 = 6.25", C_MD, G["head_size"] + 6), lat("= MD", G["head_size"], color=C_MD, weight=BOLD)
                    ).arrange(RIGHT, buff=0.2)
        box = SurroundingRectangle(pieces[0], color=WHITE, buff=0.05, stroke_width=4).set_z_index(7)
        self.sfx("ding", -10)
        self.header(md, rt=0.45 * sp)
        self.play(Create(box), Indicate(plabs[0], color=WHITE, scale_factor=1.4), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ coefficient = MD / median
    def coef_layout(self):
        if PORTRAIT:
            return dict(f=[L["cx"] + 0.9, 3.0, 0], bars_x=-3.0, by=(1.25, 0.55), k=0.45, res=[L["cx"], -0.45, 0])
        return dict(f=[-2.6, 1.3, 0], bars_x=0.0, by=(1.75, 0.95), k=0.5, res=[-3.0, -1.15, 0])

    def beat_coef(self, c):
        lay = self.coef_layout()
        f = frac("6.25", "10", C_MD, C_MED, 76).move_to(lay["f"])
        word = VGroup(lat("coefficient", 30, color=INK, weight=BOLD), mtx("=", INK, 50)).arrange(RIGHT, buff=0.15)
        word.next_to(f, LEFT, buff=0.25)
        tn = lat("MD", 26, color=C_MD, weight=BOLD).next_to(f.n, RIGHT, buff=0.3)
        td = lat("median", 26, color=C_MED, weight=BOLD).next_to(f.d, RIGHT, buff=0.3)
        self.header(am("ላይ MD፣ ታች median", G["head_size"], weight=BOLD), rt=c.t(0.08))
        self.play(FadeIn(word, shift=RIGHT * 0.2), GrowFromCenter(f.bar), run_time=0.5)
        # ratio bars grow with their numbers
        k, x = lay["k"], lay["bars_x"]
        gb = Rectangle(width=6.25 * k, height=0.42, fill_color=C_MD, fill_opacity=1, stroke_width=0)
        yb = Rectangle(width=10 * k, height=0.42, fill_color=C_MED, fill_opacity=1, stroke_width=0)
        gb.move_to([x + 6.25 * k / 2, lay["by"][0], 0])
        yb.move_to([x + 10 * k / 2, lay["by"][1], 0])
        c.until(self.at(c, "ላይ"))
        self.sfx("pop", -10)
        self.play(FadeIn(f.n, shift=DOWN * 0.4), FadeIn(tn), GrowFromEdge(gb, LEFT), run_time=0.5)
        c.until(self.at(c, "ታች"))
        self.sfx("pop", -10)
        self.play(FadeIn(f.d, shift=UP * 0.4), FadeIn(td), GrowFromEdge(yb, LEFT), run_time=max(0.3, min(0.5, c.left(0.7))))
        self.fr = VGroup(word, f, tn, td)
        self.f = f
        self.rbars = VGroup(gb, yb)
        self.wait(max(1 / 30, c.left(0.5)))

    def blocks(self):
        lay = self.coef_layout()
        k, x = lay["k"], lay["bars_x"]
        gb, yb = self.rbars
        lines = VGroup()
        for n, bar in ((5, gb), (8, yb)):
            for j in range(1, n):
                xx = x + j * 1.25 * k
                lines.add(Line([xx, bar.get_top()[1], 0], [xx, bar.get_bottom()[1], 0], color=BG, stroke_width=4))
        c5 = mtx(r"5 \times 1.25", C_MD, 30).next_to(gb, RIGHT, buff=0.2)
        c8 = mtx(r"8 \times 1.25", C_MED, 30).next_to(yb, RIGHT, buff=0.2)
        return lines, c5, c8

    def beat_simplify(self, c):
        lay = self.coef_layout()
        lines, c5, c8 = self.blocks()
        self.sfx("tick", -12)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.08), run_time=min(1.2, c.t(0.18)))
        self.play(FadeIn(c5, shift=LEFT * 0.2), FadeIn(c8, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ዜሮ"))
        r1 = mtx(r"= 0.625", INK, 60)
        r2 = mtx(r"= \frac{5}{8}", INK, 70)
        r2[0][1].set_color(C_MD)
        r2[0][3].set_color(C_MED)
        res = VGroup(r1, r2).arrange(RIGHT, buff=0.35).move_to(lay["res"])
        self.play(Write(r1), run_time=0.7)
        c.until(self.at(c, "አምስት ስምንተኛ"))
        self.sfx("ding", -8)
        self.play(Write(r2), Indicate(c5, color=C_MD), Indicate(c8, color=C_MED), run_time=0.8)
        box = SurroundingRectangle(r2, color=C_GOOD, buff=0.15, corner_radius=0.12, stroke_width=4)
        self.play(Create(box), Flash(r2, color=C_GOOD, line_length=0.3), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.res = VGroup(res, box)
        self.blk = VGroup(lines, c5, c8)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_flip(self, c, short=False):
        """the trap: the same fraction turned upside down = median ÷ MD = 8/5."""
        if PORTRAIT:
            pos = [L["cx"] - 1.6, -0.5, 0]
        else:
            pos = [3.0, 0.6, 0]
        drop = [self.rbars, self.blk] if hasattr(self, "blk") else [self.rbars]
        self.drop(*drop, rt=0.3)
        g = frac("6.25", "10", C_MD, C_MED, 76).move_to(self.f).set_z_index(5)
        self.add(g)
        if not short:
            c.until(self.at(c, "ክፍልፋዩን"))
        self.play(g.animate.move_to(pos), self.fr.animate.set_opacity(0.45), self.res[0].animate.set_opacity(0.45),
                  self.res[1].animate.set_stroke(opacity=0.45), run_time=0.5)
        self.sfx("whoosh", -10)
        self.play(*flip(g), run_time=0.9)
        self.play(g.bar.animate.set_color(C_BAD), run_time=0.2)
        r = mtx(r"= 1.6 = \frac{8}{5}", C_BAD, 60).next_to(g, RIGHT, buff=0.3)
        lab = VGroup(lat("median ÷ MD", 28, color=C_BAD, weight=BOLD), x_mark(r=0.22), lat("B", 34, color=C_BAD, weight=BOLD)
                     ).arrange(RIGHT, buff=0.18)
        lab.next_to(VGroup(g, r), DOWN, buff=0.35)
        if PORTRAIT:
            lab.set_x(L["cx"])
        if not short:
            c.until(self.at(c, "ስምንት አምስተኛ"))
        else:
            c.until(self.at(c, "ወጥመዱ"))
        self.sfx("pop", -8)
        self.play(Write(r), run_time=0.6)
        self.play(FadeIn(lab, scale=1.3), Wiggle(g), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        f = VGroup(lat("coefficient", 36, color=INK, weight=BOLD), mtx("=", INK, 54),
                   frac(r"\text{MD}", r"\text{median}", C_MD, C_MED, 50)).arrange(RIGHT, buff=0.2)
        ineq = MathTex("6.25", "<", "10", font_size=50, color=INK)
        ineq[0].set_color(C_MD)
        ineq[2].set_color(C_MED)
        l2 = VGroup(ineq, mtx(r"\Rightarrow", INK, 46), am("መልሱ < 1", 36, color=C_GOOD, weight=BOLD)
                    ).arrange(RIGHT, buff=0.25)
        l2s = am("MD ላይ፣ median ታች", 36, color=INK, weight=BOLD)
        rows = [f, l2s] if short else [f, l2]
        content = VGroup(head, *rows).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.play(FadeIn(rows[0], shift=UP * 0.2), run_time=0.6)
        c.until(self.at(c, "እዚህ" if not short else "ሚን"))
        self.sfx("ding", -12)
        self.play(FadeIn(rows[1], shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(rows[1], color=C_GOOD), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [lat("median ÷ MD", s, color=INK, weight=BOLD), am("— ተገልብጧል", s, color=INK)],
            "A": [am("ከምንም ስሌት አይመጣም", s, color=INK)],
            "D": [lat("mean:", s, color=INK, weight=BOLD), mtx(r"6.31 \div 11.25 \approx 0.56", INK, s + 8)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("median",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_MED, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("dots") as c:
            self.clear(c.t(0.05))
            self.beat_dots(c)
        with self.cue("walkers") as c:
            self.header(am("median = መሃሉ", G["head_size"], weight=BOLD), rt=0.35)
            self.beat_walk(c, self.at(c, "ሁለት ተጓዦች"), self.at(c, "በዘጠኝና"), self.at(c, "ይገናኛሉ"))
        with self.cue("median") as c:
            self.beat_median(c)
        with self.cue("bars") as c:
            self.header(mtx(r"|x - 10| = ?", INK, G["head_size"] + 8), rt=c.t(0.06))
            self.beat_bars(c, self.at_seq(c, NUM_WORDS, after="?"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("stack") as c:
            self.beat_stack(c, self.at(c, "ሃምሳ"))
        with self.cue("split") as c:
            self.beat_split(c, self.at(c, "ለስምንት"), self.at(c, "ይህ ሚን"))
        with self.cue("coef") as c:
            self.clear(c.t(0.05))
            self.beat_coef(c)
        with self.cue("simplify") as c:
            self.beat_simplify(c)
        with self.cue("flip") as c:
            self.header(am("B ከየት መጣ?", G["head_size"], weight=BOLD, color=C_BAD), rt=0.35)
            self.beat_flip(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for row in self.opts:   # undo the trap's dimming / red outlines
                row.set_opacity(1)
                row[0].set_stroke(DIM, width=2.5)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["median = (9 + 11) ÷ 2 = 10",
                                "MD = 50 ÷ 8 = 6.25",
                                "coefficient = 6.25 ÷ 10 = 5/8"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "irrational number · ኢ-ምክንያታዊ ቁጥር")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("median",))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_MED, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_median") as c:
            self.clear(0.25)
            self.show_line(1.0)
            self.beat_walk(c, self.at(c, "ሁለት"), self.at(c, "ዘጠኝና"), self.at(c, "ዘጠኝና") + 0.3)
            c.until(self.at(c, "ሚዲያኑ"))
            self.beat_median(c, short=True)
        with self.cue("tt_bars") as c:
            n = len(DATA)
            t_end = self.at(c, "ሃምሳ") - 1.2
            self.beat_bars(c, [0.05 + k * max(0.2, (t_end - 0.05) / n) for k in range(n)], rt=0.22)
            self.beat_stack(c, self.at(c, "ሃምሳ"), per=0.11)
            self.beat_split(c, self.at(c, "ለስምንት"), self.at(c, "ስድስት"), short=True)
        with self.cue("tt_coef") as c:
            self.clear(c.t(0.04))
            lay = self.coef_layout()
            f = frac("6.25", "10", C_MD, C_MED, 76).move_to(lay["f"])
            word = VGroup(lat("coefficient", 30, color=INK, weight=BOLD), mtx("=", INK, 50)).arrange(RIGHT, buff=0.15)
            word.next_to(f, LEFT, buff=0.25)
            r2 = mtx(r"= \frac{5}{8}", INK, 70).next_to(f, DOWN, buff=0.5).set_x(L["cx"])
            r2[0][1].set_color(C_MD)
            r2[0][3].set_color(C_MED)
            box = SurroundingRectangle(r2, color=C_GOOD, buff=0.15, corner_radius=0.12, stroke_width=4)
            self.play(FadeIn(word), FadeIn(f), run_time=0.5)
            c.until(self.at(c, "አምስት"))
            self.sfx("ding", -8)
            self.play(Write(r2), Create(box), run_time=0.7)
            self.fr, self.f, self.rbars, self.res = VGroup(word, f), f, VGroup(), VGroup(r2, box)
            c.until(self.at(c, "ከገለበጣችሁት"))
            self.beat_flip(c, short=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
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
