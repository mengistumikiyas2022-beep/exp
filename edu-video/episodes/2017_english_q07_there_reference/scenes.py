"""2017 E.C. English · Question 7 — what does "there" in ¶4 refer to: answer C ("in the street").

What the animation shows:
    * a reference word is a POINTER: "The keys are on the table. Leave them there." — an arrow runs from "there"
      back to "on the table" and the drawn table lights up.
    * ¶4 (verbatim): a scanner hops BACKWARDS from "there" word by word with a live "words back" counter:
      is (1) · street (2) · the (3) · in (4) → "in the street", inside the same sentence.
    * the trap: "at a soup kitchen" / "at the Salvation Army" sit in ¶3, 83 and 88 words back (the counter runs on),
      and they are the places where the WRITER ("I") volunteered — a bar chart of the three distances.
    * a SUBSTITUTION MACHINE: "Not everyone who finds himself out of a job and in the street is [slot] because
      he/she wants to be." — each option drops into the slot; a link compares it with "in the street" already in
      the sentence: ≠ for A, B (¶3, the writer's places) and D (¶2 "the courts blame…" = institutions), = for C.
Colours: "there" yellow · the referent "in the street" teal · the ¶3 places / the writer orange · court rose ·
the backward scanner sky. Word counts are real counts on the passage text (passage.txt).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_WORD = C_ACC        # "there"                                   -> yellow
C_REF = "#2DD4BF"     # the referent "in the street"              -> teal
C_TRAP = "#FB923C"    # ¶3 places (soup kitchen, Salvation Army), the writer "I" -> orange
C_COURT = "#FB7185"   # D in the court / ¶2                        -> rose
C_SCAN = "#38BDF8"    # the backward scanner + counter             -> sky
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"'there'|\bthere\b", C_WORD),
                    (r"in the street|በጎዳና ላይ", C_REF)]

# real word distances from "there" (passage.txt, ¶3 + ¶4 as printed): in the street 4 · soup kitchen 83 · S. Army 88
D_STREET, D_SOUP, D_ARMY = 4, 83, 88
PUNCT = ".,;:“”\"'…"

# (letter, tag text, colour)
TAGS = [("A", "at a soup kitchen", C_TRAP), ("B", "at the Salvation Army", C_TRAP),
        ("C", "in the street", C_REF), ("D", "in the court", C_COURT)]


# ------------------------------------------------------------------ text helpers
def text_lines(rows, size, line_buff=0.2, color=INK, weight=BOLD):
    out = VGroup()
    for r in rows:
        m = lat(r, size, color=color, weight=weight)
        m.src = r
        out.add(m)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)


def word_list(lines):
    """[(word, glyphs, line_index)] for every whitespace token of the lines, punctuation trimmed off the glyphs."""
    out = []
    for li, ln in enumerate(lines):
        src = ln.src
        lig_free = len(ln.submobjects) == len(src)
        for m in re.finditer(r"\S+", src):
            tok = m.group(0)
            lead = len(tok) - len(tok.lstrip(PUNCT))
            trail = len(tok) - len(tok.rstrip(PUNCT))
            a, b = m.start() + lead, m.end() - trail
            if b <= a:
                continue
            if lig_free:
                g = ln[a:b]
            else:
                k = len(src[:a].replace(" ", ""))
                g = ln[k:k + (b - a)]
            out.append((src[a:b], g, li))
    return out


def phrase_glyphs(lines, phrase):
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


def wbox(glyphs, color, sw=4):
    return SurroundingRectangle(glyphs, color=color, buff=0.07, corner_radius=0.06, stroke_width=sw)


def para_panel(scene, tag, rows, size, color, width=None, line_buff=0.2):
    tg = scene.badge(tag, color=color, size=18)
    lines = text_lines(rows, size, line_buff)
    inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    w = max(width or 0, inner.width + 0.6)
    box = RoundedRectangle(corner_radius=0.18, width=w, height=inner.height + 0.45, stroke_color=color,
                           stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
    inner.move_to(box)
    g = VGroup(box, inner)
    g.lines, g.box, g.tag = lines, box, tg
    return g


# ------------------------------------------------------------------ pictures
def keys_icon(s=1.0, color="#FBBF24"):
    ring = Circle(radius=0.22, stroke_color=color, stroke_width=7)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * 0.62, color=color, stroke_width=8)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * 0.16, color=color, stroke_width=7)
    t2 = Line(shaft.get_end() + LEFT * 0.18, shaft.get_end() + LEFT * 0.18 + DOWN * 0.12, color=color, stroke_width=7)
    k1 = VGroup(ring, shaft, t1, t2)
    k2 = k1.copy().set_color("#CBD5E1").rotate(-35 * DEGREES).shift(RIGHT * 0.18 + DOWN * 0.05)
    return VGroup(k2, k1).scale(s)


def table_icon(s=1.0):
    top = RoundedRectangle(corner_radius=0.05, width=3.0, height=0.2, stroke_color=INK, stroke_width=3,
                           fill_color="#8B5A2B", fill_opacity=1)
    legs = VGroup(*[Rectangle(width=0.14, height=1.2, stroke_width=0, fill_color="#6B4423", fill_opacity=1)
                    .next_to(top, DOWN, buff=0).shift(RIGHT * dx) for dx in (-1.25, 1.25)])
    g = VGroup(legs, top)
    g.top = top
    return g.scale(s)


def writer_icon(s=1.0, color=C_TRAP):
    head = Circle(radius=0.2, stroke_color=color, stroke_width=4, fill_color=BG, fill_opacity=1)
    body = Arc(radius=0.36, start_angle=0, angle=PI, stroke_color=color, stroke_width=4).next_to(head, DOWN, buff=0.04)
    return VGroup(head, body).scale(s)


# ------------------------------------------------------------------ the substitution machine
class Machine:
    """¶4 sentence with a slot where 'there' was; option tags drop in; a link compares the slot with the place the
    sentence already names ('in the street'): = or ≠."""

    def __init__(self, scene):
        self.s = scene
        sz = 26 if PORTRAIT else 28
        self.street = lat("in the street", sz, color=C_REF, weight=BOLD)
        is_ = lat("is", sz, weight=BOLD)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=3.0 if PORTRAIT else 3.5, height=0.66,
                                               stroke_color=C_WORD, stroke_width=3.5), num_dashes=36)
        ghost = lat("there", sz, color=C_WORD, weight=BOLD).move_to(slot)
        self.slot, self.ghost = slot, ghost
        post = lat("because he/she wants to be.”", sz, weight=BOLD)
        if PORTRAIT:
            l1 = lat("“Not everyone who finds", sz, weight=BOLD)
            l2 = lat("himself out of a job and", sz, weight=BOLD)
            r2 = VGroup(self.street, is_).arrange(RIGHT, buff=0.18)
            r3 = VGroup(slot, ghost)
            sent = VGroup(l1, l2, r2, r3, post).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
            pad_b = 0.4
        else:
            l1 = lat("“Not everyone who finds himself out of a job and", sz, weight=BOLD)
            r2 = VGroup(self.street, is_, VGroup(slot, ghost), post).arrange(RIGHT, buff=0.2)
            sent = VGroup(l1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            pad_b = 1.05
        w = sent.width + 0.7
        box = RoundedRectangle(corner_radius=0.18, width=w, height=sent.height + 0.55 + pad_b, stroke_color=DIM,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        sent.move_to(box).align_to(box, UP).shift(DOWN * 0.3)
        tg = scene.badge("¶4", color=C_WORD, size=16).move_to(box.get_corner(UL) + RIGHT * 0.45)
        self.card = VGroup(box, sent, tg)
        if self.card.width > L["max_w"]:
            self.card.scale_to_fit_width(L["max_w"])
        self.card.move_to(L["cx"] * RIGHT).align_to(UP * (5.05 if PORTRAIT else 3.5), UP)
        tags = VGroup(*[tag_label(l_, t, col, 18 if PORTRAIT else 20) for l_, t, col in TAGS])
        tags.arrange_in_grid(2, 2, buff=(0.25, 0.28))
        if tags.width > L["max_w"]:
            tags.scale_to_fit_width(L["max_w"])
        if PORTRAIT:
            tags.next_to(self.card, DOWN, buff=0.45).set_x(L["cx"])
            self.side_pos = np.array([L["cx"], tags.get_bottom()[1] - 0.95, 0])
        else:
            tags.next_to(self.card, DOWN, buff=0.45).set_x(-2.9)
            self.side_pos = np.array([4.0, tags.get_y(), 0])
        self.tags = {t[0]: g for t, g in zip(TAGS, tags)}
        self.tray = tags
        self.home = {k: g.get_center().copy() for k, g in self.tags.items()}
        self.link = None

    def build(self, rt=1.2):
        s = self.s
        s.sfx("whoosh", -10)
        s.play(FadeIn(self.card, shift=DOWN * 0.2), run_time=rt * 0.5)
        s.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in self.tray], lag_ratio=0.15), run_time=rt * 0.5)

    def drop_in(self, k, rt=1.0):
        s, tag = self.s, self.tags[k]
        self.scale = min(1.0, (self.slot.width - 0.12) / tag.width, 0.62 / tag.height)
        s.sfx("tick", -12)
        s.play(tag.animate.scale(self.scale).move_to(self.slot), self.ghost.animate.set_opacity(0), run_time=0.5 * rt)

    def make_link(self, ok):
        col = C_GOOD if ok else C_BAD
        a, b = self.street, self.slot
        if PORTRAIT:
            p = np.array([max(a.get_right()[0], b.get_right()[0]) + 0.55, (a.get_y() + b.get_y()) / 2, 0])
            ends = [a.get_right() + RIGHT * 0.08, b.get_right() + RIGHT * 0.08]
        else:
            p = np.array([(a.get_x() + b.get_x()) / 2, min(a.get_bottom()[1], b.get_bottom()[1]) - 0.55, 0])
            ends = [a.get_bottom() + DOWN * 0.08, b.get_bottom() + DOWN * 0.08]
        lines = VGroup(*[Line(e, p, color=col, stroke_width=4) for e in ends])
        disc = Circle(radius=0.25, fill_color=BG, fill_opacity=1, stroke_color=col, stroke_width=4).move_to(p)
        sym = MathTex("=" if ok else r"\neq", font_size=44, color=col).move_to(disc)
        return VGroup(lines, VGroup(disc, sym).set_z_index(9))

    def show_link(self, ok, rt=0.5):
        self.link = self.make_link(ok)
        self.s.sfx("ding" if ok else "wrong", -12)
        self.s.play(Create(self.link[0]), FadeIn(self.link[1], scale=0.5), run_time=rt)

    def bounce(self, k, rt=1.0):
        s, tag = self.s, self.tags[k]
        x = x_mark(r=0.16).move_to(tag.get_corner(UR) + LEFT * 0.02 + DOWN * 0.02).set_z_index(12)
        s.play(Wiggle(tag, scale_value=1.05, rotation_angle=0.05 * TAU), FadeIn(x, scale=0.4), run_time=0.4 * rt)
        hx = self.home[k] + RIGHT * (tag.width / self.scale / 2 - 0.02) + UP * (tag.height / self.scale / 2 - 0.02)
        anims = [tag.animate.scale(1 / self.scale).move_to(self.home[k]).set_opacity(0.4), x.animate.move_to(hx),
                 self.ghost.animate.set_opacity(1)]
        if self.link is not None:
            anims.append(FadeOut(self.link))
        s.play(*anims, run_time=0.45 * rt)
        if self.link is not None:
            s.remove(self.link)
            self.link = None
        return x

    def fits(self, k):
        s, tag = self.s, self.tags[k]
        s.play(Flash(tag, color=C_REF, line_length=0.3, num_lines=14, flash_radius=1.2),
               self.slot.animate.set_stroke(C_REF), run_time=0.5)


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: where does the pointer point?
    def beat_hook(self, c):
        word = lat("there", 110 if not PORTRAIT else 92, color=C_WORD, weight=BOLD)
        q = lat("→ ?", 70 if not PORTRAIT else 60, color=INK, weight=BOLD)
        head = VGroup(word, q).arrange(RIGHT, buff=0.35)
        src = pill("¶4", C_WORD, 22)
        if PORTRAIT:
            head.move_to([L["cx"], 3.4, 0])
            src.next_to(head, UP, buff=0.45)
            spots = [np.array([L["cx"] - 1.65, 0.5, 0]), np.array([L["cx"] + 1.65, 0.5, 0])]
        else:
            head.move_to([0, 2.0, 0])
            src.next_to(head, LEFT, buff=0.4)
            spots = [np.array([-3.6, -0.7, 0]), np.array([3.6, -0.7, 0])]
        chips = [pill(t, INK, 36 if not PORTRAIT else 30) for t in ("the Salvation Army?", "the street?")]
        for ch, sp in zip(chips, spots):
            if ch.width > (3.0 if PORTRAIT else 5.6):
                ch.scale_to_fit_width(3.0 if PORTRAIT else 5.6)
            ch.move_to(sp)
        base = word.get_bottom() + DOWN * 0.15
        ang = ValueTracker(-PI / 2)
        reach = (spots[0] - base)
        rlen = np.linalg.norm(reach) - 0.8
        ptr = always_redraw(lambda: Arrow(base, base + rlen * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                                          buff=0, color=C_WORD, stroke_width=7, max_tip_length_to_length_ratio=0.12))
        self.sfx("whoosh", -8)
        self.play(FadeIn(head, shift=DOWN * 0.3), FadeIn(src), run_time=0.45)
        self.add(ang, ptr)
        a0 = np.arctan2(*(spots[0] - base)[1::-1])
        a1 = np.arctan2(*(spots[1] - base)[1::-1])
        c.until(self.at(c, "ሳልቬሽን"))
        self.sfx("pop", -10)
        self.play(ang.animate.set_value(a0), FadeIn(chips[0], scale=0.7), run_time=0.45)
        c.until(self.at(c, "ጎዳናውን"))
        self.sfx("pop", -10)
        self.play(ang.animate.set_value(a1), FadeIn(chips[1], scale=0.7), run_time=0.45)
        self.sfx("boing", -10)
        self.play(ang.animate.set_value(-PI / 2), Wiggle(q), run_time=max(1 / 30, min(0.8, c.left(0.7))))
        self.hook_grp = VGroup(head, src, *chips)
        self.hook_ptr = (ang, ptr)

    def end_hook(self, rt):
        ang, ptr = self.hook_ptr
        ptr.clear_updaters()
        self.play(FadeOut(self.hook_grp, shift=UP * 0.4), FadeOut(ptr), run_time=rt)
        self.remove(self.hook_grp, ptr, ang)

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

    # ------------------------------------------------------------------ the trap: places named in ¶3
    def beat_trap(self, c):
        self.qcard.save_state()
        A, B, C_, D = self.opts
        self.play(self.qcard.animate.scale(0.55).move_to([-3.45, 0.3, 0]), run_time=0.5)
        p3 = para_panel(self, "¶3", ["… volunteering at the Salvation Army", "and at a soup kitchen in Austin, Texas. …"],
                        20, C_TRAP, width=6.2)
        p4 = para_panel(self, "¶4", ["… and in the street is there", "because he/she wants to be. …"],
                        20, C_WORD, width=6.2)
        VGroup(p3, p4).arrange(DOWN, buff=0.9).move_to([3.6, 0.45, 0])
        g_there = phrase_glyphs(p4.lines, "there").set_color(C_WORD)
        self.sfx("whoosh", -12)
        self.play(FadeIn(p3, shift=LEFT * 0.3), FadeIn(p4, shift=LEFT * 0.3), run_time=0.5)
        self.play(Create(wbox(g_there, C_WORD)), run_time=0.3)
        c.until(self.at(c, "በአንቀጽ ሶስት"))
        g_army = phrase_glyphs(p3.lines, "at the Salvation Army")
        g_soup = phrase_glyphs(p3.lines, "at a soup kitchen")
        self.sfx("pop", -12)
        self.play(A[0].animate.set_stroke(C_TRAP, width=5), B[0].animate.set_stroke(C_TRAP, width=5),
                  C_.animate.set_opacity(0.35), D.animate.set_opacity(0.35),
                  g_army.animate.set_color(C_TRAP), g_soup.animate.set_color(C_TRAP),
                  Create(underline(g_army, C_TRAP, 4)), Create(underline(g_soup, C_TRAP, 4)), run_time=0.6)
        c.until(self.at(c, "ግን"))
        arr = CurvedArrow(g_there.get_top() + UP * 0.12, g_soup.get_bottom() + DOWN * 0.12,
                          angle=-PI / 4, color=C_TRAP, stroke_width=5)
        arr = DashedVMobject(arr, num_dashes=18)
        qm = lat("?", 72, color=C_TRAP, weight=BOLD).next_to(arr, RIGHT, buff=0.1)
        self.sfx("boing", -10)
        self.play(Create(arr), run_time=0.5)
        self.play(FadeIn(qm, scale=1.6), run_time=0.3)
        self.play(Wiggle(qm), run_time=max(1 / 30, min(0.8, c.left(0.7))))

    # ------------------------------------------------------------------ a reference word is a pointer
    def beat_pointer(self, c):
        self.clear(c.t(0.04))
        head = VGroup(pill("reference word", C_WORD, 26), am("= ጠቋሚ ቃል", 28, color=C_WORD, weight=BOLD))
        head.arrange(RIGHT, buff=0.3).move_to([0, 3.1, 0])
        tbl = table_icon(1.0).move_to([-3.6, 0.1, 0])
        keys = keys_icon(0.9).move_to(tbl.top.get_top() + UP * 1.6)
        self.sfx("whoosh", -12)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(tbl, shift=UP * 0.2), run_time=0.5)
        l1 = lat("The keys are on the table.", 36, weight=BOLD)
        l1.src = "The keys are on the table."
        l2 = lat("Leave them there.", 36, weight=BOLD)
        l2.src = "Leave them there."
        sent = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.75).move_to([2.6, 0.75, 0])
        g_tab = find_word(l1, "on the table")
        g_there = find_word(l2, "there")
        c.until(self.at(c, "ቁልፉ"))
        self.play(FadeIn(l1, shift=RIGHT * 0.2), FadeIn(keys), run_time=0.4)
        self.sfx("tick", -10)
        self.play(keys.animate.next_to(tbl.top, UP, buff=0.02), g_tab.animate.set_color(C_REF),
                  Create(underline(g_tab, C_REF)), run_time=0.5)
        c.until(self.at(c, "እዚያው ተወው"))
        self.play(FadeIn(l2, shift=RIGHT * 0.2), run_time=0.35)
        self.play(g_there.animate.set_color(C_WORD), Create(wbox(g_there, C_WORD)), run_time=0.35)
        c.until(self.at(c, "እዚያው፣ ጠረጴዛው"))
        arr = CurvedArrow(g_there.get_top() + UP * 0.12, g_tab.get_bottom() + DOWN * 0.2 + RIGHT * 0.3,
                          angle=PI / 3, color=C_WORD, stroke_width=6)
        glow = SurroundingRectangle(VGroup(tbl.top, keys), color=C_REF, buff=0.15, corner_radius=0.12, stroke_width=5)
        eq = VGroup(lat("there", 40, color=C_WORD, weight=BOLD), MathTex("=", font_size=64, color=INK),
                    lat("on the table", 40, color=C_REF, weight=BOLD)).arrange(RIGHT, buff=0.3)
        eq = plate(eq, C_REF).move_to([0, -1.85, 0])
        self.sfx("ding", -10)
        self.play(Create(arr), run_time=0.45)
        self.play(Create(glow), FadeIn(eq, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(eq[1][2], color=C_REF, scale_factor=1.1), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ ¶4: read backwards from "there"
    def build_p4(self):
        if PORTRAIT:
            rows = ["Not everyone who finds himself", "out of a job and", "in the street is there",
                    "because he/she wants to be."]
            p = para_panel(self, "¶4", rows, 26, C_WORD, width=L["max_w"], line_buff=0.5)
            p.move_to(L["cx"] * RIGHT).align_to(UP * 5.0, UP)
        else:
            rows = ["Let me qualify what I just said.", "Not everyone who finds himself out of a job",
                    "and in the street is there because he/she wants to be.", "Some are victims of tragic circumstances."]
            p = para_panel(self, "¶4", rows, 30, C_WORD, width=12.6, line_buff=0.5)
            p.move_to([0, 0, 0]).align_to(UP * 3.5, UP)
        return p

    def counter(self, tracker, pos, size=40):
        lab = lat("words back", 24, color=C_SCAN, weight=BOLD)
        num = self.readout("", tracker, "", decimals=0, color=C_SCAN, size=size)
        g = VGroup(lab, num).arrange(DOWN, buff=0.12)
        return plate(g, C_SCAN).move_to(pos)

    def scan_back(self, c, panel, cpos, marks):
        """box 'there', then hop back word by word with a live counter; mark 'in the street'. marks = tts markers for
        (start hopping, name the place)."""
        words = word_list(panel.lines)
        i = [k for k, w in enumerate(words) if w[0] == "there"][0]
        there = words[i][1]
        self.play(there.animate.set_color(C_WORD), Create(wbox(there, C_WORD)), run_time=0.4)
        tr = ValueTracker(0)
        cnt = self.counter(tr, cpos)
        cur = SurroundingRectangle(there, color=C_SCAN, buff=0.1, corner_radius=0.08, stroke_width=5)
        self.play(FadeIn(cnt, shift=UP * 0.2), Create(cur), run_time=0.4)
        c.until(self.at(c, marks[0]))
        for n in range(1, D_STREET + 1):
            tgt = SurroundingRectangle(words[i - n][1], color=C_SCAN, buff=0.1, corner_radius=0.08, stroke_width=5)
            self.sfx("tick", -12)
            self.play(Transform(cur, tgt), tr.animate.set_value(n), run_time=0.32)
        ref = VGroup(*[words[i - n][1] for n in (4, 3, 2)])
        c.until(self.at(c, marks[1]))
        arr = CurvedArrow(there.get_top() + UP * 0.1, ref.get_top() + UP * 0.1, angle=PI / 3, color=C_WORD,
                          stroke_width=6)
        self.sfx("ding", -10)
        self.play(ref.animate.set_color(C_REF), Transform(cur, SurroundingRectangle(ref, color=C_REF, buff=0.1,
                                                                                  corner_radius=0.08, stroke_width=5)),
                  Create(arr), run_time=0.6)
        self.ref_glyphs, self.there_glyphs, self.scan_cnt, self.scan_tr, self.scan_cur = ref, there, cnt, tr, cur
        return words, i

    def beat_scan(self, c):
        self.clear(c.t(0.04))
        p = self.build_p4()
        self.sfx("whoosh", -10)
        self.play(FadeIn(p, shift=UP * 0.3), run_time=0.5)
        self.p4 = p
        # one sentence: the other two dim, the sentence itself framed
        c.until(self.at(c, "በዚያው") - 0.3)
        sent = VGroup(p.lines[1], p.lines[2])
        frame = SurroundingRectangle(sent, color=C_SCAN, buff=0.14, corner_radius=0.1, stroke_width=2.5)
        lab = am("አንድ ዓረፍተ ነገር (one sentence)", 22, color=C_SCAN, weight=BOLD).next_to(frame, UP, buff=0.06)
        lab.align_to(frame, RIGHT)
        self.play(p.lines[0].animate.set_opacity(0.3), p.lines[3].animate.set_opacity(0.3), Create(frame),
                  FadeIn(lab), run_time=0.45)
        self.scan_back(c, p, np.array([-4.6, -1.85, 0]), ("አራት", "ኢን ዘ"))
        c.until(self.at(c, "በጎዳና"))
        eq = VGroup(lat("there", 34, color=C_WORD, weight=BOLD), MathTex("=", font_size=54, color=INK),
                    lat("in the street", 34, color=C_REF, weight=BOLD), am("(በጎዳና ላይ)", 30, color=C_REF, weight=BOLD))
        eq = plate(eq.arrange(RIGHT, buff=0.25), C_REF).move_to([2.2, -1.85, 0])
        self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.4)
        self.wait(max(1 / 30, min(0.4, c.left(0.5))))

    # ------------------------------------------------------------------ ¶3 places: 83 / 88 words back, the writer's
    def beat_far(self, c):
        for m in self.mobjects:
            m.clear_updaters()
        self.clear(c.t(0.04))
        p3 = para_panel(self, "¶3", ["… For the past two years I have worked with the homeless,",
                                     "volunteering at the Salvation Army and at a soup kitchen",
                                     "in Austin, Texas. …"], 24, C_TRAP, width=10.0, line_buff=0.22)
        p4 = para_panel(self, "¶4", ["Not everyone who finds himself out of a job",
                                     "and in the street is there because he/she wants to be."], 24, C_WORD,
                        width=10.0, line_buff=0.22)
        VGroup(p3, p4).arrange(DOWN, buff=0.45).move_to([-1.85, 0, 0]).align_to(UP * 3.5, UP)
        g_there = phrase_glyphs(p4.lines, "there").set_color(C_WORD)
        g_street = phrase_glyphs(p4.lines, "in the street").set_color(C_REF)
        tr = ValueTracker(D_STREET)
        cnt = self.counter(tr, np.array([5.15, 2.75, 0]), size=48)
        cur = SurroundingRectangle(g_street, color=C_SCAN, buff=0.08, corner_radius=0.08, stroke_width=5)
        self.sfx("whoosh", -10)
        self.play(FadeIn(p3, shift=DOWN * 0.2), FadeIn(p4, shift=UP * 0.2), FadeIn(cnt), Create(cur),
                  Create(wbox(g_there, C_WORD)), run_time=0.6)
        g_soup = phrase_glyphs(p3.lines, "at a soup kitchen")
        g_army = phrase_glyphs(p3.lines, "at the Salvation Army")
        c.until(self.at(c, "በአንቀጽ ሶስት"))
        self.sfx("whoosh", -12)
        self.play(Transform(cur, SurroundingRectangle(g_soup, color=C_SCAN, buff=0.08, corner_radius=0.08,
                                                      stroke_width=5)),
                  tr.animate.set_value(D_SOUP), g_soup.animate.set_color(C_TRAP), run_time=1.1, rate_func=linear)
        self.play(Transform(cur, SurroundingRectangle(g_army, color=C_SCAN, buff=0.08, corner_radius=0.08,
                                                      stroke_width=5)),
                  tr.animate.set_value(D_ARMY), g_army.animate.set_color(C_TRAP), run_time=0.5, rate_func=linear)
        # distance bars (real word counts)
        c.until(self.at(c, "ከሰማንያ"))
        x0, unit, y0 = 3.55, 3.2 / D_ARMY, 1.2
        bars = VGroup()
        for j, (lab, n, col) in enumerate((("in the street", D_STREET, C_REF), ("soup kitchen", D_SOUP, C_TRAP),
                                           ("Salvation Army", D_ARMY, C_TRAP))):
            y = y0 - j * 1.0
            t = lat(lab, 20, color=col, weight=BOLD).move_to([x0, y + 0.3, 0], aligned_edge=LEFT)
            b = Rectangle(width=max(0.06, unit * n), height=0.3, stroke_width=0, fill_color=col, fill_opacity=0.9)
            b.move_to([x0, y - 0.05, 0], aligned_edge=LEFT)
            num = lat(str(n), 22, color=col, weight=BOLD).next_to(b, RIGHT, buff=0.1)
            if j:
                num.move_to(b.get_right() + LEFT * 0.3)
                num.set_color(BG)
            bars.add(VGroup(t, b, num))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(g[0]), GrowFromEdge(g[1], LEFT), FadeIn(g[2]))
                                for g in bars], lag_ratio=0.3), run_time=1.0)
        c.until(self.at(c, "ጸሐፊው"))
        g_I = phrase_glyphs(p3.lines, "I")
        ring = Circle(radius=0.3, color=C_TRAP, stroke_width=4).move_to(g_I)
        wi = writer_icon(0.7)
        wl = am("I = ጸሐፊው (the writer) · የሰራባቸው ቦታዎች", 24, color=C_TRAP, weight=BOLD)
        VGroup(wi, wl).arrange(RIGHT, buff=0.25).move_to([p4.get_x(), p4.get_bottom()[1] - 0.6, 0])
        self.sfx("pop", -10)
        self.play(Create(ring), FadeIn(wi, scale=0.6), FadeIn(wl), Create(underline(g_soup, C_TRAP, 4)),
                  Create(underline(g_army, C_TRAP, 4)), run_time=0.6)
        self.wait(max(1 / 30, min(0.4, c.left(0.5))))

    # ------------------------------------------------------------------ substitution test
    def side_note(self, mobs, color):
        row = VGroup(*mobs).arrange(DOWN if not PORTRAIT else RIGHT, buff=0.18)
        lim = (L["max_w"] - 0.6) if PORTRAIT else 4.6
        if row.width > lim:
            row.scale_to_fit_width(lim)
        return plate(row, color).move_to(self.mach.side_pos)

    def beat_swapAB(self, c):
        for m in self.mobjects:
            m.clear_updaters()
        self.clear(c.t(0.04))
        m = Machine(self)
        self.mach = m
        m.build(1.3)
        c.until(self.at(c, "ኤ ወይም"))
        m.drop_in("B")
        c.until(self.at(c, "ዓረፍተ"))
        m.show_link(False)
        note = self.side_note([VGroup(lat("¶3", 26, color=C_TRAP, weight=BOLD), writer_icon(0.55)).arrange(RIGHT, buff=0.2),
                               am("የጸሐፊው (I) የስራ ቦታ", 26, color=C_TRAP, weight=BOLD),
                               lat("≠ the place in this sentence", 22, color=INK, weight=BOLD)], C_TRAP)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ወደ ሌላ"))
        self.xs = VGroup(m.bounce("B", rt=0.8))
        m.drop_in("A", rt=0.8)
        m.show_link(False, rt=0.4)
        c.until(self.at(c, "አይገጥምም"))
        self.xs.add(m.bounce("A", rt=0.8))
        self.side = note

    def beat_swapD(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("D")
        c.until(self.at(c, "በአንቀጽ ሁለት") - 0.2)
        note = self.side_note([lat("¶2  “the courts blame …”", 24, color=C_COURT, weight=BOLD),
                               am("የሚወቅሱ ተቋማት (who blames)", 24, color=INK, weight=BOLD),
                               am("ሰዎቹ ያሉበት ቦታ አይደለም", 24, color=INK, weight=BOLD)], C_COURT)
        note[1][1].set_opacity(0)
        note[1][2].set_opacity(0)
        self.play(FadeIn(note[0]), FadeIn(note[1][0], shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "እዚያም"))
        self.play(note[1][1].animate.set_opacity(1), run_time=0.35)
        c.until(self.at(c, "ሰዎቹ"))
        self.play(note[1][2].animate.set_opacity(1), run_time=0.3)
        m.show_link(False, rt=0.4)
        self.xs.add(m.bounce("D", rt=0.8))
        self.side = note

    def beat_swapC(self, c):
        m = self.mach
        self.drop(self.side, rt=0.25)
        m.drop_in("C")
        c.until(self.at(c, "ትርጉሙ"))
        m.show_link(True)
        m.fits("C")
        ok = check_mark(r=0.22).next_to(m.link[1], RIGHT if not PORTRAIT else DOWN, buff=0.15).set_z_index(15)
        self.play(FadeIn(ok, scale=0.4), run_time=0.3)
        c.until(self.at(c, "ጎዳና ላይ ያለ"))
        note = self.side_note([VGroup(lat("there", 28, color=C_WORD, weight=BOLD), MathTex("=", font_size=44, color=INK),
                                      lat("in the street", 28, color=C_REF, weight=BOLD)).arrange(RIGHT, buff=0.2),
                               am("ትርጉሙ አይቀየርም ✓", 26, color=C_REF, weight=BOLD)], C_REF)
        self.sfx("sparkle", -10)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(m.street, color=C_REF, scale_factor=1), Indicate(m.tags["C"], color=C_REF, scale_factor=1),
                  run_time=max(1 / 30, min(0.7, c.left(0.6))))

    # ------------------------------------------------------------------ exam tip
    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        words = pill("there · it · they · this", C_WORD, 30)
        n1 = lat("1", 30, color=C_SCAN, weight=BOLD)
        back = Arrow(RIGHT, LEFT, color=C_SCAN, stroke_width=6).scale(0.55)
        s1 = am("በዚያው ዓረፍተ ነገር ወደ ኋላ ፈልጉ", 32, weight=BOLD, color=C_SCAN)
        row1 = VGroup(n1, s1, back).arrange(RIGHT, buff=0.3)
        n2 = lat("2", 30, color=C_REF, weight=BOLD)
        slot = VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.1, width=1.3, height=0.55, stroke_color=C_WORD,
                                                      stroke_width=3), num_dashes=20), lat("?", 28, color=C_WORD, weight=BOLD))
        s2 = am("መልሱን በቦታው አስገብታችሁ ፈትሹ", 32, weight=BOLD, color=C_REF)
        row2 = VGroup(n2, s2, slot).arrange(RIGHT, buff=0.3)
        steps = VGroup(row1, row2).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        content = VGroup(head, words, steps).arrange(DOWN, buff=0.45)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(UP * 0.4)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        c.until(self.at(c, "እንደ ዜር"))
        self.play(FadeIn(words, scale=0.8), run_time=0.4)
        c.until(self.at(c, "በዚያው"))
        self.play(FadeIn(row1, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ከዚያ"))
        self.sfx("pop", -12)
        self.play(FadeIn(row2, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(slot, color=C_REF, scale_factor=1.1), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ TikTok beats
    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 44, weight=BOLD, color=C_ACC)
        q = pill("there · it · they", C_WORD, 32)
        arr = Arrow(UP, DOWN, color=C_ACC, stroke_width=6).scale(0.4)
        ask = VGroup(am("በዚያው ዓረፍተ ነገር", 34, weight=BOLD, color=C_SCAN),
                     am("ወደ ኋላ ፈልጉ", 34, weight=BOLD, color=C_SCAN)).arrange(DOWN, buff=0.15)
        back = Arrow(RIGHT, LEFT, color=C_SCAN, stroke_width=6).scale(0.5)
        row1 = VGroup(q, arr, ask, back).arrange(DOWN, buff=0.22)
        content = VGroup(head, row1).arrange(DOWN, buff=0.45)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.2)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.45)
        self.play(FadeIn(q, scale=0.8), GrowArrow(arr), run_time=0.4)
        self.play(FadeIn(ask, shift=UP * 0.2), GrowArrow(back), run_time=0.5)
        self.play(back.animate.shift(LEFT * 0.3), rate_func=there_and_back, run_time=max(1 / 30, min(0.6, c.left(0.6))))

    def beat_tt_scan(self, c):
        p = self.build_p4()
        self.sfx("whoosh", -10)
        self.play(FadeIn(p, shift=UP * 0.3), run_time=0.4)
        cpos = np.array([L["cx"] - 1.6, p.get_bottom()[1] - 0.85, 0])
        self.scan_back(c, p, cpos, ("አራት", "በጎዳና"))
        eq = VGroup(lat("there", 28, color=C_WORD, weight=BOLD), MathTex("=", font_size=44, color=INK),
                    lat("in the street", 28, color=C_REF, weight=BOLD)).arrange(RIGHT, buff=0.18)
        eq = plate(eq, C_REF)
        eq.next_to(self.scan_cnt, RIGHT, buff=0.25)
        if eq.get_right()[0] > L["cx"] + L["max_w"] / 2:
            eq.scale_to_fit_width(L["cx"] + L["max_w"] / 2 - eq.get_left()[0])
        self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ሌሎቹ"))
        far = VGroup(lat("¶3", 24, color=C_TRAP, weight=BOLD),
                     lat("soup kitchen · Salvation Army", 22, color=C_TRAP, weight=BOLD),
                     VGroup(lat("83 / 88", 26, color=C_TRAP, weight=BOLD), lat("words back", 20, color=C_TRAP))
                     .arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12)
        far = plate(far, C_TRAP).next_to(self.scan_cnt, DOWN, buff=0.4).set_x(L["cx"])
        if far.width > L["max_w"]:
            far.scale_to_fit_width(L["max_w"])
        self.sfx("pop", -10)
        self.play(FadeIn(far, shift=UP * 0.2), run_time=0.4)
        self.play(Wiggle(far), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    def beat_tt_test(self, c):
        m = Machine(self)
        self.mach = m
        m.build(0.8)
        c.until(self.at(c, "ሌሎቹ") - 0.4)
        for k in ("A", "B", "D"):
            m.drop_in(k, rt=0.55)
            m.show_link(False, rt=0.25)
            m.bounce(k, rt=0.55)
        c.until(self.at(c, "በጎዳና") - 0.1)
        m.drop_in("C", rt=0.7)
        m.show_link(True, rt=0.35)
        m.fits("C")
        self.play(Indicate(m.street, color=C_REF, scale_factor=1), run_time=max(1 / 30, min(0.5, c.left(0.6))))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": False, "C": True, "D": False}
WHY = {"A": "¶3 · the writer's place",
       "B": "¶3 · the writer's place",
       "D": "¶4 ውስጥ የለም (not in ¶4)"}
HL = ("there",)


# =============================================================== YouTube 16:9
class YouTube(Q07):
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
            box = VGroup(*[wbox(g, C_WORD) for g in self.q_hl])
            self.play(Create(box), run_time=c.t(0.1))
            self.play(Wiggle(box), run_time=c.left(0.5))
            self.play(FadeOut(box), run_time=0.2)
        with self.cue("optAB", subtitle=False) as c:   # options are on screen
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("rule") as c:
            self.beat_pointer(c)
        with self.cue("scan") as c:
            self.beat_scan(c)
        with self.cue("far") as c:
            self.beat_far(c)
        with self.cue("swapAB") as c:
            self.beat_swapAB(c)
        with self.cue("swapD") as c:
            self.beat_swapD(c)
        with self.cue("swapC") as c:
            self.beat_swapC(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["there = የተነገረ ቦታ (reference)",
                                "በዚያው ዓረፍተ ነገር ወደ ኋላ ፈልጉ",
                                "¶4 ላይ there = in the street"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "ጥያቄ 8 · 'so' (¶6) ምንን ያመለክታል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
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
            box = VGroup(*[wbox(g, C_WORD) for g in self.q_hl])
            self.play(Create(box), run_time=0.3)
            self.play(Wiggle(box), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_scan") as c:
            self.clear(0.3)
            self.beat_tt_scan(c)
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
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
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
