"""2017 E.C. Chemistry · Question 7 — Kc = 0.36 for SO₃(g) ⇌ SO₂(g) + O₂(g): which prediction can be drawn?
Only Kc is given, no current concentrations → Qc cannot be computed → the direction cannot be predicted (answer A).

What the animation shows:
    * hook: a flask of SO₃ / SO₂ / O₂ molecules, the equation and "Kc = 0.36 < 1"; two equal cards
      "← ወደ ግራ?" and "? መተንበይ አይቻልም?" (same colours, neither singled out).
    * trap: option C gets the chip "Kc < 1 ⇒ ← ?".
    * WHAT Kc MEANS: an equilibrium flask (10 SO₃ : 6 SO₂ : 6 O₂) and bars 1.0 / 0.6 / 0.6 M — at equilibrium
      the reactant wins; then that flask becomes the "finish" flag, and a "now" flask with "?" has no known route.
    * Qc vs Kc: the same formula, current vs equilibrium concentrations; a Q-vs-K number line (K fixed at 0.36,
      a cyan Q marker, a direction arrow pointing from Q toward K = the way the reaction runs).
    * MISSING DATA: a "?" card for [SO₃], [SO₂], [O₂] → Qc = ?; the "?" marker sweeps the line and the arrow
      flips → ⇌ → ← (nothing pins it down).
    * three ምሳሌ (example) mixtures, Qc computed live: 0.10 (→, molecules convert, Q climbs to K), 1.20 (←),
      0.36 (⇌). Then "same Kc, three outcomes".
    * answer A, why B/C/D each need a Qc, tip "K = finish, Q vs K = direction", recap, next: Question 8.
Colour code: Kc / equilibrium → yellow · Qc (current) → cyan · SO₃ / reverse (←) → violet ·
SO₂ / forward (→) → orange · O₂ → pink.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_K = C_ACC           # Kc / equilibrium (fixed target)
C_Q = "#22D3EE"       # Qc (current mixture)
C_SO3 = "#C084FC"     # SO₃ (reactant) — also "reverse / left"
C_SO2 = "#FB923C"     # SO₂ (product) — also "forward / right"
C_O2 = "#F472B6"      # O₂ (product)
C_FWD, C_REV = C_SO2, C_SO3
K_VAL = 0.36
VMAX = 1.3            # number-line range 0 … 1.3

_vs.SUB_COLOURS += [(r"\bKc\b|\bK\b", C_K), (r"\bQc\b|\bQ\b", C_Q),
                    (r"ወደ ቀኝ( \(→\))?", C_FWD), (r"ወደ ግራ( \(←\))?", C_REV)]

# display copy of the stem: the manifest keeps the paper's own string; on screen the formulas are typeset
STEM_TEX = (r"At a particular temperature, the equilibrium constant, $K_\mathrm{c} = 0.36$ for the reaction "
            r"$\mathrm{SO_3(g)}$ $\rightleftharpoons$ $\mathrm{SO_2(g)} + \mathrm{O_2(g)}$. "
            r"Which of the following predictions can be drawn from the given data?")
QD = dict(Q, stem=STEM_TEX)

KC = r"K_\mathrm{c}"
QC = r"Q_\mathrm{c}"


def tx(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def equation(size=48):
    """SO₃(g) ⇌ SO₂(g) + O₂(g), each species in its own colour (as the paper writes it)."""
    e = MathTex(r"\mathrm{SO_3(g)}", r"\rightleftharpoons", r"\mathrm{SO_2(g)}", "+", r"\mathrm{O_2(g)}",
                font_size=size)
    e[0].set_color(C_SO3)
    e[2].set_color(C_SO2)
    e[4].set_color(C_O2)
    return e


# ------------------------------------------------------------------------------------------------ molecules
def molecule(kind, k=1.0):
    if kind == "SO3":
        c = Dot(radius=0.075 * k, color=C_SO3)
        os_ = [Dot(radius=0.05 * k, color="#E9D5FF").move_to(0.105 * k * np.array([np.cos(a), np.sin(a), 0]))
               for a in (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)]
        m = VGroup(*os_, c)
    elif kind == "SO2":
        c = Dot(radius=0.075 * k, color=C_SO2)
        os_ = [Dot(radius=0.05 * k, color="#FED7AA").move_to(0.105 * k * np.array([np.cos(a), np.sin(a), 0]))
               for a in (-PI / 2 - 0.95, -PI / 2 + 0.95)]
        m = VGroup(*os_, c)
    else:
        m = VGroup(Dot(radius=0.058 * k, color=C_O2).shift(LEFT * 0.052 * k),
                   Dot(radius=0.058 * k, color=C_O2).shift(RIGHT * 0.052 * k))
    m.kind = kind
    return m


def flask_slots(n, seed=4, dmin=0.27):
    """n positions inside the conical body of a unit flask (neck half-width .26 at y .45, base half-width 1.05 at y −1.05).
    Packs tighter (smaller spacing) if n molecules do not fit."""
    while True:
        pts = _slots(n, seed, dmin)
        if len(pts) >= n or dmin < 0.15:
            return pts
        dmin *= 0.93


def _slots(n, seed, dmin):
    rng = np.random.default_rng(seed)
    pts, tries = [], 0
    while len(pts) < n and tries < 20000:
        tries += 1
        y = rng.uniform(-0.88, 0.25)
        hw = 0.26 + (0.45 - y) / 1.5 * 0.79 - 0.17
        x = rng.uniform(-hw, hw)
        p = np.array([x, y, 0])
        if all(np.linalg.norm(p - q) > dmin for q in pts):
            pts.append(p)
    return pts


class Flask(VGroup):
    """An Erlenmeyer flask holding SO₃ / SO₂ / O₂ molecules that jiggle. counts = (n_SO3, n_SO2, n_O2).
    Molecule positions are stored relative to an invisible reference dot + unit segment, so the flask can be moved
    and scaled freely. .start() switches the jiggle on; forward(n) / reverse(n) return conversion animations."""

    def __init__(self, counts, extra=3, seed=4, dashed=False, mols=True):
        super().__init__()
        pts = [(-0.26, 1.25), (-0.26, 0.45), (-1.05, -1.05), (1.05, -1.05), (0.26, 0.45), (0.26, 1.25)]
        P = [np.array([x, y, 0]) for x, y in pts]
        body = Polygon(*P[1:5], stroke_width=0, fill_color=C_PANEL, fill_opacity=0.85)
        glass = VMobject(stroke_color=INK, stroke_width=5).set_points_as_corners(P)
        if dashed:
            glass = DashedVMobject(glass, num_dashes=40)
        rim = Line(P[0] + LEFT * 0.08, P[0] + RIGHT * 0.6, stroke_color=INK, stroke_width=5)
        rim.put_start_and_end_on(P[0] + LEFT * 0.08, P[5] + RIGHT * 0.08)
        self.ref = Dot(ORIGIN, radius=0.001, fill_opacity=0, stroke_width=0)
        self.unit = Line(ORIGIN, RIGHT, stroke_opacity=0, stroke_width=0)
        self.add(body, glass, rim, self.ref, self.unit)
        n = sum(counts)
        self.slots = flask_slots(n + extra, seed)
        rng = np.random.default_rng(seed + 7)
        kinds = ["SO3"] * counts[0] + ["SO2"] * counts[1] + ["O2"] * counts[2]
        rng.shuffle(kinds)
        self.mols = VGroup()
        for i, kd in enumerate(kinds if mols else []):
            m = molecule(kd)
            m.rel = self.slots[i]
            m.ph = rng.uniform(0, TAU)
            m.move_to(m.rel)
            self.mols.add(m)
        self.free = list(self.slots[len(self.mols):])
        self.add(self.mols)
        self.t = 0.0

    def k(self):
        return self.unit.get_length()

    def abs_pos(self, rel):
        return self.ref.get_center() + self.k() * rel

    def start(self):
        def jig(g, dt):
            self.t += dt
            k, o = self.k(), self.ref.get_center()
            for m in g:
                off = 0.028 * np.array([np.sin(5.5 * self.t + m.ph), np.cos(6.5 * self.t + 1.3 * m.ph), 0])
                m.move_to(o + k * (m.rel + off))
        self.mols.add_updater(jig)
        return self

    def of(self, kind):
        return [m for m in self.mols if m.kind == kind]

    def forward(self, n):
        """n × SO₃ → SO₂ + O₂: the SO₃ turns into SO₂ in place, a new O₂ grows in a free slot."""
        anims = []
        for m in self.of("SO3")[:n]:
            tgt = molecule("SO2", self.k()).move_to(m.get_center())
            anims.append(Transform(m, tgt))
            m.kind = "SO2"
            if self.free:
                o = molecule("O2", self.k())
                o.rel, o.ph = self.free.pop(0), m.ph + 1.0
                o.move_to(self.abs_pos(o.rel))
                self.mols.add(o)
                anims.append(GrowFromCenter(o))
        return anims

    def reverse(self, n):
        """n × (SO₂ + O₂) → SO₃: the O₂ flies into the SO₂, which turns into SO₃. Returns (anims, gone)."""
        anims, gone = [], []
        for m, o in list(zip(self.of("SO2"), self.of("O2")))[:n]:
            tgt = molecule("SO3", self.k()).move_to(m.get_center())
            anims.append(Transform(m, tgt))
            m.kind = "SO3"
            self.mols.remove(o)
            self.free.append(o.rel)
            anims.append(o.animate.move_to(m.get_center()).scale(0.2).set_opacity(0))
            gone.append(o)
        return anims, gone


# ------------------------------------------------------------------------------------------------ Q-vs-K line
class QKLine(VGroup):
    def __init__(self, x0, y, length):
        super().__init__()
        self.x0, self.y, self.len = x0, y, length
        sz = 30 if PORTRAIT else 34
        self.line = Arrow(self.n2p(0) + LEFT * 0.1, self.n2p(VMAX) + RIGHT * 0.25, buff=0, color=DIM,
                          stroke_width=5, max_tip_length_to_length_ratio=0.03)
        ticks = VGroup(*[Line(self.n2p(v) + DOWN * 0.1, self.n2p(v) + UP * 0.1, color=DIM, stroke_width=3)
                         for v in (0, 0.5, 1.0)])
        nums = VGroup(*[tx(s, sz - 4, DIM).next_to(self.n2p(v), DOWN, buff=0.2) for v, s in ((0, "0"), (1.0, "1"))])
        self.kbar = Line(self.n2p(K_VAL) + DOWN * 0.32, self.n2p(K_VAL) + UP * 0.32, color=C_K, stroke_width=7)
        self.klab = tx(KC + " = 0.36", sz, C_K).next_to(self.kbar, DOWN, buff=0.12)
        self.add(self.line, ticks, nums, self.kbar, self.klab)

    def n2p(self, v):
        return np.array([self.x0 + self.len * v / VMAX, self.y, 0])


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def clear(self, rt=0.5, keep=()):
        # the always_redraw direction arrow cannot be faded (FadeOut of a rebuilt Arrow fails): switch it off first
        if hasattr(self, "NL"):
            self.arrow_on = False
            self.remove(self.NL["arr"])
        super().clear(rt, keep)

    # ------------------------------------------------------------------ hook: Kc < 1 … left, or no prediction?
    def option_card(self, icon, text):
        t = am(text, 34 if PORTRAIT else 36, color=INK, weight=BOLD)
        g = VGroup(icon, t).arrange(RIGHT, buff=0.3)
        box = RoundedRectangle(corner_radius=0.18, width=g.width + 0.6, height=g.height + 0.45, stroke_color=DIM,
                               stroke_width=3, fill_color=C_CARD, fill_opacity=1)
        return VGroup(box, g.move_to(box))

    def beat_hook(self, c):
        if PORTRAIT:
            ep, kp, fp, fs = UP * 4.55, UP * 3.55, UP * 1.75, 1.2
        else:
            ep, kp, fp, fs = np.array([2.0, 2.4, 0]), np.array([2.0, 1.2, 0]), np.array([-4.5, 0.55, 0]), 1.55
        eq = equation(50 if PORTRAIT else 58).move_to(ep + (L["cx"] * RIGHT if PORTRAIT else ORIGIN))
        fit(eq)
        fl = Flask((5, 4, 4), extra=0, seed=9).scale(fs).move_to(fp + (L["cx"] * RIGHT if PORTRAIT else ORIGIN))
        kc = tx(KC + " = 0.36", 72 if PORTRAIT else 80, C_K)
        lt1 = tx("< 1", 72 if PORTRAIT else 80, C_K)
        fit(VGroup(kc, lt1).arrange(RIGHT, buff=0.25).move_to(kp + (L["cx"] * RIGHT if PORTRAIT else ORIGIN)))
        c1 = self.option_card(tx(r"\boldsymbol{\leftarrow}", 60, INK), "ወደ ግራ?")
        c2 = self.option_card(lat("?", 48, color=INK, weight=BOLD), "መተንበይ አይቻልም?")
        if PORTRAIT:
            for cc in (c1, c2):
                cc[0].stretch_to_fit_width(5.6)
            VGroup(c1, c2).arrange(DOWN, buff=0.3).move_to([L["cx"], -1.15, 0])
            for cc in (c1, c2):
                cc[1].move_to(cc[0])
        else:
            w = max(c1.width, c2.width)
            for cc in (c1, c2):
                cc[0].stretch_to_fit_width(w)
                cc[1].move_to(cc[0])
            VGroup(c1, c2).arrange(RIGHT, buff=0.5).move_to([2.0, -1.15, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(fl, scale=0.9), FadeIn(eq, shift=DOWN * 0.2), FadeIn(kc, shift=UP * 0.2), run_time=0.5)
        fl.start()
        c.until(self.at(c, "ያንሳል"))
        self.sfx("pop", -10)
        self.play(FadeIn(lt1, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ወደ ግራ"))
        self.sfx("pop", -12)
        self.play(FadeIn(c1, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -12)
        self.play(FadeIn(c2, shift=UP * 0.2), run_time=0.4)
        self.play(Wiggle(c1[1]), Wiggle(c2[1]), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.42))
        c.until(self.at(c, "መረጃ"))
        self.hl_box()
        self.wait(max(1 / 30, c.left(0.5)))

    def hl_box(self):
        if len(self.q_hl):
            box = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
            self.sfx("pop", -10)
            self.play(Create(box), run_time=0.4)
            self.play(Wiggle(box), run_time=0.5)

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        C = self.opts[2]
        self.play(C[0].animate.set_stroke(C_REV, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 3)],
                  run_time=c.t(0.08))
        chip = self.row_chip(2, [tx(KC + r" < 1", 34, C_K), tx(r"\Rightarrow\ \boldsymbol{\leftarrow}\,?", 34, C_REV)],
                             color=C_REV)
        c.until(self.at(c, "ኬ ሲ"))
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ወደ ግራ"))
        self.play(Wiggle(chip), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ what a small Kc means
    def beat_kmeans(self, c):
        fl = Flask((10, 6, 6), extra=0, seed=21).scale(1.6).move_to([-4.0, 0.15, 0])
        lab = VGroup(am("equilibrium", 32, color=C_K, weight=BOLD), am("(ሚዛን)", 30, color=C_K)
                     ).arrange(RIGHT, buff=0.15).next_to(fl, UP, buff=0.3)
        base = -1.5
        bars, labs, vals = VGroup(), VGroup(), VGroup()
        for x, v, col, f in ((1.0, 1.0, C_SO3, r"\mathrm{SO_3}"), (2.7, 0.6, C_SO2, r"\mathrm{SO_2}"),
                             (4.4, 0.6, C_O2, r"\mathrm{O_2}")):
            b = Rectangle(width=1.1, height=3.0 * v, stroke_width=0, fill_color=col, fill_opacity=0.9)
            b.move_to([x, base + 1.5 * v, 0])
            bars.add(b)
            labs.add(tx(f, 38, col).next_to([x, base, 0], DOWN, buff=0.18))
            vals.add(tx(f"{v:.1f}" + r"\ \mathrm{M}", 32, INK).next_to(b, UP, buff=0.12))
        axis = Line([0.2, base, 0], [5.2, base, 0], color=DIM, stroke_width=3)
        head = tx(KC + " = 0.36 < 1", 46, C_K).move_to([2.7, 3.0, 0])
        self.play(FadeIn(fl, scale=0.9), FadeIn(lab), FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.1))
        fl.start()
        self.play(Create(axis), FadeIn(labs), run_time=0.3)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.25), FadeIn(vals, lag_ratio=0.25),
                  run_time=1.0)
        c.until(self.at(c, "ሪአክታንቱ"))
        win = am("reactant ይበዛል", 30, color=C_SO3, weight=BOLD).next_to(vals[0], UP, buff=0.15)
        self.sfx("ding", -12)
        self.play(FadeIn(win, shift=UP * 0.15), Circumscribe(bars[0], color=C_SO3, buff=0.08),
                  run_time=0.8)
        self.wait(max(1 / 30, c.left(0.5)))
        self.KM = dict(fl=fl, lab=lab, rest=VGroup(bars, labs, vals, axis, head, win))

    def beat_kend(self, c):
        KM = self.KM
        fl = KM["fl"]
        self.drop(KM["rest"], rt=c.t(0.06))
        flag_pole = Line(ORIGIN, UP * 0.9, color=C_K, stroke_width=5)
        flag = Polygon(UP * 0.9, UP * 0.6 + RIGHT * 0.5, UP * 0.3, fill_color=C_K, fill_opacity=1, stroke_width=0)
        fin = VGroup(flag_pole, flag)
        fin_lab = VGroup(am("መድረሻ", 34, color=C_K, weight=BOLD), tx("(" + KC + ")", 34, C_K)).arrange(RIGHT, buff=0.15)
        self.play(fl.animate.scale(0.75).move_to([4.0, 0.0, 0]), FadeOut(KM["lab"]), run_time=0.8)
        fin.next_to(fl, UP, buff=0.1).shift(LEFT * 0.15)
        fin_lab.next_to(fin, RIGHT, buff=0.2).align_to(fin, DOWN)
        self.sfx("pop", -10)
        self.play(Create(flag_pole), FadeIn(flag, shift=RIGHT * 0.2), FadeIn(fin_lab), run_time=0.5)
        c.until(self.at(c, "አሁን"))
        now = Flask((0, 0, 0), extra=0, dashed=True, mols=False).scale(1.2).move_to([-4.0, 0.0, 0])
        qm = lat("?", 90, color=C_Q, weight=BOLD).move_to(now.get_center() + DOWN * 0.35)
        now_lab = VGroup(am("አሁን", 34, color=C_Q, weight=BOLD), am("(now)", 30, color=C_Q)).arrange(RIGHT, buff=0.15)
        now_lab.next_to(now, UP, buff=0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(now, shift=RIGHT * 0.2), FadeIn(qm, scale=0.5), FadeIn(now_lab), run_time=0.5)
        c.until(self.at(c, "ወዴት"))
        arr = CurvedArrow(now.get_right() + UP * 0.6 + RIGHT * 0.2, fl.get_left() + UP * 0.6 + LEFT * 0.2,
                          angle=-PI / 3, color=DIM, stroke_width=6)
        aq = lat("?", 60, color=INK, weight=BOLD).next_to(arr, UP, buff=0.1)
        self.play(Create(arr), FadeIn(aq, scale=0.5), run_time=0.6)
        self.play(Wiggle(aq, scale_value=1.3), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ Qc vs Kc
    def formulas(self):
        if PORTRAIT:
            kp, qp, sz = UP * 3.9 + RIGHT * L["cx"], UP * 2.1 + RIGHT * L["cx"], 44
        else:
            kp, qp, sz = UP * 2.75, UP * 1.0, 50
        kf = MathTex(KC, "=", r"\frac{[\mathrm{SO_2}]_\mathrm{eq}\,[\mathrm{O_2}]_\mathrm{eq}}{[\mathrm{SO_3}]_\mathrm{eq}}",
                     "=", "0.36", font_size=sz, color=C_K).move_to(kp)
        qf = MathTex(QC, "=", r"\frac{[\mathrm{SO_2}]\,[\mathrm{O_2}]}{[\mathrm{SO_3}]}", font_size=sz, color=C_Q)
        qf.move_to(qp)
        fit(kf)
        if not PORTRAIT:
            qf.align_to(kf, LEFT)
        return kf, qf

    def beat_qc(self, c):
        kf, qf = self.formulas()
        self.play(Write(kf), run_time=c.t(0.18))
        c.until(self.at(c, "ኪው"))
        self.sfx("pop", -10)
        self.play(Write(qf), run_time=0.8)
        c.until(self.at(c, "ቀመሩ"))
        b1 = SurroundingRectangle(kf[2], color=C_K, buff=0.1, corner_radius=0.1)
        b2 = SurroundingRectangle(qf[2], color=C_Q, buff=0.1, corner_radius=0.1)
        self.play(Create(b1), Create(b2), run_time=0.6)
        c.until(self.at(c, "የአሁኑን"))
        now = VGroup(am("አሁን ያለው", 30, color=C_Q, weight=BOLD), am("(current)", 28, color=C_Q)).arrange(DOWN, buff=0.08)
        now.next_to(b2, RIGHT, buff=0.4)
        eqt = VGroup(am("ሚዛን ላይ", 30, color=C_K, weight=BOLD), am("(equilibrium)", 28, color=C_K)).arrange(DOWN, buff=0.08)
        eqt.next_to(kf, RIGHT, buff=0.4)
        now.align_to(eqt, LEFT)
        if eqt.get_right()[0] > 6.8:
            VGroup(now, eqt).shift(LEFT * (eqt.get_right()[0] - 6.8))
        self.sfx("pop", -12)
        self.play(FadeIn(eqt, shift=LEFT * 0.2), FadeIn(now, shift=LEFT * 0.2), run_time=0.5)
        self.play(Indicate(now, color=C_Q, scale_factor=1.08), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.S = dict(kf=kf, qf=qf, deco=VGroup(b1, b2, now, eqt), fsz=qf.font_size)

    # ------------------------------------------------------------------ number line + Q marker
    def build_line(self):
        if PORTRAIT:
            nl = QKLine(-3.3, -0.55, 6.0)
        else:
            nl = QKLine(-6.0, -1.45, 12.0)
        qv = ValueTracker(0.12)
        tri = Triangle(fill_color=C_Q, fill_opacity=1, stroke_width=0).scale(0.15).rotate(PI)
        qlab = tx(QC, 36, C_Q)
        qmk = VGroup(tri, qlab)

        def place(m):
            p = nl.n2p(min(VMAX, max(0, qv.get_value())))
            m[0].move_to(p + UP * 0.24)
            m[1].next_to(m[0], UP, buff=0.08)
        qmk.add_updater(place)
        place(qmk)
        self.arrow_on = True

        def arrow():
            if not self.arrow_on:
                return VGroup()
            q = qv.get_value()
            p = nl.n2p(min(VMAX, max(0, q))) + UP * (1.18 if PORTRAIT else 1.12)
            if abs(q - K_VAL) < 0.012:
                return tx(r"\boldsymbol{\rightleftharpoons}", 60, C_K).move_to(p)
            d = RIGHT if q < K_VAL else LEFT
            col = C_FWD if q < K_VAL else C_REV
            return Arrow(p - d * 0.45, p + d * 0.55, buff=0, color=col, stroke_width=10,
                         max_tip_length_to_length_ratio=0.4, max_stroke_width_to_length_ratio=12)
        arr = always_redraw(arrow)
        self.NL = dict(nl=nl, qv=qv, qmk=qmk, arr=arr)
        return self.NL

    def region_labels(self):
        nl = self.NL["nl"]
        sz = 30 if PORTRAIT else 38
        lt = tx(QC + "<" + KC + r"\ \Rightarrow\ \boldsymbol{\rightarrow}", sz, C_FWD)
        gt = tx(QC + ">" + KC + r"\ \Rightarrow\ \boldsymbol{\leftarrow}", sz, C_REV)
        xk = nl.n2p(K_VAL)
        y = nl.y - (1.15 if PORTRAIT else 1.05)
        if PORTRAIT:
            lt = tx(r"Q<K\ \boldsymbol{\rightarrow}", sz, C_FWD)
            gt = tx(r"Q>K\ \boldsymbol{\leftarrow}", sz, C_REV)
            lt.move_to([xk[0] - 0.15 - lt.width / 2, y, 0])
            gt.move_to([xk[0] + 0.15 + gt.width / 2, y, 0])
        else:
            lt.move_to([(nl.n2p(0)[0] + xk[0]) / 2, y, 0])
            gt.move_to([(xk[0] + nl.n2p(VMAX)[0]) / 2, y, 0])
        h = 0.5
        tl = Rectangle(width=xk[0] - nl.n2p(0)[0], height=h, stroke_width=0, fill_color=C_FWD, fill_opacity=0.18)
        tl.move_to([(nl.n2p(0)[0] + xk[0]) / 2, nl.y, 0])
        tg = Rectangle(width=nl.n2p(VMAX)[0] - xk[0], height=h, stroke_width=0, fill_color=C_REV, fill_opacity=0.18)
        tg.move_to([(xk[0] + nl.n2p(VMAX)[0]) / 2, nl.y, 0])
        return lt, gt, tl.set_z_index(-1), tg.set_z_index(-1)

    def slide(self, v, rt):
        self.play(self.NL["qv"].animate.set_value(v), run_time=rt, rate_func=smooth)

    def beat_rule(self, c):
        if not hasattr(self, "S"):   # TikTok: no qc cue before → bring the two formulas in quickly
            kf, qf = self.formulas()
            self.play(FadeIn(kf, shift=DOWN * 0.2), FadeIn(qf, shift=DOWN * 0.2), run_time=c.t(0.08))
            self.S = dict(kf=kf, qf=qf, deco=VGroup(), fsz=qf.font_size)
        N = self.build_line()
        lt, gt, tl, tg = region_labels = self.region_labels()
        self.NL["regions"] = VGroup(*region_labels)
        self.add(N["qv"])
        self.play(FadeIn(N["nl"]), run_time=c.t(0.08))
        self.play(FadeIn(N["qmk"]), run_time=0.3)
        self.add(N["arr"])
        self.sfx("pop", -12)
        self.play(FadeIn(tl), FadeIn(lt, shift=UP * 0.15), run_time=0.4)
        c.until(self.at(c, "ከበለጠ"))
        self.sfx("whoosh", -14)
        self.play(FadeIn(tg), FadeIn(gt, shift=UP * 0.15), run_time=0.3)
        self.slide(0.95, 0.9)
        c.until(self.at(c, "እኩል"))
        self.slide(K_VAL, 0.8)
        self.sfx("ding", -12)
        self.play(Flash(N["nl"].kbar.get_top(), color=C_K, line_length=0.25, num_lines=12),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the data are missing
    def beat_missing(self, c):
        N, S = self.NL, self.S
        sz = 38 if PORTRAIT else 44
        rows = VGroup()
        for f, col in ((r"[\mathrm{SO_3}]", C_SO3), (r"[\mathrm{SO_2}]", C_SO2), (r"[\mathrm{O_2}]", C_O2)):
            qbox = VGroup(RoundedRectangle(corner_radius=0.08, width=0.55, height=0.6, stroke_color=DIM, stroke_width=3,
                                           fill_color=C_CARD, fill_opacity=1), lat("?", sz - 10, color=INK, weight=BOLD))
            qbox[1].move_to(qbox[0])
            rows.add(VGroup(tx(f + "=", sz, col), qbox).arrange(RIGHT, buff=0.15))
        if PORTRAIT:
            rows.arrange(RIGHT, buff=0.35)
            fit(rows, L["max_w"] - 0.2)
            rows.move_to(S["kf"])
            out = [S["kf"]]
        else:
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            head = am("ጥያቄው የሰጠን", 28, color=DIM)
            rows = VGroup(head, *rows).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            rows.move_to([5.3, 1.75, 0])
            out = [S["deco"]]
        self.miss_rows = rows
        self.drop(*out, rt=c.t(0.05))
        for r in rows:
            self.sfx("pop", -14)
            self.play(FadeIn(r, shift=LEFT * 0.2), run_time=c.t(0.06))
        c.until(self.at(c, "ስለዚህ"))
        qq = MathTex(QC, "=", r"\frac{(\,?\,)(\,?\,)}{(\,?\,)}", "=", "?", font_size=S["fsz"],
                     color=C_Q).move_to(S["qf"], aligned_edge=LEFT)
        qq[4].set_color(INK).scale(1.3)
        fit(qq)
        newlab = lat("?", 40, color=C_Q, weight=BOLD).move_to(N["qmk"][1])
        self.sfx("whoosh", -12)
        self.play(TransformMatchingTex(S["qf"], qq), run_time=0.6)
        S["qf"] = qq
        N["qmk"].suspend_updating()
        self.play(Transform(N["qmk"][1], newlab), run_time=0.3)
        N["qmk"].resume_updating()
        # the unknown Q could be anywhere: the arrow flips as it sweeps through K
        t = max(1.0, c.left(0.92))
        for v, f in ((1.2, 0.3), (0.06, 0.4), (0.8, 0.3)):
            self.slide(v, t * f)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ three example mixtures (YouTube)
    MIX = [dict(c=(1.0, 0.2, 0.5), x=0.2054, n=2, rel="<", word="ወደ ቀኝ", col=C_FWD, mk="ከኬ"),
           dict(c=(0.2, 0.6, 0.4), x=-0.1374, n=1, rel=">", word="ወደ ግራ", col=C_REV, mk="ከኬ"),
           dict(c=(0.5, 0.6, 0.3), x=0.0, n=0, rel="=", word="ሚዛን", col=C_K, mk="ሚዛን")]

    def beat_mix(self, c, i):
        N, M = self.NL, self.MIX[i]
        qv = N["qv"]
        leftovers = []
        if i == 0:
            S = self.S
            leftovers = [S["kf"], S["qf"], S["deco"], self.miss_rows, N["regions"]]
            self.arrow_on = False
            self.eq_top = equation(46).move_to(UP * 3.45)
        else:
            leftovers = [self.MX["grp"], self.MX["fl"]]
            self.arrow_on = False
        self.drop(*leftovers, N["qmk"], rt=c.t(0.06))
        a0, b0, o0 = M["c"]
        fl = Flask((round(a0 * 10), round(b0 * 10), round(o0 * 10)), extra=3, seed=30 + i).scale(1.3)
        fl.move_to([-5.15, 1.25, 0])
        chip = self.badge(f"ምሳሌ {i + 1}", color=C_Q, size=24)
        chip.next_to(fl, UP, buff=0.15)
        xt = ValueTracker(0.0)
        trs = [ValueTracker(a0), ValueTracker(b0), ValueTracker(o0)]
        trs[0].add_updater(lambda m: m.set_value(a0 - xt.get_value()))
        trs[1].add_updater(lambda m: m.set_value(b0 + xt.get_value()))
        trs[2].add_updater(lambda m: m.set_value(o0 + xt.get_value()))
        table = VGroup()
        for tr, f, col, kd in zip(trs, (r"[\mathrm{SO_3}]", r"[\mathrm{SO_2}]", r"[\mathrm{O_2}]"),
                                  (C_SO3, C_SO2, C_O2), ("SO3", "SO2", "O2")):
            table.add(VGroup(molecule(kd, 1.6), self.readout(f, tr, "M", 1, color=col, size=40)).arrange(RIGHT, buff=0.25))
        table.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([-1.75, 1.35, 0])
        q0 = b0 * o0 / a0
        sub = MathTex(QC, "=", r"\frac{(%.1f)(%.1f)}{(%.1f)}" % (b0, o0, a0), "=", f"{q0:.2f}", font_size=46)
        sub[0].set_color(C_Q)
        sub[4].set_color(C_Q)
        sub.move_to([3.6, 2.0, 0])
        qv.clear_updaters()
        qv.set_value(q0)
        live = self.readout(QC, qv, "", 2, color=C_Q, size=50)
        cmp_ = tx(M["rel"] + KC, 50, C_K if M["rel"] == "=" else M["col"])
        row = VGroup(live, cmp_).arrange(RIGHT, buff=0.3).move_to([3.6, 0.6, 0])
        word = am(M["word"], 36, color=M["col"], weight=BOLD)
        word.next_to(row, RIGHT, buff=0.35)
        if word.get_right()[0] > 6.9:
            VGroup(row, word).shift(LEFT * (word.get_right()[0] - 6.9))
        anims = [FadeIn(fl, scale=0.9), FadeIn(chip, shift=DOWN * 0.15), FadeIn(table, shift=LEFT * 0.2)]
        if i == 0:
            anims.append(FadeIn(self.eq_top, shift=DOWN * 0.2))
        self.play(*anims, run_time=c.t(0.1))
        self.add(xt, *trs)
        fl.start()
        c.until(self.at(c, "ኪው"))
        self.sfx("pop", -10)
        self.play(Write(sub), run_time=0.7)
        place = N["qmk"].get_updaters()[0]
        if i == 0:   # the marker's label goes back from "?" to Qc
            N["qmk"].remove(N["qmk"][1])
            N["qmk"].add(tx(QC, 36, C_Q))
        place(N["qmk"])
        self.arrow_on = True
        self.play(FadeIn(row[0]), FadeIn(N["qmk"], shift=DOWN * 0.2), run_time=0.4)
        self.add(N["arr"])
        c.until(self.at(c, M["mk"]))
        self.sfx("pop", -10)
        self.play(FadeIn(cmp_, scale=0.6), FadeIn(word, shift=LEFT * 0.2), run_time=0.4)
        qv.add_updater(lambda m: m.set_value(trs[1].get_value() * trs[2].get_value() / trs[0].get_value()))
        if M["n"]:
            rt = max(0.8, min(2.2, c.left(0.75)))
            if M["x"] > 0:
                conv, gone = fl.forward(M["n"]), []
            else:
                conv, gone = fl.reverse(M["n"])
            self.sfx("whoosh", -14)
            self.play(xt.animate.set_value(M["x"]), *conv, run_time=rt, rate_func=smooth)
            self.remove(*gone)
            self.sfx("ding", -12)
        else:
            self.sfx("ding", -12)
            self.play(Indicate(self.eq_top[1], color=C_K, scale_factor=1.3), Indicate(cmp_, color=C_K),
                      run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.MX = dict(grp=VGroup(chip, table, sub, row, word), fl=fl)

    def beat_same(self, c):
        head = VGroup(am("አንድ አይነት", 36, color=C_K, weight=BOLD), tx(KC + " = 0.36", 52, C_K)).arrange(RIGHT, buff=0.3)
        head.move_to(UP * 2.9)
        cols = VGroup()
        for qs, sym, col, w in (("0.10", r"\boldsymbol{\rightarrow}", C_FWD, "ወደ ቀኝ"),
                                ("1.20", r"\boldsymbol{\leftarrow}", C_REV, "ወደ ግራ"),
                                ("0.36", r"\boldsymbol{\rightleftharpoons}", C_K, "ሚዛን")):
            cols.add(VGroup(tx(QC + " = " + qs, 44, C_Q), tx(sym, 110, col), am(w, 36, color=col, weight=BOLD)
                            ).arrange(DOWN, buff=0.25))
        cols.arrange(RIGHT, buff=1.6).move_to(UP * 0.55)
        boxes = VGroup(*[SurroundingRectangle(cc, buff=0.3, corner_radius=0.18, color=DIM, stroke_width=2.5)
                         for cc in cols])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "ሶስት"))
        for cc, bx in zip(cols, boxes):
            self.sfx("pop", -12)
            self.play(FadeIn(bx), FadeIn(cc, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ብቻውን"))
        verdict = VGroup(tx(KC, 52, C_K), am("ብቻ", 40, color=INK, weight=BOLD), tx(r"\Rightarrow", 52, INK),
                         lat("?", 70, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.65)
        self.sfx("ding", -10)
        self.play(FadeIn(verdict, scale=0.7), run_time=0.5)
        self.play(Wiggle(verdict[3], scale_value=1.4), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        sz = L["body"] - 2
        r1 = VGroup(tx(KC, sz + 12, C_K), tx(r"\to", sz + 8), am("መድረሻው (equilibrium)", sz, color=C_K, weight=BOLD)
                    ).arrange(RIGHT, buff=0.25)
        r2 = VGroup(tx(QC + r"\ \mathrm{vs}\ " + KC, sz + 12, C_Q), tx(r"\to", sz + 8),
                    am("አቅጣጫው (direction)", sz, color=C_Q, weight=BOLD)).arrange(RIGHT, buff=0.25)
        r3 = VGroup(tx(QC, sz + 12, C_Q), am("የለም", sz, color=INK, weight=BOLD), tx(r"\to", sz + 8),
                    am("አቅጣጫ የለም!", sz, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            for r in (r1, r2):
                r.arrange(RIGHT, buff=0.2)
        rows = [r3] if short else [r1, r2, r3]
        g = self.card("አስታውሱ" if short else "የፈተና ምክር", [VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.4)])
        box, content = g
        body = content[1]
        for r in body:
            r.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        marks = ["ኪው"] if short else ["ኬ መድረሻውን", "ኪው ከኬ", None]
        for r, mk in zip(body, marks):
            if mk:
                c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(r.animate.set_opacity(1), run_time=max(0.2, min(0.45, c.left(0.3))))
        self.play(Indicate(body[-1][-1], color=C_ACC, scale_factor=1), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


def why_chips():
    s = 30 if PORTRAIT else 34
    need = lambda: am("ያስፈልጋል", 22 if PORTRAIT else 24, color=INK)  # noqa: E731
    return {"B": [tx(QC + "<" + KC, s, C_FWD), need()],
            "C": [tx(QC + ">" + KC, s, C_REV), need()],
            "D": [tx(QC + "=" + KC, s, C_K), need()]}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(QD, highlight=("given data",))
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("k_means") as c:
            self.clear(c.t(0.05))
            self.beat_kmeans(c)
        with self.cue("k_end") as c:
            self.beat_kend(c)
        with self.cue("qc") as c:
            self.clear(c.t(0.06))
            self.beat_qc(c)
        with self.cue("rule") as c:
            self.beat_rule(c)
        with self.cue("missing") as c:
            self.beat_missing(c)
        for i, cid in enumerate(("mix1", "mix2", "mix3")):
            with self.cue(cid) as c:
                self.beat_mix(c, i)
        with self.cue("same") as c:
            self.clear(c.t(0.06))
            self.beat_same(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Kc → መድረሻው (equilibrium)",
                                "Qc vs Kc → አቅጣጫ",
                                "Qc የለም → መተንበይ አይቻልም"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "Light፦ frequency → wavelength")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)




# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(QD, highlight=("given data",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.hl_box()
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("rule") as c:
            self.clear(c.t(0.05))
            self.beat_rule(c)
        with self.cue("missing") as c:
            self.beat_missing(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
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
