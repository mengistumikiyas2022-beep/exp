"""2017 E.C. SAT · Question 9 — FONDLY, read as an antonym item (answer A, Hatred).

The key (A) only works as "opposite in meaning" (C Affectionate is the synonym), so the card says ANTONYM · choose the
word opposite in meaning (see question.md). What it shows:
  * HOOK: "FONDLY ↔ ?" with two neutral tags Hatred? / Affectionate?. Hook 2: FONDLY ≈ Affectionate (very close) …
    but does the question ask for the SAME (≈) or the OPPOSITE (↔)?
  * SPLIT: FOND (rose: to like / love, a heart) + LY (lavender: in that way, slow → slowly).
  * FOND OF: a grandchild, a heart, a grandmother — "I am fond of my grandmother." = አያቴን በጣም እወዳለሁ.
  * MEANING: FOND + LY = FONDLY = በፍቅር (lovingly) — "She smiled fondly at her baby."
  * THE SCALE (live readout "ሙቀት · warmth"): a warm-to-cold meaning bar, love (heart, +10) … hate (snowflake, −10).
    FONDLY sits at +9, Affectionate right beside it (≈). The flip arrow runs the probe down the bar to −10: Hatred.
    Part-of-speech note (adverb vs noun) on the same bar. Agreeable (ተስማሚ) and Sociable (ተግባቢ) land on the
    warm half: positive, not opposite ✗.
Colours: FONDLY fuchsia · FOND = love rose · LY lavender · Affectionate orange · Agreeable lime · Sociable teal ·
Hatred / the cold end ice blue · fails red · fits green (after the reveal only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import broken_heart, heart, person, snowflake  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#E879F9"     # FONDLY — fuchsia
C_FOND = "#FB7185"     # FOND = to like / love, the warm end — rose
C_LY = "#C4B5FD"       # LY = in that way — lavender
C_AFF = "#FB923C"      # Affectionate (the synonym) — orange
C_AGR = "#A3E635"      # Agreeable — lime
C_SOC = "#2DD4BF"      # Sociable — teal
C_HATE = "#60A5FA"     # Hatred / the cold end — ice blue
WARM_STOPS = ("#F97316", C_FOND, "#9CA3AF", C_HATE)

_vs.SUB_COLOURS += [(r"FONDLY", C_WORD), (r"\bFOND\b|fond of", C_FOND), (r"\bLY\b", C_LY),
                    (r"Affectionate", C_AFF), (r"Agreeable", C_AGR), (r"Sociable", C_SOC),
                    (r"HATRED|Hatred", C_HATE)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.4), tsz=84, arr=((L["cx"], 3.6), (L["cx"], 2.3)), qm=(L["cx"], 1.6),
             tags=((L["cx"] - 1.6, 0.2), (L["cx"] + 1.6, 0.2)), tagsz=30,
             pair_y=2.75, close_y=1.95, dirs=((L["cx"], 0.85), (L["cx"], -0.35)), dqm=(L["cx"], -1.55), psz=30,
             # split
             w0=(L["cx"], 4.3), wsz=72, wy=4.3, icon_y=2.75, lab_y=1.3, ttres_y=-0.3,
             # fond of / meaning
             hdr_y=4.55, ppl_y=2.75, sent_y=1.1, tr_y=0.2, eq_y=4.4, res_y=2.6, ex_y=0.9)
    S = dict(x=L["cx"] + 0.25, y1=4.15, y0=-1.15, off=0.4, psz=30, ro=(L["cx"] + 1.8, 0.75), side_v=2.2)
else:
    M = dict(title=(0.0, 2.35), tsz=116, arr=((0.0, 1.45), (0.0, -0.1)), qm=(0.0, -0.85),
             tags=((-4.3, -0.85), (4.3, -0.85)), tagsz=40,
             pair_y=0.55, close_y=-0.3, dirs=((-3.6, -1.6), (3.6, -1.6)), dqm=(0.0, -1.6), psz=38,
             w0=(0.0, 2.3), wsz=110, wy=2.3, icon_y=0.45, lab_y=-1.2, ttres_y=-2.0,
             hdr_y=2.75, ppl_y=1.05, sent_y=-0.6, tr_y=-1.5, eq_y=2.5, res_y=0.75, ex_y=-0.9)
    S = dict(x0=-5.0, x1=5.0, y=0.0, off=1.6, psz=32, ro=(2.4, -1.55), side_v=2.5)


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


def part_tile(text, color, size):
    t = lat(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.4, height=t.height + 0.36, stroke_color=color,
                           stroke_width=3, fill_color=C_CARD, fill_opacity=1)
    return VGroup(box, t.move_to(box))


def wavy_arrow(s=1.0, color=C_LY):
    """'in that way / manner': a gentle wave ending in an arrow tip."""
    w = FunctionGraph(lambda x: 0.18 * np.sin(2.2 * x * PI), x_range=[-0.8, 0.7], color=color, stroke_width=6)
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI / 2)
    tip.move_to(w.get_end() + RIGHT * 0.08)
    return VGroup(w, tip).scale(s)


def lerp_colour(f):
    """warm (f=0) → cold (f=1) through the WARM_STOPS."""
    n = len(WARM_STOPS) - 1
    k = min(n - 1, int(f * n))
    return interpolate_color(ManimColor(WARM_STOPS[k]), ManimColor(WARM_STOPS[k + 1]), f * n - k)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def set_onsets(self, c, markers):
        """the narration's own pauses are not detectable in this voice: lock kit beats to the words instead."""
        c.onsets = [self.at(c, m) for m in markers]

    # ------------------------------------------------------------------ question card: an ANTONYM item
    def build_question(self, q, highlight=()):
        card = super().build_question(q, highlight=())
        chip_old, ins_old = self.q_stem[0][0], self.q_stem[0][1]
        chip = self.badge("ANTONYM", color=C_FOND, size=round(chip_old[1].font_size))
        chip.scale_to_fit_height(chip_old.height).move_to(chip_old)
        s = "Choose the word opposite in meaning to:"
        ins = lat(s, round(ins_old.font_size), color=INK)
        ins.src = s
        ins.scale_to_fit_height(ins_old.height)
        row = VGroup(chip, ins).arrange(RIGHT, buff=0.25).move_to(self.q_stem[0])
        if row.width > L["max_w"]:
            row.scale_to_fit_width(L["max_w"])
        self.q_stem.submobjects[0] = row
        self.q_hl.set_color(C_WORD)
        self.q_instr, self.q_word = self.q_stem[0], self.q_stem[1]
        self.q_opp = find_word(ins, "opposite")
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, quick=False):
        title = lat("FONDLY", M["tsz"], color=C_WORD, weight=BOLD)
        fit(title, L["max_w"])
        title.move_to(P(M["title"]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), run_time=0.4 if quick else c.t(0.1))
        self.title_w = title
        if quick:
            return
        a, b = M["arr"]
        arr = DoubleArrow(P(a), P(b), buff=0, color=INK, stroke_width=6, tip_length=0.22)
        opp = am("ተቃራኒ · opposite", 26 if PORTRAIT else 30, color=DIM, weight=BOLD).next_to(arr, RIGHT, buff=0.2)
        qm = lat("?", 84 if PORTRAIT else 100, color=C_ACC, weight=BOLD).move_to(P(M["qm"]))
        self.play(GrowFromCenter(arr), FadeIn(opp), FadeIn(qm, scale=0.5), run_time=c.t(0.12))
        th, ta = neutral_tag("Hatred?", M["tagsz"]), neutral_tag("Affectionate?", M["tagsz"])
        th.move_to(P(M["tags"][0]))
        ta.move_to(P(M["tags"][1]))
        c.until(self.at(c, "ሄትሬድ"))
        self.sfx("pop", -10)
        self.play(FadeIn(th, shift=UP * 0.3), run_time=0.35)
        c.until(self.at(c, "አፌክሽኔት"))
        self.sfx("pop", -10)
        self.play(FadeIn(ta, shift=UP * 0.3), run_time=0.35)
        self.play(Wiggle(qm, scale_value=1.25), run_time=max(1 / 30, c.left(0.7)))
        self.hook_extra = VGroup(arr, opp, qm, th, ta)

    def beat_hook2(self, c, quick=False):
        """FONDLY ≈ Affectionate (very close) … but same or opposite: what does the question ask?"""
        if hasattr(self, "hook_extra"):
            self.drop(self.hook_extra, rt=c.t(0.04))
        sz = M["psz"]
        h1, h2 = heart(0.2 if PORTRAIT else 0.24, C_FOND), heart(0.2 if PORTRAIT else 0.24, C_AFF)
        fw = pill([h1, "FONDLY"], C_WORD, sz)
        af = pill([h2, "Affectionate"], C_AFF, sz)
        eq = lat("≈", sz + 18, color=INK, weight=BOLD)
        pair = VGroup(fw, eq, af).arrange(RIGHT, buff=0.3)
        fit(pair, L["max_w"])
        pair.move_to([L["cx"], M["pair_y"], 0])
        close = am("በጣም ይቀራረባሉ · very close", sz - 8, color=DIM, weight=BOLD).move_to([L["cx"], M["close_y"], 0])
        self.sfx("pop", -12)
        self.play(FadeIn(fw, shift=RIGHT * 0.3), FadeIn(af, shift=LEFT * 0.3), run_time=0.45)
        self.play(FadeIn(eq, scale=1.5), run_time=0.3)
        if not quick:
            c.until(self.at(c, "ይቀራረባል"))
        self.play(FadeIn(close, shift=UP * 0.15), run_time=0.35)
        c.until(self.at(c, "ግን"))
        d1 = pill([lat("≈", sz, color=INK, weight=BOLD), am("ተመሳሳይ · same ?", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD)
        d2 = pill([lat("↔", sz, color=INK, weight=BOLD), am("ተቃራኒ · opposite ?", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD)
        d1.move_to(P(M["dirs"][0]))
        d2.move_to(P(M["dirs"][1]))
        qm = lat("?", 80 if PORTRAIT else 96, color=C_ACC, weight=BOLD).move_to(P(M["dqm"]))
        self.sfx("whoosh", -12)
        self.play(VGroup(pair, close).animate.set_opacity(0.35), FadeIn(d1, shift=UP * 0.2), FadeIn(d2, shift=UP * 0.2),
                  FadeIn(qm, scale=1.5), run_time=0.5)
        if not quick:
            c.until(self.at(c, "የሚጠይቀው"))
        self.sfx("boing", -10)
        self.play(Circumscribe(d1, color=C_ACC, buff=0.08), Circumscribe(d2, color=C_ACC, buff=0.08), run_time=0.6)
        self.play(Wiggle(qm), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(self.title_w, pair, close, d1, d2, qm)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_word, scale=1.4), run_time=0.5)
        c.until(self.at(c, "በትርጉም"))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=DOWN * 0.1), run_time=0.5)
        c.until(self.at(c, "ተቃራኒ"))
        self.play(Circumscribe(self.q_opp, color=C_FOND, buff=0.06), self.q_opp.animate.set_color(C_FOND),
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
        c.until(self.at(c, "አፌክሽኔት"))
        self.sfx("pop", -12)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), C[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "ከፎንድሊ"))
        chip = self.row_chip(2, [heart(0.13, C_FOND), lat("FONDLY", 22, color=C_WORD, weight=BOLD),
                                 lat("≈", 26, color=INK, weight=BOLD), lat("Affectionate", 22, color=C_AFF, weight=BOLD)],
                             color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Circumscribe(self.q_word, color=C_ACC, buff=0.1), run_time=0.6)
        c.until(self.at(c, "ተቃራኒ ሳይሆን"))
        self.play(Circumscribe(self.q_opp, color=C_FOND, buff=0.06), run_time=0.6)
        c.until(self.at(c, "ተመሳሳይ"))
        chip2 = self.row_chip(2, [lat("≈", 26, color=INK, weight=BOLD), am("ተመሳሳይ · synonym", 22, color=C_ACC,
                                                                          weight=BOLD)], color=C_ACC)
        q = lat("?", 40, color=C_BAD, weight=BOLD).next_to(chip2, LEFT, buff=0.2).set_z_index(13)
        self.sfx("boing", -12)
        self.play(FadeOut(chip), FadeIn(chip2, shift=LEFT * 0.2), FadeIn(q, scale=0.4), run_time=0.45)
        self.play(Wiggle(q), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ split: FOND + LY
    def beat_split(self, c, quick=False, tt=False):
        word = lat("FONDLY", M["wsz"], color=C_WORD, weight=BOLD).move_to(P(M["w0"]))
        fit(word, L["max_w"])
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=1.2), run_time=0.45 if quick else c.t(0.06))
        parts = [word[0:4], word[4:6]]
        cols = (C_FOND, C_LY)
        if not quick:
            c.until(self.at(c, "ለሁለት"))
        tiles = VGroup(*[RoundedRectangle(corner_radius=0.14, width=p.width + 0.5, height=word.height + 0.45,
                                          stroke_color=col, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
                         for p, col in zip(parts, cols)])
        plus = lat("+", 48 if PORTRAIT else 64, color=INK, weight=BOLD)
        row = VGroup(tiles[0], plus, tiles[1]).arrange(RIGHT, buff=0.3 if PORTRAIT else 0.6)
        row.move_to([L["cx"], M["wy"], 0])
        tiles.set_z_index(-1)
        xs = [tiles[0].get_x(), tiles[1].get_x()]
        self.sfx("pop", -10)
        self.play(*[p.animate.set_color(col).move_to(b) for p, b, col in zip(parts, tiles, cols)],
                  *[FadeIn(b) for b in tiles], FadeIn(plus), run_time=0.6)
        sz = 28 if PORTRAIT else 34
        hs = 0.42 if PORTRAIT else 0.5
        icons = [heart(hs, C_FOND), wavy_arrow(1.1 if PORTRAIT else 1.35, C_LY)]
        labs = [VGroup(am("መውደድ", sz + 4, color=C_FOND, weight=BOLD), lat("to like · to love", sz - 8, color=DIM)),
                VGroup(am("በ… ሁኔታ", sz + 4, color=C_LY, weight=BOLD), lat("in that way", sz - 8, color=DIM),
                       lat("slow → slowly", sz - 6, color=INK, weight=BOLD, t2c={"ly": C_LY}))]
        marks = ("ፎንድ፣", "ሊ ደግሞ") if not tt else ("ፎንድ፣", None)
        shown = VGroup()
        self.split_parts = dict(word=word, parts=parts, tiles=tiles, plus=plus, extra=shown, icons=icons, labs=labs)
        for k, (ic, lab, col, mk) in enumerate(zip(icons, labs, cols, marks)):
            x = xs[k]
            ic.move_to([x, M["icon_y"], 0])
            lab.arrange(DOWN, buff=0.08).move_to([x, M["lab_y"], 0]).align_to(UP * (M["lab_y"] + 0.4), UP)
            if mk is None:
                continue
            if not quick or tt:
                c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(ic, scale=0.6), FadeIn(lab, shift=UP * 0.15), tiles[k].animate.set_stroke(col, 6),
                      run_time=0.45)
            shown.add(ic, lab)
        if not quick:
            self.play(Circumscribe(shown, color=C_ACC, buff=0.15), run_time=max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ fond of: an example
    def beat_fond(self, c):
        sz = 34 if PORTRAIT else 40
        hdr = pill(["fond of", "=", "መውደድ", lat("(to like / love)", sz - 14, color=DIM)], C_FOND, sz)
        fit(hdr)
        hdr.move_to([L["cx"], M["hdr_y"], 0])
        self.sfx("pop", -10)
        self.play(FadeIn(hdr, shift=DOWN * 0.2), run_time=c.t(0.08))
        ps = 0.95 if PORTRAIT else 1.1
        kid = person(ps, "#93C5FD")
        gma = person(ps, "#C4B5FD", elder=True)
        gap = 2.2 if PORTRAIT else 3.2
        kid.move_to([L["cx"] - gap / 2, M["ppl_y"], 0])
        gma.move_to([L["cx"] + gap / 2, M["ppl_y"], 0])
        self.play(FadeIn(kid, shift=RIGHT * 0.2), FadeIn(gma, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "መውደድ"))
        h = heart(0.32 if PORTRAIT else 0.4, C_FOND).move_to([L["cx"], M["ppl_y"] + 0.1, 0])
        self.sfx("ding", -12)
        self.play(GrowFromCenter(h), run_time=0.35)
        self.play(h.animate.scale(1.18), rate_func=there_and_back, run_time=0.4)
        c.until(self.at(c, "ለምሳሌ"))
        s = "I am fond of my grandmother."
        sent = lat(s, sz - 2, color=INK, weight=BOLD, t2c={"fond of": C_FOND})
        sent.src = s
        fit(sent)
        sent.move_to([L["cx"], M["sent_y"], 0])
        self.play(Write(sent), run_time=0.6)
        c.until(self.at(c, "አያቴን"))
        tr = am("= አያቴን በጣም እወዳለሁ።", sz - 2, color=C_FOND, weight=BOLD)
        fit(tr)
        tr.move_to([L["cx"], M["tr_y"], 0])
        self.play(FadeIn(tr, shift=UP * 0.2), run_time=0.45)
        fo = find_word(sent, "fond of")
        tgt = fo if fo is not None else sent
        self.play(Circumscribe(tgt, color=C_FOND, buff=0.06), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ meaning: FOND + LY = FONDLY = lovingly
    def beat_meaning(self, c):
        sz = 34 if PORTRAIT else 42
        eq = VGroup(part_tile("FOND", C_FOND, sz), lat("+", sz, weight=BOLD), part_tile("LY", C_LY, sz),
                    lat("=", sz, weight=BOLD), lat("FONDLY", sz + 6, color=C_WORD, weight=BOLD)).arrange(RIGHT, buff=0.25)
        fit(eq)
        eq.move_to([L["cx"], M["eq_y"], 0])
        self.sfx("pop", -10)
        self.play(FadeIn(eq, shift=DOWN * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "በፍቅር"))
        res = pill([heart(0.18 if PORTRAIT else 0.22, C_FOND), "FONDLY", "=", "በፍቅር · በመውደድ",
                    lat("(lovingly)", sz - 14, color=DIM)], C_WORD, sz - 4)
        fit(res)
        res.move_to([L["cx"], M["res_y"], 0])
        self.sfx("ding", -10)
        self.play(FadeIn(res, scale=1.1), run_time=0.45)
        c.until(self.at(c, "በመውደድ"))
        s = "She smiled fondly at her baby."
        ex = lat(s, sz - 6, color=INK, weight=BOLD, t2c={"fondly": C_WORD})
        ex.src = s
        fit(ex)
        ex.move_to([L["cx"], M["ex_y"], 0])
        fw = find_word(ex, "fondly")
        lab = am("= በፍቅር", sz - 10, color=C_FOND, weight=BOLD)
        lab.next_to(fw if fw is not None else ex, DOWN, buff=0.18)
        self.play(FadeIn(ex, shift=UP * 0.2), run_time=0.45)
        self.play(FadeIn(lab, shift=UP * 0.1), Circumscribe(fw if fw is not None else ex, color=C_WORD, buff=0.06),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the warm-to-cold meaning scale
    def sp(self, v):
        """point on the scale bar for warmth v ∈ [−10, +10] (+10 = love, −10 = hate)."""
        f = (10 - v) / 20.0      # 0 at the warm end, 1 at the cold end
        if PORTRAIT:
            return np.array([S["x"], S["y1"] + f * (S["y0"] - S["y1"]), 0.0])
        return np.array([S["x0"] + f * (S["x1"] - S["x0"]), S["y"], 0.0])

    def build_scale(self):
        n = 40
        segs = VGroup(*[Line(self.sp(10 - 20 * k / n), self.sp(10 - 20 * (k + 1) / n), stroke_width=16,
                             color=lerp_colour((k + 0.5) / n)) for k in range(n)])
        zero = Line(self.sp(0) + (LEFT if PORTRAIT else DOWN) * 0.2, self.sp(0) + (RIGHT if PORTRAIT else UP) * 0.2,
                    color=INK, stroke_width=3)
        z = lat("0", 22, color=DIM, weight=BOLD)
        if PORTRAIT:
            z.next_to(zero, LEFT, buff=0.1)
        else:
            z.next_to(zero, DOWN, buff=0.08)
        hw = heart(0.26 if PORTRAIT else 0.34, C_FOND)
        sc = snowflake(0.48 if PORTRAIT else 0.6, C_HATE)
        lw = VGroup(am("ፍቅር", 26 if PORTRAIT else 30, color=C_FOND, weight=BOLD), lat("love · warm", 18, color=DIM))
        lc = VGroup(am("ጥላቻ", 26 if PORTRAIT else 30, color=C_HATE, weight=BOLD), lat("hate · cold", 18, color=DIM))
        for g in (lw, lc):
            g.arrange(DOWN, buff=0.04)
        if PORTRAIT:
            hw.move_to(self.sp(10) + UP * 0.55)
            sc.move_to(self.sp(-10) + DOWN * 0.55)
            lw.next_to(hw, LEFT, buff=0.25)
            lc.next_to(sc, LEFT, buff=0.25)
        else:
            hw.move_to(self.sp(10) + LEFT * 0.85)
            sc.move_to(self.sp(-10) + RIGHT * 0.85)
            lw.next_to(hw, DOWN, buff=0.2)
            lc.next_to(sc, DOWN, buff=0.2)
        self.warm = ValueTracker(9)
        rl = VGroup(am("ሙቀት", 26 if PORTRAIT else 28, color=INK, weight=BOLD), lat("warmth", 18, color=DIM)
                    ).arrange(DOWN, buff=0.02)
        nsz = 40 if PORTRAIT else 44
        num = self.readout("", self.warm, "", decimals=0, color=C_ACC, size=nsz)
        slot = DecimalNumber(-10, num_decimal_places=0, font_size=nsz)
        panel = RoundedRectangle(corner_radius=0.14, width=rl.width + slot.width + 0.75,
                                 height=max(rl.height, slot.height) + 0.36, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PANEL, fill_opacity=1).move_to(P(S["ro"]))
        rl.move_to(panel.get_left() + RIGHT * (0.2 + rl.width / 2))
        num.move_to(rl.get_right() + RIGHT * (0.3 + num.width / 2))
        ro = VGroup(panel, rl, num)
        self.scale_parts = dict(bar=segs, zero=VGroup(zero, z), ends=VGroup(hw, sc, lw, lc), ro=ro, num=num,
                                hw=hw, sc=sc, lc=lc, markers={})
        return self.scale_parts

    def marker(self, word, v, color, side=1, size=None):
        size = size or S["psz"]
        p = self.sp(v)
        pl = pill([word], color, size)
        if PORTRAIT:
            pl.move_to(p + RIGHT * side * (S["off"] + pl.width / 2))
            end = pl.get_left() if side > 0 else pl.get_right()
        else:
            pl.move_to(p + UP * side * S["off"])
            end = pl.get_bottom() if side > 0 else pl.get_top()
        ln = Line(p, end, color=color, stroke_width=3)
        dot = Dot(p, radius=0.1, color=color, stroke_color=WHITE, stroke_width=2).set_z_index(6)
        g = VGroup(ln, dot, pl)
        g.pl, g.dot = pl, dot
        self.scale_parts["markers"][word] = g
        return g

    def show_scale(self, rt):
        Sp = self.build_scale()
        self.play(Create(Sp["bar"]), FadeIn(Sp["zero"]), FadeIn(Sp["ends"]), run_time=rt)
        return Sp

    def flip_probe(self, rt):
        """the flip: an arrow runs down the bar from FONDLY (+9) to the cold end, the warmth readout counts down."""
        a = self.sp(9) + (RIGHT * 0.24 if PORTRAIT else UP * 0.42)
        b = self.sp(-10) + (RIGHT * 0.24 if PORTRAIT else UP * 0.42)
        arr = Arrow(a, b, buff=0, color=C_ACC, stroke_width=6, max_tip_length_to_length_ratio=0.06)
        self.sfx("whoosh", -10)
        self.play(GrowArrow(arr), self.warm.animate.set_value(-10), run_time=rt, rate_func=rate_functions.ease_in_out_sine)
        self.scale_parts["flip"] = arr
        return arr

    def beat_flip(self, c):
        Sp = self.show_scale(0.6)
        fm = self.marker("FONDLY", 9, C_WORD, 1)
        self.sfx("pop", -12)
        self.play(FadeIn(fm, shift=DOWN * 0.2), FadeIn(Sp["ro"]), run_time=0.45)
        am_ = self.marker("Affectionate", 8.5, C_AFF, -1)
        eq = lat("≈", 34, color=INK, weight=BOLD).next_to(am_.pl, RIGHT, buff=0.15)
        self.sfx("pop", -14)
        self.play(FadeIn(am_, shift=UP * 0.2), FadeIn(eq), run_time=0.4)
        c.until(self.at(c, "የፍቅር"))
        rt = max(0.6, self.at(c, "ጥላቻ") - c.elapsed)
        self.flip_probe(rt)
        lab = am("ተቃራኒ · opposite", 24, color=C_ACC, weight=BOLD)
        lab.next_to(self.scale_parts["flip"], UP, buff=0.1).set_x(0.5)
        self.sfx("pop", -10)
        self.play(FadeIn(lab, shift=UP * 0.1), Indicate(VGroup(Sp["sc"], Sp["lc"]), color=C_HATE, scale_factor=1.15),
                  run_time=0.45)
        c.until(self.at(c, "ሄትሬድ"))
        hm = self.marker("Hatred", -10, C_HATE, 1)
        self.sfx("ding", -10)
        self.play(FadeIn(hm, shift=DOWN * 0.3), run_time=0.45)
        self.play(Circumscribe(hm.pl, color=C_HATE, buff=0.08), run_time=max(1 / 30, c.left(0.6)))
        self.flip_eq, self.flip_lab = eq, lab

    def beat_pos(self, c):
        mk = self.scale_parts["markers"]
        fm, hm = mk["FONDLY"], mk["Hatred"]
        c.until(self.at(c, "ፎንድሊ"))
        ch1 = pill(["adverb", "·", "ተውሳከ ግሥ"], C_WORD, 24).next_to(fm.pl, UP, buff=0.22)
        self.sfx("pop", -12)
        self.play(FadeIn(ch1, shift=DOWN * 0.15), run_time=0.45)
        c.until(self.at(c, "ሄትሬድ"))
        ch2 = pill(["noun", "·", "ስም"], C_HATE, 24).next_to(hm.pl, UP, buff=0.22)
        self.sfx("pop", -12)
        self.play(FadeIn(ch2, shift=DOWN * 0.15), run_time=0.45)
        c.until(self.at(c, "ቢሆንም"))
        l1 = VGroup(am("የቃል ክፍል", 26, color=INK, weight=BOLD), lat("≠", 32, color=C_BAD, weight=BOLD),
                    lat("adverb / noun", 22, color=DIM, weight=BOLD)).arrange(RIGHT, buff=0.15)
        l2 = VGroup(am("በትርጉም ግን", 26, color=INK, weight=BOLD), lat("↔", 32, color=C_ACC, weight=BOLD),
                    am("ተቃራኒ", 26, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15)
        note = VGroup(l1, l2).arrange(DOWN, buff=0.16)
        fit(note, 5.0)
        box = SurroundingRectangle(note, buff=0.18, corner_radius=0.14, color=DIM, stroke_width=2,
                                   fill_color=C_PANEL, fill_opacity=1)
        nb = VGroup(box, note).move_to([0.45, 2.55, 0])
        self.sfx("pop", -12)
        self.play(FadeIn(box), FadeIn(l1, shift=UP * 0.1), run_time=0.45)
        c.until(self.at(c, "በትርጉም"))
        self.play(FadeIn(l2, shift=UP * 0.1), run_time=0.4)
        c.until(self.at(c, "እሱ ብቻ"))
        self.play(Circumscribe(hm.pl, color=C_ACC, buff=0.08), self.scale_parts["flip"].animate.set_stroke(width=9),
                  run_time=max(1 / 30, c.left(0.6)))
        self.pos_extra = VGroup(ch1, ch2, nb)

    def beat_others(self, c):
        self.drop(self.pos_extra, self.flip_eq, rt=c.t(0.04))
        ag = self.marker("Agreeable", S["side_v"], C_AGR, 1)
        la = am("ተስማሚ", 24, color=C_AGR, weight=BOLD).next_to(ag.pl, UP, buff=0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(ag, shift=DOWN * 0.2), FadeIn(la), run_time=0.5)
        c.until(self.at(c, "ሶሻብል"))
        so = self.marker("Sociable", S["side_v"], C_SOC, -1)
        ls = am("ተግባቢ", 24, color=C_SOC, weight=BOLD).next_to(so.pl, DOWN, buff=0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(so, shift=UP * 0.2), FadeIn(ls), run_time=0.5)
        c.until(self.at(c, "ሁለቱም"))
        base = Line(self.sp(10) + UP * 2.5, self.sp(0) + UP * 2.5)
        br = Brace(base, UP, color=C_FOND, buff=0)
        bl = VGroup(am("አዎንታዊ · positive (warm)", 24, color=C_FOND, weight=BOLD), lat("·", 24, color=INK),
                    am("ተቃራኒ አይደሉም", 24, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.12)
        bl.next_to(br, UP, buff=0.08)
        if bl.get_left()[0] < -config.frame_width / 2 + 0.3:
            bl.shift(RIGHT * (-config.frame_width / 2 + 0.3 - bl.get_left()[0]))
        xs = VGroup(*[x_mark(r=0.17).next_to(m.pl, RIGHT, buff=0.1).set_z_index(10) for m in (ag, so)])
        self.sfx("wrong", -12)
        self.play(GrowFromCenter(br), FadeIn(bl, shift=DOWN * 0.1), *[FadeIn(x, scale=0.5) for x in xs], run_time=0.55)
        self.play(Indicate(VGroup(ag.pl, so.pl), color=C_BAD, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        rows = self.opts
        chC = self.row_chip(2, [lat("≈ FONDLY", 22, color=C_WORD, weight=BOLD), lat("· synonym", 20, color=C_AFF,
                                                                                   weight=BOLD)])
        self.sfx("pop", -12)
        self.play(rows[2].animate.set_opacity(1), FadeIn(chC, shift=LEFT * 0.2), run_time=0.45)
        self.play(Wiggle(chC), run_time=0.5)
        c.until(self.at(c, "ተቃራኒው"))
        chB = self.row_chip(1, [am("ተስማሚ", 20, color=C_AGR, weight=BOLD), lat("+ warm", 20, color=C_FOND, weight=BOLD)])
        chD = self.row_chip(3, [am("ተግባቢ", 20, color=C_SOC, weight=BOLD), lat("+ warm", 20, color=C_FOND, weight=BOLD)])
        self.sfx("wrong", -14)
        self.play(rows[1].animate.set_opacity(1), rows[3].animate.set_opacity(1), FadeIn(chB, shift=LEFT * 0.2),
                  FadeIn(chD, shift=LEFT * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 30 if PORTRAIT else 36
        body = [am("መጀመሪያ መመሪያውን (direction) አንብቡ", f, weight=BOLD),
                VGroup(lat("≈", f + 4, weight=BOLD), am("ተመሳሳይ (synonym)", f - 2, weight=BOLD), lat("→", f, weight=BOLD),
                       lat("Affectionate", f - 2, color=C_AFF, weight=BOLD)).arrange(RIGHT, buff=0.18),
                VGroup(lat("↔", f + 4, color=C_ACC, weight=BOLD), am("ተቃራኒ (opposite)", f - 2, color=C_ACC, weight=BOLD),
                       lat("→", f, weight=BOLD), lat("Hatred", f - 2, color=C_HATE, weight=BOLD)).arrange(RIGHT, buff=0.18)]
        g = self.card("የፈተና ምክር · antonym", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for marker, b in (("መጀመሪያ", content[1]), ("ተመሳሳይ", content[2]), ("ወይስ ተቃራኒ", content[3])):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(content[3], color=C_ACC, buff=0.08), run_time=max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok
    def beat_tt_split_result(self, c):
        c.until(self.at(c, "ፎንድሊ፣"))
        Sx = self.split_parts
        ic, lab = Sx["icons"][1], Sx["labs"][1]
        res = pill([heart(0.18, C_FOND), "FONDLY", "=", "በፍቅር", lat("(lovingly)", 22, color=DIM)], C_WORD, 32)
        fit(res)
        res.move_to([L["cx"], M["ttres_y"], 0])
        self.sfx("ding", -10)
        self.play(FadeIn(ic, scale=0.6), FadeIn(lab[:2]), Sx["tiles"][1].animate.set_stroke(C_LY, 6),
                  FadeIn(res, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(res, color=C_ACC, buff=0.06), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_test(self, c):
        Sp = self.show_scale(0.45)
        fm = self.marker("FONDLY", 9, C_WORD, 1)
        am_ = self.marker("Affectionate", 8.5, C_AFF, -1)
        self.sfx("pop", -12)
        self.play(FadeIn(fm), FadeIn(am_), FadeIn(Sp["ro"]), run_time=0.4)
        c.until(self.at(c, "ተመሳሳይ"))
        eq = pill([lat("≈", 30, color=INK, weight=BOLD), am("ተመሳሳይ", 26, color=C_AFF, weight=BOLD), x_mark(r=0.14)],
                  C_BAD, 26).next_to(am_.pl, DOWN, buff=0.12).align_to(am_.pl, RIGHT)
        ag = self.marker("Agreeable", S["side_v"], C_AGR, 1)
        so = self.marker("Sociable", S["side_v"], C_SOC, -1)
        xs = VGroup(*[x_mark(r=0.14).next_to(m.pl, DOWN, buff=0.06) for m in (ag, so)])
        self.sfx("wrong", -14)
        self.play(FadeIn(eq, shift=UP * 0.1), FadeIn(ag), FadeIn(so), run_time=0.4)
        self.play(*[FadeIn(x, scale=0.5) for x in xs], run_time=0.25)
        c.until(self.at(c, "ተቃራኒው"))
        rt = max(0.5, self.at(c, "ሄትሬድ") - c.elapsed)
        self.flip_probe(rt)
        hm = self.marker("Hatred", -10, C_HATE, 1)
        self.sfx("ding", -10)
        self.play(FadeIn(hm, shift=LEFT * 0.2), Indicate(Sp["sc"], color=C_HATE, scale_factor=1.15), run_time=0.4)
        self.play(Circumscribe(hm.pl, color=C_HATE, buff=0.08), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["FOND = መውደድ (to love)", "FONDLY = በፍቅር (lovingly)", "ተቃራኒው → Hatred = ጥላቻ"]


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


# =============================================================== YouTube 16:9
class YouTube(Q09):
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
        with self.cue("fond") as c:
            self.clear(c.t(0.05))
            self.beat_fond(c)
        with self.cue("meaning") as c:
            self.clear(c.t(0.06))
            self.beat_meaning(c)
        with self.cue("flip") as c:
            self.clear(c.t(0.05))
            self.beat_flip(c)
        with self.cue("pos") as c:
            self.beat_pos(c)
        with self.cue("others") as c:
            self.beat_others(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ፎንድ፣", "ፎንድሊ፣", "ተቃራኒው"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "SUBORDINATE — ቀጣዩ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, quick=True)
            self.beat_hook2(c, quick=True)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_instr), run_time=c.t(0.12))
            self.q_opp.set_color(C_FOND)
            c.until(self.at(c, "የፎንድሊ"))
            self.play(FadeIn(self.q_word, scale=1.4), run_time=0.45)
            self.play(Circumscribe(self.q_word, color=C_ACC, buff=0.1), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_split") as c:
            self.clear(0.3)
            self.beat_split(c, quick=True, tt=True)
            self.beat_tt_split_result(c)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
