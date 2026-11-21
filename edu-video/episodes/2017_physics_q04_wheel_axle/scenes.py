"""2017 E.C. Physics · Question 4 — wheel and axle efficiency = MA ÷ VR = 3 ÷ 5 = 60 % (answer A).

What the animation shows (all numbers from the question; g = 10 N/kg, the paper's convention, stated on screen):
    * a windlass over a well, drawn end-on: big wheel R = 40 cm and small axle r = 8 cm on one shaft (spokes and a
      tick on the axle turn together). A hand on the wheel's handle pushes with the 20 N effort (blue arrow, always
      tangent to the rim); the rope winds onto the axle and lifts the bucket (6 kg → 60 N, orange).
    * one full turn: the hand's path (blue arc) grows to 2π·40 = 251 cm while the bucket's path (orange) grows to
      2π·8 = 50 cm — live readouts. Then both paths are "unrolled" into straight strings side by side and five
      copies of the orange string fill the blue one: VR = 40 ÷ 8 = 5.
    * an ideal (frictionless) machine would need only 60 ÷ 5 = 12 N (dashed ghost arrow); the real effort is 20 N,
      the extra 8 N (red) is lost to friction → MA = 60 ÷ 20 = 3.
    * an efficiency gauge fills to 3 ÷ 5 = 60 %, and work bars give the same 60 %: W_in = 20 N × 5 units = 100,
      W_out = 60 N × 1 unit = 60, the red 40 is friction.
Colour code: effort / wheel / hand path / work in → blue · load / axle / bucket path / work out → orange ·
friction → red · velocity ratio → violet · efficiency → yellow.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_EFF = "#38BDF8"     # effort, wheel, hand path, work in        -> blue
C_LOAD = "#FB923C"    # load, axle, bucket path, work out         -> orange
C_FR = C_BAD          # friction (lost)                           -> red
C_VR = C_ACCENT       # velocity ratio                            -> violet
C_EF = C_ACC          # efficiency                                -> yellow
WOOD = "#7C5A3A"
STONE = "#64748B"
WATER = "#2563EB"
SKIN = "#C68642"

_vs.SUB_COLOURS += [(r"\beffort\b|\bwheel\b|W_in|\bR = 40 cm\b|2π·40 cm", C_EFF),
                    (r"\bload\b|\baxle\b|W_out|\br = 8 cm\b|2π·8 cm|60 N", C_LOAD),
                    (r"\bfriction\b", C_FR), (r"\bVR\b", C_VR), (r"efficiency|efficient|\bMA\b", C_EF)]

R_CM, r_CM = 40.0, 8.0
TURN = TAU
if PORTRAIT:
    G = dict(o=np.array([-0.15, 3.45, 0.0]), k=0.036, fsc=0.055, font=32)
else:
    G = dict(o=np.array([-3.4, 1.45, 0.0]), k=0.0375, fsc=0.06, font=30)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


class Windlass:
    """Windlass drawn end-on, all driven by one tracker th (radians turned, clockwise). Coordinates in cm around
    the shaft centre, converted with P()."""
    GROUND, WALL, DEPTH, WATER_Y = -52.0, 15.0, -110.0, -105.0
    BUCKET_H, BUCKET_W, BOT0 = 15.0, 17.0, -103.0

    def __init__(self, th0=0.0):
        self.o, self.k = G["o"], G["k"]
        self.th = ValueTracker(th0)
        self.F = ValueTracker(20.0)          # effort arrow length in N
        self.arrow_on = ValueTracker(1.0)
        self.trail_on = ValueTracker(0.0)    # hand-path and bucket-path traces
        self.th_trail0 = 0.0

    def P(self, x, y):
        return self.o + self.k * np.array([x, y, 0.0])

    @property
    def Rd(self):
        return self.k * R_CM

    @property
    def rd(self):
        return self.k * r_CM

    def rise(self):  # cm the bucket has risen
        return r_CM * self.th.get_value()

    def bucket_top(self):
        return self.BOT0 + self.BUCKET_H + self.rise()

    def knob(self, th=None):
        a = -(self.th.get_value() if th is None else th)
        return self.P(R_CM * np.cos(a), R_CM * np.sin(a)), a

    def build(self):
        P, k = self.P, self.k
        xr = -r_CM   # rope hangs from the left side of the axle
        # ground, well and support (static, behind)
        ground = VGroup(Line(P(-95, self.GROUND), P(xr - self.WALL - 4, self.GROUND), color=WOOD, stroke_width=4),
                        Line(P(xr + self.WALL + 4, self.GROUND), P(95, self.GROUND), color=WOOD, stroke_width=4))
        shaft = Polygon(P(xr - self.WALL, self.GROUND), P(xr - self.WALL, self.DEPTH), P(xr + self.WALL, self.DEPTH),
                        P(xr + self.WALL, self.GROUND), fill_color="#0B1220", fill_opacity=1, stroke_width=0)
        walls = VGroup(*[Rectangle(width=4 * k, height=(self.GROUND + 7 - self.DEPTH) * k, fill_color=STONE,
                                   fill_opacity=1, stroke_width=0).move_to(P(xr + s * (self.WALL + 2),
                                                                             (self.GROUND + 7 + self.DEPTH) / 2))
                         for s in (-1, 1)])
        bricks = VGroup(*[Line(P(xr + s * (self.WALL + 2) - 2, y), P(xr + s * (self.WALL + 2) + 2, y),
                               color="#334155", stroke_width=2) for s in (-1, 1) for y in range(-60, -105, -9)])
        water = Rectangle(width=2 * self.WALL * k, height=(self.WATER_Y - self.DEPTH) * k, fill_color=WATER,
                          fill_opacity=0.55, stroke_width=0).move_to(P(xr, (self.WATER_Y + self.DEPTH) / 2))
        post = Polygon(P(-4, 0), P(4, 0), P(30, self.GROUND), P(22, self.GROUND), fill_color=WOOD, fill_opacity=0.55,
                       stroke_width=0)
        post2 = Polygon(P(-4, 0), P(4, 0), P(-22 + 2 * xr, self.GROUND), P(-30 + 2 * xr, self.GROUND),
                        fill_color=WOOD, fill_opacity=0.55, stroke_width=0)
        self.static = VGroup(shaft, water, walls, bricks, ground, post, post2).set_z_index(0)

        # rotating wheel and axle
        def wheel():
            a0 = -self.th.get_value()
            rim = Circle(radius=self.Rd, color=C_EFF, stroke_width=7)
            spokes = VGroup(*[Line(P(0, 0), P(R_CM * np.cos(a0 + j * PI / 3), R_CM * np.sin(a0 + j * PI / 3)),
                                   color=C_EFF, stroke_width=3, stroke_opacity=0.55) for j in range(6)])
            axle = Circle(radius=self.rd, color=C_LOAD, stroke_width=3, fill_color="#3B2412", fill_opacity=1)
            mark = Line(P(0, 0), P(r_CM * np.cos(a0 + PI / 2), r_CM * np.sin(a0 + PI / 2)), color=WHITE,
                        stroke_width=3)
            hub = Dot(P(0, 0), radius=0.05, color=WHITE)
            g = VGroup(spokes, rim.move_to(P(0, 0)), axle.move_to(P(0, 0)), mark, hub)
            return g.set_z_index(3)
        self.wheel = always_redraw(wheel)

        # rope + bucket
        def bucket():
            top = self.bucket_top()
            body = Polygon(P(xr - self.BUCKET_W / 2, top), P(xr + self.BUCKET_W / 2, top),
                           P(xr + self.BUCKET_W / 2 - 2.5, top - self.BUCKET_H),
                           P(xr - self.BUCKET_W / 2 + 2.5, top - self.BUCKET_H),
                           fill_color="#9A6B3F", fill_opacity=1, stroke_color="#4A3320", stroke_width=3)
            band = Line(P(xr - self.BUCKET_W / 2 + 1.2, top - 5), P(xr + self.BUCKET_W / 2 - 1.2, top - 5),
                        color="#4A3320", stroke_width=3)
            fill = Polygon(P(xr - self.BUCKET_W / 2 + 0.8, top - 1.5), P(xr + self.BUCKET_W / 2 - 0.8, top - 1.5),
                           P(xr + self.BUCKET_W / 2 - 1.4, top - 3.2), P(xr - self.BUCKET_W / 2 + 1.4, top - 3.2),
                           fill_color=WATER, fill_opacity=0.9, stroke_width=0)
            handle = ArcBetweenPoints(P(xr - self.BUCKET_W / 2, top), P(xr + self.BUCKET_W / 2, top), angle=-PI * 0.8,
                                      color="#CBD5E1", stroke_width=3)
            rope = Line(P(xr, 0), P(xr, top + self.BUCKET_W / 2 * 0.62), color="#E7D3A8", stroke_width=3)
            return VGroup(rope, body, fill, band, handle).set_z_index(2)
        self.bucket = always_redraw(bucket)

        # hand on the handle + effort arrow (tangent, clockwise)
        def hand():
            kp, a = self.knob()
            peg = Dot(kp, radius=0.06, color="#E2E8F0")
            out = np.array([np.cos(a), np.sin(a), 0])
            fist = RoundedRectangle(corner_radius=0.08, width=0.34, height=0.3, fill_color=SKIN, fill_opacity=1,
                                    stroke_color="#7C4A1E", stroke_width=2).move_to(kp + out * 0.02)
            sleeve = Line(kp + out * 0.15, kp + out * 0.62, color="#475569", stroke_width=16)
            return VGroup(sleeve, fist, peg).set_z_index(6)
        self.hand = always_redraw(hand)

        def effort():
            f = self.F.get_value() * self.arrow_on.get_value()
            kp, a = self.knob()
            out = np.array([np.cos(a), np.sin(a), 0])
            tan = np.array([np.sin(a), -np.cos(a), 0])
            s = kp + out * 0.42 + tan * 0.05
            arr = Arrow(s, s + tan * G["fsc"] * max(f, 2.0), buff=0, color=C_EFF, stroke_width=8,
                        max_tip_length_to_length_ratio=0.3).set_z_index(7)
            return arr if f >= 0.5 else arr.set_opacity(0)   # never an empty Arrow (FadeOut needs points)
        self.effort = always_redraw(effort)
        self.elabel = mtx(r"20\,\mathrm{N}", C_EFF, G["font"] + 4).set_z_index(7)

        def place_el(m):
            kp, a = self.knob()
            out = np.array([np.cos(a), np.sin(a), 0])
            tan = np.array([np.sin(a), -np.cos(a), 0])
            m.move_to(kp + out * 0.95 + tan * G["fsc"] * 10)
            m.set_opacity(self.arrow_on.get_value())
        self.elabel.add_updater(place_el)

        # load arrow + label under the bucket
        def load():
            b = self.P(-r_CM, self.bucket_top() - self.BUCKET_H)
            return Arrow(b + DOWN * 0.02, b + DOWN * 0.75, buff=0, color=C_LOAD, stroke_width=7,
                         max_tip_length_to_length_ratio=0.3).set_z_index(5)
        self.load = always_redraw(load)
        self.llabel = VGroup(mtx(r"6\,\mathrm{kg}", C_LOAD, G["font"] + 4)).set_z_index(7)
        self.llabel.add_updater(lambda m: m.next_to(self.P(-r_CM + self.WALL + 6, self.bucket_top() - 9), RIGHT,
                                                    buff=0.1))
        # traces (hand path on the rim, bucket path beside the rope, rope wound on the axle)
        def trails():
            v = self.trail_on.get_value()
            d = self.th.get_value() - self.th_trail0
            if v < 0.01 or d < 0.02:
                return VMobject()
            arc = Arc(radius=self.Rd + 0.16, start_angle=-self.th_trail0, angle=-d, arc_center=P(0, 0),
                      color=C_EFF, stroke_width=8, stroke_opacity=v)
            wound = Arc(radius=self.rd + 0.05, start_angle=PI - self.th_trail0, angle=-d, arc_center=P(0, 0),
                        color=C_LOAD, stroke_width=6, stroke_opacity=v)
            x = -r_CM + self.WALL - 4
            y0 = self.BOT0 + self.BUCKET_H + r_CM * self.th_trail0
            up = Line(P(x, y0), P(x, y0 + r_CM * d), color=C_LOAD, stroke_width=8, stroke_opacity=v)
            return VGroup(arc, wound, up).set_z_index(4)
        self.trails = always_redraw(trails)

        self.body = Group(self.static, self.wheel, self.bucket, self.trails, self.hand, self.effort, self.elabel,
                          self.load, self.llabel)
        self.body.update()
        return self

    def radius_labels(self):
        P = self.P
        a = 3 * PI / 4
        Rl = Line(P(0, 0), P(R_CM * np.cos(a), R_CM * np.sin(a)), color=C_EFF, stroke_width=4)
        Rt = mtx(r"R = 40\,\mathrm{cm}", C_EFF, G["font"]).next_to(Rl.get_end(), UL, buff=0.08)
        rl = Line(P(0, 0), P(r_CM, 0), color=WHITE, stroke_width=3)
        rt = mtx(r"r = 8\,\mathrm{cm}", C_LOAD, G["font"])
        rt.move_to(P(0, 0) + UP * (self.Rd * 0.45))
        bg = BackgroundRectangle(rt, fill_color=BG, fill_opacity=0.85, buff=0.05)
        return VGroup(Rl, Rt, rl, bg, rt).set_z_index(8)


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ layout of the right-hand panel
    def px(self, x_land, y_land, y_port=None, x_port=None):
        if PORTRAIT:
            return np.array([L["cx"] if x_port is None else x_port, y_port, 0])
        return np.array([x_land, y_land, 0])

    def regroup(self, *mobs):
        """collect pieces that were animated in one by one into one top-level group (so one FadeOut removes all)."""
        self.remove(*mobs)
        g = VGroup(*mobs)
        self.add(g)
        return g

    def rig_in(self, rt=0.6, th0=0.0):
        rig = Windlass(th0).build()
        self.frozen(rig.body, FadeIn(rig.body), run_time=rt)
        return rig

    def gauge(self, label=True):
        """semicircular efficiency gauge driven by self.eta (0..100)."""
        r = 0.85 if PORTRAIT else 1.3
        c = np.array([1.55, -1.7, 0]) if PORTRAIT else np.array([3.0, 0.75, 0])
        self.eta = ValueTracker(0)
        base = Arc(radius=r, start_angle=PI, angle=-PI, arc_center=c, color="#334155", stroke_width=22)
        ticks = VGroup(*[Line(c + (r - 0.2) * np.array([np.cos(PI - PI * f), np.sin(PI - PI * f), 0]),
                              c + (r + 0.2) * np.array([np.cos(PI - PI * f), np.sin(PI - PI * f), 0]),
                              color=DIM, stroke_width=2) for f in (0, 0.25, 0.5, 0.75, 1)])
        nums = VGroup(*[lat(t, 18, color=DIM).move_to(c + (r + 0.42) * np.array([np.cos(PI - PI * f),
                                                                                 np.sin(PI - PI * f), 0]))
                        for f, t in ((0, "0"), (0.5, "50"), (1, "100"))])
        fill = always_redraw(lambda: Arc(radius=r, start_angle=PI, angle=-PI * max(self.eta.get_value(), 0.2) / 100,
                                         arc_center=c, color=C_EF, stroke_width=22,
                                         stroke_opacity=1 if self.eta.get_value() > 0.3 else 0))
        needle = always_redraw(lambda: Line(c, c + (r - 0.3) * np.array(
            [np.cos(PI - PI * self.eta.get_value() / 100), np.sin(PI - PI * self.eta.get_value() / 100), 0]),
            color=WHITE, stroke_width=5))
        hub = Dot(c, radius=0.08, color=WHITE)
        val = self.readout("", self.eta, "%", decimals=0, color=C_EF, size=44 if PORTRAIT else 52)
        val.move_to(c + DOWN * 0.45)
        qm = lat("? %", 52 if PORTRAIT else 60, color=C_EF, weight=BOLD).move_to(c + DOWN * 0.45)
        cap = am("efficiency", 24, color=C_EF, weight=BOLD).move_to(c + DOWN * 1.0) if not PORTRAIT else VGroup()
        self.g_parts = dict(base=base, ticks=ticks, nums=nums, fill=fill, needle=needle, hub=hub, val=val, qm=qm,
                            cap=cap)
        return VGroup(base, ticks, nums, fill, needle, hub, cap)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        rig = self.rig_in(min(0.5, c.t(0.08)))
        rig.llabel[0].become(mtx(r"60\,\mathrm{N}", C_LOAD, G["font"] + 4))
        self.rig = rig
        if PORTRAIT:
            title = VGroup(MathTex(r"20\,\mathrm{N}", r"\;\rightarrow\;", r"60\,\mathrm{N}", font_size=64),
                           am("ስንት % efficient?", 44, weight=BOLD, color=C_EF)).arrange(DOWN, buff=0.2)
            title.move_to([L["cx"], -1.45, 0])
        else:
            title = VGroup(MathTex(r"20\,\mathrm{N}", r"\;\rightarrow\;", r"60\,\mathrm{N}", font_size=78),
                           am("ስንት % efficient?", 52, weight=BOLD, color=C_EF)).arrange(DOWN, buff=0.25)
            title.move_to([3.0, 2.75, 0])
        title[0][0].set_color(C_EFF)
        title[0][2].set_color(C_LOAD)
        fit(title)
        gauge = self.gauge()
        if PORTRAIT:
            gauge = VGroup()
            self.g_parts["qm"].scale(1.2).move_to([1.75, 0.55, 0])
        self.play(FadeIn(title[0], shift=DOWN * 0.3), run_time=c.t(0.1))
        self.sfx("whoosh", -10)
        self.play(rig.th.animate.set_value(PI * 0.9), run_time=c.t(0.4), rate_func=smooth)
        c.until(self.at(c, "ማሽኑ"))
        self.sfx("pop", -10)
        self.play(FadeIn(title[1], shift=UP * 0.2), FadeIn(gauge), FadeIn(self.g_parts["qm"], scale=0.5),
                  run_time=c.t(0.12))
        self.play(Indicate(self.g_parts["qm"], color=C_EF, scale_factor=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.8)))
        self.hook = Group(rig.body, title, gauge, self.g_parts["qm"])

    # ------------------------------------------------------------------ question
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
        C_ = self.opts[2]
        self.play(C_[0].animate.set_stroke(C_ACC, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 3)],
                  run_time=c.t(0.1))
        chip = self.row_chip(2, [mtx(r"6 \div 20 = 0.3", C_ACC, 34), am("→ 30%", 24, color=C_ACC, weight=BOLD)],
                             color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=c.t(0.12))
        self.play(Wiggle(C_[2]), run_time=0.6)
        c.until(self.at(c, "ግን"))
        bad = VGroup(mtx(r"6\,\mathrm{kg} \neq 6\,\mathrm{N}", C_BAD, 38))
        box = SurroundingRectangle(bad, color=C_BAD, buff=0.15, corner_radius=0.1, fill_color=BG, fill_opacity=0.95)
        tag = VGroup(box, bad)
        if PORTRAIT:
            tag.next_to(self.qcard, DOWN, buff=0.25).set_x(L["cx"])
        else:
            tag.scale_to_fit_height(min(tag.height, self.opts[2][0].height - 0.08)).next_to(chip, LEFT, buff=0.2)
        tag.set_z_index(14)
        self.sfx("pop", -10)
        self.play(FadeIn(tag, scale=0.6), Indicate(chip, color=C_BAD), run_time=c.t(0.12))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the lab
    def beat_load(self, c):
        rig = self.rig = self.rig_in(c.t(0.06))
        rl = rig.radius_labels()
        self.play(FadeIn(rl), run_time=c.t(0.06))
        self.rlab = rl
        c.until(self.at(c, "ስድስት"))
        eq = MathTex(r"6\,\mathrm{kg}", r"\times", r"10\,\tfrac{\mathrm{N}}{\mathrm{kg}}", "=", r"60\,\mathrm{N}",
                     font_size=44 if PORTRAIT else 52)
        eq[0].set_color(C_LOAD), eq[2].set_color(C_ACC), eq[4].set_color(C_LOAD)
        gnote = VGroup(mtx(r"g = 10\,\mathrm{N/kg}", C_ACC, 30), am("(የፈተናው ልማድ)", 22, color=DIM)).arrange(RIGHT, buff=0.2)
        blk = VGroup(eq, gnote).arrange(DOWN, buff=0.25)
        fit(blk, 6.0)
        blk.move_to(self.px(3.1, 2.6, -1.3))
        self.sfx("pop", -12)
        self.play(TransformFromCopy(rig.llabel[0], eq[0]), Write(eq[1:4]), run_time=c.t(0.18))
        self.play(FadeIn(gnote, shift=UP * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "ስልሳ", early=0.3))
        new = mtx(r"60\,\mathrm{N}", C_LOAD, G["font"] + 4).move_to(rig.llabel[0])
        self.sfx("ding", -10)
        self.play(FadeIn(eq[4], scale=0.6), Transform(rig.llabel[0], new), run_time=0.5)
        self.play(Circumscribe(eq[4], color=C_LOAD), run_time=max(0.3, c.left(0.6)))
        self.load_eq = blk

    def beat_turn(self, c):
        rig = self.rig
        self.drop(self.load_eq, rt=c.t(0.05))
        # the two parts turn together: a small rock back and forth
        self.play(rig.th.animate.set_value(0.5), run_time=c.t(0.08), rate_func=smooth)
        self.play(rig.th.animate.set_value(0.0), Indicate(self.rlab[4], color=C_LOAD), run_time=c.t(0.08),
                  rate_func=smooth)
        # live readouts
        self.sE, self.sL = ValueTracker(0), ValueTracker(0)
        fs = 34 if PORTRAIT else 40
        rE = VGroup(am("እጁ", 26, color=C_EFF, weight=BOLD),
                    self.readout("", self.sE, "cm", decimals=0, color=C_EFF, size=fs)).arrange(RIGHT, buff=0.3)
        rL = VGroup(am("ባልዲው", 26, color=C_LOAD, weight=BOLD),
                    self.readout("", self.sL, "cm", decimals=0, color=C_LOAD, size=fs)).arrange(RIGHT, buff=0.3)
        pan = VGroup(rE, rL).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        if PORTRAIT:
            pan.move_to([1.75, 0.9, 0])
        else:
            pan.move_to([2.4, 2.6, 0])
        self.pan = pan
        self.play(FadeIn(pan, shift=UP * 0.2), run_time=c.t(0.06))
        c.until(self.at(c, "በአንድ"))
        rig.trail_on.set_value(1)
        rig.th_trail0 = 0.0
        self.sfx("whoosh", -12)
        rt = max(1.5, self.at(c, "ባልዲው", early=-0.6) - c.elapsed)
        self.play(rig.th.animate.set_value(TURN), self.sE.animate.set_value(2 * PI * R_CM),
                  self.sL.animate.set_value(2 * PI * r_CM), run_time=rt, rate_func=linear)
        self.sfx("ding", -10)
        self.play(Circumscribe(rE, color=C_EFF), Circumscribe(rL, color=C_LOAD), run_time=max(0.3, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_vr(self, c, tt=False):
        rig = self.rig
        rig.trails.clear_updaters()
        arc, wound, up = rig.trails[0], rig.trails[1], rig.trails[2]
        # unrolled strings, side by side, on a common scale
        f = (5.4 / (TAU * rig.Rd)) if not PORTRAIT else (5.6 / (TAU * rig.Rd))
        lE, lL = TAU * rig.Rd * f, TAU * rig.rd * f
        if PORTRAIT:
            x0, yE, yL = L["cx"] - lE / 2, -0.45, -0.95
        else:
            x0, yE, yL = 0.7, 0.85, 0.25
        sE = Line([x0, yE, 0], [x0 + lE, yE, 0], color=C_EFF, stroke_width=8)
        sL = Line([x0, yL, 0], [x0 + lL, yL, 0], color=C_LOAD, stroke_width=8)
        self.sfx("whoosh", -12)
        self.play(Transform(arc, sE), Transform(up, sL), FadeOut(wound), run_time=c.t(0.16))
        c.until(self.at(c, "ረጅሙ"))
        tiles = VGroup()
        for j in range(5):
            t = Line([x0 + j * lL, yL, 0], [x0 + (j + 1) * lL, yL, 0], color=C_LOAD, stroke_width=8)
            t.set_stroke(opacity=1 if j % 2 == 0 else 0.55)
            tiles.add(t)
        nums = VGroup(*[lat(str(j + 1), 22, color=C_LOAD, weight=BOLD).next_to(tiles[j], DOWN, buff=0.1)
                        for j in range(5)])
        seps = VGroup(*[Line([x0 + j * lL, yL - 0.12, 0], [x0 + j * lL, yL + 0.12, 0], color=WHITE, stroke_width=2)
                        for j in range(6)])
        self.play(LaggedStart(*[TransformFromCopy(up, tiles[j]) for j in range(1, 5)], lag_ratio=0.25),
                  FadeIn(nums), FadeIn(seps), run_time=c.t(0.2))
        tiles.remove(tiles[0])
        ratio = MathTex("5", ":", "1", font_size=48)
        ratio[0].set_color(C_EFF), ratio[2].set_color(C_LOAD)
        ratio.next_to(sE, UP, buff=0.15).align_to(sE, RIGHT)
        self.sfx("pop", -10)
        self.play(FadeIn(ratio, scale=0.6), run_time=0.4)
        c.until(self.at(c, "ቬሎሲቲ"))
        eq = MathTex(r"\mathrm{VR}", "=", r"\frac{R}{r}", "=", r"\frac{40}{8}", "=", "5", font_size=50 if PORTRAIT else 56)
        eq[0].set_color(C_VR), eq[6].set_color(C_VR)
        eq.move_to(self.px(3.2, -0.85, -1.85))
        self.sfx("ding", -8)
        self.play(Write(eq), run_time=min(1.2, c.left(0.6)))
        self.play(Circumscribe(eq[6], color=C_VR), run_time=max(0.3, c.left(0.6)))
        self.vr_grp = VGroup(arc, up, tiles, nums, seps, ratio)
        self.vr_eq = eq

    def chips_top(self, items):
        """small result chips ('VR = 5', 'MA = 3') kept in a corner while the next idea is built."""
        g = VGroup()
        for tex, col in items:
            t = mtx(tex, col, 34)
            g.add(VGroup(SurroundingRectangle(t, color=col, buff=0.12, corner_radius=0.1, fill_color=BG,
                                              fill_opacity=0.95), t))
        g.arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            g.move_to([-2.2, 0.9, 0])
        else:
            g.move_to([3.3, 3.35, 0])
        return g.set_z_index(12)

    def beat_ideal(self, c):
        rig = self.rig
        chip = self.chips_top([(r"\mathrm{VR} = 5", C_VR)])
        self.play(*[FadeOut(m) for m in (self.vr_grp, self.pan, self.rlab)], ReplacementTransform(self.vr_eq, chip),
                  run_time=c.t(0.1))
        self.remove(self.vr_grp, self.pan, self.rlab)
        self.chip = chip
        # effort arrow off; ghost 12 N arrow at the hand (the knob is back at the right side after one turn)
        kp, a = rig.knob()
        s = kp + RIGHT * 0.42 + DOWN * 0.05
        ghost = DashedVMobject(Arrow(s, s + DOWN * G["fsc"] * 12, buff=0, color=WHITE, stroke_width=6,
                                     max_tip_length_to_length_ratio=0.3), num_dashes=8).set_z_index(8)
        gl = VGroup(mtx(r"12\,\mathrm{N}", WHITE, G["font"] + 2), am("(ideal)", 22, color=DIM)).arrange(DOWN, buff=0.06)
        gl.next_to(ghost, RIGHT, buff=0.15).set_z_index(8)
        self.play(rig.arrow_on.animate.set_value(0), run_time=0.3)
        eq = MathTex(r"F_{\text{ideal}}", "=", r"\frac{60}{5}", "=", r"12\,\mathrm{N}", font_size=48 if PORTRAIT else 54)
        eq[2][0:2].set_color(C_LOAD), eq[2][3].set_color(C_VR)
        eq.move_to(self.px(3.1, 1.9, -0.6))
        c.until(self.at(c, "ስልሳ"))
        self.play(Write(eq), run_time=c.t(0.18))
        c.until(self.at(c, "አስራ"))
        self.sfx("pop", -10)
        self.ideal = VGroup(ghost, gl)
        self.play(Create(self.ideal), Circumscribe(eq[4], color=WHITE), run_time=c.t(0.16))
        # the ghost lifts the bucket a little (a frictionless world)
        self.play(rig.th.animate.set_value(TURN + 0.5), rate_func=there_and_back, run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.ideal_eq = eq
        # force bar under the equation: 12 ideal (white) | 8 friction (red)
        u = 0.13 if PORTRAIT else 0.17
        bar_x = L["cx"] - 10 * u if PORTRAIT else 1.2
        bar_y = -1.55 if PORTRAIT else -0.1
        self.bar_geom = (bar_x, bar_y, u)

    def beat_real(self, c):
        rig = self.rig
        bar_x, bar_y, u = self.bar_geom
        kp, a = rig.knob()
        s = kp + RIGHT * 0.42 + DOWN * 0.05
        real = Arrow(s, s + DOWN * G["fsc"] * 20, buff=0, color=C_EFF, stroke_width=8,
                     max_tip_length_to_length_ratio=0.18).set_z_index(7)
        rl = mtx(r"20\,\mathrm{N}", C_EFF, G["font"] + 4).next_to(real.get_end(), RIGHT, buff=0.2).set_z_index(8)
        red = Line(s + DOWN * G["fsc"] * 12, s + DOWN * (G["fsc"] * 20 - 0.12), color=C_FR, stroke_width=12).set_z_index(8)
        self.sfx("pop", -10)
        self.play(self.ideal.animate.shift(RIGHT * 0.45), run_time=0.3)
        self.play(GrowArrow(real), FadeIn(rl), run_time=c.t(0.12))
        # bar: 12 + 8 = 20
        b12 = Rectangle(width=12 * u, height=0.42, fill_color=WHITE, fill_opacity=0.25, stroke_color=WHITE,
                        stroke_width=2).move_to([bar_x + 6 * u, bar_y, 0], aligned_edge=ORIGIN)
        b8 = Rectangle(width=8 * u, height=0.42, fill_color=C_FR, fill_opacity=0.75, stroke_width=0)
        b8.next_to(b12, RIGHT, buff=0)
        t12 = mtx(r"12", WHITE, 30).move_to(b12)
        t8 = mtx(r"8", WHITE, 30).move_to(b8)
        tot = Brace(VGroup(b12, b8), UP, color=C_EFF)
        tt = mtx(r"\text{effort } 20\,\mathrm{N}", C_EFF, 32).next_to(tot, UP, buff=0.08)
        fr = am("friction", 24, color=C_FR, weight=BOLD).next_to(b8, DOWN, buff=0.12)
        self.play(FadeIn(b12), FadeIn(t12), GrowFromEdge(b8, LEFT), FadeIn(t8), GrowFromCenter(tot),
                  FadeIn(tt), run_time=c.t(0.16))
        c.until(self.at(c, "ቀሪውን"))
        self.sfx("ding", -10)
        self.play(Create(red), FadeIn(fr, shift=UP * 0.15), Indicate(b8, color=C_FR), run_time=c.t(0.16))
        # friction heat at the shaft
        heat = VGroup(*[Arc(radius=0.12 + 0.1 * j, start_angle=PI / 4, angle=PI / 2, arc_center=rig.P(0, 0) + UP * 0.1,
                            color=C_FR, stroke_width=3) for j in range(3)]).set_z_index(9)
        self.play(LaggedStart(*[FadeIn(h, scale=1.4) for h in heat], lag_ratio=0.3), run_time=max(0.3, c.left(0.4)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.real = self.regroup(real, rl, red, heat)
        self.forcebar = self.regroup(b12, b8, t12, t8, tot, tt, fr)

    def beat_ma(self, c):
        eq = MathTex(r"\mathrm{MA}", "=", r"\frac{\text{load}}{\text{effort}}", "=", r"\frac{60}{20}", "=", "3",
                     font_size=48 if PORTRAIT else 54)
        eq[0].set_color(C_EF), eq[6].set_color(C_EF)
        eq[4][0:2].set_color(C_LOAD), eq[4][3:5].set_color(C_EFF)
        eq.move_to(self.px(3.1, -1.6, -2.1))
        if PORTRAIT:
            self.play(FadeOut(self.forcebar), FadeOut(self.ideal_eq), run_time=c.t(0.06))
            self.remove(self.forcebar, self.ideal_eq)
            eq.move_to([L["cx"], -1.0, 0])
        self.play(Write(eq[:3]), run_time=c.t(0.25))
        c.until(self.at(c, "ስልሳ"))
        self.play(Write(eq[3:]), run_time=c.t(0.25))
        chip = self.chips_top([(r"\mathrm{VR} = 5", C_VR), (r"\mathrm{MA} = 3", C_EF)])
        self.sfx("ding", -10)
        self.play(Circumscribe(eq[6], color=C_EF), run_time=max(0.3, c.left(0.4)))
        self.play(FadeOut(self.chip), FadeIn(chip), run_time=max(0.2, c.left(0.6)))
        self.chip = chip
        self.ma_eq = eq

    def beat_eff(self, c):
        rig = self.rig
        olds = [self.forcebar, self.ideal_eq, self.ma_eq, self.ideal, self.real]
        gauge = self.gauge()
        eq = MathTex(r"\eta", "=", r"\frac{\mathrm{MA}}{\mathrm{VR}}", "=", r"\frac{3}{5}", "=", r"60\%",
                     font_size=48 if PORTRAIT else 54)
        eq[0].set_color(C_EF), eq[6].set_color(C_EF)
        eq.move_to(self.px(3.0, -1.35, -0.45))
        self.play(*[FadeOut(m) for m in olds], rig.arrow_on.animate.set_value(1), run_time=c.t(0.08))
        self.remove(*olds)
        self.play(FadeIn(gauge), run_time=c.t(0.08))
        self.add(self.g_parts["val"])
        self.play(Write(eq[:3]), run_time=c.t(0.2))
        c.until(self.at(c, "ሶስት"))
        self.play(Write(eq[3:5]), run_time=0.5)
        self.sfx("whoosh", -12)
        self.play(self.eta.animate.set_value(60), run_time=c.t(0.18), rate_func=smooth)
        self.sfx("ding", -6)
        self.play(Write(eq[5:]), Flash(self.g_parts["fill"].get_end(), color=C_EF, line_length=0.25),
                  run_time=max(0.4, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.eff_eq = eq
        self.gauge_grp = VGroup(gauge, self.g_parts["val"])

    def beat_work(self, c):
        """second view: work in vs work out bars (per unit of bucket rise)."""
        u = 0.05
        x0 = 0.6
        chip = self.chips_top([(r"\mathrm{VR} = 5", C_VR), (r"\mathrm{MA} = 3", C_EF), (r"\eta = 60\%", C_EF)])
        for m in self.gauge_grp.get_family():
            m.clear_updaters()
        self.play(FadeOut(self.eff_eq), FadeOut(self.gauge_grp), FadeOut(self.chip), FadeIn(chip), run_time=c.t(0.08))
        self.remove(self.eff_eq, self.gauge_grp, self.chip)
        self.chip = chip
        yI, yO = 1.6, 0.2
        bI = Rectangle(width=100 * u, height=0.5, fill_color=C_EFF, fill_opacity=0.8, stroke_width=0)
        bI.move_to([x0, yI, 0], aligned_edge=LEFT)
        bO = Rectangle(width=60 * u, height=0.5, fill_color=C_LOAD, fill_opacity=0.85, stroke_width=0)
        bO.move_to([x0, yO, 0], aligned_edge=LEFT)
        lost = Rectangle(width=40 * u, height=0.5, fill_color=C_FR, fill_opacity=0.25, stroke_color=C_FR,
                         stroke_width=2).next_to(bO, RIGHT, buff=0)
        lI = MathTex(r"W_{\text{in}} = 20\,\mathrm{N} \times 5 = 100", font_size=36, color=C_EFF).next_to(bI, UP, buff=0.1).align_to(bI, LEFT)
        lO = MathTex(r"W_{\text{out}} = 60\,\mathrm{N} \times 1 = 60", font_size=36, color=C_LOAD).next_to(bO, UP, buff=0.1).align_to(bO, LEFT)
        lf = am("friction", 22, color=C_FR, weight=BOLD).move_to(lost)
        c.until(self.at(c, "የገባው"))
        self.play(GrowFromEdge(bI, LEFT), FadeIn(lI), run_time=c.t(0.18))
        c.until(self.at(c, "የወጣው"))
        self.play(GrowFromEdge(bO, LEFT), FadeIn(lO), run_time=c.t(0.18))
        self.play(FadeIn(lost), FadeIn(lf), run_time=0.4)
        res = MathTex(r"\frac{60}{100}", "=", r"60\%", font_size=54)
        res[0][0:2].set_color(C_LOAD), res[0][3:].set_color(C_EFF), res[2].set_color(C_EF)
        res.move_to([3.1, -1.25, 0])
        self.sfx("ding", -8)
        self.play(Write(res), Indicate(self.chip[2], color=C_EF, scale_factor=1.1), run_time=max(0.4, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        f = 46 if PORTRAIT else 52
        l1 = MathTex(r"\text{kg}", r"\xrightarrow{\;\times g\;}", r"\text{N}", font_size=f)
        l1[0].set_color(C_LOAD), l1[1].set_color(C_ACC), l1[2].set_color(C_LOAD)
        l2 = MathTex(r"\eta", "=", r"\frac{\mathrm{MA}}{\mathrm{VR}}", r"\times 100\%", font_size=f + 6)
        l2[0].set_color(C_EF), l2[2].set_color(C_EF)
        l3 = am("efficiency = MA ÷ VR", 26, color=DIM)
        return [l2, l3] if short else [l1, l2]


VERDICT = {"A": True, "B": False, "C": False, "D": False}


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [mtx(r"40 \div 60", C_BAD, 34), am("cm ÷ N ?!", s, color=INK)],
            "C": [mtx(r"6\,\mathrm{kg} \neq 6\,\mathrm{N}", C_BAD, 34)],
            "D": [am("ከትክክለኛ ስሌት አይመጣም", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("percentage efficiency",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.left(0.85))
        with self.cue("q2") as c:
            c.until(self.at(c, "ኤፊሸንሲው"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("load") as c:
            self.clear(c.t(0.06))
            self.beat_load(c)
        with self.cue("turn") as c:
            self.beat_turn(c)
        with self.cue("vr") as c:
            self.beat_vr(c)
        with self.cue("ideal") as c:
            self.beat_ideal(c)
        with self.cue("real") as c:
            self.beat_real(c)
        with self.cue("ma") as c:
            self.beat_ma(c)
        with self.cue("eff") as c:
            self.beat_eff(c)
        with self.cue("work") as c:
            self.beat_work(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:
                r.set_opacity(1)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["load = 6 × 10 = 60 N",
                                "VR = 40 ÷ 8 = 5 · MA = 60 ÷ 20 = 3",
                                "efficiency = 3 ÷ 5 = 60%"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "collision · momentum")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("percentage efficiency",))
        with self.cue("tt_q") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_vr") as c:
            self.clear(0.3)
            rig = self.rig = self.rig_in(0.4)
            rig.llabel[0].become(mtx(r"60\,\mathrm{N}", C_LOAD, G["font"] + 4))
            rig.trail_on.set_value(1)
            self.sfx("whoosh", -12)
            t5 = self.at(c, "አምስት", early=-0.2)
            self.play(rig.th.animate.set_value(TURN), run_time=max(1.5, t5 - c.elapsed), rate_func=linear)
            rig.trails.clear_updaters()
            arc, wound, up = rig.trails
            lE = 5.6
            lL = lE / 5
            x0 = L["cx"] - lE / 2
            sE = Line([x0, -0.95, 0], [x0 + lE, -0.95, 0], color=C_EFF, stroke_width=8)
            tiles = VGroup(*[Line([x0 + j * lL, -1.45, 0], [x0 + (j + 1) * lL, -1.45, 0], color=C_LOAD,
                                  stroke_width=8, stroke_opacity=1 if j % 2 == 0 else 0.55) for j in range(5)])
            self.play(Transform(arc, sE), Transform(up, tiles[0]), FadeOut(wound), run_time=0.7)
            self.play(LaggedStart(*[TransformFromCopy(tiles[0], tiles[j]) for j in range(1, 5)], lag_ratio=0.2),
                      run_time=0.9)
            c.until(self.at(c, "ቬሎሲቲ"))
            eq = MathTex(r"\mathrm{VR}", "=", r"\frac{40}{8}", "=", "5", font_size=50)
            eq[0].set_color(C_VR), eq[4].set_color(C_VR)
            eq.move_to([L["cx"], -2.05, 0])
            self.sfx("ding", -8)
            self.play(Write(eq), run_time=max(0.4, c.left(0.6)))
            self.wait(max(1 / 30, c.left(0.5)))
            self.tt_vr = VGroup(arc, up, tiles, eq)
        with self.cue("tt_ma") as c:
            self.play(FadeOut(self.tt_vr), run_time=c.t(0.05))
            self.remove(self.tt_vr)
            chip = self.chips_top([(r"\mathrm{VR} = 5", C_VR)])
            e1 = MathTex(r"6 \times 10", "=", r"60\,\mathrm{N}", font_size=40)
            e1[0].set_color(C_LOAD), e1[2].set_color(C_LOAD)
            e2 = MathTex(r"\mathrm{MA}", "=", r"\frac{60}{20}", "=", "3", font_size=40)
            e2[0].set_color(C_EF), e2[4].set_color(C_EF)
            e2[2][0:2].set_color(C_LOAD), e2[2][3:5].set_color(C_EFF)
            fit(e1, 2.55), fit(e2, 2.55)
            e1.move_to([1.6, 1.1, 0])
            e2.move_to([1.6, 0.1, 0])
            self.play(FadeIn(chip), Write(e1), run_time=c.t(0.18))
            c.until(self.at(c, "ሜካኒካል"))
            self.play(Write(e2), run_time=c.t(0.15))
            gauge = self.gauge()
            c.until(self.at(c, "ሶስት ለ"))
            self.play(FadeIn(gauge), FadeIn(self.g_parts["val"]), run_time=0.3)
            self.sfx("whoosh", -12)
            self.play(self.eta.animate.set_value(60), run_time=max(0.6, c.left(0.5)), rate_func=smooth)
            self.sfx("ding", -6)
            self.play(Flash(self.g_parts["fill"].get_end(), color=C_EF, line_length=0.25), run_time=max(0.3, c.left(0.6)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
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
