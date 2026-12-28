"""2017 E.C. Chemistry · Question 8 — purple light of frequency 7.11 × 10¹⁴ Hz: wavelength in nm (answer B, 421.9 nm).

Physics: for any light c = λf, so λ = c / f = (3.00 × 10⁸) / (7.11 × 10¹⁴) m = 0.4219 × 10⁻⁶ m = 4.219 × 10⁻⁷ m.
1 nm = 10⁻⁹ m → λ = 4.219 × 10⁻⁷ / 10⁻⁹ nm = 4.219 × 10² nm = 421.9 nm, inside the violet band (≈ 380–450 nm).
A 314.5, C 237.5, D 184.4 nm are all below 380 nm (ultraviolet), not purple light.

What the animation shows:
    * hook: a purple light wave; f = 7.11 × 10¹⁴ Hz appears; a bracket between two crests asks λ = ? nm.
    * trap: two warning cards — powers of ten (10⁸ ÷ 10¹⁴ = ?) and m → nm.
    * wave basics: λ bracket crest-to-crest; a gate counts crests passing while a clock runs 0 → 1 s (example,
      slowed down): f = waves per second.
    * c = λ × f; then f grows while c stays fixed and the wave's λ shrinks live (inverse).
    * algebra: c = λf → λ = c ÷ f; plug in as a fraction; digits 3.00 ÷ 7.11 → live counter to 0.4219; powers on a
      number line: the exponent marker walks from 8 down 14 steps to −6; join → 0.4219 × 10⁻⁶ m, the decimal point
      hops one place → 4.219 × 10⁻⁷ m.
    * m → nm: 1 nm = 10⁻⁹ m, exponent −7 − (−9) = 2, the decimal point hops two places → 421.9 nm.
    * check: visible spectrum bar 380–750 nm with a UV zone; the marker lands at 421.9 nm in the violet band.
    * answer B; A, C, D land in the UV zone; tip; recap; next: Question 9.
Colour code: the light wave → purple · λ → cyan · f → pink · c (speed) → yellow · powers of ten → orange ·
nm conversion → blue · UV → grey.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_W = "#A855F7"       # the purple light wave
C_L = "#22D3EE"       # wavelength λ
C_F = "#F472B6"       # frequency f
C_C = C_ACC           # speed of light c
C_P = "#FB923C"       # powers of ten
C_NM = "#60A5FA"      # nanometres / unit conversion
C_UV = "#6B7280"      # ultraviolet zone
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"wavelength|λ", C_L), (r"frequency|\bf\b|Hz", C_F), (r"\bc\b|m/s", C_C),
                    (r"\bnm\b", C_NM), (r"powers of ten", C_P), (r"ultraviolet", C_UV),
                    (r"purple|ሐምራዊ", C_W)]


def mt(*parts, size=48, color=INK):
    return MathTex(*parts, font_size=size, color=color)


def lam_s(size=48):
    return mt(r"\lambda", size=size, color=C_L)


class Wave:
    """y = y0 + A·sin(2π(x − x0)/λ − φ) drawn between x0 and x1; λ and φ live in ValueTrackers."""

    def __init__(self, x0, x1, y0, lam, amp=0.7, color=C_W, width=6):
        self.x0, self.x1, self.y0, self.amp = x0, x1, y0, amp
        self.lam = ValueTracker(lam)
        self.ph = ValueTracker(0.0)
        self.color, self.width = color, width
        self.mob = always_redraw(self.draw)

    def y(self, x):
        return self.y0 + self.amp * np.sin(TAU * (x - self.x0) / self.lam.get_value() - self.ph.get_value())

    def draw(self):
        return ParametricFunction(lambda t: np.array([t, self.y(t), 0]), t_range=[self.x0, self.x1, 0.02],
                                  color=self.color, stroke_width=self.width)

    def crest(self, k):
        """x of the k-th crest from the left edge (frozen value)."""
        lam, ph = self.lam.get_value(), self.ph.get_value()
        return self.x0 + lam * (k + 0.25 + ph / TAU)

    def static(self):
        return self.draw()


def bracket_between(xa, xb, y, color=C_L, label=None, size=40):
    l = Line([xa, y, 0], [xb, y, 0], color=color, stroke_width=5)
    ta = Line([xa, y - 0.15, 0], [xa, y + 0.15, 0], color=color, stroke_width=5)
    tb = Line([xb, y - 0.15, 0], [xb, y + 0.15, 0], color=color, stroke_width=5)
    g = VGroup(l, ta, tb)
    if label is not None:
        lab = label if isinstance(label, Mobject) else mt(label, size=size, color=color)
        lab.next_to(l, UP, buff=0.1)
        g.add(lab)
    return g


def frac(num, den, gap=0.12):
    bar = Line(LEFT, RIGHT, stroke_width=4, color=INK)
    bar.set_width(max(num.width, den.width) + 0.25)
    return VGroup(num, bar, den).arrange(DOWN, buff=gap)


def digits_row(s, size=56, color=INK):
    """a number as one MathTex per character, so its decimal point can hop."""
    return VGroup(*[mt(ch, size=size, color=color) for ch in s]).arrange(RIGHT, buff=0.04, aligned_edge=DOWN)


def hop_point(scene, row, steps, rt):
    """move the '.' of a digits_row `steps` digits to the right and close up the gap."""
    chars = [m.get_tex_string() for m in row]
    i = chars.index(".")
    pt = row[i]
    digs = [m for k, m in enumerate(row) if k != i]
    before = i
    target = digs[before + steps - 1]
    new = VGroup(*digs[:before + steps], pt.copy(), *digs[before + steps:])
    ghost = new.copy().arrange(RIGHT, buff=0.04, aligned_edge=DOWN).move_to(row, aligned_edge=LEFT)
    arc = CurvedArrow(pt.get_top() + UP * 0.1, target.get_corner(UR) + UP * 0.1 + RIGHT * 0.05, angle=-TAU / 4,
                      color=C_P, stroke_width=4)
    scene.play(Create(arc), run_time=rt * 0.35)
    anims = [m.animate.move_to(g) for m, g in zip(digs[:before + steps], ghost[:before + steps])]
    anims += [pt.animate.move_to(ghost[before + steps]).align_to(ghost[before + steps], DOWN)]
    anims += [m.animate.move_to(g) for m, g in zip(digs[before + steps:], ghost[before + steps + 1:])]
    scene.play(*anims, run_time=rt * 0.45)
    scene.play(FadeOut(arc), run_time=rt * 0.2)


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def W(self):
        return L["max_w"]

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            wv = Wave(L["cx"] - 3.1, L["cx"] + 3.1, 2.6, 2.0, 0.8)
        else:
            wv = Wave(-6.3, 6.3, 0.6, 2.4, 0.95)
        glow = VGroup(*[wv.static().set_stroke(C_W, 6 + 6 * k, opacity=0.08) for k in range(3)])
        self.play(Create(wv.mob), FadeIn(glow), run_time=c.t(0.18))
        self.play(wv.ph.animate.set_value(TAU), FadeOut(glow), run_time=c.t(0.12), rate_func=linear)
        ftag = mt(r"f = 7.11\times10^{14}\ \mathrm{Hz}", size=52 if not PORTRAIT else 44, color=C_F)
        ftag.next_to(VGroup(wv.static()), UP, buff=0.45).set_x(L["cx"])
        c.until(self.at(c, "ፍሪኩዌንሲው", early=0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(ftag, shift=DOWN * 0.2), run_time=0.45)
        c.until(self.at(c, "ዌቭለንግዙ", early=0.3))
        k0 = 0 if PORTRAIT else 1   # keep both crests inside the 9:16 safe box (crest 2 sits at x≈3.1 there)
        xa, xb = wv.crest(k0), wv.crest(k0 + 1)
        yb = wv.y0 + wv.amp + 0.25
        br = bracket_between(xa, xb, yb, C_L)
        lab = VGroup(lam_s(54), mt("= ?", size=54), mt(r"\mathrm{nm}", size=48, color=C_NM)).arrange(RIGHT, buff=0.15)
        lab.next_to(VGroup(wv.static()), DOWN, buff=0.45).set_x((xa + xb) / 2 if not PORTRAIT else L["cx"])
        dots = VGroup(*[Dot([x, wv.y0 + wv.amp, 0], radius=0.09, color=C_L) for x in (xa, xb)])
        self.play(FadeIn(dots, scale=0.5), Create(br), run_time=0.5)
        self.sfx("ding", -12)
        self.play(FadeIn(lab, shift=UP * 0.2), run_time=0.45)
        self.play(Wiggle(lab[1]), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        c.until(self.at(c, "ዌቭለንግዙ", early=0.3))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if len(boxes):
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.5))))
            self.play(FadeOut(boxes), run_time=0.2)
        self.wait(max(FPS, c.left(0.5)))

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
        self.clear(c.t(0.05))

        def warn(num, body):
            badge = VGroup(Circle(radius=0.32, fill_color=C_ACC, fill_opacity=1, stroke_width=0),
                           lat(num, 34, weight=BOLD, color=BG))
            badge[1].move_to(badge[0])
            g = VGroup(badge, body).arrange(RIGHT, buff=0.4)
            box = SurroundingRectangle(g, buff=0.35, corner_radius=0.2, color=C_ACC, stroke_width=3,
                                       fill_color="#1A1A12", fill_opacity=1)
            return VGroup(box, g)
        b1 = VGroup(mt(r"10^{8}", size=60, color=C_P), mt(r"\div", size=56), mt(r"10^{14}", size=60, color=C_P),
                    mt("=", size=56), mt(r"10^{\,?}", size=60, color=C_P)).arrange(RIGHT, buff=0.2)
        b2 = VGroup(mt(r"\mathrm{m}", size=60), mt(r"\longrightarrow", size=56, color=C_NM),
                    mt(r"\mathrm{nm}", size=60, color=C_NM), lat("?", 50, weight=BOLD, color=C_ACC)).arrange(RIGHT, buff=0.25)
        w1, w2 = warn("1", b1), warn("2", b2)
        head = am("ወጥመዱ", 52, weight=BOLD, color=C_ACC)
        if PORTRAIT:
            g = VGroup(head, w1, w2).arrange(DOWN, buff=0.5).move_to([L["cx"], 1.8, 0])
        else:
            g = VGroup(head, VGroup(w1, w2).arrange(RIGHT, buff=0.8)).arrange(DOWN, buff=0.7).move_to([0, 0.6, 0])
        fit(g)
        self.play(Write(head), run_time=c.t(0.08))
        c.until(self.at(c, "የአስር", early=0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(w1, shift=UP * 0.2), run_time=0.5)
        self.play(Wiggle(b1[-1]), run_time=0.7)
        c.until(self.at(c, "ወይም", early=0.2))
        self.sfx("pop", -10)
        self.play(FadeIn(w2, shift=UP * 0.2), run_time=0.5)
        self.play(Wiggle(b2[-1]), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ wave basics
    def wave_geom(self):
        if PORTRAIT:
            return Wave(L["cx"] - 3.1, L["cx"] + 3.1, 3.0, 2.0, 0.75)
        return Wave(-6.0, 6.0, 1.5, 2.6, 0.85)

    def beat_wave(self, c):
        self.clear(c.t(0.04))
        wv = self.WV = self.wave_geom()
        self.play(Create(wv.mob), run_time=c.t(0.12))
        xa, xb = wv.crest(1), wv.crest(2)
        cr = VGroup(*[Dot([x, wv.y0 + wv.amp, 0], radius=0.09, color=C_L) for x in (xa, xb)])
        cl = am("ጫፍ (crest)", 30, color=C_L).next_to(cr[0], UP, buff=0.15)
        br = bracket_between(xa, xb, wv.y0 + wv.amp + 0.32, C_L)
        blab = VGroup(lam_s(54), am("= wavelength", 34, weight=BOLD, color=C_L)).arrange(RIGHT, buff=0.15)
        blab.next_to(br, UP, buff=0.12)
        self.sfx("pop", -12)
        self.play(FadeIn(cr, scale=0.5), FadeIn(cl), run_time=0.45)
        self.play(Create(br), FadeIn(blab, shift=DOWN * 0.15), FadeOut(cl), run_time=0.6)
        # frequency: crests passing a gate in one second (example, slowed down)
        c.until(self.at(c, "ፍሪኩዌንሲ ደግሞ", early=0.3))
        self.play(FadeOut(VGroup(cr, br, blab)), run_time=0.3)
        gx = wv.x0 + 0.62 * (wv.x1 - wv.x0)
        gate = DashedLine([gx, wv.y0 + wv.amp + 0.45, 0], [gx, wv.y0 - wv.amp - 0.3, 0], color=WHITE, stroke_width=4)
        self.tr_t, self.tr_n = ValueTracker(0.0), ValueTracker(0.0)
        rt = self.readout("t", self.tr_t, "s", decimals=2, color=INK, size=44)
        rn = self.readout("", self.tr_n, "", decimals=0, color=C_F, size=50)
        rn_l = VGroup(am("ያለፉ ሞገዶች", 32, weight=BOLD, color=C_F), rn).arrange(RIGHT, buff=0.2)
        ex = am("ምሳሌ", 28, color=DIM)
        pan = VGroup(rt, rn_l, ex).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        pan.next_to(VGroup(wv.static()), DOWN, buff=0.45)
        pan.set_x(L["cx"] if PORTRAIT else gx)
        self.frozen(pan, Create(gate), FadeIn(pan), run_time=0.45)
        ph0 = wv.ph.get_value()
        d = min(4.2, max(1.5, c.left(0.7)))
        self.play(self.tr_t.animate.set_value(1.0), self.tr_n.animate.set_value(4),
                  wv.ph.animate.set_value(ph0 + 4 * TAU), run_time=d, rate_func=linear)
        res = VGroup(mt("f", size=56, color=C_F), mt("=", size=52), mt(r"4\ /\mathrm{s}", size=52, color=C_F)
                     ).arrange(RIGHT, buff=0.15).next_to(pan, RIGHT if not PORTRAIT else DOWN, buff=0.5)
        if PORTRAIT:
            res.set_x(L["cx"])
        self.play(FadeIn(res, shift=LEFT * 0.2), run_time=max(FPS, min(0.5, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.wave_extra = VGroup(gate, pan, res)

    def beat_formula(self, c):
        self.play(FadeOut(self.wave_extra), run_time=c.t(0.06))
        f = mt("c", "=", r"\lambda", r"\times", "f", size=96)
        f[0].set_color(C_C)
        f[2].set_color(C_L)
        f[4].set_color(C_F)
        f.move_to([L["cx"], -0.6 if not PORTRAIT else 0.6, 0])
        self.play(Write(f), run_time=c.t(0.3))
        cval = mt(r"c = 3.00\times10^{8}\ \mathrm{m/s}", size=44, color=C_C).next_to(f, DOWN, buff=0.4)
        lbl = am("የብርሃን ፍጥነት", 30, color=C_C).next_to(cval, DOWN, buff=0.15)
        c.until(self.at(c, "ፍጥነቱ", early=0.2))
        self.play(FadeIn(cval, shift=UP * 0.2), FadeIn(lbl), run_time=0.5)
        box = SurroundingRectangle(f, color=C_C, buff=0.25, corner_radius=0.15)
        self.play(Create(box), run_time=max(FPS, min(0.6, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))
        self.F, self.cval, self.fbox, self.flbl = f, cval, box, lbl

    def beat_inverse(self, c):
        wv = self.WV
        self.play(FadeOut(self.fbox), FadeOut(self.flbl), FadeOut(self.cval), run_time=c.t(0.05))
        tgt = self.F.copy().scale(0.6)
        if PORTRAIT:
            tgt.move_to([L["cx"], 4.75, 0])
        else:
            tgt.to_corner(UR, buff=0.4)
        self.play(Transform(self.F, tgt), run_time=c.t(0.08))
        trf = ValueTracker(1.0)
        k = wv.lam.get_value()
        wv.lam.add_updater(lambda m: m.set_value(k / trf.get_value()))
        self.add(wv.lam)
        rf = VGroup(mt("f", size=50, color=C_F), mt(r"\uparrow", size=50, color=C_F))
        rl = VGroup(mt(r"\lambda", size=50, color=C_L), mt(r"\downarrow", size=50, color=C_L))
        cc = VGroup(mt("c", size=50, color=C_C), am("ቋሚ", 34, weight=BOLD, color=C_C))
        for g in (rf, rl, cc):
            g.arrange(RIGHT, buff=0.15)
        row = VGroup(cc, rf, rl).arrange(RIGHT, buff=1.0)
        row.next_to(VGroup(wv.static()), DOWN, buff=0.6).set_x(L["cx"])
        self.play(FadeIn(cc, shift=UP * 0.15), run_time=0.4)
        c.until(self.at(c, "ፍሪኩዌንሲ ሲጨምር", early=0.25))
        self.play(FadeIn(rf, shift=UP * 0.15), run_time=0.3)
        self.play(trf.animate.set_value(2.2), FadeIn(rl, shift=DOWN * 0.15), run_time=max(FPS, min(2.6, c.left(0.75))),
                  rate_func=smooth)
        wv.lam.clear_updaters()
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ algebra
    def board_y(self):
        return (3.4, 1.4, -0.4) if PORTRAIT else (2.2, 0.4, -1.2)

    def beat_rearrange(self, c):
        self.clear(c.t(0.06))
        y0 = self.board_y()[0]
        f1 = mt("c", "=", r"\lambda", r"\times", "f", size=80)
        f2 = mt(r"\lambda", "=", "c", r"\div", "f", size=80)
        for f in (f1, f2):
            for m in f:
                t = m.get_tex_string()
                m.set_color({"c": C_C, r"\lambda": C_L, "f": C_F}.get(t, INK))
        f1.move_to([L["cx"], y0, 0])
        f2.move_to([L["cx"], y0, 0])
        self.play(Write(f1), run_time=c.t(0.18))
        c.until(self.at(c, "ለማግኘት", early=0.2))
        self.play(TransformMatchingTex(f1, f2, path_arc=PI / 3), run_time=c.t(0.25))
        box = SurroundingRectangle(f2, color=C_L, buff=0.22, corner_radius=0.15)
        c.until(self.at(c, "እናካፍላለን", early=0.4))
        self.play(Create(box), run_time=0.5)
        self.play(Indicate(f2[4], color=WHITE, scale_factor=1), run_time=max(FPS, min(0.7, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.F2, self.F2box = f2, box

    def build_plug(self):
        num = mt("3.00", r"\times", "10^{8}", r"\ \mathrm{m/s}", size=58, color=C_C)
        den = mt("7.11", r"\times", "10^{14}", r"\ \mathrm{Hz}", size=58, color=C_F)
        fr = frac(num, den)
        lhs = VGroup(mt(r"\lambda", size=70, color=C_L), mt("=", size=64)).arrange(RIGHT, buff=0.2)
        eq = VGroup(lhs, fr).arrange(RIGHT, buff=0.3)
        self.num, self.den, self.bar, self.lhs = num, den, fr[1], lhs
        return eq

    def beat_plug(self, c, tt=False):
        y0, y1, _ = self.board_y()
        tgt = self.F2.copy().scale(0.55)
        if PORTRAIT:
            tgt.move_to([L["cx"], 4.85, 0])
        else:
            tgt.to_corner(UL, buff=0.6)
        self.play(Transform(self.F2, tgt), FadeOut(self.F2box), run_time=c.t(0.06))
        eq = self.EQ = self.build_plug()
        eq.move_to([L["cx"], y0 - (0.3 if not PORTRAIT else 0.2), 0])
        self.play(FadeIn(self.lhs), Create(self.bar), run_time=c.t(0.06))
        c.until(self.at(c, "ሶስት ጊዜ", early=0.3))
        self.play(Write(self.num), run_time=c.t(0.22))
        c.until(self.at(c, "በሰባት", early=0.3))
        self.play(Write(self.den), run_time=c.t(0.22))
        if tt:
            res = mt(r"=\ 0.4219\times10^{-6}\ \mathrm{m}", size=50).next_to(eq, DOWN, buff=0.45).set_x(L["cx"])
            c.until(self.at(c, "ይካፈላል", early=0.2))
            self.play(Write(res), run_time=max(FPS, min(1.2, c.left(0.6))))
            res2 = mt(r"=\ 4.219\times10^{-7}\ \mathrm{m}", size=50).next_to(res, DOWN, buff=0.3).set_x(L["cx"])
            self.play(FadeIn(res2, shift=UP * 0.15), run_time=max(FPS, min(0.6, c.left(0.6))))
            self.tt_res = VGroup(res, res2)
        self.wait(max(FPS, c.left(0.5)))

    def beat_digits(self, c):
        _, y1, _ = self.board_y()
        bx = VGroup(SurroundingRectangle(self.num[0], color=WHITE, buff=0.07, corner_radius=0.06),
                    SurroundingRectangle(self.den[0], color=WHITE, buff=0.07, corner_radius=0.06))
        self.play(Create(bx), self.num[1:].animate.set_opacity(0.35), self.den[1:].animate.set_opacity(0.35),
                  run_time=c.t(0.1))
        self.tr_d = ValueTracker(0.0)
        lhs = VGroup(mt("3.00", size=56, color=C_C), mt(r"\div", size=52), mt("7.11", size=56, color=C_F),
                     mt("=", size=52)).arrange(RIGHT, buff=0.15)
        num = DecimalNumber(0, num_decimal_places=4, font_size=60, color=INK)
        row = VGroup(lhs, num).arrange(RIGHT, buff=0.2).move_to([L["cx"], y1 - 0.6, 0])
        num.add_updater(lambda m: m.set_value(self.tr_d.get_value()).next_to(lhs, RIGHT, buff=0.2))
        c.until(self.at(c, "ሶስት በሰባት", early=0.3))
        self.play(FadeIn(lhs, shift=UP * 0.2), FadeIn(num), run_time=0.5)
        c.until(self.at(c, "ዜሮ ነጥብ", early=0.6))
        self.play(self.tr_d.animate.set_value(0.4219), run_time=1.4, rate_func=smooth)
        num.clear_updaters()
        self.play(Circumscribe(num, color=WHITE), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.dig_row, self.dig_box = VGroup(lhs, num), bx

    def beat_powers(self, c):
        _, y1, y2 = self.board_y()
        tgt = self.dig_row.copy().scale(0.7)
        if PORTRAIT:
            tgt.move_to([L["cx"], 0.95, 0])
        else:
            tgt.to_edge(LEFT, buff=0.5).set_y(y1 + 0.35)
        self.play(FadeOut(self.dig_box), self.num[1:].animate.set_opacity(1), self.den[1:].animate.set_opacity(1),
                  self.num[0].animate.set_opacity(0.35), self.den[0].animate.set_opacity(0.35),
                  Transform(self.dig_row, tgt), run_time=c.t(0.07))
        pb = VGroup(SurroundingRectangle(self.num[2], color=C_P, buff=0.07, corner_radius=0.06),
                    SurroundingRectangle(self.den[2], color=C_P, buff=0.07, corner_radius=0.06))
        self.play(Create(pb), run_time=0.35)
        w = 6.2 if PORTRAIT else 11.0
        nl = NumberLine(x_range=[-8, 10, 2], length=w, include_numbers=True, font_size=26, color=DIM,
                        stroke_width=3).move_to([L["cx"], y2 - 0.25 if not PORTRAIT else -1.5, 0])
        ntr = ValueTracker(8.0)
        mk = always_redraw(lambda: Triangle(fill_color=C_P, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI)
                           .move_to(nl.n2p(ntr.get_value()) + UP * 0.28))
        ro = always_redraw(lambda: mt(r"10^{" + str(int(round(ntr.get_value()))) + "}", size=48, color=C_P)
                           .next_to(nl.n2p(ntr.get_value()), UP, buff=0.5))
        self.play(Create(nl), FadeIn(mk), FadeIn(ro), run_time=c.t(0.12))
        c.until(self.at(c, "ስምንት ሲቀነስ", early=0.3))
        steps = VGroup(*[Arc(radius=nl.unit_size / 2, start_angle=0, angle=PI, color=C_P, stroke_width=3)
                         .move_to(nl.n2p(8 - k - 0.5) + UP * nl.unit_size / 4) for k in range(14)])
        lab = mt(r"8-14", size=44, color=C_P).next_to(nl, DOWN, buff=0.55) if not PORTRAIT else VGroup()
        self.play(ntr.animate.set_value(-6), LaggedStart(*[Create(s) for s in steps], lag_ratio=0.5),
                  FadeIn(lab), run_time=max(FPS, min(2.2, c.left(0.6))), rate_func=linear)
        res = mt(r"10^{8}\div10^{14} = 10^{-6}", size=52, color=C_P).move_to([L["cx"], y1 - 0.6, 0])
        if not PORTRAIT:
            res.next_to(self.dig_row, RIGHT, buff=1.0)
        else:
            res.next_to(self.dig_row, DOWN, buff=0.35).set_x(L["cx"])
        self.play(FadeIn(res, shift=UP * 0.15), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.pow_res, self.pow_box, self.pow_nl = res, pb, VGroup(nl, mk, ro, steps, lab)

    def beat_joined(self, c):
        _, y1, y2 = self.board_y()
        self.drop(self.pow_nl, self.pow_box)
        self.play(self.num[0].animate.set_opacity(1), self.den[0].animate.set_opacity(1), run_time=c.t(0.04))
        row = VGroup(mt(r"\lambda", size=60, color=C_L), mt("=", size=56), digits_row("0.4219", 60),
                     mt(r"\times", size=56), mt(r"10^{-6}", size=60, color=C_P), mt(r"\ \mathrm{m}", size=56)
                     ).arrange(RIGHT, buff=0.15)
        row.move_to([L["cx"], y2 - 0.1 if not PORTRAIT else -0.9, 0])
        fit(row)
        self.play(TransformFromCopy(self.dig_row[1], row[2]), TransformFromCopy(self.pow_res, row[4]),
                  FadeIn(row[0]), FadeIn(row[1]), FadeIn(row[3]), FadeIn(row[5]), run_time=c.t(0.18))
        c.until(self.at(c, "አራት ነጥብ", early=0.4))
        # 0.4219 → 4.219: the point hops one place right, the exponent drops by one
        d = row[2]
        zero = d[0]
        self.play(FadeOut(zero, shift=LEFT * 0.2), run_time=0.3)
        rest = VGroup(*d[1:])
        hop_point(self, rest, 1, 1.0)
        e7 = mt(r"10^{-7}", size=60, color=C_P).move_to(row[4])
        self.play(Transform(row[4], e7), run_time=0.45)
        out = VGroup(row[0], row[1], rest, row[3], row[4], row[5])
        self.play(out.animate.arrange(RIGHT, buff=0.15).move_to(row.get_center()), run_time=0.35)
        box = SurroundingRectangle(out, color=C_L, buff=0.18, corner_radius=0.12)
        self.play(Create(box), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.joined = VGroup(out, box)

    def beat_convert(self, c, tt=False):
        self.clear(c.t(0.05))
        y0, y1, y2 = self.board_y()
        nm = VGroup(mt(r"1\ \mathrm{nm}", size=60, color=C_NM), mt("=", size=56),
                    mt(r"10^{-9}\ \mathrm{m}", size=60, color=C_NM)).arrange(RIGHT, buff=0.2).move_to([L["cx"], y0, 0])
        self.play(Write(nm), run_time=c.t(0.18))
        src = VGroup(mt(r"\lambda =", size=56, color=C_L), mt(r"\dfrac{4.219\times10^{-7}\ \mathrm{m}}{10^{-9}\ \mathrm{m/nm}}",
                                                                 size=50)).arrange(RIGHT, buff=0.2)
        src.move_to([L["cx"], y1 - 0.15, 0])
        fit(src)
        c.until(self.at(c, "ስለዚህ", early=0.6))
        self.play(FadeIn(src, shift=UP * 0.2), run_time=0.5)
        ex = VGroup(mt(r"10^{-7-(-9)}", size=52, color=C_P), mt("=", size=50), mt(r"10^{2}", size=54, color=C_P)
                    ).arrange(RIGHT, buff=0.15)
        num = digits_row("4.219", 64)
        row = VGroup(num, mt(r"\times", size=56), mt(r"10^{2}", size=60, color=C_P),
                     mt(r"\ \mathrm{nm}", size=58, color=C_NM)).arrange(RIGHT, buff=0.15)
        VGroup(ex, row).arrange(DOWN, buff=0.35).move_to([L["cx"], y2 - 0.35 if not PORTRAIT else y2 - 0.5, 0])
        self.play(FadeIn(ex, shift=UP * 0.15), run_time=0.45)
        self.play(FadeIn(row, shift=UP * 0.15), run_time=0.4)
        hop_point(self, num, 2, 1.1)
        self.play(FadeOut(row[1]), FadeOut(row[2]), row[3].animate.next_to(num, RIGHT, buff=0.15),
                  run_time=0.35)
        box = SurroundingRectangle(VGroup(num, row[3]), color=C_NM, buff=0.18, corner_radius=0.12)
        self.sfx("ding", -10)
        self.play(Create(box), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ spectrum check
    def spectrum(self):
        w = 6.2 if PORTRAIT else 11.0
        lo, hi = 150, 750
        x0 = L["cx"] - w / 2
        y = 0.3 if not PORTRAIT else 1.2
        u = w / (hi - lo)
        X = lambda nmv: x0 + (nmv - lo) * u
        uv = Rectangle(width=(380 - lo) * u, height=0.9, fill_color=C_UV, fill_opacity=0.45, stroke_width=0)
        uv.move_to([X((lo + 380) / 2), y, 0])
        cols = ["#7C3AED", "#4F46E5", "#2563EB", "#06B6D4", "#22C55E", "#EAB308", "#F97316", "#EF4444"]
        vis = VGroup()
        n = 46
        for k in range(n):
            a = 380 + (750 - 380) * k / n
            b = 380 + (750 - 380) * (k + 1) / n
            t = k / (n - 1) * (len(cols) - 1)
            ci = interpolate_color(ManimColor(cols[int(t)]), ManimColor(cols[min(int(t) + 1, len(cols) - 1)]), t - int(t))
            vis.add(Rectangle(width=(b - a) * u + 0.01, height=0.9, fill_color=ci, fill_opacity=1, stroke_width=0)
                    .move_to([X((a + b) / 2), y, 0]))
        frame = Rectangle(width=w, height=0.9, stroke_color=DIM, stroke_width=2).move_to([L["cx"], y, 0])
        ticks = VGroup()
        for v in (200, 300, 380, 450, 600, 750):
            ticks.add(VGroup(Line([X(v), y - 0.5, 0], [X(v), y - 0.6, 0], color=DIM, stroke_width=3),
                             lat(str(v), 22, color=INK if v in (380, 450) else DIM).move_to([X(v), y - 0.8, 0])))
        uvl = lat("UV", 34, weight=BOLD, color=INK).move_to(uv)
        vl = (lat("visible", 26, weight=BOLD, color=INK) if PORTRAIT else
              am("የሚታይ ብርሃን (visible)", 28, weight=BOLD, color=INK)).next_to(vis, UP, buff=0.15).align_to(vis, RIGHT)
        return VGroup(uv, vis, frame, ticks, uvl, vl), X, y

    def beat_check(self, c):
        self.clear(c.t(0.05))
        sp, X, y = self.spectrum()
        self.SP, self.X, self.spy = sp, X, y
        self.play(FadeIn(sp[0]), FadeIn(sp[4]), run_time=c.t(0.06))
        self.play(LaggedStart(*[FadeIn(r) for r in sp[1]], lag_ratio=0.02), Create(sp[2]), FadeIn(sp[3]), FadeIn(sp[5]),
                  run_time=c.t(0.16))
        c.until(self.at(c, "ሐምራዊ ብርሃን", early=0.2))
        br = bracket_between(X(380), X(450), y - 1.25, C_W, None)
        bl = am("ሐምራዊ ≈ 380–450 nm", 28, weight=BOLD, color=C_W).next_to(br, DOWN, buff=0.12)
        self.play(Create(br), FadeIn(bl), run_time=0.5)
        tr = ValueTracker(750.0)
        pin = always_redraw(lambda: VGroup(
            Arrow([X(tr.get_value()), y + 1.6, 0], [X(tr.get_value()), y + 0.5, 0], buff=0, color=WHITE,
                  stroke_width=6, max_tip_length_to_length_ratio=0.3)))
        ro = always_redraw(lambda: mt(r"\lambda = " + f"{tr.get_value():.1f}" + r"\ \mathrm{nm}", size=44, color=C_L)
                           .next_to(np.array([X(tr.get_value()), y + 1.6, 0]), UP, buff=0.12))
        self.play(FadeIn(pin), FadeIn(ro), run_time=0.3)
        self.play(tr.animate.set_value(421.9), run_time=c.t(0.2), rate_func=smooth)
        c.until(self.at(c, "ስለዚህ", early=0.2))
        ok = VGroup(check_mark(C_W, r=0.24), am("ሐምራዊ ውስጥ ነው", 32, weight=BOLD, color=C_W)).arrange(RIGHT, buff=0.15)
        ok.next_to(ro, RIGHT, buff=0.4)
        if ok.get_right()[0] > config.frame_width / 2 - 0.3 or PORTRAIT:
            ok.next_to(ro, UP, buff=0.2)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.7), run_time=0.45)
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = o[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        chips = VGroup()
        for i in (0, 2, 3):
            chips.add(self.row_chip(i, [mt(r"< 380\ \mathrm{nm}", size=34, color=INK), mt(r"\rightarrow", size=32),
                                        lat("UV", 28, weight=BOLD, color=C_UV)], color=C_BAD))
        for n, (i, ch) in enumerate(zip((0, 2, 3), chips)):
            c.until(self.at(c, ("ኤ፣", "ሲ እና", "ዲ፣")[n], early=0.15))
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "አልትራቫዮሌት", early=0.2))
        self.play(*[Indicate(ch[1][-1], color=WHITE, scale_factor=1) for ch in chips], run_time=0.6)
        self.play(Indicate(o[self.answer_k][0], color=C_W, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        r1 = VGroup(mt(r"\lambda", size=54, color=C_L), mt("=", size=50), mt("c", size=54, color=C_C),
                    mt(r"\div", size=50), mt("f", size=54, color=C_F)).arrange(RIGHT, buff=0.18)
        r3 = VGroup(mt(r"\mathrm{m}", size=50), mt(r"\rightarrow", size=48, color=C_NM), mt(r"\mathrm{nm}", size=50, color=C_NM),
                    mt(r"\div\,10^{-9}", size=48, color=C_NM)).arrange(RIGHT, buff=0.18)
        if short:
            return [r1, r3]
        r2 = VGroup(mt("3.00", r"\div", "7.11", size=46), am("እና", 32, color=DIM),
                    mt(r"10^{8-14}", size=48, color=C_P), am("ለየብቻ", 32, weight=BOLD)).arrange(RIGHT, buff=0.2)
        return [r1, r2, r3]


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("wavelength", "(in nm)"))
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
        with self.cue("wave") as c:
            self.beat_wave(c)
        with self.cue("formula") as c:
            self.beat_formula(c)
        with self.cue("inverse") as c:
            self.beat_inverse(c)
        with self.cue("rearrange") as c:
            self.beat_rearrange(c)
        with self.cue("plug") as c:
            self.beat_plug(c)
        with self.cue("digits") as c:
            self.beat_digits(c)
        with self.cue("powers") as c:
            self.beat_powers(c)
        with self.cue("joined") as c:
            self.beat_joined(c)
        with self.cue("convert") as c:
            self.beat_convert(c)
        with self.cue("check") as c:
            self.beat_check(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["c = λf → λ = c ÷ f",
                                "4.219 × 10⁻⁷ m = 421.9 nm",
                                "መልሱ B"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "electron transitions · absorbing energy")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("wavelength", "(in nm)"))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.05, corner_radius=0.05) for g in self.q_hl])
            if len(boxes):
                self.play(Create(boxes), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("rearrange") as c:
            self.beat_rearrange(c)
        with self.cue("plug") as c:
            self.beat_plug(c, tt=True)
        with self.cue("convert") as c:
            self.beat_convert(c, tt=True)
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
