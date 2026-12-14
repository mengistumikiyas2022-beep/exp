"""2017 E.C. Geography · Question 7 — the success of anti-natalist policy: lower fertility and population growth (B).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * HOOK: a mother and her children; the number of children swings up, then down (live count). An up arrow and a
      down arrow, both neutral white: births up or down?
    * TRAP: "Restricting" in option A is underlined — it sounds like the policy. But restricting WHAT?
    * WORD: "anti-natalist" is pulled apart: anti = against (teal), natal = birth (pink) → a policy to lower births;
      its mirror pro-natalist (orange) pushes births up.
    * TOOLS: three anti-natalist tools (family-planning clinic, girls' education, small-family campaign) feed a live
      "births" meter that drops. FLIP: option A locks the clinic → the meter climbs back in orange (the opposite).
    * FALL: illustrative graph of children per mother: flat at 6, policy starts, falls to about 3 (live readout); the
      family beside it loses children one by one.
    * GROWTH: illustrative population curve: without the policy (dashed) vs with it (gold) bending flatter; live
      growth-rate readout 3.0 % → 1.5 % a year. "success" tag.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_ANTI, C_BIRTH, C_MIG, C_MOM, C_POP, C_PRO, book, child, clinic, family, lock,  # noqa: E402
                        person)

Q = json.loads((HERE / "script.json").read_text())["question"]

# ------------------------------------------------------------------ layout
if PORTRAIT:
    WORD_Y, MEAN_Y, ROW1_Y, ROW2_Y = 4.55, 3.35, 1.35, -0.75
    HOOK = dict(title=4.6, fam=np.array([-0.3, 1.9, 0]), famw=5.0, arrows=np.array([-0.3, -0.9, 0]))
    GRAPH = dict(c=np.array([-0.05, 2.75, 0]), w=5.2, h=3.2, lab=24)
    FAM2 = np.array([-0.3, -0.05, 0])
else:
    WORD_Y, MEAN_Y, ROW1_Y, ROW2_Y = 2.85, 1.55, 0.05, -1.55
    HOOK = dict(title=3.0, fam=np.array([-1.6, 0.2, 0]), famw=5.6, arrows=np.array([3.6, 0.2, 0]))
    GRAPH = dict(c=np.array([-2.4, 0.35, 0]), w=7.4, h=4.4, lab=28)
    FAM2 = np.array([4.3, 0.3, 0])

T_POL, T_END = 8.0, 40.0          # policy starts in year 8 of 40 (illustrative)


def tfr(t):
    """children per mother (illustrative): 6 before the policy, then falls towards ~2.8."""
    return 6.0 if t <= T_POL else 6.0 - 3.2 * (1 - np.exp(-(t - T_POL) / 10.0))


def growth(t):
    """population growth rate per year (illustrative): 3 % before, falling to ~1.5 % after."""
    return 0.03 if t <= T_POL else 0.015 + 0.015 * np.exp(-(t - T_POL) / 8.0)


def pop(t, policy=True):
    """population (arbitrary units, 10 at the start): the integral of growth(t) in closed form."""
    if not policy or t <= T_POL:
        return 10 * np.exp(0.03 * t)
    return 10 * np.exp(0.03 * T_POL + 0.015 * (t - T_POL) + 0.12 * (1 - np.exp(-(t - T_POL) / 8.0)))


def chip(text, color, size=30, latin=False, fill=C_CARD, pad=0.16):
    t = (lat if latin else am)(text, size, color=color, weight=BOLD)
    box = SurroundingRectangle(t, buff=pad, corner_radius=0.12, color=color, stroke_width=3, fill_color=fill,
                               fill_opacity=1)
    return VGroup(box, t)


def live_family(n_slots, tracker, s=1.0, cols=None):
    """mother + n_slots children; child k is filled while k < round(tracker), otherwise a faint outline."""
    fam = family(n_slots, s, mom=C_MOM, kid=C_BIRTH, cols=cols)
    kids = fam[1]
    for k, kd in enumerate(kids):
        def upd(m, k=k):
            on = k < round(tracker.get_value())
            for part in m:
                part.set_fill(C_BIRTH, opacity=1 if on else 0.0)
                part.set_stroke(C_BIRTH if on else DIM, width=0 if on else 2, opacity=1 if on else 0.6)
        kd.add_updater(upd)
        upd(kd)
    return fam


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def hold(self, c, frac):
        """wait `frac` of what is left of the cue, skipping sub-frame waits."""
        t = frac * (c.dur - c.elapsed)
        if t > 1 / 15:
            self.wait(t)

    # ------------------------------------------------------------------ hook: births up or down?
    def beat_hook(self, c):
        title = VGroup(lat("Anti-natalist", L["title"] - 14, color=INK, weight=BOLD),
                       am("ፖሊሲ", L["title"] - 14, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.3)
        fit(title).move_to(L["cx"] * RIGHT + UP * HOOK["title"])
        n = ValueTracker(4)
        fam = live_family(8, n, 1.0, cols=4)
        fam.scale_to_fit_width(HOOK["famw"]).move_to(HOOK["fam"])
        lab = am("ልጆች", 30, color=C_BIRTH, weight=BOLD)
        val = self.readout("", n, "", decimals=0, color=C_BIRTH, size=44)
        cnt = VGroup(lab, val).arrange(RIGHT, buff=0.25).next_to(fam, DOWN, buff=0.35)
        up = Arrow(DOWN * 0.8, UP * 0.8, color=INK, stroke_width=10, buff=0, max_tip_length_to_length_ratio=0.3)
        dn = Arrow(UP * 0.8, DOWN * 0.8, color=INK, stroke_width=10, buff=0, max_tip_length_to_length_ratio=0.3)
        arrows = VGroup(up, dn).arrange(RIGHT, buff=0.5)
        if PORTRAIT:
            arrows.next_to(cnt, DOWN, buff=0.45).set_x(L["cx"])
        else:
            arrows.move_to(HOOK["arrows"])
        qm = lat("?", 64, color=C_ACC, weight=BOLD).next_to(arrows, RIGHT, buff=0.3)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(fam, scale=0.8), FadeIn(cnt), run_time=c.t(0.12))
        c.until(self.at(c, "ያበዛል"))
        self.sfx("pop", -10)
        self.play(GrowArrow(up), n.animate.set_value(8), run_time=min(0.9, c.t(0.15)), rate_func=linear)
        c.until(self.at(c, "ይቀንሳል"))
        self.sfx("pop", -10)
        self.play(GrowArrow(dn), n.animate.set_value(2), run_time=min(0.9, c.t(0.15)), rate_func=linear)
        self.play(FadeIn(qm, scale=0.5), n.animate.set_value(4), run_time=min(0.5, c.left(0.4)))
        self.play(Wiggle(arrows), run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ question card
    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        c.until(self.at(c, "ኤን"))
        word = self.phrase(self.opts[0], "Restricting")
        self.trap_ul = None
        if len(word):
            ul = Underline(word, color=C_PRO, stroke_width=5, buff=0.05)
            self.trap_ul = (word, ul)
            self.sfx("pop", -12)
            self.play(word.animate.set_color(C_PRO), Create(ul), self.opts[0][0].animate.set_stroke(C_PRO, width=4),
                      run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "መገደብ"))
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        self.play(Circumscribe(grp, color=C_ACC), *([Circumscribe(word, color=C_PRO)] if len(word) else []),
                  run_time=min(0.9, c.t(0.12)))
        c.until(self.at(c, "ግን"))
        fp = self.phrase(self.opts[0], "family planning")
        if not len(fp):
            fp = self.phrase(self.opts[0], "family")
        tgt = fp if len(fp) else self.opts[0][2]
        box = SurroundingRectangle(tgt, color=C_ACC, buff=0.06, corner_radius=0.06)
        qm = lat("?", 40, color=C_ACC, weight=BOLD).next_to(box, UP, buff=0.04).set_z_index(12)
        self.sfx("pop", -8)
        self.play(Create(box), FadeIn(qm, scale=0.5), run_time=min(0.5, c.t(0.08)))
        self.play(Wiggle(VGroup(box, qm)), run_time=max(1 / 30, c.left(0.6)))
        self.trap_box = VGroup(box, qm)

    def reset_card(self):
        if getattr(self, "trap_ul", None):
            w, ul = self.trap_ul
            w.set_color(INK)
            if ul in self.mobjects:
                self.remove(ul)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ the word, pulled apart
    def build_word(self, size=None):
        size = size or (64 if PORTRAIT else 84)
        parts = VGroup(lat("anti", size, color=INK, weight=BOLD), lat("-", size, color=DIM, weight=BOLD),
                       lat("natal", size, color=INK, weight=BOLD), lat("ist", size, color=INK, weight=BOLD))
        parts.arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
        parts[1].set_y(parts[0][0].get_y())
        parts.move_to(L["cx"] * RIGHT + UP * WORD_Y)
        fit(parts)
        self.wparts = parts
        return parts

    def meaning(self, am_text, latin, color, anchor):
        g = VGroup(am(am_text, 36 if PORTRAIT else 40, color=color, weight=BOLD), lat(latin, 24, color=color))
        g.arrange(DOWN, buff=0.08).move_to([anchor.get_x(), MEAN_Y, 0])
        return g

    def beat_word(self, c, markers=("አንቲ", "ናታል"), quick=False):
        w = self.build_word()
        anti, dash, natal, ist = w
        self.sfx("whoosh", -10)
        self.play(Write(w), run_time=c.t(0.1 if quick else 0.14))
        c.until(self.at(c, markers[0]))
        gap = 0.55 if PORTRAIT else 0.9
        self.play(anti.animate.shift(LEFT * gap).set_color(C_ANTI), dash.animate.shift(LEFT * gap / 2).set_opacity(0.3),
                  ist.animate.shift(RIGHT * gap).set_opacity(0.5), run_time=0.45)
        b1 = SurroundingRectangle(anti, color=C_ANTI, buff=0.1, corner_radius=0.1)
        m1 = self.meaning("ፀረ", "against", C_ANTI, anti)
        arr1 = Arrow(b1.get_bottom(), m1.get_top(), color=C_ANTI, buff=0.08, stroke_width=5,
                     max_tip_length_to_length_ratio=0.3)
        self.sfx("pop", -10)
        self.play(Create(b1), GrowArrow(arr1), FadeIn(m1, shift=DOWN * 0.2), run_time=min(0.6, c.t(0.1)))
        c.until(self.at(c, markers[1]))
        b2 = SurroundingRectangle(natal, color=C_BIRTH, buff=0.1, corner_radius=0.1)
        self.play(natal.animate.set_color(C_BIRTH), Create(b2), run_time=0.35)
        m2 = self.meaning("ወሊድ", "birth", C_BIRTH, natal)
        baby = child(C_BIRTH, 1.3).next_to(m2, RIGHT, buff=0.25)
        arr2 = Arrow(b2.get_bottom(), m2.get_top(), color=C_BIRTH, buff=0.08, stroke_width=5,
                     max_tip_length_to_length_ratio=0.3)
        self.sfx("pop", -10)
        self.play(GrowArrow(arr2), FadeIn(m2, shift=DOWN * 0.2), FadeIn(baby, scale=0.4), run_time=min(0.6, c.t(0.1)))
        self.play(Indicate(baby, color=C_BIRTH, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        self.word_grp = VGroup(w, b1, b2, m1, m2, arr1, arr2, baby)

    def policy_row(self, head, head_col, result, arrow_dir, y):
        """[head] + [natal] → births ↑/↓ (result text)."""
        f = 32 if PORTRAIT else 36
        eq = VGroup(chip(head, head_col, f, latin=True), lat("+", f, color=DIM), chip("natal", C_BIRTH, f, latin=True))
        eq.arrange(RIGHT, buff=0.18)
        arr = Arrow(UP * 0.45, DOWN * 0.45, color=head_col, stroke_width=9, buff=0,
                    max_tip_length_to_length_ratio=0.3)
        if arrow_dir > 0:
            arr.rotate(PI)
        res = VGroup(child(C_BIRTH, 1.2), arr, am(result, f, color=head_col, weight=BOLD)).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            row = VGroup(eq, res).arrange(DOWN, buff=0.3)
        else:
            row = VGroup(eq, lat("→", f + 10, color=DIM), res).arrange(RIGHT, buff=0.35)
        fit(row).move_to(L["cx"] * RIGHT + UP * y)
        return row

    def beat_word2(self, c):
        # the meanings stay; the word itself fades to make room for the two policy rows
        self.play(self.word_grp.animate.set_opacity(0.35), run_time=c.t(0.05))
        r1 = self.policy_row("anti", C_ANTI, "ወሊድን መቀነስ", -1, ROW1_Y)
        c.until(self.at(c, "አንቲ"))
        self.sfx("pop", -10)
        self.play(FadeIn(r1[0], shift=UP * 0.2), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ወሊድን ለመቀነስ"))
        self.play(*[FadeIn(m, shift=RIGHT * 0.2) for m in r1[1:]], run_time=min(0.5, c.t(0.08)))
        hl = SurroundingRectangle(r1, color=C_ANTI, buff=0.15, corner_radius=0.14)
        self.play(Create(hl), run_time=0.35)
        c.until(self.at(c, "ተቃራኒው"))
        r2 = self.policy_row("pro", C_PRO, "ወሊድን ማበረታታት", 1, ROW2_Y)
        self.sfx("whoosh", -12)
        self.play(FadeIn(r2[0], shift=UP * 0.2), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ያበረታታል"))
        self.play(*[FadeIn(m, shift=RIGHT * 0.2) for m in r2[1:]], run_time=min(0.5, c.left(0.4)))
        self.hold(c, 0.6)
        self.rows = VGroup(r1, r2, hl)

    # ------------------------------------------------------------------ tools + births meter
    def tool_card(self, icon, am_text, latin, color=C_ANTI):
        f = 26 if PORTRAIT else 28
        txt = VGroup(am(am_text, f, color=INK, weight=BOLD), lat(latin, f - 6, color=color)).arrange(DOWN, buff=0.08)
        if PORTRAIT:
            icon.scale_to_fit_height(0.85)
            inner = VGroup(icon, txt).arrange(RIGHT, buff=0.3)
            w, h = 4.3, 1.4
        else:
            icon.scale_to_fit_height(1.15)
            inner = VGroup(icon, txt).arrange(DOWN, buff=0.25)
            w, h = 2.9, 2.75
        box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=color, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        if inner.width > w - 0.3:
            inner.scale_to_fit_width(w - 0.3)
        return VGroup(box, inner.move_to(box))

    def build_meter(self):
        self.level = ValueTracker(6.0)
        H = 3.0 if PORTRAIT else 3.6
        unit = H / 8
        x = 2.15 if PORTRAIT else 4.9
        base_y = (0.3 if PORTRAIT else -1.9)
        self.meter_col = C_BIRTH
        frame = Rectangle(width=0.85, height=H, stroke_color=DIM, stroke_width=3).move_to([x, base_y + H / 2, 0])
        bar = always_redraw(lambda: Rectangle(width=0.85, height=max(0.01, self.level.get_value() * unit),
                                              fill_color=self.meter_col, fill_opacity=0.9, stroke_width=0
                                              ).move_to([x, base_y, 0], aligned_edge=DOWN))
        lab = am("ወሊድ", 30, color=C_BIRTH, weight=BOLD).next_to(frame, DOWN, buff=0.15)
        ro = self.readout("", self.level, "", decimals=0, color=C_BIRTH, size=36)
        ro.add_updater(lambda m: m.next_to(frame, UP, buff=0.12))
        self.meter = VGroup(frame, bar, lab, ro)
        self.meter_frame = frame
        return self.meter

    def beat_tools(self, c):
        self.clear(c.t(0.05))
        head = chip("anti-natalist · መሣሪያዎች", C_ANTI, 30 if PORTRAIT else 32)
        fit(head, L["max_w"] - 0.2)
        cards = VGroup(self.tool_card(clinic(1.0), "የቤተሰብ ምጣኔ ↑", "family planning"),
                       self.tool_card(book(1.0), "የሴቶች ትምህርት", "girls' education"),
                       self.tool_card(family(2, 1.0, kid=C_BIRTH), "ትንሽ ቤተሰብ", "small family"))
        if PORTRAIT:
            head.move_to(L["cx"] * RIGHT + UP * 4.75)
            cards.arrange(DOWN, buff=0.3).move_to([-1.25, 1.95, 0])
        else:
            head.move_to(L["cx"] * RIGHT + UP * 3.0)
            cards.arrange(RIGHT, buff=0.3).move_to([-1.6, 0.0, 0])
        meter = self.build_meter()
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(meter), run_time=c.t(0.08))
        for card, mk, lv in zip(cards, ("የቤተሰብ", "የሴቶችን", "የትንሽ"), (5.0, 4.0, 3.0)):
            c.until(self.at(c, mk))
            self.sfx("pop", -10)
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.4)
            self.play(Circumscribe(card, color=C_ANTI), self.level.animate.set_value(lv),
                      run_time=min(0.8, max(0.3, c.t(0.07))))
        if PORTRAIT:
            arrows = VGroup(*[Arrow(cd.get_right(), self.meter_frame.get_left(), color=C_ANTI, stroke_width=4,
                                    buff=0.12, max_tip_length_to_length_ratio=0.15) for cd in cards])
        else:
            arrows = VGroup(Arrow(cards.get_right(), self.meter_frame.get_left(), color=C_ANTI, stroke_width=6,
                                  buff=0.15, max_tip_length_to_length_ratio=0.25))
        down = Arrow(UP * 0.5, DOWN * 0.5, color=C_ANTI, stroke_width=9, buff=0, max_tip_length_to_length_ratio=0.3)
        if PORTRAIT:
            down.next_to(self.meter, DOWN, buff=0.2)
        else:
            down.next_to(self.meter_frame, RIGHT, buff=0.15)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), GrowArrow(down),
                  run_time=max(1 / 30, min(0.9, c.left(0.7))))
        self.hold(c, 0.5)
        self.tools = VGroup(head, cards, arrows, down)
        self.cards = cards

    def beat_flip(self, c):
        clin = self.cards[0]
        chipA = chip("A", C_PRO, 30, latin=True).set_z_index(12)
        chipA.move_to(clin[0].get_corner(UL) + RIGHT * 0.25 + DOWN * 0.25)
        lk = lock(0.9 if not PORTRAIT else 0.7).move_to(clin[1][0]).set_z_index(11)
        c.until(self.at(c, "ኤ"))
        self.sfx("pop", -8)
        self.play(FadeIn(chipA, scale=0.5), run_time=0.35)
        c.until(self.at(c, "ይገድባል"))
        self.sfx("thud", -8)
        self.play(FadeIn(lk, scale=1.6), clin[0].animate.set_stroke(C_PRO, width=4), clin[1][0].animate.set_opacity(0.35),
                  run_time=0.5)
        c.until(self.at(c, "ውጤቱ"))
        up = Arrow(DOWN * 0.5, UP * 0.5, color=C_PRO, stroke_width=9, buff=0, max_tip_length_to_length_ratio=0.3)
        up.move_to(self.tools[3])
        self.meter_col = C_PRO
        self.sfx("wrong", -14)
        self.play(self.level.animate.set_value(7), ReplacementTransform(self.tools[3], up),
                  run_time=min(1.2, c.t(0.15)))
        c.until(self.at(c, "ተቃራኒው"))
        tag = chip("pro-natalist = ተቃራኒው", C_PRO, 26 if PORTRAIT else 28)
        fit(tag, L["max_w"] - 0.4)
        if PORTRAIT:
            tag.move_to(L["cx"] * RIGHT + DOWN * 1.75)
        else:
            tag.next_to(self.cards, DOWN, buff=0.3)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(tag, color=C_PRO), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ fertility falls (illustrative)
    def build_axes(self, y_max, y_step, y_label, x_label="ዓመታት", numbers=True, ex_corner="UR"):
        ax = Axes(x_range=[0, T_END, 10], y_range=[0, y_max, y_step], x_length=GRAPH["w"], y_length=GRAPH["h"],
                  tips=False, axis_config={"color": DIM, "stroke_width": 3, "include_ticks": numbers,
                                           "tick_size": 0.06},
                  y_axis_config={"include_numbers": numbers, "font_size": 26, "decimal_number_config":
                                 {"num_decimal_places": 0, "color": DIM}}).move_to(GRAPH["c"])
        if not numbers:
            ax.y_axis.set_stroke(width=3)
        yl = am(y_label, GRAPH["lab"], color=DIM).next_to(ax.y_axis, UP, buff=0.15).align_to(ax.y_axis, LEFT)
        xl = am(x_label, GRAPH["lab"], color=DIM).next_to(ax.x_axis, DOWN, buff=0.15).align_to(ax.x_axis, RIGHT)
        pl = DashedLine(ax.c2p(T_POL, 0), ax.c2p(T_POL, y_max), color=C_ANTI, stroke_width=3, dash_length=0.12)
        plab = am("ፖሊሲ", GRAPH["lab"], color=C_ANTI, weight=BOLD).next_to(ax.c2p(T_POL, 0), UR, buff=0.1)
        if ex_corner == "UR":
            ex = chip("ምሳሌ", DIM, 22).next_to(ax.c2p(T_END, y_max), DL, buff=0.05)
        else:
            ex = chip("ምሳሌ", DIM, 22).next_to(ax.c2p(0, y_max), DR, buff=0.12)
        return ax, VGroup(xl, yl), VGroup(pl, plab), ex

    def beat_fall(self, c, tt=False):
        self.clear(c.t(0.05))
        ax, labs, pol, ex = self.build_axes(7, 2, "ልጆች በእናት")
        self.t_tr = ValueTracker(0.0)
        tr = self.t_tr
        curve = always_redraw(lambda: ax.plot(tfr, x_range=[0, max(0.01, tr.get_value())], color=C_BIRTH,
                                              stroke_width=7))
        dot = always_redraw(lambda: Dot(ax.c2p(tr.get_value(), tfr(tr.get_value())), radius=0.09, color=C_BIRTH))
        kids = ValueTracker(6.0)
        kids.add_updater(lambda m: m.set_value(tfr(tr.get_value())))
        fam = live_family(6, kids, 1.0, cols=3)
        fam.scale_to_fit_width(2.6 if PORTRAIT else 2.9).move_to(FAM2)
        ro_lab = am("ልጆች በእናት", 28, color=C_BIRTH, weight=BOLD)
        ro = self.readout("", kids, "", decimals=1, color=C_BIRTH, size=52)
        rog = VGroup(ro_lab, ro).arrange(DOWN if not PORTRAIT else RIGHT, buff=0.15).next_to(fam, DOWN, buff=0.35)
        self.add(kids)
        self.sfx("whoosh", -10)
        self.play(Create(ax), FadeIn(labs), FadeIn(ex), run_time=c.t(0.1))
        self.play(FadeIn(fam, scale=0.8), FadeIn(rog), run_time=c.t(0.06))
        self.add(curve, dot)
        c.until(self.at(c, "ለምሳሌ"))
        self.play(tr.animate.set_value(T_POL), run_time=min(1.0, c.t(0.1)), rate_func=linear)
        self.sfx("tick", -8)
        self.play(Create(pol[0]), FadeIn(pol[1]), run_time=0.35)
        c.until(self.at(c, "ከስድስት"))
        t_end = self.at(c, "ይወርዳሉ") + 0.6
        self.play(tr.animate.set_value(T_END), run_time=max(1.0, t_end - c.elapsed), rate_func=linear)
        self.sfx("pop", -8)
        self.play(Flash(dot.get_center(), color=C_BIRTH, line_length=0.2, flash_radius=0.3),
                  Circumscribe(rog, color=C_BIRTH), run_time=min(0.6, max(1 / 30, c.left(0.5))))
        if tt:
            return ax
        self.hold(c, 0.8)
        kids.clear_updaters()
        self.fall_grp = VGroup(ax, labs, pol, ex, fam, rog)
        return ax

    # ------------------------------------------------------------------ population growth bends (illustrative)
    def beat_growth(self, c, tt_marker=None):
        if tt_marker is None:
            self.clear(c.t(0.05))
            ax, labs, pol, ex = self.build_axes(36, 6, "ሕዝብ", numbers=False, ex_corner="UL")
            self.sfx("whoosh", -10)
            self.play(Create(ax), FadeIn(labs), FadeIn(pol), FadeIn(ex), run_time=c.t(0.1))
        tr = ValueTracker(0.0)
        r = ValueTracker(3.0)
        r.add_updater(lambda m: m.set_value(100 * growth(tr.get_value())))
        self.add(r)
        if tt_marker is None:
            ghost = DashedVMobject(ax.plot(lambda t: pop(t, False), x_range=[0, T_END], color=DIM, stroke_width=4),
                                   num_dashes=40)
            curve = always_redraw(lambda: ax.plot(lambda t: pop(t, True), x_range=[0, max(0.01, tr.get_value())],
                                                  color=C_POP, stroke_width=7))
            rl = am("የሕዝብ ዕድገት", 28, color=C_POP, weight=BOLD)
            ro = self.readout("", r, "% / ዓመት", decimals=1, color=C_POP, size=50)
            rog = VGroup(rl, ro).arrange(DOWN, buff=0.15)
            leg = VGroup(
                VGroup(DashedLine(LEFT * 0.35, RIGHT * 0.35, color=DIM, stroke_width=4, dash_length=0.08),
                       am("ያለ ፖሊሲ", 26, color=DIM, weight=BOLD)).arrange(RIGHT, buff=0.2),
                VGroup(Line(LEFT * 0.35, RIGHT * 0.35, color=C_POP, stroke_width=7),
                       am("ከፖሊሲ ጋር", 26, color=C_POP, weight=BOLD)).arrange(RIGHT, buff=0.2)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            succ = chip("ስኬት · success", C_ANTI, 30 if PORTRAIT else 34)
            panel = VGroup(rog, leg, succ).arrange(DOWN, buff=0.4).move_to(FAM2)
            succ.set_opacity(0)
            self.play(Create(ghost), FadeIn(leg[0]), FadeIn(rog), run_time=c.t(0.1))
            self.add(curve)
            self.play(tr.animate.set_value(T_POL), FadeIn(leg[1]), run_time=min(0.8, c.t(0.08)), rate_func=linear)
            c.until(self.at(c, "ፍጥነትም"))
            t_end = self.at(c, "ይህ ነው")
            self.play(tr.animate.set_value(T_END), run_time=max(1.0, t_end - c.elapsed), rate_func=linear)
            gap = DoubleArrow(ax.c2p(T_END - 1, pop(T_END - 1, True)), ax.c2p(T_END - 1, pop(T_END - 1, False)),
                              buff=0.05, color=C_ANTI, stroke_width=5, max_tip_length_to_length_ratio=0.12)
            self.sfx("sparkle", -8)
            self.play(GrowFromCenter(gap), succ.animate.set_opacity(1), run_time=min(0.7, c.left(0.5)))
            self.play(Circumscribe(succ, color=C_ANTI), run_time=max(1 / 30, c.left(0.7)))
            r.clear_updaters()
            return
        # TikTok: a growth readout below the family, driven by the same clock as the fertility graph
        rl = am("የሕዝብ ዕድገት", 26, color=C_POP, weight=BOLD)
        ro = self.readout("", r, "% / ዓመት", decimals=1, color=C_POP, size=44)
        rog = VGroup(rl, ro).arrange(RIGHT, buff=0.2).move_to([L["cx"], -1.85, 0])
        c.until(self.at(c, tt_marker))
        self.play(FadeIn(rog, shift=UP * 0.2), run_time=0.3)
        self.play(tr.animate.set_value(T_END), run_time=max(0.6, c.left(0.6)), rate_func=linear)
        self.play(Circumscribe(rog, color=C_POP), run_time=max(1 / 30, c.left(0.8)))
        r.clear_updaters()


# =============================================================== episode-specific data
VERDICT = {"A": False, "B": True, "C": False, "D": False}
_W = 22 if PORTRAIT else 24
WHY = {"A": [am("ተቃራኒው", _W, color=C_PRO, weight=BOLD), lat("(pro-natalist)", _W, color=C_PRO, weight=BOLD)],
       "C": [am("ወሊድን ያበረታታል", _W, color=C_PRO, weight=BOLD), lat("(pro)", _W, color=C_PRO, weight=BOLD)],
       "D": [lat("migration", _W, color=C_MIG, weight=BOLD), am("እንጂ ወሊድ አይደለም", _W, color=C_MIG, weight=BOLD)]}
RECAP = ["anti-natalist → ወሊድን መቀነስ", "መሣሪያው → family planning", "ስኬቱ → fertility ↓ · growth ↓"]


class _Common(Q07):
    def tip_card(self, c):
        f = 28 if PORTRAIT else 32
        rows = []
        for head, col, a, b in (("anti", C_ANTI, "ፀረ", "against"), ("pro", C_PRO, "ደጋፊ", "for"),
                                ("natal", C_BIRTH, "ወሊድ", "birth")):
            rows.append(VGroup(lat(head, f + 4, color=col, weight=BOLD), lat("=", f, color=DIM),
                               am(a, f, color=col, weight=BOLD), lat("· " + b, f - 4, color=col)
                               ).arrange(RIGHT, buff=0.2))
        lines = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        l1 = am("ረጅም ቃል → ሰብሩት!", f, color=INK, weight=BOLD)
        g = self.card("የፈተና ምክር", [l1, lines])
        box, content = g
        for r in lines:
            r.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ረጅም"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.45)
        for r, mk in zip(lines, ("አንቲ", "ፕሮ", "ናታል")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(r.animate.set_opacity(1), run_time=0.35)
        self.play(Circumscribe(content[1], color=C_ACC), run_time=max(1 / 30, c.left(0.6)))


# =============================================================== YouTube 16:9
class YouTube(_Common):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("anti-natalist",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "አብዛኞቹ"))
            self.play(Circumscribe(self.q_hl, color=C_ACCENT), run_time=min(0.8, c.left(0.5)))
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("word") as c:
            self.clear(c.t(0.05))
            self.beat_word(c)
        with self.cue("word2") as c:
            self.beat_word2(c)
        with self.cue("tools") as c:
            self.beat_tools(c)
        with self.cue("flip") as c:
            self.beat_flip(c)
        with self.cue("fall") as c:
            self.beat_fall(c)
        with self.cue("growth") as c:
            self.beat_growth(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "ድህነት ምን ማለት ነው?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(_Common):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("anti-natalist",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            c.until(self.at(c, "አንቲ"))
            self.play(Circumscribe(self.q_hl, color=C_ACCENT), run_time=c.t(0.1))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.8)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_word") as c:
            self.clear(c.t(0.05))
            self.beat_tt_word(c)
        with self.cue("tt_fall") as c:
            self.beat_fall(c, tt=True)
            self.beat_growth(c, tt_marker="የሕዝብ")
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)

    def beat_tt_word(self, c):
        """word split + anti row + the family-planning clinic, in one cue."""
        self.beat_word_quick(c)
        c.until(self.at(c, "ስለዚህ"))
        self.play(self.word_grp.animate.set_opacity(0.35), run_time=0.25)
        r1 = self.policy_row("anti", C_ANTI, "ወሊድን መቀነስ", -1, ROW1_Y)
        self.sfx("pop", -10)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.5)
        hl = SurroundingRectangle(r1, color=C_ANTI, buff=0.15, corner_radius=0.14)
        self.play(Create(hl), run_time=0.3)
        c.until(self.at(c, "ዋናው"))
        card = self.tool_card(clinic(1.0), "የቤተሰብ ምጣኔ ↑", "family planning").move_to([L["cx"], ROW2_Y, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(card, shift=UP * 0.3), run_time=0.4)
        self.play(Circumscribe(card, color=C_ANTI), run_time=max(1 / 30, c.left(0.7)))

    def beat_word_quick(self, c):
        w = self.build_word()
        anti, dash, natal, ist = w
        self.play(Write(w), run_time=c.t(0.07))
        c.until(self.at(c, "አንቲ") + 0.1)
        gap = 0.55
        self.play(anti.animate.shift(LEFT * gap).set_color(C_ANTI), dash.animate.shift(LEFT * gap / 2).set_opacity(0.3),
                  ist.animate.shift(RIGHT * gap).set_opacity(0.5), run_time=0.35)
        b1 = SurroundingRectangle(anti, color=C_ANTI, buff=0.1, corner_radius=0.1)
        m1 = self.meaning("ፀረ", "against", C_ANTI, anti)
        self.play(Create(b1), FadeIn(m1, shift=DOWN * 0.2), run_time=0.4)
        c.until(self.at(c, "ናታል"))
        b2 = SurroundingRectangle(natal, color=C_BIRTH, buff=0.1, corner_radius=0.1)
        m2 = self.meaning("ወሊድ", "birth", C_BIRTH, natal)
        self.play(natal.animate.set_color(C_BIRTH), Create(b2), FadeIn(m2, shift=DOWN * 0.2), run_time=0.4)
        self.word_grp = VGroup(w, b1, b2, m1, m2)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
