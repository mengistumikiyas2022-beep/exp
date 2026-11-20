"""2017 E.C. Economics · Question 2 — the effect of an exogenous increase in government spending.

Answer A: G is one of the spending terms of AD = C + I + G + (X − M). Spending more at every price level shifts AD
right; along an upward-sloping (short-run) AS the equilibrium slides up-right, so output AND the price level rise.
"Exogenous" = decided outside the model (the government decides to build roads); P and Y are decided inside it.

Demo diagram (straight lines, the Q1 numbers, shown as index = 100 at the start):
    AD:  P = 9.5 − 0.8·(Y − sD)        AS:  P = 1 + 0.8·(Y − sS)
    E:   Y* = 5.3125 + 0.5·(sD + sS),  P* from AD
    G ↑            : sD 0 → 2                   → Y 100 → 119, P 100 → 115   (answer A)
    what if AD ←   : sD → −2                    → Y  81,       P  85         (B, C impossible)
    what if D      : sD = 2 and AS → (sS = 3)   → Y 147,       P  92         (needs AS to move; G does not move AS)
Colour code: demand / spending blue, supply orange, government spending G teal, equilibrium yellow,
"what if" worlds red frame.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # demand side / spending — blue
C_S = "#FB923C"       # supply side — orange
C_G = "#2DD4BF"       # government spending G — teal (building, crane, pipe, coins, G term)
C_E = C_ACC           # equilibrium — yellow
C_WI = C_BAD          # "what if" worlds — red
X0, P0 = 5.3125, 5.25

if PORTRAIT:
    M = dict(ax_c=np.array([-0.65, 2.75, 0]), ax_w=4.9, ax_h=3.1, read_y=4.95, read_x=-0.3, font=24,
             eq_c=np.array([-0.3, 0.45, 0]), eq_f=42, gov=np.array([-2.45, -1.45, 0]), gov_s=0.75,
             note=np.array([-0.3, -1.25, 0]), note_w=6.2)
else:
    M = dict(ax_c=np.array([-3.55, -0.15, 0]), ax_w=5.8, ax_h=4.3, read_y=2.95, read_x=-3.55, font=28,
             eq_c=np.array([3.55, 2.85, 0]), eq_f=52, gov=np.array([2.0, -1.2, 0]), gov_s=0.95,
             note=np.array([3.55, 0.35, 0]), note_w=6.0)


# ------------------------------------------------------------------ demo curves (same as Q1)
def clip_line(f, inv, lo=0.2, hi=9.8, ylo=0.6, yhi=9.4):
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


# ------------------------------------------------------------------ icons
def gov_building(s=1.0, color=C_G):
    base = Rectangle(width=1.7, height=0.18, color=color, stroke_width=5, fill_color=color, fill_opacity=0.35)
    cols = VGroup(*[Rectangle(width=0.16, height=0.8, color=color, stroke_width=4, fill_color=color, fill_opacity=0.2)
                    for _ in range(4)]).arrange(RIGHT, buff=0.22).next_to(base, UP, buff=0)
    lintel = Rectangle(width=1.7, height=0.14, color=color, stroke_width=5, fill_color=color, fill_opacity=0.35).next_to(cols, UP, buff=0)
    roof = Polygon([-0.95, 0, 0], [0.95, 0, 0], [0, 0.5, 0], color=color, stroke_width=5, fill_color=color,
                   fill_opacity=0.35).next_to(lintel, UP, buff=0)
    g = lat("G", 26, color=WHITE, weight=BOLD).move_to(roof.get_center() + DOWN * 0.06)
    return VGroup(base, cols, lintel, roof, g).scale(s)


def crane_road(s=1.0, color=C_G):
    road = Rectangle(width=3.4, height=0.42, fill_color="#374151", fill_opacity=1, stroke_width=0)
    dash = DashedLine(road.get_left() + RIGHT * 0.15, road.get_right() + LEFT * 0.15, color=WHITE, stroke_width=4,
                      dash_length=0.18)
    mast = Line([-0.9, 0.2, 0], [-0.9, 2.3, 0], color=color, stroke_width=7)
    lattice = VGroup(*[Line([-1.0, 0.25 + 0.3 * k, 0], [-0.8, 0.55 + 0.3 * k, 0], color=color, stroke_width=3)
                       for k in range(6)])
    jib = Line([-1.5, 2.3, 0], [1.2, 2.3, 0], color=color, stroke_width=7)
    tie = VGroup(Line([-0.9, 2.65, 0], [1.2, 2.3, 0], color=color, stroke_width=3),
                 Line([-0.9, 2.65, 0], [-1.5, 2.3, 0], color=color, stroke_width=3), Line([-0.9, 2.3, 0], [-0.9, 2.65, 0], color=color, stroke_width=5))
    weight = Rectangle(width=0.3, height=0.25, fill_color=DIM, fill_opacity=1, stroke_width=0).move_to([-1.35, 2.15, 0])
    cable = Line([0.8, 2.3, 0], [0.8, 1.25, 0], color=INK, stroke_width=3)
    block = Rectangle(width=0.55, height=0.32, fill_color=C_S, fill_opacity=1, stroke_width=0).move_to([0.8, 1.08, 0])
    road.move_to([0, 0, 0])
    dash.move_to(road)
    g = VGroup(road, dash, mast, lattice, jib, tie, weight, cable, block)
    g.cable, g.block = cable, block
    return g.scale(s)


def coin(r=0.11):
    return VGroup(Circle(radius=r, fill_color=C_G, fill_opacity=1, stroke_color=WHITE, stroke_width=2),
                  Circle(radius=r * 0.55, stroke_color="#0F766E", stroke_width=2))


def price_tag(s=1.0):
    body = RoundedRectangle(corner_radius=0.18, width=1.3, height=1.6, fill_color="#F8FAFC", fill_opacity=1, stroke_width=0)
    hole = Circle(radius=0.1, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(body.get_top() + DOWN * 0.25)
    p = lat("P", 64, color=BG, weight=BOLD).move_to(body).shift(DOWN * 0.12)
    string = CubicBezier(hole.get_center(), hole.get_center() + UP * 0.5 + LEFT * 0.2, hole.get_center() + UP * 0.6 + LEFT * 0.5,
                         hole.get_center() + UP * 0.5 + LEFT * 0.8, color=DIM, stroke_width=3)
    return VGroup(string, body, hole, p).scale(s)


def updown(up=True, color=None, s=0.16):
    t = Triangle(fill_opacity=1, stroke_width=0).scale(s)
    t.set_fill(color or (C_GOOD if up else C_BAD))
    return t if up else t.rotate(PI)


def pipe_path(a, b, mid_y):
    """polyline a → (a.x, mid_y) → (b.x, mid_y) → b"""
    return VMobject().set_points_as_corners([a, [a[0], mid_y, 0], [b[0], mid_y, 0], b])


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: roads are built — price up or down?
    def beat_hook(self, c, f=1.0):
        if PORTRAIT:
            title = am("መንግስት መንገድ ሲሠራ…", 50, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.6)
            cr = crane_road(1.0).move_to(L["cx"] * RIGHT + UP * 2.2)
            tag = price_tag(1.0).move_to(L["cx"] * RIGHT + LEFT * 0.6 + DOWN * 0.9)
        else:
            title = am("መንግስት መንገድ ሲሠራ…", 60, weight=BOLD).move_to(UP * 2.85)
            cr = crane_road(1.4).move_to(LEFT * 3.3 + DOWN * 0.55)
            tag = price_tag(1.6).move_to(RIGHT * 2.4 + DOWN * 0.4)
        fit(title)
        arr = Arrow(DOWN * 0.6, UP * 0.6, buff=0, color=C_E, stroke_width=12, max_tip_length_to_length_ratio=0.4)
        arr.next_to(tag, RIGHT, buff=0.35)
        qm = lat("?", 80, color=C_E, weight=BOLD).next_to(arr, RIGHT, buff=0.25)
        coins = VGroup(*[coin(0.12).move_to(cr.block.get_center() + UP * (1.6 + 0.35 * k) + RIGHT * (0.3 * k - 0.3))
                         for k in range(3)])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(cr[0:2]), Create(VGroup(*cr[2:7])), FadeIn(tag, scale=0.6),
                  GrowArrow(arr), run_time=c.t(0.16 * f))
        self.play(FadeIn(VGroup(cr.cable, cr.block)), LaggedStart(*[FadeIn(k, shift=DOWN * 0.8) for k in coins], lag_ratio=0.3),
                  run_time=c.t(0.14 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(qm, scale=0.5), Rotate(arr, PI), run_time=c.t(0.14 * f))
        self.play(Rotate(arr, PI), Wiggle(qm), run_time=c.t(0.14 * f))
        both = DoubleArrow(arr.get_bottom(), arr.get_top(), buff=0, color=C_E, stroke_width=12,
                           max_tip_length_to_length_ratio=0.3)
        self.play(Transform(arr, both), Wiggle(tag), Wiggle(qm), run_time=c.left(0.7))
        self.hook = VGroup(title, cr, tag, arr, qm, coins)

    # ------------------------------------------------------------------ options + trap
    def beat_opts(self, c, short=False):
        for i, k in enumerate("ABCD"):
            mk = {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            dirw = self.phrase(row, "right") if k in "AD" else self.phrase(row, "left")
            if len(dirw):
                self.play(dirw.animate.set_color(C_D), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        Dr = self.opts[3]
        w = self.phrase(Dr, "decreasing")
        u = Underline(w, color=C_ACC, stroke_width=5, buff=0.04)
        q = lat("?", 34, color=C_ACC, weight=BOLD).move_to(Dr[0].get_right() + LEFT * 0.45).set_z_index(10)
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in range(3)], run_time=c.t(0.06))
        c.until(self.at(c, "ብዙ ምርት"))
        self.play(Dr[0].animate.set_stroke(C_ACC, width=5), w.animate.set_color(C_ACC), Create(u), run_time=c.t(0.15))
        self.play(FadeIn(q, scale=0.4), Wiggle(w), run_time=c.t(0.15))
        c.until(self.at(c, "ግን"))
        self.play(Wiggle(q, scale_value=1.6), run_time=c.left(0.7))

    # ------------------------------------------------------------------ exogenous vs endogenous
    def beat_exo(self, c):
        if PORTRAIT:
            box = RoundedRectangle(corner_radius=0.3, width=6.0, height=3.2, stroke_color=DIM, stroke_width=4,
                                   fill_color=C_PANEL, fill_opacity=1).move_to(L["cx"] * RIGHT + UP * 2.6)
            gpos = L["cx"] * RIGHT + DOWN * 0.45
        else:
            box = RoundedRectangle(corner_radius=0.3, width=6.4, height=4.0, stroke_color=DIM, stroke_width=4,
                                   fill_color=C_PANEL, fill_opacity=1).move_to(RIGHT * 2.7 + DOWN * 0.15)
            gpos = LEFT * 4.3 + DOWN * 0.6
        head = VGroup(am("ሞዴሉ", 34, weight=BOLD), lat("· the economy model", 24, color=DIM)).arrange(RIGHT, buff=0.2)
        head.next_to(box.get_top(), DOWN, buff=0.25)
        dials = VGroup()
        for name in ("P", "Y"):
            ring = Circle(radius=0.55, color=C_E, stroke_width=5, fill_color=BG, fill_opacity=1)
            t = lat(name, 40, color=C_E, weight=BOLD).move_to(ring)
            qm = lat("?", 26, color=DIM, weight=BOLD).next_to(ring, RIGHT, buff=0.12)
            dials.add(VGroup(ring, t, qm))
        dials.arrange(RIGHT, buff=1.0).move_to(box.get_center() + DOWN * 0.1)
        gv = gov_building(0.9)
        cr = crane_road(0.42)
        outside = VGroup(gv, cr).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to(gpos)
        out_lbl = VGroup(lat("exogenous", 30, color=C_G, weight=BOLD), am("ከሞዴሉ ውጪ", 26, color=C_G)).arrange(DOWN, buff=0.08)
        if PORTRAIT:
            out_lbl.next_to(outside, DOWN, buff=0.25)
            arr = Arrow(gv.get_top() + UP * 0.05, [gv.get_x(), box.get_bottom()[1] + 0.05, 0], buff=0.05, color=C_G, stroke_width=8)
            glab = lat("G ↑", 32, color=C_G, weight=BOLD).next_to(arr, RIGHT, buff=0.15)
        else:
            out_lbl.next_to(outside, UP, buff=0.35)
            arr = Arrow(outside.get_right() + RIGHT * 0.05 + UP * 0.3, box.get_left() + DOWN * 0.1, buff=0.05, color=C_G, stroke_width=8)
            glab = lat("G ↑", 32, color=C_G, weight=BOLD).next_to(arr, UP, buff=0.12)
        self.play(FadeIn(box), Write(head), FadeIn(dials, lag_ratio=0.3), run_time=c.t(0.18))
        c.until(self.at(c, "ከሞዴሉ"))
        self.sfx("pop", -12)
        self.play(FadeIn(out_lbl, shift=DOWN * 0.2), box.animate.set_stroke(WHITE, width=5), run_time=c.t(0.12))
        c.until(self.at(c, "ለምሳሌ"))
        self.play(FadeIn(gv, shift=UP * 0.3), run_time=c.t(0.1))
        c.until(self.at(c, "መንግስት"))
        self.play(FadeIn(cr, shift=UP * 0.2), run_time=c.t(0.1))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arr), FadeIn(glab), run_time=c.t(0.12))
        self.play(Indicate(glab, color=WHITE), run_time=c.left(0.6))
        self.exo = VGroup(box, head, dials, gv, cr, out_lbl, arr, glab)

    def beat_endo(self, c):
        box, dials = self.exo[0], self.exo[2]
        in_lbl = VGroup(lat("endogenous", 28, color=C_E, weight=BOLD), am("በሞዴሉ ውስጥ", 24, color=C_E)).arrange(RIGHT, buff=0.25)
        in_lbl.next_to(box.get_bottom(), UP, buff=0.3)
        self.play(*[d[0].animate.set_stroke(WHITE, width=9) for d in dials], *[Indicate(d[1], color=WHITE, scale_factor=1.3) for d in dials],
                  run_time=c.t(0.3))
        self.sfx("pop", -12)
        self.play(FadeIn(in_lbl, shift=UP * 0.2), *[Wiggle(d[2]) for d in dials], run_time=c.left(0.7))

    # ------------------------------------------------------------------ AD = C + I + G + NX with a spending bar
    def build_equation(self, f=None):
        eq = MathTex("AD", "=", "C", "+", "I", "+", "G", "+", "(X-M)", font_size=f or M["eq_f"])
        eq[0].set_color(C_D)
        eq[6].set_color(C_G)
        self.eq = eq
        return eq

    def build_bar(self):
        if PORTRAIT:
            k, x0, y = 0.62, -3.3, 2.0
        else:
            k, x0, y = 1.0, -5.2, 0.2
        self.gW = ValueTracker(1.6)
        widths = lambda: [3.6 * k, 1.5 * k, self.gW.get_value() * k, 1.3 * k]  # noqa: E731
        cols = [C_D, "#818CF8", C_G, "#94A3B8"]
        names = ["C", "I", "G", "X-M"]
        h = 0.9 if not PORTRAIT else 0.7

        def make():
            segs = VGroup()
            x = x0
            for w, col, n in zip(widths(), cols, names):
                r = Rectangle(width=w, height=h, stroke_color=BG, stroke_width=3, fill_color=col, fill_opacity=0.85)
                r.move_to([x + w / 2, y, 0])
                t = MathTex(n, font_size=36 if not PORTRAIT else 28, color=BG).move_to(r)
                if t.width > w - 0.1:
                    t.scale_to_fit_width(w - 0.1)
                segs.add(VGroup(r, t))
                x += w
            br = Brace(segs, UP, buff=0.12, color=C_D)
            lbl = VGroup(lat("AD", 30, color=C_D, weight=BOLD), am("= ጠቅላላ ወጪ", 26, color=C_D)).arrange(RIGHT, buff=0.15)
            lbl.next_to(br, UP, buff=0.1)
            return VGroup(segs, br, lbl)
        self.bar_make = make
        self.bar = make()
        return self.bar

    def gov_pipe(self, target, pos=None):
        """government building + a teal pipe from its roof to `target` (a point); returns (group, path)."""
        gv = gov_building(M["gov_s"]).move_to(M["gov"] if pos is None else pos)
        a = gv.get_top() + UP * 0.05
        b = target
        mid = (a[1] + b[1]) / 2 if b[1] > a[1] else a[1] + 0.3
        path = pipe_path(a, b, mid)
        outer = path.copy().set_stroke(C_G, 14, opacity=0.35)
        inner = path.copy().set_stroke(C_G, 4)
        return VGroup(gv, outer, inner), path

    def flow_coins(self, path, n=4, rt=1.2):
        coins = [coin(0.1).move_to(path.get_start()).set_z_index(9) for _ in range(n)]
        self.add(*coins)
        self.play(LaggedStart(*[MoveAlongPath(k, path) for k in coins], lag_ratio=0.25), run_time=rt)
        self.remove(*coins)

    def beat_ad_def(self, c):
        eq = self.build_equation()
        if PORTRAIT:
            eq.move_to(L["cx"] * RIGHT + UP * 4.5)
        else:
            eq.move_to(UP * 2.75)
        bar = self.build_bar()
        segs = bar[0]
        self.play(Write(eq[:2]), FadeIn(bar[1:]), run_time=c.t(0.12))
        for k, mk in enumerate(("ፍጆታ", "ኢንቨስትመንት", "የመንግስት", "ኔት")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            ops = [FadeIn(eq[2 * k + 1])] if k else []
            self.play(FadeIn(eq[2 * k + 2], scale=1.5), *ops, FadeIn(segs[k], shift=RIGHT * 0.3), run_time=0.4)
        self.play(Indicate(eq[6], color=C_G, scale_factor=1.3), run_time=c.left(0.6))

    def beat_g_grow(self, c):
        gp, path = self.gov_pipe(self.bar[0][2].get_bottom() + DOWN * 0.05,
                                 None if PORTRAIT else np.array([3.4, -1.85, 0]))
        self.remove(self.bar, *self.bar[0], *self.bar[1:])
        self.bar = always_redraw(self.bar_make)
        self.add(self.bar)
        self.play(FadeIn(gp[0], shift=UP * 0.2), Create(gp[1:]), run_time=c.t(0.15))
        c.until(self.at(c, "ሲያድግ"))
        self.sfx("whoosh", -12)
        self.flow_coins(path, 5, rt=c.t(0.22))
        self.play(self.gW.animate.set_value(3.2), eq_g_grow(self.eq), run_time=c.t(0.2))
        c.until(self.at(c, "ጠቅላላ"))
        self.play(Indicate(self.bar[2], color=WHITE, scale_factor=1.15), run_time=c.left(0.7))
        self.gp1 = gp

    # ------------------------------------------------------------------ the AD–AS diagram
    def build_graph(self):
        self.sD, self.sS = ValueTracker(0), ValueTracker(0)
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=M["ax_w"], y_length=M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"])
        self.ax = ax
        ylab = lat("Price level (P)", M["font"] - 2, color=DIM).next_to(ax.c2p(0, 10), RIGHT, buff=0.15).shift(DOWN * 0.05)
        xlab = lat("Real GDP · output (Y)", M["font"] - 2, color=DIM).next_to(ax.c2p(10, 0), DOWN, buff=0.15).align_to(ax.c2p(10, 0), RIGHT)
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
        self.E_pt = E_pt
        self.E = always_redraw(lambda: Dot(E_pt(), radius=0.11, color=C_E).set_z_index(6))
        self.proj = always_redraw(lambda: VGroup(
            DashedLine(E_pt(), [E_pt()[0], ax.c2p(0, 0)[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08),
            DashedLine(E_pt(), [ax.c2p(0, 0)[0], E_pt()[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08)).set_z_index(2))

        def readout(name, fn):
            lbl = lat(name, M["font"], color=DIM)
            num = DecimalNumber(138, num_decimal_places=0, font_size=M["font"] * 1.55, color=C_E)
            num.add_updater(lambda m: m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15))
            num.update()

            def arrow():
                v = fn()
                if v > 100.5:
                    m = updown(True)
                elif v < 99.5:
                    m = updown(False)
                else:
                    m = Square(0.2, stroke_width=0, fill_opacity=0)
                return m.next_to(num, RIGHT, buff=0.12)
            return VGroup(lbl, num, always_redraw(arrow))
        self.Yv = lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[0] / X0  # noqa: E731
        self.Pv = lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[1] / P0  # noqa: E731
        rY = readout("Y =", self.Yv)
        rP = readout("P =", self.Pv)
        tag = am("ለምሳሌ · index", M["font"] - 4, color=DIM)
        self.readouts = VGroup(rY, rP, tag)
        self.readouts.arrange(RIGHT, buff=0.55).move_to([M["read_x"], M["read_y"], 0])
        rY[0].align_to(rY[1], DOWN)

    def ghost(self, which, s, label=None):
        fn, col = (ad_f, C_D) if which == "AD" else (as_f, C_S)
        g = self.line_of(fn, s, col, 4).set_opacity(0.35)
        grp = VGroup(g)
        if label:
            t = MathTex(label, font_size=M["font"] + 10, color=col).set_opacity(0.55)
            t.next_to(g.get_end(), DOWN + LEFT * 0.3, buff=0.1) if which == "AD" else t.next_to(g.get_end(), LEFT, buff=0.15)
            grp.add(t)
        return grp

    def beat_graph(self, c):
        self.build_graph()
        old = self.eq
        self.remove(*old.submobjects)
        self.add(old)
        self.bar.suspend_updating()
        new = self.build_equation().move_to(M["eq_c"])
        self.play(FadeOut(self.bar), FadeOut(self.gp1), ReplacementTransform(old, new), run_time=c.t(0.1))
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.1))
        c.until(self.at(c, "ዲማንድ"))
        self.play(Create(self.AD), FadeIn(self.ADl), run_time=c.t(0.14))
        c.until(self.at(c, "ሰፕላይ"))
        self.play(Create(self.AS), FadeIn(self.ASl), run_time=c.t(0.14))
        c.until(self.at(c, "የሚገናኙበት"))
        self.sfx("ding", -12)
        self.play(FadeIn(self.E, scale=2), Create(self.proj), FadeIn(self.readouts, shift=DOWN * 0.2), run_time=c.t(0.15))
        self.play(Flash(self.E.get_center(), color=C_E, line_length=0.25), run_time=c.left(0.5))

    def beat_shift(self, c, quick=False):
        if quick:   # TikTok: everything appears at once
            self.build_graph()
            self.build_equation().move_to(M["eq_c"])
            self.add(self.AD, self.AS, self.E, self.proj)
            self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), FadeIn(self.AD), FadeIn(self.AS),
                      FadeIn(self.ADl), FadeIn(self.ASl), FadeIn(self.E), FadeIn(self.proj), FadeIn(self.readouts),
                      FadeIn(self.eq), run_time=c.t(0.1))
        gp, path = self.gov_pipe(self.eq[6].get_bottom() + DOWN * 0.08)
        self.play(FadeIn(gp[0], shift=UP * 0.2), Create(gp[1:]), run_time=c.t(0.1))
        self.sfx("whoosh", -12)
        self.flow_coins(path, 4, rt=c.t(0.16))
        self.play(self.eq[6].animate.scale(1.45).set_color(C_G), run_time=0.35)
        self.gp2 = gp
        ghost = self.ghost("AD", 0, "AD_1")
        self.add(ghost)
        c.until(self.at(c, "ወደ ቀኝ") - 0.3 if not quick else self.at(c, "ዲማንድ"))
        self.sfx("whoosh", -10)
        self.play(self.sD.animate.set_value(2), run_time=c.t(0.22 if not quick else 0.2), rate_func=smooth)
        y = 7.3
        arr = Arrow(self.ax.c2p(ad_f(0)[1](y) + 0.1, y), self.ax.c2p(ad_f(2)[1](y) - 0.1, y), buff=0, color=WHITE,
                    stroke_width=6, max_tip_length_to_length_ratio=0.35).set_z_index(5)
        self.play(GrowArrow(arr), run_time=0.35)
        self.ad_ghost = VGroup(ghost, arr)
        if quick:
            self.beat_slide_marks(c, quick=True)
        self.frozen(self.readouts, Circumscribe(self.readouts, color=C_E), run_time=max(1 / 30, c.left(0.8)))

    def beat_slide_marks(self, c, quick=False):
        ax = self.ax
        e0 = ax.c2p(*equil(0, 0))
        e1 = ax.c2p(*equil(2, 0))
        g0 = Dot(e0, radius=0.09, color=DIM).set_z_index(5)
        path = Arrow(e0, e1, buff=0.12, color=C_E, stroke_width=7, max_tip_length_to_length_ratio=0.35).set_z_index(5)
        o = ax.c2p(0, 0)
        by = BraceBetweenPoints([e0[0], o[1], 0], [e1[0], o[1], 0], UP, buff=0.04, color=C_GOOD)
        bp = BraceBetweenPoints([o[0], e0[1], 0], [o[0], e1[1], 0], RIGHT, buff=0.04, color=C_GOOD)
        ty = VGroup(lat("Y", 34, color=C_GOOD, weight=BOLD), updown(True, s=0.16)).arrange(RIGHT, buff=0.08).next_to(by, UP, buff=0.06)
        tp = VGroup(lat("P", 34, color=C_GOOD, weight=BOLD), updown(True, s=0.16)).arrange(RIGHT, buff=0.08).next_to(bp, RIGHT, buff=0.06)
        self.add(g0)
        self.play(GrowArrow(path), Flash(e1, color=C_E, line_length=0.22), run_time=0.5 if quick else c.t(0.14))
        if not quick:
            c.until(self.at(c, "ምርትም"))
        self.sfx("pop", -10)
        self.play(GrowFromCenter(by), FadeIn(ty, shift=UP * 0.15), run_time=0.4)
        if not quick:
            c.until(self.at(c, "ዋጋም"))
        self.sfx("pop", -10)
        self.play(GrowFromCenter(bp), FadeIn(tp, shift=RIGHT * 0.15), run_time=0.4)
        self.slide_marks = VGroup(g0, path, by, bp, ty, tp)

    def beat_slide(self, c):
        self.play(FadeOut(self.gp2), self.eq[6].animate.scale(1 / 1.45), run_time=c.t(0.06))
        self.play(Indicate(self.AS, color=C_E, scale_factor=1.0), run_time=c.t(0.12))
        self.beat_slide_marks(c)
        self.frozen(self.readouts, Indicate(self.readouts[:2], color=C_GOOD, scale_factor=1.12), run_time=max(1 / 30, c.left(0.7)))

    def beat_why_up(self, c):
        from_ = self.ax.c2p(*equil(0, 0))
        to_ = self.ax.c2p(*equil(2, 0))
        seg = Line(from_, to_, color=C_S, stroke_width=14).set_z_index(4)
        fac = VGroup(*[Rectangle(width=0.32, height=0.32 + 0.12 * k, fill_color=C_S, fill_opacity=0.5, stroke_color=C_S,
                                 stroke_width=3) for k in range(3)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        l1 = am("ብዙ ምርት", 30, color=C_S, weight=BOLD)
        l2 = am("→ ከፍ ያለ ወጪ → ከፍ ያለ P", 28, color=INK)
        note = VGroup(fac, VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)).arrange(RIGHT, buff=0.3)
        fit(note, M["note_w"])
        note.move_to(M["note"])
        self.play(Create(seg), run_time=c.t(0.18))
        c.until(self.at(c, "ብዙ"))
        self.sfx("pop", -12)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=c.t(0.18))
        c.until(self.at(c, "ከፍ ያለ"))
        self.play(Indicate(l2, color=C_ACC, scale_factor=1.08), FadeOut(seg), run_time=c.left(0.7))
        self.why_note = note

    # ------------------------------------------------------------------ the "what if" worlds
    def wi_frame(self, text):
        fr = SurroundingRectangle(VGroup(self.ax, self.readouts), buff=0.18, color=C_WI, stroke_width=4, corner_radius=0.15)
        fr = DashedVMobject(fr, num_dashes=60)
        tag = self.badge(text, color=C_WI, size=22).move_to(M["note"] + UP * 0.6) if PORTRAIT else \
            self.badge(text, color=C_WI, size=24).move_to(M["note"] + UP * 1.2)
        return fr, tag

    def verdict_row(self, letter, text, ok=False, size=26):
        m = (check_mark(r=0.2) if ok else x_mark(r=0.2))
        return VGroup(m, lat(letter, size + 4, color=C_ACCENT, weight=BOLD), am(text, size, color=INK)).arrange(RIGHT, buff=0.2)

    def beat_whatif_left(self, c):
        self.play(FadeOut(self.slide_marks), FadeOut(self.why_note), FadeOut(self.ad_ghost[1]), run_time=c.t(0.06))
        fr, tag = self.wi_frame("WHAT IF?  AD ←")
        self.sfx("whoosh", -10)
        self.play(Create(fr), FadeIn(tag, shift=DOWN * 0.2), run_time=c.t(0.12))
        self.play(self.sD.animate.set_value(-2), run_time=c.t(0.2), rate_func=smooth)
        c.until(self.at(c, "ምርትም"))
        res = VGroup(lat("Y", 40, color=C_BAD, weight=BOLD), updown(False, s=0.2), lat("P", 40, color=C_BAD, weight=BOLD),
                     updown(False, s=0.2)).arrange(RIGHT, buff=0.15)
        self.frozen(self.readouts, Indicate(self.readouts[:2], color=C_BAD, scale_factor=1.12), run_time=0.5)
        rows = VGroup(self.verdict_row("B", "Y↑ P↑ ይላል"), self.verdict_row("C", "P↑ ይላል")).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        if PORTRAIT:
            blk = VGroup(res, rows).arrange(RIGHT, buff=0.5)
            fit(blk, M["note_w"])
            blk.move_to(M["note"] + DOWN * 0.45)
        else:
            blk = VGroup(res, rows).arrange(DOWN, buff=0.35).move_to(M["note"] + DOWN * 0.4)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ቢ እና"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rows], lag_ratio=0.4), run_time=c.t(0.14))
        self.wait(max(1 / 30, c.left(0.3)))
        self.wi1 = VGroup(fr, tag, blk)

    def beat_whatif_d(self, c, quick=False):
        if not quick:
            self.play(FadeOut(self.wi1), run_time=c.t(0.05))
            self.play(self.sD.animate.set_value(2), run_time=c.t(0.08))
        fr, tag = self.wi_frame("WHAT IF?  Y↑ P↓")
        self.sfx("whoosh", -10)
        self.play(Create(fr), FadeIn(tag, shift=DOWN * 0.2), run_time=c.t(0.1))
        gAS = self.ghost("AS", 0, "AS_1")
        self.add(gAS)
        c.until(self.at(c, "ሰፕላይ"))
        self.play(self.sS.animate.set_value(3), run_time=c.t(0.18), rate_func=smooth)
        need = VGroup(lat("AS →", 30, color=C_S, weight=BOLD), am("ያስፈልጋል", 26, color=C_S)).arrange(RIGHT, buff=0.15)
        c.until(self.at(c, "ጂ ግን") if not quick else self.at(c, "ወደ ግራ") - 0.8)
        g_no = VGroup(MathTex("G", font_size=40, color=C_G), MathTex(r"\not\Rightarrow", font_size=40, color=C_BAD),
                      lat("AS", 30, color=C_S, weight=BOLD)).arrange(RIGHT, buff=0.15)
        rowD = self.verdict_row("D", "AS መንቀሳቀስ አለበት" if not quick else "AS ያስፈልጋል")
        blk = VGroup(need, g_no, rowD).arrange(DOWN, buff=0.22)
        if PORTRAIT:
            blk = VGroup(VGroup(need, g_no).arrange(DOWN, buff=0.15), rowD).arrange(RIGHT, buff=0.4)
            fit(blk, M["note_w"])
            blk.move_to(M["note"] + DOWN * 0.45)
        else:
            blk.move_to(M["note"] + DOWN * 0.45)
        self.play(FadeIn(need, shift=UP * 0.2), FadeIn(g_no), run_time=0.45)
        self.sfx("pop", -12)
        self.play(self.sS.animate.set_value(0), FadeIn(rowD, shift=LEFT * 0.2), FadeOut(gAS), run_time=0.8 if quick else c.t(0.14))
        self.wi2 = VGroup(fr, tag, blk)
        if not quick:
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_tt_trap(self, c):
        self.play(FadeOut(self.gp2), run_time=0.25)
        self.beat_whatif_d(c, quick=True)
        c.until(self.at(c, "ወደ ግራ"))
        self.play(FadeOut(self.wi2), run_time=0.25)
        fr, tag = self.wi_frame("WHAT IF?  AD ←")
        self.play(Create(fr), FadeIn(tag), self.sD.animate.set_value(-2), run_time=0.9)
        rows = VGroup(self.verdict_row("B", "Y↓ P↓"), self.verdict_row("C", "Y↓ P↓")).arrange(RIGHT, buff=0.5)
        fit(rows, M["note_w"])
        rows.move_to(M["note"] + DOWN * 0.45)
        self.sfx("pop", -12)
        self.play(FadeIn(rows, shift=UP * 0.2), run_time=0.4)
        self.play(self.sD.animate.set_value(2), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ after the reveal
    def row_chip(self, i, content, color=C_BAD, size=None):
        """The options are long sentences, so the shared chip (which only uses the gap after the text) would be tiny.
        Here the chip may cover up to 60 % of a wrong row, right-aligned before the ✗ (the option was already read)."""
        row = self.opts[i]
        size = size or (24 if PORTRAIT else 26)
        g = am(content, size, color=INK) if isinstance(content, str) else VGroup(*content).arrange(RIGHT, buff=0.2)
        box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.4, height=row[0].height - 0.1,
                               stroke_color=color, stroke_width=3, fill_color=BG, fill_opacity=1)
        chip = VGroup(box, g.move_to(box))
        right_lim = row[0].get_right()[0] - (0.62 if PORTRAIT else 0.8)
        maxw = 0.6 * row[0].width
        if chip.width > maxw:
            chip.scale_to_fit_width(maxw)
        return chip.move_to([right_lim - chip.width / 2, row[0].get_y(), 0]).set_z_index(12)

    def beat_whynot(self, c):
        self.play(FadeOut(self.answer_grp[1]), run_time=0.25)
        self.beat_why_wrong(c, {"B": "AD ← ⇒ Y↓ P↓", "C": "Y↓ P↑ = AS ←", "D": "P↓ ⇒ AS → ያስፈልጋል"})
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 38
        body = [am("AD ብቻ ሲንቀሳቀስ  →  P እና Y አብረው", f, color=C_D, weight=BOLD),
                am("P እና Y ተቃራኒ  →  AS ተንቀሳቅሷል", f, color=C_S, weight=BOLD)]
        g = self.card("የፈተና ምክር", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for marker, b in zip(("ዲማንድ", "በተቃራኒ"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


def eq_g_grow(eq):
    return eq[6].animate.scale(1.5).set_color(C_G)


VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["G የ AD አካል ነው (C + I + G + NX)", "G ↑  →  AD ወደ ቀኝ ይሄዳል", "Y ↑ እና P ↑ — ሁለቱም ይጨምራሉ"]


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.1))
            self.beat_brand(c, frac=0.6)
        self.build_question(Q, highlight=("exogenous",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.beat_highlight_word(c, frac=0.3)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("exo") as c:
            self.clear(c.t(0.06))
            self.beat_exo(c)
        with self.cue("endo") as c:
            self.beat_endo(c)
        with self.cue("ad_def") as c:
            self.clear(c.t(0.05))
            self.beat_ad_def(c)
        with self.cue("g_grow") as c:
            self.beat_g_grow(c)
        with self.cue("graph") as c:
            self.beat_graph(c)
        with self.cue("shift") as c:
            self.beat_shift(c)
        with self.cue("slide") as c:
            self.beat_slide(c)
        with self.cue("why_up") as c:
            self.beat_why_up(c)
        with self.cue("whatif_left") as c:
            self.beat_whatif_left(c)
        with self.cue("whatif_d") as c:
            self.beat_whatif_d(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:
                r.set_opacity(1)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "aggregate supply-ን ምን ይቀይረዋል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c, f=0.8)
        self.build_question(Q, highlight=("exogenous",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=c.left(0.7))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_shift") as c:
            self.clear(0.3)
            self.beat_shift(c, quick=True)
        with self.cue("tt_trap") as c:
            self.beat_tt_trap(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 3", 60, weight=BOLD, color=C_ACCENT)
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
