"""2017 E.C. Economics · Question 5 — which statement is true about short-run equilibrium in the economy?

Answer B: short-run macroeconomic equilibrium is where aggregate demand (AD) meets (short-run) aggregate supply
(SRAS): one price level P* and one real output Y* at which what firms produce equals what buyers want.
    A  shortage → firms DECREASE output   → wrong direction: a shortage makes firms produce MORE, P rises
    C  surplus → firms cut output, …      → half-right, but it describes the ADJUSTMENT towards equilibrium, not
                                            what equilibrium IS (and "consumption increase consumption" is garbled)
    D  LRAS ∩ SRAS                        → no demand in it; that point can sit off the AD line (long-run
                                            equilibrium needs AD, SRAS and LRAS all meeting)

The picture (continues Q4's P–Y graph): SRAS built from orange dots, AD from blue dots, they meet at a glowing E
(P* = 110, Y* = 100). A violet price dial on the P axis drives a live horizontal price line that hits AD (Qd, blue
dot) and SRAS (Qs, orange dot); the gap between them is the surplus (rose) / shortage (cyan) bar. A side panel has
live Qs / Qd readouts, a shelf that piles up unsold crates (surplus) or shows dashed empty slots (shortage), and a
ball in a bowl whose position follows P − P*: from above or below, the ball rolls to the bottom = E.
Then a vertical teal LRAS at Y = 130 meets SRAS at (130, 140), where buyers only want 70: not an equilibrium.

    SRAS: P = 10 + Y      AD: P = 210 − Y      E = (Y 100, P 110)
    P = 140 → Qs 130, Qd 70  (surplus 60)      P = 80 → Qs 70, Qd 130 (shortage 60)
    LRAS: Y = 130 → SRAS ∩ LRAS = (130, 140), AD at that P only buys 70
Colours: price violet · SRAS orange · AD blue · LRAS teal · equilibrium white glow · surplus rose · shortage cyan.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # aggregate demand — blue
C_S = "#FB923C"       # short-run aggregate supply — orange
C_L = "#2DD4BF"       # long-run aggregate supply — teal
C_P = "#A78BFA"       # price level — violet
C_E = "#F8FAFC"       # equilibrium point — white glow
C_SUR = "#FB7185"     # surplus — rose
C_SHO = "#22D3EE"     # shortage — cyan
C_HL = "#F472B6"      # neutral highlight on the question card (same for every option)
PSTAR, YSTAR, YF = 110, 100, 130
SRAS_DOTS = [(50, 60), (75, 85), (125, 135), (150, 160)]
AD_DOTS = [(60, 150), (85, 125), (115, 95), (140, 70)]

_vs.SUB_COLOURS += [(r"\bSRAS\b", C_S), (r"\bLRAS\b", C_L), (r"\bAD\b", C_D), (r"surplus", C_SUR),
                    (r"shortage", C_SHO)]

if PORTRAIT:
    M = dict(ax_c=np.array([0.1, 3.0, 0]), ax_w=5.4, ax_h=3.9, font=22,
             rd=np.array([-1.95, 0.2, 0]), shelf=np.array([-1.95, -1.45, 0]), bowl=np.array([1.45, -0.75, 0]),
             bs=0.8, side=np.array([L["cx"], -0.6, 0]), side_w=6.0)
else:
    M = dict(ax_c=np.array([3.55, 0.2, 0]), ax_w=6.3, ax_h=5.3, font=26,
             rd=np.array([-3.75, 2.05, 0]), shelf=np.array([-4.95, -0.35, 0]), bowl=np.array([-2.0, -0.6, 0]),
             bs=1.0, side=np.array([-3.6, 0.2, 0]), side_w=5.6)


def sras_p(y):
    return 10 + y


def ad_p(y):
    return 210 - y


def glow_dot(pt, color=C_E, r=0.13):
    halo = VGroup(*[Circle(radius=r * k, stroke_width=0, fill_color=color, fill_opacity=0.11) for k in (3.2, 2.5, 1.9)])
    core = Dot(radius=r, color=color)
    return VGroup(halo, core).move_to(pt).set_z_index(9)


def crate(s=1.0, color=C_SUR):
    box = RoundedRectangle(corner_radius=0.04 * s, width=0.42 * s, height=0.36 * s, fill_color=color, fill_opacity=1,
                           stroke_color="#4C0519", stroke_width=2)
    slat = Line(box.get_left() + RIGHT * 0.04 * s, box.get_right() + LEFT * 0.04 * s, color="#4C0519", stroke_width=2)
    return VGroup(box, slat)


def slot(s=1.0, color=C_SHO):
    return DashedVMobject(RoundedRectangle(corner_radius=0.04 * s, width=0.42 * s, height=0.36 * s, color=color,
                                           stroke_width=2.5), num_dashes=14)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ graph
    def make_axes(self, center=None, w=None, h=None, labels=True):
        ax = Axes(x_range=[0, 170, 170], y_range=[0, 180, 180], x_length=w or M["ax_w"], y_length=h or M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"] if center is None else center)
        f = M["font"]
        grp = VGroup(ax)
        if labels:
            ylab = lat("Price level (P)", f - 2, color=C_P, weight=BOLD).next_to(ax.c2p(0, 180), RIGHT, buff=0.15).shift(DOWN * 0.08)
            xlab = lat("Real output (Y)", f - 2, color=INK, weight=BOLD).next_to(ax.c2p(170, 0), UP, buff=0.14).align_to(ax.c2p(170, 0), RIGHT)
            grp.add(ylab, xlab)
        return ax, grp

    def lines_for(self, ax, w=7):
        sras = Line(ax.c2p(25, sras_p(25)), ax.c2p(150, sras_p(150)), color=C_S, stroke_width=w).set_z_index(3)
        ad = Line(ax.c2p(40, ad_p(40)), ax.c2p(165, ad_p(165)), color=C_D, stroke_width=w).set_z_index(3)
        lras = Line(ax.c2p(YF, 12), ax.c2p(YF, 175), color=C_L, stroke_width=w).set_z_index(3)
        f = M["font"] + 4
        ls = lat("SRAS", f, color=C_S, weight=BOLD).next_to(sras.get_end(), LEFT, buff=0.15).shift(UP * 0.1)
        ld = lat("AD", f, color=C_D, weight=BOLD).next_to(ad.get_end(), UP, buff=0.12)
        ll = lat("LRAS", f, color=C_L, weight=BOLD).next_to(lras.get_start(), LEFT, buff=0.12).shift(UP * 0.3)
        return sras, ad, lras, ls, ld, ll

    def build_graph(self):
        self.P = ValueTracker(PSTAR)
        ax, grp = self.make_axes()
        self.ax, self.axes_grp = ax, grp
        self.sras, self.ad, self.lras, self.sras_lab, self.ad_lab, self.lras_lab = self.lines_for(ax)
        self.E = glow_dot(ax.c2p(YSTAR, PSTAR))
        f = M["font"]
        self.e_guides = VGroup(DashedLine(ax.c2p(0, PSTAR), ax.c2p(YSTAR, PSTAR), color=C_E, stroke_width=2.5, dash_length=0.08),
                               DashedLine(ax.c2p(YSTAR, PSTAR), ax.c2p(YSTAR, 0), color=C_E, stroke_width=2.5, dash_length=0.08)).set_z_index(2)
        self.e_labs = VGroup(MathTex("P^*", font_size=f * 1.5, color=C_E).next_to(ax.c2p(0, PSTAR), RIGHT, buff=0.12).shift(UP * 0.22),
                             MathTex("Y^*", font_size=f * 1.5, color=C_E).next_to(ax.c2p(YSTAR, 0), DOWN, buff=0.12),
                             lat("E", f + 6, color=C_E, weight=BOLD).next_to(ax.c2p(YSTAR, PSTAR), RIGHT, buff=0.28).shift(DOWN * 0.05))

        # ---- live price line: dial, P number, Qd (AD) and Qs (SRAS) dots, gap bar
        def pdial():
            y = ax.c2p(0, self.P.get_value())
            tri = Triangle(fill_color=C_P, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI / 2).next_to(y, LEFT, buff=0.04)
            return VGroup(tri, Dot(y, radius=0.09, color=C_P)).set_z_index(8)
        self.pdial = always_redraw(pdial)
        pnum = DecimalNumber(PSTAR, num_decimal_places=0, font_size=f * 1.3, color=C_P)

        def upd_p(m):
            m.set_value(self.P.get_value())
            m.next_to(ax.c2p(0, self.P.get_value()), LEFT, buff=0.3)
            for sub in m.get_family():
                sub.set_z_index(20)
        pnum.add_updater(upd_p)
        self.pnum = pnum

        def pline():
            p = self.P.get_value()
            return DashedLine(ax.c2p(0, p), ax.c2p(168, p), color=C_P, stroke_width=2.5, dash_length=0.08).set_z_index(2)
        self.pline = always_redraw(pline)

        def gap():
            p = self.P.get_value()
            qs, qd = p - 10, 210 - p
            if abs(qs - qd) < 1.5:
                return VGroup()
            col = C_SUR if qs > qd else C_SHO
            return Line(ax.c2p(min(qs, qd), p), ax.c2p(max(qs, qd), p), color=col, stroke_width=12, stroke_opacity=0.85).set_z_index(4)
        self.gap = always_redraw(gap)

        def gap_lab():
            p = self.P.get_value()
            qs, qd = p - 10, 210 - p
            if abs(qs - qd) < 12:
                return VGroup()
            sur = qs > qd
            t = lat("surplus" if sur else "shortage", f - 2, color=C_SUR if sur else C_SHO, weight=BOLD)
            mid = ax.c2p((qs + qd) / 2, p)
            return t.next_to(mid, UP if sur else DOWN, buff=0.14).set_z_index(10)
        self.gap_lab = always_redraw(gap_lab)

        self.qs_dot = always_redraw(lambda: Dot(ax.c2p(self.P.get_value() - 10, self.P.get_value()), radius=0.11, color=C_S).set_z_index(8))
        self.qd_dot = always_redraw(lambda: Dot(ax.c2p(210 - self.P.get_value(), self.P.get_value()), radius=0.11, color=C_D).set_z_index(8))
        self.live = VGroup(self.pline, self.gap, self.gap_lab, self.qs_dot, self.qd_dot, self.pdial, self.pnum)

    def dots_line(self, pts, color, rt):
        dots = VGroup(*[Dot(self.ax.c2p(y, p), radius=0.1, color=color).set_z_index(7) for y, p in pts])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=2.2) for d in dots], lag_ratio=0.35), run_time=rt)
        return dots

    # ------------------------------------------------------------------ side panel: Qs/Qd readouts, shelf, bowl
    def build_panel(self):
        f = 24 if PORTRAIT else 28
        P = self.P

        def num(fn, color):
            d = DecimalNumber(fn(), num_decimal_places=0, font_size=f * 1.45, color=color)

            def upd(m):
                m.set_value(fn())
                for sub in m.get_family():
                    sub.set_z_index(20)
            d.add_updater(upd)
            return d
        rows = VGroup()
        for name, amh, fn, col in (("Qs", "ድርጅቶች ያመርታሉ", lambda: P.get_value() - 10, C_S),
                                   ("Qd", "ገዢዎች ይገዛሉ", lambda: 210 - P.get_value(), C_D)):
            lab = VGroup(lat(name, f + 4, color=col, weight=BOLD), am(amh, f - 6, color=DIM)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            n = num(fn, col)
            row = VGroup(lab, n).arrange(RIGHT, buff=0.35)
            n.add_updater(lambda m, lab=lab: m.next_to(lab, RIGHT, buff=0.35))
            rows.add(row)
        rows.arrange(DOWN, buff=0.22 if PORTRAIT else 0.3, aligned_edge=LEFT)
        rows.move_to(M["rd"])
        self.reads = rows

        # shelf: unsold crates pile up (surplus) or dashed empty slots (shortage); 1 crate per 10 units
        s = 0.85 if PORTRAIT else 1.0
        shelf_c = M["shelf"]
        board = Line(shelf_c + LEFT * 1.45 * s, shelf_c + RIGHT * 1.45 * s, color=DIM, stroke_width=6)
        legs = VGroup(Line(board.get_start(), board.get_start() + DOWN * 0.3 * s, color=DIM, stroke_width=5),
                      Line(board.get_end(), board.get_end() + DOWN * 0.3 * s, color=DIM, stroke_width=5))

        def stock2():
            p = P.get_value()
            diff = (p - 10) - (210 - p)
            n = min(6, int(round(abs(diff) / 10)))
            g = VGroup()
            if n == 0:
                return g
            for k in range(n):
                it = crate(s) if diff > 0 else slot(s)
                col, row = k % 3, k // 3
                it.move_to(board.get_center() + RIGHT * (col - 1) * 0.5 * s + UP * (0.22 + row * 0.4) * s)
                g.add(it)
            return g
        self.stock = always_redraw(stock2)

        def status():
            p = P.get_value()
            diff = (p - 10) - (210 - p)
            if abs(diff) < 1.5:
                t = VGroup(lat("Qs = Qd", f, color=C_E, weight=BOLD), check_mark(r=0.16)).arrange(RIGHT, buff=0.15)
            elif diff > 0:
                t = VGroup(lat("surplus", f, color=C_SUR, weight=BOLD), am("ያልተሸጠ", f - 4, color=C_SUR)).arrange(RIGHT, buff=0.15)
            else:
                t = VGroup(lat("shortage", f, color=C_SHO, weight=BOLD), am("ባዶ መደርደሪያ", f - 4, color=C_SHO)).arrange(RIGHT, buff=0.15)
            return t.next_to(legs, DOWN, buff=0.15).set_x(board.get_x())
        self.status = always_redraw(status)
        self.shelf = VGroup(board, legs)

        # bowl: ball position follows P − P*
        bs = M["bs"]
        bc = M["bowl"]
        hw = 1.15 * bs

        def bowl_pt(u):          # u in [-1, 1] across the bowl
            return bc + RIGHT * u * hw + UP * (u * u) * 0.95 * bs
        bowl = VMobject(color=INK, stroke_width=5).set_points_smoothly([bowl_pt(u) for u in np.linspace(-1.05, 1.05, 25)])
        self.ball_u = ValueTracker(0.0)

        def ball():
            u = self.ball_u.get_value()
            pt = bowl_pt(u)
            tang = np.array([1.0, 2 * u * 0.95 * bs / hw, 0])
            nrm = np.array([-tang[1], tang[0], 0]) / np.linalg.norm(tang)
            return Circle(radius=0.17 * bs, fill_color=C_E, fill_opacity=1, stroke_color=C_P, stroke_width=3
                          ).move_to(pt + nrm * 0.17 * bs).set_z_index(9)
        self.ball = always_redraw(ball)
        self.ball_u.add_updater(lambda m: m.set_value(np.clip((P.get_value() - PSTAR) / 36, -1, 1)))
        self.add(self.ball_u)
        star = VGroup(Dot(bowl_pt(0) + DOWN * 0.02, radius=0.05, color=C_E),
                      lat("E", 22 if PORTRAIT else 26, color=C_E, weight=BOLD).next_to(bowl_pt(0), DOWN, buff=0.12))
        self.bowl = VGroup(bowl, star)
        self.panel_static = VGroup(self.shelf, self.bowl)
        self.panel_live = VGroup(self.reads, self.stock, self.status, self.ball)

    # ------------------------------------------------------------------ hook: which crossing?
    def beat_hook(self, c):
        if PORTRAIT:
            title = am("የአጭር ጊዜ ሚዛን የቱ ነው?", 44, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.85)
            ax, grp = self.make_axes(center=np.array([L["cx"] + 0.2, 1.6, 0]), w=5.8, h=5.0)
        else:
            title = am("የአጭር ጊዜ ሚዛን የቱ ነው?", 56, weight=BOLD).move_to(UP * 3.2)
            ax, grp = self.make_axes(center=np.array([0, -0.45, 0]), w=7.6, h=5.2)
        fit(title)
        sras, ad, lras, ls, ld, ll = self.lines_for(ax)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(grp[0]), FadeIn(grp[1:]), run_time=min(0.8, c.t(0.1)))
        self.play(Create(sras), Create(ad), Create(lras), FadeIn(ls), FadeIn(ld), FadeIn(ll), run_time=c.t(0.12))
        f = 30 if PORTRAIT else 34
        pts, tags = [], []
        for (y, p), txt, side in (((YSTAR, PSTAR), "AD ∩ SRAS ?", LEFT), ((YF, sras_p(YF)), "SRAS ∩ LRAS ?", LEFT)):
            d = glow_dot(ax.c2p(y, p), C_E, 0.12)
            t = lat(txt, f, color=C_E, weight=BOLD)
            bg = BackgroundRectangle(t, color=BG, fill_opacity=0.85, buff=0.08)
            tag = VGroup(bg, t).next_to(d, side, buff=0.2).set_z_index(12)
            pts.append(d)
            tags.append(tag)
        tags[1].shift(UP * 0.35)
        tags[0].shift(DOWN * 0.3)
        for marker, d, tg in zip(("ዲማንድ ከሰፕላይ", "ሰፕላይ ከሰፕላይ"), pts, tags):
            c.until(self.at(c, marker))
            self.sfx("pop", -10)
            self.play(FadeIn(d, scale=2.5), FadeIn(tg, shift=RIGHT * 0.2), run_time=0.4)
        self.play(Wiggle(tags[0]), Wiggle(tags[1]), *[Indicate(d, color=C_E, scale_factor=1.4) for d in pts],
                  run_time=max(0.3, c.left(0.7)))
        self.hook = VGroup(title, grp, sras, ad, lras, ls, ld, ll, *pts, *tags)

    # ------------------------------------------------------------------ question card + trap
    KEYW = {"A": ("shortage",), "B": ("demand",), "C": ("surplus",), "D": ("long-run",)}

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
            g = self.row_words(row, self.KEYW[k])
            self.play(g.animate.set_color(C_HL), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        A, B, C_, D = self.opts
        self.play(A.animate.set_opacity(0.35), C_.animate.set_opacity(0.35), B[0].animate.set_stroke(C_HL, width=4),
                  D[0].animate.set_stroke(C_HL, width=4), run_time=c.t(0.08))
        wb = self.row_words(B, ("intersection",))
        wd = self.row_words(D, ("intersection",))
        ub = Underline(wb, color=C_HL, stroke_width=5, buff=0.04)
        ud = Underline(wd, color=C_HL, stroke_width=5, buff=0.04)
        c.until(self.at(c, "መገናኛ"))
        self.sfx("pop", -12)
        self.play(Create(ub), Create(ud), Indicate(wb, color=C_HL, scale_factor=1.15), Indicate(wd, color=C_HL, scale_factor=1.15),
                  run_time=0.6)
        f = 22 if PORTRAIT else 26
        chips = VGroup(self.row_chip(1, [lat("AD ∩ AS", f, color=C_HL, weight=BOLD), lat("?", f, color=INK, weight=BOLD)],
                                     color=C_HL, cover=0.22),
                       self.row_chip(3, [lat("LRAS ∩ SRAS", f, color=C_HL, weight=BOLD), lat("?", f, color=INK, weight=BOLD)],
                                     color=C_HL, cover=0.22))
        c.until(self.at(c, "የሚገናኙት"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(ch, shift=LEFT * 0.2) for ch in chips], lag_ratio=0.4), run_time=0.7)
        self.play(*[Indicate(ch, color=C_HL, scale_factor=1.08) for ch in chips], run_time=max(0.3, c.left(0.7)))
        self.trap_bits = VGroup(ub, ud, chips)

    # ------------------------------------------------------------------ AD meets SRAS
    def beat_draw(self, c, quick=False):
        self.build_graph()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.07))
        # SRAS: Q4's dots, then the line
        sd = self.dots_line(SRAS_DOTS, C_S, c.t(0.12))
        self.play(Create(self.sras), FadeIn(self.sras_lab, scale=0.6), run_time=c.t(0.09))
        c.until(self.at(c, "ዲማንድ") - 0.1)
        ad_d = self.dots_line(AD_DOTS, C_D, c.t(0.12))
        self.play(Create(self.ad), FadeIn(self.ad_lab, scale=0.6), run_time=c.t(0.09))
        self.play(FadeOut(sd), FadeOut(ad_d), run_time=0.25)
        c.until(self.at(c, "ሁለቱ"))
        self.sfx("sparkle", -10)
        self.play(FadeIn(self.E, scale=3), Flash(self.E, color=C_E, line_length=0.22, num_lines=12, flash_radius=0.35),
                  run_time=0.6)
        c.until(self.at(c, "የአጭር ጊዜ ሚዛን") - 0.1)
        self.play(Create(self.e_guides), FadeIn(self.e_labs, scale=0.6), run_time=0.6)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.35), run_time=max(0.3, c.left(0.6)))

    def beat_meet(self, c):
        self.build_panel()
        self.add(*self.live)
        self.play(FadeIn(self.live), FadeIn(self.panel_static), FadeIn(self.reads), FadeIn(self.status), FadeIn(self.ball),
                  run_time=c.t(0.15))
        self.add(self.stock)
        c.until(self.at(c, "የሚመረተውና"))
        self.sfx("pop", -12)
        self.frozen(self.reads[0][1], Indicate(self.reads[0][0], color=C_S, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "የሚገዛው"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "እኩል"))
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.4), run_time=max(0.3, min(0.8, c.left(0.6))))

    def beat_above(self, c, P1=140):
        c.until(self.at(c, "በላይ") - 0.3)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P1), run_time=c.t(0.28), rate_func=smooth)
        c.until(self.at(c, "ብዙ ያመርታሉ"))
        self.frozen(self.reads[0][1], Indicate(self.reads[0][0], color=C_S, scale_factor=1.2),
                    Flash(self.qs_dot.get_center(), color=C_S, line_length=0.16, num_lines=10), run_time=0.6)
        c.until(self.at(c, "ትንሽ"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.2),
                    Flash(self.qd_dot.get_center(), color=C_D, line_length=0.16, num_lines=10), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.3)))

    def slide(self, c, target, color, marker, frac=0.45):
        """price slides back to P* with an arrow on the P axis (the adjustment)."""
        p0 = self.P.get_value()
        a = Arrow(self.ax.c2p(0, p0) + RIGHT * 0.45, self.ax.c2p(0, target) + RIGHT * 0.45, buff=0.0, color=color,
                  stroke_width=8, max_tip_length_to_length_ratio=0.35).set_z_index(10)
        c.until(self.at(c, marker) - 0.2)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a), run_time=0.4)
        self.play(self.P.animate.set_value(target), run_time=max(0.6, c.left(frac)), rate_func=smooth)
        return a

    def beat_fall(self, c):
        c.until(self.at(c, "ያልተሸጠ"))
        self.frozen(self.stock, Wiggle(self.stock, scale_value=1.15), Indicate(self.status, color=C_SUR, scale_factor=1.1),
                    run_time=0.7)
        self.arr_dn = self.slide(c, PSTAR, C_SUR, "ድርጅቶች", frac=0.7)
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.3), run_time=max(1 / 30, min(0.5, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_below(self, c, P2=80):
        self.play(FadeOut(self.arr_dn), run_time=0.3)
        c.until(self.at(c, "በታች") - 0.3)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P2), run_time=c.t(0.25), rate_func=smooth)
        c.until(self.at(c, "ብዙ ይፈልጋሉ"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.2), run_time=0.5)
        c.until(self.at(c, "ባዶ"))
        self.frozen(self.stock, Indicate(self.stock, color=C_SHO, scale_factor=1.15), run_time=0.6)
        c.until(self.at(c, "እጥረት"))
        self.sfx("pop", -10)
        self.frozen(self.status, Indicate(self.status, color=C_SHO, scale_factor=1.2), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.3)))

    def a_stamp(self):
        f = 22 if PORTRAIT else 26
        t = VGroup(lat("A:", f, color=C_ACCENT, weight=BOLD), lat("shortage → output ↓", f, color=INK, weight=BOLD),
                   x_mark(r=0.17)).arrange(RIGHT, buff=0.15)
        box = SurroundingRectangle(t, buff=0.14, corner_radius=0.12, stroke_color=C_BAD, stroke_width=3, fill_color=BG,
                                   fill_opacity=0.96)
        g = VGroup(box, t).set_z_index(15)
        if PORTRAIT:
            g.move_to(np.array([L["cx"], 0.95, 0]))
        else:
            g.move_to(M["side"] + DOWN * 2.35)
        return g

    def beat_rise(self, c):
        c.until(self.at(c, "ይጨምራሉ") - 0.1)
        up = Arrow(self.qs_dot.get_center() + DOWN * 0.05, self.qs_dot.get_center() + RIGHT * 0.9, buff=0, color=C_S,
                   stroke_width=7).set_z_index(10)
        self.sfx("pop", -10)
        self.play(GrowArrow(up), Indicate(self.reads[0][0], color=C_S, scale_factor=1.2), run_time=0.5)
        c.until(self.at(c, "አይቀንሱም") - 0.1)
        st = self.a_stamp()
        self.sfx("tick", -6)
        self.play(FadeIn(st, scale=1.5), run_time=0.35)
        self.play(FadeOut(up), run_time=0.2)
        self.arr_up = self.slide(c, PSTAR, C_SHO, "ዋጋውም", frac=0.75)
        self.a_note = st
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_bowl(self, c):
        # both adjustments: rose arrow from above, cyan from below, converge on P*
        dn = Arrow(self.ax.c2p(0, 145) + RIGHT * 0.45, self.ax.c2p(0, PSTAR + 4) + RIGHT * 0.45, buff=0, color=C_SUR,
                   stroke_width=8, max_tip_length_to_length_ratio=0.35).set_z_index(10)
        self.drop(self.a_note, rt=0.3)
        c.until(self.at(c, "ከላይም"))
        self.play(GrowArrow(dn), run_time=0.4)
        c.until(self.at(c, "ከታችም"))
        self.play(self.arr_up.animate.put_start_and_end_on(self.ax.c2p(0, 75) + RIGHT * 0.45,
                                                          self.ax.c2p(0, PSTAR - 4) + RIGHT * 0.45), run_time=0.4)
        # the ball wobbles: above, below, settle
        c.until(self.at(c, "ኳስ") - 0.2)
        for p, rt in ((132, 0.5), (92, 0.6), (122, 0.5), (102, 0.45), (PSTAR, 0.4)):
            self.play(self.P.animate.set_value(p), run_time=rt, rate_func=smooth)
        c.until(self.at(c, "ወደዚህ"))
        self.sfx("ding", -10)
        self.play(Flash(self.E, color=C_E, line_length=0.25, num_lines=14, flash_radius=0.4),
                  Indicate(self.E, color=C_E, scale_factor=1.5), Indicate(self.bowl[1], color=C_E, scale_factor=1.3),
                  run_time=0.7)
        self.adj_arrows = VGroup(dn, self.arr_up)
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ D: LRAS meets SRAS off the AD line
    def beat_lras(self, c, quick=False):
        olds = [getattr(self, n, None) for n in ("adj_arrows", "panel_static", "panel_live", "gap", "gap_lab", "qs_dot", "qd_dot")]
        olds = [m for m in olds if m is not None]
        if olds:
            self.drop(*olds, rt=0.3)
        if hasattr(self, "ball_u"):
            self.ball_u.clear_updaters()
        f = 26 if PORTRAIT else 30
        drow = VGroup(lat("D:", f, color=C_ACCENT, weight=BOLD), lat("LRAS ∩ SRAS", f, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.2)
        box = SurroundingRectangle(drow, buff=0.18, corner_radius=0.14, stroke_color=C_HL, stroke_width=2.5, fill_color=C_PANEL,
                                   fill_opacity=0.97)
        dpanel = VGroup(box, drow).set_z_index(10)
        dpanel.move_to(np.array([L["cx"], 0.4, 0]) if PORTRAIT else M["side"] + UP * 1.6)
        self.play(FadeIn(dpanel, shift=RIGHT * 0.3), run_time=0.4)
        mk = "ሰፕላይ ከሰፕላይ" if quick else "ቀጥ ያለውን"
        c.until(self.at(c, mk) - 0.3)
        self.sfx("whoosh", -10)
        self.play(Create(self.lras), FadeIn(self.lras_lab, scale=0.6), run_time=0.7)
        X = glow_dot(self.ax.c2p(YF, sras_p(YF)), C_E, 0.12)
        self.sfx("pop", -10)
        self.play(FadeIn(X, scale=2.5), run_time=0.35)
        # at that price level (140) buyers on AD only want 70: a rose gap, so it is not an equilibrium
        c.until(self.at(c, "ዲማንድ ላይ" if not quick else "ዲማንድ") - 0.4)
        self.play(self.P.animate.set_value(sras_p(YF)), run_time=0.5)
        qd = Dot(self.ax.c2p(210 - sras_p(YF), sras_p(YF)), radius=0.11, color=C_D).set_z_index(8)
        gapl = Line(self.ax.c2p(210 - sras_p(YF), sras_p(YF)), self.ax.c2p(YF, sras_p(YF)), color=C_SUR, stroke_width=12,
                    stroke_opacity=0.85).set_z_index(4)
        self.play(FadeIn(qd, scale=2), Create(gapl), run_time=0.5)
        xm = x_mark(r=0.2).next_to(X, RIGHT, buff=0.08).shift(DOWN * 0.18).set_z_index(15)
        no = VGroup(am("AD ላይ የለም", 24 if PORTRAIT else 28, color=C_BAD, weight=BOLD), xm.copy()).arrange(RIGHT, buff=0.15)
        no.next_to(dpanel, DOWN, buff=0.3).set_z_index(12)
        self.sfx("tick", -6)
        self.play(FadeIn(xm, scale=1.6), FadeIn(no, shift=UP * 0.2), Wiggle(X), run_time=0.6)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.4), run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ TikTok: both adjustments at once
    def beat_tt_adjust(self, c):
        self.build_panel()
        self.add(*self.live)
        self.play(FadeIn(self.live), FadeIn(self.panel_static), FadeIn(self.reads), FadeIn(self.status), FadeIn(self.ball),
                  run_time=0.4)
        self.add(self.stock)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(140), run_time=c.t(0.12), rate_func=smooth)
        c.until(self.at(c, "ዋጋው ይወርዳል") - 0.3)
        self.play(self.P.animate.set_value(PSTAR), run_time=c.t(0.14), rate_func=smooth)
        c.until(self.at(c, "ከታች") - 0.3)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(80), run_time=c.t(0.12), rate_func=smooth)
        c.until(self.at(c, "ምርት ይጨምራል") - 0.2)
        self.play(self.P.animate.set_value(PSTAR), run_time=max(0.5, c.left(0.6)), rate_func=smooth)
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.4), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ answer reveal
    def beat_answer(self, c, key, verdicts, head="ትክክለኛው መልስ"):
        """Kit beat_answer, but when the tag would cover the answer's own words (B wraps to 2 lines in 9:16), the
        tag sits beside the answer's SHORTER last line (inside the row, left of the ✓) instead of on the top border."""
        k = list(verdicts).index(key)
        row = self.opts[k]
        last = row[2][-1]
        tag = self.badge("ANSWER  " + key, color=C_ACC, size=22)
        right_lim = row[0].get_right()[0] - (0.75 if PORTRAIT else 0.85)
        top_right = VGroup(*row[1:]).get_right()[0]
        room = right_lim - last.get_right()[0] - 0.25
        if right_lim - top_right < tag.width + 0.3:
            self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
            if room >= 0.7:     # beside the (shorter) last line, inside the row
                tag.scale_to_fit_height(min(tag.height, row[0].height - 0.12, max(0.3, last.height * 1.3)))
                if tag.width > room:
                    tag.scale_to_fit_width(room)
                tag.move_to([right_lim - 0.1 - tag.width / 2, last.get_y(), 0]).set_z_index(15)
            else:               # on the top border, thin enough to stay inside the row's text padding
                pad = row[0].get_top()[1] - VGroup(*row[2]).get_top()[1]
                tag.scale_to_fit_height(max(0.24, 2 * pad - 0.06))
                tag.move_to([right_lim - tag.width / 2, row[0].get_top()[1], 0])
                plate = BackgroundRectangle(tag, color="#2A2610", fill_opacity=1, buff=0.01)
                tag = VGroup(plate, tag).set_z_index(15)
            for r in self.opts:
                r[0].set_stroke(DIM, width=2.5)
            self.play(FadeIn(self.qcard), run_time=c.t(0.12))
            marks = VGroup()
            for i, L_ in enumerate(verdicts):
                m = self.mark(i, ok=verdicts[L_])
                marks.add(m)
                self.sfx("pop", -16)
                self.play(FadeIn(m, scale=0.5), run_time=c.t(0.07))
            self.sfx("sparkle", -6)
            self.sfx("ding", -10, 0.1)
            self.play(row[0].animate.set_stroke(C_ACC, width=7).set_fill("#2A2610", opacity=1),
                      *[self.opts[j].animate.set_opacity(0.45) for j in range(len(verdicts)) if j != k],
                      FadeIn(tag, shift=LEFT * 0.2), run_time=c.t(0.18))
            self.play(Flash(row[1], color=C_ACC, line_length=0.35, num_lines=14), run_time=c.left(0.6))
            self.answer_grp = VGroup(marks, tag)
            self.answer_tag, self.answer_k = tag, k
            return
        super().beat_answer(c, key, verdicts, head)

    # ------------------------------------------------------------------ after the reveal
    def beat_tip(self, c):
        f = 28 if PORTRAIT else 36
        def inter(*names):
            cols = {"AD": C_D, "SRAS": C_S, "LRAS": C_L}
            parts = []
            for k, n in enumerate(names):
                if k:
                    parts.append(lat("∩", f, color=INK, weight=BOLD))
                parts.append(lat(n, f, color=cols[n], weight=BOLD))
            return VGroup(*parts).arrange(RIGHT, buff=0.15)
        r1 = VGroup(am("አጭር ጊዜ", f - 2, color=INK, weight=BOLD), lat("=", f, color=DIM), inter("AD", "SRAS")).arrange(RIGHT, buff=0.3)
        r2 = VGroup(am("ረጅም ጊዜ", f - 2, color=INK, weight=BOLD), lat("=", f, color=DIM), inter("AD", "SRAS", "LRAS")).arrange(RIGHT, buff=0.3)
        VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        g = self.card("የፈተና ምክር", [r1, r2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for marker, b in zip(("የአጭር ጊዜ", "የረጅም ጊዜ"), content[1:]):
            c.until(self.at(c, marker))
            self.sfx("pop", -12)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[1], color=C_ACC, scale_factor=1.05), run_time=max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": True, "C": False, "D": False}
WHY = {"A": "shortage → output ↑",
       "C": "adjustment ሂደት ነው",
       "D": "AD የለበትም"}
RECAP = ["equilibrium = AD ∩ SRAS", "surplus → P ↓", "shortage → P ↑"]
HL = ("short-run", "equilibrium")


def card_in(scene):
    scene.build_question(Q, highlight=HL)
    for g in scene.q_hl:
        g.set_color(C_E)


# =============================================================== YouTube 16:9
class YouTube(Q05):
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
            self.play(Indicate(self.q_hl, color=C_E, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen; a 2-line caption would cover them
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("draw") as c:
            self.clear(c.t(0.05))
            self.beat_draw(c)
        with self.cue("meet") as c:
            self.beat_meet(c)
        with self.cue("above") as c:
            self.beat_above(c)
        with self.cue("fall") as c:
            self.beat_fall(c)
        with self.cue("below") as c:
            self.beat_below(c)
        with self.cue("rise") as c:
            self.beat_rise(c)
        with self.cue("bowl") as c:
            self.beat_bowl(c)
        with self.cue("lras") as c:
            self.beat_lras(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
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
            self.beat_next(c, 6, "ከሚዛኑ ውጪ፦ surplus ወይስ shortage?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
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
            self.play(Indicate(self.q_hl, color=C_E, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("draw") as c:
            self.clear(c.t(0.04))
            self.beat_draw(c)
        with self.cue("tt_adjust") as c:
            self.beat_tt_adjust(c)
        with self.cue("tt_lras") as c:
            self.beat_lras(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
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
