"""2017 E.C. Maths (Social) · Question 6 — linear programming: max and min of z = 3x + y subject to
    3x + 2y ≤ 20,  2x − y ≥ 4,  x ≥ 0, y ≥ 0.
Feasible region = triangle (2, 0) · (20/3, 0) · (4, 4)   [3x + 2y = 20 ∩ 2x − y = 4 → 7x − 8 = 20 → x = 4, y = 4]
z at the corners: 6 · 20 · 16  ->  max 20, min 6   (answer A)

What the animation shows:
    * hook: the shaded triangle with two corner tags "z = 16 ?" (the line crossing) and "z = 20 ?" (the corner on the
      x-axis) in the same neutral style — neither singled out.
    * trap: option C, "(4, 4) only?" chip.
    * lines: axes; 3x + 2y = 20 (orange) and 2x − y = 4 (sky) drawn; each WRONG side greys out with a hatch and a ✗.
    * region: x, y ≥ 0 lights the axes; what is left — the triangle — glows teal.
    * corners: the three corners pop with coordinates; side panel derives each (y = 0 → x = 2, y = 0 → x = 20/3,
      substitution → (4, 4)).
    * slide_min / slide_max: the iso-line 3x + y = k (yellow) slides across with a live "3x + y = k" readout and the
      part of the region already swept filling yellow; it first touches (2, 0) at k = 6, crosses (4, 4) at k = 16 while
      a red-outlined piece of the region is still ahead ("ገና አላለቀም"), and last leaves (20/3, 0) at k = 20.
    * table: the corner table 6 · 16 · 20 with max / min tags.
Colour code: 3x + 2y ≤ 20 orange · 2x − y ≥ 4 sky · feasible region teal · z / k (objective) yellow ·
corners pink · trap red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_L1 = "#FB923C"     # 3x + 2y ≤ 20
C_L2 = "#38BDF8"     # 2x − y ≥ 4
C_REG = "#2DD4BF"    # feasible region
C_Z = C_ACC          # objective z = 3x + y = k
C_CNR = "#F472B6"    # corners
C_TRAP = C_BAD
C_OFF = "#2A2F3A"    # crossed-out half-plane

_vs.SUB_COLOURS += [(r"feasible region|triangle", C_REG), (r"\bk\b|z = 3x \+ y|3x \+ y = k", C_Z),
                    (r"corners?", C_CNR)]

VERDICT = {"A": True, "B": False, "C": False, "D": False}

# data window and half-planes (a, b, c) meaning a·x + b·y ≤ c
XM, YM = 8, 6
WIN = [(0, 0), (XM, 0), (XM, YM), (0, YM)]
WIN_HP = [(-1, 0, 0), (1, 0, XM), (0, -1, 0), (0, 1, YM)]
H1, H1_BAD = (3, 2, 20), (-3, -2, -20)        # 3x + 2y ≤ 20  /  > 20
H2, H2_BAD = (-2, 1, -4), (2, -1, 4)          # 2x − y ≥ 4    /  < 4
CORNERS = [(2, 0), (20 / 3, 0), (4, 4)]
CTEX = ["(2,\\,0)", "(\\tfrac{20}{3},\\,0)", "(4,\\,4)"]
ZVAL = [6, 20, 16]

if PORTRAIT:
    G = dict(xl=5.8, yl=4.5, ax=(L["cx"] + 0.15, 2.3), nfs=20, head=(L["cx"], 5.05), head_size=30,
             panel=(L["cx"], -1.35), pfs=34, tag=24, cfs=28)
else:
    G = dict(xl=6.6, yl=5.0, ax=(-2.75, -0.05), nfs=28, head=(0.0, 3.3), head_size=40,
             panel=(4.15, 0.0), pfs=42, tag=28, cfs=34)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


# ------------------------------------------------------------------ tiny 2-D geometry (data coordinates)
def clip_poly(poly, hp):
    """Sutherland–Hodgman: the part of convex polygon `poly` with a·x + b·y ≤ c."""
    a, b, c = hp
    f = lambda p: a * p[0] + b * p[1] - c  # noqa: E731
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = f(p), f(q)
        if fp <= 1e-9:
            out.append(p)
        if (fp < -1e-9 < fq) or (fq < -1e-9 < fp):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def region(hps, base=WIN):
    poly = list(base)
    for hp in hps:
        poly = clip_poly(poly, hp)
        if len(poly) < 3:
            return []
    return poly


def clip_seg(p, q, hps):
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for a, b, c in hps:
        num = c - (a * p[0] + b * p[1])
        den = a * dx + b * dy
        if abs(den) < 1e-12:
            if num < 0:
                return None
            continue
        t = num / den
        if den > 0:
            t1 = min(t1, t)
        else:
            t0 = max(t0, t)
        if t0 > t1 - 1e-9:
            return None
    return (p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q6"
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

    # ------------------------------------------------------------------ graph pieces
    def build_axes(self, numbers=True):
        ax = Axes(x_range=[0, XM + 0.7, 1], y_range=[0, YM + 0.7, 1], x_length=G["xl"] * (XM + 0.7) / XM,
                  y_length=G["yl"] * (YM + 0.7) / YM, tips=True,
                  axis_config=dict(color=DIM, stroke_width=3, include_numbers=False, tip_length=0.2))
        ax.shift(np.array([*G["ax"], 0]) - ax.c2p(XM / 2, YM / 2))
        grid = VGroup()
        for x in range(1, XM + 1):
            grid.add(Line(ax.c2p(x, 0), ax.c2p(x, YM), stroke_width=1, color=DIM, stroke_opacity=0.25))
        for y in range(1, YM + 1):
            grid.add(Line(ax.c2p(0, y), ax.c2p(XM, y), stroke_width=1, color=DIM, stroke_opacity=0.25))
        nums = VGroup()
        if numbers:
            for x in range(2, XM + 1, 2):
                nums.add(mtx(str(x), DIM, G["nfs"]).next_to(ax.c2p(x, 0), DOWN, buff=0.12))
            for y in range(2, YM + 1, 2):
                nums.add(mtx(str(y), DIM, G["nfs"]).next_to(ax.c2p(0, y), LEFT, buff=0.12))
        labs = VGroup(mtx("x", DIM, G["nfs"] + 6).next_to(ax.x_axis.get_end(), DOWN + RIGHT * 0.2, buff=0.1),
                      mtx("y", DIM, G["nfs"] + 6).next_to(ax.y_axis.get_end(), LEFT, buff=0.12))
        grid.set_z_index(-5)
        self.ax = ax
        self.axes_grp = VGroup(grid, ax, nums, labs)
        return self.axes_grp

    def poly(self, pts, color, opacity, stroke=0, scolor=None):
        if len(pts) < 3:
            return VMobject()
        return Polygon(*[self.ax.c2p(*p) for p in pts], stroke_width=stroke, stroke_color=scolor or color,
                       fill_color=color, fill_opacity=opacity)

    def full_line(self, p, q, color, width=5):
        s = clip_seg(p, q, WIN_HP)
        return Line(self.ax.c2p(*s[0]), self.ax.c2p(*s[1]), color=color, stroke_width=width)

    def crossed(self, bad_hp, color):
        """grey 'crossed-out' half-plane with a hatch, plus a ✗ at its centre."""
        pts = region([bad_hp])
        fill = self.poly(pts, C_OFF, 0.88).set_z_index(-3)
        hatch = VGroup()
        for d in np.arange(-10, 10, 0.55):
            s = clip_seg((-1, -1 - d), (XM + 1, XM + 1 - d), WIN_HP + [bad_hp])
            if s:
                hatch.add(Line(self.ax.c2p(*s[0]), self.ax.c2p(*s[1]), stroke_width=1.6, color=color,
                               stroke_opacity=0.35))
        hatch.set_z_index(-2)
        cx = np.mean([p[0] for p in pts])
        cy = np.mean([p[1] for p in pts])
        xm = x_mark(color=C_TRAP, r=0.2 if PORTRAIT else 0.24).move_to(self.ax.c2p(cx, cy)).set_z_index(3)
        return VGroup(fill, hatch), xm

    def tri(self):
        return self.poly(CORNERS, C_REG, 0.42, stroke=4, scolor=C_REG).set_z_index(-1)

    def corner_dot(self, k):
        return Dot(self.ax.c2p(*CORNERS[k]), radius=0.09 if PORTRAIT else 0.1, color=C_CNR).set_z_index(6)

    def corner_label(self, k, text=None, color=C_CNR, size=None):
        size = size or G["cfs"]
        m = mtx(text or CTEX[k], color, size)
        m.add_background_rectangle(color=BG, opacity=0.85, buff=0.05)
        d = self.ax.c2p(*CORNERS[k])
        if k == 0:
            m.next_to(d, UP + LEFT, buff=0.08)
        elif k == 1:
            m.next_to(d, UP + RIGHT, buff=0.08)
            if m.get_right()[0] > self.ax.c2p(XM + 0.6, 0)[0]:
                m.next_to(d, UP, buff=0.18)
        else:
            m.next_to(d, UP, buff=0.14)
        return m.set_z_index(7)

    def legend_row(self, swatch_color, tex, size=None):
        size = size or G["pfs"]
        sw = Line(LEFT * 0.3, RIGHT * 0.3, color=swatch_color, stroke_width=7)
        return VGroup(sw, mtx(tex, swatch_color, size)).arrange(RIGHT, buff=0.22)

    def panel_pos(self, mob, top=None):
        if PORTRAIT:
            mob.move_to([*G["panel"], 0])
        else:
            mob.move_to([G["panel"][0], 0, 0])
            if top is not None:
                mob.align_to(UP * top, UP)
        fit(mob, L["max_w"] - 0.3 if PORTRAIT else 5.0)
        return mob

    # ------------------------------------------------------------------ hook: 16 or 20?
    def beat_hook(self, c):
        axes = self.build_axes(numbers=False)
        reg = self.tri()
        dots = VGroup(*[self.corner_dot(k) for k in range(3)])
        s = G["cfs"] + (14 if not PORTRAIT else 8)
        tags = VGroup()
        for k, z in ((2, 16), (1, 20)):
            t = VGroup(mtx("z =", INK, s), mtx(str(z), INK, s), lat("?", s * 1.15, color=C_ACC, weight=BOLD))
            t.arrange(RIGHT, buff=0.12)
            box = SurroundingRectangle(t, color=INK, buff=0.14, corner_radius=0.12, stroke_width=3,
                                       fill_color=BG, fill_opacity=0.9)
            g = VGroup(box, t).set_z_index(8)
            d = self.ax.c2p(*CORNERS[k])
            if k == 2:
                g.next_to(d, UP + LEFT, buff=0.15)
            else:
                g.next_to(d, UP + RIGHT * 0.4, buff=0.35)
                if g.get_right()[0] > config.frame_width / 2 - 0.3 - (1.1 if PORTRAIT else 0):
                    g.shift(LEFT * (g.get_right()[0] - (config.frame_width / 2 - 0.3 - (1.1 if PORTRAIT else 0))))
            tags.add(g)
        conn = VGroup(*[Line(tags[i].get_bottom() if i == 1 else tags[i].get_corner(DR), dots[k].get_center(),
                             color=INK, stroke_width=2.5, buff=0.08) for i, k in ((0, 2), (1, 1))])
        head = VGroup(mtx("z = 3x + y", C_Z, G["head_size"] + 12), am("ከፍተኛው?", G["head_size"] + 4, weight=BOLD))
        head.arrange(RIGHT, buff=0.3).move_to([*G["head"], 0])
        self.sfx("pop", -12)
        self.play(FadeIn(axes), DrawBorderThenFill(reg), FadeIn(head, shift=DOWN * 0.2), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2), run_time=0.4)
        c.until(self.at(c, "አስራ"))
        self.sfx("pop", -12)
        self.play(FadeIn(tags[0], scale=0.8), Create(conn[0]), run_time=0.4)
        c.until(self.at(c, "ሃያ"))
        self.sfx("pop", -12)
        self.play(FadeIn(tags[1], scale=0.8), Create(conn[1]), run_time=0.4)
        while c.left() > 1.6:
            self.play(Indicate(tags[0], color=INK, scale_factor=1.08), run_time=0.5)
            self.play(Indicate(tags[1], color=INK, scale_factor=1.08), run_time=0.5)
        self.wait(max(1 / 30, c.left(0.5)))
        self.hook = VGroup(axes, reg, dots, tags, conn, head)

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
        chip = self.row_chip(2, [mtx(r"(4,\,4)", C_BAD, 30), am("ብቻ?", 24, color=C_BAD, weight=BOLD)])
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(cc[2], color=C_BAD, scale_factor=1.12), run_time=0.7)
        c.until(self.at(c, "አስራ ስድስትን"))
        self.play(Wiggle(cc, scale_value=1.04), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ constraints → lines → crossed-out sides
    def beat_lines(self, c, t_shade, short=False):
        axes = self.build_axes()
        self.play(FadeIn(axes[0]), Create(axes[1]), FadeIn(axes[2]), FadeIn(axes[3]), run_time=0.5 if short else 0.8)
        self.l1 = self.full_line((-1, 11.5), (XM + 1, -3.5), C_L1)
        self.l2 = self.full_line((-1, -6), (XM + 1, 2 * XM - 2), C_L2)
        leg = VGroup(self.legend_row(C_L1, r"3x + 2y \le 20"), self.legend_row(C_L2, r"2x - y \ge 4"),
                     self.legend_row(C_REG, r"x \ge 0,\ y \ge 0")).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        self.panel_pos(leg, top=2.6)
        self.legend = leg
        for ln, row in ((self.l1, leg[0]), (self.l2, leg[1])):
            self.sfx("whoosh", -16)
            self.play(Create(ln), FadeIn(row, shift=LEFT * 0.2), run_time=0.45 if short else 0.6)
        self.off1, x1 = self.crossed(H1_BAD, C_L1)
        self.off2, x2 = self.crossed(H2_BAD, C_L2)
        c.until(t_shade)
        for off, xm, row in ((self.off1, x1, leg[0]), (self.off2, x2, leg[1])):
            self.sfx("wrong", -18)
            self.play(FadeIn(off), FadeIn(xm, scale=0.5), Indicate(row, color=row[0].get_color(), scale_factor=1.06),
                      run_time=0.4 if short else 0.55)
        self.xs = VGroup(x1, x2)

    def beat_region(self, c, t_tri, short=False):
        leg = self.legend
        axes_lines = VGroup(self.ax.x_axis, self.ax.y_axis)
        if not short:
            self.play(FadeIn(leg[2], shift=LEFT * 0.2), axes_lines.animate.set_color(C_REG), run_time=0.5)
            self.play(axes_lines.animate.set_color(DIM), run_time=0.3)
            c.until(t_tri)
        self.reg = self.tri()
        self.sfx("sparkle", -12)
        self.play(FadeOut(self.xs), DrawBorderThenFill(self.reg), run_time=0.45 if short else 0.7)
        glow = self.reg.copy().set_fill(opacity=0).set_stroke(C_REG, width=14, opacity=0.35)
        self.play(FadeIn(glow), Flash(self.reg.get_center(), color=C_REG, line_length=0.3, flash_radius=0.6),
                  run_time=0.4 if short else 0.6)
        self.play(FadeOut(glow), run_time=0.3)
        self.xs = None

    def beat_corners(self, c, times, derive=True):
        self.dots = VGroup(*[self.corner_dot(k) for k in range(3)])
        self.clabs = VGroup(*[self.corner_label(k) for k in range(3)])
        rows = VGroup()
        if derive:
            s = G["pfs"] - 4
            rows = VGroup(MathTex(r"y = 0:", r"\ 2x = 4 \Rightarrow", CTEX[0], font_size=s, color=INK),
                          MathTex(r"y = 0:", r"\ 3x = 20 \Rightarrow", CTEX[1], font_size=s, color=INK),
                          MathTex(r"3x + 2(2x - 4) = 20 \Rightarrow", CTEX[2], font_size=s, color=INK)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
            rows[0][0].set_color(DIM)
            rows[1][0].set_color(DIM)
            for r in rows:
                r[-1].set_color(C_CNR)
            self.panel_pos(rows, top=0.1 if not PORTRAIT else None)
            if PORTRAIT:
                self.drop(*[r for r in self.legend if r in self.mobjects], rt=0.25)
        for k, t in zip((0, 1, 2), times):
            c.until(t)
            self.sfx("pop", -12)
            anims = [GrowFromCenter(self.dots[k]), FadeIn(self.clabs[k], shift=UP * 0.1)]
            if derive:
                anims.append(FadeIn(rows[k], shift=LEFT * 0.2))
            self.play(*anims, Flash(self.dots[k], color=C_CNR, line_length=0.18, flash_radius=0.25), run_time=0.5)
        self.derive = rows

    # ------------------------------------------------------------------ the sliding iso-line z = k
    def setup_slide(self):
        self.K = ValueTracker(0.5)
        ax = self.ax

        def kline():
            s = clip_seg((-1, self.K.get_value() + 3), (XM + 1, self.K.get_value() - 3 * (XM + 1)), WIN_HP)
            if s is None or np.hypot(s[1][0] - s[0][0], s[1][1] - s[0][1]) < 0.05:
                return VMobject()
            return Line(ax.c2p(*s[0]), ax.c2p(*s[1]), color=C_Z, stroke_width=6).set_z_index(4)

        def swept():
            pts = region([H1, H2, (3, 1, self.K.get_value())])
            if len(pts) < 3:
                return VMobject()
            return Polygon(*[ax.c2p(*p) for p in pts], stroke_width=0, fill_color=C_Z, fill_opacity=0.45).set_z_index(0)

        self.kline = always_redraw(kline)
        self.swept = always_redraw(swept)
        ro = self.readout("k", self.K, "", decimals=0, color=C_Z, size=G["pfs"] + 10)
        self.ro = ro

    def ro_place(self, top=None):
        if PORTRAIT:
            self.ro.move_to([L["cx"], -1.0, 0])
        else:
            self.ro.move_to([G["panel"][0], top if top is not None else 1.35, 0])

    def mm_tag(self, word, val, slot):
        """'min = 6' / 'max = 20' chip in the panel under the live readout (slot 0 = min, 1 = max)."""
        t = VGroup(lat(word, G["tag"], color=BG, weight=BOLD), mtx("=" + str(val), BG, G["tag"] + 6))
        t.arrange(RIGHT, buff=0.1)
        box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.3, height=t.height + 0.2, fill_color=C_Z,
                               fill_opacity=1, stroke_width=0)
        g = VGroup(box, t.move_to(box))
        if PORTRAIT:
            g.move_to([L["cx"] - 1.4 + 2.8 * slot, -1.95, 0])
        else:
            g.move_to([G["panel"][0], 0.35 - 0.85 * slot, 0])
        return g.set_z_index(9)

    def on_stage(self, *groups):
        out = []
        for g in groups:
            if g is None:
                continue
            out += [g] if g in self.mobjects else [m for m in g if m in self.mobjects]
        return out

    def beat_slide_min(self, c, t_touch, t_min, short=False):
        self.drop(*self.on_stage(getattr(self, "legend", None), getattr(self, "derive", None)), rt=0.25)
        self.setup_slide()
        self.ro_place()
        eq = mtx("3x + y = k", C_Z, G["pfs"])
        if not PORTRAIT:
            eq.next_to(self.ro, UP, buff=0.35)
        self.add(self.swept, self.kline)
        self.play(FadeIn(self.ro), *([FadeIn(eq)] if not PORTRAIT else []), run_time=0.4)
        self.sfx("whoosh", -14)
        self.play(self.K.animate.set_value(6), run_time=max(0.8, c.run_until(t_touch) - 0.05), rate_func=linear)
        self.sfx("ding", -10)
        self.play(Flash(self.dots[0], color=C_Z, line_length=0.25, flash_radius=0.3),
                  Indicate(self.ro, color=C_Z, scale_factor=1.1), run_time=0.5)
        self.tmin = self.mm_tag("min", 6, 0)
        c.until(t_min)
        self.sfx("pop", -10)
        self.play(FadeIn(self.tmin, shift=UP * 0.15), run_time=0.4)
        self.kq = eq

    def beat_slide_max(self, c, t16, t20, t_max, short=False):
        # 6 → 16: crosses the line crossing (4, 4), but region is left to the right
        self.play(self.K.animate.set_value(16), run_time=max(0.6, c.run_until(t16 + (1.3 if short else 1.6))),
                  rate_func=smooth)
        left_pts = region([H1, H2, (-3, -1, -16)])
        ahead = self.poly(left_pts, C_TRAP, 0.25, stroke=4, scolor=C_TRAP).set_z_index(1)
        note = am("ገና አላለቀም", 24 if PORTRAIT else 30, color=C_TRAP, weight=BOLD)
        note.add_background_rectangle(color=BG, opacity=0.85, buff=0.06)
        note.next_to(self.ax.c2p(6.2, 0.9), RIGHT, buff=0.12).set_z_index(9)
        if note.get_right()[0] > config.frame_width / 2 - 0.25 - (1.0 if PORTRAIT else 0):
            note.shift(LEFT * (note.get_right()[0] - (config.frame_width / 2 - 0.25 - (1.0 if PORTRAIT else 0))))
            note.next_to(self.ax.c2p(6.0, 1.6), UP, buff=0.12)
        self.sfx("pop", -10)
        self.play(Flash(self.dots[2], color=C_TRAP, line_length=0.22, flash_radius=0.3), FadeIn(ahead),
                  FadeIn(note, shift=LEFT * 0.15), run_time=0.5)
        c.until(t20)
        self.play(FadeOut(ahead), FadeOut(note), run_time=0.25)
        self.sfx("whoosh", -14)
        self.play(self.K.animate.set_value(20), run_time=1.0 if not short else 0.8, rate_func=smooth)
        self.sfx("ding", -8)
        self.play(Flash(self.dots[1], color=C_Z, line_length=0.25, flash_radius=0.3),
                  Indicate(self.ro, color=C_Z, scale_factor=1.1), run_time=0.5)
        self.tmax = self.mm_tag("max", 20, 1)
        c.until(t_max)
        self.sfx("pop", -10)
        self.play(FadeIn(self.tmax, shift=UP * 0.15), run_time=0.4)
        if c.left() > 2.2:   # one step past: the line no longer touches the region
            self.play(self.K.animate.set_value(23), run_time=0.7)
            self.play(self.K.animate.set_value(20), run_time=0.7)

    # ------------------------------------------------------------------ corner table
    def beat_table(self, c):
        self.ro.clear_updaters()
        self.drop(*self.on_stage(self.kline, self.swept, self.ro, getattr(self, "kq", None), self.tmin, self.tmax),
                  rt=0.3)
        s = G["pfs"]
        rows = VGroup()
        order = [0, 2, 1]
        for k in order:
            x = {0: "2", 1: r"\tfrac{20}{3}", 2: "4"}[k]
            y = {0: "0", 1: "0", 2: "4"}[k]
            r = MathTex(CTEX[k], r"\to", "3\\cdot " + x + " + " + y, "=", str(ZVAL[k]), font_size=s, color=INK)
            r[0].set_color(C_CNR)
            r[4].set_color(C_Z)
            rows.add(r)
        rows.arrange(DOWN, buff=0.3)
        for r in rows[1:]:
            r.align_to(rows[0], LEFT)
        for r in rows:   # align the "=" signs
            r.shift(RIGHT * (rows[0][3].get_x() - r[3].get_x()))
        head = VGroup(lat("corner", s * 0.7, color=C_CNR, weight=BOLD), mtx("z = 3x + y", C_Z, s))
        head.arrange(RIGHT, buff=0.6)
        tbl = VGroup(head, rows).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        self.panel_pos(tbl, top=2.4)
        if not PORTRAIT:
            tbl.scale_to_fit_width(min(tbl.width, 4.4)).align_to(UP * 2.4, UP).shift(LEFT * 0.35)
        if PORTRAIT:
            tbl.scale_to_fit_height(min(tbl.height, 2.0)).move_to([*G["panel"], 0])
        self.play(FadeIn(head), run_time=0.3)
        times = self.at_seq(c, ["ስድስት", "አስራ ስድስት", "ሃያ"])
        for r, t in zip(rows, times):
            c.until(t)
            self.sfx("tick", -12)
            self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.4)
        t_big = self.at(c, "ትልቁ")
        c.until(t_big)
        bmax = SurroundingRectangle(rows[2][4], color=C_Z, buff=0.08, corner_radius=0.08)
        bmin = SurroundingRectangle(rows[0][4], color=C_Z, buff=0.08, corner_radius=0.08)
        lmax = lat("max", G["tag"], color=C_Z, weight=BOLD).next_to(bmax, RIGHT, buff=0.15)
        lmin = lat("min", G["tag"], color=C_Z, weight=BOLD).next_to(bmin, RIGHT, buff=0.15)
        self.sfx("ding", -10)
        self.play(Create(bmax), FadeIn(lmax), Indicate(self.dots[1], color=C_Z, scale_factor=1.6), run_time=0.5)
        c.until(self.at(c, "ትንሹ"))
        self.play(Create(bmin), FadeIn(lmin), Indicate(self.dots[0], color=C_Z, scale_factor=1.6),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c):
        l1 = VGroup(lat("max", 40, color=C_Z, weight=BOLD), am("እና", 38), lat("min", 40, color=C_Z, weight=BOLD),
                    am("ሁልጊዜ", 38), lat("corner", 40, color=C_CNR, weight=BOLD), am("ላይ ናቸው", 38)
                    ).arrange(RIGHT, buff=0.18)
        l2 = VGroup(am("axis ላይ ያሉትን corners አትርሱ፦", 34, color=INK),
                    mtx(r"(\tfrac{20}{3},\,0)", C_CNR, 48)).arrange(RIGHT, buff=0.25)
        self.beat_card(c, "የፈተና ምክር", [l1, l2])


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [mtx(r"z = 40", INK, s + 8), am("— region ላይ የለም", s, color=INK)],
            "C": [mtx(r"(\tfrac{20}{3},\,0)", INK, s + 8), am("ተረስቷል", s, color=INK)],
            "D": [mtx(r"18,\ 8", INK, s + 8), am("— corner ላይ የሉም", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("maximum and minimum values respectively",))
        self.enlarge_opts(1.0)   # the kit now draws short maths options big (×2.2)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.left(0.8))
        with self.cue("q2") as c:
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.08), run_time=max(0.4, c.t(0.3)))
            tall = max(self.q_stem[0], key=lambda m: m.height)   # the stem line holding the cases block
            box = SurroundingRectangle(tall, color=C_ACC, buff=0.08, corner_radius=0.1)
            self.play(Create(box), run_time=0.5)
            self.play(FadeOut(box), run_time=max(0.3, c.left(0.5)))
        with self.cue("opts1") as c:
            self.beat_opts(c, [0, 1], ["ኤ፣", "ቢ፣"])
        with self.cue("opts2") as c:
            self.beat_opts(c, [2, 3], ["ሲ፣", "ዲ፣"])
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lines") as c:
            self.clear(c.t(0.04))
            self.header(am("እያንዳንዱ constraint = አንድ መስመር", G["head_size"], weight=BOLD), rt=0.35)
            self.beat_lines(c, self.at(c, "የማይፈቀደውን"))
            self.tail(c)
        with self.cue("region") as c:
            self.header(VGroup(lat("feasible region", G["head_size"], color=C_REG, weight=BOLD),
                               am("= የቀረው", G["head_size"], weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.3)
            self.beat_region(c, self.at(c, "የቀረው"))
            self.tail(c)
        with self.cue("corners") as c:
            self.header(am("የ triangle corners", G["head_size"], weight=BOLD, color=C_CNR), rt=0.3)
            self.beat_corners(c, self.at_seq(c, ["ሁለት", "ሃያ", "አራት"]))
            self.tail(c)
        with self.cue("slide_min") as c:
            self.header(VGroup(mtx("3x + y = k", C_Z, G["head_size"] + 8), am("መስመሩን እናንሸራትት", G["head_size"],
                                                                             weight=BOLD)).arrange(RIGHT, buff=0.3), rt=0.3)
            self.beat_slide_min(c, self.at(c, "መጀመሪያ") + 0.6, self.at(c, "ዝቅተኛው"))
            self.tail(c)
        with self.cue("slide_max") as c:
            self.beat_slide_max(c, 0.0, self.at(c, "ሃያ ላይ"), self.at(c, "ከፍተኛው"))
            self.tail(c)
        with self.cue("table") as c:
            self.header(am("በየ corner-ኡ z ን እናስላ", G["head_size"], weight=BOLD), rt=0.3)
            self.beat_table(c)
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
            self.beat_recap(c, ["Feasible region = triangle",
                                "3 corners፦ (2, 0) · (4, 4) · (20/3, 0)",
                                "max = 20 · min = 6"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "Domain of √(3 − x²)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("maximum and minimum values respectively",))
        self.enlarge_opts(1.0)   # the kit now draws short maths options big (×2.2)
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            if len(self.q_hl):
                self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.08), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_region") as c:
            self.clear(0.25)
            self.beat_lines(c, 0.0, short=True)
            self.beat_region(c, 0.0, short=True)
            self.drop(*[r for r in self.legend if r in self.mobjects], rt=0.25)
            self.beat_corners(c, self.at_seq(c, ["ሁለት", "ሃያ", "አራት"]), derive=False)
            self.derive = None
            self.tail(c)
        with self.cue("tt_slide") as c:
            self.beat_slide_min(c, self.at(c, "መጀመሪያ") + 0.5, self.at(c, "መጀመሪያ") + 1.1, short=True)
            self.beat_slide_max(c, self.at(c, "አስራ") - 1.5, self.at(c, "መጨረሻ"), self.at(c, "መጨረሻ") + 1.6,
                                short=True)
            self.tail(c)
        with self.cue("answer") as c:
            self.ro.clear_updaters()
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
