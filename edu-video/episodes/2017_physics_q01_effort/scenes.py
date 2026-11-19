"""2017 E.C. Physics · Question 1 — the force put INTO a simple machine is the effort.

Demo numbers (chosen for the animation, said on screen as "ለምሳሌ"):
    lever: load arm 0.5 m, effort arm 2.0 m; rock (load) 400 N; effort 100 N (ideal, MA = 4).
    The hand pushes the effort end down 0.4 m → the rock rises 0.1 m.
    W_in = 100 N × 0.4 m = 40 J;  W_out = 400 N × 0.1 m = 40 J (ideal).
    Friction example: 40 J in → 36 J out + 4 J heat.  Normal force at the fulcrum: ⊥ to the beam, fulcrum
    does not move → does no work.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (picture, equations, subtitles)
C_EFF = "#38BDF8"     # effort        -> blue
C_LOAD = "#FB923C"    # load / weight -> orange
C_FRIC = "#F87171"    # friction/heat -> red
C_NORM = "#2DD4BF"    # normal force  -> teal
C_WORK = C_ACC        # work / energy -> yellow
SKIN, SLEEVE = "#C68642", "#475569"

# colour the four force names in the subtitles too (episode-local; shared file untouched)
_vs.SUB_COLOURS += [(r"\beffort\b", C_EFF), (r"\bload\b", C_LOAD), (r"\bfriction\b", C_FRIC),
                    (r"\bnormal( force)?\b", C_NORM)]

LOAD_ARM, EFF_ARM = 0.5, 2.0          # m
F_EFF, F_LOAD = 100, 400              # N
D_EFF = 0.4                           # m the hand moves down
TH1 = np.arcsin(D_EFF / EFF_ARM)      # beam angle at the end of the push

if PORTRAIT:
    M = dict(P=np.array([-2.25, 1.0, 0]), S=1.85, fh=0.95, font=30, eq=46, eqtop=-0.55,
             panel=np.array([-0.3, -1.35, 0]), pw=6.2, read=np.array([-0.3, 4.5, 0]))
else:
    M = dict(P=np.array([-3.9, -0.35, 0]), S=2.0, fh=1.15, font=30, eq=48, eqtop=1.3,
             panel=np.array([4.7, -0.2, 0]), pw=4.4, read=np.array([4.7, 2.75, 0]))


def hand(s=1.0):
    """a fist-down hand on a sleeve: its bottom-centre is the contact point."""
    sleeve = RoundedRectangle(corner_radius=0.08, width=0.36, height=0.75, fill_color=SLEEVE, fill_opacity=1,
                              stroke_color=BG, stroke_width=2)
    cuff = Rectangle(width=0.42, height=0.1, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0).next_to(sleeve, DOWN, buff=0)
    palm = RoundedRectangle(corner_radius=0.12, width=0.52, height=0.34, fill_color=SKIN, fill_opacity=1,
                            stroke_color="#7C4A1E", stroke_width=2).next_to(cuff, DOWN, buff=0)
    fingers = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.11, height=0.16, fill_color=SKIN, fill_opacity=1,
                                        stroke_color="#7C4A1E", stroke_width=2) for _ in range(4)]).arrange(RIGHT, buff=0.01)
    fingers.next_to(palm, DOWN, buff=-0.06)
    thumb = RoundedRectangle(corner_radius=0.05, width=0.1, height=0.22, fill_color=SKIN, fill_opacity=1,
                             stroke_color="#7C4A1E", stroke_width=2).rotate(0.5).next_to(palm, LEFT, buff=-0.07).shift(DOWN * 0.05)
    return VGroup(sleeve, cuff, palm, fingers, thumb).scale(s)


def rock(r=0.42):
    pts = [r * np.array([np.cos(a) * (1 + 0.12 * np.sin(3 * a)), 0.82 * np.sin(a) * (1 + 0.08 * np.cos(5 * a)), 0])
           for a in np.linspace(0, TAU, 12, endpoint=False)]
    body = VMobject(fill_color="#78716C", fill_opacity=1, stroke_color="#D6D3D1", stroke_width=3)
    body.set_points_smoothly(pts + [pts[0]])
    spec = VGroup(Dot(r * np.array([-0.3, 0.2, 0]), radius=0.04, color="#A8A29E"),
                  Dot(r * np.array([0.25, -0.15, 0]), radius=0.03, color="#A8A29E"))
    return VGroup(body, spec)


class Lever:
    """A first-class lever whose beam angle is driven by a ValueTracker (θ > 0: effort end goes down)."""

    def __init__(self, P, S, fh, s=1.0, font=26):
        self.P, self.S, self.fh, self.s, self.font = np.array(P, dtype=float), S, fh, s, font
        self.th = ValueTracker(0)
        self.lA, self.eA = LOAD_ARM * S, EFF_ARM * S
        self.half = 0.08 * s

    # geometry -------------------------------------------------------------
    def rot(self, v, th=None):
        return rotate_vector(v, -(self.th.get_value() if th is None else th))

    def end_L(self, th=None):
        return self.P + self.rot(LEFT * self.lA, th)

    def end_E(self, th=None):
        return self.P + self.rot(RIGHT * self.eA, th)

    def top_at(self, x_along, th=None):
        """point on the beam's top surface, x_along metres-in-units from the pivot (negative = load side)."""
        return self.P + self.rot(RIGHT * x_along + UP * self.half, th)

    # parts ----------------------------------------------------------------
    def build(self):
        P, s = self.P, self.s
        self.ground = Line(P + DOWN * (self.fh + self.half) + LEFT * (self.lA + 0.55),
                           P + DOWN * (self.fh + self.half) + RIGHT * (self.eA + 0.6), color=DIM, stroke_width=4)
        hatch = VGroup(*[Line(ORIGIN, DL * 0.16, color=DIM, stroke_width=2).shift(self.ground.point_from_proportion(u))
                         for u in np.linspace(0.02, 0.98, 22)])
        self.ground = VGroup(self.ground, hatch)
        self.fulcrum = Polygon(P + DOWN * self.half, P + DOWN * (self.fh + self.half) + LEFT * 0.42 * s,
                               P + DOWN * (self.fh + self.half) + RIGHT * 0.42 * s,
                               fill_color="#64748B", fill_opacity=1, stroke_color="#CBD5E1", stroke_width=3)
        L_ = self.lA + self.eA + 0.3 * s

        def mk_beam():
            b = Rectangle(width=L_, height=2 * self.half, fill_color="#B45309", fill_opacity=1, stroke_color="#FDE68A",
                          stroke_width=2)
            b.move_to(P + self.rot(RIGHT * (self.eA - self.lA) / 2)).rotate(-self.th.get_value())
            return b.set_z_index(3)
        self.beam = always_redraw(mk_beam)
        self.pin = Dot(P, radius=0.06 * s, color=WHITE).set_z_index(4)
        self.rock = rock(0.42 * s).set_z_index(4)
        self.rock.add_updater(lambda m: m.move_to(self.top_at(-self.lA + 0.1 * s) + UP * (m.height / 2 - 0.02)))
        self.rock.update()
        self.rock_lbl = lat(f"{F_LOAD} N", self.font - 2, color=INK, weight=BOLD)
        self.rock_lbl.add_updater(lambda m: m.next_to(self.rock, UP, buff=0.1))
        self.rock_lbl.update()
        self.hand = hand(0.95 * s).set_z_index(5)
        self.hand.add_updater(lambda m: m.move_to(self.top_at(self.eA - 0.12 * s) + UP * (m.height / 2 - 0.03)))
        self.hand.update()
        self.base = VGroup(self.ground, self.fulcrum)
        return self

    def effort_arrow(self, label="100 N", color=C_EFF):
        def mk():
            x = self.hand.get_right()[0] + 0.28 * self.s
            yb = self.top_at(self.eA - 0.12 * self.s)[1] + 0.25 * self.s
            return Arrow(np.array([x, yb + 1.0 * self.s, 0]), np.array([x, yb, 0]), buff=0, color=color,
                         stroke_width=9, max_tip_length_to_length_ratio=0.3).set_z_index(6)
        arr = always_redraw(mk)
        lbl = lat(label, self.font, color=color, weight=BOLD)
        lbl.add_updater(lambda m: m.next_to(arr, UP, buff=0.1))
        lbl.update()
        return arr, lbl

    def load_arrow(self):
        def mk():
            c = self.rock.get_center()
            return Arrow(c, c + DOWN * 1.2 * self.s, buff=0, color=C_LOAD, stroke_width=9,
                         max_tip_length_to_length_ratio=0.25).set_z_index(7)
        return always_redraw(mk)

    def normal_arrow(self, length=1.25):
        def mk():
            n = self.rot(UP)
            return Arrow(self.P + n * 0.05, self.P + n * length * self.s, buff=0, color=C_NORM, stroke_width=9,
                         max_tip_length_to_length_ratio=0.25).set_z_index(7)
        return always_redraw(mk)


def readout(name, color, fn, font):
    lbl = lat(name, font, color=DIM)
    num = DecimalNumber(0.40, num_decimal_places=2, font_size=font * 1.5, color=color)
    unit = lat("m", font, color=color)
    num.next_to(lbl, RIGHT, buff=0.18)
    unit.next_to(num, RIGHT, buff=0.08)
    g = VGroup(lbl, num, unit)
    g.fn = fn
    return g


def go_live(g):
    lbl, num, unit = g
    num.add_updater(lambda m: m.set_value(g.fn()))
    num.update()


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        if PORTRAIT:
            lv = Lever(np.array([-1.6, -0.2, 0]), 1.45, 0.8, s=0.9, font=24).build()
        else:
            lv = Lever(np.array([-2.2, -1.0, 0]), 1.9, 0.95, s=0.95, font=24).build()
        title = am("ይህ ሃይል ማን ይባላል?", L["title"] - 8, weight=BOLD).to_edge(UP, buff=1.4 if PORTRAIT else 0.6).set_x(L["cx"])
        arr, q = lv.effort_arrow(label="?", color=INK)
        q.scale(2.2)
        self.sfx("whoosh", -8)
        self.add(lv.beam)
        self.play(FadeIn(lv.base), FadeIn(lv.beam), FadeIn(lv.pin), FadeIn(lv.rock), FadeIn(lv.hand, shift=DOWN * 0.3),
                  FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.25 * f))
        self.add(arr, q)
        self.play(GrowArrow(arr), FadeIn(q, scale=0.5), run_time=c.t(0.15 * f))
        self.play(lv.th.animate.set_value(TH1), run_time=c.t(0.4 * f), rate_func=smooth)
        self.hook_lv = lv
        self.hook = VGroup(title, lv.base, lv.beam, lv.pin, lv.rock, lv.hand, arr, q)

    def beat_hook_words(self, c, f=1.0):
        words = VGroup(*[VGroup(lat(w + "?", 34, weight=BOLD)) for w in ("load", "effort", "friction", "normal")])
        chips = VGroup()
        for w in words:
            box = RoundedRectangle(corner_radius=0.15, width=w.width + 0.4, height=w.height + 0.3, stroke_color=DIM,
                                   stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
            chips.add(VGroup(box, w.move_to(box)))
        if PORTRAIT:
            chips.arrange_in_grid(2, 2, buff=0.25)
        else:
            chips.arrange(RIGHT, buff=0.35)
        chips.next_to(self.hook[0], DOWN, buff=0.35).set_x(L["cx"])
        for i, ch in enumerate(chips):
            c.until(c.onset(i, 0.08 + 0.18 * i) if i < 3 else c.onset(2, 0.6) + 0.5)
            self.sfx("pop", -12)
            self.play(FadeIn(ch, shift=UP * 0.25, scale=0.8), run_time=min(0.35, c.left(0.3)))
        self.play(Wiggle(chips), run_time=max(1 / 30, c.left(0.6)))
        self.hook.add(chips)

    # ------------------------------------------------------------------ trap
    def beat_trap(self, c):
        B = self.opts[1]
        w = self.phrase(B, "load")
        u = Underline(w, color=C_ACC, stroke_width=5, buff=0.04)
        q = lat("?", 34, color=C_ACC, weight=BOLD).move_to(B[0].get_right() + LEFT * 0.45)
        self.play(B[0].animate.set_stroke(C_ACC, width=5), w.animate.set_color(C_ACC), Create(u), run_time=c.t(0.15))
        self.play(Wiggle(w), run_time=c.t(0.25))
        c.until(c.onset(1, 0.6) - 0.1)
        self.play(FadeIn(q, scale=0.4), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.6), run_time=c.left(0.6))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("one lever, four forces", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the lever lab
    def build_lab(self):
        self.lv = Lever(M["P"], M["S"], M["fh"], font=M["font"]).build()
        f = M["font"] - 2
        self.rdE = readout("effort distance  dE =", C_EFF, lambda: EFF_ARM * np.sin(self.lv.th.get_value()), f)
        self.rdL = readout("load rise  hL =", C_LOAD, lambda: LOAD_ARM * np.sin(self.lv.th.get_value()), f)
        fit(VGroup(self.rdE, self.rdL).arrange(DOWN, aligned_edge=LEFT, buff=0.22), M["pw"]).move_to(M["read"])
        for g in (self.rdE, self.rdL):
            go_live(g)

    def dims(self):
        lv = self.lv
        y = M["P"][1] - lv.half - 0.32
        l = DoubleArrow([lv.P[0] - lv.lA, y, 0], [lv.P[0], y, 0], buff=0, color=DIM, stroke_width=3, tip_length=0.15)
        r = DoubleArrow([lv.P[0], y, 0], [lv.P[0] + lv.eA, y, 0], buff=0, color=DIM, stroke_width=3, tip_length=0.18)
        tl = lat("0.5 m", M["font"] - 4, color=INK).next_to(l, DOWN, buff=0.06)
        tr = lat("2 m", M["font"] - 2, color=INK).next_to(r, DOWN, buff=0.06).shift(RIGHT * 0.3)
        lbl = lat("fulcrum", M["font"] - 4, color=DIM).next_to(lv.fulcrum, DOWN, buff=0.14)
        return VGroup(l, r, tl, tr), lbl

    def beat_lever(self, c, quick=False):
        self.build_lab()
        lv = self.lv
        self.add(lv.beam)
        self.play(FadeIn(lv.base, shift=UP * 0.2), FadeIn(lv.beam), FadeIn(lv.pin), run_time=c.t(0.12 if quick else 0.14))
        dims, flbl = self.dims()
        if not quick:
            self.play(FadeIn(flbl), Indicate(lv.fulcrum, color=WHITE), run_time=c.t(0.08))
        self.play(FadeIn(lv.rock, shift=DOWN * 0.4), FadeIn(lv.rock_lbl), run_time=c.t(0.08 if quick else 0.1))
        if quick:
            return
        c.until(c.onset(1, 0.25) - 0.1)
        self.play(GrowFromCenter(dims[0]), FadeIn(dims[2]), run_time=c.t(0.12))
        c.until(c.onset(3, 0.7) - 0.1)
        self.play(GrowFromCenter(dims[1]), FadeIn(dims[3]), run_time=c.t(0.12))
        self.play(FadeIn(lv.hand, shift=DOWN * 0.3), run_time=c.left(0.5))
        self.dims_g = VGroup(dims, flbl)

    def beat_push(self, c, quick=False):
        if quick:   # TikTok: build the lever inside this cue
            self.beat_lever(c, quick=True)
        lv = self.lv
        if quick:
            self.play(FadeIn(lv.hand, shift=DOWN * 0.3), run_time=c.t(0.08))
        elif hasattr(self, "dims_g"):
            self.play(FadeOut(self.dims_g), run_time=c.t(0.06))
        self.eff_arr, self.eff_lbl = lv.effort_arrow()
        self.add(self.eff_arr)
        self.sfx("pop", -10)
        self.play(GrowArrow(self.eff_arr), FadeIn(self.eff_lbl), run_time=c.t(0.15))
        c.until(c.onset(2, 0.55) - 0.1)
        self.eff_name = lat("effort", M["font"] + 10, color=C_EFF, weight=BOLD)
        self.eff_name.add_updater(lambda m: m.next_to(self.eff_lbl, UP, buff=0.1))
        self.eff_name.update()
        self.sfx("ding", -10)
        self.play(FadeIn(self.eff_name, scale=1.4), run_time=c.t(0.12))
        self.play(Indicate(VGroup(self.eff_name, self.eff_lbl), color=C_EFF, scale_factor=1.2),
                  Indicate(lv.hand, color=C_EFF, scale_factor=1.05), run_time=c.left(0.6))

    def eq(self, *parts, colors=()):
        m = MathTex(*parts, font_size=M["eq"])
        for i, col in colors:
            m[i].set_color(col)
        return fit(m, M["pw"])

    def beat_workin(self, c):
        lv = self.lv
        for g in (self.rdE, self.rdL):
            g[1].set_value(0)
        self.play(FadeIn(self.rdE), FadeIn(self.rdL), run_time=c.t(0.08))
        start = lv.end_E(0)
        mark0 = DashedLine(start + LEFT * 0.35 + RIGHT * 0.9, start + RIGHT * 1.25, color=C_EFF, stroke_width=3, dash_length=0.08)
        self.add(mark0)
        self.play(lv.th.animate.set_value(TH1), run_time=c.t(0.4), rate_func=smooth)
        end = lv.end_E()
        bar = DoubleArrow([start[0] + 1.1, start[1], 0], [start[0] + 1.1, end[1], 0], buff=0, color=C_EFF, stroke_width=4,
                          tip_length=0.14, max_tip_length_to_length_ratio=0.4)
        bl = lat("0.4 m", M["font"] - 4, color=C_EFF, weight=BOLD).next_to(bar, RIGHT, buff=0.08)
        self.play(GrowFromCenter(bar), FadeIn(bl), run_time=c.t(0.08))
        e1 = self.eq(r"W_{\text{in}}", "=", r"\text{effort}", r"\times", r"d_E",
                     colors=((0, C_WORK), (2, C_EFF), (4, C_EFF)))
        e2 = self.eq("=", r"100\,\mathrm{N}", r"\times", r"0.4\,\mathrm{m}", "=", r"40\,\mathrm{J}",
                     colors=((1, C_EFF), (3, C_EFF), (5, C_WORK)))
        grp = VGroup(e1, e2).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(M["panel"]).align_to(UP * M["eqtop"], UP)
        c.until(c.onset(1, 0.45) - 0.1)
        self.play(Write(e1), run_time=c.t(0.12))
        self.play(Write(e2), run_time=c.left(0.5))
        self.sfx("ding", -12)
        box = SurroundingRectangle(e2[5], color=C_WORK, buff=0.08)
        self.play(Create(box), run_time=c.left(0.7))
        self.win = VGroup(e1, e2, box)
        self.ruler_E = VGroup(mark0, bar, bl)

    def beat_loadout(self, c):
        lv = self.lv
        self.ld_arr = lv.load_arrow()
        self.ld_name = lat("load", M["font"] + 10, color=C_LOAD, weight=BOLD)
        self.ld_name.next_to(lv.rock_lbl, UP, buff=0.08)
        self.add(self.ld_arr)
        self.sfx("pop", -10)
        self.play(GrowArrow(self.ld_arr), lv.rock_lbl.animate.set_color(C_LOAD), FadeIn(self.ld_name, scale=1.4),
                  run_time=c.t(0.15))
        c.until(c.onset(1, 0.4) - 0.1)
        # show the 0.1 m rise: replay the push slowly with the rock's start level marked
        y0 = lv.top_at(-lv.lA + 0.1 * lv.s, 0)[1]
        x0 = lv.end_L(0)[0] - 0.55
        lvl = DashedLine([x0 - 0.15, y0, 0], [x0 + 0.35, y0, 0], color=C_LOAD, stroke_width=3, dash_length=0.06)
        self.play(FadeIn(lvl), lv.th.animate.set_value(0), run_time=c.t(0.1))
        self.play(lv.th.animate.set_value(TH1), run_time=c.t(0.16), rate_func=smooth)
        y1 = lv.top_at(-lv.lA + 0.1 * lv.s)[1]
        rb = DoubleArrow([x0, y0 - 0.12, 0], [x0, y1 + 0.12, 0], buff=0, color=C_LOAD, stroke_width=3, tip_length=0.1,
                         max_tip_length_to_length_ratio=0.5)
        rl = lat("0.1 m", M["font"] - 6, color=C_LOAD, weight=BOLD).next_to(rb, LEFT, buff=0.06)
        self.play(FadeIn(rb), FadeIn(rl), run_time=c.t(0.06))
        e3a = self.eq(r"W_{\text{out}}", "=", r"\text{load}", r"\times", r"h_L",
                      colors=((0, C_WORK), (2, C_LOAD), (4, C_LOAD)))
        e3b = self.eq("=", r"400\,\mathrm{N}", r"\times", r"0.1\,\mathrm{m}", "=", r"40\,\mathrm{J}",
                      colors=((1, C_LOAD), (3, C_LOAD), (5, C_WORK)))
        e3 = VGroup(e3a, e3b).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        e3.next_to(self.win, DOWN, buff=0.4, aligned_edge=LEFT)
        c.until(c.onset(3, 0.7) - 0.1)
        self.play(Write(e3), run_time=c.left(0.5))
        self.play(Indicate(e3b[5], color=C_WORK), run_time=c.left(0.7))
        self.wout = e3
        self.ruler_L = VGroup(lvl, rb, rl)

    def heat_waves(self):
        P = self.lv.P
        waves = VGroup()
        for dx in (-0.3, 0.0, 0.3):
            w = FunctionGraph(lambda t: 0.06 * np.sin(t * 14), x_range=[0, 0.55], color=C_FRIC, stroke_width=4)
            w.rotate(PI / 2).move_to(P + RIGHT * dx + UP * 0.55)
            waves.add(w)
        return waves.set_z_index(8)

    def energy_bars(self):
        W = M["pw"] - 1.3
        f = M["font"] - 4
        row1 = VGroup(Rectangle(width=W, height=0.38, fill_color=C_WORK, fill_opacity=1, stroke_width=0))
        out_w = W * 36 / 40
        r_out = Rectangle(width=out_w, height=0.38, fill_color=C_LOAD, fill_opacity=1, stroke_width=0)
        r_heat = Rectangle(width=W - out_w, height=0.38, fill_color=C_FRIC, fill_opacity=1, stroke_width=0)
        row2 = VGroup(r_out, r_heat).arrange(RIGHT, buff=0)
        l1 = lat("W in", f, color=C_WORK, weight=BOLD)
        l2 = lat("W out", f, color=C_LOAD, weight=BOLD)
        t1 = lat("40 J", f, color=BG, weight=BOLD).move_to(row1)
        t2 = lat("36 J", f, color=BG, weight=BOLD).move_to(r_out)
        g1 = VGroup(l1, row1).arrange(RIGHT, buff=0.2)
        g2 = VGroup(l2, row2).arrange(RIGHT, buff=0.2)
        rows = VGroup(g1, g2).arrange(DOWN, aligned_edge=RIGHT, buff=0.3)
        t1.move_to(row1); t2.move_to(r_out)
        heat = lat("heat 4 J (example)", f - 2, color=C_FRIC, weight=BOLD).next_to(r_heat, DOWN, buff=0.12).align_to(row2, RIGHT)
        g = VGroup(rows, t1, t2, heat).move_to(M["panel"])
        return g, row1, r_out, r_heat, t1, t2, heat

    def beat_friction(self, c):
        lv = self.lv
        self.play(FadeOut(self.win), FadeOut(self.wout), FadeOut(self.ruler_E), FadeOut(self.ruler_L),
                  FadeOut(self.rdE), FadeOut(self.rdL), run_time=c.t(0.06))
        # friction torque at the pin opposes the rotation (beam turns clockwise → friction counter-clockwise)
        fr = Arc(radius=0.36, start_angle=-0.4 * PI, angle=1.3 * PI, arc_center=lv.P, color=C_FRIC, stroke_width=7)
        fr.add_tip(tip_length=0.18).set_z_index(9)
        name = lat("friction", M["font"] + 6, color=C_FRIC, weight=BOLD).next_to(lv.fulcrum, DOWN, buff=0.15)
        self.sfx("pop", -10)
        self.play(Create(fr), FadeIn(name), run_time=c.t(0.12))
        self.play(lv.th.animate.set_value(TH1 * 0.75), run_time=c.t(0.06), rate_func=there_and_back)
        c.until(c.onset(1, 0.4) - 0.1)
        waves = self.heat_waves()
        g, row1, r_out, r_heat, t1, t2, heat = self.energy_bars()
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.3) for w in waves], lag_ratio=0.3), run_time=c.t(0.12))
        self.play(FadeIn(g[0][0]), FadeIn(t1), run_time=c.t(0.08))
        self.play(FadeIn(g[0][1][0]), GrowFromEdge(r_out, LEFT), FadeIn(t2), run_time=c.t(0.08))
        self.play(GrowFromEdge(r_heat, LEFT), FadeIn(heat), waves.animate.shift(UP * 0.2).set_opacity(0.5), run_time=c.t(0.08))
        c.until(c.onset(3, 0.75) - 0.1)
        cross = lat("≠ input", M["font"] + 2, color=C_FRIC, weight=BOLD).next_to(name, RIGHT, buff=0.25)
        self.play(FadeIn(cross, shift=LEFT * 0.2), Indicate(heat, color=C_FRIC), run_time=c.left(0.6))
        self.fric_grp = VGroup(fr, name, waves, g, cross)

    def beat_normal(self, c):
        lv = self.lv
        self.play(self.fric_grp.animate.set_opacity(0.0), run_time=c.t(0.06))
        self.remove(self.fric_grp)
        n_arr = lv.normal_arrow()
        self.add(n_arr)
        n_dir = lv.rot(UP)
        t_dir = lv.rot(RIGHT)
        sq = VMobject(stroke_color=C_NORM, stroke_width=3).set_points_as_corners(
            [lv.P + t_dir * 0.22 + n_dir * 0.1, lv.P + t_dir * 0.22 + n_dir * 0.32, lv.P + n_dir * 0.32]).set_z_index(8)
        name = lat("normal  ⊥", M["font"] + 6, color=C_NORM, weight=BOLD).next_to(n_arr.get_end(), RIGHT, buff=0.15)
        self.sfx("pop", -10)
        self.play(GrowArrow(n_arr), run_time=c.t(0.12))
        self.play(Create(sq), FadeIn(name), run_time=c.t(0.1))
        c.until(c.onset(2, 0.55) - 0.1)
        ring = Circle(radius=0.22, color=C_NORM, stroke_width=4).move_to(lv.P).set_z_index(9)
        e = self.eq(r"d_{\text{fulcrum}}", "=", "0", r"\;\Rightarrow\;", r"W_N", "=", "0",
                    colors=((0, C_NORM), (4, C_NORM), (6, C_WORK))).move_to(M["panel"])
        self.play(Create(ring), run_time=c.t(0.08))
        self.play(lv.th.animate.set_value(0), run_time=c.t(0.1), rate_func=smooth)
        self.play(lv.th.animate.set_value(TH1), Write(e), run_time=c.t(0.12), rate_func=smooth)
        self.play(Flash(lv.P, color=C_NORM, line_length=0.25), run_time=c.left(0.6))

    def tip_body(self):
        f = 36 if PORTRAIT else 40
        return [MathTex(r"\text{effort}", r"\;\rightarrow\;", r"\text{input work}", font_size=f),
                MathTex(r"\text{load}", r"\;\rightarrow\;", r"\text{output work}", font_size=f)]


VERDICT = {"A": False, "B": False, "C": True, "D": False}


def color_tip(body):
    body[0][0].set_color(C_EFF); body[0][2].set_color(C_WORK)
    body[1][0].set_color(C_LOAD); body[1][2].set_color(C_WORK)
    return body


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_words(c)
        with self.cue("intro") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("input work",))
        self.q_hl.set_color(C_WORK)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(c.onset(1, 0.2))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_WORK, scale_factor=1.25), run_time=c.left(0.7))
        for i, cid in enumerate(("optA", "optB", "optC", "optD")):
            with self.cue(cid) as c:
                self.beat_read_option(c, i)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("lever") as c:
            self.beat_lever(c)
        with self.cue("push") as c:
            self.beat_push(c)
        with self.cue("workin") as c:
            self.beat_workin(c)
        with self.cue("loadout") as c:
            self.beat_loadout(c)
        with self.cue("friction") as c:
            self.beat_friction(c)
        with self.cue("normal") as c:
            self.beat_normal(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            cols = {0: C_FRIC, 1: C_LOAD, 3: C_NORM}
            for k, i in enumerate((0, 1, 3)):
                c.until(c.onset(2 * k, 0.1 + 0.25 * k))
                self.play(Indicate(marks[i], color=C_BAD, scale_factor=1.4), self.opts[i][2].animate.set_color(cols[i]), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", color_tip(self.tip_body()))
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ጥያቄ 2")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.45)
            self.beat_hook_words(c, f=0.5)
        self.build_question(Q, highlight=("input work",))
        self.q_hl.set_color(C_WORK)
        with self.cue("tt_q") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            self.play(Indicate(self.q_hl, color=C_WORK, scale_factor=1.25), run_time=c.t(0.08))
            k = len(c.onsets)
            for i, row in enumerate(self.opts):
                st = c.onsets[k - 4 + i] if k >= 6 else c.dur * (0.55 + 0.1 * i)
                c.until(st - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("push") as c:
            self.clear(0.3)
            self.beat_push(c, quick=True)
        with self.cue("workin") as c:
            self.beat_workin(c)
        with self.cue("tt_others") as c:
            lv = self.lv
            self.play(FadeOut(self.win), FadeOut(self.ruler_E), FadeOut(self.rdE), FadeOut(self.rdL), run_time=c.t(0.05))
            ld = lv.load_arrow()
            ldn = lat("load", M["font"] + 10, color=C_LOAD, weight=BOLD).next_to(lv.rock_lbl, UP, buff=0.08)
            self.add(ld)
            self.play(GrowArrow(ld), lv.rock_lbl.animate.set_color(C_LOAD), FadeIn(ldn, scale=1.4), run_time=c.t(0.12))
            c.until(c.onset(1, 0.35) - 0.1)
            fr = Arc(radius=0.36, start_angle=-0.4 * PI, angle=1.3 * PI, arc_center=lv.P, color=C_FRIC, stroke_width=7)
            fr.add_tip(tip_length=0.18).set_z_index(9)
            frn = lat("friction", M["font"] + 6, color=C_FRIC, weight=BOLD).next_to(lv.fulcrum, DOWN, buff=0.15)
            waves = self.heat_waves()
            self.play(Create(fr), FadeIn(frn), FadeIn(waves, shift=UP * 0.2), run_time=c.t(0.15))
            c.until(c.onset(2, 0.62) - 0.1)
            n_arr = lv.normal_arrow()
            nn = lat("normal  ⊥", M["font"] + 6, color=C_NORM, weight=BOLD)
            self.add(n_arr)
            self.play(FadeOut(waves), GrowArrow(n_arr), run_time=c.t(0.12))
            nn.next_to(n_arr.get_end(), RIGHT, buff=0.15)
            self.play(FadeIn(nn), run_time=c.left(0.5))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT)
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
