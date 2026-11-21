"""2017 E.C. Economics · Question 4 — which statement about the short-run aggregate supply (SRAS) curve is correct?

Answer C: the SRAS curve shows the quantity of output supplied at each price level, other things equal
(ceteris paribus). It slopes UP: in the short run wages / input prices / technology are fixed, so a higher price
level raises profit per unit and firms produce more.
    A  "quantity demanded"            → that is the aggregate DEMAND curve's definition
    B  P ↑ → quantity supplied ↓      → price and output in OPPOSITE directions = the AD (downward) shape
    D  P ↓ → quantity supplied ↑      → the same inverse relation, read the other way = AD shape again

The picture: a factory with a padlocked "ceteris paribus" panel (wages · technology · input prices), a
profit-per-unit meter and a crew of workers + output crates; a price-level dial (pointer) slides up the vertical
axis of a P–Y graph; each step drops a dot at (Y, P); the dots join into the upward SRAS line. Then B/D's rule
"P ↑ → Y ↓" drops red dots that join into a DOWNWARD line, which turns blue and is labelled AD.

    SRAS (demo): P = 40 + 0.8·Y   dots (Y, P) = (50, 80) (75, 100) (100, 120) (125, 140)
    B/D rule:    P = 180 − 0.8·Y  dots (125, 80) (100, 100) (75, 120) (50, 140)
    cost per unit locked at 70 → profit per unit = P − 70 (10 → 70); workers = Y/25, crates = Y/20
Colours: price level violet · output / crates yellow · SRAS orange · AD blue · profit green · locks grey-blue.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # demand — blue
C_S = "#FB923C"       # supply — orange
C_P = "#A78BFA"       # price level — violet
C_Y = C_ACC           # output — yellow
C_PROF = "#4ADE80"    # profit per unit — green
C_LOCK = "#94A3B8"    # held constant — grey-blue
C_HL = "#F472B6"      # neutral highlight on the question card (same for every option)
COST = 70
SRAS_PTS = [(50, 80), (75, 100), (100, 120), (125, 140)]
BD_PTS = [(125, 80), (100, 100), (75, 120), (50, 140)]

_vs.SUB_COLOURS += [(r"\bSRAS\b", C_S), (r"\bAD\b", C_D), (r"ceteris paribus", C_LOCK)]

if PORTRAIT:
    M = dict(ax_c=np.array([0.05, 3.25, 0]), ax_w=5.2, ax_h=3.2, font=22,
             fac=np.array([-1.9, -0.1, 0]), fs=0.62, wk=np.array([-1.9, -1.05, 0]), wks=0.62,
             meter=np.array([0.6, -0.35, 0]), ms=0.75, lock=np.array([L["cx"], -1.9, 0]), lock_row=True,
             side=np.array([L["cx"], 0.55, 0]), side_w=6.0)
else:
    M = dict(ax_c=np.array([3.75, 0.15, 0]), ax_w=5.8, ax_h=4.7, font=26,
             fac=np.array([-4.95, 1.55, 0]), fs=0.95, wk=np.array([-4.95, 0.25, 0]), wks=0.95,
             meter=np.array([-2.55, 1.25, 0]), ms=1.0, lock=np.array([-4.0, -1.75, 0]), lock_row=False,
             side=np.array([-3.6, -0.2, 0]), side_w=5.6)


# ------------------------------------------------------------------ icons
def factory_icon(s=1.0):
    """sawtooth-roof factory with a chimney and a conveyor belt (unit size ≈ 2.3 × 2.2)."""
    chim = Rectangle(width=0.26, height=1.0, fill_color="#475569", fill_opacity=1, stroke_width=0).move_to([0.72, 0.75, 0])
    body = Rectangle(width=2.2, height=1.0, fill_color="#334155", fill_opacity=1, stroke_color="#94A3B8", stroke_width=3)
    body.move_to([0, -0.1, 0])
    teeth = VGroup(*[Polygon([x, 0.4, 0], [x, 0.82, 0], [x + 0.733, 0.4, 0], fill_color="#64748B", fill_opacity=1,
                             stroke_color="#94A3B8", stroke_width=3) for x in (-1.1, -0.367, 0.367)])
    wins = VGroup(*[Square(0.24, fill_color="#FDE68A", fill_opacity=0.85, stroke_width=0) for _ in range(3)])
    wins.arrange(RIGHT, buff=0.22).move_to([-0.35, 0.0, 0])
    door = Rectangle(width=0.38, height=0.55, fill_color="#0F172A", fill_opacity=1, stroke_width=0).move_to([0.68, -0.32, 0])
    belt = Line([-1.15, -0.85, 0], [1.25, -0.85, 0], color="#94A3B8", stroke_width=6)
    rollers = VGroup(*[Circle(radius=0.06, color="#94A3B8", stroke_width=3).move_to([x, -0.93, 0]) for x in np.linspace(-1.05, 1.15, 6)])
    puffs = VGroup(*[Circle(radius=r, fill_color="#CBD5E1", fill_opacity=0.35, stroke_width=0).move_to([0.72 + dx, 1.4 + dy, 0])
                     for r, dx, dy in ((0.12, 0.0, 0.0), (0.16, 0.15, 0.22), (0.2, 0.32, 0.5))])
    g = VGroup(chim, puffs, body, teeth, wins, door, belt, rollers).scale(s)
    g.belt, g.puffs = belt, puffs
    return g


def worker(s=1.0, color="#FDE68A"):
    """little worker with a hard hat."""
    head = Circle(radius=0.09, fill_color="#D6A77A", fill_opacity=1, stroke_width=0)
    hat = Arc(radius=0.1, start_angle=0, angle=PI, fill_color=color, fill_opacity=1, stroke_width=0).shift(UP * 0.04)
    body = Line(DOWN * 0.1, DOWN * 0.36, color=INK, stroke_width=5)
    arms = Line(LEFT * 0.12 + DOWN * 0.18, RIGHT * 0.12 + DOWN * 0.18, color=INK, stroke_width=4)
    legs = VGroup(Line(DOWN * 0.36, DOWN * 0.52 + LEFT * 0.08, color=INK, stroke_width=4),
                  Line(DOWN * 0.36, DOWN * 0.52 + RIGHT * 0.08, color=INK, stroke_width=4))
    return VGroup(body, arms, legs, head, hat).scale(s)


def padlock(s=1.0, color=C_LOCK):
    shackle = Arc(radius=0.13, start_angle=0, angle=PI, color=color, stroke_width=5).shift(UP * 0.1)
    legs = VGroup(Line([-0.13, 0.1, 0], [-0.13, 0.0, 0], color=color, stroke_width=5),
                  Line([0.13, 0.1, 0], [0.13, 0.0, 0], color=color, stroke_width=5))
    body = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.3, fill_color=color, fill_opacity=1,
                            stroke_width=0).shift(DOWN * 0.13)
    hole = Dot(body.get_center() + UP * 0.02, radius=0.035, color=BG)
    return VGroup(shackle, legs, body, hole).scale(s)


def slope_icon(up=True, color=C_S, s=1.0):
    ax = VGroup(Line(ORIGIN, UP * 0.7, color=DIM, stroke_width=3), Line(ORIGIN, RIGHT * 0.8, color=DIM, stroke_width=3))
    ln = Line([0.1, 0.12, 0], [0.7, 0.6, 0]) if up else Line([0.1, 0.6, 0], [0.7, 0.12, 0])
    return VGroup(ax, ln.set_stroke(color, 6)).scale(s)


def arrow_txt(txt, size, color):
    return lat(txt, size, color=color, weight=BOLD)


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ graph
    def make_axes(self, center=None, w=None, h=None):
        ax = Axes(x_range=[0, 145, 145], y_range=[0, 165, 165], x_length=w or M["ax_w"], y_length=h or M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"] if center is None else center)
        f = M["font"]
        ylab = lat("Price level (P)", f - 2, color=C_P, weight=BOLD).next_to(ax.c2p(0, 165), RIGHT, buff=0.15).shift(DOWN * 0.08)
        xlab = lat("Real output (Y)", f - 2, color=C_Y, weight=BOLD).next_to(ax.c2p(145, 0), UP, buff=0.14).align_to(ax.c2p(145, 0), RIGHT)
        return ax, VGroup(ax, ylab, xlab)

    def build_graph(self):
        self.P, self.Y = ValueTracker(80), ValueTracker(50)
        self.pen_col = C_S
        ax, grp = self.make_axes()
        self.ax, self.axes_grp = ax, grp
        f = M["font"]

        def pdial():
            y = ax.c2p(0, self.P.get_value())
            tri = Triangle(fill_color=C_P, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI / 2)
            tri.next_to(y, LEFT, buff=0.04)
            knob = Dot(y, radius=0.09, color=C_P).set_z_index(8)
            return VGroup(tri, knob).set_z_index(8)
        self.pdial = always_redraw(pdial)
        pnum = DecimalNumber(80, num_decimal_places=0, font_size=f * 1.35, color=C_P)
        plab = lat("P", f + 2, color=C_P, weight=BOLD)

        def upd_p(m):
            m.set_value(self.P.get_value())
            m.next_to(ax.c2p(0, self.P.get_value()), LEFT, buff=0.32)
            for sub in m.get_family():
                sub.set_z_index(20)
        pnum.add_updater(upd_p)
        plab.add_updater(lambda m: m.next_to(pnum, LEFT, buff=0.1))
        self.pread = VGroup(pnum, plab)
        ynum = DecimalNumber(50, num_decimal_places=0, font_size=f * 1.2, color=C_Y)

        def upd_y(m):
            m.set_value(self.Y.get_value())
            m.next_to(ax.c2p(self.Y.get_value(), 0), DOWN, buff=0.12)
            for sub in m.get_family():
                sub.set_z_index(20)
        ynum.add_updater(upd_y)
        self.yread = ynum

        def pt():
            return ax.c2p(self.Y.get_value(), self.P.get_value())
        self.pt = pt
        self.guides = always_redraw(lambda: VGroup(
            DashedLine(ax.c2p(0, self.P.get_value()), pt(), color=C_P, stroke_width=2.5, dash_length=0.08),
            DashedLine(pt(), ax.c2p(self.Y.get_value(), 0), color=C_Y, stroke_width=2.5, dash_length=0.08)).set_z_index(2))
        self.pen = always_redraw(lambda: Circle(radius=0.12, color=self.pen_col, stroke_width=4).move_to(pt()).set_z_index(9))
        self.live = VGroup(self.guides, self.pen, self.pdial, self.pread, self.yread)
        self.dots = VGroup()

    def drop_dot(self, color=None, rt=0.3):
        d = Dot(self.pt(), radius=0.1, color=color or self.pen_col).set_z_index(7)
        self.dots.add(d)
        self.sfx("pop", -10)
        self.play(FadeIn(d, scale=2.2), Flash(self.pt(), color=color or self.pen_col, line_length=0.15, num_lines=8,
                                               flash_radius=0.22), run_time=rt)
        return d

    def sras_line(self, color=C_S, w=7):
        return Line(self.ax.c2p(25, 60), self.ax.c2p(140, 152), color=color, stroke_width=w).set_z_index(3)

    def bd_line(self, color=C_BAD, w=7):
        return Line(self.ax.c2p(25, 160), self.ax.c2p(140, 68), color=color, stroke_width=w).set_z_index(3)

    # ------------------------------------------------------------------ the factory world
    def build_world(self):
        fs = M["fs"]
        fac = factory_icon(fs).move_to(M["fac"])
        self.fac = fac
        belt = fac.belt
        s = belt.get_length() / 2.4

        def crates():
            n = max(1, min(7, int(round(self.Y.get_value() / 20))))
            g = VGroup(*[RoundedRectangle(corner_radius=0.03 * s, width=0.27 * s, height=0.24 * s, fill_color=C_Y,
                                          fill_opacity=1, stroke_color="#78350F", stroke_width=2) for _ in range(n)])
            return g.arrange(RIGHT, buff=0.06 * s).next_to(belt, UP, buff=0.01).align_to(belt, LEFT).shift(RIGHT * 0.06 * s)
        self.crates = always_redraw(crates)

        def crew():
            n = max(1, min(6, int(round(self.Y.get_value() / 25))))
            g = VGroup(*[worker(M["wks"]) for _ in range(n)]).arrange(RIGHT, buff=0.12 * M["wks"])
            return g.move_to(M["wk"]).align_to(M["wk"] + LEFT * 1.15 * fs, LEFT)
        self.crew = always_redraw(crew)
        # profit per unit meter: green bar = P − cost (cost locked)
        ms, mc = M["ms"], M["meter"]
        frame = RoundedRectangle(corner_radius=0.1 * ms, width=0.5 * ms, height=1.7 * ms, stroke_color=C_PROF,
                                 stroke_width=3, fill_color=C_PANEL, fill_opacity=1).move_to(mc)
        base_y = frame.get_bottom()[1] + 0.05 * ms
        full = 1.6 * ms

        def fill():
            h = max(0.02, full * min(1.0, (self.P.get_value() - COST) / 80))
            return Rectangle(width=0.34 * ms, height=h, fill_color=C_PROF, fill_opacity=0.9, stroke_width=0
                             ).move_to([mc[0], base_y + h / 2, 0])
        bar = always_redraw(fill)
        mlab = VGroup(lat("profit", round(22 * ms + 2), color=C_PROF, weight=BOLD),
                      lat("per unit", round(18 * ms + 2), color=C_PROF)).arrange(DOWN, buff=0.04).next_to(frame, UP, buff=0.12)
        num = DecimalNumber(10, num_decimal_places=0, font_size=round(30 * ms + 4), color=C_PROF)

        def upd(m):
            m.set_value(self.P.get_value() - COST)
            m.next_to(frame, DOWN, buff=0.1)
            for sub in m.get_family():
                sub.set_z_index(20)
        num.add_updater(upd)
        self.meter = VGroup(frame, bar, mlab, num)
        # ceteris paribus panel: three padlocked dials
        f = 22 if PORTRAIT else 26
        items = (("wages", "ደሞዝ"), ("technology", "ቴክኖሎጂ"), ("input prices", "ጥሬ ዕቃ"))
        rows = VGroup()
        for en, amh in items:
            pl = padlock(0.8 if PORTRAIT else 1.0)
            txt = VGroup(lat(en, f, color=INK, weight=BOLD), am(amh, f - 6, color=DIM)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
            rows.add(VGroup(pl, txt).arrange(RIGHT, buff=0.15))
        if M["lock_row"]:
            rows.arrange(RIGHT, buff=0.35)
        else:
            rows.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        title = lat("ceteris paribus", f + 2, color=C_LOCK, weight=BOLD, slant=ITALIC)
        content = VGroup(title, rows).arrange(DOWN, buff=0.2)
        fit(content, 6.2 if PORTRAIT else 4.6)
        if content.height > (1.0 if PORTRAIT else 1.9):
            content.scale_to_fit_height(1.0 if PORTRAIT else 1.9)
        box = SurroundingRectangle(content, buff=0.2, corner_radius=0.16, stroke_color=C_LOCK, stroke_width=2.5,
                                   fill_color=C_PANEL, fill_opacity=0.95)
        self.lockp = VGroup(box, content).move_to(M["lock"])
        self.lockp.title, self.lockp.rows = title, rows

    # ------------------------------------------------------------------ hook: up or down?
    def beat_hook(self, c):
        if PORTRAIT:
            title = am("የዋጋ ደረጃ ↑ … ምርት?", 46, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.85)
            ax, grp = self.make_axes(center=np.array([L["cx"], 2.0, 0]), w=5.6, h=4.2)
            fac = factory_icon(0.9).move_to(L["cx"] * RIGHT + DOWN * 1.6)
        else:
            title = am("የዋጋ ደረጃ ↑ … ምርት?", 56, weight=BOLD).move_to(UP * 3.15)
            ax, grp = self.make_axes(center=np.array([2.6, -0.45, 0]), w=6.4, h=4.8)
            fac = factory_icon(1.35).move_to(LEFT * 4.3 + DOWN * 0.4)
        fit(title)
        P = ValueTracker(80)
        neutral = "#E2E8F0"
        up = always_redraw(lambda: Dot(ax.c2p((P.get_value() - 40) / 0.8, P.get_value()), radius=0.11, color=neutral).set_z_index(5))
        dn = always_redraw(lambda: Dot(ax.c2p((180 - P.get_value()) / 0.8, P.get_value()), radius=0.11, color=neutral).set_z_index(5))
        tr_up = TracedPath(up.get_center, stroke_color=neutral, stroke_width=6)
        tr_dn = TracedPath(dn.get_center, stroke_color=neutral, stroke_width=6)
        dial = always_redraw(lambda: Triangle(fill_color=C_P, fill_opacity=1, stroke_width=0).scale(0.15).rotate(-PI / 2)
                             .next_to(ax.c2p(0, P.get_value()), LEFT, buff=0.04))
        guide = always_redraw(lambda: DashedLine(ax.c2p(0, P.get_value()), ax.c2p(140, P.get_value()), color=C_P,
                                                 stroke_width=2, dash_length=0.08))
        q_up = am("ብዙ?", 34, color=neutral, weight=BOLD)
        q_dn = am("ትንሽ?", 34, color=neutral, weight=BOLD)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(grp[0]), FadeIn(grp[1:]), FadeIn(fac, shift=UP * 0.3),
                  run_time=c.t(0.12))
        self.add(tr_up, tr_dn, guide, dial, up, dn)
        self.play(FadeIn(up, scale=2), FadeIn(dn, scale=2), FadeIn(dial), run_time=0.3)
        self.play(P.animate.set_value(145), run_time=c.t(0.4), rate_func=smooth)
        q_up.next_to(up, DOWN, buff=0.25).shift(RIGHT * 0.35)
        q_dn.next_to(dn, LEFT, buff=0.15).shift(DOWN * 0.15)
        c.until(self.at(c, "ብዙ"))
        self.sfx("pop", -10)
        self.play(FadeIn(q_up, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ትንሽ"))
        self.sfx("pop", -10)
        self.play(FadeIn(q_dn, scale=0.5), run_time=0.3)
        self.play(Wiggle(q_up), Wiggle(q_dn), run_time=c.left(0.7))
        for m in (up, dn, dial, guide):
            m.clear_updaters()
        tr_up.clear_updaters()
        tr_dn.clear_updaters()
        self.hook = VGroup(title, grp, fac, tr_up, tr_dn, guide, dial, up, dn, q_up, q_dn)

    # ------------------------------------------------------------------ question card + trap
    def row_words(self, row, words):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    KEYW = {"A": ("demanded",), "B": ("rises,", "decrease"), "C": ("supplied",), "D": ("drops,", "increase")}

    def beat_opts(self, c, letters):
        for k in letters:
            mk = {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]
            c.until(self.at(c, mk))
            row = self.opts["ABCD".index(k)]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            g = self.row_words(row, self.KEYW[k])
            self.play(g.animate.set_color(C_HL), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        A, B, C_, D = self.opts
        self.play(B.animate.set_opacity(0.35), D.animate.set_opacity(0.35), A[0].animate.set_stroke(C_HL, width=4),
                  C_[0].animate.set_stroke(C_HL, width=4), run_time=c.t(0.06))
        wa, wc = self.row_words(A, ("demanded",)), self.row_words(C_, ("supplied",))
        ua = Underline(wa, color=C_HL, stroke_width=5, buff=0.04)
        uc = Underline(wc, color=C_HL, stroke_width=5, buff=0.04)
        twin = lat("=", 44, color=C_HL, weight=BOLD).move_to((A[0].get_right() + C_[0].get_right()) / 2 + LEFT * 0.6)
        c.until(self.at(c, "መንታ"))
        self.sfx("pop", -12)
        self.play(Indicate(A[0], scale_factor=1.02, color=C_HL), Indicate(C_[0], scale_factor=1.02, color=C_HL), FadeIn(twin, scale=0.5),
                  run_time=0.6)
        c.until(self.at(c, "አንድ ቃል"))
        neq = lat("≠", 44, color=C_HL, weight=BOLD).move_to(twin)
        self.sfx("tick", -8)
        self.play(Create(ua), Create(uc), Transform(twin, neq), Indicate(wa, color=C_HL, scale_factor=1.2),
                  Indicate(wc, color=C_HL, scale_factor=1.2), run_time=0.7)
        c.until(self.at(c, "ቢና ዲ"))
        self.play(A.animate.set_opacity(0.35), C_.animate.set_opacity(0.35), FadeOut(twin), FadeOut(ua), FadeOut(uc),
                  B.animate.set_opacity(1), D.animate.set_opacity(1), run_time=0.4)
        f = 22 if PORTRAIT else 26
        chips = VGroup()
        for i, (a, b) in ((1, ("P ↑", "Y ↓")), (3, ("P ↓", "Y ↑"))):
            chips.add(self.row_chip(i, [lat(a, f, color=C_P, weight=BOLD), lat("→", f, color=INK), lat(b, f, color=C_Y, weight=BOLD)],
                                    color=C_HL, cover=0.35))
        c.until(self.at(c, "ተቃራኒ"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(ch, shift=LEFT * 0.2) for ch in chips], lag_ratio=0.4), run_time=0.7)
        self.play(*[Indicate(ch, color=C_HL, scale_factor=1.08) for ch in chips], run_time=c.left(0.7))
        self.trap_bits = chips

    # ------------------------------------------------------------------ build the SRAS curve point by point
    def beat_factory(self, c):
        self.build_graph()
        self.build_world()
        fac = self.fac
        self.play(FadeIn(fac, shift=UP * 0.2), run_time=c.t(0.08))
        self.add(self.crates, self.crew)
        self.play(FadeIn(self.crates), FadeIn(self.crew, shift=UP * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "ደሞዝ"))
        self.play(FadeIn(self.lockp[0]), FadeIn(self.lockp.title), run_time=0.35)
        for mk, r in zip(("ደሞዝ", "ቴክኖሎጂ", "የጥሬ"), self.lockp.rows):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.3)
        c.until(self.at(c, "በቁልፍ"))
        self.sfx("tick", -6)
        locks = [r[0] for r in self.lockp.rows]
        self.play(*[Indicate(l, color=WHITE, scale_factor=1.35) for l in locks], run_time=0.5)
        self.wait(max(1 / 30, c.left(0.4)))

    def beat_lock(self, c):
        self.play(Circumscribe(self.lockp, color=C_LOCK, time_width=0.6), run_time=c.t(0.18))
        c.until(self.at(c, "የሚቀየረው"))
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.12))
        self.add(*self.live)
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.live), FadeIn(self.meter, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "የዋጋ ደረጃው"))
        self.frozen(self.pread, Indicate(self.axes_grp[1], color=C_P, scale_factor=1.15),
                    Flash(self.ax.c2p(0, self.P.get_value()), color=C_P, line_length=0.18, num_lines=10), run_time=0.7)
        self.drop_dot(rt=0.35)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_rise(self, c, P1=100):
        c.until(self.at(c, "ሲጨምር") - 0.4)
        self.sfx("tick", -8)
        self.play(self.P.animate.set_value(P1), run_time=c.t(0.18), rate_func=smooth)
        c.until(self.at(c, "ወጪው"))
        self.play(*[Indicate(r[0], color=WHITE, scale_factor=1.3) for r in self.lockp.rows], run_time=0.6)
        c.until(self.at(c, "ትርፍ"))
        self.sfx("ding", -12)
        self.frozen(self.meter[3], Indicate(self.meter[2], color=C_PROF, scale_factor=1.2),
                    Flash(self.meter[0].get_top(), color=C_PROF, line_length=0.18, num_lines=10), run_time=0.7)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_more(self, c, Y1=75):
        c.until(self.at(c, "ሰራተኛ") - 0.1)
        self.sfx("whoosh", -12)
        self.play(self.Y.animate.set_value(Y1), self.fac.puffs.animate.shift(UP * 0.12), run_time=c.t(0.3), rate_func=smooth)
        c.until(self.at(c, "ይህንን"))
        self.drop_dot(rt=0.4)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_curve(self, c, quick=False):
        steps = SRAS_PTS[len(self.dots):]
        per = (c.t(0.42) if not quick else c.t(0.45)) / max(1, len(steps))
        for (y, p) in steps:
            self.play(self.P.animate.set_value(p), run_time=per * 0.4)
            self.play(self.Y.animate.set_value(y), run_time=per * 0.4)
            self.drop_dot(rt=max(1 / 30, per * 0.2))
        c.until(self.at(c, "መስመር") - 0.3)
        line = self.sras_line()
        lab = lat("SRAS", M["font"] + 6, color=C_S, weight=BOLD).next_to(line.get_end(), LEFT, buff=0.12).shift(UP * 0.1)
        self.sfx("whoosh", -10)
        self.play(Create(line), run_time=0.8)
        c.until(self.at(c, "ይህ ነው") if not quick else c.dur * 0.85)
        self.sfx("ding", -10)
        self.play(FadeIn(lab, scale=0.6), Indicate(line, color=C_ACC, scale_factor=1.0), run_time=0.6)
        self.sras, self.sras_lab = line, lab
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ the trap: B / D draw a downward line
    def side_panel(self, rows):
        content = VGroup(*rows).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        fit(content, M["side_w"] - 0.4)
        box = SurroundingRectangle(content, buff=0.2, corner_radius=0.14, stroke_color=C_BAD, stroke_width=2.5,
                                   fill_color=C_PANEL, fill_opacity=0.97)
        return VGroup(box, content).move_to(M["side"]).set_z_index(10)

    def beat_trapBD(self, c, quick=False):
        f = 26 if PORTRAIT else 34
        rows = [VGroup(lat("B:", f, color=C_ACCENT, weight=BOLD), lat("P ↑  →  Y ↓", f, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2),
                VGroup(lat("D:", f, color=C_ACCENT, weight=BOLD), lat("P ↓  →  Y ↑", f, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2)]
        panel = self.side_panel(rows)
        olds = [m for m in (getattr(self, "fac", None), getattr(self, "crates", None), getattr(self, "crew", None),
                            getattr(self, "meter", None), getattr(self, "lockp", None)) if m is not None]
        self.drop(*olds, rt=0.35)
        self.play(FadeIn(panel, shift=RIGHT * 0.3), self.sras.animate.set_stroke(opacity=0.35),
                  self.dots.animate.set_opacity(0.35), self.sras_lab.animate.set_opacity(0.35), run_time=0.4)
        self.pen_col = C_BAD
        self.play(self.P.animate.set_value(BD_PTS[0][1]), self.Y.animate.set_value(BD_PTS[0][0]), run_time=0.5)
        c.until(self.at(c, "ዋጋ ሲጨምር") - 0.2)
        red = VGroup()
        per = (c.dur * 0.75 - c.elapsed) / len(BD_PTS)
        for k, (y, p) in enumerate(BD_PTS):
            if k:
                self.play(self.P.animate.set_value(p), self.Y.animate.set_value(y), run_time=max(0.2, per * 0.65))
            d = Dot(self.pt(), radius=0.1, color=C_BAD).set_z_index(7)
            red.add(d)
            self.sfx("pop", -12)
            self.play(FadeIn(d, scale=2.2), run_time=max(0.15, per * 0.3))
        c.until(self.at(c, "ቁልቁል") - 0.2)
        ln = self.bd_line()
        self.play(Create(ln), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.4)))
        self.red_dots, self.bd, self.bd_panel = red, ln, panel

    def beat_adshape(self, c):
        ad = self.bd_line(C_D, 8)
        lab = lat("AD", M["font"] + 8, color=C_D, weight=BOLD).next_to(ad.get_end(), UP, buff=0.12).shift(LEFT * 0.1)
        self.drop(*self.live, rt=0.3)
        c.until(self.at(c, "የዲማንድ") - 0.2)
        self.sfx("whoosh", -10)
        self.play(Transform(self.bd, ad), self.red_dots.animate.set_color(C_D), FadeIn(lab, scale=0.6),
                  self.sras.animate.set_stroke(opacity=1), self.sras_lab.animate.set_opacity(1),
                  self.dots.animate.set_opacity(1), run_time=0.8)
        stamp_t = lat("AD shape, not AS!", 26 if PORTRAIT else 30, color=BG, weight=BOLD)
        stamp = VGroup(RoundedRectangle(corner_radius=0.12, width=stamp_t.width + 0.3, height=stamp_t.height + 0.22,
                                        fill_color=C_D, fill_opacity=1, stroke_width=0), stamp_t)
        stamp_t.move_to(stamp[0])
        stamp.next_to(self.bd_panel[0], DOWN, buff=0.25).rotate(0.06).set_z_index(12)
        self.sfx("pop", -8)
        self.play(FadeIn(stamp, scale=1.6), run_time=0.35)
        # option A: "quantity demanded" → AD too
        c.until(self.at(c, "ኤም") - 0.1)
        f = 26 if PORTRAIT else 32
        arow = VGroup(lat("A:", f, color=C_ACCENT, weight=BOLD), lat("quantity demanded", f, color=C_D, weight=BOLD)).arrange(RIGHT, buff=0.2)
        arow.next_to(stamp, DOWN, buff=0.35).align_to(self.bd_panel[1], LEFT).set_z_index(12)
        fit(arow, M["side_w"])
        if PORTRAIT:
            arow.next_to(stamp, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(arow, shift=RIGHT * 0.2), run_time=0.4)
        c.until(self.at(c, "ያም") - 0.2)
        anims = [Indicate(lab, color=C_D, scale_factor=1.3), Indicate(arow[1], color=C_D, scale_factor=1.1)]
        if not PORTRAIT:
            anims.append(GrowArrow(Arrow(arow.get_right(), lab.get_left(), buff=0.12, color=C_D, stroke_width=5)))
        self.play(*anims, run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.4)))

    # ------------------------------------------------------------------ after the reveal
    def beat_tip(self, c):
        f = 30 if PORTRAIT else 38
        r1 = VGroup(slope_icon(True, C_S, 1.1), lat("SRAS:", f, color=C_S, weight=BOLD),
                    lat("P ↑ → Y ↑", f, color=INK, weight=BOLD), am("አብረው", f - 4, color=C_S, weight=BOLD)).arrange(RIGHT, buff=0.25)
        r2 = VGroup(slope_icon(False, C_D, 1.1), lat("AD:", f, color=C_D, weight=BOLD),
                    lat("P ↑ → Y ↓", f, color=INK, weight=BOLD), am("ተቃራኒ", f - 4, color=C_D, weight=BOLD)).arrange(RIGHT, buff=0.25)
        g = self.card("የፈተና ምክር", [r1, r2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for marker, b in zip(("ሰፕላይ ላይ", "ዲማንድ ላይ"), content[1:]):
            c.until(self.at(c, marker))
            self.sfx("pop", -12)
            self.play(FadeIn(b, shift=UP * 0.2), Create(b[0][1]), run_time=0.5)
        self.play(Indicate(content[1], color=C_ACC, scale_factor=1.05), run_time=max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": False, "C": True, "D": False}
WHY = {"A": "quantity demanded = AD",
       "B": "P ↑ → Y ↓ = AD ቅርጽ",
       "D": "P ↓ → Y ↑ = AD ቅርጽ"}
RECAP = ["SRAS = quantity supplied", "P ↑ → Y ↑ (ወደ ላይ ይወጣል)", "ceteris paribus = ሌሎች ተቆልፈው"]
HL = ("short-run", "aggregate", "supply")


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.08))
            self.beat_brand(c, frac=0.6)
        self.build_question(Q, highlight=HL)
        for g in self.q_hl:
            g.set_color(C_S)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Indicate(self.q_hl, color=C_S, scale_factor=1.12), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen; a 2-line caption would cover them
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("factory") as c:
            self.clear(c.t(0.06))
            self.beat_factory(c)
        with self.cue("lock") as c:
            self.beat_lock(c)
        with self.cue("rise") as c:
            self.beat_rise(c)
        with self.cue("more") as c:
            self.beat_more(c)
        with self.cue("curve") as c:
            self.beat_curve(c)
        with self.cue("trapBD") as c:
            self.beat_trapBD(c)
        with self.cue("adshape") as c:
            self.beat_adshape(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
            self.wait(max(1 / 30, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "short-run equilibrium")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=HL)
        for g in self.q_hl:
            g.set_color(C_S)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_S, scale_factor=1.12), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_build") as c:
            self.clear(0.3)
            self.build_graph()
            self.build_world()
            self.add(self.crates, self.crew, *self.live)
            self.play(FadeIn(self.fac), FadeIn(self.crates), FadeIn(self.crew), FadeIn(self.meter), FadeIn(self.lockp),
                      Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), FadeIn(self.live), run_time=0.6)
            self.play(*[Indicate(r[0], color=WHITE, scale_factor=1.3) for r in self.lockp.rows], run_time=0.5)
            self.drop_dot(rt=0.3)
            c.until(self.at(c, "ዋጋ ሲጨምር") - 0.2)
            self.beat_curve(c, quick=True)
        with self.cue("trapBD") as c:
            self.beat_trapBD(c, quick=True)
        with self.cue("adshape") as c:
            self.beat_adshape(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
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
