"""2017 E.C. Maths (Natural) · Question 8 — √48 from the given logs (answer C, 6.93).

What the animation shows (all numbers are the exam's own):
    * hook: "√48 = ?" with a calculator that gets crossed out and a "log" chip — no answer shown.
    * a LOG RULER: numbers 1 … 100 on top, their logs 0 … 2 underneath, so position = log. "log 10 = 1" is the blue
      one-step bracket from 1 to 10.
    * ×10 = one blue step: the orange dot at 4.8 (log 0.6812) jumps exactly one step to 48 — live readouts
      x = 48.00, log x = 1.6812.
    * √ = halfway: a pink brace over 0 … 1.6812 splits in two; the dot walks back to the midpoint, log x = 0.8406.
    * zoom: a magnifier blows up the ruler around the dot; the given table cards are compared — 0.8351 (6.84, red)
      misses, 0.8406 (6.93, teal) is a perfect match.
    * check: a square with live side s → 6.93 and area s² → 48.02, beside a dashed 7 × 7 square (49).
Colour code: given 4.8 / 0.6812 orange · ×10 / +1 / log 10 = 1 blue · ½ / √ pink · the match (after the
countdown only) teal · the decoy 6.84 / 0.8351 red.
TikTok: the full TikTok timeline would run 66 s, so the TikTok cut starts at tt_q (its first second carries the
"√48 = ?" hook picture) and skips the shared `hook` cue — about 58 s.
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

C_GIV = "#FB923C"     # the given log 4.8 = 0.6812     -> orange
C_TEN = "#38BDF8"     # × 10, + 1, log 10 = 1           -> blue
C_HALF = "#F472B6"    # ½, √ (halving)                   -> pink
C_MATCH = "#2DD4BF"   # the table match (after reveal)   -> teal
C_DEC = "#F87171"     # the decoy 6.84 / 0.8351          -> red

_vs.SUB_COLOURS += [(r"log 10 = 1|× 10ⁿ|× 10|\+ 1", C_TEN), (r"½|÷2", C_HALF)]

VERDICT = {"A": False, "B": False, "C": True, "D": False}

LG48, LGH = 1.6812, 0.8406   # log 48 and its half (the exam's 4-figure values)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def chip(parts, color, fill=BG, pad=(0.4, 0.26), buff=0.18):
    g = VGroup(*parts).arrange(RIGHT, buff=buff)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, g.move_to(box))


class Fn:
    """duck-typed tracker for readout(): get_value() of a function."""
    def __init__(self, f):
        self.f = f

    def get_value(self):
        return self.f()


def calculator(s=1.0):
    body = RoundedRectangle(corner_radius=0.14, width=1.3, height=1.8, fill_color="#1F2937", fill_opacity=1,
                            stroke_color=INK, stroke_width=4)
    scr = RoundedRectangle(corner_radius=0.05, width=1.0, height=0.36, fill_color="#A7F3D0", fill_opacity=1,
                           stroke_width=0).move_to(body.get_top() + DOWN * 0.34)
    keys = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.2, height=0.18, fill_color=DIM, fill_opacity=1,
                                     stroke_width=0) for _ in range(12)]).arrange_in_grid(4, 3, buff=(0.12, 0.1))
    keys.next_to(scr, DOWN, buff=0.16)
    return VGroup(body, scr, keys).scale(s)


# ------------------------------------------------------------------ the log ruler: position = log x
class Ruler(VGroup):
    def __init__(self, x0, unit, y, minor_labels=(2, 3, 5, 20, 30, 50), size=1.0):
        super().__init__()
        self.x0, self.u, self.y = x0, unit, y
        axis = Line(self.P(0), self.P(2), color=INK, stroke_width=4)
        ticks, top, bot = VGroup(), VGroup(), VGroup()
        for v in list(range(1, 10)) + list(range(10, 101, 10)):
            major = v in (1, 10, 100)
            h = 0.3 if major else 0.15
            p = self.P(math.log10(v))
            ticks.add(Line(p + DOWN * h / 2, p + UP * h / 2, color=INK if major else DIM, stroke_width=4 if major else 2.5))
            if major:
                top.add(lat(str(v), round(32 * size), color=INK, weight=BOLD).move_to(p + UP * 0.42 * size))
            elif v in minor_labels:
                top.add(lat(str(v), round(22 * size), color=DIM).move_to(p + UP * 0.36 * size))
        for k in (0, 1, 2):
            bot.add(mtx(str(k), C_TEN, round(34 * size)).move_to(self.P(k) + DOWN * 0.45 * size))
        cap_x = lat("x", round(24 * size), color=DIM).next_to(top[0], LEFT, buff=0.3)
        cap_l = mtx(r"\log x", C_TEN, round(28 * size)).next_to(bot[0], LEFT, buff=0.22)
        self.axis, self.ticks, self.top, self.bot, self.caps = axis, ticks, top, bot, VGroup(cap_x, cap_l)
        self.add(axis, ticks, top, bot, self.caps)

    def P(self, lv):
        return np.array([self.x0 + self.u * lv, self.y, 0.0])


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ layout
    def lay(self):
        if PORTRAIT:
            return dict(x0=-2.85, u=2.75, ry=1.35, eq_y=3.85, ro_y=-0.7, rules_y=None, card_y=-0.75, res_y=-1.75,
                        rsize=0.95, inset_w=5.2, eqs=50)
        return dict(x0=-5.6, u=5.6, ry=-0.55, eq_y=1.3, ro_y=-1.95, rules_y=2.6, card_y=1.1, res_y=2.45,
                    rsize=1.0, inset_w=9.0, eqs=46)

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    # ------------------------------------------------------------------ hook: √48 without a calculator?
    def hook_pic(self):
        big = mtx(r"\sqrt{48}", C_HALF, 150 if not PORTRAIT else 120)
        rest = mtx(r"=\ ?", INK, 140 if not PORTRAIT else 110)
        head = VGroup(big, rest).arrange(RIGHT, buff=0.3)
        calc = calculator(1.25 if not PORTRAIT else 1.05)
        d = 0.75
        cross = VGroup(Line(UL * d, DR * d, color=C_BAD, stroke_width=14),
                       Line(UR * d, DL * d, color=C_BAD, stroke_width=14))
        log = chip([mtx(r"\log", C_TEN, 64), am("ብቻ", 44, weight=BOLD)], C_TEN, pad=(0.6, 0.4))
        if PORTRAIT:
            head.move_to([L["cx"], 3.2, 0])
            calc.move_to([L["cx"] - 1.5, 0.2, 0])
            log.move_to([L["cx"] + 1.4, 0.2, 0])
        else:
            head.move_to([0, 1.5, 0])
            calc.move_to([-2.6, -1.1, 0])
            log.move_to([2.6, -1.1, 0])
        cross.move_to(calc)
        return head, calc, cross, log

    def beat_hook(self, c):
        head, calc, cross, log = self.hook_pic()
        self.sfx("whoosh", -12)
        self.play(Write(head[0]), FadeIn(head[1], shift=LEFT * 0.3), run_time=1.0)
        self.until_at(c, "ካልኩሌተር", 0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(calc, shift=UP * 0.3), run_time=0.45)
        self.sfx("wrong", -12)
        self.play(Create(cross), run_time=0.4)
        self.until_at(c, "በሎግ")
        self.sfx("pop", -10)
        self.play(FadeIn(log, scale=0.6), run_time=0.45)
        self.play(Wiggle(head[1]), run_time=max(1 / 30, min(1.0, c.left(0.6))))
        self.tail(c)
        self.hook = VGroup(head, calc, cross, log)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=())

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.42))
        self.until_at(c, "ከእነሱ")
        self.play(Circumscribe(self.q_stem, color=C_ACC, buff=0.08), run_time=max(0.4, min(1.2, c.left(0.6))))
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
        """park `mob` over the empty right side of option rows `rows` (the numbers are short)."""
        top = self.opts[rows[0]][0].get_top()[1]
        bot = self.opts[rows[-1]][0].get_bottom()[1]
        hmax = top - bot - 0.08
        if mob.height > hmax:
            mob.scale_to_fit_height(hmax)
        wmax = self.opts[0][0].width * (0.66 if PORTRAIT else 0.6)
        if mob.width > wmax:
            mob.scale_to_fit_width(wmax)
        right = self.opts[0][0].get_right()[0] - 0.2
        return mob.move_to([right - mob.width / 2, (top + bot) / 2, 0]).set_z_index(12)

    # ------------------------------------------------------------------ the trap: 6.84 is in the stem on purpose
    def beat_trap(self, c):
        d = self.opts[3]
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 2)],
                  d[0].animate.set_stroke(C_DEC, width=5), d[2].animate.set_color(C_DEC), run_time=c.t(0.06))
        s = 30 if PORTRAIT else 34
        c1 = chip([mtx(r"\log 6.84 = 0.8351", C_DEC, s + 6), am("← ሆን ተብሎ የተሰጠ", s - 6, weight=BOLD)], C_DEC)
        self.right_slot(c1, (0, 1))
        self.until_at(c, "ስድስት ነጥብ", 0.2)
        self.sfx("pop", -10)
        self.play(FadeIn(c1, shift=LEFT * 0.2), Wiggle(d[2]), run_time=0.7)
        self.until_at(c, "መዛመድ")
        c2 = chip([am("መዛመድ ያለበት፦", s - 6, weight=BOLD), mtx(r"\log", C_ACC, s + 6), am("ዋጋው", s - 6, weight=BOLD,
                                                                                    color=C_ACC)], C_ACC)
        self.right_slot(c2, (2,))
        self.sfx("whoosh", -12)
        self.play(FadeIn(c2, scale=0.7), run_time=max(0.4, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ rules strip (YouTube)
    def rule_card(self, n, tex, color):
        t = mtx(tex, color, 40)
        tag = am(f"ሕግ {n}", 24, color=DIM, weight=BOLD)
        g = VGroup(tag, t).arrange(DOWN, buff=0.12)
        box = RoundedRectangle(corner_radius=0.14, width=max(3.9, g.width + 0.45), height=g.height + 0.3, stroke_color=color,
                               stroke_width=2.5, fill_color=C_PANEL, fill_opacity=1)
        return VGroup(box, g.move_to(box))

    def build_ruler(self):
        k = self.lay()
        self.ruler = Ruler(k["x0"], k["u"], k["ry"], size=k["rsize"],
                           minor_labels=(2, 5, 20, 50) if PORTRAIT else (2, 3, 5, 20, 30, 50))
        return self.ruler

    def beat_rules(self, c):
        k = self.lay()
        r1 = self.rule_card(1, r"\log(ab)=\log a+\log b", INK)
        r2 = self.rule_card(2, r"\log 10 = 1", C_TEN)
        r3 = self.rule_card(3, r"\log\sqrt{x}=\tfrac12\log x", C_HALF)
        strip = VGroup(r1, r2, r3).arrange(RIGHT, buff=0.3).move_to([0, k["rules_y"], 0])
        fit(strip, 12.8)
        self.rules = VGroup(r1, r2, r3)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, shift=DOWN * 0.2), run_time=0.5)
        self.play(Circumscribe(r1, color=INK), run_time=0.8)
        self.until_at(c, "የአስር")
        ru = self.build_ruler()
        self.sfx("pop", -12)
        self.play(FadeIn(r2, shift=DOWN * 0.2), Create(ru.axis), FadeIn(ru.ticks), run_time=0.6)
        self.play(FadeIn(ru.top), FadeIn(ru.bot), FadeIn(ru.caps), run_time=0.4)
        br = BraceBetweenPoints(ru.P(0) + DOWN * 0.75, ru.P(1) + DOWN * 0.75, direction=DOWN, color=C_TEN)
        bl = VGroup(mtx(r"\log 10 = 1", C_TEN, 34), am("(አንድ ደረጃ)", 26, color=C_TEN, weight=BOLD)
                    ).arrange(RIGHT, buff=0.15).next_to(br, DOWN, buff=0.08)
        self.play(GrowFromCenter(br), FadeIn(bl), run_time=max(0.4, min(0.8, c.left(0.5))))
        self.step_brace = VGroup(br, bl)
        self.tail(c)

    def beat_rule3(self, c):
        self.sfx("pop", -12)
        self.play(FadeIn(self.rules[2], shift=DOWN * 0.2), FadeOut(self.step_brace), run_time=0.5)
        self.until_at(c, "የስኩዌር")
        self.play(Circumscribe(self.rules[2], color=C_HALF), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ dot + live readouts on the ruler
    def build_dot(self, lv0):
        k = self.lay()
        ru = self.ruler
        self.lv = ValueTracker(lv0)
        self.dot_col = C_GIV
        dot = Dot(ru.P(lv0), radius=0.13, color=C_GIV).set_z_index(6)
        stem = Line(ru.P(lv0) + DOWN * 0.3, ru.P(lv0) + UP * 0.3, color=C_GIV, stroke_width=5).set_z_index(5)
        dot.add_updater(lambda m: m.move_to(ru.P(self.lv.get_value())))
        stem.add_updater(lambda m: m.move_to(ru.P(self.lv.get_value())))
        self.dot = VGroup(stem, dot)
        sz = 46 if PORTRAIT else 42
        self.ro_x = self.readout("x", Fn(lambda: 10 ** self.lv.get_value()), "", decimals=2, size=sz)
        self.ro_l = self.readout(r"\log x", self.lv, "", decimals=4, color=C_TEN, size=sz)
        if PORTRAIT:
            self.ro_x.move_to([L["cx"] - 1.75, k["ro_y"], 0])
            self.ro_l.move_to([L["cx"] + 1.25, k["ro_y"], 0])
        else:
            self.ro_x.move_to([-2.6, k["ro_y"], 0])
            self.ro_l.move_to([2.6, k["ro_y"], 0])
        return self.dot

    def dot_color(self, col, rt=0.3):
        self.play(*[m.animate.set_color(col) for m in self.dot], run_time=rt)

    def eq(self, tex_parts, colors, size=None):
        k = self.lay()
        m = MathTex(*tex_parts, font_size=size or k["eqs"])
        for part, col in zip(m, colors):
            part.set_color(col)
        return m

    def put_eq(self, m, y=None):
        k = self.lay()
        m.move_to([L["cx"], k["eq_y"] if y is None else y, 0])
        fit(m, L["max_w"] - 0.2)
        return m

    # ------------------------------------------------------------------ 48 = 4.8 × 10: one blue step on the ruler
    def beat_split(self, c):
        ru = self.ruler
        e = self.put_eq(self.eq(["48", "=", "4.8", r"\times", "10"], [INK, INK, C_GIV, C_TEN, C_TEN]))
        self.play(Write(e[0:2]), run_time=0.5)
        self.play(FadeIn(e[2], shift=UP * 0.2), run_time=0.4)
        dot = self.build_dot(math.log10(4.8))
        self.sfx("pop", -12)
        self.play(FadeIn(dot, scale=0.5), FadeIn(self.ro_x), run_time=0.5)
        self.until_at(c, "ጊዜ አስር")
        self.play(FadeIn(e[3:], shift=UP * 0.2), run_time=0.4)
        a, b = ru.P(math.log10(4.8)), ru.P(math.log10(48))
        arc = ArcBetweenPoints(a + UP * 0.6, b + UP * 0.6, angle=-PI / 5, color=C_TEN, stroke_width=6)
        arc.add_tip(tip_length=0.25)
        lab = VGroup(mtx(r"\times 10", C_TEN, 34), am("= አንድ ደረጃ", 24, color=C_TEN, weight=BOLD)
                     ).arrange(RIGHT, buff=0.12).next_to(arc, UP, buff=0.1)
        ghost = Dot(b, radius=0.12, color=C_TEN, fill_opacity=0.35).set_z_index(4)
        self.sfx("whoosh", -12)
        self.play(Create(arc), FadeIn(lab), FadeIn(ghost), run_time=max(0.5, min(1.0, c.left(0.5))))
        self.split_eq, self.jump = e, VGroup(arc, lab, ghost)
        self.tail(c)

    # ------------------------------------------------------------------ log 48 = 0.6812 + 1 = 1.6812
    def beat_log48(self, c, fresh=False):
        k = self.lay()
        if fresh:   # TikTok: no rules / split cues — draw the ruler and the split at once
            ru = self.build_ruler()
            e0 = self.put_eq(self.eq(["48", "=", "4.8", r"\times", "10"], [INK, INK, C_GIV, C_TEN, C_TEN]))
            self.play(Create(ru.axis), FadeIn(ru.ticks), FadeIn(ru.top), FadeIn(ru.bot), FadeIn(ru.caps),
                      Write(e0), run_time=0.8)
            dot = self.build_dot(0)
            self.sfx("pop", -12)
            self.play(FadeIn(dot, scale=0.5), FadeIn(self.ro_x), FadeIn(self.ro_l), run_time=0.4)
            self.play(self.lv.animate.set_value(math.log10(4.8)), run_time=0.6)
            self.split_eq, self.jump = e0, VGroup()
        else:
            self.play(FadeIn(self.ro_l), run_time=0.3)
        ru = self.ruler
        e1 = self.eq([r"\log 48", "=", r"\log 4.8", "+", r"\log 10"], [INK, INK, C_GIV, INK, C_TEN])
        self.put_eq(e1)
        self.play(FadeOut(self.split_eq, shift=UP * 0.3), FadeIn(e1, shift=UP * 0.3), FadeOut(self.jump),
                  run_time=0.6)
        if PORTRAIT:
            e2 = self.eq(["=", "0.6812", "+", "1", "=", "1.6812"], [INK, C_GIV, INK, C_TEN, INK, INK])
            e2.next_to(e1, DOWN, buff=0.3).align_to(e1, LEFT)
        else:
            e2 = self.eq(["=", "0.6812", "+", "1", "=", "1.6812"], [INK, C_GIV, INK, C_TEN, INK, INK])
            e2.next_to(e1, DOWN, buff=0.3).align_to(e1, LEFT).shift(RIGHT * 1.5)
        self.until_at(c, "ዜሮ ነጥብ", 0.2)
        self.frozen(self.ro_l, FadeIn(e2[0:2], shift=UP * 0.2), Indicate(self.ro_l, color=C_GIV, scale_factor=1.0),
                    run_time=0.6)
        self.until_at(c, "ሲደመር", 0.3)
        self.play(FadeIn(e2[2:4], shift=UP * 0.2), run_time=0.4)
        p0 = ru.P(self.lv.get_value())
        dy = 0.95 if PORTRAIT else 0.85
        step = Arrow(p0 + DOWN * dy, ru.P(self.lv.get_value() + 1) + DOWN * dy, buff=0, color=C_TEN,
                     stroke_width=7, max_tip_length_to_length_ratio=0.06)
        sl = mtx("+1", C_TEN, 36)
        if PORTRAIT:
            sl.next_to(step, DOWN, buff=0.06)
        else:
            sl.next_to(step, RIGHT, buff=0.15)
        self.sfx("whoosh", -12)
        self.dot_color(C_TEN, 0.2)
        self.play(GrowArrow(step), FadeIn(sl), self.lv.animate.set_value(LG48), run_time=1.6)
        self.until_at(c, "አንድ ነጥብ", 0.2)
        box = SurroundingRectangle(e2[5], color=C_ACC, buff=0.1, corner_radius=0.08)
        self.sfx("ding", -12)
        self.play(FadeIn(e2[4:]), Create(box), run_time=max(0.4, min(0.8, c.left(0.5))))
        self.log_eq = VGroup(e1, e2, box)
        self.step_arrow = VGroup(step, sl)
        self.tail(c)

    # ------------------------------------------------------------------ √ = halfway on the ruler
    def beat_half(self, c):
        k = self.lay()
        ru = self.ruler
        out = [self.step_arrow, getattr(self, "rules", None)]
        e3 = self.eq([r"\log\sqrt{48}", "=", r"\tfrac12", r"\times", "1.6812"], [C_HALF, INK, C_HALF, INK, INK])
        e3.move_to([L["cx"], 4.35, 0] if PORTRAIT else [-3.0, 2.75, 0])
        fit(e3, L["max_w"] - 0.2)
        self.ro_x.suspend_updating()
        self.play(FadeOut(VGroup(*[m for m in out if m is not None])), FadeOut(self.log_eq, shift=UP * 0.3),
                  FadeIn(e3, shift=UP * 0.3), FadeOut(self.ro_x), run_time=0.7)
        self.remove(*[m for m in out if m is not None], self.ro_x)
        y = ru.y + (0.75 if PORTRAIT else 0.8)
        br = BraceBetweenPoints(ru.P(0) + UP * (y - ru.y), ru.P(LG48) + UP * (y - ru.y), direction=UP, color=C_HALF)
        bl = mtx("1.6812", C_HALF, 34).next_to(br, UP, buff=0.08)
        self.play(GrowFromCenter(br), FadeIn(bl), *[m.animate.set_opacity(0.25) for m in ru.top], run_time=0.6)
        self.until_at(c, "ግማሹን", 0.3)
        b1 = BraceBetweenPoints(ru.P(0) + UP * (y - ru.y), ru.P(LGH) + UP * (y - ru.y), direction=UP, color=C_HALF)
        b2 = BraceBetweenPoints(ru.P(LGH) + UP * (y - ru.y), ru.P(LG48) + UP * (y - ru.y), direction=UP, color=C_HALF)
        h1 = mtx(r"\tfrac12", C_HALF, 34).next_to(b1, UP, buff=0.08)
        h2 = mtx(r"\tfrac12", C_HALF, 34).next_to(b2, UP, buff=0.08)
        self.sfx("pop", -12)
        self.play(ReplacementTransform(br, VGroup(b1, b2)), ReplacementTransform(bl, VGroup(h1, h2)), run_time=0.6)
        self.dot_color(C_HALF, 0.2)
        self.play(self.lv.animate.set_value(LGH), run_time=1.4)
        self.until_at(c, "ዜሮ ነጥብ", 0.2)
        e4 = self.eq(["=", "0.8406"], [INK, C_HALF]).next_to(e3, DOWN, buff=0.25)
        box = SurroundingRectangle(e4[1], color=C_HALF, buff=0.1, corner_radius=0.08)
        self.sfx("ding", -12)
        self.play(FadeIn(e4, shift=UP * 0.2), Create(box), run_time=max(0.4, min(0.8, c.left(0.5))))
        self.half_braces = VGroup(b1, b2, h1, h2)
        self.half_eq = VGroup(e3, e4, box)
        self.tail(c)

    # ------------------------------------------------------------------ zoom in + match against the given table
    def build_inset(self):
        k = self.lay()
        lo, hi = 0.8318, 0.8442
        W = k["inset_w"]
        S = W / (hi - lo)
        y = self.ruler.y
        x0 = L["cx"] - W / 2

        def P(lv):
            return np.array([x0 + (lv - lo) * S, y, 0.0])
        frame = RoundedRectangle(corner_radius=0.16, width=W + 0.7, height=2.25 if not PORTRAIT else 2.1,
                                 stroke_color=DIM, stroke_width=3, fill_color=C_PANEL, fill_opacity=1
                                 ).move_to([L["cx"], y, 0])
        axis = Line(P(lo), P(hi), color=INK, stroke_width=4)
        ticks = VGroup()
        for i in range(80, 98):
            v = i / 100
            lv = math.log10(v)
            if lo <= lv <= hi:
                big = i in (84, 93)
                ticks.add(Line(P(lv) + DOWN * (0.18 if big else 0.1), P(lv) + UP * (0.18 if big else 0.1),
                               color=INK if big else DIM, stroke_width=3 if big else 2))
        s = 36 if not PORTRAIT else 38
        n84 = lat("6.84", s, color=C_DEC, weight=BOLD).move_to(P(0.8351) + UP * 0.48)
        n93 = lat("6.93", s, color=INK, weight=BOLD).move_to(P(LGH) + UP * 0.48)
        l84 = mtx("0.8351", C_DEC, s - 4).move_to(P(0.8351) + DOWN * 0.45)
        l93 = mtx("0.8406", INK, s - 4).move_to(P(LGH) + DOWN * 0.45)
        mag = lat("× 400", 22, color=DIM).move_to(frame.get_corner(UL) + RIGHT * 0.55 + DOWN * 0.25)
        dot = Dot(P(LGH), radius=0.15, color=C_HALF).set_z_index(6)
        g = VGroup(frame, axis, ticks, n84, n93, l84, l93, mag)
        g.P, g.dot, g.n84, g.n93, g.l84, g.l93, g.frame = P, dot, n84, n93, l84, l93, frame
        return g

    def table_cards(self, which=("4.8", "6.84", "6.93")):
        vals = {"4.8": "0.6812", "6.84": "0.8351", "6.93": "0.8406"}
        s = 34 if not PORTRAIT else 36
        cards = VGroup()
        for x in which:
            t = mtx(r"\log " + x + " = " + vals[x], INK, s)
            box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.4, height=t.height + 0.32, stroke_color=DIM,
                                   stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
            g = VGroup(box, t.move_to(box))
            g.x = x
            cards.add(g)
        cards.arrange(RIGHT, buff=0.3).move_to([L["cx"], self.lay()["card_y"], 0])
        fit(cards, L["max_w"])
        return cards

    def beat_match(self, c):
        k = self.lay()
        ru = self.ruler
        if PORTRAIT:   # room for the cards: the readout row and the half braces go
            self.ro_l.suspend_updating()
            self.play(FadeOut(self.half_braces), FadeOut(self.ro_l), run_time=0.3)
            self.remove(self.half_braces, self.ro_l)
        else:
            self.play(FadeOut(self.half_braces), run_time=0.3)
            self.remove(self.half_braces)
        ins = self.build_inset()
        zoom = SurroundingRectangle(self.dot, color=C_HALF, buff=0.12, stroke_width=4)
        self.play(Create(zoom), run_time=0.35)
        self.sfx("whoosh", -12)
        for m in self.dot:
            m.clear_updaters()
        self.play(ReplacementTransform(zoom, ins.frame), FadeOut(ru), FadeOut(self.dot), run_time=0.7)
        self.play(FadeIn(VGroup(*ins[1:])), FadeIn(ins.dot, scale=0.5), run_time=0.5)
        cards = self.table_cards(("6.84", "6.93") if PORTRAIT else ("4.8", "6.84", "6.93"))
        self.play(LaggedStart(*[FadeIn(cd, shift=DOWN * 0.2) for cd in cards], lag_ratio=0.2), run_time=0.7)
        target = self.half_eq[1][1]
        self.until_at(c, "በትክክል", 0.3)
        c84 = [cd for cd in cards if cd.x == "6.84"][0]
        c93 = [cd for cd in cards if cd.x == "6.93"][0]
        ne = x_mark(color=C_DEC, r=0.2).move_to(c84[0].get_corner(UR)).set_z_index(8)
        self.play(c84[0].animate.set_stroke(C_DEC, width=4), c84[1].animate.set_color(C_DEC), FadeIn(ne), run_time=0.45)
        self.until_at(c, "የስድስት ነጥብ ዘጠኝ", 0.2)
        fly = target.copy()
        self.sfx("ding", -10)
        self.play(fly.animate.move_to(c93[1].get_right() + LEFT * 0.55).set_opacity(0), run_time=0.6)
        self.remove(fly)
        self.play(c93[0].animate.set_stroke(C_MATCH, width=6).set_fill("#0F2A27", opacity=1),
                  c93[1].animate.set_color(C_MATCH),
                  ins.dot.animate.set_color(C_MATCH), ins.n93.animate.set_color(C_MATCH),
                  ins.l93.animate.set_color(C_MATCH),
                  Flash(ins.dot, color=C_MATCH, line_length=0.25, num_lines=12, flash_radius=0.35), run_time=0.6)
        self.until_at(c, "ስለዚህ", 0.2)
        res = VGroup(mtx(r"\sqrt{48}", C_HALF, 64), mtx("=", INK, 60), mtx("6.93", C_MATCH, 64)).arrange(RIGHT, buff=0.22)
        res.move_to([L["cx"], k["res_y"], 0] if PORTRAIT else [3.4, k["res_y"], 0])
        rbox = SurroundingRectangle(res, color=C_MATCH, buff=0.18, corner_radius=0.12, stroke_width=4)
        self.sfx("sparkle", -10)
        self.play(FadeIn(res, scale=0.8), Create(rbox), run_time=max(0.4, min(0.9, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ check: 6.93² ≈ 48 (square with live area)
    def beat_check(self, c):
        k = 3.8 / 7
        o = np.array([-5.4, -2.2, 0])
        sT = ValueTracker(0.01)
        ref = DashedVMobject(Square(side_length=7 * k, color=DIM, stroke_width=3), num_dashes=40)
        ref.move_to(o + np.array([7 * k / 2, 7 * k / 2, 0]))
        rl = mtx(r"7^2 = 49", DIM, 40).next_to(ref, UP, buff=0.12).align_to(ref, RIGHT)
        sq = always_redraw(lambda: Square(side_length=max(0.01, sT.get_value() * k), stroke_color=C_MATCH,
                                          stroke_width=4, fill_color=C_MATCH, fill_opacity=0.25
                                          ).move_to(o + np.array([sT.get_value() * k / 2] * 2 + [0])))
        head = VGroup(am("ማረጋገጫ፦", 40, color=C_ACC, weight=BOLD), mtx(r"6.93^2 \approx 48\ ?", INK, 48)
                      ).arrange(RIGHT, buff=0.25).move_to([0, 2.9, 0])
        ro_s = self.readout("s", sT, "", decimals=2, color=C_MATCH, size=48)
        ro_a = self.readout("s^2", Fn(lambda: sT.get_value() ** 2), "", decimals=2, size=48)
        VGroup(ro_s, ro_a).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([2.6, 0.6, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(ref), FadeIn(rl), run_time=0.6)
        self.add(sq, ro_s, ro_a)
        self.until_at(c, "ስድስት ነጥብ", 0.2)
        self.play(sT.animate.set_value(6.93), run_time=2.6, rate_func=smooth)
        self.until_at(c, "ወደ አርባ", 0.2)
        ok = VGroup(mtx(r"\approx 48", C_GOOD, 52), check_mark(r=0.3)).arrange(RIGHT, buff=0.25)
        ok.next_to(ro_a, RIGHT, buff=0.35)
        note = VGroup(mtx(r"\sqrt{48} < 7", INK, 40), am("በትንሹ", 30, weight=BOLD)).arrange(RIGHT, buff=0.2)
        note.next_to(VGroup(ro_s, ro_a), DOWN, buff=0.6).align_to(ro_s, LEFT)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.7), run_time=0.5)
        self.until_at(c, "ትክክል", 0.3)
        self.play(FadeIn(note, shift=UP * 0.2), Indicate(rl, color=INK, scale_factor=1.0),
                  run_time=max(0.4, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def reset_rows(self):
        for row in self.opts:
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)
            row[2].set_color(INK)

    def beat_why(self, c):
        s = 30 if PORTRAIT else 34
        items = [(3, "ዲ፣", [mtx(r"\log 6.84 = 0.8351 \neq 0.8406", C_DEC, s)]),
                 (0, "ኤ እና", [mtx(r"6.83^2 \approx 46.6", INK, s)]),
                 (1, "ቢ ደግሞ", [mtx(r"6.71^2 \approx 45.0", INK, s)])]
        chips = VGroup()
        for i, mk, parts in items:
            c.until(self.at(c, mk) if i != 3 else 0.3)
            ch = self.row_chip(i, parts, C_BAD)
            chips.add(ch)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        f1 = MathTex("48 =", "4.8", r"\times 10", font_size=44)
        f1[1].set_color(C_GIV)
        f1[2].set_color(C_TEN)
        l1 = VGroup(am("1. ቁጥሩን ለዩ፦", 34, weight=BOLD), f1).arrange(RIGHT, buff=0.2)
        l2 = VGroup(am("2. ሕጎቹ፦", 34, weight=BOLD), mtx(r"\times 10 \to +1", C_TEN, 44), mtx(r"\sqrt{x} \to \div 2", C_HALF, 44)
                    ).arrange(RIGHT, buff=0.35)
        l3 = VGroup(am("3. ከተሰጠው", 34, weight=BOLD), mtx(r"\log", INK, 44), am("ጋር አዛምዱ", 34, weight=BOLD)
                    ).arrange(RIGHT, buff=0.18)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        self.until_at(c, "ቁጥሩን", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ሕጎቹንም", 0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "መጨረሻ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_ACC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        f = mtx(r"\log\sqrt{x} = \tfrac12 \log x", C_HALF, 58)
        bar = Line(LEFT * 2.6, RIGHT * 2.6, color=INK, stroke_width=5)
        mid = Dot(bar.get_center(), radius=0.12, color=C_HALF)
        b1 = Brace(Line(bar.get_left(), bar.get_center()), UP, color=C_HALF)
        b2 = Brace(Line(bar.get_center(), bar.get_right()), UP, color=C_HALF)
        ends = VGroup(mtx("0", C_TEN, 32).next_to(bar.get_left(), DOWN, buff=0.15),
                      mtx(r"\log x", C_TEN, 32).next_to(bar.get_right(), DOWN, buff=0.15))
        ml = mtx(r"\log\sqrt{x}", C_HALF, 32).next_to(mid, DOWN, buff=0.15)
        pic = VGroup(b1, b2, bar, mid, ends, ml)
        content = VGroup(head, f, pic).arrange(DOWN, buff=0.5)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.play(Write(f), run_time=c.t(0.25))
        self.play(Create(bar), FadeIn(ends), run_time=0.4)
        self.play(GrowFromCenter(b1), GrowFromCenter(b2), FadeIn(mid, scale=0.5), FadeIn(ml), run_time=0.6)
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
        with self.cue("rules") as c:
            self.clear(c.t(0.05))
            self.beat_rules(c)
        with self.cue("rule3") as c:
            self.beat_rule3(c)
        with self.cue("split") as c:
            self.beat_split(c)
        with self.cue("log48") as c:
            self.beat_log48(c)
        with self.cue("half") as c:
            self.beat_half(c)
        with self.cue("match") as c:
            self.beat_match(c)
        with self.cue("check") as c:
            self.clear(c.t(0.05))
            self.beat_check(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["log 48 = 0.6812 + 1 = 1.6812",
                                "½ × 1.6812 = 0.8406 = log 6.93",
                                "√48 = 6.93 → C"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "f(x) ± g(x) · polynomials")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16 (starts at tt_q: see module note)
class TikTok(Q08):
    def construct(self):
        self.build_card()
        with self.cue("tt_q") as c:
            head, calc, cross, log = self.hook_pic()
            self.sfx("whoosh", -12)
            self.add(head, calc, cross, log)          # frame one is the hook picture
            self.play(Wiggle(head[1]), run_time=1.5)
            self.play(FadeOut(VGroup(head, calc, cross, log), shift=UP * 0.4), run_time=0.3)
            self.remove(head, calc, cross, log)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=0.25)
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.22)
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("log48") as c:
            self.clear(c.t(0.03))
            self.beat_log48(c, fresh=True)
        with self.cue("half") as c:
            self.beat_half(c)
        with self.cue("match") as c:
            self.beat_match(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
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
