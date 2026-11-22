"""2017 E.C. Physics · Question 6 — the magnetic field of a long straight current-carrying wire forms concentric
circles around the wire (answer B). Its size is B = μ₀I / (2πr): B ∝ I and B ∝ 1/r, and at every point B ⊥ I.

What the animation shows:
    * a vertical wire (silver, current arrow orange) pierces a horizontal card drawn in perspective. Iron filings
      (grey dashes) are sprinkled at random, then swing into concentric rings, denser near the wire. Cyan field
      rings with arrowheads appear on top (thinner farther out).
    * the right-hand grip rule: a drawn fist grips the wire, thumb up along I, the curled fingers sweep a cyan
      arrow round the wire in the same sense as the ring arrows.
    * B ⊥ I: option A's "field along the current" arrow is crossed out; at the front of a ring the field arrow
      (cyan, sideways) meets the current (orange, up) at 90°, and tangent arrows are stamped round the ring.
    * end-on view: the ellipses straighten into circles, the wire becomes ⊙ (current out of the screen). Eight
      compass needles (cyan north ends) turn from north to the tangent of the circle. Current reversed (⊗): every
      needle and ring arrow flips together; the pattern stays circular.
    * size: B = μ₀I/(2πr) with example numbers (labelled as an example): I = 10 A, r = 2 cm → 100 μT
      (= 1.0 × 10⁻⁴ T). A probe moves out to 4 cm: live B readout 100 → 50 μT, its dot slides down the 1/r curve.
      I doubled to 20 A: B 100 → 200 μT, rings thicken, the curve lifts.
    * what if C were true (B ∝ r): a red rising line on the graph and far-away compasses spinning wildly.
Colour code: current I → orange · magnetic field B → cyan · distance r → pink · iron filings → grey ·
wrong / what-if → red · trap highlight → yellow.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_I = "#FB923C"       # current I              -> orange
C_B = "#22D3EE"       # magnetic field B       -> cyan
C_R = "#F472B6"       # distance r             -> pink
C_FIL = "#AEB8C6"     # iron filings           -> grey
WIRE = "#CBD5E1"
CARD = "#1E293B"
SKIN, SKIN_D = "#C68642", "#7A4A22"

_vs.SUB_COLOURS += [(r"\bcurrent\b|\bI\b", C_I),
                    (r"magnetic field|\bfield\b|needles|\bB(?= ?[=∝⊥÷×(])", C_B),
                    (r"\br\b", C_R)]

MU0 = 4e-7 * np.pi


def B_uT(I, r_cm):
    """field in μT of a long straight wire: B = μ₀ I / (2π r)."""
    return MU0 * I / (2 * np.pi * r_cm / 100) * 1e6


assert abs(B_uT(10, 2) - 100) < 1e-6 and abs(B_uT(10, 4) - 50) < 1e-6 and abs(B_uT(20, 2) - 200) < 1e-6

K = 0.33                     # ellipse squash of the card (perspective)
if PORTRAIT:
    P = dict(c=np.array([-0.3, 2.35, 0]), s=0.78)
    T = dict(c=np.array([-0.5, 3.05, 0]), u=0.6, bl=0.0068, ro=36, comp=0.19)
else:
    P = dict(c=np.array([-2.0, -0.35, 0]), s=1.0)
    T = dict(c=np.array([-3.7, 0.3, 0]), u=0.8, bl=0.009, ro=42, comp=0.28)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def tip_at(pos, direction, color, size=0.16):
    t = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(size)
    t.rotate(angle_of_vector(direction) - PI / 2)
    return t.move_to(pos)


def arc_arrow(center, a, b, th0, th1, color, width=6, tip=0.17):
    f = lambda t: center + np.array([a * np.cos(t), b * np.sin(t), 0])
    curve = ParametricFunction(f, t_range=[th0, th1], color=color, stroke_width=width)
    d = np.array([-a * np.sin(th1), b * np.cos(th1), 0]) * np.sign(th1 - th0)
    return VGroup(curve, tip_at(f(th1) + d / np.linalg.norm(d) * tip * 0.4, d, color, tip))


def formula(size=60):
    """B = μ₀ I / (2π r) with B cyan, I orange, r pink (glyphs: B = μ 0 I bar 2 π r)."""
    f = MathTex(r"B = \frac{\mu_0 \, I}{2\pi \, r}", font_size=size, color=INK)
    g = f[0]
    g[0].set_color(C_B)
    g[4].set_color(C_I)
    g[8].set_color(C_R)
    f.B, f.I, f.r = g[0], g[4], g[8]
    return f


def wire_sym(direction=1, r=0.24):
    """end-on wire: ⊙ (current out of the screen) or ⊗ (into the screen)."""
    ring = Circle(radius=r, stroke_color=WIRE, stroke_width=5, fill_color=BG, fill_opacity=1)
    if direction > 0:
        mark = Dot(radius=r * 0.3, color=C_I)
    else:
        mark = VGroup(Line(UL, DR), Line(UR, DL)).scale(r * 0.5).set_stroke(C_I, 6)
    return VGroup(ring, mark).set_z_index(8)


# ===================================================================== perspective rig: wire through a card
class Persp:
    RINGS = (1.0, 2.0, 3.0)

    def __init__(self):
        self.c, self.s = P["c"], P["s"]
        s = self.s
        self.card = Polygon(self.pt(-3.9, -1.2), self.pt(3.9, -1.2), self.pt(3.1, 1.2), self.pt(-3.1, 1.2),
                            stroke_color="#64748B", stroke_width=3, fill_color=CARD, fill_opacity=0.94).set_z_index(2)
        self.wire_lo = Line(self.pt(0, -2.7), self.pt(0, 0), color=WIRE, stroke_width=12).set_z_index(1)
        self.wire_hi = Line(self.pt(0, 0), self.pt(0, 2.9), color=WIRE, stroke_width=12).set_z_index(6)
        self.hole = Ellipse(width=0.26 * s, height=0.09 * s, stroke_width=0, fill_color="#05070A",
                            fill_opacity=1).move_to(self.pt(0, 0)).set_z_index(3)
        self.i_hi = Arrow(self.pt(1.15, 0.6), self.pt(1.15, 2.5), buff=0, color=C_I, stroke_width=8,
                          max_tip_length_to_length_ratio=0.16).set_z_index(7)
        self.i_lo = Arrow(self.pt(0.45, -2.65), self.pt(0.45, -1.55), buff=0, color=C_I, stroke_width=6,
                          max_tip_length_to_length_ratio=0.25).set_z_index(7)
        self.i_lab = mtx("I", C_I, 52 * s).next_to(self.i_hi, RIGHT, buff=0.12).set_z_index(7)
        self.body = VGroup(self.wire_lo, self.card, self.hole, self.wire_hi)
        self.cur = VGroup(self.i_hi, self.i_lo, self.i_lab)

    def pt(self, x, y):
        return self.c + self.s * np.array([x, y, 0])

    def on_card(self, r, th):
        return self.pt(r * np.cos(th), K * r * np.sin(th))

    def tangent(self, r, th, direction=1):
        return direction * np.array([-r * np.sin(th), K * r * np.cos(th), 0])

    def ring(self, r, color=C_B, width=4):
        return Ellipse(width=2 * r * self.s, height=2 * r * K * self.s, stroke_color=color,
                       stroke_width=width).move_to(self.c).set_z_index(5)

    def field_rings(self):
        rings = VGroup(*[self.ring(r, width=2.5 + 4.5 / r) for r in self.RINGS])
        tips = VGroup()
        for k, r in enumerate(self.RINGS):
            for th in (-PI / 2 + 0.55 + 0.25 * k, PI / 2 + 0.55 + 0.25 * k):
                tips.add(tip_at(self.on_card(r, th), self.tangent(r, th), C_B, (0.11 + 0.06 / r) * self.s))
        return rings, tips.set_z_index(5)

    def filings(self, n=170, seed=6):
        rng = np.random.default_rng(seed)
        radii = np.array([0.55, 0.85, 1.2, 1.6, 2.0, 2.45, 2.9])
        start, end = VGroup(), VGroup()
        L_ = 0.13 * self.s
        for _ in range(n):
            r = 0.5 * np.exp(rng.uniform(0, np.log(6.2)))        # denser near the wire
            th = rng.uniform(0, TAU)
            a = rng.uniform(0, PI)
            p = self.on_card(r, th)
            d = np.array([np.cos(a), np.sin(a), 0]) * L_ / 2
            start.add(Line(p - d, p + d, stroke_color=C_FIL, stroke_width=2.6))
            rr = radii[np.argmin(abs(radii - r))] + rng.uniform(-0.04, 0.04)
            q = self.on_card(rr, th)
            t = self.tangent(rr, th)
            t = t / np.linalg.norm(t) * L_ / 2
            end.add(Line(q - t, q + t, stroke_color=C_FIL, stroke_width=2.6))
        return start.set_z_index(4), end.set_z_index(4)

    def hand(self):
        """a stylised right fist gripping the wire just above the card, thumb up along the wire."""
        s = self.s
        H = self.pt(0, 1.45)
        wrist = RoundedRectangle(corner_radius=0.2 * s, width=1.0 * s, height=0.62 * s, fill_color=SKIN,
                                 fill_opacity=1, stroke_color=SKIN_D, stroke_width=3).move_to(H + s * LEFT * 0.95
                                                                                             + s * DOWN * 0.05)
        fist = RoundedRectangle(corner_radius=0.3 * s, width=1.15 * s, height=1.0 * s, fill_color=SKIN,
                                fill_opacity=1, stroke_color=SKIN_D, stroke_width=3).move_to(H)
        creases = VGroup(*[ParametricFunction(
            lambda t, yy=yy: H + s * np.array([t, yy - 0.07 * (1 - (t / 0.55) ** 2), 0]), t_range=[-0.42, 0.5],
            color=SKIN_D, stroke_width=3) for yy in (0.2, -0.02, -0.24)])
        knuck = VGroup(*[Arc(radius=0.1 * s, start_angle=-PI / 2, angle=PI, color=SKIN_D, stroke_width=3)
                         .move_to(H + s * np.array([0.55, yy - 0.08, 0])) for yy in (0.3, 0.08, -0.14, -0.36)])
        thumb = RoundedRectangle(corner_radius=0.14 * s, width=0.3 * s, height=0.82 * s, fill_color=SKIN,
                                 fill_opacity=1, stroke_color=SKIN_D, stroke_width=3).move_to(H + s * np.array([-0.08, 0.72, 0]))
        nail = RoundedRectangle(corner_radius=0.06 * s, width=0.18 * s, height=0.2 * s, fill_color="#E8B48A",
                                fill_opacity=1, stroke_width=0).move_to(thumb.get_top() + s * DOWN * 0.15)
        g = VGroup(wrist, fist, creases, knuck, thumb, nail).set_z_index(8)
        g.thumb_top = thumb.get_top()
        g.H = H
        return g

    def curl(self, color=C_B):
        """the curled-finger arrow round the wire (front side, left → right = counter-clockwise seen from above)."""
        H = self.pt(0, 1.3)
        return arc_arrow(H, 0.98 * self.s, 0.34 * self.s, PI * 1.08, PI * 1.92, color, width=7,
                         tip=0.2 * self.s).set_z_index(9)


# ===================================================================== end-on (top) view
class Top:
    RINGS = (1.0, 2.0, 3.0)    # cm

    def __init__(self, I=10.0, r=2.0, direction=1):
        self.c, self.u = T["c"], T["u"]
        self.trI, self.trR = ValueTracker(I), ValueTracker(r)
        self.dir = direction
        top = self

        class _B:      # derived "tracker" for readout(): B from I and r
            @staticmethod
            def get_value():
                return B_uT(top.trI.get_value(), top.trR.get_value())
        self.trB = _B

    def P(self, r_cm, th):
        return self.c + self.u * r_cm * np.array([np.cos(th), np.sin(th), 0])

    def width(self, r_cm, I=10.0):
        return 1.5 + 5.0 * (I / 10.0) / r_cm

    def circles(self, I=10.0):
        return VGroup(*[Circle(radius=self.u * r, stroke_color=C_B, stroke_width=self.width(r, I)).move_to(self.c)
                        for r in self.RINGS]).set_z_index(3)

    def live_circles(self):
        return always_redraw(lambda: self.circles(self.trI.get_value()))

    def tips(self):
        g = VGroup()
        for k, r in enumerate(self.RINGS):
            for j in range(3):
                th = PI / 3 + 0.6 * k + j * TAU / 3
                g.add(tip_at(self.P(r, th), self.dir * np.array([-np.sin(th), np.cos(th), 0]), C_B,
                             0.1 + 0.07 / r))
        return g.set_z_index(4)

    def compass(self, th):
        cs = T["comp"]
        pos = self.P(2.5, th)
        case = Circle(radius=cs, stroke_color=DIM, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(pos)
        n = Polygon([0, 0.85 * cs, 0], [0.22 * cs, 0, 0], [-0.22 * cs, 0, 0], fill_color=C_B, fill_opacity=1,
                    stroke_width=0)
        so = Polygon([0, -0.85 * cs, 0], [0.22 * cs, 0, 0], [-0.22 * cs, 0, 0], fill_color="#64748B",
                     fill_opacity=1, stroke_width=0)
        needle = VGroup(n, so).move_to(pos)
        g = VGroup(case, needle).set_z_index(6)
        g.needle, g.pos, g.th = needle, pos, th
        return g

    def probe(self):
        u, c = self.u, self.c

        def pp():
            return c + RIGHT * u * self.trR.get_value()
        dot = always_redraw(lambda: Dot(pp(), radius=0.09, color=C_R).set_z_index(9))
        line = always_redraw(lambda: Line(c + RIGHT * 0.26, pp(), color=C_R, stroke_width=4).set_z_index(7))
        lab = always_redraw(lambda: mtx("r", C_R, 40).next_to(Line(c, pp()), DOWN, buff=0.1).set_z_index(9))

        def barrow():
            L_ = T["bl"] * B_uT(self.trI.get_value(), self.trR.get_value())
            p = pp()
            return Arrow(p, p + UP * self.dir * L_, buff=0, color=C_B, stroke_width=8,
                         max_tip_length_to_length_ratio=min(0.45, 0.22 / max(L_, 0.1))).set_z_index(9)
        arr = always_redraw(barrow)
        return VGroup(line, lab, arr, dot)

    def readouts(self, scene):
        sz = T["ro"]
        ri = scene.readout("I", self.trI, "A", decimals=0, color=C_I, size=sz)
        rr = scene.readout("r", self.trR, "cm", decimals=1, color=C_R, size=sz)
        rb = scene.readout("B", self.trB, "μT", decimals=0, color=C_B, size=sz + 6)
        if PORTRAIT:
            row = VGroup(ri, rr).arrange(RIGHT, buff=0.6)
            VGroup(row, rb).arrange(DOWN, buff=0.3).move_to([L["cx"], 0.6, 0])
        else:
            VGroup(ri, rr, rb).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.75, 2.35, 0])
        return ri, rr, rb


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def regroup(self, g):
        """make g one top-level group (its parts were added one by one by GrowArrow / LaggedStart / Transform)."""
        self.remove(*g.get_family())
        self.add(g)
        return g

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        p = Persp()
        s = p.s
        self.play(FadeIn(p.body), run_time=min(0.5, c.t(0.06)))
        self.sfx("whoosh", -14)
        self.play(GrowArrow(p.i_hi), GrowArrow(p.i_lo), FadeIn(p.i_lab), run_time=c.t(0.08))
        # two equal, uncoloured candidates: straight up along the wire, or round it
        up = DashedVMobject(Arrow(p.pt(-1.25, 0.45), p.pt(-1.25, 2.6), buff=0, color=WHITE, stroke_width=7,
                                  max_tip_length_to_length_ratio=0.15), num_dashes=9).set_z_index(9)
        rnd = arc_arrow(p.pt(0, 1.6), 0.85 * s, 0.3 * s, -PI * 0.15, PI * 1.6, WHITE, width=6, tip=0.2 * s)
        rnd = VGroup(DashedVMobject(rnd[0], num_dashes=16), rnd[1]).set_z_index(9)
        q1 = lat("?", 54 * s, weight=BOLD, color=WHITE).next_to(up, LEFT, buff=0.12)
        q2 = lat("?", 54 * s, weight=BOLD, color=WHITE).move_to(p.pt(0.55, 2.3))
        icon_up = Arrow(DOWN * 0.45, UP * 0.45, buff=0, color=WHITE, stroke_width=8, max_tip_length_to_length_ratio=0.3)
        icon_rnd = arc_arrow(ORIGIN, 0.48, 0.48, -PI * 0.3, PI * 1.45, WHITE, width=7, tip=0.17)
        row = VGroup(icon_up, am("ወይስ", 44, weight=BOLD), icon_rnd, lat("?", 60, weight=BOLD)).arrange(RIGHT, buff=0.35)
        head = mtx(r"\vec{B} = \,?", C_B, 72)
        title = VGroup(head, row).arrange(DOWN, buff=0.45)
        if PORTRAIT:
            title.move_to([L["cx"], -1.0, 0])
        else:
            title.move_to([4.3, 0.2, 0])
        self.play(FadeIn(head, shift=UP * 0.2), run_time=c.t(0.06))
        c.until(self.at(c, "ወደ ላይ"))
        self.sfx("pop", -10)
        self.play(Create(up), FadeIn(q1), FadeIn(row[0], shift=UP * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(Create(rnd), FadeIn(q2), FadeIn(row[1:], shift=UP * 0.2), run_time=c.t(0.14))
        self.play(Wiggle(up, scale_value=1.08), Wiggle(rnd, scale_value=1.08), run_time=max(1 / 30, min(0.8, c.left(0.7))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = self.regroup(VGroup(p.body, p.cur, up, rnd, q1, q2, title))

    # ------------------------------------------------------------------ question
    def beat_opts(self, c, rows, marks):
        for i, mk in zip(rows, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.5)))

    def _ph(self, i, words):
        g = self.phrase(self.opts[i], words)
        return g if len(g) else self.opts[i][2]

    def beat_trap(self, c):
        o = self.opts
        o[3][0].set_stroke(DIM, width=2.5)
        self.play(o[0][0].animate.set_stroke(C_ACC, width=5), *[o[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  run_time=c.t(0.08))
        ch = self.row_chip(0, [mtx(r"B \parallel I \;?", C_ACC, 36)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(ch, shift=LEFT * 0.2), Indicate(self._ph(0, "same direction"), color=C_ACC, scale_factor=1.1),
                  run_time=c.t(0.14))
        c.until(self.at(c, "ሌሎች"))
        self.play(o[0].animate.set_opacity(0.4), ch.animate.set_opacity(0.4),
                  *[o[j].animate.set_opacity(1) for j in (2, 3)],
                  *[o[j][0].animate.set_stroke(C_ACC, width=5) for j in (2, 3)], run_time=c.t(0.08))
        chC = self.row_chip(2, [mtx(r"B \propto r \;?", C_ACC, 36)], color=C_ACC)
        chD = self.row_chip(3, [mtx(r"B \propto 1/I \;?", C_ACC, 36)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chC, shift=LEFT * 0.2), FadeIn(chD, shift=LEFT * 0.2),
                  Indicate(self._ph(2, "directly proportional"), color=C_ACC, scale_factor=1.1),
                  Indicate(self._ph(3, "inversely proportional"), color=C_ACC, scale_factor=1.1),
                  run_time=max(1 / 30, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ lab 1: iron filings on the card
    def beat_filings(self, c, tt=False):
        p = self.P = Persp()
        self.play(FadeIn(p.body), run_time=c.t(0.05))
        self.sfx("whoosh", -14)
        self.play(GrowArrow(p.i_hi), GrowArrow(p.i_lo), FadeIn(p.i_lab), run_time=c.t(0.06))
        start, end = p.filings()
        if not tt:
            c.until(self.at(c, "የብረት"))
        self.sfx("whoosh", -16)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.25) for d in start], lag_ratio=0.01), run_time=c.t(0.14))
        self.regroup(start)
        self.regroup(p.cur)
        c.until(self.at(c, "ብናኙ" if not tt else "ክብ", early=0.3))
        self.sfx("sparkle", -12)
        self.play(Transform(start, end), run_time=c.t(0.18), rate_func=smooth)
        rings, tips = p.field_rings()
        lab = mtx("B", C_B, 52 * p.s).next_to(p.on_card(3.0, -0.25), RIGHT, buff=0.15).set_z_index(7)
        self.sfx("ding", -12)
        self.play(start.animate.set_stroke(opacity=0.45), Create(rings),
                  run_time=max(1 / 30, min(0.7 if tt else 1.0, c.left(0.45))))
        self.play(FadeIn(tips, scale=0.5), FadeIn(lab, shift=LEFT * 0.2), run_time=max(1 / 30, min(0.5, c.left(0.5))))
        self.fil, self.prings, self.ptips, self.plab = start, rings, tips, lab

    # ------------------------------------------------------------------ lab 2: right-hand grip rule
    def hand_labels(self):
        l1 = VGroup(am("አውራ ጣት", 32, weight=BOLD, color=INK), mtx(r"\rightarrow\; I", C_I, 46)).arrange(RIGHT, buff=0.2)
        l2 = VGroup(am("የታጠፉ ጣቶች", 32, weight=BOLD, color=INK), mtx(r"\rightarrow\; B", C_B, 46)).arrange(RIGHT, buff=0.2)
        g = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if PORTRAIT:
            g.move_to([L["cx"], -0.75, 0])
        else:
            g.move_to([4.45, 0.9, 0])
        return g

    def beat_hand(self, c, tt=False):
        p = self.P
        hand = p.hand()
        labs = self.hand_labels()
        if tt:
            c.until(self.at(c, "አውራ", early=0.4))
        self.sfx("whoosh", -12)
        self.play(FadeIn(hand, shift=DOWN * 0.3), run_time=c.t(0.1) if not tt else 0.5)
        if not tt:
            c.until(self.at(c, "አውራ"))
        up = Arrow(hand.thumb_top + DOWN * 0.1, hand.thumb_top + UP * 0.75 * p.s, buff=0, color=C_I,
                   stroke_width=9, max_tip_length_to_length_ratio=0.35).set_z_index(10)
        self.sfx("pop", -12)
        self.play(GrowArrow(up), FadeIn(labs[0], shift=LEFT * 0.2), Indicate(p.i_hi, color=C_I), run_time=c.t(0.12))
        c.until(self.at(c, "ጣቶች" if not tt else "ጣቶቹ", early=0.3))
        curl = p.curl()
        self.sfx("pop", -12)
        self.play(Create(curl), FadeIn(labs[1], shift=LEFT * 0.2), run_time=c.t(0.14))
        self.play(*[Indicate(t, color=WHITE, scale_factor=1.5) for t in self.ptips],
                  run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.hand_grp = VGroup(hand, up, curl, labs)

    # ------------------------------------------------------------------ lab 3: B ⊥ I (kills A)
    def beat_perp(self, c):
        p = self.P
        self.drop(self.hand_grp, rt=c.t(0.04))
        self.play(self.fil.animate.set_stroke(opacity=0.2), run_time=0.3)
        F = p.on_card(3.0, -PI / 2)      # front of the outer ring: in front of the wire's hidden part
        claim = DashedVMobject(Arrow(F, F + UP * 1.3, buff=0, color=C_BAD, stroke_width=7,
                                     max_tip_length_to_length_ratio=0.18), num_dashes=7).set_z_index(10)
        claim_l = lat("A?", 34, weight=BOLD, color=C_BAD).next_to(claim, LEFT, buff=0.1).set_z_index(10)
        self.play(Create(claim), FadeIn(claim_l), run_time=c.t(0.1))
        c.until(self.at(c, "አይሄድም", early=0.3))
        x = Cross(VGroup(claim, claim_l), stroke_color=C_BAD, stroke_width=6, scale_factor=0.7).set_z_index(11)
        self.sfx("pop", -10)
        self.play(Create(x), run_time=0.35)
        c.until(self.at(c, "በየነጥቡ", early=0.2))
        bI = Arrow(F, F + UP * 1.3, buff=0, color=C_I, stroke_width=8, max_tip_length_to_length_ratio=0.2).set_z_index(10)
        bB = Arrow(F, F + RIGHT * 1.3, buff=0, color=C_B, stroke_width=8, max_tip_length_to_length_ratio=0.2).set_z_index(10)
        sq = VGroup(Line(F + UP * 0.25, F + UP * 0.25 + RIGHT * 0.25), Line(F + RIGHT * 0.25, F + RIGHT * 0.25 + UP * 0.25)
                    ).set_stroke(WHITE, 3).set_z_index(10)
        deg = lat("90°", 30, weight=BOLD).next_to(F, LEFT, buff=0.15).shift(DOWN * 0.05).set_z_index(10)
        lI = mtx("I", C_I, 40).next_to(bI.get_end(), LEFT, buff=0.1).set_z_index(10)
        lB = mtx("B", C_B, 40).next_to(bB.get_end(), DOWN, buff=0.08).set_z_index(10)
        self.play(FadeOut(VGroup(claim, claim_l, x)), GrowArrow(bI), GrowArrow(bB), FadeIn(lI), FadeIn(lB),
                  run_time=c.t(0.1))
        self.sfx("ding", -10)
        self.play(Create(sq), FadeIn(deg, scale=0.6), run_time=0.4)
        stamps = VGroup()
        for th in np.linspace(0, TAU, 7)[:-1] + 0.5:
            q = p.on_card(3.0, th)
            d = p.tangent(3.0, th)
            stamps.add(Arrow(q - d / np.linalg.norm(d) * 0.3, q + d / np.linalg.norm(d) * 0.3, buff=0, color=C_B,
                             stroke_width=6, max_tip_length_to_length_ratio=0.35).set_z_index(9))
        self.play(LaggedStart(*[GrowArrow(a) for a in stamps], lag_ratio=0.15), run_time=max(1 / 30, min(1.2, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.perp_grp = VGroup(bI, bB, sq, deg, lI, lB, stamps)

    # ------------------------------------------------------------------ lab 4: end-on view + compasses
    def legend_row(self, direction):
        t = "I ወደ እናንተ ይወጣል" if direction > 0 else "I ወደ ውስጥ ይገባል"
        return VGroup(wire_sym(direction, 0.2), am(t, 30, color=C_I)).arrange(RIGHT, buff=0.25)

    def beat_compass(self, c):
        p = self.P
        top = self.top = Top(direction=1)
        circ = top.circles()
        sym = wire_sym(1).move_to(top.c)
        self.drop(self.perp_grp, rt=c.t(0.04))
        head = am("ከላይ ሲታይ", 32, color=DIM)
        leg = self.legend_row(1)
        info = VGroup(head, leg).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.3, 1.8, 0])
        self.sfx("whoosh", -10)
        self.play(ReplacementTransform(self.prings, circ),
                  *[FadeOut(m) for m in (self.fil, self.ptips, self.plab, p.body, p.cur)],
                  FadeIn(sym, scale=0.4), run_time=c.t(0.18))
        tips = top.tips()
        self.play(FadeIn(tips, scale=0.5), FadeIn(info, shift=LEFT * 0.2), run_time=c.t(0.08))
        comps = VGroup(*[top.compass(PI / 8 + k * PI / 4) for k in range(8)])
        c.until(self.at(c, "ኮምፓሶችን"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in comps], lag_ratio=0.08), run_time=c.t(0.12))
        self.regroup(comps)
        c.until(self.at(c, "እያንዳንዱ", early=0.2))
        self.sfx("sparkle", -12)
        anims = []
        for m in comps:
            d = (m.th + PI) % TAU - PI      # needle starts north (90°); tangent of a CCW circle is th + 90°
            anims.append(Rotate(m.needle, angle=d, about_point=m.pos))
        self.play(*anims, run_time=c.t(0.18), rate_func=smooth)
        self.play(*[Indicate(m.needle, color=WHITE, scale_factor=1.2) for m in comps],
                  run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.circ, self.sym, self.ttips, self.comps, self.info = circ, sym, tips, comps, info

    def beat_flip(self, c):
        top = self.top
        sym2 = wire_sym(-1).move_to(top.c)
        leg2 = self.legend_row(-1).move_to(self.info[1], aligned_edge=LEFT)
        self.sfx("pop", -8)
        self.play(ReplacementTransform(self.sym, sym2), ReplacementTransform(self.info[1], leg2), run_time=c.t(0.08))
        self.sfx("whoosh", -10)
        self.play(*[Rotate(m.needle, angle=PI, about_point=m.pos) for m in self.comps],
                  *[Rotate(t, angle=PI) for t in self.ttips], run_time=c.t(0.2), rate_func=smooth)
        top.dir = -1
        c.until(self.at(c, "ቅርጹ", early=0.2))
        ok = VGroup(check_mark(r=0.22), am("ክብ ነው", 34, color=C_B, weight=BOLD)).arrange(RIGHT, buff=0.2)
        ok.next_to(leg2, DOWN, buff=0.5).align_to(leg2, LEFT)
        self.sfx("ding", -10)
        self.play(Circumscribe(self.circ[2], shape=Circle, color=WHITE, fade_out=True), FadeIn(ok, shift=UP * 0.2),
                  run_time=max(1 / 30, min(1.2, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.sym = sym2
        self.info = VGroup(self.info[0], leg2, ok)

    # ------------------------------------------------------------------ lab 5: size of the field
    def graph(self):
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 400, 100], x_length=4.0, y_length=2.7, tips=False,
                  axis_config={"color": DIM, "stroke_width": 3, "font_size": 24},
                  x_axis_config={"numbers_to_include": [1, 2, 3, 4]},
                  y_axis_config={"numbers_to_include": [100, 200, 300, 400]})
        ax.move_to([3.65, -0.8, 0])
        xl = VGroup(mtx("r", C_R, 36), lat("(cm)", 20, color=DIM)).arrange(RIGHT, buff=0.08)
        xl.next_to(ax.c2p(5, 0), DOWN, buff=0.12).shift(LEFT * 0.1)
        yl = VGroup(mtx("B", C_B, 36), lat("(μT)", 20, color=DIM)).arrange(RIGHT, buff=0.08)
        yl.next_to(ax.y_axis, UP, buff=0.12)
        top = self.top
        curve = always_redraw(lambda: ax.plot(lambda r: B_uT(top.trI.get_value(), r),
                                              x_range=[max(0.5, B_uT(top.trI.get_value(), 1) / 400), 5],
                                              color=C_B, stroke_width=5))
        dot = always_redraw(lambda: Dot(ax.c2p(top.trR.get_value(), top.trB.get_value()), radius=0.09,
                                        color=WHITE).set_z_index(5))
        return ax, VGroup(xl, yl), curve, dot

    def beat_formula(self, c):
        top = self.top
        self.drop(self.comps, self.info, rt=c.t(0.05))
        live = top.live_circles()
        self.remove(self.circ)
        self.add(live)
        self.circ = live
        f = formula(64).move_to([4.6, 2.35, 0])
        self.play(Write(f), run_time=c.t(0.2))
        c.until(self.at(c, "አይ", early=0.2))
        self.play(Indicate(f.I, color=C_I, scale_factor=1.4), run_time=0.5)
        c.until(self.at(c, "ፓይ አር", early=0.1))
        self.play(Indicate(f.r, color=C_R, scale_factor=1.4), run_time=0.5)
        c.until(self.at(c, "ለምሳሌ", early=0.2))
        ri, rr, rb = self.ros = top.readouts(self)
        ex = am("ምሳሌ", 24, color=DIM).next_to(VGroup(ri, rr, rb), UP, buff=0.18).align_to(ri, LEFT)
        self.sfx("pop", -12)
        self.frozen(ri, FadeIn(ri, shift=RIGHT * 0.2), FadeIn(ex), run_time=c.t(0.08))
        self.play(Indicate(ri, color=C_I, scale_factor=1.15), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.fml, self.ex = f, ex

    def beat_distance(self, c):
        top = self.top
        ri, rr, rb = self.ros
        pr = top.probe()
        ax, labs, curve, dot = self.gr = self.graph()
        grp = VGroup(pr, rr, rb, curve, dot)
        grp.suspend_updating()
        self.play(FadeIn(pr), FadeIn(rr), FadeIn(rb), Create(ax), FadeIn(labs), run_time=c.t(0.12))
        self.play(Create(curve), FadeIn(dot), run_time=c.t(0.1))
        grp.resume_updating()
        self.play(Circumscribe(rb, color=C_B), run_time=0.6)
        c.until(self.at(c, "ርቀቱን", early=0.2))
        self.sfx("whoosh", -12)
        self.play(top.trR.animate.set_value(4.0), run_time=c.t(0.25), rate_func=smooth)
        tag = mtx(r"r \times 2 \;\Rightarrow\; B \div 2", INK, 40)
        tag[0][0].set_color(C_R)
        tag[0][4].set_color(C_B)
        tag.move_to([4.6, 1.15, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(tag, shift=UP * 0.2), Indicate(rb, color=C_B, scale_factor=1.12),
                  run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.tag = tag

    def beat_current(self, c):
        top = self.top
        ri, rr, rb = self.ros
        self.play(top.trR.animate.set_value(2.0), FadeOut(self.tag), run_time=min(0.7, c.t(0.08)))
        tag = mtx(r"I \times 2 \;\Rightarrow\; B \times 2", INK, 40)
        tag[0][0].set_color(C_I)
        tag[0][4].set_color(C_B)
        tag.move_to([4.6, 1.15, 0])
        self.sfx("whoosh", -12)
        self.play(top.trI.animate.set_value(20.0), Indicate(ri, color=C_I, scale_factor=1.12),
                  run_time=c.t(0.3), rate_func=smooth)
        c.until(self.at(c, "ሁለት መቶ", early=0.3))
        self.sfx("ding", -10)
        self.play(FadeIn(tag, shift=UP * 0.2), Indicate(rb, color=C_B, scale_factor=1.12),
                  run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.tag = tag

    def beat_whatif(self, c):
        """counterfactual world for option C (B ∝ r): a red rising line and far-away compasses spinning."""
        top = self.top
        ax = self.gr[0]
        wrong = DashedLine(ax.c2p(0, 0), ax.c2p(4.0, 400), color=C_BAD, stroke_width=5)
        wl = VGroup(am("C ቢሆን?", 28, color=C_BAD, weight=BOLD),
                    mtx(r"B \propto r", C_BAD, 36)).arrange(RIGHT, buff=0.15)
        wl.move_to([4.6, 1.42, 0])
        box = SurroundingRectangle(VGroup(ax, self.gr[1]), color=C_BAD, buff=0.15, corner_radius=0.1)
        self.play(FadeOut(self.tag), Create(box), run_time=c.t(0.06))
        self.sfx("pop", -10)
        self.play(Create(wrong), FadeIn(wl, shift=DOWN * 0.2), run_time=c.t(0.16))
        c.until(self.at(c, "ሩቅ", early=0.2))
        far = VGroup()
        for k, th in enumerate((PI * 0.78, PI * 1.22, -PI * 0.25, PI * 0.25)):
            m = top.compass(th).move_to(top.c + top.u * 3.4 * np.array([np.cos(th), np.sin(th), 0]))
            m.pos = m.get_center()
            m[0].set_stroke(C_BAD, 4)
            far.add(m)
        self.play(FadeIn(far, scale=0.6), run_time=0.3)
        self.sfx("whoosh", -8)
        spin = max(1 / 30, min(2.0, c.left(0.6)))
        self.play(*[Rotate(m.needle, angle=(3 if k % 2 else -3) * TAU, about_point=m.pos) for k, m in enumerate(far)],
                  run_time=spin, rate_func=linear)
        ok = VGroup(check_mark(r=0.22), mtx(r"B \propto 1/r", C_B, 40)).arrange(RIGHT, buff=0.15)
        ok.move_to([4.6, 1.15, 0])
        self.play(FadeOut(far), FadeOut(wrong), FadeOut(wl), FadeOut(box), FadeIn(ok, shift=UP * 0.2),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok: the size laws in one cue
    def beat_law_tt(self, c):
        top = self.top = Top(direction=1)
        circ = top.live_circles()
        sym = wire_sym(1).move_to(top.c)
        tips = top.tips()
        pr = top.probe()
        ri, rr, rb = top.readouts(self)
        f = formula(52).move_to([L["cx"], -0.8, 0])
        live = VGroup(circ, pr, ri, rr, rb)
        live.suspend_updating()
        self.play(FadeIn(circ), FadeIn(sym), FadeIn(tips), FadeIn(pr), FadeIn(ri), FadeIn(rr), FadeIn(rb), FadeIn(f),
                  run_time=c.t(0.1))
        live.resume_updating()
        self.sfx("whoosh", -12)
        self.play(top.trR.animate.set_value(4.0), run_time=c.t(0.18), rate_func=smooth)
        t1 = mtx(r"r \times 2 \;\Rightarrow\; B \div 2", INK, 40)
        t1[0][0].set_color(C_R), t1[0][4].set_color(C_B)
        t1.move_to([L["cx"], -1.95, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(t1, shift=UP * 0.2), Indicate(rb, color=C_B, scale_factor=1.12), run_time=0.5)
        c.until(self.at(c, "ከረንቱ", early=0.2))
        self.sfx("whoosh", -12)
        self.play(top.trI.animate.set_value(20.0), FadeOut(t1), run_time=c.t(0.2), rate_func=smooth)
        t2 = mtx(r"I \times 2 \;\Rightarrow\; B \times 2", INK, 40)
        t2[0][0].set_color(C_I), t2[0][4].set_color(C_B)
        t2.move_to(t1)
        self.sfx("ding", -10)
        self.play(FadeIn(t2, shift=UP * 0.2), Indicate(rb, color=C_B, scale_factor=1.12),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self):
        l1 = VGroup(am("ቀጥ ያለ ሽቦ", 34, color=INK), mtx(r"\Rightarrow", INK, 44),
                    am("ክብ field", 34, color=C_B, weight=BOLD)).arrange(RIGHT, buff=0.25)
        f = formula(56)
        pr = mtx(r"B \propto I \qquad B \propto 1/r", INK, 46)
        g = pr[0]
        for i in (0, 3):
            g[i].set_color(C_B)
        g[2].set_color(C_I)
        g[-1].set_color(C_R)
        l2 = VGroup(f, pr).arrange(RIGHT, buff=0.8)
        return [l1, l2]


VERDICT = {"A": False, "B": True, "C": False, "D": False}


def why_chips():
    s = 34
    return {"A": [mtx(r"B \perp I", C_BAD, s)],
            "C": [mtx(r"B \propto 1/r", C_BAD, s)],
            "D": [mtx(r"B \propto I", C_BAD, s)]}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("magnetic field",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "ረጅምና", early=0.2))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.12), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("filings") as c:
            self.clear(c.t(0.05))
            self.beat_filings(c)
        with self.cue("hand") as c:
            self.beat_hand(c)
        with self.cue("perp") as c:
            self.beat_perp(c)
        with self.cue("compass") as c:
            self.beat_compass(c)
        with self.cue("flip") as c:
            self.beat_flip(c)
        with self.cue("formula") as c:
            self.beat_formula(c)
        with self.cue("distance") as c:
            self.beat_distance(c)
        with self.cue("current") as c:
            self.beat_current(c)
        with self.cue("whatif") as c:
            self.beat_whatif(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:
                r.set_opacity(1)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["field ሽቦውን ክብ ሆኖ ይዞራል",
                                "አቅጣጫ፦ right-hand grip rule",
                                "B ∝ I ፣ B ∝ 1/r"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "semiconductor · doping (group III)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("magnetic field",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_rings") as c:
            self.clear(0.3)
            self.beat_filings(c, tt=True)
            self.beat_hand(c, tt=True)
        with self.cue("tt_law") as c:
            self.clear(c.t(0.04))
            self.beat_law_tt(c)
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
