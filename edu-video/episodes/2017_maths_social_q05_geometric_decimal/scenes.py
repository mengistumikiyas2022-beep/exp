"""2017 E.C. Maths (Social) · Question 5 — the recurring decimal 0.252525… as a convergent geometric series:
    0.252525… = 0.25 + 0.0025 + 0.000025 + …   ->   a = 0.25, r = 0.0025 / 0.25 = 0.01   (answer A)
    S = a / (1 − r) = 0.25 / 0.99 = 25/99   (check: 25 ÷ 99 = 0.2525…)

What the animation shows:
    * hook: 0.252525… on top; two identical place-value strips below, a "25" block hopping ONE column ("r = 0.1 ?")
      and TWO columns ("r = 0.01 ?") — same colours, neither singled out.
    * trap: option C (r = 0.1) "one place?" chip.
    * split: the decimal on a place-value grid (column stripes shaded in pairs); four coloured 2-digit "25" blocks.
    * terms: the blocks drop straight down (same columns) into stacked terms 0.25 / 0.0025 / 0.000025 / ⋮,
      zeros fill in; "a =" labels the first row.
    * jump: each block hops two columns right (ghost + arc arrow "÷100 · 2 ቦታ").
    * ratio: r = 0.0025 / 0.25 = 0.01 = 1/100.
    * whatif (trap C world): blocks hop ONE column, they pile up in shared columns, column sums read 0.2777… ≠ 0.2525….
    * stair: live partial-sum readout S_n filling 0.25 → 0.2525 → 0.252525 → 0.25252525 and a "gap" bar that
      shrinks ÷100 each step; |r| = 0.01 < 1 → converges.
    * formula: S = a/(1 − r) = 0.25/(1 − 0.01) = 0.25/0.99 = 25/99.
    * check: 25 ÷ 99 long division as a remainder loop 25 → 250 = 2·99 + 52 → 520 = 5·99 + 25 ↺, quotient 0.2525….
Colour code: blocks / terms yellow → orange → pink → violet (the first term a is yellow) · ratio r cyan ·
sum S teal · trap (r = 0.1) red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

BC = [C_ACC, "#FB923C", "#F472B6", "#A78BFA"]   # block / term colours; block 1 = first term a (yellow)
C_A = BC[0]
C_R = "#38BDF8"                                  # common ratio -> cyan
C_S = "#2DD4BF"                                  # sum -> teal
C_TRAP = C_BAD                                   # r = 0.1 world -> red
N = 8                                            # decimal places on the grid

_vs.SUB_COLOURS += [(r"common ratio|\br\b", C_R), (r"first term|\ba\b", C_A), (r"\bS\b", C_S)]

VERDICT = {"A": True, "B": False, "C": False, "D": False}

if PORTRAIT:
    G = dict(cw=0.58, x0=L["cx"] - 2.15, fs=48, ys=[3.75, 2.55, 1.45, 0.35], more=-0.55,
             head=(L["cx"], 4.75), head_size=34, panel=(L["cx"], -1.6), pfs=54,
             wy=[3.75, 2.75, 1.85, 0.95], wmore=0.3, wline=-0.05, wsum=-0.6, verdict=(L["cx"], -1.6))
else:
    G = dict(cw=0.95, x0=-5.6, fs=68, ys=[2.2, 1.0, -0.1, -1.2], more=-2.0,
             head=(0.0, 3.25), head_size=44, panel=(5.05, 1.0), pfs=60,
             wy=[2.2, 1.2, 0.25, -0.7], wmore=-1.35, wline=-1.72, wsum=-2.25, verdict=(4.95, 0.2))


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def px(k):
    """x of the units digit (k = 0) or of decimal place k (k ≥ 1) on the place-value grid."""
    return G["x0"] if k == 0 else G["x0"] + (k + 0.35) * G["cw"]


def dig_h():
    return MathTex("0", font_size=G["fs"]).height


def num_row(places, y, base=INK, size=None, tail=False):
    """'0 . d1 d2 …' on the grid. places: {k: (char, colour)} for decimal places. Returns VGroup with .d (dict)."""
    size = size or G["fs"]
    u = MathTex("0", font_size=size, color=base).move_to([px(0), y, 0])
    dot = Dot(radius=0.055 * size / 54, color=base).move_to([G["x0"] + 0.68 * G["cw"], u.get_bottom()[1] + 0.06, 0])
    d = {}
    for k, (ch, col) in places.items():
        d[k] = MathTex(ch, font_size=size, color=col).move_to([px(k), y, 0])
    g = VGroup(u, dot, *[d[k] for k in sorted(d)])
    if tail:
        g.add(MathTex(r"\ldots", font_size=size, color=base).move_to([px(N) + 0.95 * G["cw"], y - 0.12, 0]))
    g.d, g.u, g.dot = d, u, dot
    return g


def block_box(k, y, color, stroke=None):
    """rounded box around decimal places k and k+1 at height y."""
    h = dig_h() + 0.26
    return RoundedRectangle(corner_radius=0.1, width=2 * G["cw"] - 0.08, height=h, stroke_color=stroke or color,
                            stroke_width=3, fill_color=color, fill_opacity=0.14).move_to([(px(k) + px(k + 1)) / 2, y, 0])


def stripes(y_top, y_bot):
    out = VGroup()
    for k in range(1, N + 1):
        op = 0.07 if ((k - 1) // 2) % 2 == 0 else 0.03
        out.add(Rectangle(width=G["cw"] - 0.05, height=y_top - y_bot, stroke_width=0, fill_color=INK,
                          fill_opacity=op).move_to([px(k), (y_top + y_bot) / 2, 0]))
    return out.set_z_index(-2)


def frac(n, d, cn=INK, cd=INK, size=None):
    size = size or G["pfs"]
    a = n if isinstance(n, Mobject) else MathTex(n, font_size=size, color=cn)
    b = d if isinstance(d, Mobject) else MathTex(d, font_size=size, color=cd)
    w = max(a.width, b.width) + 0.16
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=4, color=INK)
    a.next_to(bar, UP, buff=0.12)
    b.next_to(bar, DOWN, buff=0.12)
    return VGroup(a, bar, b)


def one_minus(v, col, size):
    m = MathTex("1-", v, font_size=size, color=INK)
    m[1].set_color(col)
    return m


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def header(self, mob, rt=0.4):
        mob.move_to([*G["head"], 0])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def at_seq(self, c, words, early=0.08):
        """times of `words` said one after another (a repeated word gets its own, later time)."""
        tts = self.script["cues"][c.id]["tts"]
        i, out = 0, []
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

    # ------------------------------------------------------------------ hook: one column or two?
    def hop_panel(self, hop, center, s):
        pitch = s + 0.07
        cells = VGroup(*[RoundedRectangle(corner_radius=0.06, width=s, height=s, stroke_color=DIM, stroke_width=2,
                                          fill_color=C_CARD, fill_opacity=1) for _ in range(6)]).arrange(RIGHT, buff=0.07)
        cells.move_to(center)
        blk = VGroup()
        for k, ch in enumerate("25"):
            sq = cells[k].copy().set_stroke(C_A, width=3).set_fill(C_A, opacity=0.18)
            blk.add(VGroup(sq, mtx(ch, C_A, 54 if not PORTRAIT else 40).move_to(sq)))
        lab = VGroup(mtx("r =", INK, 60 if not PORTRAIT else 48),
                     mtx("0.1" if hop == 1 else "0.01", INK, 60 if not PORTRAIT else 48),
                     lat("?", 64 if not PORTRAIT else 52, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15)
        lab.next_to(cells, DOWN, buff=0.35)
        p = VGroup(cells, blk, lab)
        p.hop, p.pitch, p.blk, p.lab = hop, pitch, blk, lab
        return p

    def do_hop(self, p, rt):
        ghost = p.blk.copy().set_opacity(0.85)
        self.sfx("whoosh", -16)
        self.play(ghost.animate(path_arc=-PI * 0.75).shift(RIGHT * p.hop * p.pitch), Wiggle(p.lab[2], scale_value=1.3),
                  run_time=rt)
        self.play(FadeOut(ghost), run_time=0.2)

    def beat_hook(self, c):
        big = MathTex("0.", "25", "25", "25", r"\ldots", font_size=110 if not PORTRAIT else 86, color=INK)
        for k in range(3):
            big[k + 1].set_color(BC[k])
        if PORTRAIT:
            big.move_to([L["cx"], 3.7, 0])
            p1 = self.hop_panel(1, [L["cx"], 1.45, 0], 0.76)
            p2 = self.hop_panel(2, [L["cx"], -1.05, 0], 0.76)
        else:
            big.move_to([0, 2.0, 0])
            p1 = self.hop_panel(1, [-3.5, -0.3, 0], 0.86)
            p2 = self.hop_panel(2, [3.5, -0.3, 0], 0.86)
        self.sfx("pop", -12)
        self.play(Write(big), run_time=0.7)
        self.play(FadeIn(p1[0]), FadeIn(p2[0]), FadeIn(p1[1], shift=DOWN * 0.3), FadeIn(p2[1], shift=DOWN * 0.3),
                  FadeIn(p1[2]), run_time=0.5)
        self.do_hop(p1, 0.55)
        c.until(self.at(c, "ወይስ"))
        self.play(FadeIn(p2[2]), run_time=0.3)
        self.do_hop(p2, 0.55)
        while c.left() > 1.9:
            self.do_hop(p1, 0.5)
            self.do_hop(p2, 0.5)
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(big, p1, p2)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c, idxs, marks):
        for i, mk in zip(idxs, marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.12), run_time=0.4)
        self.tail(c)

    def enlarge_opts(self, k=1.5):
        """the short maths options come out small: grow them and their rows, then re-stack the card."""
        for row in self.opts:
            box, lt, body = row
            body.scale(k)
            lt.scale(1.15)
            box.stretch_to_fit_height(max(box.height, body.height + 0.3))
            lt.set_y(box.get_y())
            body.next_to(lt, RIGHT, buff=0.38 if not PORTRAIT else 0.28).set_y(box.get_y())
        self.opts.arrange(DOWN, buff=0.12 if PORTRAIT else 0.16)
        self.qcard.arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        avail = L["top"] - L["sub_top"]
        if self.qcard.height > avail:
            self.qcard.scale(avail / self.qcard.height)
        self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)

    def reset_card(self):
        for row in self.opts:
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        cc = self.opts[2]
        self.opts[3][0].set_stroke(DIM, width=2.5)
        others = [self.opts[k] for k in (0, 1, 3)]
        self.play(*[o.animate.set_opacity(0.4) for o in others], cc[0].animate.set_stroke(C_BAD, width=4),
                  run_time=min(0.5, c.t(0.08)))
        chip = self.row_chip(2, [mtx(r"\to", C_BAD, 34), am("1 ቦታ?", 24, color=C_BAD, weight=BOLD)])
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(cc[2], color=C_BAD, scale_factor=1.12), run_time=0.7)
        c.until(self.at(c, "አንድ ቦታ"))
        self.play(Wiggle(cc, scale_value=1.04), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the grid: split into blocks
    def show_decimal(self, rt=0.9, top=None, bot=None):
        y0 = G["ys"][0]
        self.stripes = stripes(top if top is not None else y0 + 0.5, bot if bot is not None else G["more"] - 0.35)
        digits = {k: ("2" if k % 2 else "5", INK) for k in range(1, N + 1)}
        self.dec = num_row(digits, y0, tail=True)
        self.play(FadeIn(self.stripes), Write(self.dec), run_time=rt)

    def beat_blocks(self, c, t, rt=1.0):
        y0 = G["ys"][0]
        self.boxes = VGroup(*[block_box(2 * b + 1, y0, BC[b]) for b in range(4)])
        c.until(t)
        anims = []
        for b in range(4):
            dd = [self.dec.d[2 * b + 1], self.dec.d[2 * b + 2]]
            anims.append(AnimationGroup(Create(self.boxes[b]), *[d.animate.set_color(BC[b]) for d in dd]))
        self.sfx("pop", -10)
        self.play(LaggedStart(*anims, lag_ratio=0.3), run_time=rt)

    def beat_split(self, c):
        self.header(am("ዴሲማሉን በ 2-digit blocks እንቁረጥ", G["head_size"], weight=BOLD), rt=0.35)
        self.show_decimal(0.9)
        self.beat_blocks(c, self.at(c, "በሁለት"), rt=1.2)
        c.until(self.at(c, "እያንዳንዱ"))
        labs = VGroup(*[mtx("25", BC[b], 34 if not PORTRAIT else 26).next_to(self.boxes[b], UP, buff=0.14)
                        for b in range(4)])
        self.play(LaggedStart(*[AnimationGroup(Indicate(self.boxes[b], color=BC[b], scale_factor=1.12), FadeIn(labs[b]))
                                for b in range(4)], lag_ratio=0.25), run_time=max(0.5, min(1.4, c.left(0.7))))
        self.blk_labs = labs
        self.tail(c)

    # ------------------------------------------------------------------ terms: blocks drop into stacked rows
    def beat_terms(self, c, t_a, rt=1.4):
        if getattr(self, "blk_labs", None) is not None:
            self.drop(self.blk_labs, rt=0.2)
            self.blk_labs = None
        rows, tboxes, anims = VGroup(), VGroup(), []
        for b in range(3):
            y = G["ys"][b + 1]
            places = {k: ("0", DIM) for k in range(1, 2 * b + 1)}
            places[2 * b + 1] = ("2", BC[b])
            places[2 * b + 2] = ("5", BC[b])
            r = num_row(places, y, base=DIM)
            bx = block_box(2 * b + 1, y, BC[b])
            src = VGroup(self.boxes[b], self.dec.d[2 * b + 1], self.dec.d[2 * b + 2]).copy()
            tgt = VGroup(bx, r.d[2 * b + 1], r.d[2 * b + 2])
            anims.append(ReplacementTransform(src, tgt))
            rows.add(r)
            tboxes.add(bx)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.3), run_time=rt)
        fill = VGroup()
        for b, r in enumerate(rows):
            fill.add(r.u, r.dot, *[r.d[k] for k in range(1, 2 * b + 1)])
        plus = VGroup(*[mtx("+", DIM, G["fs"]).move_to([px(0) - 0.75 * G["cw"], G["ys"][b], 0]) for b in (2, 3)])
        more = mtx(r"+\;\cdots", DIM, G["fs"]).move_to([px(0) - 0.3 * G["cw"], G["more"], 0])
        self.play(FadeIn(fill), FadeIn(plus), FadeIn(more), run_time=0.5)
        self.rows, self.tboxes, self.plus, self.more = rows, tboxes, plus, more
        alab = VGroup(mtx("a", C_A, G["fs"] + 4), mtx("=", INK, G["fs"]))
        alab.arrange(RIGHT, buff=0.12).next_to(rows[0].u, LEFT, buff=0.2)
        c.until(t_a)
        self.sfx("ding", -12)
        self.play(FadeIn(alab, shift=RIGHT * 0.2), Indicate(VGroup(tboxes[0], rows[0]), color=C_A, scale_factor=1.08),
                  run_time=0.6)
        self.alab = alab

    # ------------------------------------------------------------------ jump: two columns right = ÷100
    def beat_jump(self, c, t1, t2, short=False):
        self.jumps = VGroup()
        for b, t in ((0, t1), (1, t2)):
            src, dst = self.tboxes[b], self.tboxes[b + 1]
            ghost = VGroup(src, self.rows[b].d[2 * b + 1], self.rows[b].d[2 * b + 2]).copy()
            arr = CurvedArrow(src.get_right() + RIGHT * 0.05, dst.get_top() + UP * 0.04 + RIGHT * 0.25,
                              angle=-PI / 2, color=C_R, stroke_width=5, tip_length=0.18)
            lab = VGroup(mtx(r"\div 100", C_R, 44 if not PORTRAIT else 30),
                         am("2 ቦታ →", 28 if not PORTRAIT else 20, color=C_R, weight=BOLD)).arrange(RIGHT, buff=0.15)
            lab.next_to(dst, RIGHT, buff=0.35).set_y((src.get_y() + dst.get_y()) / 2 - 0.1)
            lab.set_x(max(lab.get_x(), arr.get_right()[0] + 0.15 + lab.width / 2))
            c.until(t)
            self.sfx("whoosh", -14)
            self.play(ghost.animate(path_arc=-PI * 0.6).move_to(VGroup(dst, self.rows[b + 1].d[2 * b + 3])
                                                                .get_center() + RIGHT * 0.5 * G["cw"]),
                      Create(arr), run_time=0.6 if not short else 0.45)
            self.play(FadeOut(ghost), FadeIn(lab, shift=LEFT * 0.15), Indicate(dst, color=C_R, scale_factor=1.1),
                      run_time=0.4 if not short else 0.3)
            self.jumps.add(arr, lab)

    def beat_ratio(self, c, t_r, t_frac=None, short=False):
        s = G["pfs"]
        l1 = VGroup(mtx("r", C_R, s + 4), mtx("=", INK, s), frac("0.0025", "0.25", BC[1], BC[0], s)
                    ).arrange(RIGHT, buff=0.18)
        l2 = VGroup(mtx("=", INK, s), mtx("0.01", C_R, s + 6), mtx("=", INK, s), frac("1", "100", C_R, C_R, s)
                    ).arrange(RIGHT, buff=0.18)
        if PORTRAIT:
            panel = VGroup(l1, l2).arrange(RIGHT, buff=0.18)
        else:
            panel = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        panel.move_to([*G["panel"], 0])
        fit(panel, L["max_w"] - 0.3 if PORTRAIT else 3.0)
        c.until(t_r)
        self.play(TransformFromCopy(VGroup(self.tboxes[1], self.rows[1].d[3], self.rows[1].d[4]), l1[2][0]),
                  TransformFromCopy(VGroup(self.tboxes[0], self.rows[0].d[1], self.rows[0].d[2]), l1[2][2]),
                  FadeIn(l1[0]), FadeIn(l1[1]), Create(l1[2][1]), run_time=0.7 if not short else 0.5)
        self.play(FadeIn(l2[0]), Write(l2[1]), run_time=0.4)
        box = SurroundingRectangle(l2[1], color=C_R, buff=0.1, corner_radius=0.1, stroke_width=4)
        self.sfx("ding", -10)
        self.play(Create(box), Flash(l2[1], color=C_R, line_length=0.22), run_time=0.45)
        if t_frac is not None:
            c.until(t_frac)
        self.play(FadeIn(l2[2]), FadeIn(l2[3], shift=LEFT * 0.15), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.rpanel = VGroup(panel, box)

    # ------------------------------------------------------------------ what if r = 0.1? (trap C's world)
    def beat_whatif(self, c):
        keep = [self.dec, self.boxes]
        gone = [m for m in (self.rows, self.tboxes, self.plus, self.more, self.alab, self.jumps, self.rpanel, self.stripes)
                if m is not None]
        self.drop(*gone, rt=0.3)
        self.header(VGroup(mtx("r = 0.1", C_TRAP, G["head_size"] + 8), am("ቢሆን?", G["head_size"], weight=BOLD,
                                                                          color=C_TRAP)).arrange(RIGHT, buff=0.2), rt=0.3)
        wy = G["wy"]
        self.stripes = stripes(wy[0] + 0.5, G["wsum"] - 0.45)
        self.add(self.stripes)
        self.play(FadeIn(self.stripes), run_time=0.2)
        rows, bxs = VGroup(), VGroup()
        for b in range(3):
            y = wy[b + 1]
            places = {k: ("0", DIM) for k in range(1, b + 1)}
            places[b + 1] = ("2", BC[b])
            places[b + 2] = ("5", BC[b])
            rows.add(num_row(places, y, base=DIM))
            bxs.add(block_box(b + 1, y, BC[b], stroke=C_TRAP))
        # first term drops from block 1, then each next term hops ONE column
        src = VGroup(self.boxes[0], self.dec.d[1], self.dec.d[2]).copy()
        self.play(ReplacementTransform(src, VGroup(bxs[0], rows[0].d[1], rows[0].d[2])), FadeIn(rows[0].u),
                  FadeIn(rows[0].dot), run_time=0.5)
        c.until(self.at(c, "ብሎኩ"))
        for b in (1, 2):
            g = VGroup(bxs[b - 1], rows[b - 1].d[b], rows[b - 1].d[b + 1]).copy()
            tgt = VGroup(bxs[b], rows[b].d[b + 1], rows[b].d[b + 2])
            self.sfx("whoosh", -14)
            self.play(ReplacementTransform(g, tgt, path_arc=-PI * 0.5), run_time=0.5)
            self.play(FadeIn(VGroup(rows[b].u, rows[b].dot, *[rows[b].d[k] for k in range(1, b + 1)])), run_time=0.2)
        plus = VGroup(*[mtx("+", DIM, G["fs"]).move_to([px(0) - 0.75 * G["cw"], wy[b], 0]) for b in (2, 3)])
        more = mtx(r"+\;\cdots", DIM, G["fs"]).move_to([px(0) - 0.3 * G["cw"], G["wmore"], 0])
        line = Line([px(0) - 0.4 * G["cw"], G["wline"], 0], [px(N) + 1.1 * G["cw"], G["wline"], 0], color=INK,
                    stroke_width=3)
        self.play(FadeIn(plus), FadeIn(more), Create(line), run_time=0.4)
        # pile-up: columns 2 and 3 hold two digits each
        crash = VGroup(*[SurroundingRectangle(VGroup(*[r.d[k] for r in rows if k in r.d]), color=C_TRAP, buff=0.06,
                                              stroke_width=3) for k in (2, 3)])
        self.play(Create(crash), run_time=0.35)
        s_digits = {1: ("2", C_TRAP)}
        s_digits.update({k: ("7", C_TRAP) for k in range(2, N + 1)})
        srow = num_row(s_digits, G["wsum"], base=C_TRAP, tail=True)
        c.until(self.at(c, "ድምሩም"))
        self.sfx("pop", -8)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in srow], lag_ratio=0.08), run_time=0.9)
        # mismatch with the decimal on top
        bad = VGroup(*[SurroundingRectangle(VGroup(self.dec.d[k]), color=C_TRAP, buff=0.05, stroke_width=3)
                       for k in range(2, N + 1, 2)])
        verdict = VGroup(mtx(r"0.2777\ldots \neq 0.2525\ldots", C_TRAP, 40 if not PORTRAIT else 32), x_mark(r=0.22)
                         ).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            verdict.move_to([*G["verdict"], 0])
        else:
            verdict = VGroup(mtx(r"0.2777\ldots", C_TRAP, 64), mtx(r"\neq", C_TRAP, 64), mtx(r"0.2525\ldots", INK, 64),
                             x_mark(r=0.32)).arrange(DOWN, buff=0.2).move_to([*G["verdict"], 0])
        self.sfx("wrong", -12)
        self.play(Create(bad), FadeIn(verdict, scale=1.2), Wiggle(srow, scale_value=1.04),
                  run_time=max(0.4, min(1.0, c.left(0.7))))
        self.tail(c)

    # ------------------------------------------------------------------ partial sums converge
    def beat_stair(self, c):
        self.clear(0.35)
        self.hdr = None
        self.header(am("Terms ሲደመሩ ድምሩ ይጠጋል", G["head_size"], weight=BOLD), rt=0.3)
        if PORTRAIT:
            ty, ry, gy, cy, L0, gx, sz = 3.55, 2.3, 1.05, -1.2, 5.0, L["cx"] - 2.6, 46
        else:
            ty, ry, gy, cy, L0, gx, sz = 2.2, 0.95, -0.45, -1.85, 8.0, -4.4, 80
        tgt = MathTex("0.", "25", "25", "25", "25", r"\ldots", font_size=sz, color=INK)
        for k in range(4):
            tgt[k + 1].set_color(BC[k])
        tl = am("ዴሲማላችን", 26 if PORTRAIT else 36, color=DIM)
        top = VGroup(tl, tgt).arrange(RIGHT, buff=0.3).move_to([L["cx"], ty, 0])
        fit(top, L["max_w"] - 0.3)
        self.T = ValueTracker(0)
        ro = self.readout("S_n", self.T, "", decimals=8, color=C_S, size=sz)
        ro.move_to([L["cx"], ry, 0])
        # gap bar: the distance still missing, drawn to scale (it shrinks ÷100 per step)
        bar = Rectangle(width=L0, height=0.3, stroke_width=0, fill_color=C_S, fill_opacity=0.75)
        bar.move_to([gx + L0 / 2, gy, 0])
        glab = am("የቀረው ርቀት", 26 if PORTRAIT else 34, color=DIM).next_to(bar, UP, buff=0.12).align_to(bar, LEFT)
        gvals = [r"0.0025\ldots", r"0.000025\ldots", r"0.00000025\ldots"]
        gv = mtx(gvals[0], C_S, 34 if PORTRAIT else 46).next_to(bar, DOWN, buff=0.15).align_to(bar, LEFT)
        self.play(FadeIn(top), run_time=0.4)
        self.add(ro.set_opacity(0))
        n_steps = 4
        t_end = self.at(c, "ሬሾው") - 0.2
        dt = max(0.6, (t_end - c.elapsed) / n_steps)
        vals = [0.25, 0.2525, 0.252525, 0.25252525]
        for i, v in enumerate(vals):
            self.sfx("tick", -12)
            if i == 0:
                self.play(self.T.animate.set_value(v), ro.animate.set_opacity(1), run_time=min(0.5, dt * 0.6))
                self.play(GrowFromEdge(bar, LEFT), FadeIn(glab), FadeIn(gv), run_time=min(0.5, dt * 0.4))
            else:
                ng = mtx(gvals[min(i, 2)], C_S, gv.font_size if hasattr(gv, "font_size") else 34)
                ng.scale_to_fit_height(gv.height).next_to(bar, DOWN, buff=0.15).align_to(bar, LEFT)
                tag = mtx(r"\div 100", C_R, 36 if PORTRAIT else 50)
                tag.move_to([gx + L0 * 0.5, gy + 0.05, 0])
                self.play(self.T.animate.set_value(v),
                          bar.animate.stretch_to_fit_width(max(0.02, L0 * 0.01 ** i), about_edge=LEFT),
                          FadeIn(tag, scale=1.3), run_time=min(0.6, dt * 0.6))
                if i < 3:
                    self.play(Transform(gv, ng), FadeOut(tag), run_time=min(0.35, dt * 0.3))
                else:
                    self.play(FadeOut(tag), run_time=0.2)
            c.until(c.elapsed + max(0, dt - 1.0))
        chip = VGroup(mtx(r"|r| = 0.01 < 1", C_R, 40 if PORTRAIT else 56), mtx(r"\Rightarrow", INK, 40 if PORTRAIT else 52),
                      lat("converges", 30 if PORTRAIT else 42, color=C_S, weight=BOLD)).arrange(RIGHT, buff=0.2)
        chip.move_to([L["cx"], cy, 0])
        fit(chip, L["max_w"] - 0.3)
        cbox = SurroundingRectangle(chip, color=C_S, buff=0.18, corner_radius=0.14, stroke_width=3)
        c.until(self.at(c, "ሬሾው"))
        self.sfx("ding", -10)
        self.play(FadeIn(chip, shift=UP * 0.2), Create(cbox), run_time=0.6)
        self.play(Indicate(ro, color=C_S, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
        ro.clear_updaters()
        self.tail(c)

    # ------------------------------------------------------------------ the sum formula
    def beat_formula(self, c, t_res, short=False):
        s = G["pfs"] + (6 if not PORTRAIT else 4)
        eq = lambda: mtx("=", INK, s)  # noqa: E731
        f1 = VGroup(mtx("S", C_S, s + 4), eq(), frac(mtx("a", C_A, s), one_minus("r", C_R, s)))
        f2 = VGroup(eq(), frac(mtx("0.25", C_A, s), one_minus("0.01", C_R, s)))
        f3 = VGroup(eq(), frac(mtx("0.25", C_A, s), mtx("0.99", INK, s)))
        f4 = VGroup(eq(), frac(mtx("25", C_S, s + 4), mtx("99", C_S, s + 4)))
        for f in (f1, f2, f3, f4):
            f.arrange(RIGHT, buff=0.2)
        if short:
            lines = VGroup(VGroup(f1[0], f1[1], f3[1]).arrange(RIGHT, buff=0.2), f4).arrange(RIGHT, buff=0.2)
            lines.move_to([L["cx"], 1.9 if PORTRAIT else 0.8, 0])
        elif PORTRAIT:
            lines = VGroup(f1, VGroup(f2, f3).arrange(RIGHT, buff=0.2), f4).arrange(DOWN, buff=0.4)
            lines.move_to([L["cx"], 1.9, 0])
        else:
            lines = VGroup(VGroup(f1, f2).arrange(RIGHT, buff=0.25), VGroup(f3, f4).arrange(RIGHT, buff=0.25)
                           ).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
            lines.move_to([0, 0.4, 0])
        fit(lines, L["max_w"] - 0.4)
        box = SurroundingRectangle(f4[1], color=C_S, buff=0.15, corner_radius=0.12, stroke_width=5)
        x100 = mtx(r"\tfrac{\times 100}{\times 100}", DIM, 30 if PORTRAIT else 36).next_to(f4[0], UP, buff=0.12)
        if short:
            self.play(Write(VGroup(f1[0], f1[1])), FadeIn(f3[1], shift=UP * 0.1), run_time=0.6)
        else:
            self.play(Write(f1), run_time=0.9)
            c.until(self.at(c, "ድምሩ"))
            self.play(Write(f2), run_time=0.7)
            self.play(Write(f3), run_time=0.6)
        c.until(t_res)
        self.sfx("ding", -10)
        self.play(Write(f4), *([] if short else [FadeIn(x100)]), run_time=0.6)
        self.play(Create(box), Flash(f4[1], color=C_S, line_length=0.3), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.formula = VGroup(lines, box) if short else VGroup(lines, box, x100)
        self.f4 = f4

    # ------------------------------------------------------------------ check: 25 ÷ 99 by long division
    def beat_check(self, c):
        self.clear(0.35)
        self.hdr = None
        self.header(am("ማረጋገጫ፦ 25 ÷ 99", G["head_size"], weight=BOLD), rt=0.3)
        s = 50 if PORTRAIT else 68
        q = VGroup(frac("25", "99", C_S, C_S, s), mtx("=", INK, s), mtx("0.", INK, s))
        q.arrange(RIGHT, buff=0.2)
        qd = [mtx(ch, BC[i // 2], s) for i, ch in enumerate("2525")]
        ell = mtx(r"\ldots", INK, s)
        if PORTRAIT:
            q.move_to([L["cx"] - 1.2, 3.4, 0])
            ys = [1.75, 0.45]
            cx = L["cx"] - 0.2
        else:
            q.move_to([-2.4, 1.95, 0])
            ys = [0.25, -1.05]
            cx = 0.3
        x = q[2].get_right()[0] + 0.05
        for d in qd + [ell]:
            d.next_to([x, q[2].get_y(), 0], RIGHT, buff=0.0)
            d.set_y(q[2].get_y())
            x = d.get_right()[0] + 0.05
        self.play(Write(q), run_time=0.7)
        rs = 38 if PORTRAIT else 60
        r1 = MathTex("25", r"\to", "250", "=", r"2\times 99", "+", "52", font_size=rs, color=INK)
        r2 = MathTex("52", r"\to", "520", "=", r"5\times 99", "+", "25", font_size=rs, color=INK)
        for r, col in ((r1, BC[0]), (r2, BC[0])):
            r[4][0].set_color(col)
        r2[4][0].set_color(BC[0])
        r1[0].set_color(C_ACC)
        r2[6].set_color(C_ACC)
        r1.move_to([cx, ys[0], 0])
        r2.move_to([cx, ys[1], 0])
        r2.align_to(r1, LEFT)
        fit(r1, L["max_w"] - 0.6)
        fit(r2, L["max_w"] - 0.6)
        r2.align_to(r1, LEFT)
        t1, t2, t3 = self.at_seq(c, ["ሃያ አምስትን", "ሁለት አምስት", "ሁለት አምስት"])
        c.until(t1)
        self.sfx("pop", -12)
        self.play(Write(r1), run_time=0.8)
        self.play(TransformFromCopy(r1[4][0], qd[0]), run_time=0.4)
        c.until(t2)
        self.play(TransformFromCopy(r1[6], r2[0]), FadeIn(r2[1:6]), run_time=0.6)
        self.play(Write(r2[6]), TransformFromCopy(r2[4][0], qd[1]), run_time=0.45)
        loop = CurvedArrow(r2[6].get_bottom() + DOWN * 0.08, r1[0].get_left() + LEFT * 0.12, angle=-PI * 0.75,
                           color=C_ACC, stroke_width=5, tip_length=0.22)
        ll = am("ተመልሶ መጣ", 24 if PORTRAIT else 28, color=C_ACC, weight=BOLD)
        c.until(t3)
        self.sfx("whoosh", -12)
        self.play(Create(loop), run_time=0.6)
        ll.next_to(loop, DOWN, buff=0.08)
        self.play(FadeIn(ll), Indicate(r1[0], color=C_ACC), Indicate(r2[6], color=C_ACC), run_time=0.5)
        self.play(FadeIn(qd[2], shift=LEFT * 0.2), FadeIn(qd[3], shift=LEFT * 0.2), FadeIn(ell), run_time=0.5)
        ok = check_mark(r=0.26).next_to(ell, RIGHT, buff=0.25)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.5), Flash(ok, color=C_GOOD, line_length=0.25),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c):
        l1 = VGroup(am("የሚደጋገመው block", 40, color=INK, weight=BOLD), mtx("=", INK, 52), mtx("n", C_A, 56),
                    am("digits", 40, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.2)
        l2 = VGroup(mtx(r"r = \frac{1}{10^{\,n}}", C_R, 64), am("·", 40, color=DIM),
                    mtx(r"0.\overline{25}:\ n = 2 \Rightarrow r = 0.01", INK, 50)).arrange(RIGHT, buff=0.3)
        self.beat_card(c, "የፈተና ምክር", [l1, l2])


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [mtx(r"25 \neq 0.25", INK, s + 8), am("ነጥቡ ጠፋ", s, color=INK)],
            "C": [mtx(r"r = 0.1", INK, s + 8), am("— 1 ቦታ ብቻ", s, color=INK)],
            "D": [mtx(r"2.5,\ 0.1", INK, s + 8), am("— ሁለቱም ስህተት", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("first term", "common ratio"))
        self.enlarge_opts(1.5 if not PORTRAIT else 1.25)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.left(0.8))
        with self.cue("q2") as c:
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.12), run_time=max(0.4, c.left(0.6)))
        with self.cue("opts1") as c:
            self.beat_opts(c, [0, 1], ["ኤ፣", "ቢ፣"])
        with self.cue("opts2") as c:
            self.beat_opts(c, [2, 3], ["ሲ፣", "ዲ፣"])
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("split") as c:
            self.clear(c.t(0.04))
            self.beat_split(c)
        with self.cue("terms") as c:
            self.header(am("Blocks → terms", G["head_size"], weight=BOLD), rt=0.3)
            self.beat_terms(c, self.at(c, "የመጀመሪያው"), rt=1.6)
            self.tail(c)
        with self.cue("jump") as c:
            self.header(am("እያንዳንዱ term ሁለት ቦታ ወደ ቀኝ", G["head_size"], weight=BOLD), rt=0.3)
            self.beat_jump(c, 0.5, self.at(c, "ብሎኩ"))
            c.until(self.at(c, "ይህ"))
            self.play(*[Indicate(m, color=C_R, scale_factor=1.15) for m in self.jumps[1::2]],
                      run_time=max(0.3, min(0.8, c.left(0.6))))
            self.tail(c)
        with self.cue("ratio") as c:
            self.header(lat("common ratio  r", G["head_size"], weight=BOLD, color=C_R), rt=0.3)
            self.beat_ratio(c, 0.2, self.at(c, "ማለትም"))
            self.tail(c)
        with self.cue("whatif") as c:
            self.beat_whatif(c)
        with self.cue("stair") as c:
            self.beat_stair(c)
        with self.cue("formula") as c:
            self.clear(0.3)
            self.hdr = None
            self.header(am("Geometric series-ኡ ድምር", G["head_size"], weight=BOLD, color=C_S), rt=0.3)
            self.beat_formula(c, self.at(c, "ሃያ አምስት"))
            self.tail(c)
        with self.cue("check") as c:
            self.beat_check(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.hdr = None
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["a = 0.25 (የመጀመሪያው block)",
                                "r = 0.01 (2 ቦታ ይዘላል)",
                                "S = 0.25 / 0.99 = 25/99"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "Linear programming፦ የ z max እና min")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("first term", "common ratio"))
        self.enlarge_opts(1.5 if not PORTRAIT else 1.25)
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_terms") as c:
            self.clear(0.25)
            self.show_decimal(0.6)
            self.beat_blocks(c, 0.0, rt=0.8)
            self.beat_terms(c, self.at(c, "የመጀመሪያው"), rt=1.0)
            self.tail(c)
        with self.cue("tt_ratio") as c:
            self.beat_jump(c, 0.0, 1.1, short=True)
            self.beat_ratio(c, self.at(c, "ስለዚህ"), None, short=True)
            self.tail(c)
        with self.cue("tt_sum") as c:
            self.clear(0.3)
            self.beat_formula(c, self.at(c, "ሲካፈል") - 1.3, short=True)
            dec = VGroup(mtx("=", INK, 60), mtx(r"0.2525\ldots", C_S, 66), check_mark(r=0.28)).arrange(RIGHT, buff=0.2)
            dec.next_to(self.formula[0], DOWN, buff=0.8).set_x(L["cx"])
            self.sfx("ding", -10)
            self.play(FadeIn(dec, shift=UP * 0.2), run_time=max(0.3, min(0.7, c.left(0.6))))
            self.tail(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
