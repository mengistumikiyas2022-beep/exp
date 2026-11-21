"""2017 E.C. Maths (Social) · Question 4 — cofactor of the entry π in
    [[2, -3, 1], [0, -1, π], [3, 1, 4]]  ->  C23 = (-1)^(2+3) · det[[2, -3], [3, 1]] = -(2 + 9) = -11  (answer B).

What the animation shows:
    * hook: the 3×3 matrix as a grid of tiles, π glows; "cofactor = −11" keeps gaining and losing a π with a "?".
    * trap: option C (−11π) "keeps the π" — red outline + chip.
    * grid: π lights up, its row 2 / column 3 labels appear.
    * cross: two red laser bars slide in (row from the left, column from the top); the crossed tiles fade.
    * minor: the 4 surviving tiles fly together into a blue 2×2 block with determinant bars: M23.
    * det: purple main-diagonal arrow 2·1 = 2, orange anti-diagonal arrow (−3)·3 = −9, live readout of the minor.
    * minus: the "−(−9)" turns into "+9" and the readout counts 2 → 11.
    * sign: a + − + chessboard (green +, pink −) fades in over the 3×3 tiles; π's square shows "−"; that "−" flies
      into C23 = (−1)^(2+3)·11 = −11 (green box).
    * term: π × (−11) = −11π in red: the entry's share of the determinant (row-2 expansion: 0·C21 + (−1)·C22 + π·C23).
    * slip: 2 − 9 = −7 (lost double negative) branches into 7 (sign applied = A) and π × (−7) = −7π (D).
Colour code: π -> yellow · deleted row/column -> red lasers · minor -> blue · signs -> green + / pink − ·
cofactor -> green box · the entry-times-cofactor term -> red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

ENT = [["2", "-3", "1"], ["0", "-1", r"\pi"], ["3", "1", "4"]]
PI_RC = (1, 2)                     # row 2, column 3 (0-based)
KEEP = [(0, 0), (0, 1), (2, 0), (2, 1)]
C_PI = C_ACC                       # π -> yellow
C_MIN = "#38BDF8"                  # minor -> blue
C_D1 = C_ACCENT                    # main diagonal product -> purple
C_D2 = "#FB923C"                   # anti-diagonal product -> orange
C_PLUS = "#4ADE80"                 # + squares
C_MINUS = "#F472B6"                # − squares
C_COF = C_GOOD                     # cofactor result -> green
C_TERM = C_BAD                     # π × cofactor -> red

_vs.SUB_COLOURS += [(r"\bminor\b|M₂₃", C_MIN), (r"\bcofactor\b|C₂₃", C_COF), (r"π", C_PI)]

VERDICT = {"A": False, "B": True, "C": False, "D": False}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------ layout
if PORTRAIT:
    G = dict(gc=(L["cx"], 2.8), s=0.82, p=0.94, ts=38, mc=(L["cx"], -0.05), fy=-1.5, fs=40, uy=-2.0, us=28,
             pop=(1.95, -0.1), chip=(L["cx"], 0.45), l1=(L["cx"], -0.45), l2=(L["cx"], -1.35), cs=42,
             head=(L["cx"], 4.55), head_size=38)
else:
    G = dict(gc=(-3.75, -0.05), s=1.08, p=1.24, ts=46, mc=(2.5, 0.75), fy=-1.2, fs=44, uy=-1.85, us=30,
             pop=(5.2, 0.75), chip=(2.1, 1.65), l1=(2.1, 0.45), l2=(2.1, -0.75), cs=46,
             head=(0.0, 3.15), head_size=44)


def gpos(i, j, center=None, p=None):
    cx, cy = center or G["gc"]
    p = p or G["p"]
    return np.array([cx + (j - 1) * p, cy - (i - 1) * p, 0.0])


def tile(tex, s=None, ts=None, color=INK):
    s = s or G["s"]
    box = RoundedRectangle(corner_radius=0.12, width=s, height=s, stroke_color=DIM, stroke_width=2.5,
                           fill_color=C_CARD, fill_opacity=1)
    t = mtx(tex, color, ts or G["ts"]).move_to(box)
    return VGroup(box, t)


def parens(h, w):
    """matrix parentheses around a block of height h and width w (centered at the origin)."""
    top, bot = UP * h / 2, DOWN * h / 2
    l = ArcBetweenPoints(LEFT * w / 2 + top, LEFT * w / 2 + bot, angle=PI / 3.2, color=INK, stroke_width=4)
    r = ArcBetweenPoints(RIGHT * w / 2 + top, RIGHT * w / 2 + bot, angle=-PI / 3.2, color=INK, stroke_width=4)
    return VGroup(l, r)


def laser(length, vertical=False):
    core = Rectangle(width=length, height=0.12, stroke_width=0, fill_color=C_BAD, fill_opacity=0.95)
    glow = Rectangle(width=length + 0.1, height=0.34, stroke_width=0, fill_color=C_BAD, fill_opacity=0.22)
    g = VGroup(glow, core).set_z_index(9)
    return g.rotate(PI / 2) if vertical else g


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q4"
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

    def make_grid(self):
        self.tiles = [[tile(ENT[i][j], color=C_PI if (i, j) == PI_RC else INK).move_to(gpos(i, j))
                       for j in range(3)] for i in range(3)]
        side = 2 * G["p"] + G["s"]
        par = parens(side + 0.25, side + 0.35).move_to(gpos(1, 1))
        self.par = par
        self.grid = VGroup(*[t for row in self.tiles for t in row], par)
        return self.grid

    def show_grid(self, rt):
        self.make_grid()
        flat = [self.tiles[i][j] for i in range(3) for j in range(3)]
        self.play(Create(self.par), LaggedStart(*[FadeIn(t, scale=0.6) for t in flat], lag_ratio=0.12),
                  run_time=rt)

    def light_pi(self, rt=0.6):
        t = self.tiles[1][2]
        self.sfx("ding", -12)
        self.play(t[0].animate.set_stroke(C_PI, width=6).set_fill("#2A2610", opacity=1),
                  Flash(t, color=C_PI, line_length=0.25, flash_radius=G["s"] * 0.75), run_time=rt)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        self.show_grid(max(1.0, c.t(0.2)))
        self.light_pi(0.5)
        if PORTRAIT:
            pos = [L["cx"], -0.6, 0]
        else:
            pos = [2.6, -0.05, 0]
        lab = lat("cofactor", 40 if not PORTRAIT else 34, color=C_COF, weight=BOLD)
        eq = mtx("= -11", INK, 72)
        pi = mtx(r"\pi", C_PI, 72)
        q = lat("?", 96, color=C_BAD, weight=BOLD)
        row = VGroup(eq, pi, q).arrange(RIGHT, buff=0.18)
        g = VGroup(lab, row).arrange(DOWN, buff=0.3).move_to(pos)
        c.until(self.at(c, "የፓይ ኮፋክተር"))
        self.play(FadeIn(lab, shift=UP * 0.2), FadeIn(eq), FadeIn(q, scale=0.4), run_time=0.45)
        on = False
        while c.left() > 1.0:
            src = self.tiles[1][2][1].copy()
            self.sfx("whoosh", -16)
            if not on:
                self.play(Transform(src, pi), Wiggle(q, scale_value=1.2), run_time=0.55)
                self.remove(src)
                self.add(pi)
            else:
                self.play(FadeOut(pi, shift=UP * 0.4), Wiggle(q, scale_value=1.2), run_time=0.45)
                self.remove(src)
            on = not on
            self.wait(0.2)
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(self.grid, g, pi) if on else VGroup(self.grid, lab, eq, q)

    # ------------------------------------------------------------------ question card
    def color_stem(self):
        """the kit squeezes the verbatim stem (with its tall pmatrix) onto one small line and sets 1-character
        options tiny: split the stem at the sentence break (same words) and grow the option maths."""
        size = L["body"] * 1.25
        stem = Q["stem"]
        cut = stem.index("$.") + 2
        l1 = tex_line(stem[:cut], size)
        l2 = tex_line(stem[cut:].strip(), size, hl=("cofactor",), hl_color=C_COF)
        new = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit(new, L["max_w"])
        for row in self.opts:
            b = row[2]
            b.scale(1.9, about_edge=LEFT).set_y(row[0].get_y())
        self.q_stem, self.q_hl = new, VGroup(*l2.hl)
        card = VGroup(self.q_badge, new, self.opts).arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        avail = L["top"] - L["sub_top"]
        if card.height > avail:
            card.scale(avail / card.height)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.qcard = card

    def reset_card(self):
        for row in self.opts:
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.25), run_time=0.35)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        cc = self.opts[2]
        others = [self.opts[k] for k in (0, 1, 3)]
        self.play(*[o.animate.set_opacity(0.4) for o in others], cc[0].animate.set_stroke(C_BAD, width=4),
                  run_time=min(0.5, c.t(0.08)))
        chip = self.row_chip(2, [mtx(r"\pi \;\rightarrow\; \pi\,?", C_PI, 36),
                                 am("π ይቆያል?", 24, color=C_BAD, weight=BOLD)])
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(cc[2], color=C_BAD, scale_factor=1.25), run_time=0.7)
        c.until(self.at(c, "ፓይ በጥያቄው"))
        self.play(Indicate(self.q_stem, color=C_PI, scale_factor=1.03), run_time=0.8)
        c.until(self.at(c, "መልሱም"))
        self.play(Wiggle(cc, scale_value=1.04), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.trap_chip = chip

    # ------------------------------------------------------------------ grid / lasers / minor
    def beat_grid(self, c):
        self.header(am("9 ሳጥኖች · π የት ነው?", G["head_size"], weight=BOLD), rt=0.35)
        self.show_grid(max(1.0, min(2.0, self.at(c, "ፓይ") - c.elapsed - 0.1)))
        c.until(self.at(c, "ፓይ"))
        self.light_pi(0.5)
        # row / column labels
        rl = lat("row 2", 26, color=C_BAD, weight=BOLD)
        cl = lat("column 3", 26, color=C_BAD, weight=BOLD)
        rl.next_to(self.par, RIGHT, buff=0.12).set_y(gpos(1, 0)[1])
        cl.next_to(gpos(2, 2), DOWN, buff=G["s"] / 2 + 0.2)
        c.until(self.at(c, "በሁለተኛው"))
        self.play(FadeIn(rl, shift=RIGHT * 0.2),
                  *[Indicate(self.tiles[1][j], color=C_BAD, scale_factor=1.06) for j in range(3)], run_time=0.6)
        c.until(self.at(c, "በሶስተኛው"))
        self.play(FadeIn(cl, shift=UP * 0.2),
                  *[Indicate(self.tiles[i][2], color=C_BAD, scale_factor=1.06) for i in range(3)],
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.rc_labels = VGroup(rl, cl)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_lasers(self, c, t_row=0.0, t_col=None, rt=0.6):
        span = 3 * G["p"] + 0.3
        lr = laser(span).move_to(gpos(1, 1))
        lc = laser(span, vertical=True).move_to(gpos(1, 2))
        c.until(t_row)
        self.sfx("whoosh", -10)
        self.play(FadeIn(lr, shift=RIGHT * 2.5), run_time=rt)
        self.play(*[self.tiles[1][j].animate.set_opacity(0.25) for j in range(2)],
                  self.tiles[1][2].animate.set_opacity(0.55), run_time=0.3)
        if t_col is not None:
            c.until(t_col)
        self.sfx("whoosh", -10)
        self.play(FadeIn(lc, shift=DOWN * 2.5), run_time=rt)
        self.play(*[self.tiles[i][2].animate.set_opacity(0.25) for i in (0, 2)], run_time=0.3)
        self.lasers = VGroup(lr, lc)
        if getattr(self, "rc_labels", None) is not None:
            self.drop(self.rc_labels, rt=0.25)
            self.rc_labels = None

    def beat_minor(self, c, t_slide=0.0, t_name=None, rt=1.0):
        c.until(t_slide)
        self.copies = {}
        anims = []
        for (i, j) in KEEP:
            src = self.tiles[i][j]
            cp = src.copy().set_z_index(5)
            ii, jj = (0 if i == 0 else 1), j
            tgt = cp.copy()
            tgt[0].set_stroke(C_MIN, width=4)
            tgt.move_to(gpos(ii + 0.5, jj + 0.5, center=G["mc"]))
            self.copies[(ii, jj)] = cp
            anims.append(Transform(cp, tgt, path_arc=-PI / 5))
            self.add(cp)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.15), run_time=rt)
        blk = VGroup(*self.copies.values())
        bars = VGroup(*[Line(blk.get_corner(UP + d) + UP * 0.1 + d * 0.15, blk.get_corner(DOWN + d) + DOWN * 0.1 + d * 0.15,
                             color=C_MIN, stroke_width=5) for d in (LEFT, RIGHT)])
        name = mtx("M_{23} =", C_MIN, G["fs"] + 4).next_to(bars, LEFT, buff=0.25)
        if t_name is not None:
            c.until(t_name)
        self.sfx("pop", -10)
        self.play(Create(bars), FadeIn(name, shift=RIGHT * 0.2), run_time=0.45)
        self.minor = VGroup(blk, bars, name)

    # ------------------------------------------------------------------ determinant of the minor
    def build_formula(self):
        f = MathTex("M_{23}", "=", r"2\cdot 1", "-", r"(-3)\cdot 3", "=", font_size=G["fs"], color=INK)
        f[0].set_color(C_MIN)
        f[2].set_color(C_D1)
        f[4].set_color(C_D2)
        self.T = ValueTracker(0)
        ro = self.readout("", self.T, "", decimals=0, color=C_MIN, size=G["fs"] + 4)
        g = VGroup(f, ro).arrange(RIGHT, buff=0.2).move_to([G["mc"][0], G["fy"], 0])
        if PORTRAIT:
            g.set_x(L["cx"])
        fit(g, L["max_w"] - 0.2)
        self.f, self.ro = f, ro
        return g

    def diag_arrow(self, a, b, color):
        pa, pb = self.copies[a].get_center(), self.copies[b].get_center()
        d = (pb - pa) / np.linalg.norm(pb - pa)
        return Arrow(pa - d * 0.55, pb + d * 0.55, buff=0, color=color, stroke_width=7,
                     max_tip_length_to_length_ratio=0.12).set_z_index(8)

    def beat_det(self, c, t1, t2, short=False):
        g = self.build_formula()
        self.play(FadeIn(VGroup(g[0][0], g[0][1]), shift=UP * 0.2), run_time=0.35)
        a1 = self.diag_arrow((0, 0), (1, 1), C_D1)
        a2 = self.diag_arrow((0, 1), (1, 0), C_D2)
        u1 = mtx("2", C_D1, G["us"]).next_to(self.f[2], DOWN, buff=0.12)
        u2 = mtx("-9", C_D2, G["us"]).next_to(self.f[4], DOWN, buff=0.12)
        c.until(t1)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a1), self.copies[(0, 0)][0].animate.set_stroke(C_D1, width=5),
                  self.copies[(1, 1)][0].animate.set_stroke(C_D1, width=5), run_time=0.45 if not short else 0.3)
        self.add(self.ro.set_opacity(0))
        self.play(Write(self.f[2]), FadeIn(u1, shift=UP * 0.1), self.T.animate.set_value(2), self.ro.animate.set_opacity(1),
                  run_time=0.5 if not short else 0.35)
        c.until(t2)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a2), self.copies[(0, 1)][0].animate.set_stroke(C_D2, width=5),
                  self.copies[(1, 0)][0].animate.set_stroke(C_D2, width=5), run_time=0.45 if not short else 0.3)
        self.play(Write(self.f[3]), Write(self.f[4]), FadeIn(u2, shift=UP * 0.1), Write(self.f[5]),
                  run_time=0.6 if not short else 0.4)
        self.arrows = VGroup(a1, a2)
        self.unders = VGroup(u1, u2)

    def beat_minus(self, c, t_flip, t_res, short=False):
        u2 = self.unders[1]
        pop = mtx(r"-(-9) = +9", C_D2, G["us"] + 6).move_to([*G["pop"], 0])
        lim = 2.85 if PORTRAIT else 6.7
        if pop.get_right()[0] > lim:
            pop.shift(LEFT * (pop.get_right()[0] - lim))
        c.until(t_flip)
        self.play(Indicate(self.f[3], color=C_BAD, scale_factor=1.6), Indicate(u2, color=C_BAD, scale_factor=1.3),
                  run_time=0.5 if not short else 0.35)
        plus = mtx("+9", C_D2, G["us"]).move_to(u2)
        self.sfx("pop", -8)
        if not short:
            self.play(FadeIn(pop, shift=LEFT * 0.2), run_time=0.4)
        self.play(ReplacementTransform(u2, plus), Flash(plus, color=C_D2, line_length=0.2, flash_radius=0.35),
                  run_time=0.4)
        self.unders = VGroup(self.unders[0], plus)
        c.until(t_res)
        self.sfx("tick", -12)
        self.play(self.T.animate.set_value(11), run_time=0.7 if not short else 0.45, rate_func=linear)
        box2 = SurroundingRectangle(self.ro, color=C_MIN, buff=0.1, corner_radius=0.1, stroke_width=5)
        self.sfx("ding", -10)
        self.play(Create(box2), Flash(self.ro, color=C_MIN, line_length=0.25), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.pop = pop if not short else VGroup()
        self.mbox = box2

    # ------------------------------------------------------------------ sign chessboard and the cofactor
    def to_chip(self, rt=0.6):
        """minor work collapses into a compact 'M23 = 11' chip; the 3×3 grid comes back to full strength."""
        chip = VGroup(mtx("M_{23}", C_MIN, G["cs"]), mtx("= 11", C_MIN, G["cs"])).arrange(RIGHT, buff=0.15)
        chip.move_to([*G["chip"], 0])
        old = [m for m in (self.minor, self.arrows, self.unders, getattr(self, "pop", None), self.mbox,
                           getattr(self, "rc_labels", None)) if m is not None]
        work = VGroup(self.f, self.ro)
        self.ro.clear_updaters()
        self.play(*[FadeOut(m) for m in old], ReplacementTransform(work, chip), FadeOut(self.lasers),
                  *[t.animate.set_opacity(1) for row in self.tiles for t in row], run_time=rt)
        self.remove(*old, self.lasers)
        self.mchip = chip

    def beat_signs(self, c, rt=1.6):
        self.signs = VGroup()
        tints = VGroup()
        anims = []
        for i in range(3):
            for j in range(3):
                plus = (i + j) % 2 == 0
                col = C_PLUS if plus else C_MINUS
                t = self.tiles[i][j]
                tint = t[0].copy().set_fill(col, opacity=0.22).set_stroke(col, width=3).set_z_index(2)
                sg = mtx("+" if plus else "-", col, G["ts"] + 26).move_to(t).set_z_index(4)
                tints.add(tint)
                self.signs.add(sg)
                anims.append(AnimationGroup(FadeIn(tint), FadeIn(sg, scale=1.6), t[1].animate.set_opacity(0.22)))
        order = sorted(range(9), key=lambda k: (k // 3 + k % 3, k))
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[anims[k] for k in order], lag_ratio=0.18), run_time=rt)
        self.tints = tints

    def beat_cofactor(self, c, t_minus, t_res, short=False):
        pi_sign = self.signs[5]
        l1 = mtx(r"C_{23} = (-1)^{2+3}\cdot M_{23}", INK, G["cs"])
        l1[0][0:3].set_color(C_COF)
        l1[0][-3:].set_color(C_MIN)
        l2 = MathTex("=", r"(-1)", r"\cdot 11", "=", "-11", font_size=G["cs"] + 6, color=INK)
        l2[1].set_color(C_MINUS)
        l2[2].set_color(C_MIN)
        l2[4].set_color(C_COF)
        l1.move_to([*G["l1"], 0])
        l2.move_to([*G["l2"], 0])
        c.until(t_minus)
        self.sfx("pop", -8)
        self.play(Indicate(pi_sign, color=C_MINUS, scale_factor=1.6),
                  self.tiles[1][2][0].animate.set_stroke(C_MINUS, width=7),
                  self.tiles[1][2][1].animate.set_opacity(1), run_time=0.6)
        self.play(Write(l1), run_time=0.7 if not short else 0.4)
        fly = pi_sign.copy()
        self.play(Write(l2[0]), Transform(fly, l2[1]), run_time=0.55)
        self.remove(fly)
        self.add(l2[1])
        self.play(Write(l2[2]), run_time=0.35)
        c.until(t_res)
        box = SurroundingRectangle(l2[4], color=C_COF, buff=0.14, corner_radius=0.12, stroke_width=5)
        self.sfx("ding", -8)
        self.play(Write(l2[3]), Write(l2[4]), run_time=0.45)
        self.play(Create(box), Flash(l2[4], color=C_COF, line_length=0.3), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.cof = VGroup(l1, l2, box)

    # ------------------------------------------------------------------ the trap: π × cofactor is a term of det
    def beat_term(self, c, t_mul, short=False):
        res = VGroup(mtx("C_{23} =", C_COF, G["cs"]), mtx("-11", C_COF, G["cs"] + 6)).arrange(RIGHT, buff=0.15)
        res.move_to([*G["chip"], 0])
        rbox = SurroundingRectangle(res, color=C_COF, buff=0.14, corner_radius=0.12, stroke_width=4)
        tag = VGroup(check_mark(r=0.2), lat("cofactor", 24, color=C_COF, weight=BOLD)).arrange(RIGHT, buff=0.12)
        tag.next_to(rbox, RIGHT, buff=0.2)
        if PORTRAIT:
            tag.next_to(rbox, DOWN, buff=0.12)
        gone = [FadeOut(self.mchip)] + ([FadeOut(self.cof[0])] if len(self.cof[0]) else [])
        self.play(*gone, ReplacementTransform(VGroup(self.cof[1], self.cof[2]), VGroup(res, rbox)),
                  FadeIn(tag), run_time=0.5)
        self.remove(self.mchip, self.cof[0])
        tl = MathTex(r"\pi", r"\times", "(-11)", "=", r"-11\pi", font_size=G["cs"] + 6, color=INK)
        tl[0].set_color(C_PI)
        tl[2].set_color(C_COF)
        tl[4].set_color(C_TERM)
        tl.move_to([*G["l2"], 0] if PORTRAIT else [G["l1"][0], G["l1"][1] - 0.6, 0])
        c.until(t_mul)
        fly = self.tiles[1][2][1].copy()
        self.sfx("whoosh", -12)
        self.play(Transform(fly, tl[0]), run_time=0.55)
        self.remove(fly)
        self.add(tl[0])
        self.play(Write(tl[1]), TransformFromCopy(res[1], tl[2]), run_time=0.5)
        self.sfx("pop", -8)
        self.play(Write(tl[3]), Write(tl[4]), run_time=0.5)
        lab = VGroup(x_mark(r=0.2), lat("C", 30, color=C_TERM, weight=BOLD),
                     am("= term እንጂ cofactor አይደለም", 24 if PORTRAIT else 26, color=C_TERM, weight=BOLD)
                     ).arrange(RIGHT, buff=0.15)
        lab.next_to(tl, DOWN, buff=0.3)
        fit(lab, L["max_w"] - 0.3)
        self.play(FadeIn(lab, scale=1.2), Wiggle(tl[4]), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.term = VGroup(res, rbox, tag, tl, lab)

    def beat_expand(self, c):
        """row-2 expansion: each entry of row 2 times its cofactor; π's piece is π·C23 = −11π."""
        self.clear(0.35)
        self.header(am("det = row 2 entry × cofactor ድምር", G["head_size"], weight=BOLD), rt=0.35)
        if PORTRAIT:
            xs, ty, ey, s, fs = [L["cx"] - 2.15, L["cx"], L["cx"] + 2.15], 3.3, 1.75, 0.85, 32
        else:
            xs, ty, ey, s, fs = [-3.8, 0.0, 3.8], 1.75, 0.15, 1.1, 50
        cols = [INK, INK, C_PI]
        tl = VGroup(*[tile(e, s=s, ts=fs + 6, color=col).move_to([x, ty, 0]) for e, x, col in zip(ENT[1], xs, cols)])
        tl[2][0].set_stroke(C_PI, width=5).set_fill("#2A2610", opacity=1)
        terms = VGroup(mtx(r"0\cdot C_{21}", INK, fs), mtx(r"(-1)\cdot C_{22}", INK, fs), mtx(r"\pi\cdot C_{23}", C_TERM, fs))
        for t, x in zip(terms, xs):
            t.move_to([x, ey, 0])
        pl = VGroup(*[mtx("+", DIM, fs + 6).move_to([(xs[k] + xs[k + 1]) / 2, ey, 0]) for k in range(2)])
        arr = VGroup(*[Arrow(t.get_bottom(), m.get_top(), buff=0.12, color=DIM, stroke_width=4,
                             max_tip_length_to_length_ratio=0.2) for t, m in zip(tl, terms)])
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in tl], lag_ratio=0.2), run_time=0.7)
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(m, shift=DOWN * 0.15)) for a, m in zip(arr, terms)],
                              lag_ratio=0.3), FadeIn(pl), run_time=1.2)
        br = Brace(terms[2], DOWN, buff=0.12, color=C_TERM)
        val = mtx(r"= \pi\cdot(-11) = -11\pi", C_TERM, fs).next_to(br, DOWN, buff=0.1)
        if val.get_right()[0] > (2.9 if PORTRAIT else 6.6):
            val.shift(LEFT * (val.get_right()[0] - (2.9 if PORTRAIT else 6.6)))
        lab = am("π የሚያበረክተው ድርሻ (term)", 26 if PORTRAIT else 30, color=C_TERM, weight=BOLD).next_to(val, DOWN, buff=0.22)
        if lab.get_right()[0] > (2.9 if PORTRAIT else 6.6):
            lab.shift(LEFT * (lab.get_right()[0] - (2.9 if PORTRAIT else 6.6)))
        c.until(self.at(c, "ፓይ ለዲተርሚናንቱ"))
        self.sfx("pop", -10)
        self.play(GrowFromCenter(br), Write(val), run_time=0.7)
        self.play(FadeIn(lab, shift=UP * 0.15), run_time=0.4)
        # the cofactor itself: just the C23 part, boxed green
        cpart = terms[2][0][2:]
        cbox = SurroundingRectangle(cpart, color=C_COF, buff=0.08, corner_radius=0.08, stroke_width=4)
        clab = VGroup(lat("cofactor", 26, color=C_COF, weight=BOLD), mtx("= -11", C_COF, fs)).arrange(RIGHT, buff=0.12)
        clab.next_to(lab, DOWN, buff=0.3)
        if clab.get_right()[0] > (2.9 if PORTRAIT else 6.6):
            clab.shift(LEFT * (clab.get_right()[0] - (2.9 if PORTRAIT else 6.6)))
        clink = DashedLine(cbox.get_bottom(), clab.get_top(), color=C_COF, stroke_width=3, dash_length=0.08)
        c.until(self.at(c, "ኮፋክተሩ ግን"))
        self.sfx("ding", -12)
        self.play(Create(cbox), Create(clink), FadeIn(clab, shift=DOWN * 0.15), run_time=max(0.3, min(0.7, c.left(0.6))))

    def beat_slip(self, c):
        self.clear(0.35)
        self.header(am("A እና D ከየት መጡ?", G["head_size"], weight=BOLD, color=C_BAD), rt=0.35)
        fs = 42 if PORTRAIT else 62
        top = MathTex(r"2\cdot 1", "-", r"(-3)\cdot 3", font_size=fs, color=INK)
        top[0].set_color(C_D1)
        top[2].set_color(C_D2)
        wrong = MathTex("2", "-", "9", "=", "-7", font_size=fs, color=C_BAD)
        right = MathTex("2", "+", "9", "=", "11", font_size=fs - 6, color=C_MIN)
        if PORTRAIT:
            top.move_to([L["cx"], 3.6, 0])
            wrong.move_to([L["cx"] - 1.0, 2.45, 0])
            right.move_to([L["cx"] + 1.75, 2.45, 0]).scale(0.85)
        else:
            top.move_to([0, 2.05, 0])
            wrong.move_to([-2.4, 0.95, 0])
            right.move_to([2.6, 0.95, 0])
        self.play(Write(top), run_time=0.6)
        c.until(self.at(c, "ሁለት ሲቀነስ"))
        self.sfx("pop", -10)
        self.play(TransformFromCopy(top, wrong), run_time=0.6)
        strike = Cross(wrong[1], stroke_color=C_BAD, stroke_width=5, scale_factor=1.6)
        note = mtx(r"-(-9) \neq -9", C_BAD, 30 if PORTRAIT else 34).next_to(wrong, DOWN, buff=0.18)
        ok = VGroup(right, check_mark(r=0.18).next_to(right, RIGHT, buff=0.12))
        self.play(Create(strike), FadeIn(note), FadeIn(ok, shift=LEFT * 0.2), run_time=0.5)
        # the two branches from −7
        fsb = fs - 6
        bA = VGroup(mtx(r"-(-7) = 7", C_BAD, fsb), lat("A", fsb, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.3)
        bD = VGroup(mtx(r"\pi\times(-7) = -7\pi", C_BAD, fsb), lat("D", fsb, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            bA.move_to([L["cx"], 0.75, 0])
            bD.move_to([L["cx"], -0.6, 0])
        else:
            bA.move_to([-4.0, -1.1, 0])
            bD.move_to([1.6, -1.1, 0])
        fit(bD, L["max_w"] - 0.3)
        aA = Arrow(note.get_bottom(), bA.get_top(), buff=0.12, color=C_BAD, stroke_width=4)
        aD = Arrow(note.get_bottom(), bD.get_top(), buff=0.12, color=C_BAD, stroke_width=4)
        if PORTRAIT:
            aD = Arrow(bA.get_bottom(), bD.get_top(), buff=0.12, color=C_BAD, stroke_width=4)
        lA = am("ምልክት", 22, color=DIM).next_to(aA, LEFT if not PORTRAIT else RIGHT, buff=0.08)
        lD = am("× π", 22, color=DIM).next_to(aD, RIGHT, buff=0.08)
        rest = c.left(0.85)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(aA), FadeIn(lA), FadeIn(bA, shift=DOWN * 0.2), run_time=min(0.7, rest / 2))
        self.play(GrowArrow(aD), FadeIn(lD), FadeIn(bD, shift=DOWN * 0.2), run_time=min(0.7, rest / 2))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c):
        steps = VGroup(am("ሰርዙ", 34, color=C_BAD, weight=BOLD), mtx(r"\rightarrow", DIM, 40),
                       lat("det", 34, color=C_MIN, weight=BOLD), mtx(r"\rightarrow", DIM, 40),
                       am("± ምልክት", 34, color=C_MINUS, weight=BOLD)).arrange(RIGHT, buff=0.22)
        l1 = VGroup(lat("cofactor", 32, color=C_COF, weight=BOLD), am("የራሱን entry አይይዝም", 32, color=INK)
                    ).arrange(RIGHT, buff=0.18)
        self.beat_card(c, "የፈተና ምክር", [l1, steps])


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"C": [mtx(r"\pi\times(-11)", INK, s + 8), am("— term", s, color=INK)],
            "A": [mtx(r"2-9=-7", INK, s + 8), am("— ምልክት ስህተት", s, color=INK)],
            "D": [mtx(r"\pi\times(-7)", INK, s + 8), am("— ሁለቱም ስህተቶች", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("cofactor",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_COF, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("grid") as c:
            self.clear(c.t(0.05))
            self.beat_grid(c)
        with self.cue("cross") as c:
            self.header(am("π-ን ረድፍና አምድ ሰርዙ", G["head_size"], weight=BOLD), rt=0.35)
            self.beat_lasers(c, self.at(c, "ረድፍ"), self.at(c, "አምድ"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("minor") as c:
            self.header(VGroup(lat("minor", G["head_size"], color=C_MIN, weight=BOLD),
                               mtx("M_{23}", C_MIN, G["head_size"] + 8)).arrange(RIGHT, buff=0.2), rt=0.35)
            self.beat_minor(c, 0.4, self.at(c, "ዲተርሚናንቱ"), rt=1.4)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("det") as c:
            self.beat_det(c, self.at(c, "ሁለት ጊዜ"), self.at(c, "ሲቀነስ ሶስት"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("minus") as c:
            self.beat_minus(c, 0.1, self.at(c, "ስለዚህ"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("sign") as c:
            self.header(am("የምልክት ሰሌዳ", G["head_size"], weight=BOLD, color=C_MINUS), rt=0.35)
            self.to_chip(0.6)
            c.until(self.at(c, "ፕላስና"))
            self.beat_signs(c, rt=max(1.0, min(2.2, c.left(0.8))))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("cofac") as c:
            self.beat_cofactor(c, 0.1, self.at(c, "ስለዚህ"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("term") as c:
            self.header(am("C ከየት መጣ?", G["head_size"], weight=BOLD, color=C_BAD), rt=0.35)
            self.beat_term(c, self.at(c, "ፓይን"))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("expand") as c:
            self.beat_expand(c)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("slip") as c:
            self.beat_slip(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["row 2 እና column 3 ሰርዙ",
                                "minor = 2·1 − (−3)·3 = 11",
                                "cofactor = (−1) × 11 = −11"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "recurring decimal → fraction")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("cofactor",))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_COF, scale_factor=1.1), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_cross") as c:
            self.clear(0.25)
            self.show_grid(0.8)
            self.light_pi(0.35)
            self.beat_lasers(c, 0.0, None, rt=0.4)
            self.beat_minor(c, self.at(c, "የቀሩት"), None, rt=0.9)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("tt_det") as c:
            self.beat_det(c, 0.05, self.at(c, "ሲቀነስ") - 0.9, short=True)
            self.beat_minus(c, self.at(c, "ሲቀነስ"), self.at(c, "አስራ አንድ") - 0.3, short=True)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("tt_sign") as c:
            self.to_chip(0.4)
            self.beat_signs(c, rt=1.1)
            self.beat_cofactor(c, self.at(c, "ማይነስ"), self.at(c, "ኮፋክተሩ"), short=True)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("tt_term") as c:
            self.beat_term(c, 0.05, short=True)
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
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
