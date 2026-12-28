"""2017 E.C. SAT · Question 8 — INVINCIBLE, read as an antonym item (answer B, Conquerable).

No option means "invincible", and the keyed answer is its opposite, so the card says ANTONYM · choose the word opposite
in meaning (see question.md). What it shows:
  * HOOK: "INVINCIBLE ↔ ?" with two neutral tags Visible? / Conquerable?. Hook 2: invisible ↔ visible (a slashed eye
    and an open eye) is easy … then INVISIBLE is laid letter-by-letter under INVINCIBLE: only NC ≠ S differ. What does
    INVINCIBLE have to do with seeing?
  * SPLIT: IN (rose: not, a no-sign) + VINC (gold: conquer, a trophy) + IBLE (sky: able to be, a "can" tick).
  * ROOTS: VINC/VICT → VICTory (ድል, trophy) · VICTor (አሸናፊ, medal)  ≠  VIS → VISible · inVISible (eye).
  * THE FORT (live readouts "ሙከራ · attacks" and "ድል · wins"): arrows fly at a fort behind a shield labelled IN; every
    arrow bounces off, wins stay 0 → INVINCIBLE = ሊሸነፍ የማይችል. Remove IN: the IN tile leaves the word AND the shield
    leaves the fort; the next arrow lands, the flag falls, wins = 1 → VINCIBLE = ሊሸነፍ የሚችል = Conquerable.
    The opposites bar: INVINCIBLE ⟷ Conquerable.
  * OTHERS: Breakable (cracked vase: objects) and Debatable (two arguing bubbles: ideas) tested against INVINCIBLE's
    topic (winning / defeat): different topic, not opposites ✗.
Colours: INVINCIBLE / unbeatable fuchsia · IN = not / the shield rose · VINC = conquer / Conquerable gold ·
IBLE = able sky · VIS = see / visible teal · Breakable orange · Debatable lavender · fails red · fits green (after).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import can_sign, debate, eye, fort, medal, no_sign, shield, trophy, vase  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#E879F9"     # INVINCIBLE / unbeatable — fuchsia
C_IN = "#FB7185"       # IN = not / the shield — rose
C_VINC = "#FBBF24"     # VINC = conquer, victory / Conquerable — gold
C_IBLE = "#38BDF8"     # IBLE = able to be — sky
C_VIS = "#2DD4BF"      # VIS = see, visible / invisible — teal
C_BRK = "#FB923C"      # Breakable (objects) — orange
C_DEB = "#C4B5FD"      # Debatable (ideas) — lavender
C_MATCH = C_VEL

_vs.SUB_COLOURS += [(r"INVINCIBLE", C_WORD), (r"\bIN\b", C_IN), (r"VINC", C_VINC), (r"IBLE", C_IBLE),
                    (r"VIS\b|INVISIBLE|invisible|visible|Visible", C_VIS), (r"CONQUERABLE|Conquerable", C_VINC),
                    (r"Breakable", C_BRK), (r"Debatable", C_DEB)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.35), tsz=78, arr=((L["cx"], 3.55), (L["cx"], 2.25)), qm=(L["cx"], 1.55),
             tags=((L["cx"] - 1.6, 0.15), (L["cx"] + 1.6, 0.15)), tagsz=30,
             pair=((L["cx"] - 1.75, 1.2), (L["cx"] + 1.75, 1.2)), es=0.8, inv_y=3.3,
             # split
             w0=(L["cx"], 4.3), wsz=62, wx=(-2.15, 0.0, 2.2), wy=4.3, icon_y=2.85, lab_y=1.45,
             # roots
             vroot=(L["cx"], 4.7), vb=((L["cx"] - 1.6, 3.1), (L["cx"] + 1.6, 3.1)),
             sroot=(L["cx"], 0.5), sb=((L["cx"] - 1.6, -0.95), (L["cx"] + 1.6, -0.95)), neq=(L["cx"] - 0.6, 1.68),
             # fort
             tiles_y=4.65, fort=(1.75, 2.3), fs=0.8, shield=(0.35, 2.15), ss=0.75, ax0=-3.6, ro=(L["cx"], 0.55),
             res=(L["cx"], -0.9),
             # others
             top=(L["cx"], 4.3), cards=((L["cx"] - 1.6, 1.15), (L["cx"] + 1.6, 1.15)), cw=3.0, ch=3.2,
             verdict=(L["cx"], -1.2))
else:
    M = dict(title=(0.0, 2.35), tsz=104, arr=((0.0, 1.45), (0.0, -0.1)), qm=(0.0, -0.85),
             tags=((-4.3, -0.85), (4.3, -0.85)), tagsz=40,
             pair=((-3.4, -0.6), (3.4, -0.6)), es=1.0, inv_y=1.25,
             w0=(0.0, 2.3), wsz=104, wx=(-4.3, 0.0, 4.4), wy=2.3, icon_y=0.45, lab_y=-1.05,
             vroot=(-3.6, 2.2), vb=((-5.2, -0.2), (-2.0, -0.2)),
             sroot=(3.6, 2.2), sb=((2.0, -0.2), (5.2, -0.2)), neq=(0.0, 2.2),
             tiles_y=3.05, fort=(2.3, 0.35), fs=1.05, shield=(0.55, 0.15), ss=1.0, ax0=-6.4, ro=(5.35, 0.45),
             res=(0.0, -2.1),
             top=(0.0, 2.55), cards=((-3.2, -0.45), (3.2, -0.45)), cw=4.6, ch=3.0, verdict=(0.0, -2.35))


def P(xy):
    return np.array([xy[0], xy[1], 0.0])


def pill(parts, color, size=26, fill=BG):
    items = [p if isinstance(p, Mobject) else (am if any(ord(ch) > 0x1200 for ch in p) else lat)(
        p, size, color=color, weight=BOLD) for p in parts]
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
    g = VGroup(box, t.move_to(box))
    g.box, g.txt = box, t
    return g


def word_tiles(size=30, buff=0.12):
    """IN | VINC | IBLE as three small coloured tiles."""
    g = VGroup(part_tile("IN", C_IN, size), part_tile("VINC", C_VINC, size), part_tile("IBLE", C_IBLE, size))
    return g.arrange(RIGHT, buff=buff)


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"
    SPD = 1.0

    def r(self, x):
        return max(1 / 30, x * self.SPD)

    def set_onsets(self, c, markers):
        """the narration's own pauses are not detectable in this voice: lock kit beats to the words instead."""
        ts = [self.at(c, m) for m in markers]
        c.onsets = ts

    # ------------------------------------------------------------------ question card: an ANTONYM item
    def build_question(self, q, highlight=()):
        card = super().build_question(q, highlight=())
        chip_old, ins_old = self.q_stem[0][0], self.q_stem[0][1]
        chip = self.badge("ANTONYM", color=C_IN, size=round(chip_old[1].font_size))
        chip.scale_to_fit_height(chip_old.height).move_to(chip_old)
        txt = "Choose the word opposite in meaning to:"
        ins = lat(txt, round(ins_old.font_size), color=INK)
        ins.src = txt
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
        title = lat("INVINCIBLE", M["tsz"], color=C_WORD, weight=BOLD)
        fit(title, L["max_w"])
        title.move_to(P(M["title"]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), run_time=0.4 if quick else c.t(0.1))
        self.title = title
        if quick:
            return
        a, b = M["arr"]
        arr = DoubleArrow(P(a), P(b), buff=0, color=INK, stroke_width=6, tip_length=0.22)
        opp = am("ተቃራኒ · opposite", 26 if PORTRAIT else 30, color=DIM, weight=BOLD).next_to(arr, RIGHT, buff=0.2)
        qm = lat("?", 84 if PORTRAIT else 100, color=C_ACC, weight=BOLD).move_to(P(M["qm"]))
        self.play(GrowFromCenter(arr), FadeIn(opp), FadeIn(qm, scale=0.5), run_time=c.t(0.12))
        tv, tc = neutral_tag("Visible?", M["tagsz"]), neutral_tag("Conquerable?", M["tagsz"])
        tv.move_to(P(M["tags"][0]))
        tc.move_to(P(M["tags"][1]))
        c.until(self.at(c, "ቪዚብል"))
        self.sfx("pop", -10)
        self.play(FadeIn(tv, shift=UP * 0.3), run_time=0.35)
        c.until(self.at(c, "ኮንከረብል"))
        self.sfx("pop", -10)
        self.play(FadeIn(tc, shift=UP * 0.3), run_time=0.35)
        self.play(Wiggle(qm, scale_value=1.25), run_time=max(1 / 30, c.left(0.7)))
        self.hook_extra = VGroup(arr, opp, qm, tv, tc)

    def beat_hook2(self, c, quick=False):
        """invisible ↔ visible is easy… INVISIBLE under INVINCIBLE: only NC ≠ S. What has it to do with seeing?"""
        if hasattr(self, "hook_extra"):
            self.drop(self.hook_extra, rt=c.t(0.04))
        title = self.title
        es = M["es"]
        e1 = eye(es, C_VIS, slashed=True).move_to(P(M["pair"][0]))
        e2 = eye(es, C_VIS).move_to(P(M["pair"][1]))
        sz = 28 if PORTRAIT else 34
        l1 = lat("invisible", sz, color=C_VIS, weight=BOLD).next_to(e1, DOWN, buff=0.2)
        l2 = lat("visible", sz, color=C_VIS, weight=BOLD).next_to(e2, DOWN, buff=0.2)
        da = DoubleArrow(e1.get_right() + RIGHT * 0.15, e2.get_left() + LEFT * 0.15, buff=0, color=INK,
                         stroke_width=5, tip_length=0.2)
        easy = VGroup(am("ቀላል", sz, color=C_VIS, weight=BOLD), check_mark(C_VIS, r=0.15)).arrange(RIGHT, buff=0.12)
        easy.next_to(da, UP, buff=0.12)
        self.sfx("pop", -12)
        self.play(FadeIn(e1, scale=0.7), FadeIn(l1), run_time=0.4)
        if not quick:
            c.until(self.at(c, "ቪዚብል፣"))
        self.play(FadeIn(e2, scale=0.7), FadeIn(l2), GrowFromCenter(da), run_time=0.45)
        self.play(FadeIn(easy, shift=UP * 0.15), run_time=0.3)
        pair = VGroup(e1, e2, l1, l2, da, easy)
        c.until(self.at(c, "ግን"))
        # INVISIBLE laid letter by letter under INVINCIBLE: INVI · (NC | S) · IBLE
        inv = lat("INVISIBLE", M["tsz"], color=C_VIS, weight=BOLD)
        inv.scale(title[0].height / inv[0].height)
        inv.set_y(M["inv_y"])
        for i in range(4):
            inv[i].set_x(title[i].get_x())
        inv[4].set_x(VGroup(title[4], title[5]).get_x())
        for i in range(5, 9):
            inv[i].set_x(title[i + 1].get_x())
        self.sfx("whoosh", -12)
        self.play(pair.animate.set_opacity(0.25), FadeIn(inv, shift=UP * 0.3), run_time=0.5)
        b1 = SurroundingRectangle(VGroup(title[4], title[5]), color=C_VINC, buff=0.06, corner_radius=0.06)
        b2 = SurroundingRectangle(inv[4], color=C_VIS, buff=0.06, corner_radius=0.06)
        neq = lat("≠", 40 if PORTRAIT else 48, color=C_BAD, weight=BOLD).next_to(b2, DOWN, buff=0.1)
        self.play(Create(b1), Create(b2), FadeIn(neq, scale=1.4), title[4:6].animate.set_color(C_VINC), run_time=0.5)
        if not quick:
            c.until(self.at(c, "ከማየት"))
        qm = lat("?", 72 if PORTRAIT else 90, color=C_ACC, weight=BOLD)
        qm.next_to(e2, RIGHT, buff=0.1)
        self.sfx("boing", -10)
        self.play(e2.animate.set_opacity(1), l2.animate.set_opacity(1), FadeIn(qm, scale=1.5),
                  Circumscribe(title, color=C_ACC, buff=0.1), run_time=0.6)
        self.play(Wiggle(qm), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, inv, pair, b1, b2, neq, qm)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_word, scale=1.4), run_time=0.5)
        c.until(self.at(c, "በትርጉም"))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=DOWN * 0.1), run_time=0.5)
        c.until(self.at(c, "ተቃራኒ"))
        self.play(Circumscribe(self.q_opp, color=C_IN, buff=0.06), self.q_opp.animate.set_color(C_IN),
                  run_time=max(0.3, c.left(0.6)))

    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        c.until(self.at(c, "ኢንቪንሲብል"))
        self.play(Circumscribe(self.q_word, color=C_ACC, buff=0.1), run_time=0.6)
        c.until(self.at(c, "ከኢንቪዚብል"))
        chip = self.row_chip(0, [lat("INVINCIBLE", 22, color=C_WORD, weight=BOLD), lat("≈", 24, color=INK),
                                 lat("INVISIBLE", 22, color=C_VIS, weight=BOLD), eye(0.17, C_VIS, slashed=True)],
                             color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ቪዚብልን"))
        self.play(A[0].animate.set_stroke(C_ACC, width=5), A[2].animate.set_color(C_ACC), run_time=0.4)
        q = lat("?", 40, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2).set_z_index(13)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), run_time=0.35)
        self.play(Wiggle(q), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ split: IN + VINC + IBLE
    def beat_split(self, c, quick=False, tt=False):
        word = lat("INVINCIBLE", M["wsz"], color=C_WORD, weight=BOLD).move_to(P(M["w0"]))
        fit(word, L["max_w"])
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=1.2), run_time=self.r(0.45) if quick else c.t(0.06))
        parts = [word[0:2], word[2:6], word[6:10]]
        cols = (C_IN, C_VINC, C_IBLE)
        if not quick:
            c.until(self.at(c, "ለሶስት"))
        tiles = VGroup()
        for p, x, col in zip(parts, M["wx"], cols):
            tgt = p.copy().set_color(col).move_to([L["cx"] + x, M["wy"], 0])
            box = RoundedRectangle(corner_radius=0.14, width=tgt.width + 0.4, height=tgt.height + 0.4, stroke_color=col,
                                   stroke_width=3, fill_color=C_CARD, fill_opacity=1).move_to(tgt).set_z_index(-1)
            tiles.add(box)
        self.sfx("pop", -10)
        self.play(*[p.animate.set_color(col).move_to(b) for p, b, col in zip(parts, tiles, cols)],
                  *[FadeIn(b) for b in tiles], run_time=self.r(0.6))
        sz = 26 if PORTRAIT else 32
        icons = [no_sign(0.55 if PORTRAIT else 0.7, C_IN), trophy(0.75 if PORTRAIT else 0.95, C_VINC),
                 can_sign(0.55 if PORTRAIT else 0.7, C_IBLE)]
        labs = [("አይደለም", "not"), ("ማሸነፍ", "conquer"), ("የሚቻል", "able to be")]
        marks = ("ኢን፣", "ቪንክ፣", "ኢብል") if not tt else ("ኢን፣", "ቪንክ፣", None)
        shown = VGroup()
        for k, (ic, (amh, en), col, mk) in enumerate(zip(icons, labs, cols, marks)):
            x = L["cx"] + M["wx"][k]
            ic.move_to([x, M["icon_y"], 0])
            lab = VGroup(am(amh, sz, color=col, weight=BOLD), lat(en, sz - 8, color=DIM)).arrange(DOWN, buff=0.06)
            lab.move_to([x, M["lab_y"], 0])
            if not quick or tt:
                if mk is None:
                    continue
                c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(ic, scale=0.6), FadeIn(lab, shift=UP * 0.15), Indicate(parts[k], color=col, scale_factor=1.1),
                      run_time=self.r(0.45))
            shown.add(ic, lab)
        self.split = dict(word=word, parts=parts, tiles=tiles, extra=shown)
        if not quick:
            self.play(Indicate(shown, color=C_ACC, scale_factor=1.03), run_time=max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ roots: VINC/VICT ≠ VIS
    def root_box(self, text, amh, color, icon):
        t = VGroup(lat(text, 34 if PORTRAIT else 40, color=color, weight=BOLD), lat("=", 30, weight=BOLD),
                   am(amh, 30 if PORTRAIT else 36, color=color, weight=BOLD)).arrange(RIGHT, buff=0.15)
        icon.scale_to_fit_height(0.75 if PORTRAIT else 0.9)
        inner = VGroup(icon, t).arrange(RIGHT, buff=0.3)
        box = RoundedRectangle(corner_radius=0.16, width=inner.width + 0.5, height=inner.height + 0.36, stroke_color=color,
                               stroke_width=4, fill_color=C_CARD, fill_opacity=1)
        return VGroup(box, inner.move_to(box))

    def branch_word(self, word, k, amh, color, icon=None):
        sz = 30 if PORTRAIT else 36
        w = lat(word, sz, color=INK, weight=BOLD)
        w[0:k].set_color(color) if k > 0 else None
        rows = [w]
        if amh:
            rows.append(am(amh, sz - 4, color=color, weight=BOLD))
        g = VGroup(*rows).arrange(DOWN, buff=0.08)
        if icon is not None:
            icon.scale_to_fit_height(0.6 if PORTRAIT else 0.75)
            g = VGroup(icon, g).arrange(RIGHT if not PORTRAIT else DOWN, buff=0.2)
        return g

    def beat_vinc(self, c):
        vr = self.root_box("VINC / VICT", "ማሸነፍ", C_VINC, trophy(1, C_VINC)).move_to(P(M["vroot"]))
        fit(vr, L["max_w"] if PORTRAIT else 6.3)
        self.sfx("pop", -10)
        self.play(FadeIn(vr, scale=0.8), run_time=c.t(0.08))
        b1 = self.branch_word("VICTory", 4, "ድል", C_VINC, trophy(1, C_VINC)).move_to(P(M["vb"][0]))
        b2 = self.branch_word("VICTor", 4, "አሸናፊ", C_VINC, medal(1, C_VINC)).move_to(P(M["vb"][1]))
        ls = VGroup(*[Line(vr.get_bottom(), b.get_top(), color=C_VINC, stroke_width=3, buff=0.1) for b in (b1, b2)])
        c.until(self.at(c, "ቪክትሪ"))
        self.sfx("pop", -12)
        self.play(Create(ls[0]), FadeIn(b1, shift=DOWN * 0.2), run_time=0.45)
        c.until(self.at(c, "ቪክተር"))
        self.sfx("pop", -12)
        self.play(Create(ls[1]), FadeIn(b2, shift=DOWN * 0.2), run_time=0.45)
        c.until(self.at(c, "ከማየት") - 0.3)
        sr = self.root_box("VIS", "ማየት", C_VIS, eye(1, C_VIS)).move_to(P(M["sroot"]))
        s1 = self.branch_word("VISible", 3, None, C_VIS).move_to(P(M["sb"][0]))
        s2 = self.branch_word("inVISible", 0, None, C_VIS).move_to(P(M["sb"][1]))
        s2[0][2:5].set_color(C_VIS)
        ls2 = VGroup(*[Line(sr.get_bottom(), b.get_top(), color=C_VIS, stroke_width=3, buff=0.1) for b in (s1, s2)])
        self.sfx("pop", -12)
        self.play(FadeIn(sr, scale=0.8), run_time=0.4)
        self.play(Create(ls2), FadeIn(s1), FadeIn(s2), run_time=0.4)
        neq = lat("≠", 80 if PORTRAIT else 110, color=C_BAD, weight=BOLD).move_to(P(M["neq"]))
        lab = am("አይገናኝም", 26 if PORTRAIT else 30, color=C_BAD, weight=BOLD)
        lab.next_to(neq, RIGHT if PORTRAIT else DOWN, buff=0.15 if PORTRAIT else 0.05)
        self.sfx("wrong", -14)
        self.play(FadeIn(neq, scale=1.6), FadeIn(lab), run_time=0.4)
        self.play(Wiggle(neq), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ the fort: who can win?
    def build_fort(self):
        self.att = ValueTracker(0)
        self.win = ValueTracker(0)
        tiles = word_tiles(26 if PORTRAIT else 32).move_to([L["cx"], M["tiles_y"], 0])
        eqw = VGroup(lat("=", 30, weight=BOLD), lat("INVINCIBLE", 30 if PORTRAIT else 34, color=C_WORD, weight=BOLD)
                     ).arrange(RIGHT, buff=0.15)
        hdr = VGroup(tiles, eqw).arrange(RIGHT, buff=0.25).move_to([L["cx"], M["tiles_y"], 0])
        fit(hdr)
        ft = fort(M["fs"]).move_to(P(M["fort"]))
        sh = shield(M["ss"], C_IN, "IN", 34).move_to(P(M["shield"]))
        ground = Line([L["cx"] - L["max_w"] / 2, ft.body.get_bottom()[1], 0],
                      [ft.get_right()[0] + 0.4, ft.body.get_bottom()[1], 0], color=DIM, stroke_width=3)
        sz = 28 if PORTRAIT else 32
        ra = VGroup(am("ሙከራ", sz, color=INK, weight=BOLD), lat("attacks", sz - 10, color=DIM),
                    self.readout("", self.att, "", decimals=0, color=INK, size=sz + 6)).arrange(RIGHT, buff=0.15)
        rw = VGroup(am("ድል", sz, color=C_VINC, weight=BOLD), lat("wins", sz - 10, color=DIM),
                    self.readout("", self.win, "", decimals=0, color=C_VINC, size=sz + 6)).arrange(RIGHT, buff=0.15)
        if PORTRAIT:
            ros = VGroup(ra, rw).arrange(RIGHT, buff=0.6)
        else:
            ros = VGroup(ra, rw).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        panel = SurroundingRectangle(ros, buff=0.22, corner_radius=0.14, color=DIM, stroke_width=2,
                                     fill_color=C_PANEL, fill_opacity=1)
        ro = VGroup(panel, ros).move_to(P(M["ro"]))
        self.fort_parts = dict(hdr=hdr, tiles=tiles, eqw=eqw, ft=ft, sh=sh, ground=ground, ro=ro, rw=rw)
        return self.fort_parts

    def shoot(self, hit=False, rt=0.7):
        F = self.fort_parts
        y = F.setdefault("y", F["sh"].get_y() + (0.15 if PORTRAIT else 0.2))  # fixed: the shield later flies away
        start = np.array([M["ax0"], y, 0])
        stop = (F["ft"].body.get_left() + RIGHT * 0.05) if hit else (F["sh"].get_left() + RIGHT * 0.1)
        stop = np.array([stop[0], y, 0])
        a = Arrow(start, start + RIGHT * 0.9, buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        self.sfx("whoosh", -16)
        self.add(a)
        self.play(a.animate.shift(stop - a.get_right()), self.att.animate.increment_value(1),
                  run_time=self.r(rt * 0.55), rate_func=rate_functions.ease_in_quad)
        if hit:
            self.sfx("pop", -8)
            self.play(Flash(stop, color=C_VINC, line_length=0.22, num_lines=12), run_time=self.r(rt * 0.3))
            self.fort_parts["arrows"] = self.fort_parts.get("arrows", VGroup()).add(a)
        else:
            self.sfx("tick", -8)
            self.play(Rotate(a, angle=2.4, about_point=a.get_right()), a.animate.shift(LEFT * 0.6 + DOWN * 0.9).set_opacity(0),
                      Flash(stop, color=C_IN, line_length=0.18, num_lines=10, flash_radius=0.25),
                      F["sh"][0].animate.set_stroke(WHITE, 8), run_time=self.r(rt * 0.45))
            F["sh"][0].set_stroke(C_IN, 6)
            self.remove(a)

    def result(self, parts, color):
        t = VGroup(*parts).arrange(RIGHT, buff=0.16)
        if PORTRAIT and t.width > L["max_w"] - 0.5:
            k = len(parts) // 2 + (1 if len(parts) % 2 else 0)
            t = VGroup(VGroup(*parts[:k]).arrange(RIGHT, buff=0.16), VGroup(*parts[k:]).arrange(RIGHT, buff=0.16)
                       ).arrange(DOWN, buff=0.14)
        fit(t, L["max_w"] - 0.5)
        box = SurroundingRectangle(t, color=color, buff=0.18, corner_radius=0.14, stroke_width=3, fill_color=BG,
                                   fill_opacity=0.95)
        return VGroup(box, t).move_to(P(M["res"]))

    def beat_meaning(self, c, quick=False):
        F = self.build_fort()
        self.play(FadeIn(F["hdr"], shift=DOWN * 0.2), Create(F["ground"]), FadeIn(F["ft"], shift=UP * 0.2),
                  run_time=self.r(0.5))
        self.play(FadeIn(F["sh"], shift=LEFT * 0.3), FadeIn(F["ro"]), Indicate(F["tiles"][0], color=C_IN, scale_factor=1.1),
                  run_time=self.r(0.45))
        self.shoot(rt=0.75)
        self.shoot(rt=0.75)
        if not quick:
            c.until(self.at(c, "ሊሸነፍ") - 0.1)
        res = self.result([lat("INVINCIBLE", 32, color=C_WORD, weight=BOLD), lat("=", 32, weight=BOLD),
                           am("ሊሸነፍ የማይችል", 34, color=C_WORD, weight=BOLD), lat("(unbeatable)", 24, color=DIM)], C_WORD)
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=self.r(0.45))
        self.shoot(rt=0.7)
        self.frozen(F["rw"], Indicate(F["rw"], color=C_VINC, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))
        self.res = res

    def beat_flip(self, c, quick=False):
        F = self.fort_parts
        if not quick:
            c.until(self.at(c, "ኢን"))
        tin = F["tiles"][0]
        cross = Line(tin.get_corner(DL), tin.get_corner(UR), color=C_BAD, stroke_width=7).set_z_index(8)
        self.sfx("tick", -6)
        self.play(Create(cross), Circumscribe(F["sh"], color=C_BAD, buff=0.08), run_time=self.r(0.45))
        newq = lat("VINCIBLE", 30 if PORTRAIT else 34, color=C_VINC, weight=BOLD)
        newq.move_to(F["eqw"][1], aligned_edge=LEFT).shift(LEFT * tin.width / 2)
        self.sfx("whoosh", -10)
        self.play(VGroup(tin, cross).animate.shift(UP * 1.3).set_opacity(0),
                  F["sh"].animate.shift(UP * 2.6 + LEFT * 0.4).rotate(0.8).set_opacity(0),
                  VGroup(F["tiles"][1:]).animate.shift(LEFT * tin.width / 2),
                  FadeOut(F["eqw"][1]), FadeIn(newq), F["eqw"][0].animate.shift(LEFT * tin.width / 2),
                  run_time=self.r(0.6))
        self.remove(F["sh"], tin, cross)
        if not quick:
            c.until(self.at(c, "ሊሸነፍ") - 0.5)
        self.shoot(hit=True, rt=0.8)
        ft = F["ft"]
        pivot = ft.pole.get_start()
        self.sfx("boing", -10)
        self.play(Rotate(VGroup(ft.pole, ft.flag), angle=-1.35, about_point=pivot), self.win.animate.set_value(1),
                  ft.body.animate.set_stroke(C_VINC, 6), run_time=self.r(0.55))
        res2 = self.result([lat("VINCIBLE", 32, color=C_VINC, weight=BOLD), lat("=", 32, weight=BOLD),
                            am("ሊሸነፍ የሚችል", 34, color=C_VINC, weight=BOLD), lat("(can be beaten)", 24, color=DIM)],
                           C_VINC)
        self.play(FadeOut(self.res), FadeIn(res2, shift=UP * 0.2), run_time=self.r(0.45))
        if not quick:
            c.until(self.at(c, "ኮንከረብል") - 0.15)
        cq = pill(["= Conquerable"], C_VINC, 30 if PORTRAIT else 34).next_to(res2, UP, buff=0.18)
        if not PORTRAIT:
            cq.next_to(res2, RIGHT, buff=0.2)
            VGroup(res2, cq).set_x(0)
        else:
            cq.set_x(L["cx"])
        self.sfx("ding", -8)
        self.play(FadeIn(cq, scale=1.3), Indicate(F["rw"][2], color=C_VINC, scale_factor=1.2), run_time=self.r(0.45))
        self.play(Indicate(cq, color=C_ACC, scale_factor=1.06),
                  run_time=max(1 / 30, c.left(0.6)) if not quick else self.r(0.3))
        self.res2, self.cq = res2, cq

    def opposites_bar(self, y):
        a = pill(["INVINCIBLE"], C_WORD, 28 if PORTRAIT else 32)
        b = pill(["Conquerable"], C_VINC, 28 if PORTRAIT else 32)
        la = am("ሊሸነፍ የማይችል", 22 if PORTRAIT else 26, color=C_WORD).next_to(a, DOWN, buff=0.08)
        lb = am("ሊሸነፍ የሚችል", 22 if PORTRAIT else 26, color=C_VINC).next_to(b, DOWN, buff=0.08)
        A, B = VGroup(a, la), VGroup(b, lb)
        g = VGroup(A, B).arrange(RIGHT, buff=1.6 if PORTRAIT else 2.6)
        arr = DoubleArrow(a.get_right() + RIGHT * 0.1, b.get_left() + LEFT * 0.1, buff=0, color=INK, stroke_width=5,
                          tip_length=0.18)
        lab = am("ተቃራኒ", 22 if PORTRAIT else 26, color=INK, weight=BOLD).next_to(arr, UP, buff=0.06)
        out = VGroup(g, arr, lab)
        fit(out)
        return out.move_to([L["cx"], y, 0])

    # ------------------------------------------------------------------ the others: different topics
    def cand_card(self, word, color, icon, topic):
        w, h = M["cw"], M["ch"]
        box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=color, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        t = lat(word, 30 if PORTRAIT else 36, color=color, weight=BOLD)
        icon.scale_to_fit_height(1.0 if PORTRAIT else 1.1)
        tp = am(topic, 22 if PORTRAIT else 26, color=INK, weight=BOLD)
        inner = VGroup(t, icon, tp).arrange(DOWN, buff=0.22)
        fit(inner, w - 0.3)
        return VGroup(box, inner.move_to(box))

    def beat_others(self, c):
        top = VGroup(pill(["INVINCIBLE"], C_WORD, 30 if PORTRAIT else 36),
                     VGroup(trophy(0.45, C_VINC), am("ርዕሱ · ማሸነፍ / መሸነፍ", 24 if PORTRAIT else 28, color=C_VINC,
                                                     weight=BOLD)).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.15)
        fit(top)
        top.move_to(P(M["top"]))
        self.play(FadeIn(top, shift=DOWN * 0.2), run_time=c.t(0.06))
        cards = [self.cand_card("Breakable", C_BRK, vase(1, C_BRK), "የሚሰበር ዕቃ · object"),
                 self.cand_card("Debatable", C_DEB, debate(1, C_DEB), "የሚያከራክር ሀሳብ · idea")]
        marks = ("ብሬከብል", "ዲቤተብል")
        links = VGroup()
        xs = VGroup()
        for card, xy, mk in zip(cards, M["cards"], marks):
            card.move_to(P(xy))
            c.until(self.at(c, mk))
            ln = DashedLine(top.get_bottom() + DOWN * 0.05, card.get_top() + UP * 0.05, color=INK, stroke_width=3,
                            dash_length=0.1)
            q = am("ተቃራኒ?", 22 if PORTRAIT else 26, color=INK, weight=BOLD).move_to(ln.get_center())
            q.add_background_rectangle(color=BG, opacity=0.95, buff=0.05)
            self.sfx("pop", -12)
            self.play(FadeIn(card, shift=UP * 0.2), Create(ln), FadeIn(q), run_time=0.5)
            self.play(Indicate(card[1][1], color=card[0].get_stroke_color(), scale_factor=1.1), run_time=0.5)
            links.add(VGroup(ln, q))
            xm = x_mark(r=0.22).move_to(card[0].get_corner(UR) + LEFT * 0.3 + DOWN * 0.3).set_z_index(10)
            xs.add(xm)
        c.until(self.at(c, "ሁለቱም") - 0.1)
        v = pill([x_mark(r=0.15), am("ሁለቱም ተቃራኒ አይደሉም · different topic", 24 if PORTRAIT else 28, color=C_BAD,
                                     weight=BOLD)], C_BAD)
        fit(v)
        v.move_to(P(M["verdict"]))
        self.sfx("wrong", -12)
        self.play(*[FadeIn(x, scale=0.5) for x in xs], *[l.animate.set_color(C_BAD) for l in links],
                  FadeIn(v, shift=UP * 0.2), run_time=0.5)
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        A = self.opts[0]
        ch1 = self.row_chip(0, [eye(0.17, C_VIS), lat("visible ↔ invisible", 22, color=C_VIS, weight=BOLD),
                                check_mark(C_VIS, r=0.13)], color=C_VIS)
        self.sfx("pop", -12)
        self.play(A.animate.set_opacity(1), FadeIn(ch1, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "የኢንቪንሲብል") - 0.1)
        ch2 = self.row_chip(0, [eye(0.17, C_VIS), lat("visible ↔ INVINCIBLE", 22, color=C_WORD, weight=BOLD),
                                x_mark(r=0.13)], color=C_BAD)
        self.sfx("wrong", -14)
        self.play(FadeOut(ch1), FadeIn(ch2, shift=LEFT * 0.2), run_time=0.45)
        self.play(Wiggle(ch2), run_time=max(1 / 30, c.left(0.6)))

    def beat_tip(self, c):
        f = 30 if PORTRAIT else 36
        body = [am("① ተመሳሳይ የሚመስሉ ቃላትን አትመኑ", f, weight=BOLD),
                lat("INVINCIBLE ≠ INVISIBLE", f - 4, weight=BOLD, t2c={"INVINCIBLE": C_WORD, "INVISIBLE": C_VIS}),
                am("② ሁልጊዜ የቃሉን ስር (root) ፈልጉ", f, weight=BOLD),
                lat("VINC = conquer  ·  VIS = see", f - 4, weight=BOLD,
                    t2c={"VINC": C_VINC, "conquer": C_VINC, "VIS": C_VIS, "see": C_VIS})]
        g = self.card("የፈተና ምክር · antonym", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, bs in (("ተመሳሳይ", content[1:3]), ("ሁልጊዜ", content[3:5])):
            c.until(self.at(c, marker))
            self.play(FadeIn(bs[0], shift=UP * 0.2), run_time=0.4)
            self.play(FadeIn(bs[1], shift=UP * 0.2), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ TikTok
    def beat_tt_split_result(self, c):
        c.until(self.at(c, "ሊሸነፍ") - 0.1)
        sh = shield(0.45, C_IN, "IN", 30)
        res = self.result([sh, lat("INVINCIBLE", 30, color=C_WORD, weight=BOLD), lat("=", 30, weight=BOLD),
                           am("ሊሸነፍ የማይችል", 34, color=C_WORD, weight=BOLD)], C_WORD)
        res.move_to([L["cx"], -0.4, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(res[1], color=C_ACC, scale_factor=1.05), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_test(self, c):
        sz = 30
        e = eye(0.55, C_VIS)
        v1 = VGroup(e, lat("Visible", sz, color=C_VIS, weight=BOLD), lat("=", sz, weight=BOLD),
                    am("ማየት", sz + 2, color=C_VIS, weight=BOLD), x_mark(r=0.18)).arrange(RIGHT, buff=0.18)
        v1.move_to([L["cx"], 4.5, 0])
        others = VGroup(pill(["Breakable", x_mark(r=0.13)], C_BRK, 24), pill(["Debatable", x_mark(r=0.13)], C_DEB, 24)
                        ).arrange(RIGHT, buff=0.3).move_to([L["cx"], 3.4, 0])
        self.sfx("wrong", -14)
        self.play(FadeIn(v1, shift=DOWN * 0.2), run_time=0.45)
        self.play(FadeIn(others, shift=DOWN * 0.15), run_time=0.35)
        tiles = word_tiles(34).move_to([L["cx"], 2.0, 0])
        c.until(self.at(c, "ኮንከረብል") - 0.4)
        self.play(FadeIn(tiles, shift=UP * 0.2), run_time=0.35)
        cross = Line(tiles[0].get_corner(DL), tiles[0].get_corner(UR), color=C_BAD, stroke_width=7)
        self.sfx("tick", -6)
        self.play(Create(cross), run_time=0.25)
        self.play(VGroup(tiles[0], cross).animate.shift(UP * 0.8).set_opacity(0),
                  VGroup(tiles[1:]).animate.shift(LEFT * tiles[0].width / 2), run_time=0.4)
        res = self.result([lat("VINCIBLE", 30, color=C_VINC, weight=BOLD), lat("=", 30, weight=BOLD),
                           lat("Conquerable", 32, color=C_VINC, weight=BOLD), lat("=", 30, weight=BOLD),
                           am("ሊሸነፍ የሚችል", 32, color=C_VINC, weight=BOLD)], C_VINC)
        res.move_to([L["cx"], 0.55, 0])
        self.sfx("ding", -8)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=0.4)
        bar = self.opposites_bar(-1.25)
        self.play(FadeIn(bar, shift=UP * 0.2), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["INVINCIBLE = ሊሸነፍ የማይችል", "IN ን አውጡ → ተቃራኒ (opposite)", "Conquerable = ሊሸነፍ የሚችል"]


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


# =============================================================== YouTube 16:9
class YouTube(Q08):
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
        with self.cue("vinc") as c:
            self.clear(c.t(0.05))
            self.beat_vinc(c)
        with self.cue("meaning") as c:
            self.clear(c.t(0.05))
            self.beat_meaning(c)
        with self.cue("flip") as c:
            self.beat_flip(c)
        with self.cue("others") as c:
            self.clear(c.t(0.05))
            self.beat_others(c)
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
            self.set_onsets(c, ("ሊሸነፍ የማይችል", "ተቃራኒው", "ሊሸነፍ የሚችል"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "FONDLY — ቀጣዩ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, quick=True)
            self.beat_hook2(c, quick=True)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_instr), run_time=c.t(0.12))
            self.q_opp.set_color(C_IN)
            c.until(self.at(c, "የኢንቪንሲብል"))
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
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 9", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
