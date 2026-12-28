"""2017 E.C. History · Question 8 — the major political problem that weakened the Zagwe dynasty:
conflicts over succession to the throne (B).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * hook: the rock-hewn cross church of Lalibela seen from above; a plain crown over it cracks and tilts — what
      weakened the dynasty that built it? (nothing coloured, no option singled out)
    * the trap: option C (priesthood) — the church backed the NEW dynasty only at the end; the main weakness was
      inside.
    * TIMELINE (stays at the bottom from here on): 1100 → 1300, the teal Zagwe band grows with a live year readout;
      Lasta and the Lalibela church appear (~1200).
    * RULE: the throne and crown; three possible heirs with "?"; the blue succession-rule scroll is blank → "none".
    * RIVALS: the heirs turn orange (brothers, a relative) and pull the crown three ways; the teal supporters split
      into three orange camps; live "unity" readout 100 % → 30 %.
    * FALL: the camps drift apart, Yekuno Amlak (pink) walks in through the gap, the crown moves to him; the year
      runs to 1270, the Zagwe band ends and the new dynasty's pink band starts.
Colours: crown/throne gold, Zagwe/unity teal, rivals orange, rule blue, church violet, new dynasty pink, rock tan;
wrong red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (BLK, C_CHURCH, C_CROWN, C_NEW, C_RIVAL, C_ROCK, C_RULE, C_ZAGWE, church_cross, crack,  # noqa: E402
                        crown, person, rock_church, royal, scroll, throne)

Q = json.loads((HERE / "script.json").read_text())["question"]

CLAIM_X = (-3.6, 0.0, 3.6)
CLAIM_Y = 0.15
SUP_Y = -1.3
CROWN_MID = np.array([0.0, 1.65, 0])


def label2(a, e, color, sa=28, se=20, buff=0.06):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


def plate(m, color="#0B0E13", op=0.85):
    return VGroup(BackgroundRectangle(m, color=color, fill_opacity=op, buff=0.06), m)


def hills(s=1.0, color="#8B6B47", dark="#3B2414"):
    a = Polygon([-1.0, -0.4, 0], [-0.4, 0.45, 0], [0.2, -0.4, 0], fill_color=color, fill_opacity=1, stroke_color=dark,
                stroke_width=3)
    b = Polygon([-0.3, -0.4, 0], [0.35, 0.25, 0], [1.0, -0.4, 0], fill_color="#A47E54", fill_opacity=1,
                stroke_color=dark, stroke_width=3)
    return VGroup(a, b).scale(s)


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def hold(self, c, frac):
        t = frac * (c.dur - c.elapsed)
        if t > 1 / 15:
            self.wait(t)

    def live(self, label, tracker, color, size=28, unit=""):
        """'<label> 1150' with a live integer (no thousands comma) from a ValueTracker."""
        lab = am(label, size, color=color, weight=BOLD)
        num = DecimalNumber(tracker.get_value(), num_decimal_places=0, group_with_commas=False,
                            font_size=round(size * 1.7), color=color)
        uni = lat(unit, size, color=color, weight=BOLD) if unit else VGroup()
        num.next_to(lab, RIGHT, buff=0.2)
        uni.next_to(num, RIGHT, buff=0.06)

        def upd(m):
            m.set_value(tracker.get_value())
            m.next_to(lab, RIGHT, buff=0.2)
            for s in m.get_family():
                s.set_z_index(20)
        num.add_updater(upd)
        if unit:
            uni.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.06))
        g = VGroup(lab, num, uni).set_z_index(20)
        g.num = num
        return g

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            ch = rock_church(2.5).move_to([L["cx"], 0.45, 0])
            ch_l = label2("ውቅር አብያተ ክርስቲያናት", "rock-hewn churches · Lalibela", C_ROCK, 28, 18).next_to(ch, DOWN, buff=0.25)
            cr = crown(1.9, color=WHITE, gem="#94A3B8").move_to([L["cx"] - 0.4, 3.35, 0])
            cr_l = label2("ዛጉዌ ሥርወ መንግሥት", "Zagwe dynasty", INK, 30, 20).move_to([L["cx"], 4.85, 0])
        else:
            ch = rock_church(2.9).move_to([-3.2, 0.85, 0])
            ch_l = label2("ውቅር አብያተ ክርስቲያናት", "rock-hewn churches · Lalibela", C_ROCK, 30, 20).next_to(ch, DOWN, buff=0.25)
            cr = crown(2.6, color=WHITE, gem="#94A3B8").move_to([2.8, 1.35, 0])
            cr_l = label2("ዛጉዌ ሥርወ መንግሥት", "Zagwe dynasty", INK, 32, 22).next_to(cr, DOWN, buff=0.45)
        ck = crack(0.65 * cr.height / 0.83, BLK, 8).move_to(cr[0]).shift(LEFT * cr.width * 0.08)
        q = lat("?", 110 if not PORTRAIT else 90, color=C_ACC, weight=BOLD).next_to(cr, RIGHT, buff=0.35)
        self.sfx("whoosh", -8)
        self.play(DrawBorderThenFill(ch), run_time=min(1.4, c.t(0.14)))
        self.play(FadeIn(ch_l, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "የዛጉዌ"))
        self.sfx("pop", -10)
        self.play(FadeIn(cr, shift=DOWN * 0.3), FadeIn(cr_l), run_time=0.5)
        c.until(self.at(c, "ያዳከመው"))
        self.sfx("thud", -8)
        self.play(Create(ck), run_time=0.35)
        self.play(VGroup(cr, ck).animate.rotate(-0.22).shift(DOWN * 0.15), run_time=0.45)
        c.until(self.at(c, "ምን ነበር"))
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.5), run_time=0.35)
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(ch, ch_l, cr, ck, cr_l, q)

    # ------------------------------------------------------------------ question card
    def show_opts(self, c, pairs):
        for i, mk in pairs:
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.35, c.left(0.3)))
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        C_ = self.opts[2]
        c.until(self.at(c, "ሲ ነው"))
        self.play(C_[0].animate.set_stroke(C_CHURCH, width=5), run_time=0.35)
        c.until(self.at(c, "በመጨረሻ"))
        chip1 = self.row_chip(2, [church_cross(0.32), am("ቤተ ክህነት አዲሱን ሥርወ መንግሥት ደገፈ · በመጨረሻ", 24,
                                                      color=C_CHURCH, weight=BOLD)], color=C_CHURCH, cover=0.6)
        self.sfx("pop", -10)
        self.play(C_.animate.set_opacity(0.6), FadeIn(chip1, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(2, [am("ዋናው ድክመት → ከውስጥ?", 24, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.6)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=0.45)
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ timeline (persistent)
    def build_timeline(self):
        nl = NumberLine(x_range=[1100, 1300, 50], length=11.0, color=DIM, include_numbers=False, stroke_width=4,
                        include_tip=False).move_to([-0.6, -2.25, 0])
        nums = VGroup(*[lat(str(v), 20, color=DIM).next_to(nl.n2p(v), DOWN, buff=0.12) for v in range(1100, 1301, 50)])
        self.yr = ValueTracker(1150)
        yr = self.yr
        band = always_redraw(lambda: Line(nl.n2p(1150), nl.n2p(max(1150.5, min(yr.get_value(), 1270))),
                                          color=C_ZAGWE, stroke_width=12))
        ptr = always_redraw(lambda: Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI)
                            .move_to(nl.n2p(yr.get_value()) + UP * 0.22))
        zl = lat("Zagwe · c. 1150", 20, color=C_ZAGWE, weight=BOLD).next_to(nl.n2p(1150), UP, buff=0.32)
        zl.align_to(nl.n2p(1150), LEFT)
        ro = self.live("ዓመት", yr, INK, 26)
        ro.add(lat("AD", 20, color=DIM).next_to(ro, RIGHT, buff=0.12))
        ro.move_to([5.35, 3.25, 0])
        self.nl, self.tl_static, self.tl_live = nl, VGroup(nl, nums, zl), VGroup(band, ptr)
        self.year_ro = ro
        return VGroup(self.tl_static, self.tl_live, ro)

    def keep(self):
        return [*self.tl_static, *self.tl_live, self.year_ro]

    # ------------------------------------------------------------------ Lasta and Lalibela
    def beat_lasta(self, c):
        self.clear(c.t(0.05))
        self.build_timeline()
        self.play(Create(self.tl_static[0]), FadeIn(self.tl_static[1]), FadeIn(self.year_ro), run_time=c.t(0.08))
        self.add(*self.tl_live)
        self.play(FadeIn(self.tl_static[2]), run_time=0.3)
        c.until(self.at(c, "ዛጉዌዎች"))
        hl = hills(1.6).move_to([-3.6, 1.2, 0])
        hl_l = label2("ላስታ", "Lasta · the Zagwe heartland", C_ZAGWE, 32, 20).next_to(hl, DOWN, buff=0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(hl, shift=UP * 0.2), FadeIn(hl_l), run_time=0.5)
        c.until(self.at(c, "የላሊበላን"))
        ch = rock_church(2.4).move_to([2.2, 1.35, 0])
        ch_l = label2("ላሊበላ · ውቅር አብያተ ክርስቲያናት", "rock-hewn churches", C_ROCK, 28, 20).next_to(ch, DOWN, buff=0.2)
        arrow = Arrow(hl.get_right(), ch.get_left(), color=C_ZAGWE, buff=0.25, stroke_width=5,
                      max_tip_length_to_length_ratio=0.12)
        self.sfx("ding", -10)
        self.play(GrowArrow(arrow), DrawBorderThenFill(ch), self.yr.animate.set_value(1200),
                  run_time=max(0.8, min(2.0, c.left(0.6))), rate_func=linear)
        self.play(FadeIn(ch_l, shift=UP * 0.2), run_time=min(0.4, max(1 / 30, c.left(0.5))))
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ no clear rule of succession
    def beat_rule(self, c):
        self.clear(c.t(0.05), keep=self.keep())
        th = throne(1.15).move_to([0, 2.35, 0])
        cr = crown(0.7).next_to(th, UP, buff=0.02)
        th_l = am("ዙፋን · throne", 24, color=C_CROWN, weight=BOLD).next_to(th, LEFT, buff=0.3)
        self.play(FadeIn(th, shift=DOWN * 0.2), FadeIn(cr), FadeIn(th_l), run_time=c.t(0.08))
        c.until(self.at(c, "ማን"))
        heirs = VGroup(*[person(1.2, color="#64748B").move_to([x, CLAIM_Y, 0]) for x in CLAIM_X])
        qs = VGroup(*[lat("?", 40, color=INK, weight=BOLD).next_to(h, UP, buff=0.12) for h in heirs])
        arrs = VGroup(*[DashedLine(th.get_bottom() + DOWN * 0.15, h.get_top() + UP * 0.6, color=DIM, stroke_width=3,
                                   dash_length=0.1) for h in heirs])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in heirs], lag_ratio=0.15),
                  LaggedStart(*[Create(a) for a in arrs], lag_ratio=0.15), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(q, scale=0.5) for q in qs], lag_ratio=0.15), run_time=0.45)
        c.until(self.at(c, "ግልጽ ሕግ"))
        sc = scroll(1.45).move_to([4.9, 1.75, 0])
        sc_l = label2("የወራሽነት ሕግ", "succession rule", C_RULE, 26, 18).next_to(sc, DOWN, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(sc, shift=LEFT * 0.3), FadeIn(sc_l), self.yr.animate.set_value(1215), run_time=0.6)
        stamp = VGroup(x_mark(r=0.32), am("የለም!", 30, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        stamp.move_to(sc).rotate(0.15).set_z_index(12)
        self.sfx("thud", -8)
        self.play(FadeIn(stamp, scale=1.6), run_time=0.4)
        self.play(Wiggle(qs), self.yr.animate.set_value(1225), run_time=max(1 / 30, c.left(0.7)))
        self.th, self.cr, self.th_l, self.heirs, self.qs, self.arrs = th, cr, th_l, heirs, qs, arrs
        self.rule_bits = VGroup(sc, sc_l, stamp)

    # ------------------------------------------------------------------ rivals pull the crown, supporters split
    def tug(self, heirs, crown_m, hand_dy=0.1):
        return always_redraw(lambda: VGroup(*[
            Line(h.get_top() + DOWN * 0.25 + (RIGHT if h.get_x() < crown_m.get_x() - 0.1 else LEFT if
                                                h.get_x() > crown_m.get_x() + 0.1 else UP) * 0.3,
                 crown_m.get_center(), color=C_RIVAL, stroke_width=4) for h in heirs]))

    def beat_rivals(self, c):
        self.drop(self.rule_bits, self.arrs, self.qs, rt=0.3)
        sup = VGroup(*[Dot(radius=0.075, color=C_ZAGWE) for _ in range(21)]).arrange_in_grid(3, 7, buff=0.16)
        sup.move_to([0, SUP_Y, 0])
        sup_l = am("ደጋፊዎች", 20, color=C_ZAGWE).next_to(sup, LEFT, buff=0.3)
        self.unity = ValueTracker(100)
        un = self.live("አንድነት", self.unity, C_ZAGWE, 24, unit="%").move_to([5.35, 2.45, 0])
        self.play(FadeIn(sup), FadeIn(sup_l), FadeIn(un), run_time=c.t(0.06))
        c.until(self.at(c, "ወንድማማቾችና"))
        names = [("ወንድም", "brother"), ("ወንድም", "brother"), ("ዘመድ", "relative")]
        labs = VGroup(*[label2(a, e, C_RIVAL, 22, 16, 0.02).next_to(h, DOWN, buff=0.08) for (a, e), h in
                        zip(names, self.heirs)])
        self.sfx("pop", -10)
        self.play(*[h.animate.set_color(C_RIVAL) for h in self.heirs], FadeIn(labs), FadeOut(self.th_l),
                  self.cr.animate.move_to(CROWN_MID).scale(1.3), self.th.animate.set_opacity(0.3), run_time=0.6)
        ropes = self.tug(self.heirs, self.cr)
        self.add(ropes)
        c.until(self.at(c, "ዘውዱን"))
        self.sfx("whoosh", -12)
        for d in (LEFT, RIGHT, LEFT, RIGHT):
            self.play(self.cr.animate.shift(d * 0.35), run_time=0.2)
        self.play(self.cr.animate.move_to(CROWN_MID), run_time=0.15)
        c.until(self.at(c, "ተከፋፈሉ") - 0.6)
        camps = [sup[k::3] for k in range(3)]
        anims = []
        for k, camp in enumerate(camps):
            tgt = VGroup(*[d.copy() for d in camp]).arrange_in_grid(2, 4, buff=0.13).move_to([CLAIM_X[k], SUP_Y, 0])
            for d, t in zip(camp, tgt):
                anims.append(d.animate.move_to(t).set_color(C_RIVAL))
        self.sfx("thud", -10)
        un_num = un.num
        self.frozen(un, *anims, FadeOut(sup_l), run_time=0.9)
        self.play(self.unity.animate.set_value(30), un[0].animate.set_color(C_RIVAL), un[2].animate.set_color(C_RIVAL),
                  run_time=0.6)
        un_num.set_color(C_RIVAL)
        self.play(self.yr.animate.set_value(1240), run_time=max(1 / 30, c.left(0.7)))
        self.ropes, self.sup, self.labs, self.un = ropes, sup, labs, un

    # ------------------------------------------------------------------ the fall: 1270
    def beat_fall(self, c):
        self.remove(self.ropes)
        camp_l = VGroup(self.heirs[0], self.labs[0], *self.sup[0::3])
        camp_m = VGroup(self.heirs[1], self.labs[1], *self.sup[1::3])
        camp_r = VGroup(self.heirs[2], self.labs[2], *self.sup[2::3])
        king = royal(1.25, color=C_ZAGWE, crown_on=False).move_to([0.6, 1.5, 0])
        king_l = label2("የመጨረሻው የዛጉዌ ንጉሥ", "last Zagwe king", C_ZAGWE, 22, 16).next_to(king, RIGHT, buff=0.25)
        self.play(camp_l.animate.shift(LEFT * 0.9).set_opacity(0.45), camp_r.animate.shift(RIGHT * 0.9).set_opacity(0.45),
                  camp_m.animate.shift(RIGHT * 0.6).set_opacity(0.45), FadeOut(self.th),
                  FadeIn(king), self.cr.animate.scale(1 / 1.3 * 0.55).next_to(king, UP, buff=-0.12).shift(DOWN * 0.0),
                  FadeIn(king_l), run_time=c.t(0.1))
        gap = DoubleArrow([-3.95, -1.95, 0], [-1.35, -1.95, 0], color=C_NEW, stroke_width=4, buff=0,
                          max_tip_length_to_length_ratio=0.12)
        c.until(self.at(c, "ይኩኖ"))
        yk = royal(1.25, color=C_NEW, crown_on=False).move_to([-6.4, 1.5, 0])
        yk_l = label2("ይኩኖ አምላክ", "Yekuno Amlak", C_NEW, 26, 18)
        yk_l.add_updater(lambda m: m.next_to(yk, UP, buff=0.15))
        self.add(yk, yk_l)
        t_go = self.at(c, "እንዲያስወግድ")
        self.play(yk.animate.move_to([-1.8, 1.5, 0]), self.yr.animate.set_value(1265),
                  run_time=max(0.8, t_go - c.elapsed), rate_func=smooth)
        yk_l.clear_updaters()
        self.sfx("thud", -8)
        self.play(self.cr.animate.next_to(yk, UP, buff=-0.12), king.animate.set_opacity(0.2).shift(DOWN * 0.3),
                  king_l.animate.set_opacity(0.3), yk_l.animate.shift(UP * 0.3),
                  self.yr.animate.set_value(1270), run_time=0.8)
        star = Star(n=5, outer_radius=0.2, fill_color=C_NEW, fill_opacity=1, stroke_width=0).move_to(self.nl.n2p(1270))
        star.shift(UP * 0.0).set_z_index(8)
        nb = Line(self.nl.n2p(1270), self.nl.n2p(1300), color=C_NEW, stroke_width=12)
        nb_l = lat("1270", 24, color=C_NEW, weight=BOLD).next_to(star, UP, buff=0.18)
        self.sfx("ding", -8)
        self.play(FadeIn(star, scale=0.4), Create(nb), FadeIn(nb_l), run_time=0.6)
        c.until(self.at(c, "መንገድ"))
        way = plate(am("መከፋፈሉ መንገድ ከፈተ", 24, color=C_NEW, weight=BOLD)).next_to(yk, DOWN, buff=0.35)
        self.play(FadeIn(way, shift=UP * 0.15), run_time=min(0.5, max(1 / 30, c.left(0.5))))
        self.hold(c, 0.8)
        self.year_ro[1].clear_updaters()

    # ------------------------------------------------------------------ TikTok: no rule → rivals
    def beat_tt_rivals(self, c):
        sc = scroll(1.6).move_to([-1.9, 3.7, 0])
        sc_l = label2("የወራሽነት ሕግ", "succession rule", C_RULE, 26, 18).next_to(sc, RIGHT, buff=0.3)
        self.play(FadeIn(sc, shift=DOWN * 0.2), FadeIn(sc_l), run_time=c.t(0.08))
        c.until(self.at(c, "አልነበረም") - 0.2)
        stamp = VGroup(x_mark(r=0.28), am("የለም!", 28, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.12)
        stamp.move_to(sc).rotate(0.15).set_z_index(12)
        self.sfx("thud", -8)
        self.play(FadeIn(stamp, scale=1.6), run_time=0.35)
        c.until(self.at(c, "ዘመዶች"))
        cr = crown(1.25).move_to([L["cx"], 1.45, 0])
        xs = (-2.6, L["cx"], 2.0)
        heirs = VGroup(*[person(1.45, color=C_RIVAL).move_to([x, -0.45, 0]) for x in xs])
        labs = VGroup(*[am(t, 26, color=C_RIVAL, weight=BOLD).next_to(h, DOWN, buff=0.08) for t, h in
                        zip(("ወንድም", "ወንድም", "ዘመድ"), heirs)])
        ropes = self.tug(heirs, cr)
        u = ValueTracker(100)
        un = self.live("አንድነት", u, C_ZAGWE, 30, unit="%").move_to([L["cx"], -1.95, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(cr, scale=0.6), LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in heirs], lag_ratio=0.15),
                  FadeIn(labs), FadeIn(un), run_time=0.5)
        self.add(ropes)
        self.sfx("whoosh", -12)
        for d in (LEFT, RIGHT, LEFT):
            self.play(cr.animate.shift(d * 0.3), run_time=0.18)
        self.play(cr.animate.move_to([L["cx"], 1.45, 0]), u.animate.set_value(30), un[0].animate.set_color(C_RIVAL),
                  un[2].animate.set_color(C_RIVAL), run_time=max(0.3, min(0.9, c.left(0.6))))
        un.num.set_color(C_RIVAL)
        self.hold(c, 0.8)
        un.num.clear_updaters()
        self.remove(ropes)

    # ------------------------------------------------------------------ tip
    def tip_card(self, c):
        f = 38
        l1 = VGroup(lat("major / main", f, color=C_ACC, weight=BOLD), lat("=", f, color=DIM),
                    am("ዋናው", f, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.2)
        bar = Line(LEFT * 3.4, RIGHT * 2.6, color=C_RIVAL, stroke_width=16)
        bar_l = VGroup(am("ሥር የሰደደ → የዙፋን ሽኩቻ", 32, color=C_RIVAL, weight=BOLD), check_mark(r=0.18)
                       ).arrange(RIGHT, buff=0.2).next_to(bar, DOWN, buff=0.18).align_to(bar, LEFT)
        dot = Dot(bar.get_end() + RIGHT * 0.45, radius=0.16, color=C_CHURCH)
        dot_l = am("በመጨረሻ → ቤተ ክህነት", 30, color=C_CHURCH, weight=BOLD).next_to(dot, UP, buff=0.18).align_to(dot, RIGHT)
        dot_l.shift(RIGHT * 0.2)
        diag = VGroup(bar, bar_l, dot, dot_l)
        g = self.card("የፈተና ምክር", [l1, diag])
        box, content = g
        for m in (l1, bar, bar_l, dot, dot_l):
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ዋናው"))
        self.play(l1.animate.set_opacity(1), run_time=0.35)
        c.until(self.at(c, "በመጨረሻ"))
        self.sfx("pop", -12)
        self.play(dot.animate.set_opacity(1), dot_l.animate.set_opacity(1), run_time=0.35)
        c.until(self.at(c, "ሥር"))
        self.sfx("pop", -12)
        bar.set_opacity(1)
        self.play(Create(bar), bar_l.animate.set_opacity(1), dot.animate.set_opacity(0.5), dot_l.animate.set_opacity(0.5),
                  run_time=0.6)
        self.play(Circumscribe(VGroup(bar, bar_l), color=C_RIVAL), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}
WHY = {"A": "ችግሩ በገዥው ቤተሰብ ውስጥ ነበር", "C": "በመጨረሻ ብቻ የመጣ", "D": "ተከታታይ ጣልቃ ገብነት አልነበረም"}
RECAP = ["ግልጽ የወራሽነት ሕግ የለም", "→ የዙፋን ሽኩቻ (succession)", "→ መከፋፈል → ውድቀት · B"]


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("major political problem",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "የዛጉዌ"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "ዋናው"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.show_opts(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("opts2", subtitle=False) as c:
            self.show_opts(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.drop(getattr(self, "not_box", None), rt=0.2)
            self.beat_trap(c)
        with self.cue("lasta") as c:
            self.beat_lasta(c)
        with self.cue("rule") as c:
            self.beat_rule(c)
        with self.cue("rivals") as c:
            self.beat_rivals(c)
        with self.cue("fall") as c:
            self.beat_fall(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.5)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "የጉልት ሥርዓት ለምን ተቀበለ?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("major political problem",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "ዋና"))
            self.play(Circumscribe(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC), run_time=c.t(0.1))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_rivals") as c:
            self.clear(c.t(0.04))
            self.beat_tt_rivals(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.55)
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
