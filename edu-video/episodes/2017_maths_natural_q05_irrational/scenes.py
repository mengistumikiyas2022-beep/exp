"""2017 E.C. Maths (Natural) · Question 5 — which one is irrational? 3.4000 · √0.04 · 1.16222… · √29 (answer D).

What the animation shows:
    * hook: √0.04 and √29, both plain white, hover over two bins ("rational p/q" and "irrational") and keep
      swapping places with a "?" — the trap (a √ looks irrational) against the answer, neither singled out.
    * trap: option B's √ gets a red "√ ⇒ irrational?" chip; then B and D (both roots) pulse together.
    * rule: a "fraction machine" (hopper, gears, output slot, lamp) is built: it only prints p/q.
      Two warm-up examples: 0.5 = 1/2 (ends) and 0.333… = 1/3 (repeats).
    * A: the trailing zeros of 3.4000 fall off, 3.4 = 34/10 = 17/5; the card drops in, a blue 17/5 ticket comes out.
    * B: a 1 × 1 square cut into 100 cells; a 2 × 2 corner = 0.04, its side = 0.2 → √0.04 = 0.2 = 1/5 ticket.
    * C: a conveyor belt delivers 1 . 1 6 and then yellow "2" tiles that never stop (loop arrow);
      1000x and 100x with their yellow tails aligned, the tails cancel → 900x = 1046 → x = 523/450 ticket.
    * D: √29 goes in — the machine shakes, red lamp, smoke, a "?" ticket gets stuck.
    * tiles: 29 pink unit squares: 5 × 5 = 25 with 4 left over; the 6 × 6 frame still has 7 holes → 25 < 29 < 36.
    * zoom: number line 5…6 zooms ×10 three times (5.3–5.4, 5.38–5.39, 5.385–5.386) with a live digit readout;
      then the digits run on 5.385164807… : "ends? ✗ repeats? ✗".
Colour code: rational / p/q -> blue · irrational / √29 -> pink · repeating digit -> yellow · wrong -> red.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_RAT = "#38BDF8"            # rational, p/q -> blue
C_IRR = "#F472B6"            # irrational, √29 -> pink
C_REP = C_ACC                # the repeating digit -> yellow
C_MBODY = "#1F2937"
SQ29 = math.sqrt(29)          # 5.385164807134504

_vs.SUB_COLOURS += [(r"\birrational\b", C_IRR), (r"(?<!ir)\brational\b|p/q", C_RAT)]

VERDICT = {"A": False, "B": False, "C": False, "D": True}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------ layout
if PORTRAIT:
    G = dict(mpos=[-0.4, 0.3, 0], mscale=1.05, card=[-0.4, 3.1, 0], out=[2.15, 0.3, 0],
             shelf=[[-2.8, 1.6, 0], [-2.8, 0.55, 0], [-2.8, -0.5, 0]], shelf_w=1.3, tk=30,
             head=(L["cx"], 4.5), head_size=40, ws=[L["cx"], 2.8, 0])
else:
    G = dict(mpos=[2.6, -0.65, 0], mscale=1.15, card=[2.6, 2.4, 0], out=[5.65, -0.65, 0],
             shelf=[[5.9, 2.75, 0], [5.9, 1.65, 0], [5.9, 0.55, 0]], shelf_w=2.3, tk=40,
             head=(-3.0, 3.2), head_size=46, ws=[-3.1, 0.3, 0])


def gear(r, color, teeth=9):
    body = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0)
    tth = VGroup(*[Square(side_length=r * 0.42, fill_color=color, fill_opacity=1, stroke_width=0)
                   .rotate(a).move_to(rotate_vector(RIGHT * r, a)) for a in np.linspace(0, TAU, teeth, endpoint=False)])
    hole = Circle(radius=r * 0.33, fill_color=C_MBODY, fill_opacity=1, stroke_width=0)
    return VGroup(tth, body, hole)


def build_machine():
    """the fraction machine: it can only print p/q."""
    body = RoundedRectangle(corner_radius=0.22, width=3.2, height=2.2, fill_color=C_MBODY, fill_opacity=1,
                            stroke_color=C_ACCENT, stroke_width=4)
    top = body.get_top()[1]
    hopper = Polygon([-1.1, top + 0.9, 0], [1.1, top + 0.9, 0], [0.42, top, 0], [-0.42, top, 0],
                     fill_color="#273244", fill_opacity=1, stroke_color=C_ACCENT, stroke_width=4)
    label = mtx(r"\frac{p}{q}", C_RAT, 64).move_to(body.get_center() + LEFT * 0.75 + UP * 0.05)
    g1 = gear(0.36, "#64748B").move_to(body.get_center() + RIGHT * 0.55 + UP * 0.3)
    g2 = gear(0.26, "#94A3B8").move_to(body.get_center() + RIGHT * 1.05 + DOWN * 0.45)
    slot = Rectangle(width=0.14, height=0.9, fill_color=BG, fill_opacity=1, stroke_color=C_ACCENT, stroke_width=3
                     ).move_to(body.get_right())
    lamp = Dot(radius=0.13, color=DIM).move_to(body.get_corner(UL) + RIGHT * 0.32 + DOWN * 0.3)
    m = VGroup(body, hopper, label, g1, g2, slot, lamp)
    m.scale(G["mscale"]).move_to(G["mpos"])
    m.body, m.hopper, m.label, m.g1, m.g2, m.slot, m.lamp = body, hopper, label, g1, g2, slot, lamp
    return m


def ticket(letter, tex, color=C_RAT):
    s = G["tk"]
    t = VGroup(lat(letter, s, color=color, weight=BOLD), mtx(tex, INK, s + 6)).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.35, height=t.height + 0.24, fill_color="#0F2233",
                           fill_opacity=1, stroke_color=color, stroke_width=3)
    g = VGroup(box, t.move_to(box)).set_z_index(9)
    if g.width > G["shelf_w"]:
        g.scale_to_fit_width(G["shelf_w"])
    return g


def in_card(tex, color=INK, size=None):
    size = size or (46 if PORTRAIT else 54)
    t = mtx(tex, color, size)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.45, height=t.height + 0.3, fill_color=C_CARD,
                           fill_opacity=1, stroke_color=INK, stroke_width=2.5)
    return VGroup(box, t.move_to(box)).set_z_index(10)


def zoom_level(a, step, W, y, cx):
    """number line [a, a + 10·step] across width W: 11 ticks and the two end labels."""
    x0 = cx - W / 2
    ln = Line([x0, y, 0], [x0 + W, y, 0], color=INK, stroke_width=4)
    ticks = VGroup(*[Line([x0 + W * k / 10, y - (0.16 if k % 5 == 0 else 0.09), 0],
                          [x0 + W * k / 10, y + (0.16 if k % 5 == 0 else 0.09), 0], color=INK, stroke_width=3)
                     for k in range(11)])
    dec = max(0, round(-math.log10(step)) - 1)
    fmt = (lambda v: f"{v:.{dec}f}") if dec else (lambda v: f"{v:.0f}")
    size = 26 if PORTRAIT else 32
    labs = VGroup(lat(fmt(a), size, color=INK, weight=BOLD).next_to([x0, y, 0], DOWN, buff=0.28),
                  lat(fmt(a + 10 * step), size, color=INK, weight=BOLD).next_to([x0 + W, y, 0], DOWN, buff=0.28))
    g = VGroup(ln, ticks, labs)
    g.x0, g.W, g.a, g.step, g.y = x0, W, a, step, y
    return g


def xpos(lvl, v):
    return lvl.x0 + lvl.W * (v - lvl.a) / (10 * lvl.step)


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def at_seq(self, c, words, after="", early=0.08):
        """times of `words` said one after another (repeated words get their own times)."""
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(after) + len(after) if after and after in tts else 0
        out = []
        for w in words:
            j = tts.find(w, i)
            j = i if j < 0 else j
            t = c.dur * j / max(1, len(tts))
            if c.onsets:
                near = min(c.onsets, key=lambda o: abs(o - t))
                if abs(near - t) < 0.8:
                    t = near
            out.append(max(0.0, t - early))
            i = j + len(w)
        return out

    def header(self, mob, rt=0.4):
        mob.move_to([*G["head"], 0])
        fit(mob, (L["max_w"] - 0.4) if PORTRAIT else 7.0)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ hook: two roots, two bins, which is which?
    def beat_hook(self, c):
        big = 92 if PORTRAIT else 120
        r1 = VGroup(mtx(r"\sqrt{0.04}", INK, big))
        r2 = VGroup(mtx(r"\sqrt{29}", INK, big))
        if PORTRAIT:
            p1, p2, yb, bw = [L["cx"] - 1.6, 3.5, 0], [L["cx"] + 1.6, 3.5, 0], 0.7, 2.9
        else:
            p1, p2, yb, bw = [-3.2, 1.2, 0], [3.2, 1.2, 0], -1.6, 4.4
        r1.move_to(p1)
        r2.move_to(p2)

        def bin_(x, col, words):
            u = VMobject(stroke_color=col, stroke_width=6).set_points_as_corners(
                [[x - bw / 2, yb + 0.8, 0], [x - bw / 2, yb - 0.8, 0], [x + bw / 2, yb - 0.8, 0], [x + bw / 2, yb + 0.8, 0]])
            lab = words.move_to([x, yb - 0.2, 0])
            fit(lab, bw - 0.3)
            return VGroup(u, lab)
        s = 30 if PORTRAIT else 38
        b1 = bin_(p1[0], C_RAT, VGroup(lat("rational", s, color=C_RAT, weight=BOLD), mtx(r"\tfrac{p}{q}", C_RAT, s + 10)
                                       ).arrange(RIGHT, buff=0.2))
        b2 = bin_(p2[0], C_IRR, lat("irrational", s, color=C_IRR, weight=BOLD))
        q1 = lat("?", 64, color=C_ACC, weight=BOLD)
        q2 = lat("?", 64, color=C_ACC, weight=BOLD)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, scale=0.6), run_time=0.45)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -12)
        self.play(FadeIn(r2, scale=0.6), run_time=0.45)
        c.until(self.at(c, "የትኛው"))
        q1.next_to(b1[0], UP, buff=0.05).set_y((p1[1] + yb + 0.8) / 2)
        q2.next_to(b2[0], UP, buff=0.05).set_y((p2[1] + yb + 0.8) / 2)
        self.play(Create(b1[0]), Create(b2[0]), FadeIn(b1[1]), FadeIn(b2[1]), FadeIn(q1, scale=0.4), FadeIn(q2, scale=0.4),
                  run_time=0.6)
        while c.left() > 1.2:
            self.sfx("whoosh", -16)
            a, b = r1.get_center().copy(), r2.get_center().copy()
            self.play(r1.animate(path_arc=PI * 0.6).move_to(b), r2.animate(path_arc=PI * 0.6).move_to(a),
                      Wiggle(q1, scale_value=1.2), Wiggle(q2, scale_value=1.2), run_time=0.75)
            self.wait(0.15)
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(r1, r2, b1, b2, q1, q2)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_IRR)
        self.enlarge_opts()

    def enlarge_opts(self, k=1.45):
        """the short maths options come out small: grow them and their rows, then re-stack the card."""
        for row in self.opts:
            box, lt, body = row
            body.scale(k)
            lt.scale(1.15)
            box.stretch_to_fit_height(max(box.height, body.height + 0.26))
            lt.set_y(box.get_y())
            body.next_to(lt, RIGHT, buff=0.38 if not PORTRAIT else 0.28).set_y(box.get_y())
        self.opts.arrange(DOWN, buff=0.12 if PORTRAIT else 0.16)
        self.qcard.arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        avail = L["top"] - L["sub_top"]
        if self.qcard.height > avail:
            self.qcard.scale(avail / self.qcard.height)
        self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)

    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.15), run_time=0.4)
        self.tail(c)

    def beat_trap(self, c):
        b, d = self.opts[1], self.opts[3]
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.play(self.opts[0].animate.set_opacity(0.35), self.opts[2].animate.set_opacity(0.35),
                  b[0].animate.set_stroke(C_BAD, width=4), run_time=c.t(0.06))
        s = 24 if PORTRAIT else 28
        chip = self.row_chip(1, [lat("√  →  irrational ?", s, color=C_BAD, weight=BOLD)])
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(b[2], color=C_BAD, scale_factor=1.2), run_time=0.7)
        c.until(self.at(c, "ግን"))
        self.sfx("whoosh", -12)
        self.play(d[0].animate.set_stroke(C_ACC, width=4), b[0].animate.set_stroke(C_ACC, width=4), run_time=0.3)
        self.play(Indicate(b[2], color=C_ACC, scale_factor=1.25), Indicate(d[2], color=C_ACC, scale_factor=1.25),
                  run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)
        self.trap_marks = VGroup(chip)

    # ------------------------------------------------------------------ the fraction machine
    def show_machine(self, rt):
        self.mach = build_machine()
        m = self.mach
        self.play(DrawBorderThenFill(m.body), DrawBorderThenFill(m.hopper), run_time=rt * 0.45)
        self.play(Write(m.label), FadeIn(m.g1, scale=0.3), FadeIn(m.g2, scale=0.3), FadeIn(m.slot), FadeIn(m.lamp),
                  run_time=rt * 0.35)
        self.play(Rotate(m.g1, PI / 2), Rotate(m.g2, -PI * 0.7), run_time=rt * 0.2)
        self.shelf = VGroup()

    def feed(self, card, letter, tex, rt=1.6):
        """card drops into the hopper, gears turn, a blue p/q ticket slides out of the slot."""
        m = self.mach
        mouth = m.hopper.get_top() + DOWN * 0.05
        self.play(card.animate.move_to(mouth + UP * card.height / 2), run_time=rt * 0.22)
        self.sfx("whoosh", -16)
        self.play(card.animate.scale(0.25).move_to(m.hopper.get_bottom()).set_opacity(0), run_time=rt * 0.18)
        self.remove(card)
        self.sfx("tick", -12)
        self.play(Rotate(m.g1, PI), Rotate(m.g2, -PI * 1.4), m.lamp.animate.set_color(C_ACC), run_time=rt * 0.3)
        tk = ticket(letter, tex)
        start = m.slot.get_center()
        tk.move_to(start).scale(0.2)
        self.sfx("ding", -12)
        self.play(tk.animate.scale(5).move_to(G["out"]), m.lamp.animate.set_color(C_RAT), run_time=rt * 0.3)
        return tk

    def shelve(self, tk, rt=0.5):
        k = len(self.shelf)
        self.play(tk.animate.move_to(G["shelf"][k]), self.mach.lamp.animate.set_color(DIM), run_time=rt)
        self.shelf.add(tk)

    def beat_rule(self, c):
        hs = G["head_size"]
        self.header(VGroup(lat("rational", hs, color=C_RAT, weight=BOLD), mtx(r"= \frac{p}{q}", C_RAT, hs + 10)
                           ).arrange(RIGHT, buff=0.2), rt=c.t(0.06))
        self.show_machine(max(1.2, self.at(c, "ዴሲማሉ") - c.elapsed - 0.3))
        x = G["ws"][0]
        f1 = MathTex("0.5", "=", r"\frac{1}{2}", font_size=62, color=INK)
        f2 = MathTex("0.", "333", r"\ldots", "=", r"\frac{1}{3}", font_size=62, color=INK)
        f1[2].set_color(C_RAT)
        f2[4].set_color(C_RAT)
        f2[1].set_color(C_REP)
        f2[2].set_color(C_REP)
        e1 = VGroup(am("ያልቃል", 38, color=INK, weight=BOLD), f1).arrange(RIGHT, buff=0.35)
        e2 = VGroup(am("ይደጋገማል", 38, color=INK, weight=BOLD), f2).arrange(RIGHT, buff=0.35)
        VGroup(e1, e2).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([x, 0.5, 0])
        c.until(self.at(c, "ያልቃል"))
        self.sfx("pop", -12)
        self.play(FadeIn(e1, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ይደጋገማል"))
        self.sfx("pop", -12)
        self.play(FadeIn(e2, shift=UP * 0.2), run_time=max(0.3, min(0.5, c.left(0.6))))
        self.ws = VGroup(e1, e2)
        self.tail(c)

    def beat_machA(self, c):
        self.drop(self.ws, rt=0.3)
        self.header(am("A ወደ ማሽኑ", G["head_size"], weight=BOLD), rt=0.3)
        x = G["ws"][0]
        num = MathTex("3.4", "000", font_size=120, color=INK).move_to([x, 1.5, 0])
        num[1].set_color(DIM)
        self.play(FadeIn(num, shift=DOWN * 0.3), run_time=0.5)
        c.until(self.at(c, "ሶስት ነጥብ"))
        self.sfx("thud", -12)
        self.play(num[1].animate.shift(DOWN * 1.6).set_opacity(0), num[0].animate.move_to([x, 1.5, 0]),
                  run_time=0.7, rate_func=rush_into)
        self.remove(num[1])
        e = MathTex(r"= \frac{34}{10}", r"= \frac{17}{5}", font_size=84, color=INK).next_to([x, 1.5, 0], DOWN, buff=0.6)
        e[1].set_color(C_RAT)
        e.set_x(x)
        c.until(self.at(c, "ሰላሳ"))
        self.play(Write(e[0]), run_time=0.6)
        c.until(self.at(c, "ማለትም"))
        self.sfx("pop", -10)
        self.play(Write(e[1]), run_time=0.6)
        card = in_card("3.4000").move_to(G["card"])
        self.play(FadeIn(card, scale=0.6), run_time=0.3)
        tk = self.feed(card, "A", r"\frac{17}{5}", rt=max(1.0, min(1.8, c.left(0.75))))
        self.ws = VGroup(num[0], e)
        self.tk = tk
        self.tail(c)

    def beat_machB(self, c):
        self.shelve(self.tk, rt=0.4)
        self.drop(self.ws, rt=0.3)
        self.header(am("B፦ √0.04 = ?", G["head_size"], weight=BOLD), rt=0.3)
        side = 3.1
        cx, cy = -4.9, 0.55
        sq = Square(side_length=side, color=INK, stroke_width=3).move_to([cx, cy, 0])
        grid = VGroup(*[Line(sq.get_corner(DL) + RIGHT * side * k / 10, sq.get_corner(UL) + RIGHT * side * k / 10,
                             stroke_width=1, color=DIM) for k in range(1, 10)],
                      *[Line(sq.get_corner(DL) + UP * side * k / 10, sq.get_corner(DR) + UP * side * k / 10,
                             stroke_width=1, color=DIM) for k in range(1, 10)])
        one = lat("1", 36, color=DIM, weight=BOLD).next_to(sq, UP, buff=0.1)
        cell = side / 10
        corner = Square(side_length=2 * cell, fill_color=C_RAT, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2
                        ).move_to(sq.get_corner(DL) + (UP + RIGHT) * cell)
        br = Brace(corner, DOWN, buff=0.08, color=C_RAT)
        brl = mtx("0.2", C_RAT, 44).next_to(br, DOWN, buff=0.05)
        e1 = mtx(r"0.2 \times 0.2 = 0.04", INK, 60).move_to([-1.45, 1.4, 0])
        e2 = mtx(r"\sqrt{0.04} = 0.2 = \frac{1}{5}", INK, 64).move_to([-1.45, -0.1, 0])
        e2[0][-3:].set_color(C_RAT)
        for e in (e1, e2):
            if e.width > 3.4:
                e.scale_to_fit_width(3.4)
            e.set_x(-1.45)
        self.play(Create(sq), FadeIn(grid), FadeIn(one), run_time=0.7)
        c.until(self.at(c, "ዜሮ ነጥብ ሁለት"))
        self.sfx("pop", -12)
        self.play(GrowFromEdge(corner, DL), Write(e1), run_time=0.9)
        self.play(FadeIn(br), FadeIn(brl), Indicate(corner, color=C_ACC), run_time=0.6)
        c.until(self.at(c, "ስለዚህ"))
        self.play(Write(e2), run_time=0.8)
        card = in_card(r"\sqrt{0.04}").move_to(G["card"])
        self.play(FadeIn(card, scale=0.6), run_time=0.3)
        tk = self.feed(card, "B", r"\frac{1}{5}", rt=max(1.0, min(1.8, c.left(0.8))))
        self.ws = VGroup(sq, grid, one, corner, br, brl, e1, e2)
        self.tk = tk
        self.tail(c)

    def beat_conveyor(self, c):
        self.shelve(self.tk, rt=0.4)
        self.drop(self.ws, rt=0.3)
        self.header(am("C፦ 1.16222…", G["head_size"], weight=BOLD), rt=0.3)
        y, s = 0.6, 0.72
        x0 = -6.3
        belt = VGroup(Line([x0 - 0.2, y - s / 2 - 0.08, 0], [0.4, y - s / 2 - 0.08, 0], color=DIM, stroke_width=5),
                      Line([x0 - 0.2, y - s / 2 - 0.62, 0], [0.4, y - s / 2 - 0.62, 0], color=DIM, stroke_width=5))
        rollers = VGroup(*[VGroup(Circle(radius=0.24, color=DIM, stroke_width=4),
                                  Line(LEFT * 0.24, RIGHT * 0.24, color=DIM, stroke_width=3))
                           .move_to([x0 + 0.2 + k * 1.1, y - s / 2 - 0.35, 0]) for k in range(7)])

        def tile(ch, col, fill):
            b = RoundedRectangle(corner_radius=0.08, width=s, height=s, fill_color=fill, fill_opacity=1, stroke_color=col,
                                 stroke_width=2.5)
            return VGroup(b, lat(ch, 40, color=col, weight=BOLD).move_to(b))
        head = VGroup(*[tile(ch, INK, C_CARD) for ch in ("1", ".", "1", "6")])
        for k, t in enumerate(head):
            t.move_to([x0 + k * (s + 0.08), y, 0])
        self.play(Create(belt), FadeIn(rollers), LaggedStart(*[FadeIn(t, shift=LEFT * 0.4) for t in head], lag_ratio=0.2),
                  run_time=0.9)
        c.until(self.at(c, "ሁለት"))
        twos = VGroup()
        n2 = 4
        dt = max(0.3, min(0.5, (self.at(c, "የሚደጋገም") - c.elapsed - 1.0) / n2))
        for k in range(n2):
            t = tile("2", C_REP, "#2A2610").move_to([0.4, y, 0])
            tgt = [x0 + (4 + k) * (s + 0.08), y, 0]
            self.sfx("tick", -16)
            self.play(FadeIn(t), t.animate.move_to(tgt), *[Rotate(r, -PI) for r in rollers], run_time=dt, rate_func=linear)
            twos.add(t)
        dots = lat("…", 44, color=C_REP, weight=BOLD).next_to(twos, RIGHT, buff=0.15)
        loop = CurvedArrow(twos[-1].get_top() + UP * 0.1, twos[0].get_top() + UP * 0.1, angle=PI * 0.5, color=C_REP,
                           stroke_width=5, tip_length=0.2)
        ll = am("ለዘላለም", 28, color=C_REP, weight=BOLD).next_to(loop, UP, buff=0.08)
        self.play(FadeIn(dots), Create(loop), FadeIn(ll), run_time=0.5)
        c.until(self.at(c, "የሚደጋገም"))
        rule = VGroup(am("የሚደጋገም", 32, color=C_REP, weight=BOLD), mtx(r"\Rightarrow", INK, 40),
                      lat("rational", 32, color=C_RAT, weight=BOLD)).arrange(RIGHT, buff=0.2)
        rule.scale(1.25).move_to([-3.1, -1.5, 0])
        box = SurroundingRectangle(rule, color=C_RAT, buff=0.18, corner_radius=0.12)
        self.sfx("ding", -12)
        self.play(FadeIn(rule, shift=UP * 0.2), Create(box), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.ws = VGroup(belt, rollers, head, twos, dots, loop, ll, rule, box)
        self.tail(c)

    def beat_trick(self, c):
        self.drop(self.ws, rt=0.3)
        self.header(mtx(r"x = 1.16\overline{2}", INK, G["head_size"] + 10), rt=0.3)
        X0 = -2.4

        def row(lhs, ip, tl, y):
            r = MathTex(lhs, "=", ip, tl, font_size=62, color=INK)
            r[3].set_color(C_REP)
            r.shift([X0 - r[3].get_left()[0], y - r.get_y(), 0])
            return r
        r1 = row("1000x", "1162", r".222\ldots", 1.6)
        r2 = row("100x", "116", r".222\ldots", 0.6)
        minus = mtx("-", INK, 64).next_to(r2, LEFT, buff=0.3)
        bar = Line([r1.get_left()[0] - 0.3, 0.05, 0], [r1.get_right()[0] + 0.1, 0.05, 0], color=INK, stroke_width=4)
        r3 = MathTex("900x", "=", "1046", font_size=66, color=INK)
        r3.shift([X0 - r3[2].get_right()[0] + 0.0, -0.55 - r3.get_y(), 0])
        r3[2].set_color(C_RAT)
        c.until(self.at(c, "በአንድ"))
        self.play(Write(r1), run_time=0.8)
        self.play(Write(r2), run_time=0.7)
        c.until(self.at(c, "ስንቀንስ"))
        self.sfx("whoosh", -12)
        self.play(FadeIn(minus), Create(bar), Indicate(VGroup(r1[3], r2[3]), color=C_ACC, scale_factor=1.15), run_time=0.6)
        strike = VGroup(*[Line(t.get_corner(DL), t.get_corner(UR), color=C_BAD, stroke_width=5) for t in (r1[3], r2[3])])
        self.sfx("pop", -10)
        self.play(Create(strike), VGroup(r1[3], r2[3]).animate.set_opacity(0.3), run_time=0.5)
        c.until(self.at(c, "ዘጠኝ መቶ"))
        self.sfx("ding", -12)
        self.play(Write(r3), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.ws = VGroup(r1, r2, minus, bar, strike, r3)
        self.r3 = r3
        self.tail(c)

    def beat_fracC(self, c):
        keep = self.r3
        rest = [m for m in self.ws if m is not keep]
        self.drop(*rest, rt=0.3)
        self.play(keep.animate.move_to([-3.1, 1.4, 0]), run_time=0.4)
        e = mtx(r"x = \frac{1046}{900} = \frac{523}{450}", INK, 72).move_to([-3.1, -0.1, 0])
        e[0][-7:].set_color(C_RAT)
        self.play(Write(e), run_time=1.0)
        card = in_card(r"1.16222\ldots").move_to(G["card"])
        self.play(FadeIn(card, scale=0.6), run_time=0.3)
        tk = self.feed(card, "C", r"\frac{523}{450}", rt=max(1.0, min(1.8, c.left(0.7))))
        self.ws = VGroup(keep, e)
        self.tk = tk
        self.tail(c)

    def beat_jam(self, c, short=False):
        m = self.mach
        card = in_card(r"\sqrt{29}", C_IRR).move_to(G["card"])
        if not short:
            self.drop(self.ws, rt=0.25)
            self.header(am("D ወደ ማሽኑ", G["head_size"], weight=BOLD), rt=0.3)
            c.until(self.at(c, "ዲን"))
        k = 0.7 if short else 1.0
        self.play(FadeIn(card, scale=0.6), run_time=0.3 * k)
        mouth = m.hopper.get_top() + DOWN * 0.05
        self.play(card.animate.move_to(mouth + UP * card.height / 2), run_time=0.35 * k)
        self.play(card.animate.scale(0.25).move_to(m.hopper.get_bottom()).set_opacity(0), run_time=0.3 * k)
        self.remove(card)
        self.play(Rotate(m.g1, PI / 3), Rotate(m.g2, -PI / 2), run_time=0.35 * k)
        if not short:
            c.until(self.at(c, "ተጨናነቀ"))
        self.sfx("wrong", -8)
        puffs = VGroup(*[Circle(radius=0.18 + 0.06 * k, fill_color=DIM, fill_opacity=0.6, stroke_width=0)
                         .move_to(m.body.get_top() + RIGHT * (0.5 + 0.25 * k) * G["mscale"] + UP * 0.1) for k in range(3)])
        self.play(Wiggle(VGroup(m.body, m.hopper, m.label, m.g1, m.g2, m.slot), scale_value=1.04, rotation_angle=0.03 * TAU),
                  m.lamp.animate.set_color(C_BAD), m.body.animate.set_stroke(C_BAD),
                  LaggedStart(*[p.animate.shift(UP * 0.8).set_opacity(0) for p in puffs], lag_ratio=0.25), run_time=0.9 * k)
        self.remove(puffs)
        if not short:
            c.until(self.at(c, "ምንም"))
        stuck = VGroup(RoundedRectangle(corner_radius=0.1, width=0.9, height=0.8, fill_color="#3A1010", fill_opacity=1,
                                        stroke_color=C_BAD, stroke_width=3), lat("?", 40, color=C_BAD, weight=BOLD))
        stuck[1].move_to(stuck[0])
        stuck.move_to(m.slot.get_center() + RIGHT * 0.25).set_z_index(9)
        lab = VGroup(mtx(r"\frac{p}{q}", C_BAD, 40), x_mark(r=0.22)).arrange(RIGHT, buff=0.15)
        lab.next_to(stuck, RIGHT, buff=0.2)
        if PORTRAIT:
            lab.next_to(stuck, DOWN, buff=0.25)
        self.play(FadeIn(stuck, shift=RIGHT * 0.25), FadeIn(lab, scale=1.3), run_time=0.45 * k)
        if not short:
            self.play(Wiggle(stuck), run_time=max(0.3, min(0.7, c.left(0.5))))
        self.jam_objs = VGroup(stuck, lab)
        if not short:
            self.tail(c)

    # ------------------------------------------------------------------ 29 unit squares: never a full square
    def beat_tiles(self, c, short=False):
        if PORTRAIT:
            cell, ox, oy = 0.45, L["cx"] - 1.65, 3.9          # top-left of the 6×6 frame
        else:
            cell, ox, oy = 0.6, -5.9, 2.35
        pos = lambda r, k: np.array([ox + (k + 0.5) * cell, oy - (r + 0.5) * cell, 0])  # noqa: E731

        def unit():
            return Square(side_length=cell * 0.9, fill_color=C_IRR, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1.5)
        frame = DashedVMobject(Square(side_length=6 * cell, color=INK, stroke_width=3), num_dashes=40
                               ).move_to([ox + 3 * cell, oy - 3 * cell, 0])
        spare = [(0, 5), (1, 5), (2, 5), (3, 5)]
        ineq = MathTex("25", "<", "29", "<", "36", font_size=46 if PORTRAIT else 60, color=INK)
        ineq[2].set_color(C_IRR)
        ineq2 = MathTex("5", "<", r"\sqrt{29}", "<", "6", font_size=46 if PORTRAIT else 60, color=INK)
        ineq2[2].set_color(C_IRR)
        if PORTRAIT:
            VGroup(ineq, ineq2).arrange(RIGHT, buff=0.5).next_to(frame, DOWN, buff=0.3).set_x(L["cx"])
            fit(VGroup(ineq, ineq2), 6.0)
        else:
            VGroup(ineq, ineq2).arrange(DOWN, buff=0.45).move_to([3.4, 0.4, 0])
        if short:
            tiles = VGroup(*[unit().move_to(pos(i // 5, i % 5)) for i in range(25)],
                           *[unit().move_to(pos(r, k)) for r, k in spare])
            self.play(LaggedStart(*[FadeIn(t, scale=0.4) for t in tiles], lag_ratio=0.03), run_time=0.8)
        else:
            rng = np.random.default_rng(5)
            hx, hy = ox + 6 * cell + 1.6, oy - 3 * cell
            tiles = VGroup(*[unit().move_to([hx + rng.uniform(-1.0, 1.0), hy + rng.uniform(-0.9, 0.9), 0])
                             .rotate(rng.uniform(-0.6, 0.6)) for _ in range(29)])
            cnt = lat("29", 48, color=C_IRR, weight=BOLD).next_to([hx, hy + 1.1, 0], UP, buff=0.1)
            self.header(am("29 = ካሬ ይሆናል?", G["head_size"], weight=BOLD), rt=0.3)
            self.play(LaggedStart(*[FadeIn(t, scale=0.4) for t in tiles], lag_ratio=0.03), FadeIn(cnt), run_time=1.0)
            c.until(self.at(c, "አምስት በአምስት"))
            self.sfx("whoosh", -14)
            self.play(*[Transform(t, unit().move_to(pos(i // 5, i % 5))) for i, t in enumerate(tiles[:25])], run_time=1.2)
            l25 = mtx(r"5 \times 5 = 25", INK, 48).next_to([ox + 2.5 * cell, oy - 6 * cell, 0], DOWN, buff=0.2)
            left = VGroup(*tiles[25:])
            slots = [[hx - 0.75 + 0.5 * k, hy, 0] for k in range(4)]
            self.play(FadeIn(l25), *[Transform(t, unit().move_to(p)) for t, p in zip(left, slots)], run_time=0.6)
            p4 = mtx("+4", C_IRR, 44).next_to(left, UP, buff=0.2)
            c.until(self.at(c, "አራት"))
            self.sfx("pop", -12)
            self.play(FadeIn(p4, scale=1.4), Wiggle(left), run_time=0.6)
            self.play(Write(ineq), run_time=0.6)
            c.until(self.at(c, "ስድስት"))
            self.play(Create(frame), FadeOut(cnt), run_time=0.6)
            self.play(*[t.animate.move_to(pos(r, k)) for t, (r, k) in zip(left, spare)], FadeOut(p4), run_time=0.7)
        holes = VGroup(*[Square(side_length=cell * 0.9, stroke_color=C_BAD, stroke_width=3, fill_opacity=0).move_to(pos(r, k))
                         for r, k in [(4, 5), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (5, 5)]])
        m7 = mtx("-7", C_BAD, 40 if PORTRAIT else 44).next_to(holes[-1], RIGHT, buff=0.2)
        if short:
            self.play(Create(frame), Write(ineq), run_time=0.5)
        else:
            c.until(self.at(c, "ሰባት"))
        self.sfx("wrong", -14)
        self.play(LaggedStart(*[Create(h) for h in holes], lag_ratio=0.1), FadeIn(m7), run_time=0.5 if short else 0.8)
        self.play(Write(ineq2), run_time=max(0.3, min(0.7, c.left(0.6))))
        self.tiles = VGroup(tiles, frame, holes, m7, ineq, ineq2)
        if not short:
            self.tiles.add(l25)
            self.tail(c)

    # ------------------------------------------------------------------ zoom into √29 on the number line
    def beat_zoom(self, c):
        if PORTRAIT:
            W, y, cx, ry, rsize = 6.0, 1.7, L["cx"], 3.9, 60
        else:
            W, y, cx, ry, rsize = 11.5, -0.4, 0.0, 2.3, 72

        def rd(s):
            m = MathTex(r"\sqrt{29}", r"\approx", s, font_size=rsize, color=INK)
            m[0].set_color(C_IRR)
            m.move_to([cx, ry, 0])
            return fit(m, L["max_w"] - 0.3)
        lv = zoom_level(5, 0.1, W, y, cx)
        r = MathTex("5", "<", r"\sqrt{29}", "<", "6", font_size=rsize, color=INK).move_to([cx, ry, 0])
        r[2].set_color(C_IRR)
        fit(r, L["max_w"] - 0.3)
        mk = VGroup(Triangle(fill_color=C_IRR, fill_opacity=1, stroke_width=0).scale(0.17).rotate(PI),
                    mtx(r"\sqrt{29}", C_IRR, 40 if PORTRAIT else 46))
        mk[1].next_to(mk[0], UP, buff=0.06)
        mk.set_z_index(8)

        def mk_at(level):
            return np.array([xpos(level, SQ29), level.y + 0.2 + mk.height / 2, 0])
        mk.move_to(mk_at(lv))
        zoomtag = lat("×10", 34, color=C_ACC, weight=BOLD).move_to([cx + W / 2 - 0.4, y + 1.2, 0])
        self.play(Create(lv[0]), FadeIn(lv[1]), FadeIn(lv[2]), FadeIn(r), run_time=0.7)
        self.sfx("pop", -12)
        self.play(FadeIn(mk, shift=DOWN * 0.4), run_time=0.4)
        times = self.at_seq(c, ["ሶስት", "ስምንት", "አምስት"], after="ነጥብ")
        levels = [(5.3, 0.01, 3, "5.3"), (5.38, 0.001, 8, "5.38"), (5.385, 0.0001, 5, "5.385")]
        cur, cur_r = lv, r
        for (a, step, idx, s), t in zip(levels, times):
            hl = Rectangle(width=cur.W / 10, height=0.5, fill_color=C_IRR, fill_opacity=0.3, stroke_color=C_IRR,
                           stroke_width=2).move_to([cur.x0 + cur.W * (idx + 0.5) / 10, cur.y, 0])
            self.play(FadeIn(hl), run_time=0.25)
            c.until(t - 0.6)
            nxt = zoom_level(a, step, W, y, cx)
            new_r = rd(s + r"\ldots")
            self.sfx("whoosh", -14)
            self.play(hl.animate.stretch_to_fit_width(W).move_to([cx, y, 0]).set_fill(opacity=0.0).set_stroke(opacity=0),
                      FadeOut(cur[1]), FadeOut(cur[2]), FadeIn(nxt[1]), FadeIn(nxt[2]), mk.animate.move_to(mk_at(nxt)),
                      FadeOut(cur_r, shift=UP * 0.15), FadeIn(new_r, shift=UP * 0.15), FadeIn(zoomtag, scale=1.5), run_time=0.6)
            self.remove(hl, cur[0])
            self.add(nxt[0])
            self.play(FadeOut(zoomtag), run_time=0.15)
            cur, cur_r = nxt, new_r
        c.until(self.at(c, "ዲጂቶቹ"))
        full = rd(r"5.385164807\ldots")
        self.play(FadeOut(cur_r), FadeIn(full), run_time=0.5)
        s = 28 if PORTRAIT else 32
        q1 = VGroup(am("ያልቃል?", s, color=INK, weight=BOLD), x_mark(r=0.2)).arrange(RIGHT, buff=0.15)
        q2 = VGroup(am("ይደጋገማል?", s, color=INK, weight=BOLD), x_mark(r=0.2)).arrange(RIGHT, buff=0.15)
        VGroup(q1, q2).arrange(RIGHT, buff=0.8).next_to(full, DOWN, buff=0.35).set_x(cx)
        c.until(self.at(c, "አያልቁም"))
        self.sfx("pop", -12)
        self.play(FadeIn(q1, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "አይደጋገሙም"))
        self.sfx("pop", -12)
        self.play(FadeIn(q2, shift=UP * 0.2), run_time=0.35)
        stamp = lat("irrational", 40 if PORTRAIT else 48, color=C_IRR, weight=BOLD)
        sbox = SurroundingRectangle(stamp, color=C_IRR, buff=0.15, corner_radius=0.12, stroke_width=4)
        st = VGroup(sbox, stamp).rotate(0.08).move_to([cx, y - (1.3 if PORTRAIT else 1.5), 0])
        self.play(FadeIn(st, scale=1.6), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ answer helpers
    def reset_rows(self):
        for row in self.opts:   # undo the trap's dimming / outlines
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(mtx(r"\sqrt{0.04} = \sqrt{0.2^2} = 0.2", INK, 48), mtx(r"\Rightarrow", INK, 44),
                    lat("rational", 34, color=C_RAT, weight=BOLD)).arrange(RIGHT, buff=0.25)
        l2 = VGroup(mtx(r"25 < 29 < 36", INK, 48), mtx(r"\Rightarrow", INK, 44), mtx(r"\sqrt{29}", C_IRR, 48),
                    lat("irrational", 34, color=C_IRR, weight=BOLD)).arrange(RIGHT, buff=0.25)
        l2[0][0][3:5].set_color(C_IRR)
        content = VGroup(head, l1, l2).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "ከስሩ"))
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.6)
        c.until(self.at(c, "ከሌለ"))
        self.sfx("ding", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l2, color=C_IRR), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)


def why_chips():
    s = 22 if PORTRAIT else 26
    return {"A": [mtx(r"= \frac{17}{5}", INK, s + 10), lat("rational", s, color=C_RAT, weight=BOLD)],
            "B": [mtx(r"= 0.2 = \frac{1}{5}", INK, s + 10), lat("rational", s, color=C_RAT, weight=BOLD)],
            "C": [mtx(r"= \frac{523}{450}", INK, s + 10), lat("rational", s, color=C_RAT, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("irrational",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Indicate(self.q_hl, color=C_IRR, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts1") as c:
            self.beat_opts(c, (0, 1), ("ኤ፣", "ቢ፣"))
        with self.cue("opts2") as c:
            self.beat_opts(c, (2, 3), ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("rule") as c:
            self.clear(c.t(0.05))
            self.beat_rule(c)
        with self.cue("machA") as c:
            self.beat_machA(c)
        with self.cue("machB") as c:
            self.beat_machB(c)
        with self.cue("conveyor") as c:
            self.beat_conveyor(c)
        with self.cue("trick") as c:
            self.beat_trick(c)
        with self.cue("fracC") as c:
            self.beat_fracC(c)
        with self.cue("jam") as c:
            self.shelve(self.tk, rt=0.35)
            self.beat_jam(c)
        with self.cue("tiles") as c:
            self.clear(c.t(0.05))
            self.beat_tiles(c)
        with self.cue("zoom") as c:
            self.clear(c.t(0.05))
            self.beat_zoom(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ያለቀ / የሚደጋገም decimal → rational",
                                "29 perfect square አይደለም (25 < 29 < 36)",
                                "√29 = 5.385… → irrational"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "trig graph · የትሪጎኖሜትሪ ግራፍ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("irrational",))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_IRR, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_abc") as c:
            self.clear(0.25)
            self.show_machine(0.9)
            items = [("ኤ፣", "A", "3.4000", r"\frac{17}{5}"), ("ቢ፣", "B", r"\sqrt{0.04}", r"\frac{1}{5}"),
                     ("ሲ", "C", r"1.16222\ldots", r"\frac{523}{450}")]
            for k, (mk, letter, src, res) in enumerate(items):
                c.until(self.at(c, mk))
                card = in_card(src).move_to(G["card"])
                self.play(FadeIn(card, scale=0.6), run_time=0.25)
                tk = self.feed(card, letter, res, rt=1.3)
                self.shelve(tk, rt=0.35)
            self.tail(c)
        with self.cue("tt_d") as c:
            self.beat_jam(c, short=True)
            c.until(self.at(c, "ሃያ"))
            self.drop(self.mach, self.shelf, self.jam_objs, rt=0.3)
            self.beat_tiles(c, short=True)
            self.tail(c)
        with self.cue("zoom") as c:
            self.clear(c.t(0.04))
            self.beat_zoom(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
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
