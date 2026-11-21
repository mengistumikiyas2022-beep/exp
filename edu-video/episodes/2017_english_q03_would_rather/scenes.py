"""2017 E.C. English · Question 3 — "I would rather report otherwise" (¶3 of the homelessness passage): answer B.

What the animation shows:
    * the WISH vs the REPORT: a pink thought bubble (what the writer would LIKE to write: "society is to blame",
      i.e. the scapegoats of ¶2 — government policy, the economy, the poverty cycle) against a teal notebook (what
      two years of first-hand experience force him to write: "many of them seem to have chosen the life styles they
      lead"). "though" (yellow) is the hinge between the two halves of the sentence.
    * an HONESTY SCALE: a balance with the bubble on the left pan and the notebook on the right pan. The beam tips
      towards the notebook; a live "honesty" readout / bar follows the beam (50 % level → 100 % on the fact side).
    * zoom from the six paragraphs into ¶3 (verbatim panel) with the phrase highlighted; the phrase is unpacked into
      tiles: would rather = I'd prefer to · otherwise = differently.
    * the options tested against the context: A and C are true of the WHOLE passage (stamped on all six pages) but
      say nothing about the wish/report contrast; D: a scanner sweeps ¶3 for "government" → 0 hits (the government is
      blamed by OTHER people, ¶2). B: "fear to hide" (odd wording) = he does not dare/want to hide the true cause.
Colours: wish pink · fact/report teal · the phrase yellow · first-hand experience sky blue · generic topic slate ·
government orange.
On-screen passage text = verbatim ¶3 (full passage: passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (picture, highlights, subtitles)
C_WISH = "#F472B6"    # the wish (thought bubble)              -> pink
C_FACT = "#2DD4BF"    # the report / the facts (notebook)      -> teal
C_PHR = C_ACC         # the tested phrase · "though"           -> yellow
C_EXP = "#38BDF8"     # first-hand experience                  -> sky blue
C_GEN = "#94A3B8"     # generic "about the homeless" (A, C)    -> slate
C_GOV = "#FB923C"     # government (D)                         -> orange
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"I would rather report otherwise|would rather|otherwise|though", C_PHR),
                    (r"wish|society", C_WISH), (r"\breport\b(?!\s*(<[^>]*>)?\s*otherwise)|fact|chosen the life styles", C_FACT),
                    (r"government", C_GOV), (r"honesty scale|fear to hide", C_FACT)]

PHRASE = "though I would rather report otherwise"
P3 = ("How can I say this? For the past two years I have worked with the homeless, volunteering at the Salvation "
      "Army and at a soup kitchen in Austin, Texas. I have led a weekly chapel service, served food, listened, "
      "counseled, given time and money, and shared their struggles. I have seen their response to troubles, and "
      "though I would rather report otherwise, many of them seem to have chosen the life styles they lead. They are "
      "unwilling to do the things necessary to overcome …")
KEEP3 = ("For the past two years I have worked with the homeless", "I have seen their response to troubles",
         PHRASE, "many of them seem to have chosen the life styles they lead.")

if PORTRAIT:
    G = dict(hook_P=(-0.3, 1.75), hook_a=2.1, hook_s=2.3, hook_base=-1.95, hook_q=(-0.3, 4.1), item=0.9,
             tt_P=(-0.3, 1.5), tt_a=2.1, tt_s=2.3, tt_base=-2.25)
else:
    G = dict(hook_P=(0.0, 1.05), hook_a=2.9, hook_s=2.05, hook_base=-2.35, hook_q=(0.0, 2.75), item=1.0,
             sc_P=(-0.9, 1.65), sc_a=3.1, sc_s=2.05, sc_base=-2.35)


# ------------------------------------------------------------------ text helpers
def pwrap(text, width, size, keep=KEEP3, color=INK, line_buff=0.14, weight=NORMAL):
    """word wrap that never breaks inside the phrases in `keep` (so each can be highlighted as one piece)."""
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


def marker(glyphs, color, opacity=0.36):
    r = Rectangle(width=glyphs.width + 0.12, height=max(glyphs.height, 0.2) + 0.12, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(glyphs)
    return r.set_z_index(-1)


def pill(text, color, size=22, maker=lat, fill=BG):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def quote_chip(tag, text, color, width, size):
    """a verbatim quote on a paper card with its paragraph tag."""
    tg = pill(tag, C_EXP, size - 4)
    body = pwrap(text, width - tg.width - 0.7, size, keep=(), weight=BOLD)
    row = VGroup(tg, body).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    box = RoundedRectangle(corner_radius=0.16, width=row.width + 0.45, height=row.height + 0.38, stroke_color=color,
                           stroke_width=3.5, fill_color=C_PAPER, fill_opacity=1)
    return VGroup(box, row.move_to(box))


# ------------------------------------------------------------------ icons
def cloud(w, h, color=C_WISH, fill=C_PAPER, sw=4):
    """thought-bubble outline: a union of bumps around an ellipse."""
    blobs = [Ellipse(width=w * 0.86, height=h * 0.78)]
    n = 10
    for k in range(n):
        t = TAU * k / n + 0.2
        r = 0.26 * min(w, h) * (1.0 if k % 2 else 0.86)
        blobs.append(Circle(radius=r).move_to([0.4 * w * np.cos(t), 0.37 * h * np.sin(t), 0]))
    u = Union(*blobs)
    u.set_fill(fill, 1).set_stroke(color, sw)
    return u


def thought(w, h, lines, size, color=C_WISH, tail=LEFT + DOWN):
    """a thought bubble holding text lines (Latin), with a trail of small dots."""
    body = cloud(w, h, color)
    txt = VGroup(*[lat(t, size, color=color if i == 0 else INK, weight=BOLD) for i, t in enumerate(lines)])
    if lines:
        txt.arrange(DOWN, buff=0.12)
        if txt.width > w * 0.72:
            txt.scale_to_fit_width(w * 0.72)
        if txt.height > h * 0.62:
            txt.scale_to_fit_height(h * 0.62)
        txt.move_to(body)
    s = min(w, h)
    d = normalize(np.array(tail, dtype=float))
    dots = VGroup(*[Circle(radius=s * r, fill_color=C_PAPER, fill_opacity=1, stroke_color=color, stroke_width=3)
                    .move_to(body.get_center() + d * np.array([w * 0.5, h * 0.5, 0]) * f)
                    for r, f in ((0.08, 1.02), (0.055, 1.22), (0.035, 1.38))])
    g = VGroup(dots, body, txt)
    g.body, g.txt, g.dots = body, txt, dots
    return g


def notebook(w, h, lines, size, color=C_FACT, rings=6):
    """a spiral notebook page with written lines (Latin) and a pen."""
    page = RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color="#F1F5F9", fill_opacity=1,
                            stroke_color=color, stroke_width=4)
    rules = VGroup(*[Line(page.get_left() + RIGHT * 0.2, page.get_right() + LEFT * 0.2, color="#CBD5E1",
                          stroke_width=1.5).shift(UP * (h / 2 - 0.42 - i * h / 7)) for i in range(6)]).move_to(page).shift(DOWN * 0.12)
    ring = VGroup(*[Circle(radius=min(w, h) * 0.045, stroke_color="#334155", stroke_width=3)
                    for _ in range(rings)]).arrange(RIGHT, buff=w / rings - min(w, h) * 0.09)
    ring.move_to(page.get_top() + DOWN * 0.02)
    txt = VGroup(*[lat(t, size, color="#0F172A", weight=BOLD) for t in lines])
    if lines:
        txt.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if txt.width > w * 0.84:
            txt.scale_to_fit_width(w * 0.84)
        if txt.height > h * 0.7:
            txt.scale_to_fit_height(h * 0.7)
        txt.move_to(page).shift(DOWN * 0.08)
    g = VGroup(page, rules, ring, txt)
    g.page, g.txt, g.rules, g.ring = page, txt, rules, ring
    return g


def pen(color=C_FACT, s=1.0):
    body = Polygon([0, 0, 0], [0.12, 0.2, 0], [0.62, 1.0, 0], [0.5, 1.08, 0], [0.0, 0.28, 0], fill_color=color,
                   fill_opacity=1, stroke_color=WHITE, stroke_width=2)
    tip = Polygon([0, 0, 0], [0.12, 0.2, 0], [0.0, 0.28, 0], fill_color="#0F172A", fill_opacity=1, stroke_width=0)
    g = VGroup(body, tip).scale(s)
    g.tip_pt = lambda: tip.get_vertices()[0]
    return g


def writer(s=1.0, color=INK):
    head = Circle(radius=0.32, fill_color=BG, fill_opacity=1, stroke_color=color, stroke_width=4)
    body = Arc(radius=0.55, start_angle=0, angle=PI, stroke_color=color, stroke_width=4).next_to(head, DOWN, buff=0.06)
    body.add_line_to(body.get_start())
    body.set_fill(BG, 1)
    return VGroup(body, head).scale(s)


def mini_page(n_tag, w=1.0, h=1.25):
    page = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=DIM, stroke_width=2,
                            fill_color=C_PAPER, fill_opacity=1)
    bars = VGroup(*[RoundedRectangle(corner_radius=0.03, width=w * (0.72 if i % 2 else 0.6), height=0.08, stroke_width=0,
                                     fill_color="#475569", fill_opacity=1) for i in range(4)]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    bars.move_to(page).shift(DOWN * 0.12)
    tag = lat(f"¶{n_tag}", 18, color=DIM, weight=BOLD).move_to(page.get_corner(UL) + DR * 0.22)
    g = VGroup(page, bars, tag)
    g.page, g.bars, g.tag = page, bars, tag
    return g


def magnifier(r=0.42, color=C_PHR):
    ring = Circle(radius=r, stroke_color=color, stroke_width=7, fill_color=color, fill_opacity=0.08)
    a = ring.point_at_angle(-PI / 4)
    handle = Line(a, a + 0.55 * r * 1.6 * (RIGHT + DOWN) / np.sqrt(2) * 1.4, color=color, stroke_width=11)
    g = VGroup(ring, handle)
    g.ring = ring
    return g


# ------------------------------------------------------------------ the honesty scale
class Balance:
    """A beam balance. th > 0 tips the LEFT pan down (wish heavier), th < 0 the RIGHT pan (the fact)."""

    def __init__(self, pivot, a, string, base_y, pan_w=None):
        self.P = np.array([pivot[0], pivot[1], 0.0])
        self.a, self.s = a, string
        self.pw = pan_w or a * 0.78
        self.th = ValueTracker(0.0)
        P = self.P
        foot = Polygon([P[0] - 0.75, base_y, 0], [P[0] + 0.75, base_y, 0], [P[0] + 0.3, base_y + 0.3, 0],
                       [P[0] - 0.3, base_y + 0.3, 0], fill_color="#475569", fill_opacity=1, stroke_width=0)
        post = Line([P[0], base_y + 0.3, 0], P, color="#64748B", stroke_width=10)
        self.stand = VGroup(post, foot)
        self.beam = always_redraw(self._beam)
        self.pans = always_redraw(self._pans)
        self.hub = Dot(P, radius=0.13, color=C_PHR).set_z_index(6)

    def end(self, side):
        th = self.th.get_value()
        return self.P + side * self.a * np.array([np.cos(th), np.sin(th), 0.0])

    def pan(self, side):
        return self.end(side) + DOWN * self.s

    def _beam(self):
        return Line(self.end(-1), self.end(1), color="#CBD5E1", stroke_width=10).set_z_index(5)

    def _pans(self):
        g = VGroup()
        for side in (-1, 1):
            e, p = self.end(side), self.pan(side)
            l, r = p + LEFT * self.pw / 2, p + RIGHT * self.pw / 2
            g.add(Line(e, l, color=DIM, stroke_width=2.5), Line(e, r, color=DIM, stroke_width=2.5))
            bowl = ArcBetweenPoints(l, r, angle=PI * 0.55)
            bowl.add_line_to(l)
            bowl.set_fill("#334155", 1).set_stroke("#94A3B8", 3)
            g.add(bowl)
        return g

    def seat(self, mob, side):
        """keep `mob` standing on a pan while the beam moves."""
        mob.add_updater(lambda m, sd=side: m.move_to(self.pan(sd) + UP * (m.height / 2 + 0.03)))
        mob.update()
        return mob

    def all(self):
        return VGroup(self.stand, self.pans, self.beam, self.hub)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: the scale that cannot decide
    def beat_hook(self, c):
        k = G["item"]
        bal = Balance(G["hook_P"], G["hook_a"], G["hook_s"], G["hook_base"])
        if PORTRAIT:
            qc = quote_chip("¶3", "“… though I would rather report otherwise, …”", C_PHR, 6.3, 24).move_to([L["cx"], 4.25, 0])
        else:
            qc = quote_chip("¶3", "“… though I would rather report otherwise, …”", C_PHR, 9.6, 30).move_to([0, 3.05, 0])
        bub = thought(2.3 * k, 1.5 * k, ["wish"], 34, tail=RIGHT + UP)
        nb = notebook(1.7 * k, 1.75 * k, ["report"], 30)
        bal.seat(bub, -1)
        bal.seat(nb, 1)
        q = lat("?", 96 if not PORTRAIT else 80, color=C_PHR, weight=BOLD).next_to(bal.hub, UP, buff=0.35)
        self.bal = bal
        self.sfx("whoosh", -8)
        self.play(FadeIn(qc, shift=DOWN * 0.3), FadeIn(bal.stand), FadeIn(bal.beam), FadeIn(bal.pans), FadeIn(bal.hub),
                  FadeIn(bub, scale=0.8), FadeIn(nb, scale=0.8), run_time=min(0.5, c.t(0.06)))
        self.play(Indicate(qc[1][1], color=C_PHR, scale_factor=1.05), run_time=0.5)
        c.until(self.at(c, "የሚመኘውን"))
        self.sfx("pop", -10)
        self.play(bal.th.animate.set_value(0.26), rate_func=rate_functions.ease_out_back, run_time=0.6)
        self.play(Indicate(bub[1], color=C_WISH, scale_factor=1.08), run_time=0.4)
        c.until(self.at(c, "ያየውን"))
        self.sfx("pop", -10)
        self.play(bal.th.animate.set_value(-0.26), rate_func=rate_functions.ease_out_back, run_time=0.45)
        self.sfx("boing", -10)
        self.play(bal.th.animate.set_value(0.0), FadeIn(q, scale=0.4), run_time=max(0.2, min(0.45, c.left(0.5))))
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(qc, q, bub, nb, *bal.all())

    def end_hook(self, rt):
        for mob in self.hook.get_family():
            mob.clear_updaters()
        self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=rt)
        self.remove(*self.hook)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_PHR)

    def beat_opts(self, c, marks, start):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: A / C fit EVERY paragraph
    def beat_trap(self, c):
        self.qcard.save_state()
        A, B, C_, D = self.opts
        self.play(self.qcard.animate.scale(0.55).move_to([-3.45, 0.15, 0]), run_time=0.5)
        self.play(A[0].animate.set_stroke(C_GEN, width=5), C_[0].animate.set_stroke(C_GEN, width=5),
                  B.animate.set_opacity(0.35), D.animate.set_opacity(0.35), run_time=0.4)
        pages = VGroup(*[mini_page(i + 1) for i in range(6)]).arrange_in_grid(2, 3, buff=(0.35, 0.4))
        pages.move_to([3.55, 0.75, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pages], lag_ratio=0.1), run_time=0.6)
        c.until(self.at(c, "ምንባቡ"))
        stamps = VGroup()
        for p in pages:
            s = VGroup(self.badge("A", color=C_GEN, size=16), self.badge("C", color=C_GEN, size=16)).arrange(RIGHT, buff=0.06)
            stamps.add(s.move_to(p.page.get_corner(DR) + UL * 0.28 + LEFT * 0.1))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(s, scale=1.6) for s in stamps], lag_ratio=0.12), run_time=0.9)
        cap1 = am("ሁሉም አንቀጽ ስለ homeless ነው", 28, weight=BOLD, color=C_GEN).next_to(pages, DOWN, buff=0.35)
        self.play(FadeIn(cap1, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ጥያቄው"))
        p3 = pages[2]
        mag = magnifier(0.5).move_to(pages.get_corner(UR) + UR * 0.4)
        self.play(*[p.animate.set_opacity(0.25) for i, p in enumerate(pages) if i != 2],
                  *[s.animate.set_opacity(0.2) for s in stamps], FadeIn(mag), run_time=0.4)
        self.sfx("whoosh", -12)
        self.play(mag.animate.move_to(p3.page.get_center() + DR * 0.25), p3.bars[2].animate.set_fill(C_PHR, 1),
                  p3.page.animate.set_stroke(C_PHR, width=4), run_time=0.6)
        cap2 = am("ጥያቄው = 1 አገላለጽ", 30, weight=BOLD, color=C_PHR).move_to(cap1)
        self.sfx("boing", -10)
        self.play(ReplacementTransform(cap1, cap2), run_time=0.4)
        self.play(Wiggle(cap2), run_time=max(1 / 30, c.left(0.7)))
        self.trap_p3, self.trap_pages = p3, pages

    # ------------------------------------------------------------------ zoom into ¶3
    def p3_panel(self, width, size, top_y, x=0.0, keep=KEEP3):
        tg = self.badge("¶3", color=C_EXP, size=18)
        lines = pwrap(P3, width - 0.6, size, keep=keep, line_buff=0.17)
        inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        box = RoundedRectangle(corner_radius=0.18, width=width, height=inner.height + 0.5, stroke_color=C_EXP,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        inner.move_to(box)
        panel = VGroup(box, inner).move_to([x, 0, 0]).align_to(UP * top_y, UP)
        panel.lines = lines
        return panel

    def beat_zoom(self, c):
        p3 = self.trap_p3
        self.trap_pages.remove(p3)
        self.add(p3)
        self.clear(c.t(0.04), keep=(p3,))
        panel = self.p3_panel(12.4, 25, 3.0)
        self.sfx("whoosh", -10)
        self.play(FadeTransform(p3, panel), run_time=0.7)
        self.panel3 = panel
        hls = VGroup()
        c.until(self.at(c, "ለሁለት"))
        g = seek(panel.lines, KEEP3[0])
        h = marker(g, C_EXP)
        hls.add(h)
        self.play(GrowFromEdge(h, LEFT), g.animate.set_color(C_EXP), run_time=0.6)
        c.until(self.at(c, "ያየውን"))
        g2 = seek(panel.lines, KEEP3[1])
        h2 = marker(g2, C_EXP)
        hls.add(h2)
        self.play(GrowFromEdge(h2, LEFT), g2.animate.set_color(C_EXP), run_time=0.5)
        eye = pill("2 years · eyewitness", C_EXP, 22).next_to(panel, UP, buff=0.15).align_to(panel, RIGHT)
        self.play(FadeIn(eye, shift=UP * 0.15), run_time=0.3)
        gp = seek(panel.lines, PHRASE)
        hp = marker(gp, C_PHR, 0.42)
        box = SurroundingRectangle(gp, color=C_PHR, buff=0.08, corner_radius=0.08, stroke_width=4)
        hls.add(hp)
        self.sfx("pop", -10)
        self.play(GrowFromEdge(hp, LEFT), gp.animate.set_color(C_PHR), Create(box),
                  run_time=max(0.3, min(0.6, c.left(0.5))))
        self.add(hls)
        self.p3_hls, self.p3_box, self.p3_eye, self.p3_phrase = hls, box, eye, gp
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ unpack "would rather … otherwise"
    def beat_words(self, c):
        gp = self.p3_phrase
        tiles_txt = [("though", INK), ("I would rather", C_PHR), ("report", INK), ("otherwise", C_PHR)]
        tiles = VGroup()
        for t, col in tiles_txt:
            tx = lat(t, 44, color=col, weight=BOLD)
            bx = RoundedRectangle(corner_radius=0.14, width=tx.width + 0.45, height=tx.height + 0.4,
                                  stroke_color=col if col != INK else DIM, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
            tiles.add(VGroup(bx, tx.move_to(bx)))
        tiles.arrange(RIGHT, buff=0.22).move_to([0, 1.9, 0])
        fit(tiles, 12.6)
        tiles[0].set_opacity(0.45)
        ghost = tiles.copy()   # transform a copy: Transform re-aligns the target's submobjects (tiles[i] would move)
        self.play(TransformFromCopy(gp, ghost), FadeOut(self.panel3), FadeOut(self.p3_hls), FadeOut(self.p3_box),
                  FadeOut(self.p3_eye), run_time=0.8)
        self.remove(self.panel3, self.p3_hls, self.p3_box, self.p3_eye, ghost)
        self.add(tiles)
        g1 = VGroup(lat("= I'd prefer to", 34, color=C_PHR, weight=BOLD), am("ቢሆን እመርጥ ነበር", 32, weight=BOLD))
        g1.arrange(DOWN, buff=0.18).next_to(tiles[1], DOWN, buff=0.65)
        a1 = Arrow(tiles[1].get_bottom(), g1.get_top(), buff=0.08, color=C_PHR, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        self.sfx("pop", -12)
        self.play(GrowArrow(a1), FadeIn(g1, shift=DOWN * 0.2), run_time=0.6)
        self.play(Indicate(tiles[1], color=C_PHR, scale_factor=1.08), run_time=0.4)
        c.until(self.at(c, "አዘርዋይዝ"))
        g2 = VGroup(lat("= differently", 34, color=C_PHR, weight=BOLD), am("በሌላ መንገድ", 32, weight=BOLD))
        g2.arrange(DOWN, buff=0.18).next_to(tiles[3], DOWN, buff=0.65)
        a2 = Arrow(tiles[3].get_bottom(), g2.get_top(), buff=0.08, color=C_PHR, stroke_width=5, max_tip_length_to_length_ratio=0.3)
        flip = CurvedArrow(LEFT * 0.4, RIGHT * 0.4, angle=-PI * 0.9, color=C_PHR, stroke_width=4).next_to(g2, RIGHT, buff=0.25)
        self.sfx("pop", -12)
        self.play(GrowArrow(a2), FadeIn(g2, shift=DOWN * 0.2), run_time=0.6)
        self.play(Create(flip), run_time=0.4)
        self.play(Rotate(flip, PI), run_time=0.5)
        whole = lat("“I'd prefer to report something different …”", 34, color=C_WISH, weight=BOLD)
        fit(whole, 12.0)
        whole.move_to([0, -1.9, 0])
        self.play(FadeIn(whole, shift=UP * 0.2), run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the wish (thought bubble)
    def beat_wish(self, c):
        self.clear(c.t(0.05))
        wr = writer(0.95).move_to([0.0, -0.55, 0])
        bub = thought(5.4, 2.9, ["“society is to blame”"], 34, tail=RIGHT + DOWN)
        bub.move_to([-3.45, 1.35, 0])
        wl = pill("wish", C_WISH, 28).next_to(bub, UP, buff=0.05).shift(LEFT * 1.2)
        self.play(FadeIn(wr, shift=UP * 0.2), run_time=0.4)
        self.sfx("pop", -10)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in bub.dots[::-1]], lag_ratio=0.3),
                  DrawBorderThenFill(bub.body), run_time=0.8)
        self.play(FadeIn(wl, shift=DOWN * 0.15), run_time=0.3)
        c.until(self.at(c, "ጥፋቱ"))
        self.play(Write(bub.txt), run_time=0.8)
        chips = VGroup(*[pill(t, C_WISH, 20) for t in ("government policy", "the economy", "the poverty cycle")])
        chips.arrange(RIGHT, buff=0.15)
        fit(chips, 6.6)
        chips.next_to(bub, DOWN, buff=0.12).set_x(-3.45)
        tag = lat("(¶2)", 20, color=DIM, weight=BOLD).next_to(chips, DOWN, buff=0.08)
        self.play(LaggedStart(*[FadeIn(ch, shift=UP * 0.15) for ch in chips], lag_ratio=0.3), FadeIn(tag),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wish = VGroup(bub, wl, chips, tag)
        self.wr = wr
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the report (notebook)
    def beat_report(self, c):
        nb = notebook(4.9, 3.0, ["many of them seem", "to have chosen the", "life styles they lead."], 30)
        nb.move_to([3.5, 1.2, 0])
        rl = pill("report", C_FACT, 28).next_to(nb, UP, buff=0.12).shift(RIGHT * 1.2)
        src = lat("(¶3)", 20, color=DIM, weight=BOLD).next_to(nb, DOWN, buff=0.08)
        p = pen(C_FACT, 0.85)
        c.until(self.at(c, "ያየው"))
        self.play(FadeIn(nb.page), FadeIn(nb.rules), FadeIn(nb.ring), FadeIn(rl, shift=DOWN * 0.15), run_time=0.45)
        p.move_to(nb.txt[0].get_left() + UP * 0.35)
        self.play(FadeIn(p), run_time=0.2)
        c.until(self.at(c, "ብዙዎቹ"))
        for ln in nb.txt:
            self.play(Write(ln), p.animate.move_to(ln.get_right() + UP * 0.35 + RIGHT * 0.1), run_time=0.55, rate_func=linear)
        self.play(FadeOut(p), FadeIn(src), Indicate(nb.txt[1], color=C_FACT, scale_factor=1.06),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.report = VGroup(nb, rl, src)
        self.nb_big = nb
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ "though" joins them: a reluctant truth
    def beat_though(self, c):
        parts = [("though", C_PHR), ("I would rather report otherwise,", C_WISH),
                 ("many of them seem to have chosen the life styles they lead.", C_FACT)]
        sent = VGroup(*[lat(t, 30, color=col, weight=BOLD) for t, col in parts])
        VGroup(sent[0], sent[1]).arrange(RIGHT, buff=0.16)
        sent[2].next_to(VGroup(sent[0], sent[1]), DOWN, buff=0.16)
        sent.move_to([0, -1.75, 0])
        fit(sent, 12.8)
        bub, nb = self.wish[0], self.nb_big
        l1 = DashedLine(bub.get_bottom() + DOWN * 0.55, sent[1].get_top(), color=C_WISH, stroke_width=3, dash_length=0.1)
        l2 = DashedLine(self.report[2].get_bottom(), sent[2].get_right() + LEFT * 1.0 + UP * 0.18, color=C_FACT, stroke_width=3, dash_length=0.1)
        self.play(FadeIn(sent[1:], shift=UP * 0.2), run_time=0.5)
        self.play(Create(l1), Create(l2), run_time=0.4)
        self.play(FadeIn(sent[0], scale=1.6), run_time=0.35)
        self.play(Circumscribe(sent[0], color=C_PHR, buff=0.06), run_time=0.6)
        c.until(self.at(c, "ምኞቱ"))
        self.play(Indicate(bub.body, color=C_WISH, scale_factor=1.05), run_time=0.5)
        c.until(self.at(c, "የጻፈው"))
        ok = check_mark(C_FACT, r=0.3).move_to(nb.page.get_corner(DR) + UL * 0.1).set_z_index(5)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.4), Flash(ok, color=C_FACT, line_length=0.2), run_time=0.5)
        c.until(self.at(c, "ሳይወድ"))
        lab = pill("reluctant truth · ሳይወድ", C_PHR, 24, maker=am).next_to(self.wr, RIGHT, buff=0.3).shift(DOWN * 0.1)
        self.sfx("thud", -12)
        self.play(self.wish.animate.set_opacity(0.4), self.wr[1].animate.shift(DOWN * 0.08), FadeIn(lab, shift=LEFT * 0.2),
                  run_time=0.6)
        self.play(Indicate(lab, color=C_PHR, scale_factor=1.06), run_time=max(1 / 30, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the honesty scale (live readout)
    def beat_scale(self, c):
        self.clear(c.t(0.05))
        bal = Balance(G["sc_P"], G["sc_a"], G["sc_s"], G["sc_base"])
        bub = thought(2.4, 1.5, ["society", "to blame"], 28, tail=RIGHT + UP)
        nb = notebook(1.9, 1.75, ["chosen the", "life styles"], 26)
        H = ValueTracker(50.0)
        H.add_updater(lambda m: m.set_value(float(np.clip(50 - 50 * bal.th.get_value() / 0.3, 0, 100))))
        bx, by = 5.2, 0.2
        bar_bg = RoundedRectangle(corner_radius=0.1, width=0.55, height=2.8, stroke_color=DIM, stroke_width=2.5,
                                  fill_color=C_PAPER, fill_opacity=1).move_to([bx, by, 0])
        fill = always_redraw(lambda: Rectangle(width=0.47, height=max(0.01, 2.72 * H.get_value() / 100), stroke_width=0,
                                               fill_color=C_FACT, fill_opacity=0.9).align_to(bar_bg, DOWN).shift(UP * 0.04).set_x(bx))
        lab = lat("honesty", 28, color=C_FACT, weight=BOLD).next_to(bar_bg, UP, buff=0.2)
        num = self.readout("", H, "%", decimals=0, color=C_FACT, size=36).next_to(bar_bg, DOWN, buff=0.2)
        self.add(H)
        self.sfx("whoosh", -12)
        self.play(FadeIn(bal.stand), FadeIn(bal.beam), FadeIn(bal.pans), FadeIn(bal.hub), FadeIn(bar_bg), FadeIn(fill),
                  FadeIn(lab), FadeIn(num), run_time=0.6)
        c.until(self.at(c, "ምኞቱና"))
        bub.move_to(bal.pan(-1) + UP * (bub.height / 2 + 0.03))
        self.sfx("pop", -12)
        self.play(FadeIn(bub, shift=DOWN * 0.8), run_time=0.4)
        bal.seat(bub, -1)
        self.play(bal.th.animate.set_value(0.14), rate_func=rate_functions.ease_out_back, run_time=0.6)
        c.until(self.at(c, "እውነታው"))
        nb.move_to(bal.pan(1) + UP * (nb.height / 2 + 0.03))
        self.sfx("thud", -10)
        self.play(FadeIn(nb, shift=DOWN * 0.8), run_time=0.4)
        bal.seat(nb, 1)
        self.play(bal.th.animate.set_value(-0.3), rate_func=rate_functions.ease_out_bounce, run_time=1.0)
        c.until(self.at(c, "ጸሐፊው"))
        ok = pill("honest report", C_FACT, 26).next_to(bal.pan(1), DOWN, buff=0.35)
        self.sfx("ding", -10)
        self.play(Flash(nb, color=C_FACT, line_length=0.3, num_lines=14), FadeIn(ok, shift=UP * 0.2),
                  Indicate(num, color=C_FACT, scale_factor=1.2), run_time=0.7)
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ testing the options against the context
    def beat_testAC(self, c):
        self.clear(c.t(0.05))
        col1 = VGroup(VGroup(*[mini_page(i + 1, 0.34, 0.44) for i in range(6)]).arrange_in_grid(2, 3, buff=0.06),
                      am("ሙሉ ምንባቡ", 22, weight=BOLD, color=C_GEN)).arrange(DOWN, buff=0.12)
        for p in col1[0]:
            p.tag.set_opacity(0)
        bi = thought(0.9, 0.62, [], 10, tail=RIGHT + DOWN)
        ni = notebook(0.6, 0.62, [], 10, rings=3)
        col2 = VGroup(VGroup(bi, MathTex(r"\neq", font_size=40, color=INK), ni).arrange(RIGHT, buff=0.12),
                      am("ይህ አገላለጽ", 22, weight=BOLD, color=C_PHR)).arrange(DOWN, buff=0.12)
        x1, x2 = -1.3, 0.6
        col1.move_to([x1, 2.65, 0])
        col2.move_to([x2, 2.65, 0])
        rows = {}
        for i, (L_, txt, col) in enumerate((("A", "tell the public about the homeless", C_GEN),
                                            ("C", "explain the troubles facing the homeless", C_GEN),
                                            ("D", "condemn the government", C_GOV))):
            y = 0.95 - i * 1.2
            lt = lat(L_, 32, color=C_ACCENT, weight=BOLD)
            body = pwrap(txt, 3.6, 24, keep=(), weight=BOLD, color=col)
            g = VGroup(lt, body).arrange(RIGHT, buff=0.25)
            box = RoundedRectangle(corner_radius=0.14, width=8.4, height=1.0, stroke_color=col, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1).move_to([-2.5, y, 0])
            g.move_to(box.get_left() + RIGHT * (0.3 + g.width / 2))
            rows[L_] = VGroup(box, g)
        self.tbl = VGroup(col1, col2)
        self.rows = rows
        self.play(FadeIn(col1, shift=DOWN * 0.2), FadeIn(col2, shift=DOWN * 0.2), run_time=0.45)
        self.play(FadeIn(rows["A"], shift=RIGHT * 0.3), FadeIn(rows["C"], shift=RIGHT * 0.3), run_time=0.45)
        c.until(self.at(c, "ለሙሉ"))
        oks = VGroup(*[check_mark(r=0.24).move_to([x1, rows[k][0].get_y(), 0]) for k in ("A", "C")])
        self.sfx("ding", -12)
        self.play(LaggedStart(*[FadeIn(o, scale=0.4) for o in oks], lag_ratio=0.3),
                  Indicate(col1[0], color=C_GEN), run_time=0.6)
        c.until(self.at(c, "አገላለጽ ግን"))
        xs = VGroup(*[x_mark(r=0.24).move_to([x2, rows[k][0].get_y(), 0]) for k in ("A", "C")])
        self.sfx("wrong", -14)
        self.play(LaggedStart(*[FadeIn(x, scale=0.4) for x in xs], lag_ratio=0.3), run_time=0.5)
        self.play(*[rows[k][0].animate.set_stroke(C_BAD, width=3) for k in ("A", "C")],
                  run_time=max(1 / 30, min(0.5, c.left(0.5))))
        self.marks_AC = VGroup(oks, xs)
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_testD(self, c):
        rows = self.rows
        x1, x2 = -1.3, 0.6
        self.play(FadeIn(rows["D"], shift=RIGHT * 0.3), run_time=0.4)
        panel = self.p3_panel(5.0, 14, 3.4, x=4.3, keep=(PHRASE,))
        self.play(FadeIn(panel, shift=LEFT * 0.2), run_time=0.45)
        gp = seek(panel.lines, PHRASE)
        self.add(marker(gp, C_PHR, 0.35))
        G0 = ValueTracker(0)
        cnt = VGroup(lat("“government”", 24, color=C_GOV, weight=BOLD),
                     self.readout("", G0, "", decimals=0, color=C_GOV, size=40)).arrange(RIGHT, buff=0.25)
        cnt.next_to(panel[1][0], RIGHT, buff=0.5)
        c.until(self.at(c, "በአንቀጽ"))
        lines = panel.lines
        scan = Rectangle(width=panel[0].width - 0.15, height=0.3, stroke_width=0, fill_color=C_GOV, fill_opacity=0.28)
        scan.move_to([panel.get_x(), lines[0].get_y(), 0]).set_z_index(3)
        self.add(G0)
        self.play(FadeIn(scan), FadeIn(cnt), run_time=0.25)
        self.play(scan.animate.set_y(lines[-1].get_y()), run_time=1.4, rate_func=linear)
        self.play(FadeOut(scan), Indicate(cnt[1], color=C_GOV, scale_factor=1.5), run_time=0.45)
        xs = VGroup(*[x_mark(r=0.24).move_to([x, rows["D"][0].get_y(), 0]) for x in (x1, x2)])
        self.sfx("wrong", -14)
        self.play(FadeIn(xs, scale=0.4), rows["D"][0].animate.set_stroke(C_BAD, width=3), run_time=0.4)
        c.until(self.at(c, "የሚወቅሱት"))
        q2 = quote_chip("¶2", "Advocates of the homeless blame government policy …", C_GOV, 4.4, 17)
        q2.next_to(panel, DOWN, buff=0.18).align_to(panel, RIGHT)
        if q2.get_bottom()[1] < L["sub_top"] + 0.12:
            q2.shift(UP * (L["sub_top"] + 0.12 - q2.get_bottom()[1]))
        who = pill("others", C_GOV, 20).next_to(q2, LEFT, buff=0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(q2, shift=UP * 0.2), FadeIn(who, shift=RIGHT * 0.2), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ "fear to hide" = won't hide the truth
    def beat_fear(self, c):
        self.clear(c.t(0.05))
        nb = notebook(7.2, 3.3, ["many of them seem to have", "chosen the life styles", "they lead."], 40)
        nb.move_to([0, 0.85, 0])
        tc = pill("the true cause", C_FACT, 26).next_to(nb, UP, buff=0.15)
        eq = VGroup(lat("fear to hide", 34, color=C_FACT, weight=BOLD), MathTex(r"\approx", font_size=46),
                    am("ለመደበቅ አለመድፈር", 32, weight=BOLD)).arrange(RIGHT, buff=0.25).move_to([0, -1.95, 0])
        self.play(FadeIn(nb), FadeIn(tc, shift=DOWN * 0.15), run_time=0.5)
        cur = Rectangle(width=nb.page.width + 0.1, height=nb.page.height + 0.1, fill_color="#475569", fill_opacity=0.97,
                        stroke_color="#94A3B8", stroke_width=3).set_z_index(4)
        cur_t = lat("hide?", 40, color=INK, weight=BOLD).set_z_index(5)
        curtain = VGroup(cur, cur_t)
        curtain.move_to(nb.page).shift(LEFT * 9)
        cur_t.move_to(cur)
        self.sfx("whoosh", -12)
        self.play(curtain.animate.shift(RIGHT * 9 * 0.86), run_time=0.7)
        c.until(self.at(c, "አለመድፈር"))
        xm = x_mark(r=0.32).next_to(cur_t, RIGHT, buff=0.2).set_z_index(6)
        self.sfx("wrong", -12)
        self.play(FadeIn(xm, scale=0.4), Wiggle(curtain), run_time=0.5)
        self.play(curtain.animate.shift(LEFT * 9), FadeOut(xm), run_time=0.6)
        self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ጸሐፊው"))
        ok = check_mark(C_FACT, r=0.32).move_to(nb.page.get_corner(DR) + UL * 0.15).set_z_index(5)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.4), Flash(nb.page, color=C_FACT, line_length=0.3, num_lines=16, flash_radius=3.0),
                  Indicate(nb.txt, color=C_FACT, scale_factor=1.04), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ exam rule: read around the phrase
    def beat_rule(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        ph_txt = "would rather … otherwise" if not PORTRAIT else "would rather\n… otherwise"
        ph = pill(ph_txt, C_PHR, 36)
        bef = VGroup(lat("before", 32, color=C_WISH, weight=BOLD), am("በፊት", 32, weight=BOLD)).arrange(DOWN, buff=0.1)
        aft = VGroup(lat("after", 32, color=C_FACT, weight=BOLD), am("በኋላ", 32, weight=BOLD)).arrange(DOWN, buff=0.1)
        if PORTRAIT:   # stack top → bottom: reading order before · phrase · after
            bef = VGroup(lat("before", 32, color=C_WISH, weight=BOLD), am("በፊት", 32, weight=BOLD)).arrange(RIGHT, buff=0.2)
            aft = VGroup(lat("after", 32, color=C_FACT, weight=BOLD), am("በኋላ", 32, weight=BOLD)).arrange(RIGHT, buff=0.2)
            la = Arrow(DOWN, UP, color=C_WISH, stroke_width=6).scale(0.45)
            ra = Arrow(UP, DOWN, color=C_FACT, stroke_width=6).scale(0.45)
            row1 = VGroup(bef, la, ph, ra, aft).arrange(DOWN, buff=0.15)
        else:
            la = Arrow(RIGHT, LEFT, color=C_WISH, stroke_width=6).scale(0.6)
            ra = Arrow(LEFT, RIGHT, color=C_FACT, stroke_width=6).scale(0.6)
            row1 = VGroup(bef, la, ph, ra, aft).arrange(RIGHT, buff=0.25)
        row2 = VGroup(x_mark(r=0.22), am("የምንባቡ ርዕስ ብቻ", 36, weight=BOLD, color=C_GEN), MathTex("=", font_size=48),
                      am("ወጥመድ", 40, weight=BOLD, color=C_BAD)).arrange(RIGHT, buff=0.25)
        items = [head, row1] if short else [head, row1, row2]
        content = VGroup(*items).arrange(DOWN, buff=0.5)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        cardg = VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        if not short:
            c.until(self.at(c, "ከአገላለጹ"))
        self.play(FadeIn(ph, scale=0.8), run_time=0.35)
        self.play(GrowArrow(la), GrowArrow(ra), FadeIn(bef, shift=LEFT * 0.2), FadeIn(aft, shift=RIGHT * 0.2), run_time=0.6)
        self.play(Indicate(bef, color=C_WISH), Indicate(aft, color=C_FACT), run_time=0.5)
        if not short:
            c.until(self.at(c, "አጠቃላይ"))
            self.sfx("wrong", -14)
            self.play(FadeIn(row2, shift=UP * 0.2), run_time=0.5)
            self.play(Circumscribe(row2[3], color=C_BAD), run_time=max(1 / 30, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok: wish vs report on the scale
    def beat_tt_demo(self, c):
        bal = Balance(G["tt_P"], G["tt_a"], G["tt_s"], G["tt_base"])
        qc = quote_chip("¶3", "“… though I would rather report otherwise, …”", C_PHR, 6.3, 22).move_to([L["cx"], 4.4, 0])
        bub = thought(2.05, 1.5, ["society", "to blame"], 28, tail=RIGHT + UP)
        nb = notebook(1.7, 1.85, ["chosen", "the life", "styles"], 26, rings=4)
        wl = pill("wish", C_WISH, 22)
        rl = pill("report", C_FACT, 22)
        self.play(FadeIn(qc, shift=DOWN * 0.2), FadeIn(bal.stand), FadeIn(bal.beam), FadeIn(bal.pans), FadeIn(bal.hub),
                  run_time=0.5)
        c.until(self.at(c, "ምኞቱ"))
        bub.move_to(bal.pan(-1) + UP * (bub.height / 2 + 0.03))
        wl.move_to(bal.pan(-1) + DOWN * 0.68)
        self.sfx("pop", -12)
        self.play(FadeIn(bub, shift=DOWN * 0.5), FadeIn(wl, shift=UP * 0.3), run_time=0.4)
        bal.seat(bub, -1)
        wl.add_updater(lambda m: m.move_to(bal.pan(-1) + DOWN * 0.68))
        self.play(bal.th.animate.set_value(0.16), rate_func=rate_functions.ease_out_back, run_time=0.6)
        c.until(self.at(c, "ያየው"))
        nb.move_to(bal.pan(1) + UP * (nb.height / 2 + 0.03))
        rl.move_to(bal.pan(1) + DOWN * 0.68)
        self.sfx("thud", -10)
        self.play(FadeIn(nb, shift=DOWN * 0.5), FadeIn(rl, shift=UP * 0.3), run_time=0.4)
        bal.seat(nb, 1)
        rl.add_updater(lambda m: m.move_to(bal.pan(1) + DOWN * 0.68))
        self.play(bal.th.animate.set_value(-0.3), rate_func=rate_functions.ease_out_bounce, run_time=1.0)
        c.until(self.at(c, "እውነቱ"))
        ok = pill("honest report", C_FACT, 26).move_to([L["cx"], 3.15, 0])
        self.sfx("ding", -10)
        self.play(Flash(nb, color=C_FACT, line_length=0.25, num_lines=14), FadeIn(ok, shift=UP * 0.2),
                  wl.animate.set_opacity(0.4), bub.animate.set_opacity(0.45), run_time=0.6)
        self.wait(max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": True, "C": False, "D": False}
WHY = {"A": "አጠቃላይ ርዕስ · ¶3 አይደለም",
       "C": "አጠቃላይ ርዕስ · wish ≠ report የለም",
       "D": "'government' ¶3 ላይ የለም"}
HL = ("would", "rather", "report", "otherwise")


# =============================================================== YouTube 16:9
class YouTube(Q03):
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
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_PHR, scale_factor=1.2), run_time=c.left(0.6))
        with self.cue("optAB", subtitle=False) as c:   # options are on screen; a 2-line caption would cover them
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("zoom") as c:
            self.beat_zoom(c)
        with self.cue("words") as c:
            self.beat_words(c)
        with self.cue("wish") as c:
            self.beat_wish(c)
        with self.cue("report") as c:
            self.beat_report(c)
        with self.cue("though") as c:
            self.beat_though(c)
        with self.cue("scale") as c:
            self.beat_scale(c)
        with self.cue("testAC") as c:
            self.beat_testAC(c)
        with self.cue("testD") as c:
            self.beat_testD(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
        with self.cue("fear") as c:
            self.beat_fear(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["would rather = 'ቢሆን እመርጥ ነበር'",
                                "wish ≠ report (ምኞት ≠ እውነታ)",
                                "እውነቱን አይደብቅም → B"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "ጥያቄ 4 · ¶3 personal experience")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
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
            self.play(Indicate(self.q_hl, color=C_PHR, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_demo") as c:
            self.clear(0.3)
            self.beat_tt_demo(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c, short=True)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 4", 60, weight=BOLD, color=C_ACCENT)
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
