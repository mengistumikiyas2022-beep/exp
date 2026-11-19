"""2017 E.C. Maths (Social Science) · Question 1 — angle formed by two secants from an external point.

Figure (redrawn from the paper): circle; from the outside point A two secants A–B–C and A–E–D; chord BD;
X is a point on the minor arc BE (the arc facing A).
Given m∠BAE = 50°, m∠CBD = 80°. Find m(arc BXE).

Method 1: ∠CBD is inscribed, it subtends arc CD (not containing B) → arc CD = 160°.
          Two secants from an external point: ∠A = ½(arc CD − arc BXE) → 50 = ½(160 − x) → x = 60°.
Method 2: In △ABD, ∠CBD is the exterior angle at B → 80 = 50 + ∠BDA → ∠BDE = 30°,
          inscribed, subtends arc BXE → arc BXE = 60°.          Answer C (no published key).

Drawn exactly to these numbers on a circle (degrees on the circle): B = 150°, X = 180°, E = 210°, D = −80°, C = 80°
(arc BE = 60°, arc CD = 160°, arcs BC = DE = 70°), so A lies on the horizontal axis at x = −1.938 r.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_SEC = C_VX          # the two secants — blue
C_A = C_ACC           # the 50° angle at A — yellow
C_CD = "#F472B6"      # ∠CBD and its arc CD — pink
C_BE = C_VEL          # arc BXE (the unknown) and ∠BDE — green
C_CH = C_ACCENT       # chord BD — violet

DEG = PI / 180
ANG = dict(B=150, X=180, E=210, D=-80, C=80)


def unit(a):
    return np.array([np.cos(a * DEG), np.sin(a * DEG), 0])


def _a_x():
    b, c = unit(ANG["B"]), unit(ANG["C"])
    slope = (c[1] - b[1]) / (c[0] - b[0])
    return b[0] - b[1] / slope


AX = _a_x()   # ≈ −1.938


class Fig:
    """the exam figure at centre O, radius r (all points as attributes)."""

    def __init__(self, O, r, lbl=30, stroke=4, color=INK, dot=0.06):
        self.O, self.r = np.array(O, dtype=float), r
        P = {k: self.O + r * unit(a) for k, a in ANG.items()}
        P["A"] = self.O + r * np.array([AX, 0, 0])
        self.P = P
        self.circle = Circle(radius=r, color=color, stroke_width=stroke).move_to(self.O)
        self.secAC = Line(P["A"], P["C"], color=color, stroke_width=stroke)
        self.secAD = Line(P["A"], P["D"], color=color, stroke_width=stroke)
        self.chord = Line(P["B"], P["D"], color=color, stroke_width=stroke)
        self.dots = VGroup(*[Dot(P[k], radius=dot, color=color) for k in "ABCDEX"])
        off = dict(A=LEFT, B=UL * 0.8 + UP * 0.2, C=UR * 0.8, D=DR * 0.8, E=DL * 0.8, X=RIGHT * 1.0)
        self.labels = VGroup()
        for k in "ABCDEX":
            t = MathTex(k, font_size=lbl, color=color)
            t.move_to(P[k] + off[k] * (0.22 + lbl / 160))
            self.labels.add(t)
        self.all = VGroup(self.circle, self.secAC, self.secAD, self.chord, self.dots, self.labels)

    def arc(self, a0, span, color, width=10):
        # use the circle's *current* centre/size, so arcs land right even after the figure was moved/scaled
        return Arc(radius=self.circle.width / 2, start_angle=a0 * DEG, angle=span * DEG,
                   arc_center=self.circle.get_center(), color=color,
                   stroke_width=width)

    def arcBE(self, color=C_BE, width=10):
        return self.arc(ANG["B"], ANG["E"] - ANG["B"], color, width)

    def arcCD(self, color=C_CD, width=10):
        return self.arc(ANG["D"], ANG["C"] - ANG["D"], color, width)

    def angle(self, v, p1, p2, color, radius, label=None, fs=30, lbl_r=None):
        """angle at vertex v, counter-clockwise from ray v→p1 to ray v→p2."""
        P = self.P
        a = Angle(Line(P[v], P[p1]), Line(P[v], P[p2]), radius=radius, color=color, stroke_width=5)
        g = VGroup(a)
        if label:
            mid = a.point_from_proportion(0.5)
            d = mid - P[v]
            d = d / np.linalg.norm(d)
            t = MathTex(label, font_size=fs, color=color).move_to(P[v] + d * (lbl_r or radius + 0.32))
            g.add(t)
        return g

    def outside_label(self, deg, text, color, fs=34, pad=0.38):
        return MathTex(text, font_size=fs, color=color).move_to(self.O + (self.r + pad) * unit(deg))


# ---------------------------------------------------------------- LaTeX stem wrap
def tex_line(s, size, color=INK):
    return Tex(r"\sffamily\bfseries\boldmath " + s, font_size=size, color=color)


def texwrap(text, width, size, color=INK):
    toks = []
    for i, part in enumerate(re.split(r"(\$.+?\$)", text)):
        if part.startswith("$"):
            toks.append(part)
        else:
            toks += part.split()
    lines, cur = [], ""
    for t in toks:
        glue = "" if (cur == "" or t[0] in ",.;:") else " "
        trial = cur + glue + t
        if cur and tex_line(trial, size).width > width:
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    return VGroup(*[tex_line(s, size, color) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ---------------------------------------------------------------- question card: text, figure, text, options
    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        f_body, f_opt = round(L["body"] * k), round(L["opt"] * k)
        badge = self.badge(self.BADGE)
        first, rest = re.split(r"\s*\[IMG:[^\]]*\]\s*", q["stem"])
        s1 = texwrap(first.strip(), W, f_body * 1.12)
        s2 = texwrap(rest.strip(), W, f_body * 1.12)
        r = (1.35 if not PORTRAIT else 0.95) * k
        fig = Fig(ORIGIN, r, lbl=round(30 * k), stroke=3, dot=0.05)
        self.q_fig = fig
        rows = VGroup()
        cols = 4 if not PORTRAIT else 2
        bw = (W - (cols - 1) * 0.2) / cols
        for letter, text in q["options"].items():
            lt = lat(letter, f_opt + 6, color=C_ACCENT, weight=BOLD)
            body = VGroup(MathTex(text.strip("$"), font_size=f_opt * 1.6))
            box = RoundedRectangle(corner_radius=0.14, width=bw, height=0.82, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * 0.38)
            body.next_to(lt, RIGHT, buff=0.35).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        if PORTRAIT:
            rows.arrange_in_grid(2, 2, buff=(0.2, 0.44))
        else:
            rows.arrange(RIGHT, buff=0.2)
        stem = VGroup(s1, fig.all, s2).arrange(DOWN, buff=0.22)
        s1.align_to(stem, LEFT); s2.align_to(stem, LEFT)
        stem.set_x(0)
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.28 if PORTRAIT else 0.32)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_hl = VGroup()
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        self.q_s1, self.q_s2 = s1, s2
        return card

    def card_in(self, c, frac=0.5):
        fig = self.q_fig
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_s1), run_time=c.t(frac * 0.25))
        self.play(Create(fig.circle), Create(fig.secAC), Create(fig.secAD), Create(fig.chord),
                  FadeIn(fig.dots), FadeIn(fig.labels), run_time=c.t(frac * 0.4))
        self.play(Write(self.q_s2), run_time=c.t(frac * 0.35))

    # ---------------------------------------------------------------- hook
    def beat_hook(self, c):
        if PORTRAIT:
            f = Fig(np.array([0.55, 1.4, 0]), 1.5, lbl=34, stroke=5)
        else:
            f = Fig(np.array([1.6, -0.1, 0]), 2.0, lbl=36, stroke=5)
        title = am("የተደበቀው arc ስንት ነው?", L["title"] - 8, weight=BOLD)
        title.to_edge(UP, buff=1.95 if PORTRAIT else 0.55).set_x(L["cx"])
        f.secAC.set_color(C_SEC); f.secAD.set_color(C_SEC)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(f.circle), run_time=c.t(0.2))
        self.play(Create(f.secAC), Create(f.secAD), FadeIn(f.dots[0]), FadeIn(f.labels[0]), run_time=c.t(0.25))
        arc = f.arcBE(C_BE, 12)
        q = MathTex("?", font_size=80, color=C_BE).move_to(f.O + (f.r + 0.55) * unit(180) + LEFT * 0.1)
        if PORTRAIT:
            q.move_to(f.O + RIGHT * 0.0)
        c.until(c.onset(2, 0.6) - 0.1)
        self.play(Create(arc), FadeIn(q, scale=0.5), run_time=c.t(0.15))
        self.play(Indicate(q, color=C_BE, scale_factor=1.4), run_time=c.left(0.7))
        self.hook = VGroup(title, f.circle, f.secAC, f.secAD, f.dots[0], f.labels[0], arc, q)

    # ---------------------------------------------------------------- trap
    def beat_trap(self, c):
        D, A = self.opts[3], self.opts[0]
        self.play(D[0].animate.set_stroke(C_ACC, width=5), Indicate(D[2], color=C_ACC), run_time=c.t(0.18))
        q1 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(D[0].get_right() + LEFT * 0.35)
        self.play(FadeIn(q1, scale=0.4), run_time=c.t(0.1))
        c.until(c.onset(2, 0.45) - 0.1)
        f = MathTex(r"\frac{80^\circ+50^\circ}{2}", font_size=34, color=C_ACC)
        f.next_to(A[0], UP, buff=0.12).align_to(A[0], LEFT)
        bg = BackgroundRectangle(f, color=BG, fill_opacity=0.9, buff=0.06)
        q2 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(A[0].get_right() + LEFT * 0.35)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), FadeIn(bg), Write(f), FadeIn(q2, scale=0.4), run_time=c.t(0.25))
        self.play(Wiggle(q1), Wiggle(q2), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("redraw it, then chase the angles", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ---------------------------------------------------------------- the lab figure + equation panel
    def build_lab(self):
        if PORTRAIT:
            self.F = Fig(np.array([0.55, 2.75, 0]), 1.45, lbl=34, stroke=4)
            self.panel_top = UP * 0.75 + RIGHT * L["cx"]
        else:
            self.F = Fig(np.array([-1.3, 0.25, 0]), 2.25, lbl=38, stroke=4)
            self.panel_top = UP * 2.4 + RIGHT * 3.95
        F = self.F
        F.secAC.set_color(C_SEC); F.secAD.set_color(C_SEC); F.chord.set_color(C_CH)
        self.panel = VGroup()

    def panel_add(self, m, buff=0.32):
        """stack equations under each other in the panel (centred column)."""
        if len(self.panel):
            m.next_to(self.panel[-1], DOWN, buff=buff)
            m.set_x(self.panel_top[0])
        else:
            m.move_to(self.panel_top + DOWN * m.height / 2)
        if PORTRAIT:
            m.scale(0.88)
        fit(m, (L["max_w"] - 0.2) if PORTRAIT else 5.0)
        self.panel.add(m)
        return m

    def beat_fig1(self, c, quick=False):
        self.build_lab()
        F = self.F
        rt = (lambda f: c.t(f * 0.3)) if quick else c.t
        self.play(Create(F.circle), run_time=rt(0.15))
        self.play(FadeIn(F.dots[0], scale=0.5), FadeIn(F.labels[0]), run_time=rt(0.08))
        if not quick:
            c.until(c.onset(2, 0.33) - 0.1)
        self.play(Create(F.secAC), run_time=rt(0.12))
        self.play(*[FadeIn(F.dots[i]) for i in (1, 2)], *[FadeIn(F.labels[i]) for i in (1, 2)], run_time=rt(0.06))
        if not quick:
            c.until(c.onset(4, 0.6) - 0.1)
        self.play(Create(F.secAD), run_time=rt(0.12))
        self.play(*[FadeIn(F.dots[i]) for i in (3, 4)], *[FadeIn(F.labels[i]) for i in (3, 4)], run_time=rt(0.06))
        self.play(Create(F.chord), FadeIn(F.dots[5]), FadeIn(F.labels[5]), run_time=rt(0.1))

    def beat_fig2(self, c, quick=False):
        F = self.F
        rA = 0.6 if not PORTRAIT else 0.45
        self.angA = F.angle("A", "D", "C", C_A, rA, r"50^\circ", fs=32 if not PORTRAIT else 26,
                            lbl_r=rA + (0.32 if not PORTRAIT else 0.25))
        self.angB = F.angle("B", "D", "C", C_CD, 0.5 if not PORTRAIT else 0.36, r"80^\circ", fs=30 if not PORTRAIT else 26,
                            lbl_r=(0.95 if not PORTRAIT else 0.72))
        self.arcBE = F.arcBE(C_BE, 10)
        self.qBE = F.outside_label(180, "x", C_BE, fs=40 if not PORTRAIT else 30, pad=0.34 if not PORTRAIT else 0.26)
        rt = (lambda f: c.t(f * 0.3)) if quick else c.t
        self.sfx("pop", -12)
        self.play(Create(self.angA[0]), Write(self.angA[1]), run_time=rt(0.18))
        if not quick:
            c.until(c.onset(2, 0.5) - 0.1)
        self.sfx("pop", -12)
        self.play(Create(self.angB[0]), Write(self.angB[1]), run_time=rt(0.18))
        self.play(Create(self.arcBE), FadeIn(self.qBE, scale=0.5), run_time=rt(0.15))
        if not quick:
            self.play(Indicate(self.qBE, color=C_BE, scale_factor=1.5), run_time=c.left(0.6))

    def beat_insc(self, c, quick=False):
        if quick:      # TikTok: draw everything first, fast
            self.beat_fig1(c, quick=True)
            self.beat_fig2(c, quick=True)
        F = self.F
        arc = F.arcCD(C_CD, 11)
        lbl = F.outside_label(0, r"160^\circ", C_CD, fs=36 if not PORTRAIT else 30, pad=0.62 if not PORTRAIT else 0.5)
        rays = VGroup(Line(F.P["B"], F.P["C"], color=C_CD, stroke_width=7), Line(F.P["B"], F.P["D"], color=C_CD, stroke_width=7))
        self.play(Create(rays), Indicate(self.angB[1], color=C_CD, scale_factor=1.4), run_time=c.t(0.15))
        c.until(c.onset(1, 0.45 if not quick else 0.55) - 0.1)
        self.sfx("ding", -12)
        self.play(Create(arc), run_time=c.t(0.18))
        eq = self.panel_add(MathTex(r"\widehat{CD}", "=", r"2\times 80^\circ", "=", r"160^\circ", font_size=44))
        eq[0].set_color(C_CD); eq[4].set_color(C_CD)
        c.until(c.onset(2, 0.75) - 0.1)
        self.play(Write(eq), FadeIn(lbl), run_time=c.left(0.7))
        self.play(FadeOut(rays), run_time=0.2) if c.left() > 0.25 else None
        self.arcCD, self.lblCD = arc, lbl

    def beat_secant1(self, c):
        F = self.F
        eq = self.panel_add(MathTex(r"\angle A", "=", r"\tfrac{1}{2}", "(", r"\widehat{CD}", "-", r"\widehat{BXE}", ")",
                                    font_size=44), buff=0.45)
        eq[0].set_color(C_A); eq[4].set_color(C_CD); eq[6].set_color(C_BE)
        self.play(Indicate(self.angA[1], color=C_A, scale_factor=1.4), F.secAC.animate.set_stroke(width=7),
                  F.secAD.animate.set_stroke(width=7), run_time=c.t(0.2))
        c.until(c.onset(1, 0.4) - 0.1)
        self.play(Write(eq), run_time=c.t(0.3))
        self.play(self.arcCD.animate.set_stroke(width=16), self.arcBE.animate.set_stroke(width=16),
                  rate_func=there_and_back, run_time=c.left(0.7))
        self.sec_eq = eq

    def beat_secant2(self, c, quick=False):
        e1 = MathTex(r"50^\circ", "=", r"\tfrac{1}{2}", "(", r"160^\circ", "-", "x", ")", font_size=44)
        e1[0].set_color(C_A); e1[4].set_color(C_CD); e1[6].set_color(C_BE)
        e2 = MathTex(r"100^\circ", "=", r"160^\circ", "-", "x", font_size=44)
        e2[4].set_color(C_BE); e2[2].set_color(C_CD)
        e3 = MathTex("x", "=", r"60^\circ", font_size=54, color=C_BE)
        self.panel_add(e1)
        self.play(Write(e1), run_time=c.t(0.25 if not quick else 0.18))
        c.until(c.onset(3, 0.6 if not quick else 0.62) - 0.1)
        if not PORTRAIT:     # 9:16 has no room for the middle step: go straight to x = 60°
            self.panel_add(e2, buff=0.22)
            self.play(TransformFromCopy(e1, e2), run_time=c.t(0.12))
        self.panel_add(e3, buff=0.22)
        box = SurroundingRectangle(e3, color=C_BE, buff=0.12, corner_radius=0.08)
        self.sfx("sparkle", -10)
        new = self.F.outside_label(180, r"60^\circ", C_BE, fs=32 if not PORTRAIT else 24, pad=0.36 if not PORTRAIT else 0.27)
        self.play(Write(e3), Create(box), Transform(self.qBE, new), run_time=c.t(0.15))
        self.play(Flash(self.arcBE.point_from_proportion(0.5), color=C_BE, line_length=0.3), run_time=c.left(0.6))
        self.panel.add(box)

    def beat_check1(self, c):
        F = self.F
        self.play(self.panel.animate.set_opacity(0.3), run_time=c.t(0.08))
        tri = Polygon(F.P["A"], F.P["B"], F.P["D"], color=C_ACC, stroke_width=3, fill_color=C_ACC, fill_opacity=0.12)
        c.until(c.onset(1, 0.3) - 0.1)
        self.play(DrawBorderThenFill(tri), run_time=c.t(0.2))
        ext = Line(F.P["B"], F.P["C"], color=C_CD, stroke_width=8)
        c.until(c.onset(2, 0.55) - 0.1)
        self.play(Create(ext), Indicate(self.angB[1], color=C_CD, scale_factor=1.5), run_time=c.t(0.15))
        eq = MathTex(r"80^\circ", "=", r"50^\circ", "+", r"\angle D", font_size=46)
        eq[0].set_color(C_CD); eq[2].set_color(C_A); eq[4].set_color(C_BE)
        if PORTRAIT:
            eq.move_to(self.panel_top + DOWN * 0.3)
        else:
            eq.move_to(self.panel_top + DOWN * 0.3)
        self.old_panel = self.panel
        self.play(FadeOut(self.old_panel), run_time=0.25)
        self.panel = VGroup()
        self.panel_add(eq)
        self.play(Write(eq), run_time=c.left(0.7))
        self.tri, self.ext = tri, ext

    def beat_check2(self, c):
        F = self.F
        angD = F.angle("D", "B", "E", C_BE, 0.75 if not PORTRAIT else 0.55, r"30^\circ", fs=30 if not PORTRAIT else 26,
                       lbl_r=1.12 if not PORTRAIT else 0.85)
        e1 = MathTex(r"\angle BDE", "=", r"30^\circ", font_size=46, color=C_BE)
        self.panel_add(e1, buff=0.3)
        self.sfx("pop", -12)
        self.play(Write(e1), Create(angD[0]), Write(angD[1]), run_time=c.t(0.25))
        c.until(c.onset(1, 0.45) - 0.1)
        rays = VGroup(Line(F.P["D"], F.P["B"], color=C_BE, stroke_width=7), Line(F.P["D"], F.P["E"], color=C_BE, stroke_width=7))
        e2 = MathTex(r"\widehat{BXE}", "=", r"2\times 30^\circ", "=", r"60^\circ", font_size=46)
        e2[0].set_color(C_BE); e2[4].set_color(C_BE)
        self.panel_add(e2, buff=0.3)
        self.play(Create(rays), self.arcBE.animate.set_stroke(width=16), Write(e2), run_time=c.t(0.3))
        ok = check_mark(r=0.24).next_to(e2, RIGHT, buff=0.25)
        if PORTRAIT and ok.get_right()[0] > 2.85:
            ok.next_to(e2, DOWN, buff=0.15)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.5), run_time=c.t(0.1))
        self.play(Flash(ok, color=C_GOOD), run_time=c.left(0.6))


VERDICT = {"A": False, "B": False, "C": True, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=())
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.card_in(c, frac=0.75)
            self.wait(max(0, c.left(0.2)))
        with self.cue("q2") as c:
            arc = self.q_fig.arcBE(C_BE, 7)
            self.play(Create(arc), run_time=c.t(0.4))
            self.play(Indicate(self.q_fig.labels[5], color=C_BE, scale_factor=1.6), run_time=c.left(0.6))
            self.q_arc = arc
        with self.cue("opts") as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.03 + 0.24 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=UP * 0.2), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
                for j in range(i):
                    self.opts[j][0].set_stroke(DIM, width=2.5)
            self.wait(max(0, c.left(0.2)))
            self.opts[3][0].set_stroke(DIM, width=2.5)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("fig1") as c:
            self.beat_fig1(c)
        with self.cue("fig2") as c:
            self.beat_fig2(c)
        with self.cue("insc") as c:
            self.beat_insc(c)
        with self.cue("secant1") as c:
            self.beat_secant1(c)
        with self.cue("secant2") as c:
            self.beat_secant2(c)
        with self.cue("check1") as c:
            self.beat_check1(c)
        with self.cue("check2") as c:
            self.beat_check2(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            for k, i in enumerate((3, 0, 1)):
                c.until(c.onset(k, 0.05 + 0.3 * k))
                self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_BAD), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                am("inscribed angle  =  ½ × arc", 38, color=C_CD, weight=BOLD),
                am("ከክቡ ውጭ  =  ½ × (ትልቁ arc − ትንሹ arc)", 36, color=C_A, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ጥያቄ 2 · Factor Theorem")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def beat_countdown(self, c):
        """kit countdown, but the ring sits in the caption band (tt_pause has no subtitle), clear of the card."""
        ring = Circle(radius=0.6, color=C_ACCENT, stroke_width=8, fill_color=BG, fill_opacity=0.9)
        ring.move_to(L["cx"] * RIGHT + DOWN * 2.85).set_z_index(20)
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

    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=())
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.card_in(c, frac=0.55)
            arc = self.q_fig.arcBE(C_BE, 7)
            self.play(Create(arc), run_time=c.t(0.1))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in self.opts], lag_ratio=0.3), run_time=c.left(0.8))
        with self.cue("tt_pause", subtitle=False) as c:
            self.beat_countdown(c)
        with self.cue("insc") as c:
            self.clear(0.3)
            self.beat_insc(c, quick=True)
        with self.cue("tt_sec") as c:
            eq = self.panel_add(MathTex(r"\angle A", "=", r"\tfrac{1}{2}", "(", r"\widehat{CD}", "-", r"\widehat{BXE}", ")",
                                        font_size=44), buff=0.3)
            eq[0].set_color(C_A); eq[4].set_color(C_CD); eq[6].set_color(C_BE)
            self.play(Write(eq), Indicate(self.angA[1], color=C_A), run_time=c.t(0.22))
            c.until(c.onset(1, 0.4) - 0.1)
            self.beat_secant2(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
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
