"""2017 E.C. Maths (Natural) · Question 9 — f(x) = x³ + 2x + 1, g(x) = x² + 1: which of f/g, f + g, f − g, f·g is
stated correctly? Answer C: f − g = x³ − x² + 2x.

What the animation shows:
    * hook: f and g, then four equal tiles "f + g = ?", "f − g = ?", "f · g = ?", "f ÷ g = ?" (none singled out).
    * trap: two mistake cards — mixing unlike terms (x³ + x² = 2x⁵ ✗) and forgetting the sign (−(x² + 1) = −x² + 1 ✗).
    * like terms = power bins: four coloured columns x³ | x² | x | 1; the terms of f and g fly into their bins, the two
      1's merge into 2, an x³ that tries to join the x² bin bounces back.
    * align: the bins become a column grid, f's empty x² slot is filled with a dimmed 0x².
    * a bar of the four options (A ÷, B +, C −, D ×) tracks which one is being checked.
    * sum: column by column, f + g = x³ + x² + 2x + 2; B's x³ + x² has two empty red slots.
    * difference: the minus flies onto every sign of g (+ → −, yellow), +1 and −1 cancel with a puff → 0; then
      x³ − x² + 2x is collected and boxed.
    * product: a box-method table (f terms × g terms, cells coloured by power), collected into x⁵ + 3x³ + x² + 2x + 1;
      the (+1)(+1) cell is circled; D's row underneath has its three wrong terms boxed in red.
    * quotient: graphs of f/g (white) and A's (x² + 1)/(x − 1) (red, dashed); a dot slides to x = 0 with live readouts
      f/g = 1.00 vs A = −1.00.
    * check: x = 1 bars f(1) = 4, g(1) = 2, f − g = 2 and C's 1 − 1 + 2 = 2 (same height).
    * answer C, why A / B / D fail (chips), exam tip, recap, next: Question 10.
Colour code (by power, everywhere): x⁵ violet · x³ sky blue · x² orange · x pink · constants light grey ·
flipped signs yellow · matching value teal · wrong red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C5, C3, C2, C1, C0 = "#C084FC", "#38BDF8", "#FB923C", "#F472B6", "#CBD5E1"
PCOL = {5: C5, 3: C3, 2: C2, 1: C1, 0: C0}
C_FLIP = C_ACC        # flipped signs -> yellow
C_MATCH = "#2DD4BF"   # matching value -> teal
C_FBAR, C_GBAR = "#818CF8", "#E879F9"
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"x³", C3), (r"x²", C2), (r"x⁵", C5)]

VERDICT = {"A": False, "B": False, "C": True, "D": False}

F_TERMS = [(None, "x^3", 3), ("+", "0x^2", 2), ("+", "2x", 1), ("+", "1", 0)]
G_TERMS = [None, ("+", "x^2", 2), None, ("+", "1", 0)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def term(sign, body, p, size, sc=INK):
    """one polynomial term as MathTex(sign, body); .sign / .body / .p attributes."""
    if sign:
        m = MathTex(sign, body, font_size=size)
        m[0].set_color(sc)
        m[1].set_color(PCOL[p])
        m.sign, m.body = m[0], m[1]
    else:
        m = MathTex(body, font_size=size, color=PCOL[p])
        m.sign, m.body = None, m[0]
    m.p = p
    return m


def ptex(parts, size):
    """MathTex from [(tex, color), ...]."""
    m = MathTex(*[t for t, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def chip(parts, color, fill=BG, pad=(0.4, 0.26), buff=0.18):
    g = VGroup(*parts).arrange(RIGHT, buff=buff)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, g.move_to(box))


class Fn:
    """duck-typed tracker for readout(): get_value() of a function."""
    def __init__(self, f):
        self.f = f

    def get_value(self):
        return self.f()


def fq(x):
    return (x ** 3 + 2 * x + 1) / (x ** 2 + 1)


def fa(x):
    return (x ** 2 + 1) / (x - 1)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ layout
    def lay(self):
        if PORTRAIT:
            return dict(cols=[-1.65, -0.35, 0.95, 2.2], cw=1.22, lab_x=-2.85, op_x=-3.3, hy=3.95, fy=3.0, gy=2.0,
                        ry=0.85, top=4.4, bot=0.35, size=44, lab_size=40, eq_y=-0.45, rule=(-3.45, 2.85), title_y=4.85)
        return dict(cols=[-3.0, -1.0, 1.0, 3.0], cw=1.75, lab_x=-5.0, op_x=-6.15, hy=2.25, fy=1.35, gy=0.45,
                    ry=-0.65, top=2.65, bot=-2.05, size=54, lab_size=44, eq_y=-1.55, rule=(-6.5, 4.0), title_y=None)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def place(self, m, j, base):
        """term m centred on column j, its bottom on baseline `base`."""
        k = self.lay()
        m.move_to([k["cols"][j], 0, 0])
        m.shift(UP * (base - m.get_bottom()[1]))
        return m

    # ------------------------------------------------------------------ hook: four operations, one is right
    def defs(self, size):
        f = ptex([("f(x)=", INK), ("x^3", C3), ("+", INK), ("2x", C1), ("+", INK), ("1", C0)], size)
        g = ptex([("g(x)=", INK), ("x^2", C2), ("+", INK), ("1", C0)], size)
        return f, g

    def hook_pic(self):
        f, g = self.defs(46 if PORTRAIT else 52)
        tiles = VGroup()
        for tex in ("f+g", "f-g", r"f\cdot g", r"f\div g"):
            m = MathTex(tex, "=", "?", font_size=58 if PORTRAIT else 62)
            m[2].set_color(C_ACC)
            box = RoundedRectangle(corner_radius=0.16, width=2.9 if PORTRAIT else 2.75, height=1.35 if PORTRAIT else 1.5,
                                   stroke_color=DIM, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
            t = VGroup(box, m.move_to(box))
            t.q = m[2]
            tiles.add(t)
        badge = chip([am("ትክክል የሆነው አንዱ ብቻ!", 40 if PORTRAIT else 42, weight=BOLD)], C_ACC, fill=C_PANEL,
                     pad=(0.6, 0.36))
        if PORTRAIT:
            f.move_to([L["cx"], 4.35, 0])
            g.move_to([L["cx"], 3.45, 0])
            tiles.arrange_in_grid(2, 2, buff=(0.3, 0.3)).move_to([L["cx"], 1.2, 0])
            badge.move_to([L["cx"], -1.0, 0])
        else:
            VGroup(f, g).arrange(RIGHT, buff=1.3).move_to([0, 2.55, 0])
            tiles.arrange(RIGHT, buff=0.35).move_to([0, 0.35, 0])
            badge.move_to([0, -1.6, 0])
        fit(badge, L["max_w"])
        return f, g, tiles, badge

    def beat_hook(self, c):
        f, g, tiles, badge = self.hook_pic()
        self.sfx("whoosh", -12)
        self.play(Write(f), Write(g), run_time=1.0)
        for t, mk in zip(tiles, ("ስንደምር", "ስንቀንስ", "ስናባዛ", "ስናካፍል")):
            self.until_at(c, mk, 0.15)
            self.sfx("pop", -12)
            self.play(FadeIn(t, scale=0.7), run_time=0.35)
        self.until_at(c, "ትክክሉ", 0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(badge, shift=UP * 0.2), run_time=0.45)
        self.until_at(c, "የትኛው", 0.2)
        self.play(*[Wiggle(t.q) for t in tiles], run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)
        self.hookg = VGroup(f, g, tiles, badge)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=())

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.42))
        self.until_at(c, "ከአራቱ")
        self.play(Circumscribe(self.q_stem, color=C_ACC, buff=0.08), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    def beat_opts(self, c, marks=("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
        for i, mk in enumerate(marks):
            c.until(self.at(c, mk) if i else 0)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ the trap: two classic mistakes (YouTube)
    def beat_trap(self, c):
        title = am("ወጥመዱ", 50, weight=BOLD, color=C_BAD).move_to([0, 2.95, 0])
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)

        def card(head, formula):
            h = am(head, 30, weight=BOLD)
            fit(h, 5.6)
            g = VGroup(h, formula).arrange(DOWN, buff=0.55)
            box = RoundedRectangle(corner_radius=0.18, width=6.1, height=3.2, stroke_color=C_BAD, stroke_width=3,
                                   fill_color=C_PANEL, fill_opacity=1)
            return VGroup(box, g.move_to(box))
        f1 = ptex([("x^3", C3), ("+", INK), ("x^2", C2), ("=", INK), ("2x^5", C_BAD)], 60)
        k1 = card("1. ተመሳሳይ ያልሆኑ terms መቀላቀል", f1).move_to([-3.25, 0.1, 0])
        f2 = ptex([("-", C_FLIP), ("(", INK), ("x^2", C2), ("+", INK), ("1", C0), (")", INK), ("=", INK),
                   ("-x^2", C2), ("+1", C_BAD)], 56)
        k2 = card("2. ስንቀንስ ምልክቱን መርሳት", f2).move_to([3.25, 0.1, 0])
        self.until_at(c, "ተመሳሳይ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(k1[0]), FadeIn(k1[1][0]), FadeIn(f1[0:3]), run_time=0.5)
        self.until_at(c, "ተርሞችን", 0.2)
        a, b = f1[0].copy(), f1[2].copy()
        self.play(a.animate.move_to(f1[4]), b.animate.move_to(f1[4]), run_time=0.5)
        self.play(ReplacementTransform(VGroup(a, b), f1[4]), FadeIn(f1[3]), run_time=0.4)
        x1 = x_mark(r=0.24).next_to(f1, RIGHT, buff=0.25)
        self.sfx("wrong", -12)
        self.play(FadeIn(x1, scale=0.5), run_time=0.3)
        self.until_at(c, "ወይም", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(k2[0]), FadeIn(k2[1][0]), FadeIn(f2[0:7]), run_time=0.5)
        self.play(FadeIn(f2[7:], shift=RIGHT * 0.2), run_time=0.4)
        self.until_at(c, "ምልክቱን", 0.2)
        ring = SurroundingRectangle(f2[8], color=C_BAD, buff=0.1, corner_radius=0.1, stroke_width=4)
        x2 = x_mark(r=0.22).next_to(ring, DOWN, buff=0.15)
        self.sfx("wrong", -12)
        self.play(Create(ring), FadeIn(x2, scale=0.5), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the column grid (power bins)
    def build_stripes(self):
        k = self.lay()
        st, hd = VGroup(), VGroup()
        for j, (p, tx) in enumerate(((3, "x^3"), (2, "x^2"), (1, "x"), (0, "1"))):
            st.add(RoundedRectangle(corner_radius=0.14, width=k["cw"], height=k["top"] - k["bot"], stroke_width=0,
                                    fill_color=PCOL[p], fill_opacity=0.09
                                    ).move_to([k["cols"][j], (k["top"] + k["bot"]) / 2, 0]))
            hd.add(mtx(tx, PCOL[p], 30 if PORTRAIT else 34).move_to([k["cols"][j], k["hy"], 0]))
        self.stripes = VGroup(st, hd)
        return self.stripes

    def build_rows(self):
        """f row (with the 0x² placeholder), g row, labels, rule; nothing added to the scene."""
        k = self.lay()
        s = k["size"]
        self.f = [self.place(term(sg, b, p, s), j, k["fy"]) for j, (sg, b, p) in enumerate(F_TERMS)]
        self.f[1].set_opacity(0.6)
        self.g = [None if t is None else self.place(term(t[0], t[1], t[2], s), j, k["gy"])
                  for j, t in enumerate(G_TERMS)]
        names = ("f", "g") if PORTRAIT else ("f(x)", "g(x)")
        self.fl = mtx(names[0], INK, k["lab_size"]).move_to([k["lab_x"], k["fy"] + 0.2, 0])
        self.gl = mtx(names[1], INK, k["lab_size"]).move_to([k["lab_x"], k["gy"] + 0.2, 0])
        ry = k["gy"] - 0.4
        self.rule = Line([k["rule"][0], ry, 0], [k["rule"][1], ry, 0], color=INK, stroke_width=3)

    def op_sign(self, s, color=INK):
        k = self.lay()
        return mtx(s, color, k["size"]).move_to([k["op_x"], k["gy"] + 0.18, 0])

    def res_label(self, tex):
        k = self.lay()
        return mtx(tex, INK, k["lab_size"] - 6).move_to([k["lab_x"], k["ry"] + 0.2, 0])

    # ------------------------------------------------------------------ like terms: power bins (YouTube)
    def beat_like(self, c):
        k = self.lay()
        f, g = self.defs(46)
        VGroup(f, g).arrange(RIGHT, buff=1.4).move_to([0, 3.3, 0])
        st = self.build_stripes()
        self.play(FadeIn(f), FadeIn(g), FadeIn(st[0]), Write(st[1]), run_time=1.0)
        self.defs_top = VGroup(f, g)
        self.until_at(c, "የሚደመሩትና", 0.2)
        s = k["size"]
        # copies of the bare terms fly into their bins
        fly = [(f[1], "x^3", C3, 0, k["fy"]), (f[3], "2x", C1, 2, k["fy"]), (f[5], "1", C0, 3, k["fy"]),
               (g[1], "x^2", C2, 1, k["gy"]), (g[3], "1", C0, 3, k["gy"])]
        self.bin_terms = []
        anims = []
        for src, tx, col, j, base in fly:
            tgt = self.place(MathTex(tx, font_size=s, color=col), j, base)
            cp = src.copy()
            self.bin_terms.append(tgt)
            anims.append(ReplacementTransform(cp, tgt))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.18), run_time=1.6)
        self.until_at(c, "ተመሳሳይ", 0.2)
        # the two 1's merge (same bin) ...
        one_f, one_g = self.bin_terms[2], self.bin_terms[4]
        two = self.place(MathTex("2", font_size=s, color=C0), 3, k["ry"])
        a, b = one_f.copy(), one_g.copy()
        self.play(a.animate.move_to(two), b.animate.move_to(two), run_time=0.5)
        ok = check_mark(r=0.22).next_to(two, RIGHT, buff=0.15)
        self.sfx("ding", -12)
        self.play(ReplacementTransform(VGroup(a, b), two), FadeIn(ok, scale=0.5), run_time=0.4)
        # ... an x³ that tries to join the x² bin bounces back
        x3 = self.bin_terms[0].copy()
        home = x3.get_center()
        self.play(x3.animate.move_to([k["cols"][1] - 0.2, k["ry"] + 0.25, 0]), run_time=0.45)
        no = x_mark(r=0.22).move_to([k["cols"][1] + 0.45, k["ry"] + 0.25, 0])
        self.sfx("wrong", -12)
        self.play(FadeIn(no, scale=0.5), x3.animate.move_to(home), run_time=0.45)
        self.remove(x3)
        self.until_at(c, "ተርሞች", 0.2)
        cap = am("አንድ ቀለም = አንድ ኃይል", 32, weight=BOLD, color=C_ACC).move_to([0, k["eq_y"], 0])
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.like_demo = VGroup(two, ok, no, cap)
        self.tail(c)

    def beat_align(self, c):
        k = self.lay()
        self.drop(self.like_demo, rt=0.3)
        self.build_rows()
        f, g = self.f, self.g
        # bin copies become proper signed terms in the f / g rows
        olds = self.bin_terms
        news = [f[0], f[2], f[3], g[1], g[3]]
        self.play(*[ReplacementTransform(o, n) for o, n in zip(olds, news)], Write(self.fl), Write(self.gl),
                  run_time=1.0)
        self.until_at(c, "ኤፍ ውስጥ", 0.1)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.1, width=k["cw"] - 0.25, height=0.85, color=C2,
                                               stroke_width=3), num_dashes=24).move_to(
            [k["cols"][1], k["fy"] + 0.3, 0])
        self.play(Create(slot), run_time=0.5)
        self.until_at(c, "የለም", 0.2)
        self.play(Wiggle(slot), run_time=0.6)
        self.until_at(c, "ዜሮ", 0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(f[1], scale=0.6), run_time=0.45)
        self.play(FadeOut(slot), Circumscribe(f[1], color=C2, buff=0.08), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.remove(slot)
        self.tail(c)

    # ------------------------------------------------------------------ options bar (YouTube)
    def build_ops(self):
        chips = VGroup()
        for L_, tex in (("A", r"f\div g"), ("B", "f+g"), ("C", "f-g"), ("D", r"f\cdot g")):
            lt = lat(L_, 30, color=C_ACCENT, weight=BOLD)
            t = mtx(tex, INK, 40)
            q = lat("?", 30, color=C_ACC, weight=BOLD)
            g = VGroup(lt, t, q).arrange(RIGHT, buff=0.22)
            box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.5, height=0.68, stroke_color=DIM,
                                   stroke_width=2.5, fill_color=C_PANEL, fill_opacity=1)
            ch = VGroup(box, g.move_to(box))
            ch.letter, ch.q = L_, q
            chips.add(ch)
        chips.arrange(RIGHT, buff=0.4).move_to([0, 3.3, 0])
        self.ops = chips
        return chips

    def ops_single(self):
        """make the options bar ONE top-level mobject (LaggedStart leaves a wrapper group; clear(keep=) needs it)."""
        for m in list(self.mobjects):
            if m is not self.ops and any(x in self.ops.get_family() for x in m.get_family()):
                self.remove(m)
        self.add(self.ops)

    def op_chip(self, letter):
        return [ch for ch in self.ops if ch.letter == letter][0]

    def op_active(self, letter, rt=0.3):
        anims = [ch[0].animate.set_stroke(C_ACC if ch.letter == letter else DIM, width=4 if ch.letter == letter else 2.5)
                 for ch in self.ops]
        self.play(*anims, run_time=rt)

    def op_mark(self, letter, rt=0.35):
        ch = self.op_chip(letter)
        m = x_mark(r=0.16).move_to(ch.q)
        self.sfx("wrong", -14)
        self.play(ch.q.animate.set_opacity(0), FadeIn(m, scale=0.5), ch[1][1].animate.set_opacity(0.55), run_time=rt)
        ch.add(m)
        self.ops_single()

    def beat_lab(self, c):
        ops = self.build_ops()
        self.play(FadeOut(self.defs_top, shift=UP * 0.3), run_time=0.4)
        self.remove(self.defs_top)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(ch, shift=DOWN * 0.3) for ch in ops], lag_ratio=0.25), run_time=1.4)
        self.ops_single()
        self.until_at(c, "በአኒሜሽን", 0.2)
        self.play(LaggedStart(*[Indicate(ch.q, color=C_ACC, scale_factor=1.0) for ch in ops], lag_ratio=0.2),
                  run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ f + g, column by column
    def collect(self, j, R, sources, rt=0.6):
        cps = VGroup(*[s.copy() for s in sources])
        self.add(cps)
        self.play(ReplacementTransform(cps, R), run_time=rt)

    def beat_sum(self, c):
        k = self.lay()
        s = k["size"]
        self.op_active("B")
        op = self.op_sign("+")
        rl = self.res_label("f+g")
        self.play(FadeIn(op, scale=0.6), Create(self.rule), FadeIn(rl), run_time=0.6)
        R = [self.place(term(None, "x^3", 3, s), 0, k["ry"]), self.place(term("+", "x^2", 2, s), 1, k["ry"]),
             self.place(term("+", "2x", 1, s), 2, k["ry"]), self.place(term("+", "2", 0, s), 3, k["ry"])]
        for j, mk in enumerate(("ኤክስ ኪዩብ", "ኤክስ ስኩዌር", "ሁለት ኤክስ", "ሲደመር ሁለት እና")):
            self.until_at(c, mk, 0.2)
            src = [self.f[j]] + ([self.g[j]] if self.g[j] is not None else [])
            self.collect(j, R[j], src, 0.55)
        # B's version: x³ + x² with two empty slots
        by = k["ry"] - 0.95
        bl = lat("B", 36, color=C_ACCENT, weight=BOLD).move_to([k["lab_x"], by + 0.22, 0])
        b0 = self.place(term(None, "x^3", 3, s - 6), 0, by)
        b1 = self.place(term("+", "x^2", 2, s - 6), 1, by)
        holes = VGroup(*[DashedVMobject(RoundedRectangle(corner_radius=0.1, width=k["cw"] - 0.3, height=0.7,
                                                         color=C_BAD, stroke_width=3), num_dashes=20
                                        ).move_to([k["cols"][j], by + 0.25, 0]) for j in (2, 3)])
        rt = max(0.3, min(0.7, c.left(0.5)))
        self.sfx("wrong", -14)
        self.play(FadeIn(VGroup(bl, b0, b1), shift=UP * 0.2), Create(holes), run_time=rt)
        self.op_mark("B", rt=max(FPS, min(0.35, c.left(0.6))))
        self.sum_stuff = VGroup(op, rl, *R, bl, b0, b1, holes)
        self.tail(c)

    # ------------------------------------------------------------------ f − g: flip every sign of g, +1 −1 cancel
    def beat_diff(self, c, fresh=False):
        k = self.lay()
        s = k["size"]
        if fresh:   # TikTok: grid straight away
            self.build_rows()
            st = self.build_stripes()
            op = self.op_sign("-", C_FLIP)
            rl = self.res_label("f-g")
            title = ptex([("f(x)", INK), ("-", C_FLIP), ("g(x)", INK)], 52).move_to([L["cx"], k["title_y"], 0])
            rows = VGroup(self.fl, *[t for t in self.f], self.gl, *[t for t in self.g if t is not None])
            self.play(FadeIn(st[0]), FadeIn(st[1]), FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
            self.play(LaggedStart(FadeIn(rows, shift=DOWN * 0.2), FadeIn(op, scale=0.6), Create(self.rule),
                                  FadeIn(rl), lag_ratio=0.25), run_time=1.0)
            self.tt_title = title
        else:
            self.op_active("C")
            old_op, old_rl = self.sum_stuff[0], self.sum_stuff[1]
            op = self.op_sign("-", C_FLIP)
            rl = self.res_label("f-g")
            rest = VGroup(*self.sum_stuff[2:])
            self.play(FadeOut(rest), ReplacementTransform(old_op, op), ReplacementTransform(old_rl, rl), run_time=0.6)
            self.remove(rest)
        self.until_at(c, "ሁሉንም", 0.15)
        gi = [1, 3]
        mins = VGroup(*[op.copy() for _ in gi])
        self.add(mins)
        self.sfx("whoosh", -12)
        self.play(*[m.animate.move_to(self.g[j].sign) for m, j in zip(mins, gi)], run_time=0.6)
        new = {j: self.place(term("-", G_TERMS[j][1], G_TERMS[j][2], s, sc=C_FLIP), j, k["gy"]) for j in gi}
        plus = self.op_sign("+")
        self.sfx("pop", -10)
        self.play(FadeOut(mins), *[ReplacementTransform(self.g[j], new[j]) for j in gi], ReplacementTransform(op, plus),
                  *[Flash(new[j].sign, color=C_FLIP, line_length=0.15, num_lines=8, flash_radius=0.25) for j in gi],
                  run_time=0.6)
        for j in gi:
            self.g[j] = new[j]
        self.until_at(c, "ሲደመር አንድና", 0.15)
        bf = SurroundingRectangle(self.f[3], color=C0, buff=0.1, corner_radius=0.08)
        self.play(Create(bf), run_time=0.4)
        self.until_at(c, "ሲቀነስ አንድ", 0.15)
        bg = SurroundingRectangle(self.g[3], color=C_FLIP, buff=0.1, corner_radius=0.08)
        self.play(Create(bg), run_time=0.4)
        self.until_at(c, "ይጠፋፋሉ", 0.35)
        zero = self.place(MathTex("0", font_size=s, color=DIM), 3, k["ry"])
        a, b = self.f[3].copy(), self.g[3].copy()
        self.play(a.animate.move_to(zero), b.animate.move_to(zero), FadeOut(bf), FadeOut(bg),
                  run_time=max(0.25, min(0.5, c.left(0.4))))
        self.sfx("pop", -10)
        self.play(FadeOut(VGroup(a, b), scale=0.3), Flash(zero, color=C_FLIP, line_length=0.2, num_lines=12),
                  FadeIn(zero), run_time=max(FPS, min(0.5, c.left(0.7))))
        self.remove(a, b, bf, bg)
        self.zero, self.plus, self.rl = zero, plus, rl
        self.tail(c)

    def beat_diff2(self, c):
        k = self.lay()
        s = k["size"]
        R = [self.place(term(None, "x^3", 3, s), 0, k["ry"]), self.place(term("-", "x^2", 2, s), 1, k["ry"]),
             self.place(term("+", "2x", 1, s), 2, k["ry"])]
        srcs = [[self.f[0]], [self.f[1], self.g[1]], [self.f[2]]]
        for j, mk in enumerate(("ኤክስ ኪዩብ", "ሲቀነስ", "ሲደመር")):
            self.until_at(c, mk, 0.2)
            self.collect(j, R[j], srcs[j], 0.55)
        self.until_at(c, "ሁለት ኤክስ", 0.0)
        eq = ptex([("f(x)-g(x)", INK), ("=", INK), ("x^3", C3), ("-x^2", C2), ("+2x", C1)], 54 if not PORTRAIT else 46)
        eq.move_to([L["cx"], k["eq_y"], 0])
        fit(eq, L["max_w"] - 0.5)
        box = SurroundingRectangle(eq, color=C_ACC, buff=0.2, corner_radius=0.12, stroke_width=4).set_fill(BG, 0.92)
        box.set_z_index(1)
        eq.set_z_index(3)
        cps = [r.copy().set_z_index(3) for r in R]
        self.sfx("ding", -10)
        self.play(FadeIn(box), *[ReplacementTransform(cp, e) for cp, e in zip(cps, eq[2:])], FadeIn(eq[:2]),
                  run_time=max(0.4, min(1.0, c.left(0.5))))
        self.tail(c)

    # ------------------------------------------------------------------ f · g: box method (YouTube)
    def beat_prod(self, c):
        self.op_active("D")
        s = 44
        xs, ys = [-4.35, -2.65], [1.35, 0.4, -0.55]
        hx, hy = -5.85, 2.35
        cw, ch = 1.6, 0.9
        rh = [term(None, "x^3", 3, s), term("+", "2x", 1, s), term("+", "1", 0, s)]
        chd = [term(None, "x^2", 2, s), term("+", "1", 0, s)]
        for m, y in zip(rh, ys):
            m.move_to([hx, y, 0])
        for m, x in zip(chd, xs):
            m.move_to([x, hy, 0])
        cells = VGroup(*[Rectangle(width=cw, height=ch, stroke_color=DIM, stroke_width=2.5).move_to([x, y, 0])
                         for y in ys for x in xs])
        prods = [[("x^5", 5), ("x^3", 3)], [("2x^3", 3), ("2x", 1)], [("x^2", 2), ("1", 0)]]
        pm = [[MathTex(t, font_size=s, color=PCOL[p]).move_to([xs[j], ys[i], 0]) for j, (t, p) in enumerate(row)]
              for i, row in enumerate(prods)]
        tint = VGroup(*[cells[i * 2 + j].copy().set_stroke(width=0).set_fill(PCOL[prods[i][j][1]], 0.14)
                        for i in range(3) for j in range(2)])
        times = mtx(r"\times", DIM, 40).move_to([hx, hy, 0])
        self.play(Create(cells), FadeIn(VGroup(*rh, *chd, times)), run_time=0.6)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(tint[i * 2 + j]), FadeIn(pm[i][j], scale=0.6))
                                for i in range(3) for j in range(2)], lag_ratio=0.2), run_time=1.0)
        # collect into the true product
        lab = mtx(r"f\cdot g=", INK, 44).move_to([-0.2, 1.45, 0])
        txs = [1.15, 2.4, 3.65, 4.9, 6.15]
        T = [(None, "x^5", 5), ("+", "3x^3", 3), ("+", "x^2", 2), ("+", "2x", 1), ("+", "1", 0)]
        D = [(None, "x^5", 5), ("+", "x^3", 3), ("+", "x^2", 2), ("-", "2x", 1), ("-", "1", 0)]

        def row(spec, base, size=44):
            out = []
            for (sg, b, p), x in zip(spec, txs):
                m = term(sg, b, p, size)
                m.move_to([x, 0, 0]).shift(UP * (base - m.get_bottom()[1]))
                out.append(m)
            return out
        TT = row(T, 1.25)
        src = [[pm[0][0]], [pm[0][1], pm[1][0]], [pm[2][0]], [pm[1][1]], [pm[2][1]]]
        cps = [VGroup(*[m.copy() for m in grp]) for grp in src]
        self.add(*cps)
        self.play(FadeIn(lab), *[ReplacementTransform(cp, t) for cp, t in zip(cps, TT)], run_time=0.8)
        self.until_at(c, "አንድ ጊዜ", 0.2)
        ring = SurroundingRectangle(cells[5], color=C_ACC, buff=0.04, stroke_width=5)
        self.sfx("pop", -10)
        self.play(Create(ring), Indicate(rh[2], color=C_ACC, scale_factor=1.0), Indicate(chd[1], color=C_ACC,
                                                                                          scale_factor=1.0),
                  run_time=0.6)
        self.until_at(c, "አዎንታዊ", 0.2)
        note = VGroup(mtx(r"(+1)(+1)=", INK, 44), mtx("+1", C_MATCH, 48)).arrange(RIGHT, buff=0.12)
        note.move_to([3.6, -1.6, 0])
        rb = SurroundingRectangle(TT[4], color=C_MATCH, buff=0.08, corner_radius=0.08)
        self.play(FadeIn(note, shift=UP * 0.2), Create(rb), run_time=0.5)
        self.until_at(c, "ዲ ግን", 0.2)
        dl = lat("D", 36, color=C_ACCENT, weight=BOLD).move_to([-0.2, 0.35, 0])
        DD = row(D, 0.15)
        self.play(FadeIn(VGroup(dl, *DD), shift=UP * 0.2), run_time=0.45)
        self.until_at(c, "አሉታዊ", 0.2)
        bad = VGroup(*[SurroundingRectangle(DD[i], color=C_BAD, buff=0.08, corner_radius=0.08) for i in (1, 3, 4)])
        self.sfx("wrong", -12)
        self.play(Create(bad), DD[4].animate.set_color(C_BAD), run_time=0.45)
        self.op_mark("D", rt=max(FPS, min(0.35, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ f ÷ g: plug in x = 0 (graph + readouts)
    def beat_quot(self, c):
        self.op_active("A")
        ax = Axes(x_range=[-3, 3, 1], y_range=[-4, 7, 1], x_length=6.2, y_length=5.2, tips=False,
                  axis_config=dict(color=DIM, stroke_width=3)).move_to([3.3, 0.1, 0])
        cq = ax.plot(fq, x_range=[-3, 3], color=INK, stroke_width=5)
        ca1 = DashedVMobject(ax.plot(fa, x_range=[-3, 0.62], color=C_BAD, stroke_width=4), num_dashes=28)
        ca2 = DashedVMobject(ax.plot(fa, x_range=[1.45, 3], color=C_BAD, stroke_width=4), num_dashes=16)
        asym = DashedLine(ax.c2p(1, -4), ax.c2p(1, 7), color=C_BAD, stroke_width=2, stroke_opacity=0.5)
        lq = mtx(r"\tfrac{f}{g}", INK, 40).move_to(ax.c2p(2.7, 2.0))
        la = mtx("A", C_BAD, 40).move_to(ax.c2p(-2.55, -3.3))
        ticks = VGroup(mtx("1", DIM, 28).next_to(ax.c2p(0, 1), LEFT, buff=0.12),
                       mtx("-1", DIM, 28).next_to(ax.c2p(0, -1), LEFT, buff=0.12),
                       mtx("x", DIM, 30).next_to(ax.c2p(3, 0), DOWN, buff=0.12))
        self.play(Create(ax), FadeIn(ticks), run_time=0.6)
        self.play(Create(cq), Create(ca1), Create(ca2), FadeIn(asym), FadeIn(lq), FadeIn(la), run_time=1.0)
        xT = ValueTracker(-2.5)
        dq = Dot(radius=0.11, color=INK).set_z_index(6)
        da = Dot(radius=0.11, color=C_BAD).set_z_index(6)
        dq.add_updater(lambda m: m.move_to(ax.c2p(xT.get_value(), fq(xT.get_value()))))
        da.add_updater(lambda m: m.move_to(ax.c2p(xT.get_value(), fa(xT.get_value()))))
        ro_x = self.readout("x", xT, "", decimals=2, color=C_ACC, size=42)
        ro_q = self.readout(r"\tfrac{f}{g}", Fn(lambda: fq(xT.get_value())), "", decimals=2, size=42)
        ro_a = self.readout("A", Fn(lambda: fa(xT.get_value())), "", decimals=2, color=C_BAD, size=42)
        ros = VGroup(ro_x, ro_q, ro_a)
        for r, y in zip(ros, (2.2, 1.35, 0.5)):
            r.move_to([-4.2, y, 0])
        self.play(FadeIn(dq, scale=0.5), FadeIn(da, scale=0.5), FadeIn(ros), run_time=0.4)
        self.until_at(c, "ዜሮ", 0.2)
        self.play(xT.animate.set_value(0.0), run_time=1.2)
        self.until_at(c, "ኤፍ ለጂ", 0.2)
        e1 = MathTex(r"\frac{f(0)}{g(0)}", "=", r"\frac{1}{1}", "=", "1", font_size=40)
        e1[4].set_color(C_MATCH)
        e1.move_to([-4.0, -0.75, 0])
        self.frozen(ro_q, FadeIn(e1, shift=UP * 0.2), Flash(dq, color=C_MATCH, line_length=0.2, num_lines=10),
                    run_time=0.6)
        self.until_at(c, "ኤ ግን", 0.2)
        e2 = MathTex(r"A:\ \frac{0+1}{0-1}", "=", "-1", r"\neq 1", font_size=40)
        e2[2].set_color(C_BAD)
        e2[3].set_color(C_BAD)
        e2.next_to(e1, DOWN, buff=0.35).align_to(e1, LEFT)
        self.sfx("wrong", -12)
        self.frozen(ro_a, FadeIn(e2, shift=UP * 0.2), Flash(da, color=C_BAD, line_length=0.2, num_lines=10),
                    run_time=0.6)
        self.op_mark("A", rt=max(FPS, min(0.35, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ check at x = 1: bars (YouTube)
    def beat_check(self, c):
        self.op_active("C")
        base, u, w = -2.3, 0.95, 0.95
        bx = [1.2, 2.75, 4.3, 5.85]

        def bar(x, h, col, op=0.85):
            return Rectangle(width=w, height=h * u, stroke_width=0, fill_color=col, fill_opacity=op
                             ).move_to([x, base + h * u / 2, 0])

        def tag(tex, x, h, col):
            return mtx(tex, col, 34).move_to([x, base + h * u + 0.3, 0])
        axis = Line([0.4, base, 0], [6.6, base, 0], color=DIM, stroke_width=3)
        x1 = chip([mtx("x=1", C_ACC, 44)], C_ACC, fill=C_PANEL).move_to([-3.7, 2.35, 0])
        self.play(Create(axis), run_time=0.4)
        self.until_at(c, "ኤክስ አንድ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(x1, scale=0.7), run_time=0.4)
        lx = -6.4
        l1 = ptex([("f(1)=", INK), ("1", C3), ("+", INK), ("2", C1), ("+", INK), ("1", C0), ("=", INK), ("4", C_FBAR)], 40)
        l2 = ptex([("g(1)=", INK), ("1", C2), ("+", INK), ("1", C0), ("=", INK), ("2", C_GBAR)], 40)
        l3 = ptex([("f(1)-g(1)=", INK), ("2", C_MATCH)], 40)
        l4 = ptex([("C:\\ ", C_ACCENT), ("1", C3), ("-", INK), ("1", C2), ("+", INK), ("2", C1), ("=", INK),
                   ("2", C_MATCH)], 40)
        for m, y in zip((l1, l2, l3, l4), (1.35, 0.4, -0.55, -1.5)):
            m.move_to([0, y, 0]).align_to([lx, 0, 0], LEFT)
        bf, bg = bar(bx[0], 4, C_FBAR), bar(bx[1], 2, C_GBAR)
        tf, tg = tag("f(1)", bx[0], 4, C_FBAR), tag("g(1)", bx[1], 2, C_GBAR)
        self.until_at(c, "ኤፍ አራት", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), GrowFromEdge(bf, DOWN), FadeIn(tf), run_time=0.6)
        self.until_at(c, "ጂ ሁለት", 0.2)
        self.play(FadeIn(l2, shift=UP * 0.2), GrowFromEdge(bg, DOWN), FadeIn(tg), run_time=0.6)
        self.until_at(c, "ልዩነቱ", 0.2)
        fc = bf.copy()
        gc = bg.copy()
        self.play(fc.animate.move_to([bx[2], base + 2 * u, 0]), gc.animate.move_to([bx[2], base + 3 * u, 0]),
                  run_time=0.45)
        bd = bar(bx[2], 2, C_MATCH)
        td = tag("f-g", bx[2], 2, C_MATCH)
        self.play(ReplacementTransform(VGroup(fc, gc), bd), FadeIn(td), FadeIn(l3, shift=UP * 0.2), run_time=0.45)
        self.until_at(c, "ሲም", 0.2)
        bc = Rectangle(width=w, height=2 * u, stroke_color=C_MATCH, stroke_width=5, fill_color=C_MATCH,
                       fill_opacity=0.3).move_to([bx[3], base + u, 0])
        tc = tag("C", bx[3], 2, C_ACCENT)
        lvl = DashedLine([bx[2] - 0.6, base + 2 * u, 0], [bx[3] + 0.6, base + 2 * u, 0], color=C_MATCH, stroke_width=3)
        self.sfx("ding", -10)
        self.play(FadeIn(l4, shift=UP * 0.2), GrowFromEdge(bc, DOWN), FadeIn(tc), run_time=0.5)
        self.play(Create(lvl), Indicate(l4[-1], color=C_MATCH, scale_factor=1.0),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_why(self, c):
        s = 30 if PORTRAIT else 32
        items = [(0, None, [mtx(r"x=0:\ 1\neq-1", C_BAD, s)]),
                 (1, "ቢ፣", [mtx("+2x+2", C_BAD, s), am("ጎድሎታል", s - 8, weight=BOLD)]),
                 (3, "ዲ ደግሞ", [mtx(r"(+1)(+1)=+1", C_BAD, s)])]
        for i, mk, parts in items:
            c.until(self.at(c, mk) if mk else 0.3)
            ch = self.row_chip(i, parts, C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(am("1. ጎደሎ ኃይል በ 0 ሙሉ፦", 34, weight=BOLD), mtx("+0x^2", C2, 46)).arrange(RIGHT, buff=0.25)
        l2 = VGroup(am("2. ስትቀንሱ ምልክት ገልብጡ፦", 34, weight=BOLD),
                    ptex([("-", C_FLIP), ("(x^2+1)=", INK), ("-", C_FLIP), ("x^2", C2), ("-", C_FLIP), ("1", C0)], 46)
                    ).arrange(RIGHT, buff=0.25)
        l3 = VGroup(am("3. ፈትሹ፦", 34, weight=BOLD), mtx("x=0", C_ACC, 46), am("ወይም", 34, weight=BOLD),
                    mtx("x=1", C_ACC, 46)).arrange(RIGHT, buff=0.22)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.08))
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ስትቀንሱ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከዚያ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_ACC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        f = ptex([("-", C_FLIP), ("(", INK), ("x^2", C2), ("+", INK), ("1", C0), (")", INK)], 62)
        res = ptex([("=", INK), ("-", C_FLIP), ("x^2", C2), ("-", C_FLIP), ("1", C0)], 62)
        line = VGroup(f, res).arrange(RIGHT, buff=0.2)
        sub = am("ሁሉም ምልክቶች ይገለበጣሉ", 32, weight=BOLD, color=C_FLIP)
        content = VGroup(head, line, sub).arrange(DOWN, buff=0.55)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.2)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.play(Write(f), run_time=0.6)
        self.until_at(c, "ሁሉንም", 0.25)
        mins = VGroup(f[0].copy(), f[0].copy())
        self.add(mins)
        self.play(mins[0].animate.next_to(f[2], LEFT, buff=0.02), mins[1].animate.move_to(f[3]), run_time=0.5)
        self.play(FadeOut(mins), Flash(f[2], color=C_FLIP, line_length=0.15, num_lines=8),
                  Flash(f[3], color=C_FLIP, line_length=0.15, num_lines=8), FadeIn(res, shift=RIGHT * 0.2),
                  run_time=0.5)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=max(FPS, min(0.5, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hookg, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hookg)
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.clear(c.t(0.05))
            self.beat_trap(c)
        with self.cue("like") as c:
            self.clear(c.t(0.05))
            self.beat_like(c)
        with self.cue("align") as c:
            self.beat_align(c)
        with self.cue("lab") as c:
            self.beat_lab(c)
        with self.cue("sum") as c:
            self.beat_sum(c)
        with self.cue("diff") as c:
            self.beat_diff(c)
        with self.cue("diff2") as c:
            self.beat_diff2(c)
        with self.cue("prod") as c:
            self.ops_single()
            self.clear(c.t(0.05), keep=(self.ops,))
            self.beat_prod(c)
        with self.cue("quot") as c:
            self.ops_single()
            self.clear(c.t(0.05), keep=(self.ops,))
            self.beat_quot(c)
        with self.cue("check") as c:
            self.ops_single()
            self.clear(c.t(0.05), keep=(self.ops,))
            self.beat_check(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["like terms በአምድ አሰልፉ (+0x²)",
                                "−g፦ የ g ምልክቶች ይገለበጣሉ",
                                "f − g = x³ − x² + 2x → C"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "relative complement · B \\ A")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("diff") as c:
            self.clear(c.t(0.04))
            self.beat_diff(c, fresh=True)
        with self.cue("diff2") as c:
            self.beat_diff2(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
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
