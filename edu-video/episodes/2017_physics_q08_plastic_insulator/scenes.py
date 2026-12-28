"""2017 E.C. Physics · Question 8 — why the plastic coat on a wire insulates: every electron in plastic is TIGHTLY
bound to its parent atom, so there are no free electrons and plastic is a poor conductor (answer B).

What the animation shows:
    * hook: an x-ray view of a live cable: a copper core with cyan electrons streaming along it inside a lavender
      plastic sleeve; a magnifier over the sleeve asks "e⁻ ?".
    * trap: the only difference between A and B is one word — "slightly" vs "tightly" (both boxed the same way).
    * current = moving charge: electrons stream through a wire past a gate; a live counter of electrons passed.
    * two panels side by side: copper (orange ions, cyan electrons wandering freely between them = sea of electrons)
      and plastic (lavender atoms, each electron on a short pink tether / tight orbit, readout free e⁻ = 0).
    * voltage on both: copper electrons drift toward + and a live current readout climbs (example numbers); plastic
      electrons only shiver in place, its readout stays 0.0 → insulator.
    * safety: a hand on the coated cable; electrons that try to leave bounce off the sleeve; "safe ✓".
    * answer B, why A (loosely bound = easy to free = conductor), why C/D, tip, recap, next: Question 9.
Colour code: electrons → cyan · copper / conductor → orange · plastic / insulator → lavender · binding (tight /
slight tether) → pink · voltage / current → yellow · danger → red · safe → green.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_E = "#22D3EE"       # electrons                    -> cyan
C_CU = "#F59E0B"      # copper / metal / conductor   -> orange
C_PL = "#C084FC"      # plastic / insulator          -> lavender
C_TIE = "#F472B6"     # binding (tether, tight orbit) -> pink
C_V = C_ACC           # voltage / current            -> yellow
C_SKIN = "#D9A877"
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"free electrons?|electrons?|e⁻", C_E),
                    (r"plastic", C_PL), (r"insulators?", C_PL),
                    (r"copper|conductors?", C_CU),
                    (r"voltage|current", C_V),
                    (r"tightly|slightly", C_TIE)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def e_dot(r=0.075):
    return Dot(radius=r, color=C_E).set_z_index(6)


def plus_ion(r=0.22):
    d = Circle(radius=r, fill_color=C_CU, fill_opacity=1, stroke_color="#FDE68A", stroke_width=2)
    return VGroup(d, lat("+", r * 120, weight=BOLD, color=BG).move_to(d)).set_z_index(3)


def pl_atom(r=0.2):
    return Circle(radius=r, fill_color=C_PL, fill_opacity=1, stroke_color="#E9D5FF", stroke_width=2).set_z_index(3)


def tied_icon(r=0.16, tight=True):
    """an atom with its electron on a short pink tether (tight) or a long wavy one (slight)."""
    a = pl_atom(r)
    if tight:
        e = e_dot(0.07).move_to(a.get_center() + RIGHT * (r + 0.13))
        tie = Line(a.get_right(), e.get_center(), stroke_color=C_TIE, stroke_width=5)
    else:
        e = e_dot(0.07).move_to(a.get_center() + RIGHT * (r + 0.55))
        tie = DashedLine(a.get_right(), e.get_center(), stroke_color=C_TIE, stroke_width=3, dash_length=0.06)
    return VGroup(tie, a, e)


def free_icon():
    e = e_dot(0.08)
    trail = VGroup(*[Line(LEFT * (0.18 + 0.1 * k), LEFT * (0.08 + 0.1 * k), stroke_color=C_E, stroke_width=3,
                          stroke_opacity=0.8 - 0.25 * k) for k in range(3)]).next_to(e, LEFT, buff=0.03)
    return VGroup(trail, e)


# ---------------------------------------------------------------- the two materials
class Panel:
    """A box of material between − (left) and + (right) plates. kind 'cu': orange ions, electrons wander freely and
    drift right when E > 0. kind 'pl': lavender atoms, each electron circles its own atom on a short tether and only
    shivers when E > 0."""

    def __init__(self, kind, w, h, center, rows=3, cols=5, seed=2):
        self.kind, self.w, self.h = kind, w, h
        c = self.c = np.array(center, dtype=float)
        col = C_CU if kind == "cu" else C_PL
        self.rect = RoundedRectangle(corner_radius=0.15, width=w, height=h, fill_color="#12151D", fill_opacity=1,
                                     stroke_color=col, stroke_width=3).move_to(c).set_z_index(0)
        rng = np.random.default_rng(seed)
        self.sites = []
        for i in range(rows):
            for j in range(cols):
                x = c[0] - w / 2 + (j + 0.5) * w / cols
                y = c[1] - h / 2 + (i + 0.5) * h / rows
                self.sites.append(np.array([x, y, 0]))
        self.E = ValueTracker(0.0)
        self.t, self.acc = 0.0, 0.0
        if kind == "cu":
            self.atoms = VGroup(*[plus_ion(0.2).move_to(p) for p in self.sites])
            self.els = VGroup()
            self.par = []
            for k in range(rows * cols):
                bx = rng.uniform(c[0] - w / 2 + 0.45, c[0] + w / 2 - 0.45)
                by = rng.uniform(c[1] - h / 2 + 0.4, c[1] + h / 2 - 0.4)
                self.par.append((bx, by, rng.uniform(0, TAU), rng.uniform(0, TAU), rng.uniform(0.9, 1.6)))
                self.els.add(e_dot(0.075).move_to([bx, by, 0]))
            self.ties = VGroup()
        else:
            self.atoms = VGroup(*[pl_atom(0.2).move_to(p) for p in self.sites])
            self.ties = VGroup(*[Circle(radius=0.36, stroke_color=C_TIE, stroke_width=2.5, stroke_opacity=0.75)
                                 .move_to(p).set_z_index(2) for p in self.sites])
            self.els = VGroup(*[e_dot(0.075).move_to(p + RIGHT * 0.36) for p in self.sites])
            self.par = [(rng.uniform(0, TAU), rng.uniform(2.2, 3.2)) for _ in self.sites]
        pl = dict(width=0.14, height=h + 0.25, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0)
        self.lp = Rectangle(**pl).next_to(self.rect, LEFT, buff=0.06).set_z_index(1)
        self.rp = Rectangle(**pl).next_to(self.rect, RIGHT, buff=0.06).set_z_index(1)
        self.lps = lat("−", 46, weight=BOLD, color="#93C5FD").next_to(self.lp, LEFT, buff=0.06)
        self.rps = lat("+", 46, weight=BOLD, color="#F87171").next_to(self.rp, RIGHT, buff=0.06)
        self.plates = VGroup(self.lp, self.rp, self.lps, self.rps)

    def body(self):
        return VGroup(self.rect, self.ties, self.atoms)

    def start(self):
        c, w, h = self.c, self.w, self.h
        x0, x1 = c[0] - w / 2 + 0.3, c[0] + w / 2 - 0.3
        span = x1 - x0

        if self.kind == "cu":
            def upd(g, dt):
                self.t += dt
                self.acc += 1.3 * self.E.get_value() * dt
                for d, (bx, by, p, q, s) in zip(g, self.par):
                    x = x0 + ((bx - x0 + self.acc + 0.32 * np.sin(s * self.t + p)) % span)
                    y = by + 0.28 * np.sin(1.3 * s * self.t + q)
                    d.move_to([x, y, 0])
        else:
            def upd(g, dt):
                self.t += dt
                E = self.E.get_value()
                for d, p0, (ph, s) in zip(g, self.sites, self.par):
                    a = ph + s * self.t
                    r = 0.36 + 0.03 * E * np.sin(9 * self.t + ph)
                    d.move_to(p0 + np.array([r * np.cos(a) + 0.07 * E, r * np.sin(a), 0]))
        self.els.add_updater(upd)


class Cable:
    """x-ray view of a coated wire: copper core, translucent plastic sleeve, electrons streaming along the core."""

    def __init__(self, length, center, core_h=0.42, sleeve_h=1.05, n=16, cut=0.0):
        c = self.c = np.array(center, dtype=float)
        self.length = length
        self.core = Rectangle(width=length, height=core_h, fill_color=C_CU, fill_opacity=1, stroke_width=0).move_to(c)
        sw = length * (1 - cut)
        self.sleeve = RoundedRectangle(corner_radius=sleeve_h / 2 * 0.9, width=sw, height=sleeve_h, fill_color=C_PL,
                                       fill_opacity=0.42, stroke_color="#E9D5FF", stroke_width=3)
        self.sleeve.move_to(c).align_to(self.core, LEFT).shift(LEFT * 0.05)
        self.core.set_z_index(1)
        self.sleeve.set_z_index(2)
        self.els = VGroup(*[e_dot(0.07).move_to(c + RIGHT * (-length / 2 + (k + 0.5) * length / n)) for k in range(n)])
        self.els.set_z_index(4)
        self.v = ValueTracker(1.0)
        self.t, self.acc = 0.0, 0.0
        self.ph = [np.random.default_rng(k).uniform(0, TAU) for k in range(n)]

    def static(self):
        return VGroup(self.core, self.sleeve)

    def start(self):
        x0, L_ = self.c[0] - self.length / 2 + 0.1, self.length - 0.2
        n = len(self.els)

        def upd(g, dt):
            self.t += dt
            self.acc += 0.9 * self.v.get_value() * dt
            for k, d in enumerate(g):
                x = x0 + ((k + 0.5) * L_ / n + self.acc) % L_
                d.move_to([x, self.c[1] + 0.1 * np.sin(3 * self.t + self.ph[k]), 0])
        self.els.add_updater(upd)


def hand(s=1.0):
    """a simple open hand, fingertips down."""
    palm = RoundedRectangle(corner_radius=0.3, width=1.15, height=1.0, fill_color=C_SKIN, fill_opacity=1,
                            stroke_color="#8A5A35", stroke_width=3)
    fingers = VGroup(*[RoundedRectangle(corner_radius=0.12, width=0.24, height=0.62 + 0.08 * (k in (1, 2)),
                                        fill_color=C_SKIN, fill_opacity=1, stroke_color="#8A5A35", stroke_width=3)
                       for k in range(4)]).arrange(RIGHT, buff=0.04)
    fingers.next_to(palm, DOWN, buff=-0.18)
    thumb = RoundedRectangle(corner_radius=0.12, width=0.26, height=0.6, fill_color=C_SKIN, fill_opacity=1,
                             stroke_color="#8A5A35", stroke_width=3).rotate(0.6).next_to(palm, RIGHT, buff=-0.12).shift(DOWN * 0.15)
    sleeve = Rectangle(width=0.95, height=0.55, fill_color="#334155", fill_opacity=1, stroke_width=0).next_to(palm, UP, buff=-0.05)
    return VGroup(sleeve, thumb, palm, fingers).scale(s).set_z_index(8)


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: why plastic?
    def beat_hook(self, c):
        if PORTRAIT:
            cab = Cable(6.2, [L["cx"], 2.6, 0], n=12)
        else:
            cab = Cable(11.0, [0, 0.9, 0], n=22)
        self.play(FadeIn(cab.static()), FadeIn(cab.els), run_time=c.t(0.12))
        cab.start()
        bolt = Polygon([0, 0.45, 0], [-0.22, -0.02, 0], [0.02, -0.02, 0], [-0.08, -0.45, 0], [0.24, 0.08, 0],
                       [0.0, 0.08, 0], fill_color=C_V, fill_opacity=1, stroke_color=BG, stroke_width=2).scale(1.3)
        bolt.next_to(cab.core, LEFT if not PORTRAIT else UP, buff=0.25)
        if PORTRAIT:
            bolt.next_to(cab.sleeve, UP, buff=0.35).align_to(cab.sleeve, LEFT)
        self.play(FadeIn(bolt, scale=0.6), run_time=0.4)
        tag = VGroup(lat("plastic", 44, weight=BOLD, color=C_PL), am("?", 48, weight=BOLD)).arrange(RIGHT, buff=0.12)
        tag.next_to(cab.sleeve, UP, buff=0.35)
        c.until(self.at(c, "ለምን", early=0.2))
        self.sfx("pop", -10)
        self.play(FadeIn(tag, shift=DOWN * 0.2), cab.sleeve.animate.set_stroke(WHITE, 5), run_time=0.5)
        self.play(cab.sleeve.animate.set_stroke("#E9D5FF", 3), run_time=0.3)
        # magnifier over the sleeve: what are its electrons doing?
        mpos = cab.sleeve.get_center() + (DOWN * 2.3 if PORTRAIT else DOWN * 2.15 + RIGHT * 2.2)
        lens = Circle(radius=1.0 if not PORTRAIT else 1.05, stroke_color=WHITE, stroke_width=6, fill_color="#171226",
                      fill_opacity=1).move_to(mpos).set_z_index(9)
        handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + 0.7 * (RIGHT + DOWN) / np.sqrt(2),
                      stroke_width=12, color=WHITE).set_z_index(9)
        src = np.array([lens.get_x(), cab.sleeve.get_bottom()[1] + 0.1, 0])
        link = DashedLine(src, lens.get_top(), color=DIM, stroke_width=3).set_z_index(8)
        inside = VGroup(pl_atom(0.24), e_dot(0.1), lat("?", 44, weight=BOLD)).set_z_index(10)
        inside[1].move_to(inside[0].get_center() + RIGHT * 0.42)
        inside[2].move_to(inside[0].get_center() + UR * 0.5 + RIGHT * 0.15)
        inside.move_to(lens)
        lbl = lat("e⁻ ?", 40, weight=BOLD, color=C_E).next_to(lens, LEFT if not PORTRAIT else RIGHT, buff=0.3)
        c.until(self.at(c, "መልሱ", early=0.25))
        self.sfx("whoosh", -12)
        self.play(Create(link), GrowFromCenter(lens), Create(handle), run_time=0.5)
        self.play(FadeIn(inside, scale=0.6), FadeIn(lbl, shift=LEFT * 0.2), run_time=0.45)
        self.play(Wiggle(inside[2]), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.cab = cab

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        c.until(self.at(c, "ባሕሪ", early=0.3))
        self.hl_stem(c)
        self.wait(max(FPS, c.left(0.5)))

    def hl_stem(self, c):
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if not len(boxes):
            return
        self.play(Create(boxes), run_time=0.4)
        self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.play(FadeOut(boxes), run_time=0.2)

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
        self.wait(max(FPS, c.left(0.5)))

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        o = self.opts
        self.play(*[o[j].animate.set_opacity(0.35) for j in (2, 3)],
                  *[o[j][0].animate.set_stroke(C_TIE, width=4) for j in (0, 1)], run_time=c.t(0.08))
        c.until(self.at(c, "በአንድ ቃል", early=0.2))
        words = [self.phrase(o[0], "slightly"), self.phrase(o[1], "tightly")]
        boxes = VGroup(*[SurroundingRectangle(w, color=C_TIE, buff=0.06, corner_radius=0.06, stroke_width=4)
                         for w in words if len(w)]).set_z_index(9)
        self.sfx("pop", -10)
        self.play(Create(boxes), run_time=0.5)
        self.play(Wiggle(boxes), run_time=0.7)
        c.until(self.at(c, "በትንሹ፣ ወይስ", early=0.2))
        qs = VGroup(*[self.row_chip(i, [lat("?", 30, weight=BOLD, color=C_TIE)], color=C_TIE) for i in (0, 1)])
        self.play(FadeIn(qs, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(boxes, color=WHITE, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ lab 1: current = moving charge
    def beat_current(self, c):
        if PORTRAIT:
            w, y = 6.2, 2.2
        else:
            w, y = 11.0, 0.6
        tube = RoundedRectangle(corner_radius=0.35, width=w, height=1.1, fill_color="#1A1408", fill_opacity=1,
                                stroke_color=C_CU, stroke_width=4).move_to([L["cx"], y, 0])
        gate_x = L["cx"] + w * 0.15
        gate = DashedLine([gate_x, y + 0.85, 0], [gate_x, y - 0.85, 0], color=WHITE, stroke_width=4).set_z_index(5)
        n = 14 if PORTRAIT else 22
        els = VGroup(*[e_dot(0.09).move_to([L["cx"] - w / 2 + 0.3 + k * (w - 0.6) / n, y, 0]) for k in range(n)])
        st = dict(t=0.0, acc=0.0)
        v = ValueTracker(0.0)
        cnt = ValueTracker(0.0)
        x0, span = L["cx"] - w / 2 + 0.3, w - 0.6

        def upd(g, dt):
            st["t"] += dt
            dv = 1.4 * v.get_value() * dt
            st["acc"] += dv
            cnt.increment_value(dv * n / span)
            for k, d in enumerate(g):
                d.move_to([x0 + ((k + 0.5) * span / n + st["acc"]) % span,
                           y + 0.25 * np.sin(2.3 * st["t"] + 1.7 * k), 0])
        self.play(FadeIn(tube), LaggedStart(*[FadeIn(d, scale=0.4) for d in els], lag_ratio=0.03), run_time=c.t(0.12))
        self.remove(*els)
        self.add(els)
        els.add_updater(upd)
        ro = self.readout("", cnt, "", decimals=0, color=C_E, size=52)
        lab = VGroup(lat("e⁻ passed", 34, weight=BOLD, color=C_E), ro).arrange(RIGHT, buff=0.25)
        lab.next_to(tube, DOWN, buff=0.45).set_x(gate_x if not PORTRAIT else L["cx"])
        arrow = Arrow(LEFT, RIGHT, color=C_V, stroke_width=8).scale(1.1).next_to(tube, UP, buff=0.3)
        cur = VGroup(arrow, lat("current", 38, weight=BOLD, color=C_V).next_to(arrow, UP, buff=0.08))
        self.frozen(lab, Create(gate), FadeIn(lab), run_time=c.t(0.08))
        self.play(v.animate.set_value(1.0), GrowArrow(arrow), FadeIn(cur[1]), run_time=c.t(0.15))
        c.until(self.at(c, "ለመፍሰስ", early=0.2))
        need = VGroup(free_icon().scale(1.4), lat("free e⁻", 40, weight=BOLD, color=C_E),
                      am("ያስፈልጋሉ", 36, weight=BOLD)).arrange(RIGHT, buff=0.25)
        need.next_to(lab, DOWN, buff=0.35)
        if PORTRAIT:
            need.scale_to_fit_width(min(need.width, L["max_w"])).set_x(L["cx"])
        self.sfx("pop", -10)
        self.play(FadeIn(need, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(need[1], color=C_E), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ lab 2: copper vs plastic
    def panel_geom(self):
        if PORTRAIT:
            return (Panel("cu", 5.0, 2.3, [L["cx"], 3.45, 0], 3, 5),
                    Panel("pl", 5.0, 2.3, [L["cx"], -0.35, 0], 3, 5, seed=5))
        return (Panel("cu", 5.3, 3.0, [-3.35, 0.75, 0], 3, 5),
                Panel("pl", 5.3, 3.0, [3.35, 0.75, 0], 3, 5, seed=5))

    def title(self, p, en, am_txt, col):
        if PORTRAIT:   # short title, left-aligned: its verdict / readout goes to its right
            return lat(en, 40, weight=BOLD, color=col).next_to(p.rect, UP, buff=0.22).align_to(p.rect, LEFT)
        t = VGroup(lat(en, 40, weight=BOLD, color=col), am(am_txt, 32, color=DIM)).arrange(RIGHT, buff=0.2)
        return t.next_to(p.rect, UP, buff=0.75)

    def beat_metal(self, c, tt=False):
        cu, pl = self.CU, self.PL = self.panel_geom()
        self.t_cu = self.title(cu, "copper", "(ብረት)", C_CU)
        self.play(FadeIn(cu.rect), FadeIn(self.t_cu, shift=DOWN * 0.2), run_time=c.t(0.07))
        self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in cu.atoms], lag_ratio=0.04), run_time=c.t(0.1))
        self.remove(*cu.atoms)
        self.add(cu.atoms)
        c.until(self.at(c, "የውጪ", early=0.2))
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[FadeIn(e, scale=0.3) for e in cu.els], lag_ratio=0.04), run_time=c.t(0.1))
        self.remove(*cu.els)
        self.add(cu.els)
        cu.start()
        sea = VGroup(free_icon(), lat("free e⁻", 34, weight=BOLD, color=C_E), am("= የ electrons ባሕር", 28, color=DIM)
                     ).arrange(RIGHT, buff=0.18)
        sea.next_to(cu.rect, DOWN, buff=0.22)
        if tt:
            # 9:16: show flow right away (the plates and drift), then the verdict
            self.play(FadeIn(sea, shift=UP * 0.15), run_time=0.4)
            c.until(self.at(c, "ይንቀሳቀሳሉ", early=0.4))
            self.play(FadeIn(cu.plates), run_time=0.3)
            self.play(cu.E.animate.set_value(1.0), run_time=c.t(0.12))
        else:
            self.play(FadeIn(sea, shift=UP * 0.15), run_time=0.45)
        c.until(self.at(c, "ስለዚህ", early=0.2))
        good = VGroup(lat("good conductor", 36, weight=BOLD, color=C_CU), check_mark(C_CU, r=0.2)).arrange(RIGHT, buff=0.15)
        if PORTRAIT:
            good.scale(0.8).next_to(self.t_cu, RIGHT, buff=0.3)
        else:
            good.next_to(sea, DOWN, buff=0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(good, shift=UP * 0.15), run_time=0.45)
        self.wait(max(FPS, c.left(0.5)))
        self.cu_sea, self.cu_good = sea, good

    def beat_plastic(self, c, tt=False):
        pl = self.PL
        self.t_pl = self.title(pl, "plastic", "(ፕላስቲክ)", C_PL)
        self.play(FadeIn(pl.rect), FadeIn(self.t_pl, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in pl.atoms], lag_ratio=0.04), run_time=c.t(0.09))
        self.remove(*pl.atoms)
        self.add(pl.atoms)
        c.until(self.at(c, "እያንዳንዱ", early=0.2))
        self.play(*[Create(t) for t in pl.ties], *[FadeIn(e, scale=0.3) for e in pl.els], run_time=c.t(0.1))
        self.remove(*pl.ties, *pl.els)
        self.add(pl.ties, pl.els)
        pl.start()
        tight = VGroup(tied_icon(0.14), lat("tightly bound", 32, weight=BOLD, color=C_TIE)).arrange(RIGHT, buff=0.18)
        tight.next_to(pl.rect, DOWN, buff=0.22)
        self.play(FadeIn(tight, shift=UP * 0.15), pl.ties.animate.set_stroke(width=4, opacity=1), run_time=0.5)
        self.play(pl.ties.animate.set_stroke(width=2.5, opacity=0.75), run_time=0.3)
        c.until(self.at(c, "ነጻ ኤሌክትሮን የለም", early=0.25))
        self.trF = ValueTracker(0)
        ro = self.readout("", self.trF, "", decimals=0, color=C_E, size=48)
        zero = VGroup(lat("free e⁻ =", 34, weight=BOLD, color=C_E), ro).arrange(RIGHT, buff=0.15)
        if PORTRAIT:
            zero.scale(0.85).next_to(self.t_pl, RIGHT, buff=0.35)
        else:
            zero.next_to(tight, DOWN, buff=0.2)
        self.sfx("pop", -10)
        self.frozen(zero, FadeIn(zero, shift=UP * 0.15), run_time=0.4)
        self.frozen(zero, Circumscribe(zero, color=C_E), run_time=max(FPS, min(0.8, c.left(0.6))))
        if tt:
            # 9:16: same voltage on the plastic → no flow
            self.play(FadeIn(pl.plates), run_time=0.3)
            self.play(pl.E.animate.set_value(1.0), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.pl_tight, self.pl_zero = tight, zero

    def beat_voltage(self, c):
        cu, pl = self.CU, self.PL
        self.play(FadeOut(self.cu_good), run_time=c.t(0.03))
        self.play(FadeIn(cu.plates), FadeIn(pl.plates), run_time=c.t(0.07))
        vlab = VGroup(lat("voltage", 40, weight=BOLD, color=C_V), mtx(r"\rightarrow", C_V, 44)).arrange(RIGHT, buff=0.15)
        vlab.move_to([0.25, 3.62, 0])
        bolt = Polygon([0, 0.45, 0], [-0.22, -0.02, 0], [0.02, -0.02, 0], [-0.08, -0.45, 0], [0.24, 0.08, 0],
                       [0.0, 0.08, 0], fill_color=C_V, fill_opacity=1, stroke_width=0).scale(0.6).next_to(vlab, LEFT, buff=0.15)
        self.play(FadeIn(vlab), FadeIn(bolt, scale=0.5), run_time=0.4)
        self.trI = ValueTracker(0.0)
        self.trI0 = ValueTracker(0.0)
        r1 = self.readout("I", self.trI, "A", decimals=1, color=C_V, size=46)
        r2 = self.readout("I", self.trI0, "A", decimals=1, color=C_V, size=46)
        ex = am("ምሳሌ", 26, color=DIM)
        r1.next_to(self.cu_sea, DOWN, buff=0.3)
        r2.next_to(self.pl_zero, RIGHT, buff=0.6)
        ex.next_to(r1, RIGHT, buff=0.3)
        self.frozen(VGroup(r1, r2), FadeIn(r1), FadeIn(r2), FadeIn(ex), run_time=0.35)
        c.until(self.at(c, "በብረቱ", early=0.2))
        arr = Arrow(LEFT * 1.4, RIGHT * 1.4, buff=0, color=C_E, stroke_width=7, max_tip_length_to_length_ratio=0.12)
        arr_l = VGroup(e_dot(0.08), lat("e⁻ flow", 28, weight=BOLD, color=C_E)).arrange(RIGHT, buff=0.08)
        VGroup(arr, arr_l).arrange(RIGHT, buff=0.2).next_to(cu.rect, UP, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(cu.E.animate.set_value(1.0), self.trI.animate.set_value(2.4), GrowArrow(arr), FadeIn(arr_l),
                  run_time=c.t(0.18), rate_func=smooth)
        c.until(self.at(c, "በፕላስቲኩ", early=0.2))
        self.play(pl.E.animate.set_value(1.0), run_time=c.t(0.1))
        shiver = am("ባሉበት ይንቀጠቀጣሉ", 30, weight=BOLD, color=C_TIE).next_to(pl.rect, UP, buff=0.08)
        no = VGroup(am("አይሄዱም", 30, weight=BOLD, color=C_BAD), x_mark(r=0.16)).arrange(RIGHT, buff=0.12)
        VGroup(shiver, no).arrange(RIGHT, buff=0.3).next_to(pl.rect, UP, buff=0.08)
        self.play(FadeIn(shiver, shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(no, scale=0.7), run_time=0.35)
        self.frozen(r2, Circumscribe(r2, color=WHITE), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.v_extra = VGroup(arr, arr_l, shiver, no, vlab, bolt)

    def beat_insulator(self, c):
        lbl = VGroup(lat("poor conductor", 36, weight=BOLD, color=C_PL), mtx("=", INK, 40),
                     lat("insulator", 44, weight=BOLD, color=C_PL)).arrange(RIGHT, buff=0.18)
        box = SurroundingRectangle(lbl, color=C_PL, buff=0.18, corner_radius=0.12, fill_color=BG, fill_opacity=0.95)
        g = VGroup(box, lbl).set_z_index(12)
        if not PORTRAIT:
            g.scale(0.85)
        g.next_to(self.pl_zero, DOWN, buff=0.1).set_x(self.PL.c[0])
        lo = L["sub_top"] + 0.08          # never touch the subtitle band
        if g.get_bottom()[1] < lo:
            g.shift(UP * (lo - g.get_bottom()[1]))
        c.until(self.at(c, "መጥፎ", early=0.3))
        self.sfx("ding", -10)
        self.play(FadeIn(box, scale=0.9), Write(lbl[0]), run_time=c.t(0.18))
        c.until(self.at(c, "ኢንሱሌተር", early=0.25))
        self.play(FadeIn(lbl[1]), FadeIn(lbl[2], shift=UP * 0.15), run_time=0.45)
        self.play(Circumscribe(self.PL.rect, color=C_PL), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ the coat protects
    def beat_safety(self, c):
        if PORTRAIT:
            cab = Cable(6.2, [L["cx"], 1.0, 0], n=12)
        else:
            cab = Cable(11.0, [0, -0.2, 0], n=22)
        self.play(FadeIn(cab.static()), FadeIn(cab.els), run_time=c.t(0.08))
        cab.start()
        h = hand(1.1 if not PORTRAIT else 1.0)
        h.move_to(cab.sleeve.get_top() + UP * h.height / 2 + DOWN * 0.08 + (LEFT * 1.0 if not PORTRAIT else 0))
        self.play(FadeIn(h, shift=DOWN * 0.6), run_time=c.t(0.1))
        # electrons that try to leave toward the hand bounce off the sleeve
        hx = h.get_x()
        escapers = VGroup(*[e_dot(0.08).move_to([hx + dx, cab.c[1], 0]) for dx in (-0.35, 0.0, 0.35)])
        wall_y = cab.core.get_top()[1] + 0.02
        c.until(self.at(c, "ፍሰቱ", early=0.2))
        for k in range(2):
            self.add(escapers)
            self.play(*[e.animate.move_to([e.get_x(), wall_y + 0.2, 0]) for e in escapers], run_time=0.35,
                      rate_func=rush_into)
            self.play(Flash(Dot([hx, cab.sleeve.get_top()[1] - 0.05, 0]), color=C_PL, line_length=0.2,
                            flash_radius=0.35, num_lines=10),
                      *[e.animate.move_to([e.get_x(), cab.c[1], 0]) for e in escapers], run_time=0.4,
                      rate_func=rush_from)
        self.remove(escapers)
        blocked = VGroup(mtx(r"\times", C_BAD, 54), lat("current", 30, weight=BOLD, color=C_V)).arrange(RIGHT, buff=0.1)
        blocked.next_to(h, LEFT, buff=0.35) if not PORTRAIT else blocked.next_to(h, LEFT, buff=0.25)
        safe = VGroup(check_mark(C_GOOD, r=0.32), am("ደህና ነን!", 44, weight=BOLD, color=C_GOOD)).arrange(RIGHT, buff=0.2)
        safe.next_to(h, RIGHT, buff=0.5) if not PORTRAIT else safe.next_to(cab.sleeve, DOWN, buff=0.7)
        c.until(self.at(c, "ደህና", early=0.3))
        self.sfx("ding", -8)
        self.play(FadeIn(blocked, shift=RIGHT * 0.2), FadeIn(safe, scale=0.7), run_time=0.45)
        self.play(Flash(safe[0], color=C_GOOD, line_length=0.25, flash_radius=0.45),
                  run_time=max(FPS, min(0.7, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ why the others fail
    def beat_why_a(self, c):
        o = self.opts
        if getattr(self, "answer_tag", None) is not None:
            box = o[self.answer_k][0]
            t = self.answer_tag
            if not (t.get_top()[1] <= box.get_top()[1] + 0.01 and t.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(t), run_time=0.2)
        loose = tied_icon(0.13, tight=False)
        chip = self.row_chip(0, [lat("slightly", 26, weight=BOLD, color=C_TIE), loose, mtx(r"\rightarrow", INK, 34),
                                 lat("free", 26, weight=BOLD, color=C_E), mtx(r"\rightarrow", INK, 34),
                                 lat("conductor", 26, weight=BOLD, color=C_CU)], color=C_BAD, cover=0.6)
        c.until(self.at(c, "በትንሹ", early=0.2))
        self.sfx("pop", -12)
        self.play(o[0].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ይላቀቃሉ", early=0.4))
        e = chip[1][1][2]
        tie = chip[1][1][0]
        self.play(e.animate.shift(RIGHT * 0.25 + UP * 0.12), FadeOut(tie), run_time=0.45)
        c.until(self.at(c, "ይህ", early=0.2))
        self.play(Circumscribe(chip[1][-1], color=C_CU), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.chip_a = chip

    def beat_why_cd(self, c):
        o = self.opts
        chip_c = self.row_chip(2, [free_icon(), lat("free e⁻", 26, weight=BOLD, color=C_E), mtx(r"\rightarrow", INK, 34),
                                   am("current ወደ እኛ!", 26, weight=BOLD, color=C_BAD)], color=C_BAD, cover=0.6)
        chip_d = self.row_chip(3, [am("ሽፋኑ አይመራም፤", 26, weight=BOLD, color=INK),
                                   am("መውጣቱን ብቻ ያግዳል", 26, weight=BOLD, color=C_PL)], color=C_BAD, cover=0.6)
        c.until(self.at(c, "ሲ፣", early=0.15))
        self.sfx("pop", -12)
        self.play(o[2].animate.set_opacity(0.6), FadeIn(chip_c, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ዲ ደግሞ", early=0.2))
        self.sfx("pop", -12)
        self.play(o[3].animate.set_opacity(0.6), FadeIn(chip_d, shift=LEFT * 0.2), run_time=0.5)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        r1 = VGroup(free_icon().scale(1.3), lat("free e⁻", 36, weight=BOLD, color=C_E), mtx(r"\rightarrow", INK, 44),
                    lat("conductor", 38, weight=BOLD, color=C_CU)).arrange(RIGHT, buff=0.25)
        r2 = VGroup(tied_icon(0.16), lat("tightly bound e⁻", 36, weight=BOLD, color=C_TIE), mtx(r"\rightarrow", INK, 44),
                    lat("insulator", 38, weight=BOLD, color=C_PL)).arrange(RIGHT, buff=0.25)
        if short:
            r3 = VGroup(lat("free e⁻", 40, weight=BOLD, color=C_E), am("የለም", 40, weight=BOLD, color=C_BAD),
                        mtx(r"\rightarrow", INK, 48), lat("insulator", 44, weight=BOLD, color=C_PL)).arrange(RIGHT, buff=0.22)
            return [r3]
        return [r1, r2]


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("correctly", "nature"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("current") as c:
            self.clear(c.t(0.05))
            self.beat_current(c)
        with self.cue("metal") as c:
            self.clear(c.t(0.05))
            self.beat_metal(c)
        with self.cue("plastic") as c:
            self.beat_plastic(c)
        with self.cue("voltage") as c:
            self.beat_voltage(c)
        with self.cue("insulator") as c:
            self.beat_insulator(c)
        with self.cue("safety") as c:
            self.clear(c.t(0.06))
            self.beat_safety(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why_a") as c:
            self.beat_why_a(c)
        with self.cue("why_cd") as c:
            self.beat_why_cd(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["plastic → free e⁻ የለም",
                                "electrons በጥብቅ ታስረዋል → insulator",
                                "መልሱ B"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "diode I-V curve · forward bias")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("correctly", "nature"))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.28))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            words = [self.phrase(self.opts[0], "slightly"), self.phrase(self.opts[1], "tightly")]
            boxes = VGroup(*[SurroundingRectangle(w, color=C_TIE, buff=0.05, corner_radius=0.05, stroke_width=4)
                             for w in words if len(w)]).set_z_index(9)
            self.play(Create(boxes), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("metal") as c:
            self.clear(c.t(0.05))
            self.beat_metal(c, tt=True)
        with self.cue("plastic") as c:
            self.beat_plastic(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 9", 60, weight=BOLD, color=C_ACCENT)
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
