"""2017 E.C. Economics · Question 1 — which one is a determinant of aggregate demand?

Answer A (availability of credit): AD = C + I + G + (X − M) is total SPENDING; easier credit raises C and I,
so AD shifts right. Input costs, technology and productivity change the cost of PRODUCING, so they shift AS.

Demo diagram (straight-line AD / SRAS, numbers chosen for the animation, shown as index = 100 at the start):
    AD:  P = 9.5 − 0.8·(Y − sD)        AS:  P = 1 + 0.8·(Y − sS)
    E:   Y* = 5.3125 + 0.5·(sD + sS),  P* from AD
    credit eases  : sD 0 → 2           → Y 100 → 119, P 100 → 115
    input cost ↑  : sS 0 → −2 (AS left)   (with AD at sD = 2) → Y 100, P 130
    tech / prod ↑ : sS → +2 (AS right)                       → Y 138, P 100
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # demand side / spending — blue, everywhere
C_S = "#FB923C"       # supply side / production costs — orange, everywhere
C_E = C_ACC           # equilibrium point — yellow
CHIP = {"A": "Credit", "B": "Input costs", "C": "Technology", "D": "Productivity"}   # short labels for the sorting chips
X0, P0 = 5.3125, 5.25  # equilibrium at sD = sS = 0 (index base 100)

if PORTRAIT:
    M = dict(ax_c=np.array([-0.3, 2.95, 0]), ax_w=5.4, ax_h=3.0, read_y=5.05, read_x=-0.3, font=24,
             eq_c=np.array([-0.3, 0.8, 0]), eq_f=40,
             cols=(-1.95, 1.35), col_w=3.1, b_top=0.4, slot0=-0.72, slot_dy=0.56, chip_h=0.48, chip_f=24, b_bot=-2.2)
else:
    M = dict(ax_c=np.array([-3.55, 0.0, 0]), ax_w=5.8, ax_h=4.4, read_y=2.95, read_x=-3.55, font=28,
             eq_c=np.array([3.6, 3.2, 0]), eq_f=50,
             cols=(2.05, 5.15), col_w=2.95, b_top=2.35, slot0=0.95, slot_dy=0.8, chip_h=0.64, chip_f=28, b_bot=-1.45)


# ------------------------------------------------------------------ geometry of the demo curves
def clip_line(f, inv, lo=0.2, hi=9.8, ylo=0.6, yhi=9.4):
    """end points (x, y) of a straight curve y=f(x) inside the plot box."""
    xs = sorted([lo, hi, inv(ylo), inv(yhi)])
    pts = [(x, f(x)) for x in xs if lo - 1e-6 <= x <= hi + 1e-6 and ylo - 1e-6 <= f(x) <= yhi + 1e-6]
    return pts[0], pts[-1]


def ad_f(s):
    return (lambda x: 9.5 - 0.8 * (x - s)), (lambda y: s + (9.5 - y) / 0.8)


def as_f(s):
    return (lambda x: 1 + 0.8 * (x - s)), (lambda y: s + (y - 1) / 0.8)


def equil(sd, ss):
    x = X0 + 0.5 * (sd + ss)
    return x, ad_f(sd)[0](x)


# ------------------------------------------------------------------ small icons
def credit_card(s=1.0):
    card = RoundedRectangle(corner_radius=0.14, width=1.7, height=1.08, fill_color="#E5E7EB", fill_opacity=1,
                            stroke_color=WHITE, stroke_width=3)
    stripe = Rectangle(width=1.7, height=0.2, fill_color="#334155", fill_opacity=1, stroke_width=0).move_to(card).shift(UP * 0.22)
    chip = RoundedRectangle(corner_radius=0.04, width=0.32, height=0.24, fill_color=C_ACC, fill_opacity=1,
                            stroke_width=0).move_to(card.get_corner(DL) + RIGHT * 0.36 + UP * 0.3)
    num = VGroup(*[Dot(radius=0.035, color="#475569") for _ in range(8)]).arrange(RIGHT, buff=0.06)
    num.next_to(chip, RIGHT, buff=0.18)
    return VGroup(card, stripe, chip, num).scale(s)


def cart(color=C_D, s=1.0):
    basket = Polygon([-0.6, 0.35, 0], [0.6, 0.35, 0], [0.45, -0.2, 0], [-0.45, -0.2, 0], color=color, stroke_width=6,
                     fill_color=color, fill_opacity=0.25)
    handle = Line([-0.6, 0.35, 0], [-0.85, 0.6, 0], color=color, stroke_width=6)
    wheels = VGroup(*[Circle(radius=0.1, color=color, stroke_width=5, fill_color=BG, fill_opacity=1).move_to([d, -0.38, 0])
                      for d in (-0.3, 0.3)])
    goods = VGroup(Square(0.22, fill_color=C_GOOD, fill_opacity=1, stroke_width=0).move_to([-0.2, 0.47, 0]),
                   Circle(radius=0.13, fill_color=C_BAD, fill_opacity=1, stroke_width=0).move_to([0.15, 0.48, 0]))
    return VGroup(goods, basket, handle, wheels).scale(s)


def factory(color=C_S, s=1.0):
    body = Polygon([-0.8, -0.4, 0], [0.8, -0.4, 0], [0.8, 0.2, 0], [0.4, 0.0, 0], [0.4, 0.2, 0], [0.0, 0.0, 0],
                   [0.0, 0.2, 0], [-0.4, 0.0, 0], [-0.4, 0.45, 0], [-0.8, 0.45, 0], color=color, stroke_width=6,
                   fill_color=color, fill_opacity=0.25)
    chim = Rectangle(width=0.2, height=0.45, color=color, stroke_width=6).move_to([-0.6, 0.67, 0])
    smoke = VGroup(*[Circle(radius=r, color=DIM, stroke_width=3, fill_color=DIM, fill_opacity=0.4).move_to([-0.6 + dx, 1.0 + dy, 0])
                     for r, dx, dy in ((0.09, 0.0, 0.02), (0.12, 0.15, 0.18), (0.15, 0.35, 0.36))])
    return VGroup(smoke, chim, body).scale(s)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        if PORTRAIT:
            title = am("ብድር ቀለለ…", 60, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.3)
            card = credit_card(1.05).move_to(L["cx"] * RIGHT + UP * 2.3)
            cpos, fpos = L["cx"] * RIGHT + LEFT * 1.65 + DOWN * 0.6, L["cx"] * RIGHT + RIGHT * 1.65 + DOWN * 0.6
        else:
            title = am("ብድር ቀለለ…", 64, weight=BOLD).move_to(UP * 2.75)
            card = credit_card(1.3).move_to(LEFT * 3.6 + DOWN * 0.2)
            cpos, fpos = RIGHT * 2.9 + UP * 0.8, RIGHT * 2.9 + DOWN * 1.55
        ct, fc = cart(s=1.1).move_to(cpos), factory(s=1.1).move_to(fpos)
        lc = lat("DEMAND ?", 30, color=C_D, weight=BOLD)
        lf = lat("SUPPLY ?", 30, color=C_S, weight=BOLD)
        if PORTRAIT:
            lc.next_to(ct, DOWN, buff=0.3)
            lf.next_to(fc, DOWN, buff=0.3)
        else:
            lc.next_to(ct, RIGHT, buff=0.4)
            lf.next_to(fc, RIGHT, buff=0.4)
        a1 = Arrow(card.get_right() if not PORTRAIT else card.get_bottom(), ct.get_left() if not PORTRAIT else ct.get_top(),
                   buff=0.25, color=DIM, stroke_width=6)
        a2 = Arrow(card.get_right() if not PORTRAIT else card.get_bottom(), fc.get_left() if not PORTRAIT else fc.get_top(),
                   buff=0.25, color=DIM, stroke_width=6)
        clab = lat("credit", 26, color=DIM).next_to(card, DOWN if not PORTRAIT else LEFT, buff=0.2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(card, scale=0.7), FadeIn(clab), run_time=c.t(0.2 * f))
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(ct, shift=RIGHT * 0.3), FadeIn(fc, shift=RIGHT * 0.3),
                  run_time=c.t(0.25 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(lc, scale=0.6), FadeIn(lf, scale=0.6), run_time=c.t(0.12 * f))
        self.play(Wiggle(lc), Wiggle(lf), run_time=c.left(0.7 if f >= 1 else 0.6))
        self.hook = VGroup(title, card, clab, a1, a2, ct, fc, lc, lf)

    # ------------------------------------------------------------------ question card helpers
    def build_q(self):
        self.build_question(Q, highlight=("aggregate demand",))
        if not len(self.q_hl):
            self.build_question(Q, highlight=("demand",))

    def beat_trap(self, c):
        Cr, Dr = self.opts[2], self.opts[3]
        w1, w2 = self.phrase(Cr, "technology"), self.phrase(Dr, "productivity")
        u1 = Underline(w1, color=C_ACC, stroke_width=5, buff=0.04)
        u2 = Underline(w2, color=C_ACC, stroke_width=5, buff=0.04)
        q1 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(Cr[0].get_right() + LEFT * 0.45)
        q2 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(Dr[0].get_right() + LEFT * 0.45)
        c.until(c.onset(1, 0.08))
        self.play(Cr[0].animate.set_stroke(C_ACC, width=5), w1.animate.set_color(C_ACC), Create(u1),
                  Dr[0].animate.set_stroke(C_ACC, width=5), w2.animate.set_color(C_ACC), Create(u2), run_time=c.t(0.18))
        self.play(FadeIn(q1, scale=0.4), FadeIn(q2, scale=0.4), Wiggle(w1), Wiggle(w2), run_time=c.t(0.22))
        c.until(c.onset(4, 0.68))
        self.play(Wiggle(q1, scale_value=1.5), Wiggle(q2, scale_value=1.5), run_time=c.left(0.7))
        self.trap_words = VGroup(w1, w2)

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("AD – AS diagram", 34, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the AD–AS diagram
    def build_graph(self):
        self.sD, self.sS = ValueTracker(0), ValueTracker(0)
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=M["ax_w"], y_length=M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"])
        self.ax = ax
        ylab = lat("Price level (P)", M["font"] - 2, color=DIM).next_to(ax.c2p(0, 10), RIGHT, buff=0.15).shift(DOWN * 0.05)
        xlab = lat("Real GDP (Y)", M["font"] - 2, color=DIM).next_to(ax.c2p(10, 0), DOWN, buff=0.15).align_to(ax.c2p(10, 0), RIGHT)
        self.axes_grp = VGroup(ax, ylab, xlab)

        def line_of(fn, s, color, width=6):
            f, inv = fn(s)
            (x1, y1), (x2, y2) = clip_line(f, inv)
            return Line(ax.c2p(x1, y1), ax.c2p(x2, y2), color=color, stroke_width=width)

        self.line_of = line_of
        self.AD = always_redraw(lambda: line_of(ad_f, self.sD.get_value(), C_D, 7).set_z_index(3))
        self.AS = always_redraw(lambda: line_of(as_f, self.sS.get_value(), C_S, 7).set_z_index(3))
        self.ADl = always_redraw(lambda: lat("AD", M["font"] + 4, color=C_D, weight=BOLD)
                                 .next_to(self.AD.get_end(), UP + RIGHT * 0.2, buff=0.08))
        self.ASl = always_redraw(lambda: lat("AS", M["font"] + 4, color=C_S, weight=BOLD)
                                 .next_to(self.AS.get_end(), RIGHT, buff=0.1))

        def E_pt():
            return ax.c2p(*equil(self.sD.get_value(), self.sS.get_value()))
        self.E = always_redraw(lambda: Dot(E_pt(), radius=0.11, color=C_E).set_z_index(6))
        self.proj = always_redraw(lambda: VGroup(
            DashedLine(E_pt(), [E_pt()[0], ax.c2p(0, 0)[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08),
            DashedLine(E_pt(), [ax.c2p(0, 0)[0], E_pt()[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08)).set_z_index(2))

        # live readouts (index: 100 at the starting equilibrium)
        def readout(name, fn, color):
            lbl = lat(name, M["font"], color=DIM)
            num = DecimalNumber(138, num_decimal_places=0, font_size=M["font"] * 1.55, color=color)
            g = VGroup(lbl, num).arrange(RIGHT, buff=0.15)
            num.add_updater(lambda m: m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15))
            num.update()
            return g
        rY = readout("Y =", lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[0] / X0, C_E)
        rP = readout("P =", lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[1] / P0, C_E)
        tag = am("ለምሳሌ · index", M["font"] - 4, color=DIM)
        self.readouts = VGroup(rY, rP, tag).arrange(RIGHT, buff=0.55).move_to([M["read_x"], M["read_y"], 0])

    def build_equation(self):
        eq = MathTex("AD", "=", "C", "+", "I", "+", "G", "+", "(X-M)", font_size=M["eq_f"])
        eq[0].set_color(C_D)
        eq.move_to(M["eq_c"])
        self.eq = eq

    def build_buckets(self):
        self.buckets = VGroup()
        for x, col, head, sub in ((M["cols"][0], C_D, "DEMAND side", "የገዢዎች ወጪ · spending"),
                                  (M["cols"][1], C_S, "SUPPLY side", "የምርት ወጪ · production")):
            h = lat(head, M["chip_f"] + 2, color=col, weight=BOLD)
            s = am(sub, M["chip_f"] - 6, color=col)
            hd = VGroup(h, s).arrange(DOWN, buff=0.08)
            fit(hd, M["col_w"] - 0.25)
            box = RoundedRectangle(corner_radius=0.18, width=M["col_w"], height=M["b_top"] - M["b_bot"],
                                   stroke_color=col, stroke_width=3.5, fill_color=col, fill_opacity=0.08)
            box.move_to([x, (M["b_top"] + M["b_bot"]) / 2, 0])
            hd.next_to(box.get_top(), DOWN, buff=0.15)
            self.buckets.add(VGroup(box, hd))
        # option chips, staged in a neutral 2×2 grid first
        self.chips = VGroup()
        for letter in Q["options"]:
            lt = lat(letter, M["chip_f"] + 2, color=C_ACCENT, weight=BOLD)
            tx = lat(CHIP[letter], M["chip_f"])
            row = VGroup(lt, tx).arrange(RIGHT, buff=0.15)
            fit(row, M["col_w"] - 0.45)
            box = RoundedRectangle(corner_radius=0.12, width=M["col_w"] - 0.2, height=M["chip_h"], stroke_color=DIM,
                                   stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
            row.move_to(box)
            self.chips.add(VGroup(box, row).set_z_index(8))
        mid = (M["b_top"] + M["b_bot"]) / 2
        grid = VGroup(*[ch.copy() for ch in self.chips]).arrange_in_grid(2, 2, buff=(0.3, 0.25))
        grid.move_to([(M["cols"][0] + M["cols"][1]) / 2, mid - 0.15, 0])
        for ch, g in zip(self.chips, grid):
            ch.move_to(g)

    def slot(self, col, k):
        return np.array([M["cols"][col], M["slot0"] - k * M["slot_dy"], 0])

    # ------------------------------------------------------------------ lab beats
    def beat_ad_def(self, c):
        self.build_graph()
        self.build_equation()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.12))
        self.play(Write(self.eq[:2]), Create(self.AD), FadeIn(self.ADl), run_time=c.t(0.15))
        for k, part in enumerate((self.eq[2], self.eq[4], self.eq[6], self.eq[8])):
            c.until(c.onset(k + 2, 0.42 + 0.13 * k) - 0.05)
            self.sfx("pop", -14)
            ops = [FadeIn(self.eq[2 * k + 1])] if k else []
            self.play(FadeIn(part, scale=1.5), *ops, run_time=0.35)
        self.play(Indicate(self.AD, color=WHITE, scale_factor=1.0), run_time=c.left(0.6))

    def beat_as_def(self, c):
        self.play(Create(self.AS), FadeIn(self.ASl), run_time=c.t(0.3))
        c.until(c.onset(1, 0.55) - 0.1)
        self.sfx("ding", -12)
        self.play(FadeIn(self.E, scale=2), Create(self.proj), FadeIn(self.readouts, shift=DOWN * 0.2), run_time=c.t(0.25))
        self.play(Flash(self.E.get_center(), color=C_E, line_length=0.25), run_time=c.left(0.5))

    def beat_sort(self, c, quick=False):
        self.build_buckets()
        cols = {"A": 0, "B": 1, "C": 1, "D": 1}
        if quick:
            self.play(FadeIn(self.buckets), *[FadeIn(ch, shift=UP * 0.2) for ch in self.chips], run_time=c.t(0.08))
        else:
            self.play(LaggedStart(*[FadeIn(ch, shift=UP * 0.2) for ch in self.chips], lag_ratio=0.2), run_time=c.t(0.12))
            self.play(FadeIn(self.buckets), run_time=c.t(0.08))
        counts = [0, 0]
        if quick:   # TikTok: B, C, D first ("ቢ፣ ሲ እና ዲ … ኤ ግን …")
            order, fr = ("B", "C", "D", "A"), (0.03, 0.1, 0.17, 0.6)
            ons = (0, 1, 1, 3)
        else:       # YouTube: A first ("ብድር …"), then the three cost items
            order, fr = ("A", "B", "C", "D"), (0.2, 0.47, 0.57, 0.66)
            ons = (1, 3, 4, 5)
        for L_, f_, k in zip(order, fr, ons):
            i = "ABCD".index(L_)
            col = cols[L_]
            ch = self.chips[i]
            c.until(max(c.elapsed, c.onset(k, f_) - 0.05))
            self.sfx("pop", -14)
            self.play(ch.animate.move_to(self.slot(col, counts[col])), run_time=0.4)
            self.play(ch[0].animate.set_stroke(C_D if col == 0 else C_S, width=3.5), run_time=0.12)
            counts[col] += 1
        self.play(Indicate(self.buckets[0][1], color=C_D), Indicate(self.buckets[1][1], color=C_S), run_time=c.left(0.6))

    def beat_credit(self, c, quick=False):
        if quick:   # TikTok: the diagram appears above the buckets
            self.build_graph()
            self.build_equation()
            self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), Create(self.AD), Create(self.AS),
                      FadeIn(self.ADl), FadeIn(self.ASl), FadeIn(self.E), FadeIn(self.proj), FadeIn(self.readouts),
                      FadeIn(self.eq), run_time=c.t(0.12))
        chipA = self.chips[0]
        boxC = SurroundingRectangle(VGroup(self.eq[2], self.eq[4]), color=C_D, buff=0.1, corner_radius=0.08)
        self.play(Indicate(chipA, color=C_D, scale_factor=1.12), run_time=c.t(0.1))
        c.until(c.onset(1, 0.15))
        self.sfx("pop", -12)
        self.play(Create(boxC), self.eq[2].animate.set_color(C_D), self.eq[4].animate.set_color(C_D),
                  run_time=c.t(0.12))
        ghost = self.line_of(ad_f, 0, C_D, 4).set_opacity(0.35)
        g_lab = MathTex("AD_1", font_size=M["font"] + 10, color=C_D).set_opacity(0.5)
        g_lab.next_to(ghost.get_end(), DOWN + LEFT * 0.3, buff=0.1)
        self.add(ghost, g_lab)
        c.until(c.onset(3, 0.58) - 0.1)
        self.sfx("whoosh", -12)
        self.play(self.sD.animate.set_value(2), run_time=c.t(0.25), rate_func=smooth)
        y = 7.3
        arr = Arrow(self.ax.c2p(ad_f(0)[1](y) + 0.1, y), self.ax.c2p(ad_f(2)[1](y) - 0.1, y), buff=0, color=WHITE,
                    stroke_width=6, max_tip_length_to_length_ratio=0.35).set_z_index(5)
        self.play(GrowArrow(arr), run_time=0.4)
        self.frozen(self.readouts, Circumscribe(self.readouts, color=C_E), run_time=c.left(0.8))
        self.credit_grp = VGroup(ghost, g_lab, arr, boxC)

    def beat_as_shift(self, c):
        B, Cc, D = self.chips[1], self.chips[2], self.chips[3]
        self.play(FadeOut(self.credit_grp), self.eq[2].animate.set_color(INK), self.eq[4].animate.set_color(INK),
                  run_time=c.t(0.06))
        ghost = self.line_of(as_f, 0, C_S, 4).set_opacity(0.35)
        self.add(ghost)
        self.play(Indicate(B, color=C_S, scale_factor=1.12), run_time=c.t(0.08))
        self.sfx("whoosh", -12)
        self.play(self.sS.animate.set_value(-2), run_time=c.t(0.18), rate_func=smooth)
        c.until(c.onset(3, 0.45) - 0.1)
        self.play(Indicate(Cc, color=C_S, scale_factor=1.12), Indicate(D, color=C_S, scale_factor=1.12), run_time=0.5)
        self.sfx("whoosh", -12)
        self.play(self.sS.animate.set_value(2), run_time=c.t(0.2), rate_func=smooth)
        c.until(c.onset(5, 0.8) - 0.1)
        still = lat("AD: no shift", M["font"], color=C_D, weight=BOLD)
        still.next_to(self.ADl, DOWN, buff=0.12)
        still.shift(RIGHT * (self.ax.get_right()[0] - still.get_right()[0]))
        bg = BackgroundRectangle(still, color=BG, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(bg), FadeIn(still), Indicate(self.ADl, color=WHITE), run_time=c.left(0.7))

    # ------------------------------------------------------------------ answer helpers
    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        tags = VGroup()
        for i, k, fb in ((1, 0, 0.02), (2, 1, 0.08), (3, 1, 0.14)):
            c.until(max(c.elapsed, c.onset(k, fb)))
            t = self.badge("→ AS", color=C_S, size=18).next_to(marks[i], LEFT, buff=0.18).set_z_index(12)
            tags.add(t)
            self.sfx("pop", -14)
            self.play(Indicate(marks[i], scale_factor=1.4), FadeIn(t, shift=LEFT * 0.2), run_time=0.45)
        c.until(c.onset(5, 0.82))
        t = self.badge("→ AD", color=C_D, size=18).next_to(marks[0], LEFT, buff=0.18).set_z_index(12)
        self.play(FadeIn(t, shift=LEFT * 0.2), Indicate(marks[0], scale_factor=1.3), run_time=min(0.5, c.left(0.5)))
        self.wait(max(0, c.left(0.3)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_q()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(c.onset(1, 0.25))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.beat_highlight_word(c, frac=0.3)
        for i, cid in enumerate(("optA", "optB", "optC", "optD")):
            with self.cue(cid) as c:
                self.beat_read_option(c, i)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("ad_def") as c:
            self.beat_ad_def(c)
        with self.cue("as_def") as c:
            self.beat_as_def(c)
        with self.cue("sort") as c:
            self.beat_sort(c)
        with self.cue("credit") as c:
            self.beat_credit(c)
        with self.cue("as_shift") as c:
            self.beat_as_shift(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.trap_words.set_color(INK)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                am("የገዢውን ወጪ ይነካል?  →  AD", 38, color=C_D, weight=BOLD),
                am("የአምራቹን ወጪ ይነካል?  →  AS", 38, color=C_S, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "የመንግስት ወጪ ሲጨምር?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.75)
        self.build_q()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=c.left(0.7))
        with self.cue("tt_opts", subtitle=False) as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.05 + 0.23 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_sort") as c:
            self.clear(0.3)
            self.beat_sort(c, quick=True)
        with self.cue("credit") as c:
            self.beat_credit(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
