"""2017 E.C. Chemistry · Question 1 — soda-lime glass (silica + sodium carbonate + limestone, heated).

Demo numbers (typical values, said on screen as "≈ typical"):
    furnace ≈ 1500 °C;  Na2CO3 + SiO2 → Na2SiO3 + CO2↑ ;  CaCO3 + SiO2 → CaSiO3 + CO2↑
    typical mass %:  soda-lime  SiO2 72 · Na2O 14 · CaO 10 · other 4
                     borosilicate (Pyrex)  SiO2 81 · B2O3 13 · Na2O 4 · Al2O3 2
                     quartz (fused silica)  SiO2 100
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea (picture, formulas, bars)
C_SI = "#FBBF24"      # silica / sand — gold
C_NA = "#38BDF8"      # soda (Na2CO3, Na2O) — blue
C_CA = "#A3E635"      # lime (CaCO3, CaO) — lime green
C_BO = "#FB923C"      # boron oxide B2O3 — orange
C_CO2 = "#94A3B8"     # CO2 gas — grey
C_HOT = "#F97316"     # molten glass
C_GLASS = "#7DD3FC"   # cooled glass
C_OTHER = "#475569"

if PORTRAIT:
    G = dict(fur=np.array([-0.9, 1.05, 0]), fs=0.82, jar_y=4.35, jar_xs=(-2.45, -0.3, 1.85), js=0.82,
             read=np.array([1.75, 1.15, 0]), read_vertical=True,
             pane=np.array([-1.55, -1.45, 0]), bottle=np.array([0.95, -1.45, 0]), ps=0.78,
             eq_y=(4.6, 3.7), eq_font=30, name_y=4.25, name_font=60,
             bar_w=4.7, bar_h=0.5, bar_font=19, bars_c=np.array([-0.3, 1.0, 0]))
else:
    G = dict(fur=np.array([-3.4, -0.45, 0]), fs=0.9, jar_y=2.75, jar_xs=(-5.6, -3.4, -1.2), js=0.9,
             read=np.array([-3.4, -2.15, 0]), read_vertical=False,
             pane=np.array([1.4, -0.55, 0]), bottle=np.array([3.6, -0.55, 0]), ps=1.0,
             eq_y=(2.9, 1.95), eq_font=44, name_y=2.45, name_font=80,
             bar_w=7.4, bar_h=0.55, bar_font=26, bars_c=np.array([0.0, 0.25, 0]))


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


# ------------------------------------------------------------------ drawings
def jar(formula, color, name, s=1.0):
    body = RoundedRectangle(corner_radius=0.18, width=1.25, height=1.35, stroke_color=INK, stroke_width=3,
                            fill_color="#1B2130", fill_opacity=1)
    fill = Rectangle(width=1.13, height=0.95, stroke_width=0, fill_color=color, fill_opacity=0.85)
    fill.align_to(body, DOWN).shift(UP * 0.07)
    rng = np.random.default_rng(len(formula))
    grains = VGroup(*[Dot(fill.get_center() + np.array([rng.uniform(-0.48, 0.48), rng.uniform(-0.4, 0.4), 0]),
                          radius=0.03, color=BG, fill_opacity=0.35) for _ in range(14)])
    lid = RoundedRectangle(corner_radius=0.06, width=0.95, height=0.18, stroke_width=0, fill_color=DIM,
                           fill_opacity=1).next_to(body, UP, buff=0.0)
    f = chem(formula, color, 38).next_to(body, DOWN, buff=0.16)
    n = lat(name, 22, color=DIM).next_to(f, DOWN, buff=0.1)
    g = VGroup(VGroup(body, fill, grains, lid), f, n).scale(s)
    g.vessel, g.fill, g.formula, g.label, g.color = g[0], fill, f, n, color
    return g


def flame(h=0.5, color="#FDBA74"):
    pts = [(-0.5, 0), (-0.42, 0.45), (0, 1.0), (0.42, 0.45), (0.5, 0), (0, -0.22), (-0.5, 0)]
    f = VMobject(fill_color=color, fill_opacity=1, stroke_width=0)
    f.set_points_smoothly([np.array([x, y, 0]) for x, y in pts])
    return f.scale_to_fit_height(h)


def furnace(s=1.0):
    body = RoundedRectangle(corner_radius=0.2, width=3.2, height=2.4, fill_color="#44403C", fill_opacity=1,
                            stroke_color="#1C1917", stroke_width=4)
    bricks = VGroup()
    for k, y in enumerate((-0.6, 0.0, 0.6)):
        bricks.add(Line(LEFT * 1.6 + UP * y, RIGHT * 1.6 + UP * y, color="#292524", stroke_width=2))
    for k, y0 in enumerate((-1.2, -0.6, 0.0, 0.6)):
        for x in ((-1.0, 0.0, 1.0) if k % 2 else (-0.5, 0.5)):
            bricks.add(Line(np.array([x, y0, 0]), np.array([x, y0 + 0.6, 0]), color="#292524", stroke_width=2))
    chamber = RoundedRectangle(corner_radius=0.15, width=2.3, height=1.15, fill_color="#1C1917", fill_opacity=1,
                               stroke_color="#78716C", stroke_width=3).move_to(UP * 0.35)
    firebox = RoundedRectangle(corner_radius=0.1, width=2.3, height=0.55, fill_color="#0C0A09", fill_opacity=1,
                               stroke_width=0).move_to(DOWN * 0.72)
    flames = VGroup(*[flame(0.42 + 0.08 * (i % 2), ("#F97316", "#FACC15")[i % 2]).move_to(np.array([x, -0.74, 0]))
                      for i, x in enumerate(np.linspace(-0.85, 0.85, 5))])
    funnel = Polygon([-0.55, 1.2, 0], [0.55, 1.2, 0], [0.95, 1.62, 0], [-0.95, 1.62, 0], fill_color="#57534E",
                     fill_opacity=1, stroke_color="#1C1917", stroke_width=4)
    chimney = Rectangle(width=0.42, height=0.5, fill_color="#57534E", fill_opacity=1, stroke_color="#1C1917",
                        stroke_width=4).move_to(np.array([1.3, 1.45, 0]))
    spout = Polygon([1.6, 0.05, 0], [1.95, -0.05, 0], [1.95, -0.2, 0], [1.6, -0.2, 0], fill_color="#57534E",
                    fill_opacity=1, stroke_color="#1C1917", stroke_width=3)
    pool = Rectangle(width=2.1, height=0.55, stroke_width=0, fill_color=C_HOT, fill_opacity=1)
    pool.align_to(chamber, DOWN).shift(UP * 0.08)
    g = VGroup(chimney, funnel, spout, body, bricks, chamber, firebox).scale(s)
    flames.scale(s, about_point=ORIGIN)
    pool.scale(s, about_point=ORIGIN)
    return g, flames, pool


def window_pane(s=1.0):
    glass = Rectangle(width=1.7, height=1.5, stroke_width=0, fill_color=C_GLASS, fill_opacity=0.35)
    frame = Rectangle(width=1.7, height=1.5, stroke_color="#B45309", stroke_width=9)
    bars = VGroup(Line(glass.get_top(), glass.get_bottom(), color="#B45309", stroke_width=6),
                  Line(glass.get_left(), glass.get_right(), color="#B45309", stroke_width=6))
    glints = VGroup(Line(LEFT * 0.7 + UP * 0.15, LEFT * 0.4 + UP * 0.6, color=WHITE, stroke_width=4, stroke_opacity=0.7),
                    Line(RIGHT * 0.2 + DOWN * 0.6, RIGHT * 0.55 + DOWN * 0.1, color=WHITE, stroke_width=4, stroke_opacity=0.7))
    g = VGroup(glass, glints, bars, frame).scale(s)
    g.glass = glass
    return g


def bottle(s=1.0):
    pts = [(-0.42, -0.75), (0.42, -0.75), (0.42, 0.22), (0.14, 0.5), (0.14, 0.82), (-0.14, 0.82), (-0.14, 0.5), (-0.42, 0.22)]
    b = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=C_GLASS, fill_opacity=0.35, stroke_color=C_GLASS,
                stroke_width=4).round_corners(0.08)
    glint = Line(np.array([-0.25, -0.5, 0]), np.array([-0.25, 0.1, 0]), color=WHITE, stroke_width=4, stroke_opacity=0.7)
    g = VGroup(b, glint).scale(s)
    g.glass = b
    return g


def flask(s=1.0):
    pts = [(-0.5, -0.6), (0.5, -0.6), (0.14, 0.15), (0.14, 0.6), (-0.14, 0.6), (-0.14, 0.15)]
    f = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=C_GLASS, fill_opacity=0.3, stroke_color=C_GLASS,
                stroke_width=4).round_corners(0.06)
    liquid = Polygon([-0.4, -0.52, 0], [0.4, -0.52, 0], [0.24, -0.22, 0], [-0.24, -0.22, 0], fill_color=C_BO,
                     fill_opacity=0.8, stroke_width=0)
    return VGroup(f, liquid).scale(s)


def tube(s=1.0):
    t = RoundedRectangle(corner_radius=0.14, width=0.32, height=1.2, fill_color="#E0F2FE", fill_opacity=0.35,
                         stroke_color="#E0F2FE", stroke_width=4)
    glow = t.copy().set_stroke("#E0F2FE", 14, opacity=0.18)
    return VGroup(glow, t).scale(s)


GLASSES = {
    "soda": ("Soda-lime", [("SiO_2", 72, C_SI), ("Na_2O", 14, C_NA), ("CaO", 10, C_CA), ("", 4, C_OTHER)], window_pane),
    "boro": ("Borosilicate", [("SiO_2", 81, C_SI), ("B_2O_3", 13, C_BO), ("", 4, C_NA), ("", 2, C_OTHER)], flask),
    "quartz": ("Quartz", [("SiO_2", 100, C_SI)], tube),
}


def comp_bar(key):
    title, parts, icon_fn = GLASSES[key]
    W, H = G["bar_w"], G["bar_h"]
    segs, labels, x = VGroup(), VGroup(), -W / 2
    for tex, pct, col in parts:
        w = W * pct / 100
        seg = Rectangle(width=w, height=H, stroke_color=BG, stroke_width=2, fill_color=col, fill_opacity=1)
        seg.move_to(np.array([x + w / 2, 0, 0]))
        segs.add(seg)
        if tex:
            lab = chem(tex, BG, G["bar_font"])
            if lab.width + 0.08 < w:
                labels.add(lab.move_to(seg))
        x += w
    frame = Rectangle(width=W, height=H, stroke_color=INK, stroke_width=2)
    head = lat(title, G["bar_font"] + 6, color=INK, weight=BOLD).next_to(frame, UP, buff=0.12, aligned_edge=LEFT)
    icon = icon_fn(1.0)
    icon.scale_to_fit_height(H * 1.9).next_to(frame, RIGHT, buff=0.3)
    g = VGroup(head, frame, segs, labels, icon)
    g.head, g.frame, g.segs, g.labels, g.icon = head, frame, segs, labels, icon
    return g


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ question card helpers
    def build_q(self):
        self.build_question(Q, highlight=())
        self.stem_words = {}
        for w, col in (("silica", C_SI), ("sodium", C_NA), ("carbonate", C_NA), ("limestone", C_CA)):
            for line in self.q_stem:
                g = find_word(line, w)
                if g is not None:
                    g.set_color(col)
                    self.stem_words[w] = g
                    break

    def opt_times(self, c, n=4, start=0.02, span=0.92):
        return [at(c, start + span * i / n, win=0.9) for i in range(n)]

    def show_options(self, c, start=0.02, span=0.92):
        for i, (row, t) in enumerate(zip(self.opts, self.opt_times(c, 4, start, span))):
            c.until(t - 0.05)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), Indicate(row[1], color=C_ACC, scale_factor=1.3),
                      run_time=min(0.4, c.dur * span / 4 * 0.8))
        self.wait(max(0, c.left(0.2)))

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        fs = 46 if PORTRAIT else 56
        recipe = MathTex(r"\mathrm{SiO_2}", "+", r"\mathrm{Na_2CO_3}", "+", r"\mathrm{CaCO_3}", font_size=fs)
        for i, col in ((0, C_SI), (2, C_NA), (4, C_CA)):
            recipe[i].set_color(col)
        fit(recipe)
        title = am("የትኛው መስታወት?", L["title"] - 4, weight=BOLD).to_edge(UP, buff=1.4 if PORTRAIT else 0.6).set_x(L["cx"])
        recipe.next_to(title, DOWN, buff=0.6).set_x(L["cx"])
        fl = VGroup(flame(0.55, C_HOT), flame(0.4, C_ACC).shift(DOWN * 0.05))
        arr = Arrow(UP * 0.6, DOWN * 0.6, color=C_HOT, stroke_width=8, buff=0)
        mid = VGroup(arr, fl.next_to(arr, RIGHT, buff=0.2)).next_to(recipe, DOWN, buff=0.35).set_x(L["cx"])
        pane = window_pane(1.15).next_to(mid, DOWN, buff=0.35).set_x(L["cx"])
        pane.glass.set_fill(C_HOT, opacity=0.9)
        qm = lat("?", 80, color=C_ACC, weight=BOLD).move_to(pane)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.1))
        self.play(LaggedStart(*[FadeIn(recipe[i], shift=DOWN * 0.3) for i in range(5)], lag_ratio=0.3), run_time=c.t(0.3))
        self.play(GrowArrow(arr), FadeIn(fl, scale=0.5), run_time=c.t(0.12))
        self.play(FadeIn(pane, scale=0.8), run_time=c.t(0.12))
        self.play(pane.glass.animate.set_fill(C_GLASS, opacity=0.35), FadeIn(qm, scale=0.4), run_time=c.t(0.16))
        self.play(Wiggle(qm), run_time=c.left(0.7))
        self.hook = VGroup(title, recipe, mid, pane, qm)

    # ------------------------------------------------------------------ trap
    def beat_trap(self, c):
        D = self.opts[3]
        w1 = self.stem_words.get("silica", self.q_stem)
        u1 = Underline(w1, color=C_SI, stroke_width=5, buff=0.04)
        q = lat("?", 36, color=C_ACC, weight=BOLD).move_to(D[0].get_right() + LEFT * 0.45)
        eq = MathTex(r"\mathrm{SiO_2}", r"\overset{?}{=}", r"\text{quartz}", font_size=44 if PORTRAIT else 50)
        eq[0].set_color(C_SI); eq[1].set_color(C_ACC)
        eq.next_to(self.opts, DOWN, buff=0.35).set_x(L["cx"])
        self.play(Create(u1), Indicate(w1, color=C_SI, scale_factor=1.2), run_time=c.t(0.18))
        self.play(D[0].animate.set_stroke(C_ACC, width=5), Write(eq), run_time=c.t(0.22))
        self.play(FadeIn(q, scale=0.4), run_time=c.t(0.08))
        c.until(at(c, 0.82) - 0.1)
        self.play(Wiggle(q), Wiggle(eq[1]), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("let's make glass", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the glass works
    def build_lab(self):
        self.jars = VGroup(jar("SiO_2", C_SI, "silica · sand", G["js"]),
                           jar("Na_2CO_3", C_NA, "soda", G["js"]),
                           jar("CaCO_3", C_CA, "limestone", G["js"]))
        for j, x in zip(self.jars, G["jar_xs"]):
            j.shift(np.array([x, G["jar_y"], 0]) - j.vessel.get_center())
        self.fur, self.flames, self.pool = furnace(G["fs"])
        for m in (self.fur, self.flames, self.pool):
            m.shift(G["fur"])
        self.chamber = self.fur[5]
        self.temp = ValueTracker(25)
        lbl = lat("T =", 30, color=DIM)
        num = DecimalNumber(1500, num_decimal_places=0, group_with_commas=False, font_size=46, color=C_HOT)
        unit = MathTex(r"^\circ\mathrm{C}", font_size=42, color=C_HOT)
        therm = VGroup(RoundedRectangle(corner_radius=0.08, width=0.16, height=0.7, stroke_color=INK, stroke_width=2),
                       Circle(radius=0.13, stroke_color=INK, stroke_width=2, fill_color=C_HOT, fill_opacity=1))
        therm[1].next_to(therm[0], DOWN, buff=-0.06)
        if G["read_vertical"]:
            row = VGroup(num, unit).arrange(RIGHT, buff=0.06, aligned_edge=UP)
            self.readout = VGroup(therm, lbl, row).arrange(DOWN, buff=0.15).move_to(G["read"])
            num.add_updater(lambda m: m.set_value(self.temp.get_value()))
        else:
            self.readout = VGroup(therm, lbl, num, unit).arrange(RIGHT, buff=0.15).move_to(G["read"])
            num.add_updater(lambda m: m.set_value(self.temp.get_value()).next_to(lbl, RIGHT, buff=0.15))
            unit.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.06).align_to(num, UP))
        self.temp_num = num
        num.update()
        self.chamber.add_updater(lambda m: m.set_fill(interpolate_color(ManimColor("#1C1917"), ManimColor("#7C2D12"),
                                                                        min(1, self.temp.get_value() / 1500)), 1))

    def beat_jars(self, c):
        self.build_lab()
        ts = [at(c, f) for f in (0.0, 0.33, 0.66)]
        self.play(FadeIn(self.fur, shift=UP * 0.2), FadeIn(self.readout), run_time=min(0.6, c.t(0.08)))
        for j, t in zip(self.jars, ts):
            c.until(t)
            self.sfx("pop", -12)
            self.play(FadeIn(j.vessel, shift=DOWN * 0.3), Write(j.formula), FadeIn(j.label), run_time=min(0.8, c.t(0.12)))
            self.play(Indicate(j.formula, color=j.color, scale_factor=1.2), run_time=min(0.7, c.t(0.1)))
        self.wait(max(0, c.left(0.2)))

    def beat_furnace(self, c, quick=False):
        rt = c.t(0.3 if quick else 0.36)
        self.grains = VGroup()
        # all three jars pour at once (one shared clock), staggered slightly
        mouths = [j.vessel.get_top() for j in self.jars]
        rng = np.random.default_rng(3)
        ch = self.chamber
        anims_tilt, anims_back, flights, fills = [], [], [], []
        for j, mouth in zip(self.jars, mouths):
            side = 1 if j.vessel.get_x() < ch.get_x() - 0.3 else (-1 if j.vessel.get_x() > ch.get_x() + 0.3 else 0)
            tilt = -side * 45 * DEGREES
            if side:
                anims_tilt.append(Rotate(j.vessel, tilt, about_point=j.vessel.get_center()))
                anims_back.append(Rotate(j.vessel, -tilt, about_point=j.vessel.get_center()))
            else:
                anims_tilt.append(j.vessel.animate.shift(UP * 0.12))
                anims_back.append(j.vessel.animate.shift(DOWN * 0.12))
            for _ in range(9):
                g = Dot(mouth, radius=0.055, color=j.color).set_z_index(4)
                t = ch.get_bottom() + UP * rng.uniform(0.12, 0.45) * G["fs"] + RIGHT * rng.uniform(-0.95, 0.95) * G["fs"]
                self.grains.add(g)
                flights.append(MoveAlongPath(g, ArcBetweenPoints(mouth, t, angle=-0.7 * side if side else 0.01)))
            fills.append(j.fill.animate.stretch(0.12, 1, about_edge=DOWN))
        self.add(self.grains)
        self.play(*anims_tilt, run_time=rt * 0.22)
        self.play(LaggedStart(*flights, lag_ratio=0.03), *fills, run_time=rt * 0.6)
        self.play(*anims_back, run_time=rt * 0.18)
        # heat: flames + live temperature + glowing chamber, grains melt into one pool
        pool_final = self.pool.copy()
        self.pool.stretch(0.04, 1, about_edge=DOWN).set_fill(opacity=0)
        self.add(self.pool)
        self.sfx("whoosh", -12)
        heat = c.t(0.28 if quick else 0.3)
        gone = VGroup(*[VGroup(j.vessel, j.label) for j in self.jars], self.jars[0].formula) if quick else self.jars
        self.play(FadeOut(gone), FadeIn(self.flames, shift=UP * 0.15),
                  self.temp.animate.set_value(1500), run_time=heat * 0.6, rate_func=smooth)
        self.play(FadeOut(self.grains, scale=0.3), Transform(self.pool, pool_final), run_time=heat * 0.4)
        self.temp_num.clear_updaters()
        if quick:
            return
        # CO2 escapes from the chimney
        c.until(at(c, 0.6) - 0.1)
        top = self.fur[0].get_top()
        bubbles = VGroup()
        for k in range(4):
            b = VGroup(Circle(radius=0.32, stroke_color=C_CO2, stroke_width=3, fill_color=C_CO2, fill_opacity=0.15),
                       chem("CO_2", C_CO2, 26))
            b[1].move_to(b[0])
            b.move_to(top).scale(0.6)
            bubbles.add(b)
        paths = [Line(top, top + np.array([0.5 * (k - 1.5) + (0.6 if PORTRAIT else 0.2), 1.3 + 0.35 * (k % 2), 0]))
                 for k in range(4)]
        self.add(bubbles)
        self.play(LaggedStart(*[AnimationGroup(MoveAlongPath(b, p), b.animate.scale(1.6)) for b, p in zip(bubbles, paths)],
                              lag_ratio=0.25), run_time=c.left(0.6))
        self.play(FadeOut(bubbles, shift=UP * 0.3), run_time=c.left(0.8))

    def beat_react(self, c):
        def eq(m, col):
            e = MathTex(r"\mathrm{" + m + "CO_3}", "+", r"\mathrm{SiO_2}", r"\xrightarrow{\;\Delta\;}",
                        r"\mathrm{" + m + "SiO_3}", "+", r"\mathrm{CO_2}\!\uparrow", font_size=G["eq_font"])
            e[0].set_color(col); e[2].set_color(C_SI); e[4].set_color(col); e[6].set_color(C_CO2)
            return fit(e)
        e1, e2 = eq("Na_2", C_NA), eq("Ca", C_CA)
        e1.move_to(UP * G["eq_y"][0] + RIGHT * L["cx"])
        e2.move_to(UP * G["eq_y"][1] + RIGHT * L["cx"])
        self.play(Write(e1), run_time=c.t(0.3))
        c.until(at(c, 0.5) - 0.1)
        self.play(Write(e2), run_time=c.t(0.3))
        self.play(Indicate(e1[4], color=C_NA), Indicate(e2[4], color=C_CA), run_time=c.left(0.7))
        self.eqs = VGroup(e1, e2)

    def beat_pane(self, c, quick=False):
        sp = self.fur[2].get_right() + DOWN * 0.08 * G["fs"]
        pane = window_pane(G["ps"]).move_to(G["pane"])
        bot = bottle(G["ps"] * 1.05).move_to(G["bottle"])
        for p in (pane, bot):
            p.glass.set_fill(C_HOT, opacity=0.95)
        if PORTRAIT:
            stream = CubicBezier(sp, sp + RIGHT * 0.5, pane.get_top() + UP * 1.0 + RIGHT * 1.0, pane.get_top())
        else:
            stream = CubicBezier(sp, sp + RIGHT * 1.2, pane.get_left() + LEFT * 1.0 + UP * 0.4, pane.get_left())
        stream.set_stroke(C_HOT, 9)
        self.play(Create(stream), run_time=c.t(0.18))
        self.play(FadeIn(pane, scale=0.6), FadeIn(bot, scale=0.6), run_time=c.t(0.14))
        self.play(FadeOut(stream), pane.glass.animate.set_fill(C_GLASS, opacity=0.35),
                  bot.glass.animate.set_fill(C_GLASS, opacity=0.35), run_time=c.t(0.3))
        self.sfx("ding", -12)
        self.play(Indicate(pane, color=WHITE, scale_factor=1.08), Indicate(bot, color=WHITE, scale_factor=1.08),
                  run_time=c.left(0.6))
        self.products = VGroup(pane, bot)

    def beat_name(self, c, srcs):
        """srcs = (soda source mobject, lime source mobject): 'Soda' and 'lime' fly out of them."""
        f = G["name_font"]
        soda = lat("Soda", f, color=C_NA, weight=BOLD)
        dash = lat("-", f, color=INK, weight=BOLD)
        lime = lat("lime", f, color=C_CA, weight=BOLD)
        glass = lat("glass", f, color=INK, weight=BOLD)
        name = VGroup(soda, dash, lime, glass).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
        glass.shift(RIGHT * 0.15)
        fit(name)
        name.move_to(UP * G["name_y"] + RIGHT * L["cx"])
        old = getattr(self, "eqs", VGroup())
        if len(old):
            self.play(old.animate.set_opacity(0.3), run_time=c.t(0.06))
        c.until(at(c, 0.25) - 0.1)
        self.play(TransformFromCopy(srcs[0], soda), run_time=c.t(0.16))
        c.until(at(c, 0.5) - 0.1)
        self.play(TransformFromCopy(srcs[1], lime), run_time=c.t(0.16))
        c.until(at(c, 0.72) - 0.1)
        self.sfx("sparkle", -8)
        self.play(FadeIn(dash), FadeIn(glass, shift=LEFT * 0.2), *([FadeOut(old)] if len(old) else []),
                  run_time=c.t(0.1))
        box = SurroundingRectangle(name, color=C_ACC, buff=0.18, corner_radius=0.12)
        self.play(Create(box), Indicate(self.products, color=WHITE, scale_factor=1.05), run_time=c.left(0.7))
        self.name_grp = VGroup(name, box)

    # ------------------------------------------------------------------ other glasses: composition bars
    def build_bars(self):
        self.bars = VGroup(*[comp_bar(k) for k in ("soda", "boro", "quartz")])
        self.bars.arrange(DOWN, buff=0.45 if PORTRAIT else 0.4, aligned_edge=LEFT)
        note = lat("≈ typical composition (mass %)", 20, color=DIM)
        grp = VGroup(note, self.bars).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(G["bars_c"])
        if not PORTRAIT:
            grp.set_x(-0.4)
        self.bars_note = note

    def grow_bar(self, b, rt):
        self.play(FadeIn(b.head), Create(b.frame), run_time=rt * 0.2)
        self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in b.segs], lag_ratio=0.5), run_time=rt * 0.5)
        self.play(FadeIn(b.labels), FadeIn(b.icon, scale=0.6), run_time=rt * 0.3)

    def beat_boro(self, c, quick=False):
        self.build_bars()
        sl, bo = self.bars[0], self.bars[1]
        self.play(FadeIn(self.bars_note), FadeIn(sl), run_time=c.t(0.1))
        self.grow_bar(bo, c.t(0.28))
        b2 = bo.segs[1]
        ring = SurroundingRectangle(b2, color=C_BO, buff=0.06, stroke_width=5)
        self.sfx("ding", -12)
        self.play(Create(ring), Indicate(bo.labels[1] if len(bo.labels) > 1 else b2, color=WHITE), run_time=c.t(0.12))
        if quick:
            pyrex = lat("= Pyrex", G["bar_font"] + 6, color=C_BO, weight=BOLD).next_to(bo.head, RIGHT, buff=0.2)
            self.play(FadeIn(pyrex, shift=LEFT * 0.2), run_time=c.t(0.1))
            self.ring, self.pyrex = ring, pyrex
            return
        c.until(at(c, 0.5) - 0.1)
        pyrex = lat("= Pyrex", G["bar_font"] + 6, color=C_BO, weight=BOLD).next_to(bo.head, RIGHT, buff=0.2)
        self.play(FadeIn(pyrex, shift=LEFT * 0.2), run_time=c.t(0.15))
        self.play(Circumscribe(VGroup(bo.head, pyrex), color=C_BO), run_time=c.left(0.7))
        self.ring, self.pyrex = ring, pyrex

    def beat_quartz(self, c, rt=None):
        q = self.bars[2]
        self.grow_bar(q, rt or c.t(0.35))
        only = MathTex(r"100\%\ \mathrm{SiO_2}", font_size=G["bar_font"] + 10, color=C_SI)
        only.move_to(q.frame).set_z_index(3)
        bg = BackgroundRectangle(only, color=C_SI, fill_opacity=1, buff=0.05)
        only.set_color(BG)
        q.labels.set_opacity(0)
        self.play(FadeIn(bg), FadeIn(only), run_time=(rt or c.t(0.35)) * 0.3)
        sl = self.bars[0]
        if rt is None:
            c.until(at(c, 0.55) - 0.1)
        # "no soda, no lime": the soda & lime slices are missing from quartz
        ghost = VGroup(*[s.copy() for s in sl.segs[1:3]])
        self.play(ghost.animate.move_to(q.frame.get_right() + RIGHT * 0.0 + UP * 0.0).set_opacity(0.0),
                  Indicate(sl.segs[1:3], color=WHITE), run_time=c.left(0.5) if rt is None else rt * 0.3)
        self.remove(ghost)
        if rt is None:
            self.play(Circumscribe(q.frame, color=C_SI), run_time=c.left(0.7))

    # ------------------------------------------------------------------ key card
    def key_body(self):
        f = 36 if PORTRAIT else 40
        SI, NA, CA, BO = (r"\mathrm{SiO_2}", C_SI), (r"\mathrm{Na_2CO_3}", C_NA), (r"\mathrm{CaCO_3}", C_CA), (r"\mathrm{B_2O_3}", C_BO)
        P = ("+", INK)
        rows = [([SI, P, NA, P, CA], ("soda-lime", C_ACC)),
                ([SI, P, BO], ("borosilicate (Pyrex)", INK)),
                ([SI, (r"\ \text{only}", INK)], ("quartz", INK))]
        out = []
        for left, (right, rc) in rows:
            lhs = ctex(left, f)
            rhs = ctex([(r"\rightarrow", INK), (r"\text{" + right + "}", rc)], f)
            out.append(VGroup(lhs, rhs).arrange(DOWN if PORTRAIT else RIGHT, buff=0.1 if PORTRAIT else 0.25))
        return out

    def beat_key(self, c):
        g = self.card("ቁልፍ ሃሳብ", self.key_body())
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for i, b in enumerate(content[1:]):
            c.until(at(c, (0.2, 0.5, 0.78)[i]) - 0.1)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=min(0.6, c.left(0.5)))
        self.wait(max(0, min(0.3, c.left(0.2))))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_q()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(at(c, 0.18))
            self.play(Write(self.q_stem), run_time=c.left(0.85))
        with self.cue("opts", subtitle=False) as c:
            self.show_options(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("jars") as c:
            self.beat_jars(c)
        with self.cue("furnace") as c:
            self.beat_furnace(c)
        with self.cue("react") as c:
            self.beat_react(c)
        with self.cue("pane") as c:
            self.beat_pane(c)
        with self.cue("name") as c:
            self.beat_name(c, (self.eqs[0][0], self.eqs[1][0]))
        with self.cue("boro") as c:
            self.clear(c.t(0.06))
            self.beat_boro(c)
        with self.cue("quartz") as c:
            self.beat_quartz(c)
        with self.cue("key") as c:
            self.clear(c.t(0.06))
            self.beat_key(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            for k, i in enumerate((0, 2, 3)):
                c.until(at(c, (0.02, 0.06, 0.45)[k]))
                self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_BAD), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                ctex([(r"\text{soda}", C_NA), ("+", INK), (r"\text{lime}", C_CA), (r"\;\rightarrow\;", INK),
                      (r"\text{Soda-lime}", C_ACC)], 44),
                ctex([(r"\text{boron}\ (\mathrm{B_2O_3})", C_BO), (r"\;\rightarrow\;", INK), (r"\text{Borosilicate}", INK)], 44)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "Galvanic cell · E°")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_q()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), Write(self.q_stem), run_time=c.t(0.3))
            self.show_options(c, start=0.42, span=0.55)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_mix") as c:
            self.clear(0.25)
            self.build_lab()
            self.play(FadeIn(self.fur), FadeIn(self.readout), FadeIn(self.jars), run_time=c.t(0.06))
            self.beat_furnace(c, quick=True)
            pane = window_pane(G["ps"]).move_to(G["pane"])
            bot = bottle(G["ps"] * 1.05).move_to(G["bottle"])
            self.play(FadeIn(pane, shift=DOWN * 0.3), FadeIn(bot, shift=DOWN * 0.3), run_time=c.t(0.08))
            self.products = VGroup(pane, bot)
            src_na, src_ca = self.jars[1].formula, self.jars[2].formula
            f = G["name_font"]
            soda = lat("Soda", f, color=C_NA, weight=BOLD)
            lime = lat("lime", f, color=C_CA, weight=BOLD)
            name = VGroup(soda, lat("-", f, weight=BOLD), lime, lat("glass", f, weight=BOLD)).arrange(RIGHT, buff=0.12)
            fit(name).move_to(UP * G["name_y"] + RIGHT * L["cx"])
            self.play(ReplacementTransform(src_na, soda), run_time=c.t(0.07))
            self.play(ReplacementTransform(src_ca, lime), run_time=c.t(0.07))
            self.sfx("sparkle", -8)
            self.play(FadeIn(name[1]), FadeIn(name[3]), Create(SurroundingRectangle(name, color=C_ACC, buff=0.15)),
                      run_time=c.left(0.6))
        with self.cue("tt_others") as c:
            self.clear(c.t(0.05))
            self.beat_boro(c, quick=True)
            self.beat_quartz(c, rt=c.left(0.8))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("next") as c:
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
