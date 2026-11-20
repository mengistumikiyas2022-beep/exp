"""2017 E.C. Geography · Question 2 — which natural resource is non-renewable? Minerals (answer B).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows — a REFILL CLOCK for each resource:
    * two meters per resource: how fast we use it (red) vs how fast nature refills it (green)
    * a log-scale "years to refill" timeline (1 day → 1 million years) with a pin per resource, coloured zones
      (fast renewable · slow renewable · non-renewable) and a live readout that counts the refill time
    * water: lake drained, evaporation → cloud → rain refills it (days); air: CO₂/O₂ cycling between a person and
      a tree (every day); soil: rock weathers, leaves fall, a thin topsoil layer grows (hundreds of years — slow, but
      it renews: textbooks class soil as renewable); minerals: a gold vein is mined out, the hole stays empty and the
      readout jumps to millions of years, refill meter ≈ 0 (the punchline)
    * Ethiopia's own example: gold at Lega Dembi, potash in the Danakil depression
Numbers used: atmospheric water returns as rain in about 9 days; topsoil ≈ 2.5 cm in roughly 100–1000 years
(shown as "≈ 500"); ore deposits form over millions of years (shown as "≈ 5,000,000+"). All marked approximate.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import C_AIR, C_MIN, C_SOIL, C_WATER, KINDS, res_icon  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea
C_USE = "#F87171"       # how fast we use it
C_FILL = C_GOOD         # how fast nature refills it
C_SLOW = "#FB923C"      # slow-renewable zone (soil)
C_NEVER = C_BAD         # non-renewable zone
KCOL = {"water": C_WATER, "air": C_AIR, "soil": C_SOIL, "minerals": C_MIN}
LETTER = dict(zip(KINDS, "ABCD"))
NAME = {"water": ("Water", "ውሃ"), "air": ("Air", "አየር"), "soil": ("Soil", "አፈር"), "minerals": ("Minerals", "ማዕድናት")}
# years to refill, log10 (approximate; see module docstring)
LV = {"air": -2.56, "water": -1.6, "soil": 2.7, "minerals": 6.7}
LO, HI = -2.85, 7.3

if PORTRAIT:
    P = dict(ill=np.array([-0.3, 3.7, 0]), ill_k=0.8, chip=np.array([-0.3, 1.95, 0]), mx=-3.2, mw=5.8,
             m_y=[1.45, 0.6], ro_lbl=np.array([-0.3, -0.2, 0]), ro_val=np.array([-0.3, -0.7, 0]),
             tl=(-3.3, 2.75, -1.85), tick=15, zone=15, pin=0.19, ro=40)
else:
    P = dict(ill=np.array([-3.6, 1.05, 0]), ill_k=1.0, chip=np.array([3.6, 3.15, 0]), mx=0.9, mw=5.4,
             m_y=[2.4, 1.45], ro_lbl=np.array([3.6, 0.42, 0]), ro_val=np.array([3.6, -0.2, 0]),
             tl=(-5.9, 6.2, -1.75), tick=18, zone=19, pin=0.24, ro=48)


def nice(y):
    p = int(np.floor(np.log10(y))) - 1
    return int(round(y / 10 ** p) * 10 ** p)


def fmt(lv):
    y = 10 ** lv
    if y * 365 < 45:
        return f"≈ {max(1, round(y * 365))} ቀን"
    if y < 1:
        return f"≈ {max(1, round(y * 12))} ወር"
    if y < 10:
        return f"≈ {round(y)} ዓመት"
    return f"≈ {nice(y):,} ዓመት"


class Timeline(VGroup):
    """log-scale 'years to refill' strip: green (fast) → orange (slow, still renewable) → red (non-renewable)."""

    def __init__(self):
        super().__init__()
        x0, x1, y = P["tl"]
        self.x0, self.x1, self.y = x0, x1, y
        h = 0.16
        zones = VGroup()
        for a, b, col in ((LO, 2.0, C_FILL), (2.0, 4.6, C_SLOW), (4.6, HI, C_NEVER)):
            zones.add(Rectangle(width=self.x(b) - self.x(a), height=h, fill_color=col, fill_opacity=0.85,
                                stroke_width=0).move_to([(self.x(a) + self.x(b)) / 2, y, 0]))
        ticks, labels = VGroup(), VGroup()
        for lv, s in ((-2.56, "1 ቀን"), (0, "1 ዓመት"), (2, "100 ዓመት"), (4, "10 ሺህ"), (6, "1 ሚሊዮን")):
            ticks.add(Line([self.x(lv), y - 0.15, 0], [self.x(lv), y + 0.15, 0], color=INK, stroke_width=3))
            labels.add(am(s, P["tick"], color=DIM).move_to([self.x(lv), y - 0.33, 0]))
        zl = VGroup(am("ታዳሽ · renewable", P["zone"], color=C_FILL, weight=BOLD).move_to([self.x(0.9), y - 0.66, 0]),
                    am("የማይታደስ", P["zone"], color=C_NEVER, weight=BOLD).move_to([self.x(6.0), y - 0.66, 0]))
        if PORTRAIT:
            zl[0].set_y(y - 0.62)
            zl[1].set_y(y - 0.62)
        self.zones, self.ticks, self.labels, self.zone_lbls = zones, ticks, labels, zl
        self.add(zones, ticks, labels, zl)

    def x(self, lv):
        return self.x0 + (lv - LO) / (HI - LO) * (self.x1 - self.x0)

    def pin(self, kind):
        r = P["pin"]
        disc = Circle(radius=r, fill_color=BG, fill_opacity=1, stroke_color=KCOL[kind], stroke_width=4)
        ic = res_icon(kind, 1).scale_to_fit_height(r * 1.15).move_to(disc)
        tip = Triangle(fill_color=KCOL[kind], fill_opacity=1, stroke_width=0).scale(r * 0.4).rotate(PI)
        tip.next_to(disc, DOWN, buff=-0.02)
        g = VGroup(disc, ic, tip)
        g.shift(np.array([self.x(LV[kind]), self.y + 0.12, 0]) - tip.get_bottom())
        return g.set_z_index(6)


class Meter(VGroup):
    def __init__(self, label, color, y):
        super().__init__()
        self.v = ValueTracker(0)
        x0, W, h = P["mx"], P["mw"], 0.28
        self.lbl = am(label, 22 if PORTRAIT else 24, color=color, weight=BOLD).move_to([x0, y, 0], aligned_edge=LEFT)
        by = y - 0.42
        self.track = RoundedRectangle(corner_radius=h / 2, width=W, height=h, fill_color="#232A38", fill_opacity=1,
                                      stroke_color="#3B4252", stroke_width=2).move_to([x0 + W / 2, by, 0])

        def mk():
            w = max(0.03, W * self.v.get_value())
            return RoundedRectangle(corner_radius=min(h * 0.4, w / 2), width=w, height=h * 0.78, fill_color=color,
                                    fill_opacity=1, stroke_width=0).move_to([x0 + w / 2, by, 0]).set_z_index(3)
        self.bar = always_redraw(mk)
        self.add(self.lbl, self.track, self.bar)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ geometry helpers
    def T(self, x, y):
        return P["ill"] + P["ill_k"] * np.array([x, y, 0])

    def k(self, v):
        return P["ill_k"] * v

    # ------------------------------------------------------------------ hook: four resources, four refill clocks
    def beat_hook(self, c):
        title = am("የትኛው ተመልሶ አይሞላም?", L["title"] - 12, weight=BOLD).to_edge(UP, buff=1.3 if PORTRAIT else 0.55)
        fit(title).set_x(L["cx"])
        R = 0.78 if PORTRAIT else 0.85
        cells = VGroup()
        self.hook_v = []
        for kind in KINDS:
            v = ValueTracker(0)
            self.hook_v.append(v)
            track = Circle(radius=R, stroke_color="#2A3242", stroke_width=10)
            ring = always_redraw(lambda v=v, track=track: Arc(
                                                 radius=R, start_angle=PI / 2, angle=-TAU * max(0.002, v.get_value()),
                                                 arc_center=track.get_center(), stroke_width=10,
                                                 color=interpolate_color(ManimColor(C_USE), ManimColor(C_FILL),
                                                                         min(1, v.get_value() * 1.4))))
            ic = res_icon(kind, 0.62 if PORTRAIT else 0.68).move_to(track)
            lbl = lat(f"{LETTER[kind]} · {NAME[kind][0]}", 26 if PORTRAIT else 28, color=KCOL[kind], weight=BOLD)
            lbl.next_to(track, DOWN, buff=0.22)
            cell = VGroup(track, ring, ic, lbl)
            cell.ring = ring
            cells.add(cell)
        if PORTRAIT:
            cells.arrange_in_grid(2, 2, buff=(0.7, 0.55)).move_to(L["cx"] * RIGHT + UP * 1.4)
        else:
            cells.arrange(RIGHT, buff=0.75).move_to(UP * 0.3)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3),
                  LaggedStart(*[FadeIn(VGroup(cl[0], cl[2], cl[3]), scale=0.7) for cl in cells], lag_ratio=0.15),
                  run_time=c.t(0.18))
        for cl in cells:
            self.add(cl[1])
        self.play(*[v.animate.set_value(1) for v in self.hook_v], run_time=c.t(0.12))
        c.until(self.at(c, "አንዱ"))
        self.sfx("pop", -10)
        self.play(*[v.animate.set_value(0.08) for v in self.hook_v], run_time=c.t(0.18), rate_func=smooth)
        c.until(self.at(c, "የትኛው"))
        qs = VGroup(*[lat("?", 46, color=C_ACC, weight=BOLD).move_to(cl[0].get_corner(UR) + LEFT * 0.12)
                      for cl in cells])
        self.sfx("pop", -8)
        self.play(LaggedStart(*[FadeIn(q, scale=0.4) for q in qs], lag_ratio=0.15), run_time=c.t(0.12))
        self.play(Wiggle(title), run_time=max(1 / 30, c.left(0.6)))
        for cl in cells:
            cl[1].clear_updaters()
        self.hook = VGroup(title, cells, qs)

    # ------------------------------------------------------------------ question card helpers
    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            row = self.opts[i]
            ic = res_icon(KINDS[i], 1).scale_to_fit_height(row[0].height * 0.55)
            ic.next_to(row[2], RIGHT, buff=0.35)
            row.add(ic)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_SLOW, width=5), A[2].animate.set_color(C_SLOW), run_time=c.t(0.12))
        snail = am("ቀርፋፋ…", 24 if PORTRAIT else 26, color=C_SLOW, weight=BOLD)
        chip1 = self.row_chip(0, [snail], color=C_SLOW)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ቀርፋፋ ማለት"))
        chip2 = self.row_chip(0, [am("ቀርፋፋ", 24 if PORTRAIT else 26, color=C_SLOW, weight=BOLD),
                                  MathTex(r"\overset{?}{=}", font_size=40, color=C_ACC),
                                  am("የማይታደስ", 24 if PORTRAIT else 26, color=C_NEVER, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.12))
        self.play(Wiggle(chip2), Indicate(self.q_hl, color=C_NEVER, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        self.trap_chip = chip2

    def reset_card(self):
        A = self.opts[0]
        A[0].set_stroke(DIM, width=2.5)
        A[2].set_color(INK)

    # ------------------------------------------------------------------ the lab layout
    def build_lab(self):
        self.tl = Timeline()
        self.m_use = Meter("የምንጠቀምበት ፍጥነት ▼", C_USE, P["m_y"][0])
        self.m_fill = Meter("ተፈጥሮ የምትሞላበት ፍጥነት ▲", C_FILL, P["m_y"][1])
        self.ro_lv = ValueTracker(LO)
        self.ro_col = INK
        self.ro_lbl = am("ለመታደስ የሚፈጀው ጊዜ", 22 if PORTRAIT else 24, color=DIM).move_to(P["ro_lbl"])
        cache = {}

        def mk_ro():
            s = fmt(self.ro_lv.get_value())
            if (s, self.ro_col) not in cache:
                cache[(s, self.ro_col)] = am(s, P["ro"], color=self.ro_col, weight=BOLD)
            return cache[(s, self.ro_col)].copy().move_to(P["ro_val"])
        self.ro_val = always_redraw(mk_ro)
        self.ro_q = am("?", P["ro"], color=DIM, weight=BOLD).move_to(P["ro_val"])
        self.pins = {}
        self.chip = None
        self.ill = None

    def res_chip(self, kind):
        en, amh = NAME[kind]
        disc = Circle(radius=0.27, fill_color=C_CARD, fill_opacity=1, stroke_color=KCOL[kind], stroke_width=4)
        lt = VGroup(disc, lat(LETTER[kind], 24, weight=BOLD, color=C_ACCENT).move_to(disc))
        ic = res_icon(kind, 1).scale_to_fit_height(0.48)
        t = am(f"{en} · {amh}", 32 if PORTRAIT else 34, color=KCOL[kind], weight=BOLD)
        return VGroup(lt, ic, t).arrange(RIGHT, buff=0.25).move_to(P["chip"])

    def swap(self, kind, ill, rt, reset=True):
        """new resource: header chip + illustration swap, meters reset, earlier pins dim."""
        chip = self.res_chip(kind) if kind else None
        anims = []
        if self.chip is not None:
            anims.append(FadeOut(self.chip, shift=UP * 0.2))
        if chip is not None:
            anims.append(FadeIn(chip, shift=UP * 0.2))
        if self.ill is not None:
            self.ill.suspend_updating()
            anims.append(FadeOut(self.ill))
        if ill is not None:
            anims.append(FadeIn(ill))
        if reset:
            anims += [p.animate.set_opacity(0.45) for p in self.pins.values()]
            anims += [self.m_use.v.animate.set_value(0), self.m_fill.v.animate.set_value(0)]
        self.play(*anims, run_time=rt)
        if self.ill is not None:
            fam = set(self.ill.get_family())   # LaggedStart leaves Group wrappers on stage: drop them too
            self.remove(*[m for m in list(self.mobjects) if m is not self._sub and any(x in fam for x in m.get_family())])
        self.chip, self.ill = chip, ill

    def drop_pin(self, kind, rt, count=True):
        pin = self.tl.pin(kind)
        self.ro_col = KCOL[kind]
        start = pin.copy().shift(UP * 1.2).set_opacity(0)
        self.sfx("pop", -10)
        anims = [Transform(start, pin)]
        if count:
            anims.append(self.ro_lv.animate.set_value(LV[kind]))
        self.play(*anims, run_time=rt, rate_func=smooth)
        self.remove(start)
        self.add(pin)
        self.pins[kind] = pin
        return pin

    def beat_meters(self, c):
        """set up: empty illustration panel, two meters, the refill timeline."""
        self.build_lab()
        head = am("ሙከራ", 64, weight=BOLD, color=C_ACCENT).move_to(P["ill"] + UP * 0.35)
        sub = lat("refill clock", 30, color=DIM).next_to(head, DOWN, buff=0.2)
        self.lab_head = VGroup(head, sub)
        self.play(FadeIn(head, scale=1.3), FadeIn(sub), run_time=c.t(0.12))
        c.until(self.at(c, "ሁለት"))
        self.add(self.m_use.bar, self.m_fill.bar)
        self.play(FadeIn(VGroup(self.m_use.lbl, self.m_use.track, self.m_fill.lbl, self.m_fill.track)),
                  run_time=c.t(0.08))
        c.until(self.at(c, "የምንጠቀምበት"))
        self.play(self.m_use.v.animate.set_value(0.7), Indicate(self.m_use.lbl, color=C_USE, scale_factor=1.1),
                  run_time=c.t(0.12))
        c.until(self.at(c, "ተፈጥሮ"))
        self.play(self.m_fill.v.animate.set_value(0.7), Indicate(self.m_fill.lbl, color=C_FILL, scale_factor=1.1),
                  run_time=c.t(0.12))
        self.play(FadeIn(self.tl.zones), FadeIn(self.tl.ticks), FadeIn(self.tl.labels), FadeIn(self.ro_lbl),
                  FadeIn(self.ro_q), run_time=c.t(0.1))
        self.play(LaggedStart(*[FadeIn(z, shift=UP * 0.1) for z in self.tl.zone_lbls], lag_ratio=0.4),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ water: evaporate → cloud → rain → refill
    def water_ill(self):
        T, k = self.T, self.k
        lvl = ValueTracker(-0.7)

        def water():
            Lv = lvl.get_value()
            t = (Lv + 1.6) / 1.1
            pts = [T(-(1.5 + 0.6 * t), Lv), T(-1.5, -1.6), T(1.5, -1.6), T(1.5 + 0.6 * t, Lv)]
            return Polygon(*pts, fill_color=C_WATER, fill_opacity=0.85, stroke_color="#7DD3FC", stroke_width=3)
        lake = always_redraw(water)
        basin = VMobject(stroke_color="#8B5E34", stroke_width=7).set_points_as_corners(
            [T(-2.5, -0.5), T(-2.1, -0.5), T(-1.5, -1.6), T(1.5, -1.6), T(2.1, -0.5), T(2.5, -0.5)])
        sun = VGroup(Circle(radius=k(0.32), fill_color=C_ACC, fill_opacity=1, stroke_width=0),
                     *[Line(ORIGIN, RIGHT * k(0.2), color=C_ACC, stroke_width=4).shift(RIGHT * k(0.42))
                       .rotate(a, about_point=ORIGIN) for a in np.linspace(0, TAU, 8, endpoint=False)]).move_to(T(1.95, 1.3))
        cloud = VGroup(*[Circle(radius=k(r), fill_color="#CBD5E1", fill_opacity=1, stroke_width=0).move_to(T(x, y))
                         for x, y, r in ((-1.0, 1.25, 0.32), (-0.55, 1.45, 0.42), (-0.05, 1.3, 0.36), (-0.55, 1.18, 0.3))])
        evap = VGroup(*[Arrow(T(0.3 + 0.45 * i, -0.45), T(-0.25 + 0.25 * i, 0.85), buff=0, color="#7DD3FC",
                              stroke_width=5, max_tip_length_to_length_ratio=0.12) for i in range(3)])
        evap_l = am("ትነት", 22, color="#7DD3FC").move_to(T(1.35, 0.3))
        rain = VGroup(*[Line(T(x, 0.85), T(x - 0.06, 0.6), color=C_WATER, stroke_width=4)
                        for x in np.linspace(-1.3, 0.2, 8)])
        rain_l = am("ዝናብ", 22, color=C_WATER).move_to(T(-1.95, 0.4))
        use = Arrow(T(-0.6, -1.05), T(-2.4, 0.25), buff=0, color=C_USE, stroke_width=6,
                    max_tip_length_to_length_ratio=0.12)
        use_l = am("ጥቅም", 22, color=C_USE).next_to(use.get_end(), UP, buff=0.08)
        g = VGroup(basin, lake)
        g.parts = dict(lvl=lvl, sun=sun, cloud=cloud, evap=evap, evap_l=evap_l, rain=rain, rain_l=rain_l,
                       use=VGroup(use, use_l))
        return g

    def beat_water(self, c, quick=False):
        g = self.water_ill()
        p = g.parts
        self.swap("water", g, c.t(0.08))
        self.play(GrowArrow(p["use"][0]), FadeIn(p["use"][1]), FadeIn(p["sun"]),
                  p["lvl"].animate.set_value(-1.25), self.m_use.v.animate.set_value(0.6), run_time=c.t(0.14))
        c.until(self.at(c, "ይተናል"))
        self.play(LaggedStart(*[GrowArrow(a) for a in p["evap"]], lag_ratio=0.25), FadeIn(p["evap_l"]),
                  FadeOut(p["use"]), run_time=c.t(0.1))
        c.until(self.at(c, "ደመና"))
        self.play(FadeIn(p["cloud"], scale=0.6), run_time=c.t(0.08))
        c.until(self.at(c, "በዝናብ"))
        self.play(FadeIn(p["rain"]), FadeIn(p["rain_l"]), run_time=0.2)
        self.play(p["rain"].animate.shift(DOWN * self.k(0.9)).set_opacity(0.3), p["lvl"].animate.set_value(-0.65),
                  self.m_fill.v.animate.set_value(0.75), run_time=c.t(0.16))
        g.add(p["sun"], p["cloud"], p["evap"], p["evap_l"], p["rain"], p["rain_l"])
        c.until(self.at(c, "በቀናት"))
        self.remove(self.ro_q)
        self.add(self.ro_val)
        self.drop_pin("water", c.t(0.12))
        self.play(Indicate(self.ro_val, color=C_WATER, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ air: CO₂ in, O₂ out
    def air_ill(self):
        T, k = self.T, self.k
        trunk = Rectangle(width=k(0.28), height=k(1.1), fill_color="#7C4A1E", fill_opacity=1, stroke_width=0
                          ).move_to(T(1.4, -1.0))
        crown = VGroup(*[Circle(radius=k(r), fill_color=c, fill_opacity=1, stroke_width=0).move_to(T(x, y))
                         for x, y, r, c in ((1.05, -0.2, 0.5, "#15803D"), (1.75, -0.2, 0.5, "#15803D"),
                                            (1.4, 0.25, 0.6, "#22C55E"))])
        ground = Line(T(-2.4, -1.55), T(2.4, -1.55), color="#57534E", stroke_width=5)
        head = Circle(radius=k(0.22), fill_color="#F5D0A9", fill_opacity=1, stroke_width=0).move_to(T(-1.6, 0.0))
        body = VGroup(Line(T(-1.6, -0.22), T(-1.6, -0.95)), Line(T(-1.6, -0.95), T(-1.85, -1.5)),
                      Line(T(-1.6, -0.95), T(-1.35, -1.5)), Line(T(-1.6, -0.45), T(-1.9, -0.75)),
                      Line(T(-1.6, -0.45), T(-1.3, -0.75))).set_stroke(INK, 6)
        top = ArcBetweenPoints(T(-1.3, 0.25), T(0.85, 0.6), angle=-PI / 2.5, color="#94A3B8", stroke_width=4)
        bot = ArcBetweenPoints(T(0.9, -0.75), T(-1.2, -0.5), angle=-PI / 2.5, color=C_AIR, stroke_width=4)
        co2 = lat("CO₂", 24, color="#94A3B8", weight=BOLD).next_to(top, UP, buff=0.05)
        o2 = lat("O₂", 24, color=C_AIR, weight=BOLD).next_to(bot, DOWN, buff=0.05)
        ph = ValueTracker(0)

        def dots():
            g = VGroup()
            for j in range(4):
                a = (ph.get_value() + j / 4) % 1
                g.add(Dot(top.point_from_proportion(a), radius=k(0.07), color="#CBD5E1"))
                g.add(Dot(bot.point_from_proportion(a), radius=k(0.07), color=C_AIR))
            return g.set_z_index(4)
        g = VGroup(ground, trunk, crown, head, body)
        g.parts = dict(top=top, bot=bot, co2=co2, o2=o2, ph=ph, dots=always_redraw(dots))
        return g

    def beat_air(self, c):
        g = self.air_ill()
        p = g.parts
        self.swap("air", g, c.t(0.1))
        self.play(self.m_use.v.animate.set_value(0.5), run_time=c.t(0.08))
        c.until(self.at(c, "ዕፅዋት፣"))
        self.play(Create(p["top"]), FadeIn(p["co2"]), run_time=c.t(0.1))
        self.add(p["dots"])
        self.play(Create(p["bot"]), FadeIn(p["o2"]), p["ph"].animate.increment_value(0.6),
                  run_time=c.t(0.12), rate_func=linear)
        g.add(p["top"], p["bot"], p["co2"], p["o2"], p["dots"])
        self.play(p["ph"].animate.increment_value(1.0), self.m_fill.v.animate.set_value(0.85), run_time=c.t(0.2),
                  rate_func=linear)
        c.until(self.at(c, "በየቀኑ"))
        self.drop_pin("air", min(0.6, c.left(0.4)))
        self.play(p["ph"].animate.increment_value(0.6), run_time=max(1 / 30, c.left(0.95)), rate_func=linear)

    # ------------------------------------------------------------------ soil: weathering + leaves → thin topsoil
    def soil_ill(self):
        T, k = self.T, self.k
        rock = Rectangle(width=k(4.4), height=k(1.0), fill_color="#57534E", fill_opacity=1, stroke_width=0
                         ).move_to(T(0, -1.2))
        cracks = VGroup(*[VMobject(stroke_color="#292524", stroke_width=4).set_points_as_corners(
            [T(x, -0.72), T(x + 0.12, -0.95), T(x - 0.05, -1.15), T(x + 0.1, -1.35)]) for x in (-1.5, -0.3, 0.9, 1.7)])
        sub = Rectangle(width=k(4.4), height=k(0.7), fill_color="#92400E", fill_opacity=1, stroke_width=0
                        ).move_to(T(0, -0.35))
        frags = VGroup(*[Polygon(T(x - 0.08, y - 0.05), T(x + 0.09, y - 0.07), T(x + 0.05, y + 0.07),
                                 T(x - 0.07, y + 0.06), fill_color="#A8A29E", fill_opacity=1, stroke_width=0)
                         for x, y in ((-1.6, -0.5), (-0.9, -0.3), (-0.2, -0.55), (0.5, -0.25), (1.2, -0.45), (1.8, -0.3))])
        h = ValueTracker(0.02)

        def top():
            hh = h.get_value()
            r = Rectangle(width=k(4.4), height=k(hh), fill_color="#3B2414", fill_opacity=1, stroke_width=0)
            r.move_to(T(0, hh / 2))
            grass = VGroup(*[Line(T(x, hh), T(x + 0.05 * ((i % 3) - 1), hh + 0.22), color="#4ADE80", stroke_width=4)
                             for i, x in enumerate(np.linspace(-2.0, 2.0, 14))])
            return VGroup(r, grass)
        topsoil = always_redraw(top)
        leaves = VGroup(*[Ellipse(width=k(0.18), height=k(0.09), fill_color="#65A30D", fill_opacity=1, stroke_width=0
                                  ).rotate(0.4 * i).move_to(T(x, 1.4 + 0.15 * (i % 2))) for i, x in
                          enumerate(np.linspace(-1.8, 1.8, 7))])
        brace = always_redraw(lambda: BraceBetweenPoints(T(2.3, h.get_value()), T(2.3, 0), direction=RIGHT,
                                                         color=C_SOIL).set_opacity(min(1, h.get_value() * 3)))
        cm = am("≈ 2.5 cm", 22, color=C_SOIL, weight=BOLD).move_to(T(2.0, 1.0))
        g = VGroup(rock, cracks.set_opacity(0), sub, topsoil)
        g.parts = dict(cracks=cracks, frags=frags, h=h, leaves=leaves, brace=brace, cm=cm)
        return g

    def beat_soil(self, c):
        g = self.soil_ill()
        p = g.parts
        self.swap("soil", g, c.t(0.08))
        self.play(self.m_use.v.animate.set_value(0.6), run_time=c.t(0.07))
        c.until(self.at(c, "ዐለት"))
        self.play(p["cracks"].animate.set_opacity(1), run_time=c.t(0.06))
        self.play(LaggedStart(*[FadeIn(f, shift=UP * self.k(0.35)) for f in p["frags"]], lag_ratio=0.15),
                  run_time=c.t(0.1))
        g.add(p["frags"])
        c.until(self.at(c, "ጥቂት"))
        self.ro_lv.set_value(0)
        self.ro_col = C_SOIL
        self.add(p["brace"])
        self.play(LaggedStart(*[l.animate.move_to(self.T(-1.8 + 0.6 * i, 0.3)).set_opacity(0) for i, l in
                                enumerate(p["leaves"])], lag_ratio=0.1),
                  p["h"].animate.set_value(0.42), self.ro_lv.animate.set_value(LV["soil"]),
                  self.m_fill.v.animate.set_value(0.12), run_time=c.t(0.25), rate_func=linear)
        self.play(FadeIn(p["cm"], shift=LEFT * 0.1), run_time=0.3)
        g.add(p["brace"], p["cm"])
        c.until(self.at(c, "ቢሆንም"))
        self.drop_pin("soil", c.t(0.08), count=False)
        self.play(Indicate(self.tl.zone_lbls[0], color=C_FILL, scale_factor=1.2),
                  Indicate(self.pins["soil"], color=C_SLOW), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ minerals: mined out, never refilled
    def mineral_ill(self):
        T, k = self.T, self.k
        rock = Rectangle(width=k(4.6), height=k(2.6), fill_color="#3F3F46", fill_opacity=1, stroke_width=0
                         ).move_to(T(0, -0.3))
        strata = VGroup(*[ParametricFunction(lambda t, y=y: T(t, y + 0.06 * np.sin(2.2 * t + y)), t_range=[-2.3, 2.3],
                                             color="#52525B", stroke_width=3) for y in (0.55, -0.1, -0.75, -1.3)])
        ground = Line(T(-2.4, 1.0), T(2.4, 1.0), color="#A8A29E", stroke_width=5)
        frame = VGroup(Line(T(-1.75, 1.0), T(-1.4, 1.75)), Line(T(-1.05, 1.0), T(-1.4, 1.75)),
                       Line(T(-1.62, 1.3), T(-1.18, 1.3))).set_stroke("#E5E7EB", 4)
        wheel = Circle(radius=k(0.13), color="#E5E7EB", stroke_width=4).move_to(T(-1.4, 1.75))
        cart = VGroup(Polygon(T(1.2, 1.45), T(2.1, 1.45), T(1.95, 1.08), T(1.35, 1.08), fill_color="#78716C",
                              fill_opacity=1, stroke_color=INK, stroke_width=3),
                      Circle(radius=k(0.08), fill_color=INK, fill_opacity=1, stroke_width=0).move_to(T(1.45, 1.05)),
                      Circle(radius=k(0.08), fill_color=INK, fill_opacity=1, stroke_width=0).move_to(T(1.85, 1.05)))
        chunks = VGroup()
        for i, t in enumerate(np.linspace(0, 1, 7)):
            x, y = -1.25 + 2.7 * t, -1.25 + 1.0 * t
            r = 0.17 + 0.03 * (i % 2)
            chunks.add(RegularPolygon(n=6, fill_color=C_MIN, fill_opacity=1, stroke_color="#B45309",
                                      stroke_width=3).scale(k(r)).rotate(0.3 * i).move_to(T(x, y)))
        holes = VGroup(*[DashedVMobject(ch.copy().set_fill(opacity=0).set_stroke(C_MIN, 2, opacity=0.8), num_dashes=10)
                         for ch in chunks])
        shaft = Rectangle(width=k(0.32), height=k(2.3), fill_color="#0B0B0F", fill_opacity=1, stroke_width=0
                          ).move_to(T(-1.4, -0.15))
        tunnel = Line(T(-1.4, -1.25), T(1.45, -0.25), color="#0B0B0F", stroke_width=k(22))
        g = VGroup(rock, strata, ground, frame, wheel, cart, chunks)
        g.parts = dict(chunks=chunks, holes=holes, shaft=shaft, tunnel=tunnel, cart=cart)
        return g

    def beat_minerals(self, c):
        g = self.mineral_ill()
        p = g.parts
        self.swap("minerals", g, c.t(0.08))
        self.add(p["shaft"], p["tunnel"], p["holes"])
        g[:2].set_z_index(-2)
        p["shaft"].set_z_index(-1)
        p["tunnel"].set_z_index(-1)
        p["holes"].set_z_index(-0.5)
        self.play(GrowFromEdge(p["shaft"], UP), Create(p["tunnel"]), self.m_use.v.animate.set_value(0.75),
                  run_time=c.t(0.1))
        # each chunk rides the tunnel → shaft → cart
        anims = []
        for ch in p["chunks"]:
            path = VMobject().set_points_as_corners([ch.get_center(), self.T(-1.4, -1.25), self.T(-1.4, 1.35),
                                                     self.T(1.65, 1.35)])
            anims.append(MoveAlongPath(ch, path))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.12), run_time=c.t(0.2))
        g.add(p["shaft"], p["tunnel"], p["holes"])
        c.until(self.at(c, "ሚሊዮኖች"))
        self.ro_col = C_MIN
        self.ro_lv.set_value(LV["soil"])
        pin = self.tl.pin("minerals")
        start = pin.copy().move_to(self.pins["soil"]).set_opacity(0)
        self.sfx("whoosh", -6)
        self.play(Transform(start, pin), self.ro_lv.animate.set_value(LV["minerals"]), run_time=c.t(0.18),
                  rate_func=rate_functions.ease_in_quad)
        self.remove(start)
        self.add(pin)
        self.pins["minerals"] = pin
        plus = am("+", P["ro"], color=C_MIN, weight=BOLD).next_to(self.ro_val, RIGHT, buff=0.08)
        self.sfx("ding", -8)
        self.play(FadeIn(plus, scale=1.6), Flash(pin, color=C_NEVER, line_length=0.25, num_lines=12),
                  Indicate(self.tl.zone_lbls[1], color=C_NEVER, scale_factor=1.25), run_time=c.t(0.08))
        self.ro_plus = plus
        c.until(self.at(c, "የመሙያ"))
        zero = am("≈ 0", 26, color=C_NEVER, weight=BOLD).next_to(self.m_fill.track, RIGHT, buff=0.15)
        if PORTRAIT or zero.get_right()[0] > config.frame_width / 2 - 0.15:
            zero.next_to(self.m_fill.track, UP, buff=0.08).align_to(self.m_fill.track, RIGHT)
        self.m_fill.v.set_value(0.0)
        self.sfx("wrong", -10)
        self.play(FadeIn(zero, scale=1.5), Indicate(self.m_fill.track, color=C_NEVER, scale_factor=1.05),
                  Indicate(p["holes"], color=C_MIN), run_time=c.t(0.12))
        self.play(Wiggle(zero), run_time=max(1 / 30, c.left(0.6)))
        self.zero = zero

    # ------------------------------------------------------------------ Ethiopia: gold and potash
    def beat_ethiopia(self, c):
        from_q1 = [(36.5, 14.3), (37.4, 14.5), (38.4, 14.4), (39.1, 14.7), (40.0, 14.5), (40.8, 13.9), (41.6, 13.3),
                   (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (42.9, 10.9), (43.6, 9.4), (44.5, 8.9), (46.0, 8.0),
                   (47.9, 8.0), (45.0, 5.0), (44.0, 4.9), (42.8, 4.3), (42.0, 4.0), (41.0, 3.9), (40.0, 3.9),
                   (39.5, 3.5), (38.7, 3.6), (38.0, 3.6), (37.0, 4.4), (36.0, 4.5), (35.3, 5.4), (35.0, 6.0),
                   (34.6, 6.5), (34.0, 7.2), (33.0, 7.8), (33.3, 8.4), (34.1, 8.6), (34.1, 9.5), (34.4, 10.6),
                   (35.0, 11.0), (35.3, 12.0), (36.1, 12.7)]
        poly = Polygon(*[np.array([lo - 40.5, la - 9.0, 0]) for lo, la in from_q1], fill_color="#14532D",
                       fill_opacity=1, stroke_color="#4ADE80", stroke_width=4)
        kk = (3.0 if PORTRAIT else 3.7) / poly.width
        poly.scale(kk, about_point=ORIGIN)
        ref = poly.get_center().copy()
        poly.move_to(P["ill"] + (LEFT * 0.4 if not PORTRAIT else ORIGIN))

        def ll(lo, la):
            return poly.get_center() + (np.array([lo - 40.5, la - 9.0, 0]) * kk - ref)
        name = am("ኢትዮጵያ", 24, color="#4ADE80").move_to(ll(38.6, 8.6))
        self.swap(None, VGroup(poly, name), c.t(0.1), reset=False)
        sites = (("ወርቅ · Lega Dembi", (39.05, 5.75), RIGHT), ("ፖታሽ · Danakil", (40.3, 14.1), RIGHT))
        marks = VGroup()
        for i, (txt, (lo, la), d) in enumerate(sites):
            c.until(self.at(c, ("ወርቅ", "ፖታሽ")[i]))
            pt = ll(lo, la)
            pit = VGroup(Circle(radius=0.17, fill_color="#0B0B0F", fill_opacity=1, stroke_color=C_MIN,
                                stroke_width=4).move_to(pt),
                         Dot(pt, radius=0.06, color=C_MIN))
            lbl = am(txt, 22 if PORTRAIT else 24, color=C_MIN, weight=BOLD)
            lbl.next_to(pit, d, buff=0.12)
            if lbl.get_right()[0] > (2.9 if PORTRAIT else -0.4):
                lbl.next_to(pit, LEFT, buff=0.12)
            self.sfx("pop", -10)
            self.play(FadeIn(pit, scale=0.4), FadeIn(lbl, shift=RIGHT * 0.15), run_time=c.t(0.1))
            marks.add(VGroup(pit, lbl))
        c.until(self.at(c, "አንዴ"))
        stamp = am("አንዴ ከተቆፈረ → አለቀ", 26 if PORTRAIT else 28, color=C_NEVER, weight=BOLD)
        stamp.next_to(poly, DOWN, buff=0.18)
        if PORTRAIT:
            stamp.move_to(P["chip"])
        box = SurroundingRectangle(stamp, color=C_NEVER, buff=0.1, corner_radius=0.08)
        self.sfx("wrong", -10)
        self.play(*[m[0][1].animate.set_opacity(0) for m in marks], FadeIn(VGroup(stamp, box), scale=1.3),
                  Indicate(self.zero, color=C_NEVER), run_time=c.t(0.12))
        self.play(Indicate(self.pins["minerals"], color=C_NEVER, scale_factor=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.ill.add(marks, stamp, box)

    # ------------------------------------------------------------------ TikTok: all four pins in one cue
    def beat_tt_clock(self, c):
        self.build_lab()
        self.ro_lbl.move_to(P["ro_lbl"])
        icons = VGroup(*[res_icon(kd, 1).scale_to_fit_height(0.75) for kd in ("water", "air", "soil", "minerals")])
        icons.arrange(RIGHT, buff=0.75).move_to(L["cx"] * RIGHT + UP * 3.6)
        head = am("ለመታደስ የሚፈጀው ጊዜ", 34, color=INK, weight=BOLD).next_to(icons, UP, buff=0.55).set_x(L["cx"])
        self.ro_val.clear_updaters()
        cache = {}

        def mk_ro():
            s = fmt(self.ro_lv.get_value())
            if (s, self.ro_col) not in cache:
                cache[(s, self.ro_col)] = fit(am(s, 56, color=self.ro_col, weight=BOLD), 5.4)
            return cache[(s, self.ro_col)].copy().move_to(L["cx"] * RIGHT + UP * 0.9)
        self.ro_val = always_redraw(mk_ro)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(i, scale=0.6) for i in icons], lag_ratio=0.15),
                  FadeIn(self.tl.zones), FadeIn(self.tl.ticks), FadeIn(self.tl.labels), FadeIn(self.tl.zone_lbls),
                  run_time=c.t(0.08))
        self.add(self.ro_val)
        for j, (kd, mk) in enumerate((("water", "ውሃ"), ("air", "አየር"), ("soil", "አፈር"), ("minerals", "ማዕድናት"))):
            c.until(self.at(c, mk))
            pin = self.tl.pin(kd)
            self.ro_col = KCOL[kd]
            if kd == "soil":
                self.ro_lv.set_value(0)
            fly = icons[j].copy()
            self.sfx("whoosh" if kd == "minerals" else "pop", -8 if kd == "minerals" else -12)
            self.play(Transform(fly, pin), icons[j].animate.set_opacity(0.3),
                      self.ro_lv.animate.set_value(LV[kd]),
                      run_time=c.t(0.12 if kd == "minerals" else 0.07),
                      rate_func=rate_functions.ease_in_quad if kd == "minerals" else smooth)
            self.remove(fly)
            self.add(pin)
        plus = am("+", 60, color=C_MIN, weight=BOLD).next_to(self.ro_val, RIGHT, buff=0.08)
        self.sfx("ding", -8)
        self.play(FadeIn(plus, scale=1.6), Flash(pin, color=C_NEVER, line_length=0.25, num_lines=12),
                  Indicate(self.tl.zone_lbls[1], color=C_NEVER, scale_factor=1.25), run_time=min(0.6, c.left(0.5)))
        self.play(Wiggle(VGroup(self.ro_val, plus)), run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ cards
    def honest_card(self, c):
        l1 = VGroup(res_icon("soil", 1).scale_to_fit_height(0.5),
                    am("ጥቂት cm → መቶዎች ዓመታት", 32, color=C_SOIL, weight=BOLD)).arrange(RIGHT, buff=0.3)
        l2 = am("የተሸረሸረ አፈር → ለመመለስ ዘመናት", 30, color=C_SLOW)
        l3 = am("textbook፦ Soil = renewable (ቀርፋፋ)", 32, color=C_FILL, weight=BOLD)
        g = self.card("ማሳሰቢያ", [l1, l2, l3], color=C_SLOW)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), FadeIn(content[1], shift=UP * 0.2), run_time=c.t(0.18))
        c.until(self.at(c, "የተሸረሸረ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ቢሆንም"))
        self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[3], color=C_FILL, scale_factor=1.1), run_time=max(1 / 30, c.left(0.6)))

    def tip_card(self, c, short=False):
        l1 = am("ለመመለስ ሚሊዮኖች ዓመታት", 34, color=C_MIN, weight=BOLD)
        l2 = VGroup(MathTex(r"\Rightarrow", font_size=56, color=INK),
                    am("non-renewable · የማይታደስ", 34, color=C_NEVER, weight=BOLD)).arrange(RIGHT, buff=0.3)
        body = [l1, l2]
        if not short:
            l3 = VGroup(res_icon("minerals", 1).scale_to_fit_height(0.5),
                        am("Minerals · fossil fuels (ነዳጅ)", 30, color=INK)).arrange(RIGHT, buff=0.3)
            body.append(l3)
        g = self.card("የፈተና ምክር" if not short else "አስታውሱ", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "ሚሊዮኖች" if short else "ለመመለስ"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "የማይታደስ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        if not short:
            c.until(self.at(c, "ማዕድናትና"))
            self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[2], color=C_NEVER, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("non-renewable",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "ከሚከተሉት"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "የማይታደስ"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("meters") as c:
            self.clear(c.t(0.08))
            self.beat_meters(c)
        with self.cue("water") as c:
            self.play(FadeOut(self.lab_head), run_time=0.2)
            self.beat_water(c)
        with self.cue("air") as c:
            self.beat_air(c)
        with self.cue("soil") as c:
            self.beat_soil(c)
        with self.cue("minerals") as c:
            self.beat_minerals(c)
        with self.cue("ethiopia") as c:
            self.beat_ethiopia(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            chips = {}
            for kd, txt in (("soil", "በዝግታ ይታደሳል"), ("air", "በዕፅዋት ይታደሳል"), ("water", "በዝናብ ይመለሳል")):
                chips[LETTER[kd]] = [res_icon(kd, 1).scale_to_fit_height(0.32),
                                     am(txt, 22 if PORTRAIT else 24, color=INK)]
            self.beat_why_wrong(c, chips)
        with self.cue("honest") as c:
            self.clear(c.t(0.08))
            self.honest_card(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Water · Air → በፍጥነት ይታደሳሉ",
                                "Soil → በዝግታ ይታደሳል",
                                "Minerals → አይታደሱም"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ወርቅ፣ ግጭት እና scarcity")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("non-renewable",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.18))
            for i, mk in enumerate(("አፈር", "ማዕድናት", "አየር", "ውሃ")):
                c.until(self.at(c, mk))
                row = self.opts[i]
                ic = res_icon(KINDS[i], 1).scale_to_fit_height(row[0].height * 0.55).next_to(row[2], RIGHT, buff=0.35)
                row.add(ic)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(self.q_hl, color=C_NEVER, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_clock") as c:
            self.clear(0.3)
            self.beat_tt_clock(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c, short=True)
        with self.cue("tt_cta") as c:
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
