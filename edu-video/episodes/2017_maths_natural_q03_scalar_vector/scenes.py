"""2017 E.C. Maths (Natural) · Question 3 — scalar: magnitude only · vector: magnitude AND direction (answer B).

What the animation shows (numbers chosen for the demo; the question gives none):
    * scalar = one number on a number line: a thermometer fills to 25 °C, a 3 kg block; "25 °C to the north?" makes
      a compass needle spin helplessly (no direction to give).
    * vector = an arrow with length AND heading: a walker goes 5 m east vs 5 m north (same magnitude, different place);
      3 m east then 4 m north: the odometer (a scalar, distance walked) reads 7 m, the live |r| readout ends at 5 m.
    * a "magnitude dial + compass" panel: a scalar uses only the dial, a vector needs both.
    * "only direction": a compass needle with no length cannot say how far — the ghost arrows flicker 1, 3, 5 m ...
      (that is why A and D fail; C just swaps the two labels).
    * sorting live examples into two bins: speed/velocity, distance/displacement, mass/weight.
Colour code: magnitude / scalar -> orange · direction -> blue · vector (both) -> green.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_MAG = "#FB923C"    # magnitude (dial, number line) and scalar -> orange
C_DIR = "#38BDF8"    # direction (compass)                     -> blue
C_VEC = "#4ADE80"    # vector = magnitude + direction           -> green
GLASS = "#94A3B8"
MERC = "#EF4444"

_vs.SUB_COLOURS += [(r"\bscalars?\b|magnitude|\bdial\b", C_MAG), (r"direction|compass|\bnorth\b|\beast\b", C_DIR),
                    (r"\bvectors?\b", C_VEC)]

VERDICT = {"A": False, "B": True, "C": False, "D": False}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def find_all(line, word):
    """every glyph slice of `word` in a wrapped Text line (find_word() only returns the first)."""
    src = getattr(line, "src", line.text)
    out, i = VGroup(), src.find(word)
    while i >= 0:
        before = src[i - 1] if i > 0 else " "
        after = src[i + len(word)] if i + len(word) < len(src) else " "
        if not before.isalpha() and not after.isalpha():
            if len(line.submobjects) == len(src):
                out.add(line[i:i + len(word)])
            else:
                k = len(src[:i].replace(" ", ""))
                out.add(line[k:k + len(word.replace(" ", ""))])
        i = src.find(word, i + 1)
    return out


# ------------------------------------------------------------------ props
def thermometer(T, h=3.0, tmax=40.0):
    tube = RoundedRectangle(corner_radius=0.18, width=0.38, height=h, stroke_color=GLASS, stroke_width=4,
                            fill_color="#0B1220", fill_opacity=1)
    bulb = Circle(radius=0.34, fill_color=MERC, fill_opacity=1, stroke_color=GLASS, stroke_width=4)
    bulb.move_to(tube.get_bottom() + UP * 0.05)
    ticks = VGroup()
    for k in range(0, int(tmax) + 1, 10):
        y = tube.get_bottom()[1] + 0.35 + (h - 0.6) * k / tmax
        ticks.add(Line([0, y, 0], [0.16, y, 0], stroke_width=2.5, color=INK).shift(RIGHT * (tube.get_right()[0] + 0.04)))
    g = VGroup(tube, bulb, ticks)

    def merc():
        b = g[0].get_bottom()[1] + 0.12
        top = g[0].get_bottom()[1] + 0.35 + (h - 0.6) * T.get_value() / tmax
        return Rectangle(width=0.18, height=max(0.02, top - b), fill_color=MERC, fill_opacity=1, stroke_width=0
                         ).move_to([g[0].get_x(), (top + b) / 2, 0]).set_z_index(2)
    g.merc = always_redraw(merc)
    tube.set_z_index(1)
    bulb.set_z_index(3)
    return Group(g, g.merc)


def compass(r=1.0, ang=PI / 2):
    disc = Circle(radius=r, fill_color=C_CARD, fill_opacity=1, stroke_color=C_DIR, stroke_width=5)
    letters = VGroup(*[lat(s, 24 * r, color=C_DIR if s == "N" else DIM, weight=BOLD).move_to(disc.get_center() + v * r * 0.75)
                       for s, v in (("N", UP), ("E", RIGHT), ("S", DOWN), ("W", LEFT))])
    head = Polygon([0, r * 0.6, 0], [-0.11 * r, 0, 0], [0.11 * r, 0, 0], fill_color=C_DIR, fill_opacity=1, stroke_width=0)
    tail = Polygon([0, -r * 0.6, 0], [-0.11 * r, 0, 0], [0.11 * r, 0, 0], fill_color=GLASS, fill_opacity=1, stroke_width=0)
    needle = VGroup(head, tail, Dot(radius=0.06 * r, color=WHITE)).rotate(ang - PI / 2, about_point=ORIGIN)
    g = VGroup(disc, letters, needle)
    g.needle = needle
    return g


def dial(V, r=1.0, vmax=40.0, unit=""):
    """magnitude gauge: a 240° scale and a pointer driven by tracker V, with the number underneath."""
    a0, sweep = 210 * DEGREES, -240 * DEGREES
    face = Circle(radius=r, fill_color=C_CARD, fill_opacity=1, stroke_color=C_MAG, stroke_width=5)
    scale = Arc(radius=r * 0.8, start_angle=a0, angle=sweep, stroke_color=C_MAG, stroke_width=4, stroke_opacity=0.6)
    ticks = VGroup(*[Line(r * 0.7 * np.array([np.cos(a), np.sin(a), 0]), r * 0.84 * np.array([np.cos(a), np.sin(a), 0]),
                          stroke_width=2.5, color=INK) for a in np.linspace(a0, a0 + sweep, 9)])
    g = VGroup(face, scale, ticks)

    def ptr():
        f = np.clip(V.get_value() / vmax, 0, 1)
        a = a0 + sweep * f
        c = g[0].get_center()
        return VGroup(Line(c, c + r * 0.72 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=C_MAG, stroke_width=6),
                      Dot(c, radius=0.07 * r, color=WHITE)).set_z_index(3)
    p = always_redraw(ptr)
    return Group(g, p)


def chip(text, color, arrow=False, size=30):
    t = lat(text, size, color=INK, weight=BOLD)
    parts = [t]
    if arrow:
        parts.append(Arrow(LEFT * 0.35, RIGHT * 0.35, buff=0, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.35))
    row = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.14, width=row.width + 0.45, height=0.66, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=color, stroke_width=3)
    return VGroup(box, row.move_to(box))


class Grid:
    """a small street map for the walker: unit u, origin o (in scene coords), x∈[0, nx], y∈[0, ny] metres."""

    def __init__(self, o, u, nx=6, ny=5.5):
        o = list(o) + [0.0] * (3 - len(o))
        self.o, self.u, self.nx, self.ny = np.array(o, dtype=float), u, nx, ny

    def P(self, x, y):
        return self.o + np.array([x * self.u, y * self.u, 0.0])

    def build(self):
        lines = VGroup()
        for x in range(0, int(self.nx) + 1):
            lines.add(Line(self.P(x, 0), self.P(x, self.ny), stroke_color="#334155", stroke_width=1.5))
        for y in range(0, int(self.ny) + 1):
            lines.add(Line(self.P(0, y), self.P(self.nx, y), stroke_color="#334155", stroke_width=1.5))
        start = Dot(self.P(0, 0), radius=0.11, color=WHITE).set_z_index(5)
        slab = am("መነሻ", 22, color=DIM).next_to(start, DL, buff=0.08)
        rose = VGroup(Arrow(ORIGIN, UP * 0.55, buff=0, color=C_DIR, stroke_width=5, max_tip_length_to_length_ratio=0.35),
                      lat("N", 20, color=C_DIR, weight=BOLD)).arrange(UP, buff=0.05)
        rose.next_to(self.P(self.nx, self.ny), DR, buff=0.1).shift(LEFT * 0.5 + DOWN * 0.1)
        self.mob = VGroup(lines, start, slab, rose)
        return self.mob


def varrow(a, b, color=C_VEC, sw=9):
    return Arrow(a, b, buff=0, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.18,
                 max_stroke_width_to_length_ratio=12).set_z_index(6)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        T = ValueTracker(0.0)
        if PORTRAIT:
            title = VGroup(am("ሙቀት አቅጣጫ አለው?", 46, weight=BOLD, color=C_MAG),
                           am("ጉዞስ — ወዴት?", 46, weight=BOLD, color=C_VEC)).arrange(DOWN, buff=0.15).move_to([L["cx"], 4.5, 0])
            th = thermometer(T, 3.6).move_to([-2.5, 1.5, 0])
            o, ln = np.array([-0.1, -1.3, 0]), 2.8
        else:
            title = VGroup(am("ሙቀት አቅጣጫ አለው?", 52, weight=BOLD, color=C_MAG),
                           am("ጉዞስ — ወዴት?", 52, weight=BOLD, color=C_VEC)).arrange(RIGHT, buff=0.6).move_to([0, 3.2, 0])
            th = thermometer(T, 3.6).move_to([-4.6, -0.3, 0])
            o, ln = np.array([-0.6, -1.7, 0]), 4.4
        fit(title)
        tnum = self.readout("", T, "°C", decimals=0, color=C_MAG, size=48)
        tnum.add_updater(lambda m: m.next_to(th[0][0], RIGHT, buff=0.45))
        tnum.update()
        self.add(th, tnum)
        self.play(FadeIn(title[0], shift=DOWN * 0.2), T.animate.set_value(25), run_time=c.t(0.22), rate_func=smooth)
        qm = lat("?", 70, color=C_DIR, weight=BOLD).next_to(th, UP, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(qm, scale=0.4), run_time=0.3)
        c.until(self.at(c, "አምስት"))
        start = Dot(o, radius=0.11, color=WHITE)
        ang = ValueTracker(0.0)
        arr = always_redraw(lambda: varrow(o, o + ln * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])))
        lab = mtx(r"5\,\mathrm{m}", C_MAG, 52)
        lab.add_updater(lambda m: m.move_to(o + 0.55 * ln * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])
                                            + np.array([-np.sin(ang.get_value()), np.cos(ang.get_value()), 0]) * 0.4))
        self.add(start)
        self.sfx("whoosh", -12)
        a0 = varrow(o, o + ln * RIGHT)
        self.play(GrowArrow(a0), FadeIn(title[1], shift=DOWN * 0.2), run_time=0.6)
        self.remove(a0)
        lab.update()
        self.add(arr, lab)
        c.until(self.at(c, "ወዴት"))
        q2 = lat("?", 70, color=C_VEC, weight=BOLD).move_to(o + np.array([ln * 0.85, ln * 0.85, 0]))
        self.play(ang.animate.set_value(PI / 2), FadeIn(q2, scale=0.4), run_time=max(0.4, c.left(0.35)), rate_func=smooth)
        self.play(ang.animate.set_value(PI / 4), Indicate(q2, color=C_VEC), run_time=max(0.3, c.left(0.6)), rate_func=there_and_back)
        self.hook = Group(th, tnum, title, qm, start, arr, lab, q2)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_ACC)
        for line in self.q_stem:
            for w, col in (("scalar", C_MAG), ("vector", C_VEC)):
                g = find_word(line, w)
                if g is not None:
                    g.set_color(col)

    def words(self, row, word):
        out = VGroup()
        for line in row[2]:
            out.add(*find_all(line, word))
        return out

    def beat_opts(self, c, marks, first):
        for i, mk in zip(range(first, first + 2), marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        if first == 2:
            self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        cols = (("magnitude", C_MAG), ("direction", C_DIR), ("scalars", C_MAG), ("vectors", C_VEC))
        anims = []
        for row in self.opts:
            for w, col in cols:
                g = self.words(row, w)
                if len(g):
                    anims.append(g.animate.set_color(col))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.05), run_time=c.t(0.2))
        # the same four words, only their places swap: shuffle-pulse the label words row by row
        lbl = [VGroup(self.words(r, "scalars"), self.words(r, "vectors")) for r in self.opts]
        self.play(LaggedStart(*[Wiggle(g, scale_value=1.15) for g in lbl], lag_ratio=0.25), run_time=c.t(0.22))
        c.until(self.at(c, "አቅጣጫ"))
        boxes = VGroup()
        for i in (0, 3):
            g = self.words(self.opts[i], "direction")
            if len(g):
                boxes.add(SurroundingRectangle(g[0], color=C_DIR, buff=0.05, corner_radius=0.06, stroke_width=4))
        self.sfx("pop", -10)
        self.play(*[Create(b) for b in boxes], *[self.opts[j].animate.set_opacity(0.45) for j in (1, 2)], run_time=0.6)
        t = VGroup(lat("only direction", 24, color=C_DIR, weight=BOLD), am("= ሳይንሳዊ?", 24, color=INK, weight=BOLD))
        t.arrange(RIGHT, buff=0.15)
        tag = VGroup(RoundedRectangle(corner_radius=0.12, width=t.width + 0.35, height=t.height + 0.25, stroke_color=C_DIR,
                                      stroke_width=2.5, fill_color=BG, fill_opacity=0.95), t)
        t.move_to(tag[0])
        tag.next_to(self.opts[0][0], UP, buff=0.06).align_to(self.opts[0][0], RIGHT)
        tag.set_z_index(12)
        self.play(FadeIn(tag, shift=LEFT * 0.2), run_time=0.4)
        self.play(*[Wiggle(b) for b in boxes], run_time=max(0.4, c.left(0.6)))
        self.trap_marks = VGroup(boxes, tag)

    # ------------------------------------------------------------------ scalar: one number
    def beat_scalar(self, c):
        T, M = ValueTracker(0.0), ValueTracker(0.0)
        title = VGroup(lat("Scalar", 48, color=C_MAG, weight=BOLD), am("= አንድ ቁጥር ብቻ", 42, weight=BOLD)
                       ).arrange(RIGHT, buff=0.3).move_to([0, 3.3, 0])
        th = thermometer(T, 3.6).move_to([-5.6, 0.0, 0])
        nl1 = NumberLine(x_range=[0, 40, 5], length=7.0, color=DIM, include_numbers=True, numbers_to_include=range(0, 41, 10),
                         font_size=26).move_to([0.6, 0.9, 0])
        u1 = lat("°C", 26, color=DIM).next_to(nl1, RIGHT, buff=0.25)
        nl2 = NumberLine(x_range=[0, 10, 1], length=7.0, color=DIM, include_numbers=True, numbers_to_include=range(0, 11, 2),
                         font_size=26).move_to([0.6, -1.4, 0])
        u2 = lat("kg", 26, color=DIM).next_to(nl2, RIGHT, buff=0.25)
        m1 = always_redraw(lambda: Triangle(fill_color=C_MAG, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI)
                           .next_to(nl1.n2p(T.get_value()), UP, buff=0.05))
        m2 = always_redraw(lambda: Triangle(fill_color=C_MAG, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI)
                           .next_to(nl2.n2p(M.get_value()), UP, buff=0.05))
        r1 = self.readout("", T, "°C", decimals=0, color=C_MAG, size=44)
        r1.add_updater(lambda m: m.next_to(nl1.n2p(T.get_value()), UP, buff=0.4))
        r2 = self.readout("", M, "kg", decimals=0, color=C_MAG, size=44)
        r2.add_updater(lambda m: m.next_to(nl2.n2p(M.get_value()), UP, buff=0.4))
        block = VGroup(Square(0.8, fill_color="#64748B", fill_opacity=1, stroke_color=GLASS, stroke_width=3),
                       lat("3 kg", 22, color=WHITE, weight=BOLD)).move_to([-3.9, -1.25, 0])
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(th), Create(nl1), FadeIn(u1), run_time=c.t(0.12))
        c.until(self.at(c, "ሃያ"))
        r1.update()
        self.add(m1, r1)
        self.sfx("whoosh", -14)
        self.play(T.animate.set_value(25), run_time=max(0.6, self.at(c, "ሶስት", early=0.3) - c.elapsed), rate_func=smooth)
        c.until(self.at(c, "ሶስት"))
        r2.update()
        self.add(m2, r2)
        self.sfx("pop", -12)
        self.play(Create(nl2), FadeIn(u2), FadeIn(block, shift=DOWN * 0.3), run_time=0.5)
        self.play(M.animate.set_value(3), run_time=0.8, rate_func=smooth)
        c.until(self.at(c, "ሙቀት"))
        cp = compass(0.72).move_to([5.9, 2.3, 0])
        ask = am("25 °C → N ?", 30, color=C_DIR, weight=BOLD).next_to(cp, LEFT, buff=0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(cp, scale=0.6), FadeIn(ask, shift=LEFT * 0.2), Indicate(th[0], color=C_DIR), run_time=0.45)
        self.play(Rotate(cp.needle, 3.3 * TAU, about_point=cp[0].get_center()), run_time=max(0.8, c.left(0.55)),
                  rate_func=rush_from)
        stamp = am("ትርጉም የለውም!", 34, color=C_BAD, weight=BOLD).next_to(cp, LEFT, buff=0.25)
        self.sfx("ding", -10)
        self.play(FadeOut(ask), FadeIn(stamp, scale=1.4), cp.animate.set_opacity(0.35), run_time=max(0.3, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ vector: same 5 m, different place
    def walk_grid(self, o, u):
        G = Grid(o, u)
        return G, G.build()

    def beat_walk(self, c):
        G, grid = self.walk_grid([-6.2, -2.6], 0.72)
        self.G = G
        title = VGroup(lat("Vector", 48, color=C_VEC, weight=BOLD), am("= ርዝመት + አቅጣጫ", 42, weight=BOLD)
                       ).arrange(RIGHT, buff=0.3).move_to([0.6, 3.3, 0])
        panel_x = 3.6
        mag = VGroup(am("መጠን (magnitude)", 28, color=C_MAG, weight=BOLD), mtx(r"5\,\mathrm{m}", C_MAG, 56)).arrange(DOWN, buff=0.15)
        mag.move_to([panel_x, 1.4, 0])
        dlab = am("አቅጣጫ (direction)", 28, color=C_DIR, weight=BOLD).move_to([panel_x, 0.0, 0])
        d_e = am("ምስራቅ (east)", 38, color=C_DIR, weight=BOLD).next_to(dlab, DOWN, buff=0.2)
        d_n = am("ሰሜን (north)", 38, color=C_DIR, weight=BOLD).next_to(dlab, DOWN, buff=0.2)
        self.play(FadeIn(grid), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.1))
        walker = Dot(G.P(0, 0), radius=0.16, color=C_ACC).set_z_index(8)
        self.add(walker)
        c.until(self.at(c, "ምስራቅ"))
        ae = varrow(G.P(0, 0), G.P(5, 0))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(ae), walker.animate.move_to(G.P(5, 0)), FadeIn(mag), FadeIn(dlab), FadeIn(d_e), run_time=1.0)
        fe = VGroup(Dot(G.P(5, 0), radius=0.13, color=C_VEC), am("እዚህ", 24, color=C_VEC).next_to(G.P(5, 0), DOWN, buff=0.15))
        self.play(FadeIn(fe), run_time=0.3)
        c.until(self.at(c, "ሰሜን"))
        an = varrow(G.P(0, 0), G.P(0, 5))
        self.play(ae.animate.set_opacity(0.3), walker.animate.move_to(G.P(0, 0)), run_time=0.3)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(an), walker.animate.move_to(G.P(0, 5)), ReplacementTransform(d_e, d_n),
                  Indicate(mag[1], color=C_MAG), run_time=1.0)
        gap = DashedLine(G.P(0, 5), G.P(5, 0), color=C_BAD, stroke_width=4, dash_length=0.12)
        other = am("ሌላ ቦታ!", 32, color=C_BAD, weight=BOLD).move_to(G.P(3.1, 3.1))
        same = VGroup(am("እኩል መጠን", 28, color=C_MAG, weight=BOLD), am("የተለያየ አቅጣጫ", 28, color=C_DIR, weight=BOLD)
                      ).arrange(DOWN, buff=0.1).move_to([panel_x, -1.9, 0])
        self.sfx("pop", -10)
        self.play(Create(gap), FadeIn(other, scale=0.6), FadeIn(same, shift=UP * 0.2), run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))
        self.walk_objs = Group(ae, an, fe, gap, other, mag, dlab, d_n, same, walker, title)

    def beat_add(self, c):
        G = self.G
        self.drop(*self.walk_objs, rt=0.35)
        S = ValueTracker(0.0)             # path parameter 0..7 m walked
        pos = lambda: G.P(min(S.get_value(), 3), max(0.0, S.get_value() - 3))
        title = am("3 m + 4 m = ?", 44, weight=BOLD).move_to([0.6, 3.3, 0])
        walker = Dot(G.P(0, 0), radius=0.16, color=C_ACC).set_z_index(8)
        walker.add_updater(lambda m: m.move_to(pos()))
        trail = always_redraw(lambda: VMobject(stroke_color=C_ACC, stroke_width=5).set_points_as_corners(
            [G.P(0, 0), G.P(min(S.get_value(), 3) + 1e-3, 0)] + ([pos()] if S.get_value() > 3 else [])).set_z_index(5))
        odo = VGroup(am("የተራመደው (distance)", 26, color=C_MAG, weight=BOLD),
                     self.readout("", S, "m", decimals=1, color=C_MAG, size=50)).arrange(DOWN, buff=0.15).move_to([3.6, 1.4, 0])
        dist = lambda: float(np.hypot(min(S.get_value(), 3), max(0.0, S.get_value() - 3)))
        Dv = ValueTracker(0.0)
        Dv.add_updater(lambda m: m.set_value(dist()))
        rr = VGroup(am("ከመነሻው (|r|)", 26, color=C_VEC, weight=BOLD),
                    self.readout("", Dv, "m", decimals=1, color=C_VEC, size=50)).arrange(DOWN, buff=0.15).move_to([3.6, -0.6, 0])
        res = always_redraw(lambda: DashedLine(G.P(0, 0), pos(), color=C_VEC, stroke_width=4, dash_length=0.1)
                            if S.get_value() > 0.05 else VMobject())
        self.add(Dv)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(odo), FadeIn(rr), run_time=c.t(0.08))
        self.add(trail, res, walker)
        self.sfx("whoosh", -14)
        self.play(S.animate.set_value(3), run_time=max(0.8, self.at(c, "አራት") - c.elapsed), rate_func=linear)
        a1 = varrow(G.P(0, 0), G.P(3, 0), C_ACC, 7)
        self.add(a1)
        self.play(S.animate.set_value(7), run_time=max(0.8, self.at(c, "ከመነሻው") - c.elapsed), rate_func=linear)
        a2 = varrow(G.P(3, 0), G.P(3, 4), C_ACC, 7)
        self.add(a2)
        c.until(self.at(c, "ሰባት"))
        seven = VGroup(mtx(r"3 + 4 = 7", C_MAG, 44), x_mark(r=0.22)).arrange(RIGHT, buff=0.2).next_to(odo, DOWN, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(seven, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "አምስት", early=0.2))
        R = varrow(G.P(0, 0), G.P(3, 4), C_VEC, 10)
        five = VGroup(mtx(r"\sqrt{3^2+4^2} = 5", C_VEC, 44), check_mark(r=0.22)).arrange(RIGHT, buff=0.2).next_to(rr, DOWN, buff=0.2)
        self.sfx("ding", -8)
        self.play(GrowArrow(R), FadeIn(five, shift=LEFT * 0.2), Flash(G.P(3, 4), color=C_VEC), run_time=max(0.5, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the instruments panel
    def beat_panel(self, c):
        self.clear(c.t(0.05))
        V1, V2 = ValueTracker(0.0), ValueTracker(0.0)
        hx = (-1.0, 3.6)
        head = VGroup(VGroup(am("መለኪያ", 32, color=C_MAG, weight=BOLD), lat("magnitude dial", 22, color=C_MAG)).arrange(DOWN, buff=0.08),
                      VGroup(am("ኮምፓስ", 32, color=C_DIR, weight=BOLD), lat("direction", 22, color=C_DIR)).arrange(DOWN, buff=0.08))
        for h, x in zip(head, hx):
            h.move_to([x, 3.1, 0])
        rows_y = (1.0, -1.75)
        names = VGroup(VGroup(lat("Scalar", 40, color=C_MAG, weight=BOLD), lat("25 °C", 30, color=INK)).arrange(DOWN, buff=0.1),
                       VGroup(lat("Vector", 40, color=C_VEC, weight=BOLD), lat("5 m east", 30, color=INK)).arrange(DOWN, buff=0.1))
        for n, y in zip(names, rows_y):
            n.move_to([-5.2, y, 0])
        sep = Line([-6.6, -0.37, 0], [6.4, -0.37, 0], color="#334155", stroke_width=2)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ስኬለር"))
        d1 = dial(V1, 1.05, 40).move_to([hx[0], rows_y[0], 0])
        n1 = self.readout("", V1, "°C", decimals=0, color=C_MAG, size=30)
        n1.add_updater(lambda m: m.move_to(d1[0][0].get_center() + DOWN * 0.55))
        cp1 = compass(1.0).move_to([hx[1], rows_y[0], 0]).set_opacity(0.18)
        no = VGroup(x_mark(r=0.26), am("አያስፈልግም", 26, color=DIM)).arrange(RIGHT, buff=0.15).move_to(cp1)
        self.sfx("pop", -12)
        self.play(FadeIn(names[0], shift=RIGHT * 0.2), FadeIn(d1), FadeIn(n1), FadeIn(cp1), run_time=0.5)
        self.play(V1.animate.set_value(25), run_time=0.8)
        self.play(FadeIn(no, scale=0.7), run_time=0.3)
        c.until(self.at(c, "ቬክተር"))
        d2 = dial(V2, 1.05, 10).move_to([hx[0], rows_y[1], 0])
        n2 = self.readout("", V2, "m", decimals=0, color=C_MAG, size=30)
        n2.add_updater(lambda m: m.move_to(d2[0][0].get_center() + DOWN * 0.55))
        cp2 = compass(1.0, ang=PI / 2).move_to([hx[1], rows_y[1], 0])
        mini = varrow([5.4, rows_y[1], 0], [6.6, rows_y[1], 0], C_VEC, 7)
        self.sfx("pop", -12)
        self.play(Create(sep), FadeIn(names[1], shift=RIGHT * 0.2), FadeIn(d2), FadeIn(n2), FadeIn(cp2), run_time=0.5)
        self.play(V2.animate.set_value(5), Rotate(cp2.needle, -PI / 2, about_point=cp2[0].get_center()), run_time=0.9)
        ok = VGroup(check_mark(r=0.22).next_to(d2, UR, buff=-0.2), check_mark(r=0.22).next_to(cp2, UR, buff=-0.2))
        self.sfx("ding", -10)
        self.play(GrowArrow(mini), FadeIn(ok, scale=0.6), run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ only direction?
    def beat_needle(self, c):
        self.clear(c.t(0.05))
        N = ValueTracker(0.0)
        if PORTRAIT:
            title = am("አቅጣጫ ብቻ?", 50, weight=BOLD, color=C_DIR).move_to([L["cx"], 5.0, 0])
            cp = compass(1.05, ang=PI / 2).move_to([-1.85, 3.0, 0])
            dl = dial(N, 0.95, 10).move_to([1.45, 3.0, 0])
            o, top = np.array([-0.3, -2.1, 0]), 3.4
        else:
            title = am("አቅጣጫ ብቻ?", 52, weight=BOLD, color=C_DIR).move_to([0, 3.3, 0])
            cp = compass(1.4, ang=PI / 2).move_to([-4.3, 0.2, 0])
            dl = dial(N, 1.2, 10).move_to([4.4, 0.2, 0])
            o, top = np.array([0.0, -2.6, 0]), 4.9
        dq = lat("? m", 34, color=C_MAG, weight=BOLD).move_to(dl[0][0].get_center() + DOWN * 0.55)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(cp, scale=0.8), run_time=c.t(0.12))
        c.until(self.at(c, "ኮምፓሱ"))
        self.play(Indicate(cp.needle, color=C_DIR, scale_factor=1.2), run_time=0.5)
        c.until(self.at(c, "ግን"))
        start = Dot(o, radius=0.12, color=WHITE)
        self.add(start)
        ghosts = VGroup(*[varrow(o, o + UP * top * f, C_DIR, 6).set_opacity(0.5) for f in (0.25, 0.55, 0.8, 1.0)])
        qlbls = VGroup(*[lat(t, 26, color=C_MAG, weight=BOLD).next_to(o + UP * top * f, RIGHT, buff=0.15)
                         for t, f in (("1 m?", 0.25), ("3 m?", 0.55), ("5 m?", 0.8), ("8 m?", 1.0))])
        self.sfx("pop", -12)
        self.play(FadeIn(dl), FadeIn(dq), run_time=0.3)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(g), FadeIn(q)) for g, q in zip(ghosts, qlbls)], lag_ratio=0.35),
                  N.animate.set_value(8), run_time=1.2)
        self.play(N.animate.set_value(1), run_time=0.5, rate_func=there_and_back)
        c.until(self.at(c, "አይታወቅም"))
        unk = am("አይታወቅም!", 36, color=C_BAD, weight=BOLD)
        if PORTRAIT:
            unk.move_to([L["cx"], 1.6, 0]).shift(LEFT * 1.6)
        else:
            unk.next_to(dl, DOWN, buff=0.35)
        self.sfx("pop", -10)
        self.play(FadeIn(unk, scale=1.3), Wiggle(dq), run_time=0.6)
        c.until(self.at(c, "ርዝመት"))
        self.play(FadeOut(ghosts), FadeOut(qlbls), run_time=0.3)
        verdict = VGroup(am("ርዝመት የሌለው ቀስት", 30, color=INK, weight=BOLD), mtx(r"\neq", C_BAD, 44),
                         lat("quantity", 30, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        fit(verdict, L["max_w"] - 0.6)
        tagAD = VGroup(lat("A", 34, color=C_BAD, weight=BOLD), x_mark(r=0.2), lat("D", 34, color=C_BAD, weight=BOLD),
                       x_mark(r=0.2)).arrange(RIGHT, buff=0.15)
        vb = VGroup(verdict, tagAD).arrange(DOWN, buff=0.25)
        box = SurroundingRectangle(vb, color=C_BAD, buff=0.2, corner_radius=0.14, fill_color=BG, fill_opacity=0.95)
        g = VGroup(box, vb).set_z_index(12)
        g.move_to([L["cx"], -0.4, 0] if PORTRAIT else [0, -0.2, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(g, scale=0.8), cp.animate.set_opacity(0.4), run_time=max(0.4, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ sorting bins
    def bins(self):
        out = VGroup()
        for x, name, sub, col in ((-3.4, "SCALAR", "magnitude ብቻ", C_MAG), (3.4, "VECTOR", "magnitude + direction", C_VEC)):
            box = RoundedRectangle(corner_radius=0.25, width=5.6, height=4.3, stroke_color=col, stroke_width=4,
                                   fill_color=C_PANEL, fill_opacity=1).move_to([x, -0.75, 0])
            h = VGroup(lat(name, 36, color=col, weight=BOLD), am(sub, 24, color=col)).arrange(DOWN, buff=0.06)
            h.move_to(box.get_top() + DOWN * 0.55)
            out.add(VGroup(box, h))
        return out

    def beat_sort(self, c, items, first):
        if first:
            self.clear(c.t(0.05))
            self.bin_g = self.bins()
            title = am("እንለያቸው", 44, weight=BOLD).move_to([0, 3.35, 0])
            self.play(FadeIn(self.bin_g, shift=UP * 0.2), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.12))
            self.slots = [0, 0]
        for marker, text, side in items:
            c.until(self.at(c, marker))
            col = C_MAG if side == 0 else C_VEC
            ch = chip(text, col, arrow=side == 1).move_to([0, 2.35, 0])
            if text == "weight":
                ch[1][1].rotate(-PI / 2)
            self.sfx("pop", -12)
            self.play(FadeIn(ch, scale=0.6), run_time=0.25)
            k = self.slots[side]
            dest = self.bin_g[side][0].get_top() + DOWN * (1.45 + 0.82 * k)
            self.sfx("whoosh", -16)
            self.play(ch.animate.move_to(dest), run_time=0.45, rate_func=smooth)
            self.slots[side] += 1
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(lat("Scalar", 40, color=C_MAG, weight=BOLD), mtx("=", INK, 44), am("ቁጥር + unit", 36, color=C_MAG, weight=BOLD)
                    ).arrange(RIGHT, buff=0.2)
        l2 = VGroup(lat("Vector", 40, color=C_VEC, weight=BOLD), mtx("=", INK, 44), am("ቁጥር + unit", 36, color=C_MAG, weight=BOLD),
                    mtx("+", INK, 44), am("አቅጣጫ", 36, color=C_DIR, weight=BOLD)).arrange(RIGHT, buff=0.2)
        l3 = VGroup(am("'direction ብቻ'", 32, color=C_DIR, weight=BOLD), mtx(r"\Rightarrow", INK, 40),
                    am("ውጪ!", 32, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        rows = [l1, l2] if short else [l1, l2, l3]
        content = VGroup(head, *rows).arrange(DOWN, buff=0.4)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "ስኬለር"))
        self.play(FadeIn(rows[0], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ቬክተር"))
        self.sfx("ding", -12)
        self.play(FadeIn(rows[1], shift=UP * 0.2), run_time=0.5)
        if not short:
            c.until(self.at(c, "አቅጣጫ ብቻ"))
            self.sfx("pop", -10)
            self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
            self.play(Circumscribe(l3, color=C_BAD), run_time=max(0.4, min(1.0, c.left(0.6))))
        else:
            self.play(Circumscribe(l2, color=C_VEC), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok demo
    def beat_tt_demo(self, c):
        T = ValueTracker(0.0)
        th = thermometer(T, 2.6).move_to([-2.6, 3.4, 0])
        tnum = self.readout("", T, "°C", decimals=0, color=C_MAG, size=50)
        tnum.add_updater(lambda m: m.next_to(th[0][0], RIGHT, buff=0.5).shift(UP * 0.35))
        tnum.update()
        stag = VGroup(lat("Scalar", 34, color=C_MAG, weight=BOLD), am("ቁጥር ብቻ", 30, weight=BOLD)).arrange(RIGHT, buff=0.2)
        stag.next_to(tnum, DOWN, buff=0.35).align_to(tnum, LEFT)
        self.add(th, tnum)
        self.play(T.animate.set_value(25), run_time=max(0.8, self.at(c, "ቁጥር") - c.elapsed), rate_func=smooth)
        self.sfx("pop", -12)
        self.play(FadeIn(stag, shift=UP * 0.2), run_time=0.35)
        G, grid = self.walk_grid([-3.0, -2.2], 0.68)
        c.until(self.at(c, "አምስት"))
        self.play(FadeIn(grid), run_time=0.4)
        c.until(self.at(c, "ምስራቅ"))
        ae = varrow(G.P(0, 0), G.P(5, 0))
        le = mtx(r"5\,\mathrm{m}", C_MAG, 36).next_to(G.P(2.5, 0), UP, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(ae), FadeIn(le), run_time=0.6)
        c.until(self.at(c, "ሰሜን"))
        an = varrow(G.P(0, 0), G.P(0, 5))
        ln = mtx(r"5\,\mathrm{m}", C_MAG, 36).next_to(G.P(0, 2.5), RIGHT, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(an), FadeIn(ln), run_time=0.6)
        c.until(self.at(c, "ቦታው"))
        gap = DashedLine(G.P(0, 5), G.P(5, 0), color=C_BAD, stroke_width=4, dash_length=0.12)
        vtag = VGroup(lat("Vector", 34, color=C_VEC, weight=BOLD), am("ሌላ ቦታ!", 30, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        vtag.move_to(G.P(3.6, 3.6))
        self.sfx("ding", -10)
        self.play(Create(gap), FadeIn(vtag, scale=0.7), run_time=max(0.4, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"A": [am("'direction ብቻ' scalar የለም", s, color=INK)],
            "C": [lat("scalar", s, color=C_MAG, weight=BOLD), mtx(r"\leftrightarrow", INK, 34),
                  lat("vector", s, color=C_VEC, weight=BOLD), am("ተቀያይረዋል", s, color=INK)],
            "D": [am("ርዝመት የሌለው vector የለም", s, color=INK)]}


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
        self.build_question(Q, highlight=("difference",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "ስኬለርና"))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:   # the options are on screen; a 2-line caption would cover them
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("scalar") as c:
            self.clear(c.t(0.05))
            self.beat_scalar(c)
        with self.cue("walk") as c:
            self.clear(c.t(0.05))
            self.beat_walk(c)
        with self.cue("add") as c:
            self.beat_add(c)
        with self.cue("panel") as c:
            self.beat_panel(c)
        with self.cue("needle") as c:
            self.beat_needle(c)
        with self.cue("sort1") as c:
            self.beat_sort(c, [("ስፒድ", "speed", 0), ("ቬሎሲቲ", "velocity", 1),
                               ("ዲስታንስ", "distance", 0), ("ዲስፕሌስመንት", "displacement", 1)], True)
        with self.cue("sort2") as c:
            self.beat_sort(c, [("ማስ", "mass", 0), ("ዌይት", "weight", 1)], False)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for row in self.opts:   # undo the trap's colouring/dimming
                row.set_opacity(1)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["scalar፦ magnitude ብቻ (25 °C · 3 kg)",
                                "vector፦ magnitude + direction (5 m east)",
                                "'direction ብቻ' የሚባል quantity የለም"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "mean deviation · median")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("difference",))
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
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_demo") as c:
            self.clear(0.3)
            self.beat_tt_demo(c)
        with self.cue("needle") as c:
            self.beat_needle(c)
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
