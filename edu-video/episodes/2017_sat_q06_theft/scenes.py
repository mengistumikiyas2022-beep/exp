"""2017 E.C. SAT · Question 6 — synonym: THEFT  (answer C, Burglary).

The stem is one word: the kit's question card spells out the section instruction (SYNONYM · choose the word closest
in meaning) above a big THEFT (recoloured orange here: THEFT's colour all episode). What the animation shows:
  * HOOK: "THEFT = ?" over a small night house; two neutral tags Suspicion? / Burglary?. Hook 2: a figure walks off
    with the house's bag, a neighbour wonders (thought bubble ?); BOTH tags sit inside one dashed frame "the theft
    story" — both belong to the story; the question is which one MEANS the same (neither is marked).
  * NIGHT SCENE: the figure takes a bag that carries the house's owner tag and walks away → THEFT stamp.
  * CORE: THEFT = [መውሰድ · take] + [የሌላ ሰው · not yours]; the two pieces fuse into one orange "core meaning" bar.
  * MEANING TEST: the core sits on top; each option tile flies onto a test bench with two empty slots and a live
    "n / 2" readout. Copies of the two core pieces drop toward the slots:
      B Suspicion — a neighbour's thought bubble (sky, "same story"): nothing is taken → both pieces bounce off, 0 / 2.
      A Gossip — two speech bubbles (pink, "another wrong"): talk, not taking → 0 / 2.
      D Hypocrisy — a two-faced mask (pink, "another wrong") → 0 / 2.
      C Burglary — a house with a forced door and a figure leaving with the bag: both pieces snap in, 1 / 2 → 2 / 2,
        plus an extra "+ break in" chip.
  * FITS: nested circles — Burglary inside THEFT ("a kind of"), green ring "ገጠመ!".
  * TIP: a sorting card — "same story" bin (Suspicion) vs "same meaning" bin (Burglary).
Colours: THEFT + its core meaning orange · story/context (Suspicion, the neighbour) sky · other wrongs (Gossip,
Hypocrisy) pink · fails red · fits green (after the explanation only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import bag, house, moon, person, speech_bubble, thought_bubble, two_face  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORD = "#FB923C"     # THEFT and its core meaning — orange
C_CTX = "#38BDF8"      # the story / context (Suspicion, the neighbour) — sky
C_VICE = "#F472B6"     # other wrongs (Gossip, Hypocrisy) — pink
C_MATCH = C_VEL        # fits — green
WORDS = {"A": "Gossip", "B": "Suspicion", "C": "Burglary", "D": "Hypocrisy"}

_vs.SUB_COLOURS += [(r"THEFT", C_WORD)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.6), tsize=84, ground=0.75, hs=0.78, house_x=L["cx"] - 0.2, moon=(L["cx"] + 1.7, 3.35),
             nb=(L["cx"] - 2.45, 0.75), nbs=0.72, bub=(L["cx"] - 1.75, 2.95), bubs=0.62,
             thief_end=L["cx"] + 2.35, ps=0.72, tags=((L["cx"] - 1.65, -0.35), (L["cx"] + 1.65, -0.35)), tagsz=32,
             # the night scene (scene cue)
             s_ground=0.9, s_hs=0.95, s_house=L["cx"] - 1.4, s_bag=L["cx"] - 0.15, s_stop=L["cx"] + 0.55,
             s_end=L["cx"] + 2.2, s_ps=0.85, s_lab=(L["cx"], -0.6), s_moon=(L["cx"] + 1.6, 3.9),
             # core + bench
             pw=3.05, ph=1.0, core_y=0.9, core_top=4.45, core_s=0.78,
             illus=(L["cx"] - 1.95, 2.85), illus_h=1.55, cap=(L["cx"] + 1.0, 3.4), verd=(L["cx"] + 1.0, 2.35), capw=3.6,
             tile_at=(L["cx"] - 0.6, 1.5), score_at=(L["cx"] + 1.7, 1.5), slots_y=0.55, slot_dx=1.55,
             tile_w=2.6, tray_y=(-0.8, -1.6))
else:
    M = dict(title=(0.0, 2.85), tsize=104, ground=-1.45, hs=0.95, house_x=0.0, moon=(2.4, 1.55),
             nb=(-3.4, -1.45), nbs=0.9, bub=(-2.55, 0.85), bubs=0.75,
             thief_end=3.6, ps=0.9, tags=((-3.4, -2.3), (3.6, -2.3)), tagsz=40,
             s_ground=-1.75, s_hs=1.15, s_house=-2.6, s_bag=-0.45, s_stop=0.35, s_end=4.6, s_ps=1.0,
             s_lab=(4.4, 1.9), s_moon=(1.6, 2.6),
             pw=4.2, ph=1.25, core_y=0.3, core_top=2.8, core_s=0.8,
             illus=(-4.3, 1.0), illus_h=1.9, cap=(-4.3, -0.5), verd=(-4.3, -1.5), capw=4.4,
             tile_at=(1.4, 1.45), score_at=(4.6, 1.45), slots_y=0.2, slot_dx=1.85,
             tile_w=2.6, tray_y=(-2.3,))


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


def pill(text, color, size=24, maker=lat):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def take_icon(s=1.0):
    """a small bag with a curved 'grab' arrow pulling it away."""
    b = bag(0.42, tag=False)
    arr = CurvedArrow(LEFT * 0.35 + UP * 0.15, RIGHT * 0.35 + UP * 0.15, angle=-PI / 2, color=C_WORD,
                      stroke_width=4, tip_length=0.14).next_to(b, UP, buff=0.02)
    return VGroup(b, arr).scale(s)


def owner_icon(s=1.0):
    """a tag with a little house on it: it belongs to someone else."""
    card = RoundedRectangle(corner_radius=0.06, width=0.62, height=0.48, fill_color="#F8FAFC", fill_opacity=1,
                            stroke_color=C_WORD, stroke_width=3)
    hole = Circle(radius=0.05, color=C_WORD, stroke_width=2).move_to(card.get_left() + RIGHT * 0.1)
    ic = VGroup(Polygon([-0.14, 0, 0], [0.14, 0, 0], [0, 0.13, 0]), Square(0.18).move_to([0, -0.09, 0]))
    ic.set_fill("#9A3412", 1).set_stroke(width=0).move_to(card).shift(RIGHT * 0.06)
    return VGroup(card, hole, ic).scale(s)


def piece(kind, w, h):
    """one half of THEFT's core meaning: 'take' or 'not yours' (orange outline, icon + Amharic + English)."""
    body = RoundedRectangle(corner_radius=0.14, width=w, height=h, fill_color="#2A1A0E", fill_opacity=1,
                            stroke_color=C_WORD, stroke_width=4)
    if kind == "take":
        icon, a, e = take_icon(1.0), "መውሰድ", "take"
    else:
        icon, a, e = owner_icon(1.0), "የሌላ ሰው", "not yours"
    icon.scale_to_fit_height(h * 0.62)
    txt = VGroup(am(a, 34, color=C_WORD, weight=BOLD), lat(e, 24, color=INK)).arrange(DOWN, buff=0.05)
    inner = VGroup(icon, txt).arrange(RIGHT, buff=0.22)
    if inner.width > w - 0.3:
        inner.scale_to_fit_width(w - 0.3)
    if inner.height > h - 0.15:
        inner.scale_to_fit_height(h - 0.15)
    g = VGroup(body, inner.move_to(body))
    g.body = body
    return g


def slot_box(w, h):
    return DashedVMobject(RoundedRectangle(corner_radius=0.14, width=w, height=h, stroke_color=DIM, stroke_width=3),
                          num_dashes=34)


def thief(s=1.0):
    return person(s, body="#111827", cap="#111827")


def neighbour(s=1.0):
    return person(s, body="#0E7490", skin="#92400E", outline="#7DD3FC")


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q6"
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
    def hook_house(self):
        h = house(M["hs"]).move_to([M["house_x"], M["ground"], 0], aligned_edge=DOWN)
        mn = moon(0.8).move_to(P(M["moon"]))
        gl = Line([-config.frame_width / 2 + 0.4, M["ground"], 0], [config.frame_width / 2 - 0.4, M["ground"], 0],
                  stroke_color="#475569", stroke_width=3)
        if PORTRAIT:
            gl.put_start_and_end_on([-3.4, M["ground"], 0], [2.8, M["ground"], 0])
        return h, mn, gl

    def beat_hook(self, c, f=1.0):
        title = lat("THEFT", M["tsize"], color=C_WORD, weight=BOLD)
        eq = lat("= ?", M["tsize"] * 0.7, color=INK, weight=BOLD).next_to(title, RIGHT, buff=0.3)
        tt = VGroup(title, eq).move_to(P(M["title"]))
        h, mn, gl = self.hook_house()
        ts, tb = neutral_tag("Suspicion?", M["tagsz"]), neutral_tag("Burglary?", M["tagsz"])
        ts.move_to(P(M["tags"][0]))
        tb.move_to(P(M["tags"][1]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, scale=1.3), FadeIn(eq), run_time=c.t(0.1 * f))
        self.play(FadeIn(h, shift=UP * 0.2), FadeIn(mn), Create(gl), run_time=c.t(0.12 * f))
        self.hook = VGroup(tt, h, mn, gl)
        self.hp = dict(title=title, eq=eq, h=h, ts=ts, tb=tb)
        if f < 1.0:
            self.play(FadeIn(ts, shift=UP * 0.2), FadeIn(tb, shift=UP * 0.2), run_time=0.4)
        else:
            c.until(self.at(c, "ሰስፒሽን"))
            self.sfx("pop", -10)
            self.play(FadeIn(ts, shift=UP * 0.3), run_time=0.4)
            c.until(self.at(c, "በርግላሪ"))
            self.sfx("pop", -10)
            self.play(FadeIn(tb, shift=UP * 0.3), run_time=0.4)
            self.play(Wiggle(eq, scale_value=1.25), run_time=max(1 / 30, c.left(0.6)))
        self.hook.add(ts, tb)

    def beat_hook2(self, c, quick=False):
        """a figure walks off with the house's bag, a neighbour wonders — both tags belong to this one story."""
        H = self.hp
        h = H["h"]
        g = M["ground"]
        th = thief(M["ps"]).move_to([config.frame_width / 2 + 0.6, g, 0], aligned_edge=DOWN)
        stop = h.get_right()[0] + 0.55
        bg_ = bag(0.6 * M["ps"]).move_to([stop - 0.45, g, 0], aligned_edge=DOWN).set_z_index(3)
        self.add(th)
        self.play(FadeIn(bg_), th.animate.set_x(stop), run_time=0.6 if quick else c.t(0.12))
        self.play(bg_.animate.next_to(th.hand_pt(), DOWN, buff=-0.05), run_time=0.3)
        carry = VGroup(th, bg_)
        self.play(carry.animate.shift(RIGHT * (M["thief_end"] - stop)), run_time=0.6 if quick else c.t(0.1))
        nb = neighbour(M["nbs"]).move_to([M["nb"][0], g, 0], aligned_edge=DOWN)
        bub = thought_bubble(M["bubs"], C_CTX).move_to(P(M["bub"]))
        qm = lat("?", 40, color=C_CTX, weight=BOLD).move_to(bub.body)
        self.sfx("pop", -12)
        self.play(FadeIn(nb, shift=UP * 0.2), run_time=0.35)
        self.play(FadeIn(bub, scale=0.6), FadeIn(qm, scale=0.5), run_time=0.4)
        # one story: both tags inside the same dashed frame (neither marked)
        story = VGroup(h, th, bg_, nb, bub, H["ts"], H["tb"])
        frame = DashedVMobject(SurroundingRectangle(story, buff=0.15, corner_radius=0.2, stroke_width=3,
                                                    color=INK), num_dashes=70)
        lab = am("የስርቆት ታሪክ · the theft story", 24 if PORTRAIT else 26, color=INK, weight=BOLD)
        if PORTRAIT:   # the big title sits right above the frame: label goes under it
            lab.next_to(frame, DOWN, buff=0.1)
        else:
            lab.next_to(frame, UP, buff=0.08).align_to(frame, LEFT).shift(RIGHT * 0.2)
        lab_bg = BackgroundRectangle(lab, color=BG, fill_opacity=1, buff=0.06)
        if not quick:
            c.until(self.at(c, "ሁለቱም"))
        self.play(Create(frame), FadeIn(lab_bg), FadeIn(lab), run_time=0.5)
        self.play(Indicate(H["ts"], color=INK, scale_factor=1.08), Indicate(H["tb"], color=INK, scale_factor=1.08),
                  run_time=0.5)
        if not quick:
            c.until(self.at(c, "በትርጉም"))
        mq = am("ትርጉም = ?", 34 if PORTRAIT else 40, color=C_ACC, weight=BOLD)
        if PORTRAIT:
            mq.move_to([L["cx"], -1.65, 0])
        else:
            mq.move_to([0.0, -2.3, 0])
        self.sfx("boing", -10)
        self.play(FadeIn(mq, scale=1.5), Wiggle(H["eq"], scale_value=1.2), run_time=0.5)
        self.play(Wiggle(mq), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(th, bg_, nb, bub, qm, frame, lab_bg, lab, mq)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=DOWN * 0.1), run_time=c.t(0.22))
        c.until(self.at(c, "ቴፍት"))
        self.sfx("whoosh", -12)
        self.play(FadeIn(self.q_word, scale=1.4), run_time=0.5)
        self.play(Indicate(self.q_word, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.5)))

    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        B = self.opts[1]
        self.play(B[0].animate.set_stroke(C_ACC, width=5), B[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "ሰስፒሽን"))
        chip = self.row_chip(1, [am("የስርቆት ታሪክ", 20, color=C_CTX, weight=BOLD), lat("story", 20, color=C_CTX),
                                 check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = am("ትርጉም ?", 26, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), run_time=0.4)
        self.play(Wiggle(q), Indicate(self.q_word, color=C_BAD, scale_factor=1.1), run_time=max(0.3, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not what is in the same STORY — what MEANS the same", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the night scene
    def beat_scene(self, c, quick=False):
        g = M["s_ground"]
        h = house(M["s_hs"]).move_to([M["s_house"], g, 0], aligned_edge=DOWN)
        mn = moon(0.9).move_to(P(M["s_moon"]))
        stars = VGroup(*[Star(5, outer_radius=0.07, inner_radius=0.03, fill_color="#FEF9C3", fill_opacity=1,
                              stroke_width=0).move_to(h.get_top() + d) for d in
                         (LEFT * 1.6 + UP * 0.4, RIGHT * 1.2 + UP * 0.8, RIGHT * 2.6 + DOWN * 0.1)])
        gl = Line([L["cx"] - L["max_w"] / 2, g, 0], [L["cx"] + L["max_w"] / 2, g, 0], stroke_color="#475569",
                  stroke_width=3)
        b = bag(0.75 * M["s_ps"]).move_to([M["s_bag"], g, 0], aligned_edge=DOWN).set_z_index(3)
        self.play(FadeIn(h, shift=UP * 0.2), FadeIn(mn), FadeIn(stars), Create(gl), FadeIn(b),
                  run_time=self.r(0.6) if quick else c.t(0.12))
        th = thief(M["s_ps"]).move_to([config.frame_width / 2 + 0.6, g, 0], aligned_edge=DOWN)
        self.add(th)
        if not quick:
            c.until(self.at(c, "አንድ ሰው"))
        self.play(th.animate.set_x(M["s_stop"]), run_time=self.r(0.8))
        if not quick:
            c.until(self.at(c, "የሌላ ሰውን"))
        # the owner tag: this bag belongs to the house
        own = DashedLine(b.tag.get_center(), h.win.get_center(), color=C_WORD, stroke_width=3, dash_length=0.1)
        olab = VGroup(owner_icon(0.6), am("የሌላ ሰው · not his", 22 if PORTRAIT else 24, color=C_WORD, weight=BOLD)
                      ).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            olab.next_to(h, UP, buff=0.15).set_x(L["cx"] - 0.4)
        else:
            olab.next_to(h, UP, buff=0.15)
        self.play(Create(own), Indicate(b.tag, color=C_WORD, scale_factor=1.5), FadeIn(olab, shift=DOWN * 0.1),
                  run_time=self.r(0.6))
        if not quick:
            c.until(self.at(c, "ወስዶ"))
        self.play(FadeOut(own), b.animate.next_to(th.hand_pt(), DOWN, buff=-0.05), run_time=self.r(0.4))
        carry = VGroup(th, b)
        trail = Arrow([M["s_stop"], g - 0.3, 0], [M["s_end"], g - 0.3, 0], color=C_WORD, stroke_width=5, buff=0)
        tl = VGroup(am("መውሰድ", 22, color=C_WORD, weight=BOLD), lat("take", 20, color=C_WORD)).arrange(RIGHT, buff=0.1)
        tl.next_to(trail, DOWN, buff=0.08)
        self.sfx("whoosh", -12)
        self.play(carry.animate.shift(RIGHT * (M["s_end"] - M["s_stop"])), GrowArrow(trail), FadeIn(tl),
                  run_time=self.r(0.9) if quick else max(0.3, min(0.9, c.left(0.6))))
        st = pill("THEFT", C_WORD, 34 if PORTRAIT else 40).rotate(0.12).move_to(P(M["s_lab"])).set_z_index(8)
        self.sfx("thud", -6)
        self.play(FadeIn(st, scale=2.0), run_time=self.r(0.35) if quick else max(0.2, min(0.35, c.left(0.6))))
        if not quick:
            self.play(Indicate(st, color=C_ACC, scale_factor=1.1), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ THEFT's core meaning
    def beat_core(self, c, quick=False):
        w, h = M["pw"], M["ph"]
        pa, pb = piece("take", w, h), piece("own", w, h)
        lab = lat("THEFT =", 40 if PORTRAIT else 44, color=C_WORD, weight=BOLD)
        plus = lat("+", 44, color=INK, weight=BOLD)
        if PORTRAIT:
            grp = VGroup(lab, pa, plus, pb).arrange(DOWN, buff=0.18).move_to([L["cx"], M["core_y"] + 0.9, 0])
        else:
            grp = VGroup(lab, pa, plus, pb).arrange(RIGHT, buff=0.25).move_to([0, M["core_y"], 0])
        self.play(FadeIn(lab, shift=DOWN * 0.2), run_time=self.r(0.3) if quick else c.t(0.1))
        if not quick:
            c.until(self.at(c, "መውሰድ"))
        self.sfx("pop", -10)
        self.play(FadeIn(pa, shift=RIGHT * 0.4), FadeIn(plus), run_time=self.r(0.45))
        if not quick:
            c.until(self.at(c, "የሌላ"))
        self.sfx("pop", -10)
        self.play(FadeIn(pb, shift=LEFT * 0.4), run_time=self.r(0.45))
        if not quick:
            c.until(self.at(c, "ዋናው"))
        # fuse: the plus goes, the pieces close the gap → one core bar
        key = VGroup(pa, pb)
        tgt = key.copy().arrange(RIGHT, buff=0.06)
        lab_t = lab.copy()
        if PORTRAIT:
            fit(tgt, L["max_w"] - 0.2)
            tgt.move_to([L["cx"], M["core_y"], 0])
            lab_t.next_to(tgt, UP, buff=0.25)
        else:
            VGroup(lab_t, tgt).arrange(RIGHT, buff=0.3).move_to([0, M["core_y"], 0])
        self.sfx("ding", -10)
        self.play(FadeOut(plus, scale=0.3), Transform(key, tgt), Transform(lab, lab_t), run_time=self.r(0.5))
        ring = SurroundingRectangle(key, color=C_WORD, buff=0.1, corner_radius=0.18, stroke_width=5)
        cm = VGroup(am("ዋናው ትርጉም", 26, color=C_WORD, weight=BOLD), lat("core meaning", 22, color=C_WORD)
                    ).arrange(RIGHT, buff=0.15).next_to(ring, DOWN, buff=0.15)
        self.play(Create(ring), FadeIn(cm, shift=UP * 0.15), Flash(ring.get_corner(UR), color=C_WORD),
                  run_time=self.r(0.5))
        if not quick:
            self.play(Indicate(key, color=C_ACC, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))
        self.core = dict(lab=lab, key=key, pa=pa, pb=pb, ring=ring, cm=cm)

    # ------------------------------------------------------------------ the test bench
    def beat_bench(self, c, quick=False):
        """core moves to the top; tray of options; bench = tile spot + two dashed slots + n / 2 readout."""
        C = self.core
        self.drop(C["cm"], rt=self.r(0.2))
        core = VGroup(C["lab"], C["key"], C["ring"])
        tgt = core.copy().scale(M["core_s"])
        if PORTRAIT:
            tgt = VGroup(C["key"].copy(), C["ring"].copy()).scale(M["core_s"])
            fit(tgt, L["max_w"] - 0.1)
            tgt.move_to([L["cx"], M["core_top"], 0])
            self.play(FadeOut(C["lab"]), Transform(VGroup(C["key"], C["ring"]), tgt), run_time=self.r(0.5))
            self.remove(C["lab"])
        else:
            tgt.move_to([0, M["core_top"], 0])
            self.play(Transform(core, tgt), run_time=self.r(0.5))
        tw = M["tile_w"]
        tiles = VGroup(*[tile(k, v, tw) for k, v in WORDS.items()])
        if PORTRAIT:
            tiles.arrange_in_grid(2, 2, buff=(0.25, 0.2)).move_to([L["cx"], sum(M["tray_y"]) / 2, 0])
        else:
            tiles.arrange(RIGHT, buff=0.35).move_to([0, M["tray_y"][0], 0])
        self.tiles = {k: t for k, t in zip(WORDS, tiles)}
        self.home = {k: t.get_center().copy() for k, t in self.tiles.items()}
        sw, sh = C["pa"].width, C["pa"].height
        slots = VGroup(*[slot_box(sw, sh).move_to([M["tile_at"][0] + (0.0 if PORTRAIT else 1.4) + d * M["slot_dx"],
                                                   M["slots_y"], 0]) for d in (-1, 1)])
        if PORTRAIT:
            slots.set_x(L["cx"])
        plate = RoundedRectangle(corner_radius=0.12, width=tw + 0.3, height=0.85, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PANEL, fill_opacity=1).move_to(P(M["tile_at"]))
        score = lat("0 / 2", 40, color=INK, weight=BOLD).move_to(P(M["score_at"]))
        self.sfx("whoosh", -10)
        self.play(FadeIn(plate), Create(slots), FadeIn(score), run_time=self.r(0.5))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tiles], lag_ratio=0.12), run_time=self.r(0.5))
        if not quick:
            c.until(self.at(c, "ሁለቱንም"))
            self.play(Indicate(slots, color=C_WORD, scale_factor=1.05), Indicate(score, color=C_ACC), run_time=0.6)
            self.wait(max(1 / 30, c.left(0.4)))
        self.slots, self.score, self.plate = slots, score, plate

    def set_score(self, n, color=INK, rt=0.25):
        new = lat(f"{n} / 2", 40, color=color, weight=BOLD).move_to(self.score)
        self.play(Transform(self.score, new), run_time=self.r(rt))

    def fly(self, k, dest, rt=0.55, color=None):
        t = self.tiles[k]
        self.sfx("whoosh", -14)
        self.play(t.animate(path_arc=-0.6).move_to(dest), run_time=self.r(rt))
        if color:
            self.play(t.box.animate.set_stroke(color, width=4), t.word.animate.set_color(color), run_time=self.r(0.25))

    def illus(self, k):
        """the option's own picture, in the left/top illustration area."""
        if k == "B":     # Suspicion: a neighbour thinking about the theft
            nb = neighbour(1.0)
            bub = thought_bubble(0.8, C_CTX).next_to(nb, UR, buff=-0.25)
            inner = VGroup(lat("?", 30, color=C_CTX, weight=BOLD), bag(0.28, tag=False)).arrange(RIGHT, buff=0.1)
            inner.move_to(bub.body)
            g = VGroup(nb, bub, inner)
        elif k == "A":   # Gossip: two people, speech bubbles
            p1, p2 = person(0.9, body="#9D174D", outline="#F9A8D4"), person(0.9, body="#831843", outline="#F9A8D4")
            pp = VGroup(p1, p2).arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
            s1 = speech_bubble(0.6, C_VICE).next_to(p1, UP, buff=0.0).shift(RIGHT * 0.35)
            s2 = speech_bubble(0.6, C_VICE, flip=True).next_to(p2, UP, buff=0.0).shift(LEFT * 0.35 + UP * 0.3)
            t1 = lat("bla bla…", 16, color=C_VICE, weight=BOLD).move_to(s1.body)
            t2 = lat("psst…", 16, color=C_VICE, weight=BOLD).move_to(s2.body)
            g = VGroup(pp, s1, s2, t1, t2)
        elif k == "D":   # Hypocrisy: two faces
            g = two_face(1.0, C_VICE)
        else:            # Burglary: forced door, a figure leaving with the bag
            h = house(0.9)
            door = h.door
            gap = Rectangle(width=door.width, height=door.height, fill_color=BLACK, fill_opacity=1,
                            stroke_width=0).move_to(door)
            door.set_fill("#78350F").stretch(0.35, 0, about_edge=LEFT)
            crack = VGroup(Line(door.get_right() + UP * 0.25, door.get_right() + RIGHT * 0.25 + UP * 0.4),
                           Line(door.get_right() + DOWN * 0.1, door.get_right() + RIGHT * 0.28 + DOWN * 0.05)
                           ).set_stroke(C_ACC, 4)
            th = thief(0.75).next_to(h, RIGHT, buff=0.1, aligned_edge=DOWN)
            b = bag(0.45).next_to(th.hand_pt(), DOWN, buff=-0.05)
            g = VGroup(gap, h, crack, th, b)
        g.scale_to_fit_height(M["illus_h"])
        if g.width > (2.3 if PORTRAIT else 3.8):
            g.scale_to_fit_width(2.3 if PORTRAIT else 3.8)
        return g.move_to(P(M["illus"]))

    CAPS = {"B": ("Suspicion", "= ጥርጣሬ (a thought)", C_CTX),
            "A": ("Gossip", "= ሐሜት (talk)", C_VICE),
            "D": ("Hypocrisy", "= ግብዝነት (two-faced)", C_VICE),
            "C": ("Burglary", "= ቤት ሰብሮ መስረቅ", C_WORD)}
    VERD = {"B": ("ተመሳሳይ ታሪክ · same story", C_CTX), "A": ("ሌላ ጥፋት · another wrong", C_VICE),
            "D": ("ሌላ ጥፋት · another wrong", C_VICE), "C": ("+ ቤት ሰብሮ መግባት · break in", C_WORD)}

    def caption(self, k):
        en, amh, col = self.CAPS[k]
        g = VGroup(lat(en, 28, color=col, weight=BOLD), am(amh, 24, color=INK)).arrange(RIGHT, buff=0.15)
        if g.width > M["capw"]:
            g = VGroup(lat(en, 28, color=col, weight=BOLD), am(amh, 24, color=INK)).arrange(DOWN, buff=0.08)
        fit(g, M["capw"])
        return g.move_to(P(M["cap"]))

    def test_option(self, c, k, m_show=None, m_test=None, quick=False):
        """one option on the bench: tile in, its picture, then the two core pieces try the slots."""
        t = self.tiles[k]
        col = self.CAPS[k][2]
        self.fly(k, P(M["tile_at"]), rt=0.45)
        pic, cap = self.illus(k), self.caption(k)
        if m_show and not quick:
            c.until(self.at(c, m_show))
        self.play(FadeIn(pic, scale=0.85), FadeIn(cap, shift=UP * 0.15), t.box.animate.set_stroke(col, width=4),
                  run_time=self.r(0.5))
        if m_test and not quick:
            c.until(self.at(c, m_test))
        ok = k == "C"
        C = self.core
        marks = VGroup()
        if not ok:   # both pieces try their slots at once and bounce off: nothing in this word matches
            cps = [src.copy().set_z_index(10) for src in (C["pa"], C["pb"])]
            self.play(*[cp.animate.move_to(src.get_center() + (sl.get_center() - src.get_center()) * 0.94)
                        for cp, src, sl in zip(cps, (C["pa"], C["pb"]), self.slots)], run_time=self.r(0.35))
            self.play(*[Wiggle(cp, scale_value=1.05, rotation_angle=0.03 * TAU) for cp in cps], run_time=self.r(0.3))
            xs = [x_mark(r=0.18).move_to(sl).set_z_index(12) for sl in self.slots]
            self.play(*[FadeOut(cp, shift=DOWN * 0.3) for cp in cps], *[FadeIn(x, scale=0.5) for x in xs],
                      run_time=self.r(0.25))
            marks.add(*xs)
        for i, src in enumerate((C["pa"], C["pb"]) if ok else ()):
            cp = src.copy().set_z_index(10)
            slot = self.slots[i]
            if ok:
                self.sfx("ding", -12)
                self.play(cp.animate.move_to(slot), run_time=self.r(0.4))
                m = check_mark(C_MATCH, r=0.16).next_to(slot, UP, buff=0.04).align_to(slot, RIGHT).set_z_index(12)
                self.play(Flash(slot, color=C_MATCH, flash_radius=slot.width / 2 + 0.1, line_length=0.2),
                          FadeIn(m, scale=0.5), run_time=self.r(0.35))
                self.set_score(i + 1, C_MATCH if i else INK, 0.2)
                marks.add(cp, m)
            else:
                mid = (src.get_center() + slot.get_center()) / 2
                self.play(cp.animate.move_to(mid + (slot.get_center() - mid) * 0.75), run_time=self.r(0.3))
                self.play(Wiggle(cp, scale_value=1.05, rotation_angle=0.03 * TAU), run_time=self.r(0.3))
                m = x_mark(r=0.18).move_to(slot).set_z_index(12)
                self.play(FadeOut(cp, shift=DOWN * 0.3), FadeIn(m, scale=0.5), run_time=self.r(0.25))
                marks.add(m)
        if not ok:
            self.sfx("wrong", -12)
            self.play(Indicate(self.score, color=C_BAD, scale_factor=1.2), run_time=self.r(0.35))
        vt, vc = self.VERD[k]
        verd = pill(vt, vc, 22 if PORTRAIT else 24, maker=am).move_to(P(M["verd"]))
        fit(verd, M["capw"] + 0.4)
        self.sfx("pop", -12)
        self.play(FadeIn(verd, shift=UP * 0.15), run_time=self.r(0.3))
        self.bench_items = VGroup(pic, cap, verd, marks)

    def reset_bench(self, k, rt=0.4):
        """the failed tile goes home (dimmed, ✗); picture, marks and score reset."""
        t = self.tiles[k]
        new = lat("0 / 2", 40, color=INK, weight=BOLD).move_to(self.score)
        self.play(FadeOut(self.bench_items), t.animate.move_to(self.home[k]).set_opacity(0.35),
                  Transform(self.score, new), run_time=self.r(rt))
        xm = x_mark(r=0.13).move_to(t.get_corner(UR) + LEFT * 0.05 + DOWN * 0.03).set_z_index(12)
        self.add(xm)
        self.remove(self.bench_items)
        self.tray_marks = getattr(self, "tray_marks", VGroup())
        self.tray_marks.add(xm)

    def beat_fits(self, c, quick=False):
        """nested circles: Burglary inside THEFT ('a kind of'); green ring — ገጠመ!"""
        self.clear(self.r(0.3))
        cy = 0.0 if not PORTRAIT else 1.6
        big = Circle(radius=2.0 if not PORTRAIT else 1.9, color=C_WORD, stroke_width=5, fill_color=C_WORD,
                     fill_opacity=0.1).move_to([L["cx"], cy, 0])
        bl = VGroup(lat("THEFT", 30, color=C_WORD, weight=BOLD), am("ስርቆት", 24, color=C_WORD)).arrange(RIGHT, buff=0.12)
        bl.next_to(big.get_top(), DOWN, buff=0.4)
        small = Circle(radius=0.95, color=C_WORD, stroke_width=4, fill_color="#2A1A0E", fill_opacity=1)
        small.move_to(big.get_center() + DOWN * 0.45)
        sl = lat("Burglary", 26, color=INK, weight=BOLD).move_to(small)
        self.sfx("whoosh", -10)
        self.play(GrowFromCenter(big), FadeIn(bl), run_time=self.r(0.5) if quick else c.t(0.12))
        self.play(GrowFromCenter(small), FadeIn(sl, scale=0.6), run_time=self.r(0.45))
        kind = VGroup(am("የ THEFT አይነት", 26, color=INK, weight=BOLD), lat("a kind of theft", 22, color=DIM)
                      ).arrange(DOWN, buff=0.05)
        if PORTRAIT:
            kind.next_to(big, DOWN, buff=0.25)
        else:
            kind.next_to(big, RIGHT, buff=0.6)
        arr = Arrow(kind.get_left() if not PORTRAIT else kind.get_top(), small.get_right() if not PORTRAIT
                    else small.get_bottom(), color=INK, stroke_width=4, buff=0.12)
        self.play(FadeIn(kind, shift=LEFT * 0.2), GrowArrow(arr), run_time=self.r(0.45))
        if not quick:
            c.until(self.at(c, "ገጠመ"))
        ring = Circle(radius=small.radius + 0.12, color=C_MATCH, stroke_width=6).move_to(small)
        ok = check_mark(C_MATCH, r=0.24).next_to(ring, LEFT, buff=0.1)
        self.sfx("sparkle", -10)
        self.play(Create(ring), FadeIn(ok, scale=0.5), Flash(small, color=C_MATCH, flash_radius=1.2, num_lines=14),
                  run_time=self.r(0.45))
        self.wait(max(1 / 30, c.left(0.9)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.beat_why_wrong(c, {
            "A": [am("ወሬ ብቻ · just talk", 22, color=INK)],
            "B": [am("ሀሳብ ብቻ · same story", 22, color=INK)],
            "D": [am("ሌላ ጥፋት · another wrong", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        """sorting card: same STORY bin vs same MEANING bin."""
        head = am("የፈተና ምክር · synonym", 34 if PORTRAIT else 38, color=C_ACC, weight=BOLD)
        bw, bh = (2.95, 2.2) if PORTRAIT else (4.6, 2.6)
        bins = VGroup()
        for t1, t2, col in (("ተመሳሳይ ታሪክ", "same story ✗", C_CTX), ("ተመሳሳይ ትርጉም", "same meaning ✓", C_MATCH)):
            box = RoundedRectangle(corner_radius=0.18, width=bw, height=bh, stroke_color=col, stroke_width=4,
                                   fill_color=C_PANEL, fill_opacity=1)
            lab = VGroup(am(t1, 26 if PORTRAIT else 30, color=col, weight=BOLD),
                         lat(t2, 20 if PORTRAIT else 22, color=col)).arrange(DOWN, buff=0.05)
            fit(lab, bw - 0.2)
            lab.next_to(box.get_top(), DOWN, buff=0.15)
            bins.add(VGroup(box, lab))
        bins.arrange(RIGHT, buff=0.3 if PORTRAIT else 0.8)
        rule = am("ዋናውን ትርጉም የሚጋራውን ምረጡ", 30 if PORTRAIT else 34, weight=BOLD)
        fit(rule, L["max_w"] - 0.2)
        g = VGroup(head, bins, rule).arrange(DOWN, buff=0.35).move_to([L["cx"], 0.6 if not PORTRAIT else 1.6, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(bins, scale=0.95), run_time=c.t(0.15))
        tw = 2.4 if PORTRAIT else 2.6
        ts, tb = tile("B", "Suspicion", tw), tile("C", "Burglary", tw)
        start = [L["cx"], (bins.get_bottom()[1] - 0.6) if not PORTRAIT else bins.get_top()[1] + 0.2, 0]
        for t_, bin_, col, mk in ((ts, bins[0], C_CTX, "ከአንድ ታሪክ"), (tb, bins[1], C_MATCH, "ዋናውን")):
            c.until(self.at(c, mk))
            t_.move_to(bin_[0].get_center() + DOWN * 0.3 + UP * 1.6).set_opacity(0)
            self.add(t_)
            self.sfx("whoosh", -12)
            self.play(t_.animate.move_to(bin_[0].get_center() + DOWN * 0.35).set_opacity(1), run_time=0.45,
                      rate_func=rate_functions.ease_out_back)
            self.play(t_.box.animate.set_stroke(col, width=4), Flash(t_, color=col, flash_radius=1.0), run_time=0.35)
        self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ TikTok test (all four, quick)
    def beat_tt_test(self, c):
        self.beat_bench(c, quick=True)
        for k, mk in (("B", None), ("A", "ጎሲፕ"), ("D", "ሂፖክራሲ")):
            if mk:
                c.until(self.at(c, mk))
            self.test_option(c, k, quick=True)
            self.reset_bench(k, 0.3)
        c.until(self.at(c, "በርግላሪ"))
        self.test_option(c, "C", quick=True)
        self.wait(max(1 / 30, c.left(0.9)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}
RECAP = ["THEFT = የሌላውን መውሰድ", "Burglary = የ THEFT አይነት", "same story ≠ same meaning"]


# =============================================================== YouTube 16:9
class YouTube(Q06):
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
        with self.cue("scene") as c:
            self.beat_scene(c)
        with self.cue("core") as c:
            self.clear(c.t(0.06))
            self.beat_core(c)
        with self.cue("test") as c:
            self.beat_bench(c)
        with self.cue("suspicion") as c:
            self.test_option(c, "B", m_show="ሰስፒሽን", m_test="ግን")
            self.wait(max(1 / 30, c.left(0.75)))
            self.reset_bench("B", min(0.4, max(0.1, c.left(0.9))))
        with self.cue("gossip") as c:
            self.test_option(c, "A", m_show="ጎሲፕ", m_test="ወሬ እንጂ")
            self.wait(max(1 / 30, c.left(0.75)))
            self.reset_bench("A", min(0.4, max(0.1, c.left(0.9))))
        with self.cue("hypocrisy") as c:
            self.test_option(c, "D", m_show="ሂፖክራሲ", m_test="ሌላ ጥፋት")
            self.wait(max(1 / 30, c.left(0.75)))
            self.reset_bench("D", min(0.4, max(0.1, c.left(0.9))))
        with self.cue("burglary") as c:
            self.test_option(c, "C", m_show="በርግላሪ", m_test="መውሰድም")
            self.wait(max(1 / 30, c.left(0.8)))
        with self.cue("fits") as c:
            self.beat_fits(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[1][2].set_color(INK)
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
            self.beat_next(c, 7, "HUMOROUS — ተመሳሳይ ቃል (synonym)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    SPD = 0.5

    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, quick=True)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), FadeIn(self.q_instr), run_time=c.t(0.15))
            c.until(self.at(c, "ለቴፍት"))
            self.play(FadeIn(self.q_word, scale=1.4), run_time=0.45)
            self.play(Indicate(self.q_word, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_core") as c:
            self.clear(0.25)
            self.beat_core(c, quick=True)
            self.wait(max(1 / 30, c.left(0.9)))
        with self.cue("tt_test") as c:
            self.beat_tt_test(c)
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
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
