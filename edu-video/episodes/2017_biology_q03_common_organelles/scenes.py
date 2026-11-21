"""2017 E.C. Biology · Question 3 — organelles common to animal AND plant cells (answer B: mitochondria + ER).

What the animation shows:
    * two drawn cells side by side: a round, soft animal cell (nucleus, ER, Golgi, mitochondria, lysosomes, centriole)
      and a boxy plant cell (cell wall, big central vacuole, chloroplasts, nucleus pushed aside, ER, Golgi, mitochondrion).
    * a Venn diagram built from them: each organelle flies out of the cell(s) that have it into
      "animal only" (pink) · "both" (yellow lens) · "plant only" (lime).
    * playful check: the "both" lens is a club with a bouncer and a membership card (✓ animal + ✓ plant). Each
      option's five items queue up as chips; each chip is checked against the Venn (the matching organelle lights up):
      green ✓ = in the lens, red ✗ = only in one cell ("your name is not on the list!").
      A: lysosome ✗ (animal only) · B: all five ✓ · C: chloroplast ✗ · D: large vacuole ✗ (plant only).
    * honest note: plants do have lytic (digesting) vacuoles that do a lysosome's job, but at this level the textbook
      lists the lysosome as an animal-cell organelle.
Colour code: animal-only → pink · plant-only → lime · both → yellow · wrong → red · right → green.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cells import (C_AN, C_BOTH, C_PL, COL, ICON, NAME, animal_cell, chloro, lyso, mito,  # noqa: E402
                   plant_cell, vacuole)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [
    (r"animal cell|\banimal\b|lysosome|centriole", C_AN),
    (r"plant cell|\bplant\b|chloroplast|large vacuole|cell wall|vacuoles?", C_PL),
    (r"mitochondria|endoplasmic reticulum|\bER\b|Golgi|nucleus", C_BOTH),
]

SKIN = "#8D5524"
OPT_ITEMS = {"A": ["membrane", "nucleus", "cyto", "lyso", "golgi"],
             "B": ["membrane", "nucleus", "cyto", "mito", "er"],
             "C": ["membrane", "nucleus", "cyto", "chloro", "golgi"],
             "D": ["membrane", "nucleus", "cyto", "vacuole", "golgi"]}
OPT_WORDS = {"A": ["lysosome"], "B": ["mitochondria", "endoplasmic", "reticulum"], "C": ["chloroplast"],
             "D": ["large", "vacuole"]}
PREFIX = ["Cell", "membrane,", "nucleus,", "cytoplasm,"]


def words_in(row, words):
    out = VGroup()
    for w in words:
        for line in row[2]:
            g = find_word(line, w)
            if g is not None:
                out.add(g)
                break
    return out


def bouncer():
    body = RoundedRectangle(corner_radius=0.35, width=1.55, height=1.75, fill_color="#1F2937", fill_opacity=1,
                            stroke_color="#4B5563", stroke_width=3)
    shirt = Polygon([-0.28, 0.87, 0], [0.28, 0.87, 0], [0, 0.35, 0], fill_color="#F8FAFC", fill_opacity=1, stroke_width=0)
    tie = Polygon([-0.06, 0.8, 0], [0.06, 0.8, 0], [0.09, 0.45, 0], [0, 0.36, 0], [-0.09, 0.45, 0],
                  fill_color=C_BAD, fill_opacity=1, stroke_width=0)
    arms = RoundedRectangle(corner_radius=0.16, width=1.75, height=0.36, fill_color="#111827", fill_opacity=1,
                            stroke_color="#4B5563", stroke_width=2).move_to([0, -0.15, 0])
    tag = lat("SECURITY", 13, color=C_BOTH, weight=BOLD).move_to([0, -0.6, 0])
    legs = VGroup(*[Rectangle(width=0.42, height=0.55, fill_color="#111827", fill_opacity=1, stroke_width=0)
                    .move_to([x, -1.15, 0]) for x in (-0.33, 0.33)])
    head = VGroup(Circle(radius=0.42, fill_color=SKIN, fill_opacity=1, stroke_width=0),
                  RoundedRectangle(corner_radius=0.06, width=0.66, height=0.17, fill_color="#05070A", fill_opacity=1,
                                   stroke_width=0).shift(UP * 0.06),
                  Line([0.1, 0.11, 0], [0.22, 0.03, 0], stroke_color=WHITE, stroke_width=2),
                  Line([-0.12, -0.2, 0], [0.12, -0.2, 0], stroke_color="#3B1D0B", stroke_width=4)).move_to([0, 1.3, 0])
    g = VGroup(legs, body, shirt, tie, arms, tag, head)
    g.head, g.arms = head, arms
    return g


def bubble(text, color, size=28):
    t = am(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=t.height + 0.38, fill_color=WHITE,
                           fill_opacity=1, stroke_color=color, stroke_width=4)
    tail = Polygon([-0.14, 0, 0], [0.14, 0, 0], [-0.05, -0.32, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0)
    tail.next_to(box, DOWN, buff=-0.04)
    return VGroup(box, tail, t.move_to(box)).set_z_index(30)


def sun(r=0.24):
    rays = VGroup(*[Line(ORIGIN, RIGHT * 0.15, stroke_color=C_ACC, stroke_width=4).shift(RIGHT * (r + 0.07))
                    .rotate(a, about_point=ORIGIN) for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(Circle(radius=r, fill_color=C_ACC, fill_opacity=1, stroke_width=0), rays)


def bolt():
    return Polygon([0.05, 0.4, 0], [-0.2, -0.02, 0], [-0.02, -0.02, 0], [-0.1, -0.4, 0], [0.2, 0.08, 0],
                   [0.02, 0.08, 0], fill_color=C_ACC, fill_opacity=1, stroke_color="#A16207", stroke_width=2)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ cells
    def cell_label(self, am_text, en, color):
        return VGroup(am(am_text, 34, color=color, weight=BOLD), lat(en, 22, color=DIM)).arrange(DOWN, buff=0.08)

    def draw_cell(self, cell, label, rt):
        body = cell[0]
        rest = VGroup(*cell[1:]) if cell is self.an else VGroup(*cell[1:-1])
        wall = None if cell is self.an else cell[-1]
        anims = [DrawBorderThenFill(body)] + ([Create(wall)] if wall is not None else [])
        self.play(*anims, FadeIn(label, shift=DOWN * 0.15), run_time=rt * 0.45)
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in rest], lag_ratio=0.12), run_time=rt * 0.55)

    # ------------------------------------------------------------------ Venn
    def build_venn(self):
        if PORTRAIT:
            r, dx, cx, cy, s, lab, hs = 2.0, 1.15, L["cx"], 0.3, 0.8, 19, 26
            spots = {"mito": (0, 0.6), "er": (0, -0.5), "lyso": (-1.95, 0.0), "chloro": (1.95, 0.6),
                     "vacuole": (1.95, -0.5)}
            heads = ("animal ብቻ", "ሁለቱም", "plant ብቻ")
        else:
            r, dx, cx, cy, s, lab, hs = 2.65, 1.35, 0.0, -0.05, 0.8, 21, 28
            spots = {"nucleus": (0, 1.2), "mito": (0, 0.32), "er": (0, -0.55), "golgi": (0, -1.45),
                     "lyso": (-2.55, 0.65), "centriole": (-2.55, -0.75),
                     "chloro": (2.55, 1.0), "vacuole": (2.55, 0.0), "wall": (2.55, -1.05)}
            heads = ("animal ብቻ", "ሁለቱም (both)", "plant ብቻ")
        cl = Circle(radius=r, stroke_color=C_AN, stroke_width=5, fill_color=C_AN, fill_opacity=0.07).move_to([cx - dx, cy, 0])
        cr = Circle(radius=r, stroke_color=C_PL, stroke_width=5, fill_color=C_PL, fill_opacity=0.07).move_to([cx + dx, cy, 0])
        lens = Intersection(cl, cr, fill_color=C_BOTH, fill_opacity=0.12, stroke_color=C_BOTH, stroke_width=4)
        hy = cy + r + 0.35
        hx = (cx - dx - 0.55 * r, cx, cx + dx + 0.55 * r)
        H = VGroup(*[am(t, hs, color=col, weight=BOLD).move_to([x, hy, 0])
                     for t, col, x in zip(heads, (C_AN, C_BOTH, C_PL), hx)])
        items = {}
        short = dict(NAME, er="ER", golgi="Golgi", vacuole="large vacuole")
        for k, (x, y) in spots.items():
            ic = ICON[k](s)
            t = lat(short[k], lab, color=INK)
            items[k] = VGroup(ic, t).arrange(DOWN, buff=0.07).move_to([cx + x, cy + y, 0])
        self.venn = VGroup(cl, cr, lens, H)
        self.vc, self.vlens, self.vheads = (cl, cr), lens, H
        self.vcore = VGroup(*items.values())
        items["membrane"] = items["cyto"] = lens     # cell membrane + cytoplasm: every cell has them -> the whole lens
        self.vitems = items
        return self.venn

    def venn_in(self, rt):
        cl, cr = self.vc
        self.play(Create(cl), Create(cr), run_time=rt * 0.6)
        self.play(FadeIn(self.vlens), LaggedStart(*[FadeIn(h, shift=DOWN * 0.15) for h in self.vheads], lag_ratio=0.2),
                  run_time=rt * 0.4)

    def fly(self, key, cells, rt=0.7):
        tgt = self.vitems[key]
        icon, label = tgt[0], tgt[1]
        anims, extras = [], []
        for i, cell in enumerate(cells):
            t = icon if i == 0 else icon.copy()
            if i:
                extras.append(t)
            anims.append(TransformFromCopy(cell.parts[key], t, path_arc=(0.7 if cell is self.an else -0.7)))
        self.sfx("pop", -14)
        self.play(*anims, FadeIn(label, shift=UP * 0.1), run_time=rt)
        self.remove(*extras, icon, label)
        self.add(tgt)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        self.an, self.pl = animal_cell(), plant_cell()
        if PORTRAIT:
            self.an.scale(0.62).move_to([-1.95, 1.9, 0])
            self.pl.scale(0.62).move_to([1.35, 1.9, 0])
            title = VGroup(am("ሁለቱም ያላቸው", 50, weight=BOLD), am("የትኛው ነው?", 50, weight=BOLD, color=C_BOTH)
                           ).arrange(DOWN, buff=0.15).move_to([L["cx"], 4.45, 0])
            pos = [(-1.9, -0.55), (1.2, -0.55)]
            mid = (-0.5, -0.55)
        else:
            self.an.move_to([-4.45, -0.35, 0])
            self.pl.move_to([4.45, -0.35, 0])
            title = VGroup(am("ሁለቱም ያላቸው", 54, weight=BOLD), am("የትኛው ነው?", 54, weight=BOLD, color=C_BOTH)
                           ).arrange(RIGHT, buff=0.3).move_to([0, 3.15, 0])
            pos = [(0, 0.95), (0, -1.45)]
            mid = (0, -0.25)
        fit(title)
        self.sfx("whoosh", -10)
        self.play(FadeIn(self.an, scale=0.6), FadeIn(self.pl, scale=0.6), FadeIn(title, shift=DOWN * 0.3),
                  run_time=min(0.6, c.t(0.08)))
        grp = VGroup(self.an, self.pl, title)
        icons = VGroup()
        for (x, y), mk, f, name in zip(pos, ("ላይሶዞም", "ማይቶኮንድሪያ"), (lyso, mito), ("lysosome?", "mitochondria?")):
            c.until(self.at(c, mk))
            big = (3.0 if f is lyso else 2.5) * (0.85 if PORTRAIT else 1.0)
            ic = VGroup(f(big), lat(name, 30, color=INK, weight=BOLD)).arrange(DOWN, buff=0.15)
            ic.move_to([x, y, 0])
            self.sfx("pop", -10)
            self.play(FadeIn(ic, scale=0.4), run_time=0.4)
            icons.add(ic)
            if len(icons) == 1:
                orr = am("ወይስ", 30, color=DIM).move_to([*mid, 0])
                self.play(FadeIn(orr), run_time=0.2)
                grp.add(orr)
        grp.add(icons)
        lines = VGroup(*[DashedLine(ic[0].get_center(), cell.get_center(), dash_length=0.12, stroke_width=3,
                                    color=DIM, buff=0.0) for ic in icons for cell in (self.an, self.pl)])
        for ln in lines:
            ln.set_z_index(-1)
        self.play(Create(lines), Indicate(title[1], color=C_BOTH),
                  run_time=max(0.3, c.left(0.6)))
        grp.add(lines)
        self.hook = grp

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_BOTH)

    def beat_opts(self, c):
        for i, (mk, L_) in enumerate(zip(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"), "ABCD")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            w = words_in(row, OPT_WORDS[L_])
            self.play(w.animate.set_color(C_ACC), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        pre = VGroup(*[words_in(r, PREFIX) for r in self.opts])
        self.play(pre.animate.set_color(DIM), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_ACC, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  run_time=c.t(0.1))
        w = words_in(A, ["lysosome"])
        und = Underline(w, color=C_ACC, stroke_width=5, buff=0.04)
        self.play(Create(und), Wiggle(w), run_time=0.8)
        c.until(self.at(c, "ግን"))
        chip = self.row_chip(0, [plant_cell().scale(0.14), am("plant cell ውስጥ?", 24, color=C_BAD, weight=BOLD)],
                             color=C_BAD, cover=0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(chip, color=C_BAD), run_time=max(0.3, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the two cells
    def beat_cells(self, c):
        self.an, self.pl = animal_cell().scale(1.1).move_to([-3.5, 0.15, 0]), plant_cell().scale(1.1).move_to([3.5, 0.15, 0])
        self.lab_an = self.cell_label("የእንስሳ ሴል", "animal cell", C_AN).next_to(self.an, UP, buff=0.2)
        self.lab_pl = self.cell_label("የዕፅዋት ሴል", "plant cell", C_PL).next_to(self.pl, UP, buff=0.2)
        c.until(self.at(c, "የእንስሳ"))
        self.draw_cell(self.an, self.lab_an, 1.6)
        c.until(self.at(c, "የዕፅዋት"))
        self.draw_cell(self.pl, self.lab_pl, 1.4)
        chips = VGroup()
        P = self.pl.parts
        for mk, key, name, targets in (("ሴል ዎል", "wall", "cell wall", [P["wall"]]),
                                       ("ትልቅ", "vacuole", "large vacuole", [P["vacuole"]]),
                                       ("ክሎሮፕላስት", "chloro", "chloroplast",
                                        [P["chloro"], P["chloro2"], P["chloro3"], P["chloro4"]])):
            c.until(self.at(c, mk))
            t = lat(name, 22, color=C_PL, weight=BOLD)
            ch = VGroup(RoundedRectangle(corner_radius=0.12, width=t.width + 0.3, height=0.46, stroke_color=C_PL,
                                         stroke_width=2.5, fill_color=BG, fill_opacity=1), t)
            t.move_to(ch[0])
            chips.add(ch)
            chips.arrange(RIGHT, buff=0.15).move_to([3.5, -1.95, 0])
            self.sfx("pop", -12)
            self.play(FadeIn(ch, shift=UP * 0.15), *[Indicate(m, color=C_PL, scale_factor=1.12) for m in targets],
                      run_time=0.6)
        self.pl_chips = chips
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_venn(self, c):
        self.drop(self.pl_chips, rt=0.25)
        an_g, pl_g = VGroup(self.an, self.lab_an), VGroup(self.pl, self.lab_pl)
        self.play(an_g.animate.scale(0.55).move_to([-5.85, 0.25, 0]),
                  pl_g.animate.scale(0.55).move_to([5.85, 0.25, 0]), run_time=c.t(0.1))
        self.build_venn()
        self.venn_in(c.t(0.12))
        c.until(self.at(c, "ወደ"))
        self.sfx("ding", -12)
        self.play(Flash(self.vlens.get_center(), color=C_BOTH, line_length=0.3, flash_radius=0.9),
                  self.vlens.animate.set_fill(opacity=0.22), run_time=0.6)
        self.play(self.vlens.animate.set_fill(opacity=0.12), run_time=0.3)
        for mk, key in (("ኒውክሊየስ", "nucleus"), ("ማይቶኮንድሪያ", "mito"), ("ኢንዶፕላዝሚክ", "er"), ("ጎልጂ", "golgi")):
            c.until(self.at(c, mk))
            self.fly(key, (self.an, self.pl), 0.7)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_sides(self, c):
        cl, cr = self.vc
        self.play(Indicate(self.vheads[0], color=C_AN), cl.animate.set_fill(opacity=0.16), run_time=c.t(0.08))
        for mk, key in (("ላይሶዞምና", "lyso"), ("ሴንትሪዮል", "centriole")):
            c.until(self.at(c, mk))
            self.fly(key, (self.an,), 0.7)
        c.until(self.at(c, "የዕፅዋት"))
        self.play(Indicate(self.vheads[2], color=C_PL), cl.animate.set_fill(opacity=0.07), cr.animate.set_fill(opacity=0.16),
                  run_time=0.5)
        for mk, key in (("ክሎሮፕላስት", "chloro"), ("ትልቅ", "vacuole"), ("ሴል ዎል", "wall")):
            c.until(self.at(c, mk))
            self.fly(key, (self.pl,), 0.7)
        self.play(cr.animate.set_fill(opacity=0.07), run_time=0.3)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the club: bouncer + membership card
    def beat_club(self, c):
        self.drop(VGroup(self.an, self.lab_an), VGroup(self.pl, self.lab_pl), rt=0.3)
        allv = VGroup(self.venn, self.vcore)
        self.allv = allv
        self.play(allv.animate.scale(0.88).move_to([-2.8, -0.3, 0]), run_time=c.t(0.09))
        hd = self.vheads[1]
        sign = lat("CLUB", 26, color=BG, weight=BOLD)
        sbox = RoundedRectangle(corner_radius=0.12, width=sign.width + 0.4, height=sign.height + 0.22,
                                fill_color=C_BOTH, fill_opacity=1, stroke_width=0)
        self.sign = VGroup(sbox, sign.move_to(sbox)).next_to(hd, UP, buff=0.12)
        neon = SurroundingRectangle(hd, color=C_BOTH, buff=0.1, corner_radius=0.1, stroke_width=4)
        self.sfx("sparkle", -10)
        self.play(FadeIn(self.sign, shift=DOWN * 0.2), Create(neon), self.vlens.animate.set_fill(opacity=0.22),
                  run_time=0.6)
        self.neon = neon
        c.until(self.at(c, "በሩ"))
        b = self.bouncer = bouncer().scale(0.95).move_to([1.75, -0.95, 0])
        self.sfx("whoosh", -10)
        self.play(FadeIn(b, shift=LEFT * 1.2), run_time=0.6)
        c.until(self.at(c, "ሁለቱም"))
        card = self.member_card().move_to([4.95, 0.35, 0])
        self.sfx("pop", -8)
        self.play(FadeIn(card, scale=0.4), run_time=0.45)
        for t, m in zip(card.ticks, card.cells):
            t.next_to(m, DOWN, buff=0.06)
        for t in card.ticks:
            self.sfx("pop", -14)
            self.play(FadeIn(t, scale=0.4), run_time=0.25)
        card.add(*card.ticks)
        c.until(self.at(c, "አይገባም"))
        self.play(Wiggle(b.head), Circumscribe(card, color=C_BOTH), run_time=0.5)
        self.play(card.animate.scale(0.26).move_to(b.arms.get_center() + RIGHT * 0.2 + UP * 0.05), run_time=max(0.25, c.left(0.6)))
        self.mcard = card
        self.wait(max(1 / 30, c.left(0.5)))

    def member_card(self):
        box = RoundedRectangle(corner_radius=0.18, width=3.6, height=2.6, fill_color="#1E293B", fill_opacity=1,
                               stroke_color=C_BOTH, stroke_width=5)
        title = lat("MEMBERSHIP CARD", 24, color=C_BOTH, weight=BOLD)
        a, p = animal_cell().scale(0.28), plant_cell().scale(0.28)
        row = VGroup(a, am("+", 40, weight=BOLD), p).arrange(RIGHT, buff=0.35)
        rule = am("በሁለቱም ሴሎች ውስጥ", 24, color=INK)
        content = VGroup(title, row, rule).arrange(DOWN, buff=0.42).move_to(box)
        card = VGroup(box, content).set_z_index(25)
        card.cells = (a, p)
        card.ticks = [check_mark(r=0.16).set_z_index(26) for _ in (a, p)]
        return card

    # ------------------------------------------------------------------ checking the options
    def chip(self, key, w=3.8):
        ic = ICON[key](0.62)
        if ic.height > 0.42:
            ic.scale_to_fit_height(0.42)
        t = lat(NAME[key], 22, color=INK)
        box = RoundedRectangle(corner_radius=0.14, width=w, height=0.62, fill_color=C_CARD, fill_opacity=1,
                               stroke_color=DIM, stroke_width=2.5)
        ic.move_to(box.get_left() + RIGHT * 0.4)
        maxw = w - 0.8 - 0.62
        if t.width > maxw:
            t.scale_to_fit_width(maxw)
        t.next_to(ic, RIGHT, buff=0.2)
        g = VGroup(box, ic, t)
        g.key = key
        return g

    def queue_in(self, letter, rt):
        hdr = VGroup(am("ምርጫ", 30, color=DIM, weight=BOLD), lat(letter, 44, color=C_ACCENT, weight=BOLD)
                     ).arrange(RIGHT, buff=0.2).move_to([5.0, 2.65, 0])
        chips = VGroup(*[self.chip(k) for k in OPT_ITEMS[letter]]).arrange(DOWN, buff=0.18).move_to([5.0, 0.05, 0])
        self.play(FadeIn(hdr, shift=DOWN * 0.2), LaggedStart(*[FadeIn(ch, shift=LEFT * 0.4) for ch in chips],
                                                              lag_ratio=0.15), run_time=rt)
        self.qhdr, self.qchips = hdr, chips
        return chips

    def say(self, text, color, hold=False):
        old = getattr(self, "bub", None)
        b = bubble(text, color).next_to(self.bouncer.head, UP, buff=0.18)
        anims = [FadeIn(b, scale=0.5, shift=DOWN * 0.1)]
        if old is not None:
            anims.append(FadeOut(old))
        self.play(*anims, run_time=0.3)
        if old is not None:
            self.remove(old)
        self.bub = b

    def unsay(self, rt=0.2):
        if getattr(self, "bub", None) is not None:
            self.play(FadeOut(self.bub), run_time=rt)
            self.remove(self.bub)
            self.bub = None

    def check(self, idx, ok, rt=0.55, talk=True):
        col = C_GOOD if ok else C_BAD
        chs = [self.qchips[i] for i in idx]
        tg = []
        for ch in chs:
            v = self.vitems[ch.key]
            if all(v is not x for x in tg):
                tg.append(v)
        marks = VGroup(*[(check_mark(r=0.15) if ok else x_mark(r=0.15)).move_to(ch[0].get_right() + LEFT * 0.32)
                         for ch in chs]).set_z_index(6)
        self.sfx("ding" if ok else "pop", -12 if ok else -6)
        anims = [ch[0].animate.set_stroke(col, width=4) for ch in chs]
        anims += [Indicate(v, color=col, scale_factor=1.03 if v is self.vlens else 1.2) for v in tg]
        anims += [FadeIn(m, scale=0.4) for m in marks]
        self.play(*anims, run_time=rt)
        for ch, m in zip(chs, marks):
            ch.add(m)
        if not ok:
            self.play(*[ch[0].animate.set_fill("#3A1212", opacity=1) for ch in chs],
                      *[ch[2].animate.set_color("#FCA5A5") for ch in chs],
                      *[Circumscribe(v, color=C_BAD, buff=0.08) for v in tg], run_time=0.45)
            if talk:
                self.say("ስምህ የለም!", "#B91C1C")
            self.play(*[Wiggle(ch, scale_value=1.08) for ch in chs], Wiggle(self.bouncer.head), run_time=0.6)
            self.play(*[ch.animate.shift(RIGHT * 0.15) for ch in chs], run_time=0.3)
        elif talk:
            self.say("ግባ!", "#15803D")
            self.play(self.bouncer.head.animate.shift(DOWN * 0.08), rate_func=there_and_back, run_time=0.3)

    def queue_out(self, rt=0.35):
        self.unsay(0.15)
        self.drop(self.qhdr, self.qchips, rt=rt)

    def beat_checkA(self, c):
        self.queue_in("A", c.t(0.14))
        c.until(self.at(c, "ሶስቱና"))
        self.check([0, 1, 2], True, talk=False)
        c.until(self.at(c, "ጎልጂ"))
        self.check([4], True)
        c.until(self.at(c, "ላይሶዞም"))
        self.check([3], False)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_checkB(self, c):
        self.queue_out()
        self.queue_in("B", c.t(0.12))
        self.check([0, 1, 2], True, rt=0.45, talk=False)
        c.until(self.at(c, "ማይቶኮንድሪያ"))
        self.check([3], True)
        c.until(self.at(c, "ኢንዶፕላዝሚክ"))
        self.check([4], True)
        c.until(self.at(c, "አምስቱም"))
        self.say("ሁሉም ግቡ!", "#15803D")
        self.sfx("sparkle", -8)
        self.play(*[Flash(ch[0].get_left() + RIGHT * 0.1, color=C_GOOD, line_length=0.18, num_lines=8, flash_radius=0.25)
                    for ch in self.qchips],
                  self.vlens.animate.set_fill(opacity=0.32), run_time=0.6)
        self.play(self.vlens.animate.set_fill(opacity=0.22), run_time=max(0.2, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_checkCD(self, c):
        self.queue_out()
        self.queue_in("C", c.t(0.1))
        self.check([0, 1, 2, 4], True, rt=0.4, talk=False)
        c.until(self.at(c, "ክሎሮፕላስት"))
        self.check([3], False)
        c.until(self.at(c, "ዲ፣"))
        self.unsay(0.15)
        old = self.qchips[3]
        new = self.chip("vacuole").move_to([self.qchips[0].get_x(), old.get_y(), 0])
        hdr = VGroup(am("ምርጫ", 30, color=DIM, weight=BOLD), lat("D", 44, color=C_ACCENT, weight=BOLD)
                     ).arrange(RIGHT, buff=0.2).move_to(self.qhdr)
        self.play(old.animate.shift(RIGHT * 2.6).set_opacity(0), FadeIn(new, shift=LEFT * 0.6),
                  Transform(self.qhdr, hdr), run_time=0.5)
        self.remove(old)
        self.qchips.remove(old)
        self.qchips.insert(3, new)
        c.until(self.at(c, "ትልቅ"))
        self.check([3], False)
        c.until(self.at(c, "ሁለቱም"))
        self.say("ውጡ!", "#B91C1C")
        self.play(self.qchips[3].animate.set_opacity(0.55), Wiggle(self.bouncer), run_time=max(0.3, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ honest note
    def beat_note(self, c):
        self.clear(c.t(0.06))
        self.bub = None
        head = am("ማስታወሻ", 40, color=C_ACC, weight=BOLD).move_to([0, 3.3, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        c.until(self.at(c, "ዕፅዋትም"))
        pc = plant_cell().scale(1.05).move_to([-3.4, 0.45, 0])
        self.play(FadeIn(pc, scale=0.8), run_time=0.5)
        vac = pc.parts["vacuole"]
        crumbs = VGroup(*[Dot(radius=0.07, color=COL["lyso"]).move_to(vac.get_center() + np.array([dx, dy, 0]))
                          for dx, dy in ((-0.5, 0.3), (0.3, 0.4), (0.0, -0.3), (0.55, -0.2))])
        lab = am("lytic vacuole — የሚፈጭ vacuole", 26, color=C_PL, weight=BOLD).next_to(pc, DOWN, buff=0.3)
        self.play(FadeIn(crumbs, scale=0.5), Indicate(vac, color=COL["vacuole"], scale_factor=1.06), FadeIn(lab), run_time=0.7)
        self.play(LaggedStart(*[FadeOut(d, scale=0.1) for d in crumbs], lag_ratio=0.25), run_time=0.9)
        c.until(self.at(c, "በመማሪያ"))
        bk = self.book().move_to([3.3, 0.45, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(bk, shift=UP * 0.3), run_time=0.6)
        c.until(self.at(c, "ላይሶዞም"))
        stamp = am("ለፈተናው፦ animal cell", 30, color=C_AN, weight=BOLD)
        sb = SurroundingRectangle(stamp, color=C_AN, buff=0.15, corner_radius=0.1, stroke_width=4, fill_color=BG,
                                  fill_opacity=0.9)
        st = VGroup(sb, stamp).rotate(0.06).next_to(bk, DOWN, buff=0.3).set_z_index(10)
        self.sfx("pop", -8)
        self.play(FadeIn(st, scale=1.6), Circumscribe(bk.lys, color=C_AN), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.5)))

    def book(self):
        lp = Polygon([-1.7, -1.15, 0], [0, -1.3, 0], [0, 1.3, 0], [-1.7, 1.15, 0], fill_color="#F8FAFC", fill_opacity=1,
                     stroke_color="#94A3B8", stroke_width=3)
        rp = lp.copy().flip(UP).shift(RIGHT * 1.7)
        lp.shift(LEFT * 0.0)
        cover = Polygon([-1.85, -1.3, 0], [0, -1.45, 0], [1.85, -1.3, 0], [1.85, 1.3, 0], [0, 1.45, 0], [-1.85, 1.3, 0],
                        fill_color="#1D4ED8", fill_opacity=1, stroke_width=0)
        pages = VGroup(lp, rp)
        pages.move_to(cover)
        t1 = lat("BIOLOGY", 26, color="#0F172A", weight=BOLD)
        t2 = lat("Grade 11 · cell", 18, color="#475569")
        lines = VGroup(*[Line(LEFT * 0.6, RIGHT * 0.6, stroke_color="#CBD5E1", stroke_width=3) for _ in range(4)]
                       ).arrange(DOWN, buff=0.18)
        left = VGroup(t1, t2, lines).arrange(DOWN, buff=0.18).move_to(lp.get_center())
        ly = lyso(2.0)
        l1 = lat("lysosome", 24, color="#0F172A", weight=BOLD)
        l2 = lat("→ animal cell", 22, color="#BE185D", weight=BOLD)
        right = VGroup(ly, l1, l2).arrange(DOWN, buff=0.15)
        right.scale_to_fit_width(min(right.width, 1.35)).move_to(rp.get_center())
        left.scale_to_fit_width(min(left.width, 1.35)).move_to(lp.get_center())
        g = VGroup(cover, pages, left, right).scale(1.35)
        g.lys = right
        return g

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("አስታውሱ" if short else "የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        if short:
            r1 = VGroup(mito(1.1), am("mitochondria → የጋራ", 32, color=C_BOTH, weight=BOLD)).arrange(RIGHT, buff=0.3)
            r2 = VGroup(chloro(1.1), am("chloroplast → plant ብቻ", 32, color=C_PL, weight=BOLD)).arrange(RIGHT, buff=0.3)
            marks = ("ማይቶኮንድሪያ", "ክሎሮፕላስት")
        else:
            r1 = VGroup(bolt(), am("ኃይል፦ ሁሉም ሴል ይፈልጋል", 32), Arrow(LEFT, RIGHT, color=DIM, stroke_width=5).scale(0.4),
                        mito(1.1), am("mitochondria = የጋራ", 30, color=C_BOTH, weight=BOLD)).arrange(RIGHT, buff=0.25)
            r2 = VGroup(sun(), am("ፀሐይ፦ ዕፅዋት ብቻ", 32), Arrow(LEFT, RIGHT, color=DIM, stroke_width=5).scale(0.4),
                        chloro(1.1), am("chloroplast = plant ብቻ", 30, color=C_PL, weight=BOLD)).arrange(RIGHT, buff=0.25)
            marks = ("ኃይል", "ፀሐይን")
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        content = VGroup(head, rows).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        for r, mk in zip(rows, marks):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(r, shift=UP * 0.2), run_time=0.5)
            self.play(Indicate(r[-1], color=C_ACC, scale_factor=1.08), run_time=0.5)
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[2].set_color(INK)


def why_chips():
    s = 24 if PORTRAIT else 26
    return {"A": [lyso(1.2), am("lysosome → animal ብቻ", s, color=C_AN, weight=BOLD)],
            "C": [chloro(0.8), am("chloroplast → plant ብቻ", s, color=C_PL, weight=BOLD)],
            "D": [vacuole(0.6, 0.42), am("large vacuole → plant ብቻ", s, color=C_PL, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("common", "both"))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "በእንስሳም"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "የጋራ"))
            self.play(Indicate(self.q_hl, color=C_BOTH, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:   # the options are on screen; a 2-line caption would cover row D
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("cells") as c:
            self.clear(c.t(0.05))
            self.beat_cells(c)
        with self.cue("venn") as c:
            self.beat_venn(c)
        with self.cue("sides") as c:
            self.beat_sides(c)
        with self.cue("club") as c:
            self.beat_club(c)
        with self.cue("checkA") as c:
            self.beat_checkA(c)
        with self.cue("checkB") as c:
            self.beat_checkB(c)
        with self.cue("checkCD") as c:
            self.beat_checkCD(c)
        with self.cue("note") as c:
            self.beat_note(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ሁለቱም፦ mitochondria (ER, Golgi …)",
                                "animal ብቻ፦ lysosome",
                                "plant ብቻ፦ chloroplast · large vacuole"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "osmosis · potato slice")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("common", "both"))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.08))
            self.play(Indicate(self.q_hl, color=C_BOTH, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_demo") as c:
            self.clear(0.3)
            self.an = animal_cell().scale(0.55).move_to([-1.95, 3.95, 0])
            self.pl = plant_cell().scale(0.55).move_to([1.35, 3.95, 0])
            self.play(FadeIn(self.an, shift=DOWN * 0.2), FadeIn(self.pl, shift=DOWN * 0.2), run_time=0.4)
            self.build_venn()
            self.venn_in(0.8)
            for mk, key, cells in (("ማይቶኮንድሪያና", "mito", (self.an, self.pl)),
                                   ("ኢንዶፕላዝሚክ", "er", (self.an, self.pl)),
                                   ("ላይሶዞም", "lyso", (self.an,)),
                                   ("ክሎሮፕላስትና", "chloro", (self.pl,)),
                                   ("ትልቅ", "vacuole", (self.pl,))):
                c.until(self.at(c, mk))
                self.fly(key, cells, 0.6)
            self.play(Flash(self.vlens.get_center(), color=C_BOTH, line_length=0.25, flash_radius=0.7),
                      self.vlens.animate.set_fill(opacity=0.25), run_time=max(0.3, c.left(0.5)))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
