"""2017 E.C. Maths (Social Science) · Question 2 — which statement is the Factor Theorem?  (answer A, no published key)

    A  f(c) = 0  iff  x − c is a factor of f(x)                       <- Factor Theorem
    B  f(a)f(b) < 0  ->  some c between a and b with f(c) = 0          <- Location Theorem (B is truncated in the
                                                                          manifest, restored here; see question.md)
    C  f(x) = g(x)q(x) + r(x)                                          <- Division Algorithm
    D  dividing by x − c leaves remainder f(c)                         <- Remainder Theorem (the trap: true, look-alike)

What the animation shows (numbers chosen for the picture):
    * hook: two look-alike "twin" statements, only one is the Factor Theorem.
    * f(x) = x³ − 2x² + x − 2 = (x − 2)(x² + 1). A dot slides along the graph with live x / f(x) readouts and stops
      where the graph crosses the x-axis: f(2) = 0.
    * synthetic division by x − 2 (bring down, multiply, add): 1 −2 1 −2 -> 1 0 1 | 0. The remainder box lands on 0,
      so (x − 2) is a factor; the factor line y = x − 2 and the quotient x² + 1 "peel off" the cubic.
    * converse: f(x) = (x − c)q(x) -> f(c) = 0·q(c) = 0: both directions -> "if and only if".
    * contrast: c = 1 is not a root. Synthetic division by x − 1: 1 −1 0 | −2, and the graph shows f(1) = −2:
      the remainder is the VALUE f(c). True, but that is the Remainder Theorem (option D).
    * colour code: f blue · root / zero / factor green · remainder value orange · quotient violet · location pink.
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

C_F = C_VX            # the polynomial f, its graph              -> blue
C_ROOT = C_VEL        # root, remainder 0, the factor (x − c)    -> green
C_REM = "#FB923C"     # a non-zero remainder = the value f(c)    -> orange
C_QUO = C_ACCENT      # the quotient x² + 1                      -> violet
C_LOC = "#F472B6"     # Location Theorem (sign change)           -> pink
C_TH = C_ACC          # the words "Factor Theorem" in the stem   -> yellow

_vs.SUB_COLOURS += [(r"Factor Theorem|\bfactor(-ኡ)?\b|f\(2\) = 0|remainder = 0", C_ROOT),
                    (r"Remainder Theorem|\bremainder(-ኡ)?\b(?! = 0)|f\(1\) = −2|= −2", C_REM),
                    (r"Location Theorem", C_LOC), (r"\broot\b", C_ROOT)]

COEF = [1, -2, 1, -2]


def F(x):
    return x ** 3 - 2 * x ** 2 + x - 2


# ---------------------------------------------------------------- LaTeX text (mixed words + math), word-wrapped
TH = "Factor~Theorem"


def tex_line(s, size, color=INK, bold=True, hl=C_TH):
    pre = r"\sffamily\bfseries\boldmath " if bold else r"\sffamily "
    parts = [p for p in re.split(f"({TH})", s) if p]
    m = Tex(*[pre + p for p in parts], font_size=size, color=color)
    for i, p in enumerate(parts):
        if p == TH:
            m[i].set_color(hl)
    m.hl = VGroup(*[m[i] for i, p in enumerate(parts) if p == TH])
    return m


def texwrap(text, width, size, color=INK, bold=True):
    text = text.replace("Factor Theorem", TH)
    toks = []
    for part in re.split(r"(\$.+?\$)", text):
        if part.startswith("$"):
            toks.append(part)
        else:
            toks += part.split()
    lines, cur = [], ""
    for t in toks:
        glue = "" if (cur == "" or t[0] in ",.;:?") else " "
        trial = cur + glue + t
        if cur and tex_line(trial, size, bold=bold).width > width:
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    g = VGroup(*[tex_line(s, size, color, bold) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.13)
    g.hl = VGroup(*[ln.hl for ln in g])
    return g


def tag(text, color, size=26, maker=None, fill=BG):
    t = (maker or lat)(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.92)
    return VGroup(box, t.move_to(box))


def tex_tag(tex, color, size=34, fill=BG):
    t = Tex(tex, font_size=size, color=color)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.28, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.92)
    return VGroup(box, t.move_to(box))


def readout(label_tex, color, fn, size=36, places=2):
    lbl = MathTex(label_tex, font_size=size, color=color)
    num = DecimalNumber(fn(), num_decimal_places=places, include_sign=False, font_size=size, color=color)
    num.add_updater(lambda m: m.set_value(fn()).next_to(lbl, RIGHT, buff=0.15))
    num.update()
    return VGroup(lbl, num)


# ---------------------------------------------------------------- synthetic division table
class Synth:
    """c | a0 a1 a2 a3 ;  products row ;  rule ;  bottom row (quotient coefficients | remainder)."""

    def __init__(self, c, coeffs, center, col=1.0, row=0.72, fs=46, ccol=C_ROOT):
        n = len(coeffs)
        bot, prod = [coeffs[0]], [None]
        for j in range(1, n):
            prod.append(c * bot[-1])
            bot.append(coeffs[j] + prod[-1])
        self.c, self.vals, self.n, self.ccol = c, bot, n, ccol
        xs = [j * col for j in range(n)]
        yt, ym, yb = 0.0, -row, -2 * row - 0.12
        num = lambda v, col_=INK: MathTex(str(v), font_size=fs, color=col_)  # noqa: E731
        self.top = VGroup(*[num(v).move_to([xs[j], yt, 0]) for j, v in enumerate(coeffs)])
        self.mid = VGroup(*[num(v, ccol).move_to([xs[j], ym, 0]) for j, v in enumerate(prod) if v is not None])
        self.bot = VGroup(*[num(v).move_to([xs[j], yb, 0]) for j, v in enumerate(bot)])
        self.bot[-1].set_color(ccol)
        xl = xs[0] - 0.62 * col
        self.cl = MathTex(str(c), font_size=fs, color=ccol).move_to([xl - 0.45 * col, yt, 0])
        self.vline = Line([xl, yt + 0.38, 0], [xl, ym - 0.34, 0], color=DIM, stroke_width=4)
        self.hline = Line([xl, ym - 0.4, 0], [xs[-1] + 0.5 * col, ym - 0.4, 0], color=DIM, stroke_width=4)
        self.frame = VGroup(self.cl, self.vline, self.hline, self.top)
        self.all = VGroup(self.frame, self.mid, self.bot)
        self.all.shift(np.array(center) - VGroup(self.frame, self.bot).get_center())
        self.box = SurroundingRectangle(self.bot[-1], color=ccol, buff=0.14, corner_radius=0.08, stroke_width=5)
        self.arrows = VGroup()


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def clear(self, rt=0.5, keep=()):
        for m in [m for m in self.mobjects if isinstance(m, ValueTracker)]:
            self.remove(m)
        super().clear(rt, keep)

    def at(self, c, marker, early=0.08):
        """time (s into cue c) where the narrator reaches `marker` in the tts text; snapped to a real phrase onset."""
        tts = self.script["cues"][c.id]["tts"]
        i = max(0, tts.find(marker))
        t = c.dur * i / len(tts)
        if c.onsets:
            near = min(c.onsets, key=lambda o: abs(o - t))
            if abs(near - t) < 0.8:
                t = near
        return max(0.0, t - early)

    # ---------------------------------------------------------------- question card (LaTeX stem + options)
    def opt_rows(self, q, W, fs, body_w, letter_fs):
        rows = VGroup()
        for letter, text in q["options"].items():
            lt = lat(letter, letter_fs, color=C_ACCENT, weight=BOLD)
            body = texwrap(text, body_w, fs, bold=False)
            h = max(body.height + 0.34, 0.74)
            box = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.26 if PORTRAIT else 0.38).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        return rows.arrange(DOWN, buff=0.12 if PORTRAIT else 0.14)

    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        badge = self.badge(self.BADGE)
        if not PORTRAIT:
            stem = texwrap(q["stem"], W, round(56 * k))
            rows = self.opt_rows(q, W, round(52 * k), W - 1.9, round(46 * k))
            card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3)
            stem.align_to(card, LEFT)
            card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
            self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
            self.q_hl = stem.hl
            return card
        # 9:16: the verbatim stem gets its own big screen, then the options get the whole height (readable on a phone)
        stem = texwrap(q["stem"], W, 40)
        self.q_stemcard = VGroup(badge, stem).arrange(DOWN, buff=0.45)
        stem.align_to(self.q_stemcard, LEFT)
        self.q_stemcard.move_to([L["cx"], 2.2, 0])
        head = texwrap("Which of the following states the Factor Theorem?", W, 31)
        rows = self.opt_rows(q, W, round(38 * k), W - 1.0, round(40 * k))
        card = VGroup(head, rows).arrange(DOWN, buff=0.28)
        head.align_to(card, LEFT)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        self.q_head = head
        self.q_hl = stem.hl
        return card

    # ---------------------------------------------------------------- hook: two look-alike twins
    def twins(self):
        fs = 46 if PORTRAIT else 60
        s1 = Tex(r"\sffamily $f(c) = 0 \iff (x - c)$ is a factor", font_size=fs)
        s2 = Tex(r"\sffamily $f(x) \div (x - c)$: remainder $= f(c)$", font_size=fs)
        cards = VGroup()
        for s in (s1, s2):
            box = RoundedRectangle(corner_radius=0.2, width=s.width + 0.6, height=s.height + 0.6, stroke_color=INK,
                                   stroke_width=3, fill_color=C_CARD, fill_opacity=1)
            cards.add(VGroup(box, s.move_to(box)))
        w = max(cd[0].width for cd in cards)
        for cd in cards:
            cd[0].stretch_to_fit_width(w)
        return cards

    def beat_hook(self, c):
        title = VGroup(am("የትኛው ነው", L["title"] - 6, weight=BOLD),
                       lat("Factor Theorem?", L["title"] - 8, color=C_TH, weight=BOLD))
        cards = self.twins()
        approx = MathTex(r"\approx", font_size=90, color=DIM)
        if PORTRAIT:
            title.arrange(DOWN, buff=0.15).move_to([L["cx"], 4.4, 0])
            fit(cards[0], L["max_w"]); fit(cards[1], L["max_w"])
            VGroup(cards[0], approx, cards[1]).arrange(DOWN, buff=0.3).move_to([L["cx"], 1.0, 0])
        else:
            title.arrange(RIGHT, buff=0.3).move_to([0, 3.0, 0])
            VGroup(cards[0], approx, cards[1]).arrange(DOWN, buff=0.25).move_to([-0.3, 0.05, 0])
        qs = VGroup(*[lat("?", 72 if not PORTRAIT else 60, color=C_TH, weight=BOLD) for cd in cards])
        for q_, cd in zip(qs, cards):
            if PORTRAIT:
                q_.move_to(cd.get_corner(UR) + LEFT * 0.25 + UP * 0.05)
            else:
                q_.next_to(cd, RIGHT, buff=0.3)
        self.sfx("whoosh", -8)
        self.play(FadeIn(cards[0], shift=RIGHT * 0.6 if not PORTRAIT else DOWN * 0.4),
                  FadeIn(cards[1], shift=LEFT * 0.6 if not PORTRAIT else UP * 0.4), run_time=c.t(0.18))
        self.play(FadeIn(approx, scale=0.5), run_time=c.t(0.08))
        c.until(self.at(c, "አንዱ"))
        self.sfx("pop", -10)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.15))
        c.until(self.at(c, "የትኛው"))
        self.sfx("boing", -12)
        self.play(LaggedStart(*[FadeIn(q_, scale=0.4) for q_ in qs], lag_ratio=0.4),
                  run_time=max(1 / 30, min(c.t(0.12), c.left(0.5))))
        self.play(*[Wiggle(cd, scale_value=1.05) for cd in cards], run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, cards, approx, qs)

    # ---------------------------------------------------------------- trap: D looks right (and is true!)
    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_ACC, width=5), Indicate(D[1], color=C_ACC, scale_factor=1.4),
                  run_time=c.t(0.12))
        line1 = VGroup(MathTex("(x - c)", font_size=44, color=C_ACC), check_mark(r=0.18),
                       MathTex("f(c)", font_size=44, color=C_ACC), check_mark(r=0.18)).arrange(RIGHT, buff=0.22)
        line2 = VGroup(lat("D", 34, color=C_ACCENT, weight=BOLD), am("እውነት ነው… ግን የየትኛው", 30, weight=BOLD),
                       lat("theorem?", 32, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.18)
        inner = VGroup(line1, line2).arrange(DOWN, buff=0.25)
        box = SurroundingRectangle(inner, buff=0.28, corner_radius=0.18, color=C_ACC, stroke_width=3,
                                   fill_color=BG, fill_opacity=0.96)
        bubble = VGroup(box, inner).set_z_index(12)
        bubble.next_to(D, UP, buff=0.12).align_to(D, RIGHT).shift(LEFT * 0.3)
        c.until(self.at(c, "ኤክስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.9), FadeIn(line1[0]), FadeIn(line1[1], scale=0.5), run_time=c.t(0.1))
        c.until(self.at(c, "ኤፍ ኦፍ ሲ፣"))
        self.play(FadeIn(line1[2]), FadeIn(line1[3], scale=0.5), run_time=c.t(0.08))
        c.until(self.at(c, "ግን"))
        self.sfx("boing", -12)
        self.play(FadeIn(line2, shift=UP * 0.2), run_time=c.t(0.12))
        self.play(Wiggle(line2[2], scale_value=1.3), run_time=max(1 / 30, c.left(0.7)))

    # ---------------------------------------------------------------- the graph
    def build_graph(self):
        cfg = dict(x_range=[-0.5, 3, 1], y_range=[-4, 6, 2],
                   axis_config=dict(color=DIM, include_tip=False, font_size=24),
                   x_axis_config=dict(numbers_to_include=[1, 2, 3]),
                   y_axis_config=dict(numbers_to_include=[-4, -2, 2, 4, 6]))
        if PORTRAIT:
            ax = Axes(x_length=5.6, y_length=3.3, **cfg).move_to([L["cx"] + 0.1, 3.05, 0])
            fl = MathTex("f(x) = x^3 - 2x^2 + x - 2", font_size=42, color=C_F).move_to([L["cx"], 5.0, 0])
        else:
            ax = Axes(x_length=6.2, y_length=5.0, **cfg).move_to([-3.35, 0.3, 0])
            fl = MathTex("f(x) = x^3 - 2x^2 + x - 2", font_size=44, color=C_F).move_to([-3.35, 3.3, 0])
        curve = ax.plot(F, x_range=[-0.45, 2.62, 0.01], color=C_F, stroke_width=5)
        xt = self.gx = ValueTracker(0.0)
        X = xt.get_value
        dot = always_redraw(lambda: Dot(ax.c2p(X(), F(X())), radius=0.1, color=WHITE).set_z_index(6))
        rx = readout("x =", INK, X, size=34)
        rf = readout("f(x) =", C_F, lambda: F(X()) + 0.0, size=34)
        panel = VGroup(rx, rf).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        panel.move_to(ax.c2p(0.12, 6.1), aligned_edge=UL)
        for g in panel:
            g[1].update()
        self.G = dict(ax=ax, fl=fl, curve=curve, dot=dot, panel=panel, rf=rf)

    def show_graph(self, rt):
        G = self.G
        self.play(Create(G["ax"]), FadeIn(G["fl"], shift=DOWN * 0.2), run_time=rt * 0.4)
        self.play(Create(G["curve"]), run_time=rt * 0.6)

    def root_mark(self):
        ax = self.G["ax"]
        d = Dot(ax.c2p(2, 0), radius=0.13, color=C_ROOT).set_z_index(7)
        lb = MathTex("f(2) = 0", font_size=36, color=C_ROOT).next_to(ax.c2p(2, 0), UL, buff=0.15)
        return d, lb

    def beat_graph(self, c, tiktok=False):
        self.build_graph()
        G = self.G
        self.sfx("whoosh", -10)
        self.show_graph(c.t(0.22 if not tiktok else 0.14))
        self.add(G["dot"])
        self.play(FadeIn(G["panel"]), Flash(G["dot"].get_center(), color=WHITE), run_time=c.t(0.05))
        c.until(self.at(c, "ግራፉ") if not tiktok else 0)
        self.sfx("tick", -10)
        self.play(self.gx.animate.set_value(2.0), run_time=c.t(0.25 if not tiktok else 0.12), rate_func=smooth)
        d, lb = self.root_mark()
        if not tiktok:
            c.until(self.at(c, "ኤፍ ኦፍ"))
        self.sfx("ding", -10)
        self.play(FadeIn(d, scale=0.4), FadeIn(lb, shift=UP * 0.15), Flash(d, color=C_ROOT, num_lines=14),
                  Indicate(G["rf"], color=C_ROOT), run_time=c.t(0.12 if not tiktok else 0.08))
        self.root = VGroup(d, lb)

    # ---------------------------------------------------------------- synthetic division
    def synth_center(self, k=0):
        return [L["cx"], 0.15, 0] if PORTRAIT else [3.45, 1.75, 0]

    def make_synth(self, c, ccol):
        if PORTRAIT:
            return Synth(c, COEF, self.synth_center(), col=1.05, row=0.62, fs=44, ccol=ccol)
        return Synth(c, COEF, self.synth_center(), col=1.15, row=0.75, fs=50, ccol=ccol)

    def show_synth_frame(self, S, rt):
        self.play(FadeIn(S.cl, scale=1.3), Create(S.vline), Create(S.hline),
                  LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in S.top], lag_ratio=0.2), run_time=rt)

    def run_synth(self, S, step):
        """bring down · (multiply · add) × 3, each step `step` seconds."""
        self.sfx("pop", -14)
        self.play(TransformFromCopy(S.top[0], S.bot[0]), run_time=step)
        for j in range(1, S.n):
            a = Arrow(S.bot[j - 1].get_center() + UR * 0.18, S.mid[j - 1].get_center() + DL * 0.2, buff=0.05,
                      color=S.ccol, stroke_width=4, max_tip_length_to_length_ratio=0.3)
            self.play(GrowArrow(a), TransformFromCopy(S.bot[j - 1], S.mid[j - 1]), run_time=step)
            self.sfx("tick", -16)
            self.play(TransformFromCopy(VGroup(S.top[j], S.mid[j - 1]), S.bot[j]), FadeOut(a), run_time=step)

    def beat_synth(self, c):
        S = self.S = self.make_synth(2, C_ROOT)
        cap = tex_tag(r"\sffamily divide by $x - 2$", C_ROOT, 34).next_to(S.all, UP, buff=0.3)
        self.play(FadeIn(cap, shift=DOWN * 0.2), run_time=c.t(0.08))
        self.show_synth_frame(S, c.t(0.18))
        c.until(self.at(c, "አውርድ"))
        self.run_synth(S, max(0.2, c.left(0.92) / 7))
        self.s_cap = cap

    def beat_rem0(self, c):
        S, G = self.S, self.G
        self.sfx("ding", -8)
        self.play(Create(S.box), Flash(S.bot[-1], color=C_ROOT, num_lines=14, line_length=0.3),
                  S.bot[-1].animate.scale(1.35), run_time=c.t(0.16))
        lab = VGroup(lat("remainder = 0", 30, color=C_ROOT, weight=BOLD)).next_to(S.box, DOWN, buff=0.18)
        lab.shift(LEFT * 0.4)
        self.play(FadeIn(lab, shift=UP * 0.15), run_time=c.t(0.1))
        c.until(self.at(c, "ስለዚህ"))
        res = tex_tag(r"\sffamily\bfseries $\Rightarrow\ (x - 2)$ is a factor", C_ROOT, 38)
        res.next_to(S.all, DOWN, buff=0.65 if not PORTRAIT else 0.45).set_x(S.all.get_x())
        self.sfx("pop", -10)
        self.play(FadeIn(res, scale=0.8), Indicate(self.root, color=C_ROOT, scale_factor=1.2), run_time=c.t(0.18))
        self.play(Circumscribe(res, color=C_ROOT), run_time=max(1 / 30, c.left(0.6)))
        self.r_lab, self.r_res = lab, res

    def beat_peel(self, c):
        S, G = self.S, self.G
        ax = G["ax"]
        q = MathTex("q(x) = ", "x^2", "+ 0x", "+ 1", font_size=40, color=C_QUO)
        q.next_to(S.bot, DOWN, buff=0.3).align_to(S.bot, LEFT).shift(LEFT * 0.2)
        fac = MathTex("f(x)", "=", "(x - 2)", "(x^2 + 1)", font_size=50)
        fac[0].set_color(C_F); fac[2].set_color(C_ROOT); fac[3].set_color(C_QUO)
        fac.next_to(q, DOWN, buff=0.4).set_x(S.all.get_x())
        self.play(FadeOut(self.r_lab), S.bot[:-1].animate.set_color(C_QUO), run_time=c.t(0.06))
        self.play(TransformFromCopy(S.bot[:-1], q), run_time=c.t(0.14))
        self.play(FadeOut(self.r_res, shift=DOWN * 0.2), FadeIn(fac, shift=UP * 0.2), run_time=c.t(0.12))
        line = ax.plot(lambda x: x - 2, x_range=[-0.45, 2.62], color=C_ROOT, stroke_width=6)
        par = ax.plot(lambda x: x * x + 1, x_range=[-0.45, 2.2], color=C_QUO, stroke_width=6)
        ll = MathTex("x - 2", font_size=36, color=C_ROOT).next_to(ax.c2p(2.62, 0.62), RIGHT, buff=0.12)
        pl = MathTex("x^2 + 1", font_size=36, color=C_QUO).next_to(ax.c2p(2.2, 5.84), RIGHT, buff=0.12)
        c.until(self.at(c, "ኤክስ ሲቀነስ"))
        self.sfx("whoosh", -12)
        self.play(G["curve"].animate.set_stroke(opacity=0.35), TransformFromCopy(G["curve"], line),
                  Indicate(fac[2], color=C_ROOT), FadeIn(ll), run_time=c.t(0.18))
        c.until(self.at(c, "ጊዜ"))
        self.play(TransformFromCopy(G["curve"], par), Indicate(fac[3], color=C_QUO), FadeIn(pl), run_time=c.t(0.16))
        self.play(Flash(self.root[0], color=C_ROOT, num_lines=12), run_time=max(1 / 30, c.left(0.6)))
        self.peel = VGroup(line, par, ll, pl)
        self.fac, self.qx = fac, q

    def beat_iff(self, c):
        """the converse: (x − c) a factor -> f(c) = 0: both directions."""
        S = self.S
        old = VGroup(S.all, S.box, self.s_cap, self.qx, self.fac)
        top = tex_tag(r"\sffamily\bfseries $f(c) = 0$", C_ROOT, 44)
        bot = tex_tag(r"\sffamily\bfseries $(x - c)$ is a factor", C_ROOT, 44)
        cx = self.synth_center()[0]
        if PORTRAIT:
            top.move_to([cx, 0.35, 0]); bot.move_to([cx, -1.85, 0])
        else:
            top.move_to([cx, 2.6, 0]); bot.move_to([cx, -0.55, 0])
        x1, x2 = cx - 0.9, cx + 0.9
        down = Arrow([x1, top.get_bottom()[1] - 0.05, 0], [x1, bot.get_top()[1] + 0.05, 0], buff=0, color=C_ROOT,
                     stroke_width=7, max_tip_length_to_length_ratio=0.2)
        up = Arrow([x2, bot.get_top()[1] + 0.05, 0], [x2, top.get_bottom()[1] - 0.05, 0], buff=0, color=C_ACC,
                   stroke_width=7, max_tip_length_to_length_ratio=0.2)
        dl = MathTex(r"r = 0", font_size=34, color=C_ROOT).next_to(down, LEFT, buff=0.15)
        ul = MathTex(r"f(c) = 0\cdot q(c)", font_size=32, color=C_ACC).next_to(up, RIGHT, buff=0.15)
        if PORTRAIT:
            ul = MathTex(r"0\cdot q(c)", font_size=32, color=C_ACC).next_to(up, RIGHT, buff=0.15)
        iff = tex_tag(r"\sffamily\bfseries if and only if \ $\iff$", C_ACC, 36).next_to(bot, DOWN, buff=0.3)
        self.play(FadeOut(old, shift=RIGHT * 0.3), run_time=c.t(0.08))
        self.play(FadeIn(top, shift=DOWN * 0.2), FadeIn(bot, shift=UP * 0.2), GrowArrow(down), FadeIn(dl),
                  run_time=c.t(0.14))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(up), FadeIn(ul, shift=LEFT * 0.2), run_time=c.t(0.18))
        c.until(self.at(c, "ይህ ነው"))
        self.sfx("ding", -10)
        self.play(FadeIn(iff, scale=0.8), Indicate(VGroup(down, up), color=C_ACC), run_time=c.t(0.14))
        self.play(Circumscribe(VGroup(top, bot, iff), color=C_ACC), run_time=max(1 / 30, c.left(0.6)))
        self.iff_grp = VGroup(top, bot, down, up, dl, ul, iff)

    # ---------------------------------------------------------------- contrast: c = 1 is not a root -> remainder f(1)
    def guide(self):
        ax = self.G["ax"]
        X = self.gx.get_value
        return always_redraw(lambda: DashedLine(ax.c2p(X(), 0), ax.c2p(X(), F(X())), color=C_REM, stroke_width=4,
                                                dash_length=0.08))

    def beat_contrast(self, c, tiktok=False):
        G = self.G
        S = self.S1 = self.make_synth(1, C_REM)
        out = [self.iff_grp, self.peel] if not tiktok else [self.S.all, self.S.box, self.t_res]
        cap = tex_tag(r"\sffamily divide by $x - 1$", C_REM, 34).next_to(S.all, UP, buff=0.3)
        if PORTRAIT:   # no room above the table on a phone: the subtitle says it
            cap = VGroup()
        g = self.guide()
        self.play(*[FadeOut(m) for m in out], G["curve"].animate.set_stroke(opacity=1),
                  self.gx.animate.set_value(1.0), run_time=c.t(0.12 if not tiktok else 0.1))
        self.add(g)
        self.play(FadeIn(cap, shift=DOWN * 0.2), Indicate(G["rf"], color=C_REM), run_time=c.t(0.06))
        self.show_synth_frame(S, c.t(0.1 if not tiktok else 0.06))
        if not tiktok:
            c.until(self.at(c, "ቀሪው") - 2.2)
        self.run_synth(S, 0.3 if not tiktok else 0.22)
        self.sfx("ding", -10)
        self.play(Create(S.box), S.bot[-1].animate.scale(1.3), Flash(S.bot[-1], color=C_REM, num_lines=12),
                  run_time=min(0.6, max(1 / 30, c.left(0.5))))
        self.s_cap1, self.g_line = cap, g

    def beat_contrast2(self, c, tiktok=False):
        G, S = self.G, self.S1
        ax = G["ax"]
        pt = Dot(ax.c2p(1, -2), radius=0.12, color=C_REM).set_z_index(7)
        fl = MathTex("f(1) = -2", font_size=36, color=C_REM).next_to(ax.c2p(1, -2), DOWN, buff=0.3)
        eq = MathTex(r"\text{remainder}", "=", "f(1)", "=", "-2", font_size=44 if not PORTRAIT else 38, color=C_REM)
        eq.next_to(S.all, DOWN, buff=0.45 if not PORTRAIT else 0.25).set_x(S.all.get_x())
        name = tex_tag(r"\sffamily\bfseries Remainder Theorem \ (option D)", C_REM, 36 if not PORTRAIT else 31)
        name.next_to(eq, DOWN, buff=0.3 if not PORTRAIT else 0.18).set_x(S.all.get_x())
        self.sfx("pop", -10)
        self.play(FadeIn(pt, scale=0.4), FadeIn(fl, shift=UP * 0.15), Indicate(G["rf"], color=C_REM),
                  run_time=c.t(0.12))
        self.play(TransformFromCopy(S.bot[-1], eq[4]), TransformFromCopy(fl[0][:4], eq[2]),
                  FadeIn(VGroup(eq[0], eq[1], eq[3])), run_time=c.t(0.16))
        if not tiktok:
            c.until(self.at(c, "ይህ"))
        else:
            c.until(self.at(c, "ይህ"))
        self.sfx("ding", -10)
        self.play(FadeIn(name, scale=0.8), run_time=c.t(0.1))
        self.play(Circumscribe(name, color=C_REM), run_time=max(1 / 30, c.left(0.6)))

    # ---------------------------------------------------------------- why the others fail: each turns into its name
    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        names = {3: ("Remainder Theorem", C_REM, "ዲ፣"), 1: ("Location Theorem", C_LOC, "ቢ፣"),
                 2: ("Division Algorithm", INK, "ሲ፣")}
        for i, (nm, col, mk) in names.items():
            c.until(self.at(c, mk, early=0.05))
            row = self.opts[i]
            t = Tex(r"\sffamily\bfseries " + nm, font_size=46, color=col)
            t.next_to(row[1], RIGHT, buff=0.45).set_y(row[0].get_y())
            self.sfx("pop", -12)
            self.play(row.animate.set_opacity(1), run_time=0.15)
            self.play(FadeTransform(row[2], t), Indicate(marks[i], color=C_BAD, scale_factor=1.3), run_time=0.6)
            row.remove(row[2]); row.add(t)
        c.until(self.at(c, "ፋክተር"))
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_ROOT, width=7), Indicate(A[2], color=C_ROOT, scale_factor=1.05),
                  run_time=max(1 / 30, min(1.0, c.left(0.6))))

    def tip_lines(self):
        def row(word, col, rhs):
            return VGroup(lat(word, 44, color=col, weight=BOLD), MathTex(r"\rightarrow", font_size=50, color=DIM),
                          *rhs).arrange(RIGHT, buff=0.25)
        r1 = row("Remainder", C_REM, [MathTex("f(c)", font_size=52, color=C_REM),
                                       am("= ዋጋው" if PORTRAIT else "= ዋጋው (ቀሪው)", 40)])
        r2 = row("Factor", C_ROOT, [MathTex("f(c) = 0", font_size=52, color=C_ROOT)])
        r2[0].align_to(r1[0], RIGHT)
        return [r1, r2]

    def beat_tip(self, c):
        g = self.card("አስታውሱ", self.tip_lines())
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.14))
        for b, mk in zip(content[1:], ("ሪማይንደር", "ፋክተር")):
            c.until(self.at(c, mk))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=min(0.6, c.left(0.4)))
        self.play(Indicate(content[2][2], color=C_ROOT, scale_factor=1.2), run_time=max(1 / 30, c.left(0.5)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=())
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "ፋክተር"))
            self.play(Indicate(self.q_hl, color=C_TH, scale_factor=1.25), run_time=c.left(0.7))
        for cid, idx, mk in (("optAB", (0, 1), "ቢ፣"), ("optCD", (2, 3), "ዲ፣")):
            with self.cue(cid) as c:
                for n, i in enumerate(idx):
                    if n:
                        c.until(self.at(c, mk))
                    row = self.opts[i]
                    self.sfx("pop", -14)
                    self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.4)
                    for j in range(i):
                        self.opts[j][0].set_stroke(DIM, width=2.5)
                self.wait(max(0, c.left(0.2)))
        self.opts[3][0].set_stroke(DIM, width=2.5)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("graph") as c:
            self.clear(c.t(0.06))
            self.beat_graph(c)
        with self.cue("synth") as c:
            self.beat_synth(c)
        with self.cue("rem0") as c:
            self.beat_rem0(c)
        with self.cue("peel") as c:
            self.beat_peel(c)
        with self.cue("iff") as c:
            self.beat_iff(c)
        with self.cue("contrast") as c:
            self.play(FadeOut(VGroup(*self.root)), run_time=0.2)
            self.beat_contrast(c)
        with self.cue("contrast2") as c:
            self.beat_contrast2(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["f(c) = 0  ⇔  (x − c) factor ነው",
                                "remainder = f(c)  · Remainder",
                                "f(a)f(b) < 0  →  root አለ · Location"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3 · Cartesian product")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def beat_countdown(self, c):
        """kit countdown, but the ring sits in the caption band (tt_pause has no subtitle), clear of the card."""
        ring = Circle(radius=0.6, color=C_ACCENT, stroke_width=8, fill_color=BG, fill_opacity=0.9)
        ring.move_to(L["cx"] * RIGHT + DOWN * 2.95).set_z_index(20)
        icon = MathTex(r"\|", font_size=56, color=C_ACCENT).move_to(ring).set_z_index(21)
        self.play(GrowFromCenter(ring), FadeIn(icon), run_time=0.3)
        k = len(c.onsets)
        starts = [c.onsets[k - 3 + i] if k >= 3 else c.dur * (0.2 + 0.25 * i) for i in range(3)]
        prev = icon
        for n, st in zip(("3", "2", "1"), starts):
            c.until(st)
            num = lat(n, 60, weight=BOLD).move_to(ring).set_z_index(21)
            self.sfx("tick", -6)
            self.play(FadeOut(prev, scale=1.4), FadeIn(num, scale=0.6), run_time=0.22)
            prev = num
        self.play(FadeOut(VGroup(ring, prev)), run_time=c.left(0.6))

    def beat_tt_synth(self, c):
        self.beat_graph(c, tiktok=True)
        S = self.S = self.make_synth(2, C_ROOT)
        c.until(self.at(c, "በኤክስ"))
        self.show_synth_frame(S, 0.4)
        self.run_synth(S, 0.24)
        self.sfx("ding", -8)
        res = tex_tag(r"\sffamily\bfseries remainder $= 0 \Rightarrow (x - 2)$ factor", C_ROOT, 34)
        res.next_to(S.all, DOWN, buff=0.3).set_x(L["cx"])
        self.play(Create(S.box), Flash(S.bot[-1], color=C_ROOT, num_lines=12), S.bot[-1].animate.scale(1.3),
                  run_time=0.45)
        c.until(self.at(c, "ስለዚህ"))
        self.play(FadeIn(res, scale=0.8), Indicate(self.root, color=C_ROOT), run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.t_res = res

    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=())
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), Write(self.q_stem), run_time=c.t(0.22))
            self.play(Indicate(self.q_hl, color=C_TH, scale_factor=1.2), run_time=c.t(0.08))
            self.play(FadeOut(self.q_stemcard, shift=UP * 0.4), run_time=c.t(0.05))
            self.play(FadeIn(self.q_head, shift=UP * 0.3), run_time=c.t(0.04))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in self.opts], lag_ratio=0.3), run_time=c.t(0.2))
            self.wait(max(0, c.left(0.1)))
        with self.cue("tt_pause", subtitle=False) as c:
            self.beat_countdown(c)
        with self.cue("tt_synth") as c:
            self.clear(0.3)
            self.beat_tt_synth(c)
        with self.cue("tt_rem") as c:
            self.play(FadeOut(self.root), run_time=0.2)
            self.beat_contrast(c, tiktok=True)
            self.beat_contrast2(c, tiktok=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 3", 60, weight=BOLD, color=C_ACCENT)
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
