"""2017 E.C. Geography · Question 6 — radical theories: population growth is a key to balanced development (C).

No key is published for this paper; answer determined independently (see question.md, flagged for teacher check).
What the animation shows:
    * HOOK: a crowd grows head by head; a heavy weight ("burden?") on one side and a gear ("resource?") on the
      other, both in the same neutral white.
    * THEORY MAP: axes "population growth → / development", three camps as three curves: pessimistic (down,
      orange), neutral (flat, slate), radical (up, teal). A strip of the four options (A–D) waits at the top; each
      option chip snaps onto its camp when the narrator reaches it.
    * PESSIMISTIC (Malthus): population bar doubles 1→2→4→8 while the food bar adds 1→2→3→4 (live readouts),
      the curve falls. B and D snap to it; a "claim → policy" strip shows they are twins.
    * NEUTRAL: a balance with + and − pans tips and levels at "≈ 0"; A snaps to the flat line.
    * RADICAL: a pie split very unevenly (2 people take 70 %, 8 share the rest; live readouts) → re-split fairly
      (20 % / 80 %): enough for all. Then people become workers: each sends bricks that build a "development"
      building (live output counter) and a key appears ("key resource"). C snaps to the rising curve.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_FEW, C_FOOD, C_GOLD, C_NEU, C_PESS, C_PPL, C_RAD, brick, crowd, gear,  # noqa: E402
                        key_icon, person, weight_block)

Q = json.loads((HERE / "script.json").read_text())["question"]

# ------------------------------------------------------------------ layout
if PORTRAIT:
    MAP = dict(c=np.array([-0.75, 2.0, 0]), w=5.0, h=4.0, lab=26, chip=0.42, xend=7.4)
    STRIP_Y = 5.0
    PANEL = np.array([-0.3, -0.75, 0])       # below the map
    PIE = dict(c=np.array([-0.3, 3.05, 0]), r=1.45, pr=1.9, ro=np.array([-0.3, -0.15, 0]))
    HOOK = dict(title=4.4, crowd=np.array([-0.3, 1.4, 0]), left=np.array([-2.2, -1.2, 0]),
                right=np.array([1.6, -1.2, 0]), icon=0.95, cw=4.6)
else:
    MAP = dict(c=np.array([-2.7, 0.1, 0]), w=6.6, h=4.3, lab=32, chip=0.56, xend=8.2)
    STRIP_Y = 3.25
    PANEL = np.array([4.3, 0.0, 0])
    PIE = dict(c=np.array([-3.9, 0.05, 0]), r=1.95, pr=2.4, ro=np.array([2.4, 0.2, 0]))
    HOOK = dict(title=3.0, crowd=np.array([0.0, 0.1, 0]), left=np.array([-4.6, 0.1, 0]),
                right=np.array([4.6, 0.1, 0]), icon=1.25, cw=5.6)

CAMPS = ("pess", "neu", "rad")
CAMP_COL = dict(pess=C_PESS, neu=C_NEU, rad=C_RAD)
CAMP_AM = dict(pess="ጨለምተኛ", neu="ገለልተኛ", rad="ራዲካል")
OPT_CAMP = dict(A="neu", B="pess", C="rad", D="pess")
OPT_WORD = dict(A="neutral", B="retards", C="key", D="discouraged")


def letter_chip(letter, size=0.46, color=C_ACCENT, word=None):
    box = RoundedRectangle(corner_radius=0.1, width=size, height=size, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=color, stroke_width=3)
    t = lat(letter, round(size * 52), color=color, weight=BOLD).move_to(box)
    g = VGroup(box, t)
    if word:
        w = lat(word, round(size * 40), color=INK)
        g = VGroup(g, w).arrange(RIGHT, buff=0.12)
    return g


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: burden or resource?
    def beat_hook(self, c):
        title = am("ሸክም ወይስ ሀብት?", L["title"] - 4, weight=BOLD, color=INK)
        fit(title).move_to(L["cx"] * RIGHT + UP * HOOK["title"])
        ppl = crowd(24, 8, 1.0)
        ppl.scale_to_fit_width(HOOK["cw"]).move_to(HOOK["crowd"])
        n = ValueTracker(0)
        lab = am("ሕዝብ", 30, color=C_PPL, weight=BOLD)
        val = self.readout("", n, "", decimals=0, color=C_PPL, size=40)
        cnt = VGroup(lab, val).arrange(RIGHT, buff=0.25).next_to(ppl, DOWN, buff=0.35)
        wb = weight_block(HOOK["icon"]).move_to(HOOK["left"])
        gr = gear(HOOK["icon"]).move_to(HOOK["right"])
        q1 = am("ሸክም?", 30, color=INK, weight=BOLD).next_to(wb, DOWN, buff=0.2)
        q2 = am("ሀብት?", 30, color=INK, weight=BOLD).next_to(gr, DOWN, buff=0.2)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(cnt), run_time=c.t(0.08))
        rt = max(0.6, self.at(c, "ሸክም") - c.elapsed)
        self.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in ppl], lag_ratio=0.12), n.animate.set_value(24),
                  run_time=rt, rate_func=linear)
        self.sfx("thud", -8)
        self.play(FadeIn(VGroup(wb, q1), shift=DOWN * 0.3), run_time=c.t(0.08))
        c.until(self.at(c, "ሀብት"))
        self.sfx("pop", -8)
        self.play(FadeIn(VGroup(gr, q2), shift=DOWN * 0.3), run_time=c.t(0.08))
        self.play(Wiggle(wb), Rotate(gr, PI / 2), run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ question card
    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        self.trap_words = []
        for i, w, mk in ((1, "retards", "ቢና"), (3, "discouraged", "ዲ፣")):
            c.until(self.at(c, mk))
            word = self.phrase(self.opts[i], w)
            if not len(word):
                continue
            ul = Underline(word, color=C_PESS, stroke_width=5, buff=0.05)
            self.trap_words.append((word, ul))
            self.sfx("pop", -12)
            self.play(word.animate.set_color(C_PESS), Create(ul), self.opts[i][0].animate.set_stroke(C_PESS, width=4),
                      run_time=min(0.45, c.t(0.08)))
        c.until(self.at(c, "ብዙ ሰው"))
        self.play(*[Circumscribe(w, color=C_PESS, run_time=0.8) for w, _ in self.trap_words], run_time=0.8)
        c.until(self.at(c, "ራዲካል"))
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        box = SurroundingRectangle(grp, color=C_ACC, buff=0.07, corner_radius=0.08)
        box.stretch_to_fit_width(grp.width + 0.06)
        self.sfx("pop", -8)
        self.play(Create(box), grp.animate.set_color(C_ACC), run_time=min(0.5, c.t(0.08)))
        self.play(Wiggle(box), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        for w, ul in getattr(self, "trap_words", []):
            w.set_color(INK)
            if ul in self.mobjects:
                self.remove(ul)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        self.q_hl.set_color(C_BAD)

    # ------------------------------------------------------------------ theory map
    def build_map(self):
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=MAP["w"], y_length=MAP["h"], tips=True,
                  axis_config={"color": DIM, "stroke_width": 3, "include_ticks": False, "tip_length": 0.2,
                               "tip_width": 0.18}).move_to(MAP["c"])
        xl = am("የሕዝብ ዕድገት", MAP["lab"], color=DIM).next_to(ax.x_axis, DOWN, buff=0.15)
        xl.align_to(ax.x_axis, RIGHT)
        yl = am("ልማት", MAP["lab"], color=DIM).next_to(ax.y_axis, UP, buff=0.12).align_to(ax.y_axis, LEFT)
        xe = MAP["xend"]
        f = dict(pess=lambda x: 5 - 3.8 * (x / xe) ** 1.3, neu=lambda x: 5 + 0 * x,
                 rad=lambda x: 5 + 3.8 * (x / xe) ** 1.3)
        self.curves, self.ghosts, self.camp_lab = {}, {}, {}
        for k in CAMPS:
            cv = ax.plot(f[k], x_range=[0.2, xe], color=CAMP_COL[k], stroke_width=7)
            gh = DashedVMobject(cv.copy().set_stroke(width=3, opacity=0.6), num_dashes=22)
            lb = am(CAMP_AM[k], MAP["lab"], color=CAMP_COL[k], weight=BOLD).next_to(cv.get_end(), RIGHT, buff=0.12)
            self.curves[k], self.ghosts[k], self.camp_lab[k] = cv, gh, lb
        start = Dot(ax.c2p(0.2, 5), radius=0.07, color=INK)
        self.ax = VGroup(ax, xl, yl, start)
        # where option chips land: right of (landscape) / below-right of the camp label
        self.slots = {k: [] for k in CAMPS}
        # strip of the four options at the top
        strip = VGroup(*[letter_chip(L_, 0.42 if PORTRAIT else 0.56, word=OPT_WORD[L_]) for L_ in "ABCD"])
        if PORTRAIT:
            strip.arrange_in_grid(1, 4, buff=0.18)
            fit(strip, L["max_w"])
        else:
            strip.arrange(RIGHT, buff=0.5)
        strip.move_to(L["cx"] * RIGHT + UP * STRIP_Y)
        self.strip = {L_: strip[i] for i, L_ in enumerate("ABCD")}
        self.strip_g = strip
        self.snapped = VGroup()

    def chip_target(self, camp, idx):
        lb = self.camp_lab[camp]
        s = MAP["chip"]
        x = lb.get_right()[0] + 0.15 + s / 2 + idx * (s + 0.08)
        return np.array([x, lb.get_y(), 0])

    def snap(self, letter, rt=0.5):
        camp = OPT_CAMP[letter]
        idx = len(self.slots[camp])
        src = self.strip[letter]
        chip = letter_chip(letter, MAP["chip"], color=CAMP_COL[camp]).move_to(src[0]).set_z_index(10)
        self.slots[camp].append(chip)
        self.snapped.add(chip)
        self.sfx("pop", -8)
        self.play(chip.animate.move_to(self.chip_target(camp, idx)), src.animate.set_opacity(0.3),
                  run_time=rt, path_arc=-0.6)
        self.play(Flash(chip, color=CAMP_COL[camp], line_length=0.15, flash_radius=0.35, num_lines=10),
                  run_time=0.3)
        return chip

    def beat_map(self, c, quick=False):
        self.build_map()
        self.sfx("whoosh", -10)
        self.play(Create(self.ax[0]), FadeIn(self.ax[1:]), run_time=c.t(0.12 if not quick else 0.08))
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in self.strip_g], lag_ratio=0.2),
                  run_time=c.t(0.1 if not quick else 0.06))
        if quick:
            self.play(*[Create(self.ghosts[k]) for k in CAMPS], *[FadeIn(self.camp_lab[k]) for k in CAMPS],
                      run_time=c.t(0.08))
            return
        for k, mk in zip(CAMPS, ("ጨለምተኛ", "ገለልተኛ", "ራዲካል")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(Create(self.ghosts[k]), FadeIn(self.camp_lab[k], shift=RIGHT * 0.2), run_time=min(0.6, c.t(0.08)))
        self.play(*[Indicate(self.camp_lab[k], color=CAMP_COL[k], scale_factor=1.0) for k in CAMPS],
                  run_time=max(1 / 30, c.left(0.6)))

    def bold_curve(self, k, rt):
        self.play(Create(self.curves[k]), self.ghosts[k].animate.set_opacity(0), run_time=rt)

    # ------------------------------------------------------------------ pessimistic: Malthus panel
    def beat_pess(self, c):
        pop, food = ValueTracker(1), ValueTracker(1)
        H = 2.3 if PORTRAIT else 3.0
        unit = H / 8
        base_y = PANEL[1] - (0.8 if PORTRAIT else 1.2)
        xs = (PANEL[0] - 0.8, PANEL[0] + 0.8)
        base = Line([xs[0] - 0.6, base_y, 0], [xs[1] + 0.6, base_y, 0], color=DIM, stroke_width=3)

        def bar(tr, x, col):
            return always_redraw(lambda: Rectangle(width=0.7 if PORTRAIT else 0.9, height=max(0.01, tr.get_value() * unit),
                                                   fill_color=col, fill_opacity=0.9, stroke_width=0
                                                   ).move_to([x, base_y, 0], aligned_edge=DOWN))
        b1, b2 = bar(pop, xs[0], C_PPL), bar(food, xs[1], C_FOOD)
        l1 = am("ሕዝብ", 30, color=C_PPL, weight=BOLD).next_to([xs[0], base_y, 0], DOWN, buff=0.15)
        l2 = am("ምግብ", 30, color=C_FOOD, weight=BOLD).next_to([xs[1], base_y, 0], DOWN, buff=0.15)
        r1 = self.readout("", pop, "", decimals=0, color=C_PPL, size=40)
        r2 = self.readout("", food, "", decimals=0, color=C_FOOD, size=40)
        r1.add_updater(lambda m: m.next_to(b1, UP, buff=0.1))
        r2.add_updater(lambda m: m.next_to(b2, UP, buff=0.1))
        head = VGroup(am("ማልተስ", 28, color=C_PESS, weight=BOLD), lat("Malthus", 24, color=C_PESS)
                      ).arrange(RIGHT, buff=0.2).move_to([PANEL[0], base_y + H + 0.85, 0])
        self.malthus = VGroup(base, b1, b2, l1, l2, r1, r2, head)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(base), FadeIn(VGroup(l1, l2)), run_time=c.t(0.08))
        self.add(b1, b2, r1, r2)
        c.until(self.at(c, "ሕዝብ"))
        steps = [(2, 2), (4, 3), (8, 4)]
        t_end = self.at(c, "ስለዚህ")
        dt = max(0.4, (t_end - c.elapsed) / 3 - 0.05)
        for p, fd in steps:
            self.sfx("tick", -10)
            self.play(pop.animate.set_value(p), food.animate.set_value(fd), run_time=dt * 0.8)
            self.wait(dt * 0.2)
        c.until(self.at(c, "ልማት"))
        self.sfx("wrong", -14)
        self.bold_curve("pess", min(1.0, c.left(0.5)))
        self.play(Indicate(self.camp_lab["pess"], color=C_PESS, scale_factor=1.0), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ B and D are twins
    def beat_twins(self, c):
        self.drop(self.malthus, rt=0.3)
        c.until(self.at(c, "ቢ"))
        b = self.snap("B", rt=min(0.6, c.t(0.06)))
        # claim → policy strip in the panel
        cb = letter_chip("B", 0.55 if PORTRAIT else 0.7, color=C_PESS)
        cd = letter_chip("D", 0.55 if PORTRAIT else 0.7, color=C_PESS)
        arr = Arrow(LEFT * 0.6, RIGHT * 0.6, color=C_PESS, stroke_width=6, buff=0)
        row = VGroup(cb, arr, cd).arrange(RIGHT, buff=0.25)
        t1 = am("ሐሳብ", 26, color=INK, weight=BOLD).next_to(cb, DOWN, buff=0.18)
        t1b = lat("retards", 22, color=C_PESS).next_to(t1, DOWN, buff=0.08)
        t2 = am("ፖሊሲ", 26, color=INK, weight=BOLD).next_to(cd, DOWN, buff=0.18)
        t2b = lat("discourage", 22, color=C_PESS).next_to(t2, DOWN, buff=0.08)
        panel = VGroup(row, t1, t1b, t2, t2b).move_to(PANEL + UP * 0.3)
        self.play(FadeIn(cb, scale=0.6), FadeIn(VGroup(t1, t1b), shift=UP * 0.15), run_time=0.4)
        c.until(self.at(c, "ዲ"))
        self.snap("D", rt=min(0.6, c.t(0.06)))
        self.play(GrowArrow(arr), FadeIn(cd, scale=0.6), FadeIn(VGroup(t2, t2b), shift=UP * 0.15), run_time=0.45)
        c.until(self.at(c, "ሁለቱም"))
        brace = Brace(row, UP, color=C_PESS)
        same = am("አንድ ካምፕ", 28, color=C_PESS, weight=BOLD).next_to(brace, UP, buff=0.12)
        both = SurroundingRectangle(VGroup(*self.slots["pess"]), color=C_PESS, buff=0.08, corner_radius=0.1)
        self.sfx("pop", -8)
        self.play(GrowFromCenter(brace), FadeIn(same, shift=DOWN * 0.15), Create(both), run_time=min(0.6, c.t(0.1)))
        self.play(Wiggle(both), run_time=max(1 / 30, c.left(0.6)))
        self.twins = VGroup(panel, brace, same)
        self.twin_box = both

    # ------------------------------------------------------------------ neutral: balance at ≈ 0
    def beat_neutral(self, c):
        self.drop(self.twins, self.twin_box, rt=0.3)
        tilt = ValueTracker(0.0)
        piv = PANEL + (DOWN * 0.2 if PORTRAIT else UP * 0.25)
        BW = 2.6 if PORTRAIT else 2.9

        def beam():
            a = tilt.get_value()
            d = np.array([np.cos(a), np.sin(a), 0]) * BW / 2
            ln = Line(piv - d, piv + d, color=C_NEU, stroke_width=7)
            g = VGroup(ln)
            for sgn, txt, col in ((-1, "+", C_RAD), (1, "−", C_PESS)):
                end = piv + sgn * d
                pan = Arc(radius=0.38, start_angle=PI, angle=PI, color=C_NEU, stroke_width=5).move_to(
                    end + DOWN * 0.42)
                sym = lat(txt, 40, color=col, weight=BOLD).move_to(end + DOWN * 0.36)
                g.add(Line(end, end + DOWN * 0.25, color=C_NEU, stroke_width=3), pan, sym)
            return g
        bm = always_redraw(beam)
        fulc = Triangle(fill_color=C_NEU, fill_opacity=1, stroke_width=0).scale(0.35).move_to(piv, aligned_edge=UP)
        fulc.shift(DOWN * 0.02)
        base = Line(fulc.get_corner(DL) + LEFT * 0.3, fulc.get_corner(DR) + RIGHT * 0.3, color=C_NEU, stroke_width=4)
        cap = am("ጥቅም", 24, color=C_RAD, weight=BOLD).move_to(piv + LEFT * BW / 2 + DOWN * 1.15)
        cap2 = am("ጉዳት", 24, color=C_PESS, weight=BOLD).move_to(piv + RIGHT * BW / 2 + DOWN * 1.15)
        net = VGroup(am("ውጤት", 28, color=C_NEU, weight=BOLD), lat("≈ 0", 36, color=C_NEU, weight=BOLD)
                     ).arrange(RIGHT, buff=0.2).move_to(piv + UP * (1.0 if PORTRAIT else 1.15))
        self.play(FadeIn(VGroup(fulc, base)), FadeIn(bm), run_time=c.t(0.06))
        self.play(FadeIn(VGroup(cap, cap2)), run_time=0.3)
        c.until(self.at(c, "ብቻውን"))
        self.play(tilt.animate.set_value(0.25), run_time=0.45)
        self.play(tilt.animate.set_value(-0.2), run_time=0.45)
        self.play(tilt.animate.set_value(0.0), run_time=0.4, rate_func=smooth)
        c.until(self.at(c, "አይወስንም"))
        self.sfx("tick", -8)
        self.play(FadeIn(net, scale=0.7), run_time=0.35)
        self.bold_curve("neu", min(0.8, c.t(0.08)))
        c.until(self.at(c, "ይህ"))
        self.snap("A", rt=min(0.6, c.t(0.06)))
        self.wait(max(0, c.left(0.5)))
        self.balance = VGroup(bm, fulc, base, cap, cap2, net)

    # ------------------------------------------------------------------ radical 1+2: the unfair pie
    def build_pie(self):
        self.share = ValueTracker(0.7)        # share of the 2 "few"
        cen, R, PR = PIE["c"], PIE["r"], PIE["pr"]

        def angles():
            s = self.share.get_value()
            w = [s / 2, s / 2] + [(1 - s) / 8] * 8
            out, a = [], PI / 2
            for x in w:
                out.append((a, x * TAU))
                a += x * TAU
            return out

        def pie():
            g = VGroup()
            for k, (a0, da) in enumerate(angles()):
                col = C_FEW if k < 2 else (C_GOLD if k % 2 else "#F59E0B")
                g.add(Sector(radius=R, start_angle=a0, angle=da, fill_color=col, fill_opacity=0.95,
                             stroke_color=BG, stroke_width=3).shift(cen))
            return g
        self.pie = always_redraw(pie)
        size = 30 if PORTRAIT else 34
        few_p = VGroup(*[person(C_FEW, 1.0) for _ in range(2)]).arrange(RIGHT, buff=0.1)
        many_p = VGroup(*[person(C_PPL, 1.0) for _ in range(8)]).arrange(RIGHT, buff=0.1)
        self.ppl = VGroup(*few_p, *many_p)
        few_l = am("ጥቂቶች", size - 2, color=C_FEW, weight=BOLD)
        self.many_share = ValueTracker(30)
        many_l = am("ብዙሃኑ", size - 2, color=C_GOLD, weight=BOLD)
        many_v = self.readout("", self.many_share, "%", decimals=0, color=C_GOLD, size=size + 8)
        self.pct = ValueTracker(70)
        few_v = self.readout("", self.pct, "%", decimals=0, color=C_FEW, size=size + 8)
        t1 = VGroup(few_l, few_v).arrange(RIGHT, buff=0.3)
        t2 = VGroup(many_l, many_v).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            r1 = VGroup(few_p, t1).arrange(RIGHT, buff=0.4)
            r2 = VGroup(many_p, t2).arrange(DOWN, buff=0.18)
            self.pie_ro = VGroup(r1, r2).arrange(DOWN, buff=0.45).move_to(PIE["ro"])
        else:
            r1 = VGroup(few_p, t1).arrange(RIGHT, buff=0.4)
            r2 = VGroup(many_p, t2).arrange(RIGHT, buff=0.4)
            self.pie_ro = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(PIE["ro"])
        self.pie_txt = VGroup(t1, t2)

    def beat_rad1(self, c):
        self.map_all = VGroup(self.ax, self.curves["pess"], self.curves["neu"], *self.ghosts.values(),
                              *self.camp_lab.values(), self.strip_g, self.snapped)
        self.drop(getattr(self, "balance", None), rt=0.25)
        self.play(FadeOut(self.map_all), run_time=c.t(0.05))
        self.remove(self.map_all)
        self.build_pie()
        chip = self.rad_chip("ራዲካል አመለካከት", "radical / Marxist")
        self.play(FadeIn(chip, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(FadeIn(self.pie, scale=0.6), LaggedStart(*[FadeIn(p, scale=0.5) for p in self.ppl], lag_ratio=0.08),
                  run_time=c.t(0.12))
        c.until(self.at(c, "ከሰው ብዛት"))
        tag = VGroup(am("የሰው ብዛት", 28, color=C_PPL, weight=BOLD), x_mark(r=0.17)).arrange(RIGHT, buff=0.2)
        tag.next_to(self.pie_ro, UP, buff=0.15 if PORTRAIT else 0.5)
        self.play(Indicate(self.ppl, color=C_PPL, scale_factor=1.0), FadeIn(tag, shift=DOWN * 0.2), run_time=0.5)
        self.ppl_tag = tag
        c.until(self.at(c, "ፍትሐዊ"))
        self.sfx("pop", -8)
        self.play(FadeIn(self.pie_txt, shift=LEFT * 0.2), run_time=0.4)
        few_sl = always_redraw(lambda: Sector(radius=PIE["r"] + 0.08, start_angle=PI / 2,
                                              angle=self.share.get_value() * TAU, fill_opacity=0,
                                              stroke_color=C_BAD, stroke_width=6).shift(PIE["c"]))
        self.play(Create(few_sl), run_time=min(0.6, c.left(0.4)))
        self.few_sl = few_sl
        self.wait(max(0, c.left(0.5)))

    def rad_chip(self, text, latin):
        g = VGroup(am(text, 30 if PORTRAIT else 32, color=C_RAD, weight=BOLD), lat(latin, 22 if PORTRAIT else 24,
                                                                                   color=C_RAD)).arrange(RIGHT, buff=0.25)
        box = SurroundingRectangle(g, buff=0.16, corner_radius=0.14, color=C_RAD, stroke_width=3, fill_color=BG,
                                   fill_opacity=0.9)
        chip = VGroup(box, g)
        fit(chip, L["max_w"] - 0.2)
        chip.move_to(L["cx"] * RIGHT + UP * (STRIP_Y if not PORTRAIT else STRIP_Y - 0.15))
        self.rchip = chip
        return chip

    def beat_rad2(self, c, markers=("ብዙሃኑ", "ሀብቱ", "ለሁሉም")):
        many = self.ppl[2:]
        if markers[0]:
            c.until(self.at(c, markers[0]))
            self.sfx("wrong", -14)
            self.play(*[p.animate.set_opacity(0.45) for p in many], run_time=0.5)
        c.until(self.at(c, markers[1]))
        self.sfx("whoosh", -10)
        self.play(self.share.animate.set_value(0.2), self.pct.animate.set_value(20),
                  self.many_share.animate.set_value(80), FadeOut(self.few_sl), run_time=min(1.4, c.t(0.18)))
        self.remove(self.few_sl)
        c.until(self.at(c, markers[2]))
        ticks = VGroup(*[check_mark(r=0.13).next_to(p, UP, buff=0.04) for p in self.ppl])
        self.sfx("sparkle", -8)
        self.play(*[p.animate.set_opacity(1) for p in many], run_time=0.35)
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in ticks], lag_ratio=0.08), run_time=min(0.9, c.left(0.6)))
        self.ticks = ticks
        self.wait(max(0, c.left(0.6)))

    # ------------------------------------------------------------------ radical 3: people are producers
    def beat_rad3(self, c, markers=("ሠራተኛ", "አምራች", "ቁልፍ")):
        self.drop(self.ticks, self.pie, self.pie_txt, getattr(self, "ppl_tag", None), rt=0.3)
        # people line up as workers
        if PORTRAIT:
            row = VGroup(*[Dot() for _ in range(10)]).arrange_in_grid(2, 5, buff=(0.8, 0.65)).move_to(
                L["cx"] * RIGHT + DOWN * 1.0)
            site = np.array([-0.3, 1.0, 0])
            ps = 1.25
        else:
            row = VGroup(*[Dot() for _ in range(10)]).arrange_in_grid(2, 5, buff=(0.85, 0.8)).move_to(
                LEFT * 4.1 + DOWN * 0.9)
            site = np.array([3.2, -2.2, 0])
            ps = 1.5
        c.until(self.at(c, markers[0]))
        self.play(*[p.animate.scale(ps).move_to(d.get_center()).set_color(C_PPL) for p, d in zip(self.ppl, row)],
                  run_time=min(0.8, c.t(0.08)))
        tools = VGroup(*[gear(0.28 if not PORTRAIT else 0.2, color=C_RAD, dark=BG).next_to(p, RIGHT, buff=0.03
                                                                                         ).shift(UP * 0.12)
                         for p in self.ppl])
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(t, scale=0.4) for t in tools], lag_ratio=0.08), run_time=0.6)
        # bricks build the "development" building
        cols, rows_ = 4, 5
        bw, bh = (0.55, 0.28) if PORTRAIT else (0.72, 0.34)
        if PORTRAIT:
            site_bottom = site + DOWN * 0.0
        else:
            site_bottom = site
        bricks = VGroup()
        for r in range(rows_):
            for k in range(cols):
                b = brick(bw, bh)
                b.move_to(site_bottom + np.array([(k - (cols - 1) / 2) * (bw + 0.03), r * (bh + 0.03) + bh / 2, 0]))
                bricks.add(b)
        ground = Line(site_bottom + LEFT * (1.5 if PORTRAIT else 1.9), site_bottom + RIGHT * (1.5 if PORTRAIT else 1.9),
                      color=DIM, stroke_width=3)
        out = ValueTracker(0)
        lab = am("ምርት", 30 if PORTRAIT else 36, color=C_GOLD, weight=BOLD)
        val = self.readout("", out, "", decimals=0, color=C_GOLD, size=40 if PORTRAIT else 48)
        ro = VGroup(lab, val).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            ro.move_to(site + UP * 1.95 + RIGHT * 1.6)
        else:
            ro.move_to(site + UP * 3.4)
        self.play(Create(ground), FadeIn(ro), run_time=0.3)
        c.until(self.at(c, markers[1]))
        anims = []
        for i, b in enumerate(bricks):
            src = self.ppl[i % 10].get_top()
            start = b.copy().move_to(src)
            anims.append(Transform(start, b, path_arc=-0.8))
            self._flying = getattr(self, "_flying", []) + [start]
        t_key = self.at(c, markers[2])
        rt = max(0.8, t_key - c.elapsed - 0.1)
        self.sfx("whoosh", -10)
        self.play(LaggedStart(*anims, lag_ratio=0.12), out.animate.set_value(len(bricks)), run_time=rt)
        built = VGroup(*self._flying)
        self._flying = []
        c.until(t_key)
        k = key_icon(0.95 if PORTRAIT else 1.3, color=C_RAD, dark=BG)
        roof = Triangle(fill_color=C_RAD, fill_opacity=1, stroke_width=0).stretch_to_fit_width(cols * (bw + 0.03) + 0.2)
        roof.stretch_to_fit_height(0.45).next_to(bricks, UP, buff=0.03)
        if PORTRAIT:
            k.next_to(VGroup(bricks, roof), LEFT, buff=0.35)
        else:
            k.next_to(VGroup(bricks, roof), LEFT, buff=0.3).shift(UP * 0.6)
        kl = am("ቁልፍ ሀብት", 28 if PORTRAIT else 34, color=C_RAD, weight=BOLD).next_to(k, DOWN, buff=0.2)
        self.sfx("sparkle", -6)
        self.play(GrowFromCenter(roof), FadeIn(k, shift=RIGHT * 0.3), FadeIn(kl), run_time=min(0.6, c.left(0.5)))
        self.play(Flash(k.get_left(), color=C_RAD, flash_radius=0.4), Rotate(k, -PI / 8, about_point=k.get_left()),
                  rate_func=there_and_back, run_time=max(1 / 30, c.left(0.7)))
        self.rad3 = VGroup(self.ppl, tools, built, ground, ro, roof, k, kl)

    # ------------------------------------------------------------------ the map again: everyone in a camp
    def beat_snap(self, c):
        self.drop(self.rad3, self.rchip, rt=c.t(0.05))
        self.play(FadeIn(self.map_all), run_time=c.t(0.08))
        c.until(self.at(c, "ኤ"))
        self.play(Indicate(VGroup(*self.slots["neu"]), color=C_NEU, scale_factor=1.0), run_time=0.4)
        c.until(self.at(c, "ቢና"))
        self.play(Indicate(VGroup(*self.slots["pess"]), color=C_PESS, scale_factor=1.0), run_time=0.4)
        c.until(self.at(c, "ሲ"))
        self.bold_curve("rad", min(0.8, c.t(0.08)))
        self.snap("C", rt=0.5)
        self.play(Circumscribe(VGroup(self.camp_lab["rad"], *self.slots["rad"]), color=C_RAD),
                  run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ TikTok: the map in one go
    def beat_tt_camps(self, c):
        self.beat_map(c, quick=True)
        c.until(self.at(c, "ቢና"))
        self.bold_curve("pess", 0.5)
        self.snap("B", rt=0.45)
        self.snap("D", rt=0.45)
        both = SurroundingRectangle(VGroup(*self.slots["pess"]), color=C_PESS, buff=0.08, corner_radius=0.1)
        self.play(Create(both), run_time=0.3)
        c.until(self.at(c, "ኤ"))
        self.bold_curve("neu", 0.4)
        self.snap("A", rt=0.45)
        self.wait(max(0, c.left(0.5)))
        self.twin_box = both

    def beat_tt_rad(self, c):
        self.map_all = VGroup(self.ax, *self.curves.values(), *self.ghosts.values(), *self.camp_lab.values(),
                              self.strip_g, self.snapped, self.twin_box)
        self.play(FadeOut(self.map_all), run_time=0.3)
        self.remove(self.map_all)
        self.build_pie()
        chip = self.rad_chip("ራዲካል", "radical")
        self.play(FadeIn(chip, shift=DOWN * 0.2), FadeIn(self.pie, scale=0.6),
                  LaggedStart(*[FadeIn(p, scale=0.5) for p in self.ppl], lag_ratio=0.06), run_time=c.t(0.1))
        c.until(self.at(c, "ኢፍትሐዊ"))
        self.play(FadeIn(self.pie_txt, shift=LEFT * 0.2), run_time=0.35)
        few_sl = always_redraw(lambda: Sector(radius=PIE["r"] + 0.08, start_angle=PI / 2,
                                              angle=self.share.get_value() * TAU, fill_opacity=0,
                                              stroke_color=C_BAD, stroke_width=6).shift(PIE["c"]))
        self.sfx("wrong", -14)
        self.play(Create(few_sl), *[p.animate.set_opacity(0.45) for p in self.ppl[2:]], run_time=0.5)
        self.few_sl = few_sl
        self.beat_rad2(c, markers=(None, "ፍትሐዊ ሲሆን", "ለሁሉም"))


VERDICT = {"A": False, "B": False, "C": True, "D": False}
_W = 22 if PORTRAIT else 24
WHY = {"A": [lat("neutral", _W, color=C_NEU, weight=BOLD), am("አመለካከት", _W, color=C_NEU, weight=BOLD)],
       "B": [lat("pessimistic", _W, color=C_PESS, weight=BOLD), am("(ማልተስ)", _W, color=C_PESS, weight=BOLD)],
       "D": [am("የ B ፖሊሲ", _W, color=C_PESS, weight=BOLD), lat("(pessimistic)", _W, color=C_PESS, weight=BOLD)]}
RECAP = ["ጨለምተኛ → ሕዝብ ሸክም ነው", "ገለልተኛ → ብዙም ለውጥ የለውም", "ራዲካል → ሕዝብ ሀብት ነው"]


class _Common(Q06):
    def tip_card(self, c):
        f = 26 if PORTRAIT else 30
        twins = VGroup(letter_chip("B", 0.55, color=C_PESS), lat("+", f + 4, color=DIM),
                       letter_chip("D", 0.55, color=C_PESS), lat("=", f + 4, color=DIM),
                       am("አንድ ሐሳብ", f, color=C_PESS, weight=BOLD)).arrange(RIGHT, buff=0.22)
        l2 = am("→ አንዳቸውም ብቸኛው መልስ አይሆኑም", f - 2, color=INK)
        l3 = VGroup(lat("Radical:", f - 2, color=C_RAD, weight=BOLD), am("ችግሩ ክፍፍል ነው · ሕዝብ ሀብት ነው", f - 2,
                                                                        color=C_RAD)).arrange(RIGHT, buff=0.2)
        g = self.card("የፈተና ምክር", [twins, l2, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "ሁለት"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "አንዳቸውም"))
        self.sfx("pop", -12)
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.45)
        self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(content[1], color=C_ACC), run_time=max(1 / 30, c.left(0.6)))


# =============================================================== YouTube 16:9
class YouTube(_Common):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("radical theories",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "ራዲካል"))
            self.play(Circumscribe(self.q_hl, color=C_ACCENT), run_time=min(0.8, c.left(0.5)))
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("map") as c:
            self.clear(c.t(0.05))
            self.beat_map(c)
        with self.cue("pess") as c:
            self.beat_pess(c)
        with self.cue("twins") as c:
            self.beat_twins(c)
        with self.cue("neutral") as c:
            self.beat_neutral(c)
        with self.cue("rad1") as c:
            self.beat_rad1(c)
        with self.cue("rad2") as c:
            self.beat_rad2(c)
        with self.cue("rad3") as c:
            self.beat_rad3(c)
        with self.cue("snap") as c:
            self.beat_snap(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "C", VERDICT)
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
            self.beat_next(c, 7, "ወሊድን የሚቀንስ ፖሊሲ፦ ስኬቱ ምንድን ነው?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(_Common):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("radical theories",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            c.until(self.at(c, "ራዲካል"))
            self.play(Circumscribe(self.q_hl, color=C_ACCENT), run_time=c.t(0.1))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.8)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_camps") as c:
            self.clear(c.t(0.05))
            self.beat_tt_camps(c)
        with self.cue("tt_rad") as c:
            self.beat_tt_rad(c)
        with self.cue("tt_rad3") as c:
            self.beat_rad3(c, markers=("ሠራተኛ", "አምራች", "ቁልፍ"))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 7", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
