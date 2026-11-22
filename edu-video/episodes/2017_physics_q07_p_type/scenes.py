"""2017 E.C. Physics · Question 7 — doping a pure semiconductor with a group III element makes it P-type (answer A).

Physics: silicon (group IV) has 4 valence electrons and makes 4 covalent bonds, one with each neighbour (2 electrons
per bond). A group III atom (boron) has only 3 valence electrons: it completes 3 bonds and leaves one bond an
electron short — a HOLE, which behaves as a positive carrier. A neighbouring bond electron hops into the hole, so
the hole moves the opposite way; under a voltage the holes drift toward the − side and carry the current.
Holes are the majority carriers → P-type (P = positive); boron "accepts" an electron → acceptor (B⁻ ion).
Group V (phosphorus, 5 electrons) leaves a 5th electron free → N-type, donor (options B and D describe that).
"Intrinsic" = pure / undoped; any doping makes the crystal extrinsic (option C fails).

What the animation shows:
    * a 2-D silicon lattice: grey Si atoms, bond lines, two cyan electron dots on every bond (one from each atom).
    * one Si swapped for a pink boron atom: only three electrons arrive; the fourth bond gets an orange open
      circle — the hole. Live readouts: holes 0 → 1, free electrons stay 0 (kills option B).
    * hopping: a neighbour electron jumps into the hole, the hole jumps the other way (twice); B becomes B⁻.
    * a crystal slab between + and − plates: holes drift toward −, a live current readout rises (example value).
    * majority/minority bars (holes ≫ free electrons) → P-type, "P = Positive", boron = acceptor.
    * contrast panel: phosphorus (blue, group V) with a 5th electron wandering free → N-type, donor (B/D trap).
    * intrinsic (pure) vs extrinsic (doped) lattices (C fails).
Colour code: electrons → cyan · holes → orange · Si → slate · boron (group III) → pink · phosphorus (group V) → blue ·
trap highlight → yellow · wrong → red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_E = "#22D3EE"       # electrons            -> cyan
C_H = "#FB923C"       # holes                -> orange
C_SI = "#475569"      # silicon atom fill    -> slate
C_SI_S = "#94A3B8"
C_BOR = "#F472B6"     # boron (group III)    -> pink
C_PH = "#60A5FA"      # phosphorus (group V) -> blue
C_BOND = "#3B4658"
C_SLAB = "#111827"

_vs.SUB_COLOURS += [(r"free electrons?|electrons?|e⁻", C_E),
                    (r"holes?\b", C_H),
                    (r"boron|group III", C_BOR),
                    (r"phosphorus|group V\b", C_PH)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def make_atom(sym, color, r, stroke=None, dashed=False):
    circ = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=stroke or C_SI_S, stroke_width=3)
    if dashed:
        circ = VGroup(Circle(radius=r, fill_color=BG, fill_opacity=1, stroke_width=0),
                      DashedVMobject(Circle(radius=r, stroke_color=stroke or WHITE, stroke_width=4), num_dashes=14))
    t = lat(sym, r * 90, weight=BOLD, color=INK)
    if t.width > 1.5 * r:
        t.scale_to_fit_width(1.5 * r)
    return VGroup(circ, t.move_to(circ)).set_z_index(3)


def e_dot(r=0.07):
    return Dot(radius=r, color=C_E).set_z_index(5)


def hole_ring(r=0.085):
    return Circle(radius=r, stroke_color=C_H, stroke_width=4, fill_color=BG, fill_opacity=1).set_z_index(6)


class Lattice:
    """rows × cols silicon atoms on a square grid, bonds to the 4 neighbours (stubs at the edges lead to atoms
    out of view), two electron slots per bond: slot 0 nearer the bond's first atom, slot 1 nearer the second."""

    def __init__(self, rows=3, cols=5, d=1.2, center=ORIGIN, stub=0.7):
        self.rows, self.cols, self.d = rows, cols, d
        self.c = np.array(center, dtype=float)
        self.r = 0.27 * d
        self.atoms = {(i, j): make_atom("Si", C_SI, self.r).move_to(self.pos(i, j))
                      for i in range(rows) for j in range(cols)}
        self.bonds, self.e = {}, {}
        for i in range(-1, rows + 1):
            for j in range(-1, cols + 1):
                for di, dj in ((0, 1), (1, 0)):
                    a, b = (i, j), (i + di, j + dj)
                    if not (self.real(a) or self.real(b)):
                        continue
                    pa, pb = self.pos(*a), self.pos(*b)
                    if not self.real(a):
                        pa = pb + (pa - pb) * stub
                    if not self.real(b):
                        pb = pa + (pb - pa) * stub
                    key = (a, b)
                    self.bonds[key] = Line(pa, pb, stroke_color=C_BOND, stroke_width=5).set_z_index(1)
                    for side in (0, 1):
                        self.e[(key, side)] = e_dot(0.055 * d + 0.0).move_to(self.slot(key, side))

    def real(self, a):
        return 0 <= a[0] < self.rows and 0 <= a[1] < self.cols

    def pos(self, i, j):
        return self.c + self.d * np.array([j - (self.cols - 1) / 2, (self.rows - 1) / 2 - i, 0])

    def slot(self, key, side):
        a, b = key
        pa, pb = self.pos(*a), self.pos(*b)
        u = (pb - pa) / np.linalg.norm(pb - pa)
        mid = (pa + pb) / 2
        return mid + (-1 if side == 0 else 1) * 0.15 * self.d * u

    def own(self, a):
        """the bond slots holding atom a's own valence electrons."""
        out = []
        for key in self.bonds:
            if key[0] == a:
                out.append((key, 0))
            elif key[1] == a:
                out.append((key, 1))
        return out

    def body(self):
        return VGroup(VGroup(*self.bonds.values()), VGroup(*self.atoms.values()))

    def electrons(self, skip=()):
        return VGroup(*[d for k, d in self.e.items() if k not in skip])


class Slab:
    """a doped crystal between + (left) and − (right) plates with a battery; holes drift right when E > 0."""

    def __init__(self, w, h, center, n_holes=12, n_ions=10, seed=4):
        self.w, self.h = w, h
        c = self.c = np.array(center, dtype=float)
        self.rect = RoundedRectangle(corner_radius=0.15, width=w, height=h, fill_color=C_SLAB, fill_opacity=1,
                                     stroke_color=C_SI_S, stroke_width=3).move_to(c).set_z_index(0)
        pl = dict(width=0.16, height=h + 0.3, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0)
        self.lp = Rectangle(**pl).next_to(self.rect, LEFT, buff=0.05).set_z_index(1)
        self.rp = Rectangle(**pl).next_to(self.rect, RIGHT, buff=0.05).set_z_index(1)
        self.lps = lat("+", 64, weight=BOLD, color="#F87171").next_to(self.lp, DOWN, buff=0.08)
        self.rps = lat("−", 64, weight=BOLD, color="#93C5FD").next_to(self.rp, DOWN, buff=0.08)
        ytop = self.lp.get_top()[1] + 0.45
        xl, xr = self.lp.get_x(), self.rp.get_x()
        xm = (xl + xr) / 2
        wire = VGroup(Line(self.lp.get_top(), [xl, ytop, 0]), Line([xl, ytop, 0], [xm - 0.14, ytop, 0]),
                      Line([xm + 0.14, ytop, 0], [xr, ytop, 0]), Line([xr, ytop, 0], self.rp.get_top()))
        wire.set_stroke(DIM, 4)
        batt = VGroup(Line([xm - 0.14, ytop - 0.32, 0], [xm - 0.14, ytop + 0.32, 0], stroke_width=6),
                      Line([xm + 0.14, ytop - 0.17, 0], [xm + 0.14, ytop + 0.17, 0], stroke_width=9)).set_color(INK)
        self.circuit = VGroup(wire, batt)
        rng = np.random.default_rng(seed)
        self.x0, self.x1 = c[0] - w / 2 + 0.25, c[0] + w / 2 - 0.25
        y0, y1 = c[1] - h / 2 + 0.25, c[1] + h / 2 - 0.25
        self.ions = VGroup()
        cols = (n_ions + 1) // 2
        for k in range(n_ions):
            x = self.x0 + (k % cols + 0.5) * (self.x1 - self.x0) / cols + rng.uniform(-0.15, 0.15)
            y = (y0 + (y1 - y0) * 0.28 if k < cols else y0 + (y1 - y0) * 0.75) + rng.uniform(-0.12, 0.12)
            dot = Circle(radius=0.17, fill_color=C_BOR, fill_opacity=1, stroke_width=0)
            m = lat("−", 26, weight=BOLD, color=BG).move_to(dot)
            self.ions.add(VGroup(dot, m).move_to([x, y, 0]))
        self.ions.set_z_index(2)
        self.holes = VGroup()
        for k in range(n_holes):
            hring = hole_ring(0.14)
            hring.bx = rng.uniform(self.x0, self.x1)
            hring.by = rng.uniform(y0, y1)
            hring.ph = rng.uniform(0, TAU)
            hring.tt, hring.acc = 0.0, 0.0
            self.holes.add(hring.move_to([hring.bx, hring.by, 0]))
        self.E = ValueTracker(0.0)
        slab = self

        class _I:      # derived tracker for readout(): current grows with the applied field (example numbers)
            @staticmethod
            def get_value():
                return 4.0 * slab.E.get_value()
        self.trI = _I

    def static(self):
        return VGroup(self.rect, self.lp, self.rp, self.lps, self.rps, self.circuit, self.ions)

    def start(self):
        span = self.x1 - self.x0
        for hring in self.holes:
            def upd(m, dt):
                m.tt += dt
                m.acc += 1.1 * self.E.get_value() * dt
                x = m.bx + m.acc
                while x > self.x1:
                    m.acc -= span
                    x -= span
                m.move_to([x + 0.05 * np.cos(2.1 * m.tt + m.ph), m.by + 0.07 * np.sin(2.9 * m.tt + m.ph), 0])
            hring.add_updater(upd)


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def regroup(self, g):
        """make g one top-level group (its parts were added one by one by LaggedStart / Transform)."""
        self.remove(*g.get_family())
        self.add(g)
        return g

    # ------------------------------------------------------------------ hook: P-type or N-type?
    def beat_hook(self, c):
        if PORTRAIT:
            lt = Lattice(3, 3, 1.5, [L["cx"], 2.75, 0])
        else:
            lt = Lattice(3, 3, 1.6, [-3.3, 0.25, 0])
        ctr = (1, 1)
        own = [lt.e[k] for k in lt.own(ctr)]
        self.play(FadeIn(lt.body()), FadeIn(lt.electrons()), run_time=c.t(0.1))
        III = make_atom("III", BG, lt.r, stroke=WHITE, dashed=True).move_to(lt.pos(*ctr))
        c.until(self.at(c, "የቡድን", early=0.3))
        self.sfx("whoosh", -12)
        self.play(FadeOut(lt.atoms[ctr]), *[FadeOut(o) for o in own], run_time=0.3)
        self.play(FadeIn(III, shift=DOWN * 1.2), run_time=0.45)
        q = lat("?", 56, weight=BOLD, color=WHITE).move_to(lt.pos(0.5, 1.5)).set_z_index(6)
        self.play(FadeIn(q, scale=0.5), run_time=0.25)
        # two equal, uncoloured candidates
        icon_h = Circle(radius=0.16, stroke_color=WHITE, stroke_width=5)
        icon_e = Dot(radius=0.16, color=WHITE)
        p_lab = VGroup(lat("P-type", 60, weight=BOLD), icon_h).arrange(RIGHT, buff=0.25)
        n_lab = VGroup(lat("N-type", 60, weight=BOLD), icon_e).arrange(RIGHT, buff=0.25)
        vs = am("ወይስ", 44, weight=BOLD, color=DIM)
        qm = lat("?", 80, weight=BOLD)
        title = VGroup(p_lab, vs, n_lab, qm).arrange(DOWN, buff=0.3)
        if PORTRAIT:
            title = VGroup(VGroup(p_lab, vs, n_lab).arrange(DOWN, buff=0.25), qm).arrange(RIGHT, buff=0.4)
            title.move_to([L["cx"], -1.15, 0])
        else:
            title.move_to([3.4, 0.2, 0])
        c.until(self.at(c, "ፒ ታይፕ", early=0.2))
        self.sfx("pop", -10)
        self.play(FadeIn(p_lab, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ወይስ", early=0.1))
        self.sfx("pop", -10)
        self.play(FadeIn(vs), FadeIn(n_lab, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(qm, scale=0.5), Wiggle(p_lab, scale_value=1.05), Wiggle(n_lab, scale_value=1.05),
                  run_time=max(1 / 30, min(0.9, c.left(0.7))))
        self.wait(max(1 / 30, c.left(0.5)))
        keep = VGroup(VGroup(*lt.bonds.values()), *[a for k, a in lt.atoms.items() if k != ctr],
                      lt.electrons(skip=tuple(lt.own(ctr))), III, q, title)
        self.hook = self.regroup(keep)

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

    def hl_stem(self, c):
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        self.play(Create(boxes), run_time=0.4)
        self.play(Wiggle(boxes), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.play(FadeOut(boxes), run_time=0.2)

    def beat_trap(self, c):
        o = self.opts
        o[3][0].set_stroke(DIM, width=2.5)
        self.play(*[o[j].animate.set_opacity(0.4) for j in (0, 2)],
                  *[o[j][0].animate.set_stroke(C_ACC, width=5) for j in (1, 3)], run_time=c.t(0.08))
        chips = VGroup()
        for i in (1, 3):
            chips.add(self.row_chip(i, [lat("+", 30, weight=BOLD, color=C_ACC), e_dot(0.09), lat("?", 30, weight=BOLD,
                                                                                             color=C_ACC)],
                                    color=C_ACC))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(ch, shift=LEFT * 0.2) for ch in chips], lag_ratio=0.4), run_time=c.t(0.18))
        self.regroup(chips)
        c.until(self.at(c, "ስለዚህ", early=0.2))
        self.play(*[Wiggle(o[j][1]) for j in (1, 3)], run_time=max(1 / 30, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ lab 1: pure silicon
    def lat_geom(self):
        if PORTRAIT:
            return Lattice(3, 3, 1.65, [L["cx"], 2.3, 0])
        return Lattice(3, 5, 1.45, [-2.3, 0.45, 0])

    def panel_x(self):
        return 4.45

    def beat_lattice(self, c):
        lt = self.LT = self.lat_geom()
        ctr = self.ctr = (1, lt.cols // 2)
        self.play(LaggedStart(*[FadeIn(a, scale=0.6) for a in lt.atoms.values()], lag_ratio=0.06),
                  run_time=c.t(0.14))
        self.play(*[Create(b) for b in lt.bonds.values()], run_time=c.t(0.08))
        self.regroup(VGroup(*lt.atoms.values()))
        # the centre atom's own four electrons first
        c.until(self.at(c, "እያንዳንዱ", early=0.2))
        own = [lt.e[k] for k in lt.own(ctr)]
        self.sfx("pop", -12)
        self.play(Indicate(lt.atoms[ctr], color=WHITE, scale_factor=1.15), *[FadeIn(o, scale=0.3) for o in own],
                  run_time=c.t(0.1))
        card = VGroup(make_atom("Si", C_SI, 0.42), VGroup(lat("group IV", 36, weight=BOLD, color=C_SI_S),
                                                          VGroup(lat("4", 40, weight=BOLD, color=C_E),
                                                                 *[e_dot(0.1) for _ in range(4)]).arrange(RIGHT, buff=0.12)
                                                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)).arrange(RIGHT, buff=0.3)
        card.move_to([self.panel_x(), 2.2, 0])
        self.play(FadeIn(card, shift=LEFT * 0.2), run_time=c.t(0.07))
        c.until(self.at(c, "ከጎረቤቶቹ", early=0.2))
        rest = [d for k, d in lt.e.items() if k not in lt.own(ctr)]
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in rest], lag_ratio=0.02), run_time=c.t(0.14))
        self.regroup(VGroup(*lt.e.values()))
        bonds4 = VGroup(*[lt.bonds[k] for k, _ in lt.own(ctr)])
        ok = VGroup(lat("4 bonds", 40, weight=BOLD), check_mark(r=0.24)).arrange(RIGHT, buff=0.2)
        ok.next_to(card, DOWN, buff=0.35).align_to(card, LEFT)
        self.play(bonds4.animate.set_stroke(WHITE, 7), FadeIn(ok, shift=UP * 0.2), run_time=0.5)
        self.play(bonds4.animate.set_stroke(C_BOND, 5), run_time=max(1 / 30, min(0.5, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.si_card, self.si_ok = card, ok

    # ------------------------------------------------------------------ lab 2: boron in, hole appears
    def readouts(self):
        self.trH, self.trF = ValueTracker(0), ValueTracker(0)
        rows = []
        for name, tr, col in (("holes =", self.trH, C_H), ("free e⁻ =", self.trF, C_E)):
            num = self.readout("", tr, "", decimals=0, color=col, size=54)
            rows.append(VGroup(lat(name, 38, weight=BOLD, color=col), num).arrange(RIGHT, buff=0.2))
        g = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        g.move_to([self.panel_x(), -1.2, 0])
        return rows[0], rows[1]

    def beat_boron(self, c, tt=False):
        lt, ctr = self.LT, self.ctr
        own = lt.own(ctr)
        B = make_atom("B", C_BOR, lt.r, stroke=WHITE).move_to(lt.pos(*ctr))
        if not tt:
            self.ros = self.readouts()
            self.frozen(VGroup(*self.ros), FadeIn(self.ros[0]), FadeIn(self.ros[1]), run_time=c.t(0.06))
        self.sfx("whoosh", -12)
        self.play(FadeOut(lt.atoms[ctr]), *[FadeOut(lt.e[k]) for k in own], run_time=c.t(0.07))
        self.play(FadeIn(B, shift=DOWN * 0.8), run_time=c.t(0.07))
        self.B = B
        card = VGroup(make_atom("B", C_BOR, 0.42, stroke=WHITE),
                      VGroup(lat("group III", 36, weight=BOLD, color=C_BOR),
                             VGroup(lat("3", 40, weight=BOLD, color=C_E), *[e_dot(0.1) for _ in range(3)]
                                    ).arrange(RIGHT, buff=0.12)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                      ).arrange(RIGHT, buff=0.3)
        if not tt:
            card.move_to(self.si_card).align_to(self.si_card, LEFT)
            c.until(self.at(c, "ቦሮን የቡድን", early=0.2))
            self.play(FadeOut(self.si_ok), FadeOut(self.si_card, shift=UP * 0.3), FadeIn(card, shift=UP * 0.3),
                      run_time=c.t(0.1))
        else:
            card.move_to([L["cx"], -1.3, 0])
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.4)
        self.b_card = card
        # three electrons only: they fly out of B into three of its four bonds
        right_key = ((ctr[0], ctr[1]), (ctr[0], ctr[1] + 1))
        self.missing = (right_key, 0)
        three = [k for k in own if k != self.missing]
        if not tt:
            c.until(self.at(c, "ሶስት ኤሌክትሮኖች", early=0.2))
        else:
            c.until(self.at(c, "ሶስት", early=0.2))
        new = VGroup(*[e_dot(lt.e[k].radius).move_to(B) for k in three])
        self.sfx("pop", -12)
        self.play(*[d.animate.move_to(lt.slot(*k)) for d, k in zip(new, three)], run_time=c.t(0.12) if not tt else 0.6)
        for d, k in zip(new, three):
            lt.e[k] = d
        self.regroup(new)
        if not tt:
            self.wait(max(1 / 30, c.left(0.5)))

    def beat_hole(self, c, tt=False):
        lt = self.LT
        key, side = self.missing
        if not tt:
            self.play(*[lt.bonds[k].animate.set_stroke(WHITE, 7) for k, _ in lt.own(self.ctr) if (k, _) != self.missing],
                      run_time=c.t(0.08))
            self.play(*[lt.bonds[k].animate.set_stroke(C_BOND, 5) for k, _ in lt.own(self.ctr)], run_time=c.t(0.05))
            c.until(self.at(c, "አራተኛው", early=0.2))
        bond = lt.bonds[key]
        self.play(bond.animate.set_stroke(C_H, 7), run_time=0.35)
        c.until(self.at(c, "ሆል", early=0.4) if not tt else self.at(c, "የጎደለው", early=0.2))
        h = self.hole = hole_ring(0.1 if not PORTRAIT else 0.11).move_to(lt.slot(key, side))
        lab = VGroup(lat("hole", 30, weight=BOLD, color=C_H), lat("(+)", 30, weight=BOLD, color=C_H)
                     ).arrange(RIGHT, buff=0.08)
        lab.next_to(h, UP, buff=0.55).set_z_index(8)
        ptr = Arrow(lab.get_bottom(), h.get_top(), buff=0.06, color=C_H, stroke_width=4,
                    max_tip_length_to_length_ratio=0.3).set_z_index(8)
        plate = BackgroundRectangle(lab, color=BG, fill_opacity=0.85, buff=0.06).set_z_index(7)
        self.sfx("ding", -10)
        anims = [GrowFromCenter(h), FadeIn(plate), FadeIn(lab, shift=DOWN * 0.15), GrowArrow(ptr)]
        if not tt:
            anims.append(self.trH.animate.set_value(1))
        self.play(*anims, run_time=0.6)
        self.play(bond.animate.set_stroke(C_BOND, 5), Flash(h, color=C_H, line_length=0.18, flash_radius=0.22),
                  run_time=max(1 / 30, min(0.6, c.left(0.5))))
        if not tt:
            self.play(Circumscribe(self.ros[1], color=C_E), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.hole_lab = VGroup(plate, lab, ptr)

    # ------------------------------------------------------------------ lab 3: the hole moves
    def beat_hop(self, c):
        lt, ctr = self.LT, self.ctr
        self.play(FadeOut(self.hole_lab), run_time=c.t(0.04))
        hops = [((ctr[0], ctr[1] + 1), (ctr[0], ctr[1] + 2)), ((ctr[0], ctr[1] + 2), (ctr[0], ctr[1] + 3))]
        bminus = lat("−", 34, weight=BOLD, color=C_BOR).next_to(self.B, UR, buff=-0.02).set_z_index(6)
        for n, key in enumerate(hops):
            if n == 0:
                c.until(self.at(c, "ወደ ሆሉ", early=0.3))
            e = lt.e[(key, 0)]
            src, dst = e.get_center(), self.hole.get_center()
            self.sfx("pop", -12)
            anims = [e.animate(path_arc=-0.9).move_to(dst), self.hole.animate(path_arc=-0.9).move_to(src)]
            if n == 0:
                anims.append(FadeIn(bminus, scale=0.5))
            self.play(*anims, run_time=c.t(0.13))
            self.wait(0.15)
        y = lt.pos(*ctr)[1]
        x0, x1 = lt.pos(ctr[0], ctr[1])[0], lt.pos(ctr[0], ctr[1] + 2)[0] + 0.3
        ea = Arrow([x1, y + 0.42 * lt.d, 0], [x0, y + 0.42 * lt.d, 0], buff=0, color=C_E, stroke_width=6,
                   max_tip_length_to_length_ratio=0.12).set_z_index(8)
        ha = Arrow([x0, y - 0.42 * lt.d, 0], [x1, y - 0.42 * lt.d, 0], buff=0, color=C_H, stroke_width=6,
                   max_tip_length_to_length_ratio=0.12).set_z_index(8)
        el = VGroup(e_dot(0.08), lat("e⁻", 26, weight=BOLD, color=C_E)).arrange(RIGHT, buff=0.08)
        el.next_to(ea, UP, buff=0.04).set_z_index(8)
        hl = VGroup(hole_ring(0.08), lat("hole", 26, weight=BOLD, color=C_H)).arrange(RIGHT, buff=0.08)
        hl.next_to(ha, DOWN, buff=0.04).set_z_index(8)
        pl = VGroup(*[BackgroundRectangle(m, color=BG, fill_opacity=0.85, buff=0.04).set_z_index(7) for m in (el, hl)])
        c.until(self.at(c, "ሆሉ ደግሞ", early=0.3))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(ea), FadeIn(pl[0]), FadeIn(el), run_time=0.45)
        self.play(GrowArrow(ha), FadeIn(pl[1]), FadeIn(hl), run_time=0.45)
        self.play(Indicate(self.hole, color=WHITE, scale_factor=1.6), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ lab 4: holes drift → current
    def slab_geom(self):
        if PORTRAIT:
            return Slab(5.9, 2.6, [L["cx"], 3.1, 0], n_holes=12, n_ions=8)
        return Slab(6.6, 3.2, [-2.9, 0.5, 0], n_holes=14)

    def drift_arrows(self, s):
        y = s.lps.get_bottom()[1] - 0.25
        xa, xb = s.rect.get_left()[0] + 0.6, s.rect.get_right()[0] - 0.6
        ha = Arrow([xa, y, 0], [xb, y, 0], buff=0, color=C_H, stroke_width=7, max_tip_length_to_length_ratio=0.06)
        hl = VGroup(hole_ring(0.11), lat("holes → −", 34, weight=BOLD, color=C_H)).arrange(RIGHT, buff=0.1)
        hl.next_to(ha, DOWN, buff=0.06)
        return VGroup(ha, hl)

    def beat_drift(self, c, tt=False):
        s = self.S = self.slab_geom()
        self.play(FadeIn(s.static()), run_time=c.t(0.08))
        self.play(LaggedStart(*[GrowFromCenter(h) for h in s.holes], lag_ratio=0.05), run_time=c.t(0.08))
        self.regroup(s.holes)
        s.start()
        ri = self.readout("I", s.trI, "mA", decimals=1, color=INK, size=58)
        ex = am("ምሳሌ", 30, color=DIM)
        if PORTRAIT:
            VGroup(ri, ex).arrange(RIGHT, buff=0.3).move_to([L["cx"], -0.1, 0])
        else:
            VGroup(ex, ri).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([4.4, 2.2, 0])
        self.frozen(ri, FadeIn(ri), FadeIn(ex), run_time=0.4)
        arr = self.drift_arrows(s)
        c.until(self.at(c, "ሆሎቹ", early=0.2))
        self.sfx("whoosh", -12)
        self.play(s.E.animate.set_value(1.0), GrowArrow(arr[0]), FadeIn(arr[1]), run_time=c.t(0.2 if not tt else 0.15),
                  rate_func=smooth)
        self.play(Circumscribe(ri, color=WHITE), run_time=0.7)
        self.ri, self.ex, self.arr = ri, ex, arr
        if not tt:
            self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ P-type: majority carriers
    def beat_ptype(self, c):
        self.play(FadeOut(self.ri), FadeOut(self.ex), run_time=c.t(0.04))
        base = -1.0
        bh = Rectangle(width=0.8, height=2.5, fill_color=C_H, fill_opacity=0.9, stroke_width=0)
        be = Rectangle(width=0.8, height=0.2, fill_color=C_E, fill_opacity=0.9, stroke_width=0)
        bh.move_to([2.0, base, 0], aligned_edge=DOWN)
        be.move_to([3.1, base, 0], aligned_edge=DOWN)
        axis = Line([1.4, base, 0], [3.7, base, 0], color=DIM, stroke_width=3)
        lh = VGroup(hole_ring(0.11), lat("holes", 30, weight=BOLD, color=C_H)).arrange(DOWN, buff=0.08).next_to(bh, DOWN, buff=0.12)
        le = VGroup(e_dot(0.1), lat("e⁻", 30, weight=BOLD, color=C_E)).arrange(DOWN, buff=0.08).next_to(be, DOWN, buff=0.12)
        le.align_to(lh, UP)
        self.play(Create(axis), GrowFromEdge(bh, DOWN), GrowFromEdge(be, DOWN), FadeIn(lh), FadeIn(le),
                  run_time=c.t(0.14))
        maj = am("ብዙ", 34, weight=BOLD, color=C_H).next_to(bh, UP, buff=0.1)
        mn = am("ጥቂት", 28, weight=BOLD, color=C_E).next_to(be, UP, buff=0.1)
        self.play(FadeIn(maj, shift=DOWN * 0.1), FadeIn(mn, shift=DOWN * 0.1), run_time=0.35)
        c.until(self.at(c, "ሆል ፖዘቲቭ", early=0.2))
        pt = lat("P-type", 76, weight=BOLD, color=INK)
        pp = VGroup(lat("P", 54, weight=BOLD, color=C_H), lat("= Positive", 40, weight=BOLD, color=INK)).arrange(RIGHT, buff=0.12)
        col = VGroup(pt, pp).arrange(DOWN, buff=0.2).move_to([5.45, 1.4, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(pt, scale=0.8), run_time=0.45)
        self.play(FadeIn(pp, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ቦሮንም", early=0.2))
        acc = VGroup(make_atom("B", C_BOR, 0.34, stroke=WHITE), lat("acceptor", 40, weight=BOLD, color=C_BOR)
                     ).arrange(RIGHT, buff=0.2).next_to(col, DOWN, buff=0.7)
        self.sfx("pop", -10)
        self.play(FadeIn(acc, shift=UP * 0.2), Indicate(self.S.ions, color=WHITE, scale_factor=1.15),
                  run_time=max(1 / 30, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ contrast: group V → N-type
    def mini(self, x, dopant):
        """3×3 panel with a dopant in the centre: 'B' leaves a hole in its right bond, 'P' keeps all 4 bonds."""
        lt = Lattice(3, 3, 1.2, [x, 0.55, 0])
        ctr = (1, 1)
        miss = (((1, 1), (1, 2)), 0)
        extra = VGroup()
        if dopant == "B":
            lt.atoms[ctr] = make_atom("B", C_BOR, lt.r, stroke=WHITE).move_to(lt.pos(*ctr))
            els = lt.electrons(skip=(miss,))
            extra.add(hole_ring(0.1).move_to(lt.slot(*miss)))
        elif dopant == "P":
            lt.atoms[ctr] = make_atom("P", C_PH, lt.r, stroke=WHITE).move_to(lt.pos(*ctr))
            els = lt.electrons()
        else:
            els = lt.electrons()
        lt.els, lt.extra = els, extra
        return lt

    def head(self, sym, col, grp, role=None):
        parts = [lat(sym, 38, weight=BOLD, color=col), lat(grp, 32, weight=BOLD, color=col)]
        if role:
            parts += [lat("·", 32, weight=BOLD, color=DIM), lat(role, 32, weight=BOLD, color=col)]
        return VGroup(*parts).arrange(RIGHT, buff=0.15)

    def beat_ntype(self, c):
        self.clear(c.t(0.05))
        lp, ln = self.mini(-3.6, "B"), self.mini(3.4, "P")
        head_l = self.head("B", C_BOR, "group III").next_to(lp.body(), UP, buff=0.15)
        foot_l = VGroup(hole_ring(0.11), lat("hole → P-type", 36, weight=BOLD, color=C_H)).arrange(RIGHT, buff=0.12)
        foot_l.next_to(lp.body(), DOWN, buff=0.15)
        self.play(FadeIn(lp.body()), FadeIn(lp.els), FadeIn(lp.extra), FadeIn(head_l), FadeIn(foot_l), run_time=c.t(0.08))
        div = DashedLine([-0.1, 3.0, 0], [-0.1, -2.0, 0], color=DIM, stroke_width=3)
        head_r = self.head("P", C_PH, "group V").next_to(ln.body(), UP, buff=0.15)
        c.until(self.at(c, "ፎስፈረስ", early=0.3))
        self.sfx("whoosh", -12)
        self.play(Create(div), FadeIn(ln.body()), FadeIn(ln.els), FadeIn(head_r), run_time=c.t(0.12))
        c.until(self.at(c, "አምስት ኤሌክትሮኖች", early=0.2))
        Pm = ln.atoms[(1, 1)]
        dot = e_dot(0.09)
        halo = Circle(radius=0.2, stroke_color=C_E, stroke_width=3, stroke_opacity=0.7)
        fifth = VGroup(halo, dot).move_to(Pm.get_center() + UR * 0.3).set_z_index(9)
        self.sfx("pop", -10)
        self.play(FadeIn(fifth, scale=0.3), Indicate(Pm, color=WHITE, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "አምስተኛው", early=0.2))
        # it leaves the atom and wanders through the crystal, cell to cell (between the atoms)
        pts = [fifth.get_center()] + [ln.pos(i, j) for i, j in ((0.5, 1.5), (1.5, 1.5), (1.5, 0.5), (0.5, 0.5),
                                                                 (0.5, 1.5), (1.5, 1.5))]
        path = VMobject().set_points_smoothly(pts)
        tag = VGroup(lat("free", 34, weight=BOLD, color=C_E), lat("e⁻", 34, weight=BOLD, color=C_E)).arrange(RIGHT, buff=0.1)
        tag.next_to(ln.body(), DOWN, buff=0.15)
        self.sfx("whoosh", -14)
        self.play(MoveAlongPath(fifth, path), FadeIn(tag), run_time=max(1 / 30, min(3.0, c.left(0.8))),
                  rate_func=linear)
        self.wait(max(1 / 30, c.left(0.5)))
        self.np = dict(lp=lp, ln=ln, fifth=fifth, tag=tag, head_l=head_l, head_r=head_r)

    def beat_ntype2(self, c):
        d = self.np
        fifth, tag = d["fifth"], d["tag"]
        foot = VGroup(e_dot(0.1), lat("free e⁻ → N-type", 36, weight=BOLD, color=C_E)).arrange(RIGHT, buff=0.12)
        foot.move_to(tag)
        self.play(ReplacementTransform(tag, foot), fifth.animate.move_to(d["ln"].pos(0.5, 0.5)), run_time=c.t(0.12))
        hl2 = self.head("B", C_BOR, "group III", "acceptor").move_to(d["head_l"])
        hr2 = self.head("P", C_PH, "group V", "donor").move_to(d["head_r"])
        c.until(self.at(c, "ዶነር", early=0.3))
        self.sfx("pop", -10)
        self.play(ReplacementTransform(d["head_r"], hr2), ReplacementTransform(d["head_l"], hl2), run_time=0.5)
        c.until(self.at(c, "ቢና ዲ", early=0.2))
        tags = VGroup(*[self.badge(t, color=C_ACC, size=28) for t in ("B", "D")]).arrange(RIGHT, buff=0.2)
        tags.next_to(foot, DOWN, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(tags, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(foot, color=C_ACC), Wiggle(tags), run_time=max(1 / 30, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ intrinsic vs extrinsic (kills C)
    def beat_intrinsic(self, c):
        self.clear(c.t(0.05))
        la, lb = self.mini(-3.6, None), self.mini(3.4, "B")
        ha = VGroup(lat("intrinsic", 42, weight=BOLD), am("= ንጹህ", 34, weight=BOLD, color=DIM)).arrange(RIGHT, buff=0.15)
        ha.next_to(la.body(), DOWN, buff=0.15)
        hb = VGroup(lat("extrinsic", 42, weight=BOLD), am("= doped", 34, weight=BOLD, color=DIM)).arrange(RIGHT, buff=0.15)
        hb.next_to(lb.body(), DOWN, buff=0.15)
        self.play(FadeIn(la.body()), FadeIn(la.els), run_time=c.t(0.1))
        self.play(FadeIn(ha, shift=UP * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "ዶፕ ሲደረግ", early=0.3))
        arrow = Arrow([-1.2, 0.55, 0], [1.0, 0.55, 0], buff=0, color=INK, stroke_width=8)
        al = VGroup(lat("+", 40, weight=BOLD), lat("B", 38, weight=BOLD, color=C_BOR)).arrange(RIGHT, buff=0.08)
        al.next_to(arrow, UP, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arrow), FadeIn(al), run_time=0.45)
        self.play(FadeIn(lb.body()), FadeIn(lb.els), GrowFromCenter(lb.extra), run_time=c.t(0.1))
        self.sfx("ding", -10)
        self.play(FadeIn(hb, shift=UP * 0.2), run_time=0.45)
        no = VGroup(self.badge("C", color=C_ACC, size=26), mtx(r"\neq", C_BAD, 50),
                    lat("intrinsic", 34, weight=BOLD, color=C_BAD)).arrange(RIGHT, buff=0.15)
        no.next_to(arrow, DOWN, buff=0.35)
        self.play(FadeIn(no, shift=UP * 0.2), run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self):
        def row(grp, gcol, sym, word, typ):
            return VGroup(lat(grp, 34, weight=BOLD, color=gcol), mtx(r"\rightarrow", INK, 44), sym,
                          lat(word, 32, weight=BOLD, color=sym_col(sym)), mtx(r"\rightarrow", INK, 44),
                          lat(typ, 36, weight=BOLD, color=INK)).arrange(RIGHT, buff=0.22)

        def sym_col(sym):
            return C_H if isinstance(sym, Circle) else C_E
        l1 = row("group III", C_BOR, hole_ring(0.12), "hole", "P-type")
        l2 = row("group V", C_PH, e_dot(0.11), "free e⁻", "N-type")
        return [l1, l2]


VERDICT = {"A": True, "B": False, "C": False, "D": False}

WHY = {"B": "group V ነው", "C": "doped = extrinsic", "D": "group V ነው"}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("group III",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "ንጹህ", early=0.2))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.hl_stem(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lattice") as c:
            self.clear(c.t(0.05))
            self.beat_lattice(c)
        with self.cue("boron") as c:
            self.beat_boron(c)
        with self.cue("hole") as c:
            self.beat_hole(c)
        with self.cue("hop") as c:
            self.beat_hop(c)
        with self.cue("drift") as c:
            self.clear(c.t(0.05))
            self.beat_drift(c)
        with self.cue("ptype") as c:
            self.beat_ptype(c)
        with self.cue("ntype") as c:
            self.beat_ntype(c)
        with self.cue("ntype2") as c:
            self.beat_ntype2(c)
        with self.cue("intrinsic") as c:
            self.beat_intrinsic(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:
                r.set_opacity(1)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["group III → 3 bonds ብቻ",
                                "የጎደለው ቦታ = hole (+)",
                                "holes ይበዛሉ → P-type"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "insulators · plastic & bound electrons")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("group III",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.hl_stem(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_hole") as c:
            self.clear(0.3)
            lt = self.LT = self.lat_geom()
            self.ctr = (1, lt.cols // 2)
            self.play(FadeIn(lt.body()), FadeIn(lt.electrons()), run_time=c.t(0.1))
            four = VGroup(*[lt.bonds[k] for k, _ in lt.own(self.ctr)])
            self.play(four.animate.set_stroke(WHITE, 8), run_time=0.4)
            self.play(four.animate.set_stroke(C_BOND, 5), run_time=0.3)
            c.until(self.at(c, "ቦሮን", early=0.3))
            self.beat_boron(c, tt=True)
            self.beat_hole(c, tt=True)
        with self.cue("tt_drift") as c:
            self.clear(c.t(0.04))
            self.beat_drift(c, tt=True)
            c.until(self.at(c, "ሆሎች ስለሚበዙ", early=0.2))
            pt = VGroup(lat("P-type", 64, weight=BOLD),
                        VGroup(lat("P", 44, weight=BOLD, color=C_H), lat("= Positive", 34, weight=BOLD)
                               ).arrange(RIGHT, buff=0.12)).arrange(DOWN, buff=0.2)
            pt.move_to([L["cx"], -1.45, 0])
            self.sfx("ding", -10)
            self.play(FadeIn(pt, scale=0.8), run_time=max(1 / 30, min(0.6, c.left(0.5))))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
