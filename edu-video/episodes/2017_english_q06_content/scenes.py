"""2017 E.C. English · Question 6 — "content" as used in ¶6: answer A ("satisfied").

What the animation shows:
    * the word splits in two: a STRESS DOT hops between the syllables. CON·tent (noun, sky) = what is inside: a box
      opens and its contents rise out. con·TENT (adjective, fuchsia) = happy enough: a face relaxes live (eyes ease
      shut, smile, blush).
    * the trap: CONtent / CONfident share the sound "CON" (orange) — sound ≠ meaning.
    * ¶6 (verbatim excerpt) with "content" boxed (yellow): it sits in the slot "are ___ to remain", the same slot as
      "are happy to", "are ready to" → an adjective → con·TENT. Context clues (teal) "they choose the streets",
      "enjoy the freedom", "consider begging a minor inconvenience" each make the live face a little more content.
    * a SUBSTITUTION MACHINE: "… these homeless are [slot] to remain as they are." with a live FIT meter against the
      ¶6 clues: D confident 20 % (a "sure of myself" face ≠ happy to stay), B outrageous 5 % (the reader's reaction),
      C naked 0 % (nonsense), A satisfied 95 % (✓, arrow to the clues).
Colours: content yellow · noun sense sky · adjective sense / satisfied fuchsia · clues teal · sound trap / confident
orange · outrageous rose · naked slate. Fit-meter numbers are chosen for the picture (ordinal only).
On-screen passage text = verbatim ¶6 excerpt (passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_WORD = C_ACC        # the word "content"                          -> yellow
C_NOUN = "#38BDF8"    # CON·tent (noun): what is inside             -> sky
C_ADJ = "#E879F9"     # con·TENT (adjective): happy enough          -> fuchsia
C_CLUE = "#2DD4BF"    # context clues (streets, freedom, begging)   -> teal
C_SOUND = "#FB923C"   # the sound trap "CON-" / D confident          -> orange
C_OUT = "#FB7185"     # B outrageous                                 -> rose
C_NAKED = "#94A3B8"   # C naked                                      -> slate
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"'content'|content", C_WORD),
                    (r"CON·tent|ይዘት", C_NOUN),
                    (r"con·TENT|የረካ", C_ADJ),
                    (r"clues|context", C_CLUE),
                    (r"sound|በድምጽ", C_SOUND)]

P6 = ("… Whether because of mental illness, alcoholism, poor education, drug addiction, or simply laziness, these "
      "homeless are content to remain as they are. In many cases they choose the streets. They enjoy the freedom "
      "and consider begging a minor inconvenience. …")
K_STEM = "are content to remain"
K_STREETS = "they choose the streets."
K_FREE = "enjoy the freedom"
K_BEG = "consider begging a minor inconvenience."
KEEP6 = (K_STEM, K_STREETS, K_FREE, K_BEG)

# (letter, tag text, colour, fit %)
TAGS = [("A", "satisfied", C_ADJ, 95), ("B", "outrageous", C_OUT, 5),
        ("C", "naked", C_NAKED, 0), ("D", "confident", C_SOUND, 20)]


# ------------------------------------------------------------------ text helpers (from English Q5)
def pwrap(text, width, size, keep=KEEP6, color=INK, line_buff=0.14, weight=NORMAL):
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


def plate(mob, color, buff=0.25, fill=C_PAPER, sw=2.5):
    box = RoundedRectangle(corner_radius=0.14, width=mob.width + 2 * buff, height=mob.height + 1.4 * buff,
                           stroke_color=color, stroke_width=sw, fill_color=fill, fill_opacity=1)
    return VGroup(box, mob.move_to(box))


# ------------------------------------------------------------------ the two pronunciations
def stress_word(stress, size=56, color=INK):
    """'CON·tent' (stress=0, noun) or 'con·TENT' (stress=1, adjective); .syl = the two syllables, .spot = where the
    stress dot sits (above the stressed syllable)."""
    a, b = ("CON", "tent") if stress == 0 else ("con", "TENT")
    s0 = lat(a, size * (1.12 if stress == 0 else 0.92), color=color, weight=BOLD if stress == 0 else NORMAL)
    s1 = lat(b, size * (1.12 if stress == 1 else 0.92), color=color, weight=BOLD if stress == 1 else NORMAL)
    mid = lat("·", size, color=DIM, weight=BOLD)
    g = VGroup(s0, mid, s1).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
    cap = (s0 if stress == 0 else s1).height          # a lone "·" glyph has its own tiny box: lift it to mid x-height
    mid.set_y(s0.get_bottom()[1] + 0.36 * cap)
    g.syl = (s0, s1)
    g.stress = stress
    return g


def stress_dot(word, color):
    s = word.syl[word.stress]
    return Dot(s.get_top() + UP * 0.28, radius=0.12, color=color).set_z_index(6)


# ------------------------------------------------------------------ a face that relaxes (adapted from Q5's face)
def mood_face(h=0.0, conf=0.0, s=1.0, skin="#1E293B"):
    """h: 0 neutral … 1 content (eyes ease shut, smile, blush). conf: 0 … 1 confident (brows up, smirk, chin up)."""
    h, conf = float(np.clip(h, 0, 1)), float(np.clip(conf, 0, 1))
    head = Circle(radius=1.0, stroke_color=INK, stroke_width=5, fill_color=skin, fill_opacity=1)
    hair = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * 0.97, np.array([np.cos(a), np.sin(a), 0]) * 1.2,
                         color=INK, stroke_width=5) for a in np.linspace(60, 120, 6) * DEGREES])
    parts = VGroup(hair, head)
    closed = float(np.clip((h - 0.55) / 0.45, 0, 1))
    for ex in (-0.38, 0.38):
        eh = 0.27 * (1 - 0.6 * h) * (1 + 0.15 * conf)
        eye = Ellipse(width=0.38, height=eh, stroke_color=INK, stroke_width=3, fill_color=WHITE, fill_opacity=0.9)
        eye.move_to([ex, 0.18, 0])
        pupil = Dot([ex, 0.18 + 0.02 * conf, 0], radius=0.075, color=BG)
        lid = Line([ex - 0.21, 0.18 + eh / 2, 0], [ex + 0.21, 0.18 + eh / 2, 0], color=INK, stroke_width=4)
        lid.set_stroke(opacity=min(1.0, 1.6 * h))
        for m in (eye, pupil):
            m.set_opacity(1 - closed)
        lid.set_stroke(opacity=min(1.0, 1.6 * h) * (1 - closed))
        happy = ArcBetweenPoints([ex - 0.19, 0.14, 0], [ex + 0.19, 0.14, 0], angle=-0.75 * PI)
        happy.set_stroke(INK, 5, opacity=closed)
        inner = 1 if ex < 0 else -1
        lift = 0.1 * conf * (1.4 if ex > 0 else 0.8)
        brow = Line([ex - 0.2 * inner, 0.46 + 0.03 * h + lift, 0], [ex + 0.2 * inner, 0.46 + lift - 0.02 * conf, 0],
                    color=INK, stroke_width=5)
        blush = Ellipse(width=0.32, height=0.16, stroke_width=0, fill_color="#F472B6",
                        fill_opacity=0.5 * h).move_to([ex * 1.55, -0.18, 0])
        parts.add(blush, eye, pupil, lid, happy, brow)
    cy = -0.55 - 0.24 * h - 0.04 * conf
    mouth = CubicBezier([-0.32, -0.5 - 0.02 * conf, 0], [-0.12, cy, 0], [0.12, cy, 0], [0.34, -0.5 + 0.16 * conf, 0])
    mouth.set_stroke(INK, 5)
    parts.add(mouth)
    if conf > 0:
        parts.rotate(-7 * DEGREES * conf)
    return parts.scale(s)


def live_face(tracker, s, pos, conf=0.0):
    return always_redraw(lambda: mood_face(tracker.get_value(), conf, s).move_to(pos))


# ------------------------------------------------------------------ a box with contents
def content_box(s=1.0):
    """open-able box: .base, .lid (hinged at its left end), .items (book, apple, pencil) hidden inside."""
    base = RoundedRectangle(corner_radius=0.06, width=1.9, height=1.2, stroke_color=C_NOUN, stroke_width=4,
                            fill_color="#0F2A3A", fill_opacity=1).set_z_index(3)
    lid = Rectangle(width=2.05, height=0.18, stroke_color=C_NOUN, stroke_width=4, fill_color="#0F2A3A",
                    fill_opacity=1).next_to(base, UP, buff=0.0).set_z_index(3)
    book = VGroup(Rectangle(width=0.46, height=0.6, stroke_color=WHITE, stroke_width=2, fill_color=C_NOUN,
                            fill_opacity=1))
    book.add(Line(book[0].get_corner(UL) + RIGHT * 0.08, book[0].get_corner(DL) + RIGHT * 0.08, color=WHITE,
                  stroke_width=2))
    apple = VGroup(Circle(radius=0.22, stroke_width=0, fill_color="#EF4444", fill_opacity=1),
                   Line(UP * 0.18, UP * 0.34, color="#A3E635", stroke_width=4))
    pencil = VGroup(Rectangle(width=0.14, height=0.62, stroke_width=0, fill_color=C_ACC, fill_opacity=1),
                    Triangle(stroke_width=0, fill_color="#FDE68A", fill_opacity=1).scale(0.09).rotate(PI))
    pencil[1].next_to(pencil[0], DOWN, buff=0)
    pencil.rotate(-25 * DEGREES)
    items = VGroup(book, apple, pencil)
    for i, it in enumerate(items):
        it.move_to(base.get_center() + RIGHT * (i - 1) * 0.5).set_z_index(1)
    g = VGroup(items, base, lid)
    g.base, g.lid, g.items = base, lid, items
    return g.scale(s)


def open_box(scene, box, rt=0.9, spread=0.75, lid_angle=0.93 * PI):
    """lid swings open, the items rise out of the box and line up above it."""
    hinge = box.lid.get_corner(DL)
    sc = box.base.width / 1.9
    tops = [box.base.get_top() + UP * 0.75 * sc + RIGHT * (i - 1) * spread * sc for i in range(3)]
    scene.play(Rotate(box.lid, angle=lid_angle, about_point=hinge), run_time=rt * 0.4)   # flap folds open to the left
    scene.sfx("pop", -12)
    scene.play(LaggedStart(*[it.animate.move_to(p) for it, p in zip(box.items, tops)], lag_ratio=0.25),
               run_time=rt * 0.6)


# ------------------------------------------------------------------ the substitution machine
if PORTRAIT:
    M = dict(topic=(L["cx"], 4.75, 0), card=(L["cx"], 3.3, 0), size=26, post=22, slot_w=3.0, mx=2.45, my=0.45,
             mh=2.1, tray=(-0.9, 0.55, 0), side=(L["cx"], -1.55, 0), tsize=20)
else:
    M = dict(topic=(0.0, 3.15, 0), card=(0.3, 1.75, 0), size=32, post=26, slot_w=3.3, mx=6.05, my=-0.75,
             mh=2.3, tray=(-0.55, -0.3, 0), side=(-0.5, -1.75, 0), tsize=22)


class Machine:
    """¶6 sentence with a slot where 'content' was; option tags drop in; a live FIT meter vs the ¶6 clues."""

    def __init__(self, scene):
        self.s = scene
        sz = M["size"]
        clue = pill("choose the streets · enjoy the freedom", C_CLUE, sz - 10)
        self.topic = VGroup(lat("¶6 clues:", sz - 8, color=DIM, weight=BOLD), clue).arrange(RIGHT, buff=0.2)
        if self.topic.width > L["max_w"]:
            self.topic.scale_to_fit_width(L["max_w"])
        self.topic.move_to(M["topic"])
        self.clue = clue
        pre = lat("“… these homeless are", sz, weight=BOLD)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=M["slot_w"], height=0.72, stroke_color=C_WORD,
                                               stroke_width=3.5), num_dashes=36)
        ghost = lat("content", sz, color=C_WORD, weight=BOLD).move_to(slot)
        self.slot, self.ghost = slot, ghost
        post1 = lat("to remain", sz, weight=BOLD)
        post2 = lat("as they are.”", M["post"], color=DIM, weight=BOLD)
        if PORTRAIT:
            row1 = VGroup(VGroup(slot, ghost), post1).arrange(RIGHT, buff=0.2)
            sent = VGroup(pre, row1, post2).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        else:
            row1 = VGroup(pre, VGroup(slot, ghost), post1).arrange(RIGHT, buff=0.2)
            sent = VGroup(row1, post2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        box = RoundedRectangle(corner_radius=0.18, width=sent.width + 0.6, height=sent.height + 0.5, stroke_color=DIM,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        self.card = VGroup(box, sent.move_to(box)).move_to(M["card"])
        tags = VGroup(*[tag_label(l_, t, col, M["tsize"]) for l_, t, col, _ in TAGS])
        if PORTRAIT:
            tags.arrange_in_grid(2, 2, buff=(0.2, 0.3))
            tags.next_to(self.card, DOWN, buff=0.6).set_x(M["tray"][0])
            M["my"] = tags.get_y() - 0.35
            M["side"] = (L["cx"], tags.get_bottom()[1] - 1.2, 0)
        else:
            tags.arrange(RIGHT, buff=0.3).move_to(M["tray"])
        self.tags = {t[0]: g for t, g in zip(TAGS, tags)}
        self.tray = tags
        self.home = {k: g.get_center().copy() for k, g in self.tags.items()}
        mx, my, mh = M["mx"], M["my"], M["mh"]
        self.fit = ValueTracker(0.0)
        self.fcol = C_ADJ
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

    def drop_in(self, k, val, rt=1.0):
        s, tag = self.s, self.tags[k]
        self.scale = min(1.0, (self.slot.width - 0.12) / tag.width, 0.64 / tag.height)
        self.fcol = [c for l_, _, c, _ in TAGS if l_ == k][0]
        s.play(tag.animate.scale(self.scale).move_to(self.slot), self.ghost.animate.set_opacity(0), run_time=0.45 * rt)
        s.sfx("tick", -12)
        s.play(self.fit.animate.set_value(val), run_time=0.55 * rt)

    def bounce(self, k, rt=1.0):
        s, tag = self.s, self.tags[k]
        s.sfx("wrong", -12)
        x = x_mark(r=0.16).move_to(tag.get_corner(UR) + LEFT * 0.02 + DOWN * 0.02).set_z_index(12)
        s.play(Wiggle(tag, scale_value=1.05, rotation_angle=0.05 * TAU), FadeIn(x, scale=0.4), run_time=0.4 * rt)
        hx = self.home[k] + RIGHT * (tag.width / self.scale / 2 - 0.02) + UP * (tag.height / self.scale / 2 - 0.02)
        s.play(tag.animate.scale(1 / self.scale).move_to(self.home[k]).set_opacity(0.4), x.animate.move_to(hx),
               self.fit.animate.set_value(0), self.ghost.animate.set_opacity(1), run_time=0.45 * rt)
        return x

    def fits(self, k):
        s, tag = self.s, self.tags[k]
        s.sfx("ding", -8)
        s.play(Flash(tag, color=C_ADJ, line_length=0.3, num_lines=14, flash_radius=1.2),
               self.slot.animate.set_stroke(C_ADJ), self.meter_bg.animate.set_stroke(C_ADJ, width=4), run_time=0.5)


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: the stress dot can't decide
    def beat_hook(self, c):
        wsize = 92 if not PORTRAIT else 80
        con = lat("con", wsize, color=C_WORD, weight=BOLD)
        tent = lat("tent", wsize, color=C_WORD, weight=BOLD)
        word = VGroup(con, tent).arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
        eq = lat("= ?", 64 if not PORTRAIT else 56, color=INK, weight=BOLD)
        head = VGroup(word, eq).arrange(RIGHT, buff=0.35)
        src = pill("¶6", C_CLUE, 22)
        if PORTRAIT:
            head.scale_to_fit_width(min(head.width, 5.8)).move_to([L["cx"], 2.7, 0])
            src.next_to(head, UP, buff=0.55)
        else:
            head.move_to([0, 1.6, 0])
            src.next_to(head, LEFT, buff=0.4)
        dot = Dot(con.get_top() + UP * 0.32, radius=0.13, color=INK).set_z_index(6)
        self.sfx("whoosh", -8)
        self.play(FadeIn(head, shift=DOWN * 0.3), FadeIn(src), FadeIn(dot, scale=0.4), run_time=0.45)
        for tgt in (tent, con):   # the stress dot can't decide where to sit
            self.sfx("tick", -14)
            self.play(dot.animate(path_arc=-PI / 2).move_to(tgt.get_top() + UP * 0.32), run_time=0.4)
        chips = [pill(t, INK, 36 if not PORTRAIT else 30) for t in ("confident?", "satisfied?")]
        if PORTRAIT:
            chips[0].move_to([L["cx"] - 1.6, 0.2, 0])
            chips[1].move_to([L["cx"] + 1.6, 0.2, 0])
            for ch in chips:
                if ch.width > 3.0:
                    ch.scale_to_fit_width(3.0)
            starts = [word.get_bottom() + LEFT * 0.8, word.get_bottom() + RIGHT * 0.8]
            ends = [ch.get_top() for ch in chips]
        else:
            chips[0].move_to([-3.6, -0.9, 0])
            chips[1].move_to([3.6, -0.9, 0])
            starts = [word.get_bottom() + LEFT * 0.6, word.get_bottom() + RIGHT * 0.6]
            ends = [ch.get_top() for ch in chips]
        arrows = VGroup(*[Arrow(a, b, buff=0.15, color=DIM, stroke_width=4) for a, b in zip(starts, ends)])
        c.until(self.at(c, "ኮንፊደንት"))
        self.sfx("pop", -10)
        self.play(GrowArrow(arrows[0]), FadeIn(chips[0], shift=LEFT * 0.3, scale=0.7), run_time=0.4)
        c.until(self.at(c, "ሳቲስፋይድ"))
        self.sfx("pop", -10)
        self.play(GrowArrow(arrows[1]), FadeIn(chips[1], shift=RIGHT * 0.3, scale=0.7), run_time=0.4)
        self.sfx("boing", -10)
        mid = (con.get_top() + tent.get_top()) / 2 + UP * 0.55   # ends hovering between the syllables: undecided
        self.play(Wiggle(eq), dot.animate(path_arc=-PI / 3).move_to(mid),
                  run_time=max(1 / 30, c.left(0.7)))
        self.hook_grp = VGroup(head, src, dot, *chips, arrows)

    def end_hook(self, rt):
        self.play(FadeOut(self.hook_grp, shift=UP * 0.4), run_time=rt)
        self.remove(self.hook_grp)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_WORD)

    def beat_opts(self, c, marks, start):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: CONtent ≈ CONfident (sound only)
    def beat_trap(self, c):
        self.qcard.save_state()
        A, B, C_, D = self.opts
        self.play(self.qcard.animate.scale(0.55).move_to([-3.45, 0.3, 0]), run_time=0.5)
        self.play(D[0].animate.set_stroke(C_SOUND, width=5), A.animate.set_opacity(0.35), B.animate.set_opacity(0.35),
                  C_.animate.set_opacity(0.35), run_time=0.4)
        w1 = VGroup(lat("CON", 64, color=C_SOUND, weight=BOLD), lat("tent", 64, color=C_WORD, weight=BOLD))
        w2 = VGroup(lat("CON", 64, color=C_SOUND, weight=BOLD), lat("fident", 64, color=INK, weight=BOLD))
        for w in (w1, w2):
            w.arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
        pair = VGroup(w1, w2).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([3.4, 1.55, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(w1, shift=LEFT * 0.3), run_time=0.4)
        c.until(self.at(c, "ሁለቱም"))
        self.play(FadeIn(w2, shift=LEFT * 0.3), run_time=0.4)
        ring = SurroundingRectangle(VGroup(w1[0], w2[0]), color=C_SOUND, buff=0.12, corner_radius=0.12, stroke_width=4)
        same = am("ተመሳሳይ ድምጽ (same sound)", 26, color=C_SOUND, weight=BOLD).next_to(pair, DOWN, buff=0.35)
        self.sfx("pop", -12)
        self.play(Create(ring), FadeIn(same, shift=UP * 0.2),
                  *[Indicate(w[0], color=C_SOUND, scale_factor=1.15) for w in (w1, w2)], run_time=0.7)
        c.until(self.at(c, "ግን"))
        stamp = VGroup(lat("sound", 34, color=C_SOUND, weight=BOLD), MathTex(r"\neq", font_size=60, color=INK),
                       lat("meaning", 34, color=C_WORD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        pl = RoundedRectangle(corner_radius=0.12, width=stamp.width + 0.4, height=stamp.height + 0.3,
                              stroke_color=C_BAD, stroke_width=4, fill_color=BG, fill_opacity=0.95)
        st = VGroup(pl, stamp.move_to(pl)).rotate(-6 * DEGREES).set_z_index(14).move_to([3.4, -1.45, 0])
        self.sfx("thud", -10)
        self.play(FadeIn(st, scale=1.5), run_time=0.35)
        self.play(Wiggle(st), run_time=max(1 / 30, min(0.8, c.left(0.7))))

    # ------------------------------------------------------------------ one word, two stress patterns
    def beat_two(self, c):
        self.clear(c.t(0.04))
        word = lat("content", 84, color=C_WORD, weight=BOLD).move_to([0, 2.6, 0])
        dot = Dot(word.get_top() + UP * 0.3, radius=0.12, color=INK).set_z_index(6)
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=0.85), FadeIn(dot, scale=0.4), run_time=0.45)
        n = stress_word(0, 60, C_NOUN).move_to([-3.6, 2.3, 0])
        a = stress_word(1, 60, C_ADJ).move_to([3.6, 2.3, 0])
        dn, da = stress_dot(n, C_NOUN), stress_dot(a, C_ADJ)
        self.sfx("whoosh", -12)
        self.play(TransformFromCopy(word, n), TransformFromCopy(word, a), FadeOut(word),
                  ReplacementTransform(dot, dn, path_arc=PI / 3), TransformFromCopy(dot, da, path_arc=-PI / 3),
                  run_time=0.9)
        self.remove(dot)
        for d in (dn, da):
            self.sfx("tick", -12)
            self.play(d.animate.shift(UP * 0.3), rate_func=there_and_back, run_time=0.35)
        c.until(self.at(c, "ሁለት ትርጉምም"))
        ln = VGroup(lat("noun", 30, color=C_NOUN, weight=BOLD), am("(ስም)", 28, color=C_NOUN)).arrange(RIGHT, buff=0.15)
        la = VGroup(lat("adjective", 30, color=C_ADJ, weight=BOLD), am("(ቅጽል)", 28, color=C_ADJ)).arrange(RIGHT, buff=0.15)
        ln.next_to(n, DOWN, buff=0.35)
        la.next_to(a, DOWN, buff=0.35)
        div = DashedLine(UP * 3.2, DOWN * 2.3, color=DIM, stroke_width=2, dash_length=0.12)
        self.sfx("pop", -10)
        self.play(FadeIn(ln, shift=UP * 0.2), FadeIn(la, shift=UP * 0.2), Create(div),
                  run_time=max(1 / 30, min(0.7, c.left(0.6))))
        self.cols = dict(n=VGroup(n, dn, ln), a=VGroup(a, da, la))
        self.n_word, self.a_word, self.dn, self.da, self.div = n, a, dn, da, div

    # ------------------------------------------------------------------ CON·tent: what is inside
    def beat_noun(self, c):
        self.play(self.cols["a"].animate.set_opacity(0.3), run_time=0.3)
        self.sfx("tick", -12)
        self.play(self.dn.animate.shift(UP * 0.35), rate_func=there_and_back, run_time=0.4)
        box = content_box(0.95).move_to([-3.6, -0.6, 0])
        self.play(FadeIn(box, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ትርጉሙ"))
        open_box(self, box, rt=1.0)
        lbl = VGroup(lat("= what is inside", 30, color=C_NOUN, weight=BOLD), am("ይዘት", 34, color=C_NOUN, weight=BOLD))
        lbl.arrange(RIGHT, buff=0.3).next_to(box.base, DOWN, buff=0.35)
        c.until(self.at(c, "ይዘት"))
        ex = lat("the contents of a box · of a book", 22, color=DIM).next_to(lbl, DOWN, buff=0.18)
        self.play(FadeIn(lbl, shift=UP * 0.2), FadeIn(ex), run_time=0.45)
        self.play(Indicate(lbl[1], color=C_NOUN, scale_factor=1.15), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.noun_bits = VGroup(box, lbl, ex)

    # ------------------------------------------------------------------ con·TENT: happy enough
    def beat_adj(self, c):
        self.play(self.cols["a"].animate.set_opacity(1), self.cols["n"].animate.set_opacity(0.3),
                  self.noun_bits.animate.set_opacity(0.3), run_time=0.35)
        self.sfx("tick", -12)
        self.play(self.da.animate.shift(UP * 0.35), rate_func=there_and_back, run_time=0.4)
        self.ht = ValueTracker(0.0)
        fpos = np.array([3.6, -0.3, 0])
        fc = live_face(self.ht, 0.82, fpos)
        self.add(self.ht)
        self.play(FadeIn(fc, scale=0.8), run_time=0.4)
        c.until(self.at(c, "ትርጉሙ"))
        self.play(self.ht.animate.set_value(0.5), run_time=0.7)
        lbl = VGroup(lat("= happy enough", 30, color=C_ADJ, weight=BOLD), am("የረካ", 34, color=C_ADJ, weight=BOLD))
        lbl.arrange(RIGHT, buff=0.3).move_to([3.6, -1.6, 0])
        c.until(self.at(c, "የረካ"))
        self.sfx("pop", -10)
        self.play(self.ht.animate.set_value(1.0), FadeIn(lbl, shift=UP * 0.2), run_time=0.8)
        ex = lat("with what you have", 22, color=DIM).next_to(lbl, DOWN, buff=0.18)
        self.play(FadeIn(ex), Indicate(lbl[1], color=C_ADJ, scale_factor=1.15),
                  run_time=max(1 / 30, min(0.7, c.left(0.6))))
        self.adj_face = fc

    # ------------------------------------------------------------------ ¶6: "are ___ to remain" is an adjective slot
    def p6_panel(self, width, size, top_y, x=0.0):
        tg = self.badge("¶6", color=C_CLUE, size=18)
        lines = pwrap(P6, width - 0.6, size, line_buff=0.18)
        inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        box = RoundedRectangle(corner_radius=0.18, width=width, height=inner.height + 0.45, stroke_color=C_CLUE,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        panel = VGroup(box, inner).move_to([x, 0, 0]).align_to(UP * top_y, UP)
        panel.lines = lines
        return panel

    def beat_gram(self, c):
        for m in self.mobjects:
            m.clear_updaters()
        self.clear(c.t(0.04))
        panel = self.p6_panel(13.2, 27, 3.55)
        self.sfx("whoosh", -10)
        self.play(FadeIn(panel, shift=UP * 0.3), run_time=0.5)
        self.panel6 = panel
        gc = seek(panel.lines, "content")
        cbox = SurroundingRectangle(gc, color=C_WORD, buff=0.07, corner_radius=0.06, stroke_width=4)
        self.play(gc.animate.set_color(C_WORD), Create(cbox), run_time=0.45)
        c.until(self.at(c, "ከአር"))
        g_are = seek(panel.lines, "are")
        g_to = seek(panel.lines, "to remain")
        uls = VGroup(underline(g_are, C_ADJ, 4), underline(g_to, C_ADJ, 4))
        self.play(Create(uls), g_are.animate.set_color(C_ADJ), g_to.animate.set_color(C_ADJ), run_time=0.45)
        # the slot "are ___ to": the same place as "happy", "ready"
        rows = VGroup()
        for mid, tail, col in (("happy", "to help.", INK), ("ready", "to go.", INK), ("content", "to remain.", C_WORD)):
            rows.add(VGroup(lat("they are", 30, color=DIM, weight=BOLD), lat(mid, 30, color=col, weight=BOLD),
                            lat(tail, 30, color=DIM, weight=BOLD)))
        colx = [0, 2.3, 4.25]
        for i, r in enumerate(rows):
            for j, part in enumerate(r):
                part.move_to([colx[j] + part.width / 2, -i * 0.62, 0])
        rows.move_to([-1.9, panel.get_bottom()[1] - 1.15, 0])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.3), run_time=0.9)
        c.until(self.at(c, "ስለዚህ"))
        mids = VGroup(*[r[1] for r in rows])
        br = Brace(rows, RIGHT, color=C_ADJ)
        res = VGroup(lat("adjective", 30, color=C_ADJ, weight=BOLD), am("(ቅጽል)", 28, color=C_ADJ))
        res.arrange(DOWN, buff=0.08)
        mini = stress_word(1, 36, C_ADJ)
        res = VGroup(res, mini).arrange(DOWN, buff=0.22).next_to(br, RIGHT, buff=0.3)
        hi = VGroup(*[SurroundingRectangle(m_, color=C_ADJ, buff=0.06, corner_radius=0.06, stroke_width=3)
                      for m_ in mids])
        self.sfx("ding", -10)
        self.play(Create(hi), GrowFromCenter(br), FadeIn(res, shift=LEFT * 0.2), run_time=0.6)
        self.play(Indicate(mini, color=C_ADJ, scale_factor=1.12), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.gram_bits = VGroup(rows, hi, br, res)
        self.gram_marks = VGroup(uls, cbox)

    # ------------------------------------------------------------------ the clues make the face more and more content
    def beat_clues(self, c):
        panel = self.panel6
        self.drop(self.gram_bits, rt=0.3)
        ht = ValueTracker(0.0)
        fpos = np.array([5.15, -1.15, 0])
        fc = live_face(ht, 0.72, fpos)
        self.add(ht)
        self.play(FadeIn(fc, scale=0.8), run_time=0.3)
        chips = VGroup(*[pill(t, C_CLUE, 22) for t in ("choose the streets", "enjoy the freedom",
                                                         "begging = minor inconvenience")])
        chips.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-1.6, panel.get_bottom()[1] - 1.35, 0])
        for i, (k, mk) in enumerate(((K_STREETS, "መንገዱን"), (K_FREE, "ነጻነቱን"), (K_BEG, "ልመናን"))):
            c.until(self.at(c, mk) - 0.1)
            g = seek(panel.lines, k)
            ul = underline(g, C_CLUE)
            self.sfx("pop", -12)
            self.play(Create(ul), g.animate.set_color(C_CLUE), TransformFromCopy(g, chips[i]),
                      ht.animate.set_value((i + 1) / 3), run_time=0.55)
        arr = Arrow(chips.get_right() + RIGHT * 0.1, fpos + LEFT * 0.95, buff=0.1, color=C_ADJ, stroke_width=5)
        lab = VGroup(lat("happy to stay", 24, color=C_ADJ, weight=BOLD), lat("as they are", 24, color=C_ADJ, weight=BOLD))
        lab.arrange(DOWN, buff=0.06).next_to(arr, UP, buff=0.12)
        self.sfx("ding", -10)
        self.play(GrowArrow(arr), FadeIn(lab, shift=UP * 0.15), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ the substitution machine
    def side_note(self, mobs, color):
        row = VGroup(*mobs).arrange(RIGHT, buff=0.25)
        if row.width > L["max_w"] - 0.6:
            row.scale_to_fit_width(L["max_w"] - 0.6)
        return plate(row, color).move_to(M["side"])

    def beat_testD(self, c):
        for m in self.mobjects:
            m.clear_updaters()
        self.clear(c.t(0.04))
        m = Machine(self)
        self.mach = m
        m.build(1.3)
        c.until(self.at(c, "ዲ፣"))
        m.drop_in("D", TAGS[3][3])
        c.until(self.at(c, "በራሱ"))
        note = self.side_note([mood_face(0.0, 1.0, 0.36), lat("confident = sure of yourself", 24, color=C_SOUND,
                                                                weight=BOLD),
                               MathTex(r"\neq", font_size=48, color=INK),
                               lat("happy to stay", 24, color=C_ADJ, weight=BOLD)], C_SOUND)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "እዚህ"))
        self.xs = VGroup(m.bounce("D"))
        self.side = note

    def beat_testBC(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("B", TAGS[1][3])
        c.until(self.at(c, "የአንባቢው") - 0.3)
        note = self.side_note([lat("outrageous = shocking", 24, color=C_OUT, weight=BOLD),
                               am("→ የአንባቢው ስሜት (the reader's reaction)", 24, color=INK, weight=BOLD)], C_OUT)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.4)
        self.xs.add(m.bounce("B"))
        c.until(self.at(c, "ሲ፣") - 0.1)
        self.drop(note, rt=0.2)
        m.drop_in("C", TAGS[2][3])
        c.until(self.at(c, "ትርጉም አይሰጥም") - 0.3)
        note2 = self.side_note([lat("naked = no clothes", 24, color=C_NAKED, weight=BOLD),
                                am("→ ትርጉም አይሰጥም (nonsense)", 24, color=INK, weight=BOLD)], C_NAKED)
        self.play(FadeIn(note2, shift=UP * 0.2), run_time=0.35)
        self.xs.add(m.bounce("C"))
        self.side = note2

    def beat_testA(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("A", TAGS[0][3])
        c.until(self.at(c, "ባሉበት") - 0.2)
        m.fits("A")
        up = SurroundingRectangle(m.clue, color=C_CLUE, buff=0.08, corner_radius=0.12, stroke_width=4)
        ok = check_mark(r=0.24).next_to(m.slot, UP, buff=0.05).shift(RIGHT * (m.slot.width / 2 - 0.1)).set_z_index(15)
        note = self.side_note([mood_face(1.0, 0.0, 0.36), lat("satisfied = happy enough", 24, color=C_ADJ, weight=BOLD),
                               lat("= con·TENT", 24, color=C_ADJ, weight=BOLD)], C_ADJ)
        self.sfx("sparkle", -10)
        self.play(Create(up), FadeIn(ok, scale=0.4), Indicate(m.clue, color=C_CLUE, scale_factor=1.08),
                  FadeIn(note, shift=UP * 0.2), run_time=0.7)
        c.until(self.at(c, "በትክክል"))
        self.play(Indicate(m.meter[3], color=C_ADJ, scale_factor=1.25), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ exam tip
    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        two = VGroup(stress_word(0, 34, C_NOUN), lat("/", 34, color=DIM), stress_word(1, 34, C_ADJ)).arrange(RIGHT, buff=0.2)
        arr = Arrow(LEFT, RIGHT, color=C_ACC, stroke_width=6).scale(0.55)
        ask = am("በአውዱ (context) የሚገጥመውን ምረጡ", 32, weight=BOLD, color=C_CLUE)
        row1 = VGroup(two, arr, ask).arrange(RIGHT, buff=0.3)
        warn = VGroup(lat("CONtent ≈ CONfident", 30, color=C_SOUND, weight=BOLD), x_mark(r=0.2),
                      am("በድምጽ አትታለሉ!", 32, weight=BOLD, color=INK)).arrange(RIGHT, buff=0.3)
        content = VGroup(head, row1, warn).arrange(DOWN, buff=0.5)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(UP * 0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        c.until(self.at(c, "ቃሉ"))
        self.play(FadeIn(two, scale=0.8), run_time=0.4)
        c.until(self.at(c, "በአውዱ"))
        self.play(GrowArrow(arr), FadeIn(ask, shift=RIGHT * 0.2), run_time=0.5)
        c.until(self.at(c, "በድምጽ"))
        self.sfx("pop", -12)
        self.play(FadeIn(warn, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(warn[2], color=C_ACC, scale_factor=1.06), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ TikTok short rule (as English Q5)
    def beat_rule(self, c):
        head = am("አስታውሱ", 44, weight=BOLD, color=C_ACC)
        q = pill("as used in ¶6", C_WORD, 32)
        arr = Arrow(UP, DOWN, color=C_ACC, stroke_width=6).scale(0.4)
        ask = am("ምርጫውን በቃሉ ቦታ አስገቡ", 34, weight=BOLD, color=INK)
        row1 = VGroup(q, arr, ask).arrange(DOWN, buff=0.2)
        warn = VGroup(lat("CONtent ≈ CONfident", 26, color=C_SOUND, weight=BOLD), x_mark(r=0.18)).arrange(RIGHT, buff=0.2)
        content = VGroup(head, row1, warn).arrange(DOWN, buff=0.5)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        self.play(FadeIn(q, scale=0.8), run_time=0.35)
        self.play(GrowArrow(arr), FadeIn(ask, shift=RIGHT * 0.2), run_time=0.5)
        self.play(FadeIn(warn, shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(ask, color=C_ACC, scale_factor=1.05), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ TikTok: both meanings + the ¶6 slot
    def beat_tt_two(self, c):
        cx = L["cx"]
        word = lat("content", 76, color=C_WORD, weight=BOLD).move_to([cx, 4.4, 0])
        n = stress_word(0, 38, C_NOUN).move_to([cx - 1.6, 3.3, 0])
        a = stress_word(1, 38, C_ADJ).move_to([cx + 1.6, 3.3, 0])
        dn, da = stress_dot(n, C_NOUN), stress_dot(a, C_ADJ)
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=0.85), run_time=0.35)
        self.play(TransformFromCopy(word, n), TransformFromCopy(word, a), FadeOut(word),
                  FadeIn(dn, shift=DOWN * 0.3), FadeIn(da, shift=DOWN * 0.3), run_time=0.6)
        box = content_box(0.7).move_to([cx - 1.6, 1.7, 0])
        c.until(self.at(c, "ይዘት") - 0.3)
        self.play(FadeIn(box, shift=UP * 0.2), run_time=0.3)
        open_box(self, box, rt=0.8, spread=0.7, lid_angle=0.55 * PI)   # stays inside the safe box
        ln = am("ይዘት", 34, color=C_NOUN, weight=BOLD).next_to(box.base, DOWN, buff=0.3)
        self.play(FadeIn(ln, shift=UP * 0.15), run_time=0.3)
        ht = ValueTracker(0.0)
        fpos = np.array([cx + 1.6, 1.9, 0])
        fc = live_face(ht, 0.68, fpos)
        self.add(ht)
        c.until(self.at(c, "የረካ") - 0.2)
        la = am("የረካ", 34, color=C_ADJ, weight=BOLD).move_to([cx + 1.6, ln.get_y(), 0])
        self.play(FadeIn(fc, scale=0.8), run_time=0.3)
        self.play(ht.animate.set_value(1.0), FadeIn(la, shift=UP * 0.15), run_time=0.7)
        c.until(self.at(c, "እዚህ"))
        q = VGroup(lat("¶6", 22, color=C_CLUE, weight=BOLD), lat("“… are", 26, color=INK, weight=BOLD),
                   lat("content", 26, color=C_WORD, weight=BOLD), lat("to remain …”", 26, color=INK, weight=BOLD))
        q.arrange(RIGHT, buff=0.15)
        chip = plate(q, C_CLUE).move_to([cx, -0.3, 0])
        if chip.width > L["max_w"]:
            chip.scale_to_fit_width(L["max_w"])
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=UP * 0.2), run_time=0.35)
        arr = Arrow(chip.get_top() + RIGHT * 0.9, la.get_bottom() + DOWN * 0.05, buff=0.08, color=C_ADJ, stroke_width=6)
        adj = lat("adjective", 24, color=C_ADJ, weight=BOLD).next_to(chip, DOWN, buff=0.2)
        self.play(GrowArrow(arr), FadeIn(adj), VGroup(n, dn, box, ln).animate.set_opacity(0.3), run_time=0.5)
        self.play(Indicate(la, color=C_ADJ, scale_factor=1.15), run_time=max(1 / 30, min(0.5, c.left(0.6))))

    def beat_tt_test(self, c):
        m = Machine(self)
        self.mach = m
        m.build(0.8)
        c.until(self.at(c, "ኮንፊደንት"))
        m.drop_in("D", TAGS[3][3], rt=0.8)
        op = pill("sound only", C_SOUND, 22).move_to(M["side"])
        self.play(FadeIn(op, scale=0.6), run_time=0.25)
        m.bounce("D", rt=0.8)
        c.until(self.at(c, "ሌሎቹም") - 0.2)
        self.drop(op, rt=0.15)
        m.drop_in("B", TAGS[1][3], rt=0.6)
        m.bounce("B", rt=0.6)
        m.drop_in("C", TAGS[2][3], rt=0.6)
        m.bounce("C", rt=0.6)
        c.until(self.at(c, "ሳቲስፋይድ"))
        m.drop_in("A", TAGS[0][3], rt=0.8)
        m.fits("A")
        ring = SurroundingRectangle(m.clue, color=C_CLUE, buff=0.08, corner_radius=0.12, stroke_width=4)
        self.play(Create(ring), Indicate(m.clue, color=C_CLUE, scale_factor=1.08),
                  run_time=max(1 / 30, min(0.5, c.left(0.6))))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": "የአንባቢው ስሜት (reader's reaction)",
       "C": "ትርጉም አይሰጥም (nonsense)",
       "D": "sound only: CON-"}
HL = ("content",)


# =============================================================== YouTube 16:9
class YouTube(Q06):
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
        with self.cue("two") as c:
            self.beat_two(c)
        with self.cue("noun") as c:
            self.beat_noun(c)
        with self.cue("adj") as c:
            self.beat_adj(c)
        with self.cue("gram") as c:
            self.beat_gram(c)
        with self.cue("clues") as c:
            self.beat_clues(c)
        with self.cue("testD") as c:
            self.beat_testD(c)
        with self.cue("testBC") as c:
            self.beat_testBC(c)
        with self.cue("testA") as c:
            self.beat_testA(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["CON·tent (noun) = ይዘት",
                                "con·TENT (adjective) = የረካ",
                                "¶6 ላይ = satisfied"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "ጥያቄ 7 · 'there' (¶4) ምንን ያመለክታል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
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
        with self.cue("tt_two") as c:
            self.clear(0.3)
            self.beat_tt_two(c)
        with self.cue("tt_test") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 7", 60, weight=BOLD, color=C_ACCENT)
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
