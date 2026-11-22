"""2017 E.C. History · Question 5 — what did ancient Egypt, Mesopotamia and China have in common?
Development of writing systems (D).

No key is published for this paper; answer determined independently (see question.md, "Answer check").
What the animation shows:
    * hook: a world map with three pins (Nile, Tigris–Euphrates, Hwang Ho); two identical neutral cards,
      "huge tombs ?" and "writing ?", each with three empty tick boxes — which one did ALL three have?
    * the trap: the pyramids come to mind first → A. But what does "in common" mean?
    * RULE: a 3-column check table (Egypt · Mesopotamia · China). ✓ ✓ ✓ → ✓, but one ✗ flips the result to ✗
    * A tombs: pyramid ✓, Chinese royal mound tomb ✓, Mesopotamia's ziggurat "?" → its top is a shrine:
      a temple, not a tomb → ✗ → A fails
    * B religion: a temple in every column (religion mattered), then crowns pop in front (the rulers were kings) → B ✗
    * C peace: crossed spears clash in every column → ✗ ✗ ✗ → C ✗
    * D writing: papyrus with picture signs drawn one by one (hieroglyphs) ✓; a reed stylus presses wedges into a
      clay tablet (cuneiform) ✓; heat cracks and carved strokes on an oracle bone, → the modern character 日 ✓
    * the table: only row D counts 3 / 3 (live counter) → D
Colours: Egypt violet, Mesopotamia orange, China yellow (one colour per civilization, everywhere); ✓ green / ✗ red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_CN, C_EG, C_ME, CIV_COLORS, CIV_LL, CIV_RIVER, SAND, char_card, clay_tablet,  # noqa: E402
                        crown, mound_tomb, oracle_bone, papyrus, pyramid, spears, stylus, tablet_wedges,
                        temple_icon, world_map, ziggurat)

Q = json.loads((HERE / "script.json").read_text())["question"]
CIVS = ("egypt", "meso", "china")
SHORT = {"A": "huge tombs", "B": "religious rule", "C": "permanent peace", "D": "writing"}

if PORTRAIT:
    T = dict(lab_x=-3.13, lab_w=0.62, xs=(-1.93, -0.23, 1.47), col_w=1.66, res_x=2.6, res_w=0.56,
             head_y=4.62, stage_y=2.8, stage_h=2.5, cap=np.array([-0.3, 1.12, 0]), row_y0=0.38, row_step=0.7,
             row_h=0.62, mr=0.17)
    H = dict(title_y=4.95, map_w=6.4, map_c=np.array([-0.3, 3.05, 0]), cards=(np.array([-0.3, 0.75, 0]),
             np.array([-0.3, -0.85, 0])), card_w=6.2)
    NAMES = ("Egypt", "Mesopotamia", "China")
else:
    T = dict(lab_x=-4.95, lab_w=3.2, xs=(-1.75, 1.05, 3.85), col_w=2.7, res_x=5.95, res_w=1.1,
             head_y=3.32, stage_y=1.35, stage_h=2.5, cap=np.array([-4.95, 1.45, 0]), row_y0=-0.45, row_step=0.6,
             row_h=0.52, mr=0.2)
    H = dict(title_y=3.45, map_w=8.6, map_c=np.array([0.0, 1.0, 0]), cards=(np.array([-3.25, -1.85, 0]),
             np.array([3.25, -1.85, 0])), card_w=5.9)
    NAMES = ("ግብፅ · Egypt", "Mesopotamia", "ቻይና · China")
RIVERS = ("Nile", "Tigris–Euphrates", "Hwang Ho")


def tbox(s=1.0, color=INK):
    return RoundedRectangle(corner_radius=0.06, width=0.36, height=0.36, stroke_color=color, stroke_width=3,
                            fill_opacity=0).scale(s)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ table geometry
    def row_y(self, r):
        return T["row_y0"] - T["row_step"] * r

    def cell(self, r, j):
        return np.array([T["xs"][j], self.row_y(r), 0])

    def res(self, r):
        return np.array([T["res_x"], self.row_y(r), 0])

    def slot(self, j):
        return np.array([T["xs"][j], T["stage_y"] + 0.2, 0])

    def place(self, m, j, h=None, dx=0.0):
        h = h or T["stage_h"] - 0.65
        m.scale_to_fit_height(h)
        if m.width > T["col_w"] * 0.92:
            m.scale_to_fit_width(T["col_w"] * 0.92)
        return m.move_to(self.slot(j) + RIGHT * dx)

    def slabel(self, text, j, color, size=None):
        size = size or (18 if PORTRAIT else 22)
        t = am(text, size, color=color, weight=BOLD)
        fit(t, T["col_w"] - 0.1)
        return t.move_to([T["xs"][j], T["stage_y"] - T["stage_h"] / 2 + 0.14, 0]).set_z_index(6)

    def tick(self, kind, pt):
        r = T["mr"]
        if kind == "ok":
            m = check_mark(r=r)
        elif kind == "bad":
            m = x_mark(r=r)
        elif kind == "crown":
            m = crown(0.36 if PORTRAIT else 0.42)
        else:
            m = lat("?", 34 if PORTRAIT else 38, color=kind, weight=BOLD)
        return m.move_to(pt).set_z_index(10)

    def build_table(self):
        heads = VGroup()
        for j, (nm, col) in enumerate(zip(NAMES, CIV_COLORS)):
            t = am(nm, 20 if PORTRAIT else 26, color=col, weight=BOLD)
            fit(t, T["col_w"] - 0.1)
            if PORTRAIT:
                g = t
            else:
                g = VGroup(t, lat(RIVERS[j], 18, color=DIM)).arrange(DOWN, buff=0.08)
            heads.add(g.move_to([T["xs"][j], T["head_y"], 0]))
        res_h = lat("3/3", 20 if PORTRAIT else 24, color=DIM, weight=BOLD).move_to([T["res_x"], T["head_y"], 0])
        top = T["head_y"] + (0.3 if PORTRAIT else 0.42)
        bot = self.row_y(3) - T["row_h"] / 2 - 0.05
        bands = VGroup(*[Rectangle(width=T["col_w"] - 0.06, height=top - bot, fill_color=col, fill_opacity=0.07,
                                   stroke_width=0).move_to([x, (top + bot) / 2, 0]) for x, col in zip(T["xs"], CIV_COLORS)])
        left = T["lab_x"] - T["lab_w"] / 2
        right = T["res_x"] + T["res_w"] / 2
        rows = VGroup()
        for r, letter in enumerate("ABCD"):
            y = self.row_y(r)
            frame = RoundedRectangle(corner_radius=0.1, width=right - left, height=T["row_h"], stroke_color=DIM,
                                     stroke_width=2, fill_color=C_CARD, fill_opacity=0.55).move_to([(left + right) / 2, y, 0])
            lt = lat(letter, 28 if PORTRAIT else 30, color=C_ACCENT, weight=BOLD)
            if PORTRAIT:
                lab = lt.move_to([T["lab_x"], y, 0])
            else:
                lab = VGroup(lt, lat(SHORT[letter], 24, color=INK)).arrange(RIGHT, buff=0.25)
                lab.move_to([left + 0.25 + lab.width / 2, y, 0])
            boxes = VGroup(*[tbox(0.95 if PORTRAIT else 1.1, DIM).move_to(self.cell(r, j)) for j in range(3)])
            rbox = tbox(0.95 if PORTRAIT else 1.1, DIM).move_to(self.res(r))
            eq = lat("=", 24, color=DIM).move_to([(T["xs"][2] + T["col_w"] / 2 + T["res_x"] - T["res_w"] / 2) / 2 - 0.02, y, 0])
            rows.add(VGroup(frame, lab, boxes, rbox, eq))
        self.tb = dict(heads=heads, res_h=res_h, bands=bands, rows=rows, marks={}, cap=None, stage=VGroup())

    def table_in(self, rt):
        tb = self.tb
        self.play(FadeIn(tb["bands"]), LaggedStart(*[FadeIn(h, shift=DOWN * 0.15) for h in tb["heads"]], lag_ratio=0.2),
                  FadeIn(tb["res_h"]), LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in tb["rows"]], lag_ratio=0.12),
                  run_time=rt)

    def focus(self, r, rt=0.3):
        anims = []
        for k, row in enumerate(self.tb["rows"]):
            anims.append(row[0].animate.set_stroke(C_ACCENT if k == r else DIM, width=4 if k == r else 2))
        letter = "ABCD"[r]
        if PORTRAIT:
            cap = VGroup(lat(letter, 26, color=C_ACCENT, weight=BOLD), lat(Q["options"][letter], 24, color=INK))
            cap.arrange(RIGHT, buff=0.2)
            fit(cap, L["max_w"])
        else:
            cap = VGroup(lat(letter, 34, color=C_ACCENT, weight=BOLD), wrap(Q["options"][letter], 2.6, 26, weight=BOLD))
            cap.arrange(RIGHT, buff=0.25, aligned_edge=UP)
        cap.move_to(T["cap"])
        old = self.tb["cap"]
        if old is not None:
            anims.append(FadeOut(old, shift=UP * 0.2))
        anims.append(FadeIn(cap, shift=UP * 0.2))
        self.play(*anims, run_time=rt)
        if old is not None:
            self.remove(old)
        self.tb["cap"] = cap

    def put(self, r, j, kind, rt=0.3, sfx=True):
        """a mark into row r, column j (j = 3 → the result column)."""
        pt = self.res(r) if j == 3 else self.cell(r, j)
        m = self.tick(kind, pt)
        old = self.tb["marks"].get((r, j))
        if sfx:
            self.sfx("pop", -12 if kind != "bad" else -9)
        if old is not None:
            self.play(FadeOut(old, scale=1.4), FadeIn(m, scale=0.4), run_time=rt)
            self.remove(old)
        else:
            self.play(FadeIn(m, scale=0.4), run_time=rt)
        self.tb["marks"][(r, j)] = m
        return m

    def stage_add(self, *mobs):
        self.tb["stage"].add(*mobs)

    def stage_clear(self, rt=0.3):
        st = self.tb["stage"]
        if len(st):
            self.drop(*list(st), rt=rt)
        self.tb["stage"] = VGroup()

    # ------------------------------------------------------------------ hook
    def hook_card(self, icon, label):
        box = RoundedRectangle(corner_radius=0.18, width=H["card_w"], height=1.3, fill_color=C_CARD, fill_opacity=1,
                               stroke_color=DIM, stroke_width=2.5)
        icon.scale_to_fit_height(0.85)
        t = lat(label, 30, color=INK, weight=BOLD)
        boxes = VGroup(*[tbox(1.15, col) for col in CIV_COLORS]).arrange(RIGHT, buff=0.18)
        inner = VGroup(icon, t, boxes).arrange(RIGHT, buff=0.35)
        fit(inner, H["card_w"] - 0.4)
        return VGroup(box, inner.move_to(box))

    def civ_pin(self, m, key, j, side):
        col = CIV_COLORS[j]
        d = Dot(m.ll(*CIV_LL[key]), radius=0.09, color=col, stroke_color=BG, stroke_width=2).set_z_index(6)
        ring = Circle(radius=0.2, color=col, stroke_width=3).move_to(d).set_z_index(6)
        t = lat(("Egypt", "Mesopotamia", "China")[j], 20 if PORTRAIT else 24, color=col, weight=BOLD)
        lbl = VGroup(BackgroundRectangle(t, color=BG, fill_opacity=0.75, buff=0.05), t).next_to(d, side, buff=0.12)
        return VGroup(ring, d, lbl.set_z_index(6))

    def beat_hook(self, c):
        title = am("ሶስቱም የጋሩት ምንድን ነው?", L["title"] - 12, weight=BOLD).move_to([L["cx"], H["title_y"], 0])
        fit(title)
        m = world_map(H["map_w"], H["map_c"])
        rivers = VGroup()
        for j, key in enumerate(CIVS):
            for rk in CIV_RIVER[key]:
                rivers.add(m.rivers[rk].set_stroke(CIV_COLORS[j], 4 if PORTRAIT else 5))
        pins = [self.civ_pin(m, "egypt", 0, DOWN), self.civ_pin(m, "meso", 1, UP), self.civ_pin(m, "china", 2, DOWN)]
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(m), run_time=min(0.6, c.t(0.08)))
        self.play(Create(rivers), LaggedStart(*[FadeIn(p, scale=0.5) for p in pins], lag_ratio=0.3),
                  run_time=c.t(0.16))
        c1 = self.hook_card(pyramid(), "huge tombs ?").move_to(H["cards"][0])
        c2 = self.hook_card(papyrus(), "writing ?").move_to(H["cards"][1])
        c.until(self.at(c, "ግዙፍ"))
        self.sfx("pop", -10)
        self.play(FadeIn(c1, shift=UP * 0.3), run_time=c.t(0.1))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(c2, shift=UP * 0.3), run_time=c.t(0.1))
        self.play(*[Indicate(p[0], color=WHITE, scale_factor=1.4) for p in pins], Wiggle(c1, scale_value=1.04),
                  Wiggle(c2, scale_value=1.04), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, m, rivers, *pins, c1, c2)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ ግዙፍ", "ቢ የሃይማኖት", "ሲ ዘላቂ", "ዲ የጽሑፍ")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(SAND, width=5), A[2].animate.set_color(SAND), run_time=c.t(0.08))
        chip = self.row_chip(0, [pyramid(0.22), am("ፒራሚዶች · pyramids", 22 if PORTRAIT else 24, color=SAND, weight=BOLD)],
                             color=SAND)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        grp = self.q_hl if len(self.q_hl) else VGroup(self.q_stem)
        box = self.hl_boxes(grp, C_ACC)
        self.sfx("pop", -10)
        self.play(Create(box), grp.animate.set_color(C_ACC), run_time=c.t(0.1))
        self.play(Indicate(grp, color=C_ACC, scale_factor=1.2), Wiggle(box), run_time=max(1 / 30, c.left(0.6)))
        self.trap_bits = VGroup(chip, box)

    def hl_boxes(self, parts, color):
        out = VGroup()
        for p in parts:
            b = SurroundingRectangle(p, color=color, buff=0.06, corner_radius=0.06)
            out.add(b.stretch_to_fit_width(p.width + 0.08))
        return out

    def hl_common(self, c, frac=0.25):
        """'in common' may wrap over two lines: one tight box per piece (not one box around the whole stem)."""
        parts = self.q_hl if len(self.q_hl) else VGroup(self.q_stem)
        boxes = self.hl_boxes(parts, C_BAD)
        self.sfx("pop", -10)
        self.play(Create(boxes), *[p.animate.scale(1.2) for p in parts], run_time=c.t(frac * 0.5))
        self.play(*[p.animate.scale(1 / 1.2) for p in parts], Wiggle(boxes), run_time=c.left(0.7))
        self.not_box = boxes

    def reset_card(self):
        A = self.opts[0]
        A[0].set_stroke(DIM, width=2.5)
        A[2].set_color(INK)

    # ------------------------------------------------------------------ the rule: ✓ ✓ ✓ = ✓, one ✗ breaks it
    def beat_rule(self, c):
        self.build_table()
        self.table_in(c.t(0.16))
        toks = VGroup()
        for j, col in enumerate(CIV_COLORS):
            sq = RoundedRectangle(corner_radius=0.16, width=1.0, height=1.0, stroke_color=col, stroke_width=5,
                                  fill_color=col, fill_opacity=0.12).move_to(self.slot(j))
            toks.add(sq)
        rsq = RoundedRectangle(corner_radius=0.16, width=0.9 if PORTRAIT else 1.0, height=1.0, stroke_color=INK,
                               stroke_width=4).move_to([T["res_x"], T["stage_y"] + 0.2, 0])
        eqs = VGroup(*[lat(s, 36, color=DIM, weight=BOLD) for s in ("+", "+", "=")])
        for k, e in enumerate(eqs):
            x = (T["xs"][k] + T["xs"][k + 1]) / 2 if k < 2 else (T["xs"][2] + T["res_x"]) / 2 + 0.1
            e.move_to([x, T["stage_y"] + 0.2, 0])
        cap = am("in common = ሶስቱም", 22 if PORTRAIT else 26, color=C_ACC, weight=BOLD)
        if PORTRAIT:
            cap.move_to(T["cap"])
        else:
            cap.move_to(T["cap"])
            fit(cap, T["lab_w"])
        self.play(FadeIn(toks), FadeIn(rsq), FadeIn(eqs), FadeIn(cap), run_time=c.t(0.08))
        marks = VGroup()
        for j in range(3):
            m = check_mark(r=0.3).move_to(toks[j]).set_z_index(10)
            marks.add(m)
            self.sfx("pop", -12)
            self.play(FadeIn(m, scale=0.4), run_time=c.t(0.05))
        res = check_mark(r=0.32).move_to(rsq).set_z_index(10)
        self.sfx("ding", -12)
        self.play(FadeIn(res, scale=0.4), Flash(rsq, color=C_GOOD, line_length=0.2), run_time=c.t(0.07))
        c.until(self.at(c, "አንዱ ላይ"))
        bad = x_mark(r=0.3).move_to(toks[1]).set_z_index(10)
        self.sfx("pop", -8)
        self.play(FadeOut(marks[1], scale=1.4), FadeIn(bad, scale=0.4), toks[1].animate.set_stroke(C_BAD),
                  run_time=c.t(0.07))
        c.until(self.at(c, "ምርጫው"))
        res2 = x_mark(r=0.32).move_to(rsq).set_z_index(10)
        self.sfx("pop", -6)
        self.play(FadeOut(res, scale=1.4), FadeIn(res2, scale=0.4), rsq.animate.set_stroke(C_BAD), run_time=c.t(0.07))
        self.play(Wiggle(VGroup(rsq, res2), scale_value=1.15, rotation_angle=0.08 * TAU), run_time=max(1 / 30, c.left(0.7)))
        self.stage_add(toks, rsq, eqs, marks[0], marks[2], bad, res2, cap)

    # ------------------------------------------------------------------ A: tombs
    def beat_tombs(self, c, fast=False):
        self.stage_clear(c.t(0.04))
        self.focus(0, c.t(0.05))
        pyr = self.place(pyramid(), 0, h=1.25 if PORTRAIT else 1.5)
        l0 = self.slabel("pyramid · ፒራሚድ", 0, C_EG)
        self.sfx("whoosh", -14)
        self.play(GrowFromEdge(pyr, DOWN), FadeIn(l0), run_time=c.t(0.08 if fast else 0.1))
        self.put(0, 0, "ok", c.t(0.04))
        if not fast:
            c.until(self.at(c, "ቻይናም"))
        mt = self.place(mound_tomb(), 2, h=1.0 if PORTRAIT else 1.2)
        l2 = self.slabel("royal tomb · መቃብር", 2, C_CN)
        self.play(GrowFromEdge(mt, DOWN), FadeIn(l2), run_time=c.t(0.08 if fast else 0.1))
        self.put(0, 2, "ok", c.t(0.04))
        if not fast:
            c.until(self.at(c, "ሜሶፖታሚያ ግን"))
        zg = self.place(ziggurat(), 1, h=1.45 if PORTRAIT else 1.7)
        l1 = self.slabel("ziggurat · ዚጉራት", 1, C_ME)
        self.play(GrowFromEdge(zg, DOWN), FadeIn(l1), run_time=c.t(0.08 if fast else 0.1))
        self.put(0, 1, C_ME, c.t(0.04))
        if not fast:
            self.play(Wiggle(self.tb["marks"][(0, 1)]), run_time=max(1 / 30, c.left(0.6)))
        self.stage_add(pyr, mt, zg, l0, l1, l2)
        self.zig, self.zig_lab = zg, l1

    def beat_ziggurat(self, c, start=0.0):
        zg, l1 = self.zig, self.zig_lab
        shrine = zg[-1]
        ring = SurroundingRectangle(shrine, color=C_ACC, buff=0.07, corner_radius=0.06).set_z_index(7)
        self.sfx("pop", -10)
        self.play(Create(ring), shrine.animate.set_color(C_ACC), run_time=c.t(0.08))
        tl = self.slabel("temple · ቤተ መቅደስ", 1, C_ACC)
        self.play(ReplacementTransform(l1, tl), run_time=c.t(0.08))
        ne = VGroup(lat("≠", 34, color=C_BAD, weight=BOLD), am("tomb", 22, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.08)
        if PORTRAIT:
            ne.scale(0.8)
        ne.next_to(ring, RIGHT if not PORTRAIT else UP, buff=0.12).set_z_index(8)
        plate = BackgroundRectangle(ne, color=BG, fill_opacity=0.85, buff=0.05).set_z_index(7)
        self.sfx("pop", -8)
        self.play(FadeIn(plate), FadeIn(ne, scale=0.5), run_time=c.t(0.08))
        self.put(0, 1, "bad", c.t(0.06))
        c.until(self.at(c, "ስለዚህ") if start == 0 else start)
        self.put(0, 3, "bad", c.t(0.06))
        self.play(Wiggle(self.tb["marks"][(0, 3)], scale_value=1.3), self.tb["rows"][0][0].animate.set_stroke(C_BAD, 3),
                  run_time=max(1 / 30, c.left(0.6)))
        self.tb["stage"].remove(l1)
        self.stage_add(ring, tl, plate, ne)

    # ------------------------------------------------------------------ B: religious rule
    def beat_religion(self, c):
        self.stage_clear(c.t(0.04))
        self.focus(1, c.t(0.05))
        temples = VGroup(*[self.place(temple_icon(1.0, "#94A3B8"), j, h=0.9 if PORTRAIT else 1.1) for j in range(3)])
        rl = VGroup(*[self.slabel("religion · ሃይማኖት", j, "#CBD5E1") for j in range(3)])
        c.until(self.at(c, "ሃይማኖት"))
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in temples], lag_ratio=0.2), FadeIn(rl),
                  run_time=c.t(0.14))
        c.until(self.at(c, "ዋና ገዢዎቹ"))
        crowns = VGroup()
        for j, col in enumerate(CIV_COLORS):
            cr = crown(1.0, col)
            cr.scale_to_fit_width(0.8 if PORTRAIT else 1.0).move_to(temples[j].get_center() + DOWN * 0.3).set_z_index(5)
            crowns.add(cr)
        kl = VGroup(*[self.slabel(t, j, CIV_COLORS[j]) for j, t in enumerate(("pharaoh · ፈርዖን", "king · ንጉሥ", "king · ንጉሥ"))])
        self.sfx("pop", -10)
        self.play(temples.animate.shift(UP * 0.3).set_opacity(0.3),
                  LaggedStart(*[FadeIn(cr, scale=0.4) for cr in crowns], lag_ratio=0.2),
                  ReplacementTransform(rl, kl), run_time=c.t(0.14))
        for j in range(3):
            self.put(1, j, "crown", min(0.3, c.left(0.15)), sfx=(j == 0))
        self.put(1, 3, "bad", min(0.35, c.left(0.3)))
        self.wait(max(0, c.left(0.2)))
        self.stage_add(temples, crowns, kl)

    # ------------------------------------------------------------------ C: permanent peace?
    def beat_war(self, c):
        self.stage_clear(c.t(0.04))
        self.focus(2, c.t(0.05))
        c.until(self.at(c, "ሶስቱም ግን"))
        sp = VGroup(*[self.place(spears(), j, h=1.05 if PORTRAIT else 1.35) for j in range(3)])
        wl = VGroup(*[self.slabel("war · ጦርነት", j, CIV_COLORS[j]) for j in range(3)])
        for j in range(3):
            self.sfx("whoosh", -14)
            self.play(FadeIn(sp[j], scale=1.4), FadeIn(wl[j]), Flash(sp[j][1], color=C_BAD, line_length=0.25),
                      run_time=c.t(0.07))
            self.put(2, j, "bad", c.t(0.04), sfx=False)
        self.put(2, 3, "bad", c.t(0.05))
        self.play(Wiggle(self.tb["marks"][(2, 3)], scale_value=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.stage_add(sp, wl)

    # ------------------------------------------------------------------ D: writing in all three
    def beat_egypt(self, c, fast=False):
        if not fast:
            self.stage_clear(c.t(0.04))
            self.focus(3, c.t(0.05))
        pap = self.place(papyrus(), 0, h=1.35 if PORTRAIT else 1.75)
        signs = pap[-1]
        for s in signs:
            s.set_opacity(0)
        self.play(FadeIn(VGroup(*pap[:-1]), shift=UP * 0.15), run_time=c.t(0.04 if fast else 0.08))
        if not fast:
            c.until(self.at(c, "ሃይሮግሊፍ"))
        lab = self.slabel("hieroglyphs", 0, C_EG)
        self.sfx("sparkle", -14)
        for s in signs:
            s.set_opacity(1)
        self.play(LaggedStart(*[Create(s) for s in signs], lag_ratio=0.35), FadeIn(lab), run_time=c.t(0.1 if fast else 0.25))
        if not fast:
            c.until(self.at(c, "በድንጋይና"))
        self.put(3, 0, "ok", c.t(0.03 if fast else 0.05))
        self.stage_add(pap, lab)

    def beat_meso(self, c, fast=False):
        s = 0.62 if PORTRAIT else 0.85
        tab = clay_tablet(s).move_to(self.slot(1) + DOWN * 0.05)
        wedges = tablet_wedges(tab, s)
        sty = stylus(0.6 if PORTRAIT else 0.75).rotate(-0.5, about_point=ORIGIN).set_z_index(9)
        self.play(FadeIn(tab, shift=UP * 0.15), run_time=c.t(0.04 if fast else 0.06))
        if fast:
            self.play(LaggedStart(*[FadeIn(w, scale=0.3) for w in wedges], lag_ratio=0.1), run_time=c.t(0.08))
        else:
            c.until(self.at(c, "በሸምበቆ"))
            tip0 = wedges[0][0].get_center()
            sty.shift(tip0 + RIGHT * 0.45 + UP * 0.15 - sty[1].get_vertices()[0])
            self.play(FadeIn(sty, shift=DL * 0.3), run_time=c.t(0.06))
            c.until(self.at(c, "የሽብልቅ"))
            n_press = 5
            per = max(0.2, min(0.45, c.left(0.55) / n_press))
            for w in wedges[:n_press]:
                tip = w[0].get_center()
                off = tip - sty[1].get_vertices()[0]
                self.play(sty.animate.shift(off + UR * 0.05), run_time=per * 0.5)
                self.sfx("tick", -18)
                self.play(sty.animate.shift(DL * 0.05), FadeIn(w, scale=0.5), run_time=per * 0.5)
            self.play(LaggedStart(*[FadeIn(w, scale=0.3) for w in wedges[n_press:]], lag_ratio=0.12),
                      sty.animate.shift(UR * 0.5).set_opacity(0.0), run_time=max(1 / 30, c.left(0.35)))
            self.remove(sty)
        lab = self.slabel("cuneiform", 1, C_ME)
        self.play(FadeIn(lab), run_time=min(0.3, c.left(0.3)))
        self.put(3, 1, "ok", min(0.3, c.left(0.5)))
        self.stage_add(tab, wedges, lab)

    def beat_china(self, c, fast=False):
        cw = T["col_w"]
        ob = oracle_bone()
        ob.scale_to_fit_height(1.45 if PORTRAIT else 1.8)
        ob.move_to(self.slot(2) + LEFT * cw * 0.2)
        body, cracks, signs = ob
        self.play(FadeIn(body, shift=UP * 0.15), run_time=c.t(0.04 if fast else 0.06))
        if not fast:
            c.until(self.at(c, "በአጥንት"))
        self.sfx("pop", -14)
        self.play(Create(cracks), Flash(cracks[1], color="#F97316", line_length=0.15, num_lines=8), run_time=c.t(0.05 if fast else 0.07))
        lab = self.slabel("oracle bone", 2, C_CN)
        self.play(LaggedStart(*[Create(sg) for sg in signs], lag_ratio=0.3), FadeIn(lab), run_time=c.t(0.08 if fast else 0.16))
        extra = VGroup()
        if not fast:
            c.until(self.at(c, "የዛሬው"))
            card = char_card("日", 0.42 if PORTRAIT else 0.55).move_to(self.slot(2) + RIGHT * cw * 0.3 + DOWN * 0.15)
            arr = Arrow(signs[0].get_right(), card.get_left(), buff=0.08, color=C_CN, stroke_width=4,
                        max_tip_length_to_length_ratio=0.3)
            self.sfx("ding", -12)
            self.play(Indicate(signs[0], color=C_ACC, scale_factor=1.4), run_time=c.t(0.06))
            self.play(GrowArrow(arr), FadeIn(card, shift=RIGHT * 0.2), run_time=c.t(0.1))
            extra.add(arr, card)
        self.put(3, 2, "ok", min(0.35, c.left(0.4)))
        if not fast:
            self.wait(max(0, c.left(0.2)))
        self.stage_add(ob, lab, extra)

    def beat_table(self, c):
        rows = self.tb["rows"]
        marks = self.tb["marks"]
        dim = [rows[k] for k in range(3)] + [marks[k] for k in marks if k[0] < 3]
        self.play(*[m.animate.set_opacity(0.4) for m in dim], self.tb["cap"].animate.set_opacity(0.0),
                  run_time=c.t(0.1))
        n = ValueTracker(0)
        ro = self.readout("", n, "/ 3", decimals=0, color=C_GOOD, size=40 if PORTRAIT else 48)
        ro.move_to(T["cap"])
        self.add(ro)
        c.until(self.at(c, "ለሶስቱም"))
        for j in range(3):
            self.sfx("pop", -12)
            self.play(Indicate(marks[(3, j)], color=C_ACC, scale_factor=1.5), n.animate.set_value(j + 1),
                      run_time=c.t(0.08))
        c.until(self.at(c, "ዲ ብቻ"))
        self.put(3, 3, "ok", c.t(0.07))
        self.sfx("sparkle", -8)
        self.play(rows[3][0].animate.set_stroke(C_GOOD, 5), Flash(marks[(3, 3)], color=C_GOOD, line_length=0.3, num_lines=14),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok compressions
    def beat_tt_rule(self, c):
        self.build_table()
        self.table_in(c.t(0.08))
        self.beat_tombs(c, fast=True)
        c.until(self.at(c, "የሜሶፖታሚያ"))
        self.beat_ziggurat(c, start=self.at(c, "ቤተ መቅደስ"))

    def beat_tt_write(self, c):
        self.stage_clear(c.t(0.03))
        self.focus(3, c.t(0.04))
        c.until(self.at(c, "ሃይሮግሊፍ"))
        self.beat_egypt(c, fast=True)
        c.until(self.at(c, "ኪዩኒፎርም"))
        self.beat_meso(c, fast=True)
        c.until(self.at(c, "በአጥንት"))
        self.beat_china(c, fast=True)
        self.put(3, 3, "ok", min(0.3, c.left(0.5)))
        self.play(Flash(self.tb["marks"][(3, 3)], color=C_GOOD, line_length=0.25), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_others(self, c):
        self.play(self.tb["cap"].animate.set_opacity(0), run_time=c.t(0.04))
        for k in (1, 2):
            self.tb["rows"][k][0].set_stroke(C_ACCENT, 3)
        for j in range(3):
            self.put(1, j, "crown", c.t(0.05), sfx=(j == 0))
        self.put(1, 3, "bad", c.t(0.05))
        c.until(self.at(c, "ሶስቱም"))
        for j in range(3):
            self.put(2, j, "bad", c.t(0.05), sfx=(j == 0))
        self.put(2, 3, "bad", c.t(0.05))
        self.play(Wiggle(VGroup(self.tb["marks"][(1, 3)], self.tb["marks"][(2, 3)]), scale_value=1.2),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = VGroup(lat("in common", 32, color=C_ACC, weight=BOLD), lat("=", 32, color=DIM),
                    *[check_mark(r=0.2) for _ in range(3)]).arrange(RIGHT, buff=0.22)
        l2 = VGroup(x_mark(r=0.2), am("አንዱ ላይ ቢወድቅ → ውድቅ", 30, color=INK)).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "በጋራ"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "አንዱ ላይ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Wiggle(content[2][0], scale_value=1.3), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}
WHY = {"A": "Mesopotamia → temple", "B": "ገዢዎቹ ነገሥታት · kings", "C": "ጦርነቶች · wars"}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("in", "common"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "የጥንቷ"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "በጋራ"))
            self.hl_common(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.drop(getattr(self, "not_box", None), rt=0.2)
            self.beat_trap(c)
        with self.cue("rule") as c:
            self.clear(c.t(0.05))
            self.beat_rule(c)
        with self.cue("tombs") as c:
            self.beat_tombs(c)
        with self.cue("ziggurat") as c:
            self.beat_ziggurat(c)
        with self.cue("religion") as c:
            self.beat_religion(c)
        with self.cue("war") as c:
            self.beat_war(c)
        with self.cue("egypt") as c:
            self.beat_egypt(c)
        with self.cue("meso") as c:
            self.beat_meso(c)
        with self.cue("china") as c:
            self.beat_china(c)
        with self.cue("table") as c:
            self.beat_table(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.q_hl.set_color(C_BAD)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.5)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ግብፅ → hieroglyphs",
                                "Mesopotamia → cuneiform",
                                "ቻይና → oracle-bone script"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "ክርስትና በአክሱም")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("in", "common"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "በጋራ"))
            self.play(Indicate(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC, scale_factor=1.15),
                      run_time=c.t(0.08))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_rule") as c:
            self.clear(c.t(0.04))
            self.beat_tt_rule(c)
        with self.cue("tt_write") as c:
            self.beat_tt_write(c)
        with self.cue("tt_others") as c:
            self.beat_tt_others(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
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
