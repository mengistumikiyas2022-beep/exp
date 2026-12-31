"""2017 E.C. Maths (Natural) · Question 10 — A = {x | 1 ≤ x ≤ 10}, B = {x | −1 ≤ x ≤ 10}: the relative complement of A
with respect to B. Answer D: {x | −1 ≤ x < 1}.

What the animation shows:
    * hook: a number line; B (blue bar) and A (orange bar) appear, A drops onto B and lifts away with the part it
      covers; at x = 1 a yellow ring flickers between ● and ○ — does 1 stay or leave? (nothing decided yet)
    * trap: C and D side by side, the only difference (≤ vs <) circled, each with its own little ●─● / ●─○ picture.
    * define: B \\ A = {x | x ∈ B and x ∉ A} with a Venn picture (A inside B, the B-only ring shaded).
    * line: B = [−1, 10] and A = [1, 10] drawn on the number line (filled endpoints, guide lines).
    * remove: A drops onto B and lifts off with B's [1, 10]; only [−1, 1] is left, with a "?" at x = 1.
    * endpoint: the line zooms in on [−2, 3]; probe cards x = 1 (1 ≤ 1 ≤ 10 → 1 ∈ A → leaves, ○) and
      x = −1 (1 ≰ −1 → −1 ∉ A → stays, ●).
    * result: the title turns into B \\ A = {x | −1 ≤ x < 1}; dashed links ≤ → ● and < → ○; a yellow pointer with a
      live x readout slides from −1 up to 0.99; "= [−1, 1)".
    * answer D, why A / B / C fail (chips), exam tip, recap, next: Question 11.
Colour code: B blue · A orange · the point under test / trap symbol yellow · stays green · leaves / wrong red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

CB = "#38BDF8"      # set B -> blue
CA = "#FB923C"      # set A -> orange
CQ = C_ACC          # the point under test / the trap symbol -> yellow
FPS = 1 / 30

VERDICT = {"A": False, "B": False, "C": False, "D": True}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def ptex(parts, size):
    """MathTex from [(tex, color), ...]."""
    m = MathTex(*[t for t, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def chip(parts, color, fill=C_PANEL, pad=(0.45, 0.3), buff=0.18, direction=RIGHT):
    g = VGroup(*parts).arrange(direction, buff=buff)
    box = RoundedRectangle(corner_radius=0.14, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.97)
    return VGroup(box, g.move_to(box))


def closed_dot(color, r):
    return Dot(radius=r, color=color).set_z_index(6)


def open_dot(color, r):
    return Circle(radius=r * 0.92, stroke_color=color, stroke_width=5, fill_color=BG, fill_opacity=1).set_z_index(6)


def q_ring(r):
    """the undecided endpoint: a yellow dashed ring."""
    return DashedVMobject(Circle(radius=r * 1.25, color=CQ, stroke_width=4), num_dashes=10).set_z_index(7)


class NL:
    """a number line from lo to hi drawn between x0 and x1 at height y (not a mobject: holds the parts)."""

    def __init__(self, lo, hi, x0, x1, y, lab_size, labels, r, bar_w):
        self.lo, self.hi, self.y, self.r, self.bar_w = lo, hi, y, r, bar_w
        self.axis = NumberLine(x_range=[lo, hi, 1], length=x1 - x0, color=DIM, stroke_width=3, tick_size=0.08,
                               include_tip=False).move_to([(x0 + x1) / 2, y, 0])
        self.labels = {}
        for v in labels:
            t = mtx(str(v) if v >= 0 else "-%d" % -v, DIM, lab_size)
            t.next_to(self.axis.n2p(v), DOWN, buff=0.18)
            if v < 0:   # centre the digit, not the minus sign, under the tick
                t.shift(LEFT * 0.06)
            self.labels[v] = t
        self.lab = VGroup(*self.labels.values())

    def p(self, v, h=0.0):
        return self.axis.n2p(v) + UP * h

    def bar(self, a, b, color, h=0.0):
        return Line(self.p(a, h), self.p(b, h), color=color, stroke_width=self.bar_w).set_z_index(3)


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q10"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ layout
    def k(self):
        if PORTRAIT:
            return dict(full=(-2, 11, -3.4, 2.8), zoom=(-2, 3, -3.2, 2.6), y0=0.2, hA=0.95, title_y=4.55, lab=30,
                        zlab=38, flab=(-1, 0, 1, 5, 10), r=0.13, zr=0.18, bw=12, zbw=15, title_size=72, setlab=36)
        return dict(full=(-2, 11, -6.2, 6.2), zoom=(-2, 3, -5.6, 5.6), y0=-0.75, hA=0.85, title_y=2.95, lab=30,
                    zlab=36, flab=tuple(range(-2, 12)), r=0.12, zr=0.16, bw=12, zbw=14, title_size=72, setlab=36)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def make_nl(self, zoom=False):
        k = self.k()
        lo, hi, x0, x1 = k["zoom"] if zoom else k["full"]
        labels = tuple(range(lo, hi + 1)) if zoom else k["flab"]
        return NL(lo, hi, x0, x1, k["y0"], k["zlab"] if zoom else k["lab"], labels, k["zr"] if zoom else k["r"],
                  k["zbw"] if zoom else k["bw"])

    def title_q(self):
        k = self.k()
        t = ptex([("B", CB), (r"\setminus", INK), ("A", CA), ("=", INK), ("?", CQ)], k["title_size"])
        return t.move_to([L["cx"], k["title_y"], 0])

    def build_sets(self):
        """B on the axis (split at 1 into a left and a right piece), A as a bar above it with guide lines."""
        k = self.k()
        nl = self.make_nl()
        h, r = k["hA"], nl.r
        self.nl = nl
        self.Bl, self.Br = nl.bar(-1, 1, CB), nl.bar(1, 10, CB)
        self.dBl, self.dBr = closed_dot(CB, r).move_to(nl.p(-1)), closed_dot(CB, r).move_to(nl.p(10))
        self.barA = nl.bar(1, 10, CA, h)
        self.dAl, self.dAr = closed_dot(CA, r).move_to(nl.p(1, h)), closed_dot(CA, r).move_to(nl.p(10, h))
        self.Agrp = VGroup(self.barA, self.dAl, self.dAr)
        self.guides = VGroup(*[DashedLine(nl.p(v, h - 0.12), nl.p(v, 0.12), color=CA, stroke_width=2,
                                          stroke_opacity=0.6, dash_length=0.06) for v in (1, 10)])
        self.labA = ptex([("A", CA), ("=", CA), ("[1,\\,10]", CA)], k["setlab"]).move_to(nl.p(5.5, h + 0.42))
        lb_y = nl.labels[0].get_bottom()[1] - 0.38
        self.labB = ptex([("B", CB), ("=", CB), ("[-1,\\,10]", CB)], k["setlab"]).move_to([nl.p(4.5)[0], lb_y, 0])

    def lift_A(self, rt_drop=0.45, rt_lift=0.8):
        """A drops onto B, then lifts off taking B's [1, 10] (and both dots at 1 and 10) with it."""
        k = self.k()
        self.sfx("thud", -14)
        self.play(FadeOut(self.guides), self.Agrp.animate.shift(DOWN * k["hA"]), run_time=rt_drop)
        self.remove(self.guides)
        self.Br.set_z_index(4)
        gone = VGroup(self.Agrp, self.Br, self.dBr)
        self.sfx("whoosh", -12)
        self.play(gone.animate.shift(UP * 1.5).set_opacity(0), self.Br.animate.shift(UP * 1.5).set_color(CA)
                  .set_opacity(0), run_time=rt_lift)
        self.remove(gone, self.Agrp, self.Br, self.dBr)

    # ------------------------------------------------------------------ hook: does 1 stay or leave?
    def beat_hook(self, c):
        self.build_sets()
        nl = self.nl
        title = self.title_q()
        self.play(Create(nl.axis), FadeIn(nl.lab), FadeIn(title, shift=DOWN * 0.2), run_time=0.6)
        self.sfx("pop", -12)
        self.play(Create(self.Bl), Create(self.Br), FadeIn(self.dBl, scale=0.5), FadeIn(self.dBr, scale=0.5),
                  run_time=0.6)
        self.until_at(c, "ስብስብ ኤን", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(self.Agrp, shift=DOWN * 0.3), FadeIn(self.guides), run_time=0.45)
        self.until_at(c, "ስናወጣ", 0.3)
        self.lift_A(0.35, 0.65)
        r = nl.r
        ring = q_ring(r).move_to(nl.p(1))
        qm = lat("?", 64 if not PORTRAIT else 54, color=CQ, weight=BOLD).next_to(ring, UP, buff=0.25)
        self.until_at(c, "ቁጥር አንድ", 0.2)
        self.sfx("pop", -10)
        self.play(Create(ring), FadeIn(qm, shift=DOWN * 0.2), run_time=0.4)
        self.until_at(c, "ይቀራል", 0.2)
        cd, od = closed_dot(CQ, r).move_to(nl.p(1)), open_dot(CQ, r).move_to(nl.p(1))
        cur = None
        for m in (cd, od, cd.copy(), od.copy()):
            self.sfx("tick", -16)
            self.play(*([FadeOut(cur, run_time=0.05)] if cur is not None else []), FadeIn(m), run_time=0.28)
            if cur is not None:
                self.remove(cur)
            cur = m
        self.play(FadeOut(cur), Wiggle(qm), Wiggle(title[-1]), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.remove(cur)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("relative complement",))

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.6))
        self.tail(c)

    def beat_opts(self, c, idx, marks):
        for i, mk in zip(idx, marks):
            self.until_at(c, mk, 0.05)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        if idx[-1] == len(self.opts) - 1:
            self.wait(max(FPS, c.left(0.7)))
            self.opts[idx[-1]][0].set_stroke(DIM, width=2.5)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ trap: C vs D differ in one symbol (YouTube)
    def beat_trap(self, c):
        title = am("ወጥመዱ", 50, weight=BOLD, color=C_BAD).move_to([0, 2.95, 0])
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)

        def card(letter, sym, closed, x):
            st = MathTex(r"\{x \mid -1 \le x", sym, r"1\}", font_size=56, color=INK)
            lt = lat(letter, 44, color=C_ACCENT, weight=BOLD)
            head = VGroup(lt, st).arrange(RIGHT, buff=0.45)
            nl = NL(-2, 2, -2.2, 2.2, 0, 30, (-1, 0, 1), 0.13, 10)
            seg = nl.bar(-1, 1, CB)
            d0 = closed_dot(CB, 0.13).move_to(nl.p(-1))
            d1 = (closed_dot(INK, 0.13) if closed else open_dot(INK, 0.13)).move_to(nl.p(1))
            pic = VGroup(nl.axis, nl.lab, seg, d0, d1)
            body = VGroup(head, pic).arrange(DOWN, buff=0.55)
            box = RoundedRectangle(corner_radius=0.2, width=5.8, height=3.9, stroke_color=DIM, stroke_width=3,
                                   fill_color=C_PANEL, fill_opacity=1)
            g = VGroup(box, body.move_to(box)).move_to([x, 0.15, 0])
            g.sym, g.head, g.pic, g.end = st[1], head, pic, d1
            return g
        cC = card("C", r"\le", True, -3.45)
        cD = card("D", "<", False, 3.45)
        self.until_at(c, "ሲ እና ዲ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(cC[0]), FadeIn(cC.head, shift=UP * 0.2), FadeIn(cD[0]), FadeIn(cD.head, shift=UP * 0.2),
                  run_time=0.6)
        self.until_at(c, "በአንድ ምልክት", 0.2)
        rings = VGroup(*[Circle(radius=0.3, color=CQ, stroke_width=5).move_to(g.sym) for g in (cC, cD)])
        self.sfx("pop", -10)
        self.play(Create(rings), run_time=0.5)
        self.play(*[Wiggle(r) for r in rings], run_time=0.6)
        self.until_at(c, "ቁጥር አንድ", 0.2)
        self.play(FadeIn(cC.pic), FadeIn(cD.pic), run_time=0.6)
        self.until_at(c, "ይካተታል", 0.2)
        halo = VGroup(*[Circle(radius=0.3, color=CQ, stroke_width=4).move_to(g.end) for g in (cC, cD)])
        q = lat("?", 90, color=CQ, weight=BOLD).move_to([0, 0.15, 0])
        self.sfx("tick", -10)
        self.play(Create(halo), FadeIn(q, scale=0.6), run_time=0.5)
        self.play(Wiggle(q), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ define: B \ A with a Venn picture (YouTube)
    def beat_define(self, c):
        head = tex_line("relative complement of $A$ with respect to $B$", 40, hl=("relative complement",))
        head.move_to([0, 2.95, 0])
        f = ptex([("B", CB), (r"\setminus", INK), ("A", CA), ("=", INK), (r"\{\,x\mid", INK), (r"x\in B", CB),
                  (r",\ ", INK), (r"x\notin A", CA), (r"\,\}", INK)], 50)
        f.move_to([-3.2, 1.2, 0])
        l1 = VGroup(mtx(r"x\in B", CB, 44), am("B ውስጥ ያሉ", 32, weight=BOLD, color=CB)).arrange(RIGHT, buff=0.35)
        l2 = VGroup(mtx(r"x\notin A", CA, 44), am("A ውስጥ የሌሉ", 32, weight=BOLD, color=CA)).arrange(RIGHT, buff=0.35)
        VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(f, DOWN, buff=0.6).align_to(f, LEFT)
        # Venn: A inside B
        cx, cy = 3.7, 0.2
        Bs = Ellipse(width=5.6, height=3.6, color=CB, stroke_width=4).move_to([cx, cy, 0])
        As = Ellipse(width=2.5, height=1.9, color=CA, stroke_width=4).move_to([cx + 1.1, cy - 0.1, 0])
        ring = Difference(Bs, As, color=CB, fill_opacity=0.35, stroke_width=0)
        tB = mtx("B", CB, 48).move_to([cx - 2.75, cy + 1.6, 0])
        tA = mtx("A", CA, 48).move_to(As)
        tBA = ptex([("B", CB), (r"\setminus", INK), ("A", CA)], 46).move_to([cx - 1.25, cy - 0.15, 0])
        self.play(Write(head), run_time=1.2)
        self.play(FadeIn(f[:5], shift=UP * 0.2), Create(Bs), FadeIn(tB), Create(As), FadeIn(tA), run_time=1.0)
        self.until_at(c, "ቢ ውስጥ ያሉ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(f[5:7], shift=UP * 0.2), FadeIn(l1, shift=RIGHT * 0.2),
                  Bs.animate.set_fill(CB, 0.25), run_time=0.6)
        self.until_at(c, "ግን ኤ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(f[7:], shift=UP * 0.2), FadeIn(l2, shift=RIGHT * 0.2), Bs.animate.set_fill(CB, 0),
                  FadeIn(ring), As.animate.set_fill(BG, 1), run_time=0.7)
        self.until_at(c, "አባላት", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(tBA, scale=0.7), Circumscribe(f, color=C_ACC, buff=0.12),
                  run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the two sets on the number line (YouTube)
    def beat_line(self, c):
        self.build_sets()
        nl = self.nl
        self.ttl = self.title_q()
        self.play(Create(nl.axis), FadeIn(nl.lab), FadeIn(self.ttl, shift=DOWN * 0.2), run_time=1.0)
        self.until_at(c, "ቢ ከአሉታዊ", 0.15)
        self.sfx("pop", -12)
        self.play(Create(self.Bl), Create(self.Br), FadeIn(self.dBl, scale=0.5), FadeIn(self.dBr, scale=0.5),
                  FadeIn(self.labB, shift=UP * 0.2), run_time=0.9)
        self.until_at(c, "ኤ ከአንድ", 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(self.Agrp, shift=DOWN * 0.3), FadeIn(self.labA, shift=DOWN * 0.2), run_time=0.7)
        self.play(Create(self.guides), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ remove A from B
    def beat_remove(self, c, fresh=False):
        if fresh:   # TikTok: the line and both sets straight away
            self.build_sets()
            nl = self.nl
            self.ttl = self.title_q()
            self.play(FadeIn(self.ttl, shift=DOWN * 0.2), Create(nl.axis), FadeIn(nl.lab), run_time=0.5)
            self.play(Create(self.Bl), Create(self.Br), FadeIn(self.dBl), FadeIn(self.dBr), FadeIn(self.labB),
                      run_time=0.45)
            self.play(FadeIn(self.Agrp, shift=DOWN * 0.3), FadeIn(self.labA), FadeIn(self.guides), run_time=0.45)
        nl = self.nl
        self.until_at(c, "ስናነሳ", 0.6)
        self.play(FadeOut(self.labA), FadeOut(self.labB), run_time=0.3)
        self.remove(self.labA, self.labB)
        self.lift_A(0.45, 0.85)
        self.until_at(c, "ከአሉታዊ", 0.15)
        br = Brace(self.Bl, UP, buff=0.12, color=CB)
        bt = am("ይቀራል", 30 if PORTRAIT else 34, weight=BOLD, color=CB).next_to(br, UP, buff=0.1)
        self.sfx("pop", -12)
        self.play(GrowFromCenter(br), FadeIn(bt, shift=UP * 0.15), self.Bl.animate.set_stroke(width=nl.bar_w + 4),
                  run_time=0.6)
        self.until_at(c, "ብቻ", 0.15)
        self.ring1 = q_ring(nl.r).move_to(nl.p(1))
        self.qm1 = lat("?", 44 if PORTRAIT else 50, color=CQ, weight=BOLD).next_to(self.ring1, UR, buff=0.05)
        self.sfx("tick", -10)
        self.play(Create(self.ring1), FadeIn(self.qm1, scale=0.6), self.Bl.animate.set_stroke(width=nl.bar_w),
                  run_time=0.5)
        self.brace1 = VGroup(br, bt)
        self.play(Wiggle(self.qm1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ endpoints: zoom in, test x = 1 and x = −1
    def beat_endpoint(self, c):
        k = self.k()
        nl = self.nl
        z = self.make_nl(zoom=True)
        self.drop(self.brace1, rt=0.25)
        self.play(ReplacementTransform(nl.axis, z.axis), FadeOut(nl.lab), FadeIn(z.lab),
                  self.Bl.animate.put_start_and_end_on(z.p(-1), z.p(1)).set_stroke(width=z.bar_w),
                  self.dBl.animate.scale(z.r / nl.r).move_to(z.p(-1)),
                  self.ring1.animate.scale(z.r / nl.r).move_to(z.p(1)), FadeOut(self.qm1), run_time=0.8)
        self.remove(nl.lab, self.qm1)
        self.nl = nl = z
        s = 40 if PORTRAIT else 42
        # x = 1: in A -> leaves
        c1 = ptex([("x=1:", CQ), (r"\ 1\le 1\le 10", INK), (r"\ \Rightarrow\ 1\in A", CA)], s)
        c1b = VGroup(am("ስለዚህ ይወጣል", s - 8, weight=BOLD, color=C_BAD), open_dot(CB, 0.13).set_z_index(0))
        c1b.arrange(RIGHT, buff=0.25)
        card1 = chip([c1, c1b], CA, direction=DOWN, buff=0.22)
        c1b.set_opacity(0)
        # x = −1: not in A -> stays
        c2 = ptex([("x=-1:", CQ), (r"\ 1\nleq -1", INK), (r"\ \Rightarrow\ -1\notin A", CA)], s)
        c2b = VGroup(am("ስለዚህ ይቀራል", s - 8, weight=BOLD, color=C_GOOD), closed_dot(CB, 0.13).set_z_index(0))
        c2b.arrange(RIGHT, buff=0.25)
        card2 = chip([c2, c2b], C_GOOD, direction=DOWN, buff=0.22)
        c2b.set_opacity(0)
        for cd in (card1, card2):
            fit(cd, L["max_w"])
        if PORTRAIT:
            card1.move_to([L["cx"], 2.35, 0])
            card2.move_to([L["cx"], -1.35, 0])
        else:
            card1.move_to([2.6, 1.35, 0])
            card2.move_to([-3.75, 1.35, 0])
        link1 = DashedLine(card1.get_bottom(), z.p(1, 0.25), color=CQ, stroke_width=2.5)
        if PORTRAIT:
            link2 = DashedLine(card2.get_top(), z.p(-1) + DOWN * 0.62, color=CQ, stroke_width=2.5)
        else:
            link2 = DashedLine(card2.get_bottom(), z.p(-1, 0.25), color=CQ, stroke_width=2.5)
        self.until_at(c, "ቁጥር አንድ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(card1[0]), FadeIn(c1, shift=UP * 0.15), Create(link1), run_time=0.6)
        self.until_at(c, "ስለዚህ", 0.25)
        lead = closed_dot(CA, z.r).move_to(z.p(1))
        hole = open_dot(CB, z.r).move_to(z.p(1))
        self.add(lead)
        self.sfx("whoosh", -12)
        self.play(FadeOut(self.ring1), FadeIn(hole), lead.animate.shift(UP * 1.1).set_opacity(0),
                  c1b.animate.set_opacity(1), run_time=0.7)
        self.remove(lead, self.ring1)
        self.hole = hole
        self.until_at(c, "አሉታዊ አንድ ግን", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(card2[0]), FadeIn(c2, shift=UP * 0.15), Create(link2), run_time=0.6)
        self.until_at(c, "ስለሌለ", 0.1)
        self.sfx("ding", -12)
        self.play(c2b.animate.set_opacity(1), Flash(self.dBl, color=C_GOOD, line_length=0.2, num_lines=12,
                                                    flash_radius=0.3), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.ep_cards = VGroup(card1, card2, link1, link2)
        self.tail(c)

    # ------------------------------------------------------------------ result: the set-builder answer (YouTube)
    def beat_result(self, c):
        z = self.nl
        self.drop(self.ep_cards, rt=0.3)
        f = ptex([("B", CB), (r"\setminus", INK), ("A", CA), ("=", INK), (r"\{x\mid -1", INK), (r"\le", C_GOOD),
                  ("x", INK), ("<", C_BAD), (r"1\}", INK)], 60)
        f.move_to([0, 2.9, 0])
        self.play(ReplacementTransform(self.ttl[:4], f[:4]), FadeOut(self.ttl[4]), FadeIn(f[4:], shift=LEFT * 0.2),
                  run_time=0.8)
        self.remove(self.ttl)
        lk1 = DashedLine(f[5].get_bottom() + DOWN * 0.08, z.p(-1, 0.22), color=C_GOOD, stroke_width=3)
        lk2 = DashedLine(f[7].get_bottom() + DOWN * 0.08, z.p(1, 0.22), color=C_BAD, stroke_width=3)
        self.until_at(c, "ከአሉታዊ", 0.15)
        self.play(Create(lk1), Flash(self.dBl, color=C_GOOD, line_length=0.18, num_lines=10, flash_radius=0.28),
                  run_time=0.5)
        xT = ValueTracker(-1.0)
        ptr = Triangle(color=CQ, fill_color=CQ, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI)
        ptr.set_z_index(8)
        ptr.add_updater(lambda m: m.move_to(z.p(xT.get_value(), 0.42)))
        ro = self.readout("x", xT, "", decimals=2, color=CQ, size=46)
        ro.move_to([-4.6, 1.35, 0])
        self.play(FadeIn(ptr), FadeIn(ro), run_time=0.3)
        self.play(xT.animate.set_value(0.99), run_time=2.2, rate_func=smooth)
        self.until_at(c, "ከአንድ በታች", 0.15)
        self.sfx("pop", -12)
        self.play(Create(lk2), Flash(self.hole, color=C_BAD, line_length=0.18, num_lines=10, flash_radius=0.3),
                  run_time=0.5)
        self.until_at(c, "ቁጥሮች", 0.2)
        iv = ptex([("=", INK), ("[", C_GOOD), (r"-1,\,1", INK), (")", C_BAD)], 60).next_to(f, RIGHT, buff=0.25)
        grp = VGroup(f, iv)
        shift = -grp.get_center()[0]
        self.sfx("ding", -10)
        self.play(FadeIn(iv, shift=LEFT * 0.2), run_time=0.45)
        if grp.get_right()[0] > config.frame_width / 2 - 0.3:   # never off the right edge
            self.play(grp.animate.shift(RIGHT * shift), run_time=0.3)
        box = SurroundingRectangle(grp, color=C_ACC, buff=0.15, corner_radius=0.12)
        self.play(Create(box), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal (YouTube)
    def beat_why(self, c):
        s = 32
        items = [(0, "ምርጫ ኤ", [mtx("0.5", C_BAD, s), am("ጎድሏል", s - 8, weight=BOLD)]),
                 (1, "ባዶ", [mtx(r"\emptyset=A\setminus B", C_BAD, s)]),
                 (2, "ምርጫ ሲ", [mtx(r"1\in A", C_BAD, s), am("መውጣት አለበት", s - 8, weight=BOLD)])]
        for i, mk, parts in items:
            self.until_at(c, mk, 0.05)
            ch = self.row_chip(i, parts, C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(am("1. ከ B ጀምሩ፣ A ን አውጡ፦", 34, weight=BOLD),
                    ptex([("B", CB), (r"\setminus", INK), ("A", CA)], 50)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(am("2. ጫፎቹን አንድ በአንድ ፈትሹ፦", 34, weight=BOLD), mtx(r"\in A", CA, 46),
                    Arrow(LEFT * 0.4, RIGHT * 0.4, color=INK, stroke_width=5, buff=0), open_dot(CB, 0.14),
                    am("·", 34), mtx(r"\notin A", CA, 46), Arrow(LEFT * 0.4, RIGHT * 0.4, color=INK, stroke_width=5,
                                                                 buff=0), closed_dot(CB, 0.14)
                    ).arrange(RIGHT, buff=0.22)
        content = VGroup(head, l1, l2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        for m in (*l2[3:4], *l2[7:8]):
            m.set_z_index(0)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        self.until_at(c, "ከቢ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከዚያ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l2, color=C_ACC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok tip
    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        rule = VGroup(am("ጫፉ", 36, weight=BOLD), mtx(r"\in A", CA, 56),
                      Arrow(LEFT * 0.45, RIGHT * 0.45, color=INK, stroke_width=6, buff=0),
                      open_dot(CB, 0.18)).arrange(RIGHT, buff=0.3)
        nl = NL(-2, 2, -2.5, 2.5, 0, 30, (-1, 0, 1), 0.15, 11)
        seg = nl.bar(-1, 1, CB)
        d0 = closed_dot(CB, 0.15).move_to(nl.p(-1))
        d1 = open_dot(CB, 0.15).move_to(nl.p(1))
        pic = VGroup(nl.axis, nl.lab, seg, d0, d1)
        res = ptex([(r"\{x\mid -1\le x", INK), ("<", C_BAD), (r"1\}", INK)], 56)
        content = VGroup(head, rule, pic, res).arrange(DOWN, buff=0.5)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        for m in (rule[3], d0, d1):
            m.set_z_index(6)
        seg.set_z_index(5)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.4)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.until_at(c, "ጫፉ", 0.2)
        self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.45)
        self.until_at(c, "አብሮ", 0.25)
        self.sfx("pop", -12)
        self.play(FadeIn(pic), FadeIn(res, shift=UP * 0.2), run_time=0.5)
        self.play(Flash(d1, color=C_BAD, line_length=0.18, num_lines=10, flash_radius=0.3),
                  run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.06))
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_highlight_word(c, frac=0.4)
        with self.cue("opts1") as c:
            self.beat_opts(c, (0, 1), ("ምርጫ ኤ", "ምርጫ ቢ"))
        with self.cue("opts2") as c:
            self.beat_opts(c, (2, 3), ("ምርጫ ሲ", "ምርጫ ዲ"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.clear(c.t(0.04))
            self.beat_trap(c)
        with self.cue("define") as c:
            self.clear(c.t(0.04))
            self.beat_define(c)
        with self.cue("line") as c:
            self.clear(c.t(0.04))
            self.beat_line(c)
        with self.cue("remove") as c:
            self.beat_remove(c)
        with self.cue("endpoint") as c:
            self.beat_endpoint(c)
        with self.cue("result") as c:
            self.beat_result(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["B \\ A = B ውስጥ ያሉ፣ A ውስጥ የሌሉ",
                                "1 ∈ A → 1 ይወጣል (○)",
                                "[−1, 1) → መልሱ D"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 11, "local minimum · local maximum")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("remove") as c:
            self.clear(c.t(0.04))
            self.beat_remove(c, fresh=True)
        with self.cue("endpoint") as c:
            self.beat_endpoint(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 11", 60, weight=BOLD, color=C_ACCENT)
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
