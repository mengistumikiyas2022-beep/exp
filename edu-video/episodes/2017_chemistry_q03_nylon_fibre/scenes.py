"""2017 E.C. Chemistry · Question 3 — the polymer for ropes, clothes, hair combs and stockings is Nylon (answer C).

What the animation shows:
    * hook: rope, shirt, comb and stocking pop up and one pink thread weaves through all four ("one polymer?").
    * polymerisation as a zipper/necklace: 12 monomer beads fly in and click together one by one (live counter
      n = 1 … 12), then the line relaxes into a long wavy necklace (a polymer).
    * nylon-6,6 by condensation: H₂N–(CH₂)₆–NH₂ + HOOC–(CH₂)₄–COOH → –NH–CO– (amide link, yellow) + H₂O.
    * hydrogen-bond ladder: three alternating chains, C=O ··· H–N rungs zip in between neighbouring chains; a tug on
      the middle chain is held by the rungs.
    * fibre: molten nylon squeezed through a spinneret → aligned strands → twisted into a thread → rope, cloth, stocking.
    * playful: the thread is pulled (live ΔL = 0 … 15 %, it thins, the chains inside straighten) and springs back.
    * 2×2 property → use cards (Bakelite · Teflon · Nylon · Perspex) and a "which stocking?" lineup
      (Bakelite cracks, Teflon slides off, Perspex shatters, Nylon stretches).
Colour code: nylon / fibre → pink · amide link → yellow · hydrogen bond → sky blue · diamine → indigo ·
diacid → orange · Bakelite → amber · Teflon → silver · Perspex → cyan · generic monomer → teal.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_NY = "#F472B6"     # nylon / fibre / thread
C_AM = C_ACC         # amide link
C_HB = "#38BDF8"     # hydrogen bond
C_DA = "#818CF8"     # diamine monomer
C_DC = "#FB923C"     # diacid monomer
C_MO = "#2DD4BF"     # generic monomer bead
C_BAK = "#D97706"    # Bakelite
C_TEF = "#CBD5E1"    # Teflon
C_PER = "#67E8F9"    # Perspex

_vs.SUB_COLOURS += [(r"Nylon|nylon|fibre|thread", C_NY), (r"Bakelite", C_BAK), (r"Teflon", C_TEF),
                    (r"Perspex", C_PER), (r"amide link|–CO–NH–", C_AM),
                    (r"hydrogen bonds?|C=O ··· H–N", C_HB), (r"monomers?", C_MO)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------------------------------------ little pictures
def bead(color, r=0.2):
    b = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5, stroke_opacity=0.5)
    shine = Dot(radius=r * 0.28, color=WHITE, fill_opacity=0.55).move_to(b.get_center() + r * 0.4 * (UL))
    return VGroup(b, shine)


def nylon_chain(n=7, s=0.62, r=0.17, link=True, phase=0):
    """alternating diamine/diacid beads with a yellow amide square between each pair (left → right)."""
    g, links = VGroup(), VGroup()
    bk = Line(LEFT * 0.0, RIGHT * s * (n - 1), stroke_color=DIM, stroke_width=4)
    for i in range(n):
        g.add(bead(C_DA if (i + phase) % 2 == 0 else C_DC, r).move_to(RIGHT * s * i))
    if link:
        for i in range(n - 1):
            links.add(Square(side_length=r * 0.9, fill_color=C_AM, fill_opacity=1, stroke_width=0)
                      .rotate(PI / 4).move_to(RIGHT * s * (i + 0.5)))
    ch = VGroup(bk, g, links)
    return ch.move_to(ORIGIN)


def rope_icon(h=1.0, color="#C08457"):
    """a braided rope: slanted thick strands inside a rounded outline, horizontal."""
    w = 2.6 * h
    g = VGroup()
    n = 11
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n
        g.add(Line([x - 0.16 * h, -0.22 * h, 0], [x + 0.16 * h, 0.22 * h, 0], stroke_color=color,
                   stroke_width=16 * h).set_stroke(BG, 22 * h, background=True))
    frayL = VGroup(*[Line([-w / 2 - 0.02, 0, 0], [-w / 2 - 0.3 * h, dy * h, 0], stroke_color=color, stroke_width=3)
                     for dy in (-0.15, 0, 0.15)])
    return VGroup(frayL, g).move_to(ORIGIN)


def shirt_icon(h=1.0, color="#60A5FA"):
    pts = [(-0.25, 0.5), (-0.62, 0.32), (-0.8, -0.02), (-0.55, -0.14), (-0.45, 0.06), (-0.42, -0.5), (0.42, -0.5),
           (0.45, 0.06), (0.55, -0.14), (0.8, -0.02), (0.62, 0.32), (0.25, 0.5), (0.0, 0.36)]
    body = Polygon(*[np.array([x, y, 0]) * h * 1.6 for x, y in pts], fill_color=color, fill_opacity=1,
                   stroke_color=WHITE, stroke_width=2).round_corners(0.05 * h)
    return VGroup(body)


def comb_icon(h=1.0, color="#F472B6"):
    spine = RoundedRectangle(corner_radius=0.08 * h, width=2.0 * h, height=0.32 * h, fill_color=color,
                             fill_opacity=1, stroke_width=0).shift(UP * 0.34 * h)
    teeth = VGroup(*[Rectangle(width=0.07 * h, height=0.62 * h, fill_color=color, fill_opacity=1, stroke_width=0)
                     .move_to([(-0.92 + 0.13 * i) * h, 0.0, 0]) for i in range(15)])
    return VGroup(spine, teeth).move_to(ORIGIN)


def stocking_icon(h=1.0, color=C_NY, opacity=0.75):
    pts = [(-0.30, 1.15), (0.30, 1.15), (0.27, -0.45), (0.70, -0.62), (0.78, -0.88), (0.62, -1.02), (-0.05, -1.02),
           (-0.28, -0.80)]
    leg = Polygon(*[np.array([x, y, 0]) * h for x, y in pts], fill_color=color, fill_opacity=opacity,
                  stroke_color=WHITE, stroke_width=2).round_corners(0.07 * h)
    band = Rectangle(width=0.6 * h, height=0.16 * h, fill_color=WHITE, fill_opacity=0.35, stroke_width=0
                     ).move_to(np.array([0, 1.06, 0]) * h)
    return VGroup(leg, band).move_to(ORIGIN)


def switch_icon(h=1.0):
    plate = RoundedRectangle(corner_radius=0.12 * h, width=1.0 * h, height=1.3 * h, fill_color="#5B3410",
                             fill_opacity=1, stroke_color=C_BAK, stroke_width=3)
    slot = RoundedRectangle(corner_radius=0.06 * h, width=0.32 * h, height=0.62 * h, fill_color="#2A1606",
                            fill_opacity=1, stroke_width=0)
    tog = RoundedRectangle(corner_radius=0.05 * h, width=0.24 * h, height=0.3 * h, fill_color=C_BAK, fill_opacity=1,
                           stroke_width=0).shift(UP * 0.13 * h)
    screws = VGroup(*[Dot([0, y * h, 0], radius=0.04 * h, color="#2A1606") for y in (0.5, -0.5)])
    return VGroup(plate, slot, tog, screws)


def pan_icon(h=1.0, egg=True):
    pan = Ellipse(width=1.6 * h, height=0.7 * h, fill_color="#1F2937", fill_opacity=1, stroke_color=C_TEF,
                  stroke_width=4)
    handle = RoundedRectangle(corner_radius=0.06 * h, width=1.0 * h, height=0.16 * h, fill_color=C_BAK,
                              fill_opacity=1, stroke_width=0).next_to(pan, RIGHT, buff=-0.05 * h)
    g = VGroup(pan, handle)
    if egg:
        white = Ellipse(width=0.62 * h, height=0.32 * h, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        yolk = Circle(radius=0.1 * h, fill_color="#FBBF24", fill_opacity=1, stroke_width=0)
        g.add(VGroup(white, yolk).move_to(pan.get_center() + LEFT * 0.25 * h))
    return g


def window_icon(h=1.0):
    fr = Rectangle(width=1.3 * h, height=1.3 * h, fill_color=C_PER, fill_opacity=0.18, stroke_color=C_PER,
                   stroke_width=4)
    bars = VGroup(Line(fr.get_top(), fr.get_bottom(), stroke_color=C_PER, stroke_width=3),
                  Line(fr.get_left(), fr.get_right(), stroke_color=C_PER, stroke_width=3))
    glare = VGroup(*[Line([-0.45 * h + d, -0.1 * h + d, 0], [-0.15 * h + d, 0.2 * h + d, 0], stroke_color=WHITE,
                          stroke_width=3, stroke_opacity=0.8) for d in (0, 0.18 * h)])
    lens = Ellipse(width=0.42 * h, height=0.9 * h, fill_color=C_PER, fill_opacity=0.25, stroke_color=C_PER,
                   stroke_width=3).next_to(fr, RIGHT, buff=0.18 * h)
    return VGroup(fr, bars, glare, lens)


def helix(x0, x1, y, amp, turns, phase, color, width=5):
    return ParametricFunction(lambda t: np.array([x0 + (x1 - x0) * t, y + amp * np.sin(TAU * turns * t + phase), 0]),
                              t_range=[0, 1, 0.005], stroke_color=color, stroke_width=width)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: one thread through four things
    def beat_hook(self, c, tt=False):
        icons = [rope_icon(0.8), shirt_icon(1.3), comb_icon(1.1), stocking_icon(1.15)]
        names = ["ገመድ", "ልብስ", "ማበጠሪያ", "ካልሲ"]
        cells = VGroup()
        for ic, nm in zip(icons, names):
            cells.add(VGroup(ic, am(nm, 30 if PORTRAIT else 32, color=INK, weight=BOLD)).arrange(DOWN, buff=0.3))
        if PORTRAIT:
            cells.arrange_in_grid(2, 2, buff=(0.8, 0.7))
            cells.scale_to_fit_height(min(cells.height, 4.8)).move_to([L["cx"], 0.9, 0])
            title = VGroup(am("ሁሉም ከአንድ", 50, weight=BOLD), am("polymer ይሰራሉ?", 50, weight=BOLD, color=C_NY)
                           ).arrange(DOWN, buff=0.15).move_to([L["cx"], 4.4, 0])
        else:
            for k, cl in enumerate(cells):
                cl.move_to([-5.0 + 3.35 * k, -0.6, 0])
            title = VGroup(am("ሁሉም ከአንድ", 56, weight=BOLD), am("polymer", 56, weight=BOLD, color=C_NY),
                           am("ይሰራሉ?", 56, weight=BOLD)).arrange(RIGHT, buff=0.25).move_to([-0.6, 2.6, 0])
        fit(title)
        for i, cl in enumerate(cells):
            c.until(c.onset(i, 0.05 + 0.1 * i))
            self.sfx("pop", -12)
            self.play(FadeIn(cl, scale=0.5, shift=UP * 0.2), run_time=0.3)
        # one pink thread weaving through all four pictures
        pts = [cl[0].get_center() for cl in cells]
        if PORTRAIT:
            order = [pts[0], pts[1], pts[3], pts[2]]
        else:
            order = pts
        start = order[0] + LEFT * 1.4
        end = order[-1] + (LEFT if PORTRAIT else RIGHT) * 1.4
        path = VMobject(stroke_color=C_NY, stroke_width=6).set_points_smoothly(
            [start] + [p + (UP if k % 2 else DOWN) * 0.25 for k, p in enumerate(order)] + [end])
        path.set_z_index(-1)
        c.until(self.at(c, "ሁሉም"))
        self.sfx("whoosh", -12)
        self.play(FadeIn(title, shift=DOWN * 0.2), Create(path), run_time=max(0.5, min(1.4, c.left(0.4))))
        c.until(self.at(c, "የትኛው"))
        qm = lat("?", 150 if PORTRAIT else 120, color=C_ACC, weight=BOLD).set_stroke(BG, 8, background=True)
        qm.set_z_index(5)
        if PORTRAIT:
            qm.move_to(cells.get_center())
        else:
            qm.next_to(title, RIGHT, buff=0.3)
            if qm.get_right()[0] > 6.8:
                qm.move_to([0, 1.3, 0])
        self.sfx("pop", -8)
        self.play(FadeIn(qm, scale=0.3), Indicate(path, color=C_ACC), run_time=max(0.3, min(0.7, c.left(0.5))))
        self.play(Wiggle(qm), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(cells, title, path, qm)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_NY)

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
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_BAK, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  run_time=c.t(0.1))
        chip = self.row_chip(0, [comb_icon(0.22, C_BAK), am("ማበጠሪያ = ጠንካራ plastic?", 24, color=INK)], color=C_BAK)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Wiggle(A[2]), run_time=c.t(0.14))
        c.until(self.at(c, "ግን"))
        hl = [g for g in self.q_hl]
        rope_st = VGroup(hl[0], hl[-1]) if len(hl) >= 2 else VGroup(*hl)
        unds = VGroup(*[Underline(g, color=C_BAD, stroke_width=5, buff=0.04) for g in rope_st])
        self.sfx("pop", -10)
        self.play(Create(unds), rope_st.animate.set_color(C_BAD), run_time=0.5)
        # a rigid Bakelite rope cannot bend: a little brown bar tries to curl and cracks
        q = lat("?!", 54, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.25)
        self.play(FadeIn(q, scale=0.4), Indicate(chip, color=C_BAD), run_time=max(0.3, c.left(0.4)))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ polymerisation as a zipper / necklace
    def beat_beads(self, c):
        N = 12
        s = 0.48 if PORTRAIT else 0.85
        x0 = L["cx"] - s * (N - 1) / 2
        y = 0.6 if PORTRAIT else -0.2
        rng = np.random.default_rng(3)
        if PORTRAIT:
            starts = [np.array([L["cx"] + rng.uniform(-2.8, 2.6), rng.uniform(-1.6, 3.4), 0]) for _ in range(N)]
        else:
            starts = [np.array([rng.uniform(-6.0, 6.0), rng.uniform(-2.3, 2.4), 0]) for _ in range(N)]
        z = ValueTracker(0.0)      # zipper progress: bead i clicks in when z passes i
        w = ValueTracker(0.0)      # 0: straight line, 1: relaxed wavy necklace
        amp = 0.45 if PORTRAIT else 0.6

        def alpha(i):
            return float(np.clip(z.get_value() - i, 0, 1))

        def pos(i):
            tgt = np.array([x0 + s * i, y + amp * w.get_value() * np.sin(0.9 * i), 0])
            a = smooth(alpha(i))
            return starts[i] * (1 - a) + tgt * a

        beads = VGroup(*[bead(C_MO, 0.2 if PORTRAIT else 0.24) for _ in range(N)])
        for i, b in enumerate(beads):
            b.move_to(starts[i])
            b.add_updater(lambda m, i=i: m.move_to(pos(i)))
        beads.set_z_index(3)

        def links():
            g = VGroup()
            for i in range(N - 1):
                if alpha(i) >= 1 and alpha(i + 1) >= 1:
                    g.add(Line(pos(i), pos(i + 1), stroke_color=C_MO, stroke_width=6))
            return g.set_z_index(2)
        lk = always_redraw(links)
        title = VGroup(lat("poly", 44, color=C_MO, weight=BOLD), am("(ብዙ)", 30, color=DIM),
                       lat("+", 40, color=DIM), lat("mer", 44, color=C_MO, weight=BOLD), am("(ክፍል)", 30, color=DIM)
                       ).arrange(RIGHT, buff=0.18)
        title.move_to([L["cx"], L["top"] - 0.3, 0])
        fit(title)
        self.play(FadeIn(title, shift=DOWN * 0.2), LaggedStart(*[FadeIn(b, scale=0.4) for b in beads], lag_ratio=0.05),
                  run_time=c.t(0.12))
        self.add(lk)
        c.until(self.at(c, "ሞኖመሮች"))
        b0 = beads[5]
        mlab = lat("monomer", 30, color=C_MO, weight=BOLD).next_to(b0, UP, buff=0.35)
        arr = Arrow(mlab.get_bottom(), b0.get_top(), buff=0.05, color=C_MO, stroke_width=4)
        self.sfx("pop", -12)
        self.play(FadeIn(mlab, shift=DOWN * 0.1), GrowArrow(arr), Indicate(b0, color=WHITE), run_time=0.6)
        nt = ValueTracker(0)
        cnt = self.readout("n", nt, "", decimals=0, color=C_MO, size=40)
        cnt.move_to([L["cx"] + (1.9 if PORTRAIT else 4.6), (3.4 if PORTRAIT else 2.2), 0])
        cnt.add_updater(lambda m: nt.set_value(sum(1 for i in range(N) if alpha(i) >= 1)))
        c.until(self.at(c, "እንደ"))
        self.drop(mlab, arr, rt=0.2)
        self.add(cnt)
        self.sfx("whoosh", -12)
        t_end = self.at(c, "ረጅም")
        self.play(z.animate.set_value(N + 0.01), run_time=max(1.2, t_end - c.elapsed), rate_func=linear)
        self.sfx("ding", -10)
        pl = VGroup(lat("polymer", 36, color=C_MO, weight=BOLD), mtx(r"(\,\cdots\!-\!M\!-\!M\!-\!M\!-\!\cdots)", C_MO, 34)
                    ).arrange(RIGHT, buff=0.25)
        fit(pl, L["max_w"] - 0.4)
        pl.move_to([L["cx"], y - (1.6 if PORTRAIT else 1.75), 0])
        more = lat("n ≈ 10 000+", 30, color=DIM).next_to(cnt, DOWN, buff=0.2)
        self.play(w.animate.set_value(1.0), FadeIn(pl, shift=UP * 0.2), run_time=max(0.5, min(1.4, c.left(0.6))))
        self.play(FadeIn(more), Indicate(cnt, color=C_ACC), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ nylon-6,6 by condensation (amide link)
    def monomer(self, kind):
        if kind == "amine":
            col, mid, l, r = C_DA, r"(CH_2)_6", r"\mathrm{H_2N}", r"\mathrm{NH_2}"
        else:
            col, mid, l, r = C_DC, r"(CH_2)_4", r"\mathrm{HOOC}", r"\mathrm{COOH}"
        cap = RoundedRectangle(corner_radius=0.3, width=1.9, height=0.6, fill_color=col, fill_opacity=0.9,
                               stroke_width=0)
        t = mtx(r"\mathrm{" + mid + "}", BG, 32).move_to(cap)
        le = mtx(l, col, 36).next_to(cap, LEFT, buff=0.08)
        re_ = mtx(r, col, 36).next_to(cap, RIGHT, buff=0.08)
        return VGroup(cap, t, le, re_)

    def beat_amide(self, c):
        title = VGroup(lat("Nylon-6,6", 44, color=C_NY, weight=BOLD), am("(polyamide)", 30, color=DIM)
                       ).arrange(RIGHT, buff=0.25).move_to([L["cx"], L["top"] - 0.3, 0])
        A, B = self.monomer("amine"), self.monomer("acid")
        k = 0.62 if PORTRAIT else 1.3
        A.scale(k), B.scale(k)
        yA = 2.6 if PORTRAIT else 1.1
        A.move_to([L["cx"] - (1.7 if PORTRAIT else 3.6), yA, 0])
        B.move_to([L["cx"] + (1.7 if PORTRAIT else 3.6), yA, 0])
        la = lat("diamine", 30, color=C_DA).next_to(A[0], DOWN, buff=0.25)
        lb = lat("diacid", 30, color=C_DC).next_to(B[0], DOWN, buff=0.25)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(A, shift=RIGHT * 0.4), FadeIn(B, shift=LEFT * 0.4),
                  FadeIn(la), FadeIn(lb), run_time=c.t(0.14))
        c.until(self.at(c, "ሲያያዙ"))
        self.play(FadeOut(la), FadeOut(lb), run_time=0.2)
        # slide together end to end: A's NH2 meets B's HOOC
        jx = L["cx"]
        self.play(A.animate.shift(RIGHT * (jx - 0.04 - A[3].get_right()[0])),
                  B.animate.shift(RIGHT * (jx + 0.04 - B[2].get_left()[0])), run_time=0.6)
        joint = np.array([jx, yA, 0])
        link = mtx(r"\mathrm{-NH\!-\!CO-}", C_AM, 40 * k)
        lbox = SurroundingRectangle(link, color=C_AM, buff=0.08, corner_radius=0.08)
        lg = VGroup(lbox, link).move_to(joint)
        h2o = VGroup(Circle(radius=0.45, fill_color=C_HB, fill_opacity=0.25, stroke_color=C_HB, stroke_width=3),
                     mtx(r"\mathrm{H_2O}", C_HB, 36)).move_to(joint)
        h2o[1].move_to(h2o[0])
        self.sfx("pop", -8)
        self.add(h2o.set_opacity(0))
        h2o.set_opacity(1)
        dA = jx - lg.width / 2 - 0.06 - A[0].get_right()[0]
        dB = jx + lg.width / 2 + 0.06 - B[0].get_left()[0]
        self.play(FadeOut(VGroup(A[3], B[2]), scale=0.4), A[:3].animate.shift(RIGHT * dA),
                  B[0].animate.shift(RIGHT * dB), B[1].animate.shift(RIGHT * dB), B[3].animate.shift(RIGHT * dB),
                  FadeIn(lg, scale=1.4), h2o.animate.shift(UP * 1.25 + RIGHT * 0.5),
                  Flash(joint, color=C_AM, line_length=0.25), run_time=0.7)
        alab = lat("amide link", 30, color=C_AM, weight=BOLD).next_to(lg, DOWN, buff=0.3)
        self.play(FadeIn(alab, shift=UP * 0.1), h2o.animate.shift(RIGHT * 0.6), run_time=0.5)
        c.until(self.at(c, "ውሃም"))
        self.sfx("whoosh", -12)
        self.play(Indicate(h2o, color=C_HB, scale_factor=1.3), run_time=0.5)
        # the repeat: a long alternating chain below
        ch = nylon_chain(9 if PORTRAIT else 15, 0.62 if PORTRAIT else 0.72, 0.17 if PORTRAIT else 0.2)
        ch.move_to([L["cx"], (-0.6 if PORTRAIT else -1.6), 0])
        fit(ch, L["max_w"])
        self.play(Create(ch[0]), LaggedStart(*[FadeIn(b, scale=0.4) for b in ch[1]], lag_ratio=0.08),
                  LaggedStart(*[GrowFromCenter(s) for s in ch[2]], lag_ratio=0.08), run_time=max(0.6, c.left(0.6)))
        self.play(LaggedStart(*[Indicate(s, color=WHITE, scale_factor=1.5) for s in ch[2]], lag_ratio=0.06),
                  run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ hydrogen-bond ladder
    def ladder(self, n=None, s=None, gap=None, center=None):
        n = n or (8 if PORTRAIT else 13)
        s = s or (0.76 if PORTRAIT else 0.78)
        gap = gap or (1.35 if PORTRAIT else 1.5)
        center = center if center is not None else np.array([L["cx"], 0.0, 0])
        chains = VGroup(*[nylon_chain(n, s, 0.18, phase=k).move_to(center + UP * gap * (1 - k)) for k in range(3)])
        rungs = VGroup()
        for k in range(2):
            top, bot = chains[k], chains[k + 1]
            for i in range(n - 1):
                p, q = top[2][i].get_center(), bot[2][i].get_center()
                d = DashedLine(p + DOWN * 0.16, q + UP * 0.16, stroke_color=C_HB, stroke_width=4, dash_length=0.08)
                o = lat("O", 18, color="#FCA5A5", weight=BOLD).move_to(p + DOWN * 0.34 + RIGHT * 0.13)
                h = lat("H", 18, color=INK, weight=BOLD).move_to(q + UP * 0.34 + RIGHT * 0.13)
                rungs.add(VGroup(d, o, h))
        return chains, rungs

    def beat_ladder(self, c, tt=False):
        center = np.array([L["cx"], 1.2 if PORTRAIT else 0.0, 0])
        chains, rungs = self.ladder(center=center)
        title = am("ሰንሰለት ከሰንሰለት ጋር", 40, weight=BOLD).move_to([L["cx"], L["top"] - 0.3, 0])
        if not PORTRAIT:
            title.move_to([-3.6, 3.1, 0])
        fit(title)
        self.play(FadeIn(title, shift=DOWN * 0.2),
                  LaggedStart(*[FadeIn(ch, shift=RIGHT * 0.6) for ch in chains], lag_ratio=0.25), run_time=c.t(0.15))
        c.until(self.at(c, "ሃይድሮጅን"))
        self.sfx("whoosh", -12)
        # zip the rungs in from left to right, both gaps together
        n = len(rungs) // 2
        order = [r for pair in zip(rungs[:n], rungs[n:]) for r in pair]
        self.play(LaggedStart(*[Create(r[0]) for r in order], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(VGroup(r[1], r[2])) for r in order], lag_ratio=0.12), run_time=1.6)
        hb = lat("hydrogen bonds", 30, color=C_HB, weight=BOLD)
        hb.next_to(chains, DOWN, buff=0.35)
        self.play(FadeIn(hb, shift=UP * 0.1), run_time=0.3)
        mark = "መሰላል"
        c.until(self.at(c, mark))
        # zoom chip on one rung: C=O ··· H–N
        r = rungs[n + n // 2]
        zoom = mtx(r"\mathrm{C\!=\!O}^{\delta-}\,\cdots\,{}^{\delta+}\mathrm{H\!-\!N}", C_HB, 48)
        zb = SurroundingRectangle(zoom, color=C_HB, buff=0.18, corner_radius=0.12, fill_color=BG, fill_opacity=0.95)
        zg = VGroup(zb, zoom).set_z_index(10)
        if PORTRAIT:
            zg.next_to(hb, DOWN, buff=0.3)
        else:
            zg.move_to([3.4, 3.0, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(zg, scale=0.7), Indicate(r, color=C_ACC, scale_factor=1.4), run_time=0.6)
        # tug the middle chain: the rungs hold
        self.play(chains[1].animate.shift(RIGHT * 0.25), *[x[0].animate.set_stroke(C_ACC) for x in rungs],
                  rate_func=there_and_back, run_time=max(0.4, min(1.0, c.left(0.6))))
        strong = am("ጠንካራ!", 34, color=C_GOOD, weight=BOLD).next_to(hb, RIGHT, buff=0.4)
        if PORTRAIT:
            strong.next_to(zg, DOWN, buff=0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(strong, scale=0.5), run_time=max(1 / 30, min(0.4, c.left(0.5))))
        self.lad = VGroup(chains, rungs)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ fibre → thread
    def beat_fibre(self, c):
        lad = self.lad
        fam = {id(x) for x in lad.get_family()}
        others = [m for m in self.mobjects if m is not self._sub and not any(id(x) in fam for x in m.get_family())]
        self.drop(*others, rt=0.25)
        self.remove(*[m for m in self.mobjects if m is not self._sub])
        self.add(lad)
        # bundle: the ladder squeezes into aligned pink strands inside a fibre
        y = 0.9
        bundle = VGroup(*[Line([-5.6, y + 0.12 * k, 0], [-1.6, y + 0.12 * k, 0], stroke_color=C_NY, stroke_width=3)
                          for k in range(-3, 4)])
        tube = RoundedRectangle(corner_radius=0.45, width=4.4, height=1.1, stroke_color=C_NY, stroke_width=3,
                                fill_color=C_NY, fill_opacity=0.08).move_to(bundle)
        self.play(ReplacementTransform(lad, bundle), FadeIn(tube), run_time=c.t(0.16))
        fl = lat("fibre", 34, color=C_NY, weight=BOLD).next_to(tube, UP, buff=0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(fl, shift=DOWN * 0.1), run_time=0.35)
        c.until(self.at(c, "ፋይበሮቹ"))
        # three fibres twisted into one thread
        x0, x1 = -1.4, 5.6
        strands = VGroup(*[helix(x0, x1, y, 0.22, 7, ph, col, 7) for ph, col in
                           ((0, C_NY), (TAU / 3, "#F9A8D4"), (2 * TAU / 3, "#DB2777"))])
        self.sfx("whoosh", -12)
        self.play(*[Create(sd) for sd in strands], run_time=1.2, rate_func=linear)
        tl = am("ክር (thread)", 34, color=C_NY, weight=BOLD).next_to(strands, UP, buff=0.3)
        self.play(FadeIn(tl, shift=DOWN * 0.1), run_time=0.3)
        # payoff: the thread becomes rope, cloth, stocking
        icons = VGroup(rope_icon(0.45), shirt_icon(0.75), stocking_icon(0.7)).arrange(RIGHT, buff=1.1)
        icons.move_to([2.1, -1.6, 0])
        arrs = VGroup(*[Arrow([2.1, y - 0.35, 0], ic.get_top() + UP * 0.05, buff=0.05, color=DIM, stroke_width=3,
                              max_tip_length_to_length_ratio=0.15) for ic in icons])
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(ic, scale=0.5)) for a, ic in zip(arrs, icons)],
                              lag_ratio=0.3), run_time=max(0.5, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ playful: stretch and snap back
    def stretch_rig(self, y_thread, y_inset, w=6.0):
        s = ValueTracker(0.0)     # strain 0 … 0.15
        xa = L["cx"] - w / 2
        L0 = w - 1.2

        def xb():
            return xa + L0 * (1 + s.get_value())

        def thread():
            k = 1 + s.get_value() / 0.15
            g = VGroup(*[helix(xa, xb(), y_thread, 0.16 / k, 9, ph, col, 9 / k ** 0.6) for ph, col in
                         ((0, C_NY), (TAU / 3, "#F9A8D4"), (2 * TAU / 3, "#DB2777"))])
            return g
        th = always_redraw(thread)
        clampL = RoundedRectangle(corner_radius=0.08, width=0.35, height=0.9, fill_color="#475569", fill_opacity=1,
                                  stroke_width=0).move_to([xa - 0.15, y_thread, 0])
        clampR = RoundedRectangle(corner_radius=0.08, width=0.35, height=0.9, fill_color="#475569", fill_opacity=1,
                                  stroke_width=0)
        clampR.add_updater(lambda m: m.move_to([xb() + 0.15, y_thread, 0]))
        hand = Arrow(ORIGIN, RIGHT * 0.9, buff=0, color=C_ACC, stroke_width=8)
        hand.add_updater(lambda m: m.move_to([xb() + 0.85, y_thread, 0]))

        # inset: three crumpled chains that straighten as the thread is pulled (rungs stay)
        def inset():
            a = 0.2 * (1 - s.get_value() / 0.15) + 0.01
            n, sp = (9, 0.5 * (1 + s.get_value())) if PORTRAIT else (11, 0.5 * (1 + s.get_value()))
            g = VGroup()
            for k in range(3):
                pts = [np.array([L["cx"] - sp * (n - 1) / 2 + sp * i, y_inset + 0.62 * (1 - k) + a * np.sin(1.7 * i + k),
                                 0]) for i in range(n)]
                g.add(VMobject(stroke_color=C_NY, stroke_width=4).set_points_smoothly(pts))
                for i in range(n):
                    g.add(Dot(pts[i], radius=0.085, color=C_DA if (i + k) % 2 == 0 else C_DC))
                if k < 2:
                    for i in range(0, n, 2):
                        p = pts[i]
                        q = np.array([p[0], y_inset + 0.62 * (-k) + a * np.sin(1.7 * i + k + 1), 0])
                        g.add(DashedLine(p, q, stroke_color=C_HB, stroke_width=2.5, dash_length=0.05))
            return g
        ins = always_redraw(inset)
        frame = RoundedRectangle(corner_radius=0.2, width=6.6 if not PORTRAIT else 5.8, height=2.3, stroke_color=DIM,
                                 stroke_width=2).move_to([L["cx"], y_inset, 0])
        return s, VGroup(th, clampL, clampR, hand), VGroup(frame, ins), (xa, xb)

    def beat_stretch(self, c, tt=False, y_thread=None, y_inset=None):
        y_thread = y_thread if y_thread is not None else (-1.0 if not PORTRAIT else -0.5)
        y_inset = y_inset if y_inset is not None else (1.45 if not PORTRAIT else 2.4)
        w = 5.4 if PORTRAIT else 9.0
        s, rig, inset, (xa, xb) = self.stretch_rig(y_thread, y_inset, w)
        pct = ValueTracker(0.0)
        ro = self.readout(r"\Delta L", pct, "%", decimals=0, color=C_ACC, size=48)
        ro.add_updater(lambda m: pct.set_value(max(0.0, 100 * s.get_value())))
        if PORTRAIT:
            ro.move_to([L["cx"], y_thread - 1.1, 0])
        else:
            ro.move_to([4.4, y_thread - 1.15, 0])
        self.add(ro)
        self.play(FadeIn(rig), FadeIn(inset), FadeIn(ro), run_time=min(0.6, c.t(0.08)))
        c.until(self.at(c, "ይለጠጣል") if not tt else 0)
        self.sfx("whoosh", -12)
        self.play(s.animate.set_value(0.15), run_time=1.4 if not tt else 1.1, rate_func=smooth)
        ok = am("አይበጠስም!", 40, color=C_GOOD, weight=BOLD)
        ok.next_to(inset[0], DOWN, buff=0.18) if PORTRAIT else ok.move_to([-4.2, y_thread - 1.15, 0])
        if not tt:
            c.until(self.at(c, "አይበጠስም"))
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.5), Indicate(inset[0], color=C_GOOD), run_time=0.5)
        if not tt:
            c.until(self.at(c, "ስንለቀው"))
        # release: spring back with a little damped wobble
        self.sfx("boing", -8)

        def springy(t):
            return 1 - (1 - t) * np.exp(-4 * t) * np.cos(3 * PI * t)
        self.play(s.animate.set_value(0.0), run_time=1.0, rate_func=springy)
        self.st_grp = VGroup(rig, inset, ro, ok)

    # ------------------------------------------------------------------ 2×2 property → use cards
    def build_cards(self):
        spec = [("A", "Bakelite", C_BAK, switch_icon(0.95), ["thermoset · ጠንካራ", "ሙቀት ይቋቋማል"], "→ switch፣ የመጥበሻ እጀታ"),
                ("B", "Teflon", C_TEF, pan_icon(0.85), ["non-stick", "ያንሸራትታል"], "→ የማያጣብቅ መጥበሻ"),
                ("C", "Nylon", C_NY, VGroup(rope_icon(0.32), stocking_icon(0.55)).arrange(RIGHT, buff=0.15),
                 ["ጠንካራ fibre", "ይለጠጣል"], "→ ገመድ፣ ልብስ፣ ካልሲ"),
                ("D", "Perspex", C_PER, window_icon(0.85), ["ግልጽ", "እንደ መስታወት"], "→ መስኮት፣ lens")]
        cards = VGroup()
        W, H = 6.15, 2.65
        for k, (lt, name, col, icon, prop, use) in enumerate(spec):
            box = RoundedRectangle(corner_radius=0.2, width=W, height=H, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            head = VGroup(lat(lt, 34, color=C_ACCENT, weight=BOLD), lat(name, 36, color=col, weight=BOLD)
                          ).arrange(RIGHT, buff=0.25)
            head.move_to(box.get_corner(UL) + RIGHT * (0.3 + head.width / 2) + DOWN * 0.42)
            icon = icon.copy()
            icon.scale_to_fit_height(min(1.35, icon.height)).move_to(box.get_left() + RIGHT * 1.15 + DOWN * 0.35)
            if icon.width > 1.9:
                icon.scale_to_fit_width(1.9).move_to(box.get_left() + RIGHT * 1.2 + DOWN * 0.35)
            p = VGroup(*[am(x, 28, color=INK) for x in prop]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            u = am(use, 28, color=col, weight=BOLD)
            txt = VGroup(p, u).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            txt.scale_to_fit_width(min(txt.width, W - 2.55))
            txt.move_to(box.get_left() + RIGHT * (2.3 + txt.width / 2) + DOWN * 0.3)
            qm = lat("?", 60, color=DIM, weight=BOLD).move_to(box.get_center() + DOWN * 0.3 + RIGHT * 0.6)
            cards.add(VGroup(box, head, icon, txt, qm))
        cards.arrange_in_grid(2, 2, buff=(0.3, 0.25)).move_to([0, 0.3, 0])
        return cards

    def fill_card(self, cd, rt=0.8):
        box, head, icon, txt, qm = cd
        col = head[1].get_color()
        self.sfx("pop", -10)
        cd.remove(qm)
        self.play(FadeOut(qm), box.animate.set_stroke(col, width=4), FadeIn(icon, scale=0.6), Indicate(head[1], color=col),
                  run_time=rt * 0.5)
        self.play(FadeIn(txt[0], shift=RIGHT * 0.2), run_time=rt * 0.25)
        self.play(FadeIn(txt[1], shift=RIGHT * 0.2), run_time=rt * 0.25)

    def beat_cards1(self, c):
        cards = self.cards = self.build_cards()
        self.play(LaggedStart(*[FadeIn(VGroup(cd[0], cd[1], cd[4]), scale=0.9) for cd in cards], lag_ratio=0.15),
                  run_time=c.t(0.12))
        c.until(self.at(c, "ቤክላይት"))
        self.fill_card(cards[0], 1.0)
        # heat: little flame under the switch that does nothing to it
        fl = VGroup(*[Triangle(fill_color=col, fill_opacity=0.9, stroke_width=0).scale(sz).stretch(1.6, 1)
                      for col, sz in (("#F97316", 0.18), ("#FACC15", 0.1))])
        fl[1].align_to(fl[0], DOWN)
        fl.next_to(cards[0][2], DOWN, buff=0.02)
        self.play(FadeIn(fl, shift=UP * 0.1), run_time=0.3)
        self.play(Wiggle(fl), run_time=0.5)
        self.play(FadeOut(fl), run_time=0.2)
        c.until(self.at(c, "ቴፍሎን"))
        self.fill_card(cards[1], 1.0)
        egg = cards[1][2][2]
        self.sfx("whoosh", -14)
        self.play(egg.animate.shift(RIGHT * 0.42), rate_func=there_and_back, run_time=max(0.4, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_cards2(self, c):
        cards = self.cards
        c.until(self.at(c, "ፐርስፔክስ"))
        self.fill_card(cards[3], 1.0)
        fr = cards[3][2][0]
        sweep = Line(fr.get_corner(DL), fr.get_corner(UL), stroke_color=WHITE, stroke_width=6, stroke_opacity=0.7)
        self.play(sweep.animate.move_to(fr.get_right()), run_time=0.5)
        self.remove(sweep)
        c.until(self.at(c, "ናይለን"))
        self.fill_card(cards[2], 1.0)
        glow = cards[2][0].copy().set_fill(opacity=0).set_stroke(C_NY, width=12, opacity=0.35)
        self.sfx("sparkle", -10)
        self.play(FadeIn(glow), Indicate(cards[2][2], color=C_NY, scale_factor=1.15), run_time=0.6)
        self.play(*[cards[k].animate.set_opacity(0.45) for k in (0, 1, 3)], run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ playful lineup: which stocking?
    def beat_lineup(self, c):
        title = am("ካልሲ ከየትኛው?", 50, weight=BOLD).move_to([0, 3.0, 0])
        mats = [("A", "Bakelite", C_BAK), ("B", "Teflon", C_TEF), ("C", "Nylon", C_NY), ("D", "Perspex", C_PER)]
        socks = VGroup()
        for k, (lt, nm, col) in enumerate(mats):
            st = stocking_icon(1.15, col, 0.8 if nm != "Perspex" else 0.35)
            lab = VGroup(lat(lt, 28, color=C_ACCENT, weight=BOLD), lat(nm, 30, color=col, weight=BOLD)
                         ).arrange(RIGHT, buff=0.15)
            socks.add(VGroup(st, lab.next_to(st, DOWN, buff=0.55)))
        socks.arrange(RIGHT, buff=1.2).move_to([0, 0.0, 0])
        self.play(FadeIn(title, shift=DOWN * 0.2), LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in socks],
                                                                lag_ratio=0.15), run_time=c.t(0.18))
        res = []
        # Bakelite cracks + Teflon slides off
        c.until(self.at(c, "ቤክላይቱ"))
        A, B, C, D = [s[0] for s in socks]
        crack = VMobject(stroke_color=BG, stroke_width=5).set_points_as_corners(
            [A.get_top() + DOWN * 0.3 + LEFT * 0.05, A.get_center() + UP * 0.4 + RIGHT * 0.15,
             A.get_center() + LEFT * 0.12, A.get_center() + DOWN * 0.5 + RIGHT * 0.1, A.get_bottom() + UP * 0.4])
        self.sfx("thud", -8)
        self.play(Create(crack), Wiggle(A, rotation_angle=0.04 * TAU), B.animate.shift(DOWN * 0.3).rotate(-0.12),
                  run_time=0.7)
        res += [self.verdict_chip(socks[0], "ይሰነጠቃል", C_BAD), self.verdict_chip(socks[1], "ይንሸራተታል", C_BAD)]
        self.play(FadeIn(res[0], shift=UP * 0.1), FadeIn(res[1], shift=UP * 0.1), run_time=0.3)
        # Perspex shatters
        c.until(self.at(c, "ፐርስፔክሱ"))
        rng = np.random.default_rng(5)
        shards = VGroup()
        for _ in range(12):
            p = D.get_center() + np.array([rng.uniform(-0.45, 0.6), rng.uniform(-1.0, 1.1), 0])
            tri = Polygon(p, p + np.array([rng.uniform(0.1, 0.3), rng.uniform(-0.2, 0.2), 0]),
                          p + np.array([rng.uniform(-0.2, 0.2), rng.uniform(0.1, 0.3), 0]),
                          fill_color=C_PER, fill_opacity=0.6, stroke_color=WHITE, stroke_width=1)
            shards.add(tri)
        self.sfx("wrong", -10)
        D.set_opacity(0)
        self.add(shards)
        self.play(*[sh.animate.shift(DOWN * rng.uniform(0.8, 1.6) + RIGHT * rng.uniform(-0.4, 0.4)).rotate(rng.uniform(-2, 2))
                    .set_opacity(0) for sh in shards], run_time=0.8)
        res.append(self.verdict_chip(socks[3], "ይሰበራል", C_BAD))
        self.play(FadeIn(res[-1], shift=UP * 0.1), run_time=0.3)
        # Nylon stretches
        c.until(self.at(c, "ናይለኑ"))
        self.sfx("sparkle", -8)
        self.play(C.animate.stretch(1.18, 1, about_edge=UP), rate_func=there_and_back, run_time=0.9)
        res.append(self.verdict_chip(socks[2], "ይለጠጣል!", C_GOOD))
        self.play(FadeIn(res[-1], scale=0.6), Flash(C, color=C_NY, line_length=0.3, flash_radius=1.2),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def verdict_chip(self, sock, text, col):
        t = am(text, 26, color=col, weight=BOLD)
        box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.35, height=t.height + 0.25, stroke_color=col,
                               stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
        return VGroup(box, t.move_to(box)).next_to(sock[1], DOWN, buff=0.22)

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        ics = VGroup(rope_icon(0.5), shirt_icon(0.8), stocking_icon(0.75)).arrange(RIGHT, buff=0.4)
        a1 = Arrow(LEFT * 0.5, RIGHT * 0.5, buff=0, color=DIM, stroke_width=5)
        fib = lat("fibre", 50, color=C_NY, weight=BOLD)
        a2 = Arrow(LEFT * 0.5, RIGHT * 0.5, buff=0, color=DIM, stroke_width=5)
        ny = lat("Nylon", 60, color=C_NY, weight=BOLD)
        row = VGroup(ics, VGroup(a1, fib, a2, ny).arrange(RIGHT, buff=0.3))
        row.arrange(DOWN, buff=0.4) if PORTRAIT else row.arrange(RIGHT, buff=0.3)
        sub = VGroup(am("polyamide", 32, color=DIM), mtx(r"(\,-\mathrm{CO\!-\!NH}-\,)", C_AM, 42)).arrange(RIGHT, buff=0.2)
        content = VGroup(head, row, sub).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "ገመድ" if not short else "ክርና"))
        self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in ics], lag_ratio=0.25), run_time=0.7)
        c.until(self.at(c, "ፋይበር"))
        self.play(GrowArrow(a1), FadeIn(fib, shift=RIGHT * 0.2), run_time=0.5)
        c.until(self.at(c, "ናይለን"))
        self.sfx("ding", -10)
        self.play(GrowArrow(a2), FadeIn(ny, scale=0.6), run_time=0.5)
        self.play(FadeIn(sub), Circumscribe(ny, color=C_NY), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"A": [switch_icon(0.32), am("ጠንካራ · አይለጠጥም", s, color=INK)],
            "B": [pan_icon(0.3, egg=False), am("non-stick ሽፋን", s, color=INK)],
            "D": [window_icon(0.3), am("ግልጽ · ይሰበራል", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("ropes", "clothes", "hair combs", "stockings"))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "ፖሊመር"))
            self.play(LaggedStart(*[Indicate(g, color=C_NY, scale_factor=1.15) for g in self.q_hl], lag_ratio=0.2),
                      run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("beads") as c:
            self.clear(c.t(0.05))
            self.beat_beads(c)
        with self.cue("amide") as c:
            self.clear(c.t(0.05))
            self.beat_amide(c)
        with self.cue("ladder") as c:
            self.clear(c.t(0.05))
            self.beat_ladder(c)
        with self.cue("fibre") as c:
            self.beat_fibre(c)
        with self.cue("stretch") as c:
            self.clear(c.t(0.05))
            title = am("ክሩን እንጎትተው!", 42, weight=BOLD).move_to([0, 3.3, 0])
            self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.3)
            self.beat_stretch(c)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("cards1") as c:
            self.clear(c.t(0.05))
            self.beat_cards1(c)
        with self.cue("cards2") as c:
            self.beat_cards2(c)
        with self.cue("lineup") as c:
            self.clear(c.t(0.05))
            self.beat_lineup(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["monomers → ረጅም ሰንሰለት (polymer)",
                                "hydrogen bonds → ጠንካራ fibre",
                                "Nylon → ገመድ፣ ልብስ፣ ካልሲ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "Ostwald process · catalyst")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c, tt=True)
        self.build_question(Q, highlight=("ropes", "clothes", "hair combs", "stockings"))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.08))
            self.play(LaggedStart(*[Indicate(g, color=C_NY, scale_factor=1.1) for g in self.q_hl], lag_ratio=0.2),
                      run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_chain") as c:
            self.clear(c.t(0.04))
            self.beat_ladder(c, tt=True)
        with self.cue("tt_fibre") as c:
            self.clear(c.t(0.05))
            self.beat_stretch(c, tt=True, y_thread=1.2, y_inset=3.6)
            icons = VGroup(rope_icon(0.4), shirt_icon(0.6), stocking_icon(0.6)).arrange(RIGHT, buff=0.6)
            icons.move_to([L["cx"], -1.5, 0])
            self.drop(self.st_grp[3], rt=0.15)
            c.until(self.at(c, "ገመድ"))
            self.sfx("pop", -10)
            self.play(LaggedStart(*[FadeIn(i, scale=0.5, shift=UP * 0.2) for i in icons], lag_ratio=0.3),
                      run_time=max(0.4, min(1.0, c.left(0.6))))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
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
