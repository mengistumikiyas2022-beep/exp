"""2017 E.C. English · Question 8 — what does "so" in ¶6 refer to: answer D ("homeless").

What the animation shows:
    * hook: "so → ?" with a pointer swinging between two plain white chips, "every person?" and "homeless?".
    * the trap: the ¶6 sentence with "every person" (orange) as the nearest noun to "so", a short back-arrow.
    * how "so" works: "I am tired, and he is so too." — an arrow from "so" back to the adjective "tired", then "so"
      is swapped for "tired" and the sentence still means the same.
    * the PATTERN: ¶6's sentence lifted into a 2 × 2 grid — temporarily | homeless / chronically | so: two adverbs
      (blue) on one adjective (teal); "so" sits right under "homeless".
    * a SUBSTITUTION MACHINE: "…there are many who are chronically [ ]." — C "every person" drops in → nonsense ✗;
      D "homeless" drops in → clear ✓.
    * the next sentence confirms: "these homeless are content to remain as they are" — linked back to "so".
    * why the others fail: chips in the option rows (A, B only come later as causes; C is a noun, not a description).
Colours: "so" yellow · the referent "homeless" teal · the adverbs temporarily / chronically blue · the trap
"every person" orange · the later causes (begging, drug addiction) rose.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_SO = C_ACC          # "so"                         -> yellow
C_REF = "#2DD4BF"     # the referent "homeless"      -> teal
C_ADV = "#38BDF8"     # temporarily / chronically    -> blue
C_TRAP = "#FB923C"    # "every person"               -> orange
C_CAUSE = "#FB7185"   # begging / drug addiction     -> rose
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"'so'|\bso\b", C_SO), (r"temporarily|chronically", C_ADV), (r"every person", C_TRAP)]

VERDICT = {"A": False, "B": False, "C": False, "D": True}
S1 = "“For every person temporarily homeless, though there are many who are chronically so.”"
S2 = "“… these homeless are content to remain as they are.”"


def pill(text, color, size=24, fill=BG, maker=lat):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.26, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, t.move_to(box))


def wbox(g, color, sw=4, buff=0.07):
    return SurroundingRectangle(g, color=color, buff=buff, corner_radius=0.06, stroke_width=sw)


def glyphs(lines, phrase):
    for ln in lines:
        g = find_word(ln, phrase)
        if g is not None:
            return g
    # phrase wrapped over a line break: collect it word by word
    hits = [g for w in phrase.split() for g in (find_word(ln, w) for ln in lines) if g is not None]
    return VGroup(*hits) if hits else None


def panel(scene, tag, text, size, width, color=DIM, line_buff=0.22):
    lines = wrap(text, width, size, weight=BOLD, line_buff=line_buff)
    tg = scene.badge(tag, color=C_SO, size=18)
    inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    box = RoundedRectangle(corner_radius=0.18, width=max(width, lines.width) + 0.7, height=inner.height + 0.5,
                           stroke_color=color, stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
    inner.move_to(box)
    g = VGroup(box, inner)
    g.lines, g.box = lines, box
    return g


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    # ------------------------------------------------------------------ hook: where does "so" point?
    def beat_hook(self, c):
        word = lat("so", 130 if not PORTRAIT else 110, color=C_SO, weight=BOLD)
        q = lat("→ ?", 76 if not PORTRAIT else 64, color=INK, weight=BOLD)
        head = VGroup(word, q).arrange(RIGHT, buff=0.35)
        src = pill("¶6", C_SO, 22)
        if PORTRAIT:
            head.move_to([L["cx"], 3.4, 0])
            src.next_to(head, UP, buff=0.45)
            spots = [np.array([L["cx"] - 1.65, 0.4, 0]), np.array([L["cx"] + 1.65, 0.4, 0])]
        else:
            head.move_to([0, 2.0, 0])
            src.next_to(head, LEFT, buff=0.4)
            spots = [np.array([-3.6, -0.8, 0]), np.array([3.6, -0.8, 0])]
        chips = [pill(t, INK, 40 if not PORTRAIT else 32) for t in ("every person?", "homeless?")]
        for ch, sp in zip(chips, spots):
            if ch.width > (3.0 if PORTRAIT else 5.6):
                ch.scale_to_fit_width(3.0 if PORTRAIT else 5.6)
            ch.move_to(sp)
        base = word.get_bottom() + DOWN * 0.15
        ang = ValueTracker(-PI / 2)
        rlen = np.linalg.norm(spots[0] - base) - 0.8
        ptr = always_redraw(lambda: Arrow(base, base + rlen * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                                          buff=0, color=C_SO, stroke_width=7, max_tip_length_to_length_ratio=0.12))
        self.sfx("whoosh", -8)
        self.play(FadeIn(head, shift=DOWN * 0.3), FadeIn(src), run_time=0.5)
        self.add(ang, ptr)
        a0 = np.arctan2(*(spots[0] - base)[1::-1])
        a1 = np.arctan2(*(spots[1] - base)[1::-1])
        self.until_at(c, "እያንዳንዱን", 0.2)
        self.sfx("pop", -10)
        self.play(ang.animate.set_value(a0), FadeIn(chips[0], scale=0.7), run_time=0.45)
        self.until_at(c, "ቤት አልባ", 0.2)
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

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("so",))
        for g in self.q_hl:
            g.set_color(C_SO)

    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.35))
        self.until_at(c, "ሶ የሚለው", 0.2)
        box = VGroup(*[wbox(g, C_SO) for g in self.q_hl])
        self.play(Create(box), run_time=0.4)
        self.play(Wiggle(box), run_time=max(0.3, c.left(0.5)))
        self.play(FadeOut(box), run_time=0.2)

    def beat_opts(self, c, start, marks):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.15)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: the nearest noun
    def beat_trap(self, c):
        self.qcard.save_state()
        self.play(self.qcard.animate.scale(0.55).move_to([-3.6, 0.35, 0]), run_time=0.5)
        cc = self.opts[2]
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 3)], cc[0].animate.set_stroke(C_TRAP, width=5),
                  run_time=0.3)
        p = panel(self, "¶6", S1, 26, 5.6).move_to([3.55, 0.6, 0])
        ep, so = glyphs(p.lines, "every person"), glyphs(p.lines, "so")
        so_all = find_all(p.lines[-1], "so")
        so = so_all[-1] if len(so_all) else so
        self.play(FadeIn(p, shift=LEFT * 0.3), run_time=0.6)
        so.set_color(C_SO)
        self.play(Create(wbox(so, C_SO)), run_time=0.3)
        self.until_at(c, "እያንዳንዱ", 0.2)
        arc = CurvedArrow(so.get_bottom() + DOWN * 0.1, ep.get_bottom() + DOWN * 0.1, angle=-PI / 3, color=C_TRAP,
                          stroke_width=5, tip_length=0.2)
        lab = pill("nearest noun?", C_TRAP, 22).next_to(p, DOWN, buff=0.3)
        self.sfx("whoosh", -12)
        self.play(ep.animate.set_color(C_TRAP), Create(arc), run_time=0.8)
        self.play(FadeIn(lab, shift=UP * 0.2), Create(wbox(ep, C_TRAP)), run_time=0.5)
        self.until_at(c, "ብዙዎች", 0.2)
        self.play(Wiggle(cc[2]), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ ¶6, first sentence
    def beat_sentence(self, c):
        p = panel(self, "¶6 · sentence 1", S1, 40, 11.2).move_to([0, 0.5, 0])
        fit(p, L["max_w"])
        self.play(FadeIn(p.box), FadeIn(p[1][0]), run_time=0.4)
        self.until_at(c, "ለጊዜው", 0.6)
        self.play(AddTextLetterByLetter(p.lines[0]), run_time=1.2)
        for ln in p.lines[1:]:
            self.play(AddTextLetterByLetter(ln), run_time=1.2)
        so = find_all(p.lines[-1], "so")[-1]
        self.until_at(c, "ሶ የሆኑ", 0.2)
        self.sfx("pop", -10)
        self.play(so.animate.set_color(C_SO), Create(wbox(so, C_SO, sw=5)), run_time=0.5)
        self.play(Indicate(so, color=C_SO, scale_factor=1.0), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ how "so" works: I am tired, and he is so too
    def beat_rule(self, c):
        s = 48
        ex = wrap("I am tired, and he is so too.", 12, s, weight=BOLD)
        ex.move_to([0, 1.5, 0])
        ln = ex[0]
        tired, so = find_word(ln, "tired"), find_word(ln, "so")
        self.play(AddTextLetterByLetter(ln), run_time=1.2)
        self.sfx("pop", -12)
        self.play(so.animate.set_color(C_SO), Create(wbox(so, C_SO)), run_time=0.4)
        self.until_at(c, "ገላጭ", 0.3)
        arc = CurvedArrow(so.get_top() + UP * 0.12, tired.get_top() + UP * 0.12, angle=PI / 2.5, color=C_SO,
                          stroke_width=6, tip_length=0.22)
        tag = pill("adjective (ቅጽል)", C_REF, 26, maker=am).next_to(tired, DOWN, buff=0.4)
        self.sfx("whoosh", -12)
        self.play(Create(arc), tired.animate.set_color(C_REF), run_time=0.8)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.4)
        self.until_at(c, "እንደዚያው፣", 0.4)
        swap = wrap("he is tired too.", 12, s, weight=BOLD)[0].move_to([1.8, -0.8, 0])
        t2 = find_word(swap, "tired")
        t2.set_color(C_REF)
        eq = lat("so = tired", 40, color=C_SO, weight=BOLD)
        eq.next_to(swap, LEFT, buff=0.9)
        find_word(eq, "tired").set_color(C_REF)
        ok = check_mark(r=0.26).next_to(swap, RIGHT, buff=0.3)
        self.play(TransformFromCopy(so, eq), run_time=0.6)
        self.play(FadeIn(swap, shift=UP * 0.2), run_time=0.5)
        self.sfx("ding", -12)
        self.play(FadeIn(ok, scale=0.6), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the pattern grid
    def build_grid(self, y):
        s = 54 if not PORTRAIT else 44
        cells = [[lat("temporarily", s, color=C_ADV, weight=BOLD), lat("homeless", s, color=INK, weight=BOLD)],
                 [lat("chronically", s, color=C_ADV, weight=BOLD), lat("so", s, color=C_SO, weight=BOLD)]]
        rows = VGroup()
        for i, (a, b) in enumerate(cells):
            yy = y - i * (1.15 if not PORTRAIT else 1.1)
            a.move_to([-0.25, yy, 0], aligned_edge=RIGHT)
            b.move_to([0.25, yy, 0], aligned_edge=LEFT)
            rows.add(VGroup(a, b))
        rows.shift(RIGHT * (L["cx"] - rows.get_x()))
        if rows.width > L["max_w"] - 0.4:
            rows.scale_to_fit_width(L["max_w"] - 0.4)
        heads = VGroup(lat("adverb", 26, color=C_ADV, weight=BOLD).next_to(cells[0][0], UP, buff=0.35),
                       lat("adjective", 26, color=C_REF, weight=BOLD).next_to(cells[0][1], UP, buff=0.35)
                       .align_to(cells[0][1], LEFT))
        return rows, heads

    def beat_pattern(self, c):
        if PORTRAIT:
            p = panel(self, "¶6", S1, 36, 6.2).move_to([L["cx"], 3.95, 0])
            y = 0.75
        else:
            p = panel(self, "¶6", S1, 32, 11.0).move_to([0, 2.45, 0])
            y = -0.05
        fit(p, L["max_w"])
        find_all(p.lines[-1], "so")[-1].set_color(C_SO)
        self.play(FadeIn(p, shift=DOWN * 0.2), run_time=0.6)
        self.para = p
        p = self.para
        tmp, chro = glyphs(p.lines, "temporarily"), glyphs(p.lines, "chronically")
        hom = glyphs(p.lines, "homeless")
        self.until_at(c, "ለጊዜው", 0.3)
        self.play(tmp.animate.set_color(C_ADV), chro.animate.set_color(C_ADV), Create(wbox(tmp, C_ADV)),
                  Create(wbox(chro, C_ADV)), run_time=0.6)
        rows, heads = self.build_grid(y)
        self.play(TransformFromCopy(tmp, rows[0][0]), TransformFromCopy(hom, rows[0][1]), run_time=0.7)
        self.play(TransformFromCopy(chro, rows[1][0]), TransformFromCopy(find_all(p.lines[-1], "so")[-1], rows[1][1]),
                  FadeIn(heads[0]), run_time=0.7)
        self.until_at(c, "ቅጽል", 0.3)
        col = SurroundingRectangle(VGroup(rows[0][1], rows[1][1]), color=C_REF, buff=0.2, corner_radius=0.14)
        up = Arrow(rows[1][1].get_top(), rows[0][1].get_bottom(), buff=0.06, color=C_SO, stroke_width=6,
                   max_tip_length_to_length_ratio=0.35)
        self.play(Create(col), FadeIn(heads[1]), run_time=0.5)
        self.until_at(c, "ቤት አልባ", 0.3)
        self.sfx("ding", -12)
        self.play(rows[0][1].animate.set_color(C_REF), hom.animate.set_color(C_REF), GrowArrow(up),
                  run_time=max(0.4, min(0.8, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ the substitution machine
    def build_machine(self):
        sz = 44 if not PORTRAIT else 42
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=3.6 if not PORTRAIT else 3.2, height=0.8,
                                               stroke_color=C_SO, stroke_width=3.5), num_dashes=36)
        ghost = lat("so", sz, color=C_SO, weight=BOLD).move_to(slot)
        dot = lat(".”", sz, weight=BOLD)
        if PORTRAIT:
            l1 = lat("“… there are many who", sz, weight=BOLD)
            l2 = VGroup(lat("are chronically", sz, weight=BOLD), VGroup(slot, ghost), dot).arrange(RIGHT, buff=0.15)
            dot.align_to(l2[0], DOWN)
            sent = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        else:
            pre = lat("“… there are many who are chronically", sz, weight=BOLD)
            sent = VGroup(pre, VGroup(slot, ghost), dot).arrange(RIGHT, buff=0.18)
            dot.align_to(pre, DOWN)
        box = RoundedRectangle(corner_radius=0.18, width=sent.width + 0.8, height=sent.height + 0.9, stroke_color=DIM,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1)
        sent.move_to(box)
        tg = self.badge("¶6", color=C_SO, size=16).move_to(box.get_corner(UL) + RIGHT * 0.45 + DOWN * 0.02)
        card = VGroup(box, sent, tg)
        fit(card, L["max_w"])
        card.move_to([L["cx"], 3.4 if PORTRAIT else 1.7, 0])
        ts = 34 if not PORTRAIT else 34
        tags, words = VGroup(), []
        for letter, word in (("C", "every person"), ("D", "homeless")):
            w = lat(word, ts, weight=BOLD)
            row = VGroup(lat(letter, ts, color=C_ACCENT, weight=BOLD), w).arrange(RIGHT, buff=0.25)
            box = RoundedRectangle(corner_radius=0.12, width=row.width + 0.4, height=row.height + 0.3,
                                   stroke_color=INK, stroke_width=3, fill_color=BG, fill_opacity=0.96)
            tags.add(VGroup(box, row.move_to(box)))
            words.append(w)
        tags.arrange(RIGHT, buff=0.8)
        fit(tags, L["max_w"])
        tags.next_to(card, DOWN, buff=1.5).set_x(L["cx"])
        self.mach = dict(card=card, slot=slot, ghost=ghost, tags=tags, words=words)
        return card, tags

    def drop_in(self, k, ok, rt=0.8):
        m = self.mach
        tag = m["tags"][k]
        word = m["words"][k].copy()
        tgt = word.copy().set_color(C_REF if ok else C_TRAP)
        if tgt.width > m["slot"].width - 0.2:
            tgt.scale_to_fit_width(m["slot"].width - 0.2)
        tgt.move_to(m["slot"])
        anims = [] if m.get("ghost_gone") else [m["ghost"].animate.set_opacity(0)]   # part of the card: fade in place
        m["ghost_gone"] = True
        old = m.get("in")
        if old is not None:
            anims.append(FadeOut(old, shift=DOWN * 0.4))
        self.sfx("whoosh", -12)
        self.play(*anims, Transform(word, tgt), tag.animate.set_opacity(0.35), run_time=rt)
        m["in"] = word
        mark = check_mark(r=0.3) if ok else x_mark(r=0.3)
        txt = am("ትርጉሙ ግልጽ ነው" if ok else "ትርጉም የለውም", 36,
                 color=C_GOOD if ok else C_BAD, weight=BOLD)
        res = VGroup(mark, txt).arrange(RIGHT, buff=0.25).next_to(m["card"][0], DOWN, buff=0.3)
        old_res = m.get("res")
        self.sfx("ding" if ok else "wrong", -12)
        self.play(*([FadeOut(old_res)] if old_res is not None else []), FadeIn(res, scale=0.8),
                  m["slot"].animate.set_color(C_GOOD if ok else C_BAD), run_time=0.45)
        if not ok:
            self.play(Wiggle(m["card"][1]), run_time=0.6)
        m["res"] = res

    def beat_swapC(self, c):
        card, tags = self.build_machine()
        out = [m for m in self.mobjects if m is not self._sub]
        for m in out:
            m.suspend_updating()
        self.play(*[FadeOut(m) for m in out], run_time=0.4)
        self.remove(*out)
        self.play(FadeIn(card, shift=DOWN * 0.2), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.3), run_time=0.6)
        self.until_at(c, "ለረጅም", 0.6)
        self.drop_in(0, False)
        self.tail(c)

    def beat_swapD(self, c):
        self.until_at(c, "ለረጅም", 0.6)
        self.drop_in(1, True)
        self.until_at(c, "ትርጉሙ", 0.2)
        self.play(Circumscribe(self.mach["card"][1], color=C_GOOD), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the next sentence confirms
    def beat_confirm(self, c):
        self.clear(0.35)
        p1 = panel(self, "¶6 · 1", S1, 32, 11.0).move_to([0, 2.0, 0])
        so = find_all(p1.lines[-1], "so")[-1]
        so.set_color(C_SO)
        hom = glyphs(p1.lines, "homeless")
        hom.set_color(C_REF)
        p2 = panel(self, "¶6 · 2", S2, 36, 11.0).move_to([0, -0.7, 0])
        th = glyphs(p2.lines, "these homeless")
        self.play(FadeIn(p1, shift=DOWN * 0.2), run_time=0.5)
        self.until_at(c, "ቀጣዩ", 0.2)
        self.play(FadeIn(p2, shift=UP * 0.2), run_time=0.6)
        self.until_at(c, "እነዚህ", 0.2)
        self.sfx("pop", -12)
        self.play(th.animate.set_color(C_REF), Create(wbox(th, C_REF, sw=5)), run_time=0.5)
        arc = CurvedArrow(th.get_top() + UP * 0.1, so.get_bottom() + DOWN * 0.1, angle=-PI / 4, color=C_REF,
                          stroke_width=6, tip_length=0.22)
        eq = pill("so = homeless", C_REF, 32).next_to(p2, DOWN, buff=0.35)
        self.play(Create(arc), run_time=0.7)
        self.play(FadeIn(eq, shift=DOWN * 0.15), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_why(self, c):
        s = 24 if not PORTRAIT else 22
        items = [(0, "ለማኝ", [lat("begging", s, color=C_CAUSE, weight=BOLD), am("→ ከ 'so' በኋላ", s, weight=BOLD)]),
                 (1, "የዕፅ", [lat("drug addiction", s, color=C_CAUSE, weight=BOLD), am("→ ከ 'so' በኋላ", s, weight=BOLD)]),
                 (2, "ሶ ወደ", [lat("noun", s, color=C_TRAP, weight=BOLD), am("≠ ቅጽል", s, weight=BOLD)])]
        for i, mk, parts in items:
            c.until(self.at(c, mk) if i else 0.3)
            ch = self.row_chip(i, parts, C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(am("1.", 34, weight=BOLD), lat("so · do so · not so", 36, color=C_SO, weight=BOLD),
                    am("→ ተተኪ ቃል", 34, weight=BOLD)).arrange(RIGHT, buff=0.22)
        l2 = VGroup(am("2. ← ቀደም ብሎ የተነገረውን", 34, weight=BOLD), lat("adjective", 36, color=C_REF, weight=BOLD),
                    am("ፈልጉ", 34, weight=BOLD)).arrange(RIGHT, buff=0.18)
        l3 = VGroup(am("3. በቦታው አስገብታችሁ ፈትሹ", 34, weight=BOLD), check_mark(r=0.22)).arrange(RIGHT, buff=0.25)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        self.until_at(c, "ሶ ሲመጣ", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ቀደም", 0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከዚያ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_ACC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        l1 = VGroup(lat("so", 64, color=C_SO, weight=BOLD), am("= ገላጭ ቃል (adjective)", 36, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        l2 = VGroup(lat("chronically", 34, color=C_ADV, weight=BOLD), lat("so", 34, color=C_SO, weight=BOLD),
                    lat("→", 34, weight=BOLD), lat("homeless", 34, color=C_REF, weight=BOLD)).arrange(RIGHT, buff=0.2)
        content = VGroup(head, l1, l2).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.15))
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=c.t(0.2))
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=max(0.2, min(0.6, c.left(0.5))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c.t(0.08))
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("optAB", subtitle=False) as c:   # options are on screen
            self.beat_opts(c, 0, ("ኤ፣", "ቢ፣"))
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, 2, ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("sentence") as c:
            self.clear(c.t(0.04))
            self.beat_sentence(c)
        with self.cue("rule") as c:
            self.clear(c.t(0.04))
            self.beat_rule(c)
        with self.cue("pattern") as c:
            self.clear(0.3)
            self.beat_pattern(c)
        with self.cue("swapC") as c:
            self.beat_swapC(c)
        with self.cue("swapD") as c:
            self.beat_swapD(c)
        with self.cue("confirm") as c:
            self.beat_confirm(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.qcard.restore()
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["temporarily homeless ↔ chronically so",
                                "so = homeless (ቅጽል)",
                                "መልሱ D · homeless"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "ለቤት አልባነት ተጠያቂው ማነው?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.end_hook(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            box = VGroup(*[wbox(g, C_SO) for g in self.q_hl])
            self.play(Create(box), run_time=0.3)
            self.play(Wiggle(box), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("pattern") as c:
            self.clear(0.3)
            self.beat_pattern(c)
        with self.cue("tt_test") as c:
            card, tags = self.build_machine()
            out = [m for m in self.mobjects if m is not self._sub]
            self.play(*[FadeOut(m) for m in out], run_time=0.3)
            self.remove(*out)
            self.play(FadeIn(card, shift=DOWN * 0.2), LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags],
                                                                  lag_ratio=0.3), run_time=0.6)
            self.until_at(c, "ለረጅም ጊዜ ቤት", 0.5)
            self.drop_in(1, True, rt=0.6)
            self.until_at(c, "እያንዳንዱ", 0.8)
            self.drop_in(0, False, rt=0.6)
            self.tail(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 9", 60, weight=BOLD, color=C_ACCENT)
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
