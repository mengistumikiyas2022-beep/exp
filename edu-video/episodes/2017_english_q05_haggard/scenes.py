"""2017 E.C. English · Question 5 — "haggard" as used in ¶1: answer C ("a person with no home").

What the animation shows:
    * a FACE that wears down live (eyes droop, bags appear, mouth turns down, hair goes messy) while the
      dictionary card reads "looking exhausted, worn and unwell" (fuchsia = the dictionary sense).
    * the honest snag: none of the four options says "exhausted / worn" (each gets a grey ≠), so the stem's own
      words "as used in paragraph 1" send us to the context.
    * ¶1 (verbatim) with "haggard" boxed (yellow); the TOPIC "Homeless people" (sky); a magnifier sweeps the
      context clues "on the street", "asks you for a cigarette", "begs for “a little change”" (teal);
      the chain worn + begs + on the street = one of the Homeless people.
    * a SUBSTITUTION MACHINE: the ¶1 sentence with a slot where "haggard" was; each option tag drops into the slot
      and a live FIT meter (vs the ¶1 topic) reads the fit:
        A trustful (slate) 10 %: opposite tone, bounces off;
        B commits crime / D suspicious (orange) 30–35 %: they come from the last sentence "a danger to public
          safety" = the writer's OPINION about the group, not the word's meaning; bounce off;
        C no home (sky) 95 %: fits the paragraph's subject; arrow to the topic, ✓.
Colours: haggard yellow · dictionary sense fuchsia · ¶1 topic / homeless sky · context clues teal ·
opinion ("danger to public safety", B, D) orange · A slate.
Fit-meter numbers are chosen for the picture (ordinal only). On-screen passage text = verbatim ¶1 (passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_WORD = C_ACC        # the word "haggard"                         -> yellow
C_WORN = "#E879F9"    # dictionary sense: exhausted, worn, unwell  -> fuchsia
C_TOPIC = "#38BDF8"   # ¶1 topic: Homeless people / no home        -> sky
C_CLUE = "#2DD4BF"    # context clues (street, cigarette, begs)    -> teal
C_OPIN = "#FB923C"    # the writer's opinion: danger / B / D       -> orange
C_TRUST = "#94A3B8"   # A trustful                                  -> slate
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"haggard", C_WORD),
                    (r"looking exhausted, worn and unwell|exhausted, worn|exhausted|በችግር የደከመ፣ የተጎሳቆለ|የደከመ", C_WORN),
                    (r"Homeless people( are everywhere)?|homeless", C_TOPIC),
                    (r"asks you for a cigarette|begs for a little change|on the street|clues|context", C_CLUE),
                    (r"a danger to public safety|opinion", C_OPIN)]

P1 = ("Homeless people are everywhere-on the street, in public buildings, on the evening news and at the corner "
      "parking lot. You can hardly step out of your house these days without meeting some haggard character who "
      "asks you for a cigarette or begs for “a little change”. The homeless are not just constant symbols of "
      "wasted lives and social programs-they have become a danger to public safety.")
K_TOPIC = "Homeless people"
K_STREET = "on the street"
K_HAG = "haggard"
K_CIG = "asks you for a cigarette"
K_BEG = "begs for “a little change”."
K_DANGER = "a danger to public safety."
KEEP1 = (K_TOPIC, K_STREET, K_HAG, K_CIG, K_BEG, K_DANGER)

# (letter, tag text, colour, fit %)
TAGS = [("A", "trustful", C_TRUST, 10), ("B", "commits crime", C_OPIN, 30),
        ("C", "no home", C_TOPIC, 95), ("D", "suspicious", C_OPIN, 35)]


# ------------------------------------------------------------------ text helpers
def pwrap(text, width, size, keep=KEEP1, color=INK, line_buff=0.14, weight=NORMAL):
    """word wrap that never breaks inside the phrases in `keep` (so each can be highlighted as one piece)."""
    s = text
    for i, p in enumerate(keep):
        s = s.replace(p, f"\x01{i}\x02")
    toks = s.split()

    def restore(t):
        for i, p in enumerate(keep):
            t = t.replace(f"\x01{i}\x02", p)
        return t
    toks = [restore(t) for t in toks]
    lines, cur = [], ""
    for t in toks:
        trial = (cur + " " + t).strip()
        if cur and lat(trial, size, weight=weight).width > width:
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    out = VGroup()
    for ln in lines:
        m = lat(ln, size, color=color, weight=weight)
        m.src = ln
        out.add(m)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)


def seek(lines, phrase):
    for ln in lines:
        g = find_word(ln, phrase)
        if g is not None:
            return g
    return None


def marker(glyphs, color, opacity=0.36):
    r = Rectangle(width=glyphs.width + 0.12, height=max(glyphs.height, 0.2) + 0.12, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(glyphs)
    return r.set_z_index(-1)


def underline(glyphs, color, w=5):
    return Line(glyphs.get_corner(DL) + DOWN * 0.08, glyphs.get_corner(DR) + DOWN * 0.08, color=color, stroke_width=w)


def pill(text, color, size=22, maker=lat, fill=BG):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def tag_label(L_, text, color, size=22):
    lt = lat(L_, size + 4, color=BG, weight=BOLD)
    disc = Circle(radius=0.22 * size / 22, fill_color=color, fill_opacity=1, stroke_width=0)
    t = lat(text, size, color=color, weight=BOLD)
    row = VGroup(VGroup(disc, lt.move_to(disc)), t).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.12, width=row.width + 0.36, height=row.height + 0.22, stroke_color=color,
                           stroke_width=3, fill_color=BG, fill_opacity=1)
    g = VGroup(box, row.move_to(box))
    g.box = box
    return g.set_z_index(8)


# ------------------------------------------------------------------ the face that wears down
def face(w, s=1.0):
    """a simple face; w = 0 fresh … 1 haggard (drooping lids, bags, frown, messy hair, hollow cheeks, stubble)."""
    w = float(np.clip(w, 0, 1))
    head = Circle(radius=1.0, stroke_color=INK, stroke_width=5, fill_color="#1E293B", fill_opacity=1)
    hair = VGroup()
    for i, a in enumerate(np.linspace(55, 125, 7) * DEGREES):
        p = np.array([np.cos(a), np.sin(a), 0]) * 0.97
        off = (1 if i % 2 else -1) * w * 38 * DEGREES
        d = rotate_vector(np.array([np.cos(a), np.sin(a), 0]), off)
        hair.add(Line(p, p + d * (0.3 + 0.08 * w * (i % 3)), color=INK, stroke_width=5))
    parts = VGroup(hair, head)
    for ex in (-0.38, 0.38):
        h = 0.27 * (1 - 0.62 * w)
        eye = Ellipse(width=0.38, height=h, stroke_color=INK, stroke_width=3, fill_color=WHITE, fill_opacity=0.9)
        eye.move_to([ex, 0.18 - 0.03 * w, 0])
        pupil = Dot([ex, 0.18 - 0.04 * w, 0], radius=0.075 * (1 - 0.25 * w), color=BG)
        lid = Line([ex - 0.21, 0.18 - 0.03 * w + h / 2, 0], [ex + 0.21, 0.18 - 0.03 * w + h / 2, 0],
                   color=INK, stroke_width=4).set_stroke(opacity=w)
        bag1 = ArcBetweenPoints([ex - 0.19, 0.02, 0], [ex + 0.19, 0.02, 0], angle=0.9 * PI / 2)
        bag2 = ArcBetweenPoints([ex - 0.15, -0.07, 0], [ex + 0.15, -0.07, 0], angle=0.9 * PI / 2)
        for b in (bag1, bag2):
            b.set_stroke(C_WORN, 4, opacity=w)
        inner = 1 if ex < 0 else -1          # inner end of the brow (towards the nose) rises when tired/sad
        brow = Line([ex - 0.2 * inner, 0.44 - 0.04 * w, 0], [ex + 0.2 * inner, 0.44 + 0.1 * w, 0],
                    color=INK, stroke_width=5)
        parts.add(eye, pupil, lid, bag1, bag2, brow)
    cy = -0.5 - 0.22 * (1 - 2 * w)
    mouth = CubicBezier([-0.32, -0.5, 0], [-0.12, cy, 0], [0.12, cy, 0], [0.32, -0.5, 0])
    mouth.set_stroke(INK, 5)
    cheeks = VGroup(Line([-0.66, -0.12, 0], [-0.52, -0.42, 0]), Line([0.66, -0.12, 0], [0.52, -0.42, 0]))
    cheeks.set_stroke(C_WORN, 4, opacity=w)
    rng = np.random.default_rng(5)
    stub = VGroup(*[Dot([x, y, 0], radius=0.022, color=DIM) for x, y in
                    zip(rng.uniform(-0.5, 0.5, 26), rng.uniform(-0.88, -0.62, 26)) if x * x + (y + 0.05) ** 2 < 0.85])
    stub.set_opacity(0.9 * w)
    parts.add(mouth, cheeks, stub)
    return parts.scale(s)


def live_face(tracker, s, pos):
    return always_redraw(lambda: face(tracker.get_value(), s).move_to(pos))


def dict_card(width, size, short=False):
    book = VGroup(RoundedRectangle(corner_radius=0.05, width=0.62, height=0.8, stroke_color=C_WORN, stroke_width=3,
                                   fill_color=C_PAPER, fill_opacity=1))
    book.add(Line(book[0].get_corner(UL) + RIGHT * 0.12, book[0].get_corner(DL) + RIGHT * 0.12, color=C_WORN,
                  stroke_width=3))
    head = VGroup(lat("haggard", size + 10, color=C_WORD, weight=BOLD), lat("(adj.)", size - 4, color=DIM))
    head.arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    top = VGroup(book, head).arrange(RIGHT, buff=0.3)
    defn = lat("looking exhausted, worn and unwell", size, color=C_WORN, weight=BOLD)
    rows = [top, defn]
    if not short:
        rows += [lat("(from hunger, worry or hardship)", size - 6, color=DIM),
                 am("በችግር የደከመ፣ የተጎሳቆለ", size, color=C_WORN, weight=BOLD)]
    inner = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    if inner.width > width - 0.6:
        inner.scale_to_fit_width(width - 0.6)
    box = RoundedRectangle(corner_radius=0.18, width=width, height=inner.height + 0.5, stroke_color=C_WORN,
                           stroke_width=3, fill_color=C_PAPER, fill_opacity=1)
    g = VGroup(box, inner.move_to(box))
    g.head, g.defn = head, defn
    return g


def magnifier(color=C_CLUE, r=0.42):
    ring = Circle(radius=r, stroke_color=color, stroke_width=6, fill_color=color, fill_opacity=0.08)
    handle = Line(ring.point_at_angle(-PI / 4), ring.point_at_angle(-PI / 4) + np.array([0.38, -0.38, 0]),
                  color=color, stroke_width=9)
    return VGroup(ring, handle).set_z_index(10)


# ------------------------------------------------------------------ the substitution machine
if PORTRAIT:
    M = dict(topic=(L["cx"], 4.8, 0), card=(L["cx"], 3.25, 0), size=24, post=19, slot_w=2.9, mx=2.45, my=0.45,
             mh=2.1, tray=(-0.9, 0.55, 0), side=(L["cx"], -1.55, 0), tsize=20)
else:
    M = dict(topic=(0.0, 3.15, 0), card=(0.3, 1.75, 0), size=30, post=24, slot_w=3.3, mx=6.05, my=-0.75,
             mh=2.3, tray=(-0.55, -0.3, 0), side=(-0.5, -1.75, 0), tsize=22)


class Machine:
    """¶1 sentence with a slot where 'haggard' was; option tags drop in; a live FIT meter vs the ¶1 topic."""

    def __init__(self, scene):
        self.s = scene
        sz = M["size"]
        self.topic = VGroup(lat("¶1 topic:", sz - 6, color=DIM, weight=BOLD),
                            pill("Homeless people", C_TOPIC, sz - 6)).arrange(RIGHT, buff=0.2).move_to(M["topic"])
        pre = lat("“… without meeting some", sz, weight=BOLD)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=M["slot_w"], height=0.72, stroke_color=C_WORD,
                                               stroke_width=3.5), num_dashes=36)
        ghost = lat("haggard", sz, color=C_WORD, weight=BOLD).move_to(slot)
        self.slot, self.ghost = slot, ghost
        post1 = lat("character", sz, weight=BOLD)
        if PORTRAIT:
            post2 = pwrap("who asks you for a cigarette or begs for “a little change”.”", 5.7, M["post"], keep=(),
                          color=DIM, weight=BOLD, line_buff=0.1)
            row1 = VGroup(VGroup(slot, ghost), post1).arrange(RIGHT, buff=0.2)
            sent = VGroup(pre, row1, post2).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        else:
            post2 = lat("who asks you for a cigarette or begs for “a little change”.”", M["post"], color=DIM, weight=BOLD)
            row1 = VGroup(pre, VGroup(slot, ghost), post1).arrange(RIGHT, buff=0.2)
            sent = VGroup(row1, post2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        box = RoundedRectangle(corner_radius=0.18, width=sent.width + 0.6, height=sent.height + 0.5, stroke_color=DIM,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        self.card = VGroup(box, sent.move_to(box)).move_to(M["card"])
        # tags
        tags = VGroup(*[tag_label(l_, t, col, M["tsize"]) for l_, t, col, _ in TAGS])
        if PORTRAIT:   # anchor to the real card height (the wrapped quote makes it taller than planned)
            tags.arrange_in_grid(2, 2, buff=(0.2, 0.3))
            tags.next_to(self.card, DOWN, buff=0.6).set_x(M["tray"][0])
            M["my"] = tags.get_y() - 0.35
            M["side"] = (L["cx"], tags.get_bottom()[1] - 1.45, 0)
        else:
            tags.arrange(RIGHT, buff=0.3).move_to(M["tray"])
        self.tags = {t[0]: g for t, g in zip(TAGS, tags)}
        self.tray = tags
        self.home = {k: g.get_center().copy() for k, g in self.tags.items()}
        # fit meter
        mx, my, mh = M["mx"], M["my"], M["mh"]
        self.fit = ValueTracker(0.0)
        self.fcol = C_TOPIC
        bg = RoundedRectangle(corner_radius=0.1, width=0.55, height=mh, stroke_color=DIM, stroke_width=2.5,
                              fill_color=C_PAPER, fill_opacity=1).move_to([mx, my, 0])
        fill = always_redraw(lambda: Rectangle(width=0.47, height=max(0.01, (mh - 0.08) * self.fit.get_value() / 100),
                                               stroke_width=0, fill_color=self.fcol, fill_opacity=0.9)
                             .align_to(bg, DOWN).shift(UP * 0.04).set_x(mx))
        lab = lat("fit", 22 if PORTRAIT else 24, color=INK, weight=BOLD).next_to(bg, UP, buff=0.15)
        num = scene.readout("", self.fit, "%", decimals=0, color=INK, size=28 if PORTRAIT else 32).next_to(bg, DOWN, buff=0.14)
        self.meter = VGroup(bg, fill, lab, num)
        self.meter_bg = bg

    def build(self, rt=1.2):
        s = self.s
        s.sfx("whoosh", -10)
        s.play(FadeIn(self.topic, shift=DOWN * 0.2), FadeIn(self.card, shift=DOWN * 0.2), FadeIn(self.meter),
               run_time=rt * 0.5)
        s.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in self.tray], lag_ratio=0.15), run_time=rt * 0.5)

    def drop_in(self, k, val):
        """tag k flies into the slot, the ghost word fades, the fit meter fills to val (in the tag's colour)."""
        s, tag = self.s, self.tags[k]
        self.scale = min(1.0, (self.slot.width - 0.12) / tag.width, 0.64 / tag.height)
        self.fcol = [c for l_, _, c, _ in TAGS if l_ == k][0]
        s.play(tag.animate.scale(self.scale).move_to(self.slot), self.ghost.animate.set_opacity(0), run_time=0.45)
        s.sfx("tick", -12)
        s.play(self.fit.animate.set_value(val), run_time=0.55)

    def bounce(self, k):
        """✗ on the tag, it returns to its tray place dimmed, meter back to 0."""
        s, tag = self.s, self.tags[k]
        s.sfx("wrong", -12)
        x = x_mark(r=0.18).move_to(tag.get_right() + LEFT * 0.05).set_z_index(12)
        s.play(Wiggle(tag, scale_value=1.05, rotation_angle=0.05 * TAU), FadeIn(x, scale=0.4), run_time=0.4)
        hx = self.home[k] + RIGHT * (tag.width / self.scale / 2 - 0.1)
        s.play(tag.animate.scale(1 / self.scale).move_to(self.home[k]).set_opacity(0.4), x.animate.move_to(hx),
               self.fit.animate.set_value(0), self.ghost.animate.set_opacity(1), run_time=0.45)
        return x

    def fits(self, k):
        s, tag = self.s, self.tags[k]
        s.sfx("ding", -8)
        s.play(Flash(tag, color=C_TOPIC, line_length=0.3, num_lines=14, flash_radius=1.2),
               self.slot.animate.set_stroke(C_TOPIC), self.meter_bg.animate.set_stroke(C_TOPIC, width=4), run_time=0.5)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: a worn face — suspicious, or no home?
    def beat_hook(self, c):
        word = VGroup(lat("haggard", 84 if not PORTRAIT else 76, color=C_WORD, weight=BOLD),
                      lat("= ?", 64 if not PORTRAIT else 56, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.3)
        src = pill("¶1", C_TOPIC, 22)
        if PORTRAIT:
            word.scale_to_fit_width(min(word.width, 5.8))
            word.move_to([L["cx"], 4.4, 0])
            fpos, fs = np.array([L["cx"], 1.8, 0]), 1.35
        else:
            word.move_to([0, 2.55, 0])
            fpos, fs = np.array([0, -0.15, 0]), 1.45
        if PORTRAIT:
            src.next_to(word, UP, buff=0.2)
        else:
            src.next_to(word, LEFT, buff=0.3)
        wt = ValueTracker(0.0)
        fc = live_face(wt, fs, fpos)
        self.sfx("whoosh", -8)
        self.add(wt)
        self.play(FadeIn(word, shift=DOWN * 0.3), FadeIn(src), FadeIn(fc, scale=0.8), run_time=0.45)
        self.play(wt.animate.set_value(0.85), run_time=1.1)
        chips = []
        for txt in ("suspicious?", "no home?"):
            chips.append(pill(txt, INK, 34 if not PORTRAIT else 28))
        if PORTRAIT:
            chips[0].move_to([L["cx"] - 1.6, -0.6, 0])
            chips[1].move_to([L["cx"] + 1.6, -0.6, 0])
            for ch in chips:
                if ch.width > 3.0:
                    ch.scale_to_fit_width(3.0)
        else:
            chips[0].move_to([-4.5, -0.15, 0])
            chips[1].move_to([4.5, -0.15, 0])
        fr = 1.0 * fs
        if PORTRAIT:
            starts = [fpos + np.array([-0.6, -0.85, 0]) * fr, fpos + np.array([0.6, -0.85, 0]) * fr]
            ends = [ch.get_top() for ch in chips]
        else:
            starts = [fpos + LEFT * 1.05 * fr, fpos + RIGHT * 1.05 * fr]
            ends = [chips[0].get_right(), chips[1].get_left()]
        arrows = VGroup(*[Arrow(a, b, buff=0.12, color=DIM, stroke_width=4) for a, b in zip(starts, ends)])
        c.until(self.at(c, "አጠራጣሪ"))
        self.sfx("pop", -10)
        self.play(GrowArrow(arrows[0]), FadeIn(chips[0], shift=LEFT * 0.3, scale=0.7), run_time=0.4)
        c.until(self.at(c, "ቤት"))
        self.sfx("pop", -10)
        self.play(GrowArrow(arrows[1]), FadeIn(chips[1], shift=RIGHT * 0.3, scale=0.7), run_time=0.4)
        self.sfx("boing", -10)
        self.play(Wiggle(word[1]), run_time=max(1 / 30, c.left(0.7)))
        self.hook_grp = Group(word, src, fc, wt, *chips, arrows)

    def end_hook(self, rt):
        for mob in self.hook_grp.get_family():
            mob.clear_updaters()
        self.play(FadeOut(self.hook_grp, shift=UP * 0.4), run_time=rt)
        self.remove(*self.hook_grp)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_WORD)
        self.used_g = VGroup()
        for ln in self.q_stem:
            for ph in ("as used in paragraph 1", "paragraph 1"):
                g = find_word(ln, ph)
                if g is not None:
                    self.used_g.add(g)
                    break

    def beat_opts(self, c, marks, start):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: the last sentence pulls to B / D
    def beat_trap(self, c):
        self.qcard.save_state()
        A, B, C_, D = self.opts
        self.play(self.qcard.animate.scale(0.55).move_to([-3.45, 0.3, 0]), run_time=0.5)
        self.play(B[0].animate.set_stroke(C_OPIN, width=5), D[0].animate.set_stroke(C_OPIN, width=5),
                  A.animate.set_opacity(0.35), C_.animate.set_opacity(0.35), run_time=0.4)
        q = VGroup(pill("¶1 · last sentence", C_OPIN, 20),
                   pwrap("“… they have become a danger to public safety.”", 5.6, 28, keep=(K_DANGER,), weight=BOLD))
        q.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        g = seek(q[1], K_DANGER)
        if g is not None:
            g.set_color(C_OPIN)
        box = RoundedRectangle(corner_radius=0.16, width=q.width + 0.5, height=q.height + 0.4, stroke_color=C_OPIN,
                               stroke_width=3, fill_color=C_PAPER, fill_opacity=1)
        quote = VGroup(box, q.move_to(box)).move_to([3.5, 1.7, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(quote, shift=LEFT * 0.3), run_time=0.45)
        c.until(self.at(c, "አንቀጹ"))
        arrs = VGroup(*[CurvedArrow(quote.get_left() + DOWN * 0.2, r[0].get_right() + RIGHT * 0.05,
                                    angle=a, color=C_OPIN, stroke_width=4) for r, a in ((B, 0.5), (D, 0.7))])
        lbl = VGroup(lat("crime?", 26, color=C_OPIN, weight=BOLD), lat("suspicious?", 26, color=C_OPIN, weight=BOLD))
        lbl.arrange(RIGHT, buff=0.4).next_to(quote, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(Create(arrs), FadeIn(lbl, shift=UP * 0.2), run_time=0.7)
        c.until(self.at(c, "ግን"))
        ask = VGroup(am("የቃሉ ትርጉም", 34, color=C_WORD, weight=BOLD), lat("?", 80, color=C_WORD, weight=BOLD))
        ask.arrange(RIGHT, buff=0.25).move_to([3.5, -1.45, 0])
        hl = [g for g in self.q_hl]
        self.sfx("boing", -10)
        self.play(FadeIn(ask, scale=0.6), *[Indicate(g, color=C_WORD, scale_factor=1.3) for g in hl],
                  run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.play(Wiggle(ask[1]), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ dictionary sense: the face wears down
    def beat_dict(self, c):
        self.clear(c.t(0.04))
        card = dict_card(6.6, 30).move_to([-3.1, 1.25, 0])
        self.wt = ValueTracker(0.0)
        self.fpos = np.array([3.9, 1.25, 0])
        fc = live_face(self.wt, 1.1, self.fpos)
        self.add(self.wt)
        self.sfx("whoosh", -10)
        self.play(FadeIn(card[0]), FadeIn(card[1][0], shift=RIGHT * 0.2), FadeIn(fc, scale=0.8), run_time=0.6)
        c.until(self.at(c, "ሃገርድ"))
        self.play(Indicate(card.head[0], color=C_WORD, scale_factor=1.15), run_time=0.45)
        c.until(self.at(c, "በችግር"))
        self.play(FadeIn(card[1][1], shift=RIGHT * 0.2), FadeIn(card[1][2]), run_time=0.45)
        fx = self.fpos[0] + 1.35
        labs = []
        for t_, y in (("exhausted", 0.4), ("worn", 0.0), ("unwell", -0.5)):
            lb = lat(t_, 22, color=C_WORN, weight=BOLD)
            lb.move_to([fx + lb.width / 2, self.fpos[1] + y * 1.1, 0])
            labs.append(lb)
        self.play(self.wt.animate.set_value(0.5), FadeIn(labs[0], shift=LEFT * 0.2), run_time=0.7)
        c.until(self.at(c, "የተጎሳቆለ"))
        self.sfx("pop", -12)
        self.play(self.wt.animate.set_value(1.0), FadeIn(labs[1], shift=LEFT * 0.2), FadeIn(labs[2], shift=LEFT * 0.2),
                  FadeIn(card[1][3], shift=UP * 0.2), run_time=0.8)
        self.play(Indicate(card.defn, color=C_WORN, scale_factor=1.05), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.dcard, self.dlabs, self.dface = card, VGroup(*labs), fc

    # ------------------------------------------------------------------ none of the options says "worn"
    def beat_nomatch(self, c):
        card = self.dcard
        tags = VGroup(*[tag_label(l_, t, DIM, 22) for l_, t, _, _ in TAGS]).arrange(RIGHT, buff=0.35)
        tags.move_to([0, -0.8, 0])
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in tags], lag_ratio=0.15), run_time=0.8)
        c.until(self.at(c, "ይህን") - 0.6)
        src = np.array([card.defn.get_x(), card[0].get_bottom()[1], 0])
        lines = VGroup(*[DashedLine(src, t.get_top(), color=C_WORN, stroke_width=2.5, dash_length=0.08) for t in tags])
        nes = VGroup(*[MathTex(r"\neq", font_size=46, color=INK).move_to(src + 0.6 * (t.get_top() - src))
                       .set_z_index(9) for t in tags])
        for n in nes:
            n.add_to_back(Circle(radius=0.24, fill_color=BG, fill_opacity=1, stroke_color=DIM, stroke_width=2).move_to(n))
        self.play(Create(lines), run_time=0.6)
        self.sfx("wrong", -14)
        self.play(LaggedStart(*[FadeIn(n, scale=0.5) for n in nes], lag_ratio=0.2), run_time=0.8)
        res = am("4 / 4 ≠ 'exhausted, worn'", 28, color=DIM, weight=BOLD).next_to(tags, DOWN, buff=0.25)
        self.play(FadeIn(res), run_time=0.35)
        c.until(self.at(c, "ስለዚህ"))
        used = pill("as used in paragraph 1", C_WORD, 28)
        arr = Arrow(LEFT, RIGHT, color=C_CLUE, stroke_width=6).scale(0.6)
        ctx = pill("context → ¶1", C_CLUE, 30)
        row = VGroup(used, arr, ctx).arrange(RIGHT, buff=0.3).move_to([0, -2.25, 0])
        self.play(FadeOut(res), FadeIn(used, shift=UP * 0.2), run_time=0.4)
        self.sfx("pop", -10)
        self.play(GrowArrow(arr), FadeIn(ctx, shift=RIGHT * 0.3), run_time=0.45)
        self.play(Indicate(ctx, color=C_CLUE, scale_factor=1.1), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ ¶1: the topic
    def p1_panel(self, width, size, top_y, x=0.0):
        tg = self.badge("¶1", color=C_TOPIC, size=18)
        lines = pwrap(P1, width - 0.6, size, line_buff=0.18)
        inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        box = RoundedRectangle(corner_radius=0.18, width=width, height=inner.height + 0.45, stroke_color=C_TOPIC,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        panel = VGroup(box, inner).move_to([x, 0, 0]).align_to(UP * top_y, UP)
        panel.lines = lines
        return panel

    def beat_para(self, c):
        self.clear(c.t(0.05))
        panel = self.p1_panel(13.2, 27, 3.55)
        self.sfx("whoosh", -10)
        self.play(FadeIn(panel, shift=UP * 0.3), run_time=0.5)
        self.panel1 = panel
        gh = seek(panel.lines, K_HAG)
        hbox = SurroundingRectangle(gh, color=C_WORD, buff=0.07, corner_radius=0.06, stroke_width=4)
        self.play(gh.animate.set_color(C_WORD), Create(hbox), run_time=0.45)
        self.hbox, self.gh = hbox, gh
        c.until(self.at(c, "ርዕሱ"))
        gt = seek(panel.lines, K_TOPIC)
        mt = marker(gt, C_TOPIC, 0.4)
        tpill = pill("TOPIC", C_TOPIC, 18).next_to(mt, UP, buff=0.08).align_to(mt, LEFT)
        self.sfx("pop", -10)
        self.play(GrowFromEdge(mt, LEFT), gt.animate.set_color(C_TOPIC), FadeIn(tpill, shift=DOWN * 0.15), run_time=0.5)
        big = VGroup(am("ርዕሱ፦", 36, color=DIM, weight=BOLD), am("ቤት አልባ ሰዎች", 44, color=C_TOPIC, weight=BOLD),
                     lat("(Homeless people)", 30, color=C_TOPIC, weight=BOLD)).arrange(RIGHT, buff=0.3)
        big.move_to([0, panel.get_bottom()[1] - 0.65, 0])
        self.play(TransformFromCopy(gt, big[2]), FadeIn(big[:2]), run_time=0.6)
        c.until(self.at(c, "በየመንገዱ"))
        gs = seek(panel.lines, K_STREET)
        ms = marker(gs, C_TOPIC, 0.22)
        self.play(GrowFromEdge(ms, LEFT), Indicate(big[1], color=C_TOPIC, scale_factor=1.08),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.topic_bits = VGroup(mt, tpill, ms)
        self.big_topic = big
        self.gt = gt

    # ------------------------------------------------------------------ the detective sweep: context clues
    def beat_clues(self, c):
        panel = self.panel1
        self.play(FadeOut(self.big_topic, shift=DOWN * 0.2), run_time=0.3)
        self.remove(self.big_topic)
        mag = magnifier().move_to(self.gh.get_center() + LEFT * 1.0)
        self.play(FadeIn(mag, scale=0.6), run_time=0.3)
        self.play(mag.animate.move_to(self.gh), run_time=0.45)
        clues = []
        for k, mk, lbl in ((K_CIG, "ሲጋራ", "asks for a cigarette"), (K_BEG, "ሳንቲም", "begs for change"),
                           (K_STREET, "በመንገድ", "on the street")):
            c.until(self.at(c, mk) - 0.3)
            g = seek(panel.lines, k)
            self.play(mag.animate.move_to(g.get_center()), run_time=0.4)
            ul = underline(g, C_CLUE)
            self.sfx("pop", -12)
            self.play(Create(ul), g.animate.set_color(C_CLUE), run_time=0.35)
            clues.append((g, ul, lbl))
        chips = VGroup(*[pill(lbl, C_CLUE, 24) for _, _, lbl in clues]).arrange(RIGHT, buff=0.4).move_to([0, panel.get_bottom()[1] - 0.6, 0])
        self.play(FadeOut(mag), LaggedStart(*[TransformFromCopy(g, ch) for (g, _, _), ch in zip(clues, chips)],
                                            lag_ratio=0.2), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.clue_chips = chips
        self.clue_uls = VGroup(*[u for _, u, _ in clues])

    # ------------------------------------------------------------------ worn + begs + street = one of the homeless
    def beat_link(self, c):
        chips = self.clue_chips
        mini = face(1.0, 0.42)
        worn = VGroup(mini, lat("worn", 24, color=C_WORN, weight=BOLD)).arrange(RIGHT, buff=0.15)
        plus = [lat("+", 40, color=INK, weight=BOLD) for _ in range(2)]
        c1 = pill("begs", C_CLUE, 24)
        c2 = pill("on the street", C_CLUE, 24)
        arr = Arrow(LEFT, RIGHT, color=INK, stroke_width=6).scale(0.55)
        res = pill("one of the Homeless people", C_TOPIC, 26)
        chain = VGroup(worn, plus[0], c1, plus[1], c2, arr, res).arrange(RIGHT, buff=0.22)
        if chain.width > 13.0:
            chain.scale_to_fit_width(13.0)
        chain.move_to([0, min(-1.2, self.panel1.get_bottom()[1] - 0.75), 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(worn, shift=UP * 0.2), Transform(chips[0], c1), FadeIn(plus[0]), FadeOut(chips[1]),
                  Transform(chips[2], c2), FadeIn(plus[1]), run_time=0.7)
        self.remove(chips[1])
        hb = self.hbox
        down = CurvedArrow(hb.get_bottom() + DOWN * 0.05, worn.get_top() + UP * 0.05, angle=0.4, color=C_WORD,
                           stroke_width=4)
        self.play(Create(down), run_time=0.45)
        c.until(self.at(c, "አንቀጹ"))
        self.play(GrowArrow(arr), run_time=0.35)
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=RIGHT * 0.3), Indicate(self.gt, color=C_TOPIC, scale_factor=1.2), run_time=0.6)
        up = CurvedArrow(res.get_top() + UP * 0.05, self.gt.get_bottom() + DOWN * 0.12, angle=0.5, color=C_TOPIC,
                         stroke_width=4)
        self.play(Create(up), Flash(res, color=C_TOPIC, line_length=0.25, num_lines=12, flash_radius=2.0),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ the substitution machine
    def beat_testA(self, c):
        self.clear(c.t(0.04))
        m = Machine(self)
        self.mach = m
        m.build(1.3)
        c.until(self.at(c, "ኤ፣"))
        m.drop_in("A", TAGS[0][3])
        c.until(self.at(c, "ይህ፣"))
        note = VGroup(face(1.0, 0.36), lat("begging, worn", 24, color=C_WORN, weight=BOLD),
                      MathTex(r"\neq", font_size=48, color=INK), lat("trustful", 24, color=C_TRUST, weight=BOLD))
        note.arrange(RIGHT, buff=0.2)
        lab = am("ተቃራኒ ቃና (opposite tone)", 26, color=C_TRUST, weight=BOLD)
        side = VGroup(note, lab).arrange(RIGHT, buff=0.45).move_to(M["side"])
        self.play(FadeIn(side, shift=UP * 0.2), run_time=0.45)
        self.xs = VGroup(m.bounce("A"))
        self.side = side

    def beat_testBD(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("B", TAGS[1][3])
        c.until(self.at(c, "አደጋ"))
        q = VGroup(lat("“… a danger to public safety.”", 24, color=C_OPIN, weight=BOLD),
                   am("= የጸሐፊው አስተያየት (OPINION about the group)", 24, color=INK, weight=BOLD))
        q.arrange(RIGHT, buff=0.3)
        if q.width > 12.0:
            q.scale_to_fit_width(12.0)
        box = RoundedRectangle(corner_radius=0.14, width=q.width + 0.4, height=q.height + 0.3, stroke_color=C_OPIN,
                               stroke_width=3, fill_color=C_PAPER, fill_opacity=1)
        opin = VGroup(box, q.move_to(box)).move_to(M["side"])
        self.sfx("pop", -12)
        self.play(FadeIn(box), FadeIn(q[0], shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ይህ የጸሐፊው"))
        self.play(FadeIn(q[1], shift=LEFT * 0.2), run_time=0.4)
        self.xs.add(m.bounce("B"))
        m.drop_in("D", TAGS[3][3])
        c.until(self.at(c, "የቃሉ"))
        stamp = VGroup(lat("opinion", 30, color=C_OPIN, weight=BOLD), MathTex(r"\neq", font_size=54, color=INK),
                       lat("meaning", 30, color=C_WORD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        plate = RoundedRectangle(corner_radius=0.12, width=stamp.width + 0.4, height=stamp.height + 0.3,
                                 stroke_color=C_BAD, stroke_width=4, fill_color=BG, fill_opacity=0.95)
        st = VGroup(plate, stamp.move_to(plate)).rotate(-6 * DEGREES).set_z_index(14)
        st.move_to(m.card.get_corner(DR) + LEFT * 1.6 + DOWN * 0.05)
        self.sfx("thud", -10)
        self.play(FadeIn(st, scale=1.5), run_time=0.35)
        self.xs.add(m.bounce("D"))
        self.side = VGroup(opin, st)

    def beat_testC(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("C", TAGS[2][3])
        m.fits("C")
        c.until(self.at(c, "ከአንቀጹ"))
        tp = m.topic[1]
        up = Arrow(m.tags["C"].get_top(), tp.get_bottom(), buff=0.1, color=C_TOPIC, stroke_width=6)
        if not PORTRAIT:
            up = CurvedArrow(m.slot.get_top() + UP * 0.05, tp.get_left() + LEFT * 0.08, angle=-0.6, color=C_TOPIC,
                             stroke_width=5)
        ok = check_mark(r=0.24).next_to(m.slot, UP, buff=0.05).shift(RIGHT * (m.slot.width / 2 - 0.1)).set_z_index(15)
        self.sfx("sparkle", -10)
        self.play(Create(up), FadeIn(ok, scale=0.4), Indicate(tp, color=C_TOPIC, scale_factor=1.12), run_time=0.6)
        self.play(Indicate(m.meter[3], color=C_TOPIC, scale_factor=1.25), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ exam rule
    def beat_rule(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        q = pill("as used in ¶X", C_WORD, 32)
        arr = Arrow(LEFT, RIGHT, color=C_ACC, stroke_width=6).scale(0.55)
        ask = am("ምርጫውን በቃሉ ቦታ አስገቡ", 34, weight=BOLD, color=INK)
        row1 = VGroup(q, arr, ask).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            arr = Arrow(UP, DOWN, color=C_ACC, stroke_width=6).scale(0.4)
            row1 = VGroup(q, arr, ask).arrange(DOWN, buff=0.2)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.1, width=2.2, height=0.6, stroke_color=C_WORD,
                                               stroke_width=3), num_dashes=24)
        tg = tag_label("?", "option", C_TOPIC, 18)
        tg.scale_to_fit_width(1.9).move_to(slot)
        mini = VGroup(lat("… some", 24, color=DIM, weight=BOLD), VGroup(slot, tg), lat("character …", 24, color=DIM, weight=BOLD))
        mini.arrange(RIGHT, buff=0.15)
        fitq = am("¶ ርዕስ ጋር ይገጥማል?", 34, weight=BOLD, color=C_TOPIC)
        row2 = VGroup(mini, MathTex(r"\Rightarrow", font_size=48), fitq).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            row2 = VGroup(mini, fitq).arrange(DOWN, buff=0.2)
        items = [head, row1] if short else [head, row1, row2]
        content = VGroup(*items).arrange(DOWN, buff=0.5)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        if not short:
            c.until(self.at(c, "ምርጫውን"))
        self.play(FadeIn(q, scale=0.8), run_time=0.35)
        self.play(GrowArrow(arr), FadeIn(ask, shift=RIGHT * 0.2), run_time=0.5)
        self.play(Indicate(ask, color=C_ACC, scale_factor=1.05), run_time=0.45)
        if not short:
            c.until(self.at(c, "ከአንቀጹ"))
            self.play(FadeIn(row2, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.5))))
            self.play(Indicate(fitq, color=C_TOPIC, scale_factor=1.06), run_time=max(1 / 30, min(0.5, c.left(0.6))))

    # ------------------------------------------------------------------ TikTok: dictionary + context in one go
    def beat_tt_ctx(self, c):
        card = dict_card(6.3, 24, short=True).move_to([L["cx"], 4.5, 0])
        wt = ValueTracker(0.0)
        fpos = np.array([L["cx"] - 1.2, 2.05, 0])
        fc = live_face(wt, 1.0, fpos)
        self.add(wt)
        self.sfx("whoosh", -10)
        self.play(FadeIn(card, shift=DOWN * 0.2), FadeIn(fc, scale=0.8), run_time=0.5)
        c.until(self.at(c, "የደከመ"))
        labs = VGroup(*[lat(t_, 22, color=C_WORN, weight=BOLD) for t_ in ("exhausted", "worn", "unwell")])
        labs.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([fpos[0] + 2.4, fpos[1], 0])
        self.play(wt.animate.set_value(1.0), LaggedStart(*[FadeIn(l_, shift=LEFT * 0.2) for l_ in labs], lag_ratio=0.3),
                  run_time=1.0)
        c.until(self.at(c, "አንቀጹ"))
        p = pwrap("Homeless people are everywhere-on the street …", 6.0, 22, keep=(K_TOPIC, K_STREET), weight=BOLD)
        for k in (K_TOPIC, K_STREET):
            g = seek(p, k)
            if g is not None:
                g.set_color(C_TOPIC)
        box = RoundedRectangle(corner_radius=0.14, width=p.width + 0.9, height=p.height + 0.35, stroke_color=C_TOPIC,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        tg = self.badge("¶1", color=C_TOPIC, size=16)
        chip1 = VGroup(box, p.move_to(box).shift(RIGHT * 0.25))
        tg.move_to(box.get_left() + RIGHT * 0.3)
        chip1.add(tg)
        chip1.move_to([L["cx"], 0.15, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ሰውየውም"))
        q = lat("“… begs for “a little change”.”", 24, color=C_CLUE, weight=BOLD)
        box2 = RoundedRectangle(corner_radius=0.14, width=q.width + 0.5, height=q.height + 0.35, stroke_color=C_CLUE,
                                stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        chip2 = VGroup(box2, q.move_to(box2)).move_to([L["cx"], -1.25, 0])
        self.play(FadeIn(chip2, shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(chip1, color=C_TOPIC, scale_factor=1.04), run_time=max(1 / 30, min(0.5, c.left(0.6))))

    def beat_tt_test(self, c):
        m = Machine(self)
        self.mach = m
        m.build(0.9)
        c.until(self.at(c, "እምነት") + 0.6)
        m.drop_in("A", TAGS[0][3])
        m.bounce("A")
        c.until(self.at(c, "ወንጀልና"))
        m.drop_in("B", TAGS[1][3])
        op = pill("opinion only", C_OPIN, 22).move_to(M["side"])
        self.play(FadeIn(op, scale=0.6), run_time=0.3)
        m.bounce("B")
        m.drop_in("D", TAGS[3][3])
        m.bounce("D")
        c.until(self.at(c, "ቤት የሌለው"))
        self.drop(op, rt=0.2)
        m.drop_in("C", TAGS[2][3])
        m.fits("C")
        up = Arrow(m.slot.get_top(), m.topic[1].get_bottom(), buff=0.08, color=C_TOPIC, stroke_width=5)
        self.play(GrowArrow(up), Indicate(m.topic[1], color=C_TOPIC, scale_factor=1.12),
                  run_time=max(1 / 30, min(0.5, c.left(0.6))))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": False, "C": True, "D": False}
WHY = {"A": "ተቃራኒ ቃና (opposite tone)",
       "B": "opinion እንጂ meaning አይደለም",
       "D": "ይህም opinion ነው"}
HL = ("haggard",)


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=HL)
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.play(Indicate(self.q_hl, color=C_WORD, scale_factor=1.2), run_time=c.left(0.6))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("dict") as c:
            self.beat_dict(c)
        with self.cue("nomatch") as c:
            self.beat_nomatch(c)
        with self.cue("para") as c:
            self.beat_para(c)
        with self.cue("clues") as c:
            self.beat_clues(c)
        with self.cue("link") as c:
            self.beat_link(c)
        with self.cue("testA") as c:
            self.beat_testA(c)
        with self.cue("testBD") as c:
            self.beat_testBD(c)
        with self.cue("testC") as c:
            self.beat_testC(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["haggard = የደከመ፣ የተጎሳቆለ",
                                "¶1 ላይ = homeless (no home)",
                                "opinion ≠ meaning"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "ጥያቄ 6 · 'content' (¶6) ተመሳሳይ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=HL)
        self.color_stem()
        with self.cue("tt_q") as c:
            self.end_hook(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_WORD, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_ctx") as c:
            self.clear(0.3)
            self.beat_tt_ctx(c)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c, short=True)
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
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
