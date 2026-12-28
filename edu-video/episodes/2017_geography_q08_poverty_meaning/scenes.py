"""2017 E.C. Geography · Question 8 — what the concept of poverty implies: deficiency in basic human needs (A).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * HOOK: "poverty = ?" — two equal, uncoloured cards: a mountain with gold ("lack of natural resources?") and a
      mystery box ("or something else?").
    * TRAP: B and C are marked as possible CAUSES (grey chips); the stem word "imply" is boxed: the question asks
      for the MEANING (yellow).
    * BASKET: the basic-needs basket fills tile by tile as the narrator names food, clean water, shelter, clothing,
      health, education; live readout "needs met 0 → 6 / 6" and a teal meter.
    * MISSING: four tiles empty out (orange outlines), the readout falls to 2 / 6, the meter turns orange →
      "poverty = deficiency in basic needs".
    * MEASURE: illustrative bar chart of 8 households. ABSOLUTE poverty: the pink minimum line (cost of the basket)
      rises; households under it turn pink, live counter. RELATIVE poverty: the society's average (dashed violet) and
      a line far below it; households under it turn violet, live counter.
    * RICH: two example countries — many resources but an empty basket (poor) vs few resources and a full basket
      (rich): resources are not the meaning → B struck out.
Colours: needs teal, missing orange, resources amber, technology blue, absolute line pink, relative violet,
cause grey, meaning yellow; wrong red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_CAUSE, C_GAP, C_LINE, C_NEED, C_REL, C_RES, C_TECH, NEEDS, basket, mountain,  # noqa: E402
                        need_icon, phone)

Q = json.loads((HERE / "script.json").read_text())["question"]

INCOME = [1.2, 2.0, 2.6, 3.5, 4.3, 5.2, 6.3, 7.7]      # illustrative household incomes (arbitrary units)
ABS_LINE = 3.0                                          # cost of the basic-needs basket (illustrative)
AVG = sum(INCOME) / len(INCOME)                          # society's average ≈ 4.1
REL_LINE = AVG * 0.55                                    # "far below" the average (illustrative)


def chip(text, color, size=28, latin=False, fill=C_CARD, pad=0.14):
    t = (lat if latin else am)(text, size, color=color, weight=BOLD)
    box = SurroundingRectangle(t, buff=pad, corner_radius=0.12, color=color, stroke_width=3, fill_color=fill,
                               fill_opacity=1)
    return VGroup(box, t)


def label2(a, e, color, sa=28, se=20, buff=0.06):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def hold(self, c, frac):
        t = frac * (c.dur - c.elapsed)
        if t > 1 / 15:
            self.wait(t)

    # ------------------------------------------------------------------ hook: poverty = ?
    def hook_card(self, icon, text, w, h):
        box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=INK, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        icon.scale_to_fit_height(h * 0.5)
        t = am(text, 30 if PORTRAIT else 32, weight=BOLD)
        fit(t, w - 0.4)
        inner = VGroup(icon, t).arrange(DOWN, buff=0.3).move_to(box)
        return VGroup(box, inner)

    def beat_hook(self, c):
        title = VGroup(am("ድህነት", L["title"] - 6, weight=BOLD), lat("= ?", L["title"] - 6, color=C_ACC, weight=BOLD)
                       ).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            title.move_to([L["cx"], 4.5, 0])
            w, h, p1, p2 = 5.6, 2.9, np.array([L["cx"], 1.95, 0]), np.array([L["cx"], -1.15, 0])
        else:
            title.move_to([0, 2.85, 0])
            w, h, p1, p2 = 5.4, 4.0, np.array([-3.2, -0.55, 0]), np.array([3.2, -0.55, 0])
        mystery = VGroup(RoundedRectangle(corner_radius=0.15, width=1.2, height=1.2, stroke_color=INK, stroke_width=5),
                         lat("?", 70, color=INK, weight=BOLD))
        left = self.hook_card(mountain(1.0, color="#CBD5E1", gold="#E2E8F0"), "የተፈጥሮ ሀብት ማጣት?", w, h).move_to(p1)
        right = self.hook_card(mystery, "ወይስ ሌላ ነገር?", w, h).move_to(p2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=min(0.7, c.t(0.1)))
        c.until(self.at(c, "የተፈጥሮ"))
        self.sfx("pop", -10)
        self.play(FadeIn(left, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(right, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        self.play(Wiggle(title[1]), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, left, right)

    # ------------------------------------------------------------------ question card
    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        B, C_ = self.opts[1], self.opts[2]
        c.until(self.at(c, "ቢ እና"))
        self.sfx("pop", -12)
        self.play(B[0].animate.set_stroke(C_RES, width=4), C_[0].animate.set_stroke(C_TECH, width=4), run_time=0.4)
        c.until(self.at(c, "የድህነት ምክንያቶች"))
        chips = VGroup(*[self.row_chip(i, [am("ምክንያት?", 24, color=C_CAUSE, weight=BOLD),
                                          lat("a cause", 20, color=C_CAUSE)], color=C_CAUSE) for i in (1, 2)])
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(ch, shift=LEFT * 0.2) for ch in chips], lag_ratio=0.3), run_time=0.7)
        c.until(self.at(c, "ግን"))
        word = self.q_hl[-1] if len(self.q_hl) else self.q_stem
        box = SurroundingRectangle(word, color=C_ACC, buff=0.08, corner_radius=0.08)
        tag = chip("ትርጉሙ? · meaning", C_ACC, 24 if PORTRAIT else 26)
        tag.next_to(box, RIGHT, buff=0.15).set_z_index(15)
        if tag.get_right()[0] > L["cx"] + L["max_w"] / 2:     # no room beside the stem: above it, over the badge row
            tag.next_to(box, UP, buff=0.1).align_to(box, LEFT)   # grows right, clear of the centred badge
            over = tag.get_right()[0] - (config.frame_width / 2 - 0.25)
            if over > 0:
                tag.shift(LEFT * over)
        self.sfx("pop", -8)
        self.play(Create(box), run_time=0.4)
        self.play(FadeIn(tag, shift=DOWN * 0.15), run_time=0.35)
        self.play(Wiggle(VGroup(box, tag)), run_time=max(1 / 30, c.left(0.6)))
        self.trap_bits = VGroup(chips, box, tag)

    def reset_card(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ basket of basic needs
    def build_basket(self):
        if PORTRAIT:
            tw, th, cols, rows = 2.45, 1.45, 2, 3
            center = np.array([-0.95, 1.95, 0])
        else:
            tw, th, cols, rows = 2.25, 1.75, 3, 2
            center = np.array([-1.7, -0.25, 0])
        tiles = VGroup()
        for key, a, e in NEEDS:
            box = RoundedRectangle(corner_radius=0.16, width=tw, height=th, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            ic = need_icon(key, 1.0)
            ic.scale_to_fit_height(th * (0.42 if not PORTRAIT else 0.5))
            txt = label2(a, e, INK, 24 if PORTRAIT else 26, 17 if PORTRAIT else 18, 0.03)
            if PORTRAIT:
                inner = VGroup(ic, txt).arrange(RIGHT, buff=0.18)
            else:
                inner = VGroup(ic, txt).arrange(DOWN, buff=0.14)
            if inner.width > tw - 0.2:
                inner.scale_to_fit_width(tw - 0.2)
            tile = VGroup(box, inner.move_to(box))
            tile.icon, tile.txt, tile.box = ic, txt, box
            tiles.add(tile)
        tiles.arrange_in_grid(rows, cols, buff=0.16).move_to(center)
        frame = SurroundingRectangle(tiles, buff=0.18, corner_radius=0.25, color="#D6A15E", stroke_width=6)
        handle = Arc(radius=1.0, start_angle=0.2, angle=PI - 0.4, color="#D6A15E", stroke_width=7)
        handle.stretch_to_fit_width(frame.width * 0.45).next_to(frame, UP, buff=-0.02)
        head = label2("የመሠረታዊ ፍላጎቶች ቅርጫት", "basic human needs", C_NEED, 30 if PORTRAIT else 32, 20)
        if PORTRAIT:
            handle.set_opacity(0)
            head.move_to([L["cx"], 5.0, 0])
        else:
            head.next_to(handle, UP, buff=0.08)
        self.n_met = ValueTracker(0)
        ro_l = am("ተሟልተዋል", 28 if PORTRAIT else 30, color=C_NEED, weight=BOLD)
        ro = self.readout("", self.n_met, "/ 6", decimals=0, color=C_NEED, size=50)
        ro_g = VGroup(ro_l, ro).arrange(RIGHT if PORTRAIT else DOWN, buff=0.2)
        self.meter_col = C_NEED
        if PORTRAIT:
            Hm, x, base = 4.6, 2.35, -0.35
        else:
            Hm, x, base = 3.6, 4.7, -1.75
        mframe = Rectangle(width=0.7, height=Hm, stroke_color=DIM, stroke_width=3).move_to([x, base + Hm / 2, 0])
        bar = always_redraw(lambda: Rectangle(width=0.7, height=max(0.01, self.n_met.get_value() / 6 * Hm),
                                              fill_color=self.meter_col, fill_opacity=0.9, stroke_width=0
                                              ).move_to([x, base, 0], aligned_edge=DOWN))
        if PORTRAIT:
            ro_g.move_to([L["cx"], -1.25, 0])
        else:
            ro_g.next_to(mframe, UP, buff=0.25)
        self.tiles, self.bframe = tiles, VGroup(frame, handle)
        self.bhead, self.ro_g, self.mframe, self.mbar = head, ro_g, mframe, bar
        for t in tiles:
            t[1].set_opacity(0)
            t[1].set_z_index(3)
        return VGroup(head, frame, handle, tiles, mframe, bar, ro_g)

    def fill_tile(self, t):
        t[1].set_opacity(1)
        return AnimationGroup(t.box.animate.set_stroke(C_NEED, width=4), FadeIn(t[1], shift=DOWN * 0.3))

    def beat_basket(self, c, markers, groups=None):
        grp = self.build_basket()
        self.sfx("whoosh", -10)
        self.play(FadeIn(self.bhead, shift=DOWN * 0.2), Create(self.bframe), FadeIn(self.tiles),
                  FadeIn(self.mframe), FadeIn(self.ro_g), run_time=c.t(0.1))
        self.add(self.mbar)
        groups = groups or [[i] for i in range(6)]
        for mk, g in zip(markers, groups):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.frozen(self.ro_g, *[self.fill_tile(self.tiles[i]) for i in g], run_time=0.3)
            self.play(self.n_met.animate.set_value(self.n_met.get_value() + len(g)), run_time=0.2)
        return grp

    def empty_tile(self, t):
        anims = [t.box.animate.set_stroke(C_GAP, width=4)]
        for part in t.icon.get_family():
            if part.has_points():
                anims.append(part.animate.set_fill(opacity=0).set_stroke(C_GAP, width=2.5, opacity=1))
        anims.append(t.txt.animate.set_color(C_GAP).set_opacity(0.8))
        return AnimationGroup(*anims)

    def beat_missing(self, c, start_mk, end_mk, poverty_mk, full_mk=None):
        c.until(self.at(c, start_mk))
        t_end = self.at(c, end_mk)
        gone = [0, 1, 4, 5]
        step = max(0.35, (t_end - c.elapsed) / len(gone))
        self.meter_col = C_GAP
        for i in gone:
            self.sfx("thud", -14)
            self.play(self.empty_tile(self.tiles[i]), self.n_met.animate.set_value(self.n_met.get_value() - 1),
                      run_time=step * 0.85)
        c.until(self.at(c, poverty_mk))
        pov = chip("ድህነት", C_GAP, 40 if PORTRAIT else 46)
        if full_mk is not None:
            eq = VGroup(pov, lat("=", 40, color=C_GAP, weight=BOLD),
                        label2("የመሠረታዊ ፍላጎቶች ጉድለት", "deficiency in basic needs", C_GAP, 28, 20))
            eq.arrange(RIGHT, buff=0.25)
        else:
            eq = VGroup(pov)
        fit(eq, L["max_w"] - 0.2)
        eq.move_to(self.bhead).set_z_index(15)
        if not PORTRAIT and full_mk is not None:
            eq.set_x(0)
        self.sfx("ding", -8)
        self.play(FadeOut(self.bhead), FadeIn(eq[0], scale=1.4), run_time=0.45)
        if full_mk is not None:
            c.until(self.at(c, full_mk))
            self.play(FadeIn(eq[1:], shift=LEFT * 0.2), run_time=0.45)
        self.play(Circumscribe(eq, color=C_GAP), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ how poverty is measured (illustrative)
    def beat_types(self, c):
        self.clear(c.t(0.05))
        ax = Axes(x_range=[0, 8.6, 1], y_range=[0, 8.5, 1], x_length=7.6, y_length=4.3, tips=False,
                  axis_config={"color": DIM, "stroke_width": 3, "include_ticks": False}).move_to([-2.4, 0.15, 0])
        yl = label2("ገቢ / ፍጆታ", "income", DIM, 24, 16).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT)
        ex = chip("ምሳሌ", DIM, 22).next_to(yl, RIGHT, buff=0.4)
        bars = VGroup()
        for k, v in enumerate(INCOME):
            b = Rectangle(width=0.62, height=ax.y_length * v / 8.5, fill_color="#475569", fill_opacity=1,
                          stroke_width=0).move_to(ax.c2p(k + 0.8, 0), aligned_edge=DOWN)
            bars.add(b)
        hh = am("ቤተሰቦች · households", 22, color=DIM).next_to(ax.x_axis, DOWN, buff=0.18)
        self.play(Create(ax), FadeIn(yl), FadeIn(ex), FadeIn(hh), run_time=c.t(0.06))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08), run_time=c.t(0.08))
        self.add(bars)
        # absolute: the minimum line rises to the cost of the basket
        lv = ValueTracker(0.0)
        line = always_redraw(lambda: Line(ax.c2p(0, lv.get_value()), ax.c2p(8.6, lv.get_value()), color=C_LINE,
                                          stroke_width=6))
        cnt = ValueTracker(0)
        cnt.add_updater(lambda m: m.set_value(sum(v < lv.get_value() for v in INCOME)))

        def colour_bars(m):
            for b, v in zip(m, INCOME):
                b.set_fill(C_LINE if v < lv.get_value() else "#475569", opacity=1)
        bars.add_updater(colour_bars)
        a_head = label2("ፍጹም ድህነት", "absolute poverty", C_LINE, 30, 20)
        a_ro = VGroup(am("ከመስመሩ በታች", 26, color=C_LINE, weight=BOLD),
                      self.readout("", cnt, "", decimals=0, color=C_LINE, size=48)).arrange(RIGHT, buff=0.25)
        bsk = VGroup(basket(0.32), am("የቅርጫቱ ዋጋ", 22, color=C_LINE)).arrange(RIGHT, buff=0.12)
        panel = VGroup(a_head, a_ro).arrange(DOWN, buff=0.25).move_to([4.5, 1.7, 0])
        c.until(self.at(c, "ፍጹም"))
        self.add(cnt, line)
        self.play(FadeIn(panel, shift=LEFT * 0.2), run_time=0.4)
        t_mid = self.at(c, "መኖር ነው")
        self.play(lv.animate.set_value(ABS_LINE), run_time=max(0.6, t_mid - c.elapsed), rate_func=smooth)
        bsk.next_to(ax.c2p(0, ABS_LINE), RIGHT, buff=0.15).shift(UP * 0.3)
        self.play(FadeIn(bsk), Circumscribe(a_ro, color=C_LINE), run_time=0.6)
        bars.clear_updaters()
        cnt.clear_updaters()
        self.remove(cnt)
        # relative: compared with the society's average
        c.until(self.at(c, "አንጻራዊ"))
        line_fixed = Line(ax.c2p(0, ABS_LINE), ax.c2p(8.6, ABS_LINE), color=C_LINE, stroke_width=6)
        self.remove(line)
        self.add(line_fixed)
        avg = DashedLine(ax.c2p(0, AVG), ax.c2p(8.6, AVG), color=C_REL, stroke_width=4, dash_length=0.15)
        avg_l = am("የማኅበረሰቡ አማካይ ኑሮ", 22, color=C_REL, weight=BOLD).next_to(avg, UP, buff=0.06).align_to(avg, LEFT)
        avg_l.shift(RIGHT * 0.15)
        self.play(VGroup(line_fixed, bsk).animate.set_opacity(0.3), *[b.animate.set_fill("#475569") for b in bars],
                  Create(avg), FadeIn(avg_l), run_time=0.6)
        rv = ValueTracker(AVG)
        rline = always_redraw(lambda: Line(ax.c2p(0, rv.get_value()), ax.c2p(8.6, rv.get_value()), color=C_REL,
                                           stroke_width=6))
        rc = ValueTracker(0)
        rc.add_updater(lambda m: m.set_value(sum(v < rv.get_value() for v in INCOME) if rv.get_value() < AVG - 0.05 else 0))
        r_head = label2("አንጻራዊ ድህነት", "relative poverty", C_REL, 30, 20)
        r_ro = VGroup(am("ከአማካዩ በጣም በታች", 26, color=C_REL, weight=BOLD),
                      self.readout("", rc, "", decimals=0, color=C_REL, size=48)).arrange(RIGHT, buff=0.25)
        rpanel = VGroup(r_head, r_ro).arrange(DOWN, buff=0.25).move_to([4.5, -1.1, 0])
        fit(rpanel, 4.0)
        self.add(rc, rline)
        self.play(FadeIn(rpanel, shift=LEFT * 0.2), run_time=0.4)
        t2 = self.at(c, "መሆን ነው")
        self.play(rv.animate.set_value(REL_LINE), run_time=max(0.6, t2 - c.elapsed), rate_func=smooth)
        low = [b for b, v in zip(bars, INCOME) if v < REL_LINE]
        self.play(*[b.animate.set_fill(C_REL) for b in low], Circumscribe(r_ro, color=C_REL),
                  run_time=max(1 / 30, min(0.7, c.left(0.6))))
        rc.clear_updaters()
        self.remove(rc)
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ resources ≠ the meaning
    def mini_basket(self, n_full, s=0.36):
        items = VGroup(*[need_icon(k, s) for k, _, _ in NEEDS]).arrange_in_grid(2, 3, buff=(0.16, 0.12))
        for i, it in enumerate(items):
            if i >= n_full:
                for part in it.get_family():
                    if part.has_points():
                        part.set_fill(opacity=0).set_stroke(C_GAP, width=2, opacity=1)
        fr = SurroundingRectangle(items, buff=0.14, corner_radius=0.14, color="#D6A15E", stroke_width=4)
        return VGroup(fr, items)

    def country(self, name, n_res, n_full, verdict, vcol, x):
        head = am(name, 32, color=INK, weight=BOLD)
        res = VGroup(*[mountain(0.55) for _ in range(max(1, n_res))]).arrange(RIGHT, buff=0.12)
        if n_res == 0:
            res.set_opacity(0.2)
        res_l = am("የተፈጥሮ ሀብት", 22, color=C_RES, weight=BOLD)
        bk = self.mini_basket(n_full)
        bk_l = am(f"ፍላጎቶች {n_full} / 6", 24, color=C_NEED if n_full == 6 else C_GAP, weight=BOLD)
        ver = chip(verdict, vcol, 30)
        col = VGroup(head, VGroup(res_l, res).arrange(DOWN, buff=0.1), VGroup(bk, bk_l).arrange(DOWN, buff=0.1), ver)
        col.arrange(DOWN, buff=0.3).move_to([x, 0.35, 0])
        box = SurroundingRectangle(col, buff=0.22, corner_radius=0.2, color=DIM, stroke_width=2.5, fill_color=C_PANEL,
                                   fill_opacity=1)
        return VGroup(box, col)

    def beat_rich(self, c):
        self.clear(c.t(0.05))
        k1 = self.country("አገር 1", 4, 2, "ድሆች · poor", C_GAP, -3.3)
        k2 = self.country("አገር 2", 1, 6, "ሀብታም · rich", C_NEED, 2.0)
        ex = chip("ምሳሌ", DIM, 22).move_to([5.9, 3.1, 0])
        self.play(FadeIn(k1[0]), FadeIn(k1[1][0]), FadeIn(k2[0]), FadeIn(k2[1][0]), FadeIn(ex), run_time=c.t(0.06))
        for k, mk, mk2 in ((k1, "ሀብት ያላቸው", "ድሆች"), (k2, "ሀብት የሌላቸው", "ሀብታም")):
            c.until(self.at(c, mk))
            self.sfx("pop", -10)
            self.play(FadeIn(k[1][1], shift=DOWN * 0.2), run_time=0.4)
            self.play(FadeIn(k[1][2], shift=DOWN * 0.2), run_time=0.4)
            c.until(self.at(c, mk2))
            self.play(FadeIn(k[1][3], scale=1.3), run_time=0.35)
        c.until(self.at(c, "ስለዚህ"))
        head = VGroup(self.badge("B", color=C_RES, size=26), lat("Shortage of natural resources", 28, color=C_RES,
                                                                    weight=BOLD)).arrange(RIGHT, buff=0.25)
        neq = am("≠ ትርጉም", 30, color=C_BAD, weight=BOLD)
        row = VGroup(head, neq).arrange(RIGHT, buff=0.35).move_to([0, -2.75, 0])
        fit(row, 12.0)
        bg = BackgroundRectangle(row, color=BG, fill_opacity=0.95, buff=0.12)
        ln = Line(head[1].get_left() + LEFT * 0.05, head[1].get_right() + RIGHT * 0.05, color=C_BAD, stroke_width=6)
        self.play(FadeIn(bg), FadeIn(head, shift=UP * 0.2), run_time=0.4)
        self.sfx("wrong", -14)
        self.play(Create(ln), FadeIn(neq, shift=LEFT * 0.2), run_time=min(0.6, max(1 / 30, c.left(0.6))))
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        _W = 22 if PORTRAIT else 24
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = self.opts[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        c.until(self.at(c, "ቢ እና"))
        chips = VGroup(*[self.row_chip(i, [am("ምክንያት", _W, color=C_CAUSE, weight=BOLD),
                                          lat("≠", _W, color=C_BAD, weight=BOLD),
                                          am("ትርጉም", _W, color=C_ACC, weight=BOLD)],
                                       color=C_CAUSE, cover=0.55 if PORTRAIT else 0.0) for i in (1, 2)])
        self.sfx("pop", -12)
        self.play(*[self.opts[i].animate.set_opacity(0.6) for i in (1, 2)],
                  LaggedStart(*[FadeIn(ch, shift=LEFT * 0.2) for ch in chips], lag_ratio=0.3), run_time=0.6)
        c.until(self.at(c, "ዲ ደግሞ"))
        d = self.row_chip(3, [am("ተቃራኒው", _W, color=C_BAD, weight=BOLD), lat("= no poverty", _W - 2, color=C_BAD)],
                          color=C_BAD, cover=0.55 if PORTRAIT else 0.0)
        self.sfx("pop", -12)
        self.play(self.opts[3].animate.set_opacity(0.6), FadeIn(d, shift=LEFT * 0.2), run_time=0.5)
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ tip
    def tip_rows(self, f):
        r1 = VGroup(am("ምን ማለት ነው?", f, color=C_ACC, weight=BOLD), lat("→", f, color=DIM),
                    am("ትርጉም", f, color=C_ACC, weight=BOLD), lat("meaning", f - 6, color=C_ACC)).arrange(RIGHT, buff=0.2)
        r2 = VGroup(am("ለምን ይከሰታል?", f, color=C_CAUSE, weight=BOLD), lat("→", f, color=DIM),
                    am("ምክንያት", f, color=C_CAUSE, weight=BOLD), lat("cause", f - 6, color=C_CAUSE)).arrange(RIGHT, buff=0.2)
        r3 = VGroup(am("ትርጉም", f + 6, color=C_ACC, weight=BOLD), lat("≠", f + 10, color=C_BAD, weight=BOLD),
                    am("ምክንያት", f + 6, color=C_CAUSE, weight=BOLD)).arrange(RIGHT, buff=0.3)
        return VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.25), r3

    def tip_card(self, c, markers=("ምን ማለት", "ለምን", "ትርጉም፣"), head="የፈተና ምክር"):
        f = 28 if PORTRAIT else 32
        rows, r3 = self.tip_rows(f)
        g = self.card(head, [rows, r3])
        box, content = g
        for m in (rows[0], rows[1], r3):
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        early = [m for m, mk in zip((rows[0], rows[1], r3), markers) if mk is None]
        if early:
            self.play(*[m.animate.set_opacity(1) for m in early], run_time=0.35)
        for m, mk in zip((rows[0], rows[1], r3), markers):
            if mk is None:
                continue
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(m.animate.set_opacity(1), run_time=0.35)
        self.play(Circumscribe(r3, color=C_ACC), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["ድህነት = basic needs ጉድለት", "ምግብ · ውሃ · መጠለያ · ጤና · ትምህርት", "B, C = ምክንያት · መልሱ → A"]


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("poverty", "imply"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Circumscribe(self.q_hl, color=C_ACCENT), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("basket") as c:
            self.clear(c.t(0.05))
            self.beat_basket(c, ("ምግብ", "ንጹሕ", "መጠለያ", "ልብስ", "ጤና", "ትምህርት"))
        with self.cue("missing") as c:
            self.beat_missing(c, "ሲጎድሉ", "ያ ነው", "ያ ነው", full_mk="የመሠረታዊ")
        with self.cue("types") as c:
            self.beat_types(c)
        with self.cue("rich") as c:
            self.beat_rich(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "ግጭትና ድህነት ምን ያገናኛቸዋል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("poverty", "imply"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.85)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_basket") as c:
            self.clear(c.t(0.04))
            self.beat_basket(c, ("ምግብ", "ውሃ", "መጠለያ", "ጤና", "ትምህርት"),
                             groups=[[0], [1], [2, 3], [4], [5]])
            self.beat_missing(c, "እነዚህ", "ያ ድህነት", "ያ ድህነት")
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c, markers=(None, None, "ትርጉም"), head="አስታውሱ")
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
