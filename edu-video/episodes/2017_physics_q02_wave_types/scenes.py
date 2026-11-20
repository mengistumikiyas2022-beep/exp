"""2017 E.C. Physics · Question 2 — transverse vs longitudinal waves (answer C).

What the animation shows (numbers are for the picture only, the question gives none):
    * a rope of beads carrying a sine wave y = A·sin(2π(x/λ − f·t)) to the right (f = 0.5 Hz): a green arrow rides a
      crest, the yellow bead only goes up and down (its own trail is vertical) → vibration ⊥ wave → transverse.
      Crests and troughs are labelled on the rope.
    * a stadium "Mexican wave": every fan stands up and sits down in place while the bump runs along the row.
    * a slinky of coils pushed from the side: coil i sits at xᵢ + A·sin(2π(xᵢ/λ − f·t)), A·k ≈ 0.53 so the
      compressions are clearly visible; the green arrow rides a compression, the yellow coil only goes back and forth
      (horizontal trail) → vibration ∥ wave → longitudinal. Compressions/rarefactions labelled; a speaker = sound.
    * exam rule: the ⊥ sign is an upside-down T → T = Transverse; Longitudinal = along the line (∥).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (picture, symbols, subtitles)
C_TR = "#38BDF8"      # transverse                    -> blue
C_LG = "#FB923C"      # longitudinal                  -> orange
C_WAVE = "#4ADE80"    # direction the wave travels    -> green
C_PART = C_ACC        # the particle we follow / its vibration -> yellow
C_BEAD = "#CBD5E1"
C_ROPE = "#64748B"
SKIN = "#C68642"

_vs.SUB_COLOURS += [(r"\btransverse\b|\bTransverse\b|⊥", C_TR), (r"\blongitudinal\b|\bLongitudinal\b|∥", C_LG),
                    (r"\bcrests?\b|\btroughs?\b|\bcrest/trough\b", C_TR),
                    (r"\bcompressions?\b|\brarefactions?\b", C_LG), (r"\bwave\b", C_WAVE)]

F = 0.5   # Hz: one up-down (or back-forth) every 2 s

if PORTRAIT:
    G = dict(full=dict(x0=-3.1, x1=2.6, y0=1.2, n=15, A=0.85, lam=2.85, m=6),
             top=dict(x0=-3.1, x1=2.6, y0=3.1, n=15, A=0.65, lam=2.85, m=6),
             slk=dict(x0=-3.0, x1=2.6, y0=-0.35, n=18, A=0.25, lam=2.85, H=1.3, m=7),
             title_y=4.4, font=28, people=9, crowd_x=(-3.1, 2.5), crowd_y=0.4, pk=1.0, lbl_dy=0.95,
             bead=(0.1, 0.17), coil_w=(4, 8))
else:
    G = dict(full=dict(x0=-5.6, x1=5.4, y0=0.25, n=27, A=0.8, lam=3.65, m=10),
             top=dict(x0=-5.6, x1=5.4, y0=2.15, n=27, A=0.5, lam=3.65, m=10),
             slk=dict(x0=-5.5, x1=5.4, y0=-1.05, n=31, A=0.31, lam=3.65, H=1.0, m=11),
             title_y=3.2, font=30, people=12, crowd_x=(-5.3, 5.1), crowd_y=-1.75, pk=1.3, lbl_dy=1.5,
             bead=(0.075, 0.13), coil_w=(3, 6))


def tag(text, color, size=None):
    t = lat(text, size or G["font"], color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.3, height=t.height + 0.2, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.85)
    return VGroup(box, t.move_to(box))


def right_angle(corner, d1, d2, s=0.24, color=INK):
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
        [corner + d1 * s, corner + (d1 + d2) * s, corner + d2 * s])


class Wave:
    """Shared clock-driven wave: phase(x) = 2π(x/λ − f·t), so every crest/compression moves to +x."""

    def __init__(self, T, x0, x1, y0, n, A, lam, m, **_):
        self.T, self.x0, self.x1, self.y0, self.A, self.lam, self.m = T, x0, x1, y0, A, lam, m
        self.xs = np.linspace(x0, x1, n)
        # opacity is driven by trackers, never by .animate on the moving parts (that would freeze them mid-wave)
        self.op = ValueTracker(0.0)     # whole wave
        self.dim = ValueTracker(1.0)    # everything except the yellow particle

    def phase(self, x):
        return TAU * ((x - self.x0) / self.lam - F * self.T.get_value())

    def s(self, x):
        return self.A * np.sin(self.phase(x))

    def rider_x(self, ph0):
        """x of a point of fixed phase ph0 travelling right; wraps after a whole number of wavelengths."""
        span = self.lam * max(1, int((self.x1 - self.x0 - 0.2) / self.lam))
        u = (self.lam * ph0 / TAU + self.lam * F * self.T.get_value()) % span
        return self.x0 + u, min(1.0, u / 0.6, (span - u) / 0.6)

    def rider(self, ph0, y, length=1.0):
        def mk():
            x, a = self.rider_x(ph0)
            return Arrow([x - length / 2, y, 0], [x + length / 2, y, 0], buff=0, color=C_WAVE, stroke_width=8,
                         max_tip_length_to_length_ratio=0.35).set_opacity(max(0.0, a) * self.op.get_value()).set_z_index(9)
        return always_redraw(mk)


class Rope(Wave):
    def build(self):
        y = lambda x: self.y0 + self.s(x)
        op, dim = self.op.get_value, self.dim.get_value
        self.axis = DashedLine([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=DIM, stroke_width=2,
                               dash_length=0.08)
        self.axis.add_updater(lambda m: m.set_stroke(opacity=0.6 * op() * dim()))
        self.string = always_redraw(lambda: VMobject(stroke_color=C_ROPE, stroke_width=4,
                                                     stroke_opacity=op() * dim()).set_points_smoothly(
            [np.array([x, y(x), 0]) for x in np.linspace(self.x0, self.x1, 90)]))
        self.beads = VGroup()
        for i, x in enumerate(self.xs):
            big = i == self.m
            d = Dot(radius=G["bead"][1] if big else G["bead"][0], color=C_PART if big else C_BEAD).set_z_index(6 if big else 5)
            d.add_updater(lambda mob, x=x, big=big: mob.move_to([x, y(x), 0]).set_opacity(op() * (1 if big else dim())))
            self.beads.add(d)
        self.bead = self.beads[self.m]
        hand = VGroup(Rectangle(width=0.22, height=0.55, fill_color="#475569", fill_opacity=1, stroke_width=0),
                      RoundedRectangle(corner_radius=0.08, width=0.3, height=0.26, fill_color=SKIN, fill_opacity=1,
                                       stroke_color="#7C4A1E", stroke_width=2))
        hand[1].next_to(hand[0], RIGHT, buff=-0.04)
        hand.add_updater(lambda mob: mob.move_to([self.x0 - 0.28, y(self.x0), 0]).set_opacity(op()))
        self.hand = hand
        self.beads.update()
        hand.update()
        self.axis.update()
        self.body = VGroup(self.axis, self.string, self.beads, hand)
        return self

    def crest_rider(self, gap=0.35):
        return self.rider(TAU / 4, self.y0 + self.A + gap)


class Slinky(Wave):
    def __init__(self, T, H, **kw):
        super().__init__(T, **kw)
        self.H = H

    def build(self):
        op, dim = self.op.get_value, self.dim.get_value
        self.coils = VGroup()
        for i, x in enumerate(self.xs):
            big = i == self.m
            e = Ellipse(width=0.17, height=self.H, stroke_color=C_PART if big else "#94A3B8",
                        stroke_width=G["coil_w"][1] if big else G["coil_w"][0]).set_z_index(6 if big else 5)
            e.add_updater(lambda mob, x=x, big=big: mob.move_to([x + self.s(x), self.y0, 0]).set_stroke(
                opacity=op() * (1 if big else dim())))
            self.coils.add(e)
        self.coil = self.coils[self.m]
        self.spine = VGroup(*[Line([self.x0 - 0.1, self.y0 + k * self.H / 2, 0], [self.x1 + 0.1, self.y0 + k * self.H / 2, 0],
                                   color=DIM, stroke_width=1.5) for k in (-1, 1)])
        self.spine.add_updater(lambda m: m.set_stroke(opacity=0.35 * op()))
        plate = Rectangle(width=0.14, height=self.H + 0.3, fill_color="#94A3B8", fill_opacity=1, stroke_width=0)
        rod = Rectangle(width=0.5, height=0.1, fill_color="#94A3B8", fill_opacity=1, stroke_width=0).next_to(plate, LEFT, buff=0)
        fist = RoundedRectangle(corner_radius=0.08, width=0.28, height=0.3, fill_color=SKIN, fill_opacity=1,
                                stroke_color="#7C4A1E", stroke_width=2).next_to(rod, LEFT, buff=-0.02)
        self.piston = VGroup(plate, rod, fist)
        self.piston.add_updater(lambda mob: mob.move_to(
            [self.x0 + self.s(self.x0) - 0.2 - (mob.width - 0.14) / 2, self.y0, 0]).set_opacity(op()))
        self.coils.update()
        self.spine.update()
        self.piston.update()
        self.body = VGroup(self.spine, self.coils, self.piston)
        return self

    def comp_rider(self, gap=0.35):
        return self.rider(PI, self.y0 + self.H / 2 + gap)


def person(x, base, s, shirt, k=1.0):
    """a fan in a seat; s ∈ [0, 1]: 0 sitting, 1 standing with arms up."""
    k = float(k)
    seat = Rectangle(width=0.5 * k, height=0.22 * k, fill_color="#334155", fill_opacity=1, stroke_width=0)
    seat.move_to([x, base + 0.11 * k, 0])
    lift = 0.42 * s * k
    body = RoundedRectangle(corner_radius=0.1 * k, width=0.36 * k, height=0.55 * k, fill_color=shirt, fill_opacity=1,
                            stroke_width=0).move_to([x, base + (0.22 + 0.27) * k + lift, 0])
    head = Circle(radius=0.14 * k, fill_color=SKIN, fill_opacity=1, stroke_width=0).next_to(body, UP, buff=0.04 * k)
    a = (1 - s) * 2.6       # arm angle from straight up (radians)
    sh = body.get_top() + DOWN * 0.08 * k
    arms = VGroup(*[Line(sh + side * 0.16 * k, sh + side * 0.16 * k + 0.4 * k * np.array([side[0] * np.sin(a), np.cos(a), 0]),
                         stroke_width=6 * k, color=SKIN) for side in (LEFT, RIGHT)])
    return VGroup(seat, arms, body, head)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Physics · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ the clock that drives every wave
    def clock(self):
        if not hasattr(self, "T"):
            self.rate = ValueTracker(1.0)
            self.T = ValueTracker(0.0)
            self.T.add_updater(lambda m, dt: m.increment_value(dt * self.rate.get_value()))
            self.add(self.T, self.rate)
        return self.T

    def clear(self, rt=0.5, keep=()):
        trk = [m for m in self.mobjects if isinstance(m, ValueTracker)]
        super().clear(rt, keep=tuple(keep) + tuple(trk))

    def rope(self, where="full"):
        return Rope(self.clock(), **G[where]).build()

    def slinky(self):
        return Slinky(self.clock(), **G["slk"]).build()

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        rp = self.rope("full")
        title = am("ቢጫው ቅንጣት ወዴት ይሄዳል?", L["title"] - (14 if PORTRAIT else 8), weight=BOLD)
        fit(title).move_to([L["cx"], G["title_y"], 0])
        rider = rp.crest_rider()
        wl = lat("wave", G["font"], color=C_WAVE, weight=BOLD)
        wl.add_updater(lambda m: m.next_to(rider, UP, buff=0.05))
        q = lat("?", 64, color=C_PART, weight=BOLD)
        q.add_updater(lambda m: m.next_to(rp.bead, UR, buff=0.4))
        self.sfx("whoosh", -8)
        self.add(rp.body)
        self.play(rp.op.animate.set_value(1), FadeIn(title, shift=DOWN * 0.3), run_time=min(0.5, c.t(0.12)))
        self.add(rider)
        wl.update()
        self.play(FadeIn(wl), run_time=c.t(0.12 * f))
        c.until(c.onset(1, 0.45) - 0.1)
        q.update()
        self.sfx("pop", -10)
        self.play(FadeIn(q, scale=0.4), Flash(rp.bead, color=C_PART, line_length=0.2), run_time=c.t(0.12))
        cand = VGroup()
        for d in (UP, RIGHT):
            a = DoubleArrow(-d * 0.8, d * 0.8, buff=0, color=WHITE, stroke_width=6, tip_length=0.2,
                            max_tip_length_to_length_ratio=0.3).set_opacity(0.85).set_z_index(8)
            a.add_updater(lambda m: m.move_to(rp.bead.get_center()))
            cand.add(a)
        cand.update()
        self.play(GrowFromCenter(cand[0]), run_time=min(0.4, c.left(0.2)))
        self.play(GrowFromCenter(cand[1]), run_time=min(0.4, c.left(0.2)))
        self.play(Indicate(q, color=C_PART, scale_factor=1.4), run_time=max(1 / 30, c.left(0.7)))
        self.wait(max(1 / 30, c.left(0.8)))
        self.hook = VGroup(title, rp.body, rider, wl, q, cand)
        self.hook_rope = rp

    def beat_hook_words(self, c):
        items = [lat("transverse?", 34, color=C_TR, weight=BOLD), lat("longitudinal?", 34, color=C_LG, weight=BOLD),
                 MathTex(r"\parallel\,?", font_size=56), MathTex(r"\perp\,?", font_size=56)]
        chips = VGroup()
        for w in items:
            box = RoundedRectangle(corner_radius=0.15, width=max(w.width + 0.4, 1.3), height=0.8, stroke_color=DIM,
                                   stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
            chips.add(VGroup(box, w.move_to(box)))
        if PORTRAIT:
            chips.arrange_in_grid(2, 2, buff=0.25)
        else:
            chips.arrange(RIGHT, buff=0.35)
        rp = self.hook_rope
        chips.move_to([L["cx"], rp.y0 - rp.A - 0.75 - chips.height / 2, 0])
        fit(chips)
        for i, ch in enumerate(chips):
            c.until(c.onset(i, 0.06 + 0.17 * i))
            self.sfx("pop", -12)
            self.play(FadeIn(ch, shift=UP * 0.25, scale=0.8), run_time=min(0.35, c.left(0.3)))
        self.play(Wiggle(chips), run_time=max(1 / 30, c.left(0.6)))
        self.hook.add(chips)

    # ------------------------------------------------------------------ trap: A and C are mirror images
    def beat_trap(self, c):
        A, C = self.opts[0], self.opts[2]
        words = VGroup(*[self.phrase(r, w) for r in (A, C) for w in ("parallel", "perpendicular")])
        self.play(A[0].animate.set_stroke(C_ACC, width=5), C[0].animate.set_stroke(C_ACC, width=5),
                  self.opts[1].animate.set_opacity(0.35), self.opts[3].animate.set_opacity(0.35), run_time=c.t(0.12))
        c.until(c.onset(1, 0.3) - 0.1)
        unders = VGroup(*[Underline(w, color=C_ACC, stroke_width=5, buff=0.03) for w in words])
        self.play(words.animate.set_color(C_ACC), Create(unders), run_time=c.t(0.14))
        x = max(A[0].get_right()[0], C[0].get_right()[0]) + 0.12
        sw = CurvedDoubleArrow([x, A.get_y(), 0], [x, C.get_y(), 0], angle=-PI * 0.75, color=C_ACC, stroke_width=6,
                               tip_length=0.2)
        self.sfx("whoosh", -12)
        self.play(Create(sw), run_time=c.t(0.12))
        self.play(Wiggle(words[0:2]), Wiggle(words[2:4]), run_time=c.t(0.16))
        self.play(Indicate(sw, color=C_BAD, scale_factor=1.15), run_time=c.left(0.6))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("rope · stadium · slinky", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ transverse: the rope
    def beat_trans(self, c):
        rp = self.rp = self.rope("full")
        self.add(rp.body)
        self.play(rp.op.animate.set_value(1), run_time=c.t(0.1))
        rider = rp.crest_rider()
        wl = lat("wave", G["font"], color=C_WAVE, weight=BOLD)
        wl.add_updater(lambda m: m.next_to(rider, UP, buff=0.05))
        wl.update()
        c.until(c.onset(1, 0.3) - 0.1)
        self.add(rider)
        self.sfx("whoosh", -12)
        self.play(FadeIn(wl), run_time=c.t(0.08))
        # crest & trough: freeze the rope for a moment (slow-motion) and name them
        c.until(c.onset(2, 0.55) - 0.3)
        self.play(self.rate.animate.set_value(0), run_time=0.5)
        xs = np.linspace(rp.x0 + 1.0, rp.x1 - 0.6, 400)
        ys = [rp.s(x) for x in xs]
        xr_, _ = rp.rider_x(TAU / 4)
        ys = np.array(ys)
        crest = [x for x, a in zip(xs, ys) if a > rp.A * 0.995]
        xc = max(crest, key=lambda x: abs(x - xr_)) if crest else xs[int(np.argmax(ys))]
        trough = [x for x, a in zip(xs, ys) if a < -rp.A * 0.995]
        xt = min(trough, key=lambda x: abs(x - xc)) if trough else xs[int(np.argmin(ys))]
        lc = lat("crest", G["font"], color=C_TR, weight=BOLD).move_to([xc, rp.y0 + rp.A + 0.85, 0])
        lt = lat("trough", G["font"], color=C_TR, weight=BOLD).move_to([xt, rp.y0 - rp.A - 0.45, 0])
        dc = Dot([xc, rp.y0 + rp.A, 0], radius=0.1, color=C_TR).set_z_index(7)
        dt = Dot([xt, rp.y0 - rp.A, 0], radius=0.1, color=C_TR).set_z_index(7)
        self.sfx("pop", -10)
        self.play(FadeIn(dc, scale=2), FadeIn(lc, shift=DOWN * 0.15), run_time=0.4)
        c.until(c.onset(3, 0.8) - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(dt, scale=2), FadeIn(lt, shift=UP * 0.15), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.45)))
        self.play(FadeOut(VGroup(lc, lt, dc, dt)), self.rate.animate.set_value(1), run_time=c.left(0.8))
        self.rider, self.wl = rider, wl

    def beat_transP(self, c, build=False):
        if build:   # TikTok: the rope is born in this cue (top half, the slinky comes below it)
            rp = self.rp = self.rope("top")
            self.add(rp.body)
            self.play(rp.op.animate.set_value(1), run_time=c.t(0.06))
            self.rider = rp.crest_rider(0.25)
            self.add(self.rider)
        rp = self.rp
        # dim everything but the yellow bead; give it a fading trail of its own motion
        trail = TracedPath(rp.bead.get_center, stroke_color=C_PART, stroke_width=7, dissipating_time=0.7).set_z_index(5)
        self.add(trail)
        self.play(rp.dim.animate.set_value(0.35), Flash(rp.bead, color=C_PART, line_length=0.25),
                  run_time=c.t(0.12))
        x, y0, A = rp.xs[rp.m], rp.y0, rp.A
        c.until(c.onset(1, 0.3) - 0.1)
        vib = DoubleArrow([x, y0 - A - 0.15, 0], [x, y0 + A + 0.15, 0], buff=0, color=C_PART, stroke_width=6,
                          tip_length=0.18, max_tip_length_to_length_ratio=0.2).set_z_index(4)
        wav = Arrow([x, y0, 0], [x + 1.6, y0, 0], buff=0, color=C_WAVE, stroke_width=8,
                    max_tip_length_to_length_ratio=0.2).set_z_index(4)
        self.play(GrowFromCenter(vib), run_time=c.t(0.12))
        self.play(GrowArrow(wav), run_time=c.t(0.08))
        c.until(c.onset(2, 0.6) - 0.1)
        ra = right_angle(np.array([x, y0, 0]), RIGHT, UP, 0.26, C_TR).set_z_index(8)
        sym = MathTex(r"\perp", font_size=96, color=C_TR).set_stroke(C_TR, 2).set_z_index(8)
        name = tag("transverse", C_TR, G["font"] + 4).set_z_index(8)
        lab = VGroup(sym, name).arrange(RIGHT, buff=0.25).move_to([x + 0.9, y0 + A + G["lbl_dy"], 0])
        if lab.get_right()[0] > (2.85 if PORTRAIT else 6.8):
            lab.shift(LEFT * (lab.get_right()[0] - (2.85 if PORTRAIT else 6.8)))
        self.sfx("ding", -8)
        self.play(Create(ra), FadeIn(sym, scale=1.6), run_time=c.t(0.1))
        self.play(FadeIn(name, shift=LEFT * 0.2), Flash(np.array([x, y0, 0]), color=C_TR, line_length=0.3), run_time=c.t(0.1))
        self.wait(max(1 / 30, c.left(0.5)))
        self.play(rp.dim.animate.set_value(1), run_time=c.left(0.7))
        self.trans_marks = VGroup(vib, wav, ra, sym, name)
        self.trail_tr = trail

    # ------------------------------------------------------------------ playful: stadium Mexican wave
    def beat_stadium(self, c):
        self.clear(c.t(0.06))
        T = self.clock()
        n = G["people"]
        xa, xb = G["crowd_x"]
        xs = np.linspace(xa, xb, n)
        base = G["crowd_y"]
        v, sig, k = 2.2, 0.75, G["pk"]
        span = (xb - xa) + 4 * sig

        def lift(x, t):
            xc = xa - 2 * sig + (v * t) % span
            return float(np.exp(-((x - xc) / sig) ** 2))

        shirts = ["#EF4444", "#22C55E", "#3B82F6", "#A855F7", "#EC4899", "#14B8A6"]   # no yellow/orange: the yellow fan stands out
        j = n // 2 - 1
        steps = VGroup(*[Rectangle(width=xb - xa + 1.2, height=0.95 * k, fill_color=C_PANEL, fill_opacity=1,
                                   stroke_color="#1F2937", stroke_width=2).move_to([(xa + xb) / 2, base + (0.4 + 1.0 * r) * k, 0])
                         for r in (1, 0)])
        back = VGroup(*[always_redraw(lambda x=x, i=i: person(x + 0.4 * k, base + 1.0 * k, lift(x + 0.4 * k, T.get_value()),
                                                             shirts[(i + 3) % 6], 0.8 * k).set_opacity(0.55))
                        for i, x in enumerate(xs)])
        front = VGroup(*[always_redraw(lambda x=x, i=i: person(x, base, lift(x, T.get_value()),
                                                              C_PART if i == j else shirts[i % 6], k))
                         for i, x in enumerate(xs)])
        title = am("ስታዲየም · Mexican wave", L["title"] - 20, weight=BOLD).move_to([L["cx"], G["title_y"], 0])
        fit(title)
        self.play(FadeIn(steps), FadeIn(back), FadeIn(front), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.1))

        def mk_rider():
            xc = xa - 2 * sig + (v * T.get_value()) % span
            a = max(0.0, min(1.0, (xc - xa + 0.5) / 0.8, (xb + 0.5 - xc) / 0.8))
            y = base + 2.45 * k + 0.25
            return Arrow([xc - 0.6, y, 0], [xc + 0.6, y, 0], buff=0, color=C_WAVE, stroke_width=9,
                         max_tip_length_to_length_ratio=0.35).set_opacity(a).set_z_index(9)
        rider = always_redraw(mk_rider)
        self.add(rider)
        self.sfx("whoosh", -10)
        c.until(c.onset(1, 0.35) - 0.1)
        xj = xs[j] + 0.4 * k
        vib = DoubleArrow([xj, base + 0.75 * k, 0], [xj, base + 1.65 * k, 0], buff=0, color=C_PART, stroke_width=7,
                          tip_length=0.2, max_tip_length_to_length_ratio=0.25).set_z_index(9)
        stay = Line([xs[j] - 0.3 * k, base - 0.06, 0], [xs[j] + 0.3 * k, base - 0.06, 0], color=C_PART, stroke_width=8)
        self.play(GrowFromCenter(vib), Create(stay), run_time=c.t(0.12))
        c.until(c.onset(2, 0.6) - 0.1)
        self.sfx("pop", -10)
        self.play(Indicate(vib, color=C_PART, scale_factor=1.25), run_time=c.t(0.1))
        c.until(c.onset(3, 0.8) - 0.1)
        self.sfx("ding", -10)
        self.play(Indicate(rider, color=C_WAVE, scale_factor=1.3), run_time=c.left(0.5))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ longitudinal: the slinky
    def beat_long(self, c):
        self.clear(c.t(0.06))
        rp = self.rp = self.rope("top")
        rtag = tag("transverse", C_TR).next_to([rp.x0 - 0.3, rp.y0 + rp.A + 0.15, 0], UR, buff=0).set_z_index(8)
        self.add(rp.body)
        self.play(rp.op.animate.set_value(0.45), FadeIn(rtag), run_time=c.t(0.08))
        sk = self.sk = self.slinky()
        self.sfx("whoosh", -10)
        self.add(sk.body)
        self.play(sk.op.animate.set_value(1), run_time=c.t(0.1))
        c.until(c.onset(1, 0.35) - 0.1)
        rider = sk.comp_rider()
        wl = lat("wave", G["font"], color=C_WAVE, weight=BOLD)
        wl.add_updater(lambda m: m.next_to(rider, UP, buff=0.05))
        wl.update()
        self.add(rider)
        self.play(FadeIn(wl), run_time=c.t(0.08))
        c.until(c.onset(2, 0.65) - 0.1)
        self.play(Flash(sk.piston.get_center(), color=C_PART, line_length=0.3, num_lines=10), run_time=c.t(0.12))
        self.wait(max(1 / 30, c.left(0.6)))
        self.rtag, self.sk_rider, self.sk_wl = rtag, rider, wl

    def beat_longP(self, c, build=False):
        if build:   # TikTok: dim the rope above, push the slinky in below it
            rp = self.rp
            if hasattr(self, "trans_marks"):
                self.play(FadeOut(self.trans_marks), run_time=0.3)
            rtag = tag("transverse", C_TR).next_to([rp.x0 - 0.3, rp.y0 + rp.A + 0.45, 0], UR, buff=0).set_z_index(8)  # above the rider
            self.play(rp.op.animate.set_value(0.4), FadeIn(rtag), run_time=c.t(0.05))
            sk = self.sk = self.slinky()
            self.sfx("whoosh", -10)
            self.add(sk.body)
            self.play(sk.op.animate.set_value(1), run_time=c.t(0.06))
            self.sk_rider = sk.comp_rider(0.25)
            self.add(self.sk_rider)
            self.rtag = rtag
        sk = self.sk
        trail = TracedPath(sk.coil.get_center, stroke_color=C_PART, stroke_width=8, dissipating_time=0.7).set_z_index(7)
        self.add(trail)
        self.play(sk.dim.animate.set_value(0.35),
                  Flash(sk.coil, color=C_PART, line_length=0.25), run_time=c.t(0.1))
        x, y0, A, H = sk.xs[sk.m], sk.y0, sk.A, sk.H
        c.until(c.onset(1, 0.3) - 0.1)
        vib = DoubleArrow([x - A - 0.15, y0 - H / 2 - 0.25, 0], [x + A + 0.15, y0 - H / 2 - 0.25, 0], buff=0, color=C_PART,
                          stroke_width=6, tip_length=0.16, max_tip_length_to_length_ratio=0.25).set_z_index(8)
        wav = Arrow([x - A - 0.15, y0 - H / 2 - 0.6, 0], [x + 1.4, y0 - H / 2 - 0.6, 0], buff=0, color=C_WAVE,
                    stroke_width=8, max_tip_length_to_length_ratio=0.2).set_z_index(8)
        self.play(GrowFromCenter(vib), run_time=c.t(0.12))
        self.play(GrowArrow(wav), run_time=c.t(0.08))
        c.until(c.onset(2, 0.6) - 0.1)
        sym = MathTex(r"\parallel", font_size=96, color=C_LG).set_stroke(C_LG, 2).set_z_index(8)
        name = tag("longitudinal", C_LG, G["font"] + 4).set_z_index(8)
        lab = VGroup(sym, name).arrange(RIGHT, buff=0.2).next_to(VGroup(vib, wav), RIGHT, buff=0.3)
        xmax = 2.85 if PORTRAIT else 6.8
        if lab.get_right()[0] > xmax:   # 9:16: no room on the right → the free strip between rope and slinky
            lab.move_to([L["cx"], y0 + H / 2 + 1.0, 0])
        self.sfx("ding", -8)
        self.play(FadeIn(sym, scale=1.6), run_time=c.t(0.1))
        self.play(FadeIn(name, shift=LEFT * 0.2), Flash(sym, color=C_LG, line_length=0.3), run_time=c.t(0.1))
        if build:   # TikTok: both worlds side by side — ⊥ up there, ∥ down here
            self.play(self.rp.op.animate.set_value(1), Indicate(self.rtag, color=C_TR), run_time=c.left(0.5))
        self.wait(max(1 / 30, c.left(0.5)))
        self.long_marks = VGroup(vib, wav, sym, name)
        self.trail_lg = trail

    def beat_comp(self, c):
        sk = self.sk
        self.play(FadeOut(self.long_marks), sk.dim.animate.set_value(1), run_time=c.t(0.06))
        self.play(self.rate.animate.set_value(0), run_time=0.5)
        # where are the coils densest / sparsest right now?
        pos = np.array([x + sk.s(x) for x in sk.xs])
        gaps = np.diff(pos)
        mid = (pos[:-1] + pos[1:]) / 2
        ok = (mid > sk.x0 + 0.3 * (sk.x1 - sk.x0)) & (mid < sk.x1 - 0.15 * (sk.x1 - sk.x0))
        xc = mid[ok][int(np.argmin(gaps[ok]))]
        xr = mid[ok][int(np.argmax(gaps[ok]))]
        y = sk.y0 - sk.H / 2 - 0.1
        yu = sk.y0 + sk.H / 2 + 0.1
        bc = Brace(Line([xc - 0.45, y, 0], [xc + 0.45, y, 0]), DOWN, color=C_LG, buff=0.02)
        br = Brace(Line([xr - 0.55, yu, 0], [xr + 0.55, yu, 0]), UP, color=INK, buff=0.02)
        lc = lat("compression", G["font"] - 4, color=C_LG, weight=BOLD).next_to(bc, DOWN, buff=0.06)
        lr = lat("rarefaction", G["font"] - 4, color=INK, weight=BOLD).next_to(br, UP, buff=0.06)
        self.play(FadeOut(self.sk_rider), FadeOut(self.sk_wl), run_time=0.2)
        self.sfx("pop", -10)
        self.play(GrowFromCenter(bc), FadeIn(lc), run_time=0.45)
        c.until(c.onset(1, 0.3) - 0.1)
        self.sfx("pop", -10)
        self.play(GrowFromCenter(br), FadeIn(lr), run_time=0.45)
        c.until(c.onset(2, 0.6) - 0.3)
        # the push becomes a loudspeaker: sound is exactly this wave, in air
        spk = VGroup(Rectangle(width=0.32, height=0.5, fill_color="#94A3B8", fill_opacity=1, stroke_width=0),
                     Polygon([0.16, 0.25, 0], [0.6, 0.55, 0], [0.6, -0.55, 0], [0.16, -0.25, 0], fill_color="#CBD5E1",
                             fill_opacity=1, stroke_width=0))
        spk.move_to(sk.piston.get_center()).shift(LEFT * 0.15)
        waves = VGroup(*[Arc(radius=0.3 + 0.2 * k, start_angle=-0.6, angle=1.2, color=C_LG, stroke_width=4)
                         .move_to(spk.get_right() + RIGHT * (0.12 + 0.14 * k)) for k in range(3)])
        stag = tag("sound = longitudinal", C_LG, G["font"] - 2)
        stag.next_to(sk.spine[0], DOWN, buff=0.3).align_to(sk.spine[0], LEFT).shift(RIGHT * 0.3)
        self.play(FadeOut(VGroup(bc, br, lc, lr)), self.rate.animate.set_value(1), run_time=0.4)
        sk.piston.suspend_updating()
        self.sfx("sparkle", -12)
        self.play(FadeTransform(sk.piston, spk), FadeIn(stag, shift=UP * 0.2), FadeIn(self.sk_rider), run_time=c.t(0.12))
        self.play(LaggedStart(*[Create(w) for w in waves], lag_ratio=0.3), run_time=c.t(0.12))
        self.play(Indicate(stag, color=C_LG), run_time=c.left(0.6))

    # ------------------------------------------------------------------ answer helpers
    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        hits = {0: ("parallel", "perpendicular"), 1: ("string", "sound"), 3: ("crests", "compressions")}
        for idx, (i, ws) in zip((0, 2, 5), hits.items()):
            c.until(c.onset(idx, {0: 0.04, 2: 0.25, 5: 0.68}[idx]))
            g = VGroup(*[self.phrase(self.opts[i], w) for w in ws])
            self.play(Indicate(marks[i], color=C_BAD, scale_factor=1.4), self.opts[i].animate.set_opacity(1),
                      g.animate.set_color(C_BAD), run_time=0.45)
            self.play(Wiggle(g), run_time=0.45)
            self.play(self.opts[i].animate.set_opacity(0.45), run_time=0.25)
        self.wait(max(0, c.left(0.3)))

    def beat_rule(self, c, short=False):
        """the ⊥ sign flips over into the T of Transverse; Longitudinal = along the line (∥)."""
        fs = 52 if PORTRAIT else 64
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        perp = MathTex(r"\perp", font_size=fs * 2.2, color=C_TR).set_stroke(C_TR, 3)
        ar = MathTex(r"\rightarrow", font_size=fs * 1.4, color=DIM)
        word = lat("Transverse", fs, color=C_TR, weight=BOLD)
        tee = perp.copy().rotate(PI)
        tee.scale_to_fit_height(word[0].height * 1.05)
        rest = word[1:]
        tee.next_to(rest, LEFT, buff=0.04).align_to(rest, DOWN)
        row1 = VGroup(perp, ar, VGroup(tee, rest)).arrange(RIGHT, buff=0.35)
        par = MathTex(r"\parallel", font_size=fs * 2.0, color=C_LG)
        ar2 = MathTex(r"\rightarrow", font_size=fs * 1.4, color=DIM)
        w2 = VGroup(lat("Longitudinal", fs, color=C_LG, weight=BOLD), lat("(along the line)", fs - 22, color=DIM))
        w2.arrange(DOWN, buff=0.08)
        row2 = VGroup(par, ar2, w2).arrange(RIGHT, buff=0.35)
        rows = (VGroup(row1) if short else VGroup(row1, row2)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        content = VGroup(head, rows).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        card = VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        tee_end = tee.copy()
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(c.onset(1, 0.12) - 0.1)
        self.play(FadeIn(perp, scale=1.5), run_time=c.t(0.1))
        if not short:   # TikTok cue is short: flip right away
            c.until(c.onset(2, 0.3) - 0.1)
        flip = perp.copy()
        self.add(flip)
        self.play(FadeIn(ar), flip.animate.scale_to_fit_height(tee_end.height), run_time=0.3)
        self.play(Rotate(flip, PI, about_point=(flip.get_center() + tee_end.get_center()) / 2), run_time=0.7)
        self.play(flip.animate.move_to(tee_end), run_time=0.15)
        self.sfx("ding", -8)
        self.play(FadeIn(rest, shift=LEFT * 0.2), run_time=0.4)
        self.play(Circumscribe(VGroup(flip, rest), color=C_TR), run_time=0.7)
        if short:
            self.play(Indicate(perp, color=C_TR), run_time=c.left(0.5))
            self.wait(max(1 / 30, c.left(0.5)))
            return
        c.until(c.onset(4, 0.75) - 0.1)
        self.play(FadeIn(par, scale=1.5), FadeIn(ar2), FadeIn(w2, shift=LEFT * 0.2), run_time=min(0.6, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.4)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}


def color_stem(scene):
    if len(scene.q_hl) >= 2:
        scene.q_hl[0].set_color(C_TR)
        scene.q_hl[1].set_color(C_LG)


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_words(c)
        with self.cue("intro") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("transverse", "longitudinal"))
        color_stem(self)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(c.onset(1, 0.2))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Indicate(self.q_hl, scale_factor=1.1), run_time=c.left(0.7))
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
        with self.cue("trans") as c:
            self.beat_trans(c)
        with self.cue("transP") as c:
            self.beat_transP(c)
        with self.cue("stadium") as c:
            self.beat_stadium(c)
        with self.cue("long") as c:
            self.beat_long(c)
        with self.cue("longP") as c:
            self.beat_longP(c)
        with self.cue("comp") as c:
            self.beat_comp(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3 · apparent weight")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c, f=0.6)
        self.build_question(Q, highlight=("transverse", "longitudinal"))
        color_stem(self)
        with self.cue("tt_q") as c:
            self.hook.suspend_updating()
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for i, row in enumerate(self.opts):
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.09))
            self.play(Indicate(self.q_hl, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("transP") as c:
            self.clear(0.3)
            self.beat_transP(c, build=True)
        with self.cue("longP") as c:
            self.beat_longP(c, build=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c, short=True)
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
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
