"""2017 E.C. Chemistry · Question 6 — molecular-orbital electron configuration of O₂⁻ (superoxide).
O₂⁻ has 8 + 8 + 1 = 17 electrons → σ1s² σ*1s² σ2s² σ*2s² σ2px² (π2py² = π2pz²) (π*2py² = π*2pz¹) → answer D.

What the animation shows:
    * hook: two π* box pairs side by side, ↑ ↑ (2 e⁻?) and ↑↓ ↑ (3 e⁻?), same colours — "two or three?".
    * the options are typeset as MO strings; the common start (up to π2p) dims, the four π* tails stay bright, and a
      mini π* box diagram is drawn next to each tail (16:9).
    * the trap: option A = the famous "two unpaired electrons" picture of oxygen — but did we count?
    * COUNT: two O atoms (8 electrons each, Bohr shells) + the violet electron of the minus charge → 17.
    * MO DIAGRAM: atomic orbitals of both O atoms on the sides, molecular orbitals in the middle (bonding blue,
      antibonding rose), an energy axis; electrons drop in as half-arrows with a live counter 0 → 17:
      Aufbau (bottom up), Pauli (↑↓), σ2p below π2p, Hund (π* singly first) → 16 = neutral O₂ = option A,
      then the 17th (violet) pairs up in π*2py → (π*2py² = π*2pz¹) = option D.
    * bond order (10 − 7)/2 = 1.5 from the coloured electrons; meter O₂ 2 → O₂⁻ 1.5 → O₂²⁻ 1 with the O–O bond
      thinning and lengthening (121 → 133 → 149 pm).
    * answer D; ✗ chips with electron counts (A 16 = O₂, B 16 + Hund ✗, C 18 = O₂²⁻); tip "count first"; recap.
Colour code: bonding MO → blue · antibonding MO → rose · electrons → yellow · the extra (charge) electron → violet ·
neutral O₂ (16 e⁻) → amber.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_BOND = "#60A5FA"    # bonding molecular orbitals
C_ANTI = "#FB7185"    # antibonding (*) molecular orbitals
C_E = "#FDE047"       # electrons
C_XTRA = "#C084FC"    # the extra electron of the minus charge
C_O2 = "#F59E0B"      # neutral O₂ (16 electrons)
C_AO = "#94A3B8"      # atomic orbitals

_vs.SUB_COLOURS += [(r"\bbonding\b|σ, π\)", C_BOND),
                    (r"antibonding|π\*2p[yz]|π\*|σ\*", C_ANTI),
                    (r"17ኛው electron|minus charge|O₂⁻ = 17 e⁻|17 e⁻|17 electrons", C_XTRA),
                    (r"neutral O₂|16 e⁻", C_O2),
                    (r"Hund's rule|Aufbau|Pauli", C_E)]


def mtx(s, size=36, color=INK):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------------------------------------ the options
COMMON = [r"\sigma_{1s}^{2}", r"\sigma_{1s}^{*2}", r"\sigma_{2s}^{2}", r"\sigma_{2s}^{*2}", r"\sigma_{2p_x}^{2}",
          r"(\pi_{2p_y}^{2}=\pi_{2p_z}^{2})"]
TAIL = {"A": r"(\pi_{2p_y}^{*1}=\pi_{2p_z}^{*1})", "B": r"(\pi_{2p_z}^{*2})",
        "C": r"(\pi_{2p_y}^{*2}=\pi_{2p_z}^{*2})", "D": r"(\pi_{2p_y}^{*2}=\pi_{2p_z}^{*1})"}
PISTAR = {"A": (1, 1), "B": (0, 2), "C": (2, 2), "D": (2, 1)}     # electrons in π*2py, π*2pz
COUNT = {"A": 16, "B": 16, "C": 18, "D": 17}


def opt_body(k, size, maxw):
    """the option typeset as an MO string: .common (same in all four) and .tail (the π* bracket)."""
    common = mtx(r"\ ".join(COMMON), size)
    tail = mtx(TAIL[k], size)
    one = VGroup(common, tail).arrange(RIGHT, buff=0.22)
    if one.width <= maxw:
        body = VGroup(one)
    else:   # two lines: σ terms | (π …) (π* …)
        common = VGroup(mtx(r"\ ".join(COMMON[:5]), size), mtx(COMMON[5], size))
        tail = mtx(TAIL[k], size)
        l2 = VGroup(common[1], tail).arrange(RIGHT, buff=0.22)
        body = VGroup(common[0], l2).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    if body.width > maxw:
        body.scale_to_fit_width(maxw)
    body.common, body.tail = common, tail
    return body


# ------------------------------------------------------------------------------------------------ MO pieces
def harpoon(up=True, h=0.36, col=C_E, sw=5):
    """an electron as a half-arrow (↿ spin up, ⇂ spin down), centred on the origin."""
    y = h / 2
    a, b = (DOWN * y, UP * y) if up else (UP * y, DOWN * y)
    shaft = Line(a, b, stroke_color=col, stroke_width=sw)
    barb = Line(b, b + np.array([-0.12 if up else 0.12, -0.13 if up else 0.13, 0]), stroke_color=col, stroke_width=sw)
    return VGroup(shaft, barb)


def box_pair(fill, w=0.55, gap=0.18, col=INK, ecol=C_E, sw=5, h=0.36):
    """two degenerate π* levels with (n_y, n_z) electrons as half-arrows."""
    g = VGroup()
    for i, n in enumerate(fill):
        ln = Line(LEFT * w / 2, RIGHT * w / 2, stroke_color=col, stroke_width=sw).shift(RIGHT * i * (w + gap))
        es = VGroup()
        if n >= 1:
            es.add(harpoon(True, h, ecol, sw - 1).move_to(ln.get_center() + LEFT * 0.1))
        if n >= 2:
            es.add(harpoon(False, h, ecol, sw - 1).move_to(ln.get_center() + RIGHT * 0.1))
        g.add(VGroup(ln, es))
    return g.move_to(ORIGIN)


def o_atom(r=0.8, ecol=C_E):
    nuc = Circle(radius=0.3, fill_color="#334155", fill_opacity=1, stroke_color=INK, stroke_width=3)
    lab = lat("O", 30, weight=BOLD).move_to(nuc)
    s1 = Circle(radius=r * 0.55, stroke_color=DIM, stroke_width=2)
    s2 = Circle(radius=r, stroke_color=DIM, stroke_width=2)
    es = VGroup(*[Dot(s1.point_at_angle(a), radius=0.07, color=ecol) for a in (PI / 2, 3 * PI / 2)],
                *[Dot(s2.point_at_angle(PI / 6 + k * TAU / 6), radius=0.07, color=ecol) for k in range(6)])
    return VGroup(s1, s2, nuc, lab, es)


# levels: key, energy fraction, bonding?, label, number of boxes
MO = [("s1", 0.00, True, r"\sigma_{1s}", 1), ("s1*", 0.10, False, r"\sigma^{*}_{1s}", 1),
      ("s2", 0.27, True, r"\sigma_{2s}", 1), ("s2*", 0.38, False, r"\sigma^{*}_{2s}", 1),
      ("sp", 0.555, True, r"\sigma_{2p_x}", 1), ("pp", 0.665, True, r"\pi_{2p_y}\,\pi_{2p_z}", 2),
      ("pp*", 0.82, False, r"\pi^{*}_{2p_y}\,\pi^{*}_{2p_z}", 2), ("sp*", 0.96, False, r"\sigma^{*}_{2p_x}", 1)]
AO = [("1s", 0.05, 1, [("s1", 0), ("s1*", 0)]), ("2s", 0.325, 1, [("s2", 0), ("s2*", 0)]),
      ("2p", 0.74, 3, [("sp", 0), ("pp", 0), ("pp*", 0), ("sp*", 0)])]
# Aufbau order as the options write it: (level, box, spin up?)
ORDER = ([("s1", 0, True), ("s1", 0, False), ("s1*", 0, True), ("s1*", 0, False),
          ("s2", 0, True), ("s2", 0, False), ("s2*", 0, True), ("s2*", 0, False)] +
         [("sp", 0, True), ("sp", 0, False),
          ("pp", 0, True), ("pp", 1, True), ("pp", 0, False), ("pp", 1, False)] +
         [("pp*", 0, True), ("pp*", 1, True)] + [("pp*", 0, False)])


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ question card with typeset MO options
    def build_q(self):
        self.build_question({"stem": Q["stem"], "options": {k: k for k in Q["options"]}}, highlight=())
        W = L["max_w"]
        bw = W - (1.55 if PORTRAIT else 2.3)
        size = round(L["opt"] * (1.25 if PORTRAIT else 1.45))
        for k, row in zip("ABCD", self.opts):
            box, lt, _old = row
            body = opt_body(k, size, bw)
            h = max(body.height + 0.36, 0.78)
            nbox = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                    fill_color=C_CARD, fill_opacity=1).move_to(box)
            lt.move_to(nbox.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.28 if PORTRAIT else 0.38).set_y(nbox.get_y())
            row.submobjects = [nbox, lt, body]
        self.opts.arrange(DOWN, buff=0.12 if PORTRAIT else 0.16)
        self.qcard.arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        avail = L["top"] - L["sub_top"]
        if self.qcard.height > avail:
            self.qcard.scale(avail / self.qcard.height, about_edge=UP)
        return self.qcard

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)

    def beat_why(self, c, reasons):
        """✗ chips laid over the dimmed common part of each wrong row (identical in all four options), so the π*
        tails — the part that differs — stay readable."""
        items = [("ABCD".index(k), v) for k, v in reasons.items()]
        self.play(*[self.opts[i][2].common.animate.set_opacity(0.15) for i, _ in items], run_time=0.3)
        for n, (i, v) in enumerate(items):
            c.until(c.onset(n, 0.1 + 0.75 * n / len(items)) - 0.05)
            row, body = self.opts[i], self.opts[i][2]
            g = VGroup(*v).arrange(RIGHT, buff=0.2)
            box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.35, height=g.height + 0.2, stroke_color=C_BAD,
                                   stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
            chip = VGroup(box, g.move_to(box))
            if chip.height > row[0].height - 0.1:
                chip.scale_to_fit_height(row[0].height - 0.1)
            span = body.common.width if not PORTRAIT else body.common[0].width
            if chip.width > span:
                chip.scale_to_fit_width(span)
            ref = body.common if not PORTRAIT else body.common[0]
            chip.move_to(ref.get_left() + RIGHT * chip.width / 2).set_y(ref.get_y()).set_z_index(12)
            self.sfx("pop", -14)
            self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(body.tail, color=C_BAD, scale_factor=1.08),
                      run_time=min(0.5, max(0.2, c.left(0.3))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ hook: two or three electrons in π*?
    def beat_hook(self, c):
        title = mtx(r"\mathrm{O_2^{-}}", 90 if PORTRAIT else 110, C_E)
        q = lat("?", 90 if PORTRAIT else 110, color=C_E, weight=BOLD)
        head = VGroup(title, q).arrange(RIGHT, buff=0.2)
        pairs, labs, cnts = VGroup(), VGroup(), VGroup()
        for fill, n in (((1, 1), "2"), ((2, 1), "3")):
            bp = box_pair(fill, w=1.0, gap=0.35, sw=7, h=0.62)
            pairs.add(bp)
            labs.add(mtx(r"\pi^{*}_{2p_y}\qquad\pi^{*}_{2p_z}", 48 if PORTRAIT else 56, C_ANTI))
            cnts.add(VGroup(lat(n, 64, color=INK, weight=BOLD), mtx(r"e^-", 50, INK), lat("?", 60, color=C_E, weight=BOLD)
                            ).arrange(RIGHT, buff=0.12))
        cols = VGroup()
        for bp, lb, ct in zip(pairs, labs, cnts):
            lb.next_to(bp, UP, buff=0.45)
            ct.next_to(bp, DOWN, buff=0.55)
            cols.add(VGroup(lb, bp, ct))
        cols.arrange(DOWN if PORTRAIT else RIGHT, buff=1.3 if PORTRAIT else 2.2)
        if PORTRAIT and cols.height > 6.0:
            cols.scale_to_fit_height(6.0)
        mid = am("ወይስ", 44, color=DIM, weight=BOLD)
        if PORTRAIT:
            head.move_to([L["cx"], 4.75, 0])
            cols.move_to([L["cx"], 0.8, 0])
            mid.move_to((cols[0].get_bottom() + cols[1].get_top()) / 2)
        else:
            head.move_to([0, 2.5, 0])
            cols.move_to([0, -0.5, 0])
            mid.move_to((cols[0].get_right() + cols[1].get_left()) / 2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(head, scale=0.8), *[Create(bp[0][0]) for bp in pairs], *[Create(bp[1][0]) for bp in pairs],
                  run_time=0.4)
        c.until(self.at(c, "ፓይ ስታር"))
        self.play(*[FadeIn(lb, shift=DOWN * 0.15) for lb in labs], run_time=0.3)
        c.until(self.at(c, "ሁለት"))
        self.sfx("pop", -10)
        self.play(*[FadeIn(e, shift=DOWN * 0.4) for slot in pairs[0] for e in slot[1]],
                  FadeIn(cnts[0], shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ወይስ"))
        self.play(FadeIn(mid, scale=0.6), run_time=0.25)
        c.until(self.at(c, "ሶስት"))
        self.sfx("pop", -10)
        self.play(*[FadeIn(e, shift=DOWN * 0.4) for slot in pairs[1] for e in slot[1]],
                  FadeIn(cnts[1], shift=UP * 0.2), run_time=0.4)
        self.play(Wiggle(cnts[0][2]), Wiggle(cnts[1][2]), Wiggle(q), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ question + options
    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.45))
        c.until(self.at(c, "አቶሚክ"))
        z = VGroup(mtx(r"Z(\mathrm{O}) = 8", 40, C_E))
        z.add_to_back(SurroundingRectangle(z[0], buff=0.15, corner_radius=0.12, color=C_E, stroke_width=3,
                                           fill_color=BG, fill_opacity=0.95))
        z.next_to(self.q_stem, DOWN, buff=0.15).align_to(self.q_stem, RIGHT).set_z_index(15)
        self.sfx("pop", -12)
        self.play(FadeIn(z, scale=0.7), run_time=0.4)
        self.play(Indicate(z, color=C_E), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.6)))
        self.play(FadeOut(z), run_time=c.left(0.9))

    def beat_opts(self, c):
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25), run_time=c.t(0.25))
        c.until(self.at(c, "እስከ"))
        commons = VGroup(*[r[2].common for r in self.opts])
        self.play(Indicate(commons, color=C_BOND, scale_factor=1.03), run_time=0.7)
        self.play(commons.animate.set_opacity(0.35), run_time=0.4)
        c.until(self.at(c, "ልዩነቱ"))
        tails = VGroup(*[r[2].tail for r in self.opts])
        boxes = VGroup(*[SurroundingRectangle(t, buff=0.06, corner_radius=0.06, color=C_ANTI, stroke_width=3)
                         for t in tails])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.15), run_time=max(0.3, min(0.9, c.left(0.5))))
        self.tail_boxes = boxes
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_tails(self, c):
        """a mini π* box diagram next to each tail (16:9); in 9:16 the tails just pulse."""
        self.minis = VGroup()
        for i, (k, mk) in enumerate(zip("ABCD", ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk))
            row = self.opts[i]
            anims = [Indicate(row[2].tail, color=C_ANTI, scale_factor=1.12)]
            if not PORTRAIT:
                mini = box_pair(PISTAR[k], w=0.42, gap=0.14, sw=4, h=0.3, ecol=C_E)
                lab = mtx(r"\pi^{*}", 26, C_ANTI)
                chip = self.row_chip(i, [lab, mini], color=C_ANTI)
                self.minis.add(chip)
                anims.append(FadeIn(chip, shift=LEFT * 0.2))
            self.sfx("pop", -14)
            self.play(*anims, run_time=0.55)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        A = self.opts[0]
        others = [self.opts[j] for j in (1, 2, 3)]
        anims = [A[0].animate.set_stroke(C_O2, width=5), *[o.animate.set_opacity(0.35) for o in others]]
        if len(self.minis):
            anims += [m.animate.set_opacity(0.3) for m in self.minis[1:]]
        self.play(*anims, run_time=c.t(0.08))
        c.until(self.at(c, "ሁለቱ"))
        if len(self.minis):
            self.play(Indicate(self.minis[0][1], color=C_O2, scale_factor=1.25), run_time=0.6)
        else:
            self.play(Indicate(A[2].tail, color=C_O2, scale_factor=1.15), run_time=0.6)
        c.until(self.at(c, "ግን"))
        cnt = self.row_chip(0, [mtx(r"e^- = \;?", 40, C_E)], color=C_E)
        self.sfx("pop", -10)
        if len(self.minis):
            self.play(FadeTransform(self.minis[0], cnt), run_time=0.4)
        else:
            self.play(FadeIn(cnt, scale=0.6), run_time=0.4)
        self.play(Wiggle(cnt), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ counting electrons: 8 + 8 + 1 = 17
    def beat_count(self, c):
        a1, a2 = o_atom(), o_atom()
        ex = VGroup(Dot(radius=0.13, color=C_XTRA), mtx(r"e^-", 34, C_XTRA)).arrange(RIGHT, buff=0.08)
        plus1, plus2 = mtx("+", 60), mtx("+", 60, C_XTRA)
        row = VGroup(a1, plus1, a2, plus2, ex).arrange(RIGHT, buff=0.45)
        n1, n2 = mtx("8", 54, C_E), mtx("8", 54, C_E)
        n3 = VGroup(mtx("1", 54, C_XTRA), am("(−)", 30, color=C_XTRA)).arrange(RIGHT, buff=0.1)
        for n, a in ((n1, a1), (n2, a2), (n3, ex)):
            n.next_to(a, DOWN, buff=0.35)
            n.set_y(a1.get_bottom()[1] - 0.55)
        tot16 = mtx(r"= 16", 72, C_O2)
        tot17 = mtx(r"= 17", 80, C_XTRA)
        grp = VGroup(row, n1, n2, n3)
        if PORTRAIT:
            grp.scale_to_fit_width(L["max_w"] - 0.3).move_to([L["cx"], 2.6, 0])
            tot16.move_to([L["cx"], 0.2, 0])
        else:
            grp.move_to([-1.3, 0.7, 0])
            tot16.next_to(grp, RIGHT, buff=0.5).set_y(row.get_y())
        tot17.move_to(tot16)
        head = VGroup(mtx(r"\mathrm{O_2^{-}}", 60, INK), am("ስንት ኤሌክትሮን?", 40, color=INK)).arrange(RIGHT, buff=0.3)
        head.move_to([L["cx"], 4.5 if PORTRAIT else 3.0, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(a1, scale=0.8), FadeIn(plus1), FadeIn(a2, scale=0.8),
                  run_time=c.t(0.08))
        c.until(self.at(c, "ስምንት"))
        self.sfx("pop", -12)
        self.play(LaggedStart(Indicate(a1[4], color=C_E), Indicate(a2[4], color=C_E), lag_ratio=0.3),
                  FadeIn(n1, shift=UP * 0.2), FadeIn(n2, shift=UP * 0.2), run_time=0.7)
        c.until(self.at(c, "ሁለቱ"))
        self.sfx("pop", -10)
        self.play(FadeIn(tot16, scale=0.6), run_time=0.45)
        c.until(self.at(c, "ማይነሱ"))
        ex_start = ex.copy().shift(UP * 2.2 + RIGHT * 0.6).set_opacity(0)
        self.sfx("whoosh", -12)
        self.play(FadeIn(plus2), Transform(ex_start, ex.copy()), run_time=0.6)
        self.remove(ex_start)
        self.add(ex)
        self.play(FadeIn(n3, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "አስራ ሰባት"))
        self.sfx("ding", -10)
        self.play(ReplacementTransform(tot16, tot17), run_time=0.45)
        self.play(Flash(tot17, color=C_XTRA, line_length=0.3, num_lines=14, flash_radius=0.8),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ MO diagram
    def build_mo(self):
        if PORTRAIT:
            mx, y0, y1, w1, w2, gap = -0.5, -2.1, 3.95, 1.15, 0.78, 0.26
        else:
            mx, y0, y1, w1, w2, gap = -1.0, -2.3, 3.0, 0.95, 0.66, 0.24
        Y = lambda f: y0 + f * (y1 - y0)  # noqa: E731
        lv, labs, lines_b, lines_a = {}, VGroup(), VGroup(), VGroup()
        for key, f, bond, tex, nb in MO:
            col = C_BOND if bond else C_ANTI
            if nb == 1:
                ls = [Line(LEFT * w1 / 2, RIGHT * w1 / 2, stroke_color=col, stroke_width=6).move_to([mx, Y(f), 0])]
            else:
                ls = [Line(LEFT * w2 / 2, RIGHT * w2 / 2, stroke_color=col, stroke_width=6).move_to(
                    [mx + (i - 0.5) * (w2 + gap), Y(f), 0]) for i in range(2)]
            g = VGroup(*ls)
            if key == "sp*":
                g.set_stroke(opacity=0.45)
            lv[key] = g
            (lines_b if bond else lines_a).add(g)
            lab = mtx(tex, 34 if PORTRAIT else 38, col)
            lab.next_to(g, LEFT, buff=0.22)
            if key == "sp*":
                lab.set_opacity(0.55)
            lab.add_to_back(BackgroundRectangle(lab, color=BG, fill_opacity=0.85, buff=0.04))
            labs.add(lab)
        aos, cons = VGroup(), VGroup()
        if not PORTRAIT:
            for side in (-1, 1):
                ax = mx + side * 3.4
                col_ = VGroup()
                for key, f, nb, links in AO:
                    w = 0.42
                    ls = VGroup(*[Line(LEFT * w / 2, RIGHT * w / 2, stroke_color=C_AO, stroke_width=5).move_to(
                        [ax + (i - (nb - 1) / 2) * (w + 0.1), Y(f), 0]) for i in range(nb)])
                    tl = mtx(key, 28, C_AO)
                    tl.next_to(ls, LEFT if side < 0 else RIGHT, buff=0.15)
                    col_.add(VGroup(ls, tl))
                    for mk, _ in links:
                        tgt = lv[mk]
                        p0 = ls.get_right() if side < 0 else ls.get_left()
                        p1 = tgt.get_left() if side < 0 else tgt.get_right()
                        cons.add(DashedLine(p0, p1, dash_length=0.08, stroke_color=DIM, stroke_width=2,
                                            stroke_opacity=0.5))
                name = lat("O", 40, color=C_AO, weight=BOLD).move_to([ax, Y(1.0) - 0.1, 0])
                col_.add(name)
                aos.add(col_)
        axis = Arrow([0, Y(0) - 0.2, 0], [0, Y(1.0) + 0.1, 0], buff=0, stroke_width=4, color=DIM,
                     max_tip_length_to_length_ratio=0.05)
        axis.set_x(-3.45 if PORTRAIT else -6.55)
        elab = lat("E", 30, color=DIM, weight=BOLD).next_to(axis, UP, buff=0.08)
        if PORTRAIT:
            elab.next_to(axis.get_end(), RIGHT, buff=0.12)
        self.M = dict(lv=lv, labs=labs, lines_b=lines_b, lines_a=lines_a, aos=aos, cons=cons,
                      axis=VGroup(axis, elab), e={}, eb=VGroup(), ea=VGroup())
        return self.M

    def build_counter(self):
        self.ecount = ValueTracker(0)
        num = self.readout("", self.ecount, "", 0, color=C_E, size=56)
        cnt = VGroup(mtx(r"e^- =", 52, C_E), num, mtx(r"/\,17", 52, C_XTRA)).arrange(RIGHT, buff=0.15)
        num.set_y(cnt[0].get_y())
        cnt[2].add_updater(lambda m: m.next_to(num, RIGHT, buff=0.15).set_y(cnt[0].get_y()))
        tgt = VGroup(mtx(r"\mathrm{O_2^{-}}", 40, INK), am("· 8 + 8 + 1", 30, color=DIM)).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            g = VGroup(cnt, tgt).arrange(RIGHT, buff=0.75)   # room for the 2-digit count
            fit(g, L["max_w"] - 0.2)
            g.move_to([L["cx"], 4.85, 0])
        else:
            g = VGroup(cnt, tgt).arrange(DOWN, buff=0.25)
            g.move_to([5.25, 2.65, 0])
        self.counter = g
        return g

    def tag_pos(self, mob, level="pp*"):
        """where a side tag goes: the free right column (16:9 panel below the counter / 9:16 right of π*)."""
        if PORTRAIT:
            fit(mob, 2.1)
            mob.next_to(self.M["lv"][level], RIGHT, buff=0.3)
            if mob.get_right()[0] > 2.85:
                mob.shift(LEFT * (mob.get_right()[0] - 2.85))
        else:
            fit(mob, 3.0)
            mob.move_to([5.25, 0.95, 0])
        return mob

    def e_at(self, key, box, up, col=C_E):
        ln = self.M["lv"][key][box]
        h = 0.34
        e = harpoon(up, h, col, 5).move_to(ln.get_center() + (LEFT if up else RIGHT) * 0.11)
        self.M["e"][(key, box, up)] = e
        (self.M["eb"] if dict((m[0], m[2]) for m in MO)[key] else self.M["ea"]).add(e)
        return e

    def drop_e(self, items, rt=0.5, col=C_E, lag=0.35):
        """electrons fall into their levels one after another; the counter follows."""
        es = [self.e_at(k, b, u, col) for k, b, u in items]
        n0 = self.ecount.get_value()
        for e in es:
            e.save_state()
            e.shift(UP * 0.55).set_opacity(0)
        self.sfx("pop", -14)
        self.play(LaggedStart(*[e.animate.restore() for e in es], lag_ratio=lag),
                  self.ecount.animate.set_value(n0 + len(es)), run_time=rt)
        return es

    def show_mo(self, c, rt):
        M = self.M
        self.play(Create(M["axis"][0]), FadeIn(M["axis"][1]), *[Create(g) for g in M["lv"].values()],
                  run_time=rt * 0.5)
        self.play(FadeIn(M["labs"]), *([FadeIn(M["aos"]), Create(M["cons"])] if len(M["aos"]) else []),
                  run_time=rt * 0.5)

    def beat_diagram(self, c):
        self.build_mo()
        cnt = self.build_counter()
        self.add(self.ecount)
        if not PORTRAIT:
            self.play(FadeIn(self.M["aos"], shift=DOWN * 0.2), run_time=0.6)
        c.until(self.at(c, "ቦንዲንግና"))
        M = self.M
        self.play(Create(M["axis"][0]), FadeIn(M["axis"][1]), *[Create(g) for g in M["lv"].values()],
                  *([Create(M["cons"])] if len(M["cons"]) else []), run_time=1.0)
        self.play(FadeIn(M["labs"]), FadeIn(cnt), run_time=0.6)
        c.until(self.at(c, "ስታር"))
        self.sfx("pop", -12)
        self.play(Indicate(M["lines_a"], color=C_ANTI, scale_factor=1.15),
                  Indicate(VGroup(*[M["labs"][i][1] for i, m in enumerate(MO) if not m[2]]), color=C_ANTI),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_fill1(self, c):
        tip = VGroup(am("ከታች", 28, color=C_E), mtx(r"\uparrow", 34, C_E)).arrange(DOWN, buff=0.08)
        tip.next_to(self.M["axis"][0], RIGHT, buff=0.12).set_y(self.M["lv"]["s1"].get_y() + 0.55)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.35)
        self.drop_e(ORDER[0:2], 0.7)
        self.drop_e(ORDER[2:4], 0.7)
        c.until(self.at(c, "ቢበዛ"))
        pauli = VGroup(mtx(r"\uparrow\!\downarrow", 40, C_E), am("ቢበዛ 2", 30, color=C_E)).arrange(RIGHT, buff=0.15)
        pauli.next_to(self.M["lv"]["s1"], RIGHT, buff=0.35)
        pauli.add_to_back(BackgroundRectangle(pauli, color=BG, fill_opacity=0.9, buff=0.06))
        self.play(FadeIn(pauli, shift=LEFT * 0.2), Indicate(VGroup(*self.M["eb"][:2]), color=WHITE), run_time=0.6)
        self.drop_e(ORDER[4:6], 0.6)
        self.drop_e(ORDER[6:8], 0.6)
        c.until(self.at(c, "ስምንት"))
        self.play(Indicate(self.counter[0], color=C_E, scale_factor=1.15), FadeOut(tip), FadeOut(pauli),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_fill2(self, c):
        lv = self.M["lv"]
        note = VGroup(mtx(r"\sigma_{2p_x}", 32, C_BOND), mtx(r"<", 32, INK), mtx(r"\pi_{2p}", 32, C_BOND)
                      ).arrange(RIGHT, buff=0.12)
        note.add_to_back(BackgroundRectangle(note, color=BG, fill_opacity=0.9, buff=0.06))
        self.drop_e(ORDER[8:10], 0.6)
        if PORTRAIT:
            note.next_to(lv["sp"], RIGHT, buff=0.35)
        else:
            self.tag_pos(note).set_y(lv["sp"].get_y())
        self.play(FadeIn(note, shift=LEFT * 0.2), run_time=0.35)
        c.until(self.at(c, "ፓይ ኦርቢታሎች"))
        self.drop_e(ORDER[10:12], 0.6)
        self.drop_e(ORDER[12:14], 0.6)
        c.until(self.at(c, "አስራ አራት"))
        self.play(Indicate(self.counter[0], color=C_E, scale_factor=1.15), FadeOut(note),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_hund(self, c):
        lv = self.M["lv"]
        pp = lv["pp*"]
        eq = mtx("=", 34, C_ANTI).move_to((pp[0].get_right() + pp[1].get_left()) / 2 + DOWN * 0.3)
        self.play(Indicate(pp, color=C_ANTI, scale_factor=1.15), FadeIn(eq), run_time=0.7)
        c.until(self.at(c, "በሁንድ"))
        hund = VGroup(am("Hund", 32, color=C_E, weight=BOLD), mtx(r"\uparrow\;\uparrow", 38, C_E)).arrange(RIGHT, buff=0.2)
        self.tag_pos(hund)
        hund.add_to_back(BackgroundRectangle(hund, color=BG, fill_opacity=0.9, buff=0.06))
        self.play(FadeIn(hund, shift=LEFT * 0.2), run_time=0.35)
        self.drop_e(ORDER[14:16], 0.9, lag=0.55)
        self.play(Indicate(VGroup(*[self.M["e"][("pp*", b, True)] for b in (0, 1)]), color=WHITE, scale_factor=1.3),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.hund_tag = VGroup(hund, eq)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_o2(self, c, short=False):
        pp = self.M["lv"]["pp*"]
        es = VGroup(*[self.M["e"][("pp*", b, True)] for b in (0, 1)])
        ring = SurroundingRectangle(VGroup(pp, es), buff=0.12, corner_radius=0.1, color=C_O2, stroke_width=4)
        tag = VGroup(VGroup(mtx(r"16\,e^-", 38, C_O2), mtx(r"=\ \mathrm{O_2}", 38, C_O2)).arrange(RIGHT, buff=0.12),
                     VGroup(self.badge("A", color=C_O2, size=24), mtx(TAIL["A"], 36, C_O2)).arrange(RIGHT, buff=0.15)
                     ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        tag.add_to_back(BackgroundRectangle(tag, color=BG, fill_opacity=0.92, buff=0.1))
        self.tag_pos(tag)
        if not short:
            c.until(self.at(c, "አስራ ስድስት"))
        anims = [FadeOut(self.hund_tag[0])] if getattr(self, "hund_tag", None) is not None else []
        self.sfx("pop", -10)
        self.play(Create(ring), FadeIn(tag[:2], shift=LEFT * 0.2), *anims, run_time=0.6)
        if not short:
            c.until(self.at(c, "ምርጫ ኤ"))
        self.play(FadeIn(tag[2], shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(tag[2], color=C_O2, scale_factor=1.1), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.o2_tag, self.o2_ring = tag, ring
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_extra(self, c, short=False):
        pp = self.M["lv"]["pp*"]
        src = self.counter[0][2]
        self.play(self.o2_tag.animate.set_opacity(0.3), self.o2_ring.animate.set_stroke(opacity=0.3),
                  Indicate(src, color=C_XTRA, scale_factor=1.3), run_time=0.5)
        c.until(self.at(c, "ይጣመራል"))
        e = self.e_at("pp*", 0, False, C_XTRA)
        tgt = e.get_center()
        e.move_to(src.get_center()).scale(1.3)
        self.sfx("whoosh", -12)
        self.play(FadeIn(e), run_time=0.15)
        self.play(e.animate.scale(1 / 1.3).move_to(tgt), self.ecount.animate.set_value(17), run_time=0.8,
                  rate_func=smooth)
        self.sfx("ding", -10)
        self.play(Flash(e, color=C_XTRA, line_length=0.2, num_lines=10, flash_radius=0.35), run_time=0.4)
        tag = VGroup(VGroup(mtx(r"17\,e^-", 38, C_XTRA), mtx(r"=\ \mathrm{O_2^{-}}", 38, C_XTRA)).arrange(RIGHT, buff=0.12),
                     mtx(TAIL["D"], 36, C_XTRA)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        tag.add_to_back(BackgroundRectangle(tag, color=BG, fill_opacity=0.92, buff=0.1))
        self.tag_pos(tag)
        if PORTRAIT:
            tag.move_to(self.o2_tag)
        else:
            tag.next_to(self.o2_tag, DOWN, buff=0.25)
        ring = SurroundingRectangle(VGroup(pp, *[self.M["e"][k] for k in self.M["e"] if k[0] == "pp*"]), buff=0.12,
                                    corner_radius=0.1, color=C_XTRA, stroke_width=4)
        if not short:
            c.until(self.at(c, "ሁለትና"))
        rm = [FadeOut(self.o2_tag)] if PORTRAIT else []
        self.play(FadeIn(tag, shift=UP * 0.2), ReplacementTransform(self.o2_ring, ring), *rm,
                  run_time=max(0.3, min(0.6, c.left(0.5))))
        self.d_tag, self.d_ring = tag, ring
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ bond order
    def beat_bond(self, c, short=False):
        M = self.M
        old = [self.o2_tag, self.d_tag] if not PORTRAIT else [self.d_tag]
        self.play(*[FadeOut(m) for m in old], run_time=0.3)
        nb = VGroup(am("bonding", 34, color=C_BOND), mtx("= 10", 44, C_BOND)).arrange(RIGHT, buff=0.15)
        na = VGroup(am("antibonding", 34, color=C_ANTI), mtx("= 7", 44, C_ANTI)).arrange(RIGHT, buff=0.15)
        bo = VGroup(am("Bond order", 34, color=INK, weight=BOLD),
                    mtx(r"= \frac{10-7}{2} = 1.5", 48, C_E)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        g = VGroup(nb, na, bo).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        g.add_to_back(BackgroundRectangle(g, color=BG, fill_opacity=0.92, buff=0.12))
        if PORTRAIT:
            fit(g, 2.8)
            g.move_to([1.35, M["lv"]["s2*"].get_y() + 0.1, 0])
            if g.get_right()[0] > 2.85:
                g.shift(LEFT * (g.get_right()[0] - 2.85))
        else:
            fit(g, 3.1)
            g.move_to([5.3, -0.3, 0])
        self.play(FadeIn(g[0]), FadeIn(nb), Indicate(M["eb"], color=C_BOND, scale_factor=1.25), run_time=0.8)
        if not short:
            c.until(self.at(c, "ሰባት"))
        self.play(FadeIn(na), Indicate(M["ea"], color=C_ANTI, scale_factor=1.25), run_time=0.8)
        if not short:
            c.until(self.at(c, "አንድ ነጥብ"))
        self.sfx("ding", -12)
        self.play(FadeIn(bo, shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(bo[1], color=C_E, scale_factor=1.1), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_meter(self, c):
        """O₂ → O₂⁻ → O₂²⁻: bond-order gauge + the O–O bond lengthening and thinning."""
        bo = ValueTracker(2.0)
        span = 9.0 if not PORTRAIT else 5.8
        ax = NumberLine(x_range=[0, 3, 0.5], length=span, include_numbers=False, color=DIM, stroke_width=4)
        ax.move_to([L["cx"], 1.9 if not PORTRAIT else 3.2, 0])
        nums = VGroup(*[mtx(f"{v:g}", 34, DIM).next_to(ax.n2p(v), DOWN, buff=0.2) for v in (0, 1, 2, 3)])
        title = VGroup(am("Bond order", 40, color=INK, weight=BOLD)).next_to(ax, UP, buff=1.25)
        needle = always_redraw(lambda: Triangle(fill_color=C_E, fill_opacity=1, stroke_width=0).scale(0.18).rotate(PI)
                               .move_to(ax.n2p(bo.get_value()) + UP * 0.32))
        val = self.readout("", bo, "", 1, color=C_E, size=44)
        val.add_updater(lambda m: m.next_to(needle, UP, buff=0.08))
        marks = {}
        for v, tex, col in ((2.0, r"\mathrm{O_2}", C_O2), (1.5, r"\mathrm{O_2^{-}}", C_XTRA), (1.0, r"\mathrm{O_2^{2-}}", C_ANTI)):
            t = mtx(tex, 44, col).next_to(ax.n2p(v), DOWN, buff=0.8)
            marks[v] = VGroup(Line(ax.n2p(v) + DOWN * 0.15, ax.n2p(v) + UP * 0.15, stroke_color=col, stroke_width=5), t)
        # the molecule: two O spheres, a bond whose thickness ∝ order and length ∝ real bond length
        pm = ValueTracker(121)
        y = -0.9 if not PORTRAIT else 0.0
        k = 0.03 if not PORTRAIT else 0.022

        def mol():
            d = pm.get_value() * k
            o = bo.get_value()
            l, r = np.array([L["cx"] - d / 2, y, 0]), np.array([L["cx"] + d / 2, y, 0])
            bond = Line(l, r, stroke_color=INK, stroke_width=6 + 9 * o)
            s1 = Circle(radius=0.55, fill_color="#334155", fill_opacity=1, stroke_color=INK, stroke_width=3).move_to(l)
            s2 = s1.copy().move_to(r)
            return VGroup(bond, s1, s2, lat("O", 34, weight=BOLD).move_to(l), lat("O", 34, weight=BOLD).move_to(r))
        molecule = always_redraw(mol)
        ln = self.readout("", pm, "pm", 0, color=INK, size=38)
        ln.add_updater(lambda m: m.move_to([L["cx"], y - 0.95, 0]))
        self.add(bo, pm)
        self.play(FadeIn(title), Create(ax), FadeIn(nums), FadeIn(marks[2.0]), FadeIn(needle), FadeIn(val),
                  FadeIn(molecule), FadeIn(ln), run_time=c.t(0.12))
        c.until(self.at(c, "ማይነስ"))
        self.sfx("whoosh", -14)
        self.play(FadeIn(marks[1.5]), bo.animate.set_value(1.5), pm.animate.set_value(133), run_time=1.0)
        c.until(self.at(c, "ፐርኦክሳይድ"))
        self.play(FadeIn(marks[1.0]), bo.animate.set_value(1.0), pm.animate.set_value(149), run_time=1.0)
        c.until(self.at(c, "ቦንዱ"))
        self.play(bo.animate.set_value(1.5), pm.animate.set_value(133), Indicate(marks[1.5][1], color=C_XTRA),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        r1 = VGroup(am("1.", 34, color=C_E, weight=BOLD), am("መጀመሪያ e⁻ ቁጠሩ", 34, color=INK)).arrange(RIGHT, buff=0.2)
        r2 = VGroup(mtx(r"\mathrm{O_2^{-}} = 8 + 8 + 1 = 17", 40, C_XTRA))
        r3 = VGroup(am("anion (−) → +e⁻", 30, color=C_XTRA), am("cation (+) → −e⁻", 30, color=C_BOND)
                    ).arrange(DOWN if PORTRAIT else RIGHT, buff=0.25 if PORTRAIT else 0.6)
        rows = VGroup(r1, r2) if short else VGroup(r1, r2, r3)
        rows.arrange(DOWN, buff=0.35)
        content = VGroup(head, rows).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.1 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "ኤሌክትሮኖቹን"))
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.4)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.4)
        if not short:
            c.until(self.at(c, "ማይነስ ይጨምራል"))
            self.play(FadeIn(r3[0], shift=RIGHT * 0.2), run_time=0.4)
            c.until(self.at(c, "ፕላስ"))
            self.play(FadeIn(r3[1], shift=RIGHT * 0.2), run_time=max(0.2, min(0.4, c.left(0.5))))
        self.play(Indicate(r2, color=C_XTRA, scale_factor=1.08), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}


def why_chips():
    s = 30 if PORTRAIT else 36
    return {"A": [mtx(r"16\,e^- = \mathrm{O_2}", s, INK)],
            "B": [mtx(r"16\,e^-", s, INK), box_pair((0, 2), w=0.4, gap=0.12, sw=4, h=0.3),
                  am("Hund ✗", s - 6, color=INK)],
            "C": [mtx(r"18\,e^- = \mathrm{O_2^{2-}}", s, INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_q()
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("tails") as c:
            self.beat_tails(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("count") as c:
            self.clear(c.t(0.05))
            self.beat_count(c)
        with self.cue("diagram") as c:
            self.clear(c.t(0.05))
            self.beat_diagram(c)
        with self.cue("fill1") as c:
            self.beat_fill1(c)
        with self.cue("fill2") as c:
            self.beat_fill2(c)
        with self.cue("hund") as c:
            self.beat_hund(c)
        with self.cue("o2") as c:
            self.beat_o2(c)
        with self.cue("extra") as c:
            self.beat_extra(c)
        with self.cue("bond") as c:
            self.beat_bond(c)
        with self.cue("meter") as c:
            self.clear(c.t(0.06))
            self.beat_meter(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c, why_chips())
        with self.cue("keynote") as c:  # the published key says A; say plainly why D is right
            pass
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["O₂⁻ = 8 + 8 + 1 = 17 e⁻",
                                "π* ውስጥ 3 e⁻ (Hund፦ ↑↓ ↑)",
                                "Bond order = (10 − 7)/2 = 1.5"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "Equilibrium constant · Kc")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_q()
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            tails = VGroup(*[r[2].tail for r in self.opts])
            self.play(LaggedStart(*[Indicate(t, color=C_ANTI, scale_factor=1.12) for t in tails], lag_ratio=0.2),
                      run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_fill") as c:
            self.clear(c.t(0.04))
            self.build_mo()
            cnt = self.build_counter()
            self.add(self.ecount)
            self.show_mo(c, 0.9)
            self.play(FadeIn(cnt), run_time=0.3)
            c.until(self.at(c, "ድምሩ"))
            self.play(Indicate(cnt[0][2], color=C_XTRA, scale_factor=1.3), run_time=0.5)
            c.until(self.at(c, "ከታች"))
            for a, b in ((0, 4), (4, 8), (8, 10), (10, 14)):
                self.drop_e(ORDER[a:b], 0.55, lag=0.25)
            self.drop_e(ORDER[14:16], 0.55, lag=0.4)
            self.beat_o2(c, short=True)
        with self.cue("tt_extra") as c:
            self.beat_extra(c, short=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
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
