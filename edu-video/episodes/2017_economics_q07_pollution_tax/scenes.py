"""2017 E.C. Economics · Question 7 — a firm pollutes a river: which policy fixes the market failure?

Answer A (a Pigouvian tax). The factory pays only its private cost (MPC); the damage downstream (dead fish, ruined
crops) is an external cost nobody charges it for, so society's true cost is MSC = MPC + external cost. The market
produces where D meets MPC (too much); the efficient output is where D meets MSC. A per-unit tax equal to the
external cost lifts MPC onto MSC and output falls to the efficient level.
    B subsidy  → private cost falls → output and pollution RISE (the tempting "government help" trap)
    C encourage → more output → more pollution
    D renting the polluted river → nobody pays for the damage, pollution goes on

The picture: a live river panel (factory, waste pipe, a brown plume whose length follows output Q, fish that vanish
and crops that wither as Q grows, a live "Q =" readout) beside a P–Q graph that shares the same Q:
    D (= MSB): P = 100 − Q      MPC: P = 20 + Q      external cost 20 / unit → MSC: P = 40 + Q
    market   D = MPC → Q 40, P 60      efficient   D = MSC → Q* 30, P 70     over-production triangle (30,70)(40,60)(40,80)
    tax 20   → MPC + tax = MSC → Q 30        subsidy 20 → MPC − 20 → Q 50 (triangle grows)
A per-unit cost bar (MPC 60 + uncounted external cost 20) bridges the river to the graph.
Colours: demand blue · private cost (MPC) orange · external cost / MSC / damage rose · tax emerald · subsidy pink ·
river cyan → brown · efficient point white.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # demand (= marginal social benefit) — blue
C_PC = "#FB923C"      # private cost MPC — orange
C_EXT = "#FB7185"     # external cost / MSC / damage — rose
C_TAX = "#34D399"     # tax — emerald
C_SUBS = "#F472B6"    # subsidy — pink
C_OPT = "#F8FAFC"     # efficient point Q* — white
C_W0 = "#22D3EE"      # clean river
C_W1 = "#7C4A1E"      # polluted river
C_PLUME = "#4A1D05"
C_CROP0, C_CROP1 = "#4ADE80", "#A16207"
C_VERB = "#FDE68A"
QM, QS, QSUB = 40, 30, 50

_vs.SUB_COLOURS += [(r"\bMSC\b", C_EXT), (r"external cost", C_EXT), (r"negative externality", C_EXT),
                    (r"\bMPC\b", C_PC), (r"\b[Tt]ax\b", C_TAX), (r"subsidy", C_SUBS)]

if PORTRAIT:
    M = dict(ax_c=np.array([-0.45, 3.25, 0]), ax_w=5.0, ax_h=3.6, font=20,
             riv_c=np.array([-0.3, -0.85, 0]), riv_s=0.85, bar_base=np.array([-1.7, 1.6, 0]), bar_k=0.034, bar_w=0.8)
else:
    M = dict(ax_c=np.array([3.35, 0.55, 0]), ax_w=6.0, ax_h=4.6, font=24,
             riv_c=np.array([-3.85, 0.1, 0]), riv_s=0.95, bar_base=np.array([2.2, -2.0, 0]), bar_k=0.05, bar_w=1.0)

FISH = [((0.15, -0.85), 26), ((0.85, -1.05), 34), ((1.55, -0.8), 42), ((2.3, -1.0), 52)]


def mix(a, b, t):
    return interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))


def fish_shape(s):
    body = Ellipse(width=0.36 * s, height=0.17 * s, fill_color="#FBBF24", fill_opacity=1, stroke_width=0)
    tail = Triangle(fill_color="#FBBF24", fill_opacity=1, stroke_width=0).scale(0.09 * s).rotate(PI / 2)
    tail.next_to(body, LEFT, buff=-0.03 * s)
    eye = Dot(body.get_right() + LEFT * 0.08 * s + UP * 0.02 * s, radius=0.018 * s, color=BG)
    return VGroup(body, tail, eye)


def person(s, color=INK):
    head = Circle(radius=0.09 * s, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.32 * s, color=color, stroke_width=5 * s)
    head.next_to(body, UP, buff=0.02 * s)
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * 0.2 * s + LEFT * 0.1 * s, color=color, stroke_width=5 * s),
                  Line(body.get_end(), body.get_end() + DOWN * 0.2 * s + RIGHT * 0.1 * s, color=color, stroke_width=5 * s))
    arm = Line(body.get_start() + DOWN * 0.08 * s, body.get_start() + DOWN * 0.02 * s + RIGHT * 0.2 * s, color=color,
               stroke_width=5 * s)
    return VGroup(head, body, legs, arm)


def tag(text, color, size=22, fg=BG, font="lat"):
    t = (lat(text, size, color=fg, weight=BOLD) if font == "lat" else am(text, size, color=fg, weight=BOLD))
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.18, fill_color=color,
                           fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def minus_pin(s, color=C_EXT):
    d = Circle(radius=0.15 * s, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
    return VGroup(d, Line(LEFT * 0.07 * s, RIGHT * 0.07 * s, color=WHITE, stroke_width=5).move_to(d))


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ the river panel (live with output Q)
    def build_river(self, Qt, c, s, readout=True):
        def pt(x, y):
            return c + s * np.array([x, y, 0.0])
        xs = np.linspace(-3, 3, 40)
        band = Polygon(*[pt(x, -0.28 + 0.05 * np.sin(2.2 * x)) for x in xs],
                       *[pt(x, -1.28 + 0.05 * np.sin(2.2 * x + 1.3)) for x in xs[::-1]],
                       stroke_width=0, fill_color=C_W0, fill_opacity=0.85).set_z_index(1)
        band.add_updater(lambda m: m.set_fill(mix(C_W0, C_W1, (Qt.get_value() - 15) / 38), opacity=0.85))
        banks = VGroup(Line(pt(-3.1, 0), pt(3.1, 0), color="#65A30D", stroke_width=4),
                       Line(pt(-3.1, -1.5), pt(3.1, -1.5), color="#65A30D", stroke_width=4))
        ripples = VGroup(*[Arc(radius=0.18 * s, start_angle=PI * 0.15, angle=PI * 0.7, color=WHITE, stroke_width=2,
                               stroke_opacity=0.35).move_to(pt(x, y)) for x, y in ((-2.4, -0.7), (-1.6, -1.05), (0.5, -0.55), (2.6, -0.65))]
                         ).set_z_index(2)
        body = Rectangle(width=1.5 * s, height=0.85 * s, fill_color="#475569", fill_opacity=1, stroke_color="#CBD5E1",
                         stroke_width=2).move_to(pt(-2.0, 0.425)).set_z_index(3)
        roof = VGroup(*[Polygon(pt(-2.75 + 0.5 * k, 0.85), pt(-2.25 + 0.5 * k, 0.85), pt(-2.25 + 0.5 * k, 1.15),
                                fill_color="#64748B", fill_opacity=1, stroke_color="#CBD5E1", stroke_width=2)
                        for k in range(3)]).set_z_index(3)
        chim = Rectangle(width=0.22 * s, height=0.75 * s, fill_color="#334155", fill_opacity=1, stroke_color="#CBD5E1",
                         stroke_width=2).move_to(pt(-2.6, 1.2)).set_z_index(2)
        wins = VGroup(*[Square(0.2 * s, fill_color="#FDE047", fill_opacity=0.9, stroke_width=0).move_to(pt(x, 0.45))
                        for x in (-2.45, -2.0, -1.55)]).set_z_index(4)
        smoke = VGroup(*[Circle(radius=(0.13 + 0.05 * k) * s, stroke_width=0, fill_color="#94A3B8", fill_opacity=0.5)
                         .move_to(pt(-2.6 + 0.2 * k, 1.75 + 0.22 * k)) for k in range(3)]).set_z_index(2)
        smoke.add_updater(lambda m: m.set_fill(opacity=0.12 + 0.6 * min(1, Qt.get_value() / 50)))
        pipe = VMobject(stroke_color="#94A3B8", stroke_width=9 * s).set_points_as_corners(
            [pt(-1.25, 0.2), pt(-0.85, 0.2), pt(-0.85, -0.3)]).set_z_index(4)

        def plume():
            f = min(1.15, max(0.0, Qt.get_value() / 50))
            if f < 0.02:
                return VGroup()
            Ln = min(3.7 * f, 3.75)
            us = np.linspace(0, 1, 18)
            top = [pt(-0.85 + Ln * u, -0.33) for u in us]
            bot = [pt(-0.85 + Ln * u, -0.33 - (0.08 + 0.55 * f) * np.sin(PI * u) ** 0.6) for u in us[::-1]]
            return Polygon(*top, *bot, stroke_width=0, fill_color=C_PLUME, fill_opacity=0.9).set_z_index(2)
        plu = always_redraw(plume)
        fishes = VGroup()
        for (x, y), thr in FISH:
            f = fish_shape(s).move_to(pt(x, y)).set_z_index(3)
            f.add_updater(lambda m, thr=thr: m.set_opacity(float(np.clip((thr - Qt.get_value()) / 3, 0, 1))))
            fishes.add(f)
        man = person(s).move_to(pt(1.0, 0.27)).set_z_index(4)
        rod = VGroup(Line(pt(1.12, 0.42), pt(1.75, 0.8), color="#D6D3D1", stroke_width=3),
                     Line(pt(1.75, 0.8), pt(1.75, -0.5), color="#D6D3D1", stroke_width=1.5)).set_z_index(4)
        crops = VGroup()
        for k in range(8):
            x0 = 0.1 + 0.36 * k
            crops.add(VGroup(*[Line(pt(x0, -1.9), pt(x0 + dx, -1.62), stroke_width=4, color=C_CROP0)
                               for dx in (-0.08, 0.0, 0.08)]))
        crops.set_z_index(3)
        crops.add_updater(lambda m: m.set_stroke(mix(C_CROP0, C_CROP1, (Qt.get_value() - 15) / 35)))
        parts = dict(band=band, banks=banks, ripples=ripples, factory=VGroup(chim, smoke, body, roof, wins), pipe=pipe,
                     plume=plu, fish=fishes, man=VGroup(man, rod), crops=crops, pt=pt)
        grp = VGroup(banks, band, ripples, plu, fishes, chim, smoke, body, roof, wins, pipe, man, rod, crops)
        if readout:
            rd = self.readout("Q", Qt, "", decimals=0, color=INK, size=round(36 * s))
            rd.move_to(pt(-0.25, 1.0))
            parts["rd"] = rd
            grp.add(rd)
        parts["all"] = grp
        return parts

    def river_in(self, rt, Qt):
        self.R = self.build_river(Qt, M["riv_c"], M["riv_s"])
        R = self.R
        self.add(R["plume"])
        self.play(FadeIn(R["banks"]), FadeIn(R["band"]), FadeIn(R["ripples"]), FadeIn(R["factory"], shift=UP * 0.2),
                  FadeIn(R["pipe"]), FadeIn(R["fish"]), FadeIn(R["man"]), FadeIn(R["crops"]), FadeIn(R["rd"]), run_time=rt)

    # ------------------------------------------------------------------ the P–Q graph (shares Q with the river)
    def qx(self, s):
        return (80 - s) / 2

    def build_graph(self):
        self.S = ValueTracker(0)
        S = self.S
        ax = Axes(x_range=[0, 70, 70], y_range=[0, 110, 110], x_length=M["ax_w"], y_length=M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"])
        self.ax = ax
        f = M["font"]
        ylab = lat("Price / cost", f - 2, color=INK, weight=BOLD).next_to(ax.c2p(0, 110), RIGHT, buff=0.15).shift(DOWN * 0.08)
        xlab = lat("Q (output)", f - 2, color=INK, weight=BOLD).next_to(ax.c2p(70, 0), UP, buff=0.14).align_to(ax.c2p(70, 0), RIGHT)
        self.axes_grp = VGroup(ax, ylab, xlab)
        self.dline = Line(ax.c2p(5, 95), ax.c2p(68, 32), color=C_D, stroke_width=7).set_z_index(3)
        self.dlab = lat("D = MSB", f + 2, color=C_D, weight=BOLD).next_to(ax.c2p(58, 42), UR, buff=0.06)
        self.msc = Line(ax.c2p(0, 40), ax.c2p(65, 105), color=C_EXT, stroke_width=7).set_z_index(3)
        self.msclab = lat("MSC", f + 2, color=C_EXT, weight=BOLD).next_to(ax.c2p(48, 88), UL, buff=0.12)

        def mpc():
            s = S.get_value()
            q1 = min(68, 105 - 20 - s)
            col = C_TAX if s > 0.5 else (C_SUBS if s < -0.5 else C_PC)
            return Line(ax.c2p(0, 20 + s), ax.c2p(q1, 20 + s + q1), color=col, stroke_width=7).set_z_index(4)
        self.mpc = always_redraw(mpc)

        def mpclab():
            s = S.get_value()
            col = C_TAX if s > 0.5 else (C_SUBS if s < -0.5 else C_PC)
            t = lat("MPC", f + 2, color=col, weight=BOLD)
            if s >= -5:
                return t.next_to(ax.c2p(52, 72 + s), DR, buff=0.1).set_z_index(10)
            return t.next_to(ax.c2p(58, 78 + s), UL, buff=0.1).set_z_index(10)
        self.mpclab = always_redraw(mpclab)
        self.ghost = DashedLine(ax.c2p(0, 20), ax.c2p(68, 88), color=C_PC, stroke_width=3, dash_length=0.1,
                                stroke_opacity=0.7).set_z_index(2)

        def eq():
            q = self.qx(S.get_value())
            return Dot(ax.c2p(q, 100 - q), radius=0.12, color=C_PC).set_stroke(WHITE, 2).set_z_index(9)
        self.eq = always_redraw(eq)

        def drop():
            q = self.qx(S.get_value())
            return DashedLine(ax.c2p(q, 100 - q), ax.c2p(q, 0), color=C_PC, stroke_width=2.5, dash_length=0.08).set_z_index(2)
        self.drop_l = always_redraw(drop)

        def dwl():
            q = self.qx(S.get_value())
            if abs(q - QS) < 0.6:
                return VGroup()
            return Polygon(ax.c2p(QS, 100 - QS), ax.c2p(q, 100 - q), ax.c2p(q, 40 + q), stroke_color=C_EXT,
                           stroke_width=2, fill_color=C_EXT, fill_opacity=0.45).set_z_index(5)
        self.dwl = always_redraw(dwl)

        def shift_arrow():
            s = S.get_value()
            if abs(s) < 1.5:
                return VGroup()
            return Arrow(ax.c2p(22, 42), ax.c2p(22, 42 + s), buff=0, color=C_TAX if s > 0 else C_SUBS, stroke_width=7,
                         max_tip_length_to_length_ratio=0.3).set_z_index(8)
        self.sh_arrow = always_redraw(shift_arrow)
        # the efficient point and the axis marks
        self.opt = Dot(ax.c2p(QS, 100 - QS), radius=0.12, color=C_OPT).set_z_index(9)
        self.opt_line = DashedLine(ax.c2p(QS, 100 - QS), ax.c2p(QS, 0), color=C_OPT, stroke_width=2.5, dash_length=0.08).set_z_index(2)
        self.opt_lab = MathTex("Q^*\\!=\\!30", font_size=f * 1.3, color=C_OPT).next_to(ax.c2p(QS, 0), DOWN, buff=0.12)
        self.m_lab = MathTex("40", font_size=f * 1.3, color=C_PC).next_to(ax.c2p(QM, 0), DOWN, buff=0.12)
        self.s_lab = MathTex("50", font_size=f * 1.3, color=C_SUBS).next_to(ax.c2p(QSUB, 0), DOWN, buff=0.12)
        self.m_lab.align_to(self.opt_lab, DOWN)
        self.s_lab.align_to(self.opt_lab, DOWN)
        # external cost = the vertical gap between MPC and MSC
        self.ext_arr = DoubleArrow(ax.c2p(13, 33), ax.c2p(13, 53), buff=0, color=C_EXT, stroke_width=5,
                                   tip_length=0.14, max_tip_length_to_length_ratio=0.4).set_z_index(8)
        el = VGroup(lat("external", f - 4, color=C_EXT, weight=BOLD), lat("cost", f - 4, color=C_EXT, weight=BOLD)
                    ).arrange(DOWN, buff=0.04)
        self.ext_lab = el.move_to(ax.c2p(12, 70)).set_z_index(8)

    # ------------------------------------------------------------------ hook: tax or subsidy?
    def beat_hook(self, c):
        Qh = ValueTracker(0)
        if PORTRAIT:
            title = am("ወንዙን የሚበክል ፋብሪካ", 44, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.85)
            R = self.build_river(Qh, np.array([-0.3, 1.9, 0]), 0.98, readout=False)
        else:
            title = am("ወንዙን የሚበክል ፋብሪካ", 56, weight=BOLD).move_to(UP * 3.3)
            R = self.build_river(Qh, np.array([-1.7, -0.35, 0]), 1.08, readout=False)
        fit(title)
        self.sfx("whoosh", -8)
        self.add(R["plume"])
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(VGroup(*[m for k, m in R.items() if k not in ("pt", "all", "plume")])),
                  run_time=min(0.8, c.t(0.12)))
        self.play(Qh.animate.set_value(48), run_time=c.t(0.3), rate_func=smooth)
        f = 34 if PORTRAIT else 44
        chips = VGroup()
        for word in ("tax ?", "subsidy ?"):
            t = lat(word, f, color=C_OPT, weight=BOLD)
            box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.5, height=t.height + 0.35, stroke_color=C_OPT,
                                   stroke_width=3, fill_color=BG, fill_opacity=0.9)
            chips.add(VGroup(box, t.move_to(box)))
        if PORTRAIT:
            chips.arrange(RIGHT, buff=0.4).move_to(L["cx"] * RIGHT + DOWN * 0.75)
        else:
            chips.arrange(DOWN, buff=0.45).move_to(RIGHT * 4.75 + DOWN * 0.2)
        chips.set_z_index(12)
        c.until(self.at(c, "ግብር"))
        self.sfx("pop", -10)
        self.play(FadeIn(chips[0], shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ድጎማ"))
        self.sfx("pop", -10)
        self.play(FadeIn(chips[1], shift=UP * 0.2), run_time=0.35)
        self.play(Wiggle(chips), run_time=max(0.3, c.left(0.7)))
        self.hook = VGroup(title, R["all"], chips)

    # ------------------------------------------------------------------ question card
    VERB = {"A": "Taxing", "B": "Subsidizing", "C": "Encouraging", "D": "Renting"}

    def row_words(self, row, words):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def beat_opts(self, c, letters):
        for k in letters:
            mk = {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]
            c.until(self.at(c, mk))
            row = self.opts["ABCD".index(k)]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            g = self.row_words(row, (self.VERB[k],))
            self.play(g.animate.set_color(C_VERB), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        row = self.opts[1]
        chip = self.row_chip(1, "መንግስት ሲረዳ = መፍትሄ?", color=C_SUBS)
        c.until(self.at(c, "ድጎማን") - 0.1)
        self.sfx("pop", -12)
        self.play(row[0].animate.set_stroke(C_SUBS, width=5), run_time=0.4)
        c.until(self.at(c, "መንግስት") - 0.1)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        qm = lat("?", 64 if not PORTRAIT else 52, color=C_SUBS, weight=BOLD).next_to(row, RIGHT, buff=0.08)
        if qm.get_right()[0] > config.frame_width / 2 - 0.15:
            qm.next_to(chip, LEFT, buff=0.15)
        qm.set_z_index(14)
        c.until(self.at(c, "ግን እውነት") - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(qm, scale=1.6), run_time=0.35)
        self.play(Wiggle(qm), Wiggle(chip), run_time=max(0.3, min(0.9, c.left(0.7))))

    # ------------------------------------------------------------------ the river
    def beat_river(self, c):
        self.Qt = ValueTracker(0)
        self.river_in(c.t(0.12), self.Qt)
        R = self.R
        c.until(self.at(c, "ምርት ሲጨምር") - 0.2)
        self.sfx("whoosh", -12)
        self.play(self.Qt.animate.set_value(QM), run_time=c.t(0.32), rate_func=smooth)
        c.until(self.at(c, "ከታች") - 0.1)
        self.frozen(R["fish"], Indicate(R["man"], color=C_EXT, scale_factor=1.15), run_time=0.6)
        c.until(self.at(c, "ገበሬዎች") - 0.1)
        self.frozen(R["crops"], Indicate(R["crops"], color=C_EXT, scale_factor=1.1), run_time=0.6)
        c.until(self.at(c, "ይጎዳሉ") - 0.1)
        pt = R["pt"]
        s = M["riv_s"]
        self.pins = VGroup(minus_pin(s).move_to(pt(0.55, 0.75)), minus_pin(s).move_to(pt(2.85, -1.7)),
                           minus_pin(s).move_to(pt(2.85, -0.5))).set_z_index(9)
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in self.pins], lag_ratio=0.3), run_time=max(0.3, min(0.8, c.left(0.6))))

    # ------------------------------------------------------------------ the uncounted cost (per-unit cost bar)
    def beat_cost(self, c):
        k, w, base = M["bar_k"], M["bar_w"], M["bar_base"]
        f = M["font"] - 2
        priv = Rectangle(width=w, height=60 * k, fill_color=C_PC, fill_opacity=1, stroke_width=0)
        priv.move_to(base + UP * 30 * k)
        ext_fill = Rectangle(width=w, height=20 * k, fill_color=C_EXT, fill_opacity=0.3, stroke_width=0).move_to(base + UP * 70 * k)
        ext_edge = DashedVMobject(Rectangle(width=w, height=20 * k, color=C_EXT, stroke_width=3), num_dashes=24).move_to(ext_fill)
        ext = VGroup(ext_fill, ext_edge)
        lp = VGroup(am("ፋብሪካው የሚከፍለው", f, color=INK), lat("MPC", f + 2, color=C_PC, weight=BOLD)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        lp.next_to(priv, RIGHT, buff=0.4)
        le = VGroup(am("ወንዙና ሰዎቹ የሚከፍሉት", f, color=C_EXT), lat("external cost", f + 2, color=C_EXT, weight=BOLD)
                    ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(ext, RIGHT, buff=0.4)
        if PORTRAIT:
            fit(le, 2.9 - le.get_left()[0])
            le.next_to(ext, RIGHT, buff=0.2)
        floor = Line(base + LEFT * (w / 2 + 0.3), base + RIGHT * (w / 2 + 0.3), color=DIM, stroke_width=3)
        head = am("ለአንድ ክፍል ምርት ወጪ", f, color=DIM).next_to(VGroup(priv, ext), UP, buff=0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(head), Create(floor), GrowFromEdge(priv, DOWN), FadeIn(lp, shift=RIGHT * 0.2), run_time=c.t(0.15))
        c.until(self.at(c, "ጉዳት") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(ext, shift=DOWN * 0.2), FadeIn(le, shift=RIGHT * 0.2), Indicate(self.pins, color=C_EXT), run_time=0.6)
        c.until(self.at(c, "አይቆጠርም") - 0.3)
        st_t = am("ያልተቆጠረ", f + 2, color=C_BAD, weight=BOLD)
        stamp = VGroup(SurroundingRectangle(st_t, color=C_BAD, buff=0.1, corner_radius=0.08, stroke_width=4), st_t)
        stamp.rotate(0.2).move_to(ext).set_z_index(12)
        if stamp.width > w + 0.2:
            stamp.scale_to_fit_width(w + 0.2)
        self.sfx("tick", -6)
        self.play(FadeIn(stamp, scale=1.8), run_time=0.3)
        c.until(self.at(c, "ኤክስተርናሊቲ") - 0.2)
        br = Brace(VGroup(priv, ext), LEFT, buff=0.1, color=C_EXT)
        bl = lat("MSC", f + 4, color=C_EXT, weight=BOLD).next_to(br, LEFT, buff=0.1)
        badge = tag("negative externality", C_EXT, size=f + 2).next_to(head, UP, buff=0.18)
        if PORTRAIT:
            badge.set_x(L["cx"])
        self.sfx("ding", -12)
        self.play(GrowFromCenter(br), FadeIn(bl), FadeIn(badge, scale=1.3), run_time=0.5)
        self.play(Indicate(badge, color=C_EXT, scale_factor=1.08), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.bar = VGroup(head, floor, priv, ext, lp, le, stamp, br, bl, badge)

    # ------------------------------------------------------------------ graph: MPC vs MSC
    def beat_graph(self, c):
        self.drop(self.bar, self.pins, rt=c.t(0.06))
        self.build_graph()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.08))
        self.play(Create(self.dline), FadeIn(self.dlab), run_time=c.t(0.1))
        c.until(self.at(c, "ፋብሪካው") - 0.1)
        self.add(self.mpc)
        self.play(Create(self.mpc), run_time=c.t(0.12))
        self.add(self.mpclab)
        self.frozen(self.R["factory"], FadeIn(self.mpclab), Indicate(self.R["factory"], color=C_PC, scale_factor=1.06), run_time=0.5)
        c.until(self.at(c, "ማህበረሰቡ") - 0.1)
        dy = self.ax.c2p(0, 40)[1] - self.ax.c2p(0, 20)[1]
        self.msc.shift(DOWN * dy)
        self.play(GrowArrow(self.ext_arr), FadeIn(self.ext_lab), run_time=0.5)
        self.add(self.msc)
        self.play(self.msc.animate.shift(UP * dy), run_time=0.8)
        self.play(FadeIn(self.msclab), Indicate(self.ext_lab, color=C_EXT, scale_factor=1.1), run_time=max(0.3, min(0.8, c.left(0.6))))

    def beat_gap(self, c):
        c.until(self.at(c, "አርባ") - 0.2)
        self.add(self.drop_l)
        self.sfx("pop", -12)
        self.play(FadeIn(self.eq, scale=2), Create(self.drop_l), FadeIn(self.m_lab), run_time=0.6)
        self.frozen(self.R["rd"], Indicate(self.R["rd"], color=C_PC, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "ሰላሳ") - 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(self.opt, scale=2), Create(self.opt_line), FadeIn(self.opt_lab), run_time=0.6)
        self.play(Flash(self.opt, color=C_OPT, line_length=0.16, num_lines=10), run_time=0.4)
        c.until(self.at(c, "ትርፍ") - 0.1)
        self.add(self.dwl)
        ax = self.ax
        br = BraceBetweenPoints(ax.c2p(QM, 0), ax.c2p(QS, 0), color=C_EXT)
        br.next_to(self.opt_lab, DOWN, buff=0.04).set_x((ax.c2p(QS, 0)[0] + ax.c2p(QM, 0)[0]) / 2)
        bl = am("ትርፍ ምርት", M["font"] - 4, color=C_EXT, weight=BOLD).next_to(br, DOWN, buff=0.05)
        self.sfx("pop", -12)
        self.play(FadeIn(self.dwl), GrowFromCenter(br), FadeIn(bl), run_time=0.6)
        c.until(self.at(c, "ውድቀት") - 0.2)
        mf = tag("market failure", C_EXT, size=M["font"] - 2).move_to(ax.c2p(56, 24)).set_z_index(12)
        self.sfx("ding", -12)
        self.play(FadeIn(mf, scale=1.3), run_time=0.4)
        self.frozen(self.dwl, Indicate(self.dwl, color=C_EXT, scale_factor=1.05), Indicate(mf, color=C_EXT, scale_factor=1.08),
                    run_time=max(0.3, min(0.7, c.left(0.6))))
        self.gap_bits = VGroup(br, bl, mf)

    def shift_to(self, s_target, q_target, rt):
        self.play(self.S.animate.set_value(s_target), self.Qt.animate.set_value(q_target), run_time=rt, rate_func=smooth)

    def beat_tax(self, c):
        self.drop(self.gap_bits, rt=0.3)
        c.until(self.at(c, "ግብር") - 0.2)
        self.add(self.ghost, self.sh_arrow)
        t = tag("tax", C_TAX, size=M["font"]).set_z_index(12)
        t.move_to(self.ax.c2p(22, 52) + RIGHT * (t.width / 2 + 0.12))
        self.sfx("pop", -10)
        self.play(FadeIn(self.ghost), FadeIn(t, scale=1.3), run_time=0.45)
        self.tax_tag = t
        c.until(self.at(c, "ወጪው") - 0.2)
        self.sfx("whoosh", -12)
        self.shift_to(20, QS, max(1.2, c.run_until(self.at(c, "ሰላሳ") + 0.3)))
        self.sfx("ding", -12)
        same = VGroup(lat("MPC + tax = MSC", M["font"] - 2, color=C_TAX, weight=BOLD))
        same.add_background_rectangle(color=BG, opacity=0.9, buff=0.08)
        same.move_to(self.ax.c2p(56, 24)).set_z_index(12)
        self.play(Flash(self.opt, color=C_TAX, line_length=0.2, num_lines=12), FadeIn(same), run_time=0.5)
        self.frozen(self.R["fish"], Indicate(self.R["fish"], color=C_TAX, scale_factor=1.15), run_time=max(1 / 30, min(0.6, c.left(0.7))))
        self.same = same

    def beat_subsidy(self, c):
        self.drop(self.tax_tag, self.same, rt=0.3)
        t = tag("subsidy", C_SUBS, size=M["font"]).set_z_index(12)
        t.move_to(self.ax.c2p(22, 32) + RIGHT * (t.width / 2 + 0.12))
        c.until(self.at(c, "ወጪው") - 0.2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(t, scale=1.3), run_time=0.35)
        self.shift_to(-20, QSUB, max(1.2, c.run_until(self.at(c, "ሃምሳ") + 0.3)))
        self.play(FadeIn(self.s_lab, scale=1.4), run_time=0.3)
        c.until(self.at(c, "ብክለቱም") - 0.1)
        xm = x_mark(r=0.2).next_to(t, RIGHT, buff=0.12).set_z_index(13)
        self.sfx("tick", -6)
        self.play(FadeIn(xm, scale=1.5), run_time=0.3)
        self.frozen(self.dwl, Wiggle(self.dwl), run_time=max(0.3, min(0.8, c.left(0.7))))

    # ------------------------------------------------------------------ TikTok: river + graph, quickly
    def beat_tt_cost(self, c):
        self.Qt = ValueTracker(0)
        self.build_graph()
        self.river_in(c.t(0.08), self.Qt)
        self.add(self.mpc, self.mpclab)
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), Create(self.dline), FadeIn(self.dlab),
                  FadeIn(self.mpc), FadeIn(self.mpclab), self.Qt.animate.set_value(QM), run_time=c.t(0.22))
        self.add(self.drop_l)
        self.play(FadeIn(self.eq, scale=2), Create(self.drop_l), FadeIn(self.m_lab), run_time=0.4)
        c.until(self.at(c, "አይከፍልም") - 0.3)
        self.play(GrowArrow(self.ext_arr), FadeIn(self.ext_lab), Create(self.msc), FadeIn(self.msclab), run_time=0.7)
        c.until(self.at(c, "ከልክ") - 0.2)
        self.add(self.dwl)
        self.sfx("pop", -12)
        self.play(FadeIn(self.opt, scale=2), Create(self.opt_line), FadeIn(self.opt_lab), FadeIn(self.dwl), run_time=0.6)
        self.frozen(self.dwl, Indicate(self.dwl, color=C_EXT, scale_factor=1.05), run_time=max(1 / 30, min(0.6, c.left(0.7))))

    def beat_tt_tax(self, c):
        self.add(self.ghost, self.sh_arrow)
        t = tag("tax", C_TAX, size=M["font"]).set_z_index(12)
        t.move_to(self.ax.c2p(22, 52) + RIGHT * (t.width / 2 + 0.12))
        c.until(self.at(c, "ግብር") - 0.3)
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.ghost), FadeIn(t, scale=1.3), run_time=0.35)
        self.shift_to(20, QS, max(1.0, c.run_until(self.at(c, "ድጎማ") - 0.6)))
        u = tag("subsidy", C_SUBS, size=M["font"]).set_z_index(12)
        u.move_to(self.ax.c2p(22, 32) + RIGHT * (u.width / 2 + 0.12))
        self.play(FadeOut(t), FadeIn(u, scale=1.3), run_time=0.3)
        self.shift_to(-20, QSUB, max(1.0, c.run_until(self.at(c, "ይጨምራል") + 0.2)))
        xm = x_mark(r=0.18).next_to(u, RIGHT, buff=0.1).set_z_index(13)
        self.sfx("tick", -6)
        self.play(FadeIn(xm, scale=1.5), FadeIn(self.s_lab), run_time=0.3)
        self.frozen(self.dwl, Wiggle(self.dwl), run_time=max(1 / 30, min(0.6, c.left(0.7))))

    # ------------------------------------------------------------------ after the reveal
    def beat_tip(self, c):
        f = 28 if PORTRAIT else 34

        def row(term, col, amh, res, rcol):
            arr = Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=INK, stroke_width=6)
            left = VGroup(lat(term, f, color=col, weight=BOLD), am(amh, f - 8, color=DIM)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            return VGroup(left, arr, tag(res, rcol, size=f)).arrange(RIGHT, buff=0.3)
        r1 = row("negative externality", C_EXT, "ብክለት፣ ጭስ፣ ጫጫታ", "TAX", C_TAX)
        r2 = row("positive externality", C_CROP0, "ትምህርት፣ ክትባት", "SUBSIDY", C_SUBS)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        g = self.card("የፈተና ምክር", [rows])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ጎጂ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ጠቃሚ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(r1[2], color=C_TAX, scale_factor=1.1), run_time=max(1 / 30, min(0.7, c.left(0.6))))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": "subsidy → Q ↑ ብክለት ↑", "C": "ማበረታታት → ብክለት ↑", "D": "ማከራየት ብክለቱን አያስቆምም"}
RECAP = ["ብክለት = external cost", "ገበያው ከልክ በላይ ያመርታል (40 > 30)", "Tax → Q ↓ → ብክለት ↓"]
HL = ("market failure", "pollutes a river")


def card_in(scene):
    scene.build_question(Q, highlight=HL)
    for g in scene.q_hl:
        g.set_color(C_EXT)


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.08))
            self.beat_brand(c, frac=0.6)
        card_in(self)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Indicate(self.q_hl, color=C_EXT, scale_factor=1.0), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("river") as c:
            self.clear(c.t(0.05))
            self.beat_river(c)
        with self.cue("cost") as c:
            self.beat_cost(c)
        with self.cue("graph") as c:
            self.beat_graph(c)
        with self.cue("gap") as c:
            self.beat_gap(c)
        with self.cue("tax") as c:
            self.beat_tax(c)
        with self.cue("subsidy") as c:
            self.beat_subsidy(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
            self.wait(max(1 / 30, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "Free rider problem፦ ሳይከፍሉ መጠቀም")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        card_in(self)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_EXT, scale_factor=1.0), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_cost") as c:
            self.clear(c.t(0.04))
            self.beat_tt_cost(c)
        with self.cue("tt_tax") as c:
            self.beat_tt_tax(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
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
