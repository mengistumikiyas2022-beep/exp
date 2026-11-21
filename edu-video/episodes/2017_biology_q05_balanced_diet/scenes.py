"""2017 E.C. Biology · Question 5 — a man eats only vegetables, beans, banana and orange for a week: which nutrient
is most likely missing from a balanced diet? Answer B, lipids.

What the animation shows:
    * hook: a plate fills with the four foods, a crossed-out drumstick ("no meat"), then two equal question bubbles,
      "protein?" and "lipid?" — the answer is not singled out.
    * the trap: "no meat → no protein" (option C), chip on row C; but what about the beans?
    * the lab: an empty plate beside a four-bar "nutrient meter" (rows in option order: A carbohydrate, B lipid,
      C protein, D minerals & vitamins) and a live "covered n / 4" counter.
        vegetables + orange drop on the plate → green particles fill the minerals/vitamins bar ✓
        banana → yellow particles fill the carbohydrate bar ✓
        beans → pink particles fill the protein bar ✓, and the "no meat = no protein?" thought bubble shatters
        all four foods are on the plate, but the lipid bar is still EMPTY ✗ (3 / 4)
    * why lipids matter: an oil drop and three cards — energy store (battery filling), cell membrane (a phospholipid
      bilayer drawing itself), fat-soluble vitamins A D E K dropping into the oil drop.
    * the fix: a spoon of oil and half an avocado → amber particles fill the lipid bar → 4 / 4, BALANCED stamp.
    * answer B, why A / C / D fail (each food chip), exam tip (oil · butter · nuts · avocado missing → lipid;
      beans = protein), recap.
Bar levels are illustrative (how well each food group covers a nutrient), not measured values.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from food import (C_CARB, C_LIP, C_MIN, C_PRO, NUTRIENTS, avocado, banana, battery, beans, bilayer,  # noqa: E402
                  butter, drumstick, leaf, no_sign, nuts, oil_bottle, oil_drop, orange_fruit, plate,
                  scatter_in_circle, spoon, tomato, vegetables)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [
    (r"[Cc]arbohydrates?|sugar|starch", C_CARB),
    (r"[Ll]ipids?|oil|butter|nuts|avocado|fat", C_LIP),
    (r"[Pp]roteins?", C_PRO),
    (r"[Mm]inerals?|vitamins( A D E K)?", C_MIN),
]

A_, B_, C_, D_ = 0, 1, 2, 3     # meter rows = option order


class Stage:
    """plate + foods + nutrient meter: trackers and mobjects."""
    pass


def stamp(text, col, size=34, sub=None):
    t = lat(text, size, color=col, weight=BOLD)
    if sub:
        t = VGroup(t, am(sub, size * 0.7, color=col, weight=BOLD)).arrange(DOWN, buff=0.08)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.4, height=t.height + 0.26, stroke_color=col,
                           stroke_width=4, fill_color=BG, fill_opacity=0.92)
    return VGroup(box, t.move_to(box)).rotate(6 * DEGREES).set_z_index(25)


def bubble(word, am_word, col, w):
    txt = VGroup(lat(word, 40, color=col, weight=BOLD), am(am_word, 26, color=col)).arrange(DOWN, buff=0.08)
    box = RoundedRectangle(corner_radius=0.22, width=max(w, txt.width + 0.5), height=txt.height + 0.45,
                           stroke_color=col, stroke_width=4, fill_color=C_PANEL, fill_opacity=1)
    return VGroup(box, txt.move_to(box))


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: no meat — protein or lipid?
    def beat_hook(self, c):
        if PORTRAIT:
            pc, r, ty = np.array([L["cx"], 2.2, 0]), 1.95, 4.85
        else:
            pc, r, ty = np.array([-3.2, -0.35, 0]), 2.15, 3.25
        title = am("ምን ይጎድላል?", 50, weight=BOLD).move_to([L["cx"] if PORTRAIT else -3.2, ty, 0])
        pl = plate(r).move_to(pc)
        foods = self.food_set(pc, r)
        meat = drumstick(0.62 if PORTRAIT else 0.75)
        meat.move_to(pc + (np.array([-r - 0.05, r + 0.1, 0]) if PORTRAIT else np.array([-r - 0.55, r - 0.2, 0])))
        if PORTRAIT:
            meat.move_to([L["cx"] + r + 0.55, pc[1] + r - 0.1, 0])
        ns = no_sign(meat)
        if PORTRAIT:
            b1 = bubble("protein?", "ፕሮቲን", C_PRO, 2.7).move_to([L["cx"] - 1.6, -1.05, 0])
            b2 = bubble("lipid?", "ስብና ዘይት", C_LIP, 2.7).move_to([L["cx"] + 1.6, -1.05, 0])
            orr = am("ወይስ", 30, color=DIM).move_to([L["cx"], -1.05, 0])
            VGroup(b1, orr, b2).arrange(RIGHT, buff=0.18).move_to([L["cx"], -0.9, 0])
        else:
            b1 = bubble("protein?", "ፕሮቲን", C_PRO, 3.6).move_to([3.6, 1.25, 0])
            b2 = bubble("lipid?", "ስብና ዘይት", C_LIP, 3.6).move_to([3.6, -1.45, 0])
            orr = am("ወይስ", 32, color=DIM).move_to([3.6, -0.1, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(pl, scale=0.85), FadeIn(title, shift=DOWN * 0.2), run_time=0.35)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.6, scale=1.2) for f in foods], lag_ratio=0.3), run_time=0.9)
        self.sfx("pop", -10)
        self.play(FadeIn(meat, scale=0.6), run_time=0.3)
        self.play(Create(ns), run_time=0.35)
        c.until(self.at(c, "ፕሮቲን"))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ሊፒድ"))
        self.sfx("pop", -10)
        self.play(FadeIn(orr), FadeIn(b2, shift=UP * 0.2), run_time=0.35)
        self.play(Wiggle(b1, scale_value=1.08), Wiggle(b2, scale_value=1.08), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ foods on a plate
    def food_set(self, pc, r):
        """[vegetables, orange, beans, banana] placed on a plate of radius r centred at pc."""
        k = r / 2.2
        veg = vegetables(1.08 * k).move_to(pc + np.array([-0.85, 0.72, 0]) * k)
        org = orange_fruit(0.58 * k).move_to(pc + np.array([0.9, 0.75, 0]) * k)
        bns = beans(1.15 * k).move_to(pc + np.array([-0.78, -0.8, 0]) * k)
        ban = banana(0.82 * k).move_to(pc + np.array([0.8, -0.7, 0]) * k)
        return [veg, org, bns, ban]

    # ------------------------------------------------------------------ question card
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
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        C = self.opts[C_]
        self.play(C[0].animate.set_stroke(C_BAD, width=5),
                  *[self.opts[j].animate.set_opacity(0.4) for j in (A_, B_, D_)], run_time=c.t(0.08))
        c.until(self.at(c, "ስጋ"))
        s = 22 if PORTRAIT else 26
        m = drumstick(0.32)
        icon = VGroup(m, no_sign(m, w=4))
        chip = self.row_chip(C_, [icon, am("ስጋ የለም → protein የለም?", s, color=INK)], color=C_BAD)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ባቄላስ"))
        chip2 = self.row_chip(C_, [beans(0.42), am("ግን ባቄላስ?", s, color=C_PRO, weight=BOLD)], color=C_PRO)
        und = VGroup()
        for line in self.q_stem:
            g = find_word(line, "beans")
            if g is not None:
                und.add(Underline(g, color=C_PRO, stroke_width=5, buff=0.04))
        self.sfx("pop", -10)
        self.play(Transform(chip, chip2), Create(und), run_time=0.5)
        self.play(Indicate(chip, color=C_PRO, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the lab: plate + nutrient meter
    def build_stage(self):
        S = Stage()
        if PORTRAIT:
            S.pc, S.r = np.array([L["cx"], 3.55, 0]), 1.5
            x0, x1, rows_y, lsz, bh = -3.35, 2.85, [0.72, -0.13, -0.98, -1.83], 30, 0.32
            S.count_pos = np.array([L["cx"], 1.5, 0])
            S.bubble_pos = np.array([L["cx"], 5.05, 0])
        else:
            S.pc, S.r = np.array([-3.75, -0.05, 0]), 2.25
            x0, x1, rows_y, lsz, bh = 0.35, 6.45, [2.05, 0.85, -0.35, -1.55], 30, 0.36
            S.count_pos = np.array([3.4, 3.35, 0])
            S.bubble_pos = np.array([-3.75, 3.1, 0])
        S.x0, S.W, S.bh = x0, x1 - x0 - 0.6, bh
        S.plate = plate(S.r).move_to(S.pc)
        S.foods = self.food_set(S.pc, S.r)
        S.tr, S.labels, S.tracks, S.fills, S.bar_y, S.marks, S.status = [], [], [], [], [], [None] * 4, []
        for i, ((let, name, amn, col), y) in enumerate(zip(NUTRIENTS, rows_y)):
            tag = self.badge(let, color=col, size=lsz - 8)
            lab = VGroup(tag, lat(name, lsz, color=col, weight=BOLD), am(amn, lsz - 6, color=DIM)
                         ).arrange(RIGHT, buff=0.18)
            lab.move_to([x0 + lab.width / 2, y, 0])
            by = y - (0.42 if not PORTRAIT else 0.36)
            track = RoundedRectangle(corner_radius=bh / 2, width=S.W, height=bh, stroke_color=DIM, stroke_width=2.5,
                                     fill_color=C_PANEL, fill_opacity=1).move_to([x0 + S.W / 2, by, 0])
            tr = ValueTracker(0.0)

            def mk(tr=tr, col=col, by=by):
                w = S.W * tr.get_value()
                if w < 0.02:
                    return VGroup()
                return RoundedRectangle(corner_radius=min(S.bh / 2, w / 2), width=w, height=S.bh * 0.78,
                                        fill_color=col, fill_opacity=1, stroke_width=0
                                        ).move_to([S.x0 + w / 2, by, 0]).set_z_index(2)
            S.tr.append(tr)
            S.labels.append(lab)
            S.tracks.append(track)
            S.fills.append(always_redraw(mk))
            S.bar_y.append(by)
            S.status.append(np.array([x0 + S.W + 0.33, by, 0]))
        S.count = ValueTracker(0)
        S.counter = VGroup(am("ተሟልቷል", lsz + 2, color=INK, weight=BOLD),
                           self.readout("", S.count, "/ 4", decimals=0, color=INK, size=lsz + 16)
                           ).arrange(RIGHT, buff=0.2).move_to(S.count_pos)
        self.stage = S
        return S

    def show_stage(self, rt):
        S = self.stage
        self.sfx("whoosh", -12)
        self.play(FadeIn(S.plate, scale=0.9), *[FadeIn(t) for t in S.tracks],
                  LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in S.labels], lag_ratio=0.15),
                  FadeIn(S.counter), run_time=rt)
        self.add(*S.fills)

    def stage_mobs(self):
        S = self.stage
        return [S.plate, *S.tracks, *S.labels, S.counter, *[m for m in S.marks if m is not None]]

    def drop_food(self, i, rt=0.45):
        f = self.stage.foods[i]
        self.sfx("pop", -10)
        self.play(FadeIn(f, shift=DOWN * 1.0, scale=1.3), run_time=rt, rate_func=rush_from)

    def emit(self, src, row, to, rt, n=10, seed=1, extra=()):
        """coloured nutrient particles fly from food mobject `src` to bar `row`, which fills to level `to`."""
        S = self.stage
        col = NUTRIENTS[row][3]
        pts = scatter_in_circle(src.get_center(), min(0.45, src.width / 2), n, seed)
        rng = np.random.default_rng(seed + 50)
        dots = [Dot(p, radius=0.07 if not PORTRAIT else 0.06, color=col).set_z_index(15) for p in pts]
        ends = [np.array([S.x0 + S.W * to * rng.uniform(0.55, 0.98), S.bar_y[row] + rng.uniform(-0.08, 0.08), 0])
                for _ in pts]
        self.add(*dots)
        self.play(LaggedStart(*[d.animate(path_arc=-0.9).move_to(e).scale(0.6) for d, e in zip(dots, ends)],
                              lag_ratio=0.06),
                  S.tr[row].animate.set_value(to), *extra, run_time=rt)
        self.remove(*dots)

    def tick(self, row, ok=True, rt=0.35):
        S = self.stage
        old = S.marks[row]
        m = (check_mark(r=0.2) if ok else x_mark(r=0.2)).move_to(S.status[row]).set_z_index(10)
        anims = [FadeIn(m, scale=0.4)]
        if old is not None:
            anims.append(FadeOut(old))
        if ok:
            anims.append(S.count.animate.set_value(S.count.get_value() + 1))
            anims.append(Flash(m, color=C_GOOD, line_length=0.18, num_lines=10, flash_radius=0.3))
        self.sfx("ding" if ok else "pop", -12)
        self.play(*anims, run_time=rt)
        if old is not None:
            self.remove(old)
        S.marks[row] = m
        return m

    def beat_lab(self, c):
        self.clear(c.t(0.06))
        self.build_stage()
        self.show_stage(c.t(0.25))
        S = self.stage
        self.play(LaggedStart(*[Indicate(l[1], color=NUTRIENTS[i][3], scale_factor=1.12) for i, l in enumerate(S.labels)],
                              lag_ratio=0.25), run_time=max(0.4, min(1.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_veg(self, c):
        S = self.stage
        veg, org = S.foods[0], S.foods[1]
        c.until(self.at(c, "አትክልት"))
        self.drop_food(0)
        c.until(self.at(c, "ብርቱካን"))
        self.drop_food(1)
        c.until(self.at(c, "ሚኒራልና"))
        self.emit(VGroup(veg, org), D_, 0.9, max(0.8, min(1.4, c.left(0.5))), n=12, seed=3)
        self.tick(D_)
        self.emit(org, A_, 0.18, 0.5, n=3, seed=4)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_banana(self, c):
        S = self.stage
        ban = S.foods[3]
        self.drop_food(3, rt=min(0.5, c.t(0.08)))
        c.until(self.at(c, "በስኳርና"))
        tags = VGroup(lat("sugar", 26 if not PORTRAIT else 22, color=C_CARB, weight=BOLD),
                      lat("starch", 26 if not PORTRAIT else 22, color=C_CARB, weight=BOLD)).arrange(DOWN, buff=0.08)
        tags = VGroup(BackgroundRectangle(tags, color=BG, fill_opacity=0.85, buff=0.08), tags).set_z_index(12)
        tags.next_to(ban, RIGHT, buff=0.15) if not PORTRAIT else tags.next_to(ban, DOWN, buff=0.05)
        self.sfx("pop", -12)
        self.play(FadeIn(tags, shift=UP * 0.15), Indicate(ban, scale_factor=1.12, color=C_CARB), run_time=0.5)
        c.until(self.at(c, "ካርቦሃይድሬት"))
        self.emit(ban, A_, 0.88, 1.1, n=12, seed=5)
        self.tick(A_)
        c.until(self.at(c, "ጉልበት"))
        bat = lat("energy", 22, color=BG, weight=BOLD).move_to([S.x0 + S.W * 0.44, S.bar_y[A_], 0]).set_z_index(10)
        self.play(FadeIn(bat, scale=0.5), FadeOut(tags), run_time=0.4)
        self.remove(tags)
        self.carb_bat = bat
        self.play(Indicate(S.fills[A_], color=WHITE, scale_factor=1.04), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_beans(self, c):
        S = self.stage
        bns = S.foods[2]
        self.drop_food(2, rt=min(0.45, c.t(0.07)))
        m = drumstick(0.36)
        th = VGroup(VGroup(m, no_sign(m, w=4)), am("ስጋ የለም = protein የለም?", 26 if not PORTRAIT else 22, color=INK)
                    ).arrange(RIGHT, buff=0.2)
        box = RoundedRectangle(corner_radius=0.25, width=th.width + 0.5, height=th.height + 0.25, stroke_color=C_BAD,
                               stroke_width=3, fill_color=C_PANEL, fill_opacity=1)
        thought = VGroup(box, th.move_to(box)).move_to(S.bubble_pos).set_z_index(12)
        if thought.width > L["max_w"]:
            thought.scale_to_fit_width(L["max_w"])
        self.sfx("pop", -12)
        self.play(FadeIn(thought, shift=DOWN * 0.15), run_time=0.4)
        c.until(self.at(c, "በፕሮቲን"))
        self.emit(bns, C_, 0.82, max(0.8, min(1.3, c.left(0.5))), n=14, seed=7)
        self.tick(C_)
        c.until(self.at(c, "ስጋ ባይኖርም"))
        cross = Cross(thought, stroke_color=C_BAD, stroke_width=8).set_z_index(13)
        self.sfx("pop", -6)
        self.play(Create(cross), run_time=0.3)
        self.play(VGroup(thought, cross).animate.shift(DOWN * 0.6).rotate(0.25).set_opacity(0), run_time=0.45)
        self.remove(thought, cross)
        c.until(self.at(c, "ፕሮቲን አለ"))
        self.play(Indicate(S.labels[C_], color=C_PRO, scale_factor=1.15), Indicate(bns, color=C_PRO, scale_factor=1.15),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_empty(self, c):
        S = self.stage
        self.play(LaggedStart(*[f.animate(rate_func=there_and_back).scale(1.15) for f in S.foods], lag_ratio=0.2),
                  run_time=min(1.2, c.t(0.25)))
        c.until(self.at(c, "የሊፒድ"))
        tk = S.tracks[B_]
        self.play(tk.animate.set_stroke(C_BAD, width=5), Indicate(S.labels[B_], color=C_LIP, scale_factor=1.15),
                  run_time=0.5)
        c.until(self.at(c, "ባዶ"))
        emp = am("ባዶ!", 30 if not PORTRAIT else 26, color=C_BAD, weight=BOLD).move_to(tk).set_z_index(12)
        self.tick(B_, ok=False)
        self.play(FadeIn(emp, scale=1.6), Wiggle(tk, scale_value=1.04), Indicate(S.counter, color=C_BAD),
                  run_time=max(0.3, min(0.9, c.left(0.6))))
        self.empty_lab = emp
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ why lipids matter (YouTube)
    def beat_lipids(self, c):
        S = self.stage
        self.stash = self.stage_mobs() + list(S.foods) + [self.carb_bat, self.empty_lab] + list(S.fills)
        self.clear(c.t(0.05))
        dc = np.array([-4.6, 0.35, 0])
        drop = oil_drop(1.0).move_to(dc)
        name = VGroup(lat("LIPID", 46, color=C_LIP, weight=BOLD), am("ስብና ዘይት", 30, color=C_LIP)
                      ).arrange(DOWN, buff=0.1).next_to(drop, DOWN, buff=0.35)
        srcs = VGroup(oil_bottle(0.55), butter(0.6), nuts(0.85), avocado(0.5)).arrange(RIGHT, buff=0.25)
        srcs.next_to(drop, UP, buff=0.35)
        self.sfx("whoosh", -12)
        self.play(FadeIn(drop, scale=0.5), FadeIn(name, shift=UP * 0.2), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.3) for s in srcs], lag_ratio=0.2), run_time=0.7)
        cw, chh, cx = 8.4, 1.6, 2.35
        ys = [2.05, 0.15, -1.75]
        cards = []
        for y in ys:
            cards.append(RoundedRectangle(corner_radius=0.18, width=cw, height=chh, stroke_color=C_LIP, stroke_width=2.5,
                                          fill_color=C_PANEL, fill_opacity=1).move_to([cx, y, 0]))
        ix = cx - cw / 2 + 1.25
        tx = cx - cw / 2 + 2.6

        def text(en, amh, y):
            t = VGroup(lat(en, 32, color=C_LIP, weight=BOLD), am(amh, 28, color=INK)).arrange(DOWN, buff=0.08,
                                                                                            aligned_edge=LEFT)
            return t.move_to([tx + t.width / 2, y, 0])
        # 1 energy store
        c.until(self.at(c, "ሃይል"))
        lev = ValueTracker(0.05)
        bat = always_redraw(lambda: battery(1.4, lev.get_value()).move_to([ix, ys[0], 0]))
        t1 = text("energy store", "ሃይል ያከማቻል", ys[0])
        self.sfx("pop", -12)
        self.play(FadeIn(cards[0], shift=LEFT * 0.2), FadeIn(bat), FadeIn(t1, shift=LEFT * 0.2), run_time=0.45)
        self.play(lev.animate.set_value(1.0), run_time=0.8)
        # 2 cell membrane
        c.until(self.at(c, "የሴል"))
        bl = bilayer(6, 0.62).move_to([ix, ys[1], 0])
        t2 = text("cell membrane", "የሴል ሜምብሬን ይሰራል", ys[1])
        self.sfx("pop", -12)
        self.play(FadeIn(cards[1], shift=LEFT * 0.2), FadeIn(t2, shift=LEFT * 0.2),
                  LaggedStart(*[FadeIn(p, scale=0.4) for p in bl], lag_ratio=0.06), run_time=0.9)
        # 3 fat-soluble vitamins
        c.until(self.at(c, "ቫይታሚኖችንም"))
        vits = VGroup(*[VGroup(Circle(radius=0.2, fill_color=C_MIN, fill_opacity=1, stroke_width=0),
                               lat(v, 22, color=BG, weight=BOLD)) for v in "ADEK"]).arrange(RIGHT, buff=0.1)
        for v in vits:
            v[1].move_to(v[0])
        vits.move_to([ix, ys[2], 0])
        t3 = text("vitamins A D E K", "ስብ ሲኖር ይመጠጣሉ", ys[2])
        self.sfx("pop", -12)
        self.play(FadeIn(cards[2], shift=LEFT * 0.2), FadeIn(t3, shift=LEFT * 0.2), FadeIn(vits, scale=0.5),
                  run_time=0.45)
        tg = [dc + np.array([x, y, 0]) for x, y in ((-0.3, -0.2), (0.25, -0.35), (-0.15, 0.25), (0.3, 0.15))]
        self.play(LaggedStart(*[v.animate(path_arc=0.8).scale(0.75).move_to(p) for v, p in zip(vits, tg)],
                              lag_ratio=0.15), run_time=max(0.5, min(1.2, c.left(0.6))))
        self.play(Indicate(drop, color=C_LIP, scale_factor=1.08), run_time=max(0.2, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_fix(self, c):
        S = self.stage
        self.clear(c.t(0.05))
        for m in self.stash:
            m.resume_updating()
        static = [m for m in self.stash if m not in S.fills]
        self.play(*[FadeIn(m) for m in static], run_time=min(0.5, c.t(0.06)))
        self.add(*S.fills)
        tk = S.tracks[B_]
        land = S.pc + UP * 0.12 * S.r
        sp = spoon(1.1).set_z_index(14)
        sp.shift(land + UP * 1.5 - sp[1].get_center())
        av = avocado(0.7 * S.r / 2.2).move_to(S.pc + DOWN * 0.12 * S.r).set_z_index(5)
        c.until(self.at(c, "ዘይት"))
        self.play(FadeIn(sp, shift=LEFT * 0.8), run_time=0.4)
        drops = VGroup(*[oil_drop(0.08).move_to(sp[2].get_center() + RIGHT * dx) for dx in (-0.1, 0.05, 0.15)])
        self.play(sp.animate.rotate(-0.5), run_time=0.3)
        self.play(LaggedStart(*[d.animate.move_to(land + RIGHT * 0.15 * (i - 1)) for i, d in enumerate(drops)],
                              lag_ratio=0.25), FadeIn(drops), run_time=0.6)
        sheen = Circle(radius=S.r * 0.28, fill_color=C_LIP, fill_opacity=0.3, stroke_width=0).move_to(land).set_z_index(1)
        self.play(FadeOut(drops), FadeIn(sheen, scale=0.3), FadeOut(sp), run_time=0.35)
        self.remove(drops, sp)
        c.until(self.at(c, "አቮካዶ"))
        self.sfx("pop", -10)
        self.play(FadeIn(av, shift=DOWN * 1.0, scale=1.3), rate_func=rush_from, run_time=0.45)
        c.until(self.at(c, "ይሞላል"))
        self.emit(VGroup(sheen, av), B_, 0.85, 1.1, n=14, seed=9,
                  extra=[FadeOut(self.empty_lab), tk.animate.set_stroke(C_LIP, width=3)])
        self.remove(self.empty_lab)
        self.tick(B_)
        c.until(self.at(c, "ተመጣጠነ"))
        st = stamp("BALANCED", C_GOOD, 44, "የተመጣጠነ ምግብ").move_to(S.pc + DOWN * (S.r + 0.1))
        ring = Circle(radius=S.r + 0.08, stroke_color=C_GOOD, stroke_width=8).move_to(S.pc)
        self.sfx("sparkle", -8)
        self.play(FadeIn(st, scale=1.6), Create(ring), run_time=0.5)
        self.play(Indicate(S.counter, color=C_GOOD, scale_factor=1.2), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok: three foods in one cue
    def beat_tt_foods(self, c):
        self.clear(c.t(0.04))
        self.build_stage()
        self.show_stage(0.5)
        S = self.stage
        self.drop_food(3, rt=0.35)
        c.until(self.at(c, "ካርቦሃይድሬት"))
        self.emit(S.foods[3], A_, 0.88, 0.8, n=10, seed=5)
        self.tick(A_, rt=0.3)
        c.until(self.at(c, "አትክልትና"))
        self.drop_food(0, rt=0.3)
        self.drop_food(1, rt=0.3)
        c.until(self.at(c, "ሚኒራል"))
        self.emit(VGroup(S.foods[0], S.foods[1]), D_, 0.9, max(0.6, min(1.0, c.left(0.5))), n=10, seed=3)
        self.tick(D_, rt=0.3)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ exam tip (YouTube)
    def beat_tip(self, c):
        s = L["body"] - 2
        srcs = VGroup(oil_bottle(0.55), butter(0.6), nuts(0.8), avocado(0.45)).arrange(RIGHT, buff=0.3)
        r1 = VGroup(srcs, am("የሉም?  →", s, color=INK), lat("lipid ይጎድላል", s, color=C_LIP, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        r2 = VGroup(beans(0.7), am("ባቄላ  =", s, color=INK), lat("protein", s, color=C_PRO, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [r1, r2])
        box, content = g
        head = content[0]
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        c.until(self.at(c, "ዘይት"))
        self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in srcs], lag_ratio=0.25), run_time=0.9)
        c.until(self.at(c, "ሊፒድ"))
        self.sfx("pop", -12)
        self.play(FadeIn(r1[1]), FadeIn(r1[2], shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ባቄላ"))
        self.sfx("pop", -12)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(r2[2], color=C_PRO), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


def why_chips():
    s = 22 if PORTRAIT else 26
    return {"A": [banana(0.22), am("banana → carbohydrate አለ", s, color=C_CARB, weight=BOLD)],
            "C": [beans(0.4), am("beans → protein አለ", s, color=C_PRO, weight=BOLD)],
            "D": [leaf(0.4), am("vegetables → minerals አለ", s, color=C_MIN, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("only",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "ብቻ"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=0.6)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.beat_lab(c)
        with self.cue("veg") as c:
            self.beat_veg(c)
        with self.cue("banana") as c:
            self.beat_banana(c)
        with self.cue("beans") as c:
            self.beat_beans(c)
        with self.cue("empty") as c:
            self.beat_empty(c)
        with self.cue("lipids") as c:
            self.beat_lipids(c)
        with self.cue("fix") as c:
            self.beat_fix(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["beans → protein",
                                "banana → carbohydrate",
                                "oil የለም → lipid ይጎድላል"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "Small intestine · የምግብ መፈጨት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("only",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_foods") as c:
            self.beat_tt_foods(c)
        with self.cue("beans") as c:
            self.beat_beans(c)
        with self.cue("empty") as c:
            self.beat_empty(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 6", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
