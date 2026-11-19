"""2017 E.C. English · Question 1 — reading comprehension, "true according to paragraph 4" (homelessness passage).

Technique animated: FIND THE EVIDENCE
    1. mark the key words of each option (yellow)
    2. find them in the paragraph and link them: real support = green, contradiction / not in the text = red
    3. distrust absolute words ("None", "Everyone", "right away") and cross them out.
On-screen paragraph text is a short verbatim excerpt of paragraph 4 (full passage: passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import qa_kit  # noqa: E402


class _NoLigText(Text):
    """find_word() counts characters, but Pango merges 'fi'/'fl'/'ff' into one glyph, which shifts every
    highlight after a ligature ("fleeing", "finds"). Turn ligatures off for this episode's text."""
    def __init__(self, *a, **kw):
        kw.setdefault("disable_ligatures", True)
        super().__init__(*a, **kw)


def _find_word(line, word):
    """find_word() for ligature-free Text: there every character, spaces included, is one submobject."""
    src = getattr(line, "src", line.text)
    i = src.find(word)
    while i >= 0:
        before = src[i - 1] if i > 0 else " "
        after = src[i + len(word)] if i + len(word) < len(src) else " "
        if not before.isalpha() and not after.isalpha():
            return line[i:i + len(word)]
        i = src.find(word, i + 1)
    return None


qa_kit.Text = _NoLigText      # qa_kit.lat / wrap look Text up in their module globals
qa_kit.find_word = _find_word  # ... and build_question / phrase look find_word up there too
find_word = _find_word

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_KEY = C_ACC          # a key word we are looking at — yellow
C_EVID = C_GOOD        # supported by the paragraph — green
C_PAPER = "#161B26"

PARA = ("Not everyone who finds himself out of a job and in the street is there because he/she wants to be. "
        "Some are victims of tragic circumstances. … the woman who fled a good job in another city "
        "to escape an abusive husband; … These people deserve every effort to help them back on their feet.")
PARA_KEEP = ("Not everyone", "out of a job", "victims of tragic circumstances", "the woman who fled",
             "an abusive husband", "These people deserve every effort to help")
OPT_KEEP = ("victims of circumstances", "deserve help", "A woman fleeing an abusive husband", "right away",
            "out of a job", "None", "Everyone")

if PORTRAIT:
    LAY = dict(p_size=23, o_size=22, p_top=5.0, w=6.3)
else:
    LAY = dict(p_size=23, o_size=21, p_top=3.85, w=13.5)


# ------------------------------------------------------------------ helpers
def pwrap(text, width, size, keep=(), color=INK, line_buff=0.14, weight=NORMAL):
    """word wrap that never breaks inside the phrases in `keep` (so they can be highlighted as one piece)."""
    s = text
    for i, p in enumerate(keep):
        s = s.replace(p, f"\x01{i}\x02")

    def restore(t):
        for i, p in enumerate(keep):
            t = t.replace(f"\x01{i}\x02", p)
        return t

    toks = [restore(t) for t in s.split()]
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


def marker(glyphs, color, opacity=0.38):
    """highlighter-pen block behind some glyphs."""
    r = Rectangle(width=glyphs.width + 0.12, height=max(glyphs.height, 0.2) + 0.12, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(glyphs)
    return r.set_z_index(-1)


def strike(glyphs, color=C_BAD):
    return Line(glyphs.get_left() + LEFT * 0.06, glyphs.get_right() + RIGHT * 0.06, color=color,
                stroke_width=6).set_z_index(5)


def link(a, b, color, angle=-0.5):
    """curved connector from glyphs a (an option) up to glyphs b (the paragraph)."""
    arr = CurvedArrow(a.get_top() + UP * 0.06, b.get_bottom() + DOWN * 0.06, angle=angle, color=color,
                      stroke_width=4, tip_length=0.18)
    return arr.set_z_index(6)


def magnifier(s=1.0):
    ring = Circle(radius=0.3, color=INK, stroke_width=6, fill_color=BG, fill_opacity=0.15)
    handle = Line(ring.point_at_angle(-PI / 4), ring.point_at_angle(-PI / 4) + 0.32 * (RIGHT + DOWN),
                  color=INK, stroke_width=9)
    return VGroup(ring, handle).scale(s).set_z_index(12)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ the paragraph panel
    def build_para(self):
        W = LAY["w"]
        lines = pwrap(PARA, W - 0.6, LAY["p_size"], PARA_KEEP, line_buff=0.17 if PORTRAIT else 0.15)
        tag = self.badge("Paragraph 4", color=C_VX, size=20)
        inner = VGroup(tag, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        box = RoundedRectangle(corner_radius=0.18, width=W, height=inner.height + 0.5, stroke_color=C_VX,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        panel = VGroup(box, inner).move_to(L["cx"] * RIGHT).align_to(UP * LAY["p_top"], UP)
        self.pbox, self.ptag, self.pl, self.panel = box, tag, lines, panel
        return panel

    def build_rows(self):
        """compact option rows under the panel (YouTube)."""
        W = LAY["w"]
        rows = VGroup()
        for letter, text in Q["options"].items():
            lt = lat(letter, LAY["o_size"] + 4, color=C_ACCENT, weight=BOLD)
            body = pwrap(text, W - 1.5, LAY["o_size"], OPT_KEEP, line_buff=0.1)
            box = RoundedRectangle(corner_radius=0.12, width=W, height=max(body.height + 0.26, 0.56), stroke_color=DIM,
                                   stroke_width=2, fill_color=C_CARD, fill_opacity=1).set_z_index(-2)
            lt.move_to(box.get_left() + RIGHT * 0.35)
            body.next_to(lt, RIGHT, buff=0.3).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        rows.arrange(DOWN, buff=0.1)
        rows.move_to(L["cx"] * RIGHT).next_to(self.panel, DOWN, buff=0.55)
        self.rows = rows
        return rows

    def ph(self, i, phrase):
        return seek(self.rows[i][2], phrase)

    def tick(self, i, ok):
        m = (check_mark(r=0.22) if ok else x_mark(r=0.22)).move_to(self.rows[i][0].get_right() + LEFT * 0.38)
        return m.set_z_index(10)

    def focus(self, i, rt):
        """bring row i forward, dim the others."""
        anims = []
        for j, r in enumerate(self.rows):
            anims.append(r.animate.set_opacity(1.0 if j == i else 0.35))
        self.play(*anims, run_time=rt)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        W = 11.0 if not PORTRAIT else 6.2
        title = am("ቃል በቃል = እውነት?", L["title"] - 8, weight=BOLD).to_edge(UP, buff=1.3 if PORTRAIT else 0.55).set_x(L["cx"])
        txt = pwrap("… the woman who fled a good job in another city to escape an abusive husband; …",
                    W - 0.6, 28 if not PORTRAIT else 25, ("the woman who fled", "an abusive husband"))
        tag = self.badge("Paragraph 4", color=C_VX, size=20)
        inner = VGroup(tag, txt).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        box = RoundedRectangle(corner_radius=0.18, width=W, height=inner.height + 0.45, stroke_color=C_VX,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        paper = VGroup(box, inner).next_to(title, DOWN, buff=0.5).set_x(L["cx"])
        opt = pwrap(Q["options"]["C"], W - 1.3, 28 if not PORTRAIT else 25, ("A woman fleeing", "an abusive husband"))
        obox = RoundedRectangle(corner_radius=0.14, width=W, height=opt.height + 0.4, stroke_color=DIM,
                                stroke_width=2, fill_color=C_CARD, fill_opacity=1).set_z_index(-2)
        letter = lat("C", 32, color=C_ACCENT, weight=BOLD).move_to(obox.get_left() + RIGHT * 0.35)
        opt.next_to(letter, RIGHT, buff=0.3).set_y(obox.get_y())
        opt = VGroup(*opt)
        obox.add(letter)
        orow = VGroup(obox, opt).next_to(paper, DOWN, buff=1.1).set_x(L["cx"])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(paper), run_time=c.t(0.18 * f))
        self.play(FadeIn(orow, shift=UP * 0.3), run_time=c.t(0.12 * f))
        pairs = [(seek(opt, "A woman fleeing"), seek(txt, "the woman who fled")),
                 (seek(opt, "an abusive husband"), seek(txt, "an abusive husband"))]
        hls, arrows = VGroup(), VGroup()
        for a, b in pairs:
            hls.add(marker(a, C_KEY), marker(b, C_KEY))
            arrows.add(link(a, b, C_KEY, angle=-0.35))
        self.sfx("pop", -10)
        self.play(*[GrowFromEdge(h, LEFT) for h in hls], *[Create(x) for x in arrows], run_time=c.t(0.25 * f))
        q = lat("?", 120, color=C_BAD, weight=BOLD).next_to(orow, RIGHT if not PORTRAIT else DOWN, buff=0.25)
        self.play(FadeIn(q, scale=0.4), run_time=c.t(0.12 * f))
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.6) if f >= 1 else c.t(0.1)))
        self.hook = VGroup(title, paper, orow, hls, arrows, q)

    # ------------------------------------------------------------------ trap (on the question card)
    def beat_trap(self, c):
        found = []
        for i, word in ((2, "abusive husband"), (3, "out of a job")):
            g = self.phrase(self.opts[i], word)
            if len(g):
                found.append((i, g))
        for k, (i, g) in enumerate(found):
            if k:
                c.until(c.onset(1, 0.35))
            u = Underline(g, color=C_KEY, stroke_width=5, buff=0.04)
            lbl = lat("= paragraph 4 ?", 22, color=C_KEY, weight=BOLD).move_to(
                self.opts[i][0].get_right() + LEFT * 1.4)
            self.play(self.opts[i][0].animate.set_stroke(C_KEY, width=5), g.animate.set_color(C_KEY), Create(u),
                      run_time=c.t(0.12))
            self.play(FadeIn(lbl, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(c.onset(2, 0.7))
        self.play(Wiggle(self.q_stem), run_time=c.left(0.6))

    # ------------------------------------------------------------------ the method
    def beat_para(self, c):
        self.build_para()
        title = lat("FIND THE EVIDENCE", 30, color=C_KEY, weight=BOLD)
        self.play(FadeIn(self.pbox), FadeIn(self.ptag, shift=RIGHT * 0.2), run_time=c.t(0.1))
        c.until(c.onset(1, 0.25))
        self.play(LaggedStart(*[FadeIn(ln, shift=UP * 0.1) for ln in self.pl], lag_ratio=0.25), run_time=c.t(0.3))
        # a reading bar sweeps the lines
        bar = Rectangle(width=0.08, height=self.pl[0].height + 0.12, stroke_width=0, fill_color=C_VX,
                        fill_opacity=0.9).set_z_index(4)
        bar.move_to(self.pl[0].get_left())
        self.add(bar)
        per = c.left(0.75) / len(self.pl)
        for ln in self.pl:
            bar.move_to(ln.get_left())
            self.play(bar.animate.move_to(ln.get_right()), run_time=per, rate_func=linear)
        self.remove(bar)
        title.next_to(self.panel, DOWN, buff=0.18).set_x(L["cx"])
        self.play(FadeIn(title, scale=1.2), run_time=c.left(0.5))
        self.method_title = title

    def beat_keys(self, c):
        self.build_rows()
        self.play(FadeOut(self.method_title), LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in self.rows],
                                                          lag_ratio=0.2), run_time=c.t(0.25))
        self.key_hl = {}
        for i, word in enumerate(("victims of circumstances", "None", "right away", "Everyone")):
            c.until(c.onset(3 + i, 0.48 + 0.12 * i) - 0.05)
            g = self.ph(i, word)
            u = Underline(g, color=C_KEY, stroke_width=5, buff=0.03).set_z_index(5)
            self.sfx("pop", -14)
            self.play(Create(u), g.animate.set_color(C_KEY), run_time=0.3)
            self.key_hl[i] = u
        self.wait(max(0, c.left(0.2)))

    def match_pair(self, opt_g, par_g, color, rt, angle=-0.45):
        h1, h2 = marker(opt_g, color), marker(par_g, color)
        arr = link(opt_g, par_g, color, angle)
        self.play(GrowFromEdge(h1, LEFT), run_time=rt * 0.25)
        self.play(Create(arr), run_time=rt * 0.45)
        self.play(GrowFromEdge(h2, LEFT), Indicate(par_g, color=color, scale_factor=1.08), run_time=rt * 0.3)
        return VGroup(h1, h2, arr)

    def clean(self, grp, rt):
        self.play(FadeOut(grp), run_time=rt)

    def beat_matchA(self, c):
        self.focus(0, c.t(0.06))
        c.until(c.onset(1, 0.22))
        g1 = self.match_pair(self.ph(0, "victims of circumstances"), seek(self.pl, "victims of tragic circumstances"),
                             C_EVID, c.t(0.2))
        c.until(c.onset(3, 0.55))
        g2 = self.match_pair(self.ph(0, "deserve help"), seek(self.pl, "These people deserve every effort to help"),
                             C_EVID, c.t(0.2), angle=-0.3)
        c.until(c.onset(5, 0.86))
        m = self.tick(0, True)
        self.sfx("ding", -12)
        self.play(FadeIn(m, scale=0.5), self.ph(0, "victims of circumstances").animate.set_color(C_EVID),
                  self.rows[0][0].animate.set_stroke(C_EVID, width=4), run_time=c.left(0.5))
        self.marks = [m]
        self.cleanup = VGroup(g1[1], g1[2], g2[1], g2[2])
        self.keep = VGroup(g1[0], g2[0])

    def beat_matchB(self, c):
        self.play(FadeOut(self.cleanup), run_time=c.t(0.06))
        self.focus(1, c.t(0.06))
        c.until(c.onset(1, 0.3))
        par = seek(self.pl, "These people deserve every effort to help")
        g = self.match_pair(self.ph(1, "None"), par, C_BAD, c.t(0.3), angle=-0.6)
        neq = lat("≠", 40, color=C_BAD, weight=BOLD).move_to(g[2].point_from_proportion(0.5) + RIGHT * 0.3)
        self.play(FadeIn(neq, scale=0.5), run_time=c.t(0.08))
        c.until(c.onset(3, 0.75))
        s = strike(self.ph(1, "None"))
        m = self.tick(1, False)
        self.sfx("pop", -10)
        self.play(Create(s), FadeIn(m, scale=0.5), self.rows[1][0].animate.set_stroke(C_BAD, width=4),
                  run_time=c.left(0.5))
        self.marks.append(m)
        self.cleanup = VGroup(g[1], g[2], neq)

    def beat_matchC(self, c):
        self.play(FadeOut(self.cleanup), run_time=c.t(0.06))
        self.focus(2, c.t(0.06))
        # same words: the woman + the abusive husband really are in the paragraph
        g1 = self.match_pair(self.ph(2, "A woman fleeing an abusive husband"), seek(self.pl, "an abusive husband"),
                             C_KEY, c.t(0.22), angle=-0.4)
        hw = marker(seek(self.pl, "the woman who fled"), C_KEY)
        self.play(GrowFromEdge(hw, LEFT), run_time=c.t(0.05))
        c.until(c.onset(1, 0.35))
        # "right away": search the paragraph — nothing there
        ra = self.ph(2, "right away")
        h = marker(ra, C_BAD)
        mag = magnifier(0.9).move_to(self.pl[0].get_left() + RIGHT * 0.3)
        self.play(GrowFromEdge(h, LEFT), FadeIn(mag, scale=0.5), run_time=c.t(0.08))
        pts = []
        for ln in self.pl:
            pts += [ln.get_left() + RIGHT * 0.3, ln.get_right() + LEFT * 0.3]
        path = VMobject().set_points_as_corners(pts)
        self.play(MoveAlongPath(mag, path), run_time=c.t(0.3), rate_func=linear)
        nf = lat("“right away” — not in the text", 24, color=C_BAD, weight=BOLD)
        nf.next_to(self.panel, DOWN, buff=0.15).set_x(L["cx"])
        c.until(c.onset(2, 0.7))
        s = strike(ra)
        m = self.tick(2, False)
        self.sfx("pop", -10)
        self.play(FadeOut(mag), FadeIn(nf), Create(s), FadeIn(m, scale=0.5),
                  self.rows[2][0].animate.set_stroke(C_BAD, width=4), run_time=c.left(0.5))
        self.marks.append(m)
        self.cleanup = VGroup(g1[1], g1[2], nf, h, hw)

    def beat_matchD(self, c):
        self.play(FadeOut(self.cleanup), run_time=c.t(0.06))
        self.focus(3, c.t(0.06))
        ev = self.ph(3, "Everyone")
        par = seek(self.pl, "Not everyone")
        g = self.match_pair(ev, par, C_BAD, c.t(0.3), angle=0.5)
        c.until(c.onset(1, 0.4))
        not_g = par[:3]
        self.play(not_g.animate.scale(1.5).set_color(C_BAD), run_time=c.t(0.12))
        self.play(not_g.animate.scale(1 / 1.5), run_time=c.t(0.08))
        c.until(c.onset(2, 0.72))
        s = strike(ev)
        m = self.tick(3, False)
        self.sfx("pop", -10)
        self.play(Create(s), FadeIn(m, scale=0.5), self.rows[3][0].animate.set_stroke(C_BAD, width=4),
                  *[r.animate.set_opacity(1) for r in self.rows], run_time=c.left(0.5))

    # ------------------------------------------------------------------ TikTok-only beats
    def beat_tt_para(self, c):
        self.build_para()
        self.play(FadeIn(self.pbox), FadeIn(self.ptag), LaggedStart(*[FadeIn(ln) for ln in self.pl], lag_ratio=0.1),
                  run_time=c.t(0.18))
        for k, (phrase, col) in enumerate((("Not everyone", C_KEY), ("victims of tragic circumstances", C_EVID),
                                           ("These people deserve every effort to help", C_EVID))):
            c.until(c.onset(1 + k, 0.3 + 0.22 * k) - 0.05)
            g = seek(self.pl, phrase)
            self.sfx("pop", -14)
            self.play(GrowFromEdge(marker(g, col), LEFT), run_time=0.35)
        self.wait(max(0, c.left(0.2)))

    def beat_tt_cross(self, c):
        chips = VGroup()
        for letter, word, why in (("B", "None", "≠ deserve every effort"), ("C", "right away", "not in the text"),
                                  ("D", "Everyone", "≠ Not everyone")):
            t = VGroup(lat(letter, 30, color=C_ACCENT, weight=BOLD), lat(word, 30, color=C_KEY, weight=BOLD)).arrange(RIGHT, buff=0.3)
            box = RoundedRectangle(corner_radius=0.14, width=LAY["w"], height=0.8, stroke_color=DIM, stroke_width=2,
                                   fill_color=C_CARD, fill_opacity=1).set_z_index(-2)
            t.move_to(box.get_left() + RIGHT * 0.3, aligned_edge=LEFT)
            w = lat(why, 20, color=C_BAD).next_to(box.get_right(), LEFT, buff=0.75)
            chips.add(VGroup(box, t, w))
        chips.arrange(DOWN, buff=0.18).next_to(self.panel, DOWN, buff=0.45).set_x(L["cx"])
        for k, ch in enumerate(chips):
            c.until(c.onset(k, 0.04 + 0.2 * k) - 0.05)
            m = x_mark(r=0.2).move_to(ch[0].get_right() + LEFT * 0.35).set_z_index(10)
            self.sfx("pop", -12)
            self.play(FadeIn(ch[0]), FadeIn(ch[1], shift=RIGHT * 0.2), run_time=0.25)
            self.play(Create(strike(ch[1][1])), FadeIn(ch[2]), FadeIn(m, scale=0.5),
                      ch[0].animate.set_stroke(C_BAD, width=4), run_time=0.35)
        c.until(c.onset(3, 0.75))
        self.play(Indicate(self.panel[0], color=C_VX, scale_factor=1.03), run_time=c.left(0.6))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("true", "paragraph 4"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=c.left(0.6))
        for i, cid in enumerate(("optA", "optB", "optC", "optD")):
            with self.cue(cid) as c:
                self.beat_read_option(c, i)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("para") as c:
            self.clear(c.t(0.06))
            self.beat_para(c)
        with self.cue("keys") as c:
            self.beat_keys(c)
        with self.cue("matchA") as c:
            self.beat_matchA(c)
        with self.cue("matchB") as c:
            self.beat_matchB(c)
        with self.cue("matchC") as c:
            self.beat_matchC(c)
        with self.cue("matchD") as c:
            self.beat_matchD(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            for r in self.opts:          # undo the trap's yellow words before the card comes back
                r[2].set_color(INK)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", [
                am("1   ቁልፍ ቃላትን አስምሩ", 36, weight=BOLD, color=C_KEY),
                am("2   በአንቀጹ ውስጥ ማስረጃ ፈልጉ", 36, weight=BOLD, color=C_EVID),
                am("3   all · none · every · right away  →  ተጠራጠሩ", 36, weight=BOLD, color=C_BAD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ጥያቄ 2 · tone")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("true", "paragraph 4"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.3), run_time=c.t(0.4))
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.3), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_para") as c:
            self.clear(c.t(0.06))
            self.beat_tt_para(c)
        with self.cue("tt_cross") as c:
            self.beat_tt_cross(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT)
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
