"""2017 E.C. SAT · Question 10 — synonym: SUBORDINATE  (answer B, Inferior).

The stem is one word: the kit's question card spells out the section instruction (SYNONYM · choose the word closest
in meaning) above a big SUBORDINATE. The keyed answer B only works as a synonym item (see question.md). What it shows:
  * HOOK: "SUBORDINATE" with two neutral tags Inferior? / Superior?. Hook 2: both are options; one is the SAME (≈),
    one the OPPOSITE (↔): dashed lines cross from both tags to both pills — which goes where? (nothing decided).
  * TRAP: C Superior lit in yellow; Q8 and Q9 asked for opposites, but Superior is the opposite of SUBORDINATE and this
    item asks for the closest word.
  * SPLIT: SUBORDINATE breaks into SUB (sky: under · below, a dot under a level line) + ORDIN (amber: order · rank,
    numbered steps) + -ATE (dim: a suffix).
  * MEANING: SUB + ORDIN + ATE = SUBORDINATE = በደረጃ ዝቅ ያለ · የበታች (lower in rank), the lowest step lit.
  * EXAMPLE: an org chart — the manager gives tasks to three workers: "The manager gave tasks to the subordinates."
  * RANK LADDER (live readout "ደረጃ · rank"): a 5-rung ladder; SUPERIOR on the top rung, the probe slides down to
    rung 1 where SUBORDINATE and INFERIOR stand side by side (=); ↔ opposite between top and bottom.
  * RETAINER: a figure with a lord's banner = servant / follower of a noble; it is ONE kind of lower-ranked person
    inside the wide box "all lower ranks" → narrow.
Colours: SUBORDINATE fuchsia · SUB / the low end sky · ORDIN / rank amber · Superior orange · Inferior teal ·
Retainer lavender · Soldier lime · trap yellow · fails red · fits green (after the reveal only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import ladder, person, stairs, under_icon  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#E879F9"     # SUBORDINATE — fuchsia (the kit's colour for the one-word stem)
C_SUB = "#38BDF8"      # SUB = under · below, the low end of the ladder — sky
C_ORD = "#FBBF24"      # ORDIN = order · rank — amber
C_SUP = "#FB923C"      # Superior (the top) — orange
C_INF = "#2DD4BF"      # Inferior — teal
C_RET = "#C4B5FD"      # Retainer — lavender
C_SOL = "#A3E635"      # Soldier — lime

_vs.SUB_COLOURS += [(r"SUBORDINATE|subordinates", C_WORD), (r"\bSUB\b", C_SUB), (r"\bORDIN\b", C_ORD),
                    (r"SUPERIOR|Superior", C_SUP), (r"INFERIOR|Inferior", C_INF), (r"Retainer", C_RET),
                    (r"Soldier", C_SOL)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.4), tsz=72, tags=((L["cx"] - 1.6, 2.7), (L["cx"] + 1.6, 2.7)), tagsz=30,
             qm=(L["cx"], 1.2),
             # split (TikTok)
             w0=(L["cx"], 4.3), wsz=60, wy=4.3, icon_y=2.85, lab_y=1.95, ttres_y=-0.55)
    LD = dict(x=L["cx"] - 2.15, yc=1.4, h=4.9, w=0.9, off=0.45, psz=26, ro=(L["cx"] + 0.6, 4.75))
else:
    M = dict(title=(0.0, 2.35), tsz=110, tags=((-4.3, 0.35), (4.3, 0.35)), tagsz=40,
             qm=(0.0, -1.85), dirs=((0.0, 0.85), (0.0, -0.45)), psz=34,
             w0=(0.0, 2.4), wsz=96, wy=2.4, icon_y=0.6, lab_y=-0.35, ttres_y=-2.0)
    LD = dict(x=-4.4, yc=0.05, h=4.2, w=1.1, off=0.6, psz=30, ro=(-4.6, 3.1))


def P(xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(s):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in s)


def txt(s, size, color=INK, weight=BOLD):
    return (am if is_am(s) else lat)(s, size, color=color, weight=weight)


def pill(parts, color, size=26, fill=BG):
    items = [p if isinstance(p, Mobject) else txt(p, size, color) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=0.15)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.4, height=t.height + 0.28, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def neutral_tag(text, size):
    t = lat(text, size, color=INK, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.6, height=t.height + 0.4, stroke_color=INK,
                           stroke_width=3, fill_color=C_CARD, fill_opacity=1)
    return VGroup(box, t.move_to(box))


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q10"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def set_onsets(self, c, markers):
        """the narration's own pauses are not reliably detectable in this voice: lock kit beats to the words."""
        c.onsets = [self.at(c, m) for m in markers]

    # ------------------------------------------------------------------ question card (kit: one-word synonym stem)
    def build_question(self, q, highlight=()):
        card = super().build_question(q, highlight=())
        self.q_hl.set_color(C_WORD)
        self.q_instr, self.q_word = self.q_stem[0], self.q_stem[1]
        self.q_chip, ins = self.q_instr[0], self.q_instr[1]
        ins.src = "Choose the word closest in meaning to:"
        cl = find_word(ins, "closest")
        self.q_close = cl if cl is not None else ins
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        title = lat("SUBORDINATE", M["tsz"], color=C_WORD, weight=BOLD)
        fit(title, L["max_w"])
        title.move_to(P(M["title"]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), run_time=c.t(0.1))
        ti, ts = neutral_tag("Inferior?", M["tagsz"]), neutral_tag("Superior?", M["tagsz"])
        ti.move_to(P(M["tags"][0]))
        ts.move_to(P(M["tags"][1]))
        qm = lat("?", 84 if PORTRAIT else 100, color=C_ACC, weight=BOLD).move_to(P(M["qm"]))
        c.until(self.at(c, "ኢንፊሪየር"))
        self.sfx("pop", -10)
        self.play(FadeIn(ti, shift=UP * 0.3), run_time=0.35)
        c.until(self.at(c, "ሱፒሪየር"))
        self.sfx("pop", -10)
        self.play(FadeIn(ts, shift=UP * 0.3), FadeIn(qm, scale=0.5), run_time=0.35)
        self.play(Wiggle(qm, scale_value=1.25), run_time=max(1 / 30, c.left(0.7)))
        self.title_w, self.tags, self.hook_qm = title, (ti, ts), qm
        self.hook = VGroup(title, ti, ts, qm)

    def beat_hook2(self, c):
        """both are options: one is the same (≈), one the opposite (↔) — which goes where? (nothing decided)"""
        ti, ts = self.tags
        sz = M["psz"]
        both = am("ሁለቱም በአማራጮቹ ውስጥ · both are options", sz - 8, color=DIM, weight=BOLD)
        both.next_to(self.title_w, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(both, shift=UP * 0.1), Circumscribe(ti, color=C_ACC, buff=0.06),
                  Circumscribe(ts, color=C_ACC, buff=0.06), run_time=max(0.4, c.t(0.08)))
        d1 = pill([lat("≈", sz, color=INK, weight=BOLD), am("ተመሳሳይ · same", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD)
        d2 = pill([lat("↔", sz, color=INK, weight=BOLD), am("ተቃራኒ · opposite", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD)
        d1.move_to(P(M["dirs"][0]))
        d2.move_to(P(M["dirs"][1]))
        links = VGroup()
        for d in (d1, d2):
            for t, side in ((ti, RIGHT), (ts, LEFT)):
                a = t.get_right() if side is RIGHT else t.get_left()
                b = d.get_left() if side is RIGHT else d.get_right()
                links.add(DashedLine(a, b, dash_length=0.12, color=DIM, stroke_width=3))
        c.until(self.at(c, "ተመሳሳይ"))
        self.sfx("pop", -12)
        self.play(FadeIn(d1, shift=UP * 0.2), Create(links[0:2]), run_time=0.45)
        c.until(self.at(c, "ተቃራኒ"))
        self.sfx("pop", -12)
        self.play(FadeIn(d2, shift=UP * 0.2), Create(links[2:4]), run_time=0.45)
        c.until(self.at(c, "ጥያቄው"))
        self.sfx("boing", -10)
        self.play(Circumscribe(d1, color=C_ACC, buff=0.08), Circumscribe(d2, color=C_ACC, buff=0.08),
                  run_time=0.6)
        self.play(Wiggle(self.hook_qm), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(both, d1, d2, links)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_word, scale=1.4), run_time=0.5)
        c.until(self.at(c, "በትርጉም"))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=DOWN * 0.1), run_time=0.5)
        c.until(self.at(c, "የሚቀርበውን"))
        self.play(Circumscribe(self.q_close, color=C_ACC, buff=0.06), self.q_close.animate.set_color(C_ACC),
                  run_time=max(0.3, c.left(0.6)))

    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        C = self.opts[2]
        self.sfx("pop", -12)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), C[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "ባለፉት"))
        chip = self.row_chip(2, [lat("Q8 · Q9:", 22, color=DIM, weight=BOLD), lat("↔", 26, color=INK, weight=BOLD),
                                 am("ተቃራኒ ፈልገን ነበር", 20, color=INK, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ሱፒሪየር ግን"))
        chip2 = self.row_chip(2, [lat("SUPERIOR", 22, color=C_SUP, weight=BOLD), lat("↔", 26, color=INK, weight=BOLD),
                                  lat("SUBORDINATE", 22, color=C_WORD, weight=BOLD)], color=C_ACC)
        self.sfx("boing", -12)
        self.play(FadeOut(chip), FadeIn(chip2, shift=LEFT * 0.2), Circumscribe(self.q_word, color=C_ACC, buff=0.1),
                  run_time=0.55)
        c.until(self.at(c, "ተቃራኒ ነው"))
        q = lat("?", 40, color=C_BAD, weight=BOLD).next_to(chip2, LEFT, buff=0.2).set_z_index(13)
        self.play(Circumscribe(self.q_chip, color=C_ACC, buff=0.06), Circumscribe(self.q_close, color=C_ACC, buff=0.06),
                  FadeIn(q, scale=0.4), run_time=0.6)
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ split: SUB + ORDIN + ATE
    def beat_split(self, c, quick=False):
        word = lat("SUBORDINATE", M["wsz"], color=C_WORD, weight=BOLD).move_to(P(M["w0"]))
        fit(word, L["max_w"])
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=1.2), run_time=0.4 if quick else c.t(0.06))
        parts = [word[0:3], word[3:8], word[8:11]]
        cols = (C_SUB, C_ORD, DIM)
        if not quick:
            c.until(self.at(c, "እንክፈለው"))
        tiles = VGroup(*[RoundedRectangle(corner_radius=0.14, width=p.width + 0.45, height=word.height + 0.45,
                                          stroke_color=col, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
                         for p, col in zip(parts, cols)])
        pls = [lat("+", 44 if PORTRAIT else 60, color=INK, weight=BOLD) for _ in range(2)]
        row = VGroup(tiles[0], pls[0], tiles[1], pls[1], tiles[2]).arrange(RIGHT, buff=0.22 if PORTRAIT else 0.45)
        k = min(1.0, L["max_w"] / row.width)
        row.scale(k).move_to([L["cx"], M["wy"], 0])
        tiles.set_z_index(-1)
        self.sfx("pop", -10)
        self.play(*[p.animate.set_color(col).scale(k).move_to(b) for p, b, col in zip(parts, tiles, cols)],
                  *[FadeIn(b) for b in tiles], *[FadeIn(p) for p in pls], run_time=0.55)
        sz = 26 if PORTRAIT else 34
        icons = [under_icon(0.7 if PORTRAIT else 0.95, C_SUB), stairs(0.85 if PORTRAIT else 1.15, C_ORD)]
        labs = [VGroup(am("በታች", sz + 4, color=C_SUB, weight=BOLD), lat("under · below", sz - 8, color=DIM)),
                VGroup(am("ደረጃ", sz + 4, color=C_ORD, weight=BOLD), lat("order · rank", sz - 8, color=DIM))]
        if not PORTRAIT:
            labs[0].add(lat("submarine · subway", sz - 10, color=INK, weight=BOLD, t2c={"sub": C_SUB}))
            labs[1].add(lat("1st · 2nd · 3rd = ordinal", sz - 10, color=INK, weight=BOLD, t2c={"ordin": C_ORD}))
        ate = VGroup(lat("-ATE", sz - 6, color=DIM, weight=BOLD), am("ቅጥያ · suffix", sz - 12, color=DIM))
        for k_, g in enumerate(labs):
            icons[k_].move_to([tiles[k_].get_x(), M["icon_y"], 0])
            g.arrange(DOWN, buff=0.08)
            g.move_to([tiles[k_].get_x(), 0, 0]).align_to(UP * M["lab_y"], UP)
        ate.arrange(DOWN, buff=0.06).move_to([tiles[2].get_x(), M["icon_y"], 0])
        self.split_parts = dict(word=word, parts=parts, tiles=tiles, icons=icons, labs=labs)
        marks = ("ሰብ፣", "ኦርዲን") if not quick else ("ሰብ", None)
        shown = VGroup()
        for k_, (ic, lab, col, mk) in enumerate(zip(icons, labs, cols, marks)):
            if mk is not None:
                c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(ic, scale=0.6), FadeIn(lab, shift=UP * 0.15), tiles[k_].animate.set_stroke(col, 6),
                      run_time=0.4)
            shown.add(ic, lab)
        self.play(FadeIn(ate), run_time=0.3)
        if not quick:
            self.play(Circumscribe(shown, color=C_ACC, buff=0.15), run_time=max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ meaning: lower in rank
    def beat_meaning(self, c):
        sz = 34 if PORTRAIT else 42
        eq = VGroup(pill(["SUB"], C_SUB, sz), lat("+", sz, weight=BOLD), pill(["ORDIN"], C_ORD, sz),
                    lat("+", sz, weight=BOLD), pill(["ATE"], DIM, sz), lat("=", sz, weight=BOLD),
                    lat("SUBORDINATE", sz + 4, color=C_WORD, weight=BOLD)).arrange(RIGHT, buff=0.22)
        fit(eq)
        eq.move_to([L["cx"], 2.55, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(eq, shift=DOWN * 0.2), run_time=c.t(0.1))
        st = stairs(2.0, C_ORD).move_to([-4.3, -0.35, 0])
        low = st[0]
        c.until(self.at(c, "በደረጃ"))
        res = pill(["SUBORDINATE", "=", "በደረጃ ዝቅ ያለ"], C_WORD, sz - 4)
        fit(res, 6.8)
        res.move_to([1.7, 1.0, 0])
        arr = Arrow(low.get_top() + UP * 1.1, low.get_top() + UP * 0.1, buff=0, color=C_SUB, stroke_width=8)
        self.sfx("ding", -10)
        self.play(FadeIn(res, scale=1.1), FadeIn(st, shift=UP * 0.2), run_time=0.45)
        self.play(GrowArrow(arr), low[0].animate.set_fill(C_SUB, opacity=0.9).set_stroke(C_SUB, 5), run_time=0.45)
        c.until(self.at(c, "የበታች"))
        res2 = pill(["=", "የበታች", lat("(lower in rank)", sz - 14, color=DIM)], C_SUB, sz - 4)
        fit(res2, 6.8)
        res2.move_to([1.7, -0.45, 0])
        self.sfx("ding", -12)
        self.play(FadeIn(res2, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(res2, color=C_ACC, buff=0.08), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ example: the manager and the subordinates
    def beat_example(self, c):
        sz = 34
        s = "The manager gave tasks to the subordinates."
        sent = lat(s, sz, color=INK, weight=BOLD, t2c={"subordinates": C_WORD, "manager": C_SUP})
        sent.src = s
        fit(sent)
        sent.move_to([0, 3.05, 0])
        self.play(Write(sent), run_time=c.t(0.12))
        boss = person(0.95, C_SUP, "boss").move_to([0, 1.25, 0])
        xs = (-3.0, 0.0, 3.0)
        wcols = ("#93C5FD", "#A7F3D0", "#FDE68A")
        workers = VGroup(*[person(0.8, col).move_to([x, -0.55, 0]) for x, col in zip(xs, wcols)])
        lines = VGroup(*[Line(boss.get_bottom() + DOWN * 0.05, w.get_top() + UP * 0.05, color=DIM, stroke_width=3)
                         for w in workers])
        self.play(FadeIn(boss, shift=DOWN * 0.2), run_time=0.4)
        self.play(Create(lines), LaggedStart(*[FadeIn(w, shift=UP * 0.2) for w in workers], lag_ratio=0.2),
                  run_time=0.6)
        c.until(self.at(c, "አለቃው"))
        tr = am("= አለቃው ለበታቾቹ ሥራ ሰጠ", sz - 4, color=INK, weight=BOLD)
        fit(tr)
        tr.move_to([0, 2.35, 0])
        blab = VGroup(am("አለቃ", 26, color=C_SUP, weight=BOLD), lat("manager", 18, color=DIM)).arrange(DOWN, buff=0.04)
        blab.next_to(boss, RIGHT, buff=0.3)
        self.play(FadeIn(tr, shift=UP * 0.15), FadeIn(blab), run_time=0.45)
        c.until(self.at(c, "ሥራ ሰጠ"))
        papers = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.32, height=0.4, fill_color=WHITE, fill_opacity=0.9,
                                           stroke_color=C_ACC, stroke_width=2).move_to(boss.get_center())
                          for _ in workers]).set_z_index(5)
        self.add(papers)
        self.sfx("whoosh", -14)
        self.play(*[p.animate.move_to(w.get_right() + RIGHT * 0.3 + UP * 0.1) for p, w in zip(papers, workers)],
                  run_time=0.6)
        c.until(self.at(c, "እነዚህ"))
        br = Brace(workers, DOWN, color=C_WORD, buff=0.15)
        wl = VGroup(lat("subordinates", 30, color=C_WORD, weight=BOLD), lat("=", 30, weight=BOLD),
                    am("በታቾች", 30, color=C_SUB, weight=BOLD)).arrange(RIGHT, buff=0.18).next_to(br, DOWN, buff=0.1)
        self.sfx("pop", -12)
        self.play(GrowFromCenter(br), FadeIn(wl, shift=UP * 0.1), run_time=0.45)
        c.until(self.at(c, "ሰቦርዲኔቶች"))
        sw = find_word(sent, "subordinates")
        self.play(Circumscribe(sw if sw is not None else sent, color=C_WORD, buff=0.06),
                  Indicate(workers, color=C_SUB, scale_factor=1.0), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the rank ladder (live readout)
    def ly(self, r):
        """height of rung r (1 = bottom … 5 = top)."""
        return LD["yc"] - LD["h"] / 2 + LD["h"] * (r - 1) / 4

    def build_ladder(self, start=5):
        lad = ladder(LD["h"], LD["w"], 5).move_to([LD["x"], LD["yc"], 0])
        self.rank = ValueTracker(start)
        tri = Triangle(fill_color=C_ACC, fill_opacity=1, stroke_width=0).scale(0.16).rotate(-PI / 2)
        px = LD["x"] - LD["w"] / 2 - 0.3
        tri.add_updater(lambda m: m.move_to([px, self.ly(self.rank.get_value()), 0]))
        tri.set_z_index(8)
        sz = 44 if PORTRAIT else 50
        rl = VGroup(am("ደረጃ", 26, color=INK, weight=BOLD), lat("rank", 18, color=DIM)).arrange(DOWN, buff=0.02)
        num = self.readout("", self.rank, "", decimals=0, color=C_ACC, size=sz)
        slot = DecimalNumber(5, num_decimal_places=0, font_size=sz)
        panel = RoundedRectangle(corner_radius=0.14, width=rl.width + slot.width + 0.75,
                                 height=max(rl.height, slot.height) + 0.32, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PANEL, fill_opacity=1).move_to(P(LD["ro"]))
        rl.move_to(panel.get_left() + RIGHT * (0.2 + rl.width / 2))
        num.move_to(rl.get_right() + RIGHT * (0.3 + num.width / 2))
        ro = VGroup(panel, rl, num)
        ends = VGroup()
        if not PORTRAIT:
            hi = VGroup(lat("↑", 30, color=C_SUP, weight=BOLD), am("ከላይ", 24, color=C_SUP, weight=BOLD),
                        lat("higher", 18, color=DIM)).arrange(DOWN, buff=0.04)
            lo = VGroup(am("ከታች", 24, color=C_SUB, weight=BOLD), lat("lower", 18, color=DIM),
                        lat("↓", 30, color=C_SUB, weight=BOLD)).arrange(DOWN, buff=0.04)
            hi.move_to([LD["x"] - 1.75, self.ly(5) - 0.2, 0])
            lo.move_to([LD["x"] - 1.75, self.ly(1) + 0.2, 0])
            ends.add(hi, lo)
        self.lad = dict(lad=lad, tri=tri, ro=ro, ends=ends, mk={})
        return self.lad

    def marker(self, word, r, color, dx=0.0, dy=0.0, size=None):
        size = size or LD["psz"]
        pl = pill([word], color, size)
        x0 = LD["x"] + LD["w"] / 2 + LD["off"] + dx
        pl.move_to([x0 + pl.width / 2, self.ly(r) + dy, 0])
        ln = Line([LD["x"] + LD["w"] / 2, self.ly(r), 0], pl.get_left(), color=color, stroke_width=3)
        g = VGroup(ln, pl)
        g.pl = pl
        self.lad["mk"][word] = g
        return g

    def slide_rank(self, to, rt):
        self.sfx("whoosh", -12)
        self.play(self.rank.animate.set_value(to), run_time=rt, rate_func=rate_functions.ease_in_out_sine)

    def beat_ladder(self, c):
        Ld = self.build_ladder(5)
        self.play(Create(Ld["lad"]), FadeIn(Ld["ro"]), FadeIn(Ld["ends"]), run_time=c.t(0.1))
        self.add(Ld["tri"])
        c.until(self.at(c, "ሱፒሪየር"))
        sup = self.marker("SUPERIOR", 5, C_SUP)
        sl = am("የበላይ", 26, color=C_SUP, weight=BOLD).next_to(sup.pl, RIGHT, buff=0.2)
        self.sfx("pop", -10)
        self.play(FadeIn(sup, shift=DOWN * 0.2), FadeIn(sl), Flash(Ld["tri"], color=C_ACC), run_time=0.45)
        c.until(self.at(c, "ሰቦርዲኔትና"))
        self.slide_rank(1, 0.9)
        sub = self.marker("SUBORDINATE", 1, C_WORD)
        self.sfx("pop", -10)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ኢንፊሪየር"))
        inf = pill(["INFERIOR"], C_INF, LD["psz"])
        eq = lat("=", 40, color=INK, weight=BOLD).next_to(sub.pl, RIGHT, buff=0.25)
        inf.next_to(eq, RIGHT, buff=0.25)
        self.lad["mk"]["INFERIOR"] = inf
        self.sfx("ding", -10)
        self.play(FadeIn(inf, shift=LEFT * 0.6), FadeIn(eq, scale=1.4), run_time=0.5)
        c.until(self.at(c, "ሁለቱም"))
        band = RoundedRectangle(corner_radius=0.16, width=inf.get_right()[0] - LD["x"] + LD["w"] / 2 + 0.6,
                                height=0.95, stroke_width=0, fill_color=C_SUB, fill_opacity=0.16).set_z_index(-2)
        band.move_to([(LD["x"] - LD["w"] / 2 - 0.3 + inf.get_right()[0] + 0.3) / 2, self.ly(1), 0])
        bl = VGroup(lat("↓", 30, color=C_SUB, weight=BOLD), am("ሁለቱም ከታች", 26, color=C_SUB, weight=BOLD)
                    ).arrange(RIGHT, buff=0.12).next_to(band, RIGHT, buff=0.2)
        da = DoubleArrow([-2.0, self.ly(5) - 0.45, 0], [-2.0, self.ly(1) + 0.45, 0], buff=0, color=C_ACC,
                         stroke_width=5, tip_length=0.2)
        dl = VGroup(lat("↔", 28, color=C_ACC, weight=BOLD), am("ተቃራኒ · opposite", 24, color=C_ACC, weight=BOLD)
                    ).arrange(RIGHT, buff=0.12).next_to(da, RIGHT, buff=0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(band), FadeIn(bl, shift=LEFT * 0.2), run_time=0.45)
        self.play(GrowFromCenter(da), FadeIn(dl), run_time=0.45)
        self.play(Circumscribe(VGroup(sub.pl, inf), color=C_SUB, buff=0.1), run_time=max(1 / 30, c.left(0.6)))
        self.lad.update(band=band, bl=bl, da=da, dl=dl, eq=eq, sl=sl)

    def beat_retainer(self, c):
        """Retainer = servant / follower of a noble: one kind of lower-ranked person → narrow."""
        x0, x1, ytop = 1.0, 6.75, 3.35
        hdr = VGroup(pill(["Retainer"], C_RET, 28), lat("=", 30, weight=BOLD),
                     am("የመኳንንት አገልጋይ · ተከታይ", 26, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.18)
        fit(hdr, x1 - x0)
        hdr.move_to([(x0 + x1) / 2, ytop - hdr.height / 2, 0])
        ret = person(0.95, C_RET, "retainer").move_to([3.9, 0.9, 0])
        self.play(self.lad["dl"].animate.set_opacity(0.4), self.lad["da"].animate.set_opacity(0.4),
                  FadeIn(hdr, shift=DOWN * 0.15), FadeIn(ret, shift=UP * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "የበታች"))
        box = RoundedRectangle(corner_radius=0.2, width=x1 - x0, height=3.55, stroke_color=C_SUB, stroke_width=3,
                               fill_color=C_SUB, fill_opacity=0.08)
        box = DashedVMobject(box, num_dashes=60).move_to([(x0 + x1) / 2, 0.75, 0])
        blab = VGroup(am("የበታች ሰዎች", 26, color=C_SUB, weight=BOLD), lat("· all lower ranks", 20, color=DIM)
                      ).arrange(RIGHT, buff=0.12).move_to([(x0 + x1) / 2, 2.25, 0])
        slots = [1.8, 2.95, 4.1, 5.4]
        others = VGroup(*[person(0.6, col).move_to([x, 1.15, 0])
                          for x, col in zip(slots[:3], ("#93C5FD", "#A7F3D0", "#FDE68A"))])
        self.sfx("pop", -12)
        self.play(FadeIn(box), FadeIn(blab), LaggedStart(*[FadeIn(o, scale=0.6) for o in others], lag_ratio=0.2),
                  ret.animate.scale(0.6 / 0.95).move_to([slots[3], 1.15, 0]), run_time=0.8)
        link = DashedLine(self.lad["band"].get_right() + LEFT * 0.1, box.get_bottom() + LEFT * 1.2, dash_length=0.1,
                          color=C_SUB, stroke_width=3)
        gen = VGroup(am("ሰፊ · general", 24, color=C_SUB, weight=BOLD), lat("Subordinate = Inferior", 20, color=INK,
                                                                         weight=BOLD)).arrange(RIGHT, buff=0.2)
        fit(gen, x1 - x0 - 0.3)
        gen.move_to([(x0 + x1) / 2, -0.7, 0])
        self.play(Create(link), FadeIn(gen, shift=UP * 0.1), run_time=0.45)
        c.until(self.at(c, "ጠባብ"))
        ring = Circle(radius=0.62, color=C_RET, stroke_width=4).move_to(ret)
        nar = VGroup(am("ጠባብ", 24, color=C_RET, weight=BOLD), lat("narrow · one kind", 18, color=DIM)
                     ).arrange(DOWN, buff=0.02).next_to(ring, DOWN, buff=0.12)
        self.sfx("pop", -10)
        self.play(Create(ring), FadeIn(nar, shift=UP * 0.1), run_time=0.45)
        self.play(Indicate(ret, color=C_RET, scale_factor=1.0), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.set_onsets(c, ("ሶልጀር", "ሱፒሪየር", "ሪቴይነር"))
        self.beat_why_wrong(c, {"A": "ሙያ ነው · ደረጃ አይደለም (a job)",
                                "C": [lat("↔", 24, color=C_ACC, weight=BOLD), am("ተቃራኒው · higher in rank", 22,
                                                                                  color=INK, weight=BOLD)],
                                "D": "ጠባብ · አንድ አይነት አገልጋይ ብቻ"})
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 30 if PORTRAIT else 36
        body = [am("መጀመሪያ መመሪያውን (direction) አንብቡ", f, weight=BOLD),
                VGroup(lat("≈", f + 4, weight=BOLD), am("ተመሳሳይ (synonym)", f - 2, weight=BOLD), lat("→", f, weight=BOLD),
                       lat("Inferior", f - 2, color=C_INF, weight=BOLD)).arrange(RIGHT, buff=0.18),
                VGroup(lat("↔", f + 4, color=C_ACC, weight=BOLD), am("ተቃራኒ (opposite)", f - 2, color=C_ACC, weight=BOLD),
                       lat("→", f, weight=BOLD), lat("Superior", f - 2, color=C_SUP, weight=BOLD)).arrange(RIGHT, buff=0.18)]
        g = self.card("የፈተና ምክር · synonym", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for marker, b in (("መመሪያውን", content[1]), ("ተመሳሳይ", content[2]), ("ተቃራኒ ከተጠየቀ", content[3])):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(content[2], color=C_ACC, buff=0.08), run_time=max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok
    def beat_tt_split_result(self, c):
        c.until(self.at(c, "ሰቦርዲኔት፣"))
        res = pill(["SUBORDINATE", "=", "የበታች"], C_WORD, 30)
        sub2 = lat("(lower in rank)", 22, color=DIM).next_to(res, DOWN, buff=0.12)
        grp = VGroup(res, sub2)
        fit(grp)
        grp.move_to([L["cx"], M["ttres_y"], 0])
        self.sfx("ding", -10)
        self.play(FadeIn(grp, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(res, color=C_ACC, buff=0.06), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_test(self, c):
        Ld = self.build_ladder(1)
        sub = self.marker("SUBORDINATE", 1, C_WORD, dy=0.32)
        self.play(Create(Ld["lad"]), FadeIn(Ld["ro"]), FadeIn(sub), run_time=0.45)
        self.add(Ld["tri"])
        rt = max(0.4, min(0.8, self.at(c, "ተቃራኒው") - c.elapsed))
        self.slide_rank(5, rt)
        sup = self.marker("SUPERIOR", 5, C_SUP)
        opp = pill([lat("↔", 24, color=C_ACC, weight=BOLD), am("ተቃራኒ", 22, color=C_ACC, weight=BOLD),
                    x_mark(r=0.13)], C_BAD, 22).next_to(sup.pl, DOWN, buff=0.12).align_to(sup.pl, LEFT)
        self.sfx("wrong", -14)
        self.play(FadeIn(sup, shift=DOWN * 0.2), run_time=0.35)
        self.play(FadeIn(opp, shift=UP * 0.1), run_time=0.3)
        c.until(self.at(c, "ተመሳሳዩ"))
        so = pill(["Soldier", x_mark(r=0.12)], C_SOL, 22)
        re_ = pill(["Retainer", x_mark(r=0.12)], C_RET, 22)
        side = VGroup(so, re_).arrange(DOWN, buff=0.15).move_to([0, self.ly(3), 0])
        side.align_to(sup.pl, LEFT)
        self.play(FadeIn(side, shift=LEFT * 0.2), run_time=0.3)
        c.until(self.at(c, "ኢንፊሪየር"))
        self.slide_rank(1, 0.5)
        inf = self.marker("INFERIOR", 1, C_INF, dy=-0.42)
        eq = lat("=", 34, color=INK, weight=BOLD).next_to(VGroup(sub.pl, inf.pl), RIGHT, buff=0.2)
        self.sfx("ding", -10)
        self.play(FadeIn(inf, shift=LEFT * 0.3), FadeIn(eq, scale=1.4), run_time=0.4)
        c.until(self.at(c, "የበታች"))
        lab = VGroup(lat("↓", 26, color=C_SUB, weight=BOLD), am("የበታች", 26, color=C_SUB, weight=BOLD)
                     ).arrange(RIGHT, buff=0.1).next_to(eq, RIGHT, buff=0.15)
        self.play(FadeIn(lab), Circumscribe(VGroup(sub.pl, inf.pl), color=C_SUB, buff=0.08),
                  run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["SUB = በታች (under)", "SUBORDINATE = የበታች", "ተመሳሳዩ → Inferior"]


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


# =============================================================== YouTube 16:9
class YouTube(Q10):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.beat_q1(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("split") as c:
            self.clear(c.t(0.06))
            self.beat_split(c)
        with self.cue("meaning") as c:
            self.clear(c.t(0.06))
            self.beat_meaning(c)
        with self.cue("example") as c:
            self.clear(c.t(0.05))
            self.beat_example(c)
        with self.cue("ladder") as c:
            self.clear(c.t(0.05))
            self.beat_ladder(c)
        with self.cue("retainer") as c:
            self.beat_retainer(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ሰብ፣", "ሰቦርዲኔት፣", "ተመሳሳዩ"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 11, "REPEALED — ቀጣዩ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_instr), run_time=c.t(0.12))
            c.until(self.at(c, "ለሰቦርዲኔት"))
            self.play(FadeIn(self.q_word, scale=1.4), run_time=0.45)
            c.until(self.at(c, "በትርጉም"))
            self.play(Circumscribe(self.q_close, color=C_ACC, buff=0.06), self.q_close.animate.set_color(C_ACC),
                      run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_split") as c:
            self.clear(0.3)
            self.beat_split(c, quick=True)
            self.beat_tt_split_result(c)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 11", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
