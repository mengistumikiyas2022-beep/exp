"""2017 E.C. Biology · Question 7 — which food sample and testing solution prove that enzymatic digestion begins in
the mouth (chewed food + the students' own saliva)?  Answer A: potato and iodine solution.

What the animation shows:
    * hook: an open mouth dripping saliva, then two equal bubbles "potato + iodine?" and "bread + CuSO₄?" — the
      answer is not singled out.
    * the trap (option D): bread does contain starch ✓ — but copper sulphate on its own does not detect sugar.
    * saliva lab: teal salivary-amylase chompers leave the mouth and cut a yellow starch chain into maltose pairs.
    * in the mouth: amylase cuts starch ✓, bounces off a protein chain ✗ (starts in the stomach) and a fat drop ✗
      (small intestine).
    * the four foods as columns A–D (potato, meat, fish, bread): starch inside potato and bread, protein inside meat
      and fish; then each column gets its testing solution: iodine → starch (blue-black), Benedict's → sugar
      (brick-red), and NaOH + copper sulphate joined by a bracket = Biuret → protein: C and D each hold only half.
    * the experiment: two test tubes. Control (potato + water) and chewed potato + saliva with a timer and a live
      "starch %" readout that falls as chompers cut the chains (100 → 5 %, illustrative). Iodine into the control →
      blue-black; iodine into the chewed potato → stays yellow-brown = starch digested = the positive result.
    * answer A, why B / C / D fail (chips), exam tip, recap.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lab import (C_AMY, C_BB, C_BEN, C_BIU, C_BRICK, C_CUSO, C_FAT, C_IOD, C_NAOH, C_PROT, C_SAL, C_SUG,  # noqa: E402
                 LIQ_BB, LIQ_IOD, LIQ_PALE, TestTube, bead_chain, bottle, bread, chomper, dropper, dropper_tip,
                 fat_drop, fish, hex_chain, meat, mouth, no_sign, potato, swatch, tear, timer_face)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [
    (r"salivary amylase|\bamylase\b|\bsaliva\b", C_AMY),
    (r"starch|maltose|\bsugar\b", C_SUG),
    (r"\biodine\b", C_IOD),
    (r"blue-black", C_BB),
    (r"\bbrown\b", C_IOD),
    (r"Benedict's|brick-red", C_BEN),
    (r"copper sulphate|NaOH|Biuret test", C_BIU),
    (r"protein|\bmeat\b|\bfish\b", C_PROT),
    (r"\bfat\b", C_FAT),
    (r"positive result", C_GOOD),
]

A_, B_, C_, D_ = 0, 1, 2, 3
FPS = 1 / 30


def bubble(parts, w):
    """hook bubble: icons + a short label, neutral frame (both bubbles look the same)."""
    g = VGroup(*parts).arrange(RIGHT, buff=0.25)
    box = RoundedRectangle(corner_radius=0.22, width=max(w, g.width + 0.5), height=g.height + 0.45, stroke_color=DIM,
                           stroke_width=4, fill_color=C_PANEL, fill_opacity=1)
    return VGroup(box, g.move_to(box))


def chip(parts, col, size_pad=0.22):
    g = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.14, width=g.width + 0.35, height=g.height + size_pad, stroke_color=col,
                           stroke_width=3, fill_color=BG, fill_opacity=0.94)
    return VGroup(box, g.move_to(box)).set_z_index(12)


def two(en, amh, col, s):
    """English name over its Amharic word."""
    return VGroup(lat(en, s, color=col, weight=BOLD), am(amh, s - 6, color=DIM)).arrange(DOWN, buff=0.05)


class Lab:
    pass


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        s = 28 if PORTRAIT else 32
        b1 = bubble([potato(0.6), dropper(C_IOD, 0.55), lat("potato + iodine?", s, color=INK, weight=BOLD)],
                    6.0 if PORTRAIT else 6.8)
        b2 = bubble([bread(0.55), bottle(C_CUSO, 0.5), lat("bread + CuSO₄?", s, color=INK, weight=BOLD)],
                    6.0 if PORTRAIT else 6.8)
        w = max(b1[0].width, b2[0].width)
        for b in (b1, b2):
            b[0].stretch_to_fit_width(w)
            b[1].move_to(b[0])
        if PORTRAIT:
            mo = mouth(1.25).move_to([L["cx"], 3.3, 0])
            fit(b1)
            fit(b2)
            b1.move_to([L["cx"], 0.9, 0])
            orr = am("ወይስ", 30, color=DIM).move_to([L["cx"], -0.08, 0])
            b2.move_to([L["cx"], -1.05, 0])
            title = None
        else:
            mo = mouth(1.6).move_to([-4.4, 0.0, 0])
            b1.move_to([2.4, 1.0, 0])
            b2.move_to([2.4, -1.65, 0])
            orr = am("ወይስ", 32, color=DIM).move_to([2.4, -0.33, 0])
            title = fit(am("ምራቅ ምግብ ይፈጫል — እንዴት እናረጋግጥ?", 38, weight=BOLD), 8.4).move_to([2.4, 2.85, 0])
        drops = VGroup(*[tear(0.09 if PORTRAIT else 0.11).move_to(mo.inner.get_bottom() + np.array([dx, 0.12, 0]))
                         for dx in (-0.3, 0.0, 0.3)]).set_z_index(5)
        self.sfx("whoosh", -12)
        self.play(FadeIn(mo, scale=0.85), *([FadeIn(title, shift=DOWN * 0.2)] if title else []), run_time=0.45)
        self.play(LaggedStart(*[d.animate(rate_func=rush_into).shift(DOWN * (1.0 if PORTRAIT else 1.3)).set_opacity(0)
                                for d in drops], lag_ratio=0.25), run_time=0.8)
        self.remove(drops)
        c.until(self.at(c, "ድንችና"))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(orr), FadeIn(b2, shift=UP * 0.2), run_time=0.35)
        self.play(Wiggle(b1, scale_value=1.06), Wiggle(b2, scale_value=1.06), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ question card
    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.45))
        c.until(self.at(c, "በአፍ"))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        self.sfx("pop", -10)
        self.play(Create(boxes), run_time=0.5)
        self.play(Wiggle(boxes), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.hl_boxes = boxes
        self.wait(max(FPS, c.left(0.5)))

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(FPS, c.left(0.5)))

    def words_in_row(self, i, words):
        out = VGroup()
        for line in self.opts[i][2]:
            for w in words:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
        return out

    def beat_trap(self, c):
        D = self.opts[D_]
        if getattr(self, "hl_boxes", None) is not None:
            self.drop(self.hl_boxes, rt=0.2)
        self.play(D[0].animate.set_stroke(C_BAD, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (A_, B_, C_)],
                  run_time=c.t(0.08))
        s = 22 if PORTRAIT else 26
        c.until(self.at(c, "ዳቦ"))
        ch = self.row_chip(D_, [bread(0.32), lat("bread → starch", s, color=C_SUG, weight=BOLD),
                                am("እውነት ✓", s, color=C_GOOD, weight=BOLD)], color=C_GOOD)
        self.sfx("pop", -10)
        self.play(FadeIn(ch, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ግን"))
        und = VGroup(*[Underline(g, color=C_BAD, stroke_width=5, buff=0.04)
                       for g in self.words_in_row(D_, ("copper sulphate",))])
        ch2 = self.row_chip(D_, [bottle(C_CUSO, 0.28), lat("CuSO₄", s, color=C_BIU, weight=BOLD),
                                 am("ብቻውን → sugar አይለይም ✗", s, color=C_BAD, weight=BOLD)], color=C_BAD)
        self.sfx("pop", -10)
        self.play(Transform(ch, ch2), Create(und), run_time=0.5)
        self.play(Indicate(ch, color=C_BAD, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ saliva: amylase cuts starch
    def beat_saliva(self, c, tt=False):
        self.clear(c.t(0.05))
        if PORTRAIT:
            mo = mouth(1.1).move_to([L["cx"], 4.1, 0])
            mo_l = two("saliva", "ምራቅ", C_SAL, 26).next_to(mo, RIGHT, buff=0.3)
            ch_c, rr = np.array([L["cx"], 1.2, 0]), 0.24
            ename_pos = np.array([L["cx"], 2.75, 0])
        else:
            mo = mouth(1.7).move_to([-4.8, 1.2, 0])
            mo_l = two("saliva", "ምራቅ", C_SAL, 30).next_to(mo, DOWN, buff=0.35)
            ch_c, rr = np.array([2.0, 0.9, 0]), 0.3
            ename_pos = np.array([2.0, 2.8, 0])
        st = hex_chain(8, rr).move_to(ch_c)
        st_l = two("starch", "ስታርች", C_SUG, 26 if PORTRAIT else 30).next_to(st, UP, buff=0.25)
        self.sfx("whoosh", -12)
        self.play(FadeIn(mo, scale=0.85), FadeIn(mo_l), FadeIn(st), FadeIn(st_l), run_time=min(0.6, c.t(0.08)))
        drops = VGroup(*[tear(0.1).move_to(mo.inner.get_bottom() + np.array([dx, 0.1, 0])) for dx in (-0.3, 0.0, 0.3)])
        drops.set_z_index(5)
        self.play(LaggedStart(*[d.animate(rate_func=rush_into).shift(DOWN * 0.8).set_opacity(0) for d in drops],
                              lag_ratio=0.25), run_time=0.6)
        self.remove(drops)
        # enzyme comes out of the saliva
        c.until(self.at(c, "አሚሌዝ" if tt else "ሳላይቫሪ") - 0.1)
        ens = [chomper(0.2 if PORTRAIT else 0.24, C_AMY).rotate(-PI / 2).move_to(mo.get_center()) for _ in range(3)]
        ename = chip([chomper(0.16, C_AMY), lat("salivary amylase", 26 if PORTRAIT else 30, color=C_AMY, weight=BOLD)],
                     C_AMY).move_to(ename_pos)
        self.sfx("pop", -10)
        self.play(FadeIn(ename, shift=DOWN * 0.2), st_l.animate.set_opacity(0), *[FadeIn(e, scale=0.4) for e in ens],
                  run_time=0.4)
        self.remove(st_l)
        cuts = [1, 3, 5]
        targets = [st[0][k].get_center() + UP * (rr + 0.25) for k in cuts]
        self.play(*[e.animate(path_arc=-0.6).move_to(t) for e, t in zip(ens, targets)], run_time=0.8)
        c.until(self.at(c, "በአፍ" if tt else "ስታርችን"))
        self.play(*[e.animate.shift(DOWN * 0.2) for e in ens], run_time=0.2)
        self.sfx("pop", -8)
        self.play(*[FadeOut(st[0][k]) for k in cuts], *[e.animate.shift(UP * 0.35) for e in ens], run_time=0.25)
        rings = st[1]
        pairs = [VGroup(rings[2 * i], rings[2 * i + 1], st[0][2 * i]) for i in range(4)]
        sp = 0.35 if PORTRAIT else 0.5
        self.play(*[p.animate.shift(RIGHT * sp * (i - 1.5)) for i, p in enumerate(pairs)], run_time=0.5)
        if tt:
            only = chip([hex_chain(2, 0.12), am("starch ብቻ ✓", 26, color=C_GOOD, weight=BOLD)], C_GOOD)
            only.move_to([L["cx"], -0.3, 0])
            self.sfx("ding", -12)
            self.play(FadeIn(only, shift=UP * 0.2), run_time=0.4)
            self.play(Indicate(only, color=C_GOOD, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
            self.wait(max(FPS, c.left(0.5)))
            return
        c.until(self.at(c, "ማልቶዝ"))
        mal = VGroup(*[lat("maltose", 22, color=C_SUG).next_to(p, DOWN, buff=0.2) for p in pairs])
        eq = VGroup(hex_chain(4, 0.13), lat("→", 34, color=INK), VGroup(*[hex_chain(2, 0.13) for _ in range(2)]
                                                                       ).arrange(RIGHT, buff=0.25),
                    am("ማልቶዝ (ስኳር)", 26, color=C_SUG)).arrange(RIGHT, buff=0.3).move_to([2.0, -1.55, 0])
        self.sfx("ding", -12)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in mal], lag_ratio=0.15), run_time=0.6)
        self.play(FadeIn(eq, shift=UP * 0.2), *[e.animate.set_opacity(0.4) for e in ens],
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ in the mouth: only starch
    def beat_mouth(self, c):
        self.clear(c.t(0.05))
        head = VGroup(mouth(0.55), am("በአፍ ውስጥ", 36, weight=BOLD), lat("· in the mouth", 28, color=DIM)
                      ).arrange(RIGHT, buff=0.25).move_to([0, 3.0, 0])
        xs = (-4.4, 0.0, 4.4)
        y = 0.6
        st = hex_chain(6, 0.22).move_to([xs[0], y, 0])
        pr = bead_chain(6, 0.2).move_to([xs[1], y, 0])
        ft = fat_drop(0.55).move_to([xs[2], y, 0])
        labs = VGroup(two("starch", "ስታርች", C_SUG, 30), two("protein", "ፕሮቲን", C_PROT, 30), two("fat", "ስብ", C_FAT, 30))
        for lb, x in zip(labs, xs):
            lb.move_to([x, 2.1, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(st), FadeIn(pr), FadeIn(ft), FadeIn(labs), run_time=c.t(0.08))
        # starch: cut
        c.until(self.at(c, "የስታርች") - 0.1)
        e = chomper(0.26, C_AMY).rotate(-PI / 2).move_to([xs[0], y + 0.8, 0])
        self.play(FadeIn(e, scale=0.5), run_time=0.2)
        for k in (1, 3):
            self.play(e.animate.move_to(st[0][k].get_center() + UP * 0.2), run_time=0.18)
            self.play(FadeOut(st[0][k]), run_time=0.1)
        r = st[1]
        self.play(VGroup(r[0], r[1], st[0][0]).animate.shift(LEFT * 0.3), VGroup(r[4], r[5], st[0][4]).animate.shift(RIGHT * 0.3),
                  FadeOut(e, shift=UP * 0.3), run_time=0.3)
        self.remove(e)
        ok = VGroup(check_mark(r=0.22), am("ይፈጫል", 26, color=C_GOOD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        ok.move_to([xs[0], -0.7, 0])
        self.sfx("ding", -12)
        self.play(FadeIn(ok, scale=0.6), run_time=0.3)
        # protein and fat: the chomper bounces off
        c.until(self.at(c, "ፕሮቲንና") - 0.1)
        bads = VGroup()
        for x, tgt, where in ((xs[1], pr, "ጨጓራ ውስጥ ይጀምራል"), (xs[2], ft, "ትንሹ አንጀት ውስጥ")):
            e2 = chomper(0.26, C_AMY).rotate(-PI / 2).move_to([x - 0.5, y + 0.85, 0])
            self.play(FadeIn(e2, scale=0.5), run_time=0.15)
            self.play(e2.animate.move_to(tgt.get_top() + UP * 0.22), run_time=0.22)
            self.play(e2.animate(rate_func=there_and_back).shift(UP * 0.35 + RIGHT * 0.2), Wiggle(tgt, scale_value=1.04),
                      run_time=0.4)
            bad = VGroup(VGroup(x_mark(r=0.22), am("አይፈጭም", 26, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.15),
                         am(where, 22, color=DIM)).arrange(DOWN, buff=0.15).move_to([x, -0.95, 0])
            self.sfx("pop", -10)
            self.play(FadeIn(bad, scale=0.6), FadeOut(e2, shift=UP * 0.3), run_time=0.3)
            self.remove(e2)
            bads.add(bad)
        self.play(Circumscribe(VGroup(st, ok), color=C_SUG), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ the four foods (columns A–D)
    XS = (-4.8, -1.6, 1.6, 4.8)

    def beat_food(self, c):
        self.clear(c.t(0.05))
        foods = [(potato(1.1), "potato", "ድንች"), (meat(1.1), "meat", "ስጋ"), (fish(1.2), "fish", "አሳ"),
                 (bread(1.1), "bread", "ዳቦ")]
        cols = VGroup()
        for i, ((ic, en, amh), x) in enumerate(zip(foods, self.XS)):
            box = RoundedRectangle(corner_radius=0.2, width=2.8, height=2.3, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1).move_to([x, 1.75, 0])
            letter = self.badge("ABCD"[i], color=C_ACCENT, size=22).move_to(box.get_corner(UL) + np.array([0.3, -0.28, 0]))
            ic.move_to([x, 2.0, 0])
            nm = two(en, amh, INK, 28).move_to([x, 1.0, 0])
            cols.add(VGroup(box, letter, ic, nm))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(cg, shift=UP * 0.2) for cg in cols], lag_ratio=0.15), run_time=min(1.0, c.t(0.12)))
        inside = []
        for i, x in enumerate(self.XS):
            if i in (0, 3):
                m = VGroup(hex_chain(4, 0.17), lat("starch", 26, color=C_SUG, weight=BOLD)).arrange(DOWN, buff=0.15)
            else:
                m = VGroup(bead_chain(4, 0.15), lat("protein", 26, color=C_PROT, weight=BOLD)).arrange(DOWN, buff=0.15)
            inside.append(m.move_to([x, -0.45, 0]))
        c.until(self.at(c, "ድንችና") - 0.1)
        self.sfx("pop", -10)
        self.play(*[FadeIn(inside[i], shift=UP * 0.3) for i in (0, 3)],
                  *[cols[i][0].animate.set_stroke(C_SUG, width=5) for i in (0, 3)], run_time=0.5)
        oks = VGroup(*[check_mark(r=0.2).move_to(cols[i][0].get_corner(UR) + np.array([-0.3, -0.28, 0])) for i in (0, 3)])
        self.play(*[FadeIn(m, scale=0.5) for m in oks], run_time=0.25)
        c.until(self.at(c, "ስጋና") - 0.1)
        self.sfx("pop", -10)
        self.play(*[FadeIn(inside[i], shift=UP * 0.3) for i in (1, 2)],
                  *[cols[i][0].animate.set_stroke(C_PROT, width=5) for i in (1, 2)], run_time=0.5)
        bads = VGroup(*[x_mark(r=0.2).move_to(cols[i][0].get_corner(UR) + np.array([-0.3, -0.28, 0])) for i in (1, 2)])
        self.play(*[FadeIn(m, scale=0.5) for m in bads], run_time=0.25)
        self.play(*[VGroup(cols[i], inside[i]).animate.set_opacity(0.45) for i in (1, 2)],
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.food = Lab()
        self.food.cols, self.food.inside, self.food.marks = cols, inside, VGroup(oks, bads)
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ testing solutions under each food
    def beat_reagents(self, c):
        F = self.food
        self.drop(*F.inside, F.marks, rt=c.t(0.04))
        self.play(*[cg.animate.set_opacity(1).scale(0.62).move_to([x, 2.85, 0]) for cg, x in zip(F.cols, self.XS)],
                  *[cg[0].animate.set_stroke(DIM, width=2) for cg in F.cols], run_time=c.t(0.08))
        reag = [(C_IOD, "iodine", "አዮዲን"), (C_BEN, "Benedict's", "ቤኔዲክትስ"), (C_NAOH, "NaOH", "ሶዲየም ሃይድሮክሳይድ"),
                (C_CUSO, "CuSO₄", "ኮፐር ሰልፌት")]
        bots = VGroup()
        for (col, en, amh), x in zip(reag, self.XS):
            b = (dropper(col, 0.8) if en == "iodine" else bottle(col, 0.8)).move_to([x, 1.05, 0])
            nm = two(en, amh, col if en != "NaOH" else INK, 26).next_to(b, DOWN, buff=0.18)
            bots.add(VGroup(b, nm))
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in bots], lag_ratio=0.12), run_time=c.t(0.14))
        res = []
        for col, en, word in ((LIQ_BB, "starch", lat("blue-black", 24, color=C_BB, weight=BOLD)),
                              (C_BRICK, "sugar", lat("brick-red", 24, color="#FB923C", weight=BOLD))):
            res.append(VGroup(VGroup(lat("→", 32, color=INK), lat(en, 32, color=C_SUG, weight=BOLD)).arrange(RIGHT, buff=0.15),
                              VGroup(swatch(col), word).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12))
        res[0].move_to([self.XS[0], -1.0, 0])
        res[1].move_to([self.XS[1], -1.0, 0])
        for r in res:
            fit(r, 3.0)
        c.until(self.at(c, "አዮዲን") - 0.05)
        self.sfx("pop", -10)
        self.play(FadeIn(res[0], shift=UP * 0.2), Indicate(bots[0], color=C_IOD, scale_factor=1.05), run_time=0.5)
        c.until(self.at(c, "ቤኔዲክትስ") - 0.05)
        self.sfx("pop", -10)
        self.play(FadeIn(res[1], shift=UP * 0.2), Indicate(bots[1], color=C_BEN, scale_factor=1.05),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        F.bots, F.res = bots, res
        self.wait(max(FPS, c.left(0.5)))

    def beat_biuret(self, c):
        F = self.food
        x0, x1 = self.XS[2], self.XS[3]
        y = -0.85
        br = VGroup(Line([x0, y + 0.25, 0], [x0, y, 0]), Line([x0, y, 0], [x1, y, 0]), Line([x1, y, 0], [x1, y + 0.25, 0]),
                    Line([(x0 + x1) / 2, y, 0], [(x0 + x1) / 2, y - 0.25, 0])).set_stroke(C_BIU, 5)
        lbl = VGroup(lat("NaOH + CuSO₄ = Biuret", 28, color=C_BIU, weight=BOLD), lat("→", 30, color=INK),
                     lat("protein", 28, color=C_PROT, weight=BOLD), swatch("#7C3AED")).arrange(RIGHT, buff=0.18)
        fit(lbl, 6.2)
        lbl.move_to([(x0 + x1) / 2, y - 0.6, 0])
        c.until(self.at(c, "ሶዲየም") - 0.05)
        self.play(Indicate(F.bots[2], color=C_BIU, scale_factor=1.05), run_time=0.4)
        c.until(self.at(c, "ኮፐር") - 0.05)
        self.play(Indicate(F.bots[3], color=C_BIU, scale_factor=1.05), run_time=0.4)
        c.until(self.at(c, "ፕሮቲንን") - 0.25)
        self.sfx("pop", -10)
        self.play(Create(br), FadeIn(lbl, shift=UP * 0.2), run_time=0.6)
        c.until(self.at(c, "ሲና ዲ"))
        halves = VGroup(*[chip([lat(L_, 24, color=C_ACCENT, weight=BOLD), am("½ ብቻ", 24, color=C_BAD, weight=BOLD)], C_BAD)
                          for L_ in ("C", "D")])
        for h, i in zip(halves, (2, 3)):
            h.move_to([self.XS[i] + 0.35 + h.width / 2, 1.1, 0])
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(h, scale=0.6) for h in halves], lag_ratio=0.3),
                  *[F.cols[i][0].animate.set_stroke(C_BAD, width=4) for i in (2, 3)], run_time=0.6)
        self.play(Wiggle(halves, scale_value=1.08), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ the experiment
    def build_lab(self):
        S = Lab()
        if PORTRAIT:
            x1, x2, y, h, w, sz = -2.0, 1.4, 1.05, 2.9, 0.85, 22
        else:
            x1, x2, y, h, w, sz = -4.6, -0.6, -0.1, 2.9, 0.95, 26
        S.t1 = TestTube(w, h, 0.5).move_to([x1, y, 0])
        S.t2 = TestTube(w, h, 0.5).move_to([x2, y, 0])
        S.l1 = VGroup(lat("potato + water", sz, color=INK, weight=BOLD), am("ምራቅ የለም (control)", sz - 4, color=DIM)
                      ).arrange(DOWN, buff=0.06).next_to(S.t1, UP, buff=0.3)
        S.l2 = VGroup(lat("chewed potato + saliva", sz, color=C_AMY, weight=BOLD), am("የታኘከ ድንች + ምራቅ", sz - 4, color=DIM)
                      ).arrange(DOWN, buff=0.06).next_to(S.t2, UP, buff=0.3)
        if PORTRAIT:
            if S.l2.get_right()[0] > 2.85:
                S.l2.shift(LEFT * (S.l2.get_right()[0] - 2.85))
            if S.l1.get_left()[0] < -3.45:
                S.l1.shift(RIGHT * (-3.45 - S.l1.get_left()[0]))
        S.l1.align_to(S.l2, UP)
        # potato bits in both tubes; starch chains in both
        S.ch1 = VGroup(*[hex_chain(4, 0.08).move_to(S.t1.inside(fx, fy)) for fx, fy in ((-0.2, 0.2), (0.15, 0.55), (-0.1, 0.85))])
        S.ch2 = VGroup(*[hex_chain(4, 0.08).move_to(S.t2.inside(fx, fy)) for fx, fy in ((-0.2, 0.2), (0.15, 0.55), (-0.1, 0.85))])
        for g in (S.ch1, S.ch2):
            g.set_z_index(3)
        return S

    def beat_lab(self, c):
        self.clear(c.t(0.05))
        S = self.build_lab()
        self.lab = S
        self.sfx("whoosh", -12)
        self.play(FadeIn(S.t1), FadeIn(S.t2), FadeIn(S.l1), FadeIn(S.l2), FadeIn(S.ch1), FadeIn(S.ch2), run_time=c.t(0.1))
        # timer + live starch readout
        S.tmin, S.pct = ValueTracker(0), ValueTracker(100)
        tf = timer_face(0.6).move_to([4.1, 1.6, 0])
        arc = always_redraw(lambda: Arc(radius=0.48, start_angle=PI / 2, angle=-TAU * max(1e-3, S.tmin.get_value()) / 5,
                                        stroke_color=C_AMY, stroke_width=10).move_arc_center_to(tf[0].get_center()))
        t_ro = self.readout("", S.tmin, "min", decimals=0, color=INK, size=32).next_to(tf, RIGHT, buff=0.35)
        p_lab = VGroup(lat("starch", 28, color=C_SUG, weight=BOLD), am("በቱቦ 2", 22, color=DIM)).arrange(DOWN, buff=0.05)
        p_ro = self.readout("", S.pct, "%", decimals=0, color=C_SUG, size=44)
        prow = VGroup(p_lab, p_ro).arrange(RIGHT, buff=0.35).move_to([4.3, -0.2, 0])
        bw = 2.8
        track = RoundedRectangle(corner_radius=0.1, width=bw, height=0.22, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PANEL, fill_opacity=1).move_to([4.3, -0.95, 0])
        x0 = track.get_left()[0]

        def mk():
            ww = max(0.05, bw * S.pct.get_value() / 100)
            return RoundedRectangle(corner_radius=0.08, width=ww, height=0.16, fill_color=C_SUG, fill_opacity=1,
                                    stroke_width=0).move_to([x0 + ww / 2, -0.95, 0]).set_z_index(2)
        bar = always_redraw(mk)
        num2 = am("2", 26, color=DIM)
        num1 = am("1", 26, color=DIM)
        num1.next_to(S.t1, DOWN, buff=0.15)
        num2.next_to(S.t2, DOWN, buff=0.15)
        c.until(self.at(c, "የታኘከ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(tf), FadeIn(t_ro), FadeIn(prow), FadeIn(track), FadeIn(num1), FadeIn(num2), run_time=0.4)
        self.add(arc, bar)
        # chompers in tube 2 cut every chain while the clock runs to 5 min
        ens = VGroup(*[chomper(0.11, C_AMY).move_to(ch.get_left() + LEFT * 0.12) for ch in S.ch2]).set_z_index(4)
        self.play(FadeIn(ens, scale=0.4), S.t2[1].animate.set_stroke(C_AMY), run_time=0.3)
        c.until(self.at(c, "ለጥቂት") - 0.2)
        rt = max(1.0, c.left(0.75))
        cut = [ch[0][k] for ch in S.ch2 for k in (0, 2)]
        moves = []
        for ch in S.ch2:
            r = ch[1]
            moves += [VGroup(r[0], r[1], ch[0][0]).animate.shift(LEFT * 0.05 + DOWN * 0.04),
                      VGroup(r[2], r[3], ch[0][2]).animate.shift(RIGHT * 0.05 + UP * 0.04)]
        self.play(S.tmin.animate.set_value(5), S.pct.animate.set_value(5),
                  Succession(*[AnimationGroup(*[e.animate.shift(RIGHT * 0.12) for e in ens], run_time=rt * 0.15),
                               AnimationGroup(*[FadeOut(b) for b in cut], *moves, run_time=rt * 0.25),
                               AnimationGroup(*[e.animate.shift(RIGHT * 0.25).set_opacity(0.4) for e in ens],
                                              run_time=rt * 0.6)]),
                  run_time=rt, rate_func=linear)
        S.panel = VGroup(tf, t_ro, prow, track)
        S.live = VGroup(arc, bar)
        S.ens, S.nums = ens, VGroup(num1, num2)
        self.wait(max(FPS, c.left(0.5)))

    def drip(self, tube, label):
        """iodine dropper over `tube` (its label dims meanwhile): three drops fall into the liquid. Returns the dropper."""
        d = dropper(C_IOD, 0.75 if PORTRAIT else 0.85)
        d.move_to(tube.get_top() + UP * 0.75).set_z_index(8)
        self.play(FadeIn(d, shift=DOWN * 0.3), label.animate.set_opacity(0.12), run_time=0.3)
        for _ in range(3):
            dr = Dot(dropper_tip(d), radius=0.06, color=C_IOD).set_z_index(6)
            self.add(dr)
            self.play(dr.animate(rate_func=rush_into).move_to(tube.surface + DOWN * 0.05), run_time=0.22)
            self.remove(dr)
        return d

    def beat_control(self, c, tt=False):
        S = self.lab
        if not tt:
            self.drop(S.panel, S.live, S.ens, rt=c.t(0.04))
        c.until(self.at(c, "አዮዲን" if not tt else "በአዮዲን") - 0.6)
        d = self.drip(S.t1, S.l1)
        self.sfx("pop", -10)
        self.play(S.t1.liquid.animate.set_fill(LIQ_BB, opacity=1), S.ch1.animate.set_opacity(0.0), run_time=0.7)
        self.remove(S.ch1)
        sz = 22 if PORTRAIT else 26
        res = VGroup(swatch(LIQ_BB), VGroup(lat("blue-black", sz, color=C_BB, weight=BOLD),
                                             am("ስታርች አለ", sz - 2, color=INK)).arrange(DOWN, buff=0.05)
                     ).arrange(RIGHT, buff=0.2).next_to(S.nums[0], DOWN, buff=0.2)
        if PORTRAIT and res.get_left()[0] < -3.45:
            res.shift(RIGHT * (-3.45 - res.get_left()[0]))
        self.play(FadeIn(res, shift=UP * 0.2), FadeOut(d), S.l1.animate.set_opacity(1), run_time=0.4)
        self.remove(d)
        S.res1 = res
        if not tt:
            self.play(Indicate(S.t1, color=C_BB, scale_factor=1.03), run_time=max(0.3, min(0.8, c.left(0.6))))
            self.wait(max(FPS, c.left(0.5)))

    def beat_result(self, c, tt=False):
        S = self.lab
        c.until(self.at(c, "ድንች ግን" if not tt else "የታኘከው") - 0.6)
        d = self.drip(S.t2, S.l2)
        self.sfx("pop", -10)
        self.play(S.t2.liquid.animate.set_fill(LIQ_IOD, opacity=0.95), run_time=0.6)
        sz = 22 if PORTRAIT else 26
        res = VGroup(swatch(LIQ_IOD), VGroup(lat("brown", sz, color=C_IOD, weight=BOLD),
                                              am("ስታርች የለም", sz - 2, color=INK)).arrange(DOWN, buff=0.05)
                     ).arrange(RIGHT, buff=0.2).next_to(S.nums[1], DOWN, buff=0.2)
        if PORTRAIT and res.get_right()[0] > 2.85:
            res.shift(LEFT * (res.get_right()[0] - 2.85))
        self.play(FadeIn(res, shift=UP * 0.2), FadeOut(d), S.l2.animate.set_opacity(1), run_time=0.4)
        self.remove(d)
        c.until(self.at(c, "ተፈጭቷል") - 0.1)
        badge = chip([check_mark(r=0.2), VGroup(lat("starch digested", 26 if PORTRAIT else 30, color=C_GOOD, weight=BOLD),
                                                am("= positive result", 22 if PORTRAIT else 26, color=C_GOOD)
                                                ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)], C_GOOD)
        if PORTRAIT:
            badge.move_to([L["cx"], -1.95, 0])
        else:
            badge.move_to([4.0, 0.6, 0])
        self.sfx("ding", -8)
        self.play(FadeIn(badge, scale=0.8), Circumscribe(S.t2, color=C_GOOD), run_time=0.6)
        if c.left() > 0.5:
            self.play(Indicate(badge, color=C_GOOD, scale_factor=1.05), run_time=min(0.8, c.left(0.6)))
        self.wait(max(FPS, c.left(0.5)))

    def beat_tt_lab(self, c):
        """TikTok: both tubes, saliva already worked (chains cut); iodine in each."""
        self.clear(c.t(0.05))
        S = self.build_lab()
        self.lab = S
        num1 = am("1", 24, color=DIM).next_to(S.t1, DOWN, buff=0.12)
        num2 = am("2", 24, color=DIM).next_to(S.t2, DOWN, buff=0.12)
        S.nums = VGroup(num1, num2)
        for ch in S.ch2:   # saliva has already cut these into maltose pairs
            ch[0][1].set_opacity(0)
            VGroup(ch[1][0], ch[1][1], ch[0][0]).shift(LEFT * 0.05)
            VGroup(ch[1][2], ch[1][3], ch[0][2]).shift(RIGHT * 0.05)
        S.t2[1].set_stroke(C_AMY)
        self.sfx("whoosh", -12)
        self.play(FadeIn(S.t1), FadeIn(S.t2), FadeIn(S.l1), FadeIn(S.l2), FadeIn(S.ch1), FadeIn(S.ch2), FadeIn(S.nums),
                  run_time=0.5)
        self.beat_control(c, tt=True)
        self.beat_result(c, tt=True)

    # ------------------------------------------------------------------ tip
    def beat_tip(self, c):
        s = L["body"] - 4
        r1 = VGroup(mouth(0.32), am("አፍ →", s - 2, color=INK), hex_chain(3, 0.13), lat("starch ብቻ", s, color=C_SUG, weight=BOLD),
                    lat("(salivary amylase)", s - 8, color=C_AMY)).arrange(RIGHT, buff=0.22)
        r2 = VGroup(dropper(C_IOD, 0.45), lat("iodine → starch", s, color=C_IOD, weight=BOLD), swatch(LIQ_BB),
                    lat("blue-black", s - 8, color=C_BB)).arrange(RIGHT, buff=0.22)
        r3 = VGroup(bottle(C_BEN, 0.4), lat("Benedict's → sugar", s, color=C_BEN, weight=BOLD), swatch(C_BRICK),
                    am("brick-red (ሙቀት)", s - 8, color=DIM)).arrange(RIGHT, buff=0.22)
        g = self.card("የፈተና ምክር", [r1, r2, r3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "በአፍ"))
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ስታርችን በአዮዲን"))
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ስኳርን"))
        self.sfx("pop", -12)
        self.play(FadeIn(r3, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(r2[1], color=C_IOD), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [meat(0.3), am("meat → protein (starch የለም)", s, color=C_PROT, weight=BOLD)],
            "C": [fish(0.3), am("fish → protein · NaOH ብቻ", s, color=C_PROT, weight=BOLD)],
            "D": [bottle(C_CUSO, 0.26), am("CuSO₄ ብቻውን sugar አይለይም", s, color=C_BIU, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("mouth", "positive result"))
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("saliva") as c:
            self.beat_saliva(c)
        with self.cue("mouth") as c:
            self.beat_mouth(c)
        with self.cue("food") as c:
            self.beat_food(c)
        with self.cue("reagents") as c:
            self.beat_reagents(c)
        with self.cue("biuret") as c:
            self.beat_biuret(c)
        with self.cue("lab") as c:
            self.beat_lab(c)
        with self.cue("control") as c:
            self.beat_control(c)
        with self.cue("result") as c:
            self.beat_result(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["saliva → starch ን ይፈጫል",
                                "food → potato (starch)",
                                "iodine → brown = ተፈጭቷል"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "የምንተነፍሰው አየር · N₂ O₂ CO₂ %")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("mouth",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.05, corner_radius=0.05) for g in self.q_hl])
            self.play(Create(boxes), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_saliva") as c:
            self.beat_saliva(c, tt=True)
        with self.cue("tt_lab") as c:
            self.beat_tt_lab(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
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


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
