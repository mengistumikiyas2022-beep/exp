"""2017 E.C. SAT · Question 5 — synonym: PHONEY  (answer C, Fake).

The stem is one word, so the question card spells out the section instruction (SYNONYM · choose the word closest in
meaning) above a big PHONEY. What the animation shows:
  * HOOK: the word PHONEY "speaks" (a fuchsia sound wave); two neutral tags Funny? / Fake?. Hook 2: the Funny wave
    slides onto the PHONEY wave and they almost overlap (≈ sound ✓) — that is the trap, ringed red.
  * BANKNOTE TEST: a note slides under an inspection lamp; the genuine one shows its watermark (teal ✓ GENUINE);
    the second one shows an empty window (dashed ?) and a fuchsia PHONEY stamp slams on it → PHONEY = not genuine.
  * EXAMPLES: "a phoney smile" (the grin drops into a frown once the mask is off) and "a phoney doctor" (his
    diploma gets the PHONEY stamp).
  * METER from እውነተኛ (real, teal) to የውሸት (not real, orange). A PHONEY pin drops on the not-real end.
    A Genuine and B Authentic both land on the SAME spot at the real end: opposites of PHONEY, and twins (A = B) —
    two options that mean the same thing cannot be the single answer, so one red strike removes both.
    D Funny: its sound wave matches PHONEY's (≈ sound) but its meaning is "amusing" — it finds no spot on the
    meter and drops off. C Fake lands exactly on the PHONEY pin: fits.
Colours: PHONEY fuchsia · real/genuine side teal · not-real/fake side orange · sound (waves, Funny) sky ·
fails red · fits green (after the explanation only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import banknote, lamp, light_cone, stamp  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#E879F9"     # PHONEY — fuchsia
C_REAL = "#2DD4BF"     # real / genuine / authentic — teal
C_FAKE = "#FB923C"     # not real (the meter's far end) — orange
C_SOUND = "#38BDF8"    # sound waves, Funny — sky
C_MATCH = C_VEL        # fits — green
WORDS = {"A": "Genuine", "B": "Authentic", "C": "Fake", "D": "Funny"}

_vs.SUB_COLOURS += [(r"PHONEY|phoney", C_WORD), (r"Genuine|Authentic|genuine", C_REAL)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.55), tsize=96, wave=(L["cx"], 3.15), ww=4.6, wh=0.7,
             tagF=(L["cx"] - 1.6, -0.05), tagK=(L["cx"] + 1.6, -0.05), tag2=(L["cx"], 1.55), stampT=(L["cx"] - 1.5, -0.9),
             lamp=(L["cx"], 3.95), note=(L["cx"], 1.85), ns=0.95, vlab=(L["cx"], 0.35),
             gpark=(L["cx"] - 1.55, -1.2), ppark=(L["cx"] + 1.55, -1.2), park_s=0.42,
             bar=(-3.25, 2.65, 1.0), lslot=-2.25, rslot=1.65, tile_w=2.15, tray_y=(-1.0, -1.8),
             wpanel=(L["cx"], 4.55), pw=5.2)
else:
    M = dict(title=(0.0, 2.75), tsize=110, wave=(0.0, 1.25), ww=4.6, wh=0.75,
             tagF=(-3.9, -1.3), tagK=(3.9, -1.3), tag2=(0.0, -1.25), stampT=(-4.5, 0.2),
             lamp=(0.0, 2.15), note=(0.0, -0.05), ns=1.0, vlab=(0.0, -1.7),
             gpark=(-4.6, 1.2), ppark=(4.6, 1.2), park_s=0.55,
             bar=(-5.3, 5.3, -0.45), lslot=-4.3, rslot=4.3, tile_w=2.3, tray_y=(-2.25,),
             wpanel=(0.0, 2.25), pw=5.0)


def P(xy):
    return np.array([xy[0], xy[1], 0.0])


# =============================================================== small drawings
def wave(kind, width, height, color):
    """a two-syllable word's sound wave. 'phoney' and 'funny' are built from the same envelope (pho-ney / fun-ny),
    so they look almost alike — that is the point."""
    if kind == "phoney":
        f1, f2, ph, a2 = 9.0, 23.0, 0.0, 0.30
    else:
        f1, f2, ph, a2 = 9.6, 21.0, 0.35, 0.26

    def env(t):
        return np.exp(-((t - 0.3) / 0.13) ** 2) + 0.85 * np.exp(-((t - 0.7) / 0.12) ** 2)

    def f(t):
        y = env(t) * ((1 - a2) * np.sin(TAU * f1 * t + ph) + a2 * np.sin(TAU * f2 * t))
        return np.array([(t - 0.5) * width, y * height / 2, 0])
    return ParametricFunction(f, t_range=[0, 1, 0.0025], color=color, stroke_width=4)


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


def pill(text, color, size=24, maker=lat):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def mouth(smile, w=0.7, y=-0.42):
    """smile = +1 big grin … −1 frown."""
    cy = y - 0.32 * smile
    return CubicBezier([-w / 2, y, 0], [-w / 6, cy, 0], [w / 6, cy, 0], [w / 2, y, 0]).set_stroke(INK, 6)


def smile_face(s=1.0):
    """a grinning face whose eyes do not smile (flat lids, no crinkles) — the grin is a mask."""
    head = Circle(radius=1.0, stroke_color=INK, stroke_width=5, fill_color="#1E293B", fill_opacity=1)
    eyes = VGroup()
    for ex in (-0.36, 0.36):
        eyes.add(Ellipse(width=0.32, height=0.2, stroke_color=INK, stroke_width=3, fill_color=WHITE,
                         fill_opacity=0.9).move_to([ex, 0.2, 0]),
                 Dot([ex, 0.18, 0], radius=0.06, color=BG),
                 Line([ex - 0.2, 0.32, 0], [ex + 0.2, 0.32, 0], color=INK, stroke_width=4))
    m = mouth(1.0)
    g = VGroup(head, eyes, m).scale(s)
    g.mouth, g.s = m, s
    return g


def doctor(s=1.0):
    """a person in a white coat with a stethoscope and a red-cross badge, plus his diploma (g.diploma)."""
    head = Circle(radius=0.42, fill_color="#A16207", fill_opacity=1, stroke_color=INK, stroke_width=3).move_to([0, 0.95, 0])
    coat = Polygon([-0.8, -0.9, 0], [0.8, -0.9, 0], [0.62, 0.42, 0], [-0.62, 0.42, 0], fill_color="#F1F5F9",
                   fill_opacity=1, stroke_color="#94A3B8", stroke_width=3)
    lapel = VGroup(Line([0, 0.42, 0], [0, -0.9, 0], stroke_color="#94A3B8", stroke_width=3))
    steth = ArcBetweenPoints([-0.32, 0.4, 0], [0.32, 0.4, 0], angle=PI * 0.9).set_stroke("#334155", 5)
    disc = Dot([0.32, -0.15, 0], radius=0.09, color="#334155")
    steth2 = Line([0.32, 0.4, 0], [0.32, -0.08, 0], stroke_color="#334155", stroke_width=5)
    cross = VGroup(Rectangle(width=0.26, height=0.08), Rectangle(width=0.08, height=0.26)).set_fill(C_BAD, 1)
    cross.set_stroke(width=0).move_to([-0.38, -0.05, 0])
    person = VGroup(coat, lapel, steth, steth2, disc, cross, head)
    paper = Rectangle(width=1.3, height=0.95, fill_color="#FEF3C7", fill_opacity=1, stroke_color="#A16207",
                      stroke_width=3)
    lines = VGroup(*[Line([-0.45, y, 0], [0.45, y, 0], stroke_color="#A16207", stroke_width=2) for y in (0.1, -0.08, -0.26)])
    ttl = lat("DIPLOMA", 16, color="#78350F", weight=BOLD).move_to([0, 0.3, 0])
    seal = Dot([0.42, -0.3, 0], radius=0.09, color=C_BAD)
    diploma = VGroup(paper, lines, ttl, seal).next_to(person, RIGHT, buff=0.3).shift(DOWN * 0.1)
    g = VGroup(person, diploma).scale(s)
    g.diploma = diploma
    return g


def laugh_face(s=1.0):
    head = Circle(radius=1.0, stroke_color=C_SOUND, stroke_width=5, fill_color="#0C2A3A", fill_opacity=1)
    eyes = VGroup(*[ArcBetweenPoints([ex - 0.18, 0.22, 0], [ex + 0.18, 0.22, 0], angle=-PI * 0.8).set_stroke(INK, 5)
                    for ex in (-0.36, 0.36)])
    mo = VGroup(ArcBetweenPoints([-0.45, -0.2, 0], [0.45, -0.2, 0], angle=PI).set_stroke(INK, 5),
                Line([-0.45, -0.2, 0], [0.45, -0.2, 0], stroke_color=INK, stroke_width=5))
    mo.add(Sector(radius=0.45, start_angle=PI, angle=PI, fill_color="#7F1D1D", fill_opacity=1, stroke_width=0)
           .move_to([0, -0.42, 0]))
    return VGroup(head, eyes, mo).scale(s)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"
    SPD = 1.0       # TikTok runs the lab beats faster

    def r(self, x):
        return max(1 / 30, x * self.SPD)

    # ------------------------------------------------------------------ question card (one-word stem)
    def build_question(self, q, highlight=()):
        """kit card + the section instruction (the stem is a single word): SYNONYM chip, the English direction,
        and the word itself big and fuchsia."""
        super().build_question(q, highlight=())
        stem = self.q_stem
        stem.set_color(C_WORD)
        stem.scale(2.1 if not PORTRAIT else 1.9)
        chip = pill("SYNONYM · ተመሳሳይ ቃል", C_ACC, 24 if PORTRAIT else 26, maker=am)
        direction = lat("Choose the word closest in meaning to:", 26 if PORTRAIT else 30, color=INK)
        fit(direction, L["max_w"] - 0.2)
        instr = VGroup(chip, direction).arrange(DOWN, buff=0.18) if PORTRAIT else \
            VGroup(chip, direction).arrange(RIGHT, buff=0.35)
        card = VGroup(self.q_badge, instr, stem, self.opts).arrange(DOWN, buff=0.3 if PORTRAIT else 0.34)
        avail = L["top"] - L["sub_top"]
        if card.height > avail:
            card.scale(avail / card.height)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_instr, self.q_hl, self.qcard = instr, stem, card
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        title = lat("PHONEY", M["tsize"], color=C_WORD, weight=BOLD).move_to(P(M["title"]))
        eq = lat("= ?", M["tsize"] * 0.7, color=INK, weight=BOLD).next_to(title, RIGHT, buff=0.3)
        VGroup(title, eq).move_to(P(M["title"]))
        wp = wave("phoney", M["ww"], M["wh"], C_WORD).move_to(P(M["wave"]))
        size = 40 if PORTRAIT else 48
        tf, tk = neutral_tag("Funny?", size), neutral_tag("Fake?", size)
        tf.move_to(P(M["tagF"]))
        tk.move_to(P(M["tagK"]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), run_time=c.t(0.1 * f))
        self.play(Create(wp), FadeIn(eq), run_time=c.t(0.12 * f))
        self.hook = VGroup(title, eq, wp)
        self.hp = dict(title=title, eq=eq, wp=wp, tf=tf, tk=tk)
        if f < 1.0:
            self.play(FadeIn(tf, shift=UP * 0.2), FadeIn(tk, shift=UP * 0.2), run_time=0.4)
        else:
            c.until(self.at(c, "ፋኒ"))
            self.sfx("pop", -10)
            self.play(FadeIn(tf, shift=UP * 0.3), run_time=0.4)
            c.until(self.at(c, "ፌክ"))
            self.sfx("pop", -10)
            self.play(FadeIn(tk, shift=UP * 0.3), run_time=0.4)
            self.play(Wiggle(eq, scale_value=1.25), run_time=max(1 / 30, c.left(0.6)))
        self.hook.add(tf, tk)

    def beat_hook2(self, c, quick=False):
        """Funny's sound wave slides onto PHONEY's: almost identical (≈ sound ✓) — the trap."""
        H = self.hp
        tf, wp = H["tf"], H["wp"]
        wf = wave("funny", M["ww"], M["wh"], C_SOUND)
        self.play(tf.animate.move_to(P(M["tag2"])), run_time=0.5 if quick else c.t(0.1))
        wf.next_to(tf, UP, buff=0.35)
        self.sfx("whoosh", -12)
        self.play(Create(wf), run_time=0.5 if quick else c.t(0.12))
        self.play(wf.animate.move_to(wp), run_time=0.6 if quick else c.t(0.12))
        ok = VGroup(lat("≈", 54, color=C_SOUND, weight=BOLD), am("ድምፅ", 30, color=C_SOUND, weight=BOLD),
                    check_mark(r=0.16)).arrange(RIGHT, buff=0.15)
        ok.next_to(wp, RIGHT, buff=0.2) if not PORTRAIT else ok.next_to(wp, DOWN, buff=0.12)
        self.sfx("pop", -12)
        self.play(FadeIn(ok, scale=0.5), Indicate(tf, color=C_SOUND, scale_factor=1.08), run_time=0.45)
        c.until(self.at(c, "ወጥመዱ"))
        ring = SurroundingRectangle(VGroup(wp, wf, tf), color=C_BAD, buff=0.15, corner_radius=0.15, stroke_width=5)
        st = am("ወጥመድ!", 40 if PORTRAIT else 50, color=C_BAD, weight=BOLD).rotate(0.12).move_to(P(M["stampT"]))
        self.sfx("boing", -10)
        self.play(Create(ring), FadeIn(st, scale=1.6), run_time=0.45)
        self.play(Wiggle(st), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(wf, ok, ring, st)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr[0], scale=0.7), Write(self.q_instr[1]), run_time=c.t(0.22))
        c.until(self.at(c, "ፎኒ"))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_stem, scale=1.4), run_time=0.5)
        self.play(Indicate(self.q_stem, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.5)))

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
        c.until(self.at(c, "ፎኒ"))
        chip = self.row_chip(3, [lat("PHONEY", 22, color=C_WORD, weight=BOLD), lat("≈", 28, color=C_SOUND, weight=BOLD),
                                 lat("Funny", 22, color=C_SOUND, weight=BOLD), am("(ድምፅ)", 20, color=C_SOUND),
                                 check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = am("ትርጉም ?", 26, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), chip[1][-1].animate.set_opacity(0.25), run_time=0.4)
        self.play(Wiggle(q), Indicate(self.q_stem, color=C_BAD, scale_factor=1.1), run_time=max(0.3, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not what SOUNDS LIKE phoney — what MEANS the same", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the banknote test
    def setup_lamp(self):
        lp = lamp(0.95)
        lp.move_to(P(M["lamp"]), aligned_edge=DOWN)
        self.lp = lp
        return lp

    def slide_note(self, n, from_left=True, rt=0.7):
        home = P(M["note"])
        n.move_to(home)
        dx = (config.frame_width / 2 + n.width / 2 + 0.2) * (-1 if from_left else 1) - home[0]
        n.shift(RIGHT * dx)
        self.add(n)
        self.sfx("whoosh", -12)
        self.play(n.animate.move_to(home), run_time=self.r(rt))

    def light_on(self, n, rt=0.4):
        cone = light_cone(self.lp, n, C_ACC, 0.15).set_z_index(-1)
        self.sfx("tick", -8)
        self.play(FadeIn(cone), self.lp.bulb.animate.set_fill(C_ACC), run_time=self.r(rt))
        return cone

    def light_off(self, cone, rt=0.3):
        self.play(FadeOut(cone), self.lp.bulb.animate.set_fill("#FEF9C3"), run_time=self.r(rt))
        self.remove(cone)

    def beat_note(self, c, quick=False):
        """genuine note under the lamp: its watermark appears → GENUINE ✓ (teal)."""
        lp = self.setup_lamp()
        self.play(FadeIn(lp, shift=DOWN * 0.3), run_time=self.r(0.4))
        g = banknote(M["ns"])
        self.slide_note(g, True, 0.6 if quick else 0.8)
        if not quick:
            c.until(self.at(c, "እውነተኛው"))
        cone = self.light_on(g)
        self.sfx("sparkle", -12)
        self.play(g.wm.animate.set_fill(opacity=0.55), run_time=self.r(0.6) if quick else 0.8)
        lab = VGroup(lat("GENUINE", 30, color=C_REAL, weight=BOLD), check_mark(C_REAL, r=0.16),
                     am("· watermark", 24, color=C_REAL)).arrange(RIGHT, buff=0.15).move_to(P(M["vlab"]))
        circ = Circle(radius=g.window.height / 2 + 0.08, color=C_REAL, stroke_width=4).move_to(g.window)
        self.play(FadeIn(lab, shift=UP * 0.2), Create(circ), run_time=self.r(0.45))
        if not quick:
            self.play(Indicate(g.wm, color=C_REAL, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))
        self.notes = dict(g=VGroup(g, circ), glab=lab, cone=cone)

    def beat_phoney(self, c, quick=False, start_marker=None):
        """the second note: no watermark (dashed ?) → PHONEY stamp → PHONEY = not genuine = የውሸት."""
        N = self.notes
        g, glab = N["g"], N["glab"]
        self.light_off(N["cone"], 0.25)
        tgt = P(M["gpark"])
        self.play(g.animate.scale(M["park_s"]).move_to(tgt),
                  glab.animate.scale(0.75).move_to(tgt + DOWN * (M["ns"] * M["park_s"] + 0.3)),
                  run_time=self.r(0.5))
        p = banknote(M["ns"], watermark=False)
        self.slide_note(p, False, 0.6 if quick else 0.7)
        cone = self.light_on(p, 0.35)
        hole = DashedVMobject(Circle(radius=0.4 * M["ns"], color=C_FAKE, stroke_width=4), num_dashes=18).move_to(p.window)
        qm = lat("?", 44, color=C_FAKE, weight=BOLD).move_to(p.window)
        self.play(Create(hole), FadeIn(qm, scale=0.5), run_time=self.r(0.45))
        if not quick:
            c.until(self.at(c, "ፎኒ"))
        elif start_marker:
            c.until(self.at(c, start_marker))
        st = stamp("PHONEY", C_WORD, 34 if not PORTRAIT else 30, angle=0.16)
        st.move_to(p.get_center() + RIGHT * 0.72 * M["ns"] + UP * 0.05)
        st.set_z_index(8)
        self.sfx("thud", -6)
        self.play(FadeIn(st, scale=2.2), run_time=self.r(0.3))
        self.play(Wiggle(p, scale_value=1.03, rotation_angle=0.02 * TAU), run_time=self.r(0.35))
        if not quick:
            c.until(self.at(c, "ማለትም"))
        defn = VGroup(lat("PHONEY", 34, color=C_WORD, weight=BOLD), lat("=", 34, weight=BOLD),
                      lat("not genuine", 30, color=C_FAKE, weight=BOLD), lat("=", 34, weight=BOLD),
                      am("የውሸት", 34, color=C_FAKE, weight=BOLD)).arrange(RIGHT, buff=0.18)
        fit(defn, L["max_w"] - 0.4)
        defn.move_to(P(M["vlab"]))
        box = SurroundingRectangle(defn, color=C_WORD, buff=0.18, corner_radius=0.14, stroke_width=3)
        self.sfx("pop", -10)
        self.play(FadeIn(defn, shift=UP * 0.2), Create(box), run_time=self.r(0.5))
        self.play(Indicate(defn[4], color=C_ACC, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))
        self.notes.update(p=p, pst=st, defn=VGroup(defn, box))

    # ------------------------------------------------------------------ examples
    def beat_examples(self, c):
        if PORTRAIT:
            w, h, pos = 6.0, 3.55, [(L["cx"], 3.1), (L["cx"], -0.62)]
        else:
            w, h, pos = 5.9, 5.2, [(-3.2, 0.6), (3.2, 0.6)]
        cards = []
        for (x, y), en, amh in zip(pos, ("a phoney smile", "a phoney doctor"), ("የውሸት ፈገግታ", "የውሸት ሐኪም")):
            box = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_PANEL, fill_opacity=1).move_to([x, y, 0])
            t1 = lat(en, 32, color=INK, weight=BOLD, t2c={"phoney": C_WORD})
            t2 = am(amh, 28, color=C_FAKE, weight=BOLD)
            cap = VGroup(t1, t2).arrange(DOWN, buff=0.1) if not PORTRAIT else VGroup(t1, t2).arrange(RIGHT, buff=0.3)
            fit(cap, w - 0.4)
            cap.move_to(box.get_bottom() + UP * (cap.height / 2 + 0.25))
            cards.append((box, cap))
        head = am("ምሳሌዎች", 34, color=C_ACCENT, weight=BOLD)
        if PORTRAIT:
            head.next_to(cards[0][0], UP, buff=0.12)
        else:
            head.next_to(cards[0][0], UP, buff=0.12).set_x(0)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        # 1) a phoney smile: grin with flat eyes; the grin drops into a frown
        box, cap = cards[0]
        area_y = (box.get_top()[1] + cap.get_top()[1]) / 2
        fs = 0.95 if not PORTRAIT else 0.85
        f1 = smile_face(fs).move_to([box.get_x() - (0.6 if PORTRAIT else 0), area_y, 0])
        c.until(self.at(c, "ፎኒ ስማይል"))
        self.play(FadeIn(box), FadeIn(f1, scale=0.8), FadeIn(cap[0]), run_time=0.5)
        frown = mouth(-0.7).scale(fs).move_to(f1.mouth).shift(DOWN * 0.08 * fs)
        self.sfx("boing", -12)
        self.play(Transform(f1.mouth, frown), run_time=0.5)
        s1 = stamp("PHONEY", C_WORD, 30, angle=0.18).next_to(f1, RIGHT, buff=0.15).shift(UP * 0.4)
        self.sfx("thud", -8)
        self.play(FadeIn(s1, scale=2.0), FadeIn(cap[1]), run_time=0.35)
        # 2) a phoney doctor: the diploma gets the stamp
        box2, cap2 = cards[1]
        area2 = (box2.get_top()[1] + cap2.get_top()[1]) / 2
        dr = doctor(0.95 if not PORTRAIT else 0.85).move_to([box2.get_x(), area2, 0])
        c.until(self.at(c, "ፎኒ ዶክተር"))
        self.play(FadeIn(box2), FadeIn(dr, scale=0.8), FadeIn(cap2[0]), run_time=0.5)
        s2 = stamp("PHONEY", C_WORD, 26, angle=0.2).move_to(dr.diploma).set_z_index(5)
        self.sfx("thud", -8)
        self.play(FadeIn(s2, scale=2.0), FadeIn(cap2[1]), dr.diploma.animate.set_opacity(0.5), run_time=0.35)
        self.play(Indicate(VGroup(cap[1], cap2[1]), color=C_ACC, scale_factor=1.1), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the meter
    def build_meter(self):
        x0, x1, y = M["bar"]
        bar = RoundedRectangle(corner_radius=0.12, width=x1 - x0, height=0.26, stroke_width=0).move_to([(x0 + x1) / 2, y, 0])
        bar.set_fill(color=[C_REAL, "#64748B", C_FAKE], opacity=1).set_sheen_direction(RIGHT)
        ticks = VGroup(*[Line([x, y - 0.22, 0], [x, y + 0.22, 0], stroke_color=INK, stroke_width=3)
                         for x in (M["lslot"], M["rslot"])])
        sz = 24 if PORTRAIT else 28
        ll = VGroup(am("እውነተኛ", sz, color=C_REAL, weight=BOLD), lat("real", sz - 6, color=C_REAL))
        rl = VGroup(am("የውሸት", sz, color=C_FAKE, weight=BOLD), lat("not real", sz - 6, color=C_FAKE))
        for g_, x in ((ll, M["lslot"]), (rl, M["rslot"])):
            g_.arrange(RIGHT, buff=0.12).move_to([x, y - 0.5, 0])
        tw = M["tile_w"]
        tiles = VGroup(*[tile(k, v, tw) for k, v in WORDS.items()])
        if PORTRAIT:
            tiles.arrange_in_grid(2, 2, buff=(0.25, 0.2)).move_to([L["cx"], sum(M["tray_y"]) / 2, 0])
        else:
            tiles.arrange(RIGHT, buff=0.35).move_to([0, M["tray_y"][0], 0])
        self.tiles = {k: t for k, t in zip(WORDS, tiles)}
        self.tray = tiles
        self.home = {k: t.get_center().copy() for k, t in self.tiles.items()}
        self.meter = VGroup(bar, ticks, ll, rl)
        self.mbar = bar
        return self.meter

    def slot(self, side, level):
        """centre for a tile stacked above the bar at the real (L) or not-real (R) end; level 0 = first row."""
        x = M["lslot"] if side == "L" else M["rslot"]
        return np.array([x, M["bar"][2] + 0.62 + 0.72 * level, 0])

    def beat_meter(self, c, quick=False):
        m = self.build_meter()
        self.sfx("whoosh", -10)
        self.play(GrowFromEdge(m[0], LEFT), run_time=self.r(0.6) if quick else c.t(0.12))
        self.play(FadeIn(m[1]), FadeIn(m[2], shift=UP * 0.2), FadeIn(m[3], shift=UP * 0.2), run_time=self.r(0.4))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.12), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ፎኒ"))
        pin = pill("PHONEY", C_WORD, 26 if PORTRAIT else 28).set_z_index(6)
        tri = Triangle(fill_color=C_WORD, fill_opacity=1, stroke_width=0).rotate(PI).scale(0.12)
        pin_g = VGroup(pin, tri.next_to(pin, DOWN, buff=0.0))
        pin_g.move_to(self.slot("R", 0) + UP * 0.02)
        dest = pin_g.get_center().copy()
        pin_g.shift(UP * 2.2)
        pin_g.set_opacity(0)
        self.add(pin_g)
        self.sfx("thud", -10)
        self.play(pin_g.animate.move_to(dest).set_opacity(1), run_time=self.r(0.5), rate_func=rate_functions.ease_in_quad)
        self.play(Flash(tri, color=C_WORD, line_length=0.2, flash_radius=0.3), run_time=self.r(0.35))
        if not quick:
            self.play(Indicate(m[3], color=C_ACC, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        self.pin = pin_g

    def fly(self, k, dest, rt=0.55, color=None):
        t = self.tiles[k]
        self.sfx("whoosh", -14)
        self.play(t.animate(path_arc=-0.6).move_to(dest), run_time=self.r(rt))
        if color:
            self.play(t.box.animate.set_stroke(color, width=4), t.word.animate.set_color(color), run_time=self.r(0.25))

    def beat_opp(self, c, quick=False):
        if not quick:
            c.until(self.at(c, "ጀንዩን"))
        self.fly("A", self.slot("L", 0), color=C_REAL)
        if not quick:
            c.until(self.at(c, "ኦቴንቲክ"))
        self.fly("B", self.slot("L", 1), color=C_REAL)
        if quick:
            return
        c.until(self.at(c, "ስለዚህ"))
        a, b = self.slot("L", 0.5), self.pin.get_center()
        arr = DoubleArrow(a + RIGHT * (M["tile_w"] / 2 + 0.15), b + LEFT * (self.pin.width / 2 + 0.15) + UP * 0.36,
                          color=C_ACC, stroke_width=5, buff=0, tip_length=0.22)
        lab = VGroup(am("ተቃራኒ", 28, color=C_ACC, weight=BOLD), lat("opposites", 22, color=C_ACC)).arrange(RIGHT, buff=0.15)
        lab.next_to(arr, UP, buff=0.12)
        self.play(GrowFromCenter(arr), FadeIn(lab), run_time=self.r(0.5))
        self.play(Wiggle(lab), run_time=max(1 / 30, c.left(0.6)))
        self.opp = VGroup(arr, lab)

    def beat_twins(self, c, quick=False):
        A, B = self.tiles["A"], self.tiles["B"]
        eq = lat("=", 34, color=C_REAL, weight=BOLD).move_to((A.get_top() + B.get_bottom()) / 2).set_z_index(9)
        eq_bg = BackgroundRectangle(eq, color=BG, fill_opacity=1, buff=0.04).set_z_index(8)
        tw = am("መንታ · twins", 24 if PORTRAIT else 26, color=C_REAL, weight=BOLD).next_to(B, UP, buff=0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(eq_bg), FadeIn(eq, scale=0.5), FadeIn(tw, shift=DOWN * 0.15), run_time=self.r(0.4))
        if not quick:
            self.play(Indicate(VGroup(A, B), color=C_REAL, scale_factor=1.06), run_time=self.r(0.5))
            c.until(self.at(c, "መልሱ"))
        pair = VGroup(A, B)
        strike = Line(pair.get_corner(DL) + LEFT * 0.1, pair.get_corner(UR) + RIGHT * 0.1, color=C_BAD, stroke_width=7)
        strike.set_z_index(12)
        xm = x_mark(r=0.2).next_to(pair, RIGHT, buff=0.12).set_z_index(12)
        self.sfx("wrong", -12)
        self.play(Create(strike), FadeIn(xm, scale=0.5), run_time=self.r(0.4))
        self.play(pair.animate.set_opacity(0.35), eq.animate.set_opacity(0.35), tw.animate.set_opacity(0.5),
                  run_time=self.r(0.35) if quick else max(0.3, c.left(0.5)))
        self.twins = VGroup(eq_bg, eq, tw, strike, xm)

    def beat_funny(self, c, quick=False):
        """sound ≈ (waves overlap) but meaning ≠ : Funny finds no spot on the meter and drops off."""
        D = self.tiles["D"]
        if hasattr(self, "opp"):
            self.drop(self.opp, rt=0.25)
        if PORTRAIT and not quick and hasattr(self, "twins"):
            self.drop(self.twins[2], rt=0.2)
        if quick:
            self.play(D.box.animate.set_stroke(C_SOUND, width=4), D.word.animate.set_color(C_SOUND), run_time=self.r(0.25))
        else:
            cx, cy = M["wpanel"]
            ww = 2.0 if PORTRAIT else 3.0
            wp = wave("phoney", ww, 0.6, C_WORD)
            wf = wave("funny", ww, 0.6, C_SOUND)
            lp_ = lat("PHONEY", 22, color=C_WORD, weight=BOLD)
            lf_ = lat("Funny", 22, color=C_SOUND, weight=BOLD)
            colA = VGroup(lp_, wp).arrange(DOWN, buff=0.1)
            colB = VGroup(lf_, wf).arrange(DOWN, buff=0.1)
            VGroup(colA, colB).arrange(RIGHT, buff=0.5).move_to([cx, cy, 0])
            self.play(D.box.animate.set_stroke(C_SOUND, width=4), D.word.animate.set_color(C_SOUND),
                      FadeIn(lp_), Create(wp), FadeIn(lf_), Create(wf), run_time=self.r(0.7))
            ghost = wf.copy()
            self.play(ghost.animate.move_to(wp), run_time=self.r(0.5))
            snd = VGroup(lat("≈", 36, color=C_SOUND, weight=BOLD), am("ድምፅ", 24, color=C_SOUND, weight=BOLD),
                         check_mark(r=0.13)).arrange(RIGHT, buff=0.12).next_to(VGroup(colA, colB), DOWN, buff=0.15)
            self.sfx("pop", -12)
            self.play(FadeIn(snd, scale=0.6), run_time=self.r(0.3))
            c.until(self.at(c, "ትርጉሙ"))
            lf = laugh_face(0.32).next_to(snd, DOWN, buff=0.18).shift(LEFT * 1.0)
            mean = VGroup(lat("Funny", 24, color=C_SOUND, weight=BOLD), lat("=", 24, weight=BOLD),
                          am("አስቂኝ", 26, color=C_SOUND, weight=BOLD), lat("≠", 30, color=C_BAD, weight=BOLD),
                          am("የውሸት", 26, color=C_FAKE, weight=BOLD)).arrange(RIGHT, buff=0.12)
            VGroup(lf, mean).arrange(RIGHT, buff=0.2).next_to(snd, DOWN, buff=0.15)
            self.sfx("boing", -12)
            self.play(FadeIn(lf, scale=0.5), FadeIn(mean, shift=UP * 0.15), run_time=self.r(0.45))
            self.play(Wiggle(lf, scale_value=1.15), run_time=self.r(0.4))
            c.until(self.at(c, "መለኪያው"))
            self.funny_panel = VGroup(colA, colB, ghost, snd, lf, mean)
        # D tries the meter: lands on the middle of the bar, finds no spot, falls through
        mid = np.array([(M["bar"][0] + M["bar"][1]) / 2, M["bar"][2] + 0.62, 0])
        self.fly("D", mid, rt=0.5)
        qm = lat("?", 34, color=C_BAD, weight=BOLD).next_to(D, UP, buff=0.08)
        self.sfx("wrong", -12)
        self.play(Wiggle(D, scale_value=1.05, rotation_angle=0.04 * TAU), FadeIn(qm, scale=0.5), run_time=self.r(0.4))
        self.play(D.animate.move_to(self.home["D"]).set_opacity(0.35), FadeOut(qm), run_time=self.r(0.45),
                  rate_func=rate_functions.ease_in_quad)
        xm = x_mark(r=0.17).move_to(D.get_right() + LEFT * 0.25).set_z_index(12)
        self.play(FadeIn(xm, scale=0.5), run_time=self.r(0.25) if quick else max(0.25, c.left(0.5)))
        self.dmark = xm

    def beat_fake(self, c, quick=False):
        C = self.tiles["C"]
        dest = self.slot("R", 1)
        self.fly("C", dest, rt=0.6, color=C_FAKE)
        eq = lat("=", 34, color=C_FAKE, weight=BOLD).move_to((C.get_bottom() + self.pin.get_top()) / 2).set_z_index(9)
        eq_bg = BackgroundRectangle(eq, color=BG, fill_opacity=1, buff=0.04).set_z_index(8)
        self.sfx("ding", -8)
        self.play(FadeIn(eq_bg), FadeIn(eq, scale=0.5), Flash(C, color=C_MATCH, line_length=0.3, num_lines=14,
                                                              flash_radius=1.3), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ገጠመ"))
        ring = SurroundingRectangle(VGroup(C, self.pin), color=C_MATCH, buff=0.12, corner_radius=0.14, stroke_width=5)
        ok = check_mark(C_MATCH, r=0.2).next_to(ring, LEFT, buff=0.15)
        self.sfx("sparkle", -10)
        self.play(Create(ring), FadeIn(ok, scale=0.5), run_time=self.r(0.4))
        self.play(Indicate(VGroup(C, self.pin), color=C_MATCH, scale_factor=1.06),
                  run_time=max(1 / 30, c.left(0.6)) if not quick else 0.4)

    def beat_tt_test(self, c):
        """TikTok: meter + twins + Funny off + Fake fits, on the narrator's words."""
        self.beat_meter(c, quick=True)
        self.beat_opp(c, quick=True)
        self.beat_twins(c, quick=True)
        c.until(self.at(c, "ፋኒ"))
        self.beat_funny(c, quick=True)
        c.until(self.at(c, "ፌክ"))
        self.beat_fake(c, quick=True)
        self.wait(max(1 / 30, c.left(0.9)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.beat_why_wrong(c, {
            "A": [am("ተቃራኒ · opposite", 22, color=INK)],
            "B": [am("ተቃራኒ · = Genuine", 22, color=INK)],
            "D": [am("ድምፅ ብቻ · sound-alike", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 36
        body = [am("① A = B ከሆኑ ሁለቱንም አስወጡ", f, weight=BOLD),
                am("② በድምፅ ሳይሆን በትርጉም ምረጡ", f, weight=BOLD),
                lat("PHONEY ≈ Funny (sound)  ·  PHONEY = Fake (meaning)", f - 8, weight=BOLD,
                    t2c={"PHONEY": C_WORD, "Funny": C_SOUND, "Fake": C_FAKE})]
        g = self.card("የፈተና ምክር · synonym", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, b in zip(("ሁለት ምርጫዎች", "በድምፅ", "በትርጉም ምረጡ"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}
RECAP = ["PHONEY = FAKE (የውሸት)", "መንታ ምርጫዎች → ሁለቱም ይወጣሉ", "Funny ≈ ድምፅ ብቻ"]


# =============================================================== YouTube 16:9
class YouTube(Q05):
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
        with self.cue("note") as c:
            self.beat_note(c)
        with self.cue("phoney") as c:
            self.beat_phoney(c)
        with self.cue("examples") as c:
            self.clear(c.t(0.06))
            self.beat_examples(c)
        with self.cue("meter") as c:
            self.clear(c.t(0.06))
            self.beat_meter(c)
        with self.cue("opp") as c:
            self.beat_opp(c)
        with self.cue("twins") as c:
            self.beat_twins(c)
        with self.cue("funny") as c:
            self.beat_funny(c)
        with self.cue("fake") as c:
            self.beat_fake(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[3][2].set_color(INK)
            self.beat_answer(c, "C", VERDICT)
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
            self.beat_next(c, 6, "THEFT — ተመሳሳይ ቃል (synonym)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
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
            c.until(self.at(c, "ለፎኒ"))
            self.play(FadeIn(self.q_stem, scale=1.4), run_time=0.45)
            self.play(Indicate(self.q_stem, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_note") as c:
            self.clear(0.3)
            self.beat_note(c, quick=True)
            self.beat_phoney(c, quick=True)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 6", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
