"""2017 E.C. Chemistry · Question 2 — galvanic cell Zn | B, voltmeter 0.51 V, find E°(B²⁺/B).

Figure (figure.webp, redrawn here): Zn strip in 1.0 M Zn(NO3)2 | salt bridge | metal B in 1.0 M BSO4,
voltmeter on the wire, e⁻ arrows pointing Zn → B.
    e⁻ leave Zn → Zn is oxidised → anode;  B²⁺ is reduced on B → cathode
    E°cell = E°cathode − E°anode  →  0.51 = E°B − (−0.76)  →  E°B = −0.25 V   (answer D; ≈ Ni²⁺/Ni)
Counterfactuals shown on the potential ladder:
    A  E°B = +1.27 → E°cell would be 2.03 V (≠ 0.51)
    C  E°B = −1.27 → B below Zn → B would be the anode, e⁻ would flow B → Zn (against the figure's arrows)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea (picture, formulas, readouts, subtitles)
C_AN = "#38BDF8"      # anode / Zn / oxidation — blue
C_CAT = "#F87171"     # cathode / B / reduction — red ("RED CAT")
C_E = C_ACC           # electrons — yellow
C_CELL = "#4ADE80"    # E°cell / voltmeter — green
C_KP = "#FB923C"      # salt-bridge cations (K⁺) — orange
C_AN_ION = "#C084FC"  # salt-bridge anions (NO3⁻) — purple
C_GLASSW = "#CBD5E1"
E_ZN = -0.76
E_B = -0.25

if PORTRAIT:
    G = dict(hook_cell=(np.array([-0.3, 1.7, 0]), 0.64), hook_title=4.55,
             exam_cell=(np.array([-0.3, 2.1, 0]), 0.585), exam_head=4.75,
             lab=(np.array([-0.3, 3.45, 0]), 0.62),
             mini=(np.array([-0.3, 3.85, 0]), 0.48),
             eq_rows=(1.05, 0.2), eq_font=34, tag_font=20,
             animals=(np.array([-1.75, 0.55, 0]), np.array([1.15, 0.55, 0])), animal_s=1.0,
             formula=np.array([-0.3, 2.15, 0]), f_font=38, readout=np.array([-0.3, 1.5, 0]), r_font=34,
             solve=(1.5, 0.9), lad_x=-0.45, lad_y=(-2.3, 0.3), lad_font=26, lab_font=30,
             tt_formula=np.array([-0.3, -1.35, 0]))
else:
    G = dict(hook_cell=(np.array([0.0, -0.45, 0]), 0.98), hook_title=3.3,
             exam_cell=(np.array([0.0, -0.15, 0]), 0.86), exam_head=3.45,
             lab=(np.array([0.0, 0.9, 0]), 0.95),
             mini=(np.array([-3.9, 2.05, 0]), 0.48),
             eq_font=38, tag_font=22,
             sides=(-5.3, 5.3), animal_s=1.0,
             formula=np.array([-3.9, 0.05, 0]), f_font=40, readout=np.array([-3.9, -0.8, 0]), r_font=36,
             solve=(-0.8, -1.65), lad_x=2.0, lad_y=(-2.35, 3.25), lad_font=24, lab_font=28)


def chem(tex, color=INK, size=40):
    return MathTex(r"\mathrm{" + tex + "}", font_size=size, color=color)


def ctex(parts, size=40):
    """MathTex from [(tex, colour), ...], each piece coloured."""
    m = MathTex(*[p for p, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def at(c, frac, win=1.2):
    """time inside cue c: the spoken phrase onset nearest frac·dur (real audio), else frac·dur (draft)."""
    t = frac * c.dur
    if c.onsets:
        best = min(c.onsets, key=lambda o: abs(o - t))
        if abs(best - t) <= win:
            return best
    return t


def tag(text, color, size=22, fg=BG):
    t = lat(text, size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.22, stroke_width=0,
                           fill_color=color, fill_opacity=1)
    return VGroup(box, t.move_to(box))


def formula_tex(size=40):
    m = MathTex(r"E^\circ_{\text{cell}}", "=", r"E^\circ_{\text{cathode}}", "-", r"E^\circ_{\text{anode}}", font_size=size)
    m[0].set_color(C_CELL); m[2].set_color(C_CAT); m[4].set_color(C_AN)
    return m


# ------------------------------------------------------------------ the galvanic cell
def _flow(m, dt):
    sp = m.speed_fn()
    m.phase = (m.phase + dt * sp) % 1.0
    n = len(m)
    for i, d in enumerate(m):
        d.move_to(m.path.point_from_proportion((m.phase + i / n) % 1.0))


def dots_on(path, n, color, r, speed_fn, z=6):
    g = VGroup(*[Dot(radius=r, color=color).set_z_index(z) for _ in range(n)])
    g.path, g.phase, g.speed_fn = path, 0.0, speed_fn
    _flow(g, 0)
    g.add_updater(_flow)
    return g


class Cell(VGroup):
    """Zn | Zn²⁺ ‖ B²⁺ | B with wire, voltmeter, salt bridge, flowing electrons and bridge ions (local units)."""

    def __init__(self, exam=False):
        super().__init__()
        BW, BH, yb = 2.6, 2.4, -2.0
        xs = (-2.4, 2.4)
        self.volts = ValueTracker(0.0)
        self.vfn = lambda: self.volts.get_value()
        self.speed = 0.0
        self.sfn = lambda: self.speed
        self.ion_speed = 0.0
        sols, glass = VGroup(), VGroup()
        for x, col in zip(xs, ("#9CA3AF", "#4ADE80")):
            sols.add(Rectangle(width=BW - 0.1, height=1.7, stroke_width=0, fill_color=col,
                               fill_opacity=0.18 if x < 0 else 0.22).move_to([x, yb + 0.87, 0]))
            glass.add(VMobject(stroke_color=C_GLASSW, stroke_width=5).set_points_as_corners(
                [[x - BW / 2 - 0.12, yb + BH + 0.08, 0], [x - BW / 2, yb + BH, 0], [x - BW / 2, yb, 0],
                 [x + BW / 2, yb, 0], [x + BW / 2, yb + BH, 0], [x + BW / 2 + 0.12, yb + BH + 0.08, 0]]))
        surf = yb + 1.72
        self.surf = surf
        # electrodes: immersed part (thins / grows) + part above the solution
        ex = (-2.95, 2.95)
        self.zn_top = Rectangle(width=0.34, height=1.2 - surf, fill_color="#9AA9BC", fill_opacity=1,
                                stroke_color=C_AN, stroke_width=3).move_to([ex[0], (1.2 + surf) / 2, 0])
        self.zn_dip = Rectangle(width=0.34, height=surf + 1.7, fill_color="#9AA9BC", fill_opacity=1,
                                stroke_color=C_AN, stroke_width=3).move_to([ex[0], (surf - 1.7) / 2, 0])
        self.b_top = Rectangle(width=0.34, height=1.2 - surf, fill_color="#B9A3A3", fill_opacity=1,
                               stroke_color=C_CAT, stroke_width=3).move_to([ex[1], (1.2 + surf) / 2, 0])
        self.b_dip = Rectangle(width=0.34, height=surf + 1.7, fill_color="#B9A3A3", fill_opacity=1,
                               stroke_color=C_CAT, stroke_width=3).move_to([ex[1], (surf - 1.7) / 2, 0])
        # salt bridge (inverted U)
        bp = [[-1.6, -1.35, 0], [-1.6, 0.95, 0], [1.6, 0.95, 0], [1.6, -1.35, 0]]
        self.bridge_path = VMobject().set_points_as_corners(bp)
        self.bridge_path.set_stroke(width=0, opacity=0)
        tube_o = VMobject(stroke_color=C_GLASSW, stroke_width=30, stroke_opacity=0.55).set_points_as_corners(bp)
        tube_i = VMobject(stroke_color="#1E293B", stroke_width=20, stroke_opacity=1).set_points_as_corners(bp)
        gel = VMobject(stroke_color="#FDE68A", stroke_width=20, stroke_opacity=0.16).set_points_as_corners(bp)
        self.bridge = VGroup(tube_o, tube_i, gel)
        # wire + voltmeter
        wp = [[ex[0], 1.2, 0], [ex[0], 2.25, 0], [ex[1], 2.25, 0], [ex[1], 1.2, 0]]
        self.wire = VMobject(stroke_color=INK, stroke_width=4).set_points_as_corners(wp)
        self.wire_path = self.wire.copy().set_stroke(opacity=0)
        mbox = RoundedRectangle(corner_radius=0.1, width=1.1, height=0.56, fill_color=C_PANEL, fill_opacity=1,
                                stroke_color=INK, stroke_width=3).move_to([0, 2.25, 0])
        self.meter = VGroup(mbox, lat("V", 26, color=INK, weight=BOLD).move_to(mbox)).set_z_index(8)
        dnum = DecimalNumber(0, num_decimal_places=2, font_size=40, color=C_CELL)
        unit = lat("V", 28, color=C_CELL, weight=BOLD)
        disp = RoundedRectangle(corner_radius=0.1, width=1.95, height=0.66, fill_color="#06120A", fill_opacity=1,
                                stroke_color=C_CELL, stroke_width=3).move_to([0, 2.98, 0])
        self.dnum, self.unit, self.disp = dnum, unit, disp

        def _read(m):
            m.set_value(self.vfn())
            VGroup(m, unit).arrange(RIGHT, buff=0.1).move_to(disp)
            col = C_CELL if abs(self.vfn() - 0.51) < 0.005 or self.vfn() < 0.505 else C_BAD
            if self.vfn() < -0.005:
                col = C_BAD
            m.set_color(col)
            unit.set_color(col)
        _read(dnum)
        dnum.add_updater(_read)
        self.readout = VGroup(disp, dnum, unit).set_z_index(8)
        # flowing things
        self.electrons = dots_on(self.wire_path, 11, C_E, 0.075, lambda: self.sfn(), z=6)
        self.cations = dots_on(self.bridge_path, 5, C_KP, 0.08, lambda: self.ion_speed, z=4)
        self.anions = dots_on(self.bridge_path, 5, C_AN_ION, 0.08, lambda: -self.ion_speed, z=4)
        self.anions.phase = 0.1
        for g in (self.cations, self.anions):
            g.set_opacity(0)
        # labels
        if exam:
            zl = lat("Zinc strip", 30, color=C_AN)
            zl.move_to([-4.85, 2.0, 0])
            za = Arrow(zl.get_bottom() + RIGHT * 0.3, self.zn_top.get_left() + DOWN * 0.15, buff=0.08, color=C_AN,
                       stroke_width=5, max_tip_length_to_length_ratio=0.25)
            bl = lat('Metal "B"', 30, color=C_CAT, weight=BOLD).move_to([4.85, 2.0, 0])
            ba = Arrow(bl.get_bottom() + LEFT * 0.3, self.b_top.get_right() + DOWN * 0.15, buff=0.08, color=C_CAT,
                       stroke_width=5, max_tip_length_to_length_ratio=0.25)
            s1 = MathTex(r"1.0\ \mathrm{M\ Zn(NO_3)_2}", font_size=36, color=INK).move_to([xs[0], yb - 0.42, 0])
            s2 = MathTex(r"1.0\ \mathrm{M\ \mathbf{B}SO_4}", font_size=36, color=INK).move_to([xs[1], yb - 0.42, 0])
            self.labels = VGroup(VGroup(zl, za), VGroup(bl, ba), s1, s2)
        else:
            zl = chem("Zn", C_AN, 40).next_to(self.zn_top, LEFT, buff=0.15).align_to(self.zn_top, UP)
            bl = MathTex(r"\mathrm{B}", font_size=44, color=C_CAT).next_to(self.b_top, RIGHT, buff=0.15).align_to(self.b_top, UP)
            s1 = MathTex(r"\mathrm{Zn^{2+}}", font_size=34, color=C_AN).move_to([xs[0], yb - 0.38, 0])
            s2 = MathTex(r"\mathrm{B^{2+}}", font_size=34, color=C_CAT).move_to([xs[1], yb - 0.38, 0])
            self.labels = VGroup(zl, bl, s1, s2)
        self.zlabel, self.blabel = self.labels[0], self.labels[1]
        arrows = VGroup()
        for x in (-1.75, 1.75):
            a = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=C_E, stroke_width=5, max_tip_length_to_length_ratio=0.35)
            e = MathTex("e^-", font_size=34, color=C_E).next_to(a, LEFT, buff=0.08)
            arrows.add(VGroup(e, a).move_to([x, 2.62, 0]))
        self.e_arrows = arrows
        ki = VGroup(MathTex(r"\mathrm{K^+}", font_size=30, color=C_KP),
                    Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=C_KP, stroke_width=4, max_tip_length_to_length_ratio=0.4)
                    ).arrange(RIGHT, buff=0.06).move_to([0.55, 0.45, 0])
        ni = VGroup(Arrow(RIGHT * 0.3, LEFT * 0.3, buff=0, color=C_AN_ION, stroke_width=4, max_tip_length_to_length_ratio=0.4),
                    MathTex(r"\mathrm{NO_3^-}", font_size=30, color=C_AN_ION)).arrange(RIGHT, buff=0.06).move_to([-0.55, -0.15, 0])
        self.ion_lbl = VGroup(ki, ni)
        self.vessels = VGroup(sols, glass)
        self.electrodes = VGroup(self.zn_top, self.zn_dip, self.b_top, self.b_dip)
        self.ion_lbl.set_opacity(0)
        self.add(sols, self.bridge, self.bridge_path, glass, self.electrodes, self.wire, self.wire_path,
                 self.ion_lbl, self.electrons, self.cations, self.anions, self.meter, self.readout, self.labels, self.e_arrows)
        self.sols = sols

    def place(self, pos_scale):
        pos, s = pos_scale
        self.scale(s)
        self.shift(pos - self.get_center())
        return self


# ------------------------------------------------------------------ mnemonic animals
def ox(s=1.0):
    head = Ellipse(width=1.05, height=1.0, fill_color="#92400E", fill_opacity=1, stroke_color="#451A03", stroke_width=3)
    horns = VGroup(*[ArcBetweenPoints(np.array([0.38 * k, 0.32, 0]), np.array([0.85 * k, 0.75, 0]), angle=-0.9 * k)
                     .set_stroke("#F5F5F4", 9) for k in (-1, 1)])
    ears = VGroup(*[Ellipse(width=0.42, height=0.2, fill_color="#B45309", fill_opacity=1, stroke_color="#451A03",
                            stroke_width=2).rotate(-0.35 * k).move_to(np.array([0.6 * k, 0.15, 0])) for k in (-1, 1)])
    snout = Ellipse(width=0.72, height=0.42, fill_color="#E7B98A", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.27)
    nost = VGroup(*[Dot(np.array([0.14 * k, -0.27, 0]), radius=0.045, color="#451A03") for k in (-1, 1)])
    eyes = VGroup(*[VGroup(Dot(np.array([0.22 * k, 0.12, 0]), radius=0.08, color=WHITE),
                           Dot(np.array([0.22 * k, 0.11, 0]), radius=0.042, color=BLACK)) for k in (-1, 1)])
    return VGroup(horns, ears, head, snout, nost, eyes).scale(s)


def cat(s=1.0):
    ears = VGroup(*[Polygon([0.12 * k, 0.32, 0], [0.48 * k, 0.32, 0], [0.4 * k, 0.78, 0], fill_color="#DC2626",
                            fill_opacity=1, stroke_color="#7F1D1D", stroke_width=3) for k in (-1, 1)])
    inner = VGroup(*[Polygon([0.2 * k, 0.38, 0], [0.42 * k, 0.38, 0], [0.38 * k, 0.65, 0], fill_color="#FDA4AF",
                             fill_opacity=1, stroke_width=0) for k in (-1, 1)])
    face = Circle(radius=0.5, fill_color="#EF4444", fill_opacity=1, stroke_color="#7F1D1D", stroke_width=3)
    eyes = VGroup(*[VGroup(Ellipse(width=0.17, height=0.22, fill_color=C_ACC, fill_opacity=1, stroke_width=0),
                           Ellipse(width=0.05, height=0.18, fill_color=BLACK, fill_opacity=1, stroke_width=0))
                    .move_to(np.array([0.19 * k, 0.08, 0])) for k in (-1, 1)])
    nose = Triangle(fill_color="#FDA4AF", fill_opacity=1, stroke_width=0).scale(0.06).rotate(PI).move_to(DOWN * 0.08)
    wh = VGroup(*[Line(np.array([0.12 * k, -0.12 + 0.06 * j, 0]), np.array([0.62 * k, -0.18 + 0.12 * j, 0]),
                       stroke_width=2, color=WHITE) for k in (-1, 1) for j in (-1, 0, 1)])
    return VGroup(ears, inner, face, eyes, nose, wh).scale(s)


VERDICT = {"A": False, "B": False, "C": False, "D": True}
WRONG_WHY = {"A": r"0.51+0.76", "B": r"0.76-0.51", "C": None}


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ question card (text + LaTeX, figure redrawn separately)
    @staticmethod
    def stem_parts():
        raw = re.sub(r"\[IMG:[^\]]*\]", " ", Q["stem"].replace("﻿", ""))
        i = raw.index("($")
        text = " ".join(raw[:i].split())
        given = raw[i:].strip()[1:-1].strip()              # "$E^\circ_{...} = -0.76$ V"
        tex = given.replace("$ V", r"\ \mathrm{V}").replace("$", "")
        return text, r"\left(" + tex + r"\right)"

    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        f_body, f_opt = round(L["body"] * k), round(L["opt"] * k)
        badge = self.badge(self.BADGE)
        text, given = self.stem_parts()
        lines = wrap(text, W, f_body, weight=BOLD)
        for w, col in (("Zn", C_AN), ("'B'", C_CAT), ("0.51 V", C_CELL)):
            for line in lines:
                g = find_word(line, w)
                if g is not None:
                    g.set_color(col)
        gv = MathTex(given, font_size=f_body * 1.25)
        self.given = gv
        stem = VGroup(*lines, gv).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        self.q_hl = VGroup()
        rows = VGroup()
        for letter, t in q["options"].items():
            lt = lat(letter, f_opt + 6, color=C_ACCENT, weight=BOLD)
            body = VGroup(MathTex(t.replace("$ V", r"\ \mathrm{V}").replace("$", ""), font_size=f_opt * 1.95))
            h = max(body.height + 0.3, 0.74)
            box = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.32 if PORTRAIT else 0.42).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        rows.arrange(DOWN, buff=0.12 if PORTRAIT else 0.14)
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.28 if PORTRAIT else 0.32)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        return card

    def show_options(self, c, start=0.02, span=0.92):
        for i, row in enumerate(self.opts):
            c.until(at(c, start + span * i / 4, win=0.9) - 0.05)
            self.sfx("pop", -14)
            rt = min(0.5, c.dur * span / 4 * 0.8)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=rt * 0.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=rt * 0.5)
        self.wait(max(0, c.left(0.2)))

    # ------------------------------------------------------------------ hook: the meter reads 0.51 V, B is a mystery
    def beat_hook(self, c):
        cell = Cell().place(G["hook_cell"])
        title = MathTex(r"E^\circ_{\mathrm{B}}", "=", "?", font_size=96 if PORTRAIT else 90)
        title[0].set_color(C_CAT); title[2].set_color(C_ACC)
        title.move_to(UP * G["hook_title"] + RIGHT * L["cx"])
        qm = lat("?", 70, color=C_ACC, weight=BOLD).next_to(cell.b_top, UP, buff=0.12)
        self.sfx("whoosh", -8)
        self.play(FadeIn(cell, scale=0.94), FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.1))
        cell.speed = 0.09
        self.play(cell.volts.animate.set_value(0.51), run_time=c.t(0.25), rate_func=rush_from)
        self.sfx("ding", -12)
        self.play(Indicate(cell.readout, color=C_CELL, scale_factor=1.15), FadeIn(qm, scale=0.4),
                  run_time=c.t(0.2))
        self.play(Wiggle(qm), Wiggle(title[2]), run_time=c.left(0.7))
        self.hook = VGroup(cell, title, qm)

    # ------------------------------------------------------------------ question: the exam figure, redrawn
    def beat_figure(self, c):
        text, _ = self.stem_parts()
        head = lat(text.split(":")[0] + ":", 30 if PORTRAIT else 34, weight=BOLD).move_to(UP * G["exam_head"] + RIGHT * L["cx"])
        fit(head)
        cell = Cell(exam=True).place(G["exam_cell"])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(FadeIn(cell.vessels), run_time=c.t(0.1))
        self.play(FadeIn(cell.electrodes, shift=DOWN * 0.2), FadeIn(cell.labels[0]), run_time=c.t(0.1))
        self.play(FadeIn(cell.labels[1]), FadeIn(cell.labels[2:]), Create(cell.bridge), run_time=c.t(0.1))
        self.play(Create(cell.wire), FadeIn(cell.meter, scale=0.6), run_time=c.t(0.1))
        c.until(at(c, 0.5) - 0.1)
        self.play(FadeIn(cell.e_arrows, shift=RIGHT * 0.2), FadeIn(cell.electrons), FadeIn(cell.readout), run_time=c.t(0.08))
        self.add(cell)
        cell.speed = 0.09
        self.play(cell.volts.animate.set_value(0.51), run_time=c.t(0.14))
        self.play(Indicate(cell.readout, color=C_CELL), run_time=c.left(0.6))
        self.fig = VGroup(head, cell)

    def beat_q2(self, c):
        self.build_question(Q)
        self.play(FadeOut(self.fig, shift=UP * 0.3), run_time=c.t(0.06))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem[:-1]), run_time=c.t(0.25))
        self.play(Write(self.given), run_time=c.t(0.15))
        self.play(Indicate(self.given, color=C_AN, scale_factor=1.08), run_time=c.t(0.12))
        c.until(at(c, 0.6) - 0.1)
        self.play(Indicate(self.q_stem[-2], color=C_CAT, scale_factor=1.05), run_time=c.left(0.6))

    # ------------------------------------------------------------------ trap: just add the numbers?
    def beat_trap(self, c):
        A = self.opts[0]
        stem = self.q_stem
        fs = 50 if PORTRAIT else 64
        eq = MathTex("0.51", "+", "0.76", "=", "1.27", r"\,?", font_size=fs)
        eq[0].set_color(C_CELL); eq[2].set_color(C_AN); eq[4].set_color(C_ACC); eq[5].set_color(C_ACC)
        eq.move_to(stem)
        bg = BackgroundRectangle(eq, color=BG, fill_opacity=0.85, buff=0.25)
        self.play(stem.animate.set_opacity(0.18), FadeIn(bg), Write(eq[:3]), run_time=c.t(0.25))
        self.play(Write(eq[3:5]), run_time=c.t(0.12))
        arr = Arrow(eq[4].get_bottom(), A[2].get_top() + RIGHT * 0.3, buff=0.1, color=C_ACC, stroke_width=6)
        self.play(GrowArrow(arr), A[0].animate.set_stroke(C_ACC, width=5), run_time=c.t(0.14))
        c.until(at(c, 0.78) - 0.1)
        self.sfx("boing", -12)
        self.play(FadeIn(eq[5], scale=0.4), Wiggle(A), run_time=c.left(0.7))
        self.trap_grp = VGroup(bg, eq, arr)

    # ------------------------------------------------------------------ the cell in action
    def build_lab(self):
        self.cell = Cell().place(G["lab"])
        self.cell.e_arrows.set_opacity(1)

    def beat_flow(self, c):
        cell = self.cell
        self.play(FadeIn(cell, scale=0.95), run_time=c.t(0.12))
        cell.volts.set_value(0.51)
        self.play(Indicate(cell.e_arrows, color=WHITE, scale_factor=1.25), run_time=c.t(0.18))
        c.until(at(c, 0.35) - 0.1)
        cell.speed = 0.1
        # one electron, highlighted, from Zn to B
        lead = Dot(radius=0.11, color=WHITE).set_z_index(9).move_to(cell.wire_path.get_start())
        glow = lead.copy().set_color(C_E).scale(2.0).set_opacity(0.35)
        self.add(glow)
        self.play(MoveAlongPath(lead, cell.wire_path), MoveAlongPath(glow, cell.wire_path), run_time=c.t(0.4),
                  rate_func=linear)
        self.play(Flash(cell.b_top.get_top(), color=C_CAT), FadeOut(lead), FadeOut(glow), run_time=c.left(0.6))

    def eq_spots(self):
        cell = self.cell
        if PORTRAIT:
            return (np.array([L["cx"], G["eq_rows"][0], 0]), np.array([L["cx"], G["eq_rows"][1], 0]))
        y = cell.vessels.get_bottom()[1] - 0.82
        return (np.array([cell.sols[0].get_x(), y, 0]), np.array([cell.sols[1].get_x(), y, 0]))

    def half_row(self, which):
        fs = G["eq_font"]
        if which == "an":
            eq = ctex([(r"\mathrm{Zn}", C_AN), (r"\rightarrow", INK), (r"\mathrm{Zn^{2+}}", C_AN), ("+", INK), ("2e^-", C_E)], fs)
            t = tag("ANODE · oxidation", C_AN, G["tag_font"])
        else:
            eq = ctex([(r"\mathrm{B^{2+}}", C_CAT), ("+", INK), ("2e^-", C_E), (r"\rightarrow", INK), (r"\mathrm{B}", C_CAT)], fs)
            t = tag("CATHODE · reduction", C_CAT, G["tag_font"])
        spot = self.eq_spots()[0 if which == "an" else 1]
        if PORTRAIT:
            row = VGroup(t, eq).arrange(RIGHT, buff=0.25)
            fit(row, L["max_w"]).move_to(spot)
        else:
            eq.move_to(spot)
            x = G["sides"][0 if which == "an" else 1]
            t.move_to(np.array([x, self.cell.zn_top.get_y() + 0.3, 0]))
        return eq, t

    def ions_out(self, which, n=6):
        """Zn²⁺ leaving the thinning Zn strip (which='an'), or B²⁺ landing on the growing B strip ('cat')."""
        cell = self.cell
        rng = np.random.default_rng(5 if which == "an" else 9)
        sol = cell.sols[0 if which == "an" else 1]
        dip = cell.zn_dip if which == "an" else cell.b_dip
        col = C_AN if which == "an" else C_CAT
        r = 0.075 * cell.width / 7.4
        x0, x1 = sol.get_left()[0] + 0.15, sol.get_right()[0] - 0.15
        y0, y1 = sol.get_bottom()[1] + 0.12, sol.get_top()[1] - 0.12
        bx = cell.bridge_path.get_left()[0] if which == "an" else cell.bridge_path.get_right()[0]
        ions, starts, ends = VGroup(), [], []
        for k in range(n):
            y = dip.get_bottom()[1] + (k + 0.5) / n * dip.height
            side = 1 if which == "an" else -1      # Zn strip is left in its beaker: ions go right; B strip: come from left
            surface = np.array([dip.get_x() + side * dip.width / 2, y, 0])
            while True:
                p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
                if abs(p[0] - bx) > 0.2 and abs(p[0] - dip.get_x()) > 0.3:
                    break
            starts.append(surface if which == "an" else p)
            ends.append(p if which == "an" else surface)
            ions.add(VGroup(Circle(radius=r * 1.5, fill_color=col, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1.5),
                            MathTex("+", font_size=14 * cell.width / 7.4 * 1.6, color=BG)).move_to(starts[-1]).set_z_index(5))
        return ions, ends

    def beat_anode(self, c):
        cell = self.cell
        eq, t = self.half_row("an")
        ions, ends = self.ions_out("an")
        self.play(Write(eq), run_time=c.t(0.2))
        self.add(ions)
        self.play(*[ion.animate.move_to(e) for ion, e in zip(ions, ends)], run_time=c.t(0.2))
        c.until(at(c, 0.42) - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(t, scale=0.7), Indicate(cell.zn_top, color=C_AN), run_time=c.t(0.14))
        c.until(at(c, 0.72) - 0.1)
        self.play(cell.zn_dip.animate.stretch(0.42, 0), run_time=c.left(0.7))
        self.an_grp = VGroup(eq, t, ions)

    def beat_cathode(self, c):
        cell = self.cell
        eq, t = self.half_row("cat")
        ions, ends = self.ions_out("cat")
        self.play(FadeIn(ions), Write(eq), run_time=c.t(0.2))
        self.play(*[ion.animate.move_to(e).scale(0.6) for ion, e in zip(ions, ends)], run_time=c.t(0.2))
        self.play(FadeOut(ions, scale=0.3), cell.b_dip.animate.stretch(1.35, 0), run_time=c.t(0.1))
        c.until(at(c, 0.55) - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(t, scale=0.7), Indicate(cell.b_top, color=C_CAT), run_time=c.t(0.12))
        self.play(cell.b_dip.animate.stretch(1.35, 0), run_time=c.left(0.7))
        self.cat_grp = VGroup(eq, t)

    def beat_bridge(self, c):
        cell = self.cell
        lbl = cell.ion_lbl
        self.play(Indicate(cell.bridge, color=C_KP, scale_factor=1.03), run_time=c.t(0.15))
        cell.ion_speed = 0.09
        self.play(cell.cations.animate.set_opacity(1), cell.anions.animate.set_opacity(1), run_time=c.t(0.12))
        self.play(lbl[0].animate.set_opacity(1), run_time=c.t(0.15))
        self.play(lbl[1].animate.set_opacity(1), run_time=c.t(0.15))
        self.wait(max(0, c.left(0.3)))

    def beat_mnemonic(self, c, quick=False):
        cell = self.cell
        o, k = ox(G["animal_s"]), cat(G["animal_s"])
        if PORTRAIT:
            o.move_to(G["animals"][0]); k.move_to(G["animals"][1])
        else:
            o.move_to(np.array([G["sides"][0], cell.zn_dip.get_y() - 0.35, 0]))
            k.move_to(np.array([G["sides"][1], cell.b_dip.get_y() - 0.35, 0]))
        ol = lat("AN OX", 34, color=C_AN, weight=BOLD).next_to(o, DOWN, buff=0.18)
        kl = lat("RED CAT", 34, color=C_CAT, weight=BOLD).next_to(k, DOWN, buff=0.18)
        sgn_a = MathTex("-", font_size=60, color=C_AN).next_to(cell.zn_top, UP, buff=0.05).shift(LEFT * 0.35)
        sgn_c = MathTex("+", font_size=54, color=C_CAT).next_to(cell.b_top, UP, buff=0.05).shift(RIGHT * 0.35)
        T = (lambda f: c.t(f)) if not quick else (lambda f: c.t(f * 0.5))
        if not quick:
            c.until(at(c, 0.3) - 0.15)
        self.sfx("boing", -12)
        self.play(FadeIn(o, shift=UP * 0.3, scale=0.5), Write(ol), run_time=T(0.14))
        self.sfx("pop", -10)
        self.play(FadeIn(k, shift=UP * 0.3, scale=0.5), Write(kl), run_time=T(0.14))
        if quick:
            self.play(Wiggle(k), FadeIn(sgn_a), FadeIn(sgn_c), run_time=T(0.12))
            self.animals = VGroup(o, k, ol, kl, sgn_a, sgn_c)
            return
        c.until(at(c, 0.62) - 0.1)
        if not PORTRAIT:
            olt = VGroup(lat("ANode", 22, color=C_AN, weight=BOLD), lat("= OXidation", 22, color=INK)).arrange(RIGHT, buff=0.08)
            klt = VGroup(lat("REDuction", 22, color=C_CAT, weight=BOLD), lat("= CAThode", 22, color=INK)).arrange(RIGHT, buff=0.08)
            olt.next_to(ol, DOWN, buff=0.12); klt.next_to(kl, DOWN, buff=0.12)
            self.play(FadeIn(olt), FadeIn(sgn_a), Wiggle(o), run_time=c.t(0.14))
            self.play(FadeIn(klt), FadeIn(sgn_c), Wiggle(k), run_time=c.left(0.7))
            self.animals = VGroup(o, k, ol, kl, olt, klt, sgn_a, sgn_c)
        else:
            self.play(FadeIn(sgn_a), Wiggle(o), run_time=c.t(0.14))
            self.play(FadeIn(sgn_c), Wiggle(k), run_time=c.left(0.7))
            self.animals = VGroup(o, k, ol, kl, sgn_a, sgn_c)

    # ------------------------------------------------------------------ the board: formula + potential ladder + live readout
    def to_board(self, rt, keep=()):
        cell = self.cell
        extras = [m for m in self.mobjects if m is not cell and m is not self._sub and m not in keep]
        for m in extras:
            m.suspend_updating()
        pos, s = G["mini"]
        cell.ion_lbl.set_opacity(0)
        self.play(*[FadeOut(m) for m in extras], cell.animate.scale(s / G["lab"][1]).move_to(pos), run_time=rt)
        for m in extras:
            self.remove(m)

    def build_board(self):
        self.eB = ValueTracker(E_ZN)
        eB = self.eB
        y0, y1 = G["lad_y"]
        X = G["lad_x"]
        k = (y1 - y0) / 3.0
        Y = lambda v: y0 + (v + 1.5) * k
        self.Y = Y
        axis = Line(np.array([X, Y(-1.5) - 0.15, 0]), np.array([X, Y(1.5) + 0.2, 0]), color=DIM, stroke_width=4)
        ticks = VGroup()
        for v in np.arange(-1.5, 1.51, 0.5):
            tk = Line(np.array([X - 0.1, Y(v), 0]), np.array([X + 0.1, Y(v), 0]), color=DIM, stroke_width=3)
            lb = MathTex(f"{v:+.1f}".replace("+0.0", "0").replace("+", "+"), font_size=G["lad_font"], color=DIM)
            lb.next_to(tk, LEFT, buff=0.12)
            ticks.add(VGroup(tk, lb))
        head = MathTex(r"E^\circ\ (\mathrm{V})", font_size=G["lad_font"] + 6, color=DIM).next_to(axis, UP, buff=0.1)
        if PORTRAIT:
            head.next_to(axis.get_end(), RIGHT, buff=0.15).shift(DOWN * 0.05)
        zdot = Dot(np.array([X, Y(E_ZN), 0]), radius=0.1, color=C_AN).set_z_index(5)
        zbar = Line(np.array([X - 0.28, Y(E_ZN), 0]), np.array([X + 0.28, Y(E_ZN), 0]), color=C_AN, stroke_width=6)
        zlb = VGroup(chem(r"Zn^{2+}/Zn", C_AN, G["lab_font"] + 4), MathTex("-0.76", font_size=G["lab_font"] + 4, color=C_AN)
                     ).arrange(RIGHT, buff=0.2).next_to(zbar, RIGHT, buff=0.15)
        ztag = tag("anode", C_AN, G["lab_font"] - 8).next_to(zlb, RIGHT, buff=0.15)
        if PORTRAIT:
            ztag.next_to(zlb, DOWN, buff=0.08, aligned_edge=LEFT)
        self.zn_mark = VGroup(zbar, zdot, zlb, ztag)
        bdot = Dot(radius=0.11, color=C_CAT).set_z_index(6)
        bbar = Line(LEFT * 0.28, RIGHT * 0.28, color=C_CAT, stroke_width=6)
        bname = MathTex(r"\mathrm{B^{2+}/B}", font_size=G["lab_font"] + 4, color=C_CAT)
        bnum = DecimalNumber(E_ZN, num_decimal_places=2, font_size=G["lab_font"] + 4, color=C_CAT)
        blab = VGroup(bname, bnum)

        def _bm(m):
            v = eB.get_value()
            bdot.move_to(np.array([X, Y(v), 0]))
            bbar.move_to(np.array([X, Y(v), 0]))
            bnum.set_value(v)
            blab.arrange(RIGHT, buff=0.2).next_to(bbar, RIGHT, buff=0.15)
            if v > E_ZN - 0.01 and v - E_ZN < 0.3:      # keep the B label above the Zn label while they are close
                blab.set_y(max(Y(v), Y(E_ZN) + 0.42 + (0.12 if PORTRAIT else 0.18)))
        bm = VGroup(bbar, bdot, blab)
        bm.add_updater(_bm)
        _bm(bm)
        self.b_mark = bm
        AX = X - (1.15 if PORTRAIT else 1.2)

        def _gap():
            v = eB.get_value()
            a, b = np.array([AX, Y(E_ZN), 0]), np.array([AX, Y(v), 0])
            col = C_CELL if v >= E_ZN - 1e-3 else C_BAD
            if abs(b[1] - a[1]) < 0.12:
                return VGroup(Line(a, a + UP * 0.001, stroke_width=0))
            ln = Line(a, b, color=col, stroke_width=6)
            tip = Triangle(fill_color=col, fill_opacity=1, stroke_width=0).scale(0.11)
            if b[1] < a[1]:
                tip.rotate(PI)
            tip.move_to(b)
            dash = DashedLine(np.array([AX, Y(v), 0]), np.array([X, Y(v), 0]), color=col, stroke_width=2, dash_length=0.06)
            base = DashedLine(np.array([AX, Y(E_ZN), 0]), np.array([X, Y(E_ZN), 0]), color=C_AN, stroke_width=2, dash_length=0.06)
            return VGroup(ln, tip, dash, base)
        self.gap = always_redraw(_gap)
        gnum = DecimalNumber(0, num_decimal_places=2, font_size=G["lab_font"] + 6, color=C_CELL)

        def _gn(m):
            v = eB.get_value()
            m.set_value(v - E_ZN)
            m.set_color(C_CELL if abs(v - E_B) < 0.01 or E_ZN <= v <= E_B else C_BAD)
            m.next_to(np.array([AX, (Y(v) + Y(E_ZN)) / 2, 0]), LEFT, buff=0.12)
            m.set_opacity(1 if abs(v - E_ZN) > 0.08 else 0)
        gnum.add_updater(_gn)
        _gn(gnum)
        self.gnum = gnum
        self.ladder = VGroup(axis, ticks, head)
        # formula + live readout row
        self.formula = formula_tex(G["f_font"]).move_to(G["formula"])
        fit(self.formula, L["max_w"] if PORTRAIT else 6.2)
        fs = G["r_font"]
        r_l = MathTex(r"E^\circ_{\text{cell}}", "=", font_size=fs); r_l[0].set_color(C_CELL)
        r_b = DecimalNumber(E_ZN, num_decimal_places=2, font_size=fs, color=C_CAT)
        r_m = MathTex(r"-\,(-0.76)", "=", font_size=fs); r_m[0].set_color(C_AN)
        r_c = DecimalNumber(0, num_decimal_places=2, font_size=fs, color=C_CELL)
        r_v = MathTex(r"\mathrm{V}", font_size=fs, color=C_CELL)
        row = VGroup(r_l, r_b, r_m, r_c, r_v)
        anchor = G["readout"]

        def _row(m):
            v = eB.get_value()
            r_b.set_value(v)
            r_c.set_value(v - E_ZN)
            col = C_CELL if (E_ZN <= v <= E_B + 0.005) else C_BAD
            r_c.set_color(col); r_v.set_color(col)
            m.arrange(RIGHT, buff=0.14)
            m.move_to(anchor)
        row.add_updater(_row)
        _row(row)
        self.readrow = row

    def link_cell(self):
        """mini cell's voltmeter and electron speed follow the ladder: E°cell = E°B − E°Zn."""
        cell = self.cell
        cell.vfn = lambda: self.eB.get_value() - E_ZN
        cell.sfn = lambda: 0.1 * (self.eB.get_value() - E_ZN) / 0.51

    def beat_formula(self, c):
        self.to_board(c.t(0.18))
        self.build_board()
        f = self.formula
        self.play(Write(f[0:2]), run_time=c.t(0.18))
        c.until(at(c, 0.45) - 0.1)
        self.play(Write(f[2]), Indicate(self.cell.b_top, color=C_CAT), run_time=c.t(0.16))
        self.play(Write(f[3:]), Indicate(self.cell.zn_top, color=C_AN), run_time=c.t(0.16))
        self.play(Circumscribe(f, color=C_ACC), run_time=c.left(0.7))

    def beat_ladder(self, c, rt_in=None):
        self.play(Create(self.ladder[0]), FadeIn(self.ladder[1:]), run_time=rt_in or c.t(0.14))
        self.sfx("pop", -12)
        self.play(FadeIn(self.zn_mark, shift=RIGHT * 0.2), run_time=c.t(0.1))
        self.eB.set_value(E_ZN)
        self.link_cell()
        self.add(self.gap)
        self.play(FadeIn(self.b_mark), FadeIn(self.readrow), run_time=c.t(0.08))
        self.add(self.gnum)
        c.until(at(c, 0.55) - 0.1)
        self.play(self.eB.animate.set_value(E_B), run_time=c.t(0.3), rate_func=smooth)
        self.sfx("ding", -10)
        self.play(Indicate(self.gnum, color=C_CELL, scale_factor=1.4), Indicate(self.cell.readout, color=C_CELL),
                  run_time=c.left(0.7))

    def beat_solve(self, c, quick=False):
        fs = G["r_font"] + 2
        l1 = ctex([("0.51", C_CELL), ("=", INK), (r"E^\circ_{\mathrm{B}}", C_CAT), ("-", INK), (r"(-0.76)", C_AN)], fs)
        l2 = ctex([(r"E^\circ_{\mathrm{B}}", C_CAT), ("=", INK), ("0.51", C_CELL), ("-", INK), ("0.76", C_AN), ("=", INK),
                   (r"-0.25\ \mathrm{V}", C_CAT)], fs)
        l1.move_to(np.array([G["readout"][0], G["solve"][0], 0]))
        l2.move_to(np.array([G["readout"][0], G["solve"][1], 0]))
        for m in (l1, l2):
            fit(m, L["max_w"] if PORTRAIT else 6.4)
        out = []
        if self.readrow in self.mobjects:
            self.readrow.suspend_updating()
            out = [FadeOut(self.readrow, shift=UP * 0.2)]
        self.play(*out, Write(l1), run_time=c.t(0.25 if not quick else 0.2))
        c.until(at(c, 0.42) - 0.1)
        self.play(Write(l2[:6]), run_time=c.t(0.22))
        c.until(at(c, 0.7) - 0.1)
        self.sfx("sparkle", -8)
        self.play(Write(l2[6]), run_time=c.t(0.1))
        box = SurroundingRectangle(l2[6], color=C_ACC, buff=0.1, corner_radius=0.08)
        ni = tag("≈ Ni", C_CAT, G["lab_font"] - 6).next_to(self.b_mark[2], RIGHT, buff=0.15)
        self.play(Create(box), Flash(self.b_mark[1], color=C_CAT), FadeIn(ni, shift=LEFT * 0.1), run_time=c.left(0.6))
        self.solve_grp = VGroup(l1, l2, box)
        self.ni = ni

    def beat_whatif(self, c):
        eB, cell = self.eB, self.cell
        self.play(FadeOut(self.ni), run_time=0.2)
        lbl = tag("A?", C_ACC, G["lab_font"] - 4)
        lbl.add_updater(lambda m: m.next_to(self.b_mark[2], RIGHT, buff=0.15))
        self.add(lbl)
        self.play(eB.animate.set_value(1.27), run_time=c.t(0.16))
        self.sfx("wrong", -10)
        xa = x_mark(r=0.2).next_to(cell.readout, RIGHT, buff=0.15)
        self.play(FadeIn(xa, scale=0.5), Wiggle(cell.readout), Indicate(self.gnum, color=C_BAD), run_time=c.t(0.18))
        c.until(at(c, 0.5) - 0.1)
        self.remove(lbl)
        lbl2 = tag("C?", C_ACC, G["lab_font"] - 4)
        lbl2.add_updater(lambda m: m.next_to(self.b_mark[2], RIGHT, buff=0.15))
        self.add(lbl2)
        self.play(FadeOut(xa), eB.animate.set_value(-1.27), run_time=c.t(0.16))
        self.sfx("boing", -10)
        rev = VGroup(MathTex("e^-", font_size=36, color=C_BAD),
                     Arrow(RIGHT * 0.4, LEFT * 0.4, buff=0, color=C_BAD, stroke_width=6)).arrange(RIGHT, buff=0.08)
        rev.next_to(cell.readout, DOWN, buff=0.08).set_z_index(10)
        xc = x_mark(r=0.2).next_to(rev, RIGHT, buff=0.12)
        self.play(FadeIn(rev, shift=LEFT * 0.3), FadeIn(xc, scale=0.5), Wiggle(cell.e_arrows), run_time=c.t(0.16))
        c.until(at(c, 0.86) - 0.6)
        self.remove(lbl2)
        self.play(FadeOut(rev), FadeOut(xc), eB.animate.set_value(E_B), run_time=min(0.6, c.left(0.6)))
        ok = check_mark(r=0.2).next_to(self.b_mark[2], RIGHT, buff=0.15)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.5), run_time=min(0.3, c.left(0.8)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        chips = {}
        fs = 26 if PORTRAIT else 30
        for letter in ("A", "B", "C"):
            i = "ABCD".index(letter)
            if WRONG_WHY[letter]:
                ch = MathTex(WRONG_WHY[letter], font_size=fs, color=C_BAD)
            else:
                ch = VGroup(lat("AN", fs - 6, color=C_AN, weight=BOLD), MathTex(r"\leftrightarrow", font_size=fs, color=C_BAD),
                            lat("CAT", fs - 6, color=C_CAT, weight=BOLD)).arrange(RIGHT, buff=0.08)
            ch.next_to(self.opts[i][2], RIGHT, buff=0.45).set_z_index(12)
            bg = BackgroundRectangle(ch, color=C_CARD, fill_opacity=1, buff=0.06).set_z_index(11)
            chips[letter] = VGroup(bg, ch)
        for k, letter in enumerate(("A", "B", "C")):
            i = "ABCD".index(letter)
            c.until(at(c, (0.02, 0.3, 0.6)[k]))
            self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_BAD),
                      FadeIn(chips[letter], shift=LEFT * 0.2), run_time=0.5)
        self.wait(max(0, c.left(0.3)))

    def tip_body(self):
        f = 36 if PORTRAIT else 42
        r1 = ctex([("e^-", C_E), (r"\ \text{arrow}\ \rightarrow\ ", INK), (r"\text{cathode}", C_CAT)], f)
        r2 = formula_tex(f)
        r3 = VGroup(lat("AN OX", f - 8, color=C_AN, weight=BOLD), lat("·", f - 8, color=DIM),
                    lat("RED CAT", f - 8, color=C_CAT, weight=BOLD)).arrange(RIGHT, buff=0.25)
        return [r1, r2, r3]


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.hook[0].suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(self.hook)
            self.beat_brand(c)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_figure(c)
        with self.cue("q2") as c:
            self.fig[1].suspend_updating()
            self.beat_q2(c)
            self.remove(self.fig)
        with self.cue("opts", subtitle=False) as c:
            self.show_options(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("flow") as c:
            self.clear(c.t(0.06))
            self.q_stem.set_opacity(1)
            self.opts[0][0].set_stroke(DIM, width=2.5)
            self.build_lab()
            self.beat_flow(c)
        with self.cue("anode") as c:
            self.beat_anode(c)
        with self.cue("cathode") as c:
            self.beat_cathode(c)
        with self.cue("bridge") as c:
            self.beat_bridge(c)
        with self.cue("mnemonic") as c:
            self.beat_mnemonic(c)
        with self.cue("formula") as c:
            self.beat_formula(c)
        with self.cue("ladder") as c:
            self.beat_ladder(c)
        with self.cue("solve") as c:
            self.beat_solve(c)
        with self.cue("whatif") as c:
            self.beat_whatif(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "Polymers · ፖሊመሮች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.hook[0].suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_stem), run_time=c.t(0.12))
            self.play(Indicate(self.given, color=C_AN, scale_factor=1.08), run_time=c.t(0.12))
            self.show_options(c, start=0.4, span=0.55)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_flow") as c:
            self.clear(0.25)
            self.build_lab()
            cell = self.cell
            cell.volts.set_value(0.51)
            self.play(FadeIn(cell, scale=0.95), run_time=c.t(0.06))
            cell.speed = 0.12
            self.play(Indicate(cell.e_arrows, color=WHITE, scale_factor=1.25), run_time=c.t(0.12))
            self.play(cell.zn_dip.animate.stretch(0.5, 0), cell.b_dip.animate.stretch(1.7, 0), run_time=c.t(0.12))
            c.until(at(c, 0.3) - 0.1)
            self.beat_mnemonic(c, quick=True)
            c.until(at(c, 0.68) - 0.1)
            f = formula_tex(40).move_to(G["tt_formula"])
            fit(f)
            self.play(Write(f), run_time=c.t(0.16))
            self.play(Circumscribe(f, color=C_ACC), run_time=c.left(0.7))
        with self.cue("solve") as c:
            self.to_board(c.t(0.08))
            self.build_board()
            self.play(FadeIn(self.formula), Create(self.ladder[0]), FadeIn(self.ladder[1:]), FadeIn(self.zn_mark),
                      run_time=c.t(0.08))
            self.link_cell()
            self.add(self.gap)
            self.play(FadeIn(self.b_mark), run_time=c.t(0.04))
            self.add(self.gnum)
            self.play(self.eB.animate.set_value(E_B), run_time=c.t(0.18), rate_func=smooth)
            self.beat_solve(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("next") as c:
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
