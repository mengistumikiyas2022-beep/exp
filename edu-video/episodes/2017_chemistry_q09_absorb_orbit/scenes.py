"""2017 E.C. Chemistry · Question 9 — why atoms absorb energy when an electron goes from a lower to a higher energy
level: the electron moves from an orbit of smaller radius to one of larger radius (answer D).

Physics (Bohr, hydrogen): allowed orbits n = 1, 2, 3 … with rₙ = n² × 0.053 nm and Eₙ = −13.6 / n² eV. A larger orbit
is farther from the nucleus, so pulling the electron out works against the nucleus's attraction: larger radius =
higher (less negative) energy. Lower → higher level = small → large radius, and the atom must take in exactly
ΔE = E₂ − E₁ = 10.2 eV (a photon). The reverse jump (large → small radius) gives the same ΔE out as light.
A: high → low releases energy · B: allowed levels do exist · C: large → small radius is emission.

What the animation shows:
    * hook: an atom with two orbits; the electron jumps out to the larger one (curved arrow, "?"); two equal yellow
      cards ask "takes energy in?" / "gives energy out?" (neither singled out).
    * trap: C and D are mirror images (radius words boxed the same, a ⇅ arrow joins the two rows).
    * Bohr model: nucleus, dashed orbits n = 1, 2, 3, an orbiting electron; an energy ladder appears beside it.
    * radius: radius lines r₁, 4 r₁, 9 r₁ grow out of the nucleus; live readout r = … nm.
    * energy: a ghost electron is dragged outward against a stretched spring (the nucleus's pull, red) by an orange
      energy arrow; dashed connectors join each orbit to its level (−13.6, −3.4, −1.51 eV); E grows outward.
    * absorb: a yellow photon flies in and vanishes; the electron jumps n = 1 → 2 (live r and E readouts, the ladder
      marker climbs, teal "absorb +10.2 eV" arrow).
    * emit: the electron drops back, a photon flies out, pink "emit −10.2 eV" arrow.
    * answer D; why A, B, C fail (chips with small icons); tip; recap; next: Question 10.
Colour code: electron → cyan · orbit / radius → blue · energy levels → orange · photon → yellow · nucleus / pull → red ·
absorb → teal · emit → pink.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_EL = "#22D3EE"      # electron
C_ORB = "#60A5FA"     # orbit / radius
C_E = "#FB923C"       # energy levels
C_PH = C_ACC          # photon
C_NUC = "#F87171"     # nucleus / its pull
C_ABS = "#2DD4BF"     # absorption
C_EMI = "#F472B6"     # emission
FPS = 1 / 30
E1, E2, E3 = -13.6, -3.4, -13.6 / 9

_vs.SUB_COLOURS += [(r"absorb(ption)?", C_ABS), (r"emission|\bemit\b", C_EMI), (r"photon", C_PH),
                    (r"radius|orbits?", C_ORB), (r"energy( levels?)?|\beV\b", C_E), (r"electrons?", C_EL),
                    (r"nucleus", C_NUC)]


def mt(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def fs(x):
    return round(x * (0.85 if PORTRAIT else 1.0))


def unit(deg):
    a = deg * DEGREES
    return np.array([np.cos(a), np.sin(a), 0.0])


def photon(length=1.3, color=C_PH, amp=0.12, wl=0.26, sw=5):
    """a wavy arrow pointing RIGHT, tip at the origin."""
    w = ParametricFunction(lambda t: np.array([t - length, amp * np.sin(TAU * t / wl), 0]), t_range=[0, length - 0.18, 0.01],
                           color=color, stroke_width=sw)
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI / 2).move_to([-0.09, 0, 0])
    return VGroup(w, tip)


def orbit_icon(out=True, color=C_ABS, s=1.0):
    """two concentric orbits with an arrow from inner to outer (out=True) or outer to inner."""
    c1 = Circle(radius=0.16 * s, color=DIM, stroke_width=3)
    c2 = Circle(radius=0.42 * s, color=DIM, stroke_width=3)
    nuc = Dot(radius=0.05 * s, color=C_NUC)
    a, b = (0.16 * s, 0.42 * s) if out else (0.42 * s, 0.16 * s)
    d = unit(35)
    ar = Arrow(d * a, d * b, buff=0, color=color, stroke_width=5, tip_length=0.12 * s,
               max_tip_length_to_length_ratio=0.5)
    e = Dot(d * a, radius=0.06 * s, color=C_EL)
    return VGroup(c2, c1, nuc, ar, e)


def ladder_icon(color=C_E, s=1.0):
    return VGroup(*[Line(LEFT * 0.3 * s, RIGHT * 0.3 * s, color=color, stroke_width=4).shift(UP * y * s)
                    for y in (-0.28, 0.12, 0.26)])


def spring(p, q, n=9, w=0.08, color=C_NUC):
    d = q - p
    ln = np.linalg.norm(d)
    if ln < 1e-3:
        return VMobject()
    u = d / ln
    nrm = np.array([-u[1], u[0], 0])
    pts = [p] + [p + u * ln * k / (2 * n) + nrm * w * (1 if k % 2 else -1) for k in range(1, 2 * n)] + [q]
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts)


class Atom:
    """Bohr atom: nucleus, dashed orbits, an electron at radius R (ValueTracker) and angle th (spins with self.spin)."""

    def __init__(self, center, a, nmax=3):
        self.c = np.array(center, dtype=float)
        self.a, self.nmax = a, nmax
        self.R = ValueTracker(a)
        self.th = ValueTracker(70 * DEGREES)
        self.spin = 1.3
        self.th.add_updater(lambda m, dt: m.increment_value(self.spin * dt))
        self.el = always_redraw(self.e_draw)

    def r(self, n):
        return self.a * n * n

    def pos(self, R=None, th=None):
        R = self.R.get_value() if R is None else R
        th = self.th.get_value() if th is None else th
        return self.c + R * np.array([np.cos(th), np.sin(th), 0])

    def e_draw(self, opacity=1.0):
        p = self.pos()
        return VGroup(Dot(p, radius=0.2, color=C_EL, fill_opacity=0.25 * opacity),
                      Dot(p, radius=0.11, color=C_EL, fill_opacity=opacity)).set_z_index(8)

    def nucleus(self, s=1.0):
        disc = Circle(radius=0.18 * s, fill_color=C_NUC, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
        return VGroup(disc, mt("+", 30 * s, WHITE).move_to(disc)).move_to(self.c).set_z_index(6)

    def orbit(self, n):
        return DashedVMobject(Circle(radius=self.r(n), color=C_ORB, stroke_width=3), num_dashes=16 + 10 * n,
                              dashed_ratio=0.55).move_to(self.c)

    def nlabel(self, n, size):
        lab = mt(f"n={n}", size, C_ORB)
        lab.move_to(self.c + (self.r(n) + 0.12 + lab.width / 2) * unit(-38))
        return lab


class Ladder:
    """energy ladder: level n at y(Eₙ), E = 0 at the top; a cyan marker follows the atom's electron."""

    def __init__(self, x0, x1, y0, H, atom):
        self.x0, self.x1, self.y0, self.H, self.atom = x0, x1, y0, H, atom
        self.xm = (x0 + x1) / 2
        self.marker = always_redraw(lambda: Dot([self.xm, self.y(self.E_now()), 0], radius=0.11, color=C_EL)
                                    .set_z_index(8))

    def y(self, E):
        return self.y0 + (E + 13.6) / 13.6 * self.H

    def E_now(self):
        return -13.6 * self.atom.a / max(self.atom.R.get_value(), 1e-6)

    def line(self, E, n=None):
        return Line([self.x0, self.y(E), 0], [self.x1, self.y(E), 0], color=C_E, stroke_width=5)

    def zero(self):
        return DashedLine([self.x0, self.y(0), 0], [self.x1, self.y(0), 0], color=DIM, stroke_width=3)

    def nlab(self, n, size):
        return mt(f"n={n}", size, C_E).next_to(Line([self.x1, self.y(-13.6 / n ** 2), 0], [self.x1, self.y(-13.6 / n ** 2), 0]),
                                                RIGHT, buff=0.15)

    def vlab(self, E, txt, size, after):
        return mt(txt + r"\ \mathrm{eV}", size, C_E).next_to(after, RIGHT, buff=0.25).set_y(self.y(E))


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ layout
    def geom(self):
        if PORTRAIT:
            return dict(ac=[L["cx"], 2.95, 0], a=0.26, ang=180, lx0=-3.2, lx1=-1.25, ly0=-2.2, lH=2.25, ls=24,
                        ro_r=[-3.4, 0.3, 0], ro_e=[0.05, 0.3, 0], ro_s=26, rl=28)
        return dict(ac=[-3.5, 0.3, 0], a=0.3, ang=140, lx0=1.0, lx1=3.3, ly0=-2.3, lH=5.0, ls=30,
                    ro_r=[1.0, 3.2, 0], ro_e=[4.0, 3.2, 0], ro_s=34, rl=32)

    def build_atom(self, rt):
        g = self.G = self.geom()
        A = self.A = Atom(g["ac"], g["a"])
        nuc = A.nucleus(0.85 if PORTRAIT else 1.0)
        orbs = VGroup(*[A.orbit(n) for n in (1, 2, 3)])
        labs = VGroup(*[A.nlabel(n, fs(26)) for n in (1, 2, 3)])
        self.play(GrowFromCenter(nuc), run_time=rt * 0.2)
        self.play(LaggedStart(*[Create(o) for o in orbs], lag_ratio=0.35), FadeIn(labs), run_time=rt * 0.55)
        st = A.e_draw()
        self.play(FadeIn(st, scale=0.4), run_time=rt * 0.25)
        self.remove(st)
        self.add(A.th, A.el)
        self.atom_static = VGroup(nuc, orbs, labs)
        return self.atom_static

    def park(self, deg, rt):
        """stop the electron's spin and bring it round to angle `deg` (shortest way forward)."""
        A = self.A
        A.spin = 0
        cur = A.th.get_value()
        tgt = cur + ((deg * DEGREES - cur) % TAU)
        if tgt - cur > PI:
            tgt -= TAU
        self.play(A.th.animate.set_value(tgt), run_time=rt)

    def build_ladder(self, rt, values=False):
        g, A = self.G, self.A
        LD = self.LD = Ladder(g["lx0"], g["lx1"], g["ly0"], g["lH"], A)
        lines = VGroup(*[LD.line(E) for E in (E1, E2, E3)])
        z = LD.zero()
        nl = VGroup(*[LD.nlab(n, g["ls"]) for n in (1, 2, 3)])
        zl = mt(r"E=0", g["ls"] - 4, DIM).next_to(z, RIGHT, buff=0.15) if not PORTRAIT else VGroup()
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.3), Create(z), FadeIn(nl), FadeIn(zl),
                  run_time=rt * (0.6 if values else 1.0))
        self.add(LD.marker)
        self.ladder_grp = VGroup(lines, z, nl, zl)
        self.vals = VGroup(*[LD.vlab(E, t, g["ls"], nl[k]) for k, (E, t) in
                             enumerate(((E1, "-13.6"), (E2, "-3.4"), (E3, "-1.51")))])
        if values:
            self.play(FadeIn(self.vals, shift=LEFT * 0.15), run_time=rt * 0.4)
        return self.ladder_grp

    def r_readout(self):
        g, A = self.G, self.A
        self.tr_r = ValueTracker(0.053)
        self.tr_r.add_updater(lambda m: m.set_value(0.053 * A.R.get_value() / A.a))
        self.add(self.tr_r)
        ro = self.readout("r", self.tr_r, "nm", decimals=3, color=C_ORB, size=g["ro_s"])
        ro.move_to(g["ro_r"], aligned_edge=LEFT)
        return ro

    def e_readout(self):
        g, A = self.G, self.A
        self.tr_E = ValueTracker(E1)
        self.tr_E.add_updater(lambda m: m.set_value(-13.6 * A.a / max(A.R.get_value(), 1e-6)))
        self.add(self.tr_E)
        ro = self.readout("E", self.tr_E, "eV", decimals=2, color=C_E, size=g["ro_s"])
        ro.move_to(g["ro_e"], aligned_edge=LEFT)
        return ro

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            ctr, a = np.array([L["cx"], 3.1, 0]), 0.4
        else:
            ctr, a = np.array([-3.4, 0.35, 0]), 0.45
        A = Atom(ctr, a, 2)
        A.spin = 0
        A.th.set_value(30 * DEGREES)
        nuc = A.nucleus(1.1)
        orbs = VGroup(A.orbit(1), A.orbit(2))
        self.play(GrowFromCenter(nuc), LaggedStart(*[Create(o) for o in orbs], lag_ratio=0.4), run_time=c.t(0.14))
        st = A.e_draw()
        self.play(FadeIn(st, scale=0.4), run_time=c.t(0.05))
        self.remove(st)
        self.add(A.th, A.el)
        # equal cards: energy in? / energy out?
        def card(inward, word):
            ph = photon(1.1)
            dot = Dot(radius=0.13, color=C_EL)
            if inward:
                ic = VGroup(ph, dot)
                dot.move_to(RIGHT * 0.2)
            else:
                ic = VGroup(dot, ph.shift(RIGHT * 1.45))
                dot.move_to(ORIGIN)
            body = VGroup(ic, am(word, fs(46), weight=BOLD, color=INK)).arrange(RIGHT, buff=0.45)
            box = SurroundingRectangle(body, buff=0.3, corner_radius=0.18, color=C_ACC, stroke_width=4,
                                       fill_color="#1A1A12", fill_opacity=1)
            return VGroup(box, body)
        k1, k2 = card(True, "ይወስዳል?"), card(False, "ይለቃል?")
        cards = VGroup(k1, k2).arrange(DOWN, buff=0.45)
        if PORTRAIT:
            cards.move_to([L["cx"], -0.3, 0])
        else:
            cards.move_to([3.4, 0.35, 0])
        c.until(self.at(c, "ሲዘል", early=0.4))
        arc = CurvedArrow(A.pos(a, 30 * DEGREES) + unit(30) * 0.12, A.pos(4 * a, 75 * DEGREES) + unit(75) * -0.15,
                          angle=TAU / 6, color=C_ACC, stroke_width=5)
        self.play(Create(arc), A.R.animate.set_value(4 * a), A.th.animate.set_value(75 * DEGREES), run_time=0.8)
        q = lat("?", fs(70), weight=BOLD, color=C_ACC).next_to(arc, UR if not PORTRAIT else RIGHT, buff=0.05)
        self.sfx("pop", -10)
        self.play(FadeIn(q, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ይወስዳል", early=0.3))
        self.sfx("pop", -12)
        self.play(FadeIn(k1, shift=LEFT * 0.3), run_time=0.4)
        c.until(self.at(c, "ይለቃል", early=0.3))
        self.sfx("pop", -12)
        self.play(FadeIn(k2, shift=LEFT * 0.3), run_time=0.4)
        self.play(Wiggle(q), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        c.until(self.at(c, "ለምን", early=0.3))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if len(boxes):
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.6))))
            self.play(FadeOut(boxes), run_time=max(FPS, min(0.2, c.left(0.5))))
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

    def words(self, row, *ws):
        out = VGroup()
        for w in ws:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def trap_boxes(self, color=C_ACC, sw=4):
        ws = list(self.words(self.opts[2], "higher", "lower")) + list(self.words(self.opts[3], "lower", "larger"))
        return VGroup(*[SurroundingRectangle(w, color=color, buff=0.05, corner_radius=0.05, stroke_width=sw)
                        for w in ws]).set_z_index(9)

    def mirror_arrow(self):
        o = self.opts
        p, q = o[2][0].get_left() + LEFT * 0.1, o[3][0].get_left() + LEFT * 0.1
        ar = CurvedDoubleArrow(p, q, angle=PI * 0.9, color=C_ACC, stroke_width=5, tip_length=0.16)
        return ar.set_z_index(9)

    def beat_trap(self, c):
        o = self.opts
        o[3][0].set_stroke(DIM, width=2.5)
        self.play(*[o[j].animate.set_opacity(0.35) for j in (0, 1)],
                  *[o[j][0].animate.set_stroke(C_ACC, width=4) for j in (2, 3)], run_time=c.t(0.08))
        c.until(self.at(c, "ሲ እና ዲ", early=0.25))
        boxes = self.trap_boxes()
        ar = self.mirror_arrow()
        self.sfx("pop", -12)
        self.play(Create(boxes), Create(ar), run_time=0.6)
        self.play(Wiggle(boxes), run_time=0.7)
        c.until(self.at(c, "ይሰፋል", early=0.25))
        self.play(Indicate(ar, color=WHITE, scale_factor=1), Indicate(boxes, color=WHITE, scale_factor=1),
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ Bohr model
    def beat_bohr(self, c):
        self.clear(c.t(0.05))
        if not PORTRAIT:
            title = lat("Bohr model", 34, weight=BOLD, color=INK).to_corner(UL, buff=0.45)
            self.play(FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.build_atom(c.t(0.35))
        c.until(self.at(c, "እነዚህ", early=0.3))
        self.build_ladder(min(1.4, c.left(0.6)))
        self.tail(c)

    # ------------------------------------------------------------------ radius grows with n
    def beat_radius(self, c, tt=False):
        A, g = None, None
        if tt:
            self.clear(c.t(0.04))
            self.build_atom(c.t(0.16))
        A, g = self.A, self.G
        c.until(self.at(c, "ኦርቢቱ ይሰፋል", early=0.3))
        angs = (95, 150, 205) if not PORTRAIT else (95, 145, 215)
        texts = (r"r_1", r"4\,r_1", r"9\,r_1")
        rad = VGroup()
        for n, ang, tx in zip((1, 2, 3), angs, texts):
            ln = Line(A.c, A.c + A.r(n) * unit(ang), color=C_ORB, stroke_width=5).set_z_index(5)
            lb = mt(tx, g["rl"], C_ORB)
            lb.move_to(A.c + (A.r(n) + 0.15 + max(lb.width, lb.height) / 2) * unit(ang)).set_z_index(7)
            rad.add(VGroup(ln, lb))
        for k, grp in enumerate(rad):
            self.play(Create(grp[0]), FadeIn(grp[1], scale=0.6), run_time=0.45)
        ro = self.r_ro = self.r_readout()
        self.frozen(ro, FadeIn(ro, shift=DOWN * 0.15), run_time=0.35)
        c.until(self.at(c, "ሁለተኛው", early=0.3))
        self.play(Circumscribe(rad[1][1], color=WHITE), rad[0].animate.set_opacity(0.4),
                  rad[2].animate.set_opacity(0.4), run_time=0.8)
        c.until(self.at(c, "አራት", early=0.3))
        x4 = mt(r"\times 4", g["rl"] + 4, C_ACC).next_to(rad[1][1], UP, buff=0.12).set_z_index(7)
        self.sfx("ding", -12)
        self.play(FadeIn(x4, scale=0.6), Indicate(rad[1][0], color=C_ACC, scale_factor=1),
                  run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)
        self.rad_grp = VGroup(rad, x4)

    # ------------------------------------------------------------------ farther orbit = higher energy
    def beat_energy(self, c):
        A, g, LD = self.A, self.G, self.LD
        self.drop(self.rad_grp, rt=c.t(0.04))
        er = self.e_ro = self.e_readout()
        self.frozen(er, FadeIn(er, shift=DOWN * 0.15), run_time=c.t(0.04))
        self.park(g["ang"], c.t(0.06))
        c.until(self.at(c, "ለማራቅ", early=0.3))
        Rg = ValueTracker(A.r(1))
        ang = g["ang"] * DEGREES
        ghost = always_redraw(lambda: VGroup(
            Dot(A.pos(Rg.get_value(), ang), radius=0.2, color=C_EL, fill_opacity=0.15),
            Dot(A.pos(Rg.get_value(), ang), radius=0.11, color=C_EL, fill_opacity=0.55)).set_z_index(8))
        spr = always_redraw(lambda: spring(A.c + unit(g["ang"]) * 0.18, A.pos(Rg.get_value(), ang) - unit(g["ang"]) * 0.1))
        push = always_redraw(lambda: Arrow(A.pos(Rg.get_value(), ang) + unit(g["ang"]) * 0.12,
                                           A.pos(Rg.get_value(), ang) + unit(g["ang"]) * 1.0, buff=0, color=C_E,
                                           stroke_width=6, max_tip_length_to_length_ratio=0.3).set_z_index(9))
        self.add(spr, ghost, push)
        self.play(Rg.animate.set_value(A.r(2)), run_time=1.6, rate_func=smooth)
        for m in (spr, ghost, push):
            m.clear_updaters()
        u0 = unit(g["ang"])
        perp = np.array([u0[1], -u0[0], 0]) * (1 if u0[1] >= 0 else -1)
        pull_l = am("መሳብ", fs(28), weight=BOLD, color=C_NUC).set_z_index(9)
        pull_l.move_to(A.c + u0 * (A.r(2) * 0.5) + perp * 0.8)
        push_l = lat("energy", fs(28), weight=BOLD, color=C_E).next_to(push, LEFT, buff=0.1).set_z_index(9)
        c.until(self.at(c, "መሳብ", early=0.3))
        self.play(FadeIn(pull_l), FadeIn(push_l), Indicate(spr, color=WHITE, scale_factor=1), run_time=0.6)
        c.until(self.at(c, "የራቀው", early=0.4))
        self.play(FadeOut(VGroup(spr, ghost, push, pull_l, push_l)), run_time=0.35)
        conns = VGroup(*[DashedLine(A.c + A.r(n) * RIGHT, [LD.x0 - 0.08, LD.y(-13.6 / n ** 2), 0], color=C_E,
                                    stroke_width=2.5, stroke_opacity=0.6, dash_length=0.1) for n in (1, 2, 3)])
        self.play(LaggedStart(*[Create(cn) for cn in conns], lag_ratio=0.35),
                  LaggedStart(*[FadeIn(v, shift=LEFT * 0.15) for v in self.vals], lag_ratio=0.35), run_time=1.3)
        upx = (6.65 if not PORTRAIT else 2.6)
        up = Arrow([upx, LD.y(E1), 0], [upx, LD.y(0), 0], buff=0, color=C_E, stroke_width=7,
                   max_tip_length_to_length_ratio=0.06)
        upl = mt("E", 44, C_E).next_to(up, LEFT, buff=0.12).set_y((LD.y(E2) + LD.y(E3)) / 2)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(up), FadeIn(upl), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)
        self.energy_grp = VGroup(conns, up, upl)

    # ------------------------------------------------------------------ absorption: photon in, electron out
    def ladder_arrow(self, up, color):
        LD = self.LD
        x = LD.xm + (-0.38 if up else 0.38)
        a, b = (LD.y(E1), LD.y(E2)) if up else (LD.y(E2), LD.y(E1))
        ar = Arrow([x, a, 0], [x, b, 0], buff=0.12, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.12)
        word = "absorb" if up else "emit"
        sign = "+" if up else "-"
        lab = VGroup(lat(word, fs(30), weight=BOLD, color=color), mt(sign + r"10.2\ \mathrm{eV}", fs(34), color)
                     ).arrange(RIGHT, buff=0.15)
        mid = (LD.y(E1) + LD.y(E2)) / 2
        lab.move_to([LD.x1 + 0.15 + lab.width / 2, mid + (0.35 if up else -0.35), 0])
        return ar, lab

    def beat_absorb(self, c, tt=False):
        A, g = self.A, self.G
        if tt:
            self.drop(self.rad_grp, rt=c.t(0.04))
            self.build_ladder(c.t(0.14), values=True)
            er = self.e_ro = self.e_readout()
            self.frozen(er, FadeIn(er, shift=DOWN * 0.15), run_time=c.t(0.04))
            self.park(g["ang"], c.t(0.05))
        else:
            self.play(FadeOut(self.energy_grp[0]), run_time=c.t(0.04))
        u = unit(g["ang"])
        p1 = A.pos(A.r(1), g["ang"] * DEGREES)
        ln = 1.2 if PORTRAIT else 1.4
        dist = 1.7 if PORTRAIT else 2.4
        ph = photon(ln).rotate(g["ang"] * DEGREES + PI, about_point=ORIGIN).shift(p1 + u * dist).set_z_index(9)
        phl = lat("photon", fs(28), weight=BOLD, color=C_PH)
        if PORTRAIT:
            phl.next_to(ph, UP, buff=0.15)
        else:
            phl.next_to(ph, RIGHT, buff=0.15).shift(UP * 0.3)
        c.until(self.at(c, "ፎቶን", early=0.5))
        self.play(FadeIn(ph), FadeIn(phl), run_time=0.35)
        self.play(ph.animate.shift(-u * (dist - 0.22)), FadeOut(phl), run_time=0.9, rate_func=linear)
        self.play(Flash(p1, color=C_PH, line_length=0.25, num_lines=12, flash_radius=0.3), FadeOut(ph, scale=0.3),
                  run_time=0.35)
        c.until(self.at(c, "ኤሌክትሮኑ ወደ", early=0.3))
        ar, lab = self.ladder_arrow(True, C_ABS)
        self.sfx("whoosh", -12)
        self.play(A.R.animate.set_value(A.r(2)), GrowArrow(ar), run_time=1.0, rate_func=smooth)
        self.play(FadeIn(lab, shift=LEFT * 0.15), run_time=0.4)
        box = SurroundingRectangle(lab, color=C_ABS, buff=0.1, corner_radius=0.08)
        self.play(Create(box), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)
        self.abs_grp = VGroup(ar, lab, box)

    def beat_emit(self, c):
        A, g = self.A, self.G
        self.play(self.abs_grp.animate.set_opacity(0.35), run_time=c.t(0.05))
        u = unit(g["ang"])
        p2 = A.pos(A.r(2), g["ang"] * DEGREES)
        c.until(self.at(c, "ሲመለስ", early=0.4))
        ar, lab = self.ladder_arrow(False, C_EMI)
        self.sfx("whoosh", -12)
        self.play(A.R.animate.set_value(A.r(1)), GrowArrow(ar), run_time=1.0, rate_func=smooth)
        c.until(self.at(c, "እንደ ብርሃን", early=0.6))
        ln = 1.2
        p1 = A.pos(A.r(1), g["ang"] * DEGREES)
        ph = photon(ln).rotate(g["ang"] * DEGREES, about_point=ORIGIN).shift(p1 + u * (ln + 0.15)).set_z_index(9)
        self.play(Flash(A.pos(A.r(1), g["ang"] * DEGREES), color=C_PH, line_length=0.22, num_lines=12, flash_radius=0.3),
                  FadeIn(ph), run_time=0.35)
        self.play(ph.animate.shift(u * (0.9 if PORTRAIT else 1.2)), FadeIn(lab, shift=LEFT * 0.15), run_time=0.8,
                  rate_func=linear)
        self.play(FadeOut(ph), run_time=max(FPS, min(0.4, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail
    def drop_tag_if_outside(self):
        if getattr(self, "answer_tag", None) is not None:
            box = self.opts[self.answer_k][0]
            t = self.answer_tag
            if not (t.get_top()[1] <= box.get_top()[1] + 0.01 and t.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(t), run_time=0.2)

    def beat_why_ab(self, c):
        o = self.opts
        self.drop_tag_if_outside()
        chip_a = self.row_chip(0, [mt(r"E\downarrow", 34, C_EMI), am("high → low = emit", 24, color=INK)],
                               color=C_BAD, cover=0.55)
        chip_b = self.row_chip(1, [ladder_icon(C_E), am("allowed levels አሉ", 24, color=INK)], color=C_BAD, cover=0.55)
        c.until(self.at(c, "ኤ፣", early=0.15))
        self.sfx("pop", -12)
        self.play(o[0].animate.set_opacity(0.6), FadeIn(chip_a, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ቢ፣", early=0.2))
        self.sfx("pop", -12)
        self.play(o[1].animate.set_opacity(0.6), FadeIn(chip_b, shift=LEFT * 0.2), run_time=0.45)
        self.play(Circumscribe(chip_b[1][0], color=C_E), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    def beat_why_c(self, c):
        o = self.opts
        chip_c = self.row_chip(2, [orbit_icon(False, C_EMI, 0.8), am("ትልቅ → ትንሽ r = emission", 24, color=INK)],
                               color=C_BAD, cover=0.55)
        c.until(self.at(c, "ሲ ደግሞ", early=0.15))
        self.sfx("pop", -12)
        self.play(o[2].animate.set_opacity(0.6), FadeIn(chip_c, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ኢሚሽን", early=0.3))
        self.play(Circumscribe(chip_c[1][0], color=C_EMI), run_time=0.7)
        c.until(self.at(c, "ተቃራኒ", early=0.3))
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        r1 = VGroup(orbit_icon(True, C_ABS, 1.1), am("ወደ ውጪ (r ↑)", 36, weight=BOLD), mt(r"\rightarrow", 46),
                    lat("absorb", 40, weight=BOLD, color=C_ABS)).arrange(RIGHT, buff=0.25)
        r2 = VGroup(orbit_icon(False, C_EMI, 1.1), am("ወደ ውስጥ (r ↓)", 36, weight=BOLD), mt(r"\rightarrow", 46),
                    lat("emit", 40, weight=BOLD, color=C_EMI)).arrange(RIGHT, buff=0.25)
        return [r1, r2]


VERDICT = {"A": False, "B": False, "C": False, "D": True}


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("absorb", "lower", "higher"))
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
        with self.cue("bohr") as c:
            self.beat_bohr(c)
        with self.cue("radius") as c:
            self.beat_radius(c)
        with self.cue("energy") as c:
            self.beat_energy(c)
        with self.cue("absorb") as c:
            self.beat_absorb(c)
        with self.cue("emit") as c:
            self.beat_emit(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why_ab") as c:
            self.beat_why_ab(c)
        with self.cue("why_c") as c:
            self.beat_why_c(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ትልቅ radius = ከፍተኛ energy",
                                "ወደ ውጪ ለመዝለል energy ይወሰዳል",
                                "መልሱ D"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "5s orbital · quantum numbers")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("absorb", "lower", "higher"))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            boxes = self.trap_boxes()
            self.play(Create(boxes), Create(self.mirror_arrow()), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("radius") as c:
            self.beat_radius(c, tt=True)
        with self.cue("absorb") as c:
            self.beat_absorb(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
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
