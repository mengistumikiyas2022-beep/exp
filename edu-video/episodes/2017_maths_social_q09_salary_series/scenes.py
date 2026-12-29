"""2017 E.C. Maths (Social) · Question 9 — 8 years of a rising monthly salary: 12 × S₈ = 3,888,000 Birr (answer B).

What the animation shows:
    * hook: "30,000 ብር / ወር" and "+3,000 በየዓመቱ" chips over a staircase of 8 bars, brace "ጠቅላላ = ?" (no answer).
    * the staircase: one bar per year, height = that year's MONTHLY salary (30, 33, … 51 thousand); the orange cap on
      each bar is the +3,000 raise (d). Bars rise as the narrator reads 30, 33, 36 …
    * a₈: the seven orange caps fly onto bar 1; a live label climbs 30 → 51, so a₈ = a₁ + 7d = 51,000.
    * Gauss pairs: bar 8 flips onto bar 1, 7 onto 2, 6 onto 3, 5 onto 4 — four equal columns of 81 (live pair count),
      so S₈ = 4 × 81,000 = 324,000 (live readout), which is option D's number.
    * the month grid: 8 rows (years) × 12 columns (months). The 324,000 is ONE column only; the column copies across
      all 12 months → 12 × 324,000 = 3,888,000 (live readout).
    * check: each row's annual salary (360,000 … 612,000) on the right; 4 × (360,000 + 612,000) = 3,888,000 ✓.
Colour code: monthly salary / a₁, a₈ blue · the raise d orange · a pair sum (81) teal · months / × 12 / totals yellow ·
the trap D red. Option B is never coloured before the reveal.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_MO = "#38BDF8"      # monthly salary, a₁, a₈, S₈     -> blue
C_D = "#FB923C"       # the yearly raise d = 3,000      -> orange
C_PR = "#2DD4BF"      # a pair sum a₁ + a₈ = 81,000     -> teal
C_YR = C_ACC          # months, × 12, annual totals      -> yellow
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"\+3,000|d = 3,000", C_D), (r"× 12", C_YR), (r"81,000", C_PR)]

VERDICT = {"A": False, "B": True, "C": False, "D": False}
VALS = [30 + 3 * i for i in range(8)]          # monthly salary in each year, thousands of Birr


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def chip(parts, color, fill=BG, pad=(0.4, 0.26), buff=0.18):
    g = VGroup(*parts).arrange(RIGHT, buff=buff)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, g.move_to(box))


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    PX, PW = 3.95, 4.6          # YouTube right-hand maths panel: centre x, max width

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def panel(self, m, y):
        """place m in the maths area: the right panel (16:9) or under the chart (9:16)."""
        if PORTRAIT:
            fit(m, L["max_w"] - 0.4)
            return m.move_to([L["cx"], y, 0])
        fit(m, self.PW)
        return m.move_to([self.PX, y, 0])

    # ------------------------------------------------------------------ the salary staircase
    def chart_geom(self, hook=False):
        if PORTRAIT:
            s = 0.74
            return dict(x0=L["cx"] - 3.5 * s, s=s, bw=0.54, base=-0.6 if hook else 0.75,
                        k=(2.6 / 51) if hook else (3.75 / 81), fs=22)
        if hook:
            return dict(x0=-3.5 * 0.95, s=0.95, bw=0.68, base=-1.75, k=3.1 / 51, fs=24)
        return dict(x0=-5.7, s=0.88, bw=0.64, base=-2.15, k=4.7 / 81, fs=24)

    def build_chart(self, G, body_op=0.9):
        bars, labs, yrs = VGroup(), VGroup(), VGroup()
        for i, v in enumerate(VALS):
            x = G["x0"] + i * G["s"]
            bh = (v - (3 if i else 0)) * G["k"]
            body = Rectangle(width=G["bw"], height=bh, stroke_width=0, fill_color=C_MO, fill_opacity=body_op)
            body.move_to([x, G["base"] + bh / 2, 0])
            parts = [body]
            if i:
                cap = Rectangle(width=G["bw"], height=3 * G["k"], stroke_width=0, fill_color=C_D, fill_opacity=1)
                parts.append(cap.next_to(body, UP, buff=0))
            bars.add(VGroup(*parts))
            labs.add(lat(str(v), G["fs"], weight=BOLD).next_to(bars[-1], UP, buff=0.1).set_z_index(5))
            yrs.add(lat(str(i + 1), G["fs"] - 2, color=DIM, weight=BOLD).move_to([x, G["base"] - 0.28, 0]))
        axis = Line([G["x0"] - G["s"] * 0.6, G["base"], 0], [G["x0"] + 7.6 * G["s"], G["base"], 0],
                    color=DIM, stroke_width=3)
        self.G, self.bars, self.labs, self.yrs, self.axis = G, bars, labs, yrs, axis
        return bars, labs, yrs, axis

    def chart_captions(self):
        G = self.G
        fs = 20 if PORTRAIT else 24
        unit = am("ሺህ ብር / ወር", fs, color=C_MO, weight=BOLD)
        yr = am("ዓመት", fs - 2, color=DIM, weight=BOLD)
        if PORTRAIT:
            unit.move_to([2.0, 5.0, 0])
            yr.next_to(self.yrs[-1], RIGHT, buff=0.18)
        else:
            unit.move_to([-0.6, 3.3, 0])
            yr.next_to(self.yrs[-1], RIGHT, buff=0.22)
        self.caps_txt = VGroup(unit, yr)
        return self.caps_txt

    def top_of(self, i, v=None):
        G = self.G
        return G["base"] + (VALS[i] if v is None else v) * G["k"]

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        G = self.chart_geom(hook=True)
        bars, labs, yrs, axis = self.build_chart(G, body_op=0.55)
        s = 50 if not PORTRAIT else 46
        c1 = chip([mtx(r"30{,}000", C_MO, s + 6), am("ብር / ወር", s - 14, weight=BOLD)], C_MO)
        c2 = chip([mtx(r"+3{,}000", C_D, s + 6), am("በየዓመቱ", s - 14, weight=BOLD)], C_D)
        if PORTRAIT:
            c1.move_to([L["cx"], 4.55, 0])
            c2.move_to([L["cx"], 3.65, 0])
        else:
            c1.move_to([-3.2, 3.1, 0])
            c2.move_to([3.2, 3.1, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(c1, shift=DOWN * 0.2), Create(axis), run_time=0.6)
        self.play(GrowFromEdge(bars[0], DOWN), run_time=0.5)
        self.until_at(c, "በየዓመቱ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(c2, shift=DOWN * 0.2), run_time=0.45)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars[1:]], lag_ratio=0.25), run_time=1.6)
        self.until_at(c, "በስምንት", 0.2)
        self.play(LaggedStart(*[FadeIn(y, shift=UP * 0.1) for y in yrs], lag_ratio=0.1), run_time=0.7)
        self.until_at(c, "በአጠቃላይ", 0.3)
        br = Brace(bars, UP, buff=0.12, color=C_YR)
        q = VGroup(am("ጠቅላላ", 40 if not PORTRAIT else 36, weight=BOLD), lat("= ?", 46, color=C_YR, weight=BOLD)
                   ).arrange(RIGHT, buff=0.2).next_to(br, UP, buff=0.1)
        self.sfx("boing", -12)
        self.play(GrowFromCenter(br), FadeIn(q, shift=UP * 0.15), run_time=0.6)
        self.play(Wiggle(q[1]), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)
        self.hook = VGroup(c1, c2, bars, yrs, axis, br, q)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("monthly", "every year", "8th year"))
        hl = VGroup()
        for phrase, col in (("monthly", C_MO), ("every year", C_D), ("8th year", C_YR)):
            got = VGroup()
            for line in self.q_stem:
                g = find_word(line, phrase)
                if g is not None:
                    got.add(g)
                    break
            if not len(got):     # phrase wrapped over a line break: colour it word by word
                for w in phrase.split():
                    for line in self.q_stem:
                        g = find_word(line, w)
                        if g is not None:
                            got.add(g)
                            break
            got.set_color(col)
            hl.add(got)
        self.hl_mo, self.hl_yr, self.hl_8 = hl
        for r in self.opts:      # bare numbers are set as plain text: make them as big as a maths option would be
            r[2].scale(1.45, about_edge=LEFT)
        self.q_hl = VGroup(*hl)

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        self.play(Circumscribe(self.hl_mo, color=C_MO, buff=0.06), run_time=0.7)
        self.until_at(c, "በየዓመቱ", 0.2)
        self.play(Circumscribe(self.hl_yr, color=C_D, buff=0.06), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_q2(self, c):
        c.until(0.3)
        self.play(Circumscribe(self.hl_8, color=C_YR, buff=0.06), run_time=0.8)
        self.until_at(c, "በአጠቃላይ", 0.2)
        tot = None
        for line in self.q_stem:
            tot = find_word(line, "total")
            if tot is not None:
                break
        if tot is not None:
            self.play(Circumscribe(tot, color=C_YR, buff=0.06), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ the trap: D adds only one month per year
    def beat_trap(self, c):
        d = self.opts[3]
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 2)],
                  d[0].animate.set_stroke(C_BAD, width=5), run_time=c.t(0.06))
        self.until_at(c, "ዲ፣", 0.2)
        self.sfx("pop", -12)
        self.play(Wiggle(d[2]), run_time=0.6)
        self.until_at(c, "የወር", 0.2)
        c1 = self.row_chip(3, [am("8 የወር ደመወዞች ብቻ ተደመሩ", 26, weight=BOLD)], C_BAD)
        self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.5)
        self.until_at(c, "ግን", 0.2)
        c2 = chip([am("1 ዓመት", 30, weight=BOLD), mtx("=", INK, 40), mtx("12", C_YR, 46), am("ወር", 30, color=C_YR,
                                                                                         weight=BOLD)], C_YR)
        c2.next_to(self.qcard, DOWN, buff=0.22)
        if c2.get_bottom()[1] < L["sub_top"] + 0.1:
            c2 = self.row_chip(2, list(c2[1]), C_YR)
        self.sfx("whoosh", -12)
        self.play(FadeIn(c2, scale=0.8), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the staircase (arithmetic sequence)
    def beat_ladder(self, c):
        G = self.chart_geom()
        bars, labs, yrs, axis = self.build_chart(G)
        caps = self.chart_captions()
        self.play(Create(axis), FadeIn(yrs), FadeIn(caps), run_time=0.6)
        for i, mk in enumerate(("ሰላሳ ሺህ", "ሰላሳ ሶስት", "ሰላሳ ስድስት")):
            self.until_at(c, mk, 0.15)
            self.sfx("pop", -14)
            self.play(GrowFromEdge(bars[i], DOWN), FadeIn(labs[i], shift=UP * 0.15), run_time=0.45)
        self.until_at(c, "እያለ", 0.2)
        self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(b, DOWN), FadeIn(lb, shift=UP * 0.15))
                                for b, lb in zip(bars[3:], labs[3:])], lag_ratio=0.3), run_time=1.6)
        self.until_at(c, "ይህ", 0.2)
        if PORTRAIT:
            return self.tail(c)
        title = lat("Arithmetic sequence", 30, color=INK, weight=BOLD)
        rows = VGroup(mtx(r"a_1 = 30{,}000", C_MO, 42), mtx(r"d = 3{,}000", C_D, 42), mtx(r"n = 8", INK, 42))
        blk = VGroup(title, rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)).arrange(DOWN, buff=0.3)
        self.panel(blk, 1.55)
        self.sfx("pop", -12)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rows], lag_ratio=0.35),
                  *[Indicate(b[1], color=YELLOW, scale_factor=1.0) for b in bars[1:]],
                  run_time=max(0.5, min(1.6, c.left(0.7))))
        self.ladder_panel = blk
        self.tail(c)

    def beat_last(self, c):
        G = self.G
        self.play(Circumscribe(VGroup(self.bars[7], self.labs[7], self.yrs[7]), color=C_MO, buff=0.08), run_time=0.8)
        self.until_at(c, "ሰባት", 0.2)
        # the seven raises (orange caps) fly onto year 1: 30 + 7 × 3 climbs to the height of year 8
        tr = ValueTracker(30)
        ro = self.readout("", tr, "", decimals=0, color=C_D, size=G["fs"] + 4)
        num = ro[1]
        num.add_updater(lambda m: m.move_to([G["x0"], self.top_of(0, tr.get_value()) + 0.24, 0]))
        flies, moves = VGroup(), []
        for m, i in enumerate(range(1, 8)):
            cp = self.bars[i][1].copy().set_z_index(3)
            flies.add(cp)
            tgt = cp.copy().move_to([G["x0"], self.top_of(0, 30 + 3 * m) + 1.5 * G["k"], 0])
            moves.append(Transform(cp, tgt, path_arc=0.9))
        self.remove(self.labs[0])
        self.add(*flies, ro)
        dash = DashedLine([G["x0"] - G["bw"] / 2, self.top_of(7), 0], [G["x0"] + 7 * G["s"] + G["bw"] / 2, self.top_of(7), 0],
                          color=C_MO, stroke_width=3, dash_length=0.12)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*moves, lag_ratio=0.35), tr.animate.set_value(51), run_time=2.6, rate_func=linear)
        self.play(Create(dash), run_time=0.4)
        eqs = VGroup(mtx(r"a_8 = a_1 + 7d", INK, 44),
                     mtx(r"= 30{,}000 + 21{,}000", INK, 40),
                     mtx(r"= 51{,}000", C_MO, 48)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        eqs[0][0][0:2].set_color(C_MO)
        eqs[0][0][3:5].set_color(C_MO)
        eqs[0][0][6:8].set_color(C_D)
        self.panel(eqs, -0.9)
        self.play(FadeIn(eqs[0], shift=LEFT * 0.2), FadeIn(eqs[1], shift=LEFT * 0.2), run_time=0.6)
        self.until_at(c, "ሃምሳ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(eqs[2], shift=LEFT * 0.2), Indicate(self.labs[7], color=C_MO, scale_factor=1.0),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.last_bits = VGroup(flies, ro, dash)
        self.last_eqs = eqs
        self.tail(c)

    # ------------------------------------------------------------------ Gauss pairs: 8 on 1, 7 on 2, 6 on 3, 5 on 4
    def flip(self, i, rt, labels=True):
        G = self.G
        j = 7 - i
        b = self.bars[j]
        h = VALS[j] * G["k"]
        b.generate_target()
        b.target.rotate(PI).move_to([G["x0"] + i * G["s"], self.top_of(i) + h / 2, 0])
        b.target[0].set_fill(C_PR, opacity=0.9)
        lab = lat(str(VALS[i] + VALS[j]), G["fs"] + 2, color=C_PR, weight=BOLD)
        lab.move_to([G["x0"] + i * G["s"], self.top_of(i) + h + 0.26, 0]).set_z_index(5)
        pair = lat(f"{i + 1}+{j + 1}", G["fs"] - 4, color=C_PR, weight=BOLD).move_to(self.yrs[i])
        self.sfx("whoosh", -14)
        self.play(MoveToTarget(b, path_arc=-PI * 0.55), FadeOut(self.labs[i]), FadeOut(self.labs[j]),
                  FadeOut(self.yrs[j]), Transform(self.yrs[i], pair), run_time=rt)
        self.play(FadeIn(lab, shift=DOWN * 0.15), run_time=0.2)
        return lab

    def beat_pairs(self, c, tt=False):
        G = self.G
        out = [m for m in (getattr(self, "last_bits", None), getattr(self, "last_eqs", None),
                           getattr(self, "ladder_panel", None)) if m is not None]
        if out:
            self.last_bits[1][1].clear_updaters()
            self.play(*[FadeOut(m) for m in out], FadeIn(self.labs[0]), run_time=0.4)
            for m in out:
                self.remove(*m.get_family())
        n = ValueTracker(0)
        cnt = VGroup(am("ጥንዶች", 34 if not PORTRAIT else 30, color=C_PR, weight=BOLD), mtx("=", INK, 44))
        cnt.arrange(RIGHT, buff=0.2)
        ro = self.readout("", n, "", decimals=0, color=C_PR, size=52)
        eq = VGroup(mtx(r"a_1 + a_8 = 81{,}000", C_PR, 46))
        if not PORTRAIT:
            eq.add(mtx(r"(30{,}000 + 51{,}000)", DIM, 34))
            eq.arrange(DOWN, buff=0.14)
        if PORTRAIT:
            self.panel(eq, -0.1)
            cnt.move_to([L["cx"] + 1.6, 3.9, 0])
        else:
            self.panel(eq, 2.3)
            cnt.move_to([self.PX - 0.3, 1.3, 0])
        ro.next_to(cnt, RIGHT, buff=0.2)
        self.add(cnt, ro)
        labs81 = [self.flip(0, 0.6 if tt else 1.2)]
        self.play(n.animate.set_value(1), run_time=0.15)
        if not tt:
            self.until_at(c, "ሰማንያ", 0.2)
        self.play(Write(eq), run_time=0.5 if tt else 0.8)
        if not tt:
            self.until_at(c, "እንደዚህ", 1.0)
        for i in (1, 2, 3):
            labs81.append(self.flip(i, 0.35 if tt else 0.5))
            self.play(n.animate.set_value(i + 1), run_time=0.1)
        lvl = DashedLine([G["x0"] - G["bw"] / 2 - 0.1, self.top_of(0, 81), 0],
                         [G["x0"] + 3 * G["s"] + G["bw"] / 2 + 0.1, self.top_of(0, 81), 0],
                         color=C_PR, stroke_width=3, dash_length=0.1)
        self.play(Create(lvl), run_time=0.3)
        self.pair_bits = VGroup(*labs81, lvl, cnt, ro, eq)
        if not tt:
            self.until_at(c, "አራት", 0.2)
            self.frozen(ro, Circumscribe(VGroup(cnt, ro), color=C_PR), run_time=max(0.3, min(0.9, c.left(0.6))))
            self.tail(c)

    def beat_sum(self, c, tt=False):
        f = mtx(r"S_8 = \frac{n}{2}\,(a_1 + a_8)", INK, 44)
        tr = ValueTracker(0)
        ro = self.readout("S_8", tr, "", decimals=0, color=C_MO, size=52)
        if PORTRAIT:
            e2 = mtx(r"S_8 = 4 \times 81{,}000", INK, 42)
            e2[0][5:].set_color(C_PR)
            self.panel(e2, -0.95)
            ro.move_to([L["cx"], -1.8, 0]).shift(RIGHT * (L["cx"] - 1.9 - ro.get_left()[0]))
        else:
            e2 = mtx(r"= 4 \times 81{,}000", INK, 44)
            e2[0][3:].set_color(C_PR)
            self.panel(f, 0.15)
            self.panel(e2, -0.65)
            e2.align_to(f[0][2], LEFT)
            ro.move_to([self.PX, -1.6, 0]).shift(RIGHT * (self.PX - 2.0 - ro.get_left()[0]))
        if not PORTRAIT:
            self.play(FadeIn(f, shift=LEFT * 0.2), run_time=0.6)
            self.until_at(c, "አራት ጊዜ", 0.2)
        self.play(FadeIn(e2, shift=LEFT * 0.2), run_time=0.5)
        if not tt:
            self.until_at(c, "ሶስት መቶ", 0.3)
        else:
            self.until_at(c, "ሶስት መቶ", 0.6)
        self.add(ro)
        self.sfx("tick", -12)
        self.play(tr.animate.set_value(324000), run_time=1.3, rate_func=rate_functions.ease_out_cubic)
        self.sum_bits = VGroup(f, e2, ro) if not PORTRAIT else VGroup(e2, ro)
        if not tt:
            d = chip([lat("= D ?", 26, color=C_BAD, weight=BOLD)], C_BAD, pad=(0.3, 0.18))
            d.next_to(ro, RIGHT, buff=0.25)
            if d.get_right()[0] > config.frame_width / 2 - 0.15:
                d.next_to(ro, DOWN, buff=0.15)
            self.play(FadeIn(d, scale=0.7), run_time=max(0.2, min(0.5, c.left(0.5))))
            self.sum_bits.add(d)
        self.tail(c)

    # ------------------------------------------------------------------ the month grid: 8 years × 12 months
    def grid_geom(self):
        if PORTRAIT:
            cs = 0.42
            return dict(cs=cs, left=L["cx"] - 6 * cs, top=4.35, fs=16)
        return dict(cs=0.4, left=-5.0, top=2.6, fs=18)

    def build_grid(self):
        G = self.grid_geom()
        cs, left, top = G["cs"], G["left"], G["top"]
        ghost, cols = VGroup(), VGroup()
        for j in range(12):
            col = VGroup()
            for i in range(8):
                p = [left + (j + 0.5) * cs, top - (i + 0.5) * cs, 0]
                ghost.add(Square(cs, stroke_color=DIM, stroke_width=1.5, stroke_opacity=0.55).move_to(p))
                col.add(Square(cs, stroke_color=BG, stroke_width=2, fill_color=C_MO,
                               fill_opacity=0.38 + 0.08 * i).move_to(p))
            cols.add(col)
        yrs = VGroup(*[lat(str(i + 1), G["fs"] + 2, color=DIM, weight=BOLD).move_to([left - 0.3, top - (i + 0.5) * cs, 0])
                       for i in range(8)])
        mons = VGroup(*[lat(str(j + 1), G["fs"], color=DIM, weight=BOLD).move_to([left + (j + 0.5) * cs, top + 0.24, 0])
                        for j in range(12)])
        mcap = am("ወር", G["fs"] + 2, color=C_YR, weight=BOLD).move_to([left - 0.32, top + 0.24, 0])
        ycap = am("ዓመት", G["fs"] + 2, color=DIM, weight=BOLD).move_to([left - 0.32, top - 8 * cs - 0.26, 0])
        self.GG, self.ghost, self.cols, self.gyrs, self.mons = G, ghost, cols, yrs, mons
        self.gcaps = VGroup(mcap, ycap)

    def show_grid(self, rt=0.6):
        self.build_grid()
        self.play(FadeIn(self.ghost), FadeIn(self.gyrs), FadeIn(self.mons), FadeIn(self.gcaps), run_time=rt)
        self.play(LaggedStart(*[GrowFromEdge(s, UP) for s in self.cols[0]], lag_ratio=0.12),
                  self.mons[0].animate.set_color(C_YR), run_time=0.8)

    def sweep(self, rt):
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(col, shift=RIGHT * 0.12), self.mons[j + 1].animate.set_color(C_YR))
                                for j, col in enumerate(self.cols[1:])], lag_ratio=0.5), run_time=rt)

    def beat_stop(self, c):
        self.show_grid()
        one = VGroup(mtx(r"324{,}000", C_MO, 50), am("= ከየዓመቱ 1 ወር ብቻ", 30, weight=BOLD)).arrange(DOWN, buff=0.18)
        self.panel(one, 1.75)
        box = SurroundingRectangle(self.cols[0], color=C_MO, buff=0.05, corner_radius=0.05)
        self.until_at(c, "ይህ", 0.2)
        self.sfx("pop", -12)
        self.play(Create(box), FadeIn(one, shift=LEFT * 0.2), run_time=0.6)
        self.until_at(c, "ስለዚህ", 0.2)
        self.play(FadeOut(box), run_time=0.2)
        self.sweep(max(0.6, c.left(0.85)))
        self.stop_txt = one
        self.tail(c)

    def beat_total(self, c, tt=False):
        e1 = mtx(r"12 \times 324{,}000", INK, 48)
        e1[0][0:2].set_color(C_YR)
        e1[0][3:].set_color(C_MO)
        eqs = mtx("=", INK, 56)
        tr = ValueTracker(0)
        ro = self.readout("", tr, "", decimals=0, color=C_YR, size=60)
        birr = am("ብር", 36, color=C_YR, weight=BOLD)
        final = VGroup(eqs.copy(), DecimalNumber(3888000, num_decimal_places=0, font_size=60), birr.copy()
                       ).arrange(RIGHT, buff=0.22)   # centre the finished line "= 3,888,000 ብር"
        if PORTRAIT:
            self.panel(e1, -0.55)
            eqs.move_to([L["cx"] - final.width / 2 + eqs.width / 2, -1.55, 0])
        else:
            self.panel(e1, 0.65)
            eqs.move_to([self.PX - final.width / 2 + eqs.width / 2, -0.25, 0])
        ro[1].next_to(eqs, RIGHT, buff=0.25)
        self.play(FadeIn(e1, shift=LEFT * 0.2), run_time=0.5)
        if tt:
            self.until_at(c, "ሶስት ሚሊዮን", 0.4)
        self.add(eqs, ro)
        self.sfx("tick", -10)
        self.play(tr.animate.set_value(3888000), run_time=max(0.8, min(2.4, c.left(0.6))),
                  rate_func=rate_functions.ease_out_cubic)
        ro[1].clear_updaters()
        birr.next_to(ro[1], RIGHT, buff=0.2)
        self.sfx("ding", -10)
        allc = VGroup(*self.cols)
        self.play(FadeIn(birr), Circumscribe(allc, color=C_YR, buff=0.06), run_time=max(0.3, min(1.0, c.left(0.7))))
        self.total_bits = VGroup(e1, eqs, ro, birr)
        self.tail(c)

    def beat_check(self, c):
        G = self.GG
        cs, left, top = G["cs"], G["left"], G["top"]
        head = am("በዓመት", 20, color=C_YR, weight=BOLD).move_to([left + 12 * cs + 0.75, top + 0.24, 0])
        tots = VGroup(*[lat(f"{12 * v},000", 21, color=C_YR, weight=BOLD).move_to([left + 12 * cs + 0.75,
                                                                                    top - (i + 0.5) * cs, 0])
                        for i, v in enumerate(VALS)])
        self.play(FadeIn(head), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.15) for t in tots], lag_ratio=0.3),
                  run_time=max(0.8, min(2.4, self.at(c, "ድምሩ") - c.elapsed - 0.2)))
        self.play(self.total_bits.animate.shift(UP * 0.55), FadeOut(self.stop_txt), run_time=0.4)
        e = mtx(r"4 \times (360{,}000 + 612{,}000)", INK, 38)
        e[0][3:10].set_color(C_PR)
        e[0][11:18].set_color(C_PR)
        ok = mtx(r"= 3{,}888{,}000\ \checkmark", C_GOOD, 46)
        self.panel(e, -0.9)
        self.panel(ok, -1.7)
        self.play(Circumscribe(tots[0], color=C_PR, buff=0.05), Circumscribe(tots[7], color=C_PR, buff=0.05),
                  FadeIn(e, shift=LEFT * 0.2), run_time=0.8)
        self.until_at(c, "ሶስት", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(ok, shift=LEFT * 0.2), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_why_d(self, c):
        self.beat_why_wrong(c, {"D": [mtx(r"324{,}000", C_BAD, 30), am("= 1 ወር ብቻ ·", 24, weight=BOLD),
                                      mtx(r"\times 12", C_YR, 32), am("ተረስቷል", 24, weight=BOLD)]})
        self.tail(c)

    def beat_why_ac(self, c):
        a = [am("ጭማሪ በዓመት 3,000 ብቻ ቢሆን", 24, weight=BOLD), mtx(r"4\,(720{,}000 + 21{,}000)", INK, 30)]
        cc = [mtx(r"4\,(720{,}000 + 8 \cdot 3{,}000)", INK, 30), am("7d ሳይሆን 8d", 24, color=C_D, weight=BOLD)]
        for i, parts, t in ((0, a, 0.2), (2, cc, self.at(c, "ሲ ደግሞ"))):
            c.until(t)
            ch = self.row_chip(i, parts, C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        l1 = VGroup(am("ወር ነው ወይስ ዓመት?", 34, weight=BOLD), am("unit ተከታተሉ", 34, color=C_YR, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        l2 = VGroup(mtx(r"S_n = \frac{n}{2}\,(a_1 + a_n)", INK, 46), mtx(r"\to", INK, 40), mtx(r"\times 12", C_YR, 46)
                    ).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        self.until_at(c, "ወር ነው", 0.2)
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከዚያ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(content[2][2], color=C_YR), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts1", subtitle=False) as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("ladder") as c:
            self.clear(c.t(0.05))
            self.beat_ladder(c)
        with self.cue("last") as c:
            self.beat_last(c)
        with self.cue("pairs") as c:
            self.beat_pairs(c)
        with self.cue("sum") as c:
            self.beat_sum(c)
        with self.cue("stop") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.05))
            self.beat_stop(c)
        with self.cue("total") as c:
            self.beat_total(c)
        with self.cue("check") as c:
            self.beat_check(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why_d") as c:
            self.beat_why_d(c)
        with self.cue("why_ac") as c:
            self.beat_why_ac(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["የወር ድምር 324,000 × 12",
                                "ወር ≠ ዓመት — unit ተከታተሉ",
                                "3,888,000 ብር → B"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "matrix መቼ invertible ይሆናል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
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
            self.play(Circumscribe(self.q_hl, color=C_YR, buff=0.06), run_time=max(FPS, min(0.8, c.left(0.6))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_sum") as c:
            self.clear(c.t(0.04))
            G = self.chart_geom()
            bars, labs, yrs, axis = self.build_chart(G)
            self.play(Create(axis), FadeIn(yrs), FadeIn(self.chart_captions()), run_time=0.4)
            self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(b, DOWN), FadeIn(lb, shift=UP * 0.1))
                                    for b, lb in zip(bars, labs)], lag_ratio=0.3),
                      run_time=max(1.0, min(1.8, self.at(c, "የስምንቱ") - c.elapsed)))
            self.beat_pairs(c, tt=True)
            self.beat_sum(c, tt=True)
        with self.cue("tt_x12") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.04))
            self.show_grid(0.35)
            one = VGroup(mtx(r"324{,}000", C_MO, 44), am("= 1 ወር", 30, weight=BOLD)).arrange(RIGHT, buff=0.25)
            self.panel(one, 0.35)
            self.play(FadeIn(one), run_time=0.3)
            self.sweep(max(0.6, self.at(c, "ሶስት ሚሊዮን") - c.elapsed - 0.5))
            self.beat_total(c, tt=True)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            body = VGroup(am("የወር ድምር", 36, weight=BOLD), mtx(r"\times 12", C_YR, 50)).arrange(RIGHT, buff=0.25)
            self.beat_card(c, "አስታውሱ", [body, am("ወር ≠ ዓመት", 34, color=C_YR, weight=BOLD)])
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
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
