"""2017 E.C. Physics · Question 9 — the I-V curve of a semiconductor diode: the part that rises very rapidly after the
cut-in voltage (≈ 0.7 V for silicon) is the FORWARD bias region, carried by majority carriers (answer A).

What the animation shows:
    * hook: a full diode I-V curve drawn in neutral white; two equal yellow tags ask "cut-in ?" (knee, right) and
      "breakdown ?" (plunge, lower left) — which steep part is the forward one? (neither is singled out).
    * trap: A and B both say the current "rapidly" rises; the only change is cut-in vs breakdown (boxed the same way).
    * diode = p-n junction: a p block with holes (○), an n block with electrons (●), a grey depletion strip; the diode
      symbol below with a ✓ arrow one way and a ✗ arrow the other way.
    * bias: a battery joins the block. Forward (p→+): the strip narrows and holes / electrons stream across.
      Reverse (flipped battery): the strip widens, carriers are pulled back, "I ≈ 0".
    * the plotted I-V curve on axes: right half = forward (sky blue), left half = reverse (orange), regions labelled.
      A white dot traces the curve with live V and I readouts: flat to the 0.7 V cut-in tick, then a steep rise
      (forward bias region); a p-n inset shows majority carriers (holes in p, electrons in n) crossing.
    * reverse: the dot goes back to 0 and traces the tiny leakage just below the axis (µA, exaggerated) while the inset
      widens its barrier and only a few orange minority carriers drift across; at −40 V (example) the curve plunges
      down-left: breakdown (rose) — in the REVERSE region.
    * answer A, why B (breakdown is reverse), why C/D (minority ↔ reverse, majority ↔ forward: swapped), tip, recap,
      next: Question 10.
Colour code: forward / majority → sky blue · reverse / minority → orange · breakdown → rose · cut-in → yellow ·
holes → light red rings · electrons → cyan dots · depletion strip → grey.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_F = "#38BDF8"       # forward bias / majority carriers  -> sky blue
C_R = "#FB923C"       # reverse bias / minority carriers  -> orange
C_BRK = "#FB7185"     # breakdown                          -> rose
C_CUT = C_ACC         # cut-in voltage                     -> yellow
C_HOLE = "#FCA5A5"    # holes (○)
C_EL = "#22D3EE"      # electrons (●)
C_P = "#7F1D1D"       # p material tint
C_N = "#1E3A8A"       # n material tint
C_DEP = "#64748B"     # depletion strip
C_AX = "#94A3B8"
FPS = 1 / 30

VB = -40.0            # breakdown voltage for the demo (illustrative)
VC = 0.7              # silicon cut-in
VF_END = 0.92
N_F = 0.22 / np.log(25)   # forward "thermal" width: I(0.92 V) = 25 × I(0.7 V)

_vs.SUB_COLOURS += [(r"forward( bias)?", C_F), (r"majority( carriers)?", C_F),
                    (r"reverse( bias)?", C_R), (r"minority( carriers)?", C_R), (r"leakage( current)?", C_R),
                    (r"breakdown( voltage)?", C_BRK), (r"cut-in( voltage)?", C_CUT)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def fs(x):
    """font size: a bit smaller in 9:16."""
    return round(x * (0.85 if PORTRAIT else 1.0))


# ---------------------------------------------------------------- the I-V graph
class IVGraph:
    """A diode I-V curve on screen. Forward branch (V ≥ 0): 1 V spans `wr`; reverse branch (V < 0): 50 V spans `wl`
    (different scales, as in every textbook sketch). Current: forward rises exponentially after the 0.7 V cut-in;
    reverse is a tiny leakage just below the axis (exaggerated), plunging down after the breakdown voltage."""

    def __init__(self, origin, wr, wl, hu, hd):
        self.o = np.array(origin, dtype=float)
        self.wr, self.wl, self.hu, self.hd = wr, wl, hu, hd
        self.A = 0.04 * hu / (np.exp(VC / N_F) - 1)
        self.leak = 0.13
        lo, hi = VB - 12.0, VB
        for _ in range(60):   # where the breakdown plunge reaches the bottom of the plot
            mid = (lo + hi) / 2
            if self.y(mid) < -hd:
                lo = mid
            else:
                hi = mid
        self.v_end_r = hi
        self.V = ValueTracker(0.0)
        self.trI = ValueTracker(0.0)
        self.i_mode = "f"

    def y(self, v):
        if v >= 0:
            return self.A * (np.exp(v / N_F) - 1)
        y = -self.leak * (1 - np.exp(v / 3.0))
        if v < VB:
            y -= 0.03 * (np.exp((VB - v) / 0.7) - 1)
        return y

    def x(self, v):
        return v * self.wr if v >= 0 else v / 50.0 * self.wl

    def pt(self, v):
        return self.o + np.array([self.x(v), self.y(v), 0.0])

    def i_disp(self, v):
        if self.i_mode == "f":
            return 20.0 * max(0.0, self.y(v)) / self.hu          # mA (example scale: 20 mA at the top)
        return -1.0 * (1 - np.exp(min(v, 0) / 3.0))             # µA (leakage only)

    # ------------------------------------------------------------ pieces
    def axes(self):
        o = self.o
        xa = Arrow(o + LEFT * (self.wl + 0.35), o + RIGHT * (self.wr + 0.5), buff=0, color=C_AX, stroke_width=4,
                   tip_length=0.22, max_tip_length_to_length_ratio=0.05)
        ya = Arrow(o + DOWN * (self.hd + 0.25), o + UP * (self.hu + 0.45), buff=0, color=C_AX, stroke_width=4,
                   tip_length=0.22, max_tip_length_to_length_ratio=0.05)
        lv = mtx("V", C_AX, fs(40)).next_to(xa.get_end(), DOWN, buff=0.15).shift(LEFT * 0.15)
        li = mtx("I", C_AX, fs(40)).next_to(ya.get_end(), LEFT, buff=0.15).shift(DOWN * 0.1)
        zero = mtx("0", C_AX, fs(30)).next_to(o, DL, buff=0.08)
        return VGroup(xa, ya, lv, li, zero)

    def tick(self, v, text, color, up=False):
        p = self.o + RIGHT * self.x(v)
        t = Line(p + DOWN * 0.1, p + UP * 0.1, color=color, stroke_width=5)
        lab = lat(text, fs(26), weight=BOLD, color=color).next_to(t, UP if up else DOWN, buff=0.1)
        return VGroup(t, lab)

    def curve(self, v0, v1, color, sw=7, n=260):
        return ParametricFunction(lambda t: self.pt(v0 + (v1 - v0) * t), t_range=[0, 1, 1 / n], color=color,
                                  stroke_width=sw, use_smoothing=False).set_z_index(4)

    def rate(self, v0, v1):
        """rate_func that moves at roughly constant speed along the curve (the steep part would whip past otherwise)."""
        ts = np.linspace(0, 1, 700)
        pts = np.array([self.pt(v0 + (v1 - v0) * t) for t in ts])
        s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
        s /= max(s[-1], 1e-9)
        return lambda a: float(np.interp(rate_functions.ease_in_out_sine(a), s, ts))

    def make_dot(self):
        d = Dot(radius=0.11, color=WHITE).set_z_index(9)
        ring = Circle(radius=0.2, stroke_color=WHITE, stroke_width=3, stroke_opacity=0.5).set_z_index(9)
        g = VGroup(ring, d)

        def upd(m):
            v = self.V.get_value()
            m.move_to(self.pt(v))
            self.trI.set_value(self.i_disp(v))
        g.add_updater(upd)
        return g

    def trace(self, scene, v1, rt, color, sw=7):
        v0 = self.V.get_value()
        cv = self.curve(v0, v1, color, sw)
        r = self.rate(v0, v1)
        scene.play(Create(cv, rate_func=r), self.V.animate(rate_func=r).set_value(v1), run_time=rt)
        return cv

    def region(self, right=True):
        o = self.o
        w, col = (self.wr + 0.3, C_F) if right else (self.wl + 0.3, C_R)
        r = Rectangle(width=w, height=self.hu + self.hd + 0.3, fill_color=col, fill_opacity=0.08, stroke_width=0)
        r.move_to(o + (RIGHT if right else LEFT) * w / 2 + UP * (self.hu - self.hd) / 2).set_z_index(-1)
        return r


# ---------------------------------------------------------------- the p-n junction
def hole(r=0.11, color=C_HOLE):
    return Circle(radius=r, stroke_color=color, stroke_width=4, fill_color=BG, fill_opacity=1).set_z_index(5)


def electron(r=0.085, color=C_EL):
    return Dot(radius=r, color=color).set_z_index(5)


class PN:
    """p block (holes ○) | depletion strip | n block (electrons ●). flow > 0 streams holes right and electrons left
    across the junction (forward current); retreat() pulls them away from a widened strip (reverse)."""

    def __init__(self, center, w, h, n=8, seed=3, s=1.0):
        c = self.c = np.array(center, dtype=float)
        self.w, self.h, self.s = w, h, s
        self.p = Rectangle(width=w / 2, height=h, fill_color=C_P, fill_opacity=0.55, stroke_color=C_HOLE,
                           stroke_width=3).move_to(c + LEFT * w / 4)
        self.nb = Rectangle(width=w / 2, height=h, fill_color=C_N, fill_opacity=0.55, stroke_color=C_EL,
                            stroke_width=3).move_to(c + RIGHT * w / 4)
        self.lp = lat("p", fs(46) * s, weight=BOLD, color=C_HOLE).next_to(self.p, UP, buff=0.12)
        self.ln = lat("n", fs(46) * s, weight=BOLD, color=C_EL).next_to(self.nb, UP, buff=0.12)
        self.dw = ValueTracker(0.5 * s)
        self.strip = Rectangle(width=0.5 * s, height=h, fill_color=C_DEP, fill_opacity=0.7, stroke_width=0)
        self.strip.move_to(c).set_z_index(2)
        self.strip.add_updater(lambda m: m.stretch_to_fit_width(max(0.02, self.dw.get_value())).move_to(self.c))
        rng = np.random.default_rng(seed)
        rows = 3 if h > 1.3 * s else 2
        cols = max(2, n // rows)
        self.rows, self.cols = rows, cols
        self.holes, self.els = VGroup(), VGroup()
        self.hb, self.eb = [], []
        for i in range(rows):
            for j in range(cols):
                y = c[1] - h / 2 + (i + 0.5) * h / rows + rng.uniform(-0.08, 0.08) * s
                xh = c[0] - w / 2 + 0.2 * s + (j + 0.5) * (w / 2 - 0.55 * s) / cols + rng.uniform(-0.05, 0.05)
                xe = c[0] + 0.35 * s + (j + 0.5) * (w / 2 - 0.55 * s) / cols + rng.uniform(-0.05, 0.05)
                self.holes.add(hole(0.11 * s).move_to([xh, y, 0]))
                self.els.add(electron(0.085 * s).move_to([xe, y, 0]))
                self.hb.append(np.array([xh, y, 0]))
                self.eb.append(np.array([xe, y, 0]))
        self.flow = ValueTracker(0.0)
        self.acc = 0.0

    def body(self):
        return VGroup(self.p, self.nb, self.lp, self.ln)

    def start_flow(self):
        c, w = self.c, self.w
        x0, span = c[0] - w / 2 + 0.12 * self.s, w - 0.24 * self.s

        def upd_h(g, dt):
            self.acc += 1.1 * self.flow.get_value() * dt * self.s
            for d, b in zip(g, self.hb):
                d.move_to([x0 + ((b[0] - x0 + self.acc) % span), b[1], 0])

        def upd_e(g, dt):
            for d, b in zip(g, self.eb):
                d.move_to([x0 + ((b[0] - x0 - self.acc) % span), b[1], 0])
        self.holes.add_updater(upd_h)
        self.els.add_updater(upd_e)

    def retreat_anims(self, wide):
        """stop the flow and pull holes to the far left / electrons to the far right of a strip `wide` wide."""
        self.holes.clear_updaters()
        self.els.clear_updaters()
        c, w = self.c, self.w
        per = self.cols
        anims = []
        for k, (d, b) in enumerate(zip(self.holes, self.hb)):
            j = k % per
            xl, xr = c[0] - w / 2 + 0.2 * self.s, c[0] - wide / 2 - 0.2 * self.s
            x = xl + (j + 0.5) * (xr - xl) / per
            anims.append(d.animate.move_to([x, b[1], 0]))
        for k, (d, b) in enumerate(zip(self.els, self.eb)):
            j = k % per
            xl, xr = c[0] + wide / 2 + 0.2 * self.s, c[0] + w / 2 - 0.2 * self.s
            x = xl + (j + 0.5) * (xr - xl) / per
            anims.append(d.animate.move_to([x, b[1], 0]))
        return anims

    def minority(self):
        """two electrons on the p side and two holes on the n side (orange), drifting across slowly."""
        c, w, h, s = self.c, self.w, self.h, self.s
        ys = [c[1] + h * 0.22, c[1] - h * 0.22]
        el = VGroup(*[electron(0.085 * s, C_R).move_to([c[0] - w * 0.4 + 0.25 * k, y, 0]) for k, y in enumerate(ys)])
        ho = VGroup(*[hole(0.11 * s, C_R).move_to([c[0] + w * 0.4 - 0.25 * k, y, 0]) for k, y in enumerate(ys)])
        st = dict(acc=0.0)
        x0, span = c[0] - w / 2 + 0.12 * s, w - 0.24 * s
        be = [m.get_center() for m in el]
        bh = [m.get_center() for m in ho]

        def upd(g, dt):
            st["acc"] += 0.45 * s * dt
            for d, b in zip(g[0], be):
                d.move_to([x0 + ((b[0] - x0 + st["acc"]) % span), b[1], 0])
            for d, b in zip(g[1], bh):
                d.move_to([x0 + ((b[0] - x0 - st["acc"]) % span), b[1], 0])
        g = VGroup(el, ho)
        return g, upd


def battery(forward=True, s=1.0):
    """two plates: long (+) and short (−); forward puts + on the left (the p side)."""
    long_ = Line(UP * 0.42 * s, DOWN * 0.42 * s, stroke_width=7, color=INK)
    short = Line(UP * 0.24 * s, DOWN * 0.24 * s, stroke_width=11, color=INK).shift(RIGHT * 0.26 * s)
    plates = VGroup(long_, short)
    plus = lat("+", fs(40) * s, weight=BOLD, color="#F87171").next_to(long_, LEFT, buff=0.1).shift(UP * 0.28 * s)
    minus = lat("−", fs(40) * s, weight=BOLD, color="#93C5FD").next_to(short, RIGHT, buff=0.1).shift(UP * 0.28 * s)
    g = VGroup(plates, plus, minus)
    if not forward:
        plates.rotate(PI)
        plus.next_to(plates, RIGHT, buff=0.1).shift(UP * 0.28 * s)
        minus.next_to(plates, LEFT, buff=0.1).shift(UP * 0.28 * s)
    return g


def circuit(pn, forward=True, drop=1.3):
    """wires from both ends of the block down to a battery centred below it."""
    c, w, h = pn.c, pn.w, pn.h
    y = c[1] - h / 2 - drop
    bat = battery(forward).move_to([c[0], y, 0])
    bl, br = bat[0].get_left()[0] - 0.04, bat[0].get_right()[0] + 0.04
    wl = VMobject(stroke_color=C_AX, stroke_width=4).set_points_as_corners(
        [c + LEFT * w / 2, c + LEFT * (w / 2 + 0.35), [c[0] - w / 2 - 0.35, y, 0], [bl, y, 0]])
    wr = VMobject(stroke_color=C_AX, stroke_width=4).set_points_as_corners(
        [c + RIGHT * w / 2, c + RIGHT * (w / 2 + 0.35), [c[0] + w / 2 + 0.35, y, 0], [br, y, 0]])
    return VGroup(wl, wr, bat)


def diode_symbol(s=1.0, color=INK):
    tri = Polygon(LEFT * 0.4 + UP * 0.38, LEFT * 0.4 + DOWN * 0.38, RIGHT * 0.32, color=color, stroke_width=5,
                  fill_color=color, fill_opacity=0.25)
    bar = Line(UP * 0.4 + RIGHT * 0.34, DOWN * 0.4 + RIGHT * 0.34, color=color, stroke_width=7)
    leads = VGroup(Line(LEFT * 1.1, LEFT * 0.4, color=color, stroke_width=5),
                   Line(RIGHT * 0.34, RIGHT * 1.05, color=color, stroke_width=5))
    return VGroup(tri, bar, leads).scale(s)


def knee_icon(color=C_F, s=1.0):
    ax = VGroup(Line(LEFT * 0.1, RIGHT * 0.9, color=C_AX, stroke_width=3), Line(DOWN * 0.1, UP * 0.7, color=C_AX, stroke_width=3))
    cv = VMobject(stroke_color=color, stroke_width=5).set_points_smoothly(
        [ORIGIN, RIGHT * 0.45 + UP * 0.03, RIGHT * 0.6 + UP * 0.15, RIGHT * 0.7 + UP * 0.65])
    return VGroup(ax, cv).scale(s)


def brk_icon(color=C_BRK, s=1.0):
    ax = VGroup(Line(LEFT * 0.9, RIGHT * 0.1, color=C_AX, stroke_width=3), Line(DOWN * 0.7, UP * 0.1, color=C_AX, stroke_width=3))
    cv = VMobject(stroke_color=color, stroke_width=5).set_points_smoothly(
        [ORIGIN, LEFT * 0.45 + DOWN * 0.05, LEFT * 0.6 + DOWN * 0.15, LEFT * 0.68 + DOWN * 0.65])
    return VGroup(ax, cv).scale(s)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def graph_geom(self, hook=False):
        if PORTRAIT:
            return IVGraph([L["cx"], 1.45 if hook else 1.6, 0], 2.75, 2.75, 2.55, 2.25)
        return IVGraph([0.45, 0.1, 0], 5.0, 5.0, 3.0, 2.55)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        G = self.graph_geom(hook=True)
        ax = G.axes()
        fwd = G.curve(0, VF_END, INK, 6)
        rev = G.curve(0, G.v_end_r, INK, 6)
        self.play(Create(ax), run_time=c.t(0.1))
        self.play(Create(fwd), Create(rev), run_time=c.t(0.16))
        tags = VGroup()
        for v, txt, side in ((VC + 0.08, "cut-in ?", LEFT), (VB - 2.5, "breakdown ?", RIGHT)):
            ring = Circle(radius=0.45, stroke_color=C_ACC, stroke_width=6).move_to(G.pt(v)).set_z_index(6)
            t = lat(txt, fs(40), weight=BOLD, color=C_ACC).next_to(ring, side, buff=0.18).set_z_index(6)
            tags.add(VGroup(ring, t))
        c.until(self.at(c, "ከካት", early=0.25))
        self.sfx("pop", -10)
        self.play(Create(tags[0][0]), FadeIn(tags[0][1], shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ከብሬክዳውን", early=0.25))
        self.sfx("pop", -10)
        self.play(Create(tags[1][0]), FadeIn(tags[1][1], shift=RIGHT * 0.2), run_time=0.45)
        q = lat("?", fs(110), weight=BOLD, color=C_ACC).move_to(G.o + LEFT * G.wl * 0.5 + UP * G.hu * 0.55)
        self.play(FadeIn(q, scale=0.5), run_time=0.35)
        self.play(Wiggle(q), *[Indicate(t[0], color=WHITE, scale_factor=1) for t in tags],
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        c.until(self.at(c, "ትክክለኛው", early=0.3))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if len(boxes):
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.6))))
            self.play(FadeOut(boxes), run_time=0.2)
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

    def trap_boxes(self, word_a, word_b, color, sw=4):
        words = [self.phrase(self.opts[0], word_a), self.phrase(self.opts[1], word_b)]
        return VGroup(*[SurroundingRectangle(w, color=color, buff=0.05, corner_radius=0.05, stroke_width=sw)
                        for w in words if len(w)]).set_z_index(9)

    def beat_trap(self, c):
        o = self.opts
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.play(*[o[j].animate.set_opacity(0.35) for j in (2, 3)],
                  *[o[j][0].animate.set_stroke(C_ACC, width=4) for j in (0, 1)], run_time=c.t(0.08))
        c.until(self.at(c, "ከረንቱ በፍጥነት", early=0.25))
        fast = self.trap_boxes("rapidly", "rapidly", C_ACC)
        self.sfx("pop", -12)
        self.play(Create(fast), run_time=0.45)
        self.play(Wiggle(fast), run_time=0.6)
        c.until(self.at(c, "ግን ብሬክዳውን", early=0.25))
        keys = self.trap_boxes("cut-in", "breakdown", C_BRK, 5)
        qs = VGroup(*[self.row_chip(i, [lat("?", 30, weight=BOLD, color=C_BRK)], color=C_BRK) for i in (0, 1)])
        self.sfx("pop", -10)
        self.play(FadeOut(fast), Create(keys), FadeIn(qs, shift=LEFT * 0.2), run_time=0.5)
        self.play(Indicate(keys, color=WHITE, scale_factor=1), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ diode = p-n junction (16:9 only)
    def beat_diode(self, c):
        pn = self.PNB = PN([0, 1.35, 0], 7.4, 2.1, n=12, seed=4)
        self.play(FadeIn(pn.p), FadeIn(pn.lp, shift=DOWN * 0.2),
                  LaggedStart(*[FadeIn(h, scale=0.4) for h in pn.holes], lag_ratio=0.05), run_time=c.t(0.14))
        self.play(FadeIn(pn.nb), FadeIn(pn.ln, shift=DOWN * 0.2),
                  LaggedStart(*[FadeIn(e, scale=0.4) for e in pn.els], lag_ratio=0.05), run_time=c.t(0.14))
        self.remove(*pn.holes, *pn.els)
        self.add(pn.holes, pn.els)
        legend = VGroup(hole(0.11), am("hole", 28, color=C_HOLE), electron(0.09), am("electron", 28, color=C_EL)
                        ).arrange(RIGHT, buff=0.18)
        legend[2].shift(RIGHT * 0.4)
        legend[3].shift(RIGHT * 0.4)
        legend.next_to(pn.ln, RIGHT, buff=0.5)
        c.until(self.at(c, "መገናኛ", early=0.5))
        jl = am("p-n junction", 30, weight=BOLD, color=INK).move_to([0, pn.lp.get_y() + 0.55, 0])
        jl = VGroup(jl, Line(jl.get_bottom() + DOWN * 0.05, pn.strip.get_top() + UP * 0.02, color=INK, stroke_width=3))
        self.sfx("pop", -12)
        self.play(FadeIn(pn.strip), FadeIn(jl, shift=DOWN * 0.15), FadeIn(legend), run_time=0.5)
        self.play(Indicate(pn.strip, color=WHITE, scale_factor=1), run_time=0.5)
        c.until(self.at(c, "ከረንትን", early=0.3))
        sym = diode_symbol(1.0).move_to([0, -1.05, 0])
        ok = VGroup(Arrow(LEFT * 1.0, RIGHT * 1.0, color=C_GOOD, stroke_width=8, buff=0), check_mark(C_GOOD, 0.2))
        ok.arrange(RIGHT, buff=0.15).next_to(sym, RIGHT, buff=0.6)
        no = VGroup(x_mark(r=0.2), Arrow(RIGHT * 1.0, LEFT * 1.0, color=C_BAD, stroke_width=8, buff=0))
        no.arrange(RIGHT, buff=0.15).next_to(sym, LEFT, buff=0.6)
        self.play(Create(sym), run_time=0.5)
        self.sfx("ding", -12)
        self.play(GrowArrow(ok[0]), FadeIn(ok[1], scale=0.6), run_time=0.45)
        self.play(GrowArrow(no[1]), FadeIn(no[0], scale=0.6), run_time=0.45)
        self.tail(c)
        self.diode_extra = VGroup(sym, ok, no)
        self.jlabel = jl

    def beat_bias(self, c):
        pn = self.PNB
        self.drop(self.diode_extra, rt=c.t(0.04))
        cf = circuit(pn, True, drop=1.15)
        lab_f = lat("forward bias", 40, weight=BOLD, color=C_F)
        sub_f = am("p → (+)  ·  n → (−)", 28, color=DIM)
        lf = VGroup(lab_f, sub_f).arrange(DOWN, buff=0.1).next_to(cf[2], DOWN, buff=0.35)
        self.play(Create(cf[0]), Create(cf[1]), FadeIn(cf[2]), run_time=c.t(0.1))
        pn.start_flow()
        arr = Arrow(LEFT * 1.6, RIGHT * 1.6, color=C_F, stroke_width=8, buff=0).next_to(pn.body(), DOWN, buff=0.12)
        il = mtx("I", C_F, 40).next_to(arr, RIGHT, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(pn.dw.animate.set_value(0.18), pn.flow.animate.set_value(1.0), FadeIn(lf, shift=LEFT * 0.2),
                  GrowArrow(arr), FadeIn(il), run_time=c.t(0.16))
        c.until(self.at(c, "ስንገለብጠው", early=0.3))
        cr = circuit(pn, False, drop=1.15)
        lab_r = lat("reverse bias", 40, weight=BOLD, color=C_R)
        sub_r = am("p → (−)  ·  n → (+)", 28, color=DIM)
        lr = VGroup(lab_r, sub_r).arrange(DOWN, buff=0.1).move_to(lf)
        zero = VGroup(mtx(r"I \approx 0", C_R, 40)).move_to(VGroup(arr, il))
        self.play(Transform(cf[2], cr[2]), FadeOut(lf, shift=UP * 0.2), FadeIn(lr, shift=UP * 0.2), run_time=0.5)
        self.play(*pn.retreat_anims(1.6), pn.dw.animate.set_value(1.6), FadeOut(arr), FadeOut(il),
                  FadeIn(zero), run_time=max(FPS, min(1.2, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ the I-V graph
    def build_graph(self, c, frac_axes=0.1, labels=True, at_right=None, at_left=None):
        G = self.G = self.graph_geom()
        ax = self.g_axes = G.axes()
        rr, rl = G.region(True), G.region(False)
        lf = VGroup(lat("forward bias", fs(36), weight=BOLD, color=C_F), mtx("V > 0", C_F, fs(38))).arrange(DOWN, buff=0.08)
        lr = VGroup(lat("reverse bias", fs(36), weight=BOLD, color=C_R), mtx("V < 0", C_R, fs(38))).arrange(DOWN, buff=0.08)
        if PORTRAIT:   # stacked, so it stays left of the steep curve and the cut-in line
            lf = VGroup(lat("forward", fs(36), weight=BOLD, color=C_F), lat("bias", fs(36), weight=BOLD, color=C_F),
                        mtx("V > 0", C_F, fs(38))).arrange(DOWN, buff=0.06)
            lf.move_to(G.o + UP * G.hu * 0.78).align_to(G.o + RIGHT * 0.2, LEFT)
            lr = VGroup(lat("reverse", fs(36), weight=BOLD, color=C_R), lat("bias", fs(36), weight=BOLD, color=C_R),
                        mtx("V < 0", C_R, fs(38))).arrange(DOWN, buff=0.06)
            lr.move_to(G.o + LEFT * G.wl * 0.3 + DOWN * G.hd * 0.92)
        else:
            lf.move_to(G.o + RIGHT * G.wr * 0.36 + UP * G.hu * 0.62)
            lr.move_to(G.o + LEFT * G.wl * 0.42 + DOWN * G.hd * 0.85)
        self.lab_f, self.lab_r = lf, lr
        self.dot = G.make_dot()
        if not labels:   # 9:16 fast path: everything at once
            self.play(Create(ax[:2]), FadeIn(ax[2:]), FadeIn(rr), FadeIn(rl), FadeIn(lf), FadeIn(lr),
                      run_time=c.t(frac_axes))
            return G
        self.play(Create(ax[:2]), FadeIn(ax[2:]), run_time=c.t(frac_axes))
        if at_right is not None:
            c.until(at_right)
        self.sfx("pop", -12)
        self.play(FadeIn(rr), FadeIn(lf, shift=DOWN * 0.15), run_time=0.45)
        if at_left is not None:
            c.until(at_left)
        self.play(FadeIn(rl), FadeIn(lr, shift=DOWN * 0.15), run_time=0.45)
        return G

    def readouts(self, forward=True):
        G = self.G
        if forward:
            G.i_mode = "f"
            rv = self.readout("V", G.V, "V", decimals=2, color=INK, size=fs(38))
            ri = self.readout("I", G.trI, "mA", decimals=1, color=C_F, size=fs(38))
        else:
            G.i_mode = "r"
            rv = self.readout("V", G.V, "V", decimals=1, color=INK, size=fs(38))
            ri = self.readout("I", G.trI, "µA", decimals=2, color=C_R, size=fs(38))
        row = VGroup(rv, ri).arrange(RIGHT, buff=0.6 if PORTRAIT else (0.35 if forward else 0.8))
        if PORTRAIT:
            row.move_to([L["cx"], G.o[1] + G.hu + 0.75, 0])
        else:
            row.scale(0.88).move_to(G.o + UP * (G.hu + 0.2)).align_to(G.o + RIGHT * 0.45, LEFT)
        ex = am("ምሳሌ", 22, color=DIM).next_to(row, DOWN, buff=0.08).align_to(row, RIGHT)
        return VGroup(row, ex)

    def beat_graph(self, c):
        self.build_graph(c, 0.14, at_right=self.at(c, "ቀኙ", early=0.25), at_left=self.at(c, "ግራው", early=0.25))
        self.play(FadeIn(self.dot, scale=0.4), run_time=0.3)
        self.play(Indicate(self.dot, color=WHITE), run_time=max(FPS, min(0.8, c.left(0.5))))
        self.tail(c)

    def show_cutin(self, rt=0.45):
        G = self.G
        tk = G.tick(VC, "0.7 V", C_CUT)
        p = G.o + RIGHT * G.x(VC)
        dl = DashedLine(p, p + UP * G.hu * 0.5, color=C_CUT, stroke_width=3, dash_length=0.1).set_z_index(1)
        name = VGroup(lat("cut-in", fs(30), weight=BOLD, color=C_CUT), am("(Si)", fs(24), color=DIM)).arrange(RIGHT, buff=0.1)
        name.next_to(tk, DOWN, buff=0.08)
        self.sfx("pop", -12)
        self.play(Create(tk[0]), FadeIn(tk[1]), Create(dl), FadeIn(name, shift=UP * 0.1), run_time=rt)
        self.cut_grp = VGroup(tk, dl, name)

    def beat_cutin(self, c):
        G = self.G
        self.ro = self.readouts(True)
        self.frozen(self.ro, FadeIn(self.ro), run_time=c.t(0.06))
        c.until(self.at(c, "ከካት", early=0.3))
        self.flat = G.trace(self, VC, c.t(0.32), C_F)
        self.show_cutin()
        c.until(self.at(c, "በጣም ትንሽ", early=0.3))
        small = VGroup(mtx(r"I \approx 0", C_F, fs(36)), am("(በጣም ትንሽ)", fs(26), color=DIM)).arrange(RIGHT, buff=0.15)
        small.next_to(G.o + RIGHT * G.x(VC / 2), UP, buff=0.35)
        self.play(FadeIn(small, shift=DOWN * 0.15), run_time=0.4)
        self.frozen(self.ro, Circumscribe(self.ro[0][1], color=C_F), run_time=max(FPS, min(0.8, c.left(0.5))))
        self.tail(c)
        self.small = small

    def beat_rise(self, c, tt=False):
        if tt:   # 9:16: graph, readouts and the flat part in the first ~2.5 s
            G = self.build_graph(c, 0.08, labels=False)
            self.add(self.dot)
            self.ro = self.readouts(True)
            self.frozen(self.ro, FadeIn(self.ro), run_time=0.25)
            self.flat = G.trace(self, VC, max(FPS, self.at(c, "ሲያልፍ", early=0.55) - self.c_el(c)), C_F)
            self.show_cutin(rt=0.3)
        G = self.G
        c.until(self.at(c, "ሲያልፍ", early=0.15))
        self.sfx("whoosh", -10)
        self.steep = G.trace(self, VF_END, c.t(0.24), C_F, sw=8)
        self.play(Flash(self.dot[1], color=C_F, line_length=0.25, flash_radius=0.35, num_lines=12), run_time=0.45)
        c.until(self.at(c, "ይህ የፎርዋርድ", early=0.3))
        top = G.pt(0.86)
        br = Brace(Line(G.pt(VC + 0.05), top), direction=LEFT, color=C_F, buff=0.12)
        tag = VGroup(am("ፈጣን ጭማሪ", fs(30), weight=BOLD, color=C_F), mtx(r"\Rightarrow", C_F, fs(36)),
                     lat("forward", fs(32), weight=BOLD, color=C_F)).arrange(RIGHT, buff=0.12)
        tag.next_to(br, LEFT, buff=0.12)
        if PORTRAIT:
            tag.arrange(DOWN, buff=0.06).next_to(br, LEFT, buff=0.1)
        tag.set_z_index(7)
        bg = BackgroundRectangle(tag, color=BG, fill_opacity=0.85, buff=0.08).set_z_index(6)
        if hasattr(self, "small"):
            self.drop(self.small, rt=0.2)
        self.play(GrowFromCenter(br), FadeIn(bg), FadeIn(tag, shift=RIGHT * 0.2), run_time=0.5)
        self.play(Indicate(self.lab_f, color=WHITE, scale_factor=1), self.steep.animate.set_stroke(width=11),
                  run_time=max(FPS, min(0.8, c.left(0.5))))
        self.play(self.steep.animate.set_stroke(width=8), run_time=max(FPS, min(0.3, c.left(0.5))))
        self.tail(c)
        self.rise_tag = VGroup(br, bg, tag)

    def c_el(self, c):
        return c.elapsed

    # ------------------------------------------------------------------ carriers inset (16:9, upper-left quadrant)
    def beat_majority(self, c):
        G = self.G
        self.drop(self.rise_tag, rt=c.t(0.03))
        ctr = G.o + LEFT * G.wl * 0.5 + UP * G.hu * 0.6
        pn = self.PNI = PN(ctr, 3.9, 1.25, n=8, seed=7, s=0.8)
        sgn_p = lat("+", 34, weight=BOLD, color="#F87171").next_to(pn.p, LEFT, buff=0.12)
        sgn_n = lat("−", 34, weight=BOLD, color="#93C5FD").next_to(pn.nb, RIGHT, buff=0.12)
        self.inset_signs = VGroup(sgn_p, sgn_n)
        self.play(FadeIn(pn.p), FadeIn(pn.nb), FadeIn(pn.strip), FadeIn(pn.holes), FadeIn(pn.els),
                  FadeIn(self.inset_signs), run_time=c.t(0.08))
        pn.start_flow()
        self.play(pn.flow.animate.set_value(1.0), pn.dw.animate.set_value(0.12), run_time=c.t(0.08))
        c.until(self.at(c, "የሜጀሪቲ", early=0.3))
        title = lat("majority carriers", 32, weight=BOLD, color=C_F).next_to(pn.p, UP, buff=0.15).align_to(pn.p, LEFT)
        link = Arrow(pn.nb.get_right() + DOWN * 0.3, G.pt(0.8) + LEFT * 0.2, color=C_F, stroke_width=4, buff=0.1,
                     max_tip_length_to_length_ratio=0.08)
        self.sfx("pop", -12)
        self.play(FadeIn(title, shift=DOWN * 0.15), Create(link), run_time=0.5)
        c.until(self.at(c, "በፒ ውስጥ", early=0.25))
        hl = VGroup(hole(0.1), lat("holes (p)", 24, weight=BOLD, color=C_HOLE)).arrange(RIGHT, buff=0.1)
        el = VGroup(electron(0.08), lat("electrons (n)", 24, weight=BOLD, color=C_EL)).arrange(RIGHT, buff=0.1)
        VGroup(hl, el).arrange(RIGHT, buff=0.45).next_to(VGroup(pn.p, pn.nb), DOWN, buff=0.14)
        self.play(FadeIn(hl, shift=UP * 0.1), pn.p.animate.set_stroke(width=6), run_time=0.4)
        self.play(pn.p.animate.set_stroke(width=3), run_time=0.2)
        c.until(self.at(c, "በኤን ውስጥ", early=0.25))
        self.play(FadeIn(el, shift=UP * 0.1), pn.nb.animate.set_stroke(width=6), run_time=0.4)
        self.play(pn.nb.animate.set_stroke(width=3), run_time=max(FPS, min(0.3, c.left(0.5))))
        self.tail(c)
        self.maj_extra = VGroup(title, link, hl, el)

    def beat_reverse(self, c):
        G, pn = self.G, self.PNI
        self.drop(self.maj_extra, rt=c.t(0.03))
        # the inset flips: barrier widens, majority carriers pulled back
        sgn_p = lat("−", 34, weight=BOLD, color="#93C5FD").move_to(self.inset_signs[0])
        sgn_n = lat("+", 34, weight=BOLD, color="#F87171").move_to(self.inset_signs[1])
        self.play(Transform(self.inset_signs[0], sgn_p), Transform(self.inset_signs[1], sgn_n),
                  *pn.retreat_anims(1.0), pn.dw.animate.set_value(1.0), run_time=c.t(0.12))
        bar = lat("barrier ↔", 24, weight=BOLD, color="#CBD5E1").next_to(pn.strip, DOWN, buff=0.08)
        self.play(FadeIn(bar, shift=DOWN * 0.1), run_time=0.3)
        # the dot goes back to 0, the readouts switch to reverse
        self.drop(self.ro, rt=0.2)
        self.play(G.V.animate.set_value(0.0), run_time=0.5)
        self.ro = self.readouts(False)
        self.frozen(self.ro, FadeIn(self.ro), run_time=0.25)
        c.until(self.at(c, "የሚፈሰው", early=0.35))
        mino, upd = pn.minority()
        title = lat("minority carriers", 32, weight=BOLD, color=C_R).next_to(pn.p, UP, buff=0.15).align_to(pn.p, LEFT)
        self.play(FadeIn(mino, scale=0.5), FadeIn(title, shift=DOWN * 0.15), run_time=0.4)
        mino.add_updater(upd)
        self.leak = G.trace(self, -37.0, c.t(0.28), C_R)
        lk = lat("leakage (µA)", fs(26), weight=BOLD, color=C_R)
        lk.move_to(G.o + LEFT * G.wl * 0.28 + DOWN * 0.4)
        self.play(FadeIn(lk, shift=UP * 0.1), run_time=0.35)
        self.tail(c)
        self.leak_lab = lk

    def beat_breakdown(self, c, tt=False):
        G = self.G
        if tt:   # 9:16: back to 0, switch readouts, trace the leakage up to the breakdown voltage
            self.drop(self.ro, self.rise_tag, rt=c.t(0.03))
            self.play(G.V.animate.set_value(0.0), run_time=c.t(0.05))
            self.ro = self.readouts(False)
            self.frozen(self.ro, FadeIn(self.ro), run_time=c.t(0.03))
            self.leak = G.trace(self, VB + 0.5, max(FPS, self.at(c, "ሲያልፍ", early=0.5) - c.elapsed), C_R)
        else:
            self.leak2 = G.trace(self, VB + 0.5, c.t(0.12), C_R)
        tk = G.tick(VB, "−40 V", C_BRK, up=True)
        self.play(Create(tk[0]), FadeIn(tk[1]), run_time=0.3)
        c.until(self.at(c, "ሲያልፍ", early=0.15))
        self.drop(self.ro[0][1], rt=0.15)
        self.sfx("whoosh", -8)
        self.plunge = G.trace(self, G.v_end_r, c.t(0.2), C_BRK, sw=8)
        self.play(Flash(self.dot[1], color=C_BRK, line_length=0.25, flash_radius=0.35, num_lines=12), run_time=0.4)
        lab = VGroup(lat("breakdown", fs(32), weight=BOLD, color=C_BRK),
                     VGroup(mtx(r"I\downarrow\downarrow", C_BRK, fs(34)), am("በድንገት", fs(26), color=C_BRK)).arrange(RIGHT, buff=0.1)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        lab.move_to(G.o + RIGHT * (G.x(VB - 1.5) + 0.3 + lab.width / 2) + DOWN * (0.8 if PORTRAIT else 1.14))
        lab.set_z_index(7)
        self.play(FadeIn(lab, shift=LEFT * 0.15), run_time=0.4)
        c.until(self.at(c, "በሪቨርስ", early=0.3))
        box = SurroundingRectangle(self.lab_r, color=C_R, buff=0.12, corner_radius=0.1, stroke_width=4).set_z_index(7)
        self.sfx("ding", -10)
        self.play(Create(box), Indicate(self.lab_r, color=WHITE, scale_factor=1), run_time=0.5)
        self.play(Circumscribe(self.plunge, color=C_BRK, fade_out=True), run_time=max(FPS, min(1.0, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail
    def drop_tag_if_outside(self):
        if getattr(self, "answer_tag", None) is not None:
            box = self.opts[self.answer_k][0]
            t = self.answer_tag
            if not (t.get_top()[1] <= box.get_top()[1] + 0.01 and t.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(t), run_time=0.2)

    def beat_why_b(self, c):
        o = self.opts
        self.drop_tag_if_outside()
        chip = self.row_chip(1, [brk_icon(C_BRK, 0.55), lat("breakdown", 24, weight=BOLD, color=C_BRK),
                                 mtx(r"\Rightarrow", INK, 32), lat("reverse", 24, weight=BOLD, color=C_R),
                                 am("እንጂ forward አይደለም", 22, color=INK)], color=C_BAD, cover=0.62)
        c.until(self.at(c, "ብሬክዳውን", early=0.3))
        self.sfx("pop", -12)
        self.play(o[1].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "በፎርዋርድ", early=0.3))
        self.play(Circumscribe(chip[1][3], color=C_R), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    def beat_why_cd(self, c):
        o = self.opts
        chip_c = self.row_chip(2, [lat("minority", 24, weight=BOLD, color=C_R), mtx(r"\Rightarrow", INK, 32),
                                   lat("reverse", 24, weight=BOLD, color=C_R)], color=C_BAD, cover=0.5)
        chip_d = self.row_chip(3, [lat("majority", 24, weight=BOLD, color=C_F), mtx(r"\Rightarrow", INK, 32),
                                   lat("forward", 24, weight=BOLD, color=C_F)], color=C_BAD, cover=0.5)
        c.until(self.at(c, "ማይኖሪቲ", early=0.25))
        self.sfx("pop", -12)
        self.play(o[2].animate.set_opacity(0.6), FadeIn(chip_c, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ሜጀሪቲ ደግሞ", early=0.25))
        self.sfx("pop", -12)
        self.play(o[3].animate.set_opacity(0.6), FadeIn(chip_d, shift=LEFT * 0.2), run_time=0.45)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        if short:
            r1 = VGroup(knee_icon(C_CUT, 0.8), lat("cut-in", 40, weight=BOLD, color=C_CUT), mtx(r"\rightarrow", INK, 46),
                        lat("forward", 42, weight=BOLD, color=C_F)).arrange(RIGHT, buff=0.22)
            r2 = VGroup(brk_icon(C_BRK, 0.8), lat("breakdown", 40, weight=BOLD, color=C_BRK), mtx(r"\rightarrow", INK, 46),
                        lat("reverse", 42, weight=BOLD, color=C_R)).arrange(RIGHT, buff=0.22)
            return [r1, r2]
        r1 = VGroup(knee_icon(C_F, 0.75), lat("forward", 38, weight=BOLD, color=C_F), mtx(r"\rightarrow", INK, 44),
                    lat("majority + cut-in", 36, weight=BOLD, color=C_F)).arrange(RIGHT, buff=0.22)
        r2 = VGroup(brk_icon(C_R, 0.75), lat("reverse", 38, weight=BOLD, color=C_R), mtx(r"\rightarrow", INK, 44),
                    lat("minority + breakdown", 36, weight=BOLD, color=C_R)).arrange(RIGHT, buff=0.22)
        return [r1, r2]


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("correct",))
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
        with self.cue("diode") as c:
            self.clear(c.t(0.06))
            self.beat_diode(c)
        with self.cue("bias") as c:
            self.beat_bias(c)
        with self.cue("graph") as c:
            self.clear(c.t(0.06))
            self.beat_graph(c)
        with self.cue("cutin") as c:
            self.beat_cutin(c)
        with self.cue("rise") as c:
            self.beat_rise(c)
        with self.cue("majority") as c:
            self.beat_majority(c)
        with self.cue("reverse") as c:
            self.beat_reverse(c)
        with self.cue("breakdown") as c:
            self.beat_breakdown(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why_b") as c:
            self.beat_why_b(c)
        with self.cue("why_cd") as c:
            self.beat_why_cd(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["cut-in በኋላ ፈጣን ጭማሪ → forward",
                                "breakdown → reverse bias",
                                "መልሱ A"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "diode በ AC circuit ውስጥ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("correct",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            boxes = self.trap_boxes("cut-in", "breakdown", C_BRK)
            self.play(Create(boxes), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("rise") as c:
            self.clear(c.t(0.04))
            self.beat_rise(c, tt=True)
        with self.cue("breakdown") as c:
            self.beat_breakdown(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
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
