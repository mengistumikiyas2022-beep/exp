"""2017 E.C. Physics · Question 5 — two blocks collide; momentum is conserved: 8·6 + 12·3 = 84 = 8·4 + 12·v₂
→ v₂ = 52 ÷ 12 ≈ 4.33 m/s in the +x direction (answer D).

What the animation shows (all numbers from the question):
    * a frictionless track with block A (8 kg, blue) behind block B (12 kg, orange, drawn larger). Live velocity
      readouts v₁, v₂ and velocity arrows (length ∝ v) above the track.
    * a "momentum bank" under the track: one bar, p = m·v as lengths — A's part blue, B's part orange — and a live
      total p readout. Before: 48 + 36 = 84 kg·m/s.
    * the collision: A slows 6 → 4 m/s while B speeds up; the boundary inside the bar slides left by 16 (A pays
      16 kg·m/s into B) and the total readout stays 84 the whole time.
    * B now holds 36 + 16 = 52 → v₂ = 52 ÷ 12 ≈ 4.33 m/s; after the collision both move on, B slightly faster.
    * the sign: 12 v₂ = 84 − 32 = +52, not 32 − 84 (the trap that gives −4.33).
    * sanity check (counterfactual world): if B left at 3.71 m/s < 4 m/s, A would drive straight through B (red
      overlap) and the total would fall to 76.6 ≠ 84. In the real world (4.33 ≥ 4) a gap opens.
    * energy: momentum 84 → 84, but kinetic energy 198 J → 176.7 J (≈ 21 J lost): an inelastic collision.
Colour code: block A / p_A / v₁ → blue · block B / p_B / v₂ → orange · total momentum → violet ·
kinetic energy → yellow · wrong / impossible → red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_A = "#38BDF8"       # block A, p_A, v₁        -> blue
C_B = "#FB923C"       # block B, p_B, v₂        -> orange
C_P = C_ACCENT        # total momentum          -> violet
C_KE = C_ACC          # kinetic energy          -> yellow
TRACK = "#475569"

_vs.SUB_COLOURS += [(r"m₁|u₁|v₁", C_A), (r"m₂|u₂|v₂", C_B),
                    (r"\bmomentum\b|\bp = m·v\b", C_P), (r"\bKE\b|inelastic", C_KE)]

M1, M2, U1, U2, V1 = 8.0, 12.0, 6.0, 3.0, 4.0
V2 = (M1 * U1 + M2 * U2 - M1 * V1) / M2          # 4.333…
V2_TRAP = 52 / 14                                  # 3.714… (options B/C)

if PORTRAIT:
    G = dict(gy=2.7, wA=1.05, hA=1.05, wB=1.4, hB=1.25, xc=-1.4, D=0.5, e=0.65, avs=0.13, ay=0.35,
             tx=(-3.45, 2.85), ro_y=4.85, ro_x=(-1.95, 1.25), ro=38,
             by=1.45, bx0=-3.4, bu=6.3 / 84, bh=0.75, eq_y=-0.6, font=52, tot=30, bfs=36)
else:
    G = dict(gy=0.95, wA=1.35, hA=1.35, wB=1.85, hB=1.6, xc=-1.6, D=1.45, e=1.1, avs=0.2, ay=0.4,
             tx=(-6.7, 6.7), ro_y=3.5, ro_x=(-4.3, 1.6), ro=46,
             by=-0.35, bx0=-5.0, bu=10.0 / 84, bh=0.8, eq_y=-1.95, font=56, tot=36, bfs=40)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def boxed(m, color, buff=0.15):
    return VGroup(SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.1, fill_color=BG,
                                       fill_opacity=0.95), m)


class Rig:
    """Track + two blocks + velocity arrows + live readouts + the momentum bar. Everything is driven by four
    trackers: xA, xB (block centres) and vA, vB (velocities). p_A = 8·vA and p_B = 12·vB are derived, so the bar
    can never disagree with the velocities."""

    def __init__(self, scene):
        self.s = scene
        g = G
        self.contact_A = g["xc"] - g["wA"] / 2           # A's centre when touching B
        self.contact_B = g["xc"] + g["wB"] / 2
        self.xA = ValueTracker(self.contact_A - 2 * g["D"])
        self.xB = ValueTracker(self.contact_B - g["D"])
        self.vA, self.vB = ValueTracker(U1), ValueTracker(U2)
        self.pA, self.pB, self.tot = ValueTracker(M1 * U1), ValueTracker(M2 * U2), ValueTracker(84.0)
        self.pA.add_updater(lambda m: m.set_value(M1 * self.vA.get_value()))
        self.pB.add_updater(lambda m: m.set_value(M2 * self.vB.get_value()))
        self.tot.add_updater(lambda m: m.set_value(M1 * self.vA.get_value() + M2 * self.vB.get_value()))
        self.trk = Group(self.pA, self.pB, self.tot)

    # ------------------------------------------------------------------ the track
    def build_track(self):
        g = self.g = G
        y = g["gy"]
        x0, x1 = g["tx"]
        rail = Line([x0, y, 0], [x1, y, 0], color=TRACK, stroke_width=5)
        ticks = VGroup(*[Line([x, y, 0], [x - 0.18, y - 0.2, 0], color=TRACK, stroke_width=2)
                         for x in np.arange(x0 + 0.3, x1, 0.45)])
        ax = Arrow([x1 - 1.0, y - 0.45, 0], [x1, y - 0.45, 0], buff=0, color=DIM, stroke_width=4,
                   max_tip_length_to_length_ratio=0.25)
        axl = mtx(r"+x", DIM, 30).next_to(ax, LEFT, buff=0.12)
        self.rail = VGroup(rail, ticks, ax, axl)

        def block(w, h, col, fill, name, mass):
            r = RoundedRectangle(corner_radius=0.06, width=w, height=h, stroke_color=col, stroke_width=4,
                                 fill_color=fill, fill_opacity=1)
            t = VGroup(lat(name, 50 if PORTRAIT else 60, color=col, weight=BOLD),
                       lat(mass, 24 if PORTRAIT else 30, color=INK)).arrange(DOWN, buff=0.04).move_to(r)
            return VGroup(r, t)
        self.A = block(g["wA"], g["hA"], C_A, "#0C3550", "A", "8 kg")
        self.B = block(g["wB"], g["hB"], C_B, "#5A2410", "B", "12 kg")
        self.A.add_updater(lambda m: m.move_to([self.xA.get_value(), y + g["hA"] / 2, 0]))
        self.B.add_updater(lambda m: m.move_to([self.xB.get_value(), y + g["hB"] / 2, 0]))
        self.A.set_z_index(4)
        self.B.set_z_index(3)

        top = y + max(g["hA"], g["hB"]) + g["ay"]
        self.arrow_on = [ValueTracker(1.0), ValueTracker(1.0)]

        def varrow(xt, vt, col, on):
            def f():
                v = vt.get_value() * on.get_value()
                s = np.array([xt.get_value() - 0.25, top, 0])
                L_ = g["avs"] * max(abs(v), 0.6)
                a = Arrow(s, s + RIGHT * L_ * np.sign(v if abs(v) > 1e-3 else 1), buff=0, color=col,
                          stroke_width=7, max_tip_length_to_length_ratio=0.3).set_z_index(6)
                return a if on.get_value() > 0.01 else a.set_opacity(0)
            return always_redraw(f)
        self.arA = varrow(self.xA, self.vA, C_A, self.arrow_on[0])
        self.arB = varrow(self.xB, self.vB, C_B, self.arrow_on[1])

        sz = g["ro"]
        self.roA = self.s.readout("v_1", self.vA, "m/s", decimals=2, color=C_A, size=sz)
        self.roB = self.s.readout("v_2", self.vB, "m/s", decimals=2, color=C_B, size=sz)
        self.roA.move_to([g["ro_x"][0], g["ro_y"], 0])
        self.roB.move_to([g["ro_x"][1], g["ro_y"], 0])
        # a "v_2 = ?" mask over B's readout, used while v₂ is still unknown
        self.qB = VGroup(mtx(r"v_2 = \,?", C_B, sz + 4)).move_to(self.roB).set_z_index(22)
        self.body = Group(self.rail, self.arA, self.arB, self.B, self.A)
        return self

    # ------------------------------------------------------------------ the momentum bar ("bank")
    def build_bar(self):
        g = self.g
        y, x0, u, h = g["by"], g["bx0"], g["bu"], g["bh"]

        def seg(lo, hi, col, op=0.85):
            w = max(hi - lo, 0.001) * u
            r = Rectangle(width=w, height=h, fill_color=col, fill_opacity=op, stroke_color=WHITE, stroke_width=1.5)
            return r.move_to([x0 + lo * u + w / 2, y, 0])
        self.segA = always_redraw(lambda: seg(0, self.pA.get_value(), C_A).set_z_index(2))
        self.segB = always_redraw(lambda: seg(self.pA.get_value(), self.pA.get_value() + self.pB.get_value(),
                                              C_B).set_z_index(2))
        nsz = g["bfs"]
        self.nA = self.s.readout("", self.pA, "", decimals=0, color=BG, size=nsz)
        self.nB = self.s.readout("", self.pB, "", decimals=0, color=BG, size=nsz)
        self.nA.add_updater(lambda m: m.move_to([x0 + self.pA.get_value() * u / 2, y, 0]))
        self.nB.add_updater(lambda m: m.move_to([x0 + (self.pA.get_value() + self.pB.get_value() / 2) * u, y, 0]))
        frame = Rectangle(width=84 * u, height=h + 0.14, stroke_color=C_P, stroke_width=3).move_to(
            [x0 + 42 * u, y, 0])
        self.frame = frame
        cap = VGroup(mtx(r"p = m\,v", C_P, 34 if PORTRAIT else 40),
                     lat("(kg·m/s)", 20 if PORTRAIT else 20, color=DIM)).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            cap.next_to(frame, UP, buff=0.12).align_to(frame, LEFT)
        else:
            cap.arrange(DOWN, buff=0.08).next_to(frame, LEFT, buff=0.25)
        self.cap = cap
        tot = self.s.readout(r"p_{\text{total}}", self.tot, "kg·m/s", decimals=1, color=C_P, size=g["tot"])
        tot.next_to(frame, DOWN, buff=0.18).align_to(frame, RIGHT)
        if PORTRAIT:   # below the "16 A → B" brace, which hangs under the bar's middle
            tot.next_to(frame, DOWN, buff=0.85).align_to(frame, RIGHT)
        self.totro = tot
        self.bar = Group(frame, self.segA, self.segB, self.nA, self.nB, cap)
        return self

    def at_contact(self):
        self.xA.set_value(self.contact_A)
        self.xB.set_value(self.contact_B)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def px(self, x_land, y_land, y_port=None, x_port=None):
        if PORTRAIT:
            return np.array([L["cx"] if x_port is None else x_port, y_port, 0])
        return np.array([x_land, y_land, 0])

    def regroup(self, *mobs):
        self.remove(*mobs)
        g = VGroup(*mobs)
        self.add(g)
        return g

    def rig_in(self, rt=0.5, readouts=True, mask_B=False):
        rig = Rig(self).build_track()
        self.add(rig.trk)
        parts = [rig.body] + ([rig.roA, rig.roB] if readouts else [])
        grp = Group(*parts)
        self.frozen(grp, FadeIn(grp), run_time=rt)
        if mask_B:
            rig.roB.set_opacity(0)
            self.add(rig.qB)
        self.rig = rig
        return rig

    def approach(self, rig, rt):
        """A (6 m/s) catches B (3 m/s): A covers 2D while B covers D, so they touch at xc."""
        self.play(rig.xA.animate.set_value(rig.contact_A), rig.xB.animate.set_value(rig.contact_B),
                  run_time=rt, rate_func=linear)

    def bump(self, rig):
        p = np.array([G["xc"], G["gy"] + 0.45, 0])
        self.sfx("pop", -6)
        self.play(Flash(p, color=WHITE, line_length=0.25, num_lines=12, flash_radius=0.35), run_time=0.35)

    def collide(self, rig, rt, vb=V2):
        """the contact: A slows 6 → 4 while B speeds up (p_A + p_B stays fixed when vb = V2)."""
        self.play(rig.vA.animate.set_value(V1), rig.vB.animate.set_value(vb), run_time=rt, rate_func=smooth)

    def move_after(self, rig, rt, e=None, vb=V2):
        e = G["e"] if e is None else e
        self.play(rig.xA.animate.increment_value(V1 * e), rig.xB.animate.increment_value(vb * e),
                  run_time=rt, rate_func=linear)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        rig = self.rig_in(min(0.4, c.t(0.06)), readouts=False)
        self.approach(rig, min(1.3, c.t(0.2)))
        self.bump(rig)
        rig.arrow_on[1].set_value(0)
        self.play(rig.vA.animate.set_value(V1), run_time=0.4)
        # B: a question with two equal, uncoloured choices
        bc = rig.B.get_top() + UP * (0.55 if PORTRAIT else 0.7)
        q = lat("?", 64 if PORTRAIT else 76, weight=BOLD, color=WHITE).move_to(bc)
        aR = DashedVMobject(Arrow(bc + RIGHT * 0.35, bc + RIGHT * 1.25, buff=0, color=WHITE, stroke_width=7,
                                  max_tip_length_to_length_ratio=0.3), num_dashes=5)
        aL = DashedVMobject(Arrow(bc + LEFT * 0.35, bc + LEFT * 1.25, buff=0, color=WHITE, stroke_width=7,
                                  max_tip_length_to_length_ratio=0.3), num_dashes=5)
        qq = VGroup(aL, q, aR).set_z_index(8)
        if PORTRAIT:
            title = VGroup(MathTex(r"v_2 = \,?", font_size=70, color=C_B),
                           am("→ ወይስ ← ?", 52, weight=BOLD)).arrange(DOWN, buff=0.3).move_to([L["cx"], 0.4, 0])
        else:
            title = VGroup(MathTex(r"v_2 = \,?", font_size=80, color=C_B),
                           am("→ ወይስ ← ?", 58, weight=BOLD)).arrange(RIGHT, buff=0.6).move_to([0, -1.3, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(q, scale=0.5), Create(aL), Create(aR), FadeIn(title[0], shift=UP * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ወደ ፊት"))
        self.play(FadeIn(title[1], shift=UP * 0.2), run_time=c.t(0.1))
        self.play(Wiggle(aR, scale_value=1.15), run_time=0.6)
        self.play(Wiggle(aL, scale_value=1.15), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.6)))
        self.hook = Group(rig.body, rig.trk, qq, title)

    # ------------------------------------------------------------------ answer (portrait: tag under the row)
    def beat_answer(self, c, key, verdicts, head="ትክክለኛው መልስ"):
        """Kit beat_answer, except in 9:16 the ANSWER tag sits just under the answer row: inside the row it would
        cover 'positive x-axis', the very words that decide this question."""
        if not PORTRAIT:
            return super().beat_answer(c, key, verdicts, head)
        letters = list(verdicts)
        self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * (L["top"] + 0.2), UP)
        self.qcard.scale(0.92, about_edge=UP)      # room for the tag above the subtitle
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        self.play(FadeIn(self.qcard), run_time=c.t(0.12))
        marks = VGroup()
        for i, L_ in enumerate(letters):
            m = self.mark(i, ok=verdicts[L_])
            marks.add(m)
            self.sfx("pop", -16)
            self.play(FadeIn(m, scale=0.5), run_time=c.t(0.07))
        k = letters.index(key)
        row = self.opts[k]
        self.sfx("sparkle", -6)
        self.sfx("ding", -10, 0.1)
        tag = self.badge("ANSWER  " + key, color=C_ACC, size=24)
        tag.next_to(row[0], DOWN, buff=0.12).align_to(row[0], RIGHT).set_z_index(15)
        self.play(row[0].animate.set_stroke(C_ACC, width=7).set_fill("#2A2610", opacity=1),
                  *[self.opts[j].animate.set_opacity(0.45) for j in range(len(letters)) if j != k],
                  FadeIn(tag, shift=UP * 0.2), run_time=c.t(0.18))
        self.play(Flash(row[1], color=C_ACC, line_length=0.35, num_lines=14), run_time=c.left(0.6))
        self.answer_grp = VGroup(marks, tag)
        self.answer_tag, self.answer_k = tag, k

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

    def beat_trap(self, c):
        self.opts[3][0].set_stroke(DIM, width=2.5)
        neg = [self.phrase(self.opts[j], "negative") for j in (0, 1)]
        self.play(*[self.opts[j][0].animate.set_stroke(C_ACC, width=5) for j in (0, 1)],
                  *[self.opts[j].animate.set_opacity(0.4) for j in (2, 3)], run_time=c.t(0.1))
        self.play(*[Indicate(n, color=C_ACC, scale_factor=1.2) for n in neg if len(n)], run_time=0.6)
        c.until(self.at(c, "ሲቀንሱም"))
        chip = self.row_chip(0, [mtx(r"(32 - 84) \div 12 = -4.33", C_ACC, 34)], color=C_ACC,
                             **({"cover": 0.55} if PORTRAIT else {}))
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=c.t(0.12))
        self.play(Wiggle(self.opts[0][2]), run_time=0.6)
        c.until(self.at(c, "ኔጌቲቭ"))
        mark = lat("?", 44, weight=BOLD, color=C_ACC).next_to(chip, LEFT, buff=0.12).set_z_index(16)
        self.play(FadeIn(mark, scale=0.5), run_time=0.3)
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ lab: momentum before
    def beat_before(self, c, tt=False):
        rig = self.rig_in(c.t(0.06), mask_B=False)
        rig.build_bar()
        self.frozen(rig.frame, FadeIn(rig.frame), FadeIn(rig.cap), run_time=c.t(0.05))
        fs = G["font"] - 4
        eqA = MathTex(r"p_A = 8 \times 6 = 48", font_size=fs, color=C_A)
        eqB = MathTex(r"p_B = 12 \times 3 = 36", font_size=fs, color=C_B)
        eqs = VGroup(eqA, eqB).arrange(DOWN if PORTRAIT else RIGHT, buff=0.3 if PORTRAIT else 1.0)
        eqs.move_to(self.px(0, G["eq_y"] + 0.2, G["eq_y"] + 0.1))
        if not tt:
            c.until(self.at(c, "ኤ አርባ"))
        self.sfx("pop", -12)
        rig.segA.suspend_updating()
        self.play(GrowFromEdge(rig.segA, LEFT), FadeIn(eqA, shift=UP * 0.2), run_time=c.t(0.1))
        rig.segA.resume_updating()
        rig.nA.update()
        self.add(rig.nA)
        if not tt:
            c.until(self.at(c, "ቢ ሰላሳ"))
        self.sfx("pop", -12)
        rig.segB.suspend_updating()
        self.play(GrowFromEdge(rig.segB, LEFT), FadeIn(eqB, shift=UP * 0.2), run_time=c.t(0.1))
        rig.segB.resume_updating()
        rig.nB.update()
        self.add(rig.nB)
        c.until(self.at(c, "ሰማንያ"))
        self.sfx("ding", -10)
        self.frozen(rig.totro, FadeIn(rig.totro, shift=UP * 0.15), run_time=0.4)
        self.play(Circumscribe(rig.frame, color=C_P, buff=0.08), run_time=max(0.3, c.left(0.5)))
        self.eqs = eqs
        return rig

    # ------------------------------------------------------------------ lab: the collision (the "bank")
    def beat_bank(self, c, tt=False):
        rig = self.rig
        self.drop(self.eqs, rt=c.t(0.04))
        # hide v2 (still unknown)
        rig.roB.suspend_updating()
        self.play(FadeOut(rig.roB), FadeIn(rig.qB), run_time=0.3)
        self.remove(rig.roB)
        self.sfx("whoosh", -12)
        self.approach(rig, min(1.6, c.t(0.18)))
        self.bump(rig)
        lock = VGroup()
        self.play(Circumscribe(rig.totro, color=C_P), run_time=0.6)
        c.until(self.at(c, "ኤ አስራ" if tt else "ኤ ሲዘገይ"))
        # the payment: the boundary slides 16 to the left while the total stays 84
        self.sfx("whoosh", -10)
        rt = max(1.2, min(2.4, c.left(0.55)))
        self.collide(rig, rt)
        y, x0, u, h = G["by"], G["bx0"], G["bu"], G["bh"]
        lo, hi = np.array([x0 + 32 * u, y - h / 2 - 0.08, 0]), np.array([x0 + 48 * u, y - h / 2 - 0.08, 0])
        br = BraceBetweenPoints(lo, hi, DOWN, color=C_P)
        t16 = VGroup(mtx(r"16", C_P, 44), am("A → B", 28, color=C_P, weight=BOLD)).arrange(RIGHT, buff=0.15)
        t16.next_to(br, DOWN, buff=0.08)
        self.sfx("ding", -10)
        self.play(GrowFromCenter(br), FadeIn(t16, shift=UP * 0.1), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.pay = VGroup(br, t16)
        self.lock = lock

    # ------------------------------------------------------------------ lab: solve for v2
    def beat_solve(self, c, tt=False):
        rig = self.rig
        fs = G["font"]
        if PORTRAIT:
            fs = 46
        e1 = MathTex(r"p_B = 36 + 16 = 52", font_size=fs - 4, color=C_B)
        e2 = MathTex(r"v_2", "=", r"\frac{52}{12}", r"\approx", r"4.33\,\mathrm{m/s}", font_size=fs)
        e2[0].set_color(C_B), e2[4].set_color(C_B)
        blk = VGroup(e1, e2).arrange(DOWN if PORTRAIT else RIGHT, buff=0.3 if PORTRAIT else 0.9)
        fit(blk)
        blk.move_to(self.px(0, G["eq_y"] - 0.15, G["eq_y"] - 0.55))
        self.drop(self.lock, rt=c.t(0.04))
        self.play(Write(e1), run_time=c.t(0.16))
        c.until(self.at(c, "ለአስራ" if tt else "ሃምሳ ሁለት ለ"))
        self.play(Write(e2), run_time=c.t(0.2))
        c.until(self.at(c, "አራት ነጥብ", early=0.3))
        # reveal the live v2 readout and let both blocks move on (B slightly faster: a gap opens)
        rig.roB.resume_updating()
        self.sfx("ding", -8)
        self.play(FadeOut(rig.qB), FadeIn(rig.roB), Circumscribe(e2[4], color=C_B), run_time=0.5)
        self.remove(rig.qB)
        self.move_after(rig, max(0.8, c.left(0.8)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.solve_eq = VGroup(e1, e2)

    def beat_sign(self, c):
        rig = self.rig
        fs = G["font"]
        self.drop(self.solve_eq, self.pay, rt=c.t(0.05))
        good = MathTex(r"12\,v_2", "=", r"84 - 32", "=", r"+52", font_size=fs)
        good[0].set_color(C_B), good[2].set_color(C_P), good[4].set_color(C_B)
        bad = MathTex(r"32 - 84 = -52", font_size=fs - 6, color=C_BAD)
        blk = VGroup(good, bad).arrange(DOWN if PORTRAIT else RIGHT, buff=0.35 if PORTRAIT else 1.0)
        fit(blk)
        blk.move_to(self.px(0, G["eq_y"] - 0.1, G["eq_y"] - 0.5))
        self.play(Write(good[:3]), run_time=c.t(0.18))
        self.play(FadeIn(bad, shift=UP * 0.2), run_time=0.4)
        cross = Cross(bad, stroke_color=C_BAD, stroke_width=6)
        self.sfx("pop", -10)
        self.play(Create(cross), run_time=0.4)
        c.until(self.at(c, "ውጤቱ"))
        self.play(Write(good[3:]), run_time=0.5)
        self.sfx("ding", -8)
        plus = mtx(r"+x", C_B, 40).next_to(rig.arB, RIGHT, buff=0.15).set_z_index(8)
        self.play(Circumscribe(good[4], color=C_B), FadeIn(plus, shift=RIGHT * 0.2),
                  Indicate(rig.roB, color=C_B, scale_factor=1.1), run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.sign_grp = VGroup(good, bad, cross, plus)

    # ------------------------------------------------------------------ counterfactual: B at 3.71 m/s
    def beat_sanity(self, c):
        rig = self.rig
        fs = G["font"]
        self.drop(self.sign_grp, rt=c.t(0.05))
        rule = MathTex(r"v_2", r"\ge", r"v_1 = 4\,\mathrm{m/s}", font_size=fs)
        rule[0].set_color(C_B), rule[2].set_color(C_A)
        rule.move_to(self.px(0, G["eq_y"] - 0.1, G["eq_y"] - 0.4))
        self.play(Write(rule), run_time=c.t(0.08))
        # what-if world
        tag = boxed(am("3.71 ቢሆን?", 34, color=C_BAD, weight=BOLD), C_BAD)
        tag.move_to([-4.6, G["eq_y"] - 0.1, 0])
        tag.set_z_index(14)
        self.play(rig.vA.animate.set_value(U1), rig.vB.animate.set_value(U2),
                  rig.xA.animate.set_value(rig.contact_A), rig.xB.animate.set_value(rig.contact_B),
                  FadeIn(tag), run_time=c.t(0.06))
        c.until(self.at(c, "ቢ ከአራት"))
        self.collide(rig, c.t(0.06), vb=V2_TRAP)

        def overlap():
            a_r = rig.xA.get_value() + G["wA"] / 2
            b_l = rig.xB.get_value() - G["wB"] / 2
            w = a_r - b_l
            r = Rectangle(width=max(w, 0.01), height=min(G["hA"], G["hB"]), fill_color=C_BAD, fill_opacity=0.85,
                          stroke_width=0).move_to([(a_r + b_l) / 2, G["gy"] + min(G["hA"], G["hB"]) / 2, 0])
            return r.set_z_index(5) if w > 0.01 else r.set_opacity(0)
        ov = always_redraw(overlap)
        self.add(ov)
        rig.A.set_opacity(0.55)
        c.until(self.at(c, "ኤ በቢ"))
        self.sfx("whoosh", -10)
        self.move_after(rig, c.t(0.13), vb=V2_TRAP)
        bad = VGroup(x_mark(r=0.26), am("A ያልፋል!", 34, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        bad.move_to([4.6, G["eq_y"] - 0.1, 0]).set_z_index(15)
        self.sfx("pop", -8)
        rig.totro.set_color(C_BAD)
        self.play(FadeIn(bad, scale=0.6), Circumscribe(rig.totro, color=C_BAD), run_time=c.t(0.06))
        self.wait(max(1 / 30, min(0.5, c.left(0.2))))
        # back to the real world: 4.33 ≥ 4, a gap opens
        ov.clear_updaters()
        self.remove(ov)
        rig.A.set_opacity(1)
        self.play(FadeOut(bad), FadeOut(tag), rig.vA.animate.set_value(U1), rig.vB.animate.set_value(U2),
                  rig.xA.animate.set_value(rig.contact_A), rig.xB.animate.set_value(rig.contact_B), run_time=c.t(0.05))
        rig.totro.set_color(C_P)
        self.collide(rig, c.t(0.04))
        self.move_after(rig, max(1 / 30, c.left(0.5)))
        ok = VGroup(check_mark(r=0.26), am("4.33 ≥ 4", 34, color=C_GOOD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        ok.move_to([4.6, G["eq_y"] - 0.1, 0]).set_z_index(15)
        self.play(FadeIn(ok, scale=0.6), Indicate(rule[1], color=C_GOOD), run_time=max(1 / 30, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ energy: momentum kept, KE not
    def beat_energy(self, c):
        """YouTube only (landscape): before/after bars for p (equal) and KE (shrinks: inelastic)."""
        rig = self.rig
        self.clear(c.t(0.05))
        Wmax, x0 = 7.0, -2.6

        def bar(y, val, u, col, txt):
            r = Rectangle(width=val * u, height=0.5, fill_color=col, fill_opacity=0.85, stroke_width=0)
            r.move_to([x0, y, 0], aligned_edge=LEFT)
            t = mtx(txt, BG, 34).move_to(r)
            return r, t

        def side(y, word):
            return am(word, 26, color=DIM).next_to([x0, y, 0], LEFT, buff=0.15)

        yp, yk = 2.0, 0.0
        up, uk = Wmax / 84, Wmax / 198
        pb, pbt = bar(yp + 0.3, 84, up, C_P, r"84")
        pa, pat = bar(yp - 0.3, 84, up, C_P, r"84")
        kb, kbt = bar(yk + 0.3, 198, uk, C_KE, r"198\,\mathrm{J}")
        ka, kat = bar(yk - 0.3, 176.7, uk, C_KE, r"176.7\,\mathrm{J}")
        np_ = mtx(r"p", C_P, 44).move_to([x0 - 1.6, yp, 0])
        nk = mtx(r"KE", C_KE, 44).move_to([x0 - 1.6, yk, 0])
        sides = VGroup(side(yp + 0.3, "በፊት"), side(yp - 0.3, "በኋላ"), side(yk + 0.3, "በፊት"), side(yk - 0.3, "በኋላ"))
        okp = check_mark(r=0.2).move_to([x0 + Wmax + 0.5, yp, 0])
        lost = DashedVMobject(Rectangle(width=(198 - 176.7) * uk, height=0.5, stroke_color=C_BAD, stroke_width=3),
                              num_dashes=26).next_to(ka, RIGHT, buff=0)
        lt = am("ሙቀት · ድምፅ", 26, color=C_BAD, weight=BOLD).next_to(lost, DOWN, buff=0.12)
        xk = x_mark(r=0.2).move_to([x0 + Wmax + 0.5, yk, 0])
        head = am("ከግጭቱ በፊት እና በኋላ", 36, color=INK, weight=BOLD).move_to([0, 3.2, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.04))
        self.play(FadeIn(np_), FadeIn(sides[:2]), GrowFromEdge(pb, LEFT), FadeIn(pbt), run_time=c.t(0.08))
        self.play(GrowFromEdge(pa, LEFT), FadeIn(pat), run_time=c.t(0.08))
        self.sfx("ding", -12)
        self.play(FadeIn(okp, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ኪነቲክ"))
        self.play(FadeIn(nk), FadeIn(sides[2:]), GrowFromEdge(kb, LEFT), FadeIn(kbt), run_time=c.t(0.1))
        c.until(self.at(c, "ወደ መቶ"))
        self.play(GrowFromEdge(ka, LEFT), FadeIn(kat), run_time=c.t(0.1))
        self.sfx("pop", -10)
        self.play(Create(lost), FadeIn(lt), FadeIn(xk, scale=0.5), run_time=max(0.3, min(0.7, c.left(0.4))))
        label = am("inelastic collision", 34, color=C_KE, weight=BOLD).next_to(VGroup(kb, ka, lost), DOWN, buff=0.35)
        self.play(FadeIn(label, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        f = 44 if PORTRAIT else 52
        if short:
            l1 = MathTex(r"p_{\text{before}}", "=", r"p_{\text{after}}", font_size=f + 4)
            l1[0].set_color(C_P), l1[2].set_color(C_P)
            l2 = MathTex(r"v_2", r"\ge", r"v_1", font_size=f)
            l2[0].set_color(C_B), l2[2].set_color(C_A)
            l3 = am("(B ከፊት ነው)", 24, color=DIM)
            return [l1, VGroup(l2, l3).arrange(RIGHT, buff=0.3)]
        l1 = MathTex(r"m_1u_1", "+", r"m_2u_2", "=", r"m_1v_1", "+", r"m_2v_2", font_size=f)
        for i in (0, 4):
            l1[i].set_color(C_A)
        for i in (2, 6):
            l1[i].set_color(C_B)
        l2 = am("ከዚያ + / − አቅጣጫውን በስዕሉ አረጋግጡ", 28, color=INK)
        return [l1, l2]


VERDICT = {"A": False, "B": False, "C": False, "D": True}


def why_chips():
    s = 32 if PORTRAIT else 34
    return {"A": [mtx(r"32 - 52 = -20 \neq 84", C_BAD, s)],
            "B": [mtx(r"32 - 44.6 \neq 84", C_BAD, s)],
            "C": [mtx(r"3.71 < 4", C_BAD, s), am("A ያልፋል", 22, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("velocity of block B",))
        lines = self.q_stem[0]
        n1 = (len(lines) + 1) // 2
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(lines[:n1]), run_time=c.left(0.85))
        with self.cue("q2") as c:
            self.play(Write(lines[n1:]), run_time=c.left(0.85))
        with self.cue("q3") as c:
            c.until(self.at(c, "የቢ"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.12), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("before") as c:
            self.clear(c.t(0.05))
            self.beat_before(c)
        with self.cue("bank") as c:
            self.beat_bank(c)
        with self.cue("solve") as c:
            self.beat_solve(c)
        with self.cue("sign") as c:
            self.beat_sign(c)
        with self.cue("sanity") as c:
            self.beat_sanity(c)
        with self.cue("energy") as c:
            self.beat_energy(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:
                r.set_opacity(1)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["p = 48 + 36 = 84 kg·m/s",
                                "A 16 ለ B ይሰጣል → B = 36 + 16 = 52",
                                "v₂ = 52 ÷ 12 ≈ 4.33 m/s (+x)"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "magnetic field · straight wire")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("velocity of block B",))
        with self.cue("tt_q") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.05))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bank") as c:
            self.clear(0.3)
            self.beat_before_tt(c)
        with self.cue("tt_solve") as c:
            self.beat_solve(c, tt=True)
            ok = VGroup(check_mark(r=0.24), MathTex(r"v_2 = 4.33 \ge 4 = v_1", font_size=38, color=C_GOOD)).arrange(RIGHT, buff=0.15)
            ok.next_to(self.solve_eq, DOWN, buff=0.2).set_x(L["cx"])
            self.play(FadeIn(ok, scale=0.6), run_time=max(1 / 30, min(0.4, c.left(0.6))))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 6", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)

    def beat_before_tt(self, c):
        """TikTok: both bars at once, then the collision and the 16 payment in the same cue."""
        rig = self.rig_in(0.3)
        rig.build_bar()
        self.frozen(rig.frame, FadeIn(rig.frame), FadeIn(rig.cap), run_time=0.3)
        rig.segA.suspend_updating(), rig.segB.suspend_updating()
        self.sfx("pop", -12)
        self.play(GrowFromEdge(rig.segA, LEFT), GrowFromEdge(rig.segB, LEFT), run_time=c.t(0.1))
        rig.segA.resume_updating(), rig.segB.resume_updating()
        rig.nA.update(), rig.nB.update()
        self.add(rig.nA, rig.nB)
        c.until(self.at(c, "ሰማንያ"))
        self.sfx("ding", -10)
        self.frozen(rig.totro, FadeIn(rig.totro, shift=UP * 0.15), run_time=0.4)
        rig.roB.suspend_updating()
        self.play(FadeOut(rig.roB), FadeIn(rig.qB), run_time=0.3)
        self.remove(rig.roB)
        self.eqs = VGroup()
        c.until(self.at(c, "ኤ አስራ", early=1.9))
        self.sfx("whoosh", -12)
        self.approach(rig, 1.2)
        self.bump(rig)
        self.collide(rig, max(0.8, min(1.6, c.left(0.5))))
        y, x0, u, h = G["by"], G["bx0"], G["bu"], G["bh"]
        lo, hi = np.array([x0 + 32 * u, y - h / 2 - 0.08, 0]), np.array([x0 + 48 * u, y - h / 2 - 0.08, 0])
        br = BraceBetweenPoints(lo, hi, DOWN, color=C_P)
        t16 = VGroup(mtx(r"16", C_P, 34), am("A → B", 20, color=C_P, weight=BOLD)).arrange(RIGHT, buff=0.12)
        t16.next_to(br, DOWN, buff=0.06)
        self.sfx("ding", -10)
        self.play(GrowFromCenter(br), FadeIn(t16), run_time=max(1 / 30, min(0.5, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.pay = VGroup(br, t16)
        self.lock = VGroup()


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
