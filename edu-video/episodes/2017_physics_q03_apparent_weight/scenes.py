"""2017 E.C. Physics · Question 3 — apparent weight = weight in air − buoyant force (answer B).

What the animation shows (numbers are chosen for the demo; the question gives none):
    * a stone of weight W = 10 N (m = 1 kg, V = 400 cm³, ρ = 2.5 g/cm³, g = 10 N/kg) hangs from a spring balance.
    * it is lowered slowly into an overflow (Eureka) can filled to the spout: displaced water runs into a small cup
      standing on a platform scale. Live readouts: spring balance R = 10 − 4·f, cup water = 4·f (f = submerged
      fraction), the blue buoyant arrow grows with f, and a reading-vs-depth graph drops from 10 N to 6 N and then
      stays flat once the stone is fully under (deeper changes nothing).
    * Archimedes' bathtub ("Eureka!"): the water that spills out is the buoyant force.
    * free-body diagram: W = 10 N down, F_B = 4 N up, T (balance pull) up → T = W − F_B = 6 N = apparent weight.
Colour code: weight in air → orange · buoyant force = displaced water → blue · reading / apparent weight → yellow.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_W = "#FB923C"      # weight in air (true weight)            -> orange
C_FB = "#38BDF8"     # buoyant force = weight of displaced water -> blue
C_RD = C_ACC         # spring-balance reading = apparent weight -> yellow
WATER = "#2563EB"
WATER_HI = "#93C5FD"
GLASS = "#94A3B8"
STONE = "#8B8F98"
SKIN = "#C68642"

W0, FB0 = 10.0, 4.0  # N: weight in air, buoyant force when fully submerged

_vs.SUB_COLOURS += [(r"F_B|buoyant force|Buoyant force|\bbuoyant\b", C_FB),
                    (r"apparent weight|\breading\b", C_RD), (r"\bW\b|weight in air|W in air", C_W)]
_markup = _vs.markup_sub


def _markup_sub(raw):   # F_B → F<sub>B</sub> on screen (the .srt keeps the plain text)
    return _markup(raw).replace("F_B", "F<sub>B</sub>")


_vs.markup_sub = _markup_sub

if PORTRAIT:
    G = dict(ox=1.05, oy=0.35, panel_y=4.45)
else:
    G = dict(ox=-1.45, oy=0.12, panel_y=2.75)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def stone_shape(w=1.0, h=0.75, color=STONE):
    pts = [(-0.50, -0.20), (-0.36, -0.50), (0.05, -0.50), (0.42, -0.42), (0.50, -0.05), (0.38, 0.38),
           (0.02, 0.50), (-0.34, 0.44), (-0.50, 0.15)]
    poly = Polygon(*[np.array([x * w, y * h, 0]) for x, y in pts], fill_color=color, fill_opacity=1,
                   stroke_color="#4B5563", stroke_width=3).round_corners(0.08 * w)
    spots = VGroup(*[Dot(np.array([x * w, y * h, 0]), radius=r * w, color="#6B7280") for x, y, r in
                     ((-0.18, 0.12, 0.06), (0.2, -0.15, 0.045), (0.05, 0.28, 0.035))])
    return VGroup(poly, spots)


def readout(get, color, size=48, places=1):
    num = DecimalNumber(get(), num_decimal_places=places, font_size=size, color=color)
    unit = MathTex(r"\mathrm{N}", font_size=size, color=color)
    unit.next_to(num, RIGHT, buff=0.1).align_to(num, DOWN)
    return VGroup(num, unit)


def set_readout(g, v, left):
    g[0].set_value(v)
    g[1].next_to(g[0], RIGHT, buff=0.1).align_to(g[0], DOWN)
    g.move_to(left, aligned_edge=LEFT)


class Rig:
    """Spring balance + stone + overflow can + cup on a platform scale, all driven by one tracker p:
    p = depth of the stone's bottom below the water line, in stone heights (p < 0: still in air)."""
    H, WD = 0.75, 1.0
    XC, YW = -2.4, -1.0            # stone/balance axis, water line (= spout height) in local units
    XL, XR, YB, YT = -3.6, -1.2, -2.75, -0.75

    def __init__(self, p0=-0.6):
        self.o = np.array([G["ox"], G["oy"], 0.0])
        self.p = ValueTracker(p0)
        self.mask = ValueTracker(0.0)      # 1: the balance shows "?" once the stone touches the water
        self.fb_on = ValueTracker(0.0)     # buoyant arrow visibility
        self.vis, self._last = 0.0, None

    # ------------------------------------------------------------ state
    def P(self, x, y):
        return self.o + np.array([x, y, 0.0])

    def f(self):
        return float(np.clip(self.p.get_value(), 0, 1))

    def R(self):
        return W0 - FB0 * self.f()

    def cupN(self):
        return FB0 * self.f()

    def bottom(self):
        return self.YW - self.p.get_value() * self.H

    def hook_y(self):
        return self.bottom() + self.H + 0.35

    def tube_top(self):
        return self.hook_y() + 1.0 + 0.15 + 0.1 * self.R()

    def level(self):
        return self.YW + 0.05 * self.vis

    def stone_c(self):
        return self.P(self.XC, self.bottom() + self.H / 2)

    def _tick(self, m, dt):
        f = self.f()
        if self._last is None:
            self._last = f
        target = 1.0 if f - self._last > 1e-5 else 0.0
        self._last = f
        if dt > 0:
            self.vis += (target - self.vis) * min(1.0, dt * 7)

    # ------------------------------------------------------------ build
    def build(self):
        P, XC = self.P, self.XC
        self.ticker = Mobject()
        self.ticker.add_updater(self._tick)
        glass = VMobject(stroke_color=GLASS, stroke_width=5).set_points_as_corners(
            [P(self.XL, self.YT), P(self.XL, self.YB), P(self.XR, self.YB), P(self.XR, self.YT)]).set_z_index(5)
        sp_end = P(-0.5, self.YW - 0.3)
        self.sp_end = sp_end
        spout = VGroup(Line(P(self.XR, self.YW - 0.02), sp_end, stroke_color=GLASS, stroke_width=13),
                       Line(P(self.XR, self.YW - 0.02), sp_end, stroke_color=BG, stroke_width=6)).set_z_index(5)
        water = always_redraw(lambda: Polygon(
            P(self.XL + 0.04, self.YB + 0.04), P(self.XR - 0.04, self.YB + 0.04), P(self.XR - 0.04, self.level()),
            P(self.XL + 0.04, self.level()), fill_color=WATER, fill_opacity=0.42, stroke_width=0).set_z_index(4))
        surf = always_redraw(lambda: Line(P(self.XL + 0.04, self.level()), P(self.XR - 0.04, self.level()),
                                          stroke_color=WATER_HI, stroke_width=3).set_z_index(4))
        # stone
        st = stone_shape(self.WD, self.H).set_z_index(3)
        st.add_updater(lambda m: m.move_to(self.stone_c()))
        self.stone = st
        string = always_redraw(lambda: Line(self.stone_c() + UP * (self.H / 2 - 0.06), P(XC, self.hook_y()),
                                            stroke_color="#CBD5E1", stroke_width=3).set_z_index(2))
        # spring balance: tube (fixed to the hand) + rod with hook + spring; the rod slides out with the load
        tube = RoundedRectangle(corner_radius=0.12, width=0.44, height=1.5, fill_color="#334155", fill_opacity=1,
                                stroke_color=GLASS, stroke_width=3)
        slot = Rectangle(width=0.2, height=1.32, fill_color="#0B1220", fill_opacity=1, stroke_width=0)
        ticks = VGroup(*[Line(LEFT * (0.07 if k % 5 else 0.11), RIGHT * (0.07 if k % 5 else 0.11), stroke_width=2,
                              color=WHITE).move_to(UP * (0.75 - 0.15 - 0.1 * k)) for k in range(11)])
        ticks.shift(RIGHT * 0.16)
        ring = Circle(radius=0.11, stroke_color=GLASS, stroke_width=4).next_to(tube, UP, buff=0)
        fist = RoundedRectangle(corner_radius=0.08, width=0.36, height=0.3, fill_color=SKIN, fill_opacity=1,
                                stroke_color="#7C4A1E", stroke_width=2).next_to(ring, UP, buff=-0.08)
        arm = Rectangle(width=0.26, height=0.5, fill_color="#475569", fill_opacity=1, stroke_width=0).next_to(fist, UP, buff=-0.02)
        body = VGroup(tube, slot, ticks, ring, arm, fist).set_z_index(6)
        body.add_updater(lambda m: m.shift(P(XC, self.tube_top() - 0.75) - m[0].get_center()))
        self.tube = body

        def rod():
            ptr = self.tube_top() - 0.15 - 0.1 * self.R()
            r = Line(P(XC, ptr), P(XC, self.hook_y() + 0.1), stroke_color="#CBD5E1", stroke_width=5)
            pin = Line(P(XC - 0.13, ptr), P(XC + 0.13, ptr), stroke_color=C_RD, stroke_width=5)
            hook = Arc(radius=0.1, start_angle=PI / 2, angle=-1.6 * PI, stroke_color="#CBD5E1",
                       stroke_width=4).move_to(P(XC, self.hook_y() + 0.03))
            top, n = self.tube_top() - 0.06, 9
            zz = [P(XC, top)] + [P(XC + (0.07 if i % 2 else -0.07), top + (ptr - top) * (i + 0.5) / n) for i in range(n)] + [P(XC, ptr)]
            spring = VMobject(stroke_color="#E2E8F0", stroke_width=2.5).set_points_as_corners(zz)
            return VGroup(r, hook, spring, pin).set_z_index(7)
        self.rod = always_redraw(rod)

        # the balance's own display, left of the tube
        box = RoundedRectangle(corner_radius=0.12, width=1.5, height=0.72, fill_color="#0B1220", fill_opacity=1,
                               stroke_color=C_RD, stroke_width=3)
        num = readout(self.R, C_RD, 40)
        q = lat("? N", 40, color=C_RD, weight=BOLD)
        disp = VGroup(box, num, q).set_z_index(8)

        def upd_disp(m):
            m[0].move_to(P(XC - 0.4 - 0.75, self.tube_top() - 0.75))
            set_readout(m[1], self.R(), m[0].get_left() + RIGHT * 0.2)
            m[2].move_to(m[0])
            mk = self.mask.get_value() * (1.0 if self.p.get_value() > -0.02 else 0.0)
            m[1].set_opacity(1 - mk).set_z_index(9)   # set_value rebuilds the digits at z 0 (behind the box)
            m[2].set_opacity(mk)
        disp.add_updater(upd_disp)
        self.disp = disp

        # cup on a platform scale under the spout
        plat = RoundedRectangle(corner_radius=0.08, width=1.2, height=0.42, fill_color="#334155", fill_opacity=1,
                                stroke_color=GLASS, stroke_width=3).move_to(P(-0.45, self.YB + 0.21))
        cup = VMobject(stroke_color=GLASS, stroke_width=4).set_points_as_corners(
            [P(-0.85, -1.55), P(-0.85, -2.33), P(-0.05, -2.33), P(-0.05, -1.55)]).set_z_index(5)
        self.cup_top = lambda: -2.31 + 0.55 * self.f()
        cupw = always_redraw(lambda: Rectangle(width=0.76, height=max(0.001, 0.55 * self.f()), fill_color=WATER,
                                               fill_opacity=0.75 if self.f() > 0.003 else 0, stroke_width=0)
                             .move_to(P(-0.45, -2.31 + 0.55 * self.f() / 2)).set_z_index(4))
        cnum = readout(self.cupN, C_FB, 26)
        cnum.add_updater(lambda m: set_readout(m, self.cupN(), plat.get_center() + LEFT * 0.38))
        self.cnum, self.plat = cnum, plat

        def stream():
            a = self.vis if self.f() < 0.999 else 0.0
            if a < 0.03:
                return VMobject()
            return Line(sp_end + RIGHT * 0.02, P(-0.48, self.cup_top()), stroke_color=WATER_HI,
                        stroke_width=5, stroke_opacity=a).set_z_index(4)
        self.stream = always_redraw(stream)

        # buoyant arrow (blue, up) grows with the submerged volume
        def fb():
            ln = 0.2 * FB0 * self.f() * self.fb_on.get_value()
            if ln < 0.06:
                return VMobject()
            s = self.stone_c() + LEFT * 0.26
            return Arrow(s, s + UP * ln, buff=0, color=C_FB, stroke_width=8, max_tip_length_to_length_ratio=0.35,
                         max_stroke_width_to_length_ratio=20).set_z_index(9)
        self.fb = always_redraw(fb)
        fbl = mtx(r"F_B", C_FB, 34).set_z_index(9)
        fbl.add_updater(lambda m: m.move_to(self.stone_c() + LEFT * 0.75 + UP * 0.2 * FB0 * self.f() * 0.6)
                        .set_opacity(min(1, self.f() * 4) * self.fb_on.get_value()))
        self.fbl = fbl

        self.body = Group(self.ticker, water, surf, glass, spout, st, string, body, self.rod, disp, plat, cup,
                           cupw, cnum, self.stream, self.fb, fbl)
        self.body.update()
        return self


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ rig on stage
    def rig_in(self, rt=0.6, p0=-0.6):
        rig = Rig(p0).build()
        self.frozen(rig.body, FadeIn(rig.body), run_time=rt)
        return rig

    def panel(self, rig):
        """two big live readouts: balance reading (yellow) and displaced water (blue)."""
        cols = []
        for lab, get, col in (("ሚዛኑ (reading)", rig.R, C_RD), ("የፈሰሰው ውሃ", rig.cupN, C_FB)):
            t = am(lab, 24 if PORTRAIT else 26, color=col, weight=BOLD)
            n = readout(get, col, 54 if PORTRAIT else 60)
            cols.append(VGroup(t, n).arrange(DOWN, buff=0.18))
        g = VGroup(*cols).arrange(RIGHT, buff=0.9 if PORTRAIT else 1.3)
        if PORTRAIT:
            g.move_to([L["cx"], G["panel_y"], 0])
        else:
            g.move_to([3.35, G["panel_y"], 0])
        for c_, get in zip(g, (rig.R, rig.cupN)):
            left = c_[1].get_left()
            c_[1].add_updater(lambda m, get=get, left=left: set_readout(m, get(), left))
        self.pan = g
        return g

    def graph(self, rig):
        ax = Axes(x_range=[0, 1.35, 0.5], y_range=[0, 11, 2], x_length=5.4, y_length=3.3, tips=False,
                  axis_config=dict(color=DIM, stroke_width=2),
                  y_axis_config=dict(include_numbers=True, numbers_to_include=[0, 2, 4, 6, 8, 10], font_size=22))
        ax.move_to([3.45, -0.75, 0])
        xl = am("ጥልቀት (depth) →", 22, color=DIM).next_to(ax.x_axis, DOWN, buff=0.15).align_to(ax.x_axis, RIGHT)
        yl = lat("N", 24, color=DIM).next_to(ax.y_axis, UP, buff=0.1)
        full = DashedLine(ax.c2p(1, 0), ax.c2p(1, 10.6), color=DIM, stroke_width=2, dash_length=0.06)
        fl = am("ሙሉ በሙሉ", 20, color=DIM).next_to(full, UP, buff=0.05)
        wl = DashedLine(ax.c2p(0, 10), ax.c2p(1.35, 10), color=C_W, stroke_width=3, dash_length=0.1)
        wt = mtx(r"W = 10\,\mathrm{N}", C_W, 30).next_to(wl, UP, buff=0.08).align_to(wl, LEFT).shift(RIGHT * 0.3)
        dot = Dot(ax.c2p(0, 10), radius=0.08, color=C_RD).set_z_index(5)
        dot.add_updater(lambda m: m.move_to(ax.c2p(min(1.35, max(0, rig.p.get_value())), rig.R())))
        self.gr = VGroup(ax, xl, yl, full, fl, wl, wt)
        self.gdot = dot
        return ax

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, tt=False):
        rig = self.rig_in(min(0.5, c.t(0.08)))
        rig.mask.set_value(1)
        if PORTRAIT:
            title = VGroup(am("ውሃ ውስጥ ሲገባ", 46, weight=BOLD), am("ሚዛኑ ስንት ያሳያል?", 46, weight=BOLD, color=C_RD)
                           ).arrange(DOWN, buff=0.15).move_to([L["cx"], 4.8, 0])
        else:
            title = VGroup(am("ውሃ ውስጥ ሲገባ", 52, weight=BOLD), am("ሚዛኑ ስንት ያሳያል?", 52, weight=BOLD, color=C_RD)
                           ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([3.2, 2.2, 0])
        fit(title)
        w10 = rig.disp
        self.play(FadeIn(title, shift=DOWN * 0.3), Circumscribe(w10[0], color=C_RD), run_time=c.t(0.12))
        self.sfx("whoosh", -10)
        self.play(rig.p.animate.set_value(0.75), run_time=c.t(0.42), rate_func=smooth)
        self.sfx("pop", -10)
        qm = lat("?", 120, color=C_RD, weight=BOLD)
        if PORTRAIT:
            qm.move_to(rig.P(-0.2, 1.4))
            chips_at = None
        else:
            qm.next_to(title, RIGHT, buff=0.3)
            chips_at = [3.2, -0.4, 0]
        self.play(FadeIn(qm, scale=0.4), Flash(rig.disp[0], color=C_RD, line_length=0.3), run_time=c.t(0.12))
        grp = VGroup(title, qm)
        if chips_at is not None:
            chips = VGroup()
            for txt in ("ይቀላል?", "ይከብዳል?", "አይቀየርም?"):
                w = am(txt, 32, weight=BOLD)
                box = RoundedRectangle(corner_radius=0.15, width=w.width + 0.45, height=0.8, stroke_color=DIM,
                                       stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
                chips.add(VGroup(box, w.move_to(box)))
            chips.arrange(RIGHT, buff=0.3).move_to(chips_at)
            for ch in chips:
                self.sfx("pop", -14)
                self.play(FadeIn(ch, shift=UP * 0.2, scale=0.8), run_time=min(0.3, c.left(0.2)))
            grp.add(chips)
        self.play(Indicate(qm, color=C_RD, scale_factor=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.8)))
        self.hook = Group(rig.body, grp)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_RD)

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
        self.play(A[0].animate.set_stroke(C_ACC, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  run_time=c.t(0.1))
        w = self.phrase(A, "fluid it displaces")
        und = Underline(w, color=C_ACC, stroke_width=5, buff=0.04)
        self.play(w.animate.set_color(C_ACC), Create(und), run_time=c.t(0.1))
        c.until(self.at(c, "የአርኪሜደስ"))
        chip = self.row_chip(0, [lat("Archimedes!", 26, color=C_ACC, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        self.play(Wiggle(w), run_time=0.6)
        c.until(self.at(c, "ግን"))
        q = lat("?", 64, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(q, scale=0.4), Indicate(chip, color=C_BAD), run_time=c.t(0.12))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the experiment
    def beat_air(self, c):
        rig = self.rig = self.rig_in(c.t(0.06))
        pan = self.panel(rig)
        ax = self.graph(rig)
        head = am("ሙከራ", 40, weight=BOLD, color=C_ACCENT).move_to([-0.3, 3.55, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.05))
        c.until(self.at(c, "በአየር"))
        self.sfx("pop", -12)
        self.frozen(pan, FadeIn(pan[0], shift=UP * 0.2), Circumscribe(rig.disp[0], color=C_RD), run_time=c.t(0.12))
        c.until(self.at(c, "ይህ"))
        s = rig.stone_c() + RIGHT * 0.2
        warr = Arrow(s, s + DOWN * 1.2, buff=0, color=C_W, stroke_width=8, max_tip_length_to_length_ratio=0.25).set_z_index(9)
        wlab = mtx(r"W = 10\,\mathrm{N}", C_W, 34).next_to(warr, RIGHT, buff=0.1).set_z_index(9)
        bg = BackgroundRectangle(wlab, fill_color=BG, fill_opacity=0.8, buff=0.06).set_z_index(8)
        self.sfx("ding", -10)
        self.play(GrowArrow(warr), FadeIn(bg), FadeIn(wlab), run_time=c.t(0.08))
        self.frozen(pan, FadeIn(pan[1], shift=UP * 0.2), Create(self.gr[0]), FadeIn(self.gr[1:3]), run_time=c.t(0.08))
        self.play(Create(self.gr[5]), FadeIn(self.gr[6]), FadeIn(self.gr[3:5]), run_time=c.left(0.5))
        self.add(self.gdot)
        self.drop(warr, wlab, bg, head, rt=max(0.2, c.left(0.6)))

    def beat_dip(self, c):
        rig = self.rig
        trace = TracedPath(self.gdot.get_center, stroke_color=C_RD, stroke_width=5).set_z_index(4)
        self.add(trace)
        self.trace = trace
        rig.fb_on.set_value(1)
        self.sfx("whoosh", -12)
        end = self.at(c, "ሚዛኑ")
        self.play(rig.p.animate.set_value(0.22), run_time=max(0.5, end - c.elapsed), rate_func=linear)
        self.play(rig.p.animate.set_value(0.6), Circumscribe(self.pan[0], color=C_RD),
                  run_time=max(0.5, c.left(0.95)), rate_func=linear)

    def beat_full(self, c):
        rig = self.rig
        end = self.at(c, "ሚዛኑ", early=-0.4)
        self.play(rig.p.animate.set_value(1.0), run_time=max(0.6, end - c.elapsed), rate_func=linear)
        self.sfx("ding", -8)
        self.play(Flash(self.pan[0][1], color=C_RD, line_length=0.3), Circumscribe(rig.disp, color=C_RD), run_time=0.7)
        c.until(self.at(c, "የፈሰሰው"))
        self.sfx("ding", -10)
        self.play(Flash(self.pan[1][1], color=C_FB, line_length=0.3), Circumscribe(rig.plat, color=C_FB), run_time=0.7)
        c.until(self.at(c, "ጠለቅ"))
        self.play(rig.p.animate.set_value(1.32), run_time=max(0.5, min(1.8, c.left(0.5))), rate_func=smooth)
        same = am("አይቀየርም!", 30, color=C_GOOD, weight=BOLD).next_to(self.gdot, UP, buff=0.35).shift(LEFT * 0.5)
        self.sfx("pop", -10)
        self.play(FadeIn(same, scale=0.5), Circumscribe(self.pan[0][1], color=C_GOOD), run_time=max(0.3, c.left(0.6)))
        self.same = same

    def beat_buoy(self, c):
        rig, ax = self.rig, self.gr[0]
        br = BraceBetweenPoints(ax.c2p(1.12, 10), ax.c2p(1.12, 6.15), RIGHT, color=C_FB)
        q = lat("?", 36, color=C_FB, weight=BOLD).next_to(br, RIGHT, buff=0.1)
        self.play(FadeOut(self.same), GrowFromCenter(br), FadeIn(q), run_time=c.t(0.12))
        c.until(self.at(c, "ውሃው"))
        lab = mtx(r"4\,\mathrm{N}", C_FB, 34).next_to(br, RIGHT, buff=0.1)
        self.sfx("whoosh", -12)
        self.play(rig.fb_on.animate.set_value(0), run_time=0.15)
        self.play(rig.fb_on.animate.set_value(1.0), Transform(q, lab), run_time=0.8)
        self.play(Flash(rig.stone_c() + UP * 0.5 + LEFT * 0.26, color=C_FB, line_length=0.25), run_time=0.5)
        c.until(self.at(c, "ይህ"))
        eq = mtx(r"F_B = 4\,\mathrm{N} = W_{\text{water}}", C_FB, 40)
        box = SurroundingRectangle(eq, color=C_FB, buff=0.18, corner_radius=0.12, fill_color=BG, fill_opacity=0.95)
        g = VGroup(box, eq).move_to([3.35, 1.55, 0]).set_z_index(10)
        self.sfx("ding", -8)
        self.play(FadeIn(g, scale=0.8), run_time=0.5)
        self.play(Circumscribe(rig.plat, color=C_FB), Flash(rig.fbl.get_center(), color=C_FB, line_length=0.2),
                  run_time=max(0.3, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ playful: Archimedes' bathtub
    def beat_bath(self, c):
        self.clear(c.t(0.05))
        T = ValueTracker(0.0)    # 0: standing above the tub, 1: sitting in it
        tub = VGroup(
            RoundedRectangle(corner_radius=0.5, width=5.2, height=1.9, fill_color="#E2E8F0", fill_opacity=0.12,
                             stroke_color="#E2E8F0", stroke_width=6),
            *[Rectangle(width=0.22, height=0.35, fill_color="#94A3B8", fill_opacity=1, stroke_width=0)
              .move_to([x, -0.95 - 0.17, 0]) for x in (-2.0, 2.0)])
        tub.move_to([-1.0, -1.6, 0]).set_z_index(4)
        rim = tub[0].get_top()[1]
        inner_w = 4.8
        lvl = lambda: rim - 0.35 + 0.33 * T.get_value()
        water = always_redraw(lambda: Rectangle(width=inner_w, height=max(0.01, min(lvl(), rim) - (rim - 1.6)),
                                                fill_color=WATER, fill_opacity=0.55, stroke_width=0)
                              .move_to([tub.get_x(), (min(lvl(), rim) + rim - 1.6) / 2, 0]).set_z_index(3))

        def archi():
            y = rim + 1.6 - 1.55 * T.get_value()
            x = tub.get_x() - 0.6
            head = Circle(radius=0.36, fill_color=SKIN, fill_opacity=1, stroke_width=0).move_to([x, y + 0.75, 0])
            beard = Sector(radius=0.3, start_angle=PI, angle=PI, fill_color="#E5E7EB", fill_opacity=1,
                           stroke_width=0).move_to([x, y + 0.5, 0])
            band = Arc(radius=0.38, start_angle=0.2, angle=PI - 0.4, stroke_color="#22C55E", stroke_width=7).move_to([x, y + 1.02, 0])
            torso = RoundedRectangle(corner_radius=0.25, width=0.95, height=1.1, fill_color=SKIN, fill_opacity=1,
                                     stroke_width=0).move_to([x, y - 0.15, 0])
            towel = Rectangle(width=0.95, height=0.3, fill_color="#F8FAFC", fill_opacity=1, stroke_width=0).move_to([x, y - 0.55, 0])
            eyes = VGroup(*[Dot([x + dx, y + 0.8, 0], radius=0.04, color=BG) for dx in (-0.12, 0.12)])
            return VGroup(torso, towel, head, beard, band, eyes).set_z_index(2)
        man = always_redraw(archi)
        title = am("የአርኪሜደስ ገንዳ", 40, weight=BOLD).move_to([0, 3.4, 0])
        self.play(FadeIn(tub), FadeIn(water), FadeIn(man), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.07))
        self.play(T.animate.set_value(1), run_time=c.t(0.18), rate_func=smooth)
        # the water above the rim spills out both sides
        drops = VGroup()
        anims = []
        for k in range(8):
            side = -1 if k % 2 else 1
            x0 = tub.get_x() + side * (tub[0].width / 2 - 0.15)
            d = Dot([x0, rim, 0], radius=0.07 + 0.02 * (k % 3), color=WATER_HI).set_z_index(4)
            path = ArcBetweenPoints(np.array([x0, rim, 0]), np.array([x0 + side * (0.6 + 0.25 * (k // 2)), -2.75, 0]),
                                    angle=-side * PI / 3)
            drops.add(d)
            anims.append(MoveAlongPath(d, path))
        self.sfx("whoosh", -10)
        self.play(LaggedStart(*anims, lag_ratio=0.12), run_time=c.t(0.12))
        puddle = VGroup(*[Ellipse(width=1.6, height=0.22, fill_color=WATER, fill_opacity=0.6, stroke_width=0)
                          .move_to([tub.get_x() + s * (tub[0].width / 2 + 0.55), -2.75, 0]) for s in (-1, 1)])
        self.play(FadeIn(puddle), FadeOut(drops), run_time=0.3)
        c.until(self.at(c, "ዩሬካ"))
        word = am("ዩሬካ!", 64, weight=BOLD, color=C_ACC)
        bub = RoundedRectangle(corner_radius=0.3, width=word.width + 0.7, height=word.height + 0.5, fill_color=WHITE,
                               fill_opacity=1, stroke_width=0)
        tail = Polygon([-0.2, 0, 0], [0.2, 0, 0], [-0.45, -0.5, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0)
        word.set_color("#B45309")
        bubble = VGroup(bub, tail.next_to(bub, DOWN, buff=-0.02).shift(LEFT * 0.5), word.move_to(bub))
        bubble.move_to([1.6, 1.4, 0])
        self.sfx("sparkle", -6)
        self.play(FadeIn(bubble, scale=0.3), run_time=0.4)
        self.play(Wiggle(bubble, scale_value=1.15), run_time=0.7)
        c.until(self.at(c, "የፈሰሰው"))
        lab = VGroup(am("የፈሰሰው ውሃ ክብደት", 32, color=C_FB, weight=BOLD), mtx(r"= F_B", C_FB, 48)).arrange(RIGHT, buff=0.2)
        lab.move_to([4.2, -0.3, 0])
        arr = Arrow(lab.get_bottom() + LEFT * 0.5, puddle[1].get_top() + UP * 0.05, buff=0.1, color=C_FB, stroke_width=6)
        self.play(FadeIn(lab, shift=UP * 0.2), GrowArrow(arr), Indicate(puddle, color=C_FB), run_time=c.t(0.14))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ free-body diagram
    def beat_fbd(self, c):
        self.clear(c.t(0.05))
        x0, y0 = -3.6, 0.0
        pool = Rectangle(width=5.0, height=5.0, fill_color=WATER, fill_opacity=0.18, stroke_width=0).move_to([x0, -0.05, 0])
        surf = Line(pool.get_corner(UL), pool.get_corner(UR), color=WATER_HI, stroke_width=3)
        st = stone_shape(1.9, 1.4).move_to([x0, y0, 0])
        string = Line([x0 + 0.5, y0 + 0.65, 0], [x0 + 0.5, 3.6, 0], color="#CBD5E1", stroke_width=3)
        title = am("የኃይል ዲያግራም (free-body)", 36, weight=BOLD).move_to([2.6, 3.3, 0])
        self.play(FadeIn(pool), Create(surf), FadeIn(st), Create(string), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.08))
        k = 0.24
        W = Arrow([x0, y0, 0], [x0, y0 - k * W0, 0], buff=0, color=C_W, stroke_width=10, max_tip_length_to_length_ratio=0.12)
        Wl = mtx(r"W = 10\,\mathrm{N}", C_W, 36).next_to(W.get_end(), RIGHT, buff=0.2)
        FB = Arrow([x0 - 0.5, y0 + 0.1, 0], [x0 - 0.5, y0 + 0.1 + k * FB0, 0], buff=0, color=C_FB, stroke_width=10,
                   max_tip_length_to_length_ratio=0.25)
        FBl = mtx(r"F_B = 4\,\mathrm{N}", C_FB, 36).next_to(FB.get_end(), LEFT, buff=0.15)
        T = Arrow([x0 + 0.5, y0 + 0.65, 0], [x0 + 0.5, y0 + 0.65 + k * (W0 - FB0), 0], buff=0, color=C_RD,
                  stroke_width=10, max_tip_length_to_length_ratio=0.2)
        Tl = mtx(r"T", C_RD, 40).next_to(T.get_end(), RIGHT, buff=0.15)
        for a in (W, FB, T):
            a.set_z_index(6)
        c.until(self.at(c, "ክብደት"))
        self.sfx("pop", -10)
        self.play(GrowArrow(W), FadeIn(Wl), run_time=0.6)
        c.until(self.at(c, "ቦያንት"))
        self.sfx("pop", -10)
        self.play(GrowArrow(FB), FadeIn(FBl), run_time=0.6)
        c.until(self.at(c, "ሚዛኑ"))
        self.sfx("pop", -10)
        self.play(GrowArrow(T), FadeIn(Tl), run_time=0.5)
        e1 = MathTex("T", "+", "F_B", "=", "W", font_size=50)
        e1[0].set_color(C_RD), e1[2].set_color(C_FB), e1[4].set_color(C_W)
        e2 = MathTex("T", "=", "W", "-", "F_B", font_size=58)
        e2[0].set_color(C_RD), e2[2].set_color(C_W), e2[4].set_color(C_FB)
        e3 = MathTex("=", "10", "-", "4", "=", r"6\,\mathrm{N}", font_size=58)
        e3[1].set_color(C_W), e3[3].set_color(C_FB), e3[5].set_color(C_RD)
        eqs = VGroup(e1, e2, e3).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([2.4, 0.9, 0])
        e3.align_to(e2[1], LEFT)
        self.play(Write(e1), run_time=0.7)
        self.play(TransformFromCopy(e1, e2), run_time=0.7)
        c.until(self.at(c, "ስድስት") - 0.2)
        self.play(Write(e3), run_time=0.6)
        tag = VGroup(lat("reading", 32, color=C_RD, weight=BOLD), mtx(r"=", INK, 40),
                     lat("apparent weight", 32, color=C_RD, weight=BOLD)).arrange(RIGHT, buff=0.18)
        box = SurroundingRectangle(tag, color=C_RD, buff=0.2, corner_radius=0.14, fill_color="#1A1A12", fill_opacity=1)
        tg = VGroup(box, tag).next_to(eqs, DOWN, buff=0.55).align_to(eqs, LEFT)
        self.sfx("ding", -8)
        self.play(FadeIn(tg, shift=UP * 0.2), Circumscribe(e3[5], color=C_RD), Indicate(T, color=C_RD), run_time=0.8)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(am("የተፈናቀለ ፈሳሽ ክብደት", 34, color=C_FB, weight=BOLD), mtx(r"= F_B", C_FB, 52)).arrange(RIGHT, buff=0.2)
        l2 = MathTex(r"W_{\text{app}}", "=", "W", "-", "F_B", font_size=64)
        l2[0].set_color(C_RD), l2[2].set_color(C_W), l2[4].set_color(C_FB)
        l2b = am("apparent weight = ክብደት − buoyant force", 26, color=DIM)
        rows = [l2, l2b] if short else [l1, l2, l2b]
        content = VGroup(head, *rows).arrange(DOWN, buff=0.4)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        if not short:
            c.until(self.at(c, "የተፈናቀለ"))
            self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
            c.until(self.at(c, "አፓረንት"))
        else:
            c.until(self.at(c, "አፓረንት"))
        self.sfx("ding", -10)
        self.play(Write(l2), run_time=0.8)
        self.play(FadeIn(l2b), Circumscribe(l2, color=C_RD), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


def why_chips():
    s = 24 if PORTRAIT else 26
    return {"A": [mtx(r"= F_B", C_FB, 38), am("ራሱ ነው (Archimedes)", s, color=INK)],
            "C": [mtx(r"F_B", C_FB, 38), am("ተረስቷል", s, color=INK)],
            "D": [mtx(r"4 - 4 = 0\,\mathrm{N}", C_BAD, 36), am("?!", s, color=C_BAD, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("apparent weight",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "ፈሳሽ"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "አፓረንት"))
            self.play(Indicate(self.q_hl, color=C_RD, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:   # the options are on screen; a 2-line caption would cover row D
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("air") as c:
            self.clear(c.t(0.06))
            self.beat_air(c)
        with self.cue("dip") as c:
            self.beat_dip(c)
        with self.cue("full") as c:
            self.beat_full(c)
        with self.cue("buoy") as c:
            self.beat_buoy(c)
        with self.cue("bath") as c:
            self.beat_bath(c)
        with self.cue("fbd") as c:
            self.beat_fbd(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["በአየር፦ W = 10 N",
                                "ውሃው ወደ ላይ፦ buoyant force = 4 N",
                                "ሚዛኑ፦ 10 − 4 = 6 N (apparent)"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "wheel and axle · efficiency")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c, tt=True)
        self.build_question(Q, highlight=("apparent weight",))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.08))
            self.play(Indicate(self.q_hl, color=C_RD, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_demo") as c:
            self.clear(0.3)
            rig = self.rig = self.rig_in(0.4)
            pan = self.panel(rig)
            self.frozen(pan, FadeIn(pan), run_time=0.3)
            rig.fb_on.set_value(1)
            self.sfx("whoosh", -12)
            t6 = self.at(c, "ስድስት", early=-0.3)
            self.play(rig.p.animate.set_value(1.0), run_time=max(1.0, t6 - c.elapsed), rate_func=linear)
            self.sfx("ding", -8)
            self.play(Flash(pan[0][1], color=C_RD, line_length=0.3), run_time=0.5)
            c.until(self.at(c, "የፈሰሰው"))
            self.play(Flash(pan[1][1], color=C_FB, line_length=0.3), Circumscribe(rig.plat, color=C_FB), run_time=0.7)
            c.until(self.at(c, "ይህ"))
            eq = MathTex("10", "-", "4", "=", r"6\,\mathrm{N}", font_size=60)
            eq[0].set_color(C_W), eq[2].set_color(C_FB), eq[4].set_color(C_RD)
            fbt = mtx(r"F_B = 4\,\mathrm{N}", C_FB, 44)
            g = VGroup(fbt, eq).arrange(RIGHT, buff=0.5)
            fit(g, 6.0)
            box = SurroundingRectangle(g, color=C_ACC, buff=0.2, corner_radius=0.14, fill_color=BG, fill_opacity=0.95)
            eg = VGroup(box, g).move_to([L["cx"], 3.45, 0]).set_z_index(12)
            self.sfx("pop", -10)
            self.play(FadeIn(eg, scale=0.8), Flash(rig.fbl.get_center(), color=C_FB, line_length=0.2), run_time=max(0.4, c.left(0.5)))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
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
