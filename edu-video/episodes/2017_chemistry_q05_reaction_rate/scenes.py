"""2017 E.C. Chemistry · Question 5 — the factor that does NOT change the rate of a reaction with solid reactants is
the volume of the reaction vessel (answer A).

What the animation shows:
    * hook: a box of marble chips whose piston slides out (bigger vessel) next to a beaker of acid that thins out
      (dilute acid) — "which one does NOT change the rate?" (both pictures get the same treatment).
    * the trap: option D gets the chip "solid → concentration?" — but a solid never reacts alone.
    * COLLISION THEORY: a live gas box — particles bounce, flash yellow when they collide, a "collisions/s" readout.
    * GAS vs SOLID: the gas box's piston squeezes the volume to ½ → crowding ×1.0 → ×2.0, collisions/s doubles;
      the solid's piston does the same → the packed lattice is untouched, crowding stays ×1.0 (the counterfactual).
    * B · SURFACE AREA: a 4 cm cube (isometric) is cut into 8 then 64 cubes; live readout A = 96 → 192 → 384 cm².
    * C · TEMPERATURE: energy-distribution curve flattens as T goes 20 → 60 °C; the shaded "E ≥ Eₐ" tail grows
      (live % readout, demo numbers) while the particles in a box speed up.
    * D · CONCENTRATION: marble chips in 0.5 M and 2.0 M HCl, H⁺ ions moving, CO₂ bubbles and live CO₂ readouts
      (≈3× faster in the concentrated acid); note: the solid has no concentration, its acid partner does.
    * tip "Volume/pressure → gases only", recap, next: Question 6 (molecular orbitals of O₂⁻).
Colour code: gas / volume → blue · solid particles → slate · surface area → amber · temperature → rose ·
acid / concentration → violet · collisions → yellow flash.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_GAS = "#60A5FA"     # gas / volume / pressure
C_SOL = "#94A3B8"     # solid particles
C_SURF = "#F59E0B"    # surface area / physical state
C_TEMP = "#FB7185"    # temperature
C_CONC = "#C084FC"    # acid / concentration
C_HIT = C_ACC         # a collision
C_MARB = "#CBD5E1"    # marble chips
STEEL = "#1E293B"

_vs.SUB_COLOURS += [(r"\b[Gg]as\b|[Vv]essel volume|\b[Vv]olume\b|pressure|\bbox\b", C_GAS),
                    (r"\b[Ss]olid( reactants)?\b", C_SOL),
                    (r"surface area|[Pp]owder|Physical state|lump → pieces → powder", C_SURF),
                    (r"[Tt]emperature|E ≥ Eₐ", C_TEMP),
                    (r"[Cc]oncentrat(ion|ed)( acid)?|\bacid\b|HCl|H⁺", C_CONC)]


def mtx(s, color=INK, size=40):
    """upright sans chemistry/maths."""
    return MathTex(r"\mathsf{" + s + "}", font_size=size, color=color)


# ------------------------------------------------------------------------------------------------ particle boxes
class Particles(VGroup):
    """A box (left wall fixed, right wall = piston, width in tracker `.w`) holding either a gas (dots bouncing
    elastically, flashing yellow when two collide) or a solid (a packed lattice that only vibrates).
    Build, place, FadeIn, then call .start(); clear()/drop() suspend the updater."""

    def __init__(self, kind, n, w, h, col, r=0.1, speed=1.4, seed=3, frame=True, piston=True, cols=6,
                 speed_fn=None, frame_col=None):
        super().__init__()
        self.kind, self.r, self.col, self.h = kind, r, col, h
        self.w = ValueTracker(w)
        self.w0 = w
        self.speed_fn = speed_fn
        self.hits = 0
        rng = np.random.default_rng(seed)
        fc = frame_col or col
        self.frame = Rectangle(width=w, height=h, stroke_color=fc, stroke_width=4 if frame else 0,
                               fill_color=STEEL, fill_opacity=0.55 if frame else 0)
        self.add(self.frame)
        pts = []
        if kind == "gas":
            tries = 0
            while len(pts) < n and tries < 5000:
                tries += 1
                p = np.array([rng.uniform(-w / 2 + r, w / 2 - r), rng.uniform(-h / 2 + r, h / 2 - r)])
                if all(np.linalg.norm(p - q) > 2.6 * r for q in pts):
                    pts.append(p)
            ang = rng.uniform(0, TAU, len(pts))
            self.vel = speed * np.c_[np.cos(ang), np.sin(ang)]
        else:   # solid lattice packed in the bottom-left corner
            d = 2.1 * r
            rows = max(1, n // cols)
            for i in range(rows):
                for j in range(cols):
                    pts.append(np.array([-w / 2 + 0.25 + r + j * d, -h / 2 + r + 0.05 + i * d]))
            self.vel = np.zeros((len(pts), 2))
        self.home = np.array(pts) if pts else np.zeros((0, 2))
        self.dots = VGroup(*[Dot([p[0], p[1], 0], radius=r, color=col) for p in pts])
        self.add(self.dots)
        if piston:
            bar = Rectangle(width=0.14, height=h * 0.96, fill_color=DIM, fill_opacity=1, stroke_width=0)
            rod = Line(ORIGIN, RIGHT * 0.9, stroke_color=DIM, stroke_width=8).next_to(bar, RIGHT, buff=0)
            knob = RoundedRectangle(corner_radius=0.05, width=0.16, height=0.5, fill_color=DIM, fill_opacity=1,
                                    stroke_width=0).next_to(rod, RIGHT, buff=0)
            self.piston = VGroup(bar, rod, knob).move_to(self.frame.get_right() + RIGHT * 0.52)
            self.add(self.piston)
        else:
            self.piston = None
        self.hot = np.zeros(len(pts))
        self.t = 0.0

    def start(self):
        self.x0 = self.frame.get_left()[0]
        self.y0 = self.frame.get_bottom()[1]
        self.pos = np.array([d.get_center()[:2] for d in self.dots]) if len(self.dots) else np.zeros((0, 2))
        self.home_abs = self.pos.copy()
        self.add_updater(Particles._step)
        return self

    def _step(self, dt):
        if dt <= 0:
            return
        self.t += dt
        W, h, r = self.w.get_value(), self.h, self.r
        if abs(self.frame.width - W) > 1e-4:
            self.frame.stretch_to_fit_width(W)
            self.frame.align_to(np.array([self.x0, 0, 0]), LEFT)
            if self.piston is not None:
                self.piston.move_to([self.x0 + W + 0.52, self.piston.get_y(), 0])
        if self.kind == "solid":
            for k, d in enumerate(self.dots):
                ph = 1.7 * k
                off = 0.018 * np.array([np.sin(9 * self.t + ph), np.cos(11 * self.t + 0.5 * ph)])
                d.move_to([*(self.home_abs[k] + off), 0])
            return
        s = self.speed_fn() if self.speed_fn else 1.0
        P, V = self.pos, self.vel
        P += V * s * dt
        lo_x, hi_x, lo_y, hi_y = self.x0 + r, self.x0 + W - r, self.y0 + r, self.y0 + h - r
        for k in range(len(P)):
            if P[k, 0] < lo_x:
                P[k, 0], V[k, 0] = lo_x, abs(V[k, 0])
            if P[k, 0] > hi_x:
                P[k, 0], V[k, 0] = hi_x, -abs(V[k, 0])
            if P[k, 1] < lo_y:
                P[k, 1], V[k, 1] = lo_y, abs(V[k, 1])
            if P[k, 1] > hi_y:
                P[k, 1], V[k, 1] = hi_y, -abs(V[k, 1])
        n = len(P)
        for i in range(n):
            for j in range(i + 1, n):
                dvec = P[i] - P[j]
                dist = np.hypot(*dvec)
                if 1e-6 < dist < 2 * r:
                    nrm = dvec / dist
                    rel = np.dot(V[i] - V[j], nrm)
                    if rel < 0:   # approaching: equal masses swap their normal components
                        V[i] -= rel * nrm
                        V[j] += rel * nrm
                        self.hot[i] = self.hot[j] = 0.3
                        self.hits += 1
        self.hot = np.maximum(0, self.hot - dt)
        for k, d in enumerate(self.dots):
            d.move_to([P[k, 0], P[k, 1], 0])
            d.set_fill(C_HIT if self.hot[k] > 0 else self.col, 1)


def chip_poly(seed, s=0.32, col=C_MARB):
    rng = np.random.default_rng(seed)
    k = 7
    ang = np.sort(rng.uniform(0, TAU, k))
    rad = s * rng.uniform(0.7, 1.05, k)
    pts = [np.array([rd * np.cos(a), 0.7 * rd * np.sin(a), 0]) for a, rd in zip(ang, rad)]
    return Polygon(*pts, fill_color=col, fill_opacity=1, stroke_color="#64748B", stroke_width=2)


def beaker(w=2.6, h=2.8, col=INK):
    pts = [(-w / 2 - 0.12, h / 2 + 0.08), (-w / 2, h / 2), (-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2),
           (w / 2 + 0.12, h / 2 + 0.08)]
    return VMobject(stroke_color=col, stroke_width=5).set_points_as_corners([np.array([x, y, 0]) for x, y in pts])


def ticker(speed=1.0):
    tr = ValueTracker(0.0)
    tr.add_updater(lambda m, dt: m.increment_value(speed * dt))
    return tr


def bubbles(tr, xs, y0, y1, n, seed=1, r=0.1):
    """always_redraw: n CO₂ bubbles rising from the chips (x positions xs) to the liquid surface, clocked by tr."""
    rng = np.random.default_rng(seed)
    base = [(xs[k % len(xs)] + rng.uniform(-0.2, 0.2), rng.uniform(0, 1), rng.uniform(0.8, 1.2)) for k in range(n)]

    def f():
        g = VGroup()
        for x, ph, sp in base:
            u = (ph + sp * tr.get_value()) % 1.0
            g.add(Circle(radius=r * (0.7 + 0.6 * u), stroke_color=WHITE, stroke_width=3, stroke_opacity=0.9 - 0.5 * u
                         ).move_to([x + 0.08 * np.sin(6 * u + ph * 9), y0 + (y1 - y0) * u, 0]))
        return g.set_z_index(6)
    return always_redraw(f)


# isometric cubes ------------------------------------------------------------------------------------------------
_C30 = np.cos(PI / 6)


def iso(x, y, z, s):
    return np.array([(x - y) * _C30 * s, (z - (x + y) * 0.5) * s, 0])


def cubes(n, L=4.0, G=0.0, g=0.0, s=0.42):
    """the L-cm cube cut into n×n×n pieces; G = gap between the halves, g = gap between every piece (in cm).
    Faces seen: top, +x, +y (painter order); the drawing is centred on the cube's centre."""
    a = L / n
    pos = [i * a + (i * 2 // n) * G + i * g for i in range(n)]
    ext = pos[-1] + a
    ctr = iso(ext / 2, ext / 2, ext / 2, s)
    items = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                x, y, z = pos[i], pos[j], pos[k]
                P = lambda dx, dy, dz: iso(x + dx, y + dy, z + dz, s) - ctr  # noqa: E731
                top = Polygon(P(0, 0, a), P(a, 0, a), P(a, a, a), P(0, a, a), fill_color="#FCD34D")
                fx = Polygon(P(a, 0, 0), P(a, a, 0), P(a, a, a), P(a, 0, a), fill_color=C_SURF)
                fy = Polygon(P(0, a, 0), P(a, a, 0), P(a, a, a), P(0, a, a), fill_color="#B45309")
                cube = VGroup(fy, fx, top)
                for f in cube:
                    f.set_fill(opacity=1).set_stroke("#422006", 1.5)
                items.append((i + j + k, cube))
    items.sort(key=lambda t: t[0])
    return VGroup(*[c for _, c in items])


def thermometer(h=2.0, frac=0.3, col=C_TEMP):
    tube = RoundedRectangle(corner_radius=0.1, width=0.22, height=h, stroke_color=INK, stroke_width=3)
    bulb = Circle(radius=0.22, fill_color=col, fill_opacity=1, stroke_color=INK, stroke_width=3
                  ).next_to(tube, DOWN, buff=-0.08)
    fill = Rectangle(width=0.1, height=max(0.05, h * frac), fill_color=col, fill_opacity=1, stroke_width=0)
    fill.align_to(tube, DOWN).shift(UP * 0.02)
    return VGroup(fill, tube, bulb)


def energy_frac(kT, Ea=4.0):
    E = np.linspace(1e-4, 30, 6000)
    f = 2 / np.sqrt(PI) * np.sqrt(E) / kT ** 1.5 * np.exp(-E / kT)
    trap = getattr(np, "trapezoid", None) or np.trapz
    return float(trap(np.where(E >= Ea, f, 0), E) / trap(f, E))


def kT_of(T):
    return 1.0 + (T - 20) / 40 * 0.6    # demo scale: 20 °C → kT 1.0, 60 °C → kT 1.6


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: bigger box vs weaker acid
    def beat_hook(self, c):
        if PORTRAIT:
            bx, by, kx, ky, ty, qy = -0.95, 2.35, -0.3, -1.0, 4.55, None
        else:
            bx, by, kx, ky, ty, qy = -4.4, -0.35, 3.6, -0.35, 2.65, -0.35
        box = Rectangle(width=2.6, height=2.0, stroke_color=C_GAS, stroke_width=5, fill_color=STEEL, fill_opacity=0.6)
        box.move_to([bx, by, 0])
        chips = VGroup(*[chip_poly(s, 0.26) for s in (1, 2, 3, 4)]).arrange(RIGHT, buff=0.06)
        chips.next_to(box.get_corner(DL), UR, buff=0.08)
        bar = Rectangle(width=0.14, height=1.9, fill_color=DIM, fill_opacity=1, stroke_width=0)
        rod = Line(ORIGIN, RIGHT * 0.8, stroke_color=DIM, stroke_width=8).next_to(bar, RIGHT, buff=0)
        pst = VGroup(bar, rod).move_to(box.get_right() + RIGHT * 0.47)
        bl = am("ሳጥን (vessel)", 30, color=C_GAS).next_to(box, UP, buff=0.25)
        bk = beaker(2.2, 2.4).move_to([kx, ky, 0])
        liq = Rectangle(width=2.2, height=1.8, fill_color=C_CONC, fill_opacity=0.5, stroke_width=0
                        ).align_to(bk, DOWN).set_x(kx)
        rng = np.random.default_rng(5)
        ions = VGroup(*[Dot([kx + rng.uniform(-0.95, 0.95), liq.get_bottom()[1] + rng.uniform(0.15, 1.65), 0],
                            radius=0.06, color="#E9D5FF") for _ in range(16)])
        kchips = VGroup(*[chip_poly(s, 0.24) for s in (7, 8, 9)]).arrange(RIGHT, buff=0.08)
        kchips.next_to(bk.get_bottom(), UP, buff=0.06)
        kl = am("acid", 30, color=C_CONC).next_to(bk, UP, buff=0.25)
        self.sfx("whoosh", -12)
        self.play(FadeIn(VGroup(box, chips, pst), shift=RIGHT * 0.3), FadeIn(bl), run_time=0.5)
        c.until(self.at(c, "ብናሰፋው"))
        arr = DoubleArrow(box.get_left(), box.get_right() + RIGHT * 1.4, buff=0, color=C_GAS, stroke_width=4,
                          tip_length=0.2).next_to(box, DOWN, buff=0.2).align_to(box, LEFT)
        self.play(box.animate.stretch_to_fit_width(4.0, about_edge=LEFT), pst.animate.shift(RIGHT * 1.4),
                  GrowFromEdge(arr, LEFT), run_time=0.8)
        c.until(self.at(c, "ወይስ"))
        self.play(FadeIn(VGroup(bk, liq, ions, kchips), shift=LEFT * 0.3), FadeIn(kl), run_time=0.5)
        c.until(self.at(c, "ብናቀጥነው"))
        self.play(liq.animate.set_fill(opacity=0.18), *[FadeOut(ions[k]) for k in range(0, 16, 2)],
                  *[ions[k].animate.shift(UP * 0.1) for k in range(1, 16, 2)], run_time=0.8)
        c.until(self.at(c, "ፍጥነቱን"))
        title = VGroup(lat("rate", 52, color=C_ACC, weight=BOLD), am("ን የማይቀይረው?", 50, weight=BOLD)
                       ).arrange(RIGHT, buff=0.12).move_to([L["cx"], ty, 0])
        fit(title)
        q1 = lat("?", 90, color=C_ACC, weight=BOLD).move_to(box.get_center())
        q2 = lat("?", 90, color=C_ACC, weight=BOLD).move_to(liq.get_center())
        self.sfx("pop", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(q1, scale=0.4), FadeIn(q2, scale=0.4), run_time=0.5)
        self.play(Wiggle(q1), Wiggle(q2), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ question
    def stem_phrase(self, word):
        for line in self.q_stem:
            g = find_word(line, word)
            if g is not None:
                return g
        return None

    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        sol = self.stem_phrase("solid reactants")
        c.until(self.at(c, "የማይነካው"))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[Indicate(g, color=C_BAD, scale_factor=1.25) for g in self.q_hl], lag_ratio=0.2),
                  run_time=0.6)
        if sol is not None:
            self.play(Create(Underline(sol, color=C_SOL, stroke_width=5, buff=0.04)), sol.animate.set_color(C_SOL),
                      run_time=max(0.2, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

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

    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_CONC, width=5), D[2].animate.set_color(C_CONC),
                  *[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 2)], run_time=c.t(0.08))
        chip = self.row_chip(3, [VGroup(*[chip_poly(s, 0.16) for s in (1, 2)]).arrange(RIGHT, buff=0.04),
                                 am("solid → concentration?", 24, color=INK)], color=C_CONC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Wiggle(D[2]), run_time=0.6)
        c.until(self.at(c, "ግን"))
        bk = VGroup(beaker(0.34, 0.36, INK), Rectangle(width=0.34, height=0.24, fill_color=C_CONC, fill_opacity=0.7,
                                                       stroke_width=0).shift(DOWN * 0.06))
        chip2 = self.row_chip(3, [VGroup(*[chip_poly(s, 0.16) for s in (1, 2)]).arrange(RIGHT, buff=0.04),
                                  lat("+", 26, color=INK), bk, am("acid", 24, color=C_CONC)], color=C_CONC)
        self.sfx("pop", -10)
        self.play(FadeTransform(chip, chip2), run_time=0.5)
        self.play(Indicate(chip2, color=C_CONC, scale_factor=1.08), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ gas box vs solid box
    def build_boxes(self):
        if PORTRAIT:
            W, H, gx, gy, sx, sy = 4.6, 1.9, -3.1, 3.05, -3.1, -0.45
        else:
            W, H, gx, gy, sx, sy = 4.4, 2.6, -6.2, 0.55, 0.6, 0.55
        gas = Particles("gas", 16, W, H, C_GAS, r=0.1, speed=1.5, seed=4)
        gas.shift(np.array([gx + W / 2, gy, 0]))
        Ws = round(W * 0.7, 2)   # the solid's box starts narrower, so it can be widened AND squeezed
        sol = Particles("solid", 24, Ws, H, C_SOL, r=0.1, cols=6, frame_col=C_SOL)
        sol.shift(np.array([sx + Ws / 2, sy, 0]))
        gt = VGroup(lat("Gas", 34, color=C_GAS, weight=BOLD), am("(ጋዝ)", 28, color=C_GAS)).arrange(RIGHT, buff=0.15)
        st = VGroup(lat("Solid", 34, color=C_SOL, weight=BOLD), am("(ጠጣር)", 28, color=C_SOL)).arrange(RIGHT, buff=0.15)
        gt.next_to(gas.frame, UP, buff=0.2).align_to(gas.frame, LEFT)
        st.next_to(sol.frame, UP, buff=0.2).align_to(sol.frame, LEFT)
        # crowding readouts (= concentration, relative to the start) and gas collisions per second
        g_cr = ValueTracker(1.0)
        g_cr.add_updater(lambda m: m.set_value(gas.w0 / gas.w.get_value()))
        s_cr = ValueTracker(1.0)
        g_rate = ValueTracker(24)
        g_rate.add_updater(lambda m: m.set_value(24 * gas.w0 / gas.w.get_value()))
        sz = 28 if PORTRAIT else 30

        def meter(name, tr, col, dec=1, pre="×"):
            num = self.readout("", tr, "", dec, color=col, size=sz + 16)
            parts = [am(name, sz, color=INK)] + ([lat(pre, sz + 2, color=col)] if pre else []) + [num]
            return VGroup(*parts).arrange(RIGHT, buff=0.15)
        gm = meter("መጠጋጋት", g_cr, C_GAS)
        sm = meter("መጠጋጋት", s_cr, C_SOL)
        gr = meter("ግጭት/s", g_rate, C_HIT, dec=0, pre="")
        gm.next_to(gas.frame, DOWN, buff=0.22).align_to(gas.frame, LEFT)
        sm.next_to(sol.frame, DOWN, buff=0.22).align_to(sol.frame, LEFT)
        if PORTRAIT:
            gr.next_to(gm, RIGHT, buff=0.45)
        else:
            gr.next_to(gm, DOWN, buff=0.18).align_to(gm, LEFT)
        self.B = dict(gas=gas, sol=sol, gt=gt, st=st, gm=gm, sm=sm, gr=gr, trs=(g_cr, s_cr, g_rate))
        return self.B

    def show_gas(self, rt=0.5, rate=True):
        B = self.B
        self.add(*B["trs"])
        self.play(FadeIn(B["gas"]), FadeIn(B["gt"]), FadeIn(B["gm"]), *([FadeIn(B["gr"])] if rate else []),
                  run_time=rt)
        B["gas"].start()

    def show_solid(self, rt=0.5):
        B = self.B
        self.play(FadeIn(B["sol"]), FadeIn(B["st"]), FadeIn(B["sm"]), run_time=rt)
        B["sol"].start()

    def beat_collide(self, c):
        self.build_boxes()
        self.show_gas(c.t(0.08))
        B = self.B
        eq = VGroup(lat("rate", 40, color=C_ACC, weight=BOLD), MathTex(r"\propto", font_size=52),
                    am("ግጭት", 40, color=C_HIT, weight=BOLD)).arrange(RIGHT, buff=0.22)
        sub = VGroup(am("ብዛት", 32, color=INK), MathTex(r"\times", font_size=40), am("ጉልበት", 32, color=INK)
                     ).arrange(RIGHT, buff=0.2)
        card = VGroup(eq, sub).arrange(DOWN, buff=0.3)
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=C_HIT, stroke_width=3, fill_color=C_PANEL,
                                   fill_opacity=1)
        cardg = VGroup(box, card).move_to([3.4, 0.55, 0])
        c.until(self.at(c, "ሲጋጩ"))
        self.sfx("pop", -10)
        self.play(Indicate(B["gr"], color=C_HIT), run_time=0.6)
        c.until(self.at(c, "ግጭቱ"))
        self.play(FadeIn(box, scale=0.9), Write(eq), run_time=0.7)
        c.until(self.at(c, "ሲበረታ"))
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=max(0.2, min(0.6, c.left(0.4))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.collide_card = cardg

    def beat_gas(self, c):
        B = self.B
        self.drop(self.collide_card, rt=c.t(0.06))
        c.until(self.at(c, "ሳጥኑ"))
        self.sfx("whoosh", -12)
        self.play(B["gas"].w.animate.set_value(B["gas"].w0 / 2), run_time=1.4, rate_func=smooth)
        c.until(self.at(c, "ግጭቱም"))
        self.play(Indicate(B["gr"], color=C_HIT, scale_factor=1.25), Indicate(B["gm"], color=C_GAS),
                  run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_solid(self, c):
        B = self.B
        self.show_solid(c.t(0.08))
        c.until(self.at(c, "ሳጥኑ"))
        sol = B["sol"]
        self.play(sol.w.animate.set_value(sol.w0 / 0.7), run_time=0.9)
        c.until(self.at(c, "ቢጠብም"))
        self.play(sol.w.animate.set_value(2.0), run_time=0.9)
        c.until(self.at(c, "ምንም"))
        self.sfx("ding", -12)
        self.play(Indicate(B["sm"], color=C_SOL, scale_factor=1.2), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_volume(self, c):
        B = self.B
        gas, sol = B["gas"], B["sol"]
        self.play(gas.w.animate.set_value(gas.w0), sol.w.animate.set_value(sol.w0), run_time=c.t(0.15))
        self.play(gas.w.animate.set_value(gas.w0 / 2), sol.w.animate.set_value(2.0), run_time=c.t(0.2))
        c.until(self.at(c, "ብቻ"))
        tick = VGroup(lat("V", 34, color=C_GAS, weight=BOLD), MathTex(r"\to", font_size=40),
                      am("gas concentration ብቻ", 30, color=C_GAS))
        tick.arrange(RIGHT, buff=0.15)
        nope = VGroup(lat("V", 34, color=C_SOL, weight=BOLD), MathTex(r"\to", font_size=40),
                      am("solid፦ ምንም", 30, color=C_SOL)).arrange(RIGHT, buff=0.15)
        tick.next_to(B["gr"], DOWN, buff=0.3).align_to(B["gm"], LEFT)
        nope.next_to(B["sm"], DOWN, buff=0.3 + B["gr"].height + 0.18).align_to(B["sm"], LEFT)
        self.sfx("pop", -10)
        self.play(FadeIn(tick, shift=UP * 0.15), run_time=0.5)
        c.until(self.at(c, "ለጠጣር"))
        self.sfx("pop", -10)
        self.play(FadeIn(nope, shift=UP * 0.15), Indicate(B["sm"], color=C_SOL), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_tt_box(self, c):
        self.build_boxes()
        B = self.B
        self.show_gas(c.t(0.06))
        self.show_solid(c.t(0.06))
        c.until(self.at(c, "ሲጠብ"))
        self.sfx("whoosh", -12)
        self.play(B["gas"].w.animate.set_value(B["gas"].w0 / 2), run_time=1.0)
        self.play(Indicate(B["gr"], color=C_HIT, scale_factor=1.25), run_time=0.5)
        c.until(self.at(c, "ጠጣር"))
        sol = B["sol"]
        self.play(sol.w.animate.set_value(sol.w0 / 0.7), run_time=0.7)
        self.play(sol.w.animate.set_value(2.0), run_time=0.7)
        self.sfx("ding", -12)
        self.play(Indicate(B["sm"], color=C_SOL, scale_factor=1.2), run_time=max(0.2, min(0.7, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ B: surface area
    def beat_surface(self, c):
        pos = np.array([-2.6, 0.2, 0])
        G1, g2 = 0.9, 0.35
        big = cubes(1).move_to(pos)
        trA, trN = ValueTracker(96), ValueTracker(1)
        ra = self.readout("A", trA, "cm²", decimals=0, color=C_SURF, size=46)
        rn = VGroup(am("ቁራጮች", 32), self.readout("", trN, "", 0, color=INK, size=42)).arrange(RIGHT, buff=0.2)
        side = lat("4 cm", 30, color=DIM)
        head = VGroup(lat("B", 44, color=C_ACCENT, weight=BOLD), lat("Physical state → surface area", 34,
                                                                       color=C_SURF, weight=BOLD)).arrange(RIGHT, buff=0.3)
        head.to_edge(UP, buff=0.5)
        panel = VGroup(ra, rn).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([3.6, 0.6, 0])
        side.next_to(big, DOWN, buff=0.25)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(big, scale=0.8), FadeIn(side), run_time=c.t(0.08))
        self.play(FadeIn(panel), run_time=0.4)
        c.until(self.at(c, "ስንቆራርጠው"))
        c2 = cubes(2).move_to(pos)
        self.remove(big)
        self.add(c2)
        c2t = cubes(2, G=G1).move_to(pos)
        self.sfx("whoosh", -12)
        self.play(Transform(c2, c2t), trA.animate.set_value(192), trN.animate.set_value(8), FadeOut(side), run_time=1.0)
        c.until(self.at(c, "እጥፍ"))
        c4 = cubes(4, G=G1).move_to(pos)
        self.remove(c2)
        self.add(c4)
        c4t = cubes(4, G=G1, g=g2).move_to(pos)
        self.sfx("pop", -10)
        self.play(Transform(c4, c4t), trA.animate.set_value(384), trN.animate.set_value(64), run_time=1.0)
        c.until(self.at(c, "ዱቄት"))
        tag = VGroup(am("ብዙ ገጽ", 32, color=C_SURF), MathTex(r"\to", font_size=40), am("ብዙ ግጭት", 32, color=C_HIT),
                     MathTex(r"\to", font_size=40), lat("rate ↑", 34, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15)
        tag.next_to(panel, DOWN, buff=0.6).set_x(panel.get_x())
        fit(tag, 6.0)
        self.sfx("ding", -12)
        self.play(FadeIn(tag, shift=UP * 0.2), Indicate(ra, color=C_SURF), run_time=max(0.3, min(0.9, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ C: temperature
    def beat_temp(self, c):
        trT = ValueTracker(20)
        Ea = 4.0
        ax = Axes(x_range=[0, 8, 2], y_range=[0, 0.6, 0.2], x_length=6.2, y_length=3.3, tips=False,
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False)).move_to([-2.9, -0.1, 0])
        xl = am("ጉልበት (energy) →", 26, color=DIM).next_to(ax.x_axis, DOWN, buff=0.2)
        yl = am("ቅንጣቶች", 26, color=DIM).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.2)

        def f(E, kT):
            return 2 / np.sqrt(PI) * np.sqrt(max(E, 0)) / kT ** 1.5 * np.exp(-E / kT)
        ghost = ax.plot(lambda E: f(E, 1.0), x_range=[0.001, 8], color=C_TEMP, stroke_width=3, stroke_opacity=0.35)
        curve = always_redraw(lambda: ax.plot(lambda E: f(E, kT_of(trT.get_value())), x_range=[0.001, 8],
                                              color=C_TEMP, stroke_width=5))
        area = always_redraw(lambda: ax.get_area(ax.plot(lambda E: f(E, kT_of(trT.get_value())), x_range=[Ea, 8]),
                                                 x_range=[Ea, 8], color=C_HIT, opacity=0.55))
        eal = DashedLine(ax.c2p(Ea, 0), ax.c2p(Ea, 0.56), color=C_HIT, stroke_width=3)
        eat = MathTex("E_a", font_size=40, color=C_HIT).next_to(eal, UP, buff=0.1)
        head = VGroup(lat("C", 44, color=C_ACCENT, weight=BOLD), lat("Temperature", 36, color=C_TEMP, weight=BOLD)
                      ).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.45)
        trF = ValueTracker(100 * energy_frac(1.0))
        trF.add_updater(lambda m: m.set_value(100 * energy_frac(kT_of(trT.get_value()))))
        rT = self.readout("T", trT, "°C", decimals=0, color=C_TEMP, size=52)
        rF = self.readout(r"E\ge E_a", trF, "%", decimals=0, color=C_HIT, size=48)
        demo = am("(ምሳሌ ቁጥሮች)", 24, color=DIM)
        box = Particles("gas", 12, 3.6, 2.2, C_TEMP, r=0.09, speed=1.0, seed=8, piston=False,
                        speed_fn=lambda: 0.7 + 1.5 * (trT.get_value() - 20) / 40)
        box.move_to([4.2, -0.35, 0])
        th = thermometer(2.0, 0.25).next_to(box.frame, LEFT, buff=0.3)
        th_fill = th[0]
        th_fill.add_updater(lambda m: m.stretch_to_fit_height(max(0.05, 2.0 * (0.25 + 0.6 * (trT.get_value() - 20) / 40)))
                            .align_to(th[1], DOWN).shift(UP * 0.02))
        panel = VGroup(rT, rF, demo).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(box.frame, UP, buff=0.3
                                                                                          ).align_to(box.frame, LEFT)
        self.add(trF)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(ax), FadeIn(xl), FadeIn(yl), run_time=c.t(0.08))
        self.add(curve)
        self.play(FadeIn(area), Create(eal), FadeIn(eat), FadeIn(box), FadeIn(th), FadeIn(panel), run_time=c.t(0.08))
        box.start()
        self.add(ghost)
        c.until(self.at(c, "ሲጨምር"))
        self.sfx("whoosh", -14)
        self.play(trT.animate.set_value(60), run_time=max(1.0, self.at(c, "ብዙ") - c.elapsed), rate_func=smooth)
        c.until(self.at(c, "ብዙ"))
        self.sfx("ding", -12)
        self.play(Indicate(rF, color=C_HIT, scale_factor=1.2), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ D: concentration (marble chips in HCl)
    def beat_conc(self, c):
        head = VGroup(lat("D", 44, color=C_ACCENT, weight=BOLD), lat("Concentration", 36, color=C_CONC, weight=BOLD)
                      ).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.4)
        eq = mtx(r"CaCO_3(s) + 2HCl(aq) \to CaCl_2 + H_2O + CO_2\uparrow", INK, 46).next_to(head, DOWN, buff=0.25)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(eq), run_time=c.t(0.08))
        tick = ticker(0.55)
        self.add(tick)
        self.CB = []
        for k, (x, n, op, lab, name, rate) in enumerate(((-3.3, 5, 0.18, "0.5 M HCl", "ቀጭን", 1.0),
                                                         (3.3, 18, 0.5, "2.0 M HCl", "የበረታ", 3.0))):
            bk = beaker(3.0, 2.8).move_to([x, -0.75, 0])
            liq = Rectangle(width=3.0, height=2.2, fill_color=C_CONC, fill_opacity=op, stroke_width=0
                            ).align_to(bk, DOWN).set_x(x)
            ions = Particles("gas", n, 2.8, 2.0, "#E9D5FF", r=0.06, speed=0.8, seed=11 + k, frame=False, piston=False)
            ions.move_to(liq)
            nm = VGroup(am(name, 30, color=C_CONC), lat(lab, 28, color=C_CONC)).arrange(RIGHT, buff=0.2)
            nm.next_to(bk, UP, buff=0.2)
            chips = VGroup(*[chip_poly(s + 3 * k, 0.3) for s in (1, 2, 3)]).arrange(RIGHT, buff=0.12)
            chips.move_to([x, bk.get_bottom()[1] + 0.22, 0])
            co2 = ValueTracker(0)
            rd = VGroup(lat("CO₂", 32, color=INK), self.readout("", co2, "mL", 0, color=INK, size=46)
                        ).arrange(RIGHT, buff=0.15).next_to(bk, DOWN, buff=0.2)
            self.CB.append(dict(bk=bk, liq=liq, ions=ions, chips=chips, co2=co2, rd=rd, rate=rate, nm=nm,
                                xs=[ch.get_x() for ch in chips], top=liq.get_top()[1] - 0.1,
                                bot=chips.get_top()[1], n=n))
        self.play(*[FadeIn(VGroup(b["bk"], b["liq"], b["ions"]), shift=UP * 0.2) for b in self.CB],
                  *[FadeIn(b["nm"]) for b in self.CB], run_time=c.t(0.08))
        for b in self.CB:
            b["ions"].start()
        c.until(self.at(c, "ማርብልን"))
        for b in self.CB:
            b["chips"].shift(UP * 2.6)
        self.sfx("thud", -10, 0.5)
        self.play(*[b["chips"].animate.shift(DOWN * 2.6) for b in self.CB], rate_func=rush_into, run_time=0.6)
        self.play(*[FadeIn(b["rd"]) for b in self.CB], run_time=0.3)
        for b in self.CB:
            bub = bubbles(tick, b["xs"], b["bot"], b["top"], int(3 * b["rate"]), seed=3)
            self.add(bub)
            b["bub"] = bub
            r = b["rate"]
            b["co2"].add_updater(lambda m, dt, r=r: m.increment_value(4 * r * dt))
            self.add(b["co2"])
        c.until(self.at(c, "አሲዱ ሲበረታ"))
        b2 = self.CB[1]
        self.play(Circumscribe(b2["bk"], color=C_CONC, buff=0.15), run_time=0.8)
        c.until(self.at(c, "አረፋው"))
        self.sfx("ding", -12)
        self.play(Indicate(b2["rd"], color=C_CONC, scale_factor=1.25), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_note(self, c):
        b1, b2 = self.CB
        s1 = VGroup(am("solid (CaCO₃)", 30, color=C_SOL, weight=BOLD), am("concentration የለውም", 28, color=C_SOL)
                    ).arrange(DOWN, buff=0.1)
        s2 = VGroup(am("acid (HCl)", 30, color=C_CONC, weight=BOLD), am("concentration አለው", 28, color=C_CONC)
                    ).arrange(DOWN, buff=0.1)
        for s in (s1, s2):
            bg = BackgroundRectangle(s, color=BG, fill_opacity=0.9, buff=0.1)
            s.add_to_back(bg)
        fit(s1, 3.4)
        fit(s2, 3.4)
        s1.move_to([0, b1["chips"].get_y() + 0.45, 0])
        a1 = Arrow(s1.get_left(), b1["chips"].get_right() + RIGHT * 0.05, buff=0.1, color=C_SOL, stroke_width=5)
        s2.move_to([0, b2["liq"].get_top()[1] - 0.35, 0])
        a2 = Arrow(s2.get_right(), b2["liq"].get_center() + LEFT * 0.5 + UP * 0.5, buff=0.1, color=C_CONC, stroke_width=5)
        c.until(self.at(c, "ጠጣሩ"))
        self.sfx("pop", -12)
        self.play(FadeIn(s1, shift=LEFT * 0.2), GrowArrow(a1), Indicate(b1["chips"], color=C_SOL), run_time=0.7)
        c.until(self.at(c, "ግን"))
        self.sfx("pop", -12)
        self.play(FadeIn(s2, shift=RIGHT * 0.2), GrowArrow(a2), run_time=0.6)
        self.play(Indicate(b2["liq"], color=C_CONC, scale_factor=1.03), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok: the three real factors
    def beat_tt_others(self, c):
        rows = VGroup()
        # powder
        lump = Square(0.9, fill_color=C_SURF, fill_opacity=1, stroke_color="#422006", stroke_width=2)
        pw = VGroup(*[Square(0.18, fill_color=C_SURF, fill_opacity=1, stroke_color="#422006", stroke_width=1)
                      for _ in range(16)]).arrange_in_grid(4, 4, buff=0.06)
        i1 = VGroup(lump, Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=DIM, stroke_width=5), pw).arrange(RIGHT, buff=0.2)
        l1 = lat("Powder", 34, color=C_SURF, weight=BOLD)
        # temperature
        i2 = VGroup(thermometer(1.0, 0.25), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=DIM, stroke_width=5),
                    thermometer(1.0, 0.85)).arrange(RIGHT, buff=0.2)
        l2 = lat("Temperature ↑", 34, color=C_TEMP, weight=BOLD)
        # concentrated acid
        def mini_beaker(nd, op):
            bk = beaker(0.9, 0.95)
            liq = Rectangle(width=0.9, height=0.7, fill_color=C_CONC, fill_opacity=op, stroke_width=0).align_to(bk, DOWN)
            rng = np.random.default_rng(nd)
            dots = VGroup(*[Dot([rng.uniform(-0.35, 0.35), liq.get_bottom()[1] + rng.uniform(0.1, 0.6), 0],
                                radius=0.04, color="#E9D5FF") for _ in range(nd)])
            return VGroup(liq, bk, dots)
        i3 = VGroup(mini_beaker(3, 0.18), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=DIM, stroke_width=5),
                    mini_beaker(14, 0.55)).arrange(RIGHT, buff=0.2)
        l3 = lat("Concentrated acid", 32, color=C_CONC, weight=BOLD)
        for ic, lb in ((i1, l1), (i2, l2), (i3, l3)):
            tag = VGroup(am("ግጭት", 28, color=C_HIT, weight=BOLD), lat("↑", 34, color=C_HIT, weight=BOLD)
                         ).arrange(RIGHT, buff=0.08)
            top = VGroup(ic, tag).arrange(RIGHT, buff=0.45)
            rows.add(VGroup(lb, top).arrange(DOWN, buff=0.18, aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        rows.scale_to_fit_width(min(rows.width * 1.35, L["max_w"] - 0.4))
        rows.move_to([L["cx"], 1.95, 0])
        for k, mk in enumerate(("ዱቄት", "ሙቀትና", "የበረታ")):
            c.until(self.at(c, mk))
            r = rows[k]
            self.sfx("pop", -10)
            self.play(FadeIn(r[0], shift=RIGHT * 0.2), FadeIn(r[1][0], shift=RIGHT * 0.2), run_time=0.4)
            self.play(FadeIn(r[1][1], scale=0.5), run_time=0.25)
        c.until(self.at(c, "ሁሉም"))
        rate = VGroup(lat("rate", 44, color=C_ACC, weight=BOLD), lat("↑", 50, color=C_ACC, weight=BOLD)
                      ).arrange(RIGHT, buff=0.1).next_to(rows, DOWN, buff=0.45).set_x(L["cx"])
        self.sfx("ding", -12)
        self.play(FadeIn(rate, scale=0.6), *[Indicate(r[1][1], color=C_HIT) for r in rows],
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        gbox = Particles("gas", 7, 1.3, 0.8, C_GAS, r=0.06, seed=2, piston=False)
        sbox = Particles("solid", 12, 1.3, 0.8, C_SOL, r=0.06, cols=6, piston=False, frame_col=C_SOL)
        r1 = VGroup(gbox, am("Volume / pressure", 34, color=C_GAS), MathTex(r"\to", font_size=44),
                    am("gas ብቻ", 36, color=C_GAS, weight=BOLD)).arrange(RIGHT, buff=0.25)
        r2 = VGroup(sbox, am("Solid", 34, color=C_SOL), MathTex(r"\to", font_size=44),
                    am("ምንም ውጤት የለም", 34, color=INK)).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            r1 = VGroup(VGroup(gbox, r1[1]).arrange(RIGHT, buff=0.25), VGroup(r1[2], r1[3]).arrange(RIGHT, buff=0.2)
                        ).arrange(DOWN, buff=0.2, aligned_edge=RIGHT)
            r2 = VGroup(VGroup(sbox, r2[1]).arrange(RIGHT, buff=0.25), VGroup(r2[2], r2[3]).arrange(RIGHT, buff=0.2)
                        ).arrange(DOWN, buff=0.2, aligned_edge=RIGHT)
        mn = lat("“Squeeze a gas, not a solid”", 32, color=C_GAS, slant=ITALIC)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        content = VGroup(head, rows, mn).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.1 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        c.until(self.at(c, "ቮልዩም"))
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.45)
        gbox.start()
        if not short:
            c.until(self.at(c, "ጠጣር"))
        self.sfx("pop", -10)
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=max(0.2, min(0.45, c.left(0.3))))
        sbox.start()
        self.play(FadeIn(mn, shift=UP * 0.1), run_time=max(0.2, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


def why_chips():
    s = 22 if PORTRAIT else 24
    mini = VGroup(*[Square(0.12, fill_color=C_SURF, fill_opacity=1, stroke_width=0) for _ in range(4)]
                  ).arrange_in_grid(2, 2, buff=0.04)
    return {"B": [mini, am("surface area ↑ → rate ↑", s, color=INK)],
            "C": [thermometer(0.4, 0.7).scale(0.9), am("particles ፈጣን → rate ↑", s, color=INK)],
            "D": [Dot(radius=0.06, color=C_CONC), am("ብዙ H⁺ ግጭት → rate ↑", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("NOT",))
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("collide") as c:
            self.clear(c.t(0.05))
            self.beat_collide(c)
        with self.cue("gas") as c:
            self.beat_gas(c)
        with self.cue("solid") as c:
            self.beat_solid(c)
        with self.cue("volume") as c:
            self.beat_volume(c)
        with self.cue("surface") as c:
            self.clear(c.t(0.05))
            self.beat_surface(c)
        with self.cue("temp") as c:
            self.clear(c.t(0.05))
            self.beat_temp(c)
        with self.cue("conc") as c:
            self.clear(c.t(0.05))
            self.beat_conc(c)
        with self.cue("note") as c:
            self.beat_note(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Rate ← ግጭት (ብዛት × ጉልበት)",
                                "Surface area · T · concentration ↑",
                                "Vessel volume → gas ብቻ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "Molecular orbitals · O₂⁻")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("NOT",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(LaggedStart(*[Indicate(g, color=C_BAD, scale_factor=1.2) for g in self.q_hl], lag_ratio=0.2),
                      run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_box") as c:
            self.clear(c.t(0.04))
            self.beat_tt_box(c)
        with self.cue("tt_others") as c:
            self.clear(c.t(0.05))
            self.beat_tt_others(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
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


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
