"""2017 E.C. Economics · Question 3 — which statement about the factors affecting aggregate supply is correct?

Answer D: better management raises productivity → more output from the same inputs → cost per unit falls →
AS shifts RIGHT → output rises. A, B and C each state the wrong direction:
    A  dearer imported raw materials → cost per unit ↑ → AS ← → output FALLS  (A says "produce more")
    C  a technology subsidy           → cost per unit ↓ → AS → → output RISES (C says "decrease production")
    B  lower demand is a DEMAND-side factor → AD ← (AS does not move) → output FALLS (B says "produce more")

The picture: a factory with a "cost / unit" meter and a "productivity" gauge; each option is a lever on the
factory; the AD–AS graph (same curves as Q1/Q2) slides live with Y / P readouts, and each wrong option's claim
gets a red "opposite!" arrow against what the graph actually does.

    AD:  P = 9.5 − 0.8·(Y − sD)        AS:  P = 1 + 0.8·(Y − sS)      E: Y* = 5.3125 + 0.5·(sD + sS)
    A: cost 100 → 135, sS → −2  → Y 81, P 115     C: cost 100 → 70, sS → +2 → Y 119, P 85
    D: productivity 100 → 135, sS → +2 → Y 119    B: sD → −2 (AS fixed) → Y 81, P 85
Colours: demand blue, supply orange, cost pink, productivity teal, output/equilibrium yellow, wrong claims red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_D = C_VX            # demand — blue
C_S = "#FB923C"       # supply — orange
C_COST = "#F472B6"    # cost per unit — pink
C_PROD = "#2DD4BF"    # productivity — teal
C_E = C_ACC           # output / equilibrium — yellow
C_WR = C_BAD          # a wrong option's claim — red
X0, P0 = 5.3125, 5.25

if PORTRAIT:
    M = dict(ax_c=np.array([-0.45, 3.0, 0]), ax_w=5.0, ax_h=2.6, read=np.array([-0.3, 4.98, 0]), font=24,
             fac=np.array([-2.4, 0.25, 0]), fs=0.62, meter=np.array([-0.7, 0.25, 0]), gauge=np.array([1.4, 0.1, 0]),
             ms=0.72, lev=np.array([-3.05, -1.2, 0]), lvs=0.62, cmp=np.array([-0.3, -2.0, 0]), cmp_w=6.3, cmp_f=19)
else:
    M = dict(ax_c=np.array([3.65, -0.4, 0]), ax_w=5.6, ax_h=4.0, read=np.array([3.65, 2.3, 0]), font=28,
             fac=np.array([-4.75, 1.3, 0]), fs=1.0, meter=np.array([-2.75, 1.3, 0]), gauge=np.array([-0.95, 1.05, 0]),
             ms=1.0, lev=np.array([-6.2, -0.8, 0]), lvs=0.9, cmp=np.array([-3.3, -2.05, 0]), cmp_w=6.4, cmp_f=26)


# ------------------------------------------------------------------ demo curves (same as Q1/Q2)
def clip_line(f, inv, lo=0.2, hi=9.8, ylo=0.6, yhi=9.4):
    xs = sorted([lo, hi, inv(ylo), inv(yhi)])
    pts = [(x, f(x)) for x in xs if lo - 1e-6 <= x <= hi + 1e-6 and ylo - 1e-6 <= f(x) <= yhi + 1e-6]
    return pts[0], pts[-1]


def ad_f(s):
    return (lambda x: 9.5 - 0.8 * (x - s)), (lambda y: s + (9.5 - y) / 0.8)


def as_f(s):
    return (lambda x: 1 + 0.8 * (x - s)), (lambda y: s + (y - 1) / 0.8)


def equil(sd, ss):
    x = X0 + 0.5 * (sd + ss)
    return x, ad_f(sd)[0](x)


def updown(up=True, color=None, s=0.16):
    t = Triangle(fill_opacity=1, stroke_width=0).scale(s)
    t.set_fill(color or (C_GOOD if up else C_BAD))
    return t if up else t.rotate(PI)


# ------------------------------------------------------------------ icons
def factory_icon(s=1.0):
    """sawtooth-roof factory with a chimney and a conveyor belt (unit size ≈ 2.3 × 2.2)."""
    chim = Rectangle(width=0.26, height=1.0, fill_color="#475569", fill_opacity=1, stroke_width=0).move_to([0.72, 0.75, 0])
    band = Rectangle(width=0.26, height=0.1, fill_color=C_COST, fill_opacity=1, stroke_width=0).move_to([0.72, 1.12, 0])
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
    g = VGroup(chim, band, puffs, body, teeth, wins, door, belt, rollers).scale(s)
    g.belt, g.puffs = belt, puffs
    return g


def lever(letter, color, s=1.0):
    """a pull lever: slot plate + handle that rotates about the pivot (g.handle, g.pivot)."""
    plate = RoundedRectangle(corner_radius=0.12, width=0.62, height=1.25, fill_color=C_PANEL, fill_opacity=1,
                             stroke_color=color, stroke_width=3)
    slot = RoundedRectangle(corner_radius=0.05, width=0.12, height=0.9, fill_color=BG, fill_opacity=1, stroke_width=0)
    pivot = plate.get_bottom() + UP * 0.22
    rod = Line(pivot, pivot + UP * 1.05, color=INK, stroke_width=6)
    knob = Circle(radius=0.17, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(rod.get_end())
    t = lat(letter, 20, color=BG, weight=BOLD).move_to(knob)
    handle = VGroup(rod, knob, t)
    handle.rotate(0.45, about_point=pivot)
    hub = Dot(pivot, radius=0.07, color=INK)
    g = VGroup(plate, slot, handle, hub).scale(s)
    g.handle, g.hub = handle, hub
    return g


def pull(lv, angle=-0.9, **kw):
    return Rotate(lv.handle, angle, about_point=lv.hub.get_center(), **kw)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: which lever makes the factory produce more?
    def beat_hook(self, c):
        self.make_trackers()
        if PORTRAIT:
            title = am("ፋብሪካው ብዙ እንዲያመርት…", 46, weight=BOLD).move_to(L["cx"] * RIGHT + UP * 4.7)
            fac = factory_icon(1.25).move_to(L["cx"] * RIGHT + UP * 2.2)
            lv_c, lv_s = L["cx"] * RIGHT + DOWN * 0.9, 0.85
        else:
            title = am("ፋብሪካው ብዙ እንዲያመርት…", 58, weight=BOLD).move_to(UP * 2.9)
            fac = factory_icon(1.45).move_to(LEFT * 3.6 + DOWN * 0.3)
            lv_c, lv_s = RIGHT * 2.7 + DOWN * 0.7, 1.0
        fit(title)
        cols = {"A": C_COST, "B": C_D, "C": C_COST, "D": C_PROD}
        levs = VGroup(*[lever(k, cols[k], lv_s) for k in "ABCD"]).arrange(RIGHT, buff=0.45).move_to(lv_c)
        crates = self.crates_for(fac, lambda: 100)
        qm = lat("?", 110, color=C_E, weight=BOLD).next_to(levs, UP, buff=0.35)
        if PORTRAIT:
            qm.scale(0.8).next_to(levs, RIGHT, buff=0.3)
        ymore = VGroup(lat("Y", 44, color=C_E, weight=BOLD), updown(True, C_E, 0.2), lat("?", 44, color=C_E, weight=BOLD)
                       ).arrange(RIGHT, buff=0.1).next_to(fac, RIGHT if not PORTRAIT else LEFT, buff=0.25).shift(DOWN * 0.5)
        if PORTRAIT:
            ymore.next_to(fac, RIGHT, buff=0.15).shift(DOWN * 0.4)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(fac, shift=UP * 0.3), FadeIn(crates),
                  LaggedStart(*[FadeIn(l, shift=UP * 0.4) for l in levs], lag_ratio=0.15), run_time=c.t(0.2))
        self.play(FadeIn(ymore, scale=0.6), run_time=c.t(0.08))
        c.until(self.at(c, "የትኛውን"))
        self.sfx("pop", -8)
        self.play(FadeIn(qm, scale=0.5), run_time=0.3)
        n = len(levs)
        per = max(0.25, c.left(0.75) / n)
        for lv in levs:
            self.play(pull(lv, -0.9, rate_func=there_and_back), Wiggle(qm, scale_value=1.15), run_time=per)
        self.play(Indicate(ymore, color=WHITE), run_time=c.left(0.7))
        self.hook = VGroup(title, fac, levs, qm, ymore, crates)

    # ------------------------------------------------------------------ trackers + live pieces
    def make_trackers(self):
        if hasattr(self, "sS"):
            return
        self.sD, self.sS = ValueTracker(0), ValueTracker(0)
        self.cost, self.prod = ValueTracker(100), ValueTracker(100)
        self.Yv = lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[0] / X0  # noqa: E731
        self.Pv = lambda: 100 * equil(self.sD.get_value(), self.sS.get_value())[1] / P0  # noqa: E731

    def crates_for(self, fac, yfn=None):
        """output crates on the factory's belt: their number follows output Y (100 → 4, 119 → 6, 81 → 2)."""
        yfn = yfn or self.Yv
        belt = fac.belt
        s = belt.get_length() / 2.4

        def make():
            n = max(1, min(7, int(round((yfn() - 60) / 10))))
            g = VGroup(*[RoundedRectangle(corner_radius=0.03 * s, width=0.27 * s, height=0.24 * s, fill_color=C_E,
                                          fill_opacity=1, stroke_color="#78350F", stroke_width=2) for _ in range(n)])
            g.arrange(RIGHT, buff=0.06 * s).next_to(belt, UP, buff=0.01).align_to(belt, LEFT).shift(RIGHT * 0.06 * s)
            return g
        return always_redraw(make)

    def build_world(self):
        """factory + cost meter + productivity gauge (left / bottom) — not yet added."""
        self.make_trackers()
        fs, ms = M["fs"], M["ms"]
        fac = factory_icon(fs).move_to(M["fac"])
        self.fac = fac
        self.crates = self.crates_for(fac)
        # cost per unit meter (vertical bar)
        mc = M["meter"]
        frame = RoundedRectangle(corner_radius=0.1 * ms, width=0.46 * ms, height=1.45 * ms, stroke_color=C_COST,
                                 stroke_width=3, fill_color=C_PANEL, fill_opacity=1).move_to(mc)
        base_y = frame.get_bottom()[1] + 0.05 * ms
        full = 1.35 * ms

        def fill():
            h = max(0.02, full * min(1.0, self.cost.get_value() / 160))
            return Rectangle(width=0.32 * ms, height=h, fill_color=C_COST, fill_opacity=0.9, stroke_width=0
                             ).move_to([mc[0], base_y + h / 2, 0])
        bar = always_redraw(fill)
        tick = Line(LEFT * 0.3 * ms, RIGHT * 0.3 * ms, color=WHITE, stroke_width=2).move_to([mc[0], base_y + full * 100 / 160, 0])
        mlab = lat("cost / unit", round(22 * ms + 2), color=C_COST, weight=BOLD).next_to(frame, UP, buff=0.12)
        mnum = self.readout("", self.cost, "", decimals=0, color=C_COST, size=round(30 * ms + 2)).next_to(frame, DOWN, buff=0.1)
        self.meter = VGroup(frame, bar, tick, mlab, mnum)
        # productivity gauge (half dial + needle)
        gc = M["gauge"]
        r = 0.62 * ms
        dial = Arc(radius=r, start_angle=0, angle=PI, stroke_color="#475569", stroke_width=10).move_arc_center_to(gc)
        ticks = VGroup(*[Line(gc + r * 0.78 * np.array([np.cos(a), np.sin(a), 0]), gc + r * 1.0 * np.array([np.cos(a), np.sin(a), 0]),
                              color=WHITE, stroke_width=2) for a in np.linspace(0.1, PI - 0.1, 7)])

        def ang():
            return PI * (1 - (self.prod.get_value() - 40) / 120)

        needle = always_redraw(lambda: Line(gc, gc + 0.85 * r * np.array([np.cos(ang()), np.sin(ang()), 0]),
                                            color=C_PROD, stroke_width=6))
        hub = Dot(gc, radius=0.07 * ms + 0.02, color=C_PROD)
        glab = lat("productivity", round(22 * ms + 2), color=C_PROD, weight=BOLD).next_to(dial, UP, buff=0.12)
        gnum = self.readout("", self.prod, "", decimals=0, color=C_PROD, size=round(30 * ms + 2)).next_to(hub, DOWN, buff=0.12)
        self.gauge = VGroup(dial, ticks, needle, hub, glab, gnum)

    def build_graph(self):
        self.make_trackers()
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=M["ax_w"], y_length=M["ax_h"],
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(M["ax_c"])
        self.ax = ax
        ylab = lat("Price level (P)", M["font"] - 2, color=DIM).next_to(ax.c2p(0, 10), RIGHT, buff=0.15).shift(DOWN * 0.05)
        xlab = lat("Real GDP · output (Y)", M["font"] - 2, color=DIM).next_to(ax.c2p(10, 0), DOWN, buff=0.12).align_to(ax.c2p(10, 0), RIGHT)
        self.axes_grp = VGroup(ax, ylab, xlab)

        def line_of(fn, s, color, width=6):
            f, inv = fn(s)
            (x1, y1), (x2, y2) = clip_line(f, inv)
            return Line(ax.c2p(x1, y1), ax.c2p(x2, y2), color=color, stroke_width=width)
        self.line_of = line_of
        self.AD = always_redraw(lambda: line_of(ad_f, self.sD.get_value(), C_D, 7).set_z_index(3))
        self.AS = always_redraw(lambda: line_of(as_f, self.sS.get_value(), C_S, 7).set_z_index(3))
        self.ADl = always_redraw(lambda: lat("AD", M["font"] + 4, color=C_D, weight=BOLD)
                                 .next_to(self.AD.get_end(), UP + RIGHT * 0.2, buff=0.08))
        self.ASl = always_redraw(lambda: lat("AS", M["font"] + 4, color=C_S, weight=BOLD)
                                 .next_to(self.AS.get_end(), RIGHT, buff=0.1))

        def E_pt():
            return ax.c2p(*equil(self.sD.get_value(), self.sS.get_value()))
        self.E_pt = E_pt
        self.E = always_redraw(lambda: Dot(E_pt(), radius=0.11, color=C_E).set_z_index(6))
        self.proj = always_redraw(lambda: VGroup(
            DashedLine(E_pt(), [E_pt()[0], ax.c2p(0, 0)[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08),
            DashedLine(E_pt(), [ax.c2p(0, 0)[0], E_pt()[1], 0], color=C_E, stroke_width=2.5, dash_length=0.08)).set_z_index(2))

        def readout(name, fn, col):
            lbl = lat(name, M["font"], color=col)
            num = DecimalNumber(138, num_decimal_places=0, font_size=M["font"] * 1.5, color=col)

            def upd(m):
                m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15)
                for sub in m.get_family():
                    sub.set_z_index(20)
            num.add_updater(upd)
            num.update()

            def arrow():
                v = fn()
                m = updown(True) if v > 100.5 else updown(False) if v < 99.5 else Square(0.2, stroke_width=0, fill_opacity=0)
                return m.next_to(num, RIGHT, buff=0.12)
            return VGroup(lbl, num, always_redraw(arrow))
        rY = readout("output Y =", self.Yv, C_E)
        rP = readout("P =", self.Pv, DIM)
        self.readouts = VGroup(rY, rP).arrange(RIGHT, buff=0.6).move_to(M["read"])
        rY[0].align_to(rY[1], DOWN)
        rP[0].align_to(rP[1], DOWN)

    def ghost(self, which, s):
        fn, col = (ad_f, C_D) if which == "AD" else (as_f, C_S)
        return self.line_of(fn, s, col, 4).set_opacity(0.35).set_z_index(1)

    def world_in(self, rt):
        """TikTok: factory, meters and graph appear at once."""
        self.build_world()
        self.build_graph()
        self.add(self.AD, self.AS, self.E, self.proj, self.crates)
        self.play(FadeIn(self.fac), FadeIn(self.meter), FadeIn(self.gauge), Create(self.axes_grp[0]),
                  FadeIn(self.axes_grp[1:]), FadeIn(self.AD), FadeIn(self.AS), FadeIn(self.ADl), FadeIn(self.ASl),
                  FadeIn(self.E), FadeIn(self.proj), FadeIn(self.readouts), FadeIn(self.crates), run_time=rt)

    # ------------------------------------------------------------------ options + trap
    def hl_row(self, row, words, color):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        if len(out):
            out.set_color(color)
        return out

    def beat_opts(self, c, letters):
        keys = {"A": (("imported", "raw", "materials"), C_COST), "B": (("Lower", "demand"), C_D),
                "C": (("Subsidizing", "technology"), C_COST), "D": (("managerial", "ability"), C_PROD)}
        for k in letters:
            mk = {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]
            c.until(self.at(c, mk))
            row = self.opts["ABCD".index(k)]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            words, col = keys[k]
            g = self.hl_row(row, words, INK)
            self.play(g.animate.set_color(col), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)], A[0].animate.set_stroke(C_ACC, width=5),
                  run_time=c.t(0.06))
        hp = self.hl_row(A, ("Higher", "price"), INK)
        pm = self.hl_row(A, ("produce", "more."), INK)
        u1 = Underline(hp, color=C_ACC, stroke_width=5, buff=0.04)
        u2 = Underline(pm, color=C_ACC, stroke_width=5, buff=0.04)
        bub_t = VGroup(lat("law of supply:", 26 if PORTRAIT else 30, color=DIM),
                       lat("price ↑  →  produce more", 30 if PORTRAIT else 34, color=C_ACC, weight=BOLD)).arrange(DOWN, buff=0.1)
        bub = VGroup(RoundedRectangle(corner_radius=0.2, width=bub_t.width + 0.5, height=bub_t.height + 0.35,
                                      stroke_color=C_ACC, stroke_width=3, fill_color=BG, fill_opacity=0.97), bub_t)
        bub_t.move_to(bub[0])
        bub.move_to(self.q_stem).set_z_index(15)
        c.until(self.at(c, "ዋጋ ሲጨምር"))
        self.sfx("pop", -12)
        self.play(FadeIn(bub, scale=0.85), Create(u1), Create(u2), hp.animate.set_color(C_ACC), pm.animate.set_color(C_ACC),
                  run_time=c.t(0.12))
        c.until(self.at(c, "የማን"))
        raw = self.hl_row(A, ("imported", "raw", "materials"), INK)
        q = lat("?", 56, color=C_COST, weight=BOLD).next_to(raw, UP, buff=0.02).set_z_index(16)
        if PORTRAIT:
            q.move_to(A[0].get_right() + LEFT * 0.5)
        self.sfx("pop", -10)
        self.play(raw.animate.set_color(C_COST), FadeIn(q, scale=0.4), Indicate(raw, color=C_COST, scale_factor=1.15),
                  run_time=c.t(0.12))
        self.play(Wiggle(q, scale_value=1.5), run_time=c.left(0.7))
        self.trap_bits = VGroup(bub, u1, u2, q)

    # ------------------------------------------------------------------ the factory and the graph
    def beat_factory(self, c):
        self.build_world()
        fac = self.fac
        self.play(FadeIn(fac[3:], shift=UP * 0.2), FadeIn(fac[0:2]), run_time=c.t(0.1))
        self.add(self.crates)
        self.play(FadeIn(self.crates), FadeIn(fac.puffs, shift=UP * 0.3, lag_ratio=0.3), run_time=c.t(0.08))
        c.until(self.at(c, "የአንድ"))
        self.sfx("pop", -12)
        self.play(FadeIn(self.meter, shift=UP * 0.2), run_time=0.5)
        self.play(self.cost.animate.set_value(125), rate_func=there_and_back, run_time=c.t(0.12))
        c.until(self.at(c, "ምርታማነት"))
        self.sfx("pop", -12)
        self.play(FadeIn(self.gauge, shift=UP * 0.2), run_time=0.5)
        self.play(self.prod.animate.set_value(125), rate_func=there_and_back, run_time=max(1 / 30, c.left(0.75)))

    def beat_graph(self, c):
        self.build_graph()
        self.play(Create(self.axes_grp[0]), FadeIn(self.axes_grp[1:]), run_time=c.t(0.1))
        # "all the factories together" → the AS curve
        start = self.fac.belt.get_right() + RIGHT * 0.1
        end = self.ax.c2p(2.6, 3.0)
        if PORTRAIT:
            link = Arrow(start, end, buff=0.05, color=C_S, stroke_width=5)
        else:
            link = CurvedArrow(start, end, angle=0.45, color=C_S, stroke_width=5)
        sig = VGroup(lat("Σ", 40, color=C_S, weight=BOLD), am("ሁሉም ፋብሪካዎች", 24, color=C_S)).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            sig.scale(0.85).move_to(self.ax.c2p(6.6, 2.2))
        else:
            sig.move_to([-1.6, -0.55, 0])
        sig.set_z_index(8)
        c.until(self.at(c, "ድምር"))
        self.play(Create(link), FadeIn(sig), run_time=c.t(0.12))
        c.until(self.at(c, "አግሪጌት"))
        self.sfx("whoosh", -12)
        self.play(Create(self.AS), FadeIn(self.ASl), run_time=c.t(0.12))
        c.until(self.at(c, "ከዲማንድ"))
        self.play(Create(self.AD), FadeIn(self.ADl), FadeOut(link), FadeOut(sig), run_time=c.t(0.12))
        c.until(self.at(c, "ጠቅላላ"))
        self.sfx("ding", -12)
        self.play(FadeIn(self.E, scale=2), Create(self.proj), FadeIn(self.readouts, shift=DOWN * 0.2), run_time=c.t(0.1))
        self.frozen(self.readouts, Flash(self.E.get_center(), color=C_E, line_length=0.25),
                    Indicate(self.readouts[0], color=C_E, scale_factor=1.1), run_time=c.left(0.6))

    # ------------------------------------------------------------------ the levers
    LEV = {
        "A": dict(label="import price ↑", col=C_COST, tr="cost", to=135, sS=-2, sD=0, claim=1),
        "C": dict(label="tech subsidy", col=C_COST, tr="cost", to=70, sS=2, sD=0, claim=-1),
        "B": dict(label="demand ↓", col=C_D, tr=None, to=None, sS=0, sD=-2, claim=1),
        "D": dict(label="good managers", col=C_PROD, tr="prod", to=135, sS=2, sD=0, claim=1),
    }

    def reset_world(self, rt):
        old = getattr(self, "lev_bits", None)
        anims = [self.sS.animate.set_value(0), self.sD.animate.set_value(0), self.cost.animate.set_value(100),
                 self.prod.animate.set_value(100)]
        if old is not None:
            anims += [FadeOut(m) for m in old]
        self.play(*anims, run_time=rt)
        if old is not None:
            self.remove(*old)
        self.lev_bits = None

    def compare(self, k, actual, claim):
        """two arrows: what the graph does to output vs what option k claims (red 'opposite!' / green 'match')."""
        f, w = M["cmp_f"], 1.5 if not PORTRAIT else 1.2
        ok = actual == claim

        def arrow_row(d, col):
            a = Arrow(ORIGIN, RIGHT * w * d, buff=0, color=col, stroke_width=9, max_tip_length_to_length_ratio=0.3)
            yy = VGroup(lat("Y", f + 4, color=col, weight=BOLD), updown(d > 0, col, 0.13)).arrange(RIGHT, buff=0.06)
            a.move_to([w / 2, 0, 0])
            yy.next_to([w, 0, 0], RIGHT, buff=0.2)
            return VGroup(a, yy)
        lab1 = lat("graph:", f, color=C_E, weight=BOLD)
        lab2 = VGroup(lat(k, f + 4, color=C_ACCENT, weight=BOLD), lat("says:", f, color=INK)).arrange(RIGHT, buff=0.1)
        r1 = VGroup(lab1, arrow_row(actual, C_E))
        r2 = VGroup(lab2, arrow_row(claim, C_GOOD if ok else C_WR))
        for r, y in ((r1, 0.27), (r2, -0.27)):
            r[1].shift(UP * y)
            r[0].next_to([-0.25, y, 0], LEFT, buff=0)
        rows = VGroup(r1, r2)
        stamp_t = lat("opposite!" if not ok else "match ✓", f + 2, color=BG, weight=BOLD)
        stamp = VGroup(RoundedRectangle(corner_radius=0.12, width=stamp_t.width + 0.3, height=stamp_t.height + 0.22,
                                        fill_color=C_GOOD if ok else C_WR, fill_opacity=1, stroke_width=0), stamp_t)
        stamp_t.move_to(stamp[0])
        stamp.next_to(r2, RIGHT, buff=0.3).rotate(0.08 if not ok else 0)
        panel_c = VGroup(rows, stamp)
        fit(panel_c, M["cmp_w"] - 0.4)
        panel = SurroundingRectangle(panel_c, buff=0.16, corner_radius=0.14, stroke_color=DIM, stroke_width=2,
                                     fill_color=C_PANEL, fill_opacity=0.96)
        g = VGroup(panel, panel_c)
        if PORTRAIT:
            g.scale(0.8)
        g.move_to(M["cmp"]).set_z_index(10)
        g.r1, g.r2, g.stamp = r1, r2, stamp
        return g

    def beat_lever(self, c, k, marks, quick=False, tail=True):
        cfg = self.LEV[k]
        if getattr(self, "lev_bits", None) is not None:
            self.reset_world(0.35 if quick else c.t(0.05))
        lv = lever(k, cfg["col"], M["lvs"]).move_to(M["lev"])
        chip_t = VGroup(lat(k, M["cmp_f"] + 6, color=C_ACCENT, weight=BOLD), lat(cfg["label"], M["cmp_f"] + 2, color=cfg["col"], weight=BOLD)
                        ).arrange(RIGHT, buff=0.18)
        chip = VGroup(RoundedRectangle(corner_radius=0.14, width=chip_t.width + 0.4, height=chip_t.height + 0.3,
                                       stroke_color=cfg["col"], stroke_width=3, fill_color=C_PANEL, fill_opacity=1), chip_t)
        chip_t.move_to(chip[0])
        chip.next_to(lv, RIGHT, buff=0.25)
        self.play(FadeIn(lv, shift=UP * 0.2), FadeIn(chip, shift=RIGHT * 0.2), run_time=0.3 if quick else 0.4)
        bits = [lv, chip]
        # 1 · pull the lever: the factory meter reacts
        c.until(self.at(c, marks[0]))
        self.sfx("tick", -8)
        anims = [pull(lv)]
        if cfg["tr"]:
            tr = getattr(self, cfg["tr"])
            anims.append(tr.animate.set_value(cfg["to"]))
            dial = self.meter if cfg["tr"] == "cost" else self.gauge
            anims.append(Indicate(dial[3] if cfg["tr"] == "cost" else dial[4], color=WHITE, scale_factor=1.15))
        else:    # demand: the factory's meters do not move
            anims += [Wiggle(self.meter[0], scale_value=1.05), Wiggle(self.gauge[0], scale_value=1.05)]
        self.play(*anims, run_time=0.6 if quick else 1.0)
        # 2 · the graph moves
        c.until(self.at(c, marks[1]) - 0.2)
        which = "AD" if cfg["tr"] is None else "AS"
        gh = self.ghost(which, 0)
        self.add(gh)
        bits.append(gh)
        self.sfx("whoosh", -10)
        trk = self.sD if which == "AD" else self.sS
        tgt = cfg["sD"] if which == "AD" else cfg["sS"]
        self.play(trk.animate.set_value(tgt), run_time=0.8 if quick else 1.3, rate_func=smooth)
        y = 7.0 if which == "AS" else 7.3
        fn = as_f if which == "AS" else ad_f
        col = C_S if which == "AS" else C_D
        arr = Arrow(self.ax.c2p(fn(0)[1](y), y), self.ax.c2p(fn(tgt)[1](y), y), buff=0.08, color=col,
                    stroke_width=7, max_tip_length_to_length_ratio=0.35).set_z_index(5)
        self.play(GrowArrow(arr), run_time=0.3)
        bits.append(arr)
        # 3 · what the option claims vs what the graph does
        c.until(self.at(c, marks[2]) - 0.1)
        actual = 1 if self.Yv() > 100 else -1
        cmp = self.compare(k, actual, cfg["claim"])
        self.sfx("pop", -10)
        self.play(FadeIn(cmp[0]), FadeIn(cmp.r1, shift=RIGHT * 0.2), run_time=0.35)
        self.play(FadeIn(cmp.r2, shift=RIGHT * 0.2), run_time=0.35)
        self.sfx("ding" if actual == cfg["claim"] else "pop", -10)
        self.play(FadeIn(cmp.stamp, scale=1.6), run_time=0.3)
        bits.append(cmp)
        self.lev_bits = bits
        if tail:
            self.frozen(self.readouts, Indicate(self.readouts[0], color=C_E, scale_factor=1.12),
                        Indicate(cmp.stamp, scale_factor=1.12), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ after the reveal
    def beat_tip(self, c):
        f = 32 if PORTRAIT else 38
        body = [VGroup(lat("cost ↑", f, color=C_COST, weight=BOLD), lat("→  AS ←  →  Y ↓", f, color=C_S, weight=BOLD)
                       ).arrange(RIGHT, buff=0.25),
                VGroup(lat("cost ↓  ·  productivity ↑", f, color=C_PROD, weight=BOLD), lat("→  AS →  →  Y ↑", f, color=C_S, weight=BOLD)
                       ).arrange(DOWN if PORTRAIT else RIGHT, buff=0.2)]
        g = self.card("የፈተና ምክር", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for marker, b in zip(("ወጪ ሲጨምር", "ወጪ ሲቀንስ"), content[1:]):
            c.until(self.at(c, marker))
            self.sfx("pop", -12)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(content[2], color=C_ACC, scale_factor=1.05), run_time=max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": False, "C": False, "D": True}
WHY = {"A": "cost ↑ → AS ← → Y ↓",
       "B": "demand ↓ → AD ← · AS አይደለም",
       "C": "subsidy → cost ↓ → Y ↑"}
RECAP = ["cost ↑ → AS ← → Y ↓", "productivity ↑ → AS → → Y ↑", "ፍላጎት (demand) → AD ብቻ"]
HL = ("aggregate", "supply")


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.08))
            self.beat_brand(c, frac=0.6)
        self.build_question(Q, highlight=HL)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.beat_highlight_word(c, frac=0.3)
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
        with self.cue("graph") as c:
            self.beat_graph(c)
        with self.cue("levA") as c:
            self.beat_lever(c, "A", ("ጥሬ", "ሰፕላይም", "ኤ ግን"))
        with self.cue("levC") as c:
            self.beat_lever(c, "C", ("ድጎማ", "ሰፕላይም", "ሲ ግን"))
        with self.cue("levB") as c:
            self.beat_lever(c, "B", ("ፍላጎት", "ዲማንድ ወደ", "ቢ ግን"))
        with self.cue("levD") as c:
            self.beat_lever(c, "D", ("ብቁ", "ሰፕላይ ወደ", "ዲ የሚለውም"))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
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
            self.beat_next(c, 4, "short-run aggregate supply (SRAS)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=HL)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_cost") as c:
            self.clear(0.3)
            self.world_in(0.5)
            self.beat_lever(c, "A", ("ጥሬ", "ሰፕላይ", "ምርት ይቀንሳል"), quick=True, tail=False)
            self.beat_lever(c, "C", ("ድጎማ", "ወደ ቀኝ", "ኤና ሲ"), quick=True)
        with self.cue("tt_mgr") as c:
            self.beat_lever(c, "B", ("ፍላጎት", "ዲማንድ", "ምርት ይቀንሳል"), quick=True, tail=False)
            self.beat_lever(c, "D", ("ብቁ", "ሰፕላይን", "ወደ ቀኝ ይገፋሉ"), quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 4", 60, weight=BOLD, color=C_ACCENT)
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
