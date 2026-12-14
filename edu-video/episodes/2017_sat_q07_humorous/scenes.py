"""2017 E.C. SAT · Question 7 — synonym: HUMOROUS  (answer A, Amusing).

The stem is one word: the kit's question card spells out the section instruction (SYNONYM · choose the word closest
in meaning) above a big HUMOROUS (recoloured rose here: HUMOROUS / laughter's colour all episode). What it shows:
  * HOOK: "HUMOROUS = ?" over a microphone telling a joke (speech bubble "ቀልድ…"); two neutral tags Amusing? /
    Satisfying?. Hook 2: a listener laughs (ha ha) AND feels satisfied (ahh ✓) — both reactions sit inside one dashed
    frame "after a joke"; the question is which one the WORD means (neither tag is marked).
  * SPLIT: HUMOROUS breaks into HUMOR (rose: ቀልድ, a joke bubble) + -OUS (amber: የተሞላ · full of, an empty jar).
  * -OUS FAMILY: danger+ous → dangerous = አደጋ የተሞላ (warning sign), fame+ous → famous = ዝና የተሞላ (star),
    humor+ous → HUMOROUS = ቀልድ የተሞላ: "ha" tokens drop into the jar and fill it → = አስቂኝ (funny).
  * LAUGH METER: a half-dial gauge with a live "ሳቅ n %" readout. HUMOROUS swings the needle to 90 % and leaves a
    rose notch there. Each option tile is tested on the slot under the dial:
      B Doubting — a thinking face with a "?" bubble (sky): the needle only twitches, 0 % ✗.
      C Satiating + D Satisfying — a full plate and a glass filled to the brim (teal: full · enough); "≈ twins":
        same meaning as each other, so neither can be the single answer; the needle stays at 0; one strike, both out.
      A Amusing — a laughing face "ha ha!": the needle climbs to the HUMOROUS notch → green ring, "ገጠመ!".
  * TIP: root + suffix (HUMOR + OUS = full of humour) and remove twin options.
Colours: HUMOROUS / humour / laughter rose · -OUS "full of" amber · doubt sky · full/enough (Satiating, Satisfying)
teal · fails red · fits green (after the explanation only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (face, gauge, gauge_point, glass_full, jar, needle, needle_angle, plate,  # noqa: E402
                        speech_bubble, thought_bubble)

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#FB7185"     # HUMOROUS, humour, laughter — rose
C_SUF = "#FBBF24"      # -OUS = full of — amber
C_DOUBT = "#38BDF8"    # Doubting — sky
C_FULL = "#2DD4BF"     # Satiating / Satisfying: full · enough — teal
C_MATCH = C_VEL        # fits — green
WORDS = {"A": "Amusing", "B": "Doubting", "C": "Satiating", "D": "Satisfying"}
TARGET = 90            # where HUMOROUS puts the laugh-meter needle (%)

_vs.SUB_COLOURS += [(r"HUMOROUS|HUMOR|humour", C_WORD), (r"-OUS", C_SUF), (r"Satiating|Satisfying", C_FULL)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.55), tsize=80, mic=(L["cx"] - 1.6, 2.2), ms=0.8, bub=(L["cx"] - 0.35, 3.45), bs=0.8,
             lis=(L["cx"] + 1.55, 2.0), ls=0.62, tags=((L["cx"] - 1.6, 0.25), (L["cx"] + 1.6, 0.25)), tagsz=30,
             mq=(L["cx"], -1.65),
             # split
             w0=(L["cx"], 3.9), wsz=64, wl=(L["cx"] - 1.5, 3.9), wr=(L["cx"] + 1.95, 3.9),
             il=(L["cx"] - 1.5, 2.3), ir=(L["cx"] + 1.95, 2.3), ll=(L["cx"] - 1.5, 0.95), lr=(L["cx"] + 1.75, 0.95),
             res=(L["cx"], -0.6),
             rows_top=4.2,
             # meter
             piv=(L["cx"], 2.3), R=1.6, mtitle=(L["cx"], 4.45), slot=(L["cx"], 1.6), twin_dx=1.35,
             illus=(L["cx"] - 1.95, 0.5), illus_h=1.0, cap=(L["cx"] + 0.95, 0.75), verd=(L["cx"] + 0.95, 0.02),
             capw=3.6, tile_w=2.35, tray_y=(-0.85, -1.6), tw=(L["cx"] - 1.95, -0.25))
else:
    M = dict(title=(0.0, 2.85), tsize=100, mic=(-2.2, -0.2), ms=1.0, bub=(-0.6, 1.25), bs=1.0,
             lis=(2.3, -0.25), ls=0.85, tags=((-4.6, -1.5), (4.6, -1.5)), tagsz=38,
             mq=(0.0, -2.35),
             w0=(0.0, 2.3), wsz=104, wl=(-3.3, 2.3), wr=(3.3, 2.3),
             il=(-3.3, 0.45), ir=(3.3, 0.45), ll=(-3.3, -1.2), lr=(3.3, -1.2),
             res=(0.0, -2.1),
             rows_top=2.9,
             piv=(-2.7, -0.45), R=2.25, mtitle=(-2.7, 2.6), slot=(-2.7, -1.2), twin_dx=1.4,
             illus=(4.2, 1.35), illus_h=1.7, cap=(4.2, -0.15), verd=(4.2, -1.15),
             capw=4.3, tile_w=2.55, tray_y=(-2.3,))


def P(xy):
    return np.array([xy[0], xy[1], 0.0])


# =============================================================== small drawings / widgets
def tile(letter, word, w, color=DIM, size=24):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=0.6, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=color, stroke_width=3)
    t = VGroup(lat(letter, size, color=C_ACCENT, weight=BOLD), lat(word, size, weight=BOLD)).arrange(RIGHT, buff=0.16)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    g = VGroup(box, t.move_to(box)).set_z_index(6)
    g.box, g.word = box, t[1]
    return g


def neutral_tag(text, size):
    t = lat(text, size, color=INK, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.6, height=t.height + 0.4, stroke_color=INK,
                           stroke_width=3, fill_color=C_CARD, fill_opacity=1)
    return VGroup(box, t.move_to(box))


def pill(parts, color, size=24):
    """a rounded label; parts: list of (text, maker) or mobjects."""
    items = [p if isinstance(p, Mobject) else (am if any(ord(ch) > 0x1200 for ch in p) else lat)(
        p, size, color=color, weight=BOLD) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=0.15)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def mic(s=1.0):
    head = RoundedRectangle(corner_radius=0.3, width=0.62, height=0.85, fill_color="#94A3B8", fill_opacity=1,
                            stroke_color=INK, stroke_width=3)
    grill = VGroup(*[Line([-0.22, y, 0], [0.22, y, 0], stroke_color="#475569", stroke_width=2)
                     for y in (0.18, 0.03, -0.12)]).move_to(head)
    neck = Rectangle(width=0.16, height=0.8, fill_color="#334155", fill_opacity=1, stroke_color=INK,
                     stroke_width=2).next_to(head, DOWN, buff=0)
    stand = Line(neck.get_bottom(), neck.get_bottom() + DOWN * 0.7, stroke_color="#64748B", stroke_width=5)
    foot = Line(stand.get_end() + LEFT * 0.45, stand.get_end() + RIGHT * 0.45, stroke_color="#64748B", stroke_width=6)
    return VGroup(stand, foot, neck, head, grill).scale(s)


def warn_sign(s=1.0):
    tri = Triangle(fill_color="#F59E0B", fill_opacity=1, stroke_color=INK, stroke_width=3).scale(0.42)
    ex = lat("!", 30, color=BG, weight=BOLD).move_to(tri.get_center() + DOWN * 0.06)
    return VGroup(tri, ex).scale(s)


def star_icon(s=1.0):
    return Star(5, outer_radius=0.4, inner_radius=0.17, fill_color=C_ACC, fill_opacity=1, stroke_color=INK,
                stroke_width=2).scale(s)


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"
    SPD = 1.0       # TikTok runs the lab beats faster

    def r(self, x):
        return max(1 / 30, x * self.SPD)

    # ------------------------------------------------------------------ question card (kit: one-word stem)
    def build_question(self, q, highlight=()):
        card = super().build_question(q, highlight=())
        self.q_hl.set_color(C_WORD)
        self.q_instr, self.q_word = self.q_stem[0], self.q_stem[1]
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        title = lat("HUMOROUS", M["tsize"], color=C_WORD, weight=BOLD)
        eq = lat("= ?", M["tsize"] * 0.7, color=INK, weight=BOLD).next_to(title, RIGHT, buff=0.3)
        tt = VGroup(title, eq)
        fit(tt, L["max_w"])
        tt.move_to(P(M["title"]))
        mc = mic(M["ms"]).move_to(P(M["mic"]))
        bub = speech_bubble("ቀልድ …", M["bs"], C_WORD, 34)
        bub.text.become(am("ቀልድ …", 34, color=C_WORD, weight=BOLD).scale(M["bs"]).move_to(bub.body))
        bub.move_to(P(M["bub"]))
        ta, tsat = neutral_tag("Amusing?", M["tagsz"]), neutral_tag("Satisfying?", M["tagsz"])
        ta.move_to(P(M["tags"][0]))
        tsat.move_to(P(M["tags"][1]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), FadeIn(eq), run_time=c.t(0.1 * f))
        self.play(FadeIn(mc, shift=UP * 0.2), FadeIn(bub, scale=0.6), run_time=c.t(0.12 * f))
        self.hook = VGroup(tt, mc, bub)
        self.hp = dict(title=title, eq=eq, mc=mc, bub=bub, ta=ta, tsat=tsat)
        if f < 1.0:
            self.play(FadeIn(ta, shift=UP * 0.2), FadeIn(tsat, shift=UP * 0.2), run_time=0.4)
        else:
            c.until(self.at(c, "አሚዩዚንግ"))
            self.sfx("pop", -10)
            self.play(FadeIn(ta, shift=UP * 0.3), run_time=0.4)
            c.until(self.at(c, "ሳቲስፋይንግ"))
            self.sfx("pop", -10)
            self.play(FadeIn(tsat, shift=UP * 0.3), run_time=0.4)
            self.play(Wiggle(eq, scale_value=1.25), run_time=max(1 / 30, c.left(0.6)))
        self.hook.add(ta, tsat)

    def beat_hook2(self, c, quick=False):
        """a listener laughs AND feels satisfied — both reactions belong to 'after a joke'; which one is the WORD?"""
        H = self.hp
        lis = face("blank", M["ls"]).move_to(P(M["lis"]))
        self.play(FadeIn(lis, shift=LEFT * 0.3), run_time=0.4 if quick else c.t(0.06))
        if not quick:
            c.until(self.at(c, "ትስቃላችሁ"))
        laugh = face("laugh", M["ls"]).move_to(lis)
        ha = lat("ha ha!", 30 if PORTRAIT else 36, color=C_WORD, weight=BOLD).next_to(lis, UP, buff=0.12)
        self.sfx("boing", -14)
        self.play(Transform(lis, laugh), FadeIn(ha, shift=UP * 0.2), run_time=0.45)
        if not quick:
            c.until(self.at(c, "ትረካላችሁም"))
        ahh = VGroup(lat("ahh", 28 if PORTRAIT else 32, color=C_FULL, weight=BOLD), check_mark(C_FULL, r=0.14)
                     ).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            ahh.next_to(lis, DOWN, buff=0.15)
        else:
            ahh.next_to(lis, RIGHT, buff=0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(ahh, scale=0.6), run_time=0.4)
        story = VGroup(H["mc"], H["bub"], lis, ha, ahh, H["ta"], H["tsat"])
        frame = DashedVMobject(SurroundingRectangle(story, buff=0.15, corner_radius=0.2, stroke_width=3, color=INK),
                               num_dashes=70)
        lab = am("ከቀልድ በኋላ · after a joke", 24 if PORTRAIT else 26, color=INK, weight=BOLD)
        if PORTRAIT:
            lab.next_to(frame, DOWN, buff=0.1)
        else:   # under the frame, left (the big title sits right above it)
            lab.next_to(frame, DOWN, buff=0.1).align_to(frame, LEFT).shift(RIGHT * 0.2)
        lab_bg = BackgroundRectangle(lab, color=BG, fill_opacity=1, buff=0.06)
        self.play(Create(frame), FadeIn(lab_bg), FadeIn(lab), run_time=0.5)
        if not quick:
            c.until(self.at(c, "ትርጉሙ"))
        mq = am("ቃሉ ምን ማለት ነው?", 32 if PORTRAIT else 34, color=C_ACC, weight=BOLD).move_to(P(M["mq"]))
        if not PORTRAIT:
            mq.next_to(frame, DOWN, buff=0.1).align_to(frame, RIGHT).shift(LEFT * 0.2)
        self.sfx("boing", -10)
        self.play(FadeIn(mq, scale=1.4), Wiggle(H["eq"], scale_value=1.2), run_time=0.5)
        self.play(Wiggle(mq), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(lis, ha, ahh, frame, lab_bg, lab, mq)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=DOWN * 0.1), run_time=c.t(0.22))
        c.until(self.at(c, "ሂዩመረስ"))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_word, scale=1.4), run_time=0.5)
        self.play(Circumscribe(self.q_word, color=C_ACC, buff=0.1), run_time=max(0.3, c.left(0.5)))

    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_ACC, width=5), D[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "ጥሩ ቀልድ"))
        chip = self.row_chip(3, [am("ቀልድ", 20, color=C_WORD, weight=BOLD), lat("→", 22, color=INK),
                                 am("እርካታ", 20, color=C_FULL, weight=BOLD), lat("(feeling)", 18, color=DIM),
                                 check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = am("ትርጉም ?", 26, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), run_time=0.4)
        self.play(Wiggle(q), Circumscribe(self.q_word, color=C_BAD, buff=0.08), run_time=max(0.3, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not how a joke FEELS — what the word MEANS", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ split: HUMOR + -OUS
    def beat_split(self, c, quick=False):
        word = lat("HUMOROUS", M["wsz"], color=C_WORD, weight=BOLD).move_to(P(M["w0"]))
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=1.2), run_time=self.r(0.5) if quick else c.t(0.08))
        root, suf = word[:5], word[5:]
        plus = lat("+", M["wsz"] * 0.7, color=INK, weight=BOLD)
        dash = lat("-", M["wsz"], color=C_SUF, weight=BOLD)
        self.sfx("pop", -10)
        self.play(root.animate.move_to(P(M["wl"])), suf.animate.move_to(P(M["wr"])).set_color(C_SUF),
                  run_time=self.r(0.6))
        dash.next_to(suf, LEFT, buff=0.06)
        plus.move_to((root.get_right() + dash.get_left()) / 2)
        self.play(FadeIn(plus, scale=0.5), FadeIn(dash), run_time=self.r(0.3))
        # HUMOR = ቀልድ (a joke bubble)
        if not quick:
            c.until(self.at(c, "ሂዩመር"))
        jb = speech_bubble("ha ha", 0.85 if PORTRAIT else 1.0, C_WORD, 34).move_to(P(M["il"]))
        lab_l = VGroup(lat("HUMOR", 30, color=C_WORD, weight=BOLD), lat("=", 30, weight=BOLD),
                       am("ቀልድ", 32, color=C_WORD, weight=BOLD), lat("(humour)", 22, color=DIM)
                       ).arrange(RIGHT, buff=0.14).move_to(P(M["ll"]))
        fit(lab_l, 2.8 if PORTRAIT else 5.5)
        self.sfx("pop", -12)
        self.play(FadeIn(jb, scale=0.6), FadeIn(lab_l, shift=UP * 0.2), run_time=self.r(0.5))
        # -OUS = የተሞላ (an empty jar … that will be filled)
        if not quick:
            c.until(self.at(c, "ኦ ዩ ኤስ"))
        jr = jar(0.8 if PORTRAIT else 0.95, C_SUF).move_to(P(M["ir"]))
        lvl0 = jr.level(0.02)
        lab_r = VGroup(lat("-OUS", 30, color=C_SUF, weight=BOLD), lat("=", 30, weight=BOLD),
                       am("የተሞላ", 32, color=C_SUF, weight=BOLD), lat("(full of)", 22, color=DIM)
                       ).arrange(RIGHT, buff=0.14).move_to(P(M["lr"]))
        fit(lab_r, 2.8 if PORTRAIT else 5.5)
        self.play(FadeIn(jr, shift=UP * 0.2), FadeIn(lvl0), FadeIn(lab_r, shift=UP * 0.2), run_time=self.r(0.5))
        lvl1 = jr.level(0.92)
        self.sfx("sparkle", -14)
        self.play(Transform(lvl0, lvl1), run_time=self.r(0.8))
        self.split = dict(word=word, root=root, suf=suf, jb=jb, jr=jr, lvl=lvl0, lab_l=lab_l, lab_r=lab_r, plus=plus,
                          dash=dash)
        if not quick:
            self.play(Indicate(lab_r[2], color=C_ACC), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_result(self, c):
        """TikTok: ha-tokens fill the jar → = ቀልድ የተሞላ = አስቂኝ."""
        S = self.split
        c.until(self.at(c, "ቀልድ የተሞላ"))
        self.fill_jar(S["jr"], S["lvl"], 0.5)
        res = self.result_line()
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(res[1][1][1], color=C_ACC), run_time=max(1 / 30, c.left(0.6)))

    def result_line(self):
        t = VGroup(lat("HUMOROUS", 34, color=C_WORD, weight=BOLD), lat("=", 34, weight=BOLD),
                   am("ቀልድ የተሞላ", 34, color=C_SUF, weight=BOLD), lat("=", 34, weight=BOLD),
                   am("አስቂኝ", 38, color=C_WORD, weight=BOLD), lat("(funny)", 26, color=DIM)).arrange(RIGHT, buff=0.16)
        if PORTRAIT:
            t = VGroup(VGroup(*t[:3]).arrange(RIGHT, buff=0.16), VGroup(*t[3:]).arrange(RIGHT, buff=0.16)
                       ).arrange(DOWN, buff=0.15)
        else:
            t = VGroup(VGroup(*t[:3]).arrange(RIGHT, buff=0.16), VGroup(*t[3:]).arrange(RIGHT, buff=0.16)
                       ).arrange(RIGHT, buff=0.16)
        fit(t, L["max_w"] - 0.5)
        box = SurroundingRectangle(t, color=C_WORD, buff=0.18, corner_radius=0.14, stroke_width=3)
        return VGroup(box, t).move_to(P(M["res"]))

    def fill_jar(self, jr, lvl, frac, n=4, rt=1.0):
        """'ha' tokens drop into the jar and the level rises."""
        toks = VGroup(*[lat("ha", 22, color=C_WORD, weight=BOLD) for _ in range(n)])
        for i, t in enumerate(toks):
            t.move_to(jr.get_top() + UP * 0.45 + RIGHT * (0.32 * (i - (n - 1) / 2)))
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in toks], lag_ratio=0.2), run_time=self.r(rt * 0.4))
        inside = [jr.glass.get_center() + RIGHT * (0.3 * (i % 2 - 0.5)) + UP * (0.45 - 0.3 * i) for i in range(n)]
        self.play(*[t.animate.move_to(p).scale(0.85) for t, p in zip(toks, inside)],
                  Transform(lvl, jr.level(frac)), run_time=self.r(rt * 0.6))
        jr.add(toks)
        return toks

    # ------------------------------------------------------------------ the -OUS family
    def beat_ous(self, c):
        rows = []
        specs = [("danger", "dangerous", "አደጋ የተሞላ", warn_sign(0.9), "ዴንጀረስ"),
                 ("fame", "famous", "ዝና የተሞላ", star_icon(0.9), "ፌመስ"),
                 ("humor", "HUMOROUS", "ቀልድ የተሞላ", None, "ሂዩመረስ")]
        sz = 30 if PORTRAIT else 34
        for root, w, amh, icon, mk in specs:
            hum = icon is None
            eq1 = VGroup(lat(root, sz, color=C_WORD if hum else INK, weight=BOLD), lat("+", sz, weight=BOLD),
                         lat("ous", sz, color=C_SUF, weight=BOLD), lat("→", sz, weight=BOLD),
                         lat(w, sz, color=C_WORD if hum else INK, weight=BOLD)).arrange(RIGHT, buff=0.14)
            eq2 = VGroup(lat("=", sz, weight=BOLD), am(amh, sz, color=C_SUF, weight=BOLD)).arrange(RIGHT, buff=0.14)
            if icon is None:
                icon = jar(0.42, C_SUF)
            icon.scale_to_fit_height(0.8)
            if PORTRAIT:
                txt = VGroup(eq1, eq2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            else:
                txt = VGroup(eq1, eq2).arrange(RIGHT, buff=0.3)
            row = VGroup(icon, txt).arrange(RIGHT, buff=0.35)
            row.icon, row.mk, row.hum = icon, mk, hum
            rows.append(row)
        grp = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.5 if PORTRAIT else 0.42)
        fit(grp, L["max_w"] - 0.3)
        grp.move_to(L["cx"] * RIGHT).align_to(UP * M["rows_top"], UP)
        head = VGroup(lat("-OUS", 30, color=C_SUF, weight=BOLD), lat("=", 30, weight=BOLD),
                      am("የተሞላ", 30, color=C_SUF, weight=BOLD), lat("· full of", 24, color=DIM)).arrange(RIGHT, buff=0.14)
        head.next_to(grp, UP, buff=0.25)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        for row in rows:
            c.until(self.at(c, row.mk))
            self.sfx("pop", -12)
            self.play(FadeIn(row.icon, scale=0.6), FadeIn(row[1][0], shift=RIGHT * 0.2), run_time=0.45)
            if row.hum:
                lvl = row.icon.level(0.02)
                self.add(lvl)
                toks = VGroup(*[lat("ha", 16, color=C_WORD, weight=BOLD) for _ in range(3)])
                for i, t in enumerate(toks):
                    t.move_to(row.icon.get_top() + UP * 0.3 + RIGHT * 0.22 * (i - 1))
                self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in toks], lag_ratio=0.25), run_time=0.4)
                self.play(*[t.animate.move_to(row.icon.glass.get_center() + UP * (0.15 - 0.18 * i)).scale(0.8)
                            for i, t in enumerate(toks)], Transform(lvl, row.icon.level(0.9)), run_time=0.5)
            self.play(FadeIn(row[1][1], shift=RIGHT * 0.2), run_time=0.35)
        c.until(self.at(c, "ማለትም"))
        res = VGroup(lat("=", 40, weight=BOLD), am("አስቂኝ", 44, color=C_WORD, weight=BOLD),
                     lat("(funny)", 28, color=DIM)).arrange(RIGHT, buff=0.18)
        res.next_to(grp, DOWN, buff=0.4)
        box = SurroundingRectangle(VGroup(rows[2], res), color=C_WORD, buff=0.15, corner_radius=0.15, stroke_width=4)
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), Create(box), VGroup(rows[0], rows[1]).animate.set_opacity(0.45),
                  run_time=0.5)
        self.play(Indicate(res[1], color=C_ACC), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the laugh meter
    def build_meter(self):
        g = gauge(M["R"], hi=C_WORD)
        g.shift(P(M["piv"]) - g.pivot.get_center())
        self.g = g
        self.lv = ValueTracker(0)
        self.ndl = always_redraw(lambda: needle(self.g, self.lv.get_value(), C_ACC, 7).set_z_index(3))
        hub = Dot(g.pivot.get_center(), radius=0.1, color=C_ACC).set_z_index(4)
        title = VGroup(am("የሳቅ መለኪያ", 32 if PORTRAIT else 34, color=C_WORD, weight=BOLD),
                       lat("· laugh meter", 22 if PORTRAIT else 24, color=DIM)).arrange(RIGHT, buff=0.15)
        title.move_to(P(M["mtitle"]))
        ro = self.readout("", self.lv, "%", decimals=0, color=INK, size=30 if PORTRAIT else 34)
        lbl = am("ሳቅ", 26 if PORTRAIT else 30, color=C_WORD, weight=BOLD)
        rog = VGroup(lbl, ro).arrange(RIGHT, buff=0.15)
        rog.move_to(g.pivot.get_center() + UP * M["R"] * 0.38)
        lbl.set_z_index(20)
        self.ro = VGroup(lbl, ro)
        tw = M["tile_w"]
        tiles = VGroup(*[tile(k, v, tw) for k, v in WORDS.items()])
        if PORTRAIT:
            tiles.arrange_in_grid(2, 2, buff=(0.25, 0.15)).move_to([L["cx"], sum(M["tray_y"]) / 2, 0])
        else:
            tiles.arrange(RIGHT, buff=0.3).move_to([0, M["tray_y"][0], 0])
        self.tiles = {k: t for k, t in zip(WORDS, tiles)}
        self.tray = tiles
        self.home = {k: t.get_center().copy() for k, t in self.tiles.items()}
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=tw + 0.12, height=0.72, stroke_color=DIM,
                                               stroke_width=3), num_dashes=30).move_to(P(M["slot"]))
        self.slot_box = slot
        return g, hub, title, slot

    def swing(self, v, rt, **kw):
        self.play(self.lv.animate.set_value(v), run_time=self.r(rt), **kw)

    def beat_meter(self, c, quick=False):
        g, hub, title, slot = self.build_meter()
        self.sfx("whoosh", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), Create(g[1]), LaggedStart(*[FadeIn(s) for s in g.band],
                                                                             lag_ratio=0.05),
                  run_time=self.r(0.6) if quick else c.t(0.12))
        self.add(self.ndl)
        self.play(FadeIn(VGroup(g[2], g[3], g[4])), FadeIn(hub), FadeIn(self.ro), Create(slot), run_time=self.r(0.4))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.12), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ሂዩመረስ"))
        # HUMOROUS drives the needle to 90 % and leaves a notch there
        ht = pill(["HUMOROUS"], C_WORD, 24 if PORTRAIT else 26).set_z_index(6)
        ht.move_to(slot)
        self.sfx("pop", -10)
        self.play(FadeIn(ht, shift=DOWN * 0.3), run_time=self.r(0.35))
        self.sfx("whoosh", -12)
        self.swing(TARGET, 1.0 if not quick else 0.8, rate_func=rate_functions.ease_out_back)
        tip = gauge_point(g, TARGET, 1.0)
        tri = Triangle(fill_color=C_WORD, fill_opacity=1, stroke_width=0).scale(0.15)
        tri.rotate(needle_angle(TARGET) + PI / 2).move_to(gauge_point(g, TARGET, 1.1))   # apex points at the pivot
        np_ = pill(["HUMOROUS"], C_WORD, 20 if PORTRAIT else 22).set_z_index(6)
        if PORTRAIT:
            np_.move_to(g.pivot.get_center() + RIGHT * 1.75 + UP * 1.6)   # outside the dial (it sat on the band)
        else:
            np_.next_to(tri, RIGHT, buff=0.08)
        self.play(FadeIn(tri, scale=0.5), Transform(ht, np_), Flash(tip, color=C_WORD, line_length=0.2,
                                                                     flash_radius=0.25), run_time=self.r(0.5))
        self.notch = VGroup(tri, ht)
        if not quick:
            c.until(self.at(c, "እያንዳንዱን"))
        self.swing(0, 0.6 if not quick else 0.45)
        if not quick:
            self.play(Indicate(self.tray, color=C_ACC, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        self.meter = VGroup(g, hub, title, slot)

    def fly(self, k, dest, rt=0.55, color=None):
        t = self.tiles[k]
        self.sfx("whoosh", -14)
        self.play(t.animate(path_arc=-0.6).move_to(dest), run_time=self.r(rt))
        if color:
            self.play(t.box.animate.set_stroke(color, width=4), t.word.animate.set_color(color), run_time=self.r(0.25))

    def caption(self, parts, color):
        t = VGroup(*parts).arrange(RIGHT, buff=0.14)
        fit(t, M["capw"])
        return t.move_to(P(M["cap"]))

    def verdict(self, ok, text):
        col = C_MATCH if ok else C_BAD
        mk = check_mark(col, r=0.16) if ok else x_mark(col, r=0.16)
        v = pill([mk, am(text, 22 if PORTRAIT else 24, color=col, weight=BOLD)], col)
        if v.width > M["capw"]:
            v.scale_to_fit_width(M["capw"])
        return v.move_to(P(M["verd"]))

    def beat_doubting(self, c, quick=False):
        self.fly("B", self.slot_box.get_center(), color=C_DOUBT)
        th = VGroup(face("think", 1.0, C_DOUBT, "#0B2233"), thought_bubble(0.8, C_DOUBT))
        th[1].next_to(th[0], UR, buff=-0.15)
        th.scale_to_fit_height(M["illus_h"]).move_to(P(M["illus"]))
        cap = self.caption([lat("Doubting", 28, color=C_DOUBT, weight=BOLD), lat("=", 28, weight=BOLD),
                            am("መጠራጠር", 30, color=C_DOUBT, weight=BOLD)], C_DOUBT)
        self.sfx("pop", -12)
        self.play(FadeIn(th, scale=0.7), FadeIn(cap, shift=UP * 0.2), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ሀሳብ"))
        self.swing(7, 0.6, rate_func=there_and_back)
        if not quick:
            c.until(self.at(c, "መርፌው"))
        v = self.verdict(False, "ሳቅ የለም · 0 %")
        self.sfx("wrong", -14)
        self.play(FadeIn(v, scale=0.7), run_time=self.r(0.35))
        if not quick:
            self.wait(max(1 / 30, c.left(0.45)))
        self.reset_test("B", VGroup(th, cap, v), rt=0.4 if not quick else 0.3)

    def reset_test(self, k, extra, rt=0.4):
        t = self.tiles[k]
        self.drop(extra, rt=self.r(rt * 0.5))
        self.play(t.animate.move_to(self.home[k]).set_opacity(0.4), run_time=self.r(rt))

    def beat_twins(self, c, quick=False):
        s0 = self.slot_box.get_center()
        dx = M["twin_dx"]
        Ct, Dt = self.tiles["C"], self.tiles["D"]
        self.play(self.slot_box.animate.set_opacity(0), run_time=self.r(0.2))
        self.fly("C", s0 + LEFT * dx, color=C_FULL)
        pl = plate(1.0, C_FULL)
        gl = glass_full(1.0, C_FULL)
        pair = VGroup(pl, gl).arrange(RIGHT, buff=0.4)
        pair.scale_to_fit_height(M["illus_h"] * 0.85).move_to(P(M["illus"]))
        gl.set_opacity(0)
        cap1 = VGroup(lat("Satiating", 26, color=C_FULL, weight=BOLD), lat("=", 26, weight=BOLD),
                      am("በምግብ ማጥገብ", 28, color=C_FULL, weight=BOLD)).arrange(RIGHT, buff=0.12)
        cap2 = VGroup(lat("Satisfying", 26, color=C_FULL, weight=BOLD), lat("=", 26, weight=BOLD),
                      am("ማርካት", 28, color=C_FULL, weight=BOLD)).arrange(RIGHT, buff=0.12)
        caps = VGroup(cap1, cap2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fit(caps, M["capw"])
        caps.move_to(P(M["cap"]))
        cap2.set_opacity(0)
        self.sfx("pop", -12)
        self.play(FadeIn(pl, scale=0.7), FadeIn(cap1, shift=UP * 0.2), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ሳቲስፋይንግ"))
        else:
            self.wait(self.r(0.2))
        self.fly("D", s0 + RIGHT * dx, color=C_FULL)
        self.play(gl.animate.set_opacity(1), cap2.animate.set_opacity(1), run_time=self.r(0.4))
        if not quick:
            c.until(self.at(c, "ሁለቱ መንታ"))
        eq = lat("≈", 40, color=C_FULL, weight=BOLD).move_to(s0).set_z_index(9)
        tw = pill(["መንታ · twins"], C_FULL, 20 if PORTRAIT else 22).next_to(VGroup(Ct, Dt), DOWN, buff=0.12)
        if PORTRAIT:
            tw.move_to(P(M["tw"]))
        tw.set_z_index(9)
        self.sfx("pop", -12)
        self.play(FadeIn(eq, scale=0.5), FadeIn(tw, shift=UP * 0.15), run_time=self.r(0.4))
        self.swing(4, 0.5, rate_func=there_and_back)
        if not quick:
            c.until(self.at(c, "ሁለቱም ይወጣሉ"))
        both = VGroup(Ct, Dt)
        strike = Line(both.get_corner(DL) + LEFT * 0.1, both.get_corner(UR) + RIGHT * 0.1, color=C_BAD,
                      stroke_width=7).set_z_index(12)
        v = self.verdict(False, "C = D → ሁለቱም ይወጣሉ")
        self.sfx("wrong", -12)
        self.play(Create(strike), FadeIn(v, scale=0.7), run_time=self.r(0.45))
        if not quick:
            self.wait(max(1 / 30, c.left(0.5)))
        self.drop(VGroup(pair, caps, v, eq, tw, strike), rt=self.r(0.25))
        self.play(Ct.animate.move_to(self.home["C"]).set_opacity(0.4), Dt.animate.move_to(self.home["D"]).set_opacity(0.4),
                  self.slot_box.animate.set_opacity(1), run_time=self.r(0.4))

    def beat_amusing(self, c, quick=False):
        self.fly("A", self.slot_box.get_center(), color=C_WORD)
        lf = face("laugh", 1.0, C_WORD, "#3B0A16")
        ha = lat("ha ha!", 40, color=C_WORD, weight=BOLD).next_to(lf, UR, buff=-0.1)
        art = VGroup(lf, ha)
        art.scale_to_fit_height(M["illus_h"]).move_to(P(M["illus"]))
        cap = self.caption([lat("Amusing", 28, color=C_WORD, weight=BOLD), lat("=", 28, weight=BOLD),
                            am("የሚያስቅ · የሚያዝናና", 30, color=C_WORD, weight=BOLD)], C_WORD)
        self.sfx("boing", -12)
        self.play(FadeIn(art, scale=0.7), FadeIn(cap, shift=UP * 0.2), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "መርፌው"))
        self.sfx("whoosh", -12)
        self.swing(TARGET, 1.2 if not quick else 0.9, rate_func=rate_functions.ease_out_back)
        tip = gauge_point(self.g, TARGET, 1.0)
        self.sfx("ding", -8)
        self.play(Flash(tip, color=C_MATCH, line_length=0.25, num_lines=14, flash_radius=0.35), run_time=self.r(0.4))
        if not quick:
            c.until(self.at(c, "ገጠመ"))
        ring = Circle(radius=0.42, color=C_MATCH, stroke_width=6).move_to(self.notch[0])
        box = SurroundingRectangle(self.tiles["A"], color=C_MATCH, buff=0.08, corner_radius=0.12, stroke_width=5)
        v = self.verdict(True, "ገጠመ! · fits")
        self.sfx("sparkle", -10)
        self.play(Create(ring), Create(box), FadeIn(v, scale=0.7), run_time=self.r(0.45))
        self.play(Indicate(v, color=C_MATCH, scale_factor=1.06),
                  run_time=max(1 / 30, c.left(0.6)) if not quick else self.r(0.4))

    def beat_tt_test(self, c):
        """TikTok: meter with the HUMOROUS notch, then Doubting, the twins and Amusing, on the narrator's words."""
        self.SPD = 0.5      # four tests in one short cue
        self.beat_meter(c, quick=True)
        c.until(self.at(c, "ዳውቲንግ"))
        self.beat_doubting(c, quick=True)
        c.until(self.at(c, "ሴሺዬቲንግና"))
        self.beat_twins(c, quick=True)
        c.until(self.at(c, "አሚዩዚንግ"))
        self.beat_amusing(c, quick=True)
        self.wait(max(1 / 30, c.left(0.9)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.beat_why_wrong(c, {
            "B": [am("ጥርጣሬ · doubt", 22, color=INK)],
            "C": [am("ማጥገብ · full (food)", 22, color=INK)],
            "D": [am("ማርካት · ≈ Satiating", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 36
        body = [am("① የማታውቁት ቃል → ስር + መጨረሻ ለዩ", f, weight=BOLD),
                lat("HUMOR + OUS = full of humour = funny", f - 6, weight=BOLD,
                    t2c={"HUMOR": C_WORD, "OUS": C_SUF, "full of": C_SUF, "humour": C_WORD, "funny": C_WORD}),
                am("② መንታ ምርጫዎች (C ≈ D) → ሁለቱንም አስወጡ", f, weight=BOLD)]
        g = self.card("የፈተና ምክር · synonym", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, b in zip(("የማታውቁት", "ስሩንና", "መንታ"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["HUMOROUS = Amusing (አስቂኝ)", "-OUS = የተሞላ (full of)", "Satiating ≈ Satisfying → መንታ"]


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.beat_q1(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("split") as c:
            self.beat_split(c)
        with self.cue("ous") as c:
            self.clear(c.t(0.05))
            self.beat_ous(c)
        with self.cue("meter") as c:
            self.clear(c.t(0.05))
            self.beat_meter(c)
        with self.cue("doubting") as c:
            self.beat_doubting(c)
        with self.cue("twins") as c:
            self.beat_twins(c)
        with self.cue("amusing") as c:
            self.beat_amusing(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[3][2].set_color(INK)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "INVINCIBLE — ቀጣዩ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    SPD = 0.72

    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, quick=True)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_instr), run_time=c.t(0.15))
            c.until(self.at(c, "ለሂዩመረስ"))
            self.play(FadeIn(self.q_word, scale=1.4), run_time=0.45)
            self.play(Circumscribe(self.q_word, color=C_ACC, buff=0.1), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_split") as c:
            self.clear(0.3)
            self.beat_split(c, quick=True)
            self.beat_tt_result(c)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
