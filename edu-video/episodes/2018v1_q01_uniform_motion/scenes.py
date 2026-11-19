"""2018 E.C. Physics (Version 1) · Question 1 — "Which of the following is not true about uniform motion?"

Render (pipeline/build.sh does all of this):
    manim -r 1920,1080 --fps 30 scenes.py YouTube
    ASPECT=9:16 manim -r 1080,1920 --fps 30 scenes.py TikTok
    manim -s -r 1280,720 scenes.py Thumbnail
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]
C_CAR2 = "#FB923C"           # orange: the uniformly-accelerating comparison car
V1 = 10.0                   # m/s, car 1 (uniform motion)
A2 = 4.0                    # m/s², car 2 (uniform acceleration): x = 2t², reaches 50 m at 5 s too
T_END = 5.0

if PORTRAIT:
    LAB = dict(road_y=4.25, road_x=(-3.25, 2.75), lane2=-0.75, clock=LEFT * 2.35 + UP * 3.05,
               speedo=RIGHT * 2.3 + UP * 2.95, sp_r=0.58,
               xt=(UP * 1.0 + LEFT * 0.25, 5.2, 1.95), vt=(DOWN * 1.2 + LEFT * 1.75, 2.45, 1.3),
               at=(DOWN * 1.2 + RIGHT * 1.35, 2.45, 1.3), car_s=0.8, lab_font=22)
else:
    LAB = dict(road_y=2.05, road_x=(-6.0, 4.6), lane2=-1.05, clock=LEFT * 5.2 + UP * 3.35,
               speedo=RIGHT * 6.05 + UP * 2.45, sp_r=0.72,
               xt=(DOWN * 1.25 + LEFT * 4.55, 3.7, 2.15), vt=(DOWN * 1.25, 3.7, 2.15),
               at=(DOWN * 1.25 + RIGHT * 4.55, 3.7, 2.15), car_s=1.0, lab_font=24)


def make_car(color, s=1.0):
    body = RoundedRectangle(corner_radius=0.1, width=1.0, height=0.3, fill_color=color, fill_opacity=1, stroke_width=0)
    cabin = RoundedRectangle(corner_radius=0.1, width=0.52, height=0.24, fill_color=color, fill_opacity=1,
                             stroke_width=0).next_to(body, UP, buff=-0.03).shift(LEFT * 0.08)
    win = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.13, fill_color=BG, fill_opacity=0.85,
                           stroke_width=0).move_to(cabin).shift(DOWN * 0.01)
    wheels = VGroup(*[VGroup(Circle(radius=0.11, fill_color="#111", fill_opacity=1, stroke_color=INK, stroke_width=2),
                             Dot(radius=0.03, color=INK)).move_to(body.get_bottom() + RIGHT * dx)
                      for dx in (-0.3, 0.3)])
    light = Dot(radius=0.04, color=C_ACC).move_to(body.get_right() + LEFT * 0.06 + UP * 0.04)
    return VGroup(body, cabin, win, wheels, light).scale(s)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2018 E.C. · Physics · Version 1 · Q1"

    # ------------------------------------------------------------------ lab construction
    def build_road(self, lane=0.0, color=DIM, labels=True):
        x0, x1 = LAB["road_x"]
        y = LAB["road_y"] + lane
        road = Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=4)
        ticks = VGroup()
        for m in range(0, 51, 10):
            p = self.mx(m, lane)
            ticks.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=color, stroke_width=3))
            if labels:
                ticks.add(lat(f"{m} m", LAB["lab_font"] - 4, color=DIM).next_to(p, DOWN, buff=0.12))
        return VGroup(road, ticks)

    def mx(self, metres, lane=0.0):
        x0, x1 = LAB["road_x"]
        return np.array([x0 + (x1 - x0) * metres / 50.0, LAB["road_y"] + lane, 0])

    def car_at(self, car, metres, lane=0.0):
        p = self.mx(metres, lane)
        car.move_to(p + UP * (car.height / 2 + 0.02)).shift(LEFT * car.width * 0.35)
        return car

    def build_lab(self):
        self.t1 = ValueTracker(0)
        self.t2 = ValueTracker(0)
        self.road1 = self.build_road()
        self.car1 = make_car(C_VX, LAB["car_s"])
        self.car1.add_updater(lambda m: self.car_at(m, V1 * self.t1.get_value()))
        self.car1.update()
        # clock
        clock_lbl = MathTex("t =", font_size=38)
        clock_num = DecimalNumber(0, num_decimal_places=1, font_size=38)
        clock_unit = MathTex(r"\mathrm{s}", font_size=38)
        self.clock = VGroup(clock_lbl, clock_num, clock_unit).arrange(RIGHT, buff=0.12).move_to(LAB["clock"])
        clock_num.add_updater(lambda m: m.set_value(self.t1.get_value() if self.t2.get_value() < 1e-6 else self.t2.get_value())
                              .next_to(clock_lbl, RIGHT, buff=0.12))
        clock_unit.add_updater(lambda m: m.next_to(clock_num, RIGHT, buff=0.1))
        # speedometer (0–30 m/s)
        c0, r = LAB["speedo"], LAB["sp_r"]
        arc = Arc(radius=r, start_angle=np.radians(210), angle=-np.radians(240), color=DIM, stroke_width=5).move_arc_center_to(c0)
        ticks = VGroup()
        for v in (0, 10, 20, 30):
            ang = np.radians(210 - 240 * v / 30)
            d = np.array([np.cos(ang), np.sin(ang), 0])
            ticks.add(Line(c0 + d * r * 0.82, c0 + d * r, color=INK, stroke_width=3))
            ticks.add(lat(str(v), 16, color=DIM).move_to(c0 + d * r * 0.6))
        unit = lat("m/s", 16, color=DIM).move_to(c0 + DOWN * r * 0.55)

        def needle(v, color):
            ang = np.radians(210 - 240 * min(v, 30) / 30)
            return Line(c0, c0 + r * 0.85 * np.array([np.cos(ang), np.sin(ang), 0]), color=color, stroke_width=6)

        self.speed_on = False
        self.needle1 = always_redraw(lambda: needle(V1 if self.t1.get_value() > 0.001 or self.speed_on else 0, C_VX))
        self.speedo = VGroup(arc, ticks, unit, Dot(c0, radius=0.06, color=INK))
        self.needle_fn = needle
        self.stamps1 = VGroup()

    def build_graphs(self):
        def axes(spec, yr, ylab, xl="t (s)"):
            pos, w, h = spec
            ax = Axes(x_range=[0, 5, 1], y_range=yr, x_length=w, y_length=h, tips=False,
                      axis_config={"color": DIM, "stroke_width": 2, "include_ticks": True, "tick_size": 0.04})
            ax.move_to(pos)
            yl = MathTex(ylab, font_size=28).next_to(ax.y_axis, UP, buff=0.08)
            xlb = MathTex(r"t\,(\mathrm{s})", font_size=24, color=DIM).next_to(ax.x_axis.get_right(), DOWN, buff=0.12)
            return ax, VGroup(ax, yl, xlb)

        self.ax_xt, self.g_xt = axes(LAB["xt"], [0, 50, 10], r"x\,(\mathrm{m})")
        self.ax_vt, self.g_vt = axes(LAB["vt"], [0, 25, 10], r"v\,(\mathrm{m/s})")
        self.ax_at, self.g_at = axes(LAB["at"], [-1, 5, 2], r"a\,(\mathrm{m/s^2})")
        self.xt_line = always_redraw(lambda: self.ax_xt.plot(lambda s: V1 * s, x_range=[0, max(self.t1.get_value(), 0.01)],
                                                             color=C_VX, stroke_width=5))
        self.xt_dot = always_redraw(lambda: Dot(self.ax_xt.c2p(self.t1.get_value(), V1 * self.t1.get_value()),
                                                color=WHITE, radius=0.07))

    def stamp(self, car, metres, lane=0.0, op=0.35):
        g = car.copy().clear_updaters().set_opacity(op)
        return self.car_at(g, metres, lane)

    def drive_with_stamps(self, c, t_tracker, xfun, car, lane, color, gap_labels, start=0.0, frac=0.85, below=False):
        """Drive 0→5 s; at each whole second leave a ghost car and a gap label (equal or growing)."""
        stamps = VGroup()
        total = c.left(frac)
        per = total / 5
        prev = 0.0
        for k in range(1, 6):
            self.play(t_tracker.animate.set_value(k), run_time=per * 0.8, rate_func=linear)
            g = self.stamp(car, xfun(k), lane)
            a, b = self.mx(xfun(k - 1), lane), self.mx(xfun(k), lane)
            if below:
                br = BraceBetweenPoints(a + DOWN * 0.05, b + DOWN * 0.05, DOWN, buff=0.05, color=color)
                lab = lat(gap_labels[k - 1], LAB["lab_font"] - 2, color=color, weight=BOLD).next_to(br, DOWN, buff=0.04)
            else:
                br = BraceBetweenPoints(a + UP * 0.62 * LAB["car_s"], b + UP * 0.62 * LAB["car_s"], UP, buff=0.05,
                                        color=color)
                lab = lat(gap_labels[k - 1], LAB["lab_font"] - 2, color=color, weight=BOLD).next_to(br, UP, buff=0.04)
            self.sfx("tick", -12)
            self.play(FadeIn(g), FadeIn(VGroup(br, lab), shift=DOWN * 0.1), run_time=per * 0.2)
            stamps.add(g, br, lab)
        return stamps

    # ------------------------------------------------------------------ beats
    def beat_hook(self, c, f=1.0):
        title = lat("uniform motion", L["title"], weight=BOLD).to_edge(UP, buff=1.3 if PORTRAIT else 0.8).set_x(L["cx"])
        sub = am("ቀላል ይመስላል…", 44, color=DIM).next_to(title, DOWN, buff=0.35)
        road = Line(LEFT * 3.2, RIGHT * 3.2, color=DIM, stroke_width=4).shift(L["cx"] * RIGHT + DOWN * 0.4)
        car = make_car(C_VX, 1.3).next_to(road.get_start(), UP, buff=0.03)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(road), FadeIn(car), run_time=c.t(0.3 * f))
        self.play(FadeIn(sub), car.animate.next_to(road.get_end(), UP, buff=0.03).shift(LEFT * 1.0),
                  run_time=c.t(0.55 * f), rate_func=linear)
        self.hook = VGroup(title, sub, road, car)

    def beat_hook_q(self, c, f=1.0):
        left = VGroup(MathTex(r"a = \text{uniform}", font_size=60, color=C_ACC), MathTex("?", font_size=80, color=C_ACCENT))
        right = VGroup(MathTex(r"a = 0", font_size=60, color=C_ACC), MathTex("?", font_size=80, color=C_ACCENT))
        for g in (left, right):
            g.arrange(RIGHT, buff=0.2)
        pair = VGroup(left, lat("or", 34, color=DIM), right).arrange(DOWN if PORTRAIT else RIGHT, buff=0.6)
        pair.move_to(L["cx"] * RIGHT + DOWN * (1.8 if PORTRAIT else 1.9))
        self.sfx("pop", -8)
        self.play(FadeIn(left, shift=UP * 0.3), run_time=c.t(0.22 * f))
        self.sfx("pop", -8, 0.0)
        self.play(FadeIn(pair[1]), FadeIn(right, shift=UP * 0.3), run_time=c.t(0.22 * f))
        self.play(Wiggle(left[1]), Wiggle(right[1]), run_time=c.left(0.7))
        self.hook.add(pair)

    def beat_trap(self, c):
        C, D = self.opts[2], self.opts[3]
        w1, w2 = self.phrase(C, "uniform"), self.phrase(D, "positive slope")
        u1 = Underline(w1, color=C_ACC, stroke_width=5, buff=0.04)
        u2 = Underline(w2, color=C_ACC, stroke_width=5, buff=0.04)
        q1 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(C[0].get_right() + LEFT * 0.45)
        q2 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(D[0].get_right() + LEFT * 0.45)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), w1.animate.set_color(C_ACC), Create(u1), run_time=c.t(0.15))
        self.play(FadeIn(q1, scale=0.4), Wiggle(w1), run_time=c.t(0.22))
        c.until(c.onset(2, 0.5))
        self.play(D[0].animate.set_stroke(C_ACC, width=5), w2.animate.set_color(C_ACC), Create(u2), run_time=c.t(0.15))
        self.play(FadeIn(q2, scale=0.4), Wiggle(w2), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("let's test every option", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    def beat_car1(self, c, quick=False):
        self.build_lab()
        self.play(Create(self.road1), FadeIn(self.clock), run_time=c.t(0.2))
        self.add(self.car1)
        self.play(FadeIn(self.car1, shift=RIGHT * 0.3), run_time=c.t(0.12))
        vlab = MathTex(r"v = 10\ \mathrm{m/s}", font_size=36, color=C_VX).next_to(self.car1, RIGHT, buff=0.25)
        self.play(FadeIn(vlab, shift=DOWN * 0.15), run_time=c.t(0.15))
        self.v1_label = vlab
        if not quick:
            self.play(Indicate(vlab, color=C_VX), run_time=c.left(0.6))

    def beat_ticks(self, c, frac=0.88):
        self.play(FadeOut(self.v1_label), run_time=0.25)
        c.until(c.onset(1, 0.2) - 0.1)
        self.stamps1 = self.drive_with_stamps(c, self.t1, lambda k: V1 * k, self.car1, 0.0, C_VX,
                                              ["10 m"] * 5, frac=frac)

    def beat_check(self, c, i):
        m = self.mark_lab(i, True)
        self.sfx("pop", -8)
        self.play(FadeIn(m, scale=0.5), run_time=c.t(0.3))
        self.play(Indicate(m), run_time=c.left(0.5))

    def mark_lab(self, i, ok):
        """small 'A ✓' chips in a strip under the clock: the verdict collects as we test."""
        letter = "ABCD"[i]
        chip = VGroup(lat(letter, 30, color=C_ACCENT, weight=BOLD), check_mark(r=0.2) if ok else x_mark(r=0.2)).arrange(RIGHT, buff=0.12)
        if not hasattr(self, "chips"):
            self.chips = VGroup()
        if PORTRAIT:
            chip.scale(0.85)
        anchor = self.clock.get_right() + RIGHT * (0.35 if PORTRAIT else 0.7)
        chip.move_to(anchor + RIGHT * (len(self.chips) * (0.95 if PORTRAIT else 1.15) + chip.width / 2))
        self.chips.add(chip)
        return chip

    def beat_speedo(self, c):
        self.speed_on = True
        self.t1.set_value(0)
        self.play(FadeIn(self.speedo), FadeIn(self.needle1), FadeOut(self.stamps1), run_time=c.t(0.18))
        self.play(self.t1.animate.set_value(T_END), run_time=c.t(0.42), rate_func=linear)
        c.until(c.onset(2, 0.62) - 0.1)
        m = self.mark_lab(1, True)
        self.sfx("pop", -8)
        self.play(FadeIn(m, scale=0.5), Indicate(self.needle1, color=WHITE), run_time=c.left(0.6))

    def beat_xt(self, c1, c2=None):
        """position–time graph built live while the car replays; slope triangle; D ✓."""
        if c1 is not None:
            self.build_graphs()
            self.t1.set_value(0)
            self.play(Create(self.g_xt), run_time=c1.t(0.4))
            self.add(self.xt_line, self.xt_dot)
            self.play(self.t1.animate.set_value(T_END), run_time=c1.left(0.85), rate_func=linear)
        c = c2
        ax = self.ax_xt
        p1, p2, p3 = ax.c2p(2, 20), ax.c2p(3, 20), ax.c2p(3, 30)
        tri = VGroup(DashedLine(p1, p2, color=INK, stroke_width=3), DashedLine(p2, p3, color=C_ACC, stroke_width=3))
        run = MathTex(r"1\,\mathrm{s}", font_size=24).next_to(tri[0], DOWN, buff=0.06)
        rise = MathTex(r"10\,\mathrm{m}", font_size=24, color=C_ACC).next_to(tri[1], RIGHT, buff=0.06)
        slope = MathTex(r"\text{slope} = v = +10\ \mathrm{m/s}", font_size=30, color=C_VX)
        slope.next_to(ax, UP, buff=0.45).align_to(ax, LEFT)
        if PORTRAIT:
            slope.next_to(ax, UP, buff=0.1).shift(RIGHT * 0.6)
        self.play(Create(tri), FadeIn(run), FadeIn(rise), run_time=c.t(0.22))
        self.play(Write(slope), run_time=c.t(0.25))
        c.until(c.onset(3, 0.72) - 0.1)
        m = self.mark_lab(3, True)
        self.sfx("pop", -8)
        self.play(FadeIn(m, scale=0.5), Indicate(self.xt_line, color=WHITE), run_time=c.left(0.6))
        self.xt_extra = VGroup(tri, run, rise, slope)

    def beat_vt(self, c):
        line = self.ax_vt.plot(lambda s: V1, x_range=[0, 5], color=C_VX, stroke_width=5)
        lbl = MathTex(r"v = 10", font_size=28, color=C_VX).next_to(line, UP, buff=0.08)
        self.play(Create(self.g_vt), run_time=c.t(0.3))
        self.play(Create(line), FadeIn(lbl), run_time=c.left(0.8))
        self.vt_line = VGroup(line, lbl)

    def beat_at(self, c):
        zero = self.ax_at.plot(lambda s: 0, x_range=[0, 5], color=C_ACC, stroke_width=6)
        lbl = MathTex(r"a = 0", font_size=30, color=C_ACC).next_to(zero, UP, buff=0.1)
        eq = MathTex(r"a = \frac{\Delta v}{\Delta t} = \frac{0}{\Delta t} = 0", font_size=36, color=C_ACC)
        if PORTRAIT:   # no room beside the graphs: the x–t graph has done its job, the equation takes its place
            eq.scale(1.25).move_to(LAB["xt"][0])
            xt = VGroup(self.g_xt, self.xt_line, self.xt_dot, getattr(self, "xt_extra", VGroup()))
            self.play(FadeOut(xt), Create(self.g_at), run_time=c.t(0.25))
        else:
            eq.next_to(self.g_at, UP, buff=0.3).align_to(self.g_at, RIGHT)
            self.play(Create(self.g_at), run_time=c.t(0.25))
        bg = BackgroundRectangle(eq, color=BG, fill_opacity=0.9, buff=0.1)
        self.play(Create(zero), FadeIn(lbl), run_time=c.t(0.25))
        self.play(FadeIn(bg), Write(eq), run_time=c.left(0.8))
        self.at_grp = VGroup(zero, lbl, bg, eq)

    def beat_cmp1(self, c):
        lane = LAB["lane2"]
        self.road2 = self.build_road(lane, labels=False)
        self.car2 = make_car(C_CAR2, LAB["car_s"])
        self.car2.add_updater(lambda m: self.car_at(m, 0.5 * A2 * self.t2.get_value() ** 2, lane))
        self.car2.update()
        tag = MathTex(r"a = 4\ \mathrm{m/s^2}", font_size=32, color=C_CAR2).next_to(self.road2, LEFT, buff=0.15)
        if PORTRAIT or tag.get_left()[0] < -config.frame_width / 2 + 0.1:
            tag.next_to(self.road2, RIGHT, buff=0.2)
        self.play(FadeOut(self.at_grp[2:]), FadeOut(self.xt_extra), run_time=c.t(0.12))
        self.play(Create(self.road2), FadeIn(self.car2, shift=RIGHT * 0.3), FadeIn(tag), run_time=c.t(0.3))
        self.add(self.car2)
        self.needle2 = always_redraw(lambda: self.needle_fn(A2 * self.t2.get_value(), C_CAR2))
        self.add(self.needle2)
        self.play(Indicate(tag, color=C_CAR2), run_time=c.left(0.6))
        self.cmp_tag = tag

    def beat_cmp2(self, c):
        ax_x, ax_v, ax_a = self.ax_xt, self.ax_vt, self.ax_at
        par = always_redraw(lambda: ax_x.plot(lambda s: 0.5 * A2 * s * s, x_range=[0, max(self.t2.get_value(), 0.01)],
                                              color=C_CAR2, stroke_width=5))
        vline = always_redraw(lambda: ax_v.plot(lambda s: A2 * s, x_range=[0, max(self.t2.get_value(), 0.01)],
                                                color=C_CAR2, stroke_width=5))
        aline = always_redraw(lambda: ax_a.plot(lambda s: A2, x_range=[0, max(self.t2.get_value(), 0.01)],
                                                color=C_CAR2, stroke_width=5))
        self.add(par, vline, aline)
        gaps = [f"{int(0.5 * A2 * (k * k - (k - 1) ** 2))} m" for k in range(1, 6)]   # 2, 6, 10, 14, 18 m
        self.stamps2 = self.drive_with_stamps(c, self.t2, lambda k: 0.5 * A2 * k * k, self.car2, LAB["lane2"],
                                              C_CAR2, gaps, frac=0.9, below=True)
        self.cmp_graphs = VGroup(par, vline, aline)

    def beat_cmp3(self, c):
        cross = x_mark(r=0.24).move_to(self.speedo.get_right() + RIGHT * 0.05 + UP * 0.45)
        b = lat("B", 30, color=C_ACCENT, weight=BOLD).next_to(cross, LEFT, buff=0.1)
        self.sfx("wrong", -12)
        self.play(Indicate(self.needle2, color=C_BAD, scale_factor=1.3), run_time=c.t(0.3))
        self.play(FadeIn(VGroup(b, cross), scale=0.5), run_time=c.t(0.2))
        self.play(Wiggle(self.cmp_graphs[1]), run_time=c.left(0.7))

    def key_body(self):
        l1 = MathTex(r"\text{uniform motion}", r"\;\Rightarrow\;", r"v = \text{constant}", font_size=44)
        l1[2].set_color(C_VX)
        l2 = MathTex(r"\Rightarrow\;", r"a = \frac{\Delta v}{\Delta t} = 0", font_size=48)
        l2[1].set_color(C_ACC)
        l3 = MathTex(r"\text{(not ``uniform acceleration'' } a = \text{const} \neq 0)", font_size=32, color=C_CAR2)
        if PORTRAIT:
            l1 = VGroup(MathTex(r"\text{uniform motion}", font_size=44),
                        MathTex(r"\Downarrow", font_size=40), MathTex(r"v = \text{constant}", font_size=44, color=C_VX)).arrange(DOWN, buff=0.15)
            l2 = VGroup(MathTex(r"\Downarrow", font_size=40), MathTex(r"a = \frac{\Delta v}{\Delta t} = 0", font_size=48, color=C_ACC)).arrange(DOWN, buff=0.15)
            l3 = MathTex(r"a = \text{const} \neq 0 \text{ is a different motion}", font_size=30, color=C_CAR2)
        return [l1, l2, l3]


VERDICT = {"A": True, "B": True, "C": False, "D": True}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_q(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.beat_card_in(c, start=c.onset(1, 0.2))
        with self.cue("qnot") as c:
            self.beat_highlight_word(c)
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
        with self.cue("car1") as c:
            self.beat_car1(c)
        with self.cue("ticks") as c:
            self.beat_ticks(c)
        with self.cue("checkA") as c:
            self.beat_check(c, 0)
        with self.cue("speedo") as c:
            self.beat_speedo(c)
        with self.cue("xt1") as c1:
            self.build_graphs()
            self.t1.set_value(0)
            self.play(Create(self.g_xt), run_time=c1.t(0.35))
            self.add(self.xt_line, self.xt_dot)
            self.play(self.t1.animate.set_value(T_END), run_time=c1.left(0.85), rate_func=linear)
        with self.cue("xt2") as c:
            self.beat_xt(None, c)
        with self.cue("vt") as c:
            self.beat_vt(c)
        with self.cue("at") as c:
            self.beat_at(c)
        with self.cue("cmp1") as c:
            self.beat_cmp1(c)
        with self.cue("cmp2") as c:
            self.beat_cmp2(c)
        with self.cue("cmp3") as c:
            self.beat_cmp3(c)
        with self.cue("key") as c:
            self.clear(c.t(0.1))
            self.beat_card(c, "ቁልፍ ሃሳብ", self.key_body())
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            for k, i in enumerate((0, 1, 3)):
                c.until(c.onset(k, 0.1 + 0.2 * k))
                self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_GOOD), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                MathTex(r"\text{uniform motion} \;\neq\; \text{uniformly accelerated motion}", font_size=40),
                am("'not' ያለበትን ጥያቄ ሁለት ጊዜ አንብቡ!", 36, color=C_BAD, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "distance  vs  displacement")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.45)
            self.beat_hook_q(c, f=0.5)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(c.onset(1, 0.3) - 0.1)
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            grp = self.q_hl
            self.play(Indicate(grp, color=C_BAD, scale_factor=1.5), run_time=c.left(0.7))
        with self.cue("tt_opts", subtitle=False) as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.05 + 0.23 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("ticks") as c:
            self.clear(0.3)
            self.beat_car1(c, quick=True)
            self.beat_ticks(c, frac=0.8)
            m = self.mark_lab(0, True)
            self.sfx("pop", -10)
            self.play(FadeIn(m, scale=0.5), run_time=0.3)
        with self.cue("xt2") as c:
            self.build_graphs()
            self.t1.set_value(0)
            self.play(FadeOut(self.stamps1), Create(self.g_xt), run_time=c.t(0.12))
            self.add(self.xt_line, self.xt_dot)
            self.play(self.t1.animate.set_value(T_END), run_time=c.t(0.25), rate_func=linear)
            self.beat_xt(None, c)
        with self.cue("at") as c:
            line = self.ax_vt.plot(lambda s: V1, x_range=[0, 5], color=C_VX, stroke_width=5)
            self.play(Create(self.g_vt), Create(line), run_time=c.t(0.2))
            self.beat_at(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT),
                         am("distance vs displacement", 34)).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail 1280x720
class Thumbnail(Scene):
    def construct(self):
        self.camera.background_color = BG
        q = lat("Q1", 150, weight=BOLD, color=C_ACCENT)
        yr = lat("2018 E.C. ENTRANCE · PHYSICS", 30, weight=BOLD, color=DIM)
        t1 = lat("uniform motion", 64, weight=BOLD)
        t2 = MathTex(r"a = \;?", font_size=110, color=C_ACC)
        left = VGroup(VGroup(q, yr).arrange(DOWN, aligned_edge=LEFT, buff=0.1), t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        left.to_edge(LEFT, buff=0.6)
        road = Line(LEFT * 2.6, RIGHT * 2.6, color=DIM, stroke_width=5).move_to(RIGHT * 4.0 + DOWN * 0.15)
        cars = VGroup(*[make_car(C_VX, 1.25).set_opacity(o) for o in (0.25, 0.45, 0.7, 1.0)])
        for i, car in enumerate(cars):
            car.next_to(road.get_start() + RIGHT * (0.2 + 1.45 * i), UP, buff=0.03)
        gaps = VGroup(*[lat("10 m", 22, color=C_VX, weight=BOLD).move_to(road.get_start() + RIGHT * (0.95 + 1.45 * i) + DOWN * 0.35)
                        for i in range(3)])
        warn = am("ብዙዎች ይሳሳታሉ!", 44, color=C_BAD, weight=BOLD).next_to(road, DOWN, buff=0.9)
        self.add(left, road, cars, gaps, warn)
