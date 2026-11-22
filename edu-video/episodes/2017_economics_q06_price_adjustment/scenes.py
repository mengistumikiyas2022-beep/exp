"""2017 E.C. Economics · Question 6 — the price level moves away from the AD–SRAS equilibrium: what happens?

Answer C: at a LOWER price level buyers want more than firms produce (Qd > Qs) → shortage → the price level RISES
back to P*. Every option has two halves: ① surplus or shortage? ② does the price level go up or down?
    A  lower  → surplus ✗ · decreases ✗   (both halves reversed)
    B  higher → shortage ✗ · increases ✗  (both halves reversed)
    C  lower  → shortage ✓ · rises ✓      (the answer)
    D  higher → surplus ✓ · increases ✗  (the half-right trap: a surplus pushes the price level DOWN)

The picture (sequel to Q5's P–Y graph): SRAS (orange) and AD (blue) meet at a glowing E (P* = 110, Y* = 100).
A violet price dial drives a live price line that hits AD (Qd) and SRAS (Qs); the gap is the shortage (cyan) /
surplus (rose) bar. Side panel: live Qs/Qd readouts, a shelf with empty dashed slots (shortage) or unsold crates
(surplus), and NEW: a queue of buyers whose length follows the shortage; they bid the price up and the queue melts
as P climbs back to P*. Surplus crates get a "P ↓" sale tag before P slides down. Then a 2×2 rule grid
(columns P < P* / P > P*, rows ① surplus/shortage, ② price ↑/↓): option D is dropped in — its first half ✓, its
price arrow points up against the grid's down arrow and visibly breaks; option C is dropped in — ✓ ✓.

    SRAS: P = 10 + Y      AD: P = 210 − Y      E = (Y 100, P 110)
    P = 80  → Qs 70,  Qd 130 (shortage 60, 5 buyers queuing)
    P = 140 → Qs 130, Qd 70  (surplus 60, 6 crates)
Colours: price violet · SRAS orange · AD / buyers blue · equilibrium white · surplus rose · shortage cyan ·
half ① (surplus/shortage) pink · half ② (price direction) teal.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # aggregate demand / buyers — blue
C_S = "#FB923C"       # short-run aggregate supply — orange
C_P = "#A78BFA"       # price level — violet
C_E = "#F8FAFC"       # equilibrium point — white glow
C_SUR = "#FB7185"     # surplus — rose
C_SHO = "#22D3EE"     # shortage — cyan
C_HL = "#F472B6"      # half ①: surplus or shortage? — pink
C_DIR = "#2DD4BF"     # half ②: price up or down? — teal
PSTAR, YSTAR = 110, 100
P_LO, P_HI = 80, 140
SRAS_DOTS = [(50, 60), (75, 85), (125, 135), (150, 160)]
AD_DOTS = [(60, 150), (85, 125), (115, 95), (140, 70)]

_vs.SUB_COLOURS += [(r"\bSRAS\b", C_S), (r"\bAD\b", C_D), (r"surplus", C_SUR), (r"shortage", C_SHO)]

if PORTRAIT:
    M = dict(ax_c=np.array([0.1, 3.0, 0]), ax_w=5.4, ax_h=3.9, font=22,
             rd=np.array([-1.95, 0.25, 0]), shelf=np.array([-1.95, -1.4, 0]), queue=np.array([-0.3, -1.66, 0]), qs=0.85)
else:
    M = dict(ax_c=np.array([3.55, 0.2, 0]), ax_w=6.3, ax_h=5.3, font=26,
             rd=np.array([-3.75, 2.05, 0]), shelf=np.array([-5.0, -0.35, 0]), queue=np.array([-3.05, -0.65, 0]), qs=1.0)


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


def buyer(s=1.0, color=C_D):
    body = RoundedRectangle(corner_radius=0.09 * s, width=0.27 * s, height=0.36 * s, fill_color=color, fill_opacity=1,
                            stroke_width=0)
    head = Circle(radius=0.1 * s, fill_color=color, fill_opacity=1, stroke_width=0).next_to(body, UP, buff=0.035 * s)
    return VGroup(body, head)


def v_arrow(up=True, color=INK, h=0.55, w=7):
    a, b = (DOWN, UP) if up else (UP, DOWN)
    return Arrow(a * h / 2, b * h / 2, buff=0, color=color, stroke_width=w, max_tip_length_to_length_ratio=0.4,
                 max_stroke_width_to_length_ratio=20)


def num_badge(n, color, size=24):
    t = lat(str(n), size, color=BG, weight=BOLD)
    disc = Circle(radius=max(t.height, t.width) * 0.85, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(disc, t.move_to(disc))


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ graph (Q5's, with a price dial)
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
        f = M["font"] + 4
        ls = lat("SRAS", f, color=C_S, weight=BOLD).next_to(sras.get_end(), LEFT, buff=0.15).shift(UP * 0.1)
        ld = lat("AD", f, color=C_D, weight=BOLD).next_to(ad.get_end(), UP, buff=0.12)
        return sras, ad, ls, ld

    def price_bits(self, ax, P):
        """violet dial on the P axis, its number, and the dashed price line."""
        f = M["font"]

        def pdial():
            y = ax.c2p(0, P.get_value())
            tri = Triangle(fill_color=C_P, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI / 2).next_to(y, LEFT, buff=0.04)
            return VGroup(tri, Dot(y, radius=0.09, color=C_P)).set_z_index(8)
        dial = always_redraw(pdial)
        pnum = DecimalNumber(PSTAR, num_decimal_places=0, font_size=f * 1.3, color=C_P)

        def upd_p(m):
            m.set_value(P.get_value())
            m.next_to(ax.c2p(0, P.get_value()), LEFT, buff=0.3)
            for sub in m.get_family():
                sub.set_z_index(20)
        pnum.add_updater(upd_p)
        pline = always_redraw(lambda: DashedLine(ax.c2p(0, P.get_value()), ax.c2p(168, P.get_value()), color=C_P,
                                                 stroke_width=2.5, dash_length=0.08).set_z_index(2))
        return pline, dial, pnum

    def build_graph(self):
        self.P = ValueTracker(PSTAR)
        ax, grp = self.make_axes()
        self.ax, self.axes_grp = ax, grp
        self.sras, self.ad, self.sras_lab, self.ad_lab = self.lines_for(ax)
        self.E = glow_dot(ax.c2p(YSTAR, PSTAR))
        f = M["font"]
        self.e_guides = VGroup(DashedLine(ax.c2p(0, PSTAR), ax.c2p(YSTAR, PSTAR), color=C_E, stroke_width=2.5, dash_length=0.08),
                               DashedLine(ax.c2p(YSTAR, PSTAR), ax.c2p(YSTAR, 0), color=C_E, stroke_width=2.5, dash_length=0.08)).set_z_index(2)
        self.e_labs = VGroup(MathTex("P^*", font_size=f * 1.5, color=C_E).next_to(ax.c2p(0, PSTAR), RIGHT, buff=0.12).shift(UP * 0.22),
                             MathTex("Y^*", font_size=f * 1.5, color=C_E).next_to(ax.c2p(YSTAR, 0), DOWN, buff=0.12),
                             lat("E", f + 6, color=C_E, weight=BOLD).next_to(ax.c2p(YSTAR, PSTAR), RIGHT, buff=0.28).shift(DOWN * 0.05))
        self.pline, self.pdial, self.pnum = self.price_bits(ax, self.P)
        P = self.P

        def gap():
            p = P.get_value()
            qs, qd = p - 10, 210 - p
            if abs(qs - qd) < 1.5:
                return VGroup()
            col = C_SUR if qs > qd else C_SHO
            return Line(ax.c2p(min(qs, qd), p), ax.c2p(max(qs, qd), p), color=col, stroke_width=12, stroke_opacity=0.85).set_z_index(4)
        self.gap = always_redraw(gap)

        def gap_lab():
            p = P.get_value()
            qs, qd = p - 10, 210 - p
            if abs(qs - qd) < 12:
                return VGroup()
            sur = qs > qd
            t = lat("surplus" if sur else "shortage", f - 2, color=C_SUR if sur else C_SHO, weight=BOLD)
            mid = ax.c2p((qs + qd) / 2, p)
            return t.next_to(mid, UP if sur else DOWN, buff=0.14).set_z_index(10)
        self.gap_lab = always_redraw(gap_lab)
        self.qs_dot = always_redraw(lambda: Dot(ax.c2p(P.get_value() - 10, P.get_value()), radius=0.11, color=C_S).set_z_index(8))
        self.qd_dot = always_redraw(lambda: Dot(ax.c2p(210 - P.get_value(), P.get_value()), radius=0.11, color=C_D).set_z_index(8))
        self.live = VGroup(self.pline, self.gap, self.gap_lab, self.qs_dot, self.qd_dot, self.pdial, self.pnum)

    def dots_line(self, pts, color, rt):
        dots = VGroup(*[Dot(self.ax.c2p(y, p), radius=0.1, color=color).set_z_index(7) for y, p in pts])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=2.2) for d in dots], lag_ratio=0.35), run_time=rt)
        return dots

    # ------------------------------------------------------------------ side panel: readouts, shelf, buyer queue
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

        # shelf: unsold crates (surplus) or dashed empty slots (shortage); 1 per 10 units
        s = 0.85 if PORTRAIT else 1.0
        shelf_c = M["shelf"]
        board = Line(shelf_c + LEFT * 1.45 * s, shelf_c + RIGHT * 1.45 * s, color=DIM, stroke_width=6)
        legs = VGroup(Line(board.get_start(), board.get_start() + DOWN * 0.3 * s, color=DIM, stroke_width=5),
                      Line(board.get_end(), board.get_end() + DOWN * 0.3 * s, color=DIM, stroke_width=5))
        self.board = board

        def stock():
            p = P.get_value()
            diff = (p - 10) - (210 - p)
            n = min(6, int(round(abs(diff) / 10)))
            g = VGroup()
            for k in range(n):
                it = crate(s) if diff > 0 else slot(s)
                col, row = k % 3, k // 3
                it.move_to(board.get_center() + RIGHT * (col - 1) * 0.5 * s + UP * (0.22 + row * 0.4) * s)
                g.add(it)
            return g
        self.stock = always_redraw(stock)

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

        # queue of buyers: one buyer per 12 units of shortage (max 5), lined up facing the shelf
        qs_ = M["qs"]
        q0 = M["queue"]

        def queue():
            p = P.get_value()
            short = (210 - p) - (p - 10)
            n = min(5, int(round(short / 12))) if short > 1.5 else 0
            g = VGroup()
            for k in range(n):
                b = buyer(qs_, C_D if k % 2 == 0 else "#93C5FD")
                b.move_to(q0 + RIGHT * k * 0.48 * qs_, aligned_edge=DOWN)
                g.add(b)
            return g.set_z_index(6)
        self.queue = always_redraw(queue)
        self.floor = Line(q0 + LEFT * 0.25 * qs_, q0 + RIGHT * 2.25 * qs_, color=DIM, stroke_width=3, stroke_opacity=0.5)
        self.panel_static = VGroup(self.shelf, self.floor)
        self.panel_live = VGroup(self.reads, self.stock, self.status, self.queue)

    def panel_in(self, rt):
        self.build_panel()
        self.add(*self.live)
        self.play(FadeIn(self.live), FadeIn(self.panel_static), FadeIn(self.reads), FadeIn(self.status), run_time=rt)
        self.add(self.stock, self.queue)

    # ------------------------------------------------------------------ hook: below P*, which way?
    def beat_hook(self, c):
        if PORTRAIT:
            title = am("ዋጋው ከሚዛኑ ቢወርድ?", 44, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.85)
            ax, grp = self.make_axes(center=np.array([L["cx"] + 0.25, 1.4, 0]), w=5.6, h=5.0)
        else:
            title = am("ዋጋው ከሚዛኑ ቢወርድ?", 56, weight=BOLD).move_to(UP * 3.2)
            ax, grp = self.make_axes(center=np.array([0.3, -0.45, 0]), w=7.6, h=5.2)
        fit(title)
        sras, ad, ls, ld = self.lines_for(ax)
        E = glow_dot(ax.c2p(YSTAR, PSTAR), C_E, 0.11)
        P = ValueTracker(PSTAR)
        pline, dial, pnum = self.price_bits(ax, P)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(grp[0]), FadeIn(grp[1:]), run_time=min(0.8, c.t(0.08)))
        self.play(Create(sras), Create(ad), FadeIn(ls), FadeIn(ld), run_time=c.t(0.1))
        self.add(pline, dial, pnum)
        self.play(FadeIn(E, scale=2), FadeIn(pline), FadeIn(dial), FadeIn(pnum), run_time=0.35)
        c.until(self.at(c, "ሲወርድ") - 0.3)
        self.sfx("whoosh", -12)
        self.play(P.animate.set_value(P_LO), run_time=0.7, rate_func=smooth)
        f = 30 if PORTRAIT else 34
        tags = VGroup()
        for txt in ("surplus ?", "shortage ?"):
            t = lat(txt, f, color=C_E, weight=BOLD)
            tags.add(VGroup(BackgroundRectangle(t, color=BG, fill_opacity=0.85, buff=0.08), t))
        tags.arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(ax.c2p(118, P_LO), RIGHT, buff=0.1).set_z_index(12)
        if tags.get_right()[0] > (2.9 if PORTRAIT else 6.9):
            tags.shift(LEFT * (tags.get_right()[0] - (2.9 if PORTRAIT else 6.9)))
        c.until(self.at(c, "ትርፍ"))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in tags], lag_ratio=0.5), run_time=0.6)
        base = ax.c2p(0, P_LO) + RIGHT * 0.5
        up = v_arrow(True, C_E, 0.8).next_to(base, UP, buff=0.05)
        dn = v_arrow(False, C_E, 0.8).next_to(base, DOWN, buff=0.05)
        qs = VGroup(lat("?", f, color=C_E, weight=BOLD).next_to(up, RIGHT, buff=0.1),
                    lat("?", f, color=C_E, weight=BOLD).next_to(dn, RIGHT, buff=0.1))
        arrows = VGroup(up, dn, qs).set_z_index(12)
        c.until(self.at(c, "ዋጋውስ"))
        self.sfx("pop", -10)
        self.play(GrowArrow(up), GrowArrow(dn), FadeIn(qs), run_time=0.5)
        self.play(Wiggle(tags), Wiggle(VGroup(up, dn)), run_time=max(0.3, c.left(0.7)))
        self.hook = VGroup(title, grp, sras, ad, ls, ld, E, pline, dial, pnum, tags, arrows)

    # ------------------------------------------------------------------ question card + the two halves
    COND = {"A": "lower", "B": "higher", "C": "lower", "D": "higher"}
    STATE = {"A": "surplus", "B": "shortage", "C": "shortage", "D": "surplus"}
    DIRW = {"A": "decreases", "B": "increases", "C": "rises", "D": "increases"}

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
            g = self.row_words(row, (self.COND[k],))
            self.play(g.animate.set_color(C_P), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        st = VGroup(*[self.row_words(r, (self.STATE[k],)) for k, r in zip("ABCD", self.opts)])
        dr = VGroup(*[self.row_words(r, (self.DIRW[k],)) for k, r in zip("ABCD", self.opts)])
        # legend over the (already read) stem: ① surplus / shortage + ② P ↑ / ↓ = both must be right
        f = 24 if PORTRAIT else 30
        h1 = VGroup(num_badge(1, C_HL, f - 6), lat("surplus / shortage ?", f, color=C_HL, weight=BOLD)).arrange(RIGHT, buff=0.15)
        h2 = VGroup(num_badge(2, C_DIR, f - 6), lat("P ↑ / P ↓ ?", f, color=C_DIR, weight=BOLD)).arrange(RIGHT, buff=0.15)
        both = VGroup(check_mark(r=0.17), check_mark(r=0.17)).arrange(RIGHT, buff=0.08)
        plus, eq = lat("+", f, color=INK, weight=BOLD), lat("=", f, color=INK, weight=BOLD)
        if PORTRAIT:
            leg = VGroup(VGroup(h1, plus).arrange(RIGHT, buff=0.15),
                         VGroup(h2, eq, both).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        else:
            leg = VGroup(h1, plus, h2, eq, both).arrange(RIGHT, buff=0.22)
        fit(leg, L["max_w"] - 0.4)
        plate = RoundedRectangle(corner_radius=0.16, width=max(leg.width + 0.4, self.q_stem.width + 0.1),
                                 height=max(leg.height + 0.3, self.q_stem.height + 0.1), fill_color=BG, fill_opacity=0.97,
                                 stroke_color=DIM, stroke_width=2).move_to(self.q_stem)
        leg.move_to(plate).set_z_index(13)
        plate.set_z_index(12)
        rest = [plus, eq, both]
        c.until(self.at(c, "ትርፍ ወይስ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(plate), FadeIn(h1, shift=DOWN * 0.15), st.animate.set_color(C_HL), run_time=0.5)
        self.play(*[Indicate(g, color=C_HL, scale_factor=1.12) for g in st], run_time=0.5)
        c.until(self.at(c, "የዋጋው") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(h2, shift=DOWN * 0.15), dr.animate.set_color(C_DIR), run_time=0.5)
        self.play(*[Indicate(g, color=C_DIR, scale_factor=1.12) for g in dr], run_time=0.5)
        c.until(self.at(c, "ሁለቱም"))
        self.sfx("ding", -12)
        self.play(*[FadeIn(m, scale=0.7) for m in rest], run_time=0.4)
        self.play(Indicate(both, color=C_GOOD, scale_factor=1.3), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.trap_bits = VGroup(plate, leg)

    # ------------------------------------------------------------------ AD meets SRAS (Q5's build)
    def beat_draw(self, c):
        self.build_graph()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.07))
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
        self.panel_in(c.t(0.15))
        c.until(self.at(c, "የሚመረተውና"))
        self.sfx("pop", -12)
        self.frozen(self.reads[0][1], Indicate(self.reads[0][0], color=C_S, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "የሚገዛው"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.15), run_time=0.5)
        c.until(self.at(c, "እኩል"))
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.4), run_time=max(0.3, min(0.8, c.left(0.6))))

    def slide(self, c, target, color, marker, frac=0.45):
        """price slides back to P* with a pressure arrow on the P axis (the adjustment)."""
        p0 = self.P.get_value()
        a = Arrow(self.ax.c2p(0, p0) + RIGHT * 0.45, self.ax.c2p(0, target) + RIGHT * 0.45, buff=0.0, color=color,
                  stroke_width=8, max_tip_length_to_length_ratio=0.35).set_z_index(10)
        if marker:
            c.until(self.at(c, marker) - 0.2)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a), run_time=0.4)
        self.play(self.P.animate.set_value(target), run_time=max(0.6, c.left(frac)), rate_func=smooth)
        return a

    # ------------------------------------------------------------------ below P*: shortage, queue, bidding
    def beat_below(self, c):
        c.until(self.at(c, "በታች") - 0.3)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P_LO), run_time=c.t(0.22), rate_func=smooth)
        c.until(self.at(c, "ብዙ ይፈልጋሉ"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.2),
                    Flash(self.qd_dot.get_center(), color=C_D, line_length=0.16, num_lines=10), run_time=0.6)
        c.until(self.at(c, "ባዶ"))
        self.frozen(self.stock, Indicate(self.stock, color=C_SHO, scale_factor=1.15), run_time=0.6)
        c.until(self.at(c, "እጥረት"))
        self.sfx("pop", -10)
        self.frozen(self.status, Indicate(self.status, color=C_SHO, scale_factor=1.2), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.3)))

    def bids(self):
        """'P ↑' offers popping over the first buyers in the queue."""
        f = 18 if PORTRAIT else 20
        out = VGroup()
        for b in list(self.queue)[:3]:
            t = lat("P ↑", f, color=BG, weight=BOLD)
            box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.18, height=t.height + 0.12, fill_color=C_SHO,
                                   fill_opacity=1, stroke_width=0)
            out.add(VGroup(box, t.move_to(box)).next_to(b, UP, buff=0.08))
        return out.set_z_index(14)

    def beat_bid(self, c):
        c.until(self.at(c, "ይሰለፋሉ") - 0.1)
        self.sfx("pop", -12)
        self.frozen(self.queue, Indicate(self.queue, color=C_SHO, scale_factor=1.2), run_time=0.8)
        c.until(self.at(c, "ይሽቀዳደማሉ") - 0.1)
        bb = self.bids()
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.15, scale=0.6) for b in bb], lag_ratio=0.3), run_time=0.6)
        self.play(Wiggle(bb), run_time=0.5)
        self.play(FadeOut(bb), run_time=0.25)
        self.arr_up = self.slide(c, PSTAR, C_SHO, "ስለዚህ", frac=0.75)
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.35), run_time=max(1 / 30, min(0.5, c.left(0.7))))

    # ------------------------------------------------------------------ above P*: surplus, sale tag, P falls
    def beat_above(self, c):
        if getattr(self, "arr_up", None) is not None:
            self.drop(self.arr_up, rt=0.3)
            self.arr_up = None
        c.until(self.at(c, "በላይ") - 0.3)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P_HI), run_time=c.t(0.28), rate_func=smooth)
        c.until(self.at(c, "ብዙ ያመርታሉ"))
        self.frozen(self.reads[0][1], Indicate(self.reads[0][0], color=C_S, scale_factor=1.2),
                    Flash(self.qs_dot.get_center(), color=C_S, line_length=0.16, num_lines=10), run_time=0.6)
        c.until(self.at(c, "ትንሽ"))
        self.frozen(self.reads[1][1], Indicate(self.reads[1][0], color=C_D, scale_factor=1.2),
                    Flash(self.qd_dot.get_center(), color=C_D, line_length=0.16, num_lines=10), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.3)))

    def sale_tag(self):
        f = 20 if PORTRAIT else 22
        t = lat("P ↓", f, color=BG, weight=BOLD)
        box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3, height=t.height + 0.16, fill_color=C_SUR,
                               fill_opacity=1, stroke_color=WHITE, stroke_width=2)
        hole = Dot(box.get_left() + RIGHT * 0.1, radius=0.035, color=BG)
        g = VGroup(box, t.move_to(box).shift(RIGHT * 0.05), hole).rotate(-0.25)
        return g.next_to(self.stock, UP, buff=0.1).set_z_index(14)

    def beat_fall(self, c):
        c.until(self.at(c, "ያልተሸጠ"))
        self.frozen(self.stock, Wiggle(self.stock, scale_value=1.15), Indicate(self.status, color=C_SUR, scale_factor=1.1),
                    run_time=0.7)
        c.until(self.at(c, "ድርጅቶች") - 0.2)
        tag = self.sale_tag()
        self.sfx("pop", -10)
        self.play(FadeIn(tag, shift=DOWN * 0.2, scale=1.4), run_time=0.35)
        self.play(FadeOut(tag), run_time=0.2)
        self.arr_dn = self.slide(c, PSTAR, C_SUR, None, frac=0.7)
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.3), run_time=max(1 / 30, min(0.5, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ TikTok: the two adjustments, quickly
    def beat_tt_below(self, c):
        self.build_graph()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), Create(self.sras), Create(self.ad),
                  FadeIn(self.sras_lab), FadeIn(self.ad_lab), run_time=c.t(0.12))
        self.play(FadeIn(self.E, scale=3), Create(self.e_guides), FadeIn(self.e_labs), run_time=0.4)
        self.panel_in(0.35)
        c.until(self.at(c, "ገዢዎች") - 0.4)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P_LO), run_time=0.8, rate_func=smooth)
        c.until(self.at(c, "እጥረት"))
        self.sfx("pop", -10)
        self.frozen(self.queue, Indicate(self.status, color=C_SHO, scale_factor=1.2),
                    Indicate(self.queue, color=C_SHO, scale_factor=1.2), run_time=0.6)
        self.arr_up = self.slide(c, PSTAR, C_SHO, "ዋጋውም", frac=0.8)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.3), run_time=max(1 / 30, c.left(0.7)))

    def beat_tt_above(self, c):
        self.drop(self.arr_up, rt=0.2)
        self.sfx("whoosh", -12)
        self.play(self.P.animate.set_value(P_HI), run_time=c.t(0.18), rate_func=smooth)
        c.until(self.at(c, "ትርፍ"))
        self.frozen(self.stock, Wiggle(self.stock, scale_value=1.15), run_time=0.6)
        self.slide(c, PSTAR, C_SUR, "ዋጋውም", frac=0.8)
        self.sfx("ding", -12)
        self.play(Indicate(self.E, color=C_E, scale_factor=1.3), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ the 2×2 rule grid
    def build_grid(self):
        f = 22 if PORTRAIT else 28
        cw, ch = (2.35, 1.4) if PORTRAIT else (3.6, 1.1)
        hw = 1.45 if PORTRAIT else 2.6
        gap = 0.1 if PORTRAIT else 0.14

        def cell():
            return RoundedRectangle(corner_radius=0.12, width=cw, height=ch, stroke_color=DIM, stroke_width=2.5,
                                    fill_color=C_PANEL, fill_opacity=1)
        cells = [[cell() for _ in range(2)] for _ in range(2)]   # cells[row][col]; col 0 = P < P*, col 1 = P > P*
        body = VGroup(*[VGroup(*r).arrange(RIGHT, buff=gap) for r in cells]).arrange(DOWN, buff=gap)
        colh = VGroup()
        for k, (tex, amh) in enumerate((("P<P^*", "ዝቅ ያለ ዋጋ"), ("P>P^*", "ከፍ ያለ ዋጋ"))):
            h = VGroup(MathTex(tex, font_size=f * 1.5, color=C_P), am(amh, f - 4, color=DIM)).arrange(DOWN, buff=0.06)
            colh.add(h.next_to(cells[0][k], UP, buff=0.15))
        rowh = VGroup()
        for k, col in ((0, C_HL), (1, C_DIR)):
            if k == 0:
                txt = (VGroup(am("ትርፍ /", f, color=col, weight=BOLD), am("እጥረት ?", f, color=col, weight=BOLD)).arrange(DOWN, buff=0.06)
                       if PORTRAIT else am("ትርፍ / እጥረት ?", f - 4, color=col, weight=BOLD))
            else:
                txt = VGroup(am("ዋጋው", f if PORTRAIT else f - 4, color=col, weight=BOLD),
                             lat("↑ / ↓ ?", f if PORTRAIT else f - 2, color=col, weight=BOLD)).arrange(DOWN if PORTRAIT else RIGHT, buff=0.08)
            g = VGroup(num_badge(k + 1, col, f), txt).arrange(DOWN if PORTRAIT else RIGHT, buff=0.1 if PORTRAIT else 0.18)
            if g.width > hw - 0.12:
                g.scale_to_fit_width(hw - 0.12)
            rowh.add(g.next_to(cells[k][0], LEFT, buff=0.15))
        s = 0.8

        def arrow_word(up, color, word):
            return VGroup(lat("P", f, color=C_P, weight=BOLD), v_arrow(up, color, 0.5, 7), am(word, f - 4, color=color, weight=BOLD)
                          ).arrange(RIGHT, buff=0.12)
        truths = [[VGroup(slot(s), lat("shortage", f - 4, color=C_SHO, weight=BOLD)).arrange(RIGHT, buff=0.14),
                   VGroup(crate(s), lat("surplus", f - 4, color=C_SUR, weight=BOLD)).arrange(RIGHT, buff=0.14)],
                  [arrow_word(True, C_SHO, "ይወጣል"), arrow_word(False, C_SUR, "ይወርዳል")]]
        for r in range(2):
            for k in range(2):
                t, box = truths[r][k], cells[r][k]
                if PORTRAIT:
                    t.move_to(box.get_center() + UP * 0.3)
                else:
                    t.move_to(box.get_left() + RIGHT * (0.22 + t.width / 2))
                t.set_z_index(5)
        grid = VGroup(body, colh, rowh, *[t for r in truths for t in r])
        if PORTRAIT:
            grid.move_to(np.array([L["cx"], 1.45, 0]))
            title = am("ደንቡ", 44, color=INK, weight=BOLD).move_to(np.array([L["cx"], 4.75, 0]))
        else:
            grid.move_to(np.array([0.2, 0.2, 0]))
            title = am("ደንቡ", 44, color=INK, weight=BOLD).to_corner(UL, buff=0.5).shift(DOWN * 0.15)
        self.cells, self.colh, self.rowh, self.truths, self.gtitle = cells, colh, rowh, truths, title
        self.grid_frame = VGroup(body, colh, rowh)
        self.grid = VGroup(title, grid)

    def claim_spot(self, r, k):
        box = self.cells[r][k]
        if PORTRAIT:
            return box.get_center() + DOWN * 0.33
        return box.get_right() + LEFT * 0.62

    def token(self, letter, k):
        t = lat(letter, 34 if PORTRAIT else 38, color=C_ACCENT, weight=BOLD)
        box = RoundedRectangle(corner_radius=0.14, width=0.62, height=0.62, stroke_color=C_ACCENT, stroke_width=4,
                               fill_color=C_CARD, fill_opacity=1)
        g = VGroup(box, t.move_to(box)).set_z_index(15)
        return g.next_to(self.colh[k], UP, buff=0.14)

    def claim(self, letter, r, k, kind):
        """the option's own claim in cell (r, k): a small icon (crate / slot / arrow) with its letter."""
        if r == 0:
            icon = crate(0.6) if kind == "surplus" else slot(0.6)
        else:
            icon = v_arrow(kind == "up", INK, 0.45, 6)
        lab = lat(letter + ":", 20 if PORTRAIT else 22, color=C_ACCENT, weight=BOLD)
        g = VGroup(lab, icon).arrange(RIGHT, buff=0.1)
        mk_slot = Dot(radius=0.17).next_to(g, RIGHT, buff=0.12)
        whole = VGroup(g, mk_slot).move_to(self.claim_spot(r, k))
        return g.set_z_index(14), mk_slot.get_center()

    def beat_rule(self, c):
        self.clear(c.t(0.05))
        self.build_grid()
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.gtitle, shift=DOWN * 0.2), FadeIn(self.grid_frame), run_time=c.t(0.1))
        steps = (("በታች", None), ("እጥረትና", (0, 0)), ("የዋጋ መጨመር", (1, 0)), ("በላይ", None), ("ትርፍ ምርትና", (0, 1)),
                 ("የዋጋ መቀነስ", (1, 1)))
        col = 0
        for marker, rc in steps:
            c.until(self.at(c, marker) - 0.05)
            if rc is None:
                self.play(Indicate(self.colh[col], color=C_P, scale_factor=1.2), run_time=0.4)
                col += 1
                continue
            r, k = rc
            self.sfx("pop", -12)
            self.play(FadeIn(self.truths[r][k], scale=0.6), self.cells[r][k].animate.set_stroke(C_SHO if k == 0 else C_SUR, width=3.5),
                      run_time=0.4)
        self.play(Indicate(VGroup(*[t for r in self.truths for t in r]), color=C_E, scale_factor=1.04),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))

    def grid_quick(self, rt):
        """TikTok: the filled rule grid in one go."""
        self.clear(rt * 0.3)
        self.build_grid()
        for r in range(2):
            for k in range(2):
                self.cells[r][k].set_stroke(C_SHO if k == 0 else C_SUR, width=3.5)
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.gtitle), FadeIn(self.grid_frame), *[FadeIn(t, scale=0.8) for r in self.truths for t in r],
                  run_time=rt * 0.7)

    def beat_trapD(self, c):
        if not hasattr(self, "cells"):
            self.grid_quick(0.7)
        tok = self.token("D", 1)
        self.sfx("pop", -10)
        self.play(FadeIn(tok, shift=DOWN * 0.4, scale=1.4), run_time=0.45)
        c.until(self.at(c, "ትርፍ") - 0.1)
        c1, p1 = self.claim("D", 0, 1, "surplus")
        self.play(FadeIn(c1, shift=DOWN * 0.2), run_time=0.35)
        m1 = check_mark(r=0.17).move_to(p1).set_z_index(15)
        self.sfx("ding", -14)
        self.play(FadeIn(m1, scale=0.5), Flash(m1, color=C_GOOD, line_length=0.14, num_lines=8, flash_radius=0.25), run_time=0.4)
        c.until(self.at(c, "ዋጋው ግን") - 0.1)
        c2, p2 = self.claim("D", 1, 1, "up")
        self.play(FadeIn(c2, shift=UP * 0.2), run_time=0.35)
        truth_arrow = self.truths[1][1][1]
        self.play(Indicate(truth_arrow, color=C_SUR, scale_factor=1.3), Indicate(c2[1], color=C_BAD, scale_factor=1.3), run_time=0.6)
        c.until(self.at(c, "አይጨምርም") - 0.1)
        m2 = x_mark(r=0.17).move_to(p2).set_z_index(15)
        self.sfx("tick", -6)
        self.play(FadeIn(m2, scale=1.6), c2[1].animate.set_color(C_BAD), run_time=0.3)
        # the wrong half visibly breaks: D's arrow cracks and falls out of the cell
        arr = c2[1]
        self.play(arr.animate.rotate(0.9).shift(DOWN * 0.6).set_opacity(0), run_time=0.5, rate_func=rush_into)
        c2.remove(arr)
        self.remove(arr)
        half = lat("½", 30 if PORTRAIT else 34, color=C_BAD, weight=BOLD).next_to(tok, RIGHT, buff=0.15).set_z_index(15)
        self.play(FadeIn(half, scale=1.5), Wiggle(tok), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.d_bits = VGroup(tok, c1, m1, c2, m2, half)

    def beat_checkC(self, c):
        self.play(self.d_bits.animate.set_opacity(0.3), run_time=0.3)
        c.until(self.at(c, "ሲ") + 0.1)
        tok = self.token("C", 0)
        self.sfx("pop", -10)
        self.play(FadeIn(tok, shift=DOWN * 0.4, scale=1.4), run_time=0.45)
        marks = VGroup()
        for marker, r, kind in (("እጥረት", 0, "shortage"), ("ዋጋውም", 1, "up")):
            c.until(self.at(c, marker) - 0.1)
            cl, p = self.claim("C", r, 0, kind)
            self.play(FadeIn(cl, shift=DOWN * 0.2), run_time=0.3)
            m = check_mark(r=0.17).move_to(p).set_z_index(15)
            self.sfx("ding", -14)
            self.play(FadeIn(m, scale=0.5), Flash(m, color=C_GOOD, line_length=0.14, num_lines=8, flash_radius=0.25), run_time=0.4)
            marks.add(cl, m)
        c.until(self.at(c, "ሁለቱም"))
        self.sfx("sparkle", -12)
        col = VGroup(self.cells[0][0], self.cells[1][0])
        self.play(col.animate.set_stroke(C_GOOD, width=5), Indicate(tok, color=C_GOOD, scale_factor=1.25),
                  run_time=max(0.3, min(0.7, c.left(0.6))))

    # ------------------------------------------------------------------ after the reveal
    def beat_tip(self, c):
        f = 30 if PORTRAIT else 38

        def row(ok2, letter):
            parts = [num_badge(1, C_HL, f - 8), check_mark(r=0.2), lat("+", f, color=INK, weight=BOLD),
                     num_badge(2, C_DIR, f - 8), check_mark(r=0.2) if ok2 else x_mark(r=0.2), lat("=", f, color=INK, weight=BOLD),
                     check_mark(r=0.26) if ok2 else x_mark(r=0.26), lat(f"({letter})", f - 4, color=C_ACCENT, weight=BOLD)]
            return VGroup(*parts).arrange(RIGHT, buff=0.2)
        r1, r2 = row(True, "C"), row(False, "D")
        r3 = am("ግማሽ ትክክል = ሙሉ ስህተት", f - 6, color=C_BAD, weight=BOLD)
        g = self.card("የፈተና ምክር", [VGroup(r1, r2).arrange(DOWN, buff=0.3, aligned_edge=LEFT), r3])
        box, content = g
        pieces = [content[1][0], content[1][1], content[2]]
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ግማሽ በግማሽ"))
        self.sfx("pop", -12)
        self.play(FadeIn(pieces[0], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ግማሽ ትክክል") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(pieces[1], shift=UP * 0.2), run_time=0.45)
        self.play(FadeIn(pieces[2], scale=1.2), run_time=0.4)
        self.play(Indicate(pieces[2], color=C_BAD, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": False, "C": True, "D": False}


def why_chips():
    f = 20 if PORTRAIT else 24
    r = 0.13 if PORTRAIT else 0.15

    def chip(state, scol, ok1, arrow):
        return [lat(state, f, color=scol, weight=BOLD), check_mark(r=r) if ok1 else x_mark(r=r),
                lat("P " + arrow, f, color=C_DIR, weight=BOLD), x_mark(r=r)]
    return {"A": chip("surplus", C_SUR, False, "↓"),
            "B": chip("shortage", C_SHO, False, "↑"),
            "D": chip("surplus", C_SUR, True, "↑")}


RECAP = ["P < P* → shortage → P ↑", "P > P* → surplus → P ↓", "P ሁልጊዜ ወደ P* ይመለሳል"]
HL = ("price level", "equilibrium")


def card_in(scene):
    scene.build_question(Q, highlight=HL)
    for g in scene.q_hl:
        g.set_color(C_P)


# =============================================================== YouTube 16:9
class YouTube(Q06):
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
            self.play(Indicate(self.q_hl, color=C_P, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen; a 2-line caption would cover them
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap", subtitle=False) as c:   # the legend on screen says it
            self.beat_trap(c)
        with self.cue("draw") as c:
            self.clear(c.t(0.05))
            self.beat_draw(c)
        with self.cue("meet") as c:
            self.beat_meet(c)
        with self.cue("below") as c:
            self.beat_below(c)
        with self.cue("bid") as c:
            self.beat_bid(c)
        with self.cue("above") as c:
            self.beat_above(c)
        with self.cue("fall") as c:
            self.beat_fall(c)
        with self.cue("rule") as c:
            self.beat_rule(c)
        with self.cue("trapD") as c:
            self.beat_trapD(c)
        with self.cue("checkC") as c:
            self.beat_checkC(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
            self.wait(max(1 / 30, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "ወንዝ የሚበክል ፋብሪካ፦ market failure")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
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
            self.play(Indicate(self.q_hl, color=C_P, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_below") as c:
            self.clear(c.t(0.04))
            self.beat_tt_below(c)
        with self.cue("tt_above") as c:
            self.beat_tt_above(c)
        with self.cue("trapD") as c:
            self.beat_trapD(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 7", 60, weight=BOLD, color=C_ACCENT)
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
