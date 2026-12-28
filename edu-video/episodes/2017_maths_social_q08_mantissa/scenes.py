"""2017 E.C. Maths (Social) · Question 8 — the mantissa of log 0.00471 is log 4.71 (answer C).

What the animation shows:
    * hook: "log 0.00471" over a box that splits into two parts with a "?" in each — nothing coloured, no answer.
    * the two parts: log x = [characteristic | mantissa]; the characteristic is a whole number, the mantissa lives in
      0 ≤ m < 1 (a small ruler with a sliding dot and a live m readout that never reaches 1).
    * digit tiles 0 . 0 0 4 7 1: the decimal point hops right one place at a time (live hop counter 1, 2, 3) until the
      number is 4.71, so 0.00471 = 4.71 × 10⁻³.
    * log x = log 4.71 + log 10⁻³ = log 4.71 + (−3), built term by term.
    * number line −4 … 1: a blue arrow 0 → −3 (characteristic) then an orange arrow −3 → −2.327 (mantissa ≈ 0.6730);
      live readout log x.
    * same digits, same mantissa: 471 · 47.1 · 4.71 · 0.471 · 0.00471 — the characteristic column changes, the mantissa
      column stays 0.6730.
Colour code: characteristic / power of ten blue · mantissa / log 4.71 / the digits 4 7 1 orange · a negative
log (option D) pink. Option C is never coloured before the reveal.
TikTok: the full TikTok timeline runs 63 s, so the TikTok cut skips tt_tip (≈ 58 s); the hop is folded into `sci`.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_CH = "#38BDF8"      # characteristic / power of ten      -> blue
C_MA = "#FB923C"      # mantissa / log 4.71 / digits 4 7 1  -> orange
C_NEG = "#F472B6"     # a negative log (option D)          -> pink

_vs.SUB_COLOURS += [(r"characteristic(-ኡ|-ም)?", C_CH), (r"mantissa", C_MA)]

VERDICT = {"A": False, "B": False, "C": True, "D": False}
MANT = math.log10(4.71)          # 0.6730
LOGX = MANT - 3                  # −2.3270


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def mparts(parts, colors, size=40):
    m = MathTex(*parts, font_size=size)
    for p, c in zip(m, colors):
        p.set_color(c)
    return m


def chip(parts, color, fill=BG, pad=(0.4, 0.26), buff=0.18):
    g = VGroup(*parts).arrange(RIGHT, buff=buff)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, g.move_to(box))


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    # ------------------------------------------------------------------ the two-part box (hook + parts)
    def split_box(self, w, h=1.1):
        left = RoundedRectangle(corner_radius=0.14, width=w * 0.5, height=h, stroke_color=INK, stroke_width=3,
                                fill_color=C_PANEL, fill_opacity=1)
        right = left.copy().next_to(left, RIGHT, buff=0.12)
        return VGroup(left, right)

    def beat_hook(self, c):
        big = mtx(r"\log 0.00471", INK, 110 if not PORTRAIT else 84)
        w = 9.0 if not PORTRAIT else 6.0
        box = self.split_box(w, 1.3)
        qs = VGroup(*[lat("?", 72, color=C_ACC, weight=BOLD).move_to(b) for b in box])
        labs = VGroup(lat("characteristic", 34 if not PORTRAIT else 26, color=INK, weight=BOLD),
                      lat("mantissa", 34 if not PORTRAIT else 26, color=INK, weight=BOLD))
        if PORTRAIT:
            big.move_to([L["cx"], 3.6, 0])
            box.move_to([L["cx"], 1.2, 0])
        else:
            big.move_to([0, 2.0, 0])
            box.move_to([0, -0.4, 0])
        for lb, q, b in zip(labs, qs, box):
            lb.next_to(b, DOWN, buff=0.22)
            q.move_to(b)
        two = am("2 ክፍሎች", 34, color=DIM, weight=BOLD).next_to(box, UP, buff=0.2)
        self.sfx("whoosh", -12)
        self.play(Write(big), run_time=1.2)
        self.until_at(c, "ሁለት", 0.4)
        self.sfx("pop", -12)
        self.play(FadeIn(box, shift=UP * 0.2), FadeIn(two), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(q, scale=0.5) for q in qs], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(lb, shift=UP * 0.15) for lb in labs], lag_ratio=0.3), run_time=0.8)
        self.until_at(c, "ማንቲሳው", 0.2)
        self.sfx("boing", -12)
        self.play(Wiggle(qs[1]), Circumscribe(labs[1], color=C_ACC), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)
        self.hook = VGroup(big, box, qs, labs, two)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("mantissa",))
        for g in self.q_hl:
            g.set_color(C_MA)

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.45))
        self.until_at(c, "ማንቲሳ", 0.2)
        self.play(Circumscribe(self.q_hl, color=C_MA, buff=0.06), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    def beat_opts(self, c, marks=("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
        for i, mk in enumerate(marks):
            c.until(self.at(c, mk) if i else 0)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.tail(c)

    def right_slot(self, mob, rows):
        top = self.opts[rows[0]][0].get_top()[1]
        bot = self.opts[rows[-1]][0].get_bottom()[1]
        hmax = top - bot - 0.1
        if mob.height > hmax:
            mob.scale_to_fit_height(hmax)
        wmax = self.opts[0][0].width * (0.6 if PORTRAIT else 0.55)
        if mob.width > wmax:
            mob.scale_to_fit_width(wmax)
        right = self.opts[0][0].get_right()[0] - 0.25
        return mob.move_to([right - mob.width / 2, (top + bot) / 2, 0]).set_z_index(12)

    # ------------------------------------------------------------------ the trap: −3 is the characteristic
    def beat_trap(self, c):
        a = self.opts[0]
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  a[0].animate.set_stroke(C_BAD, width=5), run_time=c.t(0.06))
        s = 34 if not PORTRAIT else 30
        self.until_at(c, "አሉታዊ", 0.2)
        self.sfx("pop", -12)
        self.play(Wiggle(a[2]), run_time=0.6)
        self.until_at(c, "ካራክቴሪስቲክ", 0.2)
        c1 = chip([mtx("-3", C_CH, s + 8), mtx("=", INK, s + 6), lat("characteristic", s - 4, color=C_CH, weight=BOLD)],
                  C_CH)
        self.right_slot(c1, (0,))
        self.play(FadeIn(c1, shift=LEFT * 0.2), a[2].animate.set_color(C_CH), run_time=0.5)
        self.until_at(c, "ማንቲሳ", 0.2)
        c2 = chip([mtx(r"\neq", C_BAD, s + 10), lat("mantissa", s - 4, color=C_MA, weight=BOLD), lat("!", s, weight=BOLD)],
                  C_BAD)
        self.right_slot(c2, (1,))
        self.sfx("whoosh", -12)
        self.play(FadeIn(c2, scale=0.7), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ log x = characteristic + mantissa
    def beat_parts(self, c):
        w = 9.4
        box = self.split_box(w, 1.25).move_to([0.9, 1.6, 0])
        lx = mtx(r"\log x =", INK, 54).next_to(box, LEFT, buff=0.35)
        plus = mtx("+", INK, 50).move_to(box[0].get_right() + RIGHT * 0.06).set_z_index(5)
        t1 = lat("characteristic", 40, color=C_CH, weight=BOLD).move_to(box[0])
        t2 = lat("mantissa", 40, color=C_MA, weight=BOLD).move_to(box[1])
        n1 = VGroup(am("ሙሉ ቁጥር", 30, color=C_CH, weight=BOLD), mtx(r"\dots,-3,-2,-1,0,1,\dots", C_CH, 34)
                    ).arrange(DOWN, buff=0.12).next_to(box[0], DOWN, buff=0.25)
        n2 = mtx(r"0 \le m < 1", C_MA, 44).next_to(box[1], DOWN, buff=0.25)
        self.play(FadeIn(lx), FadeIn(box, shift=UP * 0.2), FadeIn(plus), run_time=0.7)
        self.until_at(c, "ሙሉ ቁጥሩ", 0.3)
        self.sfx("pop", -12)
        self.play(box[0].animate.set_stroke(C_CH, width=5), Write(t1), FadeIn(n1, shift=UP * 0.2), run_time=0.8)
        self.until_at(c, "ከዜሮ", 0.3)
        self.sfx("pop", -12)
        self.play(box[1].animate.set_stroke(C_MA, width=5), Write(t2), FadeIn(n2, shift=UP * 0.2), run_time=0.8)
        # the mantissa's home: a 0 … 1 ruler, the dot slides but never reaches 1
        x0, W, y = -1.0, 7.0, -1.65
        ax = Line([x0, y, 0], [x0 + W, y, 0], color=INK, stroke_width=4)
        t0 = VGroup(Line([x0, y - 0.15, 0], [x0, y + 0.15, 0], color=INK, stroke_width=4), mtx("0", C_MA, 36).move_to([x0, y - 0.45, 0]))
        hole = Circle(radius=0.11, color=C_MA, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([x0 + W, y, 0])
        t1_ = mtx("1", C_MA, 36).move_to([x0 + W, y - 0.45, 0])
        band = Line([x0, y, 0], [x0 + W, y, 0], color=C_MA, stroke_width=10, stroke_opacity=0.6)
        m = ValueTracker(0)
        dot = Dot([x0, y, 0], radius=0.12, color=C_MA).set_z_index(6)
        dot.add_updater(lambda d: d.move_to([x0 + W * m.get_value(), y, 0]))
        ro = self.readout("m", m, "", decimals=3, color=C_MA, size=40).next_to(ax, LEFT, buff=0.5)
        self.play(Create(ax), FadeIn(t0), FadeIn(hole), FadeIn(t1_), run_time=0.5)
        self.add(band, dot, ro)
        self.play(m.animate.set_value(0.999), run_time=max(0.6, min(2.0, c.left(0.6))), rate_func=there_and_back_with_pause)
        self.tail(c)

    # ------------------------------------------------------------------ digit tiles + the hopping decimal point
    def build_tiles(self, y, w=0.95):
        digs = "000471"
        tiles = VGroup()
        for i, d in enumerate(digs):
            sq = RoundedRectangle(corner_radius=0.12, width=w * 0.86, height=w * 1.1, stroke_color=DIM, stroke_width=2.5,
                                  fill_color=C_CARD, fill_opacity=1)
            t = lat(d, round(64 * w), color=C_MA if i >= 3 else INK, weight=BOLD).move_to(sq)
            tiles.add(VGroup(sq, t))
        tiles.arrange(RIGHT, buff=w * 0.24).move_to([L["cx"], y, 0])
        self.tiles = tiles
        self.pt = Dot(radius=0.11 * w / 0.95, color=C_CH).set_z_index(6)
        self.pt.move_to(self.pt_pos(0))
        return tiles

    def pt_pos(self, k):
        """decimal point between tile k and tile k+1."""
        a, b = self.tiles[k], self.tiles[k + 1]
        return np.array([(a.get_right()[0] + b.get_left()[0]) / 2, a.get_bottom()[1] + 0.12, 0])

    def hop(self, rt_each=0.6, counter_pos=None):
        nT = ValueTracker(0)
        ro = self.readout("", nT, "", decimals=0, color=C_CH, size=50)
        lab = am("ዝላይ", 30, color=C_CH, weight=BOLD)
        grp = VGroup(lab, ro).arrange(RIGHT, buff=0.2)
        grp.move_to(counter_pos if counter_pos is not None else self.tiles.get_right() + RIGHT * 1.4)
        ro.move_to(lab.get_right() + RIGHT * 0.45)
        self.add(lab, ro)
        arcs = VGroup()
        for k in range(3):
            a, b = self.pt_pos(k), self.pt_pos(k + 1)
            arc = ArcBetweenPoints(a + UP * (self.tiles.height + 0.15), b + UP * (self.tiles.height + 0.15),
                                   angle=-PI * 0.7, color=C_CH, stroke_width=5)
            arc.add_tip(tip_length=0.18)
            arcs.add(arc)
            self.sfx("pop", -14)
            self.play(Create(arc), self.pt.animate(path_arc=-PI * 0.7).move_to(b), nT.animate.set_value(k + 1),
                      run_time=rt_each)
        self.hop_grp = VGroup(arcs, lab, ro)
        return nT

    def beat_sci(self, c, tt=False):
        y = 3.55 if PORTRAIT else 1.75
        tiles = self.build_tiles(y, 0.82 if PORTRAIT else 0.95)
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tiles], lag_ratio=0.08), FadeIn(self.pt),
                  run_time=0.9)
        form = VGroup(mtx(r"a \times 10^{n}", INK, 44), mtx(r"(1 \le a < 10)", DIM, 36)).arrange(RIGHT, buff=0.3)
        form.move_to([L["cx"], 1.9 if PORTRAIT else 0.2, 0])
        self.play(FadeIn(form, shift=UP * 0.2), run_time=0.5)
        if tt:   # TikTok: the hop is folded in here
            self.until_at(c, "አራት ነጥብ", 0.5)
            self.hop(0.45, counter_pos=[L["cx"] + 1.7, 2.6, 0])
        e = mparts(["0.00471", "=", "4.71", r"\times", "10^{-3}"], [INK, INK, C_MA, INK, C_CH], 58 if not PORTRAIT else 50)
        e.move_to([L["cx"], 0.9 if PORTRAIT else -1.1, 0])
        fit(e, L["max_w"])
        self.until_at(c, "ጊዜ", 0.3)
        self.play(Write(e[0:3]), run_time=0.7)
        self.until_at(c, "በአሉታዊ", 0.3)
        self.play(FadeIn(e[3:], shift=UP * 0.2), run_time=max(0.3, min(0.7, c.left(0.5))))
        if tt:
            self.play(*[t.animate.set_opacity(0.25) for t in self.tiles[:3]], run_time=0.3)
        self.form, self.sci_eq = form, e
        self.tail(c)

    def beat_hop(self, c):
        self.play(FadeOut(self.form), run_time=0.3)
        self.remove(self.form)
        self.until_at(c, "ሶስት ቦታ", 0.6)
        self.hop(0.6)
        self.until_at(c, "አስር", 0.3)
        lead = SurroundingRectangle(self.tiles[:3], color=DIM, buff=0.08, corner_radius=0.1)
        self.play(*[t.animate.set_opacity(0.25) for t in self.tiles[:3]], Create(lead), run_time=0.5)
        self.play(FadeOut(lead), Indicate(self.sci_eq[4], color=C_CH, scale_factor=1.15),
                  Circumscribe(self.sci_eq[2], color=C_MA), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ log x = log 4.71 + (−3)
    def beat_split(self, c):
        s = 52 if not PORTRAIT else 50
        fam = set(self.get_mobject_family_members())
        out = [m for m in (getattr(self, "hop_grp", None), getattr(self, "tiles", None), getattr(self, "pt", None),
                           getattr(self, "form", None)) if m is not None and any(x in fam for x in m.get_family())]
        for m in out:
            m.suspend_updating()
        top = self.sci_eq
        self.play(*[FadeOut(m) for m in out], top.animate.scale(0.75).move_to([L["cx"], 4.6 if PORTRAIT else 3.0, 0]),
                  run_time=0.6)
        for m in out:   # their parts were added one by one: remove every part, not just the group
            self.remove(*m.get_family())
        e1 = mparts([r"\log x", "=", r"\log(4.71", r"\times", r"10^{-3})"], [INK, INK, C_MA, INK, C_CH], s)
        e2 = mparts(["=", r"\log 4.71", "+", r"\log 10^{-3}"], [INK, C_MA, INK, C_CH], s)
        e3 = mparts(["=", r"\log 4.71", "+", "(-3)"], [INK, C_MA, INK, C_CH], s)
        if PORTRAIT:
            col = VGroup(e1, e2, e3).arrange(DOWN, buff=0.4).move_to([L["cx"], 2.0, 0])
        else:
            col = VGroup(e1, e2, e3).arrange(DOWN, buff=0.35).move_to([0.6, 0.55, 0])
        e2.align_to(e1[1], LEFT)
        e3.align_to(e1[1], LEFT)
        fit(col, L["max_w"])
        self.play(Write(e1), run_time=1.0)
        self.until_at(c, "ሎግ ኤክስ", 0.3)
        rule = chip([am("የብዜት ሎግ፦", 26, weight=BOLD), mtx(r"\log(ab)=\log a+\log b", INK, 34)], DIM)
        fit(rule, L["max_w"] - 0.4)
        rule.next_to(col, DOWN, buff=0.35)
        self.play(FadeIn(e2, shift=DOWN * 0.2), FadeIn(rule), run_time=0.7)
        self.until_at(c, "ሲደመር", 0.3)
        self.play(FadeIn(e3, shift=DOWN * 0.2), run_time=0.6)
        self.play(Circumscribe(e3[3], color=C_CH), Circumscribe(e3[1], color=C_MA), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.eqs = VGroup(e1, e2, e3, rule)
        self.tail(c)

    # ------------------------------------------------------------------ number line: −3 then + 0.6730
    def beat_label(self, c):
        if PORTRAIT:
            x0, U, y = -3.05, 1.2, -0.15     # value v at x0 + (v + 4)·U
        else:
            x0, U, y = -5.6, 2.3, -0.9

        def P(v):
            return np.array([x0 + (v + 4) * U, y, 0])
        keep = self.eqs[2]
        gone = VGroup(self.eqs[0], self.eqs[1], self.eqs[3])
        self.play(FadeOut(gone), keep.animate.move_to([L["cx"], 3.35, 0] if PORTRAIT else [0, 1.85, 0]), run_time=0.5)
        ax = Line(P(-4), P(1), color=INK, stroke_width=4)
        ticks = VGroup(*[VGroup(Line(P(v) + DOWN * 0.15, P(v) + UP * 0.15, color=INK, stroke_width=3),
                                mtx(str(v), INK, 34).move_to(P(v) + DOWN * 0.45)) for v in range(-4, 2)])
        self.play(Create(ax), FadeIn(ticks), run_time=0.6)
        v = ValueTracker(0)
        dot = Dot(P(0), radius=0.13, color=INK).set_z_index(6)
        dot.add_updater(lambda d: d.move_to(P(v.get_value())))
        ro = self.readout(r"\log x", v, "", decimals=4, size=44)
        ro.move_to([L["cx"], y + 1.75, 0] if PORTRAIT else [4.9, 0.9, 0])
        self.add(dot, ro)
        self.until_at(c, "አሉታዊ", 0.3)
        a1 = Arrow(P(0) + UP * 0.55, P(-3) + UP * 0.55, buff=0, color=C_CH, stroke_width=7,
                   max_tip_length_to_length_ratio=0.08)
        l1 = VGroup(lat("characteristic", 30 if not PORTRAIT else 24, color=C_CH, weight=BOLD), mtx(r"= -3 = \bar{3}", C_CH, 40)
                    ).arrange(RIGHT, buff=0.15).next_to(a1, UP, buff=0.12)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a1), v.animate.set_value(-3), dot.animate.set_color(C_CH), run_time=1.2)
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=0.4)
        self.until_at(c, "ማንቲሳው", 0.3)
        a2 = Arrow(P(-3) + DOWN * 0.95, P(LOGX) + DOWN * 0.95, buff=0, color=C_MA, stroke_width=7,
                   max_tip_length_to_length_ratio=0.25)
        l2 = VGroup(lat("mantissa", 30 if not PORTRAIT else 24, color=C_MA, weight=BOLD),
                    mtx(r"= \log 4.71 \approx 0.6730", C_MA, 38)).arrange(RIGHT, buff=0.15)
        l2.next_to(a2, DOWN, buff=0.12)
        if l2.get_left()[0] < -L["max_w"] / 2 + L["cx"]:
            l2.align_to(ax, LEFT)
        cell = Rectangle(width=U, height=0.42, stroke_width=0, fill_color=C_MA, fill_opacity=0.18
                         ).move_to((P(-3) + P(-2)) / 2)
        self.sfx("pop", -12)
        self.play(FadeIn(cell), GrowArrow(a2), v.animate.set_value(LOGX), dot.animate.set_color(C_MA), run_time=1.2)
        self.play(FadeIn(l2, shift=DOWN * 0.15), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ same digits → same mantissa
    def beat_same(self, c):
        rows = [("471", "2"), ("47.1", "1"), ("4.71", "0"), ("0.471", "-1"), ("0.00471", "-3")]
        s = 46
        head = VGroup(lat("x", 34, color=DIM, weight=BOLD), lat("characteristic", 34, color=C_CH, weight=BOLD),
                      lat("mantissa", 34, color=C_MA, weight=BOLD))
        tbl = VGroup()
        for x, n in rows:
            tbl.add(VGroup(mtx(x, INK, s + 4), mtx(n, C_CH, s + 4), mtx("0.6730", C_MA, s + 4)))
        xs = [-3.8, 0.0, 3.8]
        y0 = 2.75
        for j, hm in enumerate(head):
            hm.move_to([xs[j], y0, 0])
        for i, r in enumerate(tbl):
            for j, cell in enumerate(r):
                cell.move_to([xs[j], y0 - 0.9 - i * 0.78, 0])
        rule = Line([-5.4, y0 - 0.4, 0], [5.4, y0 - 0.4, 0], color=DIM, stroke_width=2)
        self.play(FadeIn(head), Create(rule), run_time=0.5)
        span = max(2.0, min(5.0, self.at(c, "የሚቀየረው") - c.elapsed - 0.3))
        for r in tbl:
            self.sfx("pop", -16)
            self.play(FadeIn(r[0], shift=RIGHT * 0.2), FadeIn(r[2], shift=RIGHT * 0.2), run_time=span / 5)
        col = SurroundingRectangle(VGroup(head[2], *[r[2] for r in tbl]), color=C_MA, buff=0.15, corner_radius=0.12)
        self.play(Create(col), run_time=0.5)
        self.until_at(c, "የሚቀየረው", 0.2)
        self.play(LaggedStart(*[FadeIn(r[1], scale=0.6) for r in tbl], lag_ratio=0.15),
                  run_time=max(0.5, min(1.4, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def reset_rows(self):
        for row in self.opts:
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)
            row[2].set_color(INK)

    def beat_why_ab(self, c):
        s = 30 if not PORTRAIT else 26
        items = [(0, 0.0, [mtx("-3", C_CH, s + 4), lat("= characteristic", s - 4, color=C_CH, weight=BOLD)]),
                 (1, self.at(c, "ቢ"), [am("ምልክቱም ስህተት", s - 4, weight=BOLD), mtx("(3 \\neq -3)", INK, s)])]
        for i, t, parts in items:
            c.until(t + 0.2)
            ch = self.row_chip(i, parts, C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_why_d(self, c):
        s = 30
        ch = self.row_chip(3, [mtx(r"\log 0.471 = \log 4.71 - 1 \approx -0.327 < 0", C_NEG, s)], C_BAD)
        c.until(0.4)
        self.sfx("pop", -14)
        self.play(self.opts[3].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.5)
        self.until_at(c, "ማንቲሳ", 0.3)
        note = chip([lat("mantissa", 28, color=C_MA, weight=BOLD), mtx(r"\ge 0", C_MA, 36), am("ሁሌም", 26, weight=BOLD)], C_MA)
        note.next_to(self.qcard, DOWN, buff=0.2)
        if note.get_bottom()[1] < L["sub_top"] + 0.1:
            note = self.row_chip(2, [lat("mantissa", 24, color=C_MA, weight=BOLD), mtx(r"\ge 0", C_MA, 32)], C_MA)
            note.shift(LEFT * 2.6)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        f1 = mparts(["x =", "a", r"\times", "10^{n}"], [INK, C_MA, INK, C_CH], 46)
        l1 = VGroup(am("1. ጻፉ፦", 34, weight=BOLD), f1, mtx(r"(1 \le a < 10)", DIM, 36)).arrange(RIGHT, buff=0.25)
        l2 = VGroup(am("2.", 34, weight=BOLD), mtx("n", C_CH, 46), mtx(r"\to", INK, 42),
                    lat("characteristic", 34, color=C_CH, weight=BOLD)).arrange(RIGHT, buff=0.22)
        l3 = VGroup(am("3.", 34, weight=BOLD), mtx(r"\log a", C_MA, 46), mtx(r"\to", INK, 42),
                    lat("mantissa", 34, color=C_MA, weight=BOLD)).arrange(RIGHT, buff=0.22)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.08))
        self.until_at(c, "ቁጥሩን", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "የአስሩ", 0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "የቀረው", 0.3)
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_MA), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.beat_q1(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("parts") as c:
            self.clear(c.t(0.05))
            self.beat_parts(c)
        with self.cue("sci") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.05))
            self.beat_sci(c)
        with self.cue("hop") as c:
            self.beat_hop(c)
        with self.cue("split") as c:
            self.beat_split(c)
        with self.cue("label") as c:
            self.beat_label(c)
        with self.cue("same") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.05))
            self.beat_same(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why_ab") as c:
            self.beat_why_ab(c)
        with self.cue("why_d") as c:
            self.beat_why_d(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["0.00471 = 4.71 × 10⁻³",
                                "characteristic = −3",
                                "mantissa = log 4.71 → C"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "arithmetic series · ደመወዝ ጭማሪ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16 (tt_tip skipped: see module note)
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Circumscribe(self.q_hl, color=C_MA, buff=0.06), run_time=max(0.3, c.left(0.6)))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("sci") as c:
            self.clear(c.t(0.04))
            self.beat_sci(c, tt=True)
        with self.cue("split") as c:
            self.beat_split(c)
        with self.cue("label") as c:
            self.beat_label(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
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
