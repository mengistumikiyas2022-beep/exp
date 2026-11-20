"""2017 E.C. Maths (Natural Science) · Question 2 — f(x) = (1 − 2x)^(1/2), f'(x) = ?  (answer D: −1/√(1 − 2x))

What the animation shows (numbers are for the picture only):
    * hook: the "easy" outer derivative 1/(2√(1−2x)) is written, then a blue "× ?" box: what about the inside?
    * two machines in series: x → [inner: u = 1 − 2x] → u → [outer: √u] → f, each with a gear whose angle is
      proportional to the change of its output (one full turn = 0.01). Nudge x by dx = 0.01 at x = 0:
      x 0.000 → 0.010 (crank: 1 turn), u 1.000 → 0.980 (inner gear: 2 turns BACKWARDS = ×(−2)),
      f 1.000 → 0.990 (outer gear: ≈ 1 turn backwards = ×½ of du, since 1/(2√u) = ½ at u = 1).
      Live readouts x, u, f and dx, du, df.  df/dx = ½ · (−2) = −1 = f'(0).
    * the general chain: f'(x) = 1/(2√(1−2x)) · (−2) = −1/√(1−2x): the 2s cancel, the minus stays.
    * graph of f on −4 ≤ x ≤ 0.5 with a tangent line sliding from x = −4 to x = 0.3; the measured slope readout
      (central difference) equals −1/√(1−2x) (−0.33 → −1.58) and is always negative → A and C (positive) are out.
      At x = 0 the slope is −1; option B gives −½ there: its red dashed line is visibly too shallow → B is out.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (picture, formulas, subtitles)
C_X = "#4ADE80"       # x and dx                          -> green
C_IN = C_VX           # inner function u = 1 − 2x, (−2)   -> blue
C_OUT = "#FB923C"     # outer function √u, 1/(2√u)        -> orange
C_F = C_ACC           # f, df, the derivative / slope     -> yellow

_vs.SUB_COLOURS += [(r"\binner\b|ውስጡ(ን)?|−2·dx|\(−2\)", C_IN), (r"\bouter\b|ውጩ|1/\(2√u\)", C_OUT),
                    (r"\bslope\b|\btangent\b", C_F), (r"\bdx\b", C_X)]

DX = 0.01             # the nudge


def f(x):
    return np.sqrt(max(1e-9, 1 - 2 * x))


def fp(x):
    return -1 / f(x)


def sq_color(m, inner=C_IN, outer=C_OUT):
    """colour a single-string MathTex that ENDS in \\sqrt{1 - 2x}: radical (2 glyphs) outer, '1-2x' (4 glyphs) inner."""
    g = m[0]
    g[-4:].set_color(inner)
    g[-6:-4].set_color(outer)
    return m


def tag(text, color, size=26, maker=None):
    t = (maker or lat)(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.22, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
    return VGroup(box, t.move_to(box))


def gear(r, color, n=10):
    """a toothed wheel with a white marker dot, so the turns can be counted."""
    step = TAU / n
    pts = []
    for i in range(n):
        a = i * step
        for rr, da in ((r, 0.0), (r * 1.28, 0.18), (r * 1.28, 0.42), (r, 0.6)):
            pts.append(rr * np.array([np.cos(a + da * step), np.sin(a + da * step), 0]))
    body = Polygon(*pts, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.22)
    hub = Circle(radius=r * 0.32, stroke_color=color, stroke_width=3, fill_color=BG, fill_opacity=1)
    mark = Dot(RIGHT * r * 0.7, radius=r * 0.13, color=WHITE)
    return VGroup(body, hub, mark)


def spin(g, angle_fn):
    """rotate gear g so that its angle always equals angle_fn() (clockwise for positive turns)."""
    g.ang = angle_fn()

    def upd(m):
        a = angle_fn()
        m.rotate(a - m.ang, about_point=m[1].get_center())
        m.ang = a
    g.add_updater(upd)
    return g


def readout(label_tex, color, fn, size=40, places=3, sign=False):
    lbl = MathTex(label_tex, font_size=size, color=color)
    num = DecimalNumber(fn(), num_decimal_places=places, include_sign=sign, font_size=size, color=color)
    num.add_updater(lambda m: m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15))
    num.update()
    return VGroup(lbl, num)


def math_row(parts, fs, buff=0.14):
    """a stem line mixing Latin text and LaTeX: parts = [("t", "Let"), ("m", "f(x) = ...")]."""
    out = VGroup()
    for kind, s in parts:
        out.add(lat(s, fs, weight=BOLD) if kind == "t" else MathTex(s, font_size=fs * 1.3))
    return out.arrange(RIGHT, buff=buff)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def clear(self, rt=0.5, keep=()):
        for m in [m for m in self.mobjects if isinstance(m, ValueTracker)]:
            self.remove(m)
        super().clear(rt, keep)

    # ---------------------------------------------------------------- question card: LaTeX stem + LaTeX options
    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        f_body, f_opt = round(L["body"] * k), round(L["opt"] * k)
        badge = self.badge(self.BADGE)
        # the verbatim stem, typeset: "Let $f(x) = (1 - 2x)^\frac{1}{2}$. Then what is the values of $f'(x)$?"
        l1 = math_row([("t", "Let"), ("m", r"f(x) = (1 - 2x)^{\frac{1}{2}}"), ("t", ".")], f_body, buff=0.16)
        l1[2].align_to(l1[0], DOWN)
        l2 = math_row([("t", "Then what is the values of"), ("m", r"f'(x)"), ("t", "?")], f_body)
        l2[2].align_to(l2[0], DOWN)
        if PORTRAIT:
            stem = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        else:
            stem = VGroup(VGroup(l1, l2).arrange(RIGHT, buff=0.22, aligned_edge=DOWN))
        fit(stem, W)
        l2[1].set_color(C_F)
        self.q_hl = VGroup(l2[1])
        self.q_f = l1[1]
        # options in a 2×2 grid (A B / C D): the fractions are tall, so this keeps them big
        gap = 0.14 if PORTRAIT else 0.24
        cw = W if PORTRAIT else (W - gap) / 2      # 9:16: one option per row (full width), 16:9: 2×2 grid
        bodies = [VGroup(MathTex(t.strip("$"), font_size=f_opt * (2.2 if PORTRAIT else 2.3))) for t in q["options"].values()]
        h = max(b.height for b in bodies) + 0.4
        rows = VGroup()
        for letter, body in zip(q["options"], bodies):
            lt = lat(letter, f_opt + 8, color=C_ACCENT, weight=BOLD)
            box = RoundedRectangle(corner_radius=0.14, width=cw, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.3 if PORTRAIT else 0.45).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        if PORTRAIT:
            rows.arrange(DOWN, buff=gap)
        else:
            rows.arrange_in_grid(2, 2, buff=(gap, gap))
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        return card

    # ---------------------------------------------------------------- hook: the outer part is easy… the inside?
    def beat_hook(self, c, f=1.0):
        fs = 96 if not PORTRAIT else 80
        eq = sq_color(MathTex(r"f(x) = \sqrt{1 - 2x}", font_size=fs))
        title = am("ውስጡስ?", L["title"] + 6, weight=BOLD, color=C_IN)
        d = MathTex(r"f'(x) = ", r"\frac{1}{2\sqrt{1 - 2x}}", font_size=fs * 0.8)
        d[1][-4:].set_color(C_IN)
        d[1][:-4].set_color(C_OUT)
        qbox = VGroup(MathTex(r"\times", font_size=fs * 0.8, color=C_IN),
                      MathTex("?", font_size=fs, color=C_IN))
        qbox.arrange(RIGHT, buff=0.15)
        frame = DashedVMobject(SurroundingRectangle(qbox[1], color=C_IN, buff=0.18, corner_radius=0.1), num_dashes=24)
        qgrp = VGroup(qbox, frame)
        line2 = VGroup(d, qgrp).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            title.move_to([L["cx"], 4.3, 0])
            eq.move_to([L["cx"], 2.6, 0])
            fit(line2, L["max_w"]).move_to([L["cx"], 0.4, 0])
        else:
            title.move_to([0, 3.0, 0])
            eq.move_to([0, 1.3, 0])
            line2.move_to([0, -0.9, 0])
        ok = tag("outer ✓", C_OUT, 26).next_to(eq, RIGHT, buff=0.35) if not PORTRAIT else \
            tag("outer ✓", C_OUT, 26).next_to(eq, DOWN, buff=0.3).align_to(eq[0][-6], LEFT)
        ar_in = CurvedArrow(eq[0][-4:].get_bottom() + DOWN * 0.1, frame.get_top() + UP * 0.1,
                            angle=-PI / 3 if not PORTRAIT else -PI / 4, color=C_IN, stroke_width=5, tip_length=0.22)
        self.sfx("whoosh", -8)
        self.play(FadeIn(eq, scale=1.1), run_time=min(0.5, c.t(0.1)))
        self.play(FadeIn(title, shift=DOWN * 0.3), Indicate(eq[0][-4:], color=C_IN, scale_factor=1.25),
                  run_time=min(0.6, c.t(0.12)))
        self.play(FadeIn(ok, scale=0.7), Write(d), run_time=c.t(0.25 * f))
        c.until(c.onset(1, 0.55) - 0.15)
        self.sfx("pop", -10)
        self.play(Create(ar_in), FadeIn(qgrp, scale=0.6), run_time=c.t(0.12))
        self.play(Wiggle(qgrp, scale_value=1.3), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, eq, d, qgrp, ok, ar_in)

    # ---------------------------------------------------------------- trap: only the outer derivative → not listed → A?
    def beat_trap(self, c):
        hasty = MathTex(r"f'(x) \overset{?}{=} \frac{1}{2\sqrt{1 - 2x}}", font_size=46)
        hasty[0][-4:].set_color(C_IN)
        hasty[0][-9:-4].set_color(C_OUT)
        note = am("የ √ ብቻ derivative", 24, color=C_OUT, weight=BOLD)
        inner = VGroup(hasty, note).arrange(DOWN, buff=0.2)
        box = SurroundingRectangle(inner, buff=0.25, corner_radius=0.18, color=C_ACC, stroke_width=3,
                                   fill_color=BG, fill_opacity=0.95)
        bubble = VGroup(box, inner).set_z_index(12)
        rows = self.opts
        bubble.move_to([rows.get_right()[0] - bubble.width / 2 - 0.2, 0, 0]).align_to(self.q_badge, UP)
        self.sfx("pop", -10)
        self.play(FadeIn(bubble, shift=LEFT * 0.3), run_time=c.t(0.14))
        c.until(c.onset(1, 0.42) - 0.1)
        for r in rows:   # look for it among the options… nowhere
            self.play(r[0].animate.set_stroke(C_ACC, width=5), run_time=0.16)
            self.play(r[0].animate.set_stroke(DIM, width=2.5), run_time=0.12)
        nope = tag("✗  ምርጫ ውስጥ የለም", C_BAD, 24, maker=am).next_to(bubble, DOWN, buff=0.12).align_to(bubble, RIGHT)
        nope.set_z_index(12)
        self.sfx("wrong", -12)
        self.play(FadeIn(nope, scale=0.7), Wiggle(bubble[1][0]), run_time=c.t(0.12))
        c.until(c.onset(2, 0.72) - 0.1)
        A = rows[0]
        ar = CurvedArrow(bubble.get_left() + DOWN * 0.2, A[2].get_right() + RIGHT * 1.4, angle=-PI / 4,
                         color=C_ACC, stroke_width=5, tip_length=0.22).set_z_index(12)
        qm = lat("?", 60, color=C_ACC, weight=BOLD).next_to(A[2], RIGHT, buff=0.5)
        self.sfx("boing", -12)
        self.play(Create(ar), A[0].animate.set_stroke(C_ACC, width=5), FadeIn(qm, scale=0.4), run_time=c.t(0.12))
        self.play(Wiggle(qm, scale_value=1.4), run_time=max(1 / 30, c.left(0.6)))

    # ---------------------------------------------------------------- the two machines
    def build_machines(self):
        self.xt = xt = ValueTracker(0.0)
        X = xt.get_value
        U = lambda: 1 - 2 * X()
        Fv = lambda: f(X())
        K = TAU / DX       # one full turn per 0.01 of change

        def machine(label, sub, color, wh, fs):
            box = RoundedRectangle(corner_radius=0.2, width=wh[0], height=wh[1], stroke_color=color, stroke_width=6,
                                   fill_color=C_CARD, fill_opacity=1)
            lab = MathTex(label, font_size=fs, color=color)
            sb = am(sub, 24, color=color)
            return VGroup(box, VGroup(lab, sb).arrange(DOWN, buff=0.12).move_to(box))

        def node(tex, color):
            return VGroup(Circle(radius=0.42, stroke_color=color, stroke_width=5, fill_color=C_CARD, fill_opacity=1),
                          MathTex(tex, font_size=50, color=color))

        dx = readout("dx =", C_X, lambda: X(), size=36, sign=True)
        du = readout("du =", C_IN, lambda: U() - 1, size=36, sign=True)
        df = readout("df =", C_F, lambda: Fv() - 1, size=36, sign=True)
        mi = tag("× (−2)", C_IN, 30)
        mo = tag("× 1/(2√u) = ½", C_OUT, 28)
        if PORTRAIT:
            col, gx = -1.2, 1.15
            P = dict(x=(col, 4.8), inner=(col, 3.3), u=(col, 1.85), outer=(col, 0.4), f=(col, -1.05))
            inner = machine(r"u = 1 - 2x", "ውስጡ · inner", C_IN, (3.6, 1.3), 56).move_to([*P["inner"], 0])
            outer = machine(r"\sqrt{u}", "ውጩ · outer", C_OUT, (3.6, 1.3), 56).move_to([*P["outer"], 0])
            rx = readout("x =", C_X, X, size=48).move_to([*P["x"], 0])
            ru = readout("u =", C_IN, U, size=48).move_to([*P["u"], 0])
            rf = readout("f =", C_F, Fv, size=48).move_to([*P["f"], 0])
            chain = (rx, inner, ru, outer, rf)
            arrows = VGroup(*[Arrow(m1.get_bottom() + DOWN * 0.06, m2.get_top() + UP * 0.06, buff=0, color=DIM,
                                    stroke_width=5, max_tip_length_to_length_ratio=0.35)
                              for m1, m2 in zip(chain[:-1], chain[1:])])
            nodes = VGroup()
            r = 0.36
            gpos = [(-2.95, P["x"][1]), (gx, P["inner"][1]), (gx, P["outer"][1])]   # x crank left of its readout
            for d, k in ((dx, "x"), (du, "u"), (df, "f")):
                d.move_to([1.5, P[k][1], 0])
            mi = tag("× (−2)", C_IN, 26)
            mi.move_to([2.9 - mi.width / 2, P["inner"][1], 0])
            mo.move_to([2.9 - mo.width / 2, P["outer"][1] - 0.78, 0])
        else:
            y = 1.3
            P = dict(x=(-6.15, y), inner=(-2.9, y), outer=(2.35, y), f=(6.0, y))
            inner = machine(r"u = 1 - 2x", "ውስጡ · inner", C_IN, (3.8, 1.65), 60).move_to([*P["inner"], 0])
            outer = machine(r"\sqrt{u}", "ውጩ · outer", C_OUT, (2.8, 1.65), 60).move_to([*P["outer"], 0])
            nx = node("x", C_X).move_to([*P["x"], 0])
            nf = node("f", C_F).move_to([*P["f"], 0])
            nodes = VGroup(nx, nf)
            arrows = VGroup(Arrow(nx.get_right(), inner.get_left(), buff=0.1, color=DIM, stroke_width=6),
                            Arrow(inner.get_right(), outer.get_left(), buff=0.1, color=DIM, stroke_width=6),
                            Arrow(outer.get_right(), nf.get_left(), buff=0.1, color=DIM, stroke_width=6))
            ul = MathTex("u", font_size=46, color=C_IN).next_to(arrows[1], UP, buff=0.1)
            nodes.add(ul)
            yr, yd = y - 1.4, y - 2.15
            rx = readout("x =", C_X, X, size=42).move_to([-5.55, yr, 0])
            ru = readout("u =", C_IN, U, size=42).move_to([arrows[1].get_x(), yr, 0])
            rf = readout("f =", C_F, Fv, size=42).move_to([5.55, yr, 0])
            for d, x_ in ((dx, -5.55), (du, arrows[1].get_x()), (df, 5.55)):
                d.move_to([x_, yd, 0])
            mi.move_to([P["inner"][0], (yr + yd) / 2, 0])
            mo.move_to([P["outer"][0] + 0.45, (yr + yd) / 2, 0])
            r = 0.55
            gpos = [(P["x"][0], y + 1.55), (P["inner"][0], y + 1.55), (P["outer"][0], y + 1.55)]
        gX = spin(gear(r, C_X).move_to([*gpos[0], 0]), lambda: -K * X())
        gU = spin(gear(r, C_IN).move_to([*gpos[1], 0]), lambda: -K * (U() - 1))
        gF = spin(gear(r, C_OUT).move_to([*gpos[2], 0]), lambda: -K * (Fv() - 1))
        for d in (dx, du, df):
            d[1].update()
        self.M = dict(inner=inner, outer=outer, rx=rx, ru=ru, rf=rf, arrows=arrows, nodes=nodes, gX=gX, gU=gU, gF=gF,
                      P=P)
        self.D = dict(dx=dx, du=du, df=df, mi=mi, mo=mo)

    def show_machines(self, rt):
        M = self.M
        parts = [M["rx"], M["inner"], M["ru"], M["outer"], M["rf"]] if PORTRAIT else \
            [M["nodes"][0], M["inner"], M["nodes"][2], M["outer"], M["nodes"][1]]
        seq = []
        for i, p in enumerate(parts):
            seq.append(FadeIn(p, scale=0.9))
            if i < len(M["arrows"]):
                seq.append(GrowArrow(M["arrows"][i]))
        extra = [] if PORTRAIT else [FadeIn(VGroup(M["rx"], M["ru"], M["rf"]), shift=UP * 0.15)]
        self.play(LaggedStart(*seq, lag_ratio=0.15), FadeIn(VGroup(M["gX"], M["gU"], M["gF"])), *extra, run_time=rt)

    def beat_machines(self, c):
        self.build_machines()
        M = self.M
        head = VGroup(MathTex("x", font_size=44, color=C_X), MathTex(r"\rightarrow", font_size=44, color=DIM),
                      MathTex("u", font_size=44, color=C_IN), MathTex(r"\rightarrow", font_size=44, color=DIM),
                      MathTex("f", font_size=44, color=C_F)).arrange(RIGHT, buff=0.25)
        head.move_to([-0.3, 3.4, 0]) if not PORTRAIT else head.move_to([L["cx"], 5.6, 0])
        self.sfx("whoosh", -10)
        self.show_machines(c.t(0.3))
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        c.until(c.onset(1, 0.4) - 0.1)
        self.sfx("pop", -12)
        self.play(Indicate(M["inner"], color=C_IN, scale_factor=1.08), run_time=c.t(0.14))
        c.until(c.onset(2, 0.75) - 0.1)
        self.sfx("pop", -12)
        self.play(Indicate(M["outer"], color=C_OUT, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))
        self.m_head = head

    def nudge(self, rt, to=DX):
        self.play(self.xt.animate.set_value(to), run_time=rt, rate_func=smooth)

    def beat_nudge(self, c):
        D, M = self.D, self.M
        if PORTRAIT:
            hand = Arrow(M["rx"].get_top() + UP * 0.55, M["rx"].get_top() + UP * 0.02, buff=0, color=C_X,
                         stroke_width=7, max_tip_length_to_length_ratio=0.4)
        else:
            nx = M["nodes"][0]
            hand = Arrow(nx.get_center() + LEFT * 0.75 + DOWN * 0.72, nx.get_center() + RIGHT * 0.75 + DOWN * 0.72,
                         buff=0, color=C_X, stroke_width=7, max_tip_length_to_length_ratio=0.3)
        self.play(FadeIn(D["dx"]), FadeIn(D["du"]), GrowArrow(hand), run_time=c.t(0.08))
        self.sfx("tick", -8)
        self.nudge(c.t(0.3))
        c.until(c.onset(1, 0.45) - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(D["mi"], scale=0.7), Indicate(D["du"], color=C_IN, scale_factor=1.15), run_time=c.t(0.12))
        c.until(c.onset(2, 0.7) - 0.1)
        # replay: watch the blue gear go backwards, twice as far
        self.play(self.xt.animate.set_value(0), run_time=min(0.6, c.left(0.2)))
        self.sfx("boing", -12)
        self.play(self.xt.animate.set_value(DX), Circumscribe(M["gU"], color=C_IN, shape=Circle),
                  run_time=max(1 / 30, c.left(0.75)), rate_func=smooth)
        self.nudge_hand = hand

    def beat_outer(self, c):
        D, M = self.D, self.M
        self.play(FadeIn(D["df"]), M["outer"][0].animate.set_stroke(width=8), run_time=c.t(0.08))
        self.play(self.xt.animate.set_value(0), run_time=c.t(0.08))
        self.sfx("tick", -8)
        self.play(self.xt.animate.set_value(DX), Circumscribe(M["gF"], color=C_OUT, shape=Circle), run_time=c.t(0.3),
                  rate_func=smooth)
        c.until(c.onset(1, 0.5) - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(D["mo"], scale=0.7), run_time=c.t(0.1))
        c.until(c.onset(2, 0.8) - 0.1)
        self.play(Indicate(D["mo"], color=C_OUT, scale_factor=1.15), Indicate(D["df"], color=C_F, scale_factor=1.15),
                  run_time=max(1 / 30, c.left(0.7)))

    def chain_lines(self, fs):
        l1 = MathTex(r"\frac{df}{dx}", "=", r"\tfrac{1}{2}", r"\times", "(-2)", "=", "-1", font_size=fs)
        l1[0].set_color(C_F); l1[2].set_color(C_OUT); l1[4].set_color(C_IN); l1[6].set_color(C_F)
        l2 = MathTex(r"f'(x)", "=", r"\frac{1}{2\sqrt{1-2x}}", r"\cdot", "(-2)", "=", r"-\frac{1}{\sqrt{1-2x}}",
                     font_size=fs)
        l2[0].set_color(C_F); l2[2].set_color(C_OUT); l2[4].set_color(C_IN); l2[6].set_color(C_F)
        return l1, l2

    def cancel_marks(self, l2):
        two_a, two_b = l2[2][2], l2[4][2]
        st = VGroup(*[Line(m.get_corner(DL) + DL * 0.06, m.get_corner(UR) + UR * 0.06, color=C_BAD, stroke_width=6)
                      for m in (two_a, two_b)])
        return st, l2[4][1], l2[6][0]

    def beat_chain(self, c):
        M, D = self.M, self.D
        l1, l2 = self.chain_lines(60)
        y = -1.85
        l1.move_to([0, y, 0])
        l2.move_to([0, y - 0.05, 0])
        fit(l2, 12.4)
        self.play(FadeOut(VGroup(D["dx"], D["du"], D["df"], self.nudge_hand)), run_time=c.t(0.06))
        self.play(Write(VGroup(l1[0], l1[1])), run_time=c.t(0.08))
        self.play(TransformFromCopy(D["mo"], l1[2]), run_time=c.t(0.1))
        self.play(FadeIn(l1[3]), TransformFromCopy(D["mi"], l1[4]), run_time=c.t(0.1))
        self.sfx("ding", -10)
        self.play(FadeIn(l1[5]), FadeIn(l1[6], scale=1.4), run_time=c.t(0.08))
        c.until(c.onset(2, 0.5) - 0.1)
        self.play(FadeOut(l1, shift=UP * 0.3), FadeIn(l2, shift=UP * 0.3), run_time=c.t(0.1))
        st, minus_in, minus_out = self.cancel_marks(l2)
        c.until(c.onset(3, 0.7) - 0.1)
        self.sfx("pop", -10)
        self.play(Create(st), run_time=c.t(0.08))
        self.play(Indicate(minus_in, color=C_BAD, scale_factor=2.0), Indicate(minus_out, color=C_BAD, scale_factor=2.0),
                  run_time=max(1 / 30, c.left(0.7)))

    def beat_tt_chain(self, c):
        """TikTok: machines + nudge + the whole chain in one cue."""
        self.build_machines()
        M, D = self.M, self.D
        self.sfx("whoosh", -10)
        self.show_machines(c.t(0.12))
        self.play(FadeIn(D["dx"]), FadeIn(D["du"]), FadeIn(D["df"]), run_time=c.t(0.04))
        self.sfx("tick", -8)
        self.nudge(c.t(0.16))
        self.play(FadeIn(D["mo"], scale=0.7), Indicate(M["outer"], color=C_OUT, scale_factor=1.06), run_time=c.t(0.08))
        c.until(c.onset(1, 0.42) - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(D["mi"], scale=0.7), Indicate(M["inner"], color=C_IN, scale_factor=1.06), run_time=c.t(0.08))
        c.until(c.onset(2, 0.6) - 0.1)
        _, l2 = self.chain_lines(46)
        fit(l2, L["max_w"]).move_to([L["cx"], -1.95, 0])
        self.play(TransformFromCopy(D["mo"], l2[2]), TransformFromCopy(D["mi"], l2[4]),
                  FadeIn(VGroup(l2[0], l2[1], l2[3])), run_time=c.t(0.1))
        self.play(FadeIn(l2[5]), FadeIn(l2[6], scale=1.3), run_time=c.t(0.06))
        st, minus_in, minus_out = self.cancel_marks(l2)
        self.sfx("pop", -10)
        self.play(Create(st), run_time=c.t(0.05))
        self.play(Indicate(minus_in, color=C_BAD, scale_factor=2.0), Indicate(minus_out, color=C_BAD, scale_factor=2.0),
                  run_time=max(1 / 30, c.left(0.7)))

    # ---------------------------------------------------------------- the graph with a sliding tangent
    def build_graph(self):
        if PORTRAIT:
            ax = Axes(x_range=[-4, 0.5, 1], y_range=[0, 3, 1], x_length=6.2, y_length=4.8,
                      axis_config=dict(color=DIM, include_tip=False, font_size=24),
                      x_axis_config=dict(numbers_to_include=[-4, -3, -2, -1]),
                      y_axis_config=dict(numbers_to_include=[1, 2, 3])).move_to([L["cx"], 2.6, 0])
        else:
            ax = Axes(x_range=[-4, 0.5, 1], y_range=[0, 3, 1], x_length=8.6, y_length=5.4,
                      axis_config=dict(color=DIM, include_tip=False, font_size=24),
                      x_axis_config=dict(numbers_to_include=[-4, -3, -2, -1]),
                      y_axis_config=dict(numbers_to_include=[1, 2, 3])).move_to([-2.2, 0.5, 0])
        zero = MathTex("0", font_size=24, color=DIM).next_to(ax.c2p(0, 0), DOWN, buff=0.18)
        curve = ax.plot(lambda x: f(x), x_range=[-4, 0.5, 0.01], color=WHITE, stroke_width=5)
        cl = MathTex(r"f(x) = \sqrt{1 - 2x}", font_size=42)
        sq_color(cl)
        cl.move_to(ax.c2p(-1.6, 3.0)).shift(UP * 0.1)
        xt = self.gt = ValueTracker(-4.0)
        X = xt.get_value

        def slope_meas():
            h = 1e-4
            return (f(X() + h) - f(X() - h)) / (2 * h)

        def mk_tan():
            p = ax.c2p(X(), f(X()))
            q = ax.c2p(X() + 1, f(X()) + slope_meas())
            d = (q - p) / np.linalg.norm(q - p)
            return Line(p - d * 1.35, p + d * 1.35, color=C_F, stroke_width=7)
        tan = always_redraw(mk_tan)
        dot = always_redraw(lambda: Dot(ax.c2p(X(), f(X())), radius=0.1, color=C_F).set_z_index(5))
        rx = readout("x =", C_X, X, size=38, places=2)
        rs = readout(r"\text{slope} =", C_F, slope_meas, size=38, places=2)
        rfml = readout(r"-\frac{1}{\sqrt{1-2x}} =", C_F, lambda: fp(X()), size=38, places=2)
        if PORTRAIT:
            panel = VGroup(rx, rs).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([L["cx"], -0.85, 0])
        else:
            panel = VGroup(rx, rs, rfml).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([4.75, 2.0, 0])
        for g in panel:
            g[1].update()
        self.G = dict(ax=ax, zero=zero, curve=curve, cl=cl, tan=tan, dot=dot, panel=panel, rs=rs, rfml=rfml)

    def show_graph(self, rt):
        G = self.G
        self.play(Create(G["ax"]), FadeIn(G["zero"]), run_time=rt * 0.35)
        self.play(Create(G["curve"]), FadeIn(G["cl"]), run_time=rt * 0.65)

    def beat_graph(self, c, tiktok=False):
        self.build_graph()
        G = self.G
        self.show_graph(c.t(0.16 if not tiktok else 0.2))
        self.add(G["tan"], G["dot"])
        self.play(FadeIn(G["panel"]), Flash(G["dot"].get_center(), color=C_F), run_time=c.t(0.06))
        c.until(c.onset(1, 0.3) - 0.1)
        self.sfx("whoosh", -12)
        self.play(self.gt.animate.set_value(0.3), run_time=c.t(0.32 if not tiktok else 0.4), rate_func=smooth)
        neg = tag("slope < 0  (always)", C_F, 26)
        neg.next_to(G["panel"], DOWN, buff=0.4).align_to(G["panel"], LEFT) if not PORTRAIT else \
            neg.next_to(G["panel"], DOWN, buff=0.3).set_x(L["cx"])
        self.sfx("ding", -10)
        self.play(FadeIn(neg, scale=0.7), Indicate(G["rs"], color=C_F), run_time=c.t(0.08))
        self.neg = neg
        if tiktok:
            self.play(self.gt.animate.set_value(-3.0), run_time=max(1 / 30, c.left(0.7)), rate_func=there_and_back)
            return
        c.until(c.onset(3, 0.8) - 0.1)
        kills = VGroup()
        for L_, tex in (("A", r"\frac{1}{\sqrt{1-2x}} > 0"), ("C", r"\tfrac{1}{2}\sqrt{1-2x} > 0")):
            row = VGroup(lat(L_, 30, color=C_ACCENT, weight=BOLD), MathTex(tex, font_size=34, color=C_BAD),
                         x_mark(r=0.2)).arrange(RIGHT, buff=0.25)
            kills.add(row)
        kills.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(neg, DOWN, buff=0.35).align_to(neg, LEFT)
        self.sfx("wrong", -12)
        self.play(LaggedStart(*[FadeIn(k, shift=LEFT * 0.2) for k in kills], lag_ratio=0.4),
                  run_time=max(1 / 30, c.left(0.6)))
        self.kills = kills

    def beat_graphB(self, c):
        G = self.G
        ax = G["ax"]
        self.play(self.gt.animate.set_value(0.0), FadeOut(self.kills), FadeOut(self.neg), run_time=c.t(0.2))
        p = ax.c2p(0, 1)
        d1 = ax.c2p(1, 1 - 0.5) - p
        d1 = d1 / np.linalg.norm(d1)
        bl = DashedLine(p - d1 * 1.6, p + d1 * 1.6, color=C_BAD, stroke_width=6, dash_length=0.12)
        ylab = tag("x = 0 :  slope = −1", C_F, 26).next_to(G["panel"], DOWN, buff=0.4).align_to(G["panel"], LEFT)
        self.sfx("ding", -10)
        self.play(FadeIn(ylab, scale=0.8), Indicate(G["rfml"], color=C_F), run_time=c.t(0.12))
        c.until(c.onset(1, 0.45) - 0.1)
        blab = VGroup(lat("B", 30, color=C_ACCENT, weight=BOLD),
                      MathTex(r"-\tfrac{1}{2}\sqrt{1-0} = -\tfrac{1}{2}", font_size=34, color=C_BAD), x_mark(r=0.2))
        blab.arrange(RIGHT, buff=0.25).next_to(ylab, DOWN, buff=0.35).align_to(ylab, LEFT)
        self.sfx("pop", -10)
        self.play(Create(bl), FadeIn(blab[:2], shift=LEFT * 0.2), run_time=c.t(0.18))
        c.until(c.onset(2, 0.75) - 0.1)
        self.sfx("wrong", -12)
        self.play(FadeIn(blab[2], scale=0.5), Wiggle(bl), run_time=max(1 / 30, c.left(0.6)))

    # ---------------------------------------------------------------- why the others fail
    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        reasons = {0: am("− ረሳ", 24, color=C_BAD, weight=BOLD), 1: am("√ ከላይ ቀረ", 24, color=C_BAD, weight=BOLD),
                   2: am("√ ከላይ ቀረ", 24, color=C_BAD, weight=BOLD)}
        chips = VGroup()
        for i, t in reasons.items():
            row = self.opts[i]
            box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.2, stroke_color=C_BAD,
                                   stroke_width=2, fill_color=BG, fill_opacity=0.9)
            chip = VGroup(box, t.move_to(box))
            chip.move_to(row[0].get_corner(UR) + LEFT * (chip.width / 2 + 0.75))   # straddles the row's top edge
            chips.add(chip.set_z_index(11))
        for k, i in enumerate((0, 1, 2)):
            if k < 2:   # A on the 1st phrase, B and C together on the 2nd
                c.until(c.onset(k, (0.04, 0.3)[k]) - 0.05)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(row.animate.set_opacity(1), FadeIn(chips[k], shift=LEFT * 0.2),
                      Indicate(marks[i], color=C_BAD, scale_factor=1.4), run_time=0.45)
        # B and C: the power ½ was kept — the √ is still upstairs
        self.play(*[Indicate(self.opts[i][2], color=C_BAD, scale_factor=1.12) for i in (1, 2)],
                  run_time=min(0.8, max(1 / 30, c.left(0.5))))
        self.wait(max(0, c.left(0.3)))

    def tip_lines(self, short=False):
        w1 = VGroup(am("የውጩ", 40, color=C_OUT, weight=BOLD), am("derivative", 36, color=INK),
                    MathTex(r"\times", font_size=48), am("የውስጡ", 40, color=C_IN, weight=BOLD),
                    am("derivative", 36, color=INK)).arrange(RIGHT, buff=0.2)
        if PORTRAIT:   # two short lines read bigger on a phone than one long squeezed line
            w1 = VGroup(VGroup(*w1[:3]).arrange(RIGHT, buff=0.2), VGroup(*w1[3:]).arrange(RIGHT, buff=0.2)
                        ).arrange(DOWN, buff=0.2)
        eq = MathTex(r"\frac{1}{2\sqrt{u}}", r"\times", "(-2)", font_size=56)
        eq[0].set_color(C_OUT); eq[2].set_color(C_IN)
        w3 = am("ውስጡን አትርሱ!", 40, color=C_IN, weight=BOLD)
        return [w1, eq, w3] if not short else [w1, w3]


VERDICT = {"A": False, "B": False, "C": False, "D": True}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=())
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_f, color=C_OUT, scale_factor=1.1), run_time=c.t(0.12))
            self.play(Indicate(self.q_hl, color=C_F, scale_factor=1.4), run_time=c.left(0.7))
        for cid, idx in (("optAB", (0, 1)), ("optCD", (2, 3))):
            with self.cue(cid) as c:
                for n, i in enumerate(idx):
                    c.until(c.onset(n * 2, 0.03 + 0.48 * n) - 0.05)
                    row = self.opts[i]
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
        with self.cue("machines") as c:
            self.clear(c.t(0.06))
            self.beat_machines(c)
        with self.cue("nudge") as c:
            self.beat_nudge(c)
        with self.cue("outer") as c:
            self.beat_outer(c)
        with self.cue("chain") as c:
            self.beat_chain(c)
        with self.cue("graph") as c:
            self.clear(c.t(0.06))
            self.beat_graph(c)
        with self.cue("graphB") as c:
            self.beat_graphB(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_lines())
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3 · scalar vs vector")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c, f=0.6)
        self.build_question(Q, highlight=())
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.08))
            self.play(Indicate(self.q_hl, color=C_F, scale_factor=1.4), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_chain") as c:
            self.clear(0.3)
            self.beat_tt_chain(c)
        with self.cue("tt_graph") as c:
            self.clear(c.t(0.05))
            self.beat_graph(c, tiktok=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_lines(short=True))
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
