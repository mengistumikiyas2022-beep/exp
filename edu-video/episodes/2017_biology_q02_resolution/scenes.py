"""2017 E.C. Biology · Question 2 — two close pen dots look separate under a microscope: resolution (answer A).

What the animation shows (numbers are for the picture only, the question gives none):
    * the microscope's field of view is a LIVE image: each ink dot is drawn as a real Airy disk
      I(r) = (2·J1(v)/v)², v = 3.8317·r/r0, so a point becomes a blurry disc of radius r0 (r0 = blur = d_min).
      Two dots: I = I(r1) + I(r2). Under the view a brightness profile along the dashed line shows one hump or two.
    * live readouts: magnification (×40 → ×100), gap between the dots d, resolution limit d_min, and a verdict chip
      "d < d_min → 1 blob" / "d > d_min → 2 dots" (Rayleigh criterion; a cyan dashed ring of radius d_min sits
      around the left dot: the second dot inside the ring = one blob).
    * magnification (zoom ×2.5) scales the gap AND the blur → still one blob (empty magnification).
      resolution (d_min 0.10 → 0.02 mm) shrinks the blur only → a gap opens → two dots.
    * analogy: a car's two headlights far away merge into one light; as the car comes closer they separate
      (the eye's blur stays the same size, the gap grows).
    * why not B / C / D: zoom just enlarges the blob; a stain drop only recolours it; mounting = putting the specimen
      on a slide under a cover slip (preparation).
    * exam rule: magnification → BIGGER · resolution → SEPARATE.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402
from scipy.special import j1  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (picture, readouts, subtitles)
C_RES = "#22D3EE"     # resolution / d_min / blur ring  -> cyan
C_MAG = "#FB923C"     # magnification                    -> orange
C_STAIN = "#C084FC"   # staining                         -> purple
C_MOUNT = "#94A3B8"   # mounting                         -> slate
C_GAP = INK           # the real gap d between the dots  -> white
PAPER = np.array([244, 238, 224], dtype=float)
INK_RGB = np.array([28, 52, 140], dtype=float)
STAIN_RGB = np.array([126, 34, 206], dtype=float)
LIGHT_RGB = np.array([255, 241, 196], dtype=float)

_vs.SUB_COLOURS += [(r"\b[Rr]esolution\b|\bresolving power\b", C_RES), (r"\bmagnification\b|ማጉላት", C_MAG),
                    (r"\bstaining\b", C_STAIN), (r"\bmounting\b", C_MOUNT)]

D0 = 0.05        # mm: gap between the two pen dots (sep = 1)
MAG0 = 40        # the ×40 objective at Z = 1

if PORTRAIT:
    G = dict(view=(-0.3, 2.45), R=1.85, N=300, graph=(-0.3, -0.15), gw=5.6, gh=0.95, title_y=4.75, font=26,
             read_y=-1.2, chip=(-0.3, -1.9), hook_view=(-0.3, 2.2), hook_R=1.9, hook_chips=-1.55)
else:
    G = dict(view=(-3.45, 0.35), R=2.2, N=340, graph=(3.35, 1.8), gw=5.6, gh=1.35, title_y=3.3, font=28,
             read_y=-0.6, chip=(3.35, -2.25), hook_view=(0.0, 0.55), hook_R=2.05, hook_chips=-2.05)


def airy(u):
    v = 3.8317 * np.maximum(u, 1e-6)
    return (2 * j1(v) / v) ** 2


def tag(text, color, size=None, maker=None):
    t = (maker or lat)(text, size or G["font"], color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
    return VGroup(box, t.move_to(box))


def chip(parts, color):
    """a verdict chip: MathTex / Text parts in a row, coloured frame."""
    row = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.16, width=row.width + 0.45, height=max(row.height + 0.3, 0.72),
                           stroke_color=color, stroke_width=4, fill_color="#10141C", fill_opacity=0.95)
    return VGroup(box, row.move_to(box))


class Scope:
    """The microscope's field of view: a live image of two ink dots, each blurred into an Airy disk.

    Trackers: Z (magnification factor, ×40·Z), dmin (resolution limit in mm = blur radius), sep (gap = sep·D0 mm),
    tint (0 ink blue → 1 stain purple), op (opacity). Screen scale K = 4.8·R units per mm at Z = 1."""

    def __init__(self, center, R, N=None, Z=1.0, dmin=0.10, sep=1.0, light=False):
        self.c = np.array([center[0], center[1], 0.0])
        self.R, self.N, self.K = R, N or G["N"], 4.8 * R
        self.Z, self.dmin, self.sep = ValueTracker(Z), ValueTracker(dmin), ValueTracker(sep)
        self.tint, self.op = ValueTracker(0.0), ValueTracker(0.0)
        xs = np.linspace(-R, R, self.N)
        self.X, self.Y = np.meshgrid(xs, -xs)
        self.mask = np.clip((R - np.hypot(self.X, self.Y)) / (2.2 * R / self.N) + 0.5, 0, 1)
        self.dot_r = 0.05 * R

    # ---------------------------------------------------------------- the physics
    def r0(self):
        return float(np.hypot(self.Z.get_value() * self.dmin.get_value() * self.K, self.dot_r))

    def h(self):
        return self.Z.get_value() * self.sep.get_value() * D0 * self.K / 2

    def gap(self):
        return self.sep.get_value() * D0

    def resolved(self):
        return self.gap() >= self.dmin.get_value() - 1e-9

    def field(self, X, Y):
        r0, h = self.r0(), self.h()
        return airy(np.hypot(X + h, Y) / r0) + airy(np.hypot(X - h, Y) / r0)

    def pixels(self, op=None):
        a = np.clip(self.field(self.X, self.Y), 0, 1) ** 0.6
        t = self.tint.get_value()
        ink = (1 - t) * INK_RGB + t * STAIN_RGB
        rgb = PAPER * (1 - a[..., None]) + ink * a[..., None]
        alpha = self.mask * (self.op.get_value() if op is None else op) * 255
        return np.dstack([rgb, alpha]).astype(np.uint8)

    # ---------------------------------------------------------------- mobjects
    def build(self, ring=True, cut=False, bracket=False):
        self.img = ImageMobject(self.pixels()).set_height(2 * self.R).move_to(self.c)
        self.img.add_updater(lambda m: setattr(m, "pixel_array", self.pixels()))
        op = self.op.get_value
        self.rim = Circle(radius=self.R, stroke_color="#CBD5E1", stroke_width=7).move_to(self.c)
        self.rim.add_updater(lambda m: m.set_stroke(opacity=op()))
        self.rim2 = Circle(radius=self.R + 0.12, stroke_color="#334155", stroke_width=10).move_to(self.c)
        self.rim2.add_updater(lambda m: m.set_stroke(opacity=op()))
        self.body = Group(self.img, self.rim2, self.rim)
        if cut:
            self.cut = DashedLine(self.c + LEFT * self.R, self.c + RIGHT * self.R, color="#64748B", stroke_width=2.5,
                                  dash_length=0.1)
            self.cut.add_updater(lambda m: m.set_stroke(opacity=0.8 * op()))
            self.body.add(self.cut)
        if ring:
            self.ring = always_redraw(self._ring)
            self.body.add(self.ring)
        if bracket:
            self.brk = always_redraw(self._bracket)
            self.body.add(self.brk)
        self.body.update()
        return self

    def _ring(self):
        r0, h = self.r0(), self.h()
        fade = np.clip((self.R - 0.08 - (r0 + h)) / 0.35, 0, 1) * op_of(self, "ring_op")
        circ = Circle(radius=r0, stroke_color=C_RES, stroke_width=3.5).move_to(self.c + LEFT * h)
        return DashedVMobject(circ, num_dashes=26).set_stroke(opacity=fade * self.op.get_value()).set_z_index(3)

    def _bracket(self):
        h, y = self.h(), self.c[1] - 0.62 * self.R
        a, b = self.c + LEFT * h + UP * (y - self.c[1]), self.c + RIGHT * h + UP * (y - self.c[1])
        col = "#1E293B"
        g = VGroup(Line(a, b, color=col, stroke_width=3), Line(a + UP * 0.1, a + DOWN * 0.1, color=col, stroke_width=3),
                   Line(b + UP * 0.1, b + DOWN * 0.1, color=col, stroke_width=3))
        lab = MathTex("d", font_size=34, color=col).next_to(g, DOWN, buff=0.06)
        fade = np.clip((h - 0.12) / 0.15, 0, 1) * op_of(self, "brk_op")
        return VGroup(g, lab).set_opacity(fade * self.op.get_value()).set_z_index(3)

    def graph(self, center, W, H, caption=True):
        """brightness (ink) profile along the dashed line through both dots, normalised to its own peak."""
        c = np.array([center[0], center[1], 0.0])
        xs = np.linspace(-self.R, self.R, 241)
        base = Line(c + LEFT * W / 2 + DOWN * H / 2, c + RIGHT * W / 2 + DOWN * H / 2, color=DIM, stroke_width=2.5)
        op = self.op.get_value

        def curve():
            I = self.field(xs, 0 * xs)
            I = I / max(I.max(), 1e-9)
            pts = [c + np.array([x / self.R * W / 2, -H / 2 + 0.95 * H * i, 0]) for x, i in zip(xs, I)]
            line = VMobject(stroke_color=INK, stroke_width=4).set_points_as_corners(pts)
            fill = VMobject(stroke_width=0, fill_color="#60A5FA", fill_opacity=0.18 * op()).set_points_as_corners(
                [pts[0]] + pts + [pts[-1], pts[0]])
            return VGroup(fill, line.set_stroke(opacity=op()))
        cur = always_redraw(curve)
        base.add_updater(lambda m: m.set_stroke(opacity=op()))
        g = VGroup(base, cur)
        if caption:
            cap = lat("ink along the dashed line", 20, color=DIM).next_to(base, DOWN, buff=0.12)
            cap.add_updater(lambda m: m.set_opacity(op()))
            g.add(cap)
        g.update()
        return g


def op_of(obj, name):
    t = getattr(obj, name, None)
    return 1.0 if t is None else t.get_value()


def snapshot(R, Z=1.0, dmin=0.10, sep=1.0, tint=0.0, N=160):
    """a static field-of-view picture (cards, thumbnails of the idea)."""
    s = Scope((0, 0), R, N=N, Z=Z, dmin=dmin, sep=sep)
    s.tint.set_value(tint)
    img = ImageMobject(s.pixels(op=1.0)).set_height(2 * R)
    rim = Circle(radius=R, stroke_color="#CBD5E1", stroke_width=5)
    return Group(img, rim)


def magnifier(color=C_MAG, s=1.0):
    lens = Circle(radius=0.26, stroke_color=color, stroke_width=6, fill_color=color, fill_opacity=0.12)
    handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + 0.3 * (RIGHT + DOWN), color=color,
                  stroke_width=9)
    return VGroup(lens, handle).scale(s)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def clear(self, rt=0.5, keep=()):
        trk = [m for m in self.mobjects if isinstance(m, ValueTracker)]
        super().clear(rt, keep=tuple(keep) + tuple(trk))

    def set_title(self, text, rt=0.4, color=INK):
        t = am(text, G["font"] + 12, weight=BOLD, color=color)
        fit(t).move_to([L["cx"], G["title_y"], 0])
        if getattr(self, "title", None) is not None and self.title in self.mobjects:
            self.play(FadeOut(self.title, shift=UP * 0.2), FadeIn(t, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(t, shift=DOWN * 0.2), run_time=rt)
        self.title = t

    def tween(self, *anims, rt=1.0, rf=smooth):
        self.play(*anims, run_time=max(1 / 30, rt), rate_func=rf)

    # ------------------------------------------------------------------ hook: one blob → two dots
    def beat_hook(self, c):
        sc = Scope(G["hook_view"], G["hook_R"], Z=1.0, dmin=0.10, sep=1.0).build(ring=False)
        title = am("1 ወይስ 2?", L["title"] + (4 if PORTRAIT else 10), weight=BOLD)
        title.move_to([L["cx"], G["title_y"] + (0 if PORTRAIT else 0.05), 0])
        self.add(sc.body)
        self.sfx("whoosh", -8)
        self.play(sc.op.animate.set_value(1), FadeIn(title, shift=DOWN * 0.3), run_time=min(0.45, c.t(0.08)))
        one = tag("1 ?", C_BAD, 40)
        if PORTRAIT:
            one.next_to(sc.rim2, DOWN, buff=0.25)
        else:
            one.next_to(sc.rim2, RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(FadeIn(one, scale=0.5), run_time=0.3)
        c.until(c.onset(1, 0.33) - 0.05)
        self.sfx("sparkle", -10)
        self.tween(sc.dmin.animate.set_value(0.02), sc.Z.animate.set_value(1.8), FadeOut(one), rt=min(1.3, c.t(0.2)))
        two = tag("2 !", C_GOOD, 40).move_to(one)
        self.sfx("pop", -8)
        self.play(FadeIn(two, scale=1.6), Flash(sc.c, color=C_GOOD, line_length=0.35, num_lines=14), run_time=0.4)
        c.until(c.onset(2, 0.62) - 0.05)
        chips = VGroup(tag("magnification ?", C_MAG, 32), tag("resolution ?", C_RES, 32)).arrange(RIGHT, buff=0.4)
        fit(chips).move_to([L["cx"], G["hook_chips"], 0])
        for ch in chips:
            self.sfx("pop", -12)
            self.play(FadeIn(ch, shift=UP * 0.25, scale=0.8), run_time=min(0.35, c.left(0.3)))
        self.play(Wiggle(chips), run_time=max(1 / 30, c.left(0.7)))
        self.hook = Group(title, sc.body, two, chips)

    def end_hook(self, c, rt):
        for m in self.hook:
            m.suspend_updating()
        self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=rt)
        self.remove(*self.hook)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_ACC)

    def beat_opts(self, c):
        for i, row in enumerate(self.opts):
            c.until(c.onset(i, 0.02 + 0.24 * i) - 0.05)
            self.sfx("pop", -14)
            col = (C_RES, C_MAG, C_STAIN, C_MOUNT)[i]
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(col, width=4), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.35)
        self.wait(max(1 / 30, c.left(0.5)))
        self.play(*[r[0].animate.set_stroke(DIM, width=2.5) for r in self.opts], run_time=c.left(0.6))

    def beat_trap(self, c):
        B = self.opts[1]
        self.play(B[0].animate.set_stroke(C_MAG, width=6), B[2].animate.set_color(C_MAG),
                  *[self.opts[j].animate.set_opacity(0.4) for j in (0, 2, 3)], run_time=c.t(0.1))
        c.until(c.onset(1, 0.3) - 0.1)
        mg = magnifier(C_MAG, 1.1).move_to(B[0].get_right() + LEFT * 2.2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(mg, scale=0.4), run_time=0.35)
        self.play(mg.animate.scale(1.5), rate_func=there_and_back, run_time=0.6)
        c.until(c.onset(2, 0.6) - 0.1)
        q = lat("?", 64, color=C_BAD, weight=BOLD).next_to(mg, RIGHT, buff=0.3)
        self.sfx("boing", -10)
        self.play(FadeIn(q, scale=0.4), run_time=0.3)
        self.play(Wiggle(VGroup(mg, q)), run_time=max(1 / 30, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("blur · magnification · resolution", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the lab: view + profile + readouts
    def build_lab(self, Z=1.0, dmin=0.10, sep=1.0, portrait_row=PORTRAIT):
        sc = self.sc = Scope(G["view"], G["R"], Z=Z, dmin=dmin, sep=sep).build(ring=True, cut=True, bracket=True)
        gr = self.gr = sc.graph(G["graph"], G["gw"], G["gh"], caption=not PORTRAIT)
        fs = G["font"]
        # readouts (live)
        mag_l = lat("magnification", fs, color=C_MAG)
        mag_n = Integer(MAG0, font_size=fs * 1.5, color=C_MAG)
        mag_x = MathTex(r"\times", font_size=fs * 1.5, color=C_MAG)
        dm_l = MathTex(r"d_{\min}", font_size=fs * 1.6, color=C_RES)
        dm_n = DecimalNumber(dmin, num_decimal_places=2, font_size=fs * 1.5, color=C_RES)
        dm_u = lat("mm", fs, color=C_RES)
        d_l = MathTex("d", font_size=fs * 1.6, color=C_GAP)
        d_n = DecimalNumber(sep * D0, num_decimal_places=2, font_size=fs * 1.5, color=C_GAP)
        d_u = lat("mm", fs, color=C_GAP)
        eq = lambda col: MathTex("=", font_size=fs * 1.5, color=col)  # noqa: E731
        row_m = VGroup(mag_l, mag_x, mag_n).arrange(RIGHT, buff=0.15)
        row_r = VGroup(dm_l, eq(C_RES), dm_n, dm_u).arrange(RIGHT, buff=0.15)
        row_d = VGroup(d_l, eq(C_GAP), d_n, d_u).arrange(RIGHT, buff=0.15)
        if portrait_row:
            reads = VGroup(VGroup(mag_x, mag_n).arrange(RIGHT, buff=0.1), row_r, row_d).arrange(RIGHT, buff=0.45)
            mag_l.set_opacity(0)
            fit(reads, L["max_w"] - 0.2).move_to([L["cx"], G["read_y"], 0])
        else:
            reads = VGroup(row_m, row_d, row_r).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            reads.next_to([G["graph"][0] - G["gw"] / 2, G["read_y"], 0], RIGHT, buff=0).set_y(G["read_y"])
        mag_n.add_updater(lambda m: m.set_value(MAG0 * sc.Z.get_value()))
        dm_n.add_updater(lambda m: m.set_value(sc.dmin.get_value()))
        d_n.add_updater(lambda m: m.set_value(sc.gap()))
        dm_u.add_updater(lambda m: m.next_to(dm_n, RIGHT, buff=0.12))
        d_u.add_updater(lambda m: m.next_to(d_n, RIGHT, buff=0.12))
        self.reads = reads
        # verdict chip: d vs d_min (Rayleigh)
        lo = chip([MathTex(r"d < d_{\min}", font_size=fs * 1.5), MathTex(r"\Rightarrow", font_size=fs * 1.4),
                   am("1 ነጠብጣብ", fs + 2, weight=BOLD, color=C_BAD)], C_BAD)
        hi = chip([MathTex(r"d \ge d_{\min}", font_size=fs * 1.5), MathTex(r"\Rightarrow", font_size=fs * 1.4),
                   am("2 ነጥቦች", fs + 2, weight=BOLD, color=C_GOOD)], C_GOOD)
        for ch in (lo, hi):
            fit(ch, L["max_w"] - 0.4 if PORTRAIT else G["gw"]).move_to([G["chip"][0], G["chip"][1], 0])
        self.chip = always_redraw(lambda: (hi if sc.resolved() else lo).copy())
        return sc

    def show_lab(self, rt):
        sc = self.sc
        self.add(sc.body)
        self.play(sc.op.animate.set_value(1), FadeIn(self.gr[0]), run_time=rt * 0.5)
        self.add(self.gr)
        self.play(FadeIn(self.reads, shift=UP * 0.15), FadeIn(self.chip), run_time=rt * 0.5)

    def pulse(self, mob, k=1.12, rt=0.45):
        """a scale pop (Indicate would repaint the chip's filled box in one colour)."""
        return mob.animate(rate_func=there_and_back, run_time=rt).scale(k)

    def flip_pop(self, ok):
        self.sfx("pop" if ok else "thud", -8)
        self.play(self.pulse(self.chip),
                  Flash(self.sc.c, color=C_GOOD if ok else C_BAD, line_length=0.3, num_lines=12), run_time=0.45)

    def stamp(self, text, color, ok, rt=0.4):
        m = (check_mark(r=0.24) if ok else x_mark(r=0.24))
        t = tag(text, color, G["font"])
        g = VGroup(t, m).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            g.move_to([L["cx"], G["title_y"], 0])   # TikTok has no lab title: the stamp takes its place
        else:
            g.move_to([G["view"][0], G["view"][1] - G["R"] - 0.45, 0])   # between the eyepiece and the subtitle
        g.set_z_index(12)
        self.sfx("ding" if ok else "wrong", -10)
        self.play(FadeIn(t, shift=UP * 0.2), FadeIn(m, scale=0.4), run_time=rt)
        return g

    def beat_blur(self, c):
        self.clear(c.t(0.04))
        sc = self.build_lab(dmin=0.004, sep=3.0)
        self.set_title("ነጥብ → ብዥ ያለ ክብ (blur)", rt=0.35)
        sc.ring_op = ValueTracker(0.0)
        self.show_lab(min(0.9, c.t(0.12)))
        c.until(c.onset(1, 0.5) - 0.2)
        self.tween(sc.dmin.animate.set_value(0.10), rt=min(1.8, c.t(0.2)))
        self.play(sc.ring_op.animate.set_value(1), run_time=0.4)
        lbl = tag("blur", C_RES, G["font"] - 2).next_to(sc.c + LEFT * (sc.h() + sc.r0()), LEFT, buff=0.1).shift(UP * 0.55)
        if not PORTRAIT:
            lbl.move_to(sc.c + np.array([-0.82 * sc.R, 0.95 * sc.R, 0])).set_z_index(9)
        self.play(FadeIn(lbl, shift=RIGHT * 0.2), run_time=0.35)
        self.blur_lbl = lbl
        self.wait(max(1 / 30, c.left(0.8)))

    def beat_merge(self, c):
        sc = self.sc
        self.play(FadeOut(self.blur_lbl), run_time=0.3)
        self.set_title("ሲቀራረቡ…", rt=0.35)
        # sep 3 → 2: the right dot slides toward the left ring; at sep = 2 (d = d_min) the picture merges
        self.tween(sc.sep.animate.set_value(2.0), rt=min(2.2, c.t(0.25)))
        self.tween(sc.sep.animate.set_value(1.9), rt=0.3, rf=linear)
        self.flip_pop(False)
        c.until(c.onset(1, 0.5) - 0.2)
        self.tween(sc.sep.animate.set_value(1.0), rt=min(1.6, c.t(0.2)))
        self.play(self.pulse(self.chip, 1.1, max(1 / 30, min(0.8, c.left(0.5)))))
        self.wait(max(1 / 30, c.left(0.9)))

    def beat_zoom(self, c, short=False):
        sc = self.sc
        if not short:
            self.set_title("magnification ×40 → ×100", rt=0.35, color=C_MAG)
            c.until(c.onset(1, 0.25) - 0.1)
        self.sfx("whoosh", -10)
        self.tween(sc.Z.animate.set_value(2.5), rt=min(2.6, c.t(0.3 if not short else 0.24)))
        if not short:
            c.until(c.onset(2, 0.62) - 0.1)
        self.zoom_stamp = self.stamp("magnification", C_MAG, ok=False)
        self.play(self.pulse(self.chip, 1.1, 0.5))
        if not short:
            self.wait(max(1 / 30, c.left(0.8)))

    def beat_resol(self, c, short=False):
        sc = self.sc
        self.play(FadeOut(self.zoom_stamp), run_time=0.3)
        if not short:
            self.set_title("resolution ↑ → blur ↓", rt=0.35, color=C_RES)
        self.tween(sc.dmin.animate.set_value(D0 * 1.0), rt=min(1.6, c.t(0.17)))
        self.flip_pop(True)
        if not short:
            c.until(c.onset(1, 0.45) - 0.2)
        self.tween(sc.dmin.animate.set_value(0.02), rt=min(1.3, c.t(0.14)))
        gap = Arrow(sc.c + DOWN * 0.75 + DOWN * 0.0, sc.c + DOWN * 0.05, buff=0, color=C_GOOD, stroke_width=7,
                    max_tip_length_to_length_ratio=0.3).set_z_index(9)
        if not short:
            c.until(c.onset(2, 0.75) - 0.1)
        self.play(GrowArrow(gap), run_time=0.35)
        self.res_stamp = self.stamp("resolution", C_RES, ok=True)
        self.gap_arrow = gap
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_define(self, c):
        self.play(FadeOut(VGroup(self.gr, self.reads, self.chip, self.gap_arrow)), FadeOut(self.res_stamp), run_time=0.35)
        for m in (self.gr, self.reads, self.chip):
            self.remove(m)
        head = VGroup(lat("Resolution", 46, color=C_RES, weight=BOLD), lat("(resolving power)", 28, color=DIM)).arrange(DOWN, buff=0.1)
        body = am("ሁለት ተቀራራቢ ነጥቦችን\nለይቶ የማሳየት ችሎታ", 36, weight=BOLD, line_spacing=0.9)
        rule = VGroup(lat("smaller", 28, color=C_RES), MathTex(r"d_{\min}", font_size=46, color=C_RES),
                      MathTex(r"\Rightarrow", font_size=40), lat("higher resolution", 28, color=C_RES)).arrange(RIGHT, buff=0.15)
        ex = VGroup(tag("eye ≈ 0.1 mm", INK, 26), tag("light microscope ≈ 0.2 µm", C_RES, 26)).arrange(DOWN, buff=0.18)
        content = VGroup(head, body, rule, ex).arrange(DOWN, buff=0.38)
        fit(content, 6.0)
        box = SurroundingRectangle(content, buff=0.35, corner_radius=0.22, color=C_RES, stroke_width=3,
                                   fill_color="#0B1E26", fill_opacity=1)
        card = VGroup(box, content)
        if card.height > 5.2:
            card.scale_to_fit_height(5.2)
        card.move_to([G["graph"][0], 0.0, 0])
        self.play(FadeIn(box, scale=0.95), Write(head), run_time=min(0.8, c.t(0.1)))
        c.until(c.onset(1, 0.3) - 0.1)
        self.play(FadeIn(body, shift=UP * 0.2), run_time=0.5)
        c.until(c.onset(2, 0.6) - 0.1)
        self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.15) for e in ex], lag_ratio=0.4), run_time=0.8)
        self.play(Circumscribe(self.sc.rim, color=C_RES), run_time=max(1 / 30, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ analogy: car headlights at night
    def beat_cars(self, c):
        self.clear(c.t(0.05))
        self.title = None
        yh, yb, R0 = 1.75, -2.95, 0.42
        f = ValueTracker(0.045)
        sky = VGroup(*[Dot([x, y, 0], radius=r, color=WHITE).set_opacity(o) for x, y, r, o in
                       [(-6.1, 2.9, 0.03, 0.7), (-3.9, 2.4, 0.02, 0.5), (-1.2, 3.1, 0.025, 0.6), (2.4, 2.7, 0.02, 0.5),
                        (5.2, 3.2, 0.03, 0.7), (6.3, 2.3, 0.02, 0.4), (0.9, 2.2, 0.018, 0.4), (-5.0, 1.95, 0.02, 0.4)]])
        hills = Polygon([-7.2, yh, 0], [-5.0, yh + 0.55, 0], [-3.2, yh + 0.15, 0], [-1.3, yh + 0.45, 0], [0.8, yh, 0],
                        [3.0, yh + 0.6, 0], [5.4, yh + 0.2, 0], [7.2, yh + 0.4, 0], [7.2, yh, 0], stroke_width=0,
                        fill_color="#111827", fill_opacity=1)
        ground = Rectangle(width=14.4, height=yh - (-4.1), stroke_width=0, fill_color="#0B0F14", fill_opacity=1)
        ground.move_to([0, (yh - 4.1) / 2, 0])
        road = Polygon([-0.12, yh, 0], [0.12, yh, 0], [5.2, yb, 0], [-5.2, yb, 0], stroke_width=0, fill_color="#1F2937",
                       fill_opacity=1)
        lanes = VGroup(*[Line([0, yh - (yh - yb) * a, 0], [0, yh - (yh - yb) * b, 0], color="#FDE68A", stroke_width=2 + 6 * a)
                         .set_opacity(0.55) for a, b in [(0.05, 0.08), (0.14, 0.2), (0.28, 0.38), (0.5, 0.66), (0.8, 0.99)]])

        def car_at():
            k = f.get_value()
            base = yh - (yh - yb + 0.4) * k
            w = 3.4 * k
            body = RoundedRectangle(corner_radius=0.18 * k + 1e-3, width=w, height=0.75 * k + 1e-3, fill_color="#1E293B",
                                    fill_opacity=1, stroke_color="#475569", stroke_width=2).move_to([0, base + 0.55 * k, 0])
            cab = Polygon([-0.95 * k, base + 0.92 * k, 0], [0.95 * k, base + 0.92 * k, 0], [0.7 * k, base + 1.45 * k, 0],
                          [-0.7 * k, base + 1.45 * k, 0], fill_color="#0F172A", fill_opacity=1, stroke_color="#475569",
                          stroke_width=2)
            wheels = VGroup(*[RoundedRectangle(corner_radius=0.05 * k + 1e-3, width=0.5 * k + 1e-3, height=0.3 * k + 1e-3,
                                               fill_color="#020617", fill_opacity=1, stroke_width=0).move_to([s * 1.15 * k, base + 0.12 * k, 0])
                              for s in (-1, 1)])
            return VGroup(wheels, body, cab).set_z_index(2)
        car = always_redraw(car_at)
        # the glow: one RGBA image over the whole road, two Airy disks of fixed size R0 (the eye's blur)
        W, H = 14.2, 6.0
        nx, ny = 640, int(640 * H / W)
        gx, gy = np.meshgrid(np.linspace(-W / 2, W / 2, nx), np.linspace(H / 2, -H / 2, ny))
        cy0 = yb + H / 2 - 0.2

        def lights():
            k = f.get_value()
            base = yh - (yh - yb + 0.4) * k
            hx, ly = 1.25 * k, base + 0.55 * k
            r1 = np.hypot(gx + hx, gy + cy0 - ly)
            r2 = np.hypot(gx - hx, gy + cy0 - ly)
            I = airy(r1 / R0) + airy(r2 / R0)
            I = I + 0.18 * (np.exp(-(r1 / (2.2 * R0)) ** 2) + np.exp(-(r2 / (2.2 * R0)) ** 2))
            a = np.clip(I, 0, 1) ** 0.55
            return np.dstack([np.broadcast_to(LIGHT_RGB, a.shape + (3,)), a * 255]).astype(np.uint8)
        glow = ImageMobject(lights()).set_height(H).move_to([0, cy0, 0]).set_z_index(4)
        glow.add_updater(lambda m: setattr(m, "pixel_array", lights()))

        def ring():
            k = f.get_value()
            base = yh - (yh - yb + 0.4) * k
            return DashedVMobject(Circle(radius=R0, stroke_color=C_RES, stroke_width=3), num_dashes=20).move_to(
                [-1.25 * k, base + 0.55 * k, 0]).set_z_index(5)
        rng = always_redraw(ring)
        fs = G["font"]
        lo = chip([lat("gap < blur", fs, color=INK), MathTex(r"\Rightarrow", font_size=fs * 1.4),
                   am("1 መብራት", fs + 2, weight=BOLD, color=C_BAD)], C_BAD)
        hi = chip([lat("gap > blur", fs, color=INK), MathTex(r"\Rightarrow", font_size=fs * 1.4),
                   am("2 መብራቶች", fs + 2, weight=BOLD, color=C_GOOD)], C_GOOD)
        for ch in (lo, hi):
            ch.to_corner(UR, buff=0.35).set_z_index(10)
        cv = always_redraw(lambda: (hi if 2.5 * f.get_value() > R0 else lo).copy())
        title = am("የመኪና መብራቶች · ሌሊት", G["font"] + 10, weight=BOLD).to_corner(UL, buff=0.4).set_z_index(10)
        eye = VGroup(Ellipse(width=0.9, height=0.5, stroke_color=C_RES, stroke_width=4),
                     Dot(radius=0.13, color=C_RES)).next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        eye_l = lat("eye's blur", 22, color=C_RES).next_to(eye, RIGHT, buff=0.2)
        self.play(FadeIn(VGroup(ground, hills, road, lanes)), FadeIn(sky), FadeIn(title, shift=DOWN * 0.2),
                  run_time=min(0.8, c.t(0.08)))
        self.add(car, glow)
        self.sfx("whoosh", -12)
        self.play(FadeIn(cv), run_time=0.4)
        c.until(c.onset(1, 0.3) - 0.1)
        self.add(rng)
        k0 = f.get_value()
        lp = np.array([0, yh - (yh - yb + 0.4) * k0 + 0.55 * k0, 0])
        self.play(FadeIn(eye), FadeIn(eye_l), Flash(lp, color=C_RES, line_length=0.2), run_time=0.5)
        self.play(cv.animate(rate_func=there_and_back, run_time=0.5).scale(1.08))
        c.until(c.onset(2, 0.62) - 0.15)
        kx = R0 / 2.5
        self.tween(f.animate.set_value(kx * 0.98), rt=1.2, rf=rush_into)
        self.tween(f.animate.set_value(kx * 1.04), rt=0.15, rf=linear)
        self.sfx("pop", -8)
        self.play(cv.animate(rate_func=there_and_back).scale(1.12), f.animate(rate_func=linear).set_value(kx * 1.25),
                  run_time=0.35)
        self.tween(f.animate.set_value(1.0), rt=max(0.5, min(2.0, c.left(0.7))), rf=rush_from)
        self.wait(max(1 / 30, c.left(0.9)))

    # ------------------------------------------------------------------ why the others fail (3 panels)
    def beat_whyB(self, c):
        self.clear(c.t(0.05))
        xs = (-4.4, 0.0, 4.4)
        heads = [("B", "magnification", C_MAG), ("C", "staining", C_STAIN), ("D", "mounting", C_MOUNT)]
        self.panels = []
        for x, (L_, w, col) in zip(xs, heads):
            h = VGroup(lat(L_, 40, color=C_ACCENT, weight=BOLD), lat(w, 34, color=col, weight=BOLD)).arrange(RIGHT, buff=0.25)
            h.move_to([x, 2.85, 0])
            frame = RoundedRectangle(corner_radius=0.2, width=4.1, height=5.3, stroke_color=col, stroke_width=2.5,
                                     fill_color=C_PANEL, fill_opacity=1).move_to([x, 0.45, 0])
            self.panels.append(VGroup(frame, h))
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in self.panels], lag_ratio=0.25), run_time=min(0.9, c.t(0.12)))
        sc = Scope((xs[0], 0.75), 1.15, N=200, Z=1.0, dmin=0.10, sep=1.0).build(ring=False)
        self.add(sc.body)
        self.play(sc.op.animate.set_value(1), run_time=0.35)
        mg = Integer(MAG0, font_size=40, color=C_MAG)
        mx = MathTex(r"\times", font_size=40, color=C_MAG)
        mrow = VGroup(mx, mg).arrange(RIGHT, buff=0.08).move_to([xs[0], -1.0, 0])
        mg.add_updater(lambda m: m.set_value(MAG0 * sc.Z.get_value()))
        self.add(mrow)
        c.until(c.onset(1, 0.45) - 0.2)
        self.sfx("whoosh", -12)
        self.tween(sc.Z.animate.set_value(2.0), rt=min(1.4, c.t(0.2)))
        v = VGroup(am("ትልቅ፣ ግን አሁንም 1", 28, weight=BOLD, color=C_BAD), x_mark(r=0.24)).arrange(RIGHT, buff=0.2)
        v.move_to([xs[0], -1.65, 0])
        self.sfx("wrong", -12)
        self.play(FadeIn(v, shift=UP * 0.2), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.8)))

    def beat_whyCD(self, c):
        xs = (-4.4, 0.0, 4.4)
        # C: a drop of stain only recolours the blob
        sc = Scope((xs[1], 0.75), 1.15, N=200, Z=1.0, dmin=0.10, sep=1.0).build(ring=False)
        self.add(sc.body)
        self.play(sc.op.animate.set_value(1), run_time=0.3)
        tip = Polygon([-0.12, 0, 0], [0.12, 0, 0], [0, -0.35, 0], fill_color="#E5E7EB", fill_opacity=1, stroke_width=0)
        bulb = RoundedRectangle(corner_radius=0.15, width=0.4, height=0.7, fill_color=C_STAIN, fill_opacity=1,
                                stroke_width=0).next_to(tip, UP, buff=0)
        dropper = VGroup(bulb, tip).rotate(0.5).move_to([xs[1] + 1.3, 1.95, 0])
        drop = Dot(dropper[1].get_bottom(), radius=0.09, color=C_STAIN)
        self.play(FadeIn(dropper, shift=DOWN * 0.3), run_time=0.35)
        self.add(drop)
        self.play(drop.animate.move_to(sc.c), run_time=0.45, rate_func=rush_into)
        self.sfx("pop", -10)
        self.play(FadeOut(drop, scale=3), sc.tint.animate.set_value(1), run_time=0.7)
        v = VGroup(am("ቀለም ብቻ፣ አሁንም 1", 28, weight=BOLD, color=C_BAD), x_mark(r=0.24)).arrange(RIGHT, buff=0.2)
        v.move_to([xs[1], -1.65, 0])
        cl = lat("colour / contrast", 26, color=C_STAIN).move_to([xs[1], -1.0, 0])
        self.play(FadeIn(cl), run_time=0.3)
        self.sfx("wrong", -12)
        self.play(FadeIn(v, shift=UP * 0.2), run_time=0.4)
        # D: mounting = putting the specimen on a slide under a cover slip
        c.until(c.onset(2, 0.5) - 0.1)
        x = xs[2]
        slide = Rectangle(width=3.5, height=0.3, fill_color="#BAE6FD", fill_opacity=0.55, stroke_color="#E0F2FE",
                          stroke_width=2).move_to([x, 0.35, 0])
        paper = Rectangle(width=1.2, height=0.22, fill_color="#F4EEE0", fill_opacity=1, stroke_width=0).next_to(slide, UP, buff=0)
        dots = VGroup(*[Dot(paper.get_center() + RIGHT * s * 0.07, radius=0.05, color="#1C348C") for s in (-1, 1)])
        cover = Rectangle(width=1.9, height=0.07, fill_color="#E0F2FE", fill_opacity=0.85, stroke_width=0)
        cover.next_to(paper, UP, buff=1.0).rotate(0.6, about_point=cover.get_left())
        self.play(FadeIn(slide, shift=UP * 0.2), run_time=0.35)
        self.play(FadeIn(paper, shift=DOWN * 0.4), FadeIn(dots), run_time=0.35)
        self.play(FadeIn(cover), run_time=0.2)
        self.play(cover.animate.rotate(-0.6, about_point=cover.get_left()).next_to(paper, UP, buff=0.0), run_time=0.6)
        self.sfx("thud", -12)
        pl = lat("slide preparation", 26, color=C_MOUNT).move_to([x, -1.0, 0])
        v2 = VGroup(am("ዝግጅት ብቻ", 28, weight=BOLD, color=C_BAD), x_mark(r=0.24)).arrange(RIGHT, buff=0.2)
        v2.move_to([x, -1.65, 0])
        self.play(FadeIn(pl), run_time=0.3)
        self.sfx("wrong", -12)
        self.play(FadeIn(v2, shift=UP * 0.2), run_time=max(1 / 30, min(0.4, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ exam rule
    def beat_rule(self, c, short=False):
        fs = 42 if PORTRAIT else 46
        r = 0.42 if PORTRAIT else 0.5
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        arr = lambda: MathTex(r"\rightarrow", font_size=56, color=DIM)  # noqa: E731
        m1 = snapshot(r * 0.75, Z=1.0)
        m2 = snapshot(r * 1.15, Z=2.0, N=200)
        w1 = VGroup(lat("magnification", fs - 6, color=C_MAG, weight=BOLD),
                    VGroup(lat("BIGGER", fs, color=C_MAG, weight=BOLD), am("ያሳድጋል", fs - 10, color=C_MAG)).arrange(RIGHT, buff=0.2)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        row1 = Group(m1, arr(), m2, w1).arrange(RIGHT, buff=0.3)
        s1 = snapshot(r, Z=1.6)
        s2 = snapshot(r, Z=1.6, dmin=0.02)
        w2 = VGroup(lat("resolution", fs - 6, color=C_RES, weight=BOLD),
                    VGroup(lat("SEPARATE", fs, color=C_RES, weight=BOLD), am("ይለያል", fs - 10, color=C_RES)).arrange(RIGHT, buff=0.2)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        row2 = Group(s1, arr(), s2, w2).arrange(RIGHT, buff=0.3)
        rows = Group(row1, row2).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        parts = [head, rows]
        if not short:
            last = VGroup(lat("“appeared separated”", 34, color=INK), MathTex(r"\Rightarrow", font_size=48),
                          lat("resolution", 38, color=C_RES, weight=BOLD)).arrange(RIGHT, buff=0.2)
            parts.append(last)
        content = Group(*parts).arrange(DOWN, buff=0.45)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        card = Group(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=min(0.6, c.t(0.1)))
        c.until(c.onset(1, 0.15) - 0.1)
        self.play(FadeIn(row1[0]), run_time=0.25)
        self.play(FadeIn(row1[1]), FadeIn(row1[2], scale=0.6), run_time=0.5)
        self.play(FadeIn(row1[3], shift=LEFT * 0.2), run_time=0.35)
        c.until(c.onset(2, 0.45) - 0.1)
        self.play(FadeIn(row2[0]), run_time=0.25)
        self.play(FadeIn(row2[1]), FadeIn(row2[2], scale=0.6), run_time=0.5)
        self.sfx("ding", -10)
        self.play(FadeIn(row2[3], shift=LEFT * 0.2), Flash(row2[2], color=C_RES, line_length=0.25), run_time=0.4)
        if not short:
            c.until(c.onset(3, 0.75) - 0.1)
            self.play(FadeIn(parts[2], shift=UP * 0.2), run_time=min(0.5, c.left(0.5)))
            self.play(Circumscribe(parts[2][2], color=C_RES), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[2].set_color(INK)


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c, c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("close to each other", "well separated"))
        self.color_stem()
        n1 = max(1, len(self.q_stem) // 2 + len(self.q_stem) % 2)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(c.onset(1, 0.15))
            self.play(Write(self.q_stem[:n1]), run_time=c.left(0.85))
        with self.cue("q2") as c:
            self.play(Write(self.q_stem[n1:]), run_time=c.t(0.55))
            self.play(Indicate(self.q_hl, scale_factor=1.1), run_time=c.left(0.7))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("blur") as c:
            self.beat_blur(c)
        with self.cue("merge") as c:
            self.beat_merge(c)
        with self.cue("zoom") as c:
            self.beat_zoom(c)
        with self.cue("resol") as c:
            self.beat_resol(c)
        with self.cue("define") as c:
            self.beat_define(c)
        with self.cue("cars") as c:
            self.beat_cars(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whyB") as c:
            self.beat_whyB(c)
        with self.cue("whyCD") as c:
            self.beat_whyCD(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3 · plant & animal cells")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("close to each other", "well separated"))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.end_hook(c, c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.32))
            for i, row in enumerate(self.opts):
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_lab") as c:
            self.clear(0.3)
            self.build_lab()
            self.show_lab(0.6)
            self.beat_zoom(c, short=True)
            c.until(c.onset(1, 0.42) - 0.15)
            self.beat_resol(c, short=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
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
